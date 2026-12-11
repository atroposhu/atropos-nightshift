# Planning note

The run now has reports (and mostly reviews) on accessibility, AI, cyber, product placement, customs, employment, data, eIDAS, contract terms, cross-border selling, VAT, size class and waste/EPR. That covers most of the brief. Two questions still get conflicting answers inside the run's own output, and several source documents have never been examined.

## Where the run disagrees

- **Are you a microenterprise?** The accessibility report states flatly that the 14-person, EUR 2.1 million company is not a microenterprise, and the cyber report repeats it from the 10-person limit. The size-class report says micro status is not mathematically excluded, because headcount is counted in annual work units (AWU) and the financial test is turnover *or* balance-sheet total. For you this matters directly: micro status decides the European Accessibility Act exemption for services and several packaging exemptions. It cannot be settled without your AWU figure, your balance-sheet total and your group structure.
- **Does the contract factory cost you the Data Act exemption?** One report concludes that the "subcontracted" proviso targets the enterprise that *takes* manufacturing work, not the one that hires a factory. Another lists subcontracting as a way to lose the Chapter II exemption, and a review marks the point as unresolved. The operative wording is ambiguous, so treat the exemption as at risk until it is checked.

## What is still unread

The full Unfair Commercial Practices Directive (only its Omnibus amendments were used), the Platform-to-Business Regulation (your app store), payment services and instant payments (your checkout), company law (registers and branches across nine countries) and trade secrets (recipe data and prompts). No report has touched them.

## What this does not cover

Hungarian implementing law, national fees and penalties, and the content of later implementing or delegated acts are not in the corpus, so they cannot be answered here.

