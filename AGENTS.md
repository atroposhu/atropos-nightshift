# AGENTS.md

Instructions for coding agents working in this repository. Humans: start with [README.md](README.md).

## What this is

`nightshift` is a Python 3.12 package with **no runtime dependencies** (standard library only). It is a
self-feeding research loop on SubQ Savant that grows a knowledge base about a company or project. Inputs: a
source folder and a `brief.md`. Loop: plan (the whole knowledge base and the sources in one request), research,
check (a sceptical review plus machine checks of every citation and quote), remember (a Markdown knowledge base
and a JSONL ledger). `nightshift digest` writes the morning summary. The tool only writes knowledge.

## Layout

| Path | What it holds |
| :- | :- |
| `nightshift/client.py` | SubQ Chat Completions client (streamed), `ApiKey`, retries. Reusable alone. |
| `nightshift/masking.py` | `Masker`: secrets and personal data replaced by `[MASK:kind]` before sending. Reusable alone. |
| `nightshift/budget.py` | `InflightBudget`: cross-process reservation of in-flight input tokens. |
| `nightshift/corpus.py` | Loading, masking and line-numbered rendering of sources (`=== path ===`, `N| text`). |
| `nightshift/citations.py` | `path:line` checks and verbatim-quote checks. |
| `nightshift/engine.py` | The loop: tasks, research, skeptic, planner, limits (`stop_at`, `max_calls`). |
| `nightshift/prompts.py` | Every prompt text. |
| `nightshift/publish.py`, `vault.py` | The Markdown knowledge base (standard links; writes changed pages only, never deletes). |
| `nightshift/digest.py` | The morning digest: new, contradicted, flagged, next questions. |
| `nightshift/ledger.py` | Ledger lines and the daily summary. |
| `nightshift/bench/` | The benchmark: planting, the three arms, BM25, scoring. |
| `nightshift/cli.py` | `nightshift run | digest | estimate | publish | verify | ledger | mask | bench`. |
| `examples/eu-sme-rulebook/` | The demo: corpus, config, benchmark, run state, vault. |
| `docs/` | Architecture, benchmark (pre-registered design + results), ledger. |
| `tests/` | Fast tests with a fake transport; no network. |

## Commands

```bash
python -m venv .venv && .venv/bin/pip install -e '.[test]'
.venv/bin/python -m pytest -q                         # whole suite, under a second, no network
.venv/bin/nightshift estimate -c examples/eu-sme-rulebook/nightshift.toml   # sizes, no call
.venv/bin/nightshift publish  -c examples/eu-sme-rulebook/nightshift.toml   # rebuild the vault, no call
SUBQ_API_KEY=... .venv/bin/nightshift run -c examples/eu-sme-rulebook/nightshift.toml   # real calls
```

## Rules

- No new runtime dependency. Tests may use `pytest` only.
- Every model call goes through `Engine.call` (or the client plus `with_retries` and `InflightBudget` when you
  build something new). Never bypass the masker for content that leaves the machine.
- The key comes only from the `SUBQ_API_KEY` environment variable. Never log, print, store or commit it.
- Ledger lines hold numbers and labels only: no prompt, answer or absolute path.
- The vault writer must not delete folders or rewrite unchanged pages. Use standard Markdown links, not wiki links.
- Nightshift writes knowledge only: no command may send, file or act on anything outside its own folders.
- Do not edit `examples/eu-sme-rulebook/bench/planted.json` or `FINGERPRINT`: they are the pre-registered
  benchmark. Results go below the line in `docs/benchmark.md`.
- Corpus files are verbatim official texts, except for whitespace and the em dash written as a hyphen.
- House style for prose: no em dash (U+2014).
- Tests use `tests/fakes.py`; add a fake answer rather than calling the network.
