---
title: "Turning Listeners into Profit"
subtitle: "A Strategic Decision Analysis of Spotify's Next Growth Lever, 2027–2031"
author: "Ting-Yun (Rebecca) Wu"
date: "October 2026"
---

::: {.titlepage}
::: {.kicker}
MBA Integrative Capstone Project
:::

# Turning Listeners into Profit {.unnumbered .unlisted}

::: {.subtitle}
A Strategic Decision Analysis of Spotify's Next Growth Lever, 2027–2031
:::

::: {.byline}
**Ting-Yun (Rebecca) Wu**<br>
Master of Business Administration, University of the Cumberlands<br>
October 2026
:::

::: {.titlebox}
**The decision.** Spotify became profitable in 2024 by raising prices and cutting costs. Both levers are running out. This project asks which growth lever Spotify should lead with over the next five years, and answers it with public data, a financial model, a 10,000-run simulation, and an implementation plan.

**The answer.** Launch a paid superfan add-on in 2027, keep base-price increases at the pace of inflation, and fix the advertising business inside the existing budget.
:::

::: {.coursebox}
Integrates: Managerial Economics · Managerial Accounting · Managerial Finance · Marketing Management · Business Analytics for Strategy · Business Intelligence · Management Consulting · Project Risk & Quality Management · Business Sustainability, Corporate Governance & Organizations
:::
:::

# Executive Summary {.unnumbered}

**The situation.** Spotify is the world's largest audio streaming service, with 777 million monthly active users (MAU) and 300 million Premium subscribers at the end of June 2026 (Spotify Technology S.A., 2026b). After more than a decade of losses or near-breakeven results, it earned an operating profit of €1.37 billion in 2024 and €2.20 billion in 2025, a 12.8% operating margin, with €2.9 billion of free cash flow.

**The complication.** That profit came from two levers that cannot be pulled forever. The first was price: the US Individual plan rose from $9.99 to $12.99 in three steps between July 2023 and February 2026, making Spotify the most expensive major music service in the United States. The second was cost discipline: average headcount fell from 9,123 in 2023 to 7,287 in 2025, and research and development spending fell from 13.0% to 8.1% of revenue. Meanwhile, advertising revenue has stalled (up 1% in Q2 2026 even as ad-supported users grew 14%), the share of users who pay has drifted from 46% to 39%, and AI-generated tracks now make up more than half of new uploads at a rival platform. The market price of Spotify's stock already assumes free cash flow will grow about 14% a year for the next five years.

**The question.** Which growth lever should Spotify lead with from 2027 to 2031 to keep growing profit without eroding listener trust or its relationship with artists?

**Options evaluated.**

| Option | What it means | 5-year NPV (base case) | Simulated mean NPV | Weighted score |
|---|---|---|---|---|
| A. Price-led | Two extra 8% global price increases (2027, 2029) | €1.94B | €1.47B | 2.83 / 5 |
| **B. Superfan add-on** | **Optional paid tier (~US$5.99/mo) with ticket access, artist content, licensed remix tools** | **€1.76B** | **€1.50B** | **4.50 / 5** |
| C. Ad-led | Invest to lift ad revenue growth by 6 points a year | −€0.10B | −€0.17B | 2.40 / 5 |
| D. Platform verticals | Scale paid audiobook, video and learning add-ons | €0.12B | €0.08B | 3.05 / 5 |

*NPV = net present value of incremental after-tax operating income, 2027–2031, discounted at 9.5%. Weighted score from a six-criterion decision matrix (Chapter 9).*

**Recommendation.** Lead with **Option B, a superfan add-on** (working name "Spotify Encore"), launched through a pilot in the US and UK in mid-2027 and rolled out in three phases through 2028. The price-led path looks slightly better on a five-year spreadsheet, but it buys that value by losing an estimated 22 million subscribers by 2029 and spending the trust that makes Spotify's demand inelastic in the first place. The superfan add-on earns a similar risk-adjusted value (mean NPV €1.50B vs €1.47B), overtakes the price-led path in annual profit by 2030, and is still growing in 2031 when the price path has flattened. It is also the only option that aligns Spotify's interests with those of artists and record labels, who supply 100% of the content and take roughly two-thirds of every euro.

**What the numbers say.**

- A superfan who pays for the add-on is worth about **3.8 times** a standard subscriber over their lifetime (€184 vs €49 of gross profit), because they pay more *and* leave half as often.
- The add-on breaks even even if adoption reaches only **18% of plan**, about 2% of eligible subscribers by 2029. Tencent Music's comparable tier reached roughly 16% of its paying users within three years.
- Under the recommended plan, Spotify's operating margin rises from 12.8% (2025) to about **18.5% in 2029 and 20.9% in 2031**, compared with 18.9% in 2031 for the base case.
- The biggest risk is not demand but **licensing**: labels must agree to terms before launch. The plan front-loads negotiations and offers labels a revenue share on the add-on.

**What to do next (first 180 days).** Run willingness-to-pay research with 8,200 users per test cell; open licensing talks with the three major labels, Merlin, and publishers; extend the existing "Reserved" ticketing partnership with Live Nation; build the perk bundle with AI-remix guardrails; and set stage-gate criteria for a go/no-go decision before the pilot.

\newpage

# Contents {.unnumbered .toc-heading}

::: {.toc-placeholder}
:::

\newpage

# How to Read This Report {.unnumbered}

**Facts and judgments are kept separate.** Every number that comes from a public source is cited in the text and listed in the References. Every number I estimated is an *assumption*, and all of them are collected in Appendix B, where a reader can see, challenge, and change them. The financial model is published with this report as Python code and as an Excel workbook, so every result can be reproduced.

**Currency.** Spotify reports in euros, so the financial analysis is in euros (€). US list prices are quoted in US dollars because that is how customers see them. A rate of US$1.15 per euro is used only for the valuation cross-check in Chapter 8.

**Period.** Historical data run from 2016 to the second quarter of 2026. The forecast and option analysis cover 2026–2031. "2025" means the fiscal year ended December 31, 2025.

**How this project uses the MBA curriculum.** The project is designed so that each course contributes a specific tool to one decision. Table 0.1 maps the tools to the chapters.

*Table 0.1. Course integration map*

| Course | Tools used in this project | Where |
|---|---|---|
| Managerial Economics | Economies of scale, platform economics, price discrimination, bargaining power, expected value under uncertainty, game theory | Ch. 2, 5, 7, 9 |
| Managerial Accounting | Contribution-format income statement, cost-volume-profit, operating leverage, segment analysis, capital budgeting (NPV) | Ch. 4, 8 |
| Managerial Finance | Free cash flow, discounted cash flow valuation, reverse DCF, sensitivity analysis | Ch. 4, 8 |
| Marketing Management | 5Cs, segmentation-targeting-positioning, customer lifetime value, pricing, diffusion of innovation | Ch. 3, 5, 10 |
| Business Analytics for Strategy | Descriptive statistics, Monte Carlo simulation, sensitivity (tornado), experiment design and sample size | Ch. 5, 8, 12 |
| Business Intelligence | KPI design, dashboards, predictive models, data governance | Ch. 12 |
| Management Consulting | Hypothesis-driven problem solving, issue tree, weighted decision matrix, stakeholder engagement, change management | Ch. 1, 9, 10 |
| Project Risk & Quality Management | Project charter, stage gates, RACI, risk register and heat map, quality metrics | Ch. 10, 11 |
| Business Sustainability & Governance | Stakeholder analysis, corporate social responsibility, ethics of pricing and AI | Ch. 6, 13 |

\newpage
