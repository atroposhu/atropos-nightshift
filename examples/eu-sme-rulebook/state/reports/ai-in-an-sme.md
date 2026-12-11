# Using and building AI at Kettle & Fern

## 1. Bottom line

- If Kettle & Fern develops the recipe assistant and makes it available under its own name, it is a **provider of an AI system** under the AI Act; when it integrates a third-party general-purpose model, it is specifically a **downstream provider** (`ai-act.txt:441`, `ai-act.txt:593`).
- It can also be a **deployer** when it uses an AI system under its own authority, for example internally or in running the app; the AI Act treats provider and deployer as different “operator” roles, not mutually exclusive ones (`ai-act.txt:443`, `ai-act.txt:451`).
- The ordinary **high-risk AI system** duties in Chapter III do not apply merely because the app uses AI: Annex III lists specific areas, such as biometrics, critical infrastructure, education, employment, essential services, law enforcement, migration and justice (`ai-act.txt:653`, `ai-act.txt:2359-2424`). The recipe assistant is not listed by name; if Kettle & Fern uses AI in recruitment, worker management or performance monitoring, that can bring it into the high-risk list (`ai-act.txt:2382-2386`).
- **GDPR** already applies (`gdpr.txt:1794`). The **Data Act** applies from 12 September 2025, with the Article 3(1) design duty for connected products placed on the market after 12 September 2026 (`data-act.txt:1148-1149`). The **Product Liability Directive** applies to products placed on the market or put into service after 9 December 2026 (`product-liability.txt:157`). The AI Act has a staggered timetable (`ai-act.txt:2199-2206`).

## 2. Your AI Act roles

**Provider of the recipe assistant.** The AI Act defines a provider as a person that develops an AI system or has it developed and places it on the market or puts it into service under its own name or trademark, whether for payment or free of charge (`ai-act.txt:441`). The app being free with an optional subscription does not remove that role, because the definition expressly covers free provision (`ai-act.txt:441`).

**Downstream provider.** A “downstream provider” is a provider of an AI system, including a general-purpose AI system, that integrates an AI model, whether the model is provided by itself or by another entity under contractual relations (`ai-act.txt:593`). That is the natural fit for a recipe assistant built on a third-party general-purpose model.

**Deployer.** A deployer is a person using an AI system under its authority, except in a purely personal non-professional activity (`ai-act.txt:443`). A company can be a provider for its app and a deployer for internal use of the same or another AI system; “operator” covers provider, deployer, importer, distributor and others (`ai-act.txt:451`).

**Not automatically the general-purpose AI model provider.** A general-purpose AI model is the model itself, not the app; AI models are components of AI systems and do not constitute AI systems on their own (`ai-act.txt:215`, `ai-act.txt:583`). The Chapter V obligations are placed on providers of general-purpose AI models (`ai-act.txt:1324`). Merely integrating someone else’s model into your app does not, on the facts in the brief, make you the provider of that model. If Kettle & Fern modifies or fine-tunes the model and places it on the market under its own name, the analysis must be revisited; the AI Act says that in the case of modification or fine-tuning, the model provider obligations are limited to that modification or fine-tuning (`ai-act.txt:239`).

**General-purpose AI system?** A general-purpose AI system is an AI system based on a general-purpose AI model that can serve a variety of purposes (`ai-act.txt:589`). A recipe assistant is likely a specific-purpose system, but if Kettle & Fern exposes the model as a multi-purpose assistant, that classification could change (`ai-act.txt:589`).

## 3. AI Act duties that follow

### For a non-high-risk AI system

