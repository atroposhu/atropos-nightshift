---
type: research
origin: seed
model: subq-savant-1.4
sources:
  - dac7.txt
  - ecommerce-vat-package.txt
  - einvoicing-directive.txt
  - late-payment.txt
  - vat-directive.txt
  - vat-implementing-regulation.txt
  - vida-directive.txt
  - vida-regulation.txt
---

# VAT, e-invoicing and digital reporting after ViDA

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** What changes for the company in the brief, a small cross-border supplier, with VAT in the Digital Age:
e-invoicing, digital reporting requirements, the timeline of application, the deemed-supplier rules for platforms,
and the existing simplifications (SME scheme, OSS, invoicing rules)? Separate what applies now from what applies
later, with dates.

## Report

### VAT, e-invoicing and digital reporting after ViDA

**Assumed facts:** Kettle & Fern Ltd is established in Hungary, sells kitchen scales B2C through its own web shop in nine Member States, and B2B to retailers in Austria and Germany; turnover is EUR 2.1 million (brief). Everything below is read from the five VAT-related texts in the corpus. The corpus's copy of the VAT Directive is the 2006 consolidated text (`vat-directive.txt`), so later amendments appear only through the amending directives included here.

---

#### 1. What applies to you now (2025)

**You are a taxable person because you are established in Hungary and supply goods for consideration.**
- `vat-directive.txt:714` – a taxable person is anyone who "independently, carries out in any place any economic activity, whatever the purpose or results of that activity".
- `vat-directive.txt:611` – supplies of goods for consideration within a Member State by a taxable person are subject to VAT (Article 2(1)(a)).

**Your B2C sales into other Member States are taxed where the goods end up.**
- `vat-directive.txt:851` – for goods dispatched from one Member State and transported to a customer in another, the place of supply is where transport ends (Article 33(1)).
- `ecommerce-vat-package.txt:151-157` – the 2017 e-commerce package inserts Article 59c: the destination rule does not apply where the supplier is established in only one Member State and the total annual value does not exceed **EUR 10 000** (Article 59c(1)(c)).
- Because your turnover is EUR 2.1 million, the EUR 10 000 threshold is exceeded, so the destination rule applies (`ecommerce-vat-package.txt:153-157`; brief figure).
- Note the older EUR 100 000 threshold is still printed in the 2006 text at `vat-directive.txt:862`; the 2017 amendment introducing Article 59c (`ecommerce-vat-package.txt:151-161`) is the later rule.

**You can use the Union OSS to declare all of this in one return.**
- `ecommerce-vat-package.txt:226` – "Member States shall permit any taxable person carrying out intra-Community distance sales of goods … to use this special scheme."
- `ecommerce-vat-package.txt:241-246` – the return is filed quarterly and may be corrected within three years.

**Invoicing today is paper or electronic, with electronic invoices subject to acceptance by the recipient.**
- `vat-directive.txt:1930` – Article 220 lists when an invoice must be issued.
- `vat-directive.txt:1959` – Article 226 lists the mandatory VAT particulars.
- `vat-directive.txt:2003` – Article 232: invoices may be sent on paper or, "subject to acceptance by the recipient", by electronic means.
- `vat-directive.txt:2005` – Article 233: e-invoices must guarantee authenticity of origin and integrity by an advanced electronic signature or EDI, or other means accepted by the Member State.

**The small-enterprise exemption is not available to you on the text in this corpus.**
- `vat-directive.txt:2229` – the exemption and graduated relief apply to supplies by small enterprises (Article 282).
- `vat-directive.txt:2273` – the ceiling for Hungary is listed as EUR 35 000 (Article 287(12)).
- EUR 2.1 million turnover is far above that. **Caveat:** the corpus does not contain the later SME amendments (Directive (EU) 2020/285); check current Hungarian law and the cross-border SME scheme before relying on this.

