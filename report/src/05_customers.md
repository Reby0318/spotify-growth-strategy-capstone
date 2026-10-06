# Customer and Market Analytics

Marketing begins with customers, not products (Iacobucci, 2021). This chapter asks how Spotify's users behave, how sensitive they are to price, and whether some of them would pay meaningfully more.

## Users and conversion

Spotify's monthly active users rose from 271 million in 2019 to 751 million in 2025, and Premium subscribers rose from 124 million to 290 million (Figure 5.1). But the share of users who pay fell from 46% to 39%. That decline is not a failure. It reflects deliberate expansion into markets such as India, Indonesia, Brazil, and Nigeria, where most new users start on the free tier. It does mean, however, that future revenue growth depends on two things: converting more free users and earning more from each paying one.

![Figure 5.1. Monthly active users and Premium subscribers, 2019–2025](../figures/fig03_users.png)

## Price history and price sensitivity

For twelve years, the US Premium price did not change. Then it rose three times in thirty months (Figure 5.2).

![Figure 5.2. Spotify US Premium Individual price history](../figures/fig09_price_history.png)

Spotify does not publish price elasticity, but its results allow a rough test. If demand were elastic, each US increase should have been followed by a visible drop in subscriber growth. Table 5.1 shows what happened.

*Table 5.1. Subscriber additions after US price increases*

| US price increase | Size | Global Premium net additions in the following quarter | Comparison |
|---|---|---|---|
| July 2023: $9.99 → $10.99 | +10.0% | +6M (Q3 2023) | In line with the prior quarters |
| July 2024: $10.99 → $11.99 | +9.1% | +6M (Q3 2024) | In line with the prior quarters |
| February 2026: $11.99 → $12.99 | +8.3% | +3M (Q1 2026) | Below +5M in Q1 2025, but in line with company guidance |

*Sources: Spotify quarterly shareholder releases; SoundGuys (2026).*

This is not a controlled experiment. Global net additions include dozens of markets where prices did not change, and Q1 is a seasonally weak quarter. Still, the evidence is consistent: subscriber growth stayed close to 10% a year while ARPU recovered from €4.21 in 2021 to €4.63 in 2025 (Figure 5.3). That points to a low short-run price elasticity, which I estimate at roughly −0.1 to −0.3 for the first increase in a market. In Marketing Management I argued that Spotify's demand is inelastic for three textbook reasons: switching costs are high, the price is a small share of a household budget, and the company offers cheaper plans (Student, Duo, Family, and the free tier) that keep price-sensitive users from leaving entirely (Iacobucci, 2021).

![Figure 5.3. Implied Premium ARPU and subscriber growth, 2019–2025](../figures/fig11_arpu_subs.png)

*Note on method: ARPU is calculated as Premium revenue divided by the average of opening and closing subscribers, divided by 12. For 2025, this produces €4.63, exactly the figure Spotify reports, which confirms that the method is reliable for earlier years.*

The more important question is whether elasticity stays low. Two pieces of evidence suggest it will not. First, Li et al. (2025) found that perceived fair pricing is among the strongest drivers of satisfaction, which in turn drives continued use. Each increase that customers see as unjustified uses up part of that goodwill. Second, Spotify's price premium over Apple and YouTube is now visible to anyone comparing services. In the model in Chapter 8, I therefore assume that a *second* extra increase meets "fairness fatigue," with elasticity doubling from −0.25 to −0.50, and I test values as high as −1.4.

## Segmentation: one price, very different listeners

Segmentation divides a market into groups whose needs differ enough to justify different offers (Iacobucci, 2021). In my Marketing coursework I segmented a local music school by the *benefit* families were seeking rather than by demographics, because two families with the same income can want very different things. The same logic applies to Spotify. Table 5.2 groups listeners by what they want from music.

*Table 5.2. Needs-based segmentation of Spotify's audience (estimates for end of 2025)*

| Segment | Est. size | What they want | Willingness to pay | How Spotify serves them today |
|---|---|---|---|---|
| Casual free listeners | 476M ad-supported users | Background music, discovery, no cost | Zero; tolerate ads | Free tier with ads |
| Price-sensitive payers | Part of 290M subs | Ad-free listening at the lowest price | Low to moderate | Student, Duo, Family plans; lower prices in emerging markets |
| Core Premium listeners | ~232M | Convenience, personalization, podcasts and audiobooks | Moderate (accepts $12.99) | Premium Individual |
| **Superfans** | **~58M (est. 20% of subs)** | **Closeness to specific artists: tickets, early releases, exclusive content, merchandise, creative participation** | **High, and largely spent outside Spotify** | **Same plan and price as everyone else** |
| Creators and audiophiles | Small | High-fidelity audio, tools to remix or learn | High for specific features | Lossless (included since 2025) |

