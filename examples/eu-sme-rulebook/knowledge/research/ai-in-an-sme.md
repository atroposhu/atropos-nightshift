---
type: research
origin: seed
model: subq-savant-1.4
sources:
  - ai-act.txt
  - copyright-dsm.txt
  - data-act.txt
  - gdpr.txt
  - product-liability.txt
---

# Using and building AI in a small company

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** The company in the brief builds an AI recipe assistant on a third-party general-purpose model. Which
AI Act roles can it have (provider, deployer and others), which obligations follow from each and from when,
what SME-specific measures exist (sandboxes, fees, simplified documentation), and how do the GDPR, the Data
Act, copyright rules and product liability interact with those duties?

## Report

### Using and building AI at Kettle & Fern

#### 1. Bottom line

- If Kettle & Fern develops the recipe assistant and makes it available under its own name, it is a **provider of an AI system** under the AI Act; when it integrates a third-party general-purpose model, it is specifically a **downstream provider** (`ai-act.txt:441`, `ai-act.txt:593`).
- It can also be a **deployer** when it uses an AI system under its own authority, for example internally or in running the app; the AI Act treats provider and deployer as different “operator” roles, not mutually exclusive ones (`ai-act.txt:443`, `ai-act.txt:451`).
- The ordinary **high-risk AI system** duties in Chapter III do not apply merely because the app uses AI: Annex III lists specific areas, such as biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration and justice (`ai-act.txt:653`, `ai-act.txt:2359-2424`). The recipe assistant is not listed by name; if Kettle & Fern uses AI in recruitment, worker management or performance monitoring, that can bring it into the high-risk list (`ai-act.txt:2382-2386`).
- **GDPR** already applies (`gdpr.txt:1794`). The **Data Act** applies from 12 September 2025, with the Article 3(1) design duty for connected products placed on the market after 12 September 2026 (`data-act.txt:1148-1149`). The **Product Liability Directive** applies to products placed on the market or put into service after 9 December 2026 (`product-liability.txt:157`). The AI Act has a staggered timetable (`ai-act.txt:2199-2206`).

#### 2. Your AI Act roles

**Provider of the recipe assistant.** The AI Act defines a provider as a person that develops an AI system or has it developed and places it on the market or puts it into service under its own name or trademark, whether for payment or free of charge (`ai-act.txt:441`). The app being free with an optional subscription does not remove that role, because the definition expressly covers free provision (`ai-act.txt:441`).

**Downstream provider.** A “downstream provider” is a provider of an AI system, including a general-purpose AI system, that integrates an AI model, whether the model is provided by itself or by another entity under contractual relations (`ai-act.txt:593`). That is the natural fit for a recipe assistant built on a third-party general-purpose model.

**Deployer.** A deployer is a person using an AI system under its authority, except in a purely personal non-professional activity (`ai-act.txt:443`). A company can be a provider for its app and a deployer for internal use of the same or another AI system; “operator” covers provider, deployer, importer, distributor and others (`ai-act.txt:451`).

**Not automatically the general-purpose AI model provider.** A general-purpose AI model is the model itself, not the app; AI models are components of AI systems and do not constitute AI systems on their own (`ai-act.txt:215`, `ai-act.txt:583`). The Chapter V obligations are placed on providers of general-purpose AI models (`ai-act.txt:1324`). Merely integrating someone else’s model into your app does not, on the facts in the brief, make you the provider of that model. If Kettle & Fern modifies or fine-tunes the model and places it on the market under its own name, the analysis must be revisited; the AI Act says that in the case of modification or fine-tuning, the model provider obligations are limited to that modification or fine-tuning (`ai-act.txt:239`).

**General-purpose AI system?** A general-purpose AI system is an AI system based on a general-purpose AI model that can serve a variety of purposes (`ai-act.txt:589`). A recipe assistant is likely a specific-purpose system, but if Kettle & Fern exposes the model as a multi-purpose assistant, that classification could change (`ai-act.txt:589`).

#### 3. AI Act duties that follow

##### For a non-high-risk AI system

