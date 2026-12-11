"""The Nightshift loop: research tasks in parallel, a sceptical review of each, and a full-memory planner.

    seed topics -> research (parallel) -> skeptic review -> planner (whole memory, one request)
                -> new tasks -> research -> ... until rounds, max_calls or stop_at

All state lives in ``state/`` as plain files, so a run can stop and resume at any point.
"""

from __future__ import annotations

import datetime as dt
import json
import re
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from pathlib import Path
from typing import Callable

from . import ledger, prompts
from .budget import BudgetTimeout, InflightBudget
from .citations import check_citations, check_findings, extract_json, resolve
from .client import Completion, NightshiftError, SubQClient, with_retries
from .config import Config
from .corpus import Corpus, Document, estimate_tokens, load
from .masking import Masker
from .vault import clean
from .publish import title_from_question

MAX_SOURCES_PER_TASK = 12


class StopRun(Exception):
    """A hard limit (deadline or call cap) was reached; no new call may start."""


@dataclass
class Task:
    id: str
    title: str
    question: str
    sources: list[str]
    origin: str = "seed"
    status: str = "queued"
    why: str = ""

    def to_dict(self) -> dict:
        return dict(self.__dict__)


def _now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc).astimezone()


def _slug(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")[:48]


class Engine:
    def __init__(self, cfg: Config, client: SubQClient, budget: InflightBudget | None = None,
                 now: Callable[[], dt.datetime] = _now, log: Callable[[str], None] = print,
                 retry_pauses: tuple[float, ...] | None = None, forbidden: list[str] | None = None):
        self.cfg = cfg
        self.client = client
        self.budget = budget or InflightBudget(cfg.state_dir / "budget", cfg.max_inflight_tokens,
                                              max_requests=cfg.max_concurrent_requests)
        self.now = now
        self.log = log
        self.retry_pauses = retry_pauses
        self.sleep = time.sleep
        self.masker = Masker(forbidden=list(forbidden or []))
        self._corpus: Corpus | None = None
        self._lock = threading.Lock()
        self.state = cfg.state_dir
        self.state.mkdir(parents=True, exist_ok=True)
        self.calls_made = len(ledger.read(cfg.ledger_path))

    # ------------------------------------------------------------------ state

    @property
    def corpus(self) -> Corpus:
        if self._corpus is None:
            self._corpus = load(self.cfg.sources_root, self.cfg.include or None, self.masker)
            if not self._corpus.documents:
                raise NightshiftError(f"no source documents under {self.cfg.sources_root}")
        return self._corpus

    @property
    def _tasks_file(self) -> Path:
        return self.state / "tasks.json"

    def tasks(self) -> list[Task]:
        if not self._tasks_file.exists():
            return []
        return [Task(**t) for t in json.loads(self._tasks_file.read_text(encoding="utf-8"))]

    def _save_tasks(self, tasks: list[Task]) -> None:
        tmp = self._tasks_file.with_suffix(".tmp")
        tmp.write_text(json.dumps([t.to_dict() for t in tasks], indent=1, ensure_ascii=False), encoding="utf-8")
        tmp.replace(self._tasks_file)

    def _set_status(self, task_id: str, status: str) -> None:
        with self._lock:
            tasks = self.tasks()
            for t in tasks:
                if t.id == task_id:
                    t.status = status
            self._save_tasks(tasks)

    def seed(self) -> int:
        """Queue the configured topics that are not in the task list yet."""
        with self._lock:
            tasks = self.tasks()
            known = {t.id for t in tasks}
            added = 0
            for topic in self.cfg.topics:
                if topic.id not in known:
                    tasks.append(Task(topic.id, topic.title, topic.question, topic.sources, origin="seed"))
                    added += 1
            self._save_tasks(tasks)
        return added

    def documents_from(self, folder: str) -> list[Document]:
        docs = []
        for f in sorted((self.state / folder).glob("*.md")):
            docs.append(Document(f"{folder}/{f.name}", f.read_text(encoding="utf-8").rstrip("\n").split("\n")))
        return docs

    # ------------------------------------------------------------------ one call

    def call(self, role: str, task_id: str, user: str, effort: str) -> tuple[Completion, dict]:
        """One guarded, budgeted, retried model call. Returns the completion and its ledger entry (not yet written)."""
        tokens = estimate_tokens(prompts.SYSTEM + user, self.cfg.bytes_per_token)
        if tokens > self.cfg.max_input_tokens:
            raise NightshiftError(f"{role} {task_id}: about {tokens:,} tokens, above max_input_tokens")
        self._guard()
        base = {"role": role, "task": task_id, "model": self.cfg.model, "estimated_tokens": tokens}
        self.log(f"call  {role:8} {task_id} (~{tokens:,} tokens)")
        attempts = 0
        entry: dict = {}

        def not_sent(reason: str) -> None:
            # A request that never left the machine is not a call: it is given back to the cap and its ledger
            # line says sent: false (the ledger summary does not count it).
            with self._lock:
                self.calls_made -= 1
            ledger.append(self.cfg.ledger_path, {**entry, "sent": False, "error": reason[:300]})

        def attempt() -> Completion:
            # Every HTTP attempt is a call: it spends the cap, reserves the budget and gets a ledger line,
            # because the provider may have processed (and counted) a request whose answer never arrived.
            nonlocal attempts, entry
            with self._lock:
                self._guard()
                self.calls_made += 1
            attempts += 1
            entry = {**base, "attempt": attempts, "time": self.now().isoformat(timespec="seconds")}
            try:
                # The budget is held only while the request runs, never during a back-off.
                with self.budget.reserve(tokens):
                    # The wait for the shared budget can outlast stop_at: check the deadline again right before sending.
                    if self.cfg.stop_at and self.now() >= self.cfg.stop_at:
                        not_sent(f"stop_at {self.cfg.stop_at.isoformat()} reached while waiting for the budget")
                        raise StopRun(f"stop_at {self.cfg.stop_at.isoformat()} reached")
                    return self.client.complete(prompts.SYSTEM, user, effort, self.cfg.max_output_tokens)
            except BudgetTimeout as e:
                not_sent(str(e))
                raise NightshiftError(str(e)) from None
            except StopRun:
                raise
            except Exception as e:
                ledger.append(self.cfg.ledger_path, {**entry, "error": str(e)[:300]})
                raise

        def before_sleep(pause: float) -> None:
            # Do not sleep through a back-off when the next attempt could not start anyway.
            with self._lock:
                if self.calls_made >= self.cfg.max_calls:
                    raise StopRun(f"max_calls {self.cfg.max_calls} reached")
            if self.cfg.stop_at and self.now() + dt.timedelta(seconds=pause) >= self.cfg.stop_at:
                raise StopRun(f"stop_at {self.cfg.stop_at.isoformat()} falls inside the back-off")

        kwargs = {} if self.retry_pauses is None else {"pauses": self.retry_pauses}
        done = with_retries(attempt, log=self.log, sleep=self.sleep, before_sleep=before_sleep, **kwargs)
        entry.update({
            "input_tokens": done.input_tokens, "output_tokens": done.output_tokens,
            "cached_tokens": done.cached_tokens, "first_token_s": done.first_token_s,
            "total_s": done.total_s, "finish_reason": done.finish_reason, "error": None,
        })
        return done, entry

    def _guard(self) -> None:
        if self.cfg.stop_at and self.now() >= self.cfg.stop_at:
            raise StopRun(f"stop_at {self.cfg.stop_at.isoformat()} reached")
        if self.calls_made >= self.cfg.max_calls:
            raise StopRun(f"max_calls {self.cfg.max_calls} reached")

    def _record(self, entry: dict, cites: dict, findings: dict | None) -> None:
        entry = dict(entry)
        entry["citations"] = {"total": cites["total"], "valid": cites["valid"], "broken": len(cites["broken"])}
        if findings is not None:
            entry["findings"] = {"total": findings["total"], "verified": findings["verified"],
                                 "quotes_total": findings["quotes_total"], "quotes_verified": findings["quotes_verified"]}
        ledger.append(self.cfg.ledger_path, entry)

    def _complete_and_check(self, role: str, task_id: str, user: str, effort: str,
                            lines: dict[str, list[str]], key: str) -> tuple[Completion, dict, dict, dict | None]:
        done, entry = self.call(role, task_id, user, effort)
        cites = check_citations(done.text, {p: len(v) for p, v in lines.items()})
        data = extract_json(done.text)
        items = data.get(key) if isinstance(data, dict) else None
        findings = check_findings(items, lines) if isinstance(items, list) else None
        self._record(entry, cites, findings)
        return done, data if isinstance(data, dict) else {}, cites, findings

    # ------------------------------------------------------------------ roles

    def _brief(self) -> str:
        return prompts.BRIEF.format(brief=self.cfg.brief) if self.cfg.brief else ""

    def task_corpus(self, task: Task) -> Corpus:
        if not task.sources:
            return self.corpus
        counts = self.corpus.line_counts()
        paths = []
        for s in task.sources:
            rel, _ = resolve(s, counts)
            if rel and rel not in paths:
                paths.append(rel)
        return self.corpus.subset(paths) if paths else self.corpus

    def research(self, task: Task) -> None:
        sub = self.task_corpus(task)
        user = (f"<corpus>\n{sub.render()}\n</corpus>\n\n" + self._brief()
                + prompts.RESEARCH.format(title=task.title, question=task.question, evidence_rules=prompts.EVIDENCE_RULES))
        done, _, cites, findings = self._complete_and_check("research", task.id, user, self.cfg.effort, sub.lines(), "findings")
        self._write_result("reports", task, done, cites, findings, sources=[d.path for d in sub.documents])

    def review(self, task: Task) -> None:
        report = self.state / "reports" / f"{task.id}.md"
        sub = self.task_corpus(task)
        doc = Document(f"reports/{task.id}.md", report.read_text(encoding="utf-8").rstrip("\n").split("\n"))
        corpus = Corpus([*sub.documents, doc])
        user = (f"<corpus>\n{corpus.render()}\n</corpus>\n\n" + self._brief()
                + prompts.SKEPTIC.format(report_path=doc.path, evidence_rules=prompts.EVIDENCE_RULES))
        done, data, cites, findings = self._complete_and_check("skeptic", task.id, user, self.cfg.effort, corpus.lines(), "verdicts")
        verdicts = [v for v in data.get("verdicts", []) if isinstance(v, dict)] if data else []
        self._write_result("reviews", task, done, cites, findings, sources=[d.path for d in corpus.documents],
                           extra={"verdict_counts": _count(v.get("verdict") for v in verdicts)})

    def _write_result(self, folder: str, task: Task, done: Completion, cites: dict, findings: dict | None,
                      sources: list[str], extra: dict | None = None) -> None:
        meta = {
            "finished_at": self.now().isoformat(timespec="seconds"),
            "task": task.to_dict(), "sources": sources, "citations": cites, "checked": findings,
            "usage": {"input_tokens": done.input_tokens, "output_tokens": done.output_tokens, "total_s": done.total_s},
            **(extra or {}),
        }
        (self.state / folder).mkdir(parents=True, exist_ok=True)
        (self.state / folder / f"{task.id}.md").write_text(clean(done.text).rstrip() + "\n", encoding="utf-8")
        (self.state / folder / f"{task.id}.json").write_text(json.dumps(meta, indent=1, ensure_ascii=False), encoding="utf-8")

    def planner_memory(self) -> tuple[Corpus, bool]:
        """Sources plus every report and review, in a fixed order. If it does not fit, sources become an inventory."""
        notes = self.documents_from("reports") + self.documents_from("reviews")
        full = Corpus([*self.corpus.documents, *notes])
        budget = self.cfg.max_input_tokens - 40_000
        if estimate_tokens(full.render(), self.cfg.bytes_per_token) <= budget:
            return full, True
        inventory = Document("sources/INVENTORY.md", [
            f"{d.path}: {len(d.lines)} lines; first line: {d.lines[0][:160] if d.lines else ''}" for d in self.corpus.documents])
        return Corpus([inventory, *notes]), False

    def plan(self, round_no: int) -> list[Task]:
        memory, full = self.planner_memory()
        done_ids = ", ".join(f"{t.id} ({t.title})" for t in self.tasks()) or "nothing yet"
        user = (f"<corpus>\n{memory.render()}\n</corpus>\n\n" + self._brief()
                + prompts.PLANNER.format(project=self.cfg.name, max_tasks=self.cfg.tasks_per_round,
                                         max_sources=MAX_SOURCES_PER_TASK, done=done_ids,
                                         evidence_rules=prompts.EVIDENCE_RULES))
        done, data, cites, _ = self._complete_and_check("planner", f"round-{round_no}", user, self.cfg.planner_effort,
                                                        memory.lines(), "next_tasks")
        checked = {k: check_findings([x for x in data.get(k, []) if isinstance(x, dict)], memory.lines())
                   for k in ("contradictions", "gaps")}
        accepted, rejected = self._accept_tasks(data.get("next_tasks", []), round_no)
        name = f"round-{round_no}"
        (self.state / "planner").mkdir(parents=True, exist_ok=True)
        (self.state / "planner" / f"{name}.md").write_text(clean(done.text).rstrip() + "\n", encoding="utf-8")
        (self.state / "planner" / f"{name}.json").write_text(json.dumps({
            "round": round_no, "finished_at": self.now().isoformat(timespec="seconds"),
            "memory_documents": len(memory.documents), "full_sources_in_memory": full,
            "usage": {"input_tokens": done.input_tokens, "output_tokens": done.output_tokens, "total_s": done.total_s},
            "citations": cites, "checked": checked, "accepted": [t.to_dict() for t in accepted], "rejected": rejected,
        }, indent=1, ensure_ascii=False), encoding="utf-8")
        return accepted

    def _accept_tasks(self, proposed, round_no: int) -> tuple[list[Task], list[dict]]:
        counts = self.corpus.line_counts()
        accepted, rejected = [], []
        with self._lock:
            tasks = self.tasks()
            known = {t.id for t in tasks}
            for p in proposed if isinstance(proposed, list) else []:
                if not isinstance(p, dict):
                    continue
                tid = _slug(str(p.get("id") or p.get("title") or ""))
                question = str(p.get("question") or "").strip()
                sources = []
                for s in (p.get("sources") or [])[:MAX_SOURCES_PER_TASK]:
                    rel, _ = resolve(str(s), counts)
                    if rel and rel not in sources:
                        sources.append(rel)
                reason = None
                if len(tid) < 3 or tid in known:
                    reason = "missing or duplicate id"
                elif not 40 <= len(question) <= 4000:
                    reason = "question too short or too long"
                elif not sources:
                    reason = "no valid source document"
                if reason:
                    rejected.append({"id": tid, "reason": reason})
                    continue
                if len(accepted) >= self.cfg.tasks_per_round:
                    rejected.append({"id": tid, "reason": "over tasks_per_round"})
                    continue
                title = str(p.get("title") or "").strip()
                t = Task(tid, (title if title and title != tid else title_from_question(question))[:120], question, sources, origin=f"planner round {round_no}",
                         why=str(p.get("why") or "")[:400])
                tasks.append(t)
                known.add(tid)
                accepted.append(t)
            self._save_tasks(tasks)
        return accepted, rejected

    # ------------------------------------------------------------------ the loop

    def _work(self, task: Task) -> None:
        try:
            if not (self.state / "reports" / f"{task.id}.md").exists():
                self.research(task)
            if self.cfg.skeptic and not (self.state / "reviews" / f"{task.id}.md").exists():
                self.review(task)
            self._set_status(task.id, "done")
        except StopRun:
            raise
        except NightshiftError as e:
            self.log(f"fail  {task.id}: {e}")
            self._set_status(task.id, "failed")

    def run(self, publish: Callable[[], None] | None = None) -> str:
        """Run rounds until a limit is hit. Returns why it stopped."""
        self.seed()
        try:
            for round_no in range(1, self.cfg.rounds + 1):
                queued = [t for t in self.tasks() if t.status == "queued"]
                if queued:
                    with ThreadPoolExecutor(max_workers=self.cfg.parallel) as pool:
                        for f in [pool.submit(self._work, t) for t in queued]:
                            f.result()
                if publish:
                    publish()
                # Every round ends with a plan. After the last round the planned tasks stay queued: they are
                # the digest's next questions, and the first thing the next run researches.
                if not (self.state / "planner" / f"round-{round_no}.md").exists():
                    if not self.plan(round_no) and round_no < self.cfg.rounds:
                        return "planner proposed no new task"
                if round_no == self.cfg.rounds:
                    break
            return f"{self.cfg.rounds} rounds done"
        except StopRun as e:
            return str(e)
        finally:
            if publish:
                publish()


def _count(values) -> dict:
    out: dict = {}
    for v in values:
        out[str(v)] = out.get(str(v), 0) + 1
    return out
