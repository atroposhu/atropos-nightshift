---
type: planner
round: 1
model: subq-savant-1.4
---

# Planner, round 1

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

The planner read **2,938,531 tokens in one request**: the complete source corpus and every report and review written so far (89 documents).

## Planner note

#### Planning note

The knowledge base now contains all six reports and all the source texts together, which exposes three kinds of disagreement.

**Contradictions.** The clearest one is about size: two reports say the corpus does not reproduce the SME thresholds, while a third report cites them from `sme-definition.txt` and classifies the company as a small enterprise. A second one concerns the Data Act carve-out for small enterprises, which the brief's contract-factory fact may defeat. The corpus itself also contains two different distance-selling thresholds (the 2006 VAT Directive's EUR 100 000 and the 2017 e-commerce package's EUR 10 000), and one report's statement that no 2028-2030 duty exists is contradicted by other reports built on the same knowledge base.

**Gaps.** The biggest unexamined areas for a company that sells an electrical appliance through a web shop are the European Accessibility Act (a hard deadline that has already passed), WEEE and RoHS (producer take-back and substance limits), the Union Customs Code (the scale is imported from a non-EU factory), and the geo-blocking/price-indication/contract-term rules for selling in nine Member States.

**Task order.** I put the two "already in force, nobody looked" topics first, then the size-classification question that the brief explicitly asks about, then customs.

## Contradictions it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
| 1 | ai-in-an-sme.md and selling-products.md say the corpus does not reproduce the thresholds of Recommendation 2003/361/EC and therefore cannot classify a 14-person, EUR 2.1 million company, while cyber-duties.md uses that same Recommendation from the corpus to conclude that it is a small enterprise and not a microenterprise. | [`sme-definition.txt:64`](../../corpus/sme-definition.txt#L64)<br>[`sme-definition.txt:66`](../../corpus/sme-definition.txt#L66) | verified |
| 2 | online-shop-data.md concluded that the Data Act Chapter II access duties likely do not apply to the scale because a small enterprise designed it, but the statutory carve-out also fails where that enterprise is subcontracted to manufacture or design the connected product, and the brief says a contract factory manufactures it; ai-in-an-sme.md correctly calls the outcome fact-dependent. | [`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified |
| 3 | Two source texts in the corpus give different thresholds for keeping intra-Community distance sales taxed in the supplier's Member State: the 2006 VAT Directive says EUR 100 000, while the 2017 e-commerce amending directive inserted Article 59c with EUR 10 000. Both are in the corpus, and a reader of the VAT Directive alone would apply the outdated figure. | [`vat-directive.txt:862`](../../corpus/vat-directive.txt#L862)<br>[`ecommerce-vat-package.txt:157`](../../corpus/ecommerce-vat-package.txt#L157) | verified |
| 4 | Section 8 of online-shop-data.md states that its documents contain no obligation of the company starting in 2028, 2029 or 2030, but other reports in the same knowledge base show 2030 duties: e-invoicing and digital reporting from 1 July 2030, and packaging recyclability, minimisation and recycled content from 1 January 2030. | [`vida-directive.txt:710`](../../corpus/vida-directive.txt#L710)<br>[`packaging.txt:632`](../../corpus/packaging.txt#L632) | verified |

Quotes verified: 7 of 7.

## Gaps it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
| 1 | No report examines the European Accessibility Act, although the web shop is an e-commerce service and the exemption for service providers is limited to microenterprises (fewer than 10 persons, EUR 2 million), which a 14-person company does not meet. | [`accessibility-act.txt:405`](../../corpus/accessibility-act.txt#L405)<br>[`accessibility-act.txt:342`](../../corpus/accessibility-act.txt#L342) | verified |
| 2 | No report covers WEEE or RoHS, although the scale is electrical equipment: WEEE sets a 65 % collection target and producer registration and financing, and RoHS bans the substances in Annex II from new EEE. | [`weee.txt:203`](../../corpus/weee.txt#L203)<br>[`rohs.txt:170`](../../corpus/rohs.txt#L170) | verified |
| 3 | No report uses the Union Customs Code, although the scale is manufactured outside the EU and must be placed under release for free circulation on import into Hungary. | [`customs-code.txt:2499`](../../corpus/customs-code.txt#L2499) | verified |
| 4 | No report covers geo-blocking, price indication or unfair contract terms for the web shop, although it sells in nine Member States: geo-blocking forbids residence-based blocking, and both the selling price and the unit price must be shown. | [`geo-blocking.txt:155`](../../corpus/geo-blocking.txt#L155)<br>[`price-indication.txt:59`](../../corpus/price-indication.txt#L59) | verified |
| 5 | No report covers the Trade Secrets Directive, although the recipe data and prompts behind the AI assistant could be commercially confidential know-how, and the AI Act and Data Act reports rely on trade-secret carve-outs without explaining them. | [`trade-secrets.txt:125`](../../corpus/trade-secrets.txt#L125) | verified |

Quotes verified: 8 of 8.

## Tasks it queued

- [Accessibility duties for the web shop, app and scale](../research/accessibility-for-shop-and-app.md): The EAA is in force and no report mentions it; the web shop and app are the types of service it targets, and the company is above the 10-person micro threshold.
- [WEEE, RoHS and producer responsibility for the scale](../research/waste-and-chemicals-epr.md): Selling-products covers batteries and packaging but not WEEE or RoHS, both directly applicable to an electrical appliance sold in the EU.
- [Which size class applies, and which exemptions follow](../research/size-class-and-exemptions.md): Resolves the contradiction about whether the SME thresholds are in the corpus and answers the brief's question on exemptions directly.
- [Customs and import VAT when the scale comes from outside the EU](../research/importing-from-the-factory.md): Answers the practical side of the brief's importer/manufacturer open question and no report has used the Union Customs Code.