- **AI literacy**: providers and deployers must take measures to ensure a sufficient level of AI literacy of staff and other persons operating AI systems on their behalf (`ai-act.txt:596`). This sits in Chapter I, which applies from 2 February 2025 (`ai-act.txt:2202`).
- **Prohibited practices**: the Article 5 prohibitions apply from 2 February 2025 (`ai-act.txt:2202`). They include manipulative or deceptive techniques, exploitation of vulnerabilities, social scoring, certain predictive policing, untargeted facial-image scraping, emotion recognition in the workplace and education, certain biometric categorisation, and real-time remote biometric identification in public spaces for law enforcement except in narrow cases (`ai-act.txt:603-627`).
- **Transparency where the assistant interacts with people**: providers must ensure users are informed that they are interacting with an AI system, unless that is obvious to a reasonably well-informed person (`ai-act.txt:1290`). This is Article 50, in Chapter IV, which applies from the default date of 2 August 2026 (`ai-act.txt:2199`).
- **Marking generated content**: providers of AI systems generating synthetic audio, image, video or text must mark outputs in a machine-readable format and make them detectable as artificially generated or manipulated, subject to exceptions (`ai-act.txt:1291`). If the recipe assistant generates text, this is the provision to check; it also has exceptions for standard editing and where the system does not substantially alter the input (`ai-act.txt:1291`).
- **Voluntary codes of conduct** are available for non-high-risk systems, but are not mandatory (`ai-act.txt:1959-1971`).

### If a use becomes high-risk

- Annex III includes employment, workers’ management and access to self-employment, including AI used for recruitment or selection, decisions affecting work-related relationships, promotion or termination, task allocation, and monitoring or evaluation of performance and behaviour (`ai-act.txt:2382-2386`). If Kettle & Fern uses AI for those purposes, it can be high-risk (`ai-act.txt:653`).
- A high-risk provider then has the Article 16 duties, including compliance with the Section 2 requirements, a quality management system, technical documentation, conformity assessment, EU declaration of conformity, CE marking and registration (`ai-act.txt:872-896`). The conformity assessment route depends on the Annex III category (`ai-act.txt:1198-1219`).
- A high-risk deployer has its own duties, including using the system according to instructions, assigning competent human oversight, monitoring, keeping logs, informing workers before workplace use, and registration where it is a public authority (`ai-act.txt:1019-1038`).
- The high-risk rules apply from 2 August 2026, except Article 6(1) and corresponding obligations for products under Annex I, which apply from 2 August 2027 (`ai-act.txt:2199-2206`).

### Upstream general-purpose model duties

- Providers of general-purpose AI models must keep technical documentation, give downstream system providers information about the model’s capabilities and limitations, have a copyright-compliance policy, and publish a sufficiently detailed training-content summary (`ai-act.txt:1324-1336`).
- Kettle & Fern, as downstream provider, should obtain and use that information (`ai-act.txt:1328-1332`). It can also lodge a complaint alleging infringement by the model provider (`ai-act.txt:1899-1905`).
- General-purpose AI model obligations apply from 2 August 2025 (`ai-act.txt:2204`; `ai-act.txt:379`).

## 4. Timetable to watch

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

## 5. SME and microenterprise measures

- **AI Act sandboxes**: SMEs, including start-ups, with a registered office or branch in the Union get priority access to AI regulatory sandboxes if they meet the eligibility and selection criteria (`ai-act.txt:1549`). Access is free of charge for SMEs and start-ups, subject to exceptional costs recoverable fairly and proportionately (`ai-act.txt:1448`). Member States must have at least one sandbox operational by 2 August 2026 (`ai-act.txt:1401`).
- **AI Act conformity-assessment fees**: the specific interests and needs of SME providers must be taken into account when fees are set, reducing them proportionately to size, market size and other indicators (`ai-act.txt:1556`).
- **AI Act simplified documentation**: SMEs and start-ups may provide Annex IV technical documentation in a simplified manner, using a Commission form (`ai-act.txt:782`).
- **AI Act quality management simplification**: microenterprises may comply with certain quality-management elements in a simplified manner (`ai-act.txt:1568`), but this does not exempt them from other requirements (`ai-act.txt:1569`).
- **AI Act fines**: for SMEs, each fine is capped at the lower of the percentage or the amount in Article 99 (`ai-act.txt:2028`).
- **Data Act**: Chapter II duties do not apply to data generated through connected products manufactured or designed, or related services provided, by a microenterprise or small enterprise, subject to conditions about partner/linked enterprises and subcontracting (`data-act.txt:507`). This is fact-dependent; the corpus does not reproduce the Recommendation’s size thresholds.
- **GDPR**: the express size-based record-keeping derogation is for enterprises employing fewer than 250 persons, but it is narrow: it does not apply where processing is likely to create risk, is not occasional, or includes special categories or criminal-conviction data (`gdpr.txt:898`).
- **Product Liability**: there is no general SME exemption from liability. There is a specific rule allowing a manufacturer integrating a small software provider’s component to waive recourse against that software manufacturer in certain circumstances (`product-liability.txt:362-366`).

