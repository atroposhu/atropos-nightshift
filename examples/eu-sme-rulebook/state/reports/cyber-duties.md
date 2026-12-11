# Cybersecurity duties for a 14-person app-and-device company

## 1. What you are under these rules

You are a **manufacturer**, not an importer or distributor, of the scale and the app: a manufacturer is anyone who "develops or manufactures products with digital elements or has products with digital elements designed, developed or manufactured, and markets them under its name or trademark, whether for payment, monetisation or free of charge" (`cyber-resilience-act.txt:344`). Your contract factory is not the manufacturer because it does not market the product under its own name. An importer is only someone established in the Union who places a product from a manufacturer established outside the Union on the market (`cyber-resilience-act.txt:350`), and a distributor is a supply-chain actor who does not change the product (`cyber-resilience-act.txt:352`).

Because the scale has Bluetooth, it is also **radio equipment** ("an electrical or electronic product, which intentionally emits and/or receives radio waves for the purpose of radio communication", `radio-equipment.txt:181`), so the Radio Equipment Directive applies to the scale in parallel with the Cyber Resilience Act.

## 2. NIS2: you are almost certainly out of scope

NIS2 applies to entities in its Annex I or II sectors that "qualify as medium-sized enterprises under Article 2 of the Annex to Recommendation 2003/361/EC, or exceed the ceilings for medium-sized enterprises" (`nis2.txt:327`). A medium-sized enterprise employs fewer than 250 persons with turnover up to EUR 50 million or a balance sheet up to EUR 43 million (`sme-definition.txt:64`). With 14 staff and EUR 2.1 million turnover you are a **small enterprise** (`sme-definition.txt:65`), well below the cap, so NIS2's main obligations do not reach you.

There are size-blind exceptions (`nis2.txt:329`), for example trust service providers (`nis2.txt:335`), DNS service providers and TLD registries, and entities identified as critical under the Critical Entities Resilience Directive (`nis2.txt:352`). Selling a scale and an app does not put you in any of those categories. A Member State could still catch you if you were the sole provider of a service essential to critical activities or if disruption of your service could significantly affect public safety (`nis2.txt:339-345`) - unlikely for a kitchen scale.

**Practical point.** Even out of scope, your in-scope customers (retailers, platforms, industrial buyers) must manage supply-chain risk, including "security-related aspects concerning the relationships between each entity and its direct suppliers or service providers" (`nis2.txt:861`). Expect contractual security questions from them, which is a commercial rather than a legal obligation.

## 3. Cyber Resilience Act: in scope, no size threshold

The CRA applies to "products with digital elements made available on the market, the intended purpose or reasonably foreseeable use of which includes a direct or indirect logical or physical data connection to a device or network" (`cyber-resilience-act.txt:297`). There is **no SME carve-out**: a 14-person company is subject to the same essential requirements as a large one, with only procedural reliefs (see section 6).

Timetable:

- General obligations apply from **11 December 2027** (`cyber-resilience-act.txt:1140`).
- **Article 14 reporting** applies from **11 September 2026** - the earliest hard deadline you face (`cyber-resilience-act.txt:1141`).
- The Commission's implementing act giving the technical description of product categories is due by **11 December 2025** (`cyber-resilience-act.txt:448`).

Products placed on the market before 11 December 2027 are only caught if substantially modified afterwards, but the Article 14 reporting obligations apply to them regardless (`cyber-resilience-act.txt:1131-1132`).

## 4. CRA reporting: deadlines, recipients, content

Recipients: "simultaneously to the CSIRT designated as coordinator ... and to ENISA", through the single reporting platform (`cyber-resilience-act.txt:534`; `cyber-resilience-act.txt:568`). You file with the CSIRT of the Member State where your main establishment is, i.e. Hungary for you (`cyber-resilience-act.txt:568-569`).

