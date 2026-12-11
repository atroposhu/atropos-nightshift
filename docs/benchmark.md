# The long-context benchmark (`nightshift bench`)

The claim we want to test: **a planner that reads the whole memory in one request finds things that a
short-context model with retrieval cannot.** This page fixes the test before it runs. Results are added
below the line, never above it.

## Design (registered before the run)

**Corpus.** The EU SME rulebook: 77 EU acts in English, 97,971 lines, about 2.7M tokens
(5.16 bytes per token, measured on this corpus with one calibration call of 125,090 input tokens).

**Planted contradictions.** Claude wrote 30 pairs of statements about fictional subjects that do not
exist in EU law (a "European register of SME compliance helpdesks", a "VAT cash-accounting passport", and so
on), so no arm can answer from memory of the real law. Each pair states two incompatible facts about the same
subject, in different words, in two different documents. Placement is mechanical
([`make_spec.py`](../examples/eu-sme-rulebook/bench/make_spec.py)): each half is inserted as a new line after
a unique body line; ten pairs per distance bucket, measured in tokens between the halves:

| Bucket | Distance between the halves |
| :- | :- |
| 0.1M | about 100,000 tokens |
| 1M | about 1,000,000 tokens |
| 2.4M | about 2,400,000 tokens (close to the full corpus length) |

The list: [`planted.json`](../examples/eu-sme-rulebook/bench/planted.json),
SHA-256 `b4fadc2d1d9fa43edd1a5be2388ee653604c6462ad3f2a91eb7e1f3ca93429f5`
([`FINGERPRINT`](../examples/eu-sme-rulebook/bench/FINGERPRINT)). It was committed before the first
benchmark call.

**Three arms, one model, one question.** SubQ Savant 1.4, reasoning effort `high`, the same system prompt
and the same task text ([`arms.py`](../nightshift/bench/arms.py), `TASK`). Only the context differs:

| Arm | Context | Calls |
| :- | :- | -: |
| **A** | the whole corpus in one request | 1 |
| **B** | consecutive windows of at most 128k tokens, each sent alone; findings are pooled | 22 |
| **C** | retrieval: BM25 over 600-token passages; for every passage its most similar passages in other documents; the highest-scoring cross-document pairs packed side by side into 128k contexts | 10 |
| O (reference, not in the gate) | retrieval that is *told* the 30 subjects: the top BM25 passages for each subject, in one 128k context | 1 |

C is the retrieval set-up that gives retrieval its best chance without knowing the answers: a contradiction
is a pair of similar passages, so it retrieves similar passages in pairs. O shows what retrieval can do when
someone already knows what to look for.

**Scoring** ([`score.py`](../nightshift/bench/score.py)). A planted pair counts as found when one reported
contradiction cites both halves (each within two lines). Citing one half only does not count. Everything
else an arm reports is counted as "other reports" (these may be real tensions in the law or mistakes; they are
listed, not judged). Every quote is checked by machine against the corpus.

**Gate.** If arm A does not find at least twice as many pairs as B and as C, we do not make the claim.

**What the arms can see** (computed before any call, [`coverage.json`](../examples/eu-sme-rulebook/bench/run/coverage.json)):
how many pairs have both halves inside one of the arm's contexts. A sees all 30 by construction.

| Bucket | B: both halves in one window | C: both halves in one context | O: both halves in one context |
| :- | -: | -: | -: |
| 0.1M | 2 of 10 | 0 of 10 | 7 of 10 |
| 1M | 0 of 10 | 0 of 10 | 10 of 10 |
| 2.4M | 0 of 10 | 0 of 10 | 7 of 10 |

So B and C are capped by what their contexts contain, and A is capped only by the model. We registered C
knowing that it brings no pair together on this corpus: the most similar cross-document passages in EU law are
the standard clauses every act repeats (committee procedure, delegated acts, entry into force), and they fill
the retrieval budget. That is the honest failure mode of similarity retrieval here, and O is reported next to it
so the reader sees the other side: retrieval works when you already know what to ask. The question the
run answers is whether Savant actually uses what is in a 2.7M-token request.

## Reproduce

```bash
python examples/eu-sme-rulebook/bench/make_spec.py      # writes planted.json (deterministic)
nightshift bench prepare --spec examples/eu-sme-rulebook/bench/planted.json \
    --corpus examples/eu-sme-rulebook/corpus --out examples/eu-sme-rulebook/bench/run
nightshift bench run --out examples/eu-sme-rulebook/bench/run -c examples/eu-sme-rulebook/nightshift.toml --arms A,B,C,O
nightshift bench score --out examples/eu-sme-rulebook/bench/run
```

---

## Results

Not run yet.