```json
{"contradictions": [
  {"claim": "Whether Kettle & Fern is a microenterprise - which decides the EAA exemption for services and several packaging exemptions - is answered 'no' in some reports and 'not excluded' in another.", "evidence": [
    {"location": "reports/accessibility-for-shop-and-app.md:56", "quote": "The 14-person company with EUR 2.1 million turnover is not a microenterprise"},
    {"location": "reports/cyber-duties.md:72", "quote": "You are a small enterprise, not a microenterprise, because a microenterprise has fewer than 10 persons"},
    {"location": "reports/size-class-and-exemptions.md:100", "quote": "Microenterprise status is not mathematically excluded for the SME Recommendation"},
    {"location": "sme-definition.txt:66", "quote": "a microenterprise is defined as an enterprise which employs fewer than 10 persons and whose annual turnover and/or annual balance sheet total does not exceed EUR 2 million."}
  ]},
  {"claim": "Whether the contract factory removes the Data Act small-enterprise exemption from the Chapter II data-access obligations.", "evidence": [
    {"location": "reports/data-act-exemption-subcontracting.md:5", "quote": "is written for the enterprise that *takes* manufacturing work from someone else, not for the enterprise that *hires* a contract factory"},
    {"location": "reports/size-class-and-exemptions.md:82", "quote": "but the exemption is lost if you have a non-SME partner or linked enterprise or are subcontracted to manufacture or design"},
    {"location": "reviews/online-shop-data.md:3", "quote": "makes the exemption conditional on the small enterprise **not being subcontracted** to manufacture or design the connected product"}
  ]}
],
"gaps": [
  {"claim": "The full Unfair Commercial Practices Directive is in the corpus, but no report examines its base prohibitions - only the Omnibus amendments to it have been used.", "evidence": [
    {"location": "unfair-commercial-practices.txt:120", "quote": "1. Unfair commercial practices shall be prohibited."},
    {"location": "unfair-commercial-practices.txt:134", "quote": "5. Annex I contains the list of those commercial practices which shall in all circumstances be regarded as unfair."}
  ]},
  {"claim": "The Platform-to-Business Regulation has never been examined, although as a developer selling through an app store Kettle & Fern is a business user of an online intermediation service.", "evidence": [
    {"location": "platform-to-business.txt:129", "quote": "1. The purpose of this Regulation is to contribute to the proper functioning of the internal market by laying down rules to ensure that business users of online intermediation services and corporate website users in relation to online search engines are granted appropriate transparency, fairness and effective redress possibilities."}
  ]},
  {"claim": "Payment law has never been examined: PSD2 strong customer authentication and the Instant Payments Regulation duties on sending and receiving instant transfers and on free payee verification are unaddressed.", "evidence": [
    {"location": "payment-services.txt:1465", "quote": "1. Member States shall ensure that a payment service provider applies strong customer authentication where the payer:"},
    {"location": "instant-payments.txt:123", "quote": "1. PSPs that offer to their PSUs a payment service of sending and receiving credit transfers shall offer to all of their PSUs a payment service of sending and receiving instant credit transfers."},
    {"location": "instant-payments.txt:159", "quote": "2. The services referred to in Article 5c shall be provided to all PSUs free of charge."}
  ]},
  {"claim": "Company law has never been examined - registers, branch disclosure and cross-border establishment - although Kettle & Fern is registered in Hungary and sells in nine Member States.", "evidence": [
    {"location": "company-law.txt:451", "quote": "1. In each Member State, a file shall be opened in a central, commercial or companies register (‘the register’), for each of the companies registered therein."}
  ]},
  {"claim": "Trade secrets have never been examined, although recipe content, prompts and model outputs are exactly the kind of information the Directive protects.", "evidence": [
    {"location": "trade-secrets.txt:125", "quote": "‘trade secret’ means information which meets all of the following requirements:"}
  ]},
  {"claim": "A question a report left open: whether the web shop qualifies as an online platform under the DSA depends on features such as reviews or marketplace functions.", "evidence": [
    {"location": "reports/online-shop-data.md:99", "quote": "depends on its specific features, such as reviews or marketplace functions"}
  ]}
],
"next_tasks": [
  {"id": "hard-deadlines-2025-2030", "question": "Which of our obligations start on which date between now and 2030, and which of those dates is the earliest one we could miss without noticing?", "sources": ["accessibility-act.txt", "ai-act.txt", "batteries.txt", "cyber-resilience-act.txt", "data-act.txt", "packaging.txt", "pay-transparency.txt", "product-liability.txt", "product-safety.txt", "right-to-repair.txt", "customs-code.txt", "vida-directive.txt"], "why": "The brief explicitly asks which duties have a deadline that could be missed. Today each report carries its own partial date table and none has been cross-checked against the others; reading the application dates from the source acts gives one verified calendar."},
  {"id": "ucpd-web-shop", "question": "Which of our web-shop practices - claims about the scale and the AI assistant, was/now prices, reviews and the subscription - are unfair or prohibited outright under the Unfair Commercial Practices Directive, and can consumers or an authority obtain an injunction or a fine against us?", "sources": ["unfair-commercial-practices.txt", "omnibus.txt", "green-transition-consumers.txt", "price-indication.txt", "consumer-rights.txt", "representative-actions.txt"], "why": "The base UCPD text is in the corpus but only its Omnibus amendments have been examined; bait advertising, aggressive practices and inertia selling are unchecked, and both the shop and the AI assistant make claims that fall under it."},
  {"id": "payments-in-the-shop", "question": "Which payment methods must our web shop accept and how - strong customer authentication, limits on surcharges, verification of the payee and the duties that come with instant credit transfers - and who bears the loss if a payment is fraudulent or sent to the wrong account?", "sources": ["payment-services.txt", "instant-payments.txt", "consumer-rights.txt", "ecommerce.txt", "geo-blocking.txt"], "why": "No report covers payment law, even though the shop takes payments and the corpus contains both PSD2 and the Instant Payments Regulation; the duties include security, fee limits and liability for a misdirected transfer."},
  {"id": "app-store-terms", "question": "As a small developer that distributes our app and sells the subscription through an app store, what transparency, notice, ranking and complaint rights do we have against the store operator under the Platform-to-Business Regulation, and what does the Digital Markets Act add?", "sources": ["platform-to-business.txt", "digital-markets-act.txt", "dsa.txt", "digital-content.txt", "consumer-rights.txt"], "why": "The app store is our route to iPhone users and handles subscription billing. The P2B Regulation is in the corpus and has never been examined, and the shop-terms report only covers our own contract with consumers."}
]}
```