| Trigger | Deadline | Content |
|---|---|---|
| Actively exploited vulnerability | early warning within **24 h** | Member States where the product is available (`cyber-resilience-act.txt:537`) |
| | vulnerability notification within **72 h** | product, nature of exploit and vulnerability, corrective/mitigating measures, sensitivity (`cyber-resilience-act.txt:539`) |
| | final report within **14 days** of a fix being available | severity and impact, malicious actor if known, details of the update (`cyber-resilience-act.txt:541-547`) |
| Severe incident | early warning **24 h** (`cyber-resilience-act.txt:551`) | suspected malicious cause, Member States affected |
| | incident notification **72 h** (`cyber-resilience-act.txt:553`) | nature, initial assessment, mitigation |
| | final report within **one month** of the incident notification (`cyber-resilience-act.txt:555`) | description, root cause, measures |

"Actively exploited" means reliable evidence that a malicious actor exploited the flaw (`cyber-resilience-act.txt:402`); you must also inform affected users (`cyber-resilience-act.txt:580`).

## 5. CRA product duties that matter for the app and the scale

- **Support period**: at least **five years** unless the expected use time is shorter, and you must publish its end date at the time of purchase (`cyber-resilience-act.txt:506`; `cyber-resilience-act.txt:524`). Security updates must stay available for a minimum of 10 years or the rest of the support period, whichever is longer (`cyber-resilience-act.txt:510`).
- **Third-party components** (your AI model, any open-source library): you must exercise due diligence (`cyber-resilience-act.txt:501`) and vulnerability handling covers the product "in their entirety, including to all integrated components" (`cyber-resilience-act.txt:88`).
- **Vulnerability handling**: SBOM, coordinated disclosure policy, updates without delay, separate from feature updates where feasible (`cyber-resilience-act.txt:1229-1243`).
- **Conformity assessment**: the kitchen scale is not obviously one of the Annex III categories, so self-assessment (module A) is the default (`cyber-resilience-act.txt:202`); class I/II products need a notified body unless standards are applied (`cyber-resilience-act.txt:763`).
- **Remote data processing** by you (e.g. a backend you run for the app) is part of the product (`cyber-resilience-act.txt:322-323`); a cloud host that is not part of your product's functionality is not (`cyber-resilience-act.txt:44`).

## 6. Product liability: software is a product from 9 December 2026

The new Product Liability Directive applies to products placed on the market after **9 December 2026** (`product-liability.txt:157`). "Product" includes software (`product-liability.txt:174`), and a developer of software is treated as a manufacturer (`product-liability.txt:200`).

- Defectiveness is judged against the safety you are entitled to expect, taking into account "relevant product safety requirements, including safety-relevant cybersecurity requirements" (`product-liability.txt:274`).
- You cannot escape liability merely because the defect appeared later, where it is due to software within your control, including "a lack of software updates or upgrades necessary to maintain safety" (`product-liability.txt:348-354`).
- Courts may presume defectiveness where you fail to disclose evidence, where the product does not comply with mandatory safety requirements, or where there is an obvious malfunction (`product-liability.txt:318-323`).
- The claim expires **10 years** after placing on the market, or **25 years** for latent personal injury (`product-liability.txt:389-394`).
- If you are a micro or small software enterprise, you may contractually waive recourse by the integrating manufacturer, but never liability to the injured person (`product-liability.txt:364`; `product-liability.txt:376`).

## 7. Where the size thresholds and exemptions differ

| Act | Threshold | Effect on you |
|---|---|---|
| NIS2 | Medium-sized or above (`nis2.txt:327`) | Out of scope at 14 staff / EUR 2.1 M |
| CRA | None - applies to all manufacturers (`cyber-resilience-act.txt:297`) | Fully in scope |
| CRA reliefs | Micro and small enterprises | Simplified technical documentation (`cyber-resilience-act.txt:794`); no fines for missing the 24-hour deadline (`cyber-resilience-act.txt:1088`) |
| CRA fines | Up to EUR 15 M or 2.5 % of turnover (`cyber-resilience-act.txt:1072`) | Exceeding your whole turnover by far |
| PLD | None; software is a product (`product-liability.txt:174`) | Fully in scope; special recourse waiver for micro/small software manufacturers (`product-liability.txt:364`) |

