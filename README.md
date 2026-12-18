<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/atropos-logo-white.svg">
    <img src="docs/img/atropos-logo-black.svg" alt="Atropos" width="220">
  </picture>
</p>

<h1 align="center">Atropos Nightshift</h1>

<p align="center">
  <a href="https://github.com/atroposhu/atropos-nightshift/actions/workflows/test.yml"><img src="https://github.com/atroposhu/atropos-nightshift/actions/workflows/test.yml/badge.svg" alt="tests"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/python-3.12-blue" alt="Python 3.12">
</p>

<p align="center"><b>Atropos Nightshift is an open-source, self-feeding research loop on SubQ Savant: it grows a
knowledge base about your company or project overnight, reads whole sources in one request, checks its own
citations, and decides by itself what to research next.</b></p>

<p align="center"><b>27 of 30</b> planted contradictions found when Savant reads all 2.89M tokens in one request ·
<b>2 of 30</b> in 128k windows · <b>0 of 30</b> with retrieval</p>

<p align="center">
  <a href="#why-this-needs-long-context">Why long context</a> ·
  <a href="#how-it-uses-subq-savant">How it uses SubQ Savant</a> ·
  <a href="#quickstart">Quickstart</a> ·
  <a href="#the-numbers">Numbers</a> ·
  <a href="#update-18-december-2026">Update, 18 December</a> ·
  <a href="examples/eu-sme-rulebook/knowledge/index.md">The demo knowledge base</a> ·
  <a href="AGENTS.md">AGENTS.md</a>
</p>

---

This is how we built our own self-feeding knowledge base that knows our company. Nightshift is the general
version of it. The demo in this repository grows a knowledge base for a fictional 14-person company
([`brief.md`](examples/eu-sme-rulebook/brief.md)) from the **EU SME rulebook**: 77 EU acts in English (GDPR,
AI Act, DSA, Data Act, NIS2, Cyber Resilience Act, VAT and ViDA, e-invoicing, consumer and product law,
employment directives), about 2.7M tokens.

## Why this needs long context

**We hid 30 contradictions in 2.7M tokens of EU law and asked the same model, with the same prompt, to find them
three ways.** Only how much it reads at once changes.

![Planted contradictions found by distance between the two halves](docs/img/recall.svg)

| How it reads | Calls | Found (of 30) | Other reports |
| :- | -: | -: | -: |
| **Everything in one request** (2.89M tokens) | 1 | **27** | 0 |
| In 128k-token windows | 22 | 2 | 7 |
| Search first, then read 128k (BM25 over similar passages) | 10 | 0 | 15 |
| *Reference: search told the 30 subjects* | 1 | 24 | 0 |

The two halves of each contradiction sit in different acts, about 0.1M, 1M or 2.4M tokens apart. Where they
are 2.4M tokens apart, a model with a 1M-token window cannot see both halves in one request at all: that part
of the test can only be solved by a context of about 3M tokens, whatever the model or the price. The list of
planted contradictions and its hash were committed before the first call. Search works when you already know
what to look for (the reference row); the planner's job is to find what nobody knew to look for. Design, every
answer and the scoring: [docs/benchmark.md](docs/benchmark.md).

<!-- numbers:price -->
**Why it is affordable.** Re-reading the whole knowledge base every night only makes sense at Savant's price.
Our team's 2.22 billion input tokens from 7 December 2026 to 18 December 2026, 16:00 CET would have cost **about
USD 283 at SubQ's published list prices** (USD 0.10 per million input tokens, 0.01 cached, 0.50
output; the free period meant we paid nothing). SubQ describes Savant as working "at 20x lower cost than Sonnet"
(subq.ai, 11 December 2026).
<!-- /numbers:price -->

## How it uses SubQ Savant

Every model call is a SubQ Savant call (`subq-savant-1.4`, Chat Completions, streamed, reasoning effort
`high`) through [`nightshift/client.py`](nightshift/client.py). No embeddings, no other model, no summariser.
Measured on the demo ([ledger](examples/eu-sme-rulebook/state/ledger.jsonl)):

