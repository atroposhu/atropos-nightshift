---
type: research
origin: planner round 3
model: subq-savant-1.4
sources:
  - consumer-rights.txt
  - ecommerce.txt
  - geo-blocking.txt
  - instant-payments.txt
  - payment-services.txt
---

# Which payment methods must our web shop accept and how and who bears the loss if a...

> [!NOTE]
> **Machine-written.**
> Written by SubQ Savant inside an Atropos Nightshift run. Every quote below was checked by a machine against the sources; the reading of the law was not. Not legal advice: a research aid built from the official texts, which alone are authentic.

**Question.** Which payment methods must our web shop accept and how - strong customer authentication, limits on surcharges, verification of the payee and the duties that come with instant credit transfers - and who bears the loss if a payment is fraudulent or sent to the wrong account?

**Why the planner asked.** No report covers payment law, even though the shop takes payments and the corpus contains both PSD2 and the Instant Payments Regulation; the duties include security, fee limits and liability for a misdirected transfer.

Queued by [planner round 3](../planner/round-3.md).

## Report

### Payments in the web shop

#### Bottom line

- Nothing in these texts obliges your shop to accept any particular payment method: "traders are, in principle, free to decide which means of payment they wish to accept" (`geo-blocking.txt:81`).
- Once you accept a means of payment, you must not treat customers differently because of nationality, residence or establishment, or because of where their payment account, payment service provider or payment instrument is located (`geo-blocking.txt:176`).
- Surcharges are capped at your actual cost, and are banned outright for some instruments (`consumer-rights.txt:463`; `payment-services.txt:1142-1143`).
- Your checkout must be able to run strong customer authentication (SCA); if the payee side fails to accept it, the payer's bank can recover the damage from you or your bank (`payment-services.txt:1465-1472`, `payment-services.txt:1297`).
- Most of the new duties on instant transfers and verification of the payee fall on payment service providers (PSPs), i.e. your bank or acquirer, not directly on your shop (`instant-payments.txt:123`, `instant-payments.txt:164`).

#### Which payment methods you must accept

- There is no EU-law list of mandatory payment methods in the corpus. The starting point is freedom to choose which means of payment to accept (`geo-blocking.txt:81`).
- Within the means of payment you accept, you must not apply different conditions for reasons related to the customer's nationality, place of residence or establishment, location of the payment account, place of establishment of the PSP or place of issue of the payment instrument within the Union (`geo-blocking.txt:176`).
- You must tell customers, at the latest at the start of the ordering process, which means of payment you accept, and whether any delivery restrictions apply (`consumer-rights.txt:335`).
- Where your website shows prices, they must be clear and unambiguous and must indicate whether they include tax and delivery costs (`ecommerce.txt:159`); for distance contracts you must also give the total price inclusive of taxes and any additional freight, delivery or postal charges before the consumer is bound (`consumer-rights.txt:278`).
- If you offer "pay by bank" through a payment initiation service provider (PISP), the customer's bank must treat the order without discrimination compared with orders sent directly by the payer, in particular as to timing, priority or charges (`payment-services.txt:1216`). A bank may deny such access for objectively justified and evidenced fraud reasons (`payment-services.txt:1246`).
- If you ever hold customer funds or route payments between third parties, note that non-PSPs are prohibited from providing payment services (`payment-services.txt:868`), and the "commercial agent" exclusion only applies where the agent acts on behalf of only the payer or only the payee (`payment-services.txt:282`).

#### Surcharges and fees you may charge

