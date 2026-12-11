# Architecture

![Architecture](img/architecture.svg)

## The loop

Inputs: the sources and `brief.md` (who the knowledge base is for, what they want to know, open questions).
The brief goes into every request right after the sources, so the sources stay an identical prefix across
calls and the work stays about the reader.

1. **Seed.** The configured topics become tasks (`state/tasks.json`).
2. **Research.** Each task's sources (or the whole corpus) are rendered with line numbers and sent with the
   task question. The answer is a Markdown report plus a JSON block of findings, each with evidence
   (`location` + verbatim `quote`). Tasks run in parallel (`limits.parallel`).
3. **Sceptical review.** A second call gets the same sources plus the report as a document and judges every
   finding: `holds`, `wrong` or `unclear`, quoting the deciding line.
4. **Machine checks.** For every answer: does each `path:line` exist, and is each quote verbatim within three
   lines of where it is cited. Results go into the state, the ledger and the knowledge-base page.
5. **Planner.** One request holds the complete source corpus and every report and review so far, in a fixed
   order. The planner looks for contradictions and gaps in the run's own work and proposes the next tasks.
   Proposals are validated (unique id, a real question, real source paths) before they are queued.
6. **Repeat** until `rounds`, `max_calls` or `stop_at`. After every round the knowledge base is rebuilt. The last
   round also ends with a plan: its tasks stay queued, appear in the digest as the next questions, and are the
   first thing the next run researches.
7. **Digest.** At the end of a run (or any time with `nightshift digest`): what is new since the last digest,
   which contradictions the planner found, which claims are flagged (quote not verified, or judged wrong or
   unclear by the review), and the next queued questions. Nightshift only writes knowledge; acting on it is
   the reader's decision.

If the memory no longer fits the window (`max_input_tokens`), the planner gets a source inventory instead of
the full sources, and the planner page says so. On the demo corpus it never had to.

## Limits and safety

| Mechanism | Where | What it does |
| :- | :- | :- |
| In-flight budget | `budget.py` | Reserves the estimated input tokens and a request slot for each attempt of a call (nothing is held during a back-off); waits when either account limit (5M tokens, 10 requests in flight) would be exceeded. File-locked, so several processes can share one budget (`NIGHTSHIFT_BUDGET_DIR`). |
| Retries | `client.with_retries`, `Engine.call` | 429, 5xx, network errors, a stream that breaks off while reading, and empty answers retry the whole call after 60, 180, 300, 600 s. Every attempt that is sent is a call of its own: it spends `max_calls`, reserves the budget and gets a ledger line (a failed one with its error), because the provider may have processed a request whose answer never arrived. An attempt that was never sent (the budget wait timed out, or `stop_at` passed during it) is given back to the cap and logged with `sent: false`; the ledger summary does not count it. |
| Hard stops | `Engine._guard` | No attempt starts after `stop_at` or beyond `max_calls`. A back-off that would end past either limit stops at once instead of sleeping first. |
| Masking | `masking.py` | API keys, tokens, private keys, connection strings, password assignments, e-mail addresses, IBANs (checksum), card numbers (Luhn), phone numbers. The key itself is always masked. |
| Secret files | `corpus.skip_reason` | `.env*`, key and certificate files, credential files are never loaded. |

## State on disk

```
state/
  tasks.json              every task with origin and status
  reports/<id>.md|.json   the answer, and its checks and usage
  reviews/<id>.md|.json   the sceptical review, and its checks
  planner/round-N.md|.json
  ledger.jsonl            one line per call
  digest.json             when the last digest was written
knowledge/                the knowledge base built from state/
  index.md, brief.md
  research/<id>.md        report, findings with checked quotes, flags, the sceptical review
  planner/round-N.md      contradictions, gaps, queued tasks
  digest/<date>.md        morning digests
```

The knowledge base uses standard Markdown links only, so it reads the same on GitHub, in Obsidian or in any
editor. Evidence links point into the source files with GitHub line anchors (`corpus/gdpr.txt#L120`).

Every step is a file, so a run can be stopped and resumed, and every claim in the knowledge base can be traced to
the call that made it.

## Reusing the parts

`client.py` and `masking.py` have no dependency on the rest:

```python
from nightshift.client import ApiKey, HttpTransport, SubQClient, with_retries
from nightshift.masking import Masker

key = ApiKey.from_env()
client = SubQClient(HttpTransport(key), redact=key.redact)
masker = Masker(forbidden=key.secret_values())
answer = with_retries(lambda: client.complete("system prompt", masker.text(document) + "\n\nQuestion"))
```