| Call | What one request holds | Input per request on the demo | Calls on the demo |
| :- | :- | -: | -: |
| **Plan** | every source document, every report and every review so far, in a fixed order | **2.94M to 3.03M** tokens | 4 |
| Research | the task's whole source set (complete acts, not chunks) plus the brief | 64k to 669k (median 206k) | 18 |
| Review | the same sources plus the report under review | 68k to 673k (median 210k) | 18 |
| Benchmark, arm A | the whole 2.7M-token corpus with 30 planted contradictions | 2.89M | 1 |

The planner is the long-context part. To say that report 4 contradicts report 1, or that no report has looked
at a whole act, it has to see both reports, the act and everything else at once, inside Savant's 4M-token
window. It grows with every round.

## How it works

You give it two things: **your sources** (documents, code, legal texts, exported web pages) and a short
**`brief.md`**: who you are, what you want to know, which questions are open. Then it runs on its own, for
hours or days, until the limits you set:

![Architecture: sources and brief, a planner over the whole memory, research, review and checks, and the knowledge base, ledger and digest](docs/img/architecture.svg)

1. **Plan.** In one request, Savant reads the whole knowledge base so far together with the sources. It finds
   gaps, contradictions and open questions, and decides what to research next: it learns from its own results
   what it still has to find out.
2. **Research.** Each task reads its whole source set in one request and writes a cited report.
3. **Check.** A sceptical second call reviews the report. The machine re-checks every citation (does the
   document and line exist, is the quote verbatim) and flags what it cannot verify.
4. **Remember.** A plain Markdown folder with cross-links (comfortable in Obsidian, but any Markdown reader or
   git works). Only changed pages are written. The ledger logs every token.
5. **Morning.** `nightshift digest` tells you what is new, what contradicts what, what was flagged, and what the
   next question is. You read what changed and decide what to act on. Nightshift only writes knowledge: it
   never sends, files or changes anything outside its own folders.

There are no summaries in the loop and no vector store: **the agent's memory is the request.**

<details>
<summary>Each step and its code</summary>

| Step | What happens | Code |
| :- | :- | :- |
| Brief | `brief.md` goes into every request after the sources: the work stays about you. | [`config.py`](nightshift/config.py) |
| Mask | Keys, tokens, passwords, e-mail addresses, IBANs, card and phone numbers become `[MASK:kind]` before anything leaves the machine. | [`masking.py`](nightshift/masking.py) |
| Research | Each task reads its sources with line numbers and writes a report plus JSON findings, each with a verbatim quote. | [`engine.py`](nightshift/engine.py) |
| Review | A second call re-reads the sources and judges every finding: holds, wrong or unclear. | [`prompts.py`](nightshift/prompts.py) |
| Check | Every `path:line` must exist; every quote must be verbatim within three lines of its location. | [`citations.py`](nightshift/citations.py) |
| Plan | One request: all sources + all reports + all reviews. Output: contradictions, gaps, next tasks. | [`engine.py`](nightshift/engine.py) |
| Queue | Parallel calls under a shared in-flight budget (tokens and requests), back-off on 429 and 5xx, a call cap and a hard stop time. | [`budget.py`](nightshift/budget.py), [`client.py`](nightshift/client.py) |
| Remember | A Markdown knowledge base with cross-links; only changed pages are written, nothing is deleted. A ledger line per call. | [`publish.py`](nightshift/publish.py), [`ledger.py`](nightshift/ledger.py) |
| Digest | The morning summary: new pages, contradictions, flagged claims, next questions. | [`digest.py`](nightshift/digest.py) |

More in [docs/architecture.md](docs/architecture.md).
</details>

## Quickstart

**For your own company or project** (Python 3.12, no dependencies):

