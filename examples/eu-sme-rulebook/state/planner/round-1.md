## Planning note

The knowledge base now contains all six reports and all the source texts together, which exposes three kinds of disagreement.

**Contradictions.** The clearest one is about size: two reports say the corpus does not reproduce the SME thresholds, while a third report cites them from `sme-definition.txt` and classifies the company as a small enterprise. A second one concerns the Data Act carve-out for small enterprises, which the brief's contract-factory fact may defeat. The corpus itself also contains two different distance-selling thresholds (the 2006 VAT Directive's EUR 100 000 and the 2017 e-commerce package's EUR 10 000), and one report's statement that no 2028-2030 duty exists is contradicted by other reports built on the same knowledge base.

**Gaps.** The biggest unexamined areas for a company that sells an electrical appliance through a web shop are the European Accessibility Act (a hard deadline that has already passed), WEEE and RoHS (producer take-back and substance limits), the Union Customs Code (the scale is imported from a non-EU factory), and the geo-blocking/price-indication/contract-term rules for selling in nine Member States.

**Task order.** I put the two "already in force, nobody looked" topics first, then the size-classification question that the brief explicitly asks about, then customs.

```json
{"contradictions": [
  {"claim": "ai-in-an-sme.md and selling-products.md say the corpus does not reproduce the thresholds of Recommendation 2003/361/EC and therefore cannot classify a 14-person, EUR 2.1 million company, while cyber-duties.md uses that same Recommendation from the corpus to conclude that it is a small enterprise and not a microenterprise.", "evidence": [
    {"location": "sme-definition.txt:64", "quote": "The category of micro, small and medium-sized enterprises (SMEs) is made up of enterprises which employ fewer than 250 persons and which have an annual turnover not exceeding EUR 50 million, and/or an annual balance sheet total not exceeding EUR 43 million."},
    {"location": "sme-definition.txt:66", "quote": "Within the SME category, a microenterprise is defined as an enterprise which employs fewer than 10 persons and whose annual turnover and/or annual balance sheet total does not exceed EUR 2 million."}
  ]},
  {"claim": "online-shop-data.md concluded that the Data Act Chapter II access duties likely do not apply to the scale because a small enterprise designed it, but the statutory carve-out also fails where that enterprise is subcontracted to manufacture or design the connected product, and the brief says a contract factory manufactures it; ai-in-an-sme.md correctly calls the outcome fact-dependent.", "evidence": [
    {"location": "data-act.txt:507", "quote": "where the microenterprise and small enterprise is not subcontracted to manufacture or design a connected product or to provide a related service."}
  ]},
  {"claim": "Two source texts in the corpus give different thresholds for keeping intra-Community distance sales taxed in the supplier's Member State: the 2006 VAT Directive says EUR 100 000, while the 2017 e-commerce amending directive inserted Article 59c with EUR 10 000. Both are in the corpus, and a reader of the VAT Directive alone would apply the outdated figure.", "evidence": [
    {"location": "vat-directive.txt:862", "quote": "the total value, exclusive of VAT, of such supplies effected under the conditions laid down in Article 33 within that Member State does not in any one calendar year exceed EUR 100 000 or the equivalent in national currency;"},
    {"location": "ecommerce-vat-package.txt:157", "quote": "the total value, exclusive of VAT, of the supplies referred to in point (b) does not in the current calendar year exceed EUR 10 000, or the equivalent in national currency, nor did it do so in the course of the preceding calendar year."}
  ]},
  {"claim": "Section 8 of online-shop-data.md states that its documents contain no obligation of the company starting in 2028, 2029 or 2030, but other reports in the same knowledge base show 2030 duties: e-invoicing and digital reporting from 1 July 2030, and packaging recyclability, minimisation and recycled content from 1 January 2030.", "evidence": [
    {"location": "vida-directive.txt:710", "quote": "Member States shall adopt and publish, by 30 June 2030, the laws, regulations and administrative provisions necessary to comply with Article 5."},
    {"location": "packaging.txt:632", "quote": "from 1 January 2030 or 24 months from the entry into force of the delegated acts adopted pursuant to paragraph 4 of this Article, whichever is the latest, packaging shall not be placed on the market unless it is recyclable within grades A, B or C as described in Table 3 of Annex II."}
  ]}
],
"gaps": [
  {"claim": "No report examines the European Accessibility Act, although the web shop is an e-commerce service and the exemption for service providers is limited to microenterprises (fewer than 10 persons, EUR 2 million), which a 14-person company does not meet.", "evidence": [
    {"location": "accessibility-act.txt:405", "quote": "Microenterprises providing services shall be exempt from complying with the accessibility requirements referred to in paragraph 3 of this Article and any obligations relating to the compliance with those requirements."},
    {"location": "accessibility-act.txt:342", "quote": "‘microenterprise’ means an enterprise which employs fewer than 10 persons and which has an annual turnover not exceeding EUR 2 million or an annual balance sheet total not exceeding EUR 2 million;"}
  ]},
  {"claim": "No report covers WEEE or RoHS, although the scale is electrical equipment: WEEE sets a 65 % collection target and producer registration and financing, and RoHS bans the substances in Annex II from new EEE.", "evidence": [
    {"location": "weee.txt:203", "quote": "From 2019, the minimum collection rate to be achieved annually shall be 65 % of the average weight of EEE placed on the market in the three preceding years in the Member State concerned, or alternatively 85 % of WEEE generated on the territory of that Member State."},
    {"location": "rohs.txt:170", "quote": "Member States shall ensure that EEE placed on the market, including cables and spare parts for its repair, its reuse, updating of its functionalities or upgrading of its capacity, does not contain the substances listed in Annex II."}
  ]},
  {"claim": "No report uses the Union Customs Code, although the scale is manufactured outside the EU and must be placed under release for free circulation on import into Hungary.", "evidence": [
    {"location": "customs-code.txt:2499", "quote": "Non-Union goods intended to be put on the Union market or intended for private use or consumption within the customs territory of the Union shall be placed under release for free circulation."}
  ]},
  {"claim": "No report covers geo-blocking, price indication or unfair contract terms for the web shop, although it sells in nine Member States: geo-blocking forbids residence-based blocking, and both the selling price and the unit price must be shown.", "evidence": [
    {"location": "geo-blocking.txt:155", "quote": "A trader shall not, through the use of technological measures or otherwise, block or limit a customer's access to the trader's online interface for reasons related to the customer's nationality, place of residence or place of establishment."},
    {"location": "price-indication.txt:59", "quote": "The selling price and the unit price shall be indicated for all products referred to in Article 1, the indication of the unit price being subject to the provisions of Article 5. The unit price need not be indicated if it is identical to the sales price."}
  ]},
  {"claim": "No report covers the Trade Secrets Directive, although the recipe data and prompts behind the AI assistant could be commercially confidential know-how, and the AI Act and Data Act reports rely on trade-secret carve-outs without explaining them.", "evidence": [
    {"location": "trade-secrets.txt:125", "quote": "‘trade secret’ means information which meets all of the following requirements:"}
  ]}
],
"next_tasks": [
  {"id": "accessibility-for-shop-and-app", "title": "Accessibility duties for the web shop, app and scale", "question": "Do the web shop, the companion app and the kitchen scale fall within the European Accessibility Act from 28 June 2025, and does a 14-person company qualify for the microenterprise exemption for services?", "sources": ["accessibility-act.txt", "consumer-rights.txt", "ecommerce.txt", "dsa.txt", "sme-definition.txt"], "why": "The EAA is in force and no report mentions it; the web shop and app are the types of service it targets, and the company is above the 10-person micro threshold."},
  {"id": "waste-and-chemicals-epr", "title": "WEEE, RoHS and producer responsibility for the scale", "question": "What WEEE, RoHS and extended producer responsibility duties (producer registration, take-back, collection and recycling targets, labelling) apply to the scale, its rechargeable battery and its cardboard box, and by which dates?", "sources": ["weee.txt", "rohs.txt", "batteries.txt", "packaging.txt", "market-surveillance.txt", "product-safety.txt"], "why": "Selling-products covers batteries and packaging but not WEEE or RoHS, both directly applicable to an electrical appliance sold in the EU."},
  {"id": "size-class-and-exemptions", "title": "Which size class applies, and which exemptions follow", "question": "Under each size definition in the corpus (Recommendation 2003/361/EC, Accounting Directive Article 3, and the thresholds in pay transparency, whistleblowing, Data Act, packaging and batteries), how does a 14-person company with EUR 2.1 million turnover classify, and which SME or microenterprise exemptions and simplifications does that unlock or lose?", "sources": ["sme-definition.txt", "accounting-directive.txt", "pay-transparency.txt", "whistleblowing.txt", "data-act.txt", "packaging.txt", "batteries.txt", "cyber-resilience-act.txt", "dsa.txt"], "why": "Resolves the contradiction about whether the SME thresholds are in the corpus and answers the brief's question on exemptions directly."},
  {"id": "importing-from-the-factory", "title": "Customs and import VAT when the scale comes from outside the EU", "question": "What customs formalities (EORI registration, release for free circulation, non-preferential origin, duty and import VAT) apply when a non-EU contract factory manufactures the scale and Kettle & Fern imports it into Hungary?", "sources": ["customs-code.txt", "market-surveillance.txt", "product-safety.txt", "vat-directive.txt", "batteries.txt"], "why": "Answers the practical side of the brief's importer/manufacturer open question and no report has used the Union Customs Code."}
]}
```
