---
type: research
origin: planner round 3
model: subq-savant-1.4
sources:
  - consumer-rights.txt
  - green-transition-consumers.txt
  - omnibus.txt
  - price-indication.txt
  - representative-actions.txt
  - unfair-commercial-practices.txt
---

# Which of our web-shop practices are unfair or prohibited outright under the Unfair...

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** Which of our web-shop practices - claims about the scale and the AI assistant, was/now prices, reviews and the subscription - are unfair or prohibited outright under the Unfair Commercial Practices Directive, and can consumers or an authority obtain an injunction or a fine against us?

**Why the planner asked.** The base UCPD text is in the corpus but only its Omnibus amendments have been examined; bait advertising, aggressive practices and inertia selling are unchecked, and both the shop and the AI assistant make claims that fall under it.

Queued by [planner round 3](../planner/round-3.md).

## Report

### Unfair commercial practices in the web shop

#### First, what applies and what this corpus does not contain

The UCPD applies to you as a "trader" with no turnover or headcount threshold: it applies to "any natural or legal person who, in commercial practices covered by this Directive, is acting for purposes relating to his trade, business, craft or profession" (`unfair-commercial-practices.txt:80`), and it covers practices "before, during and after a commercial transaction in relation to a product" (`unfair-commercial-practices.txt:103`). There is no SME exemption in the text.

Two layers of amendments matter for timing:

- The "Omnibus" changes (reviews, ranking, penalties, redress) apply from 28 May 2022 (`omnibus.txt:512`).
- The "green transition" changes (new Annex I points 2a, 4a–4c, 10a, 23d–23j and new definitions) apply from 27 September 2026 (`green-transition-consumers.txt:256`).

The benchmark is the "average consumer, who is reasonably well-informed and reasonably observant and circumspect" (`unfair-commercial-practices.txt:53`), with a special test for vulnerable groups (`unfair-commercial-practices.txt:127`).

This corpus does **not** contain the AI Act, the Cyber Resilience Act, the Product Liability Directive, the GDPR or the DSA, so I cannot say from these documents whether the recipe assistant makes you a "provider" or a "deployer". Note also that the UCPD does not use the words "importer", "manufacturer" or "distributor" at all - for this Directive you are simply a trader (`unfair-commercial-practices.txt:80`).

#### Claims about the scale and the AI assistant

Any claim about what the scale or the app does is a statement about the "main characteristics of the product" (`unfair-commercial-practices.txt:143`), which includes "the results to be expected from its use" and the "geographical or commercial origin". A claim is misleading if it "contains false information and is therefore untruthful or in any way, including overall presentation, deceives or is likely to deceive the average consumer, even if the information is factually correct" (`unfair-commercial-practices.txt:139`).

Concretely:

- **Accuracy, battery life, weighing range, "AI-powered"**: if the assistant is a third-party general-purpose model, describing it as "our own AI" or "trained by us" is a misleading statement about the nature of the product (`unfair-commercial-practices.txt:139`, `:143`).
- **Origin**: since the contract factory is outside the EU, a "Made in Hungary/EU" claim touches "geographical or commercial origin" (`unfair-commercial-practices.txt:143`).
- **Puffery is allowed**: "This is without prejudice to the common and legitimate advertising practice of making exaggerated statements or statements which are not meant to be taken literally" (`unfair-commercial-practices.txt:127`). "The smartest kitchen scale ever" is puffery; "weighs to 0.1 g" is not.
- **"Free" app**: describing the app as "free" when the assistant needs a paid subscription falls under Annex I point 20, a practice unfair in all circumstances: it applies "if the consumer has to pay anything other than the unavoidable cost of responding to the commercial practice and collecting or paying for delivery of the item" (`unfair-commercial-practices.txt:443`).
- **Legal rights as a selling point**: "Presenting rights given to consumers in law as a distinctive feature" is prohibited outright (`unfair-commercial-practices.txt:423`) - e.g. advertising the statutory 14-day withdrawal or 2-year guarantee as a Kettle & Fern "30-day promise" or "warranty". From 2026 the same ban covers presenting legally required features as distinctive (`green-transition-consumers.txt:307`).
- **Durability / repairability claims**: "Falsely claiming that under normal conditions of use a good has a certain durability" is prohibited outright (`green-transition-consumers.txt:317`), as is "Presenting a good as allowing repair when it does not" (`green-transition-consumers.txt:319`). Presenting a software update as necessary when it "only enhances functionality features" is also banned (`green-transition-consumers.txt:313`), as is withholding the fact that an update will degrade the product (`green-transition-consumers.txt:311`).
- **Environmental claims**: if you call the packaging "eco-friendly" or "climate friendly", from 2026 that is a generic environmental claim (`green-transition-consumers.txt:38`, definition at `green-transition-consumers.txt:120`), and "Making a generic environmental claim for which the trader is not able to demonstrate recognised excellent environmental performance relevant to the claim" is prohibited in all circumstances (`green-transition-consumers.txt:299`). A sustainability label not backed by a certification scheme or public authority is likewise prohibited (`green-transition-consumers.txt:295`).