```bash
python3 -m venv ~/.nightshift && . ~/.nightshift/bin/activate
pip install git+https://github.com/atroposhu/atropos-nightshift
nightshift init my-kb             # five questions, no call
cp -r ~/my-docs/. my-kb/sources/  # your documents
nightshift estimate -c my-kb/nightshift.toml
export SUBQ_API_KEY=...           # from console.subq.ai
nightshift run -c my-kb/nightshift.toml     # spends quota
nightshift digest -c my-kb/nightshift.toml  # next morning
```

`init` writes `brief.md` and `nightshift.toml` (your goals become the first research topics) and creates the
sources folder. `estimate` shows the token sizes before anything is sent. The knowledge base appears in
`my-kb/knowledge/`.

**The demo** (from a clone of this repository): browse its result in
[`examples/eu-sme-rulebook/knowledge/`](examples/eu-sme-rulebook/knowledge/index.md), print its morning digest
without a call (`nightshift digest -c examples/eu-sme-rulebook/nightshift.toml --all`), or run it again with
`nightshift run -c examples/eu-sme-rulebook/nightshift.toml`.

### Let your coding agent set it up

Paste this into Claude Code, Codex or any coding agent:

```text
Read AGENTS.md in github.com/atroposhu/atropos-nightshift and set up Nightshift for my company.
```