- **AI literacy**: providers and deployers must take measures to ensure a sufficient level of AI literacy of staff and other persons operating AI systems on their behalf (`ai-act.txt:596`). This sits in Chapter I, which applies from 2 February 2025 (`ai-act.txt:2202`).
- **Prohibited practices**: the Article 5 prohibitions apply from 2 February 2025 (`ai-act.txt:2202`). They include manipulative or deceptive techniques, exploitation of vulnerabilities, social scoring, certain predictive policing, untargeted facial-image scraping, emotion recognition in the workplace and education, certain biometric categorisation, and real-time remote biometric identification in public spaces for law enforcement except in narrow cases (`ai-act.txt:603-627`).
- **Transparency where the assistant interacts with people**: providers must ensure users are informed that they are interacting with an AI system, unless that is obvious to a reasonably well-informed person (`ai-act.txt:1290`). This is Article 50, in Chapter IV, which applies from the default date of 2 August 2026 (`ai-act.txt:2199`).
- **Marking generated content**: providers of AI systems generating synthetic audio, image, video or text must mark outputs in a machine-readable format and make them detectable as artificially generated or manipulated, subject to exceptions (`ai-act.txt:1291`). If the recipe assistant generates text, this is the provision to check; it also has exceptions for standard editing and where the system does not substantially alter the input (`ai-act.txt:1291`).
- **Voluntary codes of conduct** are available for non-high-risk systems, but are not mandatory (`ai-act.txt:1959-1971`).

##### If a use becomes high-risk

- Annex III includes employment, workers’ management and access to self-employment, including AI used for recruitment or selection, decisions affecting work-related relationships, promotion or termination, task allocation, and monitoring or evaluation of performance and behaviour (`ai-act.txt:2382-2386`). If Kettle & Fern uses AI for those purposes, it can be high-risk (`ai-act.txt:653`).
- A high-risk provider then has the Article 16 duties, including compliance with the Section 2 requirements, a quality management system, technical documentation, conformity assessment, EU declaration of conformity, CE marking and registration (`ai-act.txt:872-896`). The conformity assessment route depends on the Annex III category (`ai-act.txt:1198-1219`).
- A high-risk deployer has its own duties, including using the system according to instructions, assigning competent human oversight, monitoring, keeping logs, informing workers before workplace use, and registration where it is a public authority (`ai-act.txt:1019-1038`).
- The high-risk rules apply from 2 August 2026, except Article 6(1) and corresponding obligations for products under Annex I, which apply from 2 August 2027 (`ai-act.txt:2199-2206`).

##### Upstream general-purpose model duties

- Providers of general-purpose AI models must keep technical documentation, give downstream system providers information about the model’s capabilities and limitations, have a copyright-compliance policy, and publish a sufficiently detailed training-content summary (`ai-act.txt:1324-1336`).
- Kettle & Fern, as downstream provider, should obtain and use that information (`ai-act.txt:1328-1332`). It can also lodge a complaint alleging infringement by the model provider (`ai-act.txt:1899-1905`).
- General-purpose AI model obligations apply from 2 August 2025 (`ai-act.txt:2204`; `ai-act.txt:379`).

#### 4. Timetable to watch

| Date | What starts | Source |
|---|---|---|
| 25 May 2018 | GDPR applies | `gdpr.txt:1794` |
| 7 June 2021 | Copyright DSM transposition deadline | `copyright-dsm.txt:492` |
| 2 February 2025 | AI Act Chapters I and II: AI literacy and prohibitions | `ai-act.txt:2202` |
| 2 August 2025 | AI Act Chapter V (general-purpose models), governance, penalties and Article 78 | `ai-act.txt:2204` |
| 12 September 2025 | Data Act applies | `data-act.txt:1148` |
| 2 August 2026 | AI Act default date: transparency and high-risk Chapter III | `ai-act.txt:2199` |
| 12 September 2026 | Data Act Article 3(1) design duty for connected products placed on the market after that date | `data-act.txt:1149` |
| 9 December 2026 | Product Liability Directive applies to products placed on the market or put into service after that date; transposition deadline | `product-liability.txt:157`, `product-liability.txt:424` |
| 2 August 2027 | AI Act Article 6(1) product-related high-risk obligations | `ai-act.txt:2206` |
| 12 September 2028 | Data Act Commission evaluation | `data-act.txt:1115` |
| 9 December 2030 | Product Liability Directive first evaluation | `product-liability.txt:417` |

#### 5. SME and microenterprise measures

