# Does the contract factory remove the Data Act small-enterprise exemption?

## 1. Short answer

On the documents in this corpus, **no**: the "subcontracted" proviso in Article 7(1) is written for the enterprise that *takes* manufacturing work from someone else, not for the enterprise that *hires* a contract factory (data-act.txt:507, data-act.txt:103).

Two other things can still defeat the exemption, and neither is about the factory's location: having a partner or linked enterprise that is not itself a micro or small enterprise (data-act.txt:507), and the fact that the exemption only covers Chapter II (data-act.txt:507, data-act.txt:280).

## 2. What Article 7(1) actually exempts

- Article 7(1): "The obligations of this Chapter shall not apply to data generated through the use of connected products manufactured or designed or related services provided by a microenterprise or a small enterprise, provided that that enterprise does not have a partner enterprise or a linked enterprise … that does not qualify as a microenterprise or a small enterprise and where the microenterprise and small enterprise is not subcontracted to manufacture or design a connected product or to provide a related service" (data-act.txt:507).
- It is a Chapter II exemption only ("this Chapter") (data-act.txt:507). Chapter II covers data "concerning the performance, use and environment of connected products and related services", excluding content (data-act.txt:280).
- A second paragraph extends the same treatment, transitionally, to enterprises newly qualifying as medium-sized (data-act.txt:508).

## 3. Why the direction of the subcontract matters

- The proviso is passive: "where the microenterprise and small enterprise **is** not subcontracted to manufacture or design a connected product" (data-act.txt:507).
- Recital 41 explains the rationale: "In such situations, the enterprise which has subcontracted the manufacturing or design to a microenterprise or a small enterprise is able to compensate the subcontractor appropriately." (data-act.txt:103).
- In that sentence, the "subcontractor" is the micro/small enterprise, and the enterprise doing the subcontracting is the principal (data-act.txt:103). Kettle & Fern is the principal: it designs the scale and has a factory build it (data-act.txt:507).
- The opposite fact pattern would be different: if you built scales for another brand to sell, you would be the subcontracted manufacturer and the proviso could bite (data-act.txt:507).
- Caveat: a recital is an interpretive aid, not the operative rule, and "subcontracted" is not among the defined terms in Article 2 (data-act.txt:316-402, data-act.txt:507).

## 4. Your size category: small, not micro

- Small enterprise: fewer than 50 persons and annual turnover and/or balance sheet total not exceeding EUR 10 million (sme-definition.txt:65).
- Microenterprise: fewer than 10 persons and annual turnover and/or balance sheet total not exceeding EUR 2 million (sme-definition.txt:66).
- With 14 people you fail the micro headcount limb, and your EUR 2.1 million turnover is above the EUR 2 million figure, although the financial test is turnover *and/or* balance sheet (sme-definition.txt:66, sme-definition.txt:64).
- Headcount is measured in annual work units, not raw bodies (sme-definition.txt:94), and the figures come from the latest approved accounting period (sme-definition.txt:89).
- Status only changes if a ceiling is exceeded over two consecutive accounting periods (sme-definition.txt:90).
- The Data Act uses these same definitions by reference (data-act.txt:366, data-act.txt:368).

## 5. The condition that could still cost you the exemption: partner or linked enterprises

- The exemption is conditional on having no partner or linked enterprise that is not itself a micro or small enterprise (data-act.txt:507).
- "Partner" means a 25 % or more holding of capital or voting rights (sme-definition.txt:70).
- "Linked" covers majority voting rights, board control, or dominant influence under a contract, among other things (sme-definition.txt:77-79).
- A normal arm's-length contract manufacturer is neither; then, as an autonomous enterprise, your size is measured only on your own accounts (sme-definition.txt:102).
- If it were a partner, its data would be aggregated proportionally; if linked, 100 % (sme-definition.txt:104, sme-definition.txt:105).
- Worth checking: the "dominant influence … pursuant to a contract" limb could in theory catch an unusually controlling manufacturing agreement (sme-definition.txt:79).

## 6. Does the factory's non-EU location matter?

- Article 7(1) says nothing about where the factory, or you, are established (data-act.txt:507).
- The Regulation applies to manufacturers placing connected products on the Union market "irrespective of the place of establishment" (data-act.txt:293).
- "Placing on the market" is the first making available of the product on the Union market (data-act.txt:360).
- The legal-representative duty is for entities **not** established in the Union (data-act.txt:1018); you are registered in Hungary, so it is not your issue.

## 7. What the exemption does not cover

