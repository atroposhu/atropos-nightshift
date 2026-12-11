"""A fake SubQ transport: answers by role, records every payload. No network."""

from __future__ import annotations

import json


def chunks(text: str, prompt_tokens: int = 1000, completion_tokens: int = 200):
    half = len(text) // 2
    yield {"choices": [{"delta": {"reasoning": "thinking"}}]}
    yield {"choices": [{"delta": {"content": text[:half]}}]}
    yield {"choices": [{"delta": {"content": text[half:]}, "finish_reason": "stop"}]}
    yield {"choices": [], "usage": {"prompt_tokens": prompt_tokens, "completion_tokens": completion_tokens,
                                     "prompt_tokens_details": {"cached_tokens": 0}}}


class FakeTransport:
    def __init__(self, responder, failures: list[Exception] | None = None):
        self.responder = responder
        self.failures = list(failures or [])
        self.payloads: list[dict] = []

    def stream(self, payload: dict):
        self.payloads.append(payload)
        if self.failures:
            raise self.failures.pop(0)
        user = payload["messages"][1]["content"]
        text = self.responder(user)
        return chunks(text, prompt_tokens=len(user) // 4)


def json_block(obj) -> str:
    return "Summary.\n\n```json\n" + json.dumps(obj) + "\n```\n"