The corpus refers to Commission Recommendation 2003/361/EC but does not reproduce its thresholds (`ai-act.txt:307`, `data-act.txt:27`). I therefore cannot confirm from the corpus whether 14 staff and EUR 2.1 million makes Kettle & Fern a microenterprise or a small enterprise; that classification should be checked against the Recommendation.

## 6. GDPR

- GDPR applies because Kettle & Fern is established in Hungary and processes personal data in the context of that establishment, regardless of where processing takes place (`gdpr.txt:393`). It applies from 25 May 2018 (`gdpr.txt:1794`).
- For customer, newsletter and employee data, Kettle & Fern will normally decide the purposes and means and is therefore a **controller** (`gdpr.txt:416`). A processor is a party processing on its behalf (`gdpr.txt:418`).
- Processing needs a legal basis, such as consent, contract, legal obligation, public-interest task or legitimate interests (`gdpr.txt:489-501`). For a newsletter or non-essential cookies, keep the ePrivacy rules in view: the GDPR text refers to Directive 2002/58/EC, but the corpus does not reproduce that Directive (`gdpr.txt:368`).
- Transparency duties require concise, clear information to data subjects (`gdpr.txt:572`), including the purposes, legal basis, recipients and transfers (`gdpr.txt:589-614`).
- If personal data goes to the US cloud host, Chapter V transfer rules apply: adequacy, appropriate safeguards or a specific derogation (`gdpr.txt:1124-1165`). A third-country court order is not automatically enforceable; it generally needs an international agreement basis (`gdpr.txt:1207`).
- A data protection impact assessment is required for high-risk processing, including systematic and extensive profiling with significant effects, large-scale special-category processing, or large-scale systematic monitoring of publicly accessible areas (`gdpr.txt:949-957`).
- A data protection officer is mandatory only in the listed cases, such as public-authority processing, core activities involving regular systematic large-scale monitoring, or large-scale special-category processing; 14 employees alone does not decide it (`gdpr.txt:997-1003`).

## 7. Data Act and the scale

- Assuming the Bluetooth scale is a “connected product” because it obtains or generates data about its use and communicates product data, the Data Act applies (`data-act.txt:326`). Connected products and related services are in scope even where the manufacturer/provider is outside the Union, provided the product is placed on the Union market (`data-act.txt:291-293`).
- Kettle & Fern will often be a **data holder**: a person with the right or obligation to use and make available product data or related service data (`data-act.txt:342`). A “user” is the owner/renter/lessee or recipient of related services (`data-act.txt:340`).
- The scale and related service must be designed so product data and related service data, with metadata, are by default easily, securely, free of charge, comprehensively, structurally and machine-readably accessible to the user (`data-act.txt:407`). Article 3(1) applies to connected products and related services placed on the market after 12 September 2026 (`data-act.txt:1149`).
- Before a contract, sellers/renters/lessors must give information on data types, formats, volume, continuous generation, storage and how to access or erase data (`data-act.txt:408-416`). Providers of related services have parallel information duties (`data-act.txt:417-435`).
- Users can ask for data to go to third parties; the data holder must then make readily available data available to that third party under the conditions in Articles 8 and 9 (`data-act.txt:462`). Trade-secret protections and limited refusal grounds apply (`data-act.txt:447-449`, `data-act.txt:476-478`).
- The Data Act is complementary to GDPR; where the two conflict, the data-protection or privacy law prevails (`data-act.txt:307`).
- The Data Act also disapplies the database sui generis right for data obtained from or generated by a connected product or related service within its scope (`data-act.txt:1077`).

