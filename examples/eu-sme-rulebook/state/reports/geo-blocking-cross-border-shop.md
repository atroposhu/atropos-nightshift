# Geo-blocking, Services Directive and cross-border access for the web shop

> Scope note: this report covers only what the Geo-blocking Regulation, the Services Directive and the closely related web-shop information rules say about selling to consumers in the other eight Member States. It does not cover consumer withdrawal rights, VAT mechanics, product safety or AI rules, which are dealt with elsewhere.

## 1. When the rules bite

The Geo-blocking Regulation applies from 3 December 2018 (`geo-blocking.txt:215`). It does not apply to purely internal situations where all the elements of the transaction are confined to a single Member State (`geo-blocking.txt:108`) - so sales shipped to Hungarian addresses are outside it, sales into the other eight countries are inside it.

Its protected "customer" is a consumer resident in a Member State, or an undertaking established in a Member State, buying for end use only (`geo-blocking.txt:142`). Resale buyers are outside that protection.

## 2. Access to the online interface

You may not, through technological measures or otherwise, block or limit a customer's access to your web shop for reasons related to nationality, place of residence or place of establishment (`geo-blocking.txt:155`).

You may not redirect a customer to a different country version (by layout, language or other characteristics) unless the customer has explicitly consented (`geo-blocking.txt:156`). If there is a consent-based redirect, the version originally sought must remain easily accessible (`geo-blocking.txt:157`).

You also should not design the interface in a way that in practice does not let customers from other Member States easily complete their orders (`geo-blocking.txt:55`).

Access non-discrimination does not mean you must enter into a transaction with anyone (`geo-blocking.txt:53`).

## 3. Prices and other general conditions of access

"General conditions of access" means all terms, conditions and other information, including net sale prices, made available to the public at large, applying absent an individually negotiated agreement (`geo-blocking.txt:144`).

Where a customer seeks to buy goods and those goods are delivered to a Member State to which you offer delivery (or are collected at an agreed location in such a Member State), you may not apply different general conditions of access for reasons of nationality, residence or establishment (`geo-blocking.txt:162`, `geo-blocking.txt:164`).

This does not prevent you from offering different general conditions of access, including net sale prices, between Member States or within a Member State, provided they are offered to customers on a specific territory or to specific groups on a non-discriminatory basis (`geo-blocking.txt:169`). Targeted offers and country-specific interfaces remain possible, but customers must be treated non-discriminatorily when they wish to benefit from them (`geo-blocking.txt:71`).

There is no obligation to deliver cross-border where you would not otherwise offer such delivery (`geo-blocking.txt:73`).

## 4. Payment methods

Within the range of means of payment you accept, you may not apply different conditions for a payment transaction for reasons related to nationality, residence, establishment, the location of the payment account, the place of establishment of the payment service provider or the place of issue of the payment instrument (`geo-blocking.txt:176`), where the payment is by credit transfer, direct debit or a card-based instrument within the same payment brand and category (`geo-blocking.txt:178`), authentication requirements are fulfilled (`geo-blocking.txt:180`), and the currency is one you accept (`geo-blocking.txt:182`).

You may withhold delivery until you have confirmation that the payment has been properly initiated, where justified by objective reasons (`geo-blocking.txt:183`). You may also request charges for card-based instruments whose interchange fees are not regulated, subject to conditions (`geo-blocking.txt:184`).

You remain free to choose which means of payment to accept, but once that choice is made you should not discriminate by refusing transactions or applying different payment conditions for location-related reasons (`geo-blocking.txt:81`).

## 5. Exceptions and objective justifications

- **Legal requirement:** blocking, limiting or redirecting is allowed where necessary to comply with a legal requirement of Union law or national law in accordance with it; you must then give a clear and specific explanation in the language of the interface originally sought (`geo-blocking.txt:158`, `geo-blocking.txt:159`).
- **VAT special scheme:** the prohibition on different conditions for electronically supplied services does not apply to traders exempted from VAT under Chapter 1 of Title XII of Directive 2006/112/EC (`geo-blocking.txt:171`).
- **Specific legal provisions:** the prohibition does not apply where a specific rule of Union or national law prevents selling the goods or services to certain customers or territories; for books, Member States' price laws may be applied (`geo-blocking.txt:172`, `geo-blocking.txt:173`).
- **Non-discriminatory differentiation:** differing conditions offered to a specific territory or group on a non-discriminatory basis are permitted (`geo-blocking.txt:169`).