- **AI Act sandboxes**: SMEs, including start-ups, with a registered office or branch in the Union get priority access to AI regulatory sandboxes if they meet the eligibility and selection criteria (`ai-act.txt:1549`). Access is free of charge for SMEs and start-ups, subject to exceptional costs recoverable fairly and proportionately (`ai-act.txt:1448`). Member States must have at least one sandbox operational by 2 August 2026 (`ai-act.txt:1401`).
- **AI Act conformity-assessment fees**: the specific interests and needs of SME providers must be taken into account when fees are set, reducing them proportionately to size, market size and other indicators (`ai-act.txt:1556`).
- **AI Act simplified documentation**: SMEs and start-ups may provide Annex IV technical documentation in a simplified manner, using a Commission form (`ai-act.txt:782`).
- **AI Act quality management simplification**: microenterprises may comply with certain quality-management elements in a simplified manner (`ai-act.txt:1568`), but this does not exempt them from other requirements (`ai-act.txt:1569`).
- **AI Act fines**: for SMEs, each fine is capped at the lower of the percentage or the amount in Article 99 (`ai-act.txt:2028`).
- **Data Act**: Chapter II duties do not apply to data generated through connected products manufactured or designed, or related services provided, by a microenterprise or small enterprise, subject to conditions about partner/linked enterprises and subcontracting (`data-act.txt:507`). This is fact-dependent; the corpus does not reproduce the Recommendation’s size thresholds.
- **GDPR**: the express size-based record-keeping derogation is for enterprises employing fewer than 250 persons, but it is narrow: it does not apply where processing is likely to create risk, is not occasional, or includes special categories or criminal-conviction data (`gdpr.txt:898`).
- **Product Liability**: there is no general SME exemption from liability. There is a specific rule allowing a manufacturer integrating a small software provider’s component to waive recourse against that software manufacturer in certain circumstances (`product-liability.txt:362-366`).

The corpus refers to Commission Recommendation 2003/361/EC but does not reproduce its thresholds (`ai-act.txt:307`, `data-act.txt:27`). I therefore cannot confirm from the corpus whether 14 staff and EUR 2.1 million makes Kettle & Fern a microenterprise or a small enterprise; that classification should be checked against the Recommendation.

#### 6. GDPR

- GDPR applies because Kettle & Fern is established in Hungary and processes personal data in the context of that establishment, regardless of where processing takes place (`gdpr.txt:393`). It applies from 25 May 2018 (`gdpr.txt:1794`).
- For customer, newsletter and employee data, Kettle & Fern will normally decide the purposes and means and is therefore a **controller** (`gdpr.txt:416`). A processor is a party processing on its behalf (`gdpr.txt:418`).
- Processing needs a legal basis, such as consent, contract, legal obligation, public-interest task or legitimate interests (`gdpr.txt:489-501`). For a newsletter or non-essential cookies, keep the ePrivacy rules in view: the GDPR text refers to Directive 2002/58/EC, but the corpus does not reproduce that Directive (`gdpr.txt:368`).
- Transparency duties require concise, clear information to data subjects (`gdpr.txt:572`), including the purposes, legal basis, recipients and transfers (`gdpr.txt:589-614`).
- If personal data goes to the US cloud host, Chapter V transfer rules apply: adequacy, appropriate safeguards or a specific derogation (`gdpr.txt:1124-1165`). A third-country court order is not automatically enforceable; it generally needs an international agreement basis (`gdpr.txt:1207`).
- A data protection impact assessment is required for high-risk processing, including systematic and extensive profiling with significant effects, large-scale special-category processing, or large-scale systematic monitoring of publicly accessible areas (`gdpr.txt:949-957`).
- A data protection officer is mandatory only in the listed cases, such as public-authority processing, core activities involving regular systematic large-scale monitoring, or large-scale special-category processing; 14 employees alone does not decide it (`gdpr.txt:997-1003`).

#### 7. Data Act and the scale

- Assuming the Bluetooth scale is a “connected product” because it obtains or generates data about its use and communicates product data, the Data Act applies (`data-act.txt:326`). Connected products and related services are in scope even where the manufacturer/provider is outside the Union, provided the product is placed on the Union market (`data-act.txt:291-293`).
- Kettle & Fern will often be a **data holder**: a person with the right or obligation to use and make available product data or related service data (`data-act.txt:342`). A “user” is the owner/renter/lessee or recipient of related services (`data-act.txt:340`).
- The scale and related service must be designed so product data and related service data, with metadata, are by default easily, securely, free of charge, comprehensively, structurally and machine-readably accessible to the user (`data-act.txt:407`). Article 3(1) applies to connected products and related services placed on the market after 12 September 2026 (`data-act.txt:1149`).
- Before a contract, sellers/renters/lessors must give information on data types, formats, volume, continuous generation, storage and how to access or erase data (`data-act.txt:408-416`). Providers of related services have parallel information duties (`data-act.txt:417-435`).
- Users can ask for data to go to third parties; the data holder must then make readily available data available to that third party under the conditions in Articles 8 and 9 (`data-act.txt:462`). Trade-secret protections and limited refusal grounds apply (`data-act.txt:447-449`, `data-act.txt:476-478`).
- The Data Act is complementary to GDPR; where the two conflict, the data-protection or privacy law prevails (`data-act.txt:307`).
- The Data Act also disapplies the database sui generis right for data obtained from or generated by a connected product or related service within its scope (`data-act.txt:1077`).

