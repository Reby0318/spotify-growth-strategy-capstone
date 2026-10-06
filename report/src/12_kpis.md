# KPIs, Measurement, and Experiment Design

In my Business Intelligence coursework I argued that a forecast only has value if it changes an action. The same is true of a KPI: a number that no one acts on is just an expensive report. This chapter defines a small set of KPIs, each with a formula, a baseline, a target, and an owner, and designs the experiment that will test the most important assumption before launch.

## KPI framework

The KPIs are organized in three layers: a few *company outcomes* that the board watches, *add-on drivers* that the Encore team manages weekly, and *guardrails* that must not get worse. Guardrails matter because a team measured only on adoption could push adoption at the expense of trust.

*Table 12.1. KPI dashboard definition*

| Layer | KPI | Formula | Baseline (2025) | 2029 target | Source and cadence | Owner |
|---|---|---|---|---|---|---|
| Outcome | Premium subscribers | Paying accounts at period end | 290M | ≥375M | Billing system, monthly | Co-CEO (Business) |
| Outcome | Blended Premium ARPU | (Premium + add-on revenue) ÷ average subs ÷ 12 | €4.63 | ≥€5.70 | Finance, monthly | Finance |
| Outcome | Gross margin | Gross profit ÷ revenue | 32.0% | ≥34.9% | Finance, quarterly | Finance |
| Outcome | Operating margin | Operating income ÷ revenue | 12.8% | ≥18.5% | Finance, quarterly | Finance |
| Outcome | Free cash flow margin | (Operating cash flow − capex) ÷ revenue | 16.7% | ≥20% | Finance, quarterly | Finance |
| Driver | Add-on attach rate | Add-on subs ÷ eligible Premium subs | — | ≥11% of eligible (≈8% of all subs) | Billing, weekly | GM, Encore |
| Driver | Add-on monthly churn | Add-on cancellations ÷ opening add-on subs | — | ≤1.0% | Billing, weekly | GM, Encore |
| Driver | Perk redemption rate | Add-on members redeeming ≥1 perk in 90 days ÷ add-on members | — | ≥60% | Product analytics, weekly | Product |
| Driver | Add-on contribution margin | (Add-on revenue − rights share − delivery) ÷ add-on revenue | — | ≥40% | Finance, monthly | Finance |
| Driver | Participating artists | Artists with ≥1 active perk | — | ≥5,000 | Partner portal, monthly | Music Partnerships |
| Guardrail | Premium monthly churn | Premium cancellations ÷ opening subs | ~2.0% (benchmark) | No increase | Billing, weekly | Finance |
| Guardrail | Price-fairness score | % of surveyed users agreeing "Spotify is fairly priced" | Set in Q4 2026 survey | No decline | Quarterly survey | Marketing |
| Guardrail | Paid conversion | Premium subs ÷ MAU | 38.6% | ≥38% | Monthly | Growth |
| Guardrail | Payouts to rights holders | Annual payouts (US$) | >US$11B | Grows at least as fast as revenue | Annual Loud & Clear | Music Partnerships |
| Guardrail | Ticket fairness | Share of perk tickets to verified humans | — | ≥99.5% | Per on-sale audit | Legal & Trust |

*Sources: baselines from Spotify Technology S.A. (2026a), Spotify (2026a), and Antenna churn benchmark; targets from the author's model.*

Two KPIs are deliberately not on the list. Total MAU is not a target for the add-on because the add-on does not affect free users. And total add-on revenue is not a weekly driver because it lags attach rate and price; managing the drivers manages revenue.

## Dashboard design

The KPI dashboard should answer three questions on one screen: *Are we on plan? Why or why not? Is anything breaking?* A practical layout, similar to the Tableau dashboards I built for the Superstore and Gourmet Goods datasets, would have:

1. **A top row of five outcome tiles**, each showing the current value, the target, and a small trend line.
2. **A driver panel** with attach rate and churn by market and by artist genre, so the team can see where adoption is strong.
3. **A guardrail strip** with green, amber, or red status (always with a label, never color alone) for churn, fairness, conversion, payouts, and ticket fairness.
4. **Filters** for market, launch phase, and time period.

## Predictive models that support the KPIs

Predictive modeling makes prediction cheap; the advantage goes to whoever decides best with the predictions (Agrawal et al., 2018). Two models would make the add-on more effective:

- **Superfan propensity score.** A classification model that estimates each Premium user's likelihood of buying the add-on, based on listening concentration (share of time on top artists), saves and shares, merchandise clicks, concert-page visits, and Wrapped engagement. It would target in-app offers to the users most likely to value them and avoid annoying everyone else.
- **Churn-risk model.** A model that flags add-on members at risk of cancelling, for example those who have not redeemed a perk in 60 days, so the team can intervene with a relevant perk.

Both models must be validated locally and monitored after launch. My Business Intelligence discussion of the Epic sepsis model showed how a model that performs well in development can fail quietly in practice; the same discipline applies here.

## Pilot experiment design

The most important uncertainty is adoption (Chapter 8). It can be tested directly with a randomized field experiment, using the design principles from my Business Analytics coursework.

*Table 12.2. Pilot experiment design*

| Element | Design |
|---|---|
| **Subjects** | Premium Individual, Duo, and Family account holders aged 18+ in the US and UK, active in the past 30 days |
| **Treatments** | 3 prices (US$4.99 / $5.99 / $6.99) × 2 bundles (with and without AI creative tools) = 6 cells, plus a control group that sees no offer |
| **Random assignment** | Users randomly assigned to cells by account ID, stratified by market and plan type |
| **Primary outcome** | Attach rate within 60 days of first offer |
| **Secondary outcomes** | Add-on churn at 90 days; base Premium churn (guardrail); perk redemption |
| **Duration** | 12 weeks (Q3 2027) |
| **Analysis** | Difference in proportions between cells with 95% confidence intervals; logistic regression of attach on price, bundle, plan type, and engagement; revenue per offered user to find the profit-maximizing price |

**Sample size.** To detect a difference between a 5% and a 6% attach rate with 80% power at a 5% significance level, the standard formula for comparing two proportions gives:

::: {.formula}
n per cell = (1.96 + 0.84)² × [0.05 × 0.95 + 0.06 × 0.94] ÷ (0.06 − 0.05)² ≈ 8,150
:::

Rounding up, each cell needs about **8,200 users**, or roughly 49,000 users across six cells plus a control group in each market. That is a tiny fraction of Spotify's US and UK Premium base, so the pilot can be run without any public announcement and with minimal risk to the brand.

**Decision rule.** Choose the price and bundle with the highest *contribution per offered user* (attach rate × price × contribution margin), provided the guardrail metrics show no statistically significant increase in base Premium churn. If no cell reaches the 2% break-even attach rate, do not proceed (gate G3).

## Data governance

The add-on relies on behavioral data to identify fans, so it must meet a high standard of data protection. Following the NIST Cybersecurity Framework from my Business Intelligence coursework, the fan-identification data should be minimized (only the signals needed for scoring), access-controlled, and explained to users in plain language, with the option to opt out of fan-scoring entirely. In the EU and UK, the scoring must have a lawful basis under the GDPR. Transparent data use is not only a legal requirement; for a product whose promise is closeness and trust, it is part of the value.

\newpage