- For consumers, Member States must prohibit charging fees for a means of payment that exceed the cost you bear for using that means (`consumer-rights.txt:463`).
- You may steer customers towards a payment instrument or offer a discount, but any charge must not exceed your direct costs for that instrument (`payment-services.txt:1142`).
- You may not charge for card-based instruments with regulated interchange fees, nor for payment services covered by Regulation (EU) No 260/2012 (SEPA transfers and direct debits) (`payment-services.txt:1143`).
- Member States may also prohibit or limit the right to charge (Hungary may have done so; check national law) (`payment-services.txt:1144`).
- For card-based instruments not covered by those rules, you may charge only if the Member State has not limited it, and the charge cannot exceed your direct costs (`geo-blocking.txt:184`).
- If you did not inform the consumer about additional charges or other costs, the consumer does not have to bear them (`consumer-rights.txt:313`).
- You must obtain the consumer's express consent to any extra payment; if you infer consent from a default option the consumer has to reject, the consumer can claim it back (`consumer-rights.txt:472-473`).

#### Checkout formalities

- Contracts may be concluded electronically (`ecommerce.txt:181`).
- Before the order is placed, you must give the information in `ecommerce.txt:190-196`, including the technical steps to conclude the contract, whether it will be filed and accessible, the means to correct input errors, and the languages offered (`ecommerce.txt:190-194`).
- You must acknowledge receipt of the order without undue delay by electronic means (`ecommerce.txt:201`) and provide appropriate, effective and accessible technical means to identify and correct input errors before placing the order (`ecommerce.txt:203`).
- Where placing the order entails an obligation to pay, the button must be labelled "order with obligation to pay" or an equally unambiguous formulation; if not, the consumer is not bound by the contract or order (`consumer-rights.txt:334`).

#### Strong customer authentication

- PSPs must apply SCA when the payer accesses its account online, initiates an electronic payment transaction, or carries out an action through a remote channel implying a risk of fraud (`payment-services.txt:1465-1471`).
- For remote electronic payments, SCA must include elements that dynamically link the transaction to a specific amount and a specific payee (`payment-services.txt:1472`). In practice your checkout must work with your PSP's SCA (for example 3-D Secure style flows) and must not strip out the amount or payee link.
- If the PSP does not require SCA, the payer bears no financial loss unless it acted fraudulently; if the payee or the payee's PSP fails to accept SCA, it must refund the damage caused to the payer's PSP (`payment-services.txt:1297`).
- The detailed exemptions from SCA are left to regulatory technical standards, which are to be based on the risk level, the amount and recurrence of the transaction, and the payment channel (`payment-services.txt:1498-1504`). Those standards are only referred to, not reproduced, in the corpus.
- Consent to a payment can be given via the payee or a PISP, and can be withdrawn before irrevocability (`payment-services.txt:1164-1167`); once the order is received by the payer's PSP it generally cannot be revoked (`payment-services.txt:1344-1348`).

#### Instant credit transfers and verification of payee

- Banks that offer ordinary euro credit transfers must also offer sending and receiving instant credit transfers, and accounts reachable for credit transfers must be reachable 24/7 for instant transfers (`instant-payments.txt:123-124`).
- The payee's PSP must make the funds available within 10 seconds and confirm completion; if no confirmation arrives, the payer's PSP must immediately restore the payer's account (`instant-payments.txt:142`, `instant-payments.txt:147`).
- Charges for instant transfers must not be higher than for corresponding ordinary credit transfers (`instant-payments.txt:158`), and the verification-of-payee service must be free of charge to users (`instant-payments.txt:159`).
- Before a credit transfer is authorised, the payer's PSP must offer a service matching the payee's IBAN with the name given, and, where they only "almost match", show the name registered to the IBAN (`instant-payments.txt:166`).
- Where the payer's PSP fails to perform that service and the failure leads to a defective payment, the payer's PSP must refund the amount transferred without delay and restore the account (`instant-payments.txt:181`). Where the payee's PSP or the PISP caused the failure, it must compensate the payer's PSP (`instant-payments.txt:182`), and further loss can be claimed under the contract with the PSP (`instant-payments.txt:183`).
- A PSP that has fulfilled these requirements is not liable for execution to an unintended payee based on an incorrect unique identifier (`instant-payments.txt:180`).
- PSPs must, instead of screening every transaction, verify at least daily whether their users are subject to targeted financial restrictive measures (`instant-payments.txt:188-190`). Breach exposes PSPs to fines of at least 10% of turnover (legal persons) or EUR 5 000 000 (natural persons) (`instant-payments.txt:199-201`).