#### 8. Copyright

- For your own text-and-data-mining, the commercial exception is Article 4 of the Copyright DSM Directive: reproductions and extractions of lawfully accessible works for mining, unless rightholders have expressly reserved their rights in an appropriate manner, such as machine-readable means for online content (`copyright-dsm.txt:249-251`).
- The mandatory research exception in Article 3 is for research organisations and cultural heritage institutions for scientific research; it is not a general commercial-company exception (`copyright-dsm.txt:243`).
- If Kettle & Fern relies on a third-party general-purpose model, the AI Act puts the copyright-policy and training-summary duties on the model provider (`ai-act.txt:1334-1336`). That does not make Kettle & Fern’s own copying, app content or outputs automatically lawful.
- Press publishers have rights over online use of their press publications by information society service providers, subject to exceptions such as very short extracts (`copyright-dsm.txt:354-357`). If the recipe assistant reproduces news content, check this.
- If the app stores and shares large amounts of user-uploaded copyright content, the online content-sharing service provider regime in Article 17 may apply; the definition excludes certain not-for-profit repositories and open-source platforms (`copyright-dsm.txt:237-238`, `copyright-dsm.txt:372-403`). A small recipe app may not meet that definition, but the facts decide.
- I found no general SME exemption from the text-and-data-mining or press-publisher rules; the specific size-based rule in Article 17 concerns new online content-sharing service providers with turnover below EUR 10 million and less than three years of service (`copyright-dsm.txt:389`).

#### 9. Product liability and your product-rule role

- The Product Liability Directive applies to products placed on the market or put into service after 9 December 2026 (`product-liability.txt:157`). “Product” includes software and other movables, even when integrated into another movable or immovable (`product-liability.txt:174`). A related service integrated into or inter-connected with a product can be a component (`product-liability.txt:178`).
- Software developers, including AI system providers within the AI Act, should be treated as manufacturers (`product-liability.txt:45`). A “manufacturer” includes a person who has a product designed or manufactured, or who puts its name or trademark on it and presents itself as its manufacturer (`product-liability.txt:200-206`).
- On the scale, if Kettle & Fern has the scale designed or built by a contract factory and sells it under its own name, the PLD definition points to **manufacturer**, not merely distributor (`product-liability.txt:200-206`). A distributor is a supply-chain operator other than the manufacturer or importer (`product-liability.txt:214`). An importer is someone who places a product from a third country on the Union market (`product-liability.txt:210`), so the roles are functional and can overlap on the facts.
- Liability cannot be limited or excluded by a contractual provision or by national law as against the injured person (`product-liability.txt:376`). Defectiveness can take into account a product’s ability to learn after the market or cybersecurity weaknesses (`product-liability.txt:267`, `product-liability.txt:273`).
- A manufacturer is not normally liable if it proves that the defect did not exist when it placed the product on the market, but that exemption is restricted for software updates, related services and substantial modifications within its control (`product-liability.txt:339`, `product-liability.txt:348-356`).
- There is a three-year limitation period from knowledge (`product-liability.txt:379-385`) and a 10-year expiry period, extended to 25 years for latent personal injury (`product-liability.txt:389-394`).

#### 10. Employer duties with 14 staff

- If Kettle & Fern puts a **high-risk AI system** into service at the workplace, it must inform workers’ representatives and affected workers before using it (`ai-act.txt:1027`).
- Using AI for recruitment, selection, promotion, termination, task allocation or performance monitoring can make it high-risk under Annex III (`ai-act.txt:2382-2386`), which then brings provider or deployer duties (`ai-act.txt:872-896`, `ai-act.txt:1019-1038`).
- Employee personal data remains GDPR-governed; Member States may adopt specific employment rules by law or collective agreement (`gdpr.txt:1734-1736`). The <250-employee record-keeping derogation is narrow and may not apply to regular HR processing (`gdpr.txt:898`).
- Staff using AI should receive AI literacy measures (`ai-act.txt:596`).

