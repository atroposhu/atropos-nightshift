---
type: research
origin: planner round 2
model: subq-savant-1.4
sources:
  - accessibility-act.txt
  - dsa.txt
  - eidas.txt
  - eidas2.txt
  - gdpr.txt
---

# eIDAS, e-signatures and the EU Digital Identity Wallet for the shop and app

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** What does eIDAS, as amended by the European Digital Identity Framework, require of us when the shop accepts electronic identification and signatures or the app offers the EU Digital Identity Wallet, and what accessibility duties attach to the wallet?

**Why the planner asked.** No report covers eIDAS or the wallet, although the shop authenticates users and the wallet is a new, accessibility-relevant identification means for cross-border services.

Queued by [planner round 2](../planner/round-2.md).

## Report

### eIDAS, e-signatures and the EU Digital Identity Wallet

#### Short answer

- eIDAS does **not** regulate your kitchen scale, and it does **not** oblige a private web shop to accept national eIDs or a particular type of e-signature: its scope is notified electronic identification schemes and trust service providers established in the Union (eidas.txt:185), and its mutual-recognition duty is aimed at public-sector online services (eidas.txt:291-298).
- The wallet rules bite only if **you choose** to rely on the wallet. Then you are a "relying party" and must register before relying on it (eidas2.txt:436; eidas2.txt:222).
- The **mandatory** acceptance duty for private relying parties is conditional and has an exception for micro and small enterprises (eidas2.txt:498). Whether you are a "small enterprise" depends on Recommendation 2003/361, which is not reproduced in the corpus; what the corpus does show is that you are **not** a microenterprise under the EAA definition, because you have 14 people and EUR 2.1 million turnover (accessibility-act.txt:342).
- The wallet's own accessibility duty sits on the wallet provider, not on your app (eidas2.txt:430).

#### 1. eIDAS does not cover the scale

- eIDAS applies to electronic identification schemes notified by a Member State and to trust service providers established in the Union (eidas.txt:185).
- Its definition of "product" means hardware or software intended to be used for the provision of trust services (eidas.txt:238) - not a consumer kitchen scale.
- If you use a qualified trust service provider to sign or seal invoices, that provider is the regulated entity, not you (eidas.txt:185).
- What product-safety rules apply to a scale made by a contract factory outside the EU is a different question (CRA, product liability, etc.) and is outside this report.

#### 2. The shop accepting eID and e-signatures

- The cross-border recognition rule in Article 6 applies where national law or administrative practice requires eID to access a **public-sector** online service (eidas.txt:291). Your web shop is a private service, so it is not obliged to accept national eIDs.
- Private-sector use is voluntary and merely encouraged: Member States "should encourage the private sector to voluntarily use electronic identification means under a notified scheme" (eidas.txt:50).
- For e-signatures, Article 25 says an electronic signature cannot be denied legal effect or admissibility in evidence solely because it is electronic (eidas.txt:604), and a qualified electronic signature has the equivalent legal effect of a handwritten signature (eidas.txt:605).
- A qualified electronic signature based on a qualified certificate issued in one Member State must be recognised as qualified in all other Member States (eidas.txt:606).
- Article 25 does not force you to accept a given signature format in a private contract; it limits the legal-effect arguments you can use once a signature is used (eidas.txt:604-606).

#### 3. Offering the wallet in the app or shop

There are two very different readings of "offers the wallet".

**(a) You accept the wallet that customers already have.** Then you are a relying party:

- "relying party" means a person that relies upon electronic identification, European Digital Identity Wallets or other electronic identification means, or upon a trust service (eidas2.txt:222).
- You must register in the Member State where you are established - for you, Hungary (eidas2.txt:436).
- The registration must be cost-effective and proportionate to risk, and you must give at least your identity, contact details and the intended use of the wallet, including the data you will request (eidas2.txt:437-447).
- You may not ask users for data beyond what you declared (eidas2.txt:448).
- You must identify yourself to the user (eidas2.txt:453) and you are responsible for authenticating and validating the data and attestations requested from the wallet (eidas2.txt:454).

**(b) You provide the wallet itself.** That is a Member-State-led, heavily regulated activity:

- Each Member State must provide at least one wallet (eidas2.txt:322).
- It may be provided directly by a Member State, under a mandate, or independently but recognised by that Member State (eidas2.txt:323-329).
- Wallets must be certified by conformity assessment bodies designated by Member States (eidas2.txt:459), and their providers are supervised (eidas2.txt:980-982).

