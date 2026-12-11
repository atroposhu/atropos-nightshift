---
type: research
origin: planner round 2
model: subq-savant-1.4
sources:
  - data-act.txt
  - sme-definition.txt
---

# Does the contract factory remove the Data Act small-enterprise exemption?

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** Where our small enterprise has a non-EU contract factory manufacture the connected scale, does that mean we are 'subcontracted to manufacture or design a connected product' under Article 7(1), so that the Chapter II data-access exemption is lost?

**Why the planner asked.** The online-shop report says the exemption likely applies and its review says the position is unclear because of the contract factory; the answer changes what data the scale and app must make available from 12 September 2026.

Queued by [planner round 2](../planner/round-2.md).

## Report

### Does the contract factory remove the Data Act small-enterprise exemption?

#### 1. Short answer

On the documents in this corpus, **no**: the "subcontracted" proviso in Article 7(1) is written for the enterprise that *takes* manufacturing work from someone else, not for the enterprise that *hires* a contract factory (data-act.txt:507, data-act.txt:103).

Two other things can still defeat the exemption, and neither is about the factory's location: having a partner or linked enterprise that is not itself a micro or small enterprise (data-act.txt:507), and the fact that the exemption only covers Chapter II (data-act.txt:507, data-act.txt:280).

#### 2. What Article 7(1) actually exempts

- Article 7(1): "The obligations of this Chapter shall not apply to data generated through the use of connected products manufactured or designed or related services provided by a microenterprise or a small enterprise, provided that that enterprise does not have a partner enterprise or a linked enterprise … that does not qualify as a microenterprise or a small enterprise and where the microenterprise and small enterprise is not subcontracted to manufacture or design a connected product or to provide a related service" (data-act.txt:507).
- It is a Chapter II exemption only ("this Chapter") (data-act.txt:507). Chapter II covers data "concerning the performance, use and environment of connected products and related services", excluding content (data-act.txt:280).
- A second paragraph extends the same treatment, transitionally, to enterprises newly qualifying as medium-sized (data-act.txt:508).

#### 3. Why the direction of the subcontract matters

- The proviso is passive: "where the microenterprise and small enterprise **is** not subcontracted to manufacture or design a connected product" (data-act.txt:507).
- Recital 41 explains the rationale: "In such situations, the enterprise which has subcontracted the manufacturing or design to a microenterprise or a small enterprise is able to compensate the subcontractor appropriately." (data-act.txt:103).
- In that sentence, the "subcontractor" is the micro/small enterprise, and the enterprise doing the subcontracting is the principal (data-act.txt:103). Kettle & Fern is the principal: it designs the scale and has a factory build it (data-act.txt:507).
- The opposite fact pattern would be different: if you built scales for another brand to sell, you would be the subcontracted manufacturer and the proviso could bite (data-act.txt:507).
- Caveat: a recital is an interpretive aid, not the operative rule, and "subcontracted" is not among the defined terms in Article 2 (data-act.txt:316-402, data-act.txt:507).

#### 4. Your size category: small, not micro

- Small enterprise: fewer than 50 persons and annual turnover and/or balance sheet total not exceeding EUR 10 million (sme-definition.txt:65).
- Microenterprise: fewer than 10 persons and annual turnover and/or balance sheet total not exceeding EUR 2 million (sme-definition.txt:66).
- With 14 people you fail the micro headcount limb, and your EUR 2.1 million turnover is above the EUR 2 million figure, although the financial test is turnover *and/or* balance sheet (sme-definition.txt:66, sme-definition.txt:64).
- Headcount is measured in annual work units, not raw bodies (sme-definition.txt:94), and the figures come from the latest approved accounting period (sme-definition.txt:89).
- Status only changes if a ceiling is exceeded over two consecutive accounting periods (sme-definition.txt:90).
- The Data Act uses these same definitions by reference (data-act.txt:366, data-act.txt:368).

#### 5. The condition that could still cost you the exemption: partner or linked enterprises

