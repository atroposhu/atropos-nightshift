---
type: research
origin: seed
model: subq-savant-1.4
sources:
  - consumer-rights.txt
  - data-act.txt
  - dsa.txt
  - ecommerce.txt
  - eprivacy.txt
  - gdpr.txt
  - omnibus.txt
---

# Personal data and online duties of a small web shop

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** The company in the brief sells to consumers through its own web shop with cookies, a newsletter and a US
cloud host. Which obligations does it carry under these acts (information duties, consent, records, data
access and sharing, notice-and-action, consumer information), which of them have SME or microenterprise
exemptions, and where do the acts overlap or pull in different directions?

## Report

### Personal-data and online duties of the web shop

**Scope note.** This is based only on the documents in the corpus: GDPR, ePrivacy, DSA, the E-Commerce Directive, the Consumer Rights Directive, the Omnibus Directive and the Data Act. The corpus contains no text of the AI Act, Cyber Resilience Act, Product Liability Directive or VAT/ViDA rules, so I cannot answer those parts of the brief from these documents.

#### 1. Which regimes apply, and when

- The GDPR applies to your customer and newsletter data and has applied since **25 May 2018** (gdpr.txt:1794).
- The ePrivacy Directive is a directive: Member States had to transpose it by **31 October 2003** (eprivacy.txt:161), so the exact cookie and marketing rules you face depend on Hungarian law as much as on the directive text (eprivacy.txt:98).
- The DSA applies from **17 February 2024** (dsa.txt:1668) and covers intermediary services offered to recipients in the Union, wherever the provider is established (dsa.txt:356).
- The E-Commerce Directive still supplies general information and online-contracting duties (ecommerce.txt:148-158), while the DSA deleted its Articles 12 to 15 on intermediary liability (dsa.txt:1628).
- The Consumer Rights Directive governs your distance contracts with consumers (consumer-rights.txt:268); the Omnibus amendments apply from **28 May 2022** (omnibus.txt:512).
- The Data Act applies from **12 September 2025** (data-act.txt:1148).

#### 2. DSA: what a small shop must do, and what it is excused from

- Framing matters: hosting is "the storage of information provided by, and at the request of, a recipient of the service" (dsa.txt:406). A shop that only displays its own product pages is not hosting anyone else's information; if it hosts customer reviews or other consumer content, it is a hosting service (dsa.txt:406).
- It becomes an "online platform" only if it also disseminates stored information to the public at the recipient's request (dsa.txt:410).
- If you are a hosting service, notice-and-action is mandatory with no size exemption: you must provide mechanisms allowing any person to notify specific items as illegal content (dsa.txt:583), and the mechanism should make it easy to include a substantiated explanation, the exact URL, the notifier's name and email, and a bona fide statement (dsa.txt:584-592).
- A sufficiently precise notice can give you actual knowledge, after which you must act expeditiously to keep the hosting liability exemption (dsa.txt:470-474, dsa.txt:593).
- Whenever you restrict content, you owe the affected recipient a clear and specific statement of reasons (dsa.txt:599), including the facts relied on, any automated means used, and redress options (dsa.txt:610-622).
- Hosting providers must also tell law-enforcement authorities about suspected criminal offences involving a threat to life or safety (dsa.txt:627).
- All intermediary services must publish terms and conditions covering content restrictions and moderation tools (dsa.txt:558) and designate points of contact (dsa.txt:542, dsa.txt:547).
- The platform-specific duties are disapplied for micro and small enterprises: Section 3 (Articles 20-28) does not apply, except Article 24(3) (dsa.txt:634), and the marketplace rules in Section 4 (Articles 30-32) do not apply either (dsa.txt:794). Transparency reporting under Article 15 is also disapplied for micro and small enterprises that are not very large online platforms (dsa.txt:577).
- Those exclusions do **not** remove the notice-and-action, statement-of-reasons and terms-and-conditions duties, which sit in Sections 1 and 2 (dsa.txt:583, dsa.txt:599).
- The DSA imposes no general monitoring obligation (dsa.txt:483), but fines can reach **6% of worldwide annual turnover** (dsa.txt:1266).