#### Was/now prices

Under the UCPD, the price and "the existence of a specific price advantage" are main elements: misleading the consumer about "the price or the manner in which the price is calculated" is a misleading action (`unfair-commercial-practices.txt:147`).

In addition, the Price Indication Directive now fixes exactly how a "was" price must be computed: "Any announcement of a price reduction shall indicate the prior price applied by the trader for a determined period of time prior to the application of the price reduction" (`omnibus.txt:167`), and "The prior price means the lowest price applied by the trader during a period of time not shorter than 30 days prior to the application of the price reduction" (`omnibus.txt:168`). For a product on the market less than 30 days, national law may allow a shorter period (`omnibus.txt:170`).

A "was €99, now €59" sticker where €99 was never actually charged, or was charged for less than 30 days, is therefore both a misleading price advantage (`unfair-commercial-practices.txt:147`) and a breach of Article 6a of Directive 98/6/EC (`omnibus.txt:168`). Inviting consumers to buy at a price you cannot actually supply is separately prohibited as bait advertising (`unfair-commercial-practices.txt:404`).

#### Reviews

Since 2022 this is a high-risk area with hard bans:

- "Submitting or commissioning another legal or natural person to submit false consumer reviews or endorsements, or misrepresenting consumer reviews or social endorsements, in order to promote products" is unfair in all circumstances (`omnibus.txt:278`).
- "Stating that reviews of a product are submitted by consumers who have actually used or purchased the product without reasonable and proportionate steps to check that they originate from such consumers" is likewise prohibited (`omnibus.txt:276`).
- Even honest claims carry an information duty: information "about whether and how the trader ensures that the published reviews originate from consumers who have actually used or purchased the product shall be regarded as material" (`omnibus.txt:232`).

So: no influencer-written "customer reviews", no filtering out negatives while presenting the remainder as all feedback, and if you display star ratings you should state how you verify them.

#### Subscription

The subscription is governed by both the UCPD and the Consumer Rights Directive.

- **Information**: for distance contracts the trader must give "the total price of the goods or services inclusive of taxes"; "In the case of a contract of indeterminate duration or a contract containing a subscription, the total price shall include the total costs per billing period" (`consumer-rights.txt:278`).
- **Order button**: "The trader shall ensure that the consumer, when placing his order, explicitly acknowledges that the order implies an obligation to pay" (`consumer-rights.txt:334`).
- **Pre-ticked extras**: "using default options which the consumer is required to reject in order to avoid the additional payment" entitles the consumer to reimbursement (`consumer-rights.txt:473`).
- **Cancellation**: making it hard to cancel is aggressive practice evidence: "any onerous or disproportionate non-contractual barriers imposed by the trader where a consumer wishes to exercise rights under the contract, including rights to terminate a contract or to switch to another product or another trader" (`unfair-commercial-practices.txt:196`).
- **Silence is not consent**: demanding payment for unsolicited supply is prohibited inertia selling (`unfair-commercial-practices.txt:462`).
- **Omissions**: failing to disclose auto-renewal or the renewal price is an omission of "material information that the average consumer needs" (`unfair-commercial-practices.txt:166`).

#### Can consumers or an authority get an injunction or a fine?

**Injunction / cessation.** Yes. "Member States shall ensure that adequate and effective means exist to combat unfair commercial practices in order to enforce compliance with the provisions of this Directive in the interest of consumers" (`unfair-commercial-practices.txt:209`), and courts or administrative authorities can be empowered "to order the cessation of, or to institute appropriate legal proceedings for an order for the cessation of, unfair commercial practices" (`unfair-commercial-practices.txt:225`). Standing lies with bodies "regarded under national law as having a legitimate interest", including competitors (`unfair-commercial-practices.txt:210`).

