# Demo: the EU SME rulebook

> **Not legal advice.** This folder is a research aid built by a language model from the official texts. Only
> the texts published in the Official Journal of the European Union are authentic. Do not rely on the knowledge base
> without reading the cited provisions yourself and, where it matters, a lawyer.

## The corpus

77 EU acts in English that a small or medium-sized company runs into: data protection and ePrivacy, the AI
Act, the Digital Services and Data Acts, NIS2 and the Cyber Resilience Act, the VAT Directive and VAT in the
Digital Age (ViDA), e-invoicing, consumer law, product safety and sustainability rules, employment directives,
company law. 97,971 lines, about 2.7M tokens. The list with CELEX numbers is in [`sources.toml`](sources.toml).

Each act is fetched in English from the Publications Office of the European Union by its CELEX number:
`https://publications.europa.eu/resource/celex/<CELEX>` with `Accept: application/xhtml+xml` and
`Accept-Language: eng` ([`fetch.py`](fetch.py)). We use this route because the EUR-Lex HTML pages answer
automated requests with a bot challenge. The XHTML is turned into plain text, one block per line; the only
changes are collapsed whitespace and the em dash written as a spaced hyphen. `corpus/MANIFEST.sha256` holds the
hash of every file.

## Reuse conditions

The texts are reused under **Commission Decision 2011/833/EU of 12 December 2011 on the reuse of Commission
documents** (OJ L 330, 14.12.2011, p. 39; CELEX `32011D0833`, fetched through the same route and read on
2026-12-11). Its Article 4 makes documents available for reuse "for commercial or non-commercial purposes",
"without charge" and "without the need to make an individual application"; Article 6(2) allows the conditions
to include "the obligation for the reuser to acknowledge the source of the documents" and "the non-liability of
the Commission for any consequence stemming from the reuse". Accordingly:

- Source: © European Union, https://eur-lex.europa.eu, via the Publications Office of the European Union.
- The texts here are converted to plain text and are not the authentic versions.
- Neither the Commission nor the Publications Office is responsible for this project or its use of the texts.

## Run it

```bash
nightshift estimate -c examples/eu-sme-rulebook/nightshift.toml   # sizes, no call
nightshift run      -c examples/eu-sme-rulebook/nightshift.toml   # needs SUBQ_API_KEY
```

The result is in [`knowledge/`](knowledge/index.md) (browse the Markdown on GitHub, or open the folder in Obsidian) and the raw
run in [`state/`](state/). The benchmark lives in [`bench/`](bench/); see [docs/benchmark.md](../../docs/benchmark.md).