#### 3. GDPR: duties that apply regardless of headcount

- You must follow the principles of lawfulness, fairness and transparency, purpose limitation, data minimisation, accuracy, storage limitation, and integrity and confidentiality, and be able to demonstrate compliance (gdpr.txt:475-486).
- Order and delivery processing can rely on contract necessity (gdpr.txt:493); newsletter and non-essential cookie tracking need consent (gdpr.txt:491) or another lawful basis; other uses need a carefully assessed legitimate interest (gdpr.txt:501).
- Consent must be freely given, specific, informed and unambiguous (gdpr.txt:424), and withdrawal must be as easy as giving it (gdpr.txt:525).
- You must provide the Article 13 information when collecting data directly from customers (gdpr.txt:589-614) and the Article 14 information when data come from others (gdpr.txt:619-663), and answer data-subject requests within one month (gdpr.txt:574).
- Records of processing are required (gdpr.txt:872). The exemption for enterprises with fewer than 250 employees does **not** apply where processing is not occasional (gdpr.txt:898) - a permanent web shop is likely to be in that position, so plan to keep records.
- A data protection officer is mandatory only where core activities require regular and systematic monitoring on a large scale (gdpr.txt:1001) or large-scale special-category processing (gdpr.txt:1003); a 14-person company should document its assessment rather than assume.
- A data protection impact assessment is required where processing is likely to result in a high risk (gdpr.txt:949), particularly systematic and extensive profiling with significant effects (gdpr.txt:953) or large-scale special-category data (gdpr.txt:955). If the scale and app data are used to infer health status, that is broadly "data concerning health" (gdpr.txt:432) and needs assessment.
- Personal-data breaches must be notified to the supervisory authority within 72 hours where feasible (gdpr.txt:920).
- The US cloud host, and the AI model provider if it processes on your behalf, need an Article 28(3) processor contract (gdpr.txt:842), and processors may act only on documented instructions, including on transfers (gdpr.txt:844).
- Transfers outside the EEA need a Chapter V basis: an adequacy decision (gdpr.txt:1127), Article 46 safeguards such as standard contractual clauses (gdpr.txt:1145), or a specific derogation (gdpr.txt:1210).
- The corpus contains the transfer articles but **not** the Commission's adequacy decisions, so whether a US transfer can rely on adequacy must be checked against the current list; otherwise Article 46 safeguards are needed (gdpr.txt:1145).
- Fines for breaches of the basic principles and data-subject rights can reach **4% of worldwide turnover or EUR 20 million**, whichever is higher (gdpr.txt:1700).

#### 4. Cookies and newsletter

- Under ePrivacy, storing or accessing information on a user's terminal equipment is allowed only if the user receives clear and comprehensive information and a right to refuse (eprivacy.txt:98).
- The only built-in exemptions are technical storage necessary for transmission, or storage strictly necessary to provide an information-society service explicitly requested by the user (eprivacy.txt:98).
- For email marketing, prior consent of subscribers is the default rule (eprivacy.txt:140).
- The "soft opt-in" lets a trader that obtained contact details in a sale email about its own similar products or services, provided the customer was given a clear and distinct chance to object at collection and in every message (eprivacy.txt:141).
- Hiding the sender's identity or omitting a valid opt-out address is prohibited (eprivacy.txt:143).
- The GDPR adds an absolute right to object to direct marketing, after which the data must no longer be processed for it (gdpr.txt:749-750).
- The ePrivacy text still defines consent by reference to Directive 95/46/EC (eprivacy.txt:82); the GDPR's consent standard is set out separately (gdpr.txt:424), and the Hungarian supervisory authority's position on cookies is national practice not contained here.
- Where ePrivacy already imposes a specific obligation with the same objective, the GDPR does not add another (gdpr.txt:1773).

