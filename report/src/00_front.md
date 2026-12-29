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
**The decision.** Spotify became profitable in 2024 by raising prices and cutting costs. Both levers are running out. This project asks which growth lever Spotify should lead with over the next five years, and answers it with public data, a spreadsheet model built from plain arithmetic, good- and bad-case scenarios, and an implementation plan.

**The answer.** Launch a paid superfan add-on in 2027, keep base-price increases at the pace of inflation, and fix the advertising business inside the existing budget.
:::

::: {.coursebox}
Integrates: Managerial Economics · Managerial Accounting · Managerial Finance · Marketing Management · Business Analytics for Strategy · Business Intelligence · Management Consulting · Project Risk & Quality Management · Business Sustainability, Corporate Governance & Organizations
:::
:::

# Executive Summary {.unnumbered}

**The situation.** Spotify is the world's largest audio streaming service, with 777 million monthly active users (MAU) and 300 million Premium subscribers at the end of June 2026 (Spotify Technology S.A., 2026b). After more than a decade of losses or results close to zero, it earned an operating profit of €1.37 billion in 2024 and €2.20 billion in 2025, a 12.8% operating margin, with €2.9 billion of free cash flow.

**The complication.** That profit came from two levers that cannot be pulled forever. The first was price: the US Individual plan rose from $9.99 to $12.99 in three steps between July 2023 and February 2026, the joint-highest price among major US music services (Amazon Music Unlimited also charges non-Prime members $12.99). The second was cost discipline: average headcount fell from 9,123 in 2023 to 7,287 in 2025, and research and development spending fell from 13.0% to 8.1% of revenue. Meanwhile, advertising revenue has stalled (up 1% in Q2 2026 even as ad-supported users grew 14%), the share of users who pay has drifted from 46% to 39%, and AI-generated tracks now make up more than half of new uploads at a rival platform.

**The question.** Which growth lever should Spotify lead with from 2027 to 2031 to keep growing profit without eroding listener trust or its relationship with artists?

**Options evaluated.**

| Option | What it means | Extra operating profit, 2027–2031 (expected) | Bad case to good case | Weighted score |
|---|---|---|---|---|
| A. Price-led | Two extra 8% global price increases (2027, 2029) | €3.34B | −€0.05B to €5.01B | 2.85 / 5 |
| **B. Superfan add-on** | **Optional paid tier (~US$5.99/mo) with ticket access, artist content, licensed remix tools** | **€3.20B** | **−€0.19B to €7.05B** | **4.45 / 5** |
| C. Ad-led | Invest to lift ad revenue growth by 6 points a year | −€0.12B | −€1.00B to €0.69B | 2.40 / 5 |
| D. Platform verticals | Scale paid audiobook, video and learning add-ons | €0.27B | −€0.95B to €2.14B | 3.02 / 5 |

*Extra operating profit = the operating profit each option adds to the base case, summed over 2027–2031. The bad case sets every uncertain input to its worst value at once; the good case sets every one to its best. Weighted score from a six-criterion decision matrix (Chapter 9).*

**Recommendation.** Lead with **Option B, a superfan add-on** (working name "Spotify Encore"), launched through a pilot in the US and UK in mid-2027 and rolled out in three phases through 2028. The price-led path adds slightly more profit over five years (€3.34B against €3.20B), but it does so by losing an estimated 22 million subscribers by 2029 and spending the trust that keeps subscribers from leaving when prices rise. The superfan add-on starts slower, earns more profit than the price-led path every year from 2030, and is still growing in 2031 when the price path has flattened. It is also the only option that aligns Spotify's interests with those of artists and record labels, who supply 100% of the content and take roughly two-thirds of every euro.

**What the numbers say.**

- Over three years, a subscriber who pays for the add-on brings about **2.5 times** the gross profit of a standard subscriber (€116 vs €47), because they pay more *and* leave half as often.
- The add-on still makes money over five years if adoption reaches only **a fifth of plan**, about 2% of eligible subscribers by 2029. Tencent Music's comparable tier held about 16% of its paying users at the end of 2025.
- Under the recommended plan, Spotify's operating margin rises from 12.8% (2025) to about **18.5% in 2029 and 20.9% in 2031**, compared with 18.9% in 2031 for the base case.
- The biggest risk is not demand but **licensing**: labels must agree to terms before launch. The plan front-loads negotiations and offers labels a revenue share on the add-on.

**What to do next (first 180 days).** Run willingness-to-pay research with 8,200 users per test cell; open licensing talks with the three major labels, Merlin, and publishers; extend the existing "Reserved" ticketing partnership with Live Nation; build the perk bundle with AI-remix guardrails; and set stage-gate criteria for a go/no-go decision before the pilot.

\newpage

# Contents {.unnumbered .toc-heading}

::: {.toc-placeholder}
:::

\newpage

# How to Read This Report {.unnumbered}

**Facts and judgments are kept separate.** Every number that comes from a public source is cited in the text and listed in the References. Every number I estimated is an *assumption*, and all of them are collected in Appendix B, where a reader can see, challenge, and change them. The financial model uses only arithmetic: growth rates, sums, percentages and weighted averages. It is published with this report as an Excel workbook built from formulas and as Python code, so every result can be reproduced.

**Currency.** Spotify reports in euros, so the financial analysis is in euros (€). US list prices are quoted in US dollars because that is how customers see them.

**Period.** Historical data run from 2016 to the second quarter of 2026. The forecast and option analysis cover 2026–2031. "2025" means the fiscal year ended December 31, 2025.

**How this project uses the MBA curriculum.** The project is designed so that each course contributes a specific tool to one decision. Table 0.1 maps the tools to the chapters.

*Table 0.1. Course integration map*

| Course | Tools used in this project | Where |
|---|---|---|
| Managerial Economics | Economies of scale, platform economics, price discrimination, bargaining power, expected value under uncertainty, game theory | Ch. 2, 5, 7, 9 |
| Managerial Accounting | Cost structure, segment analysis, relevant (incremental) revenue and cost | Ch. 4, 8 |
| Managerial Finance | Free cash flow, five-year profit comparison, what-if analysis | Ch. 4, 8 |
| Marketing Management | 5Cs, segmentation-targeting-positioning, subscriber value over three years, pricing, diffusion of innovation | Ch. 3, 5, 10 |
| Business Analytics for Strategy | Descriptive statistics, bad/expected/good scenarios, one-at-a-time what-if analysis, correlation, test design | Ch. 5, 8, 12 |
| Business Intelligence | KPI design, dashboards, scoring rules, data governance | Ch. 12 |
| Management Consulting | Hypothesis-driven problem solving, issue tree, weighted decision matrix, stakeholder engagement, change management | Ch. 1, 9, 10 |
| Project Risk & Quality Management | Project charter, stage gates, RACI, risk register and heat map, quality metrics | Ch. 10, 11 |
| Business Sustainability & Governance | Stakeholder analysis, corporate social responsibility, ethics of pricing and AI | Ch. 6, 13 |

\newpage