#### Who bears the loss

- **Unauthorised payment (e.g. stolen card data used):** the payer's PSP must refund immediately and no later than the end of the next business day, unless it suspects fraud on reasonable grounds (`payment-services.txt:1283`).
- **The payer's own share:** the payer can be made to bear up to EUR 50 for a lost, stolen or misappropriated instrument (`payment-services.txt:1289`); all losses if it acted fraudulently or with intent or gross negligence (`payment-services.txt:1295`); no financial loss at all if SCA was not required, unless it acted fraudulently (`payment-services.txt:1297`).
- **Burden of proof:** it is for the PSP to prove the transaction was authenticated, recorded and not affected by a technical breakdown; using an instrument is not by itself proof of authorisation or gross negligence (`payment-services.txt:1278-1280`).
- **Time limit:** the user must notify without undue delay and no later than 13 months after the debit date (`payment-services.txt:1273`).
- **Wrong account / wrong IBAN:** if the order is executed according to the unique identifier, it is deemed correctly executed for the payee specified (`payment-services.txt:1394`); if the payer gave the wrong identifier, the PSP is not liable for non-execution or defective execution (`payment-services.txt:1395`), but it must make reasonable efforts to recover the funds, with the payee's PSP cooperating (`payment-services.txt:1396`).
- **Non-execution, defective or late execution:** liability rules are in `payment-services.txt:1402-1414`; between PSPs, the one at fault compensates the other under the recourse rule (`payment-services.txt:1426`).
- **Tricked into paying a fraudster (authorised push-payment fraud):** the corpus contains no general statutory refund right for payments the payer authorised. The mechanisms it provides are the payee-verification warning (`instant-payments.txt:166`) and the refund where the payer's PSP failed to provide that service (`instant-payments.txt:181`); otherwise further loss depends on the contract with the PSP (`instant-payments.txt:183`). Card-scheme chargebacks are not covered by these texts.

#### Dates

- Consumer Rights Directive: applies to contracts concluded after 13 June 2014 (`consumer-rights.txt:505`).
- PSD2: applied from 13 January 2018 (`payment-services.txt:1663`); SCA and open-banking security measures applied 18 months after the RTS entered into force (`payment-services.txt:1666`).
- Geo-blocking Regulation: applies from 3 December 2018 (`geo-blocking.txt:215`).
- Instant Payments Regulation: in force 20 days after publication (`instant-payments.txt:358`). For PSPs in the euro area, receiving instant transfers by 9 January 2025 and sending by 9 October 2025 (`instant-payments.txt:151`); verification of payee by 9 October 2025 (`instant-payments.txt:184`); payment institutions and e-money institutions in the euro area by 9 April 2027 (`instant-payments.txt:154`). For PSPs in Member States whose currency is not the euro: receiving by 9 January 2027 and sending by 9 July 2027 (`instant-payments.txt:152`), verification of payee by 9 July 2027 (`instant-payments.txt:185`), with a derogation until 9 June 2028 for accounts in the national currency (`instant-payments.txt:153`). Penalty rules were due by 9 April 2025 (`instant-payments.txt:196`) and the Commission's review report by 9 October 2028 (`instant-payments.txt:211`).
- PSD3 and the Payment Services Regulation are still proposals in this corpus (`instant-payments.html` is not available; see the reference at `instant-payments.txt:52`), so no future PSD3 dates can be stated from these texts.

#### Business customers versus consumers