- Chapters III to VII survive the Chapter II exemption (data-act.txt:507, data-act.txt:282-290).
- For example, Chapter IV on unfair terms applies to business-to-business contracts regardless of your size: a term "unilaterally imposed by an enterprise on another enterprise, shall not be binding on the latter enterprise if it is unfair" (data-act.txt:284, data-act.txt:595).
- Chapter II user rights cannot be excluded by contract to the user's detriment (data-act.txt:509).
- Recital 41 adds that a small enterprise may still be subject as data holder where it is not the manufacturer or a related service provider (data-act.txt:103).
- If the companion app is a related service, its data also fall in Chapter II and the same exemption (data-act.txt:328, data-act.txt:507); if it is not, Chapter II's own scope already leaves it out (data-act.txt:280).

## 8. Dates worth diarising

- **12 September 2025**: general application (data-act.txt:1148); Chapter IV for contracts concluded after that date (data-act.txt:1151); Member States' deadline to notify penalties (data-act.txt:1037) and the Commission's deadline for model contractual terms (data-act.txt:1055).
- **12 September 2026**: the Article 3(1) design duty applies to products placed on the market after that date (data-act.txt:1149) - though Article 7(1) exempts small manufacturers from Chapter II obligations, which include the design obligations (data-act.txt:507, data-act.txt:103).
- **12 January 2027**: switching charges may no longer be imposed; reduced charges are allowed from 11 January 2024 until then (data-act.txt:833, data-act.txt:834).
- **12 September 2027**: Chapter IV reaches certain older contracts (data-act.txt:1152).
- **12 September 2028**: Commission evaluation (data-act.txt:1115).

## 9. Limits of this answer

- The corpus contains only the Data Act and the SME Recommendation. It has no GPSR, CRA, Product Liability Directive, AI Act, VAT/ViDA or employment text, so those parts of the brief cannot be answered from it.
- The Data Act does not define "manufacturer" (data-act.txt:316-402), so it does not settle your importer/manufacturer/distributor question.
- No decision or case law on "subcontracted" is in the corpus; the reading above rests on Recital 41 (data-act.txt:103).