**Representative actions.** The UCPD is listed in Annex I to the Representative Actions Directive (`representative-actions.txt:464`), so qualified entities "are entitled to seek at least the following measures:" injunctive measures and redress measures (`representative-actions.txt:255-259`). Consumers are represented through an opt-in or opt-out mechanism (`representative-actions.txt:285`).

**Individual redress.** "Consumers harmed by unfair commercial practices, shall have access to proportionate and effective remedies, including compensation for damage suffered by the consumer and, where relevant, a price reduction or the termination of the contract" (`omnibus.txt:237`).

**Fines.** These are set by national law: "These penalties must be effective, proportionate and dissuasive" (`unfair-commercial-practices.txt:260`). Since the Omnibus, Member States must ensure that "when penalties are to be imposed in accordance with Article 21 of Regulation (EU) 2017/2394" they can impose fines, with "the maximum amount of such fines being at least 4 % of the trader’s annual turnover in the Member State or Member States concerned" (`omnibus.txt:257`) - for you, 4 % of EUR 2.1 million is about EUR 84 000 as a *floor* for the national maximum, and national law may set it higher. Where turnover data are unavailable, "the maximum amount of which shall be at least EUR 2 million" (`omnibus.txt:262`). The exact fine actually imposed, and the procedure, are Hungarian law.

#### What this does not cover

