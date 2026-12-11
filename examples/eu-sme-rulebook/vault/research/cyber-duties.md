---
type: research
origin: seed
model: subq-savant-1.4
sources:
  - cyber-resilience-act.txt
  - eidas2.txt
  - nis2.txt
  - product-liability.txt
  - radio-equipment.txt
  - sme-definition.txt
---

# Cybersecurity duties of a small software supplier

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** The company in the brief sells an app and a connected kitchen scale in the EU. When is it in scope of NIS2 and
of the Cyber Resilience Act, what do the reporting obligations require (deadlines, recipients, content), how
does product liability change for software, and where do the size thresholds and exemptions differ between
the acts?

## Report

### Cybersecurity duties for a 14-person app-and-device company

#### 1. What you are under these rules

You are a **manufacturer**, not an importer or distributor, of the scale and the app: a manufacturer is anyone who "develops or manufactures products with digital elements or has products with digital elements designed, developed or manufactured, and markets them under its name or trademark, whether for payment, monetisation or free of charge" (`cyber-resilience-act.txt:344`). Your contract factory is not the manufacturer because it does not market the product under its own name. An importer is only someone established in the Union who places a product from a manufacturer established outside the Union on the market (`cyber-resilience-act.txt:350`), and a distributor is a supply-chain actor who does not change the product (`cyber-resilience-act.txt:352`).

Because the scale has Bluetooth, it is also **radio equipment** ("an electrical or electronic product, which intentionally emits and/or receives radio waves for the purpose of radio communication", `radio-equipment.txt:181`), so the Radio Equipment Directive applies to the scale in parallel with the Cyber Resilience Act.

#### 2. NIS2: you are almost certainly out of scope

NIS2 applies to entities in its Annex I or II sectors that "qualify as medium-sized enterprises under Article 2 of the Annex to Recommendation 2003/361/EC, or exceed the ceilings for medium-sized enterprises" (`nis2.txt:327`). A medium-sized enterprise employs fewer than 250 persons with turnover up to EUR 50 million or a balance sheet up to EUR 43 million (`sme-definition.txt:64`). With 14 staff and EUR 2.1 million turnover you are a **small enterprise** (`sme-definition.txt:65`), well below the cap, so NIS2's main obligations do not reach you.

There are size-blind exceptions (`nis2.txt:329`), for example trust service providers (`nis2.txt:335`), DNS service providers and TLD registries, and entities identified as critical under the Critical Entities Resilience Directive (`nis2.txt:352`). Selling a scale and an app does not put you in any of those categories. A Member State could still catch you if you were the sole provider of a service essential to critical activities or if disruption of your service could significantly affect public safety (`nis2.txt:339-345`) - unlikely for a kitchen scale.

**Practical point.** Even out of scope, your in-scope customers (retailers, platforms, industrial buyers) must manage supply-chain risk, including "security-related aspects concerning the relationships between each entity and its direct suppliers or service providers" (`nis2.txt:861`). Expect contractual security questions from them, which is a commercial rather than a legal obligation.

#### 3. Cyber Resilience Act: in scope, no size threshold

The CRA applies to "products with digital elements made available on the market, the intended purpose or reasonably foreseeable use of which includes a direct or indirect logical or physical data connection to a device or network" (`cyber-resilience-act.txt:297`). There is **no SME carve-out**: a 14-person company is subject to the same essential requirements as a large one, with only procedural reliefs (see section 6).

Timetable:

- General obligations apply from **11 December 2027** (`cyber-resilience-act.txt:1140`).
- **Article 14 reporting** applies from **11 September 2026** - the earliest hard deadline you face (`cyber-resilience-act.txt:1141`).
- The Commission's implementing act giving the technical description of product categories is due by **11 December 2025** (`cyber-resilience-act.txt:448`).

Products placed on the market before 11 December 2027 are only caught if substantially modified afterwards, but the Article 14 reporting obligations apply to them regardless (`cyber-resilience-act.txt:1131-1132`).

#### 4. CRA reporting: deadlines, recipients, content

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

#### 5. CRA product duties that matter for the app and the scale