## 8. Copyright

- For your own text-and-data-mining, the commercial exception is Article 4 of the Copyright DSM Directive: reproductions and extractions of lawfully accessible works for mining, unless rightholders have expressly reserved their rights in an appropriate manner, such as machine-readable means for online content (`copyright-dsm.txt:249-251`).
- The mandatory research exception in Article 3 is for research organisations and cultural heritage institutions for scientific research; it is not a general commercial-company exception (`copyright-dsm.txt:243`).
- If Kettle & Fern relies on a third-party general-purpose model, the AI Act puts the copyright-policy and training-summary duties on the model provider (`ai-act.txt:1334-1336`). That does not make Kettle & Fern’s own copying, app content or outputs automatically lawful.
- Press publishers have rights over online use of their press publications by information society service providers, subject to exceptions such as very short extracts (`copyright-dsm.txt:354-357`). If the recipe assistant reproduces news content, check this.
- If the app stores and shares large amounts of user-uploaded copyright content, the online content-sharing service provider regime in Article 17 may apply; the definition excludes certain not-for-profit repositories and open-source platforms (`copyright-dsm.txt:237-238`, `copyright-dsm.txt:372-403`). A small recipe app may not meet that definition, but the facts decide.
- I found no general SME exemption from the text-and-data-mining or press-publisher rules; the specific size-based rule in Article 17 concerns new online content-sharing service providers with turnover below EUR 10 million and less than three years of service (`copyright-dsm.txt:389`).

## 9. Product liability and your product-rule role

- The Product Liability Directive applies to products placed on the market or put into service after 9 December 2026 (`product-liability.txt:157`). “Product” includes software and other movables, even when integrated into another movable or immovable (`product-liability.txt:174`). A related service integrated into or inter-connected with a product can be a component (`product-liability.txt:178`).
- Software developers, including AI system providers within the AI Act, should be treated as manufacturers (`product-liability.txt:45`). A “manufacturer” includes a person who has a product designed or manufactured, or who puts its name or trademark on it and presents itself as its manufacturer (`product-liability.txt:200-206`).
- On the scale, if Kettle & Fern has the scale designed or built by a contract factory and sells it under its own name, the PLD definition points to **manufacturer**, not merely distributor (`product-liability.txt:200-206`). A distributor is a supply-chain operator other than the manufacturer or importer (`product-liability.txt:214`). An importer is someone who places a product from a third country on the Union market (`product-liability.txt:210`), so the roles are functional and can overlap on the facts.
- Liability cannot be limited or excluded by a contractual provision or by national law as against the injured person (`product-liability.txt:376`). Defectiveness can take into account a product’s ability to learn after the market or cybersecurity weaknesses (`product-liability.txt:267`, `product-liability.txt:273`).
- A manufacturer is not normally liable if it proves that the defect did not exist when it placed the product on the market, but that exemption is restricted for software updates, related services and substantial modifications within its control (`product-liability.txt:339`, `product-liability.txt:348-356`).
- There is a three-year limitation period from knowledge (`product-liability.txt:379-385`) and a 10-year expiry period, extended to 25 years for latent personal injury (`product-liability.txt:389-394`).

## 10. Employer duties with 14 staff

- If Kettle & Fern puts a **high-risk AI system** into service at the workplace, it must inform workers’ representatives and affected workers before using it (`ai-act.txt:1027`).
- Using AI for recruitment, selection, promotion, termination, task allocation or performance monitoring can make it high-risk under Annex III (`ai-act.txt:2382-2386`), which then brings provider or deployer duties (`ai-act.txt:872-896`, `ai-act.txt:1019-1038`).
- Employee personal data remains GDPR-governed; Member States may adopt specific employment rules by law or collective agreement (`gdpr.txt:1734-1736`). The <250-employee record-keeping derogation is narrow and may not apply to regular HR processing (`gdpr.txt:898`).
- Staff using AI should receive AI literacy measures (`ai-act.txt:596`).