#### 5. Consumer information and withdrawal

- Before a consumer is bound by a distance contract you must give the Article 6(1) information clearly and comprehensibly (consumer-rights.txt:268), including the withdrawal right and model form (consumer-rights.txt:284), return costs (consumer-rights.txt:286), contract duration (consumer-rights.txt:298), and functionality/interoperability of digital content (consumer-rights.txt:304-306).
- Consumers have 14 days to withdraw from a distance contract (consumer-rights.txt:349), and **you** bear the burden of proving the information duties were met (consumer-rights.txt:317).
- The digital-content exception to withdrawal applies only with prior express consent, acknowledgement of loss of the right, and the trader's confirmation (consumer-rights.txt:447).
- The Omnibus added a duty to disclose where a price was personalised by automated decision-making (omnibus.txt:361), and strengthened penalties: where fines are imposed under Regulation (EU) 2017/2394, the maximum must be at least **4% of annual turnover** in the Member State(s) concerned (omnibus.txt:474).
- The Omnibus also prohibits fake reviews and misrepresenting reviews, and requires disclosure of how reviews are verified (omnibus.txt:232, omnibus.txt:276-278).
- The E-Commerce Directive still requires provider information (ecommerce.txt:148-158), commercial-communication transparency (ecommerce.txt:163-167), and pre-order information plus acknowledgement of orders (ecommerce.txt:190-204).
- The EUR 50 small-value carve-out in the Consumer Rights Directive applies only to off-premises contracts, not distance sales (consumer-rights.txt:234).

#### 6. Data access and sharing

- GDPR data portability applies only where processing is based on consent or contract and carried out automatically (gdpr.txt:736-740).
- The Data Act applies from 12 September 2025 (data-act.txt:1148), and its connected-product obligation applies to products placed on the market after **12 September 2026** (data-act.txt:1149).
- However, Chapter II's access obligations do not apply to data generated by connected products designed by a microenterprise or small enterprise (data-act.txt:507). On the brief's figures you should confirm you qualify; if you do, this is major relief for the scale.
- That exemption is only from Chapter II. For public-sector requests for exceptional need, small enterprises are exempt from the non-emergency limb (data-act.txt:641), but can still be required to provide data in a public emergency (data-act.txt:634-640) and can claim compensation for that (data-act.txt:727).
- As a cloud customer, you have switching rights; from **12 January 2027** your provider may not impose switching charges (data-act.txt:833).
- Unfair contract terms in B2B data-sharing contracts are not binding (data-act.txt:595), and this applies to contracts concluded after 12 September 2025 (data-act.txt:1151).
- Where the Data Act and data-protection law conflict, the data-protection law prevails (data-act.txt:307).

#### 7. Where the acts overlap or pull in different directions

- Size relief is uneven. The DSA gives small platforms substantial exclusions (dsa.txt:634, dsa.txt:794) and the Data Act exempts small enterprises from Chapter II (data-act.txt:507), but the GDPR has no general SME exemption beyond record-keeping (gdpr.txt:898). Do not assume a small company is "exempt" across the board.
- The DSA exclusion does not cover notice-and-action or statements of reasons (dsa.txt:583, dsa.txt:599), so hosting duties survive where platform duties do not.
- On interface design, the DSA's dark-pattern rule (dsa.txt:752) sits in Section 3 and is disapplied for small platforms (dsa.txt:634); the GDPR consent standard still applies (gdpr.txt:424).
- A single customer review can trigger both regimes: the DSA requires a statement of reasons when you restrict it (dsa.txt:599), while the GDPR gives the data subject access, rectification and erasure rights (gdpr.txt:666, gdpr.txt:690, gdpr.txt:693). You need a process that satisfies both.
- The CRD's digital-content withdrawal exception (consumer-rights.txt:447) and GDPR portability (gdpr.txt:736) are different tools: withdrawal ends the contract, portability transfers data.
- Personalised pricing must be disclosed under the Omnibus (omnibus.txt:361); if it amounts to a solely automated decision with legal or similarly significant effects, GDPR Article 22 constrains it (gdpr.txt:756).
- The Data Act's small-enterprise exemption can be lost if you have a non-small partner or linked enterprise (data-act.txt:507) - a corporate-structure point the brief does not settle.
- The DSA is an internal-market regulation for intermediary services, not a privacy statute (dsa.txt:346); the GDPR remains the privacy baseline (gdpr.txt:374).

