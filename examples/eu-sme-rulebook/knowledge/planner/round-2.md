---
type: planner
round: 2
model: subq-savant-1.4
---

# Planner, round 2

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

The planner read **2,966,974 tokens in one request**: the complete source corpus and every report and review written so far (97 documents).

## Planner note

#### Note

**Contradictions (4).** (1) `ai-in-an-sme` says the corpus does not reproduce the SME thresholds and that the size class cannot be confirmed, while `size-class-and-exemptions` computes "small, not micro" from `sme-definition.txt` (`selling-products` repeats the same wrong "not in the corpus" claim). (2) `online-shop-data` treats the Data Act small-enterprise exemption as available, while its review finds the point unclear because Article 7(1) also withdraws the exemption where the enterprise is subcontracted to manufacture or design the product - and the scale is made by a contract factory. (3) `waste-and-chemicals-epr` calls the WEEE authorised representative optional ("where allowed"), while `weee.txt:313` makes it mandatory for a distance seller selling into a Member State where it is not established. (4) The accessibility report says "both tests fail" for microenterprise status, but only turnover and staff are known; the financial test is turnover **or** balance-sheet total, so a balance sheet of EUR 2 million or less would still satisfy it.

**Gaps.** No report examines the Geo-blocking Regulation, the Services Directive, the Unfair Contract Terms or Price Indication Directives, or the digital-content rules for the app subscription - all of which sit in the corpus and apply to a nine-country web shop. The packaging/battery "producer" question for sales to Austrian and German retailers was left open by `selling-products`.

**Plan.** Four tasks: cross-border shop access (geo-blocking), eIDAS/wallet, shop terms and pricing plus subscription, and the Data Act subcontracting question.

## Contradictions it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
| 1 | The AI report says the corpus does not contain the SME thresholds and that Kettle & Fern's size class cannot be confirmed, while the size-class report computes the class from the SME Recommendation text that is in the corpus. | [ai-in-an-sme](../research/ai-in-an-sme.md) (`reports/ai-in-an-sme.md:72`)<br>[size-class-and-exemptions](../research/size-class-and-exemptions.md) (`reports/size-class-and-exemptions.md:13`)<br>[`sme-definition.txt:66`](../../corpus/sme-definition.txt#L66) | verified |
| 2 | The online-shop report treats the Data Act small-enterprise exemption as available, while its review finds that unclear because Article 7(1) also withdraws the exemption where the small enterprise is subcontracted to manufacture or design the connected product - and the scale comes from a contract factory. | [online-shop-data](../research/online-shop-data.md) (`reports/online-shop-data.md:112`)<br>[online-shop-data](../research/online-shop-data.md) (`reviews/online-shop-data.md:22`)<br>[`data-act.txt:507`](../../corpus/data-act.txt#L507) | verified |
| 3 | The waste report presents a WEEE authorised representative as optional ('where allowed'), while the source makes it mandatory for a distance seller that sells into a Member State where it is not established. | [waste-and-chemicals-epr](../research/waste-and-chemicals-epr.md) (`reports/waste-and-chemicals-epr.md:26`)<br>[`weee.txt:313`](../../corpus/weee.txt#L313) | verified |
| 4 | The accessibility report says both microenterprise tests fail, but the financial test is turnover OR balance-sheet total and the balance sheet is unknown, so only the staff test is decisive on the facts given. | [accessibility-for-shop-and-app](../research/accessibility-for-shop-and-app.md) (`reports/accessibility-for-shop-and-app.md:56`)<br>[accessibility-for-shop-and-app](../research/accessibility-for-shop-and-app.md) (`reviews/accessibility-for-shop-and-app.md:8`)<br>[`accessibility-act.txt:342`](../../corpus/accessibility-act.txt#L342) | quote not found within 3 lines of the location |

Quotes verified: 9 of 11.

## Gaps it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
| 1 | No report examines the Geo-blocking Regulation or the Services Directive, although both directly govern a web shop selling to consumers in nine Member States: access to the online interface may not be blocked by nationality or residence, and general conditions of access may not discriminate. | [`geo-blocking.txt:155`](../../corpus/geo-blocking.txt#L155)<br>[`services-directive.txt:616`](../../corpus/services-directive.txt#L616) | verified |
| 2 | No report covers eIDAS or the European Digital Identity Framework, although the shop authenticates users and the app may use the EU Digital Identity Wallet: qualified electronic signatures have the legal effect of a handwritten signature, and Member States must provide wallets. | [`eidas.txt:605`](../../corpus/eidas.txt#L605)<br>[`eidas2.txt:322`](../../corpus/eidas2.txt#L322) | verified |
| 3 | No report examines the Unfair Contract Terms Directive or the Price Indication Directive, although the web shop's terms and price displays are consumer contracts: non-negotiated terms causing a significant imbalance do not bind the consumer, and selling and unit prices must be shown. | [`unfair-contract-terms.txt:52`](../../corpus/unfair-contract-terms.txt#L52)<br>[`price-indication.txt:59`](../../corpus/price-indication.txt#L59) | verified |
| 4 | No report covers Directive (EU) 2019/770 for the app's optional subscription, although it applies to digital services supplied for a price and requires, among other things, updates that keep the service in conformity. | [`digital-content.txt:313`](../../corpus/digital-content.txt#L313) | verified |
| 5 | The selling-products report left open who is the 'producer' for batteries and packaging when Kettle & Fern sells to Austrian and German retailers; the Packaging Regulation defines the producer by establishment in the Member State where the packaged product is first made available on that territory. | [`packaging.txt:460`](../../corpus/packaging.txt#L460) | verified |

Quotes verified: 8 of 8.

## Tasks it queued

- [Geo-blocking, Services Directive and cross-border access for the web shop](../research/geo-blocking-cross-border-shop.md): No report covers geo-blocking or the Services Directive, and the brief asks which EU rules apply to a shop selling in nine countries; discriminatory access or payment rules are a direct enforcement risk.
- [eIDAS, e-signatures and the EU Digital Identity Wallet for the shop and app](../research/eidas-digital-identity-wallet.md): No report covers eIDAS or the wallet, although the shop authenticates users and the wallet is a new, accessibility-relevant identification means for cross-border services.
- [Web-shop terms, price display and the app subscription](../research/shop-terms-pricing-subscription.md): No report examines the Unfair Contract Terms Directive, the Price Indication Directive or the Digital Content Directive, all of which apply to the shop's consumer contracts and to the subscription.
- [Does the contract factory remove the Data Act small-enterprise exemption?](../research/data-act-exemption-subcontracting.md): The online-shop report says the exemption likely applies and its review says the position is unclear because of the contract factory; the answer changes what data the scale and app must make available from 12 September 2026.
