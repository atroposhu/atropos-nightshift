---
type: research
origin: planner round 1
model: subq-savant-1.4
sources:
  - batteries.txt
  - customs-code.txt
  - market-surveillance.txt
  - product-safety.txt
  - vat-directive.txt
---

# Customs and import VAT when the scale comes from outside the EU

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** What customs formalities (EORI registration, release for free circulation, non-preferential origin, duty and import VAT) apply when a non-EU contract factory manufactures the scale and Kettle & Fern imports it into Hungary?

**Why the planner asked.** Answers the practical side of the brief's importer/manufacturer open question and no report has used the Union Customs Code.

Queued by [planner round 1](../planner/round-1.md).

## Report

### Customs and import VAT when the scale comes from a non-EU contract factory

#### 1. Who you are in this chain

You wear two hats at once, and they have different legal consequences.

**Customs and product-safety "importer".** You are the person established in the Union who places a third-country product on the Union market. That is the definition of "importer" in Regulation 2019/1020 (`market-surveillance.txt:189`) and, for the battery incorporated in the scale, in the Batteries Regulation (`batteries.txt:462`).

**Product-rule "manufacturer".** Because you have the scale designed and manufactured by the factory and market it under your own name or trademark, you are the manufacturer under the Batteries Regulation: `batteries.txt:392`. You are not a distributor, because a distributor is an operator in the supply chain *other than* the manufacturer or importer (`batteries.txt:464`).

**Customs declarant and debtor.** If you lodge the customs declaration yourself (or through an indirect representative), you are the declarant, and the declarant is the debtor for the customs debt: `customs-code.txt:1378`.

Practical meaning: the factory's location does not move the compliance duties to the factory. The CE marking, technical documentation and declaration of conformity are your responsibility even though someone else builds the product.

#### 2. Before the goods arrive

- **Registration.** Because you are established in Hungary, you must register with the Hungarian customs authorities: `customs-code.txt:656`. (You will see this called the EORI registration in practice; the Code itself speaks of registration.)
- **Entry summary declaration.** Goods brought into the customs territory must be covered by an entry summary declaration (`customs-code.txt:1882`). Normally the carrier lodges it (`customs-code.txt:1890`), but you or your forwarder can lodge it instead (`customs-code.txt:1891`).
- **Customs representative.** You may appoint one; a customs representative must itself be established in the customs territory of the Union (`customs-code.txt:718`).

#### 3. On arrival and temporary storage

- The goods must be presented to customs immediately on arrival at the designated office (`customs-code.txt:1989`) and stay under customs supervision until their status is determined (`customs-code.txt:1956`).
- They may sit in temporary storage, but non-Union goods must be placed under a customs procedure or re-exported within **90 days**: `customs-code.txt:2097`.

#### 4. Release for free circulation

To sell the scale in the Union you place the goods under the release for free circulation procedure: `customs-code.txt:2499`.

Effects of release:
- collection of import duty and other charges, application of commercial policy measures and other import formalities: `customs-code.txt:2502`;
- the goods become Union goods: `customs-code.txt:2509`.

Forms of declaration:
- a standard declaration (`customs-code.txt:2190`);
- a simplified declaration, but only with an authorisation (`customs-code.txt:2212`);
- entry in your records, but that requires AEO status for customs simplifications (`customs-code.txt:2355`).

The competent office is normally the one where the goods are presented (`customs-code.txt:2174`). Declarations are accepted immediately if they meet the conditions and the goods have been presented (`customs-code.txt:2271`).

#### 5. Non-preferential origin

Origin is not "where the factory is" as a matter of fact; it follows the rules:
- goods wholly obtained in one country originate there (`customs-code.txt:1186`);
- goods made in more than one country originate where they had their last substantial, economically justified processing resulting in a new product or an important stage of manufacture (`customs-code.txt:1187`).

Customs can require you to prove the origin stated in the declaration (`customs-code.txt:1190`). Origin matters for the duty rate, for anti-dumping duties, quantitative limits and origin marking. If the factory's country has a preferential agreement with the EU, you can only get preferential treatment with a valid proof of origin under that agreement (`customs-code.txt:1205`). You can ask for a binding tariff or origin decision to lock in the classification or origin (`customs-code.txt:853`).