## 6. Services Directive Article 20

Recipients must not be made subject to discriminatory requirements based on nationality or place of residence (`services-directive.txt:615`).

General conditions of access made available to the public must not contain discriminatory provisions relating to the nationality or place of residence of the recipient, but this does not preclude differences directly justified by objective criteria (`services-directive.txt:616`).

Examples of what can objectively justify different tariffs and conditions include additional costs due to distance or technical characteristics, different market conditions (seasonality, vacation periods, competitor pricing) and extra risks linked to differing national rules (`services-directive.txt:206`). Conversely, access may not be denied or restricted by a nationality or residence criterion in public general conditions (`services-directive.txt:206`).

The Geo-blocking Regulation prevails where it lays down more specific provisions, and Article 20(2) of the Services Directive applies residually (`geo-blocking.txt:113`, `geo-blocking.txt:25`).

## 7. Information you must put on the web shop

- Indicate clearly and legibly, at the latest at the beginning of the ordering process, whether delivery restrictions apply and which means of payment are accepted (`consumer-rights.txt:335`).
- Where prices are referred to, indicate them clearly and unambiguously, including whether they are inclusive of tax and delivery costs (`ecommerce.txt:159`).
- Give the pre-order information required by the e-commerce rules (technical steps, filing of the contract, correction of input errors, languages offered) clearly and comprehensibly before the order is placed (`ecommerce.txt:190`), and acknowledge receipt of the order without undue delay by electronic means (`ecommerce.txt:201`).
- Under the Services Directive, make available the provider's name, legal form, address and contact details, register details, VAT number, applicable general conditions and contractual clauses, price where pre-determined, main features of the service and insurance details (`services-directive.txt:635`).
- Give contact details (postal address, fax or e-mail, telephone) to which any recipient, including those resident in another Member State, can send a complaint or information request (`services-directive.txt:730`).

## 8. What this does not cover

The Services Directive excludes, among others, financial services, transport, healthcare, audiovisual services and gambling (`services-directive.txt:269` to `services-directive.txt:293`), so the residual Article 20 rule does not reach those activities. The Geo-blocking Regulation itself does not affect taxation rules (`geo-blocking.txt:110`) or copyright rules (`geo-blocking.txt:111`), and compliance with it does not mean you are "directing activities" to a consumer's Member State for jurisdiction purposes (`geo-blocking.txt:112`). Neither instrument obliges you to sell or deliver where you do not already offer to (`geo-blocking.txt:53`, `geo-blocking.txt:73`).

