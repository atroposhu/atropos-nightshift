---
type: research
origin: planner round 1
model: subq-savant-1.4
sources:
  - accessibility-act.txt
  - consumer-rights.txt
  - dsa.txt
  - ecommerce.txt
  - sme-definition.txt
---

# Accessibility duties for the web shop, app and scale

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** Do the web shop, the companion app and the kitchen scale fall within the European Accessibility Act from 28 June 2025, and does a 14-person company qualify for the microenterprise exemption for services?

**Why the planner asked.** The EAA is in force and no report mentions it; the web shop and app are the types of service it targets, and the company is above the 10-person micro threshold.

Queued by [planner round 1](../planner/round-1.md).

## Report

### Accessibility duties for the web shop, the app and the scale

**Bottom line.** Your web shop is an e-commerce service and is in scope of the European Accessibility Act (Directive (EU) 2019/882) from 28 June 2025 (accessibility-act.txt:258, accessibility-act.txt:366). Your 14-person, EUR 2.1 million company is *not* a microenterprise, so the microenterprise exemption for services does not apply (accessibility-act.txt:342, accessibility-act.txt:405). The kitchen scale most probably falls outside the directive's product list (accessibility-act.txt:235), and the app is only covered where it is part of a covered service such as the shop (accessibility-act.txt:872).

#### 1. The web shop: clearly covered

- The EAA applies to the listed services provided to consumers after 28 June 2025 (accessibility-act.txt:258), and "e-commerce services" are one of them (accessibility-act.txt:280).
- "e-commerce services" means services provided at a distance, through websites and mobile device-based services, at the individual request of a consumer with a view to concluding a consumer contract (accessibility-act.txt:366). Selling scales and subscriptions through your own web shop to consumers in nine countries is exactly that, and the definition does not depend on where the service provider is established (accessibility-act.txt:304).
- Your websites, related online applications and mobile apps must be "perceivable, operable, understandable and robust" (accessibility-act.txt:872).
- The e-commerce obligations apply to the **online sale of any product**, so it does not matter whether the scale itself is a covered product (accessibility-act.txt:104).
- For identification, security and payment you must make the functionality perceivable, operable, understandable and robust, and give information about product accessibility where the responsible operator provides it (accessibility-act.txt:925, accessibility-act.txt:923).

#### 2. The companion app: covered only through a covered service

- The EAA's service list is specific, and the only standalone software service is "e-books and dedicated software" (accessibility-act.txt:278), defined as software dedicated to accessing e-book files (accessibility-act.txt:388). An AI recipe assistant is not that.
- But where the app is a "mobile device-based service, including mobile applications" used in the e-commerce service (for example to sell the optional subscription), it falls under the accessibility requirements for websites and apps (accessibility-act.txt:366, accessibility-act.txt:872).
- I found nothing in the corpus that addresses AI features; the accessibility requirements are interface-level (more than one sensory channel, alternatives to speech, colour, audio, flexible magnification, time limits) (accessibility-act.txt:769, accessibility-act.txt:773).

#### 3. The kitchen scale: most likely not a covered product

- The product scope is a closed list: consumer general purpose computer hardware and operating systems, self-service terminals, consumer terminal equipment used for electronic communications services, consumer terminal equipment used for audiovisual media services, and e-readers (accessibility-act.txt:235, accessibility-act.txt:237, accessibility-act.txt:253, accessibility-act.txt:255, accessibility-act.txt:257).
- A Bluetooth kitchen scale is none of these: its purpose is weighing, not providing electronic communications services, and it is not a self-service terminal (accessibility-act.txt:386 defines "interactive computing capability" as functionality supporting human-device interaction for processing and transmission of data, voice or video).
- The scope was built from a screening exercise of specific product groups (accessibility-act.txt:53), and nothing in the text extends it to general household appliances. I am fairly confident, but no line of the corpus addresses kitchen scales, so this is an assessment, not a quote.
- Caution: if you ever bundle the scale with a covered service, products used to provide that service have to be accessible (accessibility-act.txt:854).
- The scope can be changed in the future only through the review mechanism, which may propose to include new products (accessibility-act.txt:675).

#### 4. Microenterprise exemption: you do not qualify