- **Support period**: at least **five years** unless the expected use time is shorter, and you must publish its end date at the time of purchase (`cyber-resilience-act.txt:506`; `cyber-resilience-act.txt:524`). Security updates must stay available for a minimum of 10 years or the rest of the support period, whichever is longer (`cyber-resilience-act.txt:510`).
- **Third-party components** (your AI model, any open-source library): you must exercise due diligence (`cyber-resilience-act.txt:501`) and vulnerability handling covers the product "in their entirety, including to all integrated components" (`cyber-resilience-act.txt:88`).
- **Vulnerability handling**: SBOM, coordinated disclosure policy, updates without delay, separate from feature updates where feasible (`cyber-resilience-act.txt:1229-1243`).
- **Conformity assessment**: the kitchen scale is not obviously one of the Annex III categories, so self-assessment (module A) is the default (`cyber-resilience-act.txt:202`); class I/II products need a notified body unless standards are applied (`cyber-resilience-act.txt:763`).
- **Remote data processing** by you (e.g. a backend you run for the app) is part of the product (`cyber-resilience-act.txt:322-323`); a cloud host that is not part of your product's functionality is not (`cyber-resilience-act.txt:44`).

#### 6. Product liability: software is a product from 9 December 2026

The new Product Liability Directive applies to products placed on the market after **9 December 2026** (`product-liability.txt:157`). "Product" includes software (`product-liability.txt:174`), and a developer of software is treated as a manufacturer (`product-liability.txt:200`).

- Defectiveness is judged against the safety you are entitled to expect, taking into account "relevant product safety requirements, including safety-relevant cybersecurity requirements" (`product-liability.txt:274`).
- You cannot escape liability merely because the defect appeared later, where it is due to software within your control, including "a lack of software updates or upgrades necessary to maintain safety" (`product-liability.txt:348-354`).
- Courts may presume defectiveness where you fail to disclose evidence, where the product does not comply with mandatory safety requirements, or where there is an obvious malfunction (`product-liability.txt:318-323`).
- The claim expires **10 years** after placing on the market, or **25 years** for latent personal injury (`product-liability.txt:389-394`).
- If you are a micro or small software enterprise, you may contractually waive recourse by the integrating manufacturer, but never liability to the injured person (`product-liability.txt:364`; `product-liability.txt:376`).

#### 7. Where the size thresholds and exemptions differ

| Act | Threshold | Effect on you |
|---|---|---|
| NIS2 | Medium-sized or above (`nis2.txt:327`) | Out of scope at 14 staff / EUR 2.1 M |
| CRA | None - applies to all manufacturers (`cyber-resilience-act.txt:297`) | Fully in scope |
| CRA reliefs | Micro and small enterprises | Simplified technical documentation (`cyber-resilience-act.txt:794`); no fines for missing the 24-hour deadline (`cyber-resilience-act.txt:1088`) |
| CRA fines | Up to EUR 15 M or 2.5 % of turnover (`cyber-resilience-act.txt:1072`) | Exceeding your whole turnover by far |
| PLD | None; software is a product (`product-liability.txt:174`) | Fully in scope; special recourse waiver for micro/small software manufacturers (`product-liability.txt:364`) |

Note that SME status must be assessed together with partner and linked enterprises (`sme-definition.txt:103-105`), which the CRA expressly recalls (`cyber-resilience-act.txt:30`). You are a small enterprise, not a microenterprise, because a microenterprise has fewer than 10 persons (`sme-definition.txt:66`).

#### 8. Deadlines you could miss unnoticed

1. **11 September 2026** - CRA reporting, 24 h / 72 h / 14 days clocks start here (`cyber-resilience-act.txt:1141`).
2. **9 December 2026** - PLD applies to new products; keep evidence of updates you supplied (`product-liability.txt:157`).
3. **11 December 2027** - full CRA compliance, CE marking, technical file (`cyber-resilience-act.txt:1140`).
4. End of support date shown at purchase must be accurate for at least 5 years (`cyber-resilience-act.txt:506`).

#### 9. What this corpus does not cover

