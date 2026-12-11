"""Concurrent input-token reservation, shared by every process and thread that uses the same directory.

SubQ limits, per account, the estimated input tokens in flight (5M for Savant) and the number of
requests in flight (10 for Savant). Each call reserves its estimate and one request slot before it
starts and releases them when it ends; a call that does not fit waits. A call that is alone may always start, so one oversized request cannot deadlock the queue.
Entries of dead processes and entries older than `stale_after` are dropped.
"""

from __future__ import annotations

import contextlib
import fcntl
import json
import os
import threading
import time
from pathlib import Path


class BudgetTimeout(Exception):
    pass


class InflightBudget:
    def __init__(self, directory: Path, limit: int, name: str = "default", max_requests: int = 9,
                 max_wait: float = 3 * 3600, poll: float = 10.0, stale_after: float = 4 * 3600):
        self.directory = Path(directory)
        self.limit = int(limit)
        self.max_requests = int(max_requests)
        self.name = name
        self.max_wait = max_wait
        self.poll = poll
        self.stale_after = stale_after
        self._counter = 0
        self._counter_lock = threading.Lock()

    @property
    def _state(self) -> Path:
        return self.directory / f"{self.name}.inflight.json"

    def _update(self, fn):
        self.directory.mkdir(parents=True, exist_ok=True)
        with open(self.directory / f"{self.name}.lock", "w") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)
            try:
                entries = json.loads(self._state.read_text()) if self._state.exists() else []
            except json.JSONDecodeError:
                entries = []
            now = time.time()
            entries = [e for e in entries if _alive(int(e.get("pid", 0))) and now - float(e.get("t", 0)) < self.stale_after]
            result = fn(entries)
            self._state.write_text(json.dumps(entries))
            return result

    def in_flight(self) -> int:
        return self._update(lambda entries: sum(int(e["tokens"]) for e in entries))

    @contextlib.contextmanager
    def reserve(self, tokens: int):
        with self._counter_lock:
            self._counter += 1
            ident = f"{os.getpid()}-{threading.get_ident()}-{self._counter}-{time.monotonic_ns()}"

        def attempt(entries):
            used = sum(int(e["tokens"]) for e in entries)
            if entries and (used + tokens > self.limit or len(entries) >= self.max_requests):
                return False
            entries.append({"id": ident, "pid": os.getpid(), "tokens": int(tokens), "t": time.time()})
            return True

        start = time.monotonic()
        while not self._update(attempt):
            if time.monotonic() - start > self.max_wait:
                raise BudgetTimeout(f"{tokens} tokens did not fit into the in-flight limit within {self.max_wait:.0f} s")
            time.sleep(self.poll)
        try:
            yield
        finally:
            self._update(lambda entries: entries.__setitem__(slice(None), [e for e in entries if e.get("id") != ident]))


def _alive(pid: int) -> bool:
    if pid <= 0:
        return False
    try:
        os.kill(pid, 0)
        return True
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