*Sources: Spotify Technology S.A. (2026a); superfan share from Luminate (2026). The 20% superfan share is applied to subscribers as an assumption; it is likely conservative because superfans are more likely than average to pay.*

![Figure 5.4. Estimated size of the three main audience groups](../figures/fig14_segments.png)

## Who are superfans, and what do they spend?

Luminate (2026) defines superfans as listeners who engage with artists in multiple ways, through streaming, buying physical music and merchandise, attending concerts, and following artists on social media. In its 2025 year-end report:

- **20% of US music listeners** are superfans, and the share rises above one in three among K-pop listeners.
- US superfans spend **$113 a month on live music**, 66% more than the average listener, and **$39 a month on physical music**, 105% more than average.
- **Seven in ten** superfans buy artist merchandise, compared with 26% of general listeners.

Goldman Sachs estimates that if 20% of paid subscribers are superfans and they spend twice as much as average subscribers, the industry could earn about US$4.3 billion a year in additional revenue (Music Business Worldwide, 2025). Tencent Music provides proof that some superfans will pay: its SVIP tier passed 20 million subscribers in about three years at roughly five times the standard price (Music Business Worldwide, 2026).

The key insight is that superfans already spend heavily on music, but almost none of that spending passes through Spotify. Spotify knows who they are, because it sees every stream, save, and share. That is exactly the knowledge Reserved uses to choose which fans receive ticket offers (Spotify, 2026b).

## Targeting and positioning

Iacobucci (2021) recommends judging a segment from two directions: bottom-up (is it large and profitable?) and top-down (does it fit the company's strengths?). Superfans pass both tests. They are large (tens of millions of people), high in willingness to pay, poorly served by a single price, and identifiable *only* with the kind of data Spotify holds. That makes them the most attractive target segment for a new offer.

A positioning statement for the recommended product would read:

> *For music fans who want to be closer to the artists they love, Spotify Encore is the Premium add-on that turns listening into access: priority tickets, exclusive artist content, and licensed creative tools. Unlike other streaming services, only Spotify can recognize an artist's real fans from how they actually listen.*

## Customer lifetime value

Customer lifetime value (CLV) measures what a customer is worth over their whole relationship with a firm, after accounting for the chance that they leave and for the time value of money. I used the same formula as in my Marketing coursework (Iacobucci, 2021; Gupta et al., 2004):

::: {.formula}
CLV = *m* × *r* ÷ (1 + *d* − *r*)
:::

where *m* is annual gross profit per customer, *r* is the annual retention rate, and *d* is the discount rate.

*Table 5.3. CLV of a standard subscriber and a superfan add-on subscriber*

| Input | Standard Premium | Premium + superfan add-on | Basis |
|---|---|---|---|
| Monthly revenue | €4.63 | €9.62 (€4.63 + €4.99) | Spotify 2025 ARPU; add-on price assumption |
| Gross margin | 34.9% | 34.9% on base; 40% on add-on | Q2 2026 Premium margin; add-on after 60% rights and delivery cost |
| Annual gross profit (*m*) | €19.39 | €43.34 | Calculated |
| Monthly churn | 2.0% | 1.0% | Antenna benchmark; engaged users churn less |
| Annual retention (*r*) | 78.5% | 88.6% | (1 − monthly churn)^12 |
| Discount rate (*d*) | 9.5% | 9.5% | Cost of capital (Chapter 8) |
| Lifetime multiplier | 2.53 | 4.25 | *r* / (1 + *d* − *r*) |
| **Customer lifetime value** | **€49** | **€184** | |

*Sources: Spotify Technology S.A. (2026a, 2026b); churn benchmark from Antenna as reported by Mezha (2024); author's calculations.*

![Figure 5.5. Lifetime value of a standard subscriber versus a superfan add-on subscriber](../figures/fig15_clv.png)

A superfan on the add-on is worth about 3.8 times a standard subscriber. A little more than half of that difference comes from the higher price; the rest comes from better retention. As in my earlier CLV analysis of an online retailer, the result is most sensitive to the retention rate: raising retention from 78.5% to 88.6% increases the lifetime multiplier by about two-thirds. Keeping engaged customers is worth more than finding new ones, and a product that deepens their engagement pays twice.

The CLV analysis does not prove that superfans will buy the add-on. It shows that *if* even a modest share of them do, each one is worth far more than a new standard subscriber, and that a strategy built around them should be judged on retention as well as revenue.

\newpage
