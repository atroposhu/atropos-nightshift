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

To re-score the committed answers without calling the model, run `prepare` and then `score`: `prepare`
rebuilds the planted corpus deterministically, and `score` checks every quote against it (without it, `score`
stops and says so).

---

## Results

Run on 2026-12-11, 19:12 to 20:10 CET, company account, 34 calls, 7,474,768 input tokens
([ledger](../examples/eu-sme-rulebook/bench/run/ledger.jsonl), answers in
[`bench/run/answers/`](../examples/eu-sme-rulebook/bench/run/answers/), scores in
[`results.json`](../examples/eu-sme-rulebook/bench/run/results.json)). The list's SHA-256 matches the commit made
before the run.

![Planted contradictions found by distance](img/recall.svg)

| Arm | Calls | Input tokens per call | Found (of 30) | 0.1M | 1M | 2.4M | Other reports | Quotes verified |
| :- | -: | :- | -: | -: | -: | -: | -: | -: |
| **A** whole corpus, one request | 1 | 2,888,856 | **27** | 10 | 10 | 7 | 0 | 55 / 56 |
| B 128k windows | 22 | 115k to 150k | 2 | 2 | 0 | 0 | 7 | 21 / 22 |
| C retrieval, 128k | 10 | 152k to 162k | 0 | 0 | 0 | 0 | 15 | 31 / 31 |
| O retrieval told the subjects (reference) | 1 | 114,032 | 24 | 7 | 10 | 7 | 0 | 48 / 48 |

**Gate: passed.** A found 27, B found 2 and C found 0, so A is more than twice both.

What the numbers say:

- **One request found 27 of 30, with nothing else reported.** Its only call took 7.4 minutes (6.7 minutes to the
  first token). All 28 of its reports were planted pairs (27 complete, 1 with one half right), and 55 of its
  56 quotes were verbatim.
- **Recall drops at the far end, but only there.** A found every pair 0.1M and 1M tokens apart, and 7 of 10 at
  2.4M. The three it missed (P25, P27, P29) are all in the far bucket.
- **Windows cannot see what is not in the window.** B found exactly the two pairs whose halves happened to
  share a window. At 1M and 2.4M tokens apart, no window holds both halves, and no reading strategy inside a
  window can change that. A model with a 1M-token window is in the same position for the 2.4M bucket: it
  cannot hold both halves in one request at all.
- **Retrieval without the answer retrieves the wrong things.** C packed the most similar cross-document
  passages, and in EU law those are the clauses every act repeats. It reported 15 "contradictions", none of
  them planted: mostly different periods in different acts (60 days here, three months there), which the task
  says are not contradictions.
- **Retrieval with the answer works, and still came second.** O, which was told the 30 subjects, found 24. That
  is the honest limit of the claim: if you already know what to look for, search works. The planner's job is
  to find what nobody knew to look for.
- **The windows were a little larger than 128k.** Window sizes were estimated at 5.0 bytes per token; the
  measured input was 115k to 150k tokens for B and 152k to 162k for C. That gave B and C slightly more context
  than registered, not less.
- **"Other reports" are not judged as false.** Some of B's and C's other reports point at real textual
  inconsistencies in EU law (for example a recital that says "at least" where the article says "more than"),
  which is a nice side result, but none was part of the test.

Single run per arm, n = 30, synthetic subjects: see the limits in the README.