#### 6. Customs value

The default is the transaction value: the price actually paid or payable for the goods when sold for export to the Union, adjusted where necessary (`customs-code.txt:1247`).

Additions that often apply to a contract-manufactured product:
- transport and insurance costs and loading/handling charges **up to the place where the goods are brought into the Union customs territory** (`customs-code.txt:1291`, `customs-code.txt:1293`);
- royalties and licence fees you must pay as a condition of sale of the goods (`customs-code.txt:1286`);
- "assists": materials, tools, moulds or design work you supply to the factory free of charge or at reduced cost (`customs-code.txt:1277`).

Costs after entry into the Union (for example inland transport in Hungary) are excluded (`customs-code.txt:1301`). If there is no sale, the UCC has fallback methods (`customs-code.txt:1327`).

#### 7. Duty

Duty is based on the Common Customs Tariff and depends on the tariff classification of the goods (`customers-code.txt:1134` and `customs-code.txt:1159`).

**What the corpus does not contain:** the CN code or duty rate for a kitchen scale, and any anti-dumping measure applicable to it. You need the actual TARIC rate for the specific product; a binding tariff decision (`customs-code.txt:853`) is the way to remove that uncertainty before your first big shipment.

#### 8. Import VAT

- Importation of goods is a taxable transaction (`vat-directive.txt:835`).
- The place of importation is the Member State where the goods are located when they enter the Union (`vat-directive.txt:1007`); if the goods move under a transit arrangement and are cleared later, the place is where they leave that arrangement (`vat-directive.txt:1009`).
- The chargeable event occurs when the goods are imported (`vat-directive.txt:1052`).
- **Base:** the customs value (`vat-directive.txt:1122`), plus duties and incidental expenses up to the first place of destination within the importing Member State (`vat-directive.txt:1126`, `vat-directive.txt:1128`). So import VAT is charged on value + duty + freight to destination, not on the retail price.
- **Who pays:** the person designated or recognised as liable by the Member State of importation (`vat-directive.txt:1865`).
- **Payment:** Member States may allow the import VAT not to be paid at the border but entered in the VAT return (`vat-directive.txt:1892`).
- **Deduction:** you can deduct the import VAT only if you hold an import document naming you as consignee or importer and stating the VAT amount (`vat-directive.txt:1758`), and only to the extent the goods are used for your taxed transactions (`vat-directive.txt:1666`).
- **No exemption:** the import exemption list does not cover a commercial import of scales (`vat-directive.txt:1483`).
- **Rate:** the Directive does not give Hungary's rate. Member States fix the standard rate as a percentage of the taxable amount (`vat-directive.txt:1180`), with a floor of 15 % (`vat-directive.txt:1182`).

**Practical point:** if you are fully taxable, import VAT is normally a cash-flow cost, not a final cost. Pay it at the border and deduct it in the same or next return, or ask about the deferred-payment route (`vat-directive.txt:1892`).

#### 9. Guarantees and cash flow

- Release is conditional on payment of duty or provision of a guarantee (`customs-code.txt:2435`).
- Deferment of payment requires a guarantee (`customs-code.txt:1684`) and gives 30 days (`customs-code.txt:1693`).
- A comprehensive guarantee with reduced amount or a guarantee waiver is possible if you meet the criteria in Article 39(b) and (c) of the Code (`customs-code.txt:1554`); those criteria are set out at `customs-code.txt:959-969`.

#### 10. Other conditions checked at the border

- Products entering the Union are subject to controls by designated authorities based on risk analysis (`market-surveillance.txt:485`), and the release can be **suspended** if, for example, the product is not marked or labelled in accordance with the applicable Union law (`market-surveillance.txt:500`, `market-surveillance.txt:504`).
- Release is not proof of conformity (`market-surveillance.txt:521`).
- For the battery, the Batteries Regulation requires CE marking and a declaration of conformity (`batteries.txt:484-488`), marking with the separate collection symbol from **18 August 2025** (`batteries.txt:648`) and a QR code from **18 February 2027** (`batteries.txt:654`).
- If you market batteries in a Member State for the first time, you must be registered there as a producer (`batteries.txt:1090`); distributors must check that registration (`batteries.txt:929`).