**Your B2B terms are within the late-payment rules.**
- `late-payment.txt:159` – a contractual payment period may not exceed 60 calendar days unless expressly agreed and not grossly unfair.
- `late-payment.txt:193` – for public-authority debtors the period may not exceed 60 calendar days in any event.
- `late-payment.txt:199` – the creditor is entitled to a fixed sum of EUR 40 in compensation for recovery costs.

---

#### 2. The ViDA timeline

ViDA is Council Directive (EU) 2025/516 (`vida-directive.txt:9-11`), published 25 March 2025 (`vida-directive.txt:7-8`).

| Date | What happens | Source |
|---|---|---|
| 14 April 2025 (optional) | Member States may require domestic e-invoicing and waive recipient acceptance | `vida-directive.txt:702`, `vida-directive.txt:124`, `vida-directive.txt:128` |
| **1 January 2027** | Article 2 changes: Article 14a, call-off stock, Article 59c, Article 66, OSS scheme | `vida-directive.txt:703-704` |
| **1 July 2028** | Article 3 changes: platform deemed-supplier rule (Article 28a), facilitation rule (Article 46a), mandatory reverse charge (Article 194), extended OSS | `vida-directive.txt:705-707` |
| 1 July 2029 | Article 4 changes (deletion of Article 243(3), Article 262(2)) | `vida-directive.txt:708-709` |
| **1 July 2030** | Article 5 changes: e-invoices as default, digital reporting replaces recapitulative statements | `vida-directive.txt:710-711`, `vida-regulation.txt:317` |
| 1 January 2035 | Extended deadline for Member States with a domestic real-time reporting system | `vida-directive.txt:712` |

The platform deemed-supplier measures apply "at the earliest from 1 July 2028 and at the latest from 1 January 2030" (`vida-directive.txt:707`).

---

#### 3. E-invoicing

**Now.** Paper or electronic, with acceptance by the recipient (`vat-directive.txt:2003`); electronic invoices must meet the authenticity conditions (`vat-directive.txt:2005`).

**From 14 April 2025 (optional for Member States).**
- `vida-directive.txt:124` – Member States may require taxable persons established in their territory to issue electronic invoices for domestic supplies other than those covered by the reporting chapter.
- `vida-directive.txt:128` – a Member State using that option may waive acceptance by the recipient established in its territory.
- Whether Hungary does this is a matter of Hungarian law; the corpus does not say.

**From 1 July 2030.**
- `vida-directive.txt:549` – invoices must be issued as electronic invoices; Member States may accept paper or other formats only for transactions not subject to the reporting obligations.
- `vida-directive.txt:550` – electronic invoices must comply with the **European standard** on electronic invoicing and its syntax list under Directive 2014/55/EU; Member States may allow other standards for domestic supplies.
- `vida-directive.txt:588` – an electronic invoice complying with the European standard is **not subject to acceptance** by a taxable person or non-taxable legal person recipient.
- `vida-directive.txt:561` – for cross-border supplies or supplies where the customer pays the VAT, the invoice must be issued within **10 days** of the chargeable event.
- `vida-directive.txt:567` – summary invoices are only allowed where VAT on all the supplies becomes chargeable in the same calendar month.

**Background on the standard.** Directive 2014/55/EU applies only to invoices issued under public-procurement contracts (`einvoicing-directive.txt:110`), obliges contracting authorities to receive and process compliant invoices (`einvoicing-directive.txt:210`), and defines the core elements (`einvoicing-directive.txt:181-207`). It imposes nothing on your private B2C or B2B sales, but it is the standard ViDA makes the default (`vida-directive.txt:550`).

**Practical consequence:** your invoicing software must be able to produce the European standard format, and your 10-day deadline starts with the chargeable event.

---

#### 4. Digital reporting

**Now: recapitulative statements.**
- `vat-directive.txt:2124` – every VAT-identified taxable person submits a recapitulative statement of acquirers to whom he has supplied goods under Article 138.
- `vat-directive.txt:2126` – statements are quarterly unless a Member State requires monthly.