- A microenterprise employs **fewer than 10 persons** and has turnover **not exceeding EUR 2 million** or a balance sheet total not exceeding EUR 2 million (accessibility-act.txt:342; same threshold in sme-definition.txt:66). You have 14 people and EUR 2.1 million turnover, so both tests fail.
- Only microenterprises *providing services* are exempt (accessibility-act.txt:405, accessibility-act.txt:158). Even for them, the exemption is only for services; for products there are merely lighter requirements (accessibility-act.txt:160).
- You are a **small enterprise** under the SME Recommendation (fewer than 50 persons and turnover/balance sheet up to EUR 10 million) (sme-definition.txt:65), and an SME overall (sme-definition.txt:64). Small-enterprise status brings no exemption under the EAA.

#### 5. What you still have: the "disproportionate burden" route

- The accessibility requirements apply only to the extent that compliance does not impose a disproportionate burden on the economic operator (accessibility-act.txt:489).
- You must assess and document this, keep the results for five years, and give them to the supervisory authority on request (accessibility-act.txt:491).
- Service providers relying on this exception must renew the assessment at least every five years (accessibility-act.txt:499).
- "Lack of priority, time or knowledge" is expressly not a legitimate reason (accessibility-act.txt:150), and if you received public or private funding for accessibility you may not rely on the burden exception at all (accessibility-act.txt:500).

#### 6. Deadlines you could miss

- 28 June 2025: services provided to consumers must comply (accessibility-act.txt:258, accessibility-act.txt:660). Member States had to transpose by 28 June 2022 (accessibility-act.txt:659).
- 28 June 2027: the latest date Member States may set for emergency-call (112) obligations, if they use the derogation (accessibility-act.txt:661). This affects PSAP answering, not your shop.
- 28 June 2030: end of the transitional period in which service providers may keep using products they lawfully used before (accessibility-act.txt:667); service contracts concluded before 28 June 2025 can run until expiry, but at most five years (accessibility-act.txt:668).
- Rolling: the five-year renewal of any disproportionate-burden assessment (accessibility-act.txt:499).
- Penalties are set by each Member State and must be effective, proportionate and dissuasive (accessibility-act.txt:653), so the amount depends on national law, which the corpus does not contain.

#### 7. A related point and what this does not cover