- The exemption is conditional on having no partner or linked enterprise that is not itself a micro or small enterprise (data-act.txt:507).
- "Partner" means a 25 % or more holding of capital or voting rights (sme-definition.txt:70).
- "Linked" covers majority voting rights, board control, or dominant influence under a contract, among other things (sme-definition.txt:77-79).
- A normal arm's-length contract manufacturer is neither; then, as an autonomous enterprise, your size is measured only on your own accounts (sme-definition.txt:102).
- If it were a partner, its data would be aggregated proportionally; if linked, 100 % (sme-definition.txt:104, sme-definition.txt:105).
- Worth checking: the "dominant influence … pursuant to a contract" limb could in theory catch an unusually controlling manufacturing agreement (sme-definition.txt:79).

#### 6. Does the factory's non-EU location matter?

- Article 7(1) says nothing about where the factory, or you, are established (data-act.txt:507).
- The Regulation applies to manufacturers placing connected products on the Union market "irrespective of the place of establishment" (data-act.txt:293).
- "Placing on the market" is the first making available of the product on the Union market (data-act.txt:360).
- The legal-representative duty is for entities **not** established in the Union (data-act.txt:1018); you are registered in Hungary, so it is not your issue.

#### 7. What the exemption does not cover

- Chapters III to VII survive the Chapter II exemption (data-act.txt:507, data-act.txt:282-290).
- For example, Chapter IV on unfair terms applies to business-to-business contracts regardless of your size: a term "unilaterally imposed by an enterprise on another enterprise, shall not be binding on the latter enterprise if it is unfair" (data-act.txt:284, data-act.txt:595).
- Chapter II user rights cannot be excluded by contract to the user's detriment (data-act.txt:509).
- Recital 41 adds that a small enterprise may still be subject as data holder where it is not the manufacturer or a related service provider (data-act.txt:103).
- If the companion app is a related service, its data also fall in Chapter II and the same exemption (data-act.txt:328, data-act.txt:507); if it is not, Chapter II's own scope already leaves it out (data-act.txt:280).

#### 8. Dates worth diarising

- **12 September 2025**: general application (data-act.txt:1148); Chapter IV for contracts concluded after that date (data-act.txt:1151); Member States' deadline to notify penalties (data-act.txt:1037) and the Commission's deadline for model contractual terms (data-act.txt:1055).
- **12 September 2026**: the Article 3(1) design duty applies to products placed on the market after that date (data-act.txt:1149) - though Article 7(1) exempts small manufacturers from Chapter II obligations, which include the design obligations (data-act.txt:507, data-act.txt:103).
- **12 January 2027**: switching charges may no longer be imposed; reduced charges are allowed from 11 January 2024 until then (data-act.txt:833, data-act.txt:834).
- **12 September 2027**: Chapter IV reaches certain older contracts (data-act.txt:1152).
- **12 September 2028**: Commission evaluation (data-act.txt:1115).

#### 9. Limits of this answer