The agent follows the recipe in [AGENTS.md](AGENTS.md#set-up-nightshift-for-a-user): it asks you the brief
questions, gathers your sources into one folder, runs `nightshift init` and `nightshift estimate`, shows you the
size, and starts `nightshift run` only after you say yes, because the run spends API quota.

<details>
<summary>All commands</summary>

| Command | What it does | Calls the model |
| :- | :- | :- |
| `nightshift init [folder]` | five questions; writes `brief.md` and `nightshift.toml` (`--yes`: template only) | no |
| `nightshift run -c <config>` | the loop: plan, research, check, remember; then a digest | yes |
| `nightshift digest -c <config>` | what is new, contradicted, flagged, and the next questions | no |
| `nightshift estimate -c <config>` | token sizes of sources, topics and planner memory | no |
| `nightshift publish -c <config>` | rebuild the knowledge base from the run state | no |
| `nightshift verify <answer.md> --corpus <dir>` | check the citations and quotes of any answer | no |
| `nightshift ledger <ledger.jsonl>` | daily token and citation summary | no |
| `nightshift mask <files>` | scan files for secrets and personal data (counts only) | no |
| `nightshift bench prepare/run/score` | the long-context benchmark above | `run` only |
</details>

## The numbers

Before it was a public tool, Nightshift's parts ran inside our team. Every call is in the
ledger ([docs/ledger.md](docs/ledger.md), [`data/ledger-summary.json`](data/ledger-summary.json)):

<!-- numbers:team -->
| Since 7 December 2026 | Our team |
| :- | -: |
| SubQ Savant requests answered | 4,399+ |
| Input tokens read | about 2.22 billion |
| Requests over 1M input tokens | 691+ |
| Largest single request | 3,321,792 tokens |
| `path:line` citations checked by machine | 255,660 |
| ... of which pointed to a real document and line | 230,092 (90.0%) |

From 7 December 2026 to 18 December 2026, 16:00 CET, both accounts together, including our contest runs (the benchmark and demo in this
repository, and a second experiment we built but did not enter). "Answered" counts requests that returned an answer; a few calls are
missing from the ledgers (runs we moved between processes), so these are lower bounds. The longer view from
2 December, day by day: [docs/ledger.md](docs/ledger.md).

The 10.0% of citations that pointed nowhere is exactly why Nightshift checks every citation by machine
and flags what fails, instead of trusting the model.
<!-- /numbers:team -->

One honest line about accounts: our team has two SubQ accounts, the founder's early waitlist account and the
company account, used by the same team; the numbers above are both together. Every call for this contest
(the benchmark and the demo in this repository) ran on the company account only.

## Update, 18 December 2026

We posted this entry on 12 December 2026, 00:26 CET (11 December, Pacific Time), with the numbers of the 23:45 CET
export. Nightshift's parts kept running on our own work after that, so the usage numbers grew. The numbers in
the post stay here, next to the latest export:

| Since 7 December 2026, both accounts | As posted (11 December 2026, 23:45 CET) | 18 December 2026, 16:00 CET |
| :- | -: | -: |
| SubQ Savant requests answered | 1,837+ | 4,399+ |
| Input tokens read | about 1.00 billion | about 2.22 billion |
| Requests over 1M input tokens | 325+ | 691+ |
| Largest single request | 3,321,792 tokens | 3,321,792 tokens |
| Citations that pointed to a real document and line | 91,045 of 100,271 (90.8%) | 230,092 of 255,660 (90.0%) |
| Value at SubQ's list prices | about USD 127 | about USD 283 |
| What we paid | USD 0 (free period, no card on file) | USD 0 (free period and free sign-up credits, no card on file) |

The as-posted export is [`data/ledger-summary.json` at commit `1cc56ce`](https://github.com/atroposhu/atropos-nightshift/blob/1cc56ce/data/ledger-summary.json)
(`window_totals`). The
benchmark and the demo above have not changed.

**How many findings held up.** Finding things is half the job; the other half is whether they are true. These
checks ran on our own private code and documents, not on the public demo:

- A sceptical second Savant pass judged 113 findings from 27 runs: 59 real, 25 wrong, 29 unclear. This is a
  machine verdict; nobody has checked it by hand yet.
- In a review of recent changes on 15 December, 7 of Savant's 15 flags held up when a different model checked
  them against the code (4 of them reproduced with a small test run); 7 stayed unclear and 1 was refuted.
- In a targeted round on 16 and 17 December, we checked the 6 high-severity findings against the code: 3 were
  real problems, 2 described choices we had made on purpose and written down, and 1 no longer applied to the
  current code. Of the other findings, 4 new ones were confirmed, 1 was wrong, and 11 were already known, fixed or
  decided; 24 are still unchecked.

So about half of what Savant flags holds up on inspection. That is why Nightshift runs a sceptical review
call, checks every citation by machine, and leaves every decision to act to a person.

## The demo: the EU SME rulebook

> **Not legal advice.** The knowledge base is a research aid written by a language model from the official
> texts. Only the texts published in the Official Journal of the EU are authentic. Read the cited provision
> before you rely on anything, and ask a lawyer where it matters.

Start here: [the knowledge base](examples/eu-sme-rulebook/knowledge/index.md), the
[brief](examples/eu-sme-rulebook/brief.md) it was written for, and
[the morning digest](examples/eu-sme-rulebook/knowledge/digest/2026-12-11-2317.md).

| The run, 11 December 2026, 19:18 to 23:17 CET | |
| :- | -: |
| Model calls | 40 (0 failed) |
| Input tokens | 20,879,207 |
| Planner requests (the whole knowledge base and all 77 acts, one request each) | 4: 2,938,531 / 2,966,974 / 2,998,940 / 3,033,282 tokens |
| Research tasks, each with a sceptical review | 18 (6 from the brief, 12 the planner chose) |
| Findings whose every quote verified by machine | 228 of 238 (444 of 455 quotes) |
| `path:line` citations pointing to a real document and line | 2,032 of 2,035 |
| Sceptical review verdicts | 236 holds, 1 unclear, 1 wrong |
| Next questions queued for the following night | 4 |

The ten findings with an unverified quote are flagged on their pages and listed in the digest.

**One thing the planner caught.** In one 2.94M-token request over all 77 acts and the run's own reports, the
planner noticed that the 2006 VAT Directive in the corpus still prints a EUR 100,000 threshold for distance
sales per Member State (Article 34(1)(b)), while Directive (EU) 2017/2455 deletes that article (Article 2,
point (4)) and puts one EU-wide EUR 10,000 threshold in its place (new Article 59c(1)(c)); VAT in the Digital
Age, Directive (EU) 2025/516, amends Article 59c again from 1 January 2027 (Article 2, point (4), and
Article 6(2)). Neither text alone gives the current rule. We checked both quotes and every article number
against the texts by hand ([round 1](examples/eu-sme-rulebook/knowledge/planner/round-1.md)).

**And one thing it corrected by itself.** A first-round report said the Data Act's small-enterprise exemption
probably covers the company's connected scale; its sceptical review marked that unclear, because Article 7(1)
withdraws the exemption from an enterprise that is "subcontracted to manufacture or design" a product, and the
company uses a contract factory. The next planner round turned the doubt into a research task of its own. That
task read the article together with Recital 41 and concluded that the proviso is about a small company that
*is* a subcontractor, not one that *hires* one, so the exemption stands
([the resulting page](examples/eu-sme-rulebook/knowledge/research/data-act-exemption-subcontracting.md)). Nobody
asked for that task: the loop found its own open question and closed it.

The acts come from the Publications Office of the EU and are reused under Commission Decision 2011/833/EU
(© European Union, https://eur-lex.europa.eu); sources, fetcher and reuse conditions:
[`examples/eu-sme-rulebook/README.md`](examples/eu-sme-rulebook/README.md).

## Honest limits

- **A checked quote is not a checked reading.** The machine proves that a cited line exists and that the quote
  is verbatim. Whether the line means what the report says is judged by the sceptical review, which is another
  Savant call, not an independent model or a person, and it is lenient: in the demo it upheld 236 of 238
  findings. The planner, which compares reports with each other, caught more. Treat every page as a
  well-sourced draft.
- **The memory has a ceiling.** The planner's request is limited by Savant's 4M-token window. When the sources
  plus the knowledge base no longer fit, the planner gets an inventory of the sources instead of their full
  text, and its page says so. On the demo it never had to.
- **The benchmark is synthetic.** The 30 contradictions are planted and their subjects are invented; real
  contradictions are subtler. Each arm ran once, so the numbers carry no error bars. The design, the list and
  its hash were committed before the first call ([docs/benchmark.md](docs/benchmark.md)).
- **Your documents leave your machine.** Every request goes to SubQ's API; read their terms on retention
  before you send anything confidential. The masker catches keys, tokens and structured personal data
  (e-mail, IBAN, card and phone numbers) by pattern; it does not catch names or free-text details.
- **Large requests take time and quota.** A 3M-token request takes 6 to 8 minutes, and SubQ limits each account to
  5M input tokens and 10 requests in flight. Nightshift queues around both limits, but a run is measured in
  hours.
- **Token sizes are estimates** from a bytes-per-token ratio (5.16 on the demo corpus, measured). Measure yours
  with one small call before a long run.

<details>
<summary>Repository map</summary>

| Path | What |
| :- | :- |
| [`nightshift/`](nightshift/) | the package (standard library only) |
| [`tests/`](tests/) | fast tests with a fake SubQ transport (`python -m pytest -q`) |
| [`examples/eu-sme-rulebook/`](examples/eu-sme-rulebook/) | demo corpus, config, benchmark, run state and knowledge base |
| [`docs/architecture.md`](docs/architecture.md) | how the loop, the limits and the state work |
| [`docs/benchmark.md`](docs/benchmark.md) | the pre-registered benchmark and its results |
| [`docs/ledger.md`](docs/ledger.md) | our team's Savant usage, day by day |
| [`AGENTS.md`](AGENTS.md) | instructions for coding agents |
</details>

## Built by Atropos

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/atropos-logo-white.svg">
    <img src="docs/img/atropos-logo-black.svg" alt="Atropos" width="140">
  </picture>
</p>

Atropos builds an AI back office for small and medium-sized companies in Europe: it reads what comes in, does
the work, and waits for a person to approve what goes out. Nightshift is the self-feeding research loop we
built to grow a knowledge base that knows our own company, and then made general. MIT licensed, see [LICENSE](LICENSE); the EU legal texts in the example corpus are not covered by it, see
[NOTICE](NOTICE).

SubQ and SubQ Savant are names of Subquadratic Inc., used here only to describe what the project runs on. This
project is not affiliated with or endorsed by Subquadratic.