#### 11. Records and later checks

- Keep customs documents for at least **three years** (`customs-code.txt:1092`).
- Customs can perform post-release control of declarations, accounts and goods (`customs-code.txt:1054`).
- The customs debt cannot be notified after **three years** from incurrence (`customs-code.txt:1631`).
- Repayment/remission is possible on the grounds and within the periods set out in the Code (`customs-code.txt:1727`).

#### 12. Dates that matter

| Date | What changes | Source |
|---|---|---|
| Now | UCC declaration, duty, import VAT on every import | `customs-code.txt:2499`, `vat-directive.txt:1052` |
| 16 July 2021 | Market Surveillance Regulation applied | `market-surveillance.txt:784` |
| 18 Feb 2024 | Batteries Regulation generally applies | `batteries.txt:1720` |
| 13 Dec 2024 | General Product Safety Regulation applies | `product-safety.txt:940` |
| 18 Aug 2025 | Batteries waste/EPR chapter applies; separate collection symbol | `batteries.txt:1727`, `batteries.txt:648` |
| 18 Aug 2026 | Battery label with general information | `batteries.txt:645` |
| 18 Feb 2027 | QR code; removability of portable batteries | `batteries.txt:654`, `batteries.txt:1723` |

#### 13. Where you get relief, and where you do not

**You do:** battery due diligence (Chapter VII) does not apply to you if your turnover stays under EUR 40 million and you are not part of a larger group (`batteries.txt:969`); a reduced comprehensive guarantee or waiver is possible if the Code criteria are met (`customs-code.txt:1554`).

**You do not:** there is no SME exemption from duty or import VAT; simplified declarations need an authorisation (`customs-code.txt:2212`) and entry in your records or centralised clearance need AEO-C status (`customs-code.txt:2355`, `customs-code.txt:2320`).

#### 14. What this does not cover