**From 1 July 2030: transaction-by-transaction reporting.**
- `vida-directive.txt:618-628` – the new Article 262 lists what must be reported (intra-Community supplies, acquisitions, reverse-charge supplies and acquisitions).
- `vida-directive.txt:639` – data must be transmitted for each individual transaction when the invoice is issued or should have been issued (five days after, for invoices issued by the acquirer).
- `vida-directive.txt:641-642` – acquisitions reported within five days of receiving the invoice, unless the Member State opts out.
- `vida-directive.txt:643` – data may be transmitted by the taxable person or a third party, and Member States must allow transmission using the European standard.
- `vida-directive.txt:662` – Articles 265 to 271 (old recapitulative statements) are deleted.
- `vida-directive.txt:47` – the recital states the recapitulative statements are removed because the same transactions will be covered by the digital reporting requirements.

**Domestic reporting stays optional for Member States.**
- `vida-directive.txt:668-669` – Article 271a: Member States *may* require domestic transaction data.
- `vida-directive.txt:696-698` – Member States with a pre-existing general transaction-based reporting obligation may keep it until they implement a compliant digital real-time system.
- `vida-directive.txt:712` – Member States with a domestic real-time reporting obligation in place on 1 January 2024 have until **1 January 2035** to align domestic e-invoicing and reporting.

Hungary is not named, but if it operates such a system, this is the provision that could delay alignment there. The corpus does not identify which Member States qualify.

**Central VIES.** Regulation (EU) 2025/517 creates a central VAT information exchange system (`vida-regulation.txt:189-200`), operational from 1 July 2030 (`vida-regulation.txt:317`), with data kept 10 years (`vida-regulation.txt:211`).

---

#### 5. Platform deemed-supplier rules

- `vida-directive.txt:249-250` – Article 28a: a platform facilitating **short-term accommodation rental** (uninterrupted, maximum 30 nights) or **passenger transport by road** is deemed to have received and supplied the services itself, unless the underlying supplier gives its VAT identification number and declares it will charge VAT.
- `vida-directive.txt:264` – Article 46a fixes the place of supply of the facilitation service to non-taxable persons at the place of the underlying transaction.
- `vida-directive.txt:270` – uninterrupted accommodation rental of up to 30 nights is treated as having a similar function to the hotel sector.
- `vida-directive.txt:257` – Member States may exclude small-enterprise suppliers in their territory from the deemed-supplier rule.

**What this does not cover:** the rule concerns services (accommodation, passenger transport), not the sale of kitchen scales. Selling your own goods through your own web shop does not make you a platform facilitating those services. It would only matter if you opened your shop to third-party accommodation or transport providers.

For goods, a separate deemed-supplier rule already exists: `ecommerce-vat-package.txt:126` – an electronic interface facilitating distance sales of imported goods up to EUR 150 is deemed to have received and supplied the goods (Article 14a(1)); this is amended from 1 January 2027 (`vida-directive.txt:135-137`).

**Reverse charge from 1 July 2028.**
- `vida-directive.txt:301` – where the supplier is not established and not VAT-identified in the Member State where VAT is due, the customer pays the VAT if the customer is identified there.
- For your B2B sales to Austria and Germany, this means: if you are VAT-identified there, you charge VAT normally; if not, the retailer accounts for it under reverse charge. Your recapitulative statement reports such supplies (`vida-directive.txt:339`).

---

#### 6. Simplifications: OSS, SME scheme, invoicing

**OSS survives and expands.**
- `ecommerce-vat-package.txt:226` – Union OSS available now for intra-Community distance sales of goods.
- `vida-directive.txt:395-408` – from 1 July 2028 Article 369b covers more cases, including domestic B2C supplies of goods by taxable persons not established in the Member State of consumption, and supplies of goods from stock in another Member State.
- `vida-directive.txt:353-366` – the chapter heading is widened accordingly.
- `vida-directive.txt:475-516` – a new Section 5 special scheme for transfers of own goods.
- `vida-directive.txt:166` – from 2027, registration in the OSS scheme is deemed exercise of the option to tax at destination under Article 59c(3).