#### 11. What is left to national law or later acts

- AI Act: Member States designate authorities and run sandboxes (`ai-act.txt:1401`, `ai-act.txt:1696`); the Commission issues guidelines and delegated acts, including on high-risk classification (`ai-act.txt:666`). National law governs authorisations for real-time remote biometric identification (`ai-act.txt:638`). Penalties are laid down by Member States (`ai-act.txt:2009`).
- GDPR: national law can set employment rules (`gdpr.txt:1734`), restrictions (`gdpr.txt:770`), and procedural/fine rules for public authorities (`gdpr.txt:1712`).
- Data Act: Member States designate competent authorities and data coordinators (`data-act.txt:975-1014`), penalties are national (`data-act.txt:1036`), and dispute-settlement bodies are certified at national level (`data-act.txt:539`).
- Product Liability: Member States transpose by 9 December 2026 (`product-liability.txt:424`); compensation calculation and non-material damages follow national law (`product-liability.txt:256`); Member States may derogate from the development-risk defence in limited ways (`product-liability.txt:399-410`).
- Copyright: the Directive is addressed to Member States and requires transposition (`copyright-dsm.txt:492`, `copyright-dsm.txt:505`).

#### 12. What this corpus does not cover

- **ViDA, VAT and e-invoicing**: no ViDA or e-invoicing text is present in this corpus, so I cannot state what changes for invoicing or VAT.
- **Cyber Resilience Act**: no CRA text is present, so I cannot state its obligations or dates for the scale or app.
- **ePrivacy Directive**: the GDPR refers to Directive 2002/58/EC, but its rules on cookies are not reproduced (`gdpr.txt:368`).
- **Hungarian national law**: the corpus is EU legislation only; it does not give Hungarian employment, procedural or penalty rules.
- **SME thresholds**: the corpus refers to Recommendation 2003/361/EC but does not reproduce its definitions (`data-act.txt:27`).
- **Commission guidelines and standards**: the AI Act provides for later guidelines and standards (`ai-act.txt:666`, `ai-act.txt:1975-1990`); their content is not in the corpus.

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | Kettle & Fern is the provider of the recipe assistant AI system and a downstream provider integrating a third-party model; it is not automatically the provider of the general-purpose AI model itself. | [`ai-act.txt:441`](../../corpus/ai-act.txt#L441)<br>[`ai-act.txt:593`](../../corpus/ai-act.txt#L593) | verified | holds |
| F2 | The AI Act's transparency duties for the app include telling people they are interacting with AI and marking generated content, and those Article 50 duties apply from 2 August 2026. | [`ai-act.txt:1290`](../../corpus/ai-act.txt#L1290)<br>[`ai-act.txt:1291`](../../corpus/ai-act.txt#L1291)<br>[`ai-act.txt:2199`](../../corpus/ai-act.txt#L2199) | verified | holds |
| F3 | High-risk duties are triggered only by Article 6/Annex III or product legislation; a recipe assistant is not listed, but AI used for employment, worker management or performance monitoring can be high-risk. | [`ai-act.txt:653`](../../corpus/ai-act.txt#L653)<br>[`ai-act.txt:2382`](../../corpus/ai-act.txt#L2382)<br>[`ai-act.txt:2386`](../../corpus/ai-act.txt#L2386) | verified | holds |
| F4 | SME-specific AI Act measures include priority and free access to sandboxes, reduced conformity-assessment fees, simplified technical documentation and lower fine caps; some simplifications depend on high-risk or microenterprise status. | [`ai-act.txt:1549`](../../corpus/ai-act.txt#L1549)<br>[`ai-act.txt:1448`](../../corpus/ai-act.txt#L1448)<br>[`ai-act.txt:1556`](../../corpus/ai-act.txt#L1556)<br>[`ai-act.txt:2028`](../../corpus/ai-act.txt#L2028) | verified | holds |
| F5 | GDPR applies now and makes Kettle & Fern a controller for most customer and employee data; there is no general SME exemption, only a narrow record-keeping derogation below 250 employees. | [`gdpr.txt:416`](../../corpus/gdpr.txt#L416)<br>[`gdpr.txt:898`](../../corpus/gdpr.txt#L898)<br>[`gdpr.txt:1794`](../../corpus/gdpr.txt#L1794) | verified | holds |
| F6 | The Data Act covers the connected scale and related app from 12 September 2025, with Article 3(1) design duties applying to products placed on the market after 12 September 2026; a micro/small-enterprise exemption may apply but is fact-dependent. | [`data-act.txt:293`](../../corpus/data-act.txt#L293)<br>[`data-act.txt:342`](../../corpus/data-act.txt#L342)<br>[`data-act.txt:1148`](../../corpus/data-act.txt#L1148)<br>[`data-act.txt:1149`](../../corpus/data-act.txt#L1149) | verified | holds |
| F7 | Under the Product Liability Directive, software is a product and an own-brand company that has a product designed or manufactured can be a manufacturer; liability cannot be excluded by contract and applies to products placed after 9 December 2026. | [`product-liability.txt:174`](../../corpus/product-liability.txt#L174)<br>[`product-liability.txt:204`](../../corpus/product-liability.txt#L204)<br>[`product-liability.txt:157`](../../corpus/product-liability.txt#L157)<br>[`product-liability.txt:376`](../../corpus/product-liability.txt#L376) | verified | holds |
| F8 | For copyright, commercial text-and-data-mining relies on the Article 4 exception subject to rightholders' opt-out; the third-party model provider carries the AI Act copyright-policy and training-summary duties, but that does not clear Kettle & Fern's own copying or outputs. | [`copyright-dsm.txt:249`](../../corpus/copyright-dsm.txt#L249)<br>[`copyright-dsm.txt:251`](../../corpus/copyright-dsm.txt#L251)<br>[`ai-act.txt:1334`](../../corpus/ai-act.txt#L1334) | verified | holds |
| F9 | The compliance calendar is staggered: AI Act prohibitions and AI literacy from 2 February 2025, general-purpose model duties from 2 August 2025, transparency and high-risk rules from 2 August 2026, Data Act from 12 September 2025/2026, and Product Liability from 9 December 2026. | [`ai-act.txt:2202`](../../corpus/ai-act.txt#L2202)<br>[`ai-act.txt:2204`](../../corpus/ai-act.txt#L2204)<br>[`ai-act.txt:2199`](../../corpus/ai-act.txt#L2199)<br>[`data-act.txt:1148`](../../corpus/data-act.txt#L1148)<br>[`product-liability.txt:157`](../../corpus/product-liability.txt#L157) | verified | holds |
| F10 | As an employer, Kettle & Fern must inform workers' representatives and affected workers before putting a high-risk AI system into service at the workplace; GDPR employment rules and the narrow record-keeping derogation also apply. | [`ai-act.txt:1027`](../../corpus/ai-act.txt#L1027)<br>[`gdpr.txt:1734`](../../corpus/gdpr.txt#L1734)<br>[`gdpr.txt:898`](../../corpus/gdpr.txt#L898) | verified | holds |

Quotes verified: 34 of 34.

Citations in the text: 117 of 117 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review summary

I checked all ten findings in the JSON block against the cited lines and their context. Every one is supported by the corpus as quoted: the role analysis (F1), the Article 50 transparency duties and their 2 August 2026 date (F2), the high-risk triggers (F3), the SME measures (F4), the GDPR points (F5), the Data Act dates and fact-dependent micro/small-enterprise carve-out (F6), the product-liability roles and dates (F7), the copyright/TDM position (F8), the compliance calendar (F9) and the employer duties (F10).

Two findings deserve a nuance rather than a correction:

- **F9** is accurate but the calendar is not quite complete: the default AI Act date of 2 August 2026 is subject to Article 6(1) and its corresponding obligations for Annex I products applying from 2 August 2027 (`ai-act.txt:2206`). The report says this in its prose table but not in the finding.
- **F6** correctly calls the micro/small-enterprise question fact-dependent; the corpus does not reproduce the Recommendation 2003/361/EC thresholds, so the classification of a 14-person, EUR 2.1 million company cannot be settled from these documents.

The report missed several concrete points that matter to this company, listed below: breach notification, the Article 6(3) high-risk derogation and its registration consequence, Data Act switching-charge dates and contract transition, incident reporting, fine levels, the Article 25 role-flip, high-risk registration, the open-source product-liability exclusion, and the Data Act rule that a data holder may use readily available non-personal data only under a contract with the user.