- The Consumer Rights Directive applies only to `consumer` contracts, i.e. natural persons acting outside their trade or profession (`consumer-rights.txt:162`); your Austrian and German retailers on 30-day invoices are not consumers.
- Under PSD2, where the payment service user is not a consumer, the parties may agree to disapply several consumer protections, including the EUR 50 liability rule, refund rules and liability for defective execution (`payment-services.txt:1134`); Member States may opt to treat microenterprises as consumers (`payment-services.txt:1136`).
- The Geo-blocking Regulation, however, protects both consumers and undertakings acting as customers for end use (`geo-blocking.txt:142`), so the payment non-discrimination rule also covers your business customers (`geo-blocking.txt:176`).

#### What these texts do not cover

- They do not fix card-scheme chargeback rules, acquiring contracts or the allocation of fraud losses between merchant and acquirer; no such document is in the corpus.
- They do not reproduce the EBA Regulatory Technical Standards on SCA, only require them (`payment-services.txt:1478-1504`).
- They do not cover VAT or invoicing: the payments rules are expressly without prejudice to the VAT treatment of payment services (`payment-services.txt:1225`).
- They do not give Hungarian implementing rules, the text of Regulation (EU) 2015/751 on interchange fees, or PSD3/PSR as adopted law; these are only referred to (`payment-services.txt:1143`, `instant-payments.txt:52`).
- They do not answer whether your shop itself needs a payment licence; that depends on whether you provide any service listed in Annex I (`payment-services.txt:1721-1751`) and on the exclusions (`payment-services.txt:278-337`).

## Findings and machine checks

