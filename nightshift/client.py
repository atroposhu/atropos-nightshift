"""A minimal SubQ Savant client (OpenAI-compatible Chat Completions, streamed) with retries.

Reusable on its own: ``from nightshift.client import SubQClient, ApiKey``. The key is read from
the ``SUBQ_API_KEY`` environment variable and only ever placed in the Authorization header.
"""

from __future__ import annotations

import http.client
import json
import os
import time
import urllib.error
import urllib.request
from dataclasses import dataclass, field
from typing import Callable, Iterator, Protocol

DEFAULT_API_BASE = "https://api.subq.ai/v1"
DEFAULT_MODEL = "subq-savant-1.4"
TRANSIENT_STATUS = (429, 500, 502, 503, 504, 529)
# The whole call is retried after these pauses (seconds). Overload on the provider side can last minutes.
RETRY_PAUSES = (60, 180, 300, 600)


class NightshiftError(Exception):
    """An error meant for the operator. Its text never contains the key."""


class TransientError(NightshiftError):
    """Overload, rate limit, network trouble or an empty answer: the call may be retried."""


class ApiKey:
    """Holds the key. ``repr``/``str`` never show it, and it refuses to be pickled."""

    __slots__ = ("_value",)

    def __init__(self, value: str):
        value = value.strip()
        if not value:
            raise NightshiftError("empty API key")
        self._value = value

    @classmethod
    def from_env(cls, name: str = "SUBQ_API_KEY") -> "ApiKey":
        value = os.environ.get(name, "")
        if not value.strip():
            raise NightshiftError(f"set the {name} environment variable to your SubQ API key")
        return cls(value)

    def header(self) -> str:
        return "Bearer " + self._value

    def redact(self, text: str) -> str:
        return text.replace(self._value, "[KEY]") if self._value in text else text

    def secret_values(self) -> list[str]:
        """For the masker: the key must never appear in content sent to the model."""
        return [self._value]

    def __repr__(self) -> str:
        return "ApiKey(***)"

    __str__ = __repr__

    def __reduce__(self):
        raise TypeError("ApiKey cannot be serialised")


@dataclass
class Completion:
    text: str
    input_tokens: int
    output_tokens: int
    cached_tokens: int
    first_token_s: float | None
    total_s: float
    finish_reason: str | None = None
    raw_usage: dict = field(default_factory=dict)


class Transport(Protocol):
    def stream(self, payload: dict) -> Iterator[dict]: ...


class HttpTransport:
    """The only place that talks HTTP. Tests replace it with a fake."""

    def __init__(self, key: ApiKey, api_base: str = DEFAULT_API_BASE, timeout: float = 1800.0):
        self.key = key
        self.api_base = api_base.rstrip("/")
        self.timeout = timeout

    def stream(self, payload: dict) -> Iterator[dict]:
        req = urllib.request.Request(
            self.api_base + "/chat/completions",
            data=json.dumps(payload).encode("utf-8"),
            headers={
                "Authorization": self.key.header(),
                "Content-Type": "application/json",
                "User-Agent": "atropos-nightshift/0.1",
            },
            method="POST",
        )
        try:
            resp = urllib.request.urlopen(req, timeout=self.timeout)
        except urllib.error.HTTPError as e:
            body = self.key.redact(e.read().decode("utf-8", errors="replace")[:800])
            kind = TransientError if e.code in TRANSIENT_STATUS else NightshiftError
            raise kind(f"HTTP {e.code}: {body}") from None
        except (urllib.error.URLError, TimeoutError, ConnectionError) as e:
            raise TransientError(f"network error: {self.key.redact(str(e))}") from None
        with resp:
            try:
                for raw in resp:
                    line = raw.decode("utf-8", errors="replace").strip()
                    if not line.startswith("data:"):
                        continue
                    data = line[5:].strip()
                    if data == "[DONE]":
                        break
                    yield json.loads(data)
            except (OSError, http.client.HTTPException) as e:
                # A reset, a timeout or a truncated chunk while reading: the answer is lost, try again.
                raise TransientError(f"stream broke off: {self.key.redact(str(e))[:300]}") from None
            except ValueError as e:
                raise NightshiftError(f"unreadable stream data: {self.key.redact(str(e))[:300]}") from None


class SubQClient:
    """Sends one prompt, collects the streamed answer and the usage numbers."""

    def __init__(self, transport: Transport, model: str = DEFAULT_MODEL,
                 redact: Callable[[str], str] = lambda s: s):
        self.transport = transport
        self.model = model
        self.redact = redact

    def complete(self, system: str, user: str, reasoning_effort: str = "high",
                 max_tokens: int | None = None) -> Completion:
        payload = {
            "model": self.model,
            "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
            "stream": True,
            "stream_options": {"include_usage": True},
            "reasoning_effort": reasoning_effort,
        }
        if max_tokens:
            payload["max_tokens"] = max_tokens
        start = time.monotonic()
        first = None
        parts: list[str] = []
        usage: dict = {}
        finish = None
        for chunk in self.transport.stream(payload):
            if chunk.get("error"):
                err = chunk["error"]
                msg = err.get("message") if isinstance(err, dict) else str(err)
                raise TransientError(f"stream ended with an error: {self.redact(str(msg))[:300]}")
            if chunk.get("usage"):
                usage = chunk["usage"]
            for choice in chunk.get("choices") or []:
                delta = choice.get("delta") or {}
                if (delta.get("content") or delta.get("reasoning")) and first is None:
                    first = time.monotonic() - start
                if delta.get("content"):
                    parts.append(delta["content"])
                if choice.get("finish_reason"):
                    finish = choice["finish_reason"]
        text = "".join(parts)
        if not text.strip():
            raise TransientError("empty answer (the provider is probably overloaded)")
        details = usage.get("prompt_tokens_details") or {}
        return Completion(
            text=text,
            input_tokens=int(usage.get("prompt_tokens") or 0),
            output_tokens=int(usage.get("completion_tokens") or 0),
            cached_tokens=int(details.get("cached_tokens") or 0),
            first_token_s=None if first is None else round(first, 2),
            total_s=round(time.monotonic() - start, 2),
            finish_reason=finish,
            raw_usage=usage,
        )


def with_retries(call: Callable[[], Completion], pauses: tuple[float, ...] = RETRY_PAUSES,
                 log: Callable[[str], None] | None = None,
                 sleep: Callable[[float], None] = time.sleep,
                 before_sleep: Callable[[float], None] | None = None) -> Completion:
    """Run `call`; on a TransientError wait and retry the whole call, with growing pauses.

    `before_sleep(pause)` runs before each pause and may raise to stop at once, for example when the next
    attempt could not start anyway (a call cap or a deadline), so the process does not sleep for nothing."""
    for attempt, pause in enumerate((*pauses, None), start=1):
        try:
            return call()
        except TransientError as e:
            if pause is None:
                raise TransientError(f"gave up after {attempt} attempts: {e}") from None
            if before_sleep:
                before_sleep(pause)
            if log:
                log(f"transient error ({e}); retry {attempt + 1} in {pause:.0f} s")
            sleep(pause)
    raise AssertionError("unreachable")