For a 14-person scale company, (a) is the realistic path; (b) would mean becoming a certified wallet provider.

**What is mandatory for private relying parties?**

- Public-sector bodies must accept wallets for their online services (eidas2.txt:497).
- Private relying parties that are required by Union or national law - or by contract - to use strong user authentication must also accept wallets, but only on the user's voluntary request and no later than 36 months from entry into force of the wallet implementing acts, with an exception for micro and small enterprises (eidas2.txt:498).
- Very large online platforms must accept wallets for user authentication, but that category starts at 45 million average monthly active recipients (eidas2.txt:499; dsa.txt:845) - far beyond your size.
- The wallet's use is voluntary, and access to services must not be restricted or made disadvantageous for people who do not use it; other identification means must remain possible (eidas2.txt:409).
- GDPR applies alongside the wallet rules (eidas2.txt:199), including the data-protection measures in the wallet provisions (eidas2.txt:415).

#### 4. Accessibility

- Wallets "shall be made accessible for use, by persons with disabilities, on an equal basis with other users, in accordance with Directive (EU) 2019/882" (eidas2.txt:430). That is a duty on the wallet provider, not on a relying party.
- Recital 43 says persons with disabilities should be able to use wallets, trust services and end-user products used in the provision of those services on an equal basis with other users (eidas2.txt:105).
- Article 15 of eIDAS, as replaced in 2024, requires electronic identification means, trust services and end-user products used in those services to be in plain and intelligible language, in line with the UN CRPD and the EAA (eidas2.txt:586). The older, weaker "where feasible" formula is the one in the 2014 text (eidas.txt:456).
- Article 15 concerns those who **provide** eID means or trust services; merely accepting a wallet in your app does not make your app an "end-user product used in the provision" of those services (eidas2.txt:586).
- Separately, the EAA applies to e-commerce services offered to consumers after 28 June 2025 (accessibility-act.txt:258; accessibility-act.txt:280). The microenterprise exemption for services (accessibility-act.txt:405) does not apply to you, because a microenterprise employs fewer than 10 persons and has turnover of at most EUR 2 million (accessibility-act.txt:342).
- The EAA's product list covers computers, self-service terminals, terminal equipment and e-readers (accessibility-act.txt:235-257); it does not mention kitchen scales. Whether a free recipe app is itself an in-scope service is not stated in the corpus - only the e-commerce service clearly is (accessibility-act.txt:280).

#### 5. Dates to watch

- **21 November 2024**: Commission implementing acts on wallet standards and specifications were due (eidas2.txt:432).
- **36 months after those implementing acts enter into force**: deadline for private relying parties that are required by law or contract to use strong authentication and are not micro or small enterprises (eidas2.txt:498).
- **28 June 2025**: EAA obligations apply to services, including e-commerce (accessibility-act.txt:258).
- **21 May 2026**: qualified trust service providers granted status before 20 May 2024 must submit a conformity assessment report on the new identity-verification rules (eidas2.txt:1136); remote signing/sealing management can continue without qualified status only until then (eidas2.txt:1135).
- **21 May 2027**: legacy secure signature creation devices certified under Directive 1999/93/EC cease to be treated as qualified (eidas2.txt:1133).
- **20 days after publication**: entry into force of the 2024 Regulation (eidas2.txt:1143).

#### 6. What this report does not cover