The corpus does not contain: the CN classification or duty rate for kitchen scales; the Hungarian VAT rate or the Hungarian e-filing procedure; the detailed UCC implementing and delegated acts (so declaration data formats, EORI number format and transit details are not covered); ViDA or any e-invoicing rules (the VAT Directive here is the 2006 text); or the national Hungarian EPR registration procedure for batteries. Those points need the current TARIC, Hungarian tax administration guidance and the Hungarian EPR rules.

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | Kettle & Fern must register with the Hungarian customs authorities and can only be declarant because it is established in the Union customs territory. | [`customs-code.txt:656`](../../corpus/customs-code.txt#L656)<br>[`customs-code.txt:2257`](../../corpus/customs-code.txt#L2257) | verified | holds |
| F2 | Importing the scale means placing it under release for free circulation, which triggers collection of import duty and makes it Union goods. | [`customs-code.txt:2499`](../../corpus/customs-code.txt#L2499)<br>[`customs-code.txt:2502`](../../corpus/customs-code.txt#L2502)<br>[`customs-code.txt:2509`](../../corpus/customs-code.txt#L2509) | verified | holds |
| F3 | The declarant is the customs debtor, and with indirect representation the principal (Kettle & Fern) is also a debtor. | [`customs-code.txt:1378`](../../corpus/customs-code.txt#L1378) | verified | holds |
| F4 | Import VAT is calculated on the customs value plus duties and costs up to destination, and is payable by the person the importing Member State designates. | [`vat-directive.txt:1122`](../../corpus/vat-directive.txt#L1122)<br>[`vat-directive.txt:1126`](../../corpus/vat-directive.txt#L1126)<br>[`vat-directive.txt:1865`](../../corpus/vat-directive.txt#L1865) | verified | holds |
| F5 | Import VAT need not be paid at the border if the Member State allows it to be entered in the VAT return, but deduction requires an import document naming Kettle & Fern as importer. | [`vat-directive.txt:1892`](../../corpus/vat-directive.txt#L1892)<br>[`vat-directive.txt:1758`](../../corpus/vat-directive.txt#L1758)<br>[`vat-directive.txt:1666`](../../corpus/vat-directive.txt#L1666) | verified | holds |
| F6 | Non-preferential origin follows the last substantial processing rule, and customs may require proof of the declared origin. | [`customs-code.txt:1187`](../../corpus/customs-code.txt#L1187)<br>[`customs-code.txt:1190`](../../corpus/customs-code.txt#L1190) | verified | holds |
| F7 | The customs value starts from the price paid to the factory, plus freight and insurance to the Union border, royalties that are a condition of sale, and any materials or tooling Kettle & Fern supplies free of charge. | [`customs-code.txt:1247`](../../corpus/customs-code.txt#L1247)<br>[`customs-code.txt:1291`](../../corpus/customs-code.txt#L1291)<br>[`customs-code.txt:1293`](../../corpus/customs-code.txt#L1293)<br>[`customs-code.txt:1286`](../../corpus/customs-code.txt#L1286) | verified | holds |
| F8 | Customs release depends on paying the duty or giving a guarantee, and deferring payment itself requires a guarantee. | [`customs-code.txt:2435`](../../corpus/customs-code.txt#L2435)<br>[`customs-code.txt:1684`](../../corpus/customs-code.txt#L1684)<br>[`customs-code.txt:1693`](../../corpus/customs-code.txt#L1693) | verified | holds |
| F9 | As the economic operator that first makes the battery available in a Member State, Kettle & Fern must be registered as a producer there, and distributors must check that registration. | [`batteries.txt:1090`](../../corpus/batteries.txt#L1090)<br>[`batteries.txt:929`](../../corpus/batteries.txt#L929) | verified | holds |
| F10 | Release for free circulation can be suspended if the scale or battery is not marked or labelled as required by Union law. | [`market-surveillance.txt:500`](../../corpus/market-surveillance.txt#L500)<br>[`market-surveillance.txt:504`](../../corpus/market-surveillance.txt#L504)<br>[`market-surveillance.txt:521`](../../corpus/market-surveillance.txt#L521) | verified | holds |
| F11 | Kettle & Fern must keep the customs documents for at least three years, during which customs may carry out post-release control, and the debt can only be notified within three years. | [`customs-code.txt:1092`](../../corpus/customs-code.txt#L1092)<br>[`customs-code.txt:1054`](../../corpus/customs-code.txt#L1054)<br>[`customs-code.txt:1631`](../../corpus/customs-code.txt#L1631) | verified | holds |
| F12 | Goods held in temporary storage must be declared for a procedure or re-exported within 90 days of presentation. | [`customs-code.txt:2097`](../../corpus/customs-code.txt#L2097) | verified | holds |
| F13 | The battery supply-chain due diligence chapter does not apply to a company of Kettle & Fern's size if turnover stays below EUR 40 million and it is not part of a larger group. | [`batteries.txt:969`](../../corpus/batteries.txt#L969) | verified | holds |
| F14 | There is no general SME shortcut at import: simplified declarations need an authorisation, and entry in the declarant's records or centralised clearance need AEO-C status. | [`customs-code.txt:2212`](../../corpus/customs-code.txt#L2212)<br>[`customs-code.txt:2355`](../../corpus/customs-code.txt#L2355)<br>[`customs-code.txt:2320`](../../corpus/customs-code.txt#L2320) | verified | holds |

Quotes verified: 34 of 34.

Citations in the text: 75 of 76 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review summary

I read every cited line and its context. **All 14 JSON findings hold** against the corpus. The report's substantive legal picture is sound: importer/manufacturer/declarant-debtor roles, duty and import VAT mechanics, origin, valuation, guarantees, records and the battery-specific dates are all traceable to the sources.

Minor points:

- **F1** is right but the word "only" is a little strong: Article 170(3) does allow some declarants not established in the Union (transit/temporary admission, occasional declarations, adjacent-country operators). None of those changes the answer for Kettle & Fern.
- **F7** is substantively right, but two of its line numbers for the freight/insurance element appear shifted by one line; the wording is in Article 71(1)(e).
- **F9** carries an extraneous `"facts": []` key - harmless, but it is not part of the normal finding shape.
- In the report body, section 7 cites `customers-code.txt:1134` - that path does not exist in the corpus; the line is in `customs-code.txt`.
- The report covers the customs-side duties well; what it leaves out is mostly national (Hungarian) procedure, which it says openly.

Below are the verdicts and the important points the report missed.