## 11. What is left to national law or later acts

- AI Act: Member States designate authorities and run sandboxes (`ai-act.txt:1401`, `ai-act.txt:1696`); the Commission issues guidelines and delegated acts, including on high-risk classification (`ai-act.txt:666`). National law governs authorisations for real-time remote biometric identification (`ai-act.txt:638`). Penalties are laid down by Member States (`ai-act.txt:2009`).
- GDPR: national law can set employment rules (`gdpr.txt:1734`), restrictions (`gdpr.txt:770`), and procedural/fine rules for public authorities (`gdpr.txt:1712`).
- Data Act: Member States designate competent authorities and data coordinators (`data-act.txt:975-1014`), penalties are national (`data-act.txt:1036`), and dispute-settlement bodies are certified at national level (`data-act.txt:539`).
- Product Liability: Member States transpose by 9 December 2026 (`product-liability.txt:424`); compensation calculation and non-material damages follow national law (`product-liability.txt:256`); Member States may derogate from the development-risk defence in limited ways (`product-liability.txt:399-410`).
- Copyright: the Directive is addressed to Member States and requires transposition (`copyright-dsm.txt:492`, `copyright-dsm.txt:505`).

## 12. What this corpus does not cover

- **ViDA, VAT and e-invoicing**: no ViDA or e-invoicing text is present in this corpus, so I cannot state what changes for invoicing or VAT.
- **Cyber Resilience Act**: no CRA text is present, so I cannot state its obligations or dates for the scale or app.
- **ePrivacy Directive**: the GDPR refers to Directive 2002/58/EC, but its rules on cookies are not reproduced (`gdpr.txt:368`).
- **Hungarian national law**: the corpus is EU legislation only; it does not give Hungarian employment, procedural or penalty rules.
- **SME thresholds**: the corpus refers to Recommendation 2003/361/EC but does not reproduce its definitions (`data-act.txt:27`).
- **Commission guidelines and standards**: the AI Act provides for later guidelines and standards (`ai-act.txt:666`, `ai-act.txt:1975-1990`); their content is not in the corpus.