| # | Finding | Evidence | Quote check | Review |
| :- | :- | :- | :- | :- |
| F1 | No EU rule in the corpus requires the web shop to accept any particular payment method; traders are free to choose which means of payment to accept. | [`geo-blocking.txt:81`](../../corpus/geo-blocking.txt#L81) | verified | holds |
| F2 | Within the accepted means of payment, the shop may not discriminate by nationality, residence, establishment, location of the payment account, location of the PSP or place of issue of the payment instrument. | [`geo-blocking.txt:176`](../../corpus/geo-blocking.txt#L176) | quote not found within 3 lines of the location | holds |
| F3 | Surcharges for a means of payment are capped at the trader's actual cost, and are prohibited for card-based instruments with regulated interchange fees and for SEPA transfers and direct debits. | [`consumer-rights.txt:463`](../../corpus/consumer-rights.txt#L463)<br>[`payment-services.txt:1143`](../../corpus/payment-services.txt#L1143)<br>[`payment-services.txt:1142`](../../corpus/payment-services.txt#L1142) | verified | holds |
| F4 | The checkout must support strong customer authentication, including dynamic linking to the amount and payee; if the payee side fails to accept SCA, it can be made to refund the damage caused to the payer's PSP. | [`payment-services.txt:1465`](../../corpus/payment-services.txt#L1465)<br>[`payment-services.txt:1472`](../../corpus/payment-services.txt#L1472)<br>[`payment-services.txt:1297`](../../corpus/payment-services.txt#L1297) | verified | holds |
| F5 | For unauthorised payments the payer's PSP must refund by the end of the next business day, while the payer bears at most EUR 50 (lost/stolen instrument), all losses in case of fraud or gross negligence, and none where SCA was not required unless fraud. | [`payment-services.txt:1283`](../../corpus/payment-services.txt#L1283)<br>[`payment-services.txt:1289`](../../corpus/payment-services.txt#L1289)<br>[`payment-services.txt:1295`](../../corpus/payment-services.txt#L1295) | verified | holds |
| F6 | If a payment is sent to the wrong account because the payer gave a wrong IBAN, the PSP is not liable, but it must try to recover the funds and the payee's PSP must cooperate. | [`payment-services.txt:1395`](../../corpus/payment-services.txt#L1395)<br>[`payment-services.txt:1396`](../../corpus/payment-services.txt#L1396) | verified | holds |
| F7 | Payee verification must be offered free of charge, and if the payer's PSP fails to provide it and the payment goes wrong, the PSP must refund the amount transferred and restore the account. | [`instant-payments.txt:159`](../../corpus/instant-payments.txt#L159)<br>[`instant-payments.txt:181`](../../corpus/instant-payments.txt#L181)<br>[`instant-payments.txt:166`](../../corpus/instant-payments.txt#L166) | verified | holds |
| F8 | Verification of payee had to be in place for euro-area PSPs by 9 October 2025, and for PSPs in Member States whose currency is not the euro by 9 July 2027, so the applicable date depends on where the shop's PSP is located. | [`instant-payments.txt:184`](../../corpus/instant-payments.txt#L184)<br>[`instant-payments.txt:185`](../../corpus/instant-payments.txt#L185) | verified | holds |
| F9 | Instant credit transfers must be offered by PSPs that offer ordinary credit transfers, credited within 10 seconds, and charged no more than ordinary transfers; if the 10-second confirmation fails, the payer's account must be restored. | [`instant-payments.txt:123`](../../corpus/instant-payments.txt#L123)<br>[`instant-payments.txt:142`](../../corpus/instant-payments.txt#L142)<br>[`instant-payments.txt:158`](../../corpus/instant-payments.txt#L158) | verified | holds |
| F10 | The checkout must label the order button 'order with obligation to pay' and state at the start of the ordering process which means of payment are accepted; otherwise the consumer is not bound. | [`consumer-rights.txt:334`](../../corpus/consumer-rights.txt#L334)<br>[`consumer-rights.txt:335`](../../corpus/consumer-rights.txt#L335) | verified | holds |
| F11 | Online contracts require pre-order information, an electronic acknowledgement of the order and a way to correct input errors before ordering. | [`ecommerce.txt:190`](../../corpus/ecommerce.txt#L190)<br>[`ecommerce.txt:201`](../../corpus/ecommerce.txt#L201)<br>[`ecommerce.txt:203`](../../corpus/ecommerce.txt#L203) | quote not found within 3 lines of the location | holds |
| F12 | Additional payment options pre-selected by default are not valid consent, and the consumer can reclaim the amount. | [`consumer-rights.txt:473`](../../corpus/consumer-rights.txt#L473) | verified | holds |
| F13 | On withdrawal from a distance contract, refunds must be made through the same means of payment as the consumer used, unless the consumer expressly agrees otherwise and incurs no fees. | [`consumer-rights.txt:389`](../../corpus/consumer-rights.txt#L389) | verified | holds |
| F14 | For business customers such as the Austrian and German retailers, the parties may contract out of several PSD2 consumer protections, including the EUR 50 liability cap, refund rights and liability for defective execution. | [`payment-services.txt:1134`](../../corpus/payment-services.txt#L1134) | verified | holds |
| F15 | Payment users have a strict notification window: they must act without undue delay and at the latest 13 months after the debit date to obtain correction of an unauthorised or wrongly executed payment. | [`payment-services.txt:1273`](../../corpus/payment-services.txt#L1273) | verified | holds |

Quotes verified: 28 of 30.

### Flagged

- F2: the quote could not be verified, treat this finding as unconfirmed
- F11: the quote could not be verified, treat this finding as unconfirmed

Citations in the text: 80 of 80 point to an existing document and line.

## Sceptical review

A second, independent Savant call re-read the cited sources.

Most findings are supported by the cited text. None is contradicted outright. Three are stated more broadly than the sources: **F2** omits the three conditions in Article 5(1) of the Geo-blocking Regulation; **F4** describes a practical checkout requirement although the Directive imposes SCA duties on PSPs, with payee-side consequences; **F10**’s “consumer is not bound” consequence is tied to the order-button labelling, not to the means-of-payment notice. The main missed payment-related points are online-interface access, withholding delivery pending payment initiation, the 14-day withdrawal right, refund rights for payee-initiated payments/direct debits, the exceptions to the EUR 50 liability cap, the instant-transfer limit, and fund-blocking rules.