Note that SME status must be assessed together with partner and linked enterprises (`sme-definition.txt:103-105`), which the CRA expressly recalls (`cyber-resilience-act.txt:30`). You are a small enterprise, not a microenterprise, because a microenterprise has fewer than 10 persons (`sme-definition.txt:66`).

## 8. Deadlines you could miss unnoticed

1. **11 September 2026** - CRA reporting, 24 h / 72 h / 14 days clocks start here (`cyber-resilience-act.txt:1141`).
2. **9 December 2026** - PLD applies to new products; keep evidence of updates you supplied (`product-liability.txt:157`).
3. **11 December 2027** - full CRA compliance, CE marking, technical file (`cyber-resilience-act.txt:1140`).
4. End of support date shown at purchase must be accurate for at least 5 years (`cyber-resilience-act.txt:506`).

## 9. What this corpus does not cover

The AI Act is not among the documents, so I cannot say from these texts whether the recipe assistant makes you a "provider" or a "deployer". The CRA does contain an interplay rule for high-risk AI systems (`cyber-resilience-act.txt:483-491`). Likewise, VAT and ViDA are not in the corpus and are not addressed here.

```json
{"findings": [
{"id": "F1", "claim": "NIS2 uses a size-cap: only medium-sized or larger entities in the listed sectors are in scope, so a 14-person, EUR 2.1 million company is normally out.", "severity": "medium", "evidence": [{"location": "nis2.txt:327", "quote": "This Directive applies to public or private entities of a type referred to in Annex I or II which qualify as medium-sized enterprises under Article 2 of the Annex to Recommendation 2003/361/EC, or exceed the ceilings for medium-sized enterprises provided for in paragraph 1 of that Article"}, {"location": "sme-definition.txt:64", "quote": "The category of micro, small and medium-sized enterprises (SMEs) is made up of enterprises which employ fewer than 250 persons and which have an annual turnover not exceeding EUR 50 million, and/or an annual balance sheet total not exceeding EUR 43 million."}]},
{"id": "F2", "claim": "Certain entities are in NIS2 scope regardless of size (trust service providers, DNS providers, TLD registries, critical entities), which is the only route by which a small company like this could be caught.", "severity": "low", "evidence": [{"location": "nis2.txt:329", "quote": "Regardless of their size, this Directive also applies to entities of a type referred to in Annex I or II, where:"}, {"location": "nis2.txt:335", "quote": "trust service providers;"}]},
{"id": "F3", "claim": "The CRA has no SME threshold: any manufacturer placing a connectable product on the market is in scope, including a 14-person company.", "severity": "high", "evidence": [{"location": "cyber-resilience-act.txt:297", "quote": "This Regulation applies to products with digital elements made available on the market, the intended purpose or reasonably foreseeable use of which includes a direct or indirect logical or physical data connection to a device or network."}]},
{"id": "F4", "claim": "The company is the CRA manufacturer of the scale and app because it markets them under its own name, even though an EU-external contract factory builds the scale.", "severity": "high", "evidence": [{"location": "cyber-resilience-act.txt:344", "quote": "‘manufacturer’ means a natural or legal person who develops or manufactures products with digital elements or has products with digital elements designed, developed or manufactured, and markets them under its name or trademark, whether for payment, monetisation or free of charge;"}]},
{"id": "F5", "claim": "CRA reporting starts on 11 September 2026, more than a year before the general application date of 11 December 2027.", "severity": "high", "evidence": [{"location": "cyber-resilience-act.txt:1141", "quote": "However, Article 14 shall apply from 11 September 2026 and Chapter IV (Articles 35 to 51) shall apply from 11 June 2026."}]},
{"id": "F6", "claim": "An actively exploited vulnerability must be notified simultaneously to the coordinating CSIRT and ENISA via the single reporting platform, within 24 hours for the early warning, 72 hours for the notification and 14 days after a fix for the final report.", "severity": "high", "evidence": [{"location": "cyber-resilience-act.txt:534", "quote": "A manufacturer shall notify any actively exploited vulnerability contained in the product with digital elements that it becomes aware of simultaneously to the CSIRT designated as coordinator, in accordance with paragraph 7 of this Article, and to ENISA."}, {"location": "cyber-resilience-act.txt:537", "quote": "an early warning notification of an actively exploited vulnerability, without undue delay and in any event within 24 hours of the manufacturer becoming aware of it"}, {"location": "cyber-resilience-act.txt:541", "quote": "a final report, no later than 14 days after a corrective or mitigating measure is available"}]},
{"id": "F7", "claim": "Severe incidents follow a parallel clock: 24-hour early warning, 72-hour incident notification and a final report within one month.", "severity": "medium", "evidence": [{"location": "cyber-resilience-act.txt:551", "quote": "an early warning notification of a severe incident having an impact on the security of the product with digital elements, without undue delay and in any event within 24 hours of the manufacturer becoming aware of it"}, {"location": "cyber-resilience-act.txt:555", "quote": "a final report, within one month after the submission of the incident notification under point (b)"}]},
{"id": "F8", "claim": "The support period must be at least five years and its end date must be disclosed at purchase, so under-promising support is a compliance risk.", "severity": "medium", "evidence": [{"location": "cyber-resilience-act.txt:506", "quote": "Without prejudice to the second subparagraph, the support period shall be at least five years. Where the product with digital elements is expected to be in use for less than five years, the support period shall correspond to the expected use time."}, {"location": "cyber-resilience-act.txt:524", "quote": "the end date of the support period referred to in paragraph 8, including at least the month and the year, is clearly and understandably specified at the time of purchase"}]},
{"id": "F9", "claim": "As a small enterprise the company gets a simplified technical documentation route and is shielded from fines for missing the 24-hour deadline, but it is not exempted from the substantive obligations.", "severity": "medium", "evidence": [{"location": "cyber-resilience-act.txt:794", "quote": "Microenterprises and small enterprises may provide all elements of the technical documentation specified in Annex VII by using a simplified format."}, {"location": "cyber-resilience-act.txt:1088", "quote": "manufacturers that qualify as microenterprises or small enterprises with regard to any failure to meet the deadline referred to in Article 14(2), point (a), or Article 14(4), point (a);"}]},
{"id": "F10", "claim": "From 9 December 2026 software is a product under the Product Liability Directive, and a software developer counts as a manufacturer.", "severity": "high", "evidence": [{"location": "product-liability.txt:157", "quote": "This Directive shall apply to products placed on the market or put into service after 9 December 2026."}, {"location": "product-liability.txt:174", "quote": "‘product’ means all movables, even if integrated into, or inter-connected with, another movable or an immovable; it includes electricity, digital manufacturing files, raw materials and software;"}]},
{"id": "F11", "claim": "Cybersecurity shortcomings feed directly into defectiveness, and a failure to supply security updates needed to keep the product safe cannot be used as an exemption.", "severity": "high", "evidence": [{"location": "product-liability.txt:274", "quote": "relevant product safety requirements, including safety-relevant cybersecurity requirements;"}, {"location": "product-liability.txt:354", "quote": "a lack of software updates or upgrades necessary to maintain safety;"}]},
{"id": "F12", "claim": "The scale is also radio equipment because it transmits by Bluetooth, so the Radio Equipment Directive applies alongside the CRA.", "severity": "medium", "evidence": [{"location": "radio-equipment.txt:181", "quote": "‘radio equipment’ means an electrical or electronic product, which intentionally emits and/or receives radio waves for the purpose of radio communication and/or radiodetermination"}]}
]}
```
