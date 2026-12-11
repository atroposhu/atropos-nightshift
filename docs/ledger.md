# The ledger: what our team ran on SubQ Savant

Every model call we make is one JSON line: time, role, input, cached and output tokens, latency, and how many
of the answer's `path:line` citations point to a real document and line. No prompt, no answer, no path leaves
the machine in the ledger. `nightshift ledger <ledger.jsonl>` prints the daily table below for any run.

## Our team, 2 to 11 December 2026

Before Nightshift was a public tool, its parts ran inside our team for ten days, among other things for
code sweeps of our own repositories, reviews of our documents, research on public sources, and an unattended
research queue that planned its own next tasks. These are the numbers of all our Savant calls in that time, from
[`data/ledger-summary.json`](../data/ledger-summary.json) (export time: 2026-12-11T23:02:04+01:00).

One honest line about accounts: our team has two SubQ accounts, the founder's early waitlist account and the
company account, and the same team used both; the totals below are the two together. Every call made for this
contest (the benchmark and the demo run in this repository) ran on the company account only.

| Account | Calls | Input tokens | Output tokens | Calls over 1M | Calls over 3M | Median input | Model hours | Citations valid / total |
| :- | -: | -: | -: | -: | -: | -: | -: | -: |
| both, together | 1,680 | 960,685,815 | 50,014,653 | 319 | 12 | 191,634 | 243.9 | 88,166 / 97,168 |
| company | 990 | 622,942,148 | 33,462,185 | 205 | 11 | 321,751 | 164.7 | 54,497 / 60,178 |
| founder's early account | 690 | 337,743,667 | 16,552,468 | 114 | 1 | 99,095 | 79.3 | 33,669 / 36,990 |

"Model hours" is the summed wall-clock time of the calls; calls ran in parallel. A citation is "valid" when
the cited document and line exist; whether the cited line supports the claim is checked separately (quotes)
and by the sceptical review.

## Day by day

| Day | Calls | Input tokens | Output tokens | Max input | Calls over 1M | Model hours | Citations (valid / total) |
| :- | -: | -: | -: | -: | -: | -: | -: |
| 2026-12-02 | 13 | 1,123,957 | 5,218 | 164,052 | 0 | 0.1 | 15 / 15 |
| 2026-12-03 | 18 | 7,192,183 | 147,645 | 1,197,396 | 2 | 1.9 | 62 / 62 |
| 2026-12-04 | 4 | 1,913,107 | 99,822 | 675,052 | 0 | 0.1 | 32 / 32 |
| 2026-12-07 | 169 | 117,199,543 | 4,774,233 | 3,321,792 | 42 | 25.2 | 5,279 / 5,893 |
| 2026-12-08 | 254 | 155,415,950 | 6,927,252 | 3,321,559 | 53 | 37.2 | 16,457 / 17,584 |
| 2026-12-09 | 410 | 188,014,868 | 12,117,977 | 2,913,594 | 49 | 64.4 | 23,824 / 26,403 |
| 2026-12-10 | 410 | 246,487,859 | 13,121,700 | 3,210,164 | 86 | 63.3 | 21,047 / 23,494 |
| 2026-12-11 | 402 | 243,338,348 | 12,820,806 | 3,008,224 | 87 | 51.6 | 21,450 / 23,685 |

## The contest runs

These numbers do not include the contest runs below, which have their own ledgers. The benchmark ledger is [`examples/eu-sme-rulebook/bench/run/ledger.jsonl`](../examples/eu-sme-rulebook/bench/run/ledger.jsonl),
the demo ledger is [`examples/eu-sme-rulebook/state/ledger.jsonl`](../examples/eu-sme-rulebook/state/ledger.jsonl).
Their summaries are in [benchmark.md](benchmark.md) and in the vault index.