**Threshold calculation clarified from 1 January 2027.**
- `vida-directive.txt:161` – Article 59c(1)(b) is amended so only goods dispatched from the Member State of establishment count towards the EUR 10 000 threshold.
- `vida-directive.txt:91` – the recital explains the purpose: distance sales from a stock of goods in another Member State are excluded.

**SME scheme.** The corpus only contains the 2006 provisions (`vat-directive.txt:2229-2300`). Under them the Hungarian ceiling is EUR 35 000 (`vat-directive.txt:2273`), so a EUR 2.1 million business does not qualify. The corpus does not contain the later EU SME scheme, so I cannot confirm your position under it from these documents.

**Call-off stock is phased out.**
- `vida-directive.txt:105` and `vida-directive.txt:144` – new call-off stock arrangements may not be made after **30 June 2028**.
- `vida-directive.txt:148` – Article 17a ceases to apply on **30 June 2029**.

**Import simplification if the contract factory ships directly to consumers.**
- `ecommerce-vat-package.txt:266` – the import scheme covers only consignments with an intrinsic value not exceeding EUR 150.
- `ecommerce-vat-package.txt:168-169` – import VAT is exempt where the IOSS number is given in the import declaration (Article 143(1)(ca)).
- Whether your scales fall below EUR 150 is a fact the corpus cannot tell me.

---

#### 7. Deadlines you could miss

1. **31 December 2026** – Member States must transpose the Article 2 (2027) changes (`vida-directive.txt:703`).
2. **30 June 2028** – transposition of the Article 3 (2028) changes (`vida-directive.txt:705`); **30 June 2028** – last date for new call-off stock arrangements (`vida-directive.txt:144`).
3. **30 June 2029** – transposition of Article 4 (`vida-directive.txt:708`); Article 17a ceases (`vida-directive.txt:148`).
4. **30 June 2030** – transposition of Article 5 (`vida-directive.txt:710`); e-invoicing and digital reporting apply from 1 July 2030.
5. **1 January 2035** – possible later alignment for Member States with domestic real-time reporting (`vida-directive.txt:712`).
6. **1 July 2032** – central VIES replaces the remaining old exchange articles (`vida-regulation.txt:318`).

Because your invoicing and your OSS returns feed the new reporting system, the 2030 deadline is the one that requires changes to your software and processes, not just your accountant's.

---

#### 8. What this does not cover