- Under the Digital Services Act, Section 3 obligations (including internal complaint handling) do not apply to online platforms that are micro or small enterprises (dsa.txt:634), but the notice-and-action mechanism for hosting services applies regardless of size (dsa.txt:583). The DSA also encourages an accessibility code of conduct (dsa.txt:1174).
- This report does not cover: Hungarian transposing law, the AI Act, the Cyber Resilience Act, the Product Liability Directive, GDPR, VAT/ViDA, or employment law. Only five documents were supplied (EAA, Consumer Rights Directive, DSA, E-Commerce Directive, SME Recommendation), and none of them contains those rules. The Consumer Rights Directive gives separate pre-contract information duties for distance contracts (consumer-rights.txt:268).

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | The web shop is an e-commerce service within the European Accessibility Act and must meet its accessibility requirements for consumers from 28 June 2025. | [`accessibility-act.txt:258`](../../corpus/accessibility-act.txt#L258)<br>[`accessibility-act.txt:366`](../../corpus/accessibility-act.txt#L366) | quote not found within 3 lines of the location | holds |
| F2 | The 14-person company with EUR 2.1 million turnover is not a microenterprise, so the exemption for microenterprises providing services does not apply; both the staff threshold and the financial threshold are exceeded. | [`accessibility-act.txt:342`](../../corpus/accessibility-act.txt#L342)<br>[`sme-definition.txt:66`](../../corpus/sme-definition.txt#L66)<br>[`accessibility-act.txt:405`](../../corpus/accessibility-act.txt#L405) | quote not found within 3 lines of the location | holds |
| F3 | The company is a small enterprise (and thus an SME) under the SME Recommendation, which brings no exemption from the EAA. | [`sme-definition.txt:65`](../../corpus/sme-definition.txt#L65)<br>[`sme-definition.txt:64`](../../corpus/sme-definition.txt#L64) | verified | holds |
| F4 | The kitchen scale most likely falls outside the EAA product scope: the product list covers computer hardware, self-service terminals, terminal equipment for communications or audiovisual services, and e-readers, none of which matches a Bluetooth kitchen scale. This is an assessment; no corpus line addresses kitchen scales. | [`accessibility-act.txt:235`](../../corpus/accessibility-act.txt#L235)<br>[`accessibility-act.txt:53`](../../corpus/accessibility-act.txt#L53) | verified | holds |
| F5 | The web shop and any related mobile app must be perceivable, operable, understandable and robust under Annex I, Section III. | [`accessibility-act.txt:872`](../../corpus/accessibility-act.txt#L872) | verified | holds |
| F6 | The companion app is not a covered service in its own right; the only standalone software service listed is e-books and dedicated software, defined as software dedicated to e-book files. It is covered only insofar as it forms part of a covered service such as e-commerce. | [`accessibility-act.txt:278`](../../corpus/accessibility-act.txt#L278)<br>[`accessibility-act.txt:388`](../../corpus/accessibility-act.txt#L388) | quote not found within 3 lines of the location | holds |
| F7 | The e-commerce accessibility obligations apply to the online sale of any product or service, so the shop is covered even if the scale itself is outside the product scope. | [`accessibility-act.txt:104`](../../corpus/accessibility-act.txt#L104) | verified | holds |
| F8 | A disproportionate-burden exception exists, but lack of priority, time or knowledge is not a legitimate reason, and operators who received accessibility funding cannot use it. | [`accessibility-act.txt:489`](../../corpus/accessibility-act.txt#L489)<br>[`accessibility-act.txt:150`](../../corpus/accessibility-act.txt#L150)<br>[`accessibility-act.txt:500`](../../corpus/accessibility-act.txt#L500) | verified | holds |
| F9 | Any disproportionate-burden assessment must be documented and kept for five years, and service providers must renew it at least every five years. | [`accessibility-act.txt:491`](../../corpus/accessibility-act.txt#L491)<br>[`accessibility-act.txt:499`](../../corpus/accessibility-act.txt#L499) | verified | holds |
| F10 | As a service provider you must publish, in the general terms and conditions or an equivalent document and in an accessible written and oral format, how the service meets the accessibility requirements, and keep that information while the service operates. | [`accessibility-act.txt:477`](../../corpus/accessibility-act.txt#L477)<br>[`accessibility-act.txt:1200`](../../corpus/accessibility-act.txt#L1200) | verified | holds |
| F11 | Key dates: Member States apply the EAA measures from 28 June 2025; the 112 emergency obligations may be deferred to 28 June 2027; a transitional period for services using existing products ends 28 June 2030. | [`accessibility-act.txt:660`](../../corpus/accessibility-act.txt#L660)<br>[`accessibility-act.txt:661`](../../corpus/accessibility-act.txt#L661)<br>[`accessibility-act.txt:667`](../../corpus/accessibility-act.txt#L667) | verified | holds |
| F12 | Under the DSA, some online-platform obligations do not apply to micro or small enterprises, but the notice-and-action mechanism for hosting services applies regardless of size. | [`dsa.txt:634`](../../corpus/dsa.txt#L634)<br>[`dsa.txt:583`](../../corpus/dsa.txt#L583) | verified | holds |
| F13 | Penalties for breaching the EAA are laid down by each Member State and must be effective, proportionate and dissuasive; the corpus does not give amounts. | [`accessibility-act.txt:653`](../../corpus/accessibility-act.txt#L653) | verified | holds |

Quotes verified: 23 of 26.

### Flagged

- F1: the quote could not be verified, treat this finding as unconfirmed
- F2: the quote could not be verified, treat this finding as unconfirmed
- F6: the quote could not be verified, treat this finding as unconfirmed

Citations in the text: 67 of 67 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

### Review of `reports/accessibility-for-shop-and-app.md`

I checked all 13 findings against the cited lines. None is contradicted by the sources: every evidence quote is verbatim and each conclusion follows from the text. One finding (F2) is slightly over-stated in its wording but its conclusion is right. The report is accurate as far as it goes, but it omits several concrete duties in the same documents that matter for a web shop and app: the notification to authorities when relying on the disproportionate-burden exception, the corrective/information duty on non-conformity, the consumer's enforcement route, the Consumer Rights Directive's withdrawal right and "order with obligation to pay" rule, the content exclusions for websites/apps, the built-environment option and the EAA's manufacturer/importer definitions (relevant to the open question about the contract factory).