```json
{"findings": [
  {"id": "F1", "claim": "Kettle & Fern is the provider of the recipe assistant AI system and a downstream provider integrating a third-party model; it is not automatically the provider of the general-purpose AI model itself.", "severity": "high", "evidence": [
    {"location": "ai-act.txt:441", "quote": "‘provider’ means a natural or legal person, public authority, agency or other body that develops an AI system or a general-purpose AI model or that has an AI system or a general-purpose AI model developed and places it on the market or puts the AI system into service under its own name or trademark, whether for payment or free of charge;"},
    {"location": "ai-act.txt:593", "quote": "‘downstream provider’ means a provider of an AI system, including a general-purpose AI system, which integrates an AI model, regardless of whether the AI model is provided by themselves and vertically integrated or provided by another entity based on contractual relations."}
  ]},
  {"id": "F2", "claim": "The AI Act's transparency duties for the app include telling people they are interacting with AI and marking generated content, and those Article 50 duties apply from 2 August 2026.", "severity": "high", "evidence": [
    {"location": "ai-act.txt:1290", "quote": "Providers shall ensure that AI systems intended to interact directly with natural persons are designed and developed in such a way that the natural persons concerned are informed that they are interacting with an AI system, unless this is obvious from the point of view of a natural person who is reasonably well-informed, observant and circumspect, taking into account the circumstances and the context of use."},
    {"location": "ai-act.txt:1291", "quote": "Providers of AI systems, including general-purpose AI systems, generating synthetic audio, image, video or text content, shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated."},
    {"location": "ai-act.txt:2199", "quote": "It shall apply from 2 August 2026."}
  ]},
  {"id": "F3", "claim": "High-risk duties are triggered only by Article 6/Annex III or product legislation; a recipe assistant is not listed, but AI used for employment, worker management or performance monitoring can be high-risk.", "severity": "high", "evidence": [
    {"location": "ai-act.txt:653", "quote": "In addition to the high-risk AI systems referred to in paragraph 1, AI systems referred to in Annex III shall be considered to be high-risk."},
    {"location": "ai-act.txt:2382", "quote": "Employment, workers’ management and access to self-employment:"},
    {"location": "ai-act.txt:2386", "quote": "AI systems intended to be used to make decisions affecting terms of work-related relationships, the promotion or termination of work-related contractual relationships, to allocate tasks based on individual behaviour or personal traits or characteristics or to monitor and evaluate the performance and behaviour of persons in such relationships."}
  ]},
  {"id": "F4", "claim": "SME-specific AI Act measures include priority and free access to sandboxes, reduced conformity-assessment fees, simplified technical documentation and lower fine caps; some simplifications depend on high-risk or microenterprise status.", "severity": "medium", "evidence": [
    {"location": "ai-act.txt:1549", "quote": "provide SMEs, including start-ups, having a registered office or a branch in the Union, with priority access to the AI regulatory sandboxes, to the extent that they fulfil the eligibility conditions and selection criteria;"},
    {"location": "ai-act.txt:1448", "quote": "that access to the AI regulatory sandboxes is free of charge for SMEs, including start-ups, without prejudice to exceptional costs that national competent authorities may recover in a fair and proportionate manner;"},
    {"location": "ai-act.txt:1556", "quote": "The specific interests and needs of the SME providers, including start-ups, shall be taken into account when setting the fees for conformity assessment under Article 43, reducing those fees proportionately to their size, market size and other relevant indicators."},
    {"location": "ai-act.txt:2028", "quote": "In the case of SMEs, including start-ups, each fine referred to in this Article shall be up to the percentages or amount referred to in paragraphs 3, 4 and 5, whichever thereof is lower."}
  ]},
  {"id": "F5", "claim": "GDPR applies now and makes Kettle & Fern a controller for most customer and employee data; there is no general SME exemption, only a narrow record-keeping derogation below 250 employees.", "severity": "high", "evidence": [
    {"location": "gdpr.txt:416", "quote": "‘controller’ means the natural or legal person, public authority, agency or other body which, alone or jointly with others, determines the purposes and means of the processing of personal data;"},
    {"location": "gdpr.txt:898", "quote": "The obligations referred to in paragraphs 1 and 2 shall not apply to an enterprise or an organisation employing fewer than 250 persons unless the processing it carries out is likely to result in a risk to the rights and freedoms of data subjects, the processing is not occasional, or the processing includes special categories of data as referred to in Article 9(1) or personal data relating to criminal convictions and offences referred to in Article 10."},
    {"location": "gdpr.txt:1794", "quote": "It shall apply from 25 May 2018."}
  ]},
  {"id": "F6", "claim": "The Data Act covers the connected scale and related app from 12 September 2025, with Article 3(1) design duties applying to products placed on the market after 12 September 2026; a micro/small-enterprise exemption may apply but is fact-dependent.", "severity": "high", "evidence": [
    {"location": "data-act.txt:293", "quote": "manufacturers of connected products placed on the market in the Union and providers of related services, irrespective of the place of establishment of those manufacturers and providers;"},
    {"location": "data-act.txt:342", "quote": "‘data holder’ means a natural or legal person that has the right or obligation, in accordance with this Regulation, applicable Union law or national legislation adopted in accordance with Union law, to use and make available data, including, where contractually agreed, product data or related service data which it has retrieved or generated during the provision of a related service;"},
    {"location": "data-act.txt:1148", "quote": "It shall apply from 12 September 2025."},
    {"location": "data-act.txt:1149", "quote": "The obligation resulting from Article 3(1) shall apply to connected products and the services related to them placed on the market after 12 September 2026."}
  ]},
  {"id": "F7", "claim": "Under the Product Liability Directive, software is a product and an own-brand company that has a product designed or manufactured can be a manufacturer; liability cannot be excluded by contract and applies to products placed after 9 December 2026.", "severity": "high", "evidence": [
    {"location": "product-liability.txt:174", "quote": "‘product’ means all movables, even if integrated into, or inter-connected with, another movable or an immovable; it includes electricity, digital manufacturing files, raw materials and software;"},
    {"location": "product-liability.txt:204", "quote": "has a product designed or manufactured, or who, by putting their name, trademark or other distinguishing features on that product, presents themselves as its manufacturer; or"},
    {"location": "product-liability.txt:157", "quote": "This Directive shall apply to products placed on the market or put into service after 9 December 2026."},
    {"location": "product-liability.txt:376", "quote": "Member States shall ensure that the liability of an economic operator pursuant to this Directive is not, in relation to the injured person, limited or excluded by a contractual provision or by national law."}
  ]},
  {"id": "F8", "claim": "For copyright, commercial text-and-data-mining relies on the Article 4 exception subject to rightholders' opt-out; the third-party model provider carries the AI Act copyright-policy and training-summary duties, but that does not clear Kettle & Fern's own copying or outputs.", "severity": "medium", "evidence": [
    {"location": "copyright-dsm.txt:249", "quote": "Member States shall provide for an exception or limitation to the rights provided for in Article 5(a) and Article 7(1) of Directive 96/9/EC, Article 2 of Directive 2001/29/EC, Article 4(1)(a) and (b) of Directive 2009/24/EC and Article 15(1) of this Directive for reproductions and extractions of lawfully accessible works and other subject matter for the purposes of text and data mining."},
    {"location": "copyright-dsm.txt:251", "quote": "The exception or limitation provided for in paragraph 1 shall apply on condition that the use of works and other subject matter referred to in that paragraph has not been expressly reserved by their rightholders in an appropriate manner, such as machine-readable means in the case of content made publicly available online."},
    {"location": "ai-act.txt:1334", "quote": "put in place a policy to comply with Union law on copyright and related rights, and in particular to identify and comply with, including through state-of-the-art technologies, a reservation of rights expressed pursuant to Article 4(3) of Directive (EU) 2019/790;"}
  ]},
  {"id": "F9", "claim": "The compliance calendar is staggered: AI Act prohibitions and AI literacy from 2 February 2025, general-purpose model duties from 2 August 2025, transparency and high-risk rules from 2 August 2026, Data Act from 12 September 2025/2026, and Product Liability from 9 December 2026.", "severity": "high", "evidence": [
    {"location": "ai-act.txt:2202", "quote": "Chapters I and II shall apply from 2 February 2025;"},
    {"location": "ai-act.txt:2204", "quote": "Chapter III Section 4, Chapter V, Chapter VII and Chapter XII and Article 78 shall apply from 2 August 2025, with the exception of Article 101;"},
    {"location": "ai-act.txt:2199", "quote": "It shall apply from 2 August 2026."},
    {"location": "data-act.txt:1148", "quote": "It shall apply from 12 September 2025."},
    {"location": "product-liability.txt:157", "quote": "This Directive shall apply to products placed on the market or put into service after 9 December 2026."}
  ]},
  {"id": "F10", "claim": "As an employer, Kettle & Fern must inform workers' representatives and affected workers before putting a high-risk AI system into service at the workplace; GDPR employment rules and the narrow record-keeping derogation also apply.", "severity": "medium", "evidence": [
    {"location": "ai-act.txt:1027", "quote": "Before putting into service or using a high-risk AI system at the workplace, deployers who are employers shall inform workers’ representatives and the affected workers that they will be subject to the use of the high-risk AI system."},
    {"location": "gdpr.txt:1734", "quote": "Member States may, by law or by collective agreements, provide for more specific rules to ensure the protection of the rights and freedoms in respect of the processing of employees' personal data in the employment context,"},
    {"location": "gdpr.txt:898", "quote": "The obligations referred to in paragraphs 1 and 2 shall not apply to an enterprise or an organisation employing fewer than 250 persons unless the processing it carries out is likely to result in a risk to the rights and freedoms of data subjects, the processing is not occasional, or the processing includes special categories of data as referred to in Article 9(1) or personal data relating to criminal convictions and offences referred to in Article 10."}
  ]}
]}
```