```json
{"findings": [
 {"id": "F1", "claim": "Article 7(1) exempts micro and small enterprises from Chapter II obligations for connected products they manufacture or design, but only if they have no non-SME partner or linked enterprise and are not subcontracted to manufacture or design.", "severity": "high", "evidence": [{"location": "data-act.txt:507", "quote": "The obligations of this Chapter shall not apply to data generated through the use of connected products manufactured or designed or related services provided by a microenterprise or a small enterprise"}]},
 {"id": "F2", "claim": "Recital 41 shows the 'subcontracted' proviso targets the SME that performs manufacturing for a principal, not the SME that hires a contract factory; the principal is the one said to compensate the subcontractor.", "severity": "high", "evidence": [{"location": "data-act.txt:103", "quote": "In such situations, the enterprise which has subcontracted the manufacturing or design to a microenterprise or a small enterprise is able to compensate the subcontractor appropriately."}]},
 {"id": "F3", "claim": "The exemption can still be lost through the partner/linked-enterprise condition; a mere supplier is neither, but control or dominant-influence terms in the manufacturing contract could change that.", "severity": "medium", "evidence": [{"location": "data-act.txt:507", "quote": "provided that that enterprise does not have a partner enterprise or a linked enterprise within the meaning of Article 3 of the Annex to Recommendation 2003/361/EC that does not qualify as a microenterprise or a small enterprise"}, {"location": "sme-definition.txt:70", "quote": "between which there is the following relationship: an enterprise (upstream enterprise) holds, either solely or jointly with one or more linked enterprises within the meaning of paragraph 3, 25 % or more of the capital or voting rights of another enterprise (downstream enterprise)."}, {"location": "sme-definition.txt:79", "quote": "an enterprise has the right to exercise a dominant influence over another enterprise pursuant to a contract entered into with that enterprise or to a provision in its memorandum or articles of association;"}]},
 {"id": "F4", "claim": "Kettle & Fern is a small enterprise, not a microenterprise: 14 staff exceed the micro headcount limb of fewer than 10 persons, and EUR 2.1 million turnover exceeds the EUR 2 million figure (the financial test being turnover and/or balance sheet).", "severity": "medium", "evidence": [{"location": "sme-definition.txt:65", "quote": "a small enterprise is defined as an enterprise which employs fewer than 50 persons and whose annual turnover and/or annual balance sheet total does not exceed EUR 10 million."}, {"location": "sme-definition.txt:66", "quote": "a microenterprise is defined as an enterprise which employs fewer than 10 persons and whose annual turnover and/or annual balance sheet total does not exceed EUR 2 million."}]},
 {"id": "F5", "claim": "If the contract factory is not a partner or linked enterprise, only Kettle & Fern's own accounts count for size; partner data would be aggregated proportionally and linked data at 100 %.", "severity": "medium", "evidence": [{"location": "sme-definition.txt:102", "quote": "In the case of an autonomous enterprise, the data, including the number of staff, are determined exclusively on the basis of the accounts of that enterprise."}, {"location": "sme-definition.txt:104", "quote": "Aggregation is proportional to the percentage interest in the capital or voting rights (whichever is greater)."}, {"location": "sme-definition.txt:105", "quote": "is added 100 % of the data of any enterprise, which is linked directly or indirectly to the enterprise in question"}]},
 {"id": "F6", "claim": "The non-EU location of the contract factory is not a factor in Article 7(1); the Regulation applies to manufacturers irrespective of establishment, and the legal-representative duty concerns entities not established in the Union.", "severity": "medium", "evidence": [{"location": "data-act.txt:293", "quote": "manufacturers of connected products placed on the market in the Union and providers of related services, irrespective of the place of establishment of those manufacturers and providers"}, {"location": "data-act.txt:1018", "quote": "Any entity falling within the scope of this Regulation that makes connected products available or offers services in the Union, and which is not established in the Union, shall designate a legal representative in one of the Member States."}]},
 {"id": "F7", "claim": "Because Kettle & Fern designs the scale, it satisfies the 'manufactured or designed' limb even though another company physically builds it.", "severity": "medium", "evidence": [{"location": "data-act.txt:507", "quote": "connected products manufactured or designed or related services provided by a microenterprise or a small enterprise"}]},
 {"id": "F8", "claim": "The exemption covers only Chapter II; Chapters III to VII (statutory sharing, unfair terms, public-sector exceptional need, switching, international access) still apply.", "severity": "high", "evidence": [{"location": "data-act.txt:282", "quote": "Chapter III applies to any private sector data that is subject to statutory data sharing obligations"}, {"location": "data-act.txt:286", "quote": "Chapter V applies to any private sector data with a focus on non-personal data"}, {"location": "data-act.txt:288", "quote": "Chapter VI applies to any data and services processed by providers of data processing services"}]},
 {"id": "F9", "claim": "Recital 41 warns that a small enterprise may still be subject to the Regulation as a data holder where it is not the manufacturer of the connected product or a related service provider.", "severity": "medium", "evidence": [{"location": "data-act.txt:103", "quote": "A microenterprise or a small enterprise may nevertheless be subject to the requirements laid down by this Regulation as data holder where it is not the manufacturer of the connected product or a provider of related services."}]},
 {"id": "F10", "claim": "The conclusion rests on an explanatory recital: 'subcontracted' is not defined in Article 2, and the operative wording alone is ambiguous.", "severity": "medium", "evidence": [{"location": "data-act.txt:316", "quote": "For the purposes of this Regulation, the following definitions apply:"}, {"location": "data-act.txt:507", "quote": "where the microenterprise and small enterprise is not subcontracted to manufacture or design a connected product or to provide a related service"}]},
 {"id": "F11", "claim": "Key dates: 12 September 2025 general application and new Chapter IV contracts; 12 September 2026 for the Article 3(1) design duty; no switching charges from 12 January 2027.", "severity": "medium", "evidence": [{"location": "data-act.txt:1148", "quote": "It shall apply from 12 September 2025."}, {"location": "data-act.txt:1149", "quote": "The obligation resulting from Article 3(1) shall apply to connected products and the services related to them placed on the market after 12 September 2026."}, {"location": "data-act.txt:833", "quote": "From 12 January 2027, providers of data processing services shall not impose any switching charges on the customer for the switching process."}]},
 {"id": "F12", "claim": "If the companion app is a related service, its data fall in Chapter II and are covered by the same small-enterprise exemption.", "severity": "low", "evidence": [{"location": "data-act.txt:328", "quote": "means a digital service, other than an electronic communications service, including software, which is connected with the product at the time of the purchase, rent or lease in such a way that its absence would prevent the connected product from performing one or more of its functions"}, {"location": "data-act.txt:507", "quote": "related services provided by a microenterprise or a small enterprise"}]},
 {"id": "F13", "claim": "Growth in headcount or turnover does not immediately change your size category; the ceilings must be exceeded over two consecutive accounting periods.", "severity": "low", "evidence": [{"location": "sme-definition.txt:90", "quote": "this will not result in the loss or acquisition of the status of medium-sized, small or microenterprise unless those ceilings are exceeded over two consecutive accounting periods."}]}
]}
```