```json
{"findings": [
{"id": "F1", "claim": "You may not block or limit a customer's access to your web shop for reasons of nationality, place of residence or place of establishment.", "severity": "high", "evidence": [{"location": "geo-blocking.txt:155", "quote": "A trader shall not, through the use of technological measures or otherwise, block or limit a customer's access to the trader's online interface for reasons related to the customer's nationality, place of residence or place of establishment."}]},
{"id": "F2", "claim": "You may not redirect customers to a different country version without their explicit consent, and the original version must remain easily accessible.", "severity": "high", "evidence": [{"location": "geo-blocking.txt:156", "quote": "unless the customer has explicitly consented to such redirection"}, {"location": "geo-blocking.txt:157", "quote": "In the event of redirection with the customer's explicit consent, the version of the trader's online interface to which the customer initially sought access shall remain easily accessible to that customer."}]},
{"id": "F3", "claim": "Where you deliver to a Member State, you may not apply different general conditions of access for reasons of nationality, residence or establishment.", "severity": "high", "evidence": [{"location": "geo-blocking.txt:162", "quote": "A trader shall not apply different general conditions of access to goods or services, for reasons related to a customer's nationality, place of residence or place of establishment, where the customer seeks to:"}, {"location": "geo-blocking.txt:164", "quote": "those goods are delivered to a location in a Member State to which the trader offers delivery in the general conditions of access"}]},
{"id": "F4", "claim": "Different prices per Member State are allowed if offered to a specific territory or group on a non-discriminatory basis.", "severity": "medium", "evidence": [{"location": "geo-blocking.txt:169", "quote": "The prohibition set out in paragraph 1 shall not prevent traders from offering general conditions of access, including net sale prices, which differ between Member States or within a Member State and which are offered to customers on a specific territory or to specific groups of customers on a non-discriminatory basis."}]},
{"id": "F5", "claim": "Within the payment methods you accept, you may not apply different payment conditions based on nationality, residence, establishment or the location of the payment account or issuer.", "severity": "high", "evidence": [{"location": "geo-blocking.txt:176", "quote": "A trader shall not, within the range of means of payment accepted by the trader, apply, for reasons related to a customer's nationality, place of residence or place of establishment, the location of the payment account, the place of establishment of the payment service provider or the place of issue of the payment instrument within the Union, different conditions for a payment transaction, where:"}]},
{"id": "F6", "claim": "You may withhold delivery until payment is confirmed as properly initiated, if objectively justified.", "severity": "medium", "evidence": [{"location": "geo-blocking.txt:183", "quote": "Where justified by objective reasons, the prohibition set out in paragraph 1 shall not prevent the trader from withholding the delivery of the goods or the provision of the service, until the trader has received confirmation that the payment transaction has been properly initiated."}]},
{"id": "F7", "claim": "Blocking or redirecting is permitted where necessary to comply with a legal requirement, but you must explain it in the language of the original interface.", "severity": "medium", "evidence": [{"location": "geo-blocking.txt:158", "quote": "The prohibitions set out in paragraphs 1 and 2 shall not apply where the blocking or limitation of access, or the redirection is necessary in order to ensure compliance with a legal requirement laid down in Union law, or in the laws of a Member State in accordance with Union law, to which the trader's activities are subject."}, {"location": "geo-blocking.txt:159", "quote": "That explanation shall be given in the language of the online interface that the customer initially sought to access."}]},
{"id": "F8", "claim": "The Regulation does not oblige you to sell to or deliver to customers you would not otherwise serve.", "severity": "medium", "evidence": [{"location": "geo-blocking.txt:53", "quote": "the prohibition of discrimination with respect to access to online interfaces should not be understood as creating an obligation for the trader to engage in transactions with customers"}, {"location": "geo-blocking.txt:73", "quote": "This Regulation should, therefore, not be understood as imposing an obligation to deliver goods cross-border to another Member State where the trader would not otherwise offer the possibility of such delivery to its customers."}]},
{"id": "F9", "claim": "Under the Services Directive, public general conditions of access must not discriminate by nationality or residence, though differences directly justified by objective criteria are allowed.", "severity": "high", "evidence": [{"location": "services-directive.txt:616", "quote": "Member States shall ensure that the general conditions of access to a service, which are made available to the public at large by the provider, do not contain discriminatory provisions relating to the nationality or place of residence of the recipient, but without precluding the possibility of providing for differences in the conditions of access where those differences are directly justified by objective criteria."}]},
{"id": "F10", "claim": "Objective justifications recognised for different tariffs include distance-related costs, technical characteristics, market conditions and extra risks from differing national rules.", "severity": "medium", "evidence": [{"location": "services-directive.txt:206", "quote": "such as additional costs incurred because of the distance involved or the technical characteristics of the provision of the service, or different market conditions, such as higher or lower demand influenced by seasonality, different vacation periods in the Member States and pricing by different competitors, or extra risks linked to rules differing from the Member State of establishment"}]},
{"id": "F11", "claim": "Your web shop must state at the start of the ordering process whether delivery restrictions apply and which payment methods are accepted.", "severity": "high", "evidence": [{"location": "consumer-rights.txt:335", "quote": "Trading websites shall indicate clearly and legibly at the latest at the beginning of the ordering process whether any delivery restrictions apply and which means of payment are accepted."}]},
{"id": "F12", "claim": "Prices shown must be clear and indicate whether they include tax and delivery costs.", "severity": "medium", "evidence": [{"location": "ecommerce.txt:159", "quote": "where information society services refer to prices, these are to be indicated clearly and unambiguously and, in particular, must indicate whether they are inclusive of tax and delivery costs"}]},
{"id": "F13", "claim": "You must provide complaint contact details usable by recipients resident in other Member States.", "severity": "low", "evidence": [{"location": "services-directive.txt:730", "quote": "providers supply contact details, in particular a postal address, fax number or e-mail addressand telephone number to which all recipients, including those resident in another Member State, can send a complaint or a request for information about the service provided"}]}
]}
```