The AI Act is not among the documents, so I cannot say from these texts whether the recipe assistant makes you a "provider" or a "deployer". The CRA does contain an interplay rule for high-risk AI systems (`cyber-resilience-act.txt:483-491`). Likewise, VAT and ViDA are not in the corpus and are not addressed here.

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | NIS2 uses a size-cap: only medium-sized or larger entities in the listed sectors are in scope, so a 14-person, EUR 2.1 million company is normally out. | [`nis2.txt:327`](../../corpus/nis2.txt#L327)<br>[`sme-definition.txt:64`](../../corpus/sme-definition.txt#L64) | verified | holds |
| F2 | Certain entities are in NIS2 scope regardless of size (trust service providers, DNS providers, TLD registries, critical entities), which is the only route by which a small company like this could be caught. | [`nis2.txt:329`](../../corpus/nis2.txt#L329)<br>[`nis2.txt:335`](../../corpus/nis2.txt#L335) | verified | holds |
| F3 | The CRA has no SME threshold: any manufacturer placing a connectable product on the market is in scope, including a 14-person company. | [`cyber-resilience-act.txt:297`](../../corpus/cyber-resilience-act.txt#L297) | verified | holds |
| F4 | The company is the CRA manufacturer of the scale and app because it markets them under its own name, even though an EU-external contract factory builds the scale. | [`cyber-resilience-act.txt:344`](../../corpus/cyber-resilience-act.txt#L344) | verified | holds |
| F5 | CRA reporting starts on 11 September 2026, more than a year before the general application date of 11 December 2027. | [`cyber-resilience-act.txt:1141`](../../corpus/cyber-resilience-act.txt#L1141) | verified | holds |
| F6 | An actively exploited vulnerability must be notified simultaneously to the coordinating CSIRT and ENISA via the single reporting platform, within 24 hours for the early warning, 72 hours for the notification and 14 days after a fix for the final report. | [`cyber-resilience-act.txt:534`](../../corpus/cyber-resilience-act.txt#L534)<br>[`cyber-resilience-act.txt:537`](../../corpus/cyber-resilience-act.txt#L537)<br>[`cyber-resilience-act.txt:541`](../../corpus/cyber-resilience-act.txt#L541) | verified | holds |
| F7 | Severe incidents follow a parallel clock: 24-hour early warning, 72-hour incident notification and a final report within one month. | [`cyber-resilience-act.txt:551`](../../corpus/cyber-resilience-act.txt#L551)<br>[`cyber-resilience-act.txt:555`](../../corpus/cyber-resilience-act.txt#L555) | verified | holds |
| F8 | The support period must be at least five years and its end date must be disclosed at purchase, so under-promising support is a compliance risk. | [`cyber-resilience-act.txt:506`](../../corpus/cyber-resilience-act.txt#L506)<br>[`cyber-resilience-act.txt:524`](../../corpus/cyber-resilience-act.txt#L524) | verified | holds |
| F9 | As a small enterprise the company gets a simplified technical documentation route and is shielded from fines for missing the 24-hour deadline, but it is not exempted from the substantive obligations. | [`cyber-resilience-act.txt:794`](../../corpus/cyber-resilience-act.txt#L794)<br>[`cyber-resilience-act.txt:1088`](../../corpus/cyber-resilience-act.txt#L1088) | verified | holds |
| F10 | From 9 December 2026 software is a product under the Product Liability Directive, and a software developer counts as a manufacturer. | [`product-liability.txt:157`](../../corpus/product-liability.txt#L157)<br>[`product-liability.txt:174`](../../corpus/product-liability.txt#L174) | verified | holds |
| F11 | Cybersecurity shortcomings feed directly into defectiveness, and a failure to supply security updates needed to keep the product safe cannot be used as an exemption. | [`product-liability.txt:274`](../../corpus/product-liability.txt#L274)<br>[`product-liability.txt:354`](../../corpus/product-liability.txt#L354) | verified | holds |
| F12 | The scale is also radio equipment because it transmits by Bluetooth, so the Radio Equipment Directive applies alongside the CRA. | [`radio-equipment.txt:181`](../../corpus/radio-equipment.txt#L181) | verified | holds |

Quotes verified: 21 of 21.

Citations in the text: 56 of 56 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review summary

The report is accurate on the whole: all twelve findings are supported by the lines they cite, and the quotes I spot-checked are verbatim. The one imprecision is F2's phrase "the only route": NIS2 also catches small entities through Article 2(2)(b)–(f) (sole provider, significant impact on public safety, systemic risk, specific importance, public administration), which the report does mention later in its prose.

The bigger gaps are omissions rather than errors:
- It says RED applies in parallel but not what RED adds, in particular the software-loading requirement (Article 3(3)(i)) and the CRA/RED interplay on Article 3(3)(d)–(f).
- It gives the 10/25-year PLD expiry periods but not the 3-year limitation period that runs from when the injured person becomes aware.
- It omits the PLD fallback liability of distributors/online platforms where no EU economic operator can be identified.
- It presents the SME status as a snapshot, without the rule that status only changes after two consecutive accounting periods.