#### 8. Dates to diarise

- GDPR: 25 May 2018 (gdpr.txt:1794).
- E-Commerce Directive transposition: 17 January 2002 (ecommerce.txt:275); ePrivacy transposition: 31 October 2003 (eprivacy.txt:161).
- Consumer Rights Directive: apply from 13 June 2014 (consumer-rights.txt:503); Omnibus measures: 28 May 2022 (omnibus.txt:512).
- DSA: 17 February 2024 (dsa.txt:1668).
- Data Act: 12 September 2025 (data-act.txt:1148); connected-product duty: 12 September 2026 (data-act.txt:1149); no switching charges: 12 January 2027 (data-act.txt:833); Chapter IV applies to certain pre-existing contracts from 12 September 2027 (data-act.txt:1152-1156).
- These documents contain no obligation of yours starting in 2028, 2029 or 2030; the 2028 Data Act date is an evaluation by the Commission (data-act.txt:1115), not a company duty.

#### 9. What this does not cover

- VAT and e-invoicing, including ViDA: none of these documents contains VAT rules.
- The AI Act, Cyber Resilience Act and Product Liability Directive: not in the corpus. Whether the recipe assistant makes you a "provider" or "deployer" cannot be answered here.
- Product-safety roles (importer/manufacturer/distributor) for the scale: these come from product-safety law, not the acts here; the DSA and GDPR roles are different questions.
- National Hungarian law: ePrivacy is transposed nationally (eprivacy.txt:161), the GDPR leaves child-consent ages and employment rules to Member States (gdpr.txt:529-530, gdpr.txt:1734), and the CRD leaves general contract law untouched (consumer-rights.txt:235).
- Whether your shop actually qualifies as an "online platform" depends on its specific features, such as reviews or marketplace functions (dsa.txt:410).
- Employment law beyond data protection: GDPR Article 88 only permits Member States to specify rules (gdpr.txt:1734).

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | Even as a small company, you must operate a notice-and-action mechanism if you host content for users, such as customer reviews. | [`dsa.txt:583`](../../corpus/dsa.txt#L583) | verified | holds |
| F2 | The DSA's platform-specific and marketplace duties do not apply to micro or small online platforms, but the basic hosting duties do. | [`dsa.txt:634`](../../corpus/dsa.txt#L634)<br>[`dsa.txt:794`](../../corpus/dsa.txt#L794) | verified | holds |
| F3 | You will probably still need GDPR records of processing despite having 14 staff, because the under-250 employee exemption does not apply to non-occasional processing. | [`gdpr.txt:898`](../../corpus/gdpr.txt#L898) | verified | holds |
| F4 | Non-essential cookies require clear information and a right to refuse; only technical or strictly necessary storage is exempt. | [`eprivacy.txt:98`](../../corpus/eprivacy.txt#L98) | verified | holds |
| F5 | Newsletter marketing needs prior consent; the soft opt-in only covers your own similar products to existing customers and must offer an easy objection in every message. | [`eprivacy.txt:140`](../../corpus/eprivacy.txt#L140)<br>[`eprivacy.txt:141`](../../corpus/eprivacy.txt#L141) | verified | holds |
| F6 | Sending customer data to a US cloud host is a third-country transfer needing an adequacy decision or Article 46 safeguards; the corpus lacks the adequacy list, so verify it. | [`gdpr.txt:1145`](../../corpus/gdpr.txt#L1145)<br>[`gdpr.txt:1127`](../../corpus/gdpr.txt#L1127) | verified | holds |
| F7 | Your web shop must give the full Article 6(1) pre-contract information and a 14-day withdrawal right for distance contracts. | [`consumer-rights.txt:268`](../../corpus/consumer-rights.txt#L268)<br>[`consumer-rights.txt:349`](../../corpus/consumer-rights.txt#L349) | verified | holds |
| F8 | The Omnibus amendments require disclosure of personalised pricing and allow fines of at least 4% of turnover in cross-border enforcement cases. | [`omnibus.txt:361`](../../corpus/omnibus.txt#L361)<br>[`omnibus.txt:474`](../../corpus/omnibus.txt#L474) | verified | holds |
| F9 | The Data Act's product-data access obligations likely do not apply to your scale because a small enterprise designed it, unless you have a non-small partner or linked enterprise. | [`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified | unclear |
| F10 | The Data Act's connected-product duty starts 12 September 2026, and switching charges against cloud customers end 12 January 2027. | [`data-act.txt:1149`](../../corpus/data-act.txt#L1149)<br>[`data-act.txt:833`](../../corpus/data-act.txt#L833) | verified | holds |
| F11 | There is no general GDPR exemption for small firms; fines can reach 4% of worldwide turnover or EUR 20 million. | [`gdpr.txt:1700`](../../corpus/gdpr.txt#L1700) | verified | holds |
| F12 | Where the Data Act and data-protection law conflict, the data-protection law prevails. | [`data-act.txt:307`](../../corpus/data-act.txt#L307) | verified | holds |
| F13 | DSA fines can reach 6% of worldwide annual turnover. | [`dsa.txt:1266`](../../corpus/dsa.txt#L1266) | verified | holds |
| F14 | DPO and DPIA duties are risk-based rather than size-based; document the assessment. | [`gdpr.txt:1001`](../../corpus/gdpr.txt#L1001)<br>[`gdpr.txt:949`](../../corpus/gdpr.txt#L949) | verified | holds |

Quotes verified: 21 of 21.

### Flagged

- F9: review says unclear: The exemption is conditional on the small enterprise 'not [being] subcontracted to manufacture or design a connected product'. The brief says a contract factory manufactures the scale, so the exemption may be lost; the finding only mentions partner/linked enterprises and the corpus cannot resolve the subcontracting question.

Citations in the text: 119 of 119 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review summary

I checked every quoted line against the corpus. All saved quotes in F1–F14 are verbatim and the propositions they support are accurate **except F9**, which states the Data Act small-enterprise exemption as if the only risk were a non-small partner or linked enterprise. Article 7(1) of the Data Act also makes the exemption conditional on the small enterprise **not being subcontracted** to manufacture or design the connected product - and the brief says a contract factory manufactures the scale. That is a factual issue the corpus cannot settle, so F9 is "unclear", not "holds".

Everything else holds, with these nuances worth keeping:
- **F5 / F4**: the ePrivacy text in this corpus (Articles 5(3), 13) speaks of "information and a right to refuse" and "prior consent"; the consent definition at eprivacy.txt:82 still cross-refers to old Directive 95/46/EC, as the report itself notes.
- **F6**: the corpus contains GDPR Articles 44–49 but not the Commission's adequacy decisions, so "verify the current adequacy list" is correct advice, not a gap in the finding.
- **F8 / F13 / F11**: penalty ceilings are maximums, not automatic fines; the findings are accurate as ceilings.

Points the sources contain that the report did not surface: the "order with obligation to pay" button rule, the charge-shifting consequence of failing to disclose extra costs, the 12-month extension of the withdrawal period when the withdrawal information is omitted, the trader's 14-day reimbursement deadline, the Data Act's disapplication of the database right, and the 45-million-recipient threshold for VLOP obligations (irrelevant at the company's size).
