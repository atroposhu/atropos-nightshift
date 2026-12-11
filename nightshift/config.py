"""``nightshift.toml``: sources, topics, model, limits and parallelism. Paths are relative to the file."""

from __future__ import annotations

import datetime as dt
import tomllib
from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class Topic:
    id: str
    title: str
    question: str
    sources: list[str] = field(default_factory=list)


@dataclass
class Config:
    base: Path
    name: str = "Nightshift project"
    brief: str = ""
    disclaimer: str = ""
    model: str = "subq-savant-1.4"
    api_base: str = "https://api.subq.ai/v1"
    effort: str = "high"
    planner_effort: str = "high"
    max_output_tokens: int | None = None
    bytes_per_token: float = 3.6
    max_inflight_tokens: int = 4_500_000
    max_concurrent_requests: int = 9
    max_input_tokens: int = 3_700_000
    max_calls: int = 40
    stop_at: dt.datetime | None = None
    parallel: int = 3
    rounds: int = 3
    tasks_per_round: int = 4
    skeptic: bool = True
    sources_root: Path = Path("corpus")
    include: list[str] = field(default_factory=list)
    state_dir: Path = Path("state")
    vault_dir: Path = Path("knowledge")
    topics: list[Topic] = field(default_factory=list)

    @property
    def ledger_path(self) -> Path:
        return self.state_dir / "ledger.jsonl"


def load(path: Path) -> Config:
    path = Path(path).resolve()
    data = tomllib.loads(path.read_text(encoding="utf-8"))
    base = path.parent
    project = data.get("project", {})
    model = data.get("model", {})
    limits = data.get("limits", {})
    sources = data.get("sources", {})
    output = data.get("output", {})
    stop_at = limits.get("stop_at")
    if isinstance(stop_at, str):
        stop_at = dt.datetime.fromisoformat(stop_at)
    if isinstance(stop_at, dt.datetime) and stop_at.tzinfo is None:
        raise ValueError("limits.stop_at needs a UTC offset, for example 2026-12-14T06:00:00+01:00")
    brief = ""
    if project.get("brief"):
        brief_path = (base / project["brief"]).resolve()
        if not brief_path.exists():
            raise ValueError(f"project.brief not found: {brief_path}")
        brief = brief_path.read_text(encoding="utf-8").strip()
    topics = [Topic(t["id"], t.get("title", t["id"]), t["question"], list(t.get("sources", [])))
              for t in data.get("topic", [])]
    ids = [t.id for t in topics]
    if len(ids) != len(set(ids)):
        raise ValueError("topic ids must be unique")
    return Config(
        base=base,
        name=project.get("name", "Nightshift project"),
        brief=brief,
        disclaimer=project.get("disclaimer", ""),
        model=model.get("name", "subq-savant-1.4"),
        api_base=model.get("api_base", "https://api.subq.ai/v1"),
        effort=model.get("effort", "high"),
        planner_effort=model.get("planner_effort", model.get("effort", "high")),
        max_output_tokens=model.get("max_output_tokens"),
        bytes_per_token=float(model.get("bytes_per_token", 3.6)),
        max_inflight_tokens=int(limits.get("max_inflight_tokens", 4_500_000)),
        max_concurrent_requests=int(limits.get("max_concurrent_requests", 9)),
        max_input_tokens=int(limits.get("max_input_tokens", 3_700_000)),
        max_calls=int(limits.get("max_calls", 40)),
        stop_at=stop_at,
        parallel=int(limits.get("parallel", 3)),
        rounds=int(limits.get("rounds", 3)),
        tasks_per_round=int(limits.get("tasks_per_round", 4)),
        skeptic=bool(limits.get("skeptic", True)),
        sources_root=(base / sources.get("root", "corpus")).resolve(),
        include=list(sources.get("include", [])),
        state_dir=(base / output.get("state", "state")).resolve(),
        vault_dir=(base / output.get("vault", "knowledge")).resolve(),
        topics=topics,
    )