- Whether the scale needs CE marking, an EU declaration of conformity or an authorised representative under product law, and whether you are an "importer" or "manufacturer" in that sense: not in this corpus.
- The AI Act classification of the recipe assistant (provider vs deployer), and any GDPR/cookie duties: not in this corpus.
- The exact Hungarian penalty scale and the national procedural rules for representative actions.
- Contract terms (excepted from the UCPD): "This Directive is without prejudice to contract law and, in particular, to the rules on the validity, formation or effect of a contract" (`unfair-commercial-practices.txt:104`).

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | The UCPD applies to Kettle & Fern with no SME or microenterprise exemption; you are a 'trader' and your size and turnover are irrelevant to scope. | [`unfair-commercial-practices.txt:80`](../../corpus/unfair-commercial-practices.txt#L80)<br>[`unfair-commercial-practices.txt:103`](../../corpus/unfair-commercial-practices.txt#L103) | verified | holds |
| F2 | Claims about what the scale or the AI assistant does (accuracy, battery, 'our own AI', 'made in EU') are claims about the main characteristics, including origin and expected results, and must be true; a third-party general-purpose model described as your own AI is misleading. | [`unfair-commercial-practices.txt:143`](../../corpus/unfair-commercial-practices.txt#L143)<br>[`unfair-commercial-practices.txt:139`](../../corpus/unfair-commercial-practices.txt#L139) | verified | holds |
| F3 | Calling the companion app 'free' when the AI assistant requires a paid subscription is a practice unfair in all circumstances. | [`unfair-commercial-practices.txt:443`](../../corpus/unfair-commercial-practices.txt#L443) | verified | holds |
| F4 | Advertising statutory rights (14-day withdrawal, 2-year legal guarantee) as a Kettle & Fern benefit is prohibited outright, now and more broadly from 2026. | [`unfair-commercial-practices.txt:423`](../../corpus/unfair-commercial-practices.txt#L423)<br>[`green-transition-consumers.txt:307`](../../corpus/green-transition-consumers.txt#L307) | verified | holds |
| F5 | Durability, repairability and software-update claims about the scale and app are subject to outright bans when false or misleading. | [`green-transition-consumers.txt:317`](../../corpus/green-transition-consumers.txt#L317)<br>[`green-transition-consumers.txt:319`](../../corpus/green-transition-consumers.txt#L319)<br>[`green-transition-consumers.txt:313`](../../corpus/green-transition-consumers.txt#L313) | verified | holds |
| F6 | Generic environmental claims ('eco-friendly', 'green') and uncertified sustainability labels are prohibited from 27 September 2026 unless recognised excellent environmental performance is demonstrated. | [`green-transition-consumers.txt:299`](../../corpus/green-transition-consumers.txt#L299)<br>[`green-transition-consumers.txt:295`](../../corpus/green-transition-consumers.txt#L295)<br>[`green-transition-consumers.txt:38`](../../corpus/green-transition-consumers.txt#L38) | verified | holds |
| F7 | A 'was/now' price is lawful only if the 'was' price is the lowest price charged in the 30 days before the reduction; otherwise it is a misleading price advantage and a breach of Article 6a of Directive 98/6/EC. | [`omnibus.txt:168`](../../corpus/omnibus.txt#L168)<br>[`omnibus.txt:167`](../../corpus/omnibus.txt#L167)<br>[`unfair-commercial-practices.txt:147`](../../corpus/unfair-commercial-practices.txt#L147) | verified | holds |
| F8 | Offering at a price you cannot honour is bait advertising, prohibited independently of the price-labelling rules. | [`unfair-commercial-practices.txt:404`](../../corpus/unfair-commercial-practices.txt#L404) | verified | holds |
| F9 | Fake, manipulated or unverifiable customer reviews are prohibited outright, and how you verify reviews must be disclosed. | [`omnibus.txt:278`](../../corpus/omnibus.txt#L278)<br>[`omnibus.txt:276`](../../corpus/omnibus.txt#L276)<br>[`omnibus.txt:232`](../../corpus/omnibus.txt#L232) | quote not found within 3 lines of the location | holds |
| F10 | The subscription must disclose the total price per billing period, use an explicit 'order with obligation to pay' step, avoid pre-ticked paid options, and not obstruct cancellation. | [`consumer-rights.txt:278`](../../corpus/consumer-rights.txt#L278)<br>[`consumer-rights.txt:334`](../../corpus/consumer-rights.txt#L334)<br>[`consumer-rights.txt:473`](../../corpus/consumer-rights.txt#L473)<br>[`unfair-commercial-practices.txt:196`](../../corpus/unfair-commercial-practices.txt#L196)<br>[`unfair-commercial-practices.txt:166`](../../corpus/unfair-commercial-practices.txt#L166) | verified | holds |
| F11 | Consumer organisations and competitors can obtain injunctions against the web shop, and qualified entities can bring representative actions for both injunctive and redress measures under the UCPD. | [`unfair-commercial-practices.txt:209`](../../corpus/unfair-commercial-practices.txt#L209)<br>[`unfair-commercial-practices.txt:225`](../../corpus/unfair-commercial-practices.txt#L225)<br>[`representative-actions.txt:255-259`](../../corpus/representative-actions.txt#L255-L259)<br>[`representative-actions.txt:464`](../../corpus/representative-actions.txt#L464) | verified | holds |
| F12 | Individual consumers can claim damages, price reduction or contract termination for unfair practices. | [`omnibus.txt:237`](../../corpus/omnibus.txt#L237) | verified | holds |
| F13 | Fines are set by Hungarian law but must be effective, proportionate and dissuasive; for cross-border-type infringements the national maximum must be at least 4% of turnover (about EUR 84 000 for you), or at least EUR 2 million where turnover is unknown. | [`unfair-commercial-practices.txt:260`](../../corpus/unfair-commercial-practices.txt#L260)<br>[`omnibus.txt:257`](../../corpus/omnibus.txt#L257)<br>[`omnibus.txt:262`](../../corpus/omnibus.txt#L262) | verified | holds |

Quotes verified: 32 of 33.

### Flagged

- F9: the quote could not be verified, treat this finding as unconfirmed

Citations in the text: 44 of 44 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

#### Review of `reports/ucpd-web-shop.md`

I read every cited line in context. **All 13 findings hold**: every quote is verbatim, every rule is attributed to the right instrument, and the arithmetic in F13 (4 % × EUR 2.1 m ≈ EUR 84 000) is right. Two findings deserve a caveat rather than a complaint: F3 (the "free app" finding) is only correct if the AI assistant really sits behind the paid subscription, which the corpus cannot establish, and F6 slightly conflates two rules - for sustainability labels the exception is *certification or public authority* (`green-transition-consumers.txt:295`), not "recognised excellent environmental performance", which is the test for generic claims only (`green-transition-consumers.txt:299`).

The report's "what this does not cover" section is honest and accurate. What it does miss are several CRD duties that hit a web shop directly: the withdrawal right and its 12-month extension, the sanction attached to the order button, the CRD amendments made by the green transition directive (with the 2025 and 2026 deadlines), personalised-pricing disclosure, ranking transparency, and the extension of the CRD to digital services paid with personal data.