- The AI Act, the Cyber Resilience Act, the Product Liability Directive, VAT/ViDA and e-invoicing, and employment law. The corpus contains only eIDAS, eIDAS2, DSA, GDPR and the EAA. Nothing in the eIDAS texts changes VAT invoicing rules; the ViDA texts are not in the corpus.
- The question whether your recipe assistant makes you a "provider" or "deployer" under the AI Act is not an eIDAS question and cannot be answered from these documents.

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | eIDAS applies to notified electronic identification schemes and trust service providers established in the Union; it does not impose product rules on your kitchen scales. | [`eidas.txt:185`](../../corpus/eidas.txt#L185) | verified | holds |
| F2 | The cross-border recognition duty for electronic identification applies only where national law or administrative practice requires eID for a public-sector online service, so your private web shop is not obliged to accept national eIDs. | [`eidas.txt:291`](../../corpus/eidas.txt#L291) | verified | holds |
| F3 | Private-sector use of notified eID is voluntary; Member States are only asked to encourage it. | [`eidas.txt:50`](../../corpus/eidas.txt#L50) | verified | holds |
| F4 | You cannot deny an electronic signature legal effect or admissibility solely because it is electronic, and a qualified electronic signature must be treated as equivalent to a handwritten signature. | [`eidas.txt:604`](../../corpus/eidas.txt#L604)<br>[`eidas.txt:605`](../../corpus/eidas.txt#L605) | verified | holds |
| F5 | The 2024 amendment strengthened Article 15: eID means, trust services and end-user products used in them must be provided in plain language in line with the UN CRPD and the EAA, replacing the old 'where feasible' formula. | [`eidas2.txt:586`](../../corpus/eidas2.txt#L586)<br>[`eidas.txt:456`](../../corpus/eidas.txt#L456) | verified | holds |
| F6 | Mandatory wallet acceptance for private relying parties is conditional: it applies only where Union or national law or a contract requires strong user authentication, only on the user's voluntary request, and only 36 months after the wallet implementing acts enter into force; micro and small enterprises are excepted. | [`eidas2.txt:497`](../../corpus/eidas2.txt#L497)<br>[`eidas2.txt:498`](../../corpus/eidas2.txt#L498) | verified | holds |
| F7 | The special wallet-acceptance duty for very large online platforms does not apply to you: that category starts at 45 million average monthly active recipients in the Union. | [`dsa.txt:845`](../../corpus/dsa.txt#L845) | verified | holds |
| F8 | If you choose to rely on wallets in the app, you must register as a relying party in Hungary before doing so and may not request data beyond what you declared. | [`eidas2.txt:436`](../../corpus/eidas2.txt#L436)<br>[`eidas2.txt:448`](../../corpus/eidas2.txt#L448) | verified | holds |
| F9 | Offering wallet login must not disadvantage users who decline it; wallet use is voluntary and access by other identification means must remain possible. | [`eidas2.txt:409`](../../corpus/eidas2.txt#L409) | verified | holds |
| F10 | The accessibility duty for the wallet itself falls on the wallet provider, which must make it accessible to persons with disabilities on an equal basis in line with the EAA. | [`eidas2.txt:430`](../../corpus/eidas2.txt#L430)<br>[`eidas2.txt:105`](../../corpus/eidas2.txt#L105) | verified | holds |
| F11 | Providing a wallet yourselves would be a heavily regulated activity: Member States must provide at least one, independent providers need Member State recognition, and wallets need certification by designated bodies. | [`eidas2.txt:322`](../../corpus/eidas2.txt#L322)<br>[`eidas2.txt:329`](../../corpus/eidas2.txt#L329)<br>[`eidas2.txt:459`](../../corpus/eidas2.txt#L459) | verified | holds |
| F12 | You are not a microenterprise under the EAA definition (fewer than 10 persons and EUR 2 million), so the EAA microenterprise exemption for services does not apply to your shop or app. | [`accessibility-act.txt:342`](../../corpus/accessibility-act.txt#L342)<br>[`accessibility-act.txt:405`](../../corpus/accessibility-act.txt#L405) | verified | holds |
| F13 | Transitional protections for legacy eIDAS devices and for remote signing management end on 21 May 2026/2027, so existing certificates and signing arrangements should be reviewed before then. | [`eidas2.txt:1133`](../../corpus/eidas2.txt#L1133)<br>[`eidas2.txt:1136`](../../corpus/eidas2.txt#L1136) | verified | holds |

Quotes verified: 22 of 22.

Citations in the text: 63 of 63 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review summary

I checked all thirteen findings against the cited lines. **All thirteen hold**; none misreads its source. The weakest citation is F13: the claim that remote signing management protection ends on 21 May 2026 is supported by `eidas2.txt:1135`, but the JSON cites `eidas2.txt:1136` (a conformity-assessment report deadline) for that half of the claim, so the evidence list should be corrected even though the statement is right.

The report is accurate but narrow. It does not use several parts of the corpus that matter most to a 14-person shop and app: the GDPR simplifications that actually help them (record-keeping), the GDPR duties that do not go away (breach notification, the US cloud host), the EAA transition and the concrete service-provider duties, the DSA's limited reach, and the fact that the wallet itself will be free to natural persons.

Format note: a few quotes drop a leading paragraph number ("1. ", "2. ", "5. ") or a list marker; each is still a verbatim substring of the cited line, so they should pass a substring check, but exact-string checkers may be stricter.