- The corpus contains only the Data Act and the SME Recommendation. It has no GPSR, CRA, Product Liability Directive, AI Act, VAT/ViDA or employment text, so those parts of the brief cannot be answered from it.
- The Data Act does not define "manufacturer" (data-act.txt:316-402), so it does not settle your importer/manufacturer/distributor question.
- No decision or case law on "subcontracted" is in the corpus; the reading above rests on Recital 41 (data-act.txt:103).

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | Article 7(1) exempts micro and small enterprises from Chapter II obligations for connected products they manufacture or design, but only if they have no non-SME partner or linked enterprise and are not subcontracted to manufacture or design. | [`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified | holds |
| F2 | Recital 41 shows the 'subcontracted' proviso targets the SME that performs manufacturing for a principal, not the SME that hires a contract factory; the principal is the one said to compensate the subcontractor. | [`data-act.txt:103`](../../corpus/data-act.txt#L103) | verified | holds |
| F3 | The exemption can still be lost through the partner/linked-enterprise condition; a mere supplier is neither, but control or dominant-influence terms in the manufacturing contract could change that. | [`data-act.txt:507`](../../corpus/data-act.txt#L507)<br>[`sme-definition.txt:70`](../../corpus/sme-definition.txt#L70)<br>[`sme-definition.txt:79`](../../corpus/sme-definition.txt#L79) | verified | holds |
| F4 | Kettle & Fern is a small enterprise, not a microenterprise: 14 staff exceed the micro headcount limb of fewer than 10 persons, and EUR 2.1 million turnover exceeds the EUR 2 million figure (the financial test being turnover and/or balance sheet). | [`sme-definition.txt:65`](../../corpus/sme-definition.txt#L65)<br>[`sme-definition.txt:66`](../../corpus/sme-definition.txt#L66) | verified | holds |
| F5 | If the contract factory is not a partner or linked enterprise, only Kettle & Fern's own accounts count for size; partner data would be aggregated proportionally and linked data at 100 %. | [`sme-definition.txt:102`](../../corpus/sme-definition.txt#L102)<br>[`sme-definition.txt:104`](../../corpus/sme-definition.txt#L104)<br>[`sme-definition.txt:105`](../../corpus/sme-definition.txt#L105) | verified | holds |
| F6 | The non-EU location of the contract factory is not a factor in Article 7(1); the Regulation applies to manufacturers irrespective of establishment, and the legal-representative duty concerns entities not established in the Union. | [`data-act.txt:293`](../../corpus/data-act.txt#L293)<br>[`data-act.txt:1018`](../../corpus/data-act.txt#L1018) | verified | holds |
| F7 | Because Kettle & Fern designs the scale, it satisfies the 'manufactured or designed' limb even though another company physically builds it. | [`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified | holds |
| F8 | The exemption covers only Chapter II; Chapters III to VII (statutory sharing, unfair terms, public-sector exceptional need, switching, international access) still apply. | [`data-act.txt:282`](../../corpus/data-act.txt#L282)<br>[`data-act.txt:286`](../../corpus/data-act.txt#L286)<br>[`data-act.txt:288`](../../corpus/data-act.txt#L288) | verified | holds |
| F9 | Recital 41 warns that a small enterprise may still be subject to the Regulation as a data holder where it is not the manufacturer of the connected product or a related service provider. | [`data-act.txt:103`](../../corpus/data-act.txt#L103) | verified | holds |
| F10 | The conclusion rests on an explanatory recital: 'subcontracted' is not defined in Article 2, and the operative wording alone is ambiguous. | [`data-act.txt:316`](../../corpus/data-act.txt#L316)<br>[`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified | holds |
| F11 | Key dates: 12 September 2025 general application and new Chapter IV contracts; 12 September 2026 for the Article 3(1) design duty; no switching charges from 12 January 2027. | [`data-act.txt:1148`](../../corpus/data-act.txt#L1148)<br>[`data-act.txt:1149`](../../corpus/data-act.txt#L1149)<br>[`data-act.txt:833`](../../corpus/data-act.txt#L833) | verified | holds |
| F12 | If the companion app is a related service, its data fall in Chapter II and are covered by the same small-enterprise exemption. | [`data-act.txt:328`](../../corpus/data-act.txt#L328)<br>[`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified | holds |
| F13 | Growth in headcount or turnover does not immediately change your size category; the ceilings must be exceeded over two consecutive accounting periods. | [`sme-definition.txt:90`](../../corpus/sme-definition.txt#L90) | verified | holds |

Quotes verified: 25 of 25.

Citations in the text: 56 of 56 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Summary

All 13 findings survive checking against the cited lines. None is contradicted by the corpus: each quote is verbatim and each inference is supported by the provision or recital it cites. Two are worth flagging as interpretive rather than mechanical: F2 rests on Recital 41 (a recital, not the operative rule), and F12 is a conditional whose antecedent - whether the companion app is a "related service" - depends on facts the corpus does not contain. F8 is correct in substance but slightly overbroad: Chapters III–VII each have their own scope, so "still apply" means "are not displaced by Article 7(1)", not "apply to every company".

The report also leaves out several provisions that matter to Kettle & Fern: the temporal scope rules for Chapters III and IV, the SME-specific compensation rules, the public-body ownership rule in the SME definition, and the staff-headcount composition rules.
