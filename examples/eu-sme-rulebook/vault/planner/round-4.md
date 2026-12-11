---
type: planner
round: 4
model: subq-savant-1.4
---

# Planner, round 4

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

The planner read **3,033,282 tokens in one request**: the complete source corpus and every report and review written so far (113 documents).

## Planner note

#### Note

**Contradictions.** The run's outputs disagree in four places. (1) `ai-in-an-sme` says the SME thresholds are not in the corpus and micro status cannot be confirmed, while `size-class-and-exemptions` applies `sme-definition.txt` and concludes "small, not micro". (2) `small-employer` says the corpus has no AI Act, VAT/ViDA, GDPR or product-safety text, yet `vat-and-einvoicing`, `ai-in-an-sme` and `selling-products` quote exactly those documents. Those scope statements were true of each task's subset but are false of the knowledge base as a whole and could mislead a reader. (3) `waste-and-chemicals-epr` describes the WEEE authorised representative as available "where allowed", but for a distance seller Article 17(2) makes it mandatory. (4) `hard-deadlines-2025-2030` presents several packaging duties as fixed to 1 January 2030, while the Regulation makes the recyclability and empty-space dates depend on later acts ("whichever is the latest").

**Gaps.** The sustainability-reporting cluster (CSRD, CSDDD, Taxonomy) appears in the corpus but in no report, although "which rules apply" is the brief's first question. Customer-side cloud-switching rights under the Data Act are only mentioned in passing. The Radio Equipment Directive is said to apply, but its concrete duties (common charger, frequency-band information) are not examined. And the AI assistant's data-protection side (legal basis, processor terms with the model provider, DPIA) is only sketched.

**Tasks.** The four tasks below answer those gaps in order of usefulness to the brief: sustainability scope, AI/customer data, cloud switching rights, and radio/charger duties.

## Contradictions it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
|  | One report says the SME Recommendation's thresholds are not in the corpus and that micro/small status cannot be confirmed, while another report applies those thresholds and concludes that Kettle & Fern is a small enterprise, not a microenterprise. | [ai-in-an-sme](../research/ai-in-an-sme.md) (`reports/ai-in-an-sme.md:72`)<br>[size-class-and-exemptions](../research/size-class-and-exemptions.md) (`reports/size-class-and-exemptions.md:13`)<br>[`sme-definition.txt:66`](../../corpus/sme-definition.txt#L66) | verified |
|  | One report states that the corpus contains no AI Act, VAT/ViDA, GDPR or product-safety text, while other reports quote the AI Act, ViDA and the General Product Safety Regulation from the same corpus. | [small-employer](../research/small-employer.md) (`reports/small-employer.md:50`)<br>[vat-and-einvoicing](../research/vat-and-einvoicing.md) (`reports/vat-and-einvoicing.md:43`)<br>[ai-in-an-sme](../research/ai-in-an-sme.md) (`reports/ai-in-an-sme.md:12`)<br>[selling-products](../research/selling-products.md) (`reports/selling-products.md:7`) | verified |
|  | The waste/EPR report treats the WEEE authorised representative as optional where national law allows it, but the WEEE Directive makes it mandatory for a producer established in one Member State who sells by distance communication into another Member State where it is not established. | [waste-and-chemicals-epr](../research/waste-and-chemicals-epr.md) (`reports/waste-and-chemicals-epr.md:26`)<br>[`weee.txt:313`](../../corpus/weee.txt#L313) | verified |
|  | The deadlines report presents four packaging duties as all landing on 1 January 2030, but the Packaging Regulation makes the recyclability grade and the empty-space ratio apply from that date only or later, depending on the entry into force of delegated or implementing acts. | [hard-deadlines-2025-2030](../research/hard-deadlines-2025-2030.md) (`reports/hard-deadlines-2025-2030.md:73`)<br>[`packaging.txt:629`](../../corpus/packaging.txt#L629)<br>[`packaging.txt:990`](../../corpus/packaging.txt#L990) | verified |

Quotes verified: 12 of 12.

## Gaps it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
|  | No report examines whether the sustainability-reporting and due-diligence cluster (CSRD, CSDDD, Taxonomy) applies to Kettle & Fern, even though the brief's first question is which EU rules apply and these are among the heaviest in the corpus. | [`csrd.txt:55`](../../corpus/csrd.txt#L55)<br>[`csddd.txt:234`](../../corpus/csddd.txt#L234)<br>[`taxonomy.txt:150`](../../corpus/taxonomy.txt#L150) | verified |
|  | The customer side of the Data Act's cloud-switching rules (contract terms, portability, the end of switching charges) has not been examined in any report beyond a passing mention. | [`data-act.txt:775`](../../corpus/data-act.txt#L775)<br>[`data-act.txt:833`](../../corpus/data-act.txt#L833) | verified |
|  | The Radio Equipment Directive is said to apply to the Bluetooth scale, but its concrete product and information duties (common charger, frequency bands, power, CE marking) are not examined in any report. | [`radio-equipment.txt:243`](../../corpus/radio-equipment.txt#L243)<br>[`radio-equipment.txt:305`](../../corpus/radio-equipment.txt#L305)<br>[`radio-equipment.txt:307`](../../corpus/radio-equipment.txt#L307) | verified |
|  | The AI recipe assistant's data-protection duties (legal basis, transparency, processor terms with the model provider, DPIA, third-country transfers) are only sketched, mainly in general GDPR sections of other reports. | [`gdpr.txt:949`](../../corpus/gdpr.txt#L949)<br>[`gdpr.txt:842`](../../corpus/gdpr.txt#L842) | verified |

Quotes verified: 10 of 10.

## Tasks it queued

- [Do CSRD, CSDDD and the Taxonomy Regulation apply to a 14-person company?](../research/sustainability-reporting-scope.md): The brief asks first which EU rules apply; no report has examined this cluster, and a clear non-applicability answer is as useful as a duty.
- [Customer data in the AI recipe assistant](../research/ai-assistant-data-protection.md): The brief names the AI assistant and the US cloud host; existing reports only sketch the data-protection side.
- [Your rights as a customer of the US cloud host](../research/cloud-switching-and-contract-rights.md): The brief names the US cloud host and no report has examined the customer-side Data Act rights.
- [Radio Equipment Directive duties for the Bluetooth scale](../research/radio-equipment-and-charger-duties.md): The scale is radio equipment, but its RED duties are unexamined; the common charger is a concrete, near-term design point.
