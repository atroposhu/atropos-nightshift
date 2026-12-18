# The ledger: what our team ran on SubQ Savant

Every model call we make is one JSON line: time, role, input, cached and output tokens, latency, and how many
of the answer's `path:line` citations point to a real document and line. No prompt, no answer, no path leaves
the machine in the ledger. `nightshift ledger <ledger.jsonl>` prints the daily table below for any run.

## Our team, since 2 December 2026

Before Nightshift was a public tool, its parts ran inside our team since 2 December 2026, among other things for
code sweeps of our own repositories, reviews of our documents, research on public sources, and an unattended
research queue that planned its own next tasks. These are the numbers of all our Savant calls since then, from
[`data/ledger-summary.json`](../data/ledger-summary.json).

One honest line about accounts: our team has two SubQ accounts, the founder's early waitlist account and the
company account, used by the same team; the numbers are both together, and every call for this contest (the
benchmark and the demo in this repository) ran on the company account only.

<!-- numbers:ledger -->
Export time: 2026-12-18T16:00:58+01:00. The totals are both accounts together and include the contest runs
(this benchmark and demo, and a second experiment we built but did not enter); a few calls are missing from the ledgers, so the counts are lower bounds.

| Window | Requests answered | Failed | Input tokens | Output tokens | Over 1M | Over 3M | Median input | Model hours | Citations valid / total | List price |
| :- | -: | -: | -: | -: | -: | -: | -: | -: | -: | -: |
| Since 2 December 2026 | 4,427 | 29 | 2,232,506,733 | 134,749,483 | 693 | 34 | 135,844 | 577.5 | 230,201 / 255,769 | USD 284.17 |
| Since 7 December 2026 | 4,399 | 29 | 2,222,277,486 | 134,496,798 | 691 | 34 | 135,844 | 575.4 | 230,092 / 255,660 | USD 283.44 |

"Requests answered" counts requests that returned an answer ("Failed" ended with an error; a few more were cut
off without one and are in neither column). "Over 1M" counts answered requests with more than a million input
tokens. "Citations" counts every answer, including the failed ones that still reported citations.
"Model hours" is the summed wall-clock time of the calls; calls ran in parallel. A citation is "valid" when
the cited document and line exist; whether the cited line supports the claim is checked separately (quotes)
and by the sceptical review. List price: SubQ's published Savant rates, USD 0.10 per million input tokens,
0.01 per million cached input tokens, 0.50 per million output tokens. The input-token count already contains the
cached tokens, so the price is (input minus cached) at 0.10, plus cached at 0.01, plus output at 0.50.

## Day by day

| Day | Requests answered | Input tokens | Output tokens | Max input | Calls over 1M | Model hours | Citations (valid / total) |
| :- | -: | -: | -: | -: | -: | -: | -: |
| 2026-12-02 | 11 | 1,123,957 | 5,218 | 164,052 | 0 | 0.1 | 15 / 15 |
| 2026-12-03 | 13 | 7,192,183 | 147,645 | 1,197,396 | 2 | 1.9 | 62 / 62 |
| 2026-12-04 | 4 | 1,913,107 | 99,822 | 675,052 | 0 | 0.1 | 32 / 32 |
| 2026-12-07 | 154 | 117,199,543 | 4,774,233 | 3,321,792 | 42 | 25.2 | 5,279 / 5,893 |
| 2026-12-08 | 252 | 155,415,950 | 6,927,252 | 3,321,559 | 53 | 37.2 | 16,457 / 17,584 |
| 2026-12-09 | 408 | 188,014,868 | 12,117,977 | 2,913,594 | 49 | 64.4 | 23,824 / 26,403 |
| 2026-12-10 | 408 | 246,487,859 | 13,121,700 | 3,210,164 | 86 | 63.3 | 21,047 / 23,494 |
| 2026-12-11 | 642 | 302,242,655 | 19,875,148 | 3,033,282 | 97 | 75.2 | 25,289 / 27,842 |
| 2026-12-12 | 942 | 355,959,757 | 28,521,093 | 3,112,395 | 99 | 107.6 | 47,315 / 53,202 |
| 2026-12-13 | 836 | 360,104,004 | 27,368,559 | 2,946,950 | 98 | 105.5 | 51,210 / 56,761 |
| 2026-12-14 | 410 | 199,586,672 | 9,756,771 | 2,940,689 | 72 | 37.3 | 17,025 / 18,422 |
| 2026-12-15 | 18 | 8,076,364 | 620,851 | 1,154,870 | 4 | 2.7 | 747 / 755 |
| 2026-12-16 | 18 | 18,078,368 | 671,361 | 3,310,405 | 6 | 3.7 | 921 / 1,232 |
| 2026-12-17 | 311 | 271,111,446 | 10,741,853 | 3,198,888 | 85 | 53.3 | 20,978 / 24,072 |
<!-- /numbers:ledger -->

## The contest runs

The contest runs are included in the totals above; their own ledgers are here. The benchmark ledger is [`examples/eu-sme-rulebook/bench/run/ledger.jsonl`](../examples/eu-sme-rulebook/bench/run/ledger.jsonl),
the demo ledger is [`examples/eu-sme-rulebook/state/ledger.jsonl`](../examples/eu-sme-rulebook/state/ledger.jsonl).
Their summaries are in [benchmark.md](benchmark.md) and in the vault index.
