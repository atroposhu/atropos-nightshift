# The ledger: what our team ran on SubQ Savant

Every model call we make is one JSON line: time, role, input, cached and output tokens, latency, and how many
of the answer's `path:line` citations point to a real document and line. No prompt, no answer, no path leaves
the machine in the ledger. `nightshift ledger <ledger.jsonl>` prints the daily table below for any run.

## Our team, since 2 December 2026

Before Nightshift was a public tool, its parts ran inside our team for ten days, among other things for
code sweeps of our own repositories, reviews of our documents, research on public sources, and an unattended
research queue that planned its own next tasks. These are the numbers of all our Savant calls since then, from
[`data/ledger-summary.json`](../data/ledger-summary.json).

One honest line about accounts: our team has two SubQ accounts, the founder's early waitlist account and the
company account, used by the same team; the numbers are both together, and every call for this contest (the
benchmark and the demo in this repository) ran on the company account only.

<!-- numbers:ledger -->
Export time: 2026-12-11T23:28:20+01:00. The totals are both accounts together and include the contest runs
(this benchmark and demo, and our second entry); a few calls are missing from the ledgers, so the counts are lower bounds.

| | Calls | Input tokens | Output tokens | Calls over 1M | Calls over 3M | Median input | Model hours | Citations valid / total | List price |
| :- | -: | -: | -: | -: | -: | -: | -: | -: | -: |
| Since 2 December | 1,865 | 1,007,694,658 | 55,303,407 | 327 | 13 | 150,159 | 262.0 | 90,652 / 99,743 | USD 127.01 |
| Since 7 December 2026 | 1,830 | 997,465,411 | 55,050,722 | 325 | 13 | 150,159 | 259.9 | 90,543 / 99,634 | USD 126.28 |

"Model hours" is the summed wall-clock time of the calls; calls ran in parallel. A citation is "valid" when
the cited document and line exist; whether the cited line supports the claim is checked separately (quotes)
and by the sceptical review. List price: SubQ's published Savant rates, USD 0.10 per million input tokens,
0.01 per million cached input tokens, 0.50 per million output tokens.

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
| 2026-12-11 | 587 | 290,347,191 | 18,109,560 | 3,033,282 | 95 | 69.7 | 23,936 / 26,260 |
<!-- /numbers:ledger -->

## The contest runs

The contest runs are included in the totals above; their own ledgers are here. The benchmark ledger is [`examples/eu-sme-rulebook/bench/run/ledger.jsonl`](../examples/eu-sme-rulebook/bench/run/ledger.jsonl),
the demo ledger is [`examples/eu-sme-rulebook/state/ledger.jsonl`](../examples/eu-sme-rulebook/state/ledger.jsonl).
Their summaries are in [benchmark.md](benchmark.md) and in the vault index.
