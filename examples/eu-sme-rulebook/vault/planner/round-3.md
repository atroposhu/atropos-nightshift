---
type: planner
round: 3
model: subq-savant-1.4
---

# Planner, round 3

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

The planner read **2,998,940 tokens in one request**: the complete source corpus and every report and review written so far (105 documents).

## Planner note

### Planning note

The run now has reports (and mostly reviews) on accessibility, AI, cyber, product placement, customs, employment, data, eIDAS, contract terms, cross-border selling, VAT, size class and waste/EPR. That covers most of the brief. Two questions still get conflicting answers inside the run's own output, and several source documents have never been examined.

#### Where the run disagrees

- **Are you a microenterprise?** The accessibility report states flatly that the 14-person, EUR 2.1 million company is not a microenterprise, and the cyber report repeats it from the 10-person limit. The size-class report says micro status is not mathematically excluded, because headcount is counted in annual work units (AWU) and the financial test is turnover *or* balance-sheet total. For you this matters directly: micro status decides the European Accessibility Act exemption for services and several packaging exemptions. It cannot be settled without your AWU figure, your balance-sheet total and your group structure.
- **Does the contract factory cost you the Data Act exemption?** One report concludes that the "subcontracted" proviso targets the enterprise that *takes* manufacturing work, not the one that hires a factory. Another lists subcontracting as a way to lose the Chapter II exemption, and a review marks the point as unresolved. The operative wording is ambiguous, so treat the exemption as at risk until it is checked.

#### What is still unread

The full Unfair Commercial Practices Directive (only its Omnibus amendments were used), the Platform-to-Business Regulation (your app store), payment services and instant payments (your checkout), company law (registers and branches across nine countries) and trade secrets (recipe data and prompts). No report has touched them.

#### What this does not cover

Hungarian implementing law, national fees and penalties, and the content of later implementing or delegated acts are not in the corpus, so they cannot be answered here.

## Contradictions it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
| 1 | Whether Kettle & Fern is a microenterprise - which decides the EAA exemption for services and several packaging exemptions - is answered 'no' in some reports and 'not excluded' in another. | [accessibility-for-shop-and-app](../research/accessibility-for-shop-and-app.md) (`reports/accessibility-for-shop-and-app.md:56`)<br>[cyber-duties](../research/cyber-duties.md) (`reports/cyber-duties.md:72`)<br>[size-class-and-exemptions](../research/size-class-and-exemptions.md) (`reports/size-class-and-exemptions.md:100`)<br>[`sme-definition.txt:66`](../../corpus/sme-definition.txt#L66) | verified |
| 2 | Whether the contract factory removes the Data Act small-enterprise exemption from the Chapter II data-access obligations. | [data-act-exemption-subcontracting](../research/data-act-exemption-subcontracting.md) (`reports/data-act-exemption-subcontracting.md:5`)<br>[size-class-and-exemptions](../research/size-class-and-exemptions.md) (`reports/size-class-and-exemptions.md:82`)<br>[online-shop-data](../research/online-shop-data.md) (`reviews/online-shop-data.md:3`) | verified |

Quotes verified: 7 of 7.

## Gaps it found

| # | Finding | Evidence | Quote check |
| :- | :- | :- | :- |
| 1 | The full Unfair Commercial Practices Directive is in the corpus, but no report examines its base prohibitions - only the Omnibus amendments to it have been used. | [`unfair-commercial-practices.txt:120`](../../corpus/unfair-commercial-practices.txt#L120)<br>[`unfair-commercial-practices.txt:134`](../../corpus/unfair-commercial-practices.txt#L134) | verified |
| 2 | The Platform-to-Business Regulation has never been examined, although as a developer selling through an app store Kettle & Fern is a business user of an online intermediation service. | [`platform-to-business.txt:129`](../../corpus/platform-to-business.txt#L129) | verified |
| 3 | Payment law has never been examined: PSD2 strong customer authentication and the Instant Payments Regulation duties on sending and receiving instant transfers and on free payee verification are unaddressed. | [`payment-services.txt:1465`](../../corpus/payment-services.txt#L1465)<br>[`instant-payments.txt:123`](../../corpus/instant-payments.txt#L123)<br>[`instant-payments.txt:159`](../../corpus/instant-payments.txt#L159) | verified |
| 4 | Company law has never been examined - registers, branch disclosure and cross-border establishment - although Kettle & Fern is registered in Hungary and sells in nine Member States. | [`company-law.txt:451`](../../corpus/company-law.txt#L451) | verified |
| 5 | Trade secrets have never been examined, although recipe content, prompts and model outputs are exactly the kind of information the Directive protects. | [`trade-secrets.txt:125`](../../corpus/trade-secrets.txt#L125) | verified |
| 6 | A question a report left open: whether the web shop qualifies as an online platform under the DSA depends on features such as reviews or marketplace functions. | [online-shop-data](../research/online-shop-data.md) (`reports/online-shop-data.md:99`) | verified |

Quotes verified: 9 of 9.

## Tasks it queued

- [Which of our obligations start on which date between now and 2030?](../research/hard-deadlines-2025-2030.md): The brief explicitly asks which duties have a deadline that could be missed. Today each report carries its own partial date table and none has been cross-checked against the others; reading the application dates from the source acts gives one verified calendar.
- [Which of our web-shop practices are unfair or prohibited outright under the Unfair...](../research/ucpd-web-shop.md): The base UCPD text is in the corpus but only its Omnibus amendments have been examined; bait advertising, aggressive practices and inertia selling are unchecked, and both the shop and the AI assistant make claims that fall under it.
- [Which payment methods must our web shop accept and how and who bears the loss if a...](../research/payments-in-the-shop.md): No report covers payment law, even though the shop takes payments and the corpus contains both PSD2 and the Instant Payments Regulation; the duties include security, fee limits and liability for a misdirected transfer.
- [What transparency, notice, ranking and complaint rights do we have against the store...](../research/app-store-terms.md): The app store is our route to iPhone users and handles subscription billing. The P2B Regulation is in the corpus and has never been examined, and the shop-terms report only covers our own contract with consumers.