- **National implementing law.** Hungary's domestic e-invoicing and real-time reporting rules are not in the corpus; ViDA leaves domestic reporting optional (`vida-directive.txt:668-669`) and sets only outer limits.
- **The later SME scheme** (Directive (EU) 2020/285) is not in the corpus, so I cannot state your position under it.
- **AI Act, Cyber Resilience Act, Product Liability Directive and employment law** are not in this corpus. The brief's questions on the app, the scale and your 14 employees are outside these VAT documents and are not answered here.
- **Customs and product classification** of the scale (is it a good below or above EUR 150?) are facts not given.

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | From 1 July 2030 invoices must be issued as electronic invoices, with paper allowed only for transactions outside the reporting obligations. | [`vida-directive.txt:549`](../../corpus/vida-directive.txt#L549) | verified | holds |
| F2 | Electronic invoices must comply with the European standard on electronic invoicing from Directive 2014/55/EU. | [`vida-directive.txt:550`](../../corpus/vida-directive.txt#L550) | verified | holds |
| F3 | Digital reporting for cross-border transactions replaces the recapitulative statements from 1 July 2030. | [`vida-directive.txt:47`](../../corpus/vida-directive.txt#L47)<br>[`vida-directive.txt:662`](../../corpus/vida-directive.txt#L662) | verified | holds |
| F4 | Member States with a domestic real-time reporting system may align domestic e-invoicing and reporting only by 1 January 2035, so Hungary's timetable may differ from the 2030 EU deadline. | [`vida-directive.txt:712`](../../corpus/vida-directive.txt#L712) | verified | holds |
| F5 | From 1 July 2028 platforms facilitating short-term accommodation rental or passenger transport by road become deemed suppliers, unless the underlying supplier identifies itself for VAT and declares it will charge VAT; the rule does not cover sales of goods. | [`vida-directive.txt:249`](../../corpus/vida-directive.txt#L249) | verified | holds |
| F6 | From 1 July 2028, where the supplier is not established or VAT-identified in the Member State where VAT is due, the identified customer is liable for the VAT under a mandatory reverse charge. | [`vida-directive.txt:301`](../../corpus/vida-directive.txt#L301) | verified | holds |
| F7 | The Union OSS is available now for intra-Community distance sales of goods and is expanded from 1 July 2028. | [`ecommerce-vat-package.txt:226`](../../corpus/ecommerce-vat-package.txt#L226) | verified | holds |
| F8 | The EUR 10 000 threshold for keeping B2C distance sales taxed in the Member State of establishment applies only to suppliers established in a single Member State and is far exceeded at EUR 2.1 million turnover. | [`ecommerce-vat-package.txt:157`](../../corpus/ecommerce-vat-package.txt#L157) | verified | holds |
| F9 | On the 2006 text in this corpus, the small-enterprise exemption is capped for Hungary at EUR 35 000, so a EUR 2.1 million business does not qualify; later SME amendments are not in the corpus. | [`vat-directive.txt:2273`](../../corpus/vat-directive.txt#L2273) | verified | holds |
| F10 | From 1 July 2030, for cross-border supplies or customer-paid VAT, the invoice must be issued within 10 days of the chargeable event. | [`vida-directive.txt:561`](../../corpus/vida-directive.txt#L561) | verified | holds |
| F11 | The company's 30-day B2B terms are within the late-payment rules, and it is entitled to EUR 40 fixed compensation for recovery costs. | [`late-payment.txt:159`](../../corpus/late-payment.txt#L159)<br>[`late-payment.txt:199`](../../corpus/late-payment.txt#L199) | verified | holds |
| F12 | Selling its own scales through its own web shop does not make the company a platform operator for DAC7; that status depends on contracting with Sellers to make a Platform available to them. | [`dac7.txt:388`](../../corpus/dac7.txt#L388) | quote not found within 3 lines of the location | holds |
| F13 | Directive 2014/55/EU imposes no e-invoicing duty on private sales; it applies to invoices under public-procurement contracts, and is the source of the standard ViDA makes mandatory. | [`einvoicing-directive.txt:110`](../../corpus/einvoicing-directive.txt#L110) | verified | holds |
| F14 | If the contract factory ships directly to consumers, the import OSS scheme only covers consignments with an intrinsic value not exceeding EUR 150. | [`ecommerce-vat-package.txt:266`](../../corpus/ecommerce-vat-package.txt#L266) | verified | holds |

Quotes verified: 15 of 16.

### Flagged

- F12: the quote could not be verified, treat this finding as unconfirmed

Citations in the text: 78 of 78 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review summary

I checked every JSON finding against the cited lines and their context. **All 14 hold** – none of them misquotes or misreads its source. Two need a date nuance:

- **F4** – the 2035 date is a *latest* date for aligning domestic e-invoicing and reporting, and it applies only to Member States that had a domestic real-time reporting obligation on 1 January 2024. The corpus does not say whether Hungary is one of them.
- **F5** – Article 28a applies "at the earliest from 1 July 2028 and at the latest from 1 January 2030" (`vida-directive.txt:707`), so 1 July 2028 is the earliest date, not a fixed one. The report itself notes the range elsewhere.

The main gaps are not errors but omissions: the report does not mention two ViDA provisions that can cost the company real money (loss of the intra-Community exemption for reporting failures, and possible loss of deduction without an e-invoice), the new invoice particulars from 2030, the late-payment interest formula, and the platform record-keeping rules.
