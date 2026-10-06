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
# The Business Problem

## Why Spotify, and why now

Spotify is an unusually good company for an integrated MBA project because nearly every business discipline shows up in a single decision. Its product is a consumer subscription (marketing). Its largest cost is a negotiated royalty paid to a few powerful suppliers (economics). It is a public company with detailed quarterly disclosures (accounting and finance). It runs on data about 777 million people (analytics and business intelligence). And any major change must be agreed with artists, labels, regulators, and investors at the same time (consulting, risk, and governance).

It is also personal. I am a classically trained musician who now works in music education operations, and I have been on both sides of the streaming economy: as a listener who pays for Premium and as a performer whose recordings earn fractions of a cent per stream. That background shaped the question this project asks. Most analyses of Spotify ask whether the company can grow. I wanted to ask *how* it should grow, and who pays for that growth.

Timing matters as well. Three things changed in the twelve months before this report:

1. **Leadership.** Founder Daniel Ek became Executive Chairman on January 1, 2026, and Alex Norström and Gustav Söderström became co-CEOs (Spotify, 2025). New leaders typically set a new multi-year plan within their first two years.
2. **Price ceiling.** The February 2026 US increase to $12.99 made Spotify more expensive than Apple Music, YouTube Music, and Tidal ($10.99) and level with Amazon Music Unlimited for non-Prime customers ($12.99) (BGR, 2026; Consequence, 2026; Interspace Music, 2026).
3. **The superfan tier stalled.** A higher-priced "Music Pro" tier was widely reported in 2025, but Spotify reportedly could not settle on its features, and in 2026 it launched only one piece of it, the "Reserved" concert-ticket feature, inside regular Premium (Billboard, 2025; RouteNote, 2026; Spotify, 2026b).

The company is at a fork. It can keep doing what made it profitable, or it can build a new source of revenue before the old ones run out.

## Situation, complication, question

Management consultants frame a problem before they solve it, because a badly framed question produces a precise answer to the wrong problem (Newton, 2019). I used the situation-complication-question structure.

**Situation.** Spotify leads global music streaming with 31.4% of the world's 921.6 million music subscriptions at the end of 2025 (MIDiA Research, 2026). Revenue reached €17.2 billion in 2025 and is guided to about €5.0 billion in the third quarter of 2026 alone. Gross margin reached a record 33.4% in Q2 2026, and the company holds €9.4 billion in cash and short-term investments (Spotify Technology S.A., 2026b).

**Complication.** The profit turnaround was built on price increases and cost cuts, and both have limits:

- Price: Spotify is now the price leader in its largest market, and research on streaming users shows that perceived price fairness is one of the strongest drivers of satisfaction and continued use (Li et al., 2025).
- Cost: research and development fell from €1.73 billion in 2023 to €1.39 billion in 2025. Cutting further risks the product quality that keeps users from switching.
- Advertising: ad-supported users grew 14% year over year in Q2 2026, but ad revenue grew only 1%.
- Supply: AI-generated music is flooding upload pipelines, threatening to dilute the royalty pool and make discovery harder (Rightstech, 2026).
- Expectations: at a market value of about US$105 billion, investors already expect free cash flow to grow roughly 14% a year (Chapter 8).

**Key question.** *Which growth lever should Spotify lead with in 2027–2031 to grow operating profit while protecting listener trust and its relationship with artists and rights holders?*

## Scope and decision criteria

The decision-maker is Spotify's executive team, and the recommendation is written as if for its co-CEOs. The analysis centers on the music subscription business, which drives the Premium segment (89% of 2025 revenue). Podcasts, audiobooks, and video are included where they affect the options. The horizon is five years (2027–2031), long enough to see a new product mature and short enough to forecast honestly.

A good answer must meet six tests, which become the criteria of the decision matrix in Chapter 9:

1. **Financial value.** Positive, risk-adjusted net present value.
2. **Margin quality.** Profit that lasts and that does not depend on one-time cuts.
3. **Listener trust.** Does not damage the sense that Spotify is fairly priced.
4. **Artist and rights-holder alignment.** Labels and artists must be willing partners, because they control the content.
5. **Execution risk.** Can be delivered with known technology and partners.
6. **Differentiation.** Builds an advantage that rivals with similar catalogs cannot copy quickly.

## Approach: hypothesis-driven problem solving

I followed a hypothesis-driven approach: state a working answer early, then try to prove it wrong with evidence (Newton, 2019). My starting hypothesis, based on the course readings on price discrimination, was that Spotify's single flat price leaves money on the table with its most engaged listeners. Froeb (2023) shows that when customers value a product differently, a single price either excludes low-value buyers or under-charges high-value ones. That hypothesis could easily be wrong. Superfans might not pay, labels might block the product, or simple price increases might simply be the better deal. The analysis was designed to test it against three alternatives on equal terms.

The issue tree below breaks the key question into parts that can each be answered with evidence.

*Table 1.1. Issue tree*

| Branch | Sub-question | Evidence and tools | Chapter |
|---|---|---|---|
| 1. Where is the industry going? | How do streaming economics work, and who captures the value? | IFPI, MIDiA, academic research; PESTEL, five forces | 2–3 |
| 2. How healthy is Spotify? | What drove the turnaround, and how much room for error is there? | SEC filings 2016–2026; ratios, CVP, cash flow | 4 |
| 3. Who are the customers? | How price-sensitive are they, and who would pay more? | Pricing history, segmentation, CLV, superfan research | 5 |
| 4. What could disrupt the plan? | AI content, artist economics, ad market, regulation | Industry data and news | 6 |
| 5. What are the options? | Price, superfans, ads, new verticals | Option design with explicit assumptions | 7 |
| 6. What is each worth? | NPV, risk, sensitivity, valuation context | Five-year model, Monte Carlo, DCF | 8 |
| 7. Which should Spotify choose? | Trade-offs beyond money | Weighted decision matrix, game theory, bargaining | 9 |
| 8. How would it be done? | Plan, risks, quality, KPIs, stakeholders | Roadmap, RACI, risk register, KPI dashboard | 10–13 |

## Data and limitations

All company data come from Spotify's filings with the US Securities and Exchange Commission, retrieved directly through the SEC's XBRL data service and from quarterly shareholder releases. Industry data come from IFPI, MIDiA Research, Luminate, and Goldman Sachs (as reported by the trade press), and academic evidence comes from peer-reviewed journals.

Three limitations matter. First, Spotify does not disclose churn, price elasticity, or its royalty rates, so these are estimated from indirect evidence and tested with sensitivity analysis. Second, a superfan tier at Spotify does not yet exist, so its adoption is projected from comparable products (mainly Tencent Music's Super VIP tier) rather than observed. Third, I am an outside analyst without access to internal data; a real engagement would replace my assumptions with Spotify's own A/B test results. The model is built to make that substitution easy.

\newpage
# Industry Analysis: The Economics of Music Streaming

## A growing market built on subscriptions

Recorded music is growing again after the collapse of CD sales in the 2000s. Global recorded-music revenue rose 6.4% to US$31.7 billion in 2025, the eleventh straight year of growth (IFPI, 2026). Streaming, paid and ad-supported combined, earned more than US$22 billion, or 69.6% of the total. Paid subscriptions alone were 52.4% of global revenue and grew 8.8%, faster than the market. There are now 837 million users of paid streaming accounts worldwide (IFPI, 2026). MIDiA Research (2026), which counts subscriptions differently, puts the number of music subscribers at 921.6 million at the end of 2025, up 10.1%.

Growth is shifting geographically. Every region grew in 2025, with double-digit growth in Latin America (17.1%), the Middle East and North Africa (15.2%), Sub-Saharan Africa (15.2%), and Asia (10.9%) (IFPI, 2026). This matters for Spotify's economics: new subscribers increasingly come from markets where prices are low, which pulls average revenue per user (ARPU) down even when the company raises prices in rich markets. Spotify's own 2025 filing shows exactly this. Premium ARPU fell 1% in 2025, as price increases (+€0.25) were outweighed by currency movements (−€0.17) and market mix (−€0.14) (Spotify Technology S.A., 2026a).

## How the money flows

When a Premium subscriber pays for a month of Spotify, the money is split among several parties. Spotify keeps its share only after paying the owners of two separate copyrights: the *sound recording*, usually owned by a record label or distributor, and the *musical composition*, owned by songwriters and their publishers. Payments for both scale with Spotify's revenue, and Spotify does not disclose the exact rates. The filings, however, show the overall result: in 2025, cost of revenue, which is mostly royalties, was €11.69 billion, or 68.0% of revenue (Spotify Technology S.A., 2026a). Spotify reports paying more than US$11 billion to the music industry in 2025 and nearly US$70 billion since its launch (Spotify, 2026a).

*Table 2.1. Where a Premium euro went, 2025*

| Use of each €1 of revenue | Amount | Notes |
|---|---|---|
| Cost of revenue (royalties, delivery, payment fees) | €0.68 | Mostly rights-holder payments that scale with revenue |
| Research and development | €0.08 | Down from €0.13 in 2023 |
| Sales and marketing | €0.08 | Down from €0.12 in 2023 |
| General and administrative | €0.03 | Down from €0.04 in 2023 |
| **Operating profit** | **€0.13** | First double-digit margin in company history |

*Source: Spotify 2025 Form 20-F; author's calculations.*

This structure creates the central tension of the industry. Because royalties are a *percentage* of revenue, Spotify cannot escape them by growing. Every extra euro of subscription revenue brings only about 32 cents of gross profit. The company can only improve its margin by (a) growing revenue faster than its fixed operating costs, (b) selling things that carry lower royalty rates, such as podcasts, audiobooks, and advertising-based "marketplace" tools, or (c) negotiating better rates. Option (c) is limited by the power of labels, which is the subject of Chapter 3.

## Platform economics

Managerial economics explains why streaming has concentrated in a few large firms. A streaming service has very high fixed costs (software, data infrastructure, global licensing) and almost zero marginal cost per additional stream. That cost structure creates economies of scale: average cost per user falls as the user base grows, which favors the largest platform (Froeb, 2023). Spotify's revenue per employee illustrates the point. It rose from €1.45 million in 2023 to €2.36 million in 2025 as the company served more users with fewer people.

Streaming is also a two-sided platform. Listeners are on one side and artists, labels, and advertisers are on the other. Each side becomes more valuable as the other grows. Aguiar et al. (2024) describe how digitization lowered the cost of producing and distributing music so far that yearly new album releases more than doubled from 1980 to 2018, while distribution concentrated on a few platforms. The scarce resource is no longer access to music but *attention*: the bottleneck has shifted from producing music to discovering it. The platform that helps listeners find music they love captures both their loyalty and power over the artists who need to be found.

Spotify has used that power. In 2017 it owned all 25 of its most-followed playlists, and a place on *Today's Top Hits* raised a song's streams by almost 20 million, worth roughly US$77,000 in Spotify revenue (Aguiar & Waldfogel, 2021). This promotional power is one of Spotify's most valuable assets, and also one of its most sensitive, because it invites accusations of unfairness from artists and regulators.

## Platform parity: why price and catalog no longer differentiate

The most important idea for this project comes from Hracs and Webster (2021), who studied streaming competition through 42 interviews, observations of 20 users, and 120 industry documents. They describe *platform parity*: the leading services offer nearly identical catalogs, features, and prices, and any discount one firm offers is quickly copied. Competition has therefore moved from *what* is offered to *how* it is experienced: curation, personalization, and the feeling that the service "knows" the listener.

Li et al. (2025) support this with survey evidence from 895 streaming users. Satisfaction was by far the strongest predictor of continued use (β = 0.791), and perceived fair pricing had one of the largest effects on satisfaction (total effect β = 0.632). Simply meeting expectations did not raise perceived usefulness, which the authors attribute to feature convergence across services. In plain terms: listeners do not stay because Spotify has more songs. They stay because it feels personal and fairly priced. Any strategy that damages either feeling attacks the foundation of Spotify's advantage.

## PESTEL scan

*Table 2.2. PESTEL analysis of the music streaming environment, 2026*

| Factor | Development | Implication for Spotify |
|---|---|---|
| **Political** | EU Digital Markets Act limits app-store gatekeepers; governments debate artist-pay rules and local-content quotas | Lower app-store fees improve margins; pay-transparency rules could constrain royalty models |
| **Economic** | Inflation-driven price increases accepted across subscriptions; currency swings; growth concentrated in lower-income regions | Price increases are tolerated but ARPU is diluted by geography and FX |
| **Social** | 20% of US music listeners are superfans who spend far more on live music, vinyl, and merchandise (Luminate, 2026); fan communities form on social platforms | A large group of listeners is under-served by a one-price model |
| **Technological** | Generative AI can create complete tracks at near-zero cost; more than 50% of daily uploads at Deezer are AI-generated (Rightstech, 2026) | Risk of royalty-pool dilution and discovery overload; opportunity for licensed AI tools |
| **Environmental** | Data-center energy use and the carbon footprint of streaming attract scrutiny | Reputational issue more than a cost driver today |
| **Legal** | Copyright disputes over AI training; lawsuits over bundling and mechanical royalties in the US; consumer-protection rules on pricing | Any new tier must be licensed in advance and priced transparently |

The PESTEL scan points to the same two forces repeatedly: a social shift toward fandom that a flat price cannot capture, and a technological shift toward AI content that threatens the value of the catalog unless it is governed. Both reappear in the options in Chapter 7.

\newpage
# Competitive Analysis

## Five forces

Porter's five forces ask why some industries earn high profits and others do not. Figure 3.1 summarizes my assessment for music streaming. The pattern is clear: the industry creates a great deal of value for consumers, but the profit is squeezed out mainly by the supply side.

![Figure 3.1. Five forces assessment of music streaming](../figures/fig26_five_forces.png)

**Supplier power: very high.** Three major record companies (Universal, Sony, Warner) and a handful of large publishers control most of the music people stream. Their catalogs are not substitutes for each other: a service without Taylor Swift or BTS is not a full music service. Froeb (2023) explains that bargaining power comes from each side's alternatives, not from how tough someone sounds. A label's alternative to Spotify is Apple, YouTube, and Amazon; Spotify has no alternative to the label's catalog. This is why royalties have stayed near two-thirds of revenue for a decade. The one lever Spotify holds is its promotional power and its scale, as the 2021 playlist research showed.

**Rivalry: high.** Apple Music, YouTube Music, and Amazon Music are parts of much larger ecosystems. They do not need music to be profitable on its own because it supports hardware sales, Prime memberships, or advertising. YouTube Music is the fastest-growing service, rising from 7.9% of global subscriptions in 2020 to 12.4% in 2025 (MIDiA Research, 2026). Its advantage is distribution: YouTube is where many people already watch music videos.

**Threat of substitutes: high.** Listening time competes with TikTok, YouTube, Instagram Reels, video games, and podcasts on other apps. Many young listeners discover music on short-video platforms first and only later stream it.

**Buyer power: moderate.** Individual listeners have no negotiating power, but they can switch easily in principle. In practice, switching is costly because playlists, listening history, and personalization stay behind. Hracs and Webster (2021) call these "velvet handcuffs."

**Threat of new entrants: low to moderate.** Licensing a global catalog takes years and billions in minimum guarantees. New entrants tend to be large technology firms, not start-ups.

The five-forces view leads to an important conclusion for strategy: **a growth plan that fights the labels for margin is likely to fail, and a plan that grows the total pie with the labels is more likely to succeed.**

## Competitor benchmark

*Table 3.1. Major music services, 2026*

| Service | US individual price | Share of global subscribers (2025) | Ecosystem advantage | Notable features |
|---|---|---|---|---|
| Spotify | $12.99 | 31.4% | Independent; largest audio data set | Personalization, podcasts, audiobooks in Premium, lossless audio, Reserved tickets |
| YouTube Music | $10.99 | 12.4% | YouTube video, Google ads | Music videos, user uploads, bundled with YouTube Premium |
| Apple Music | $10.99 | Not disclosed | iPhone, Apple One bundle | Lossless and spatial audio included |
| Amazon Music Unlimited | $12.99 ($11.99 Prime) | Not disclosed | Prime, Alexa devices | Lossless included; discount for Prime members |
| Tencent Music (China) | ~RMB 8–15 standard | Large share in China | WeChat and QQ | Super VIP tier at about 5× standard price |
| Tidal | $10.99 | Small | Artist-led positioning | Hi-res audio |

*Sources: MIDiA Research (2026); BGR (2026); Interspace Music (2026); Consequence (2026); Music Business Worldwide (2026).*

![Figure 3.2. US individual-plan prices, 2026](../figures/fig08_price_benchmark.png)

![Figure 3.3. Share of global music subscribers, end of 2025](../figures/fig12_subscriber_share.png)

Two lessons stand out. First, Spotify has moved from price-matching to price leadership. For most of the decade from 2011 to 2022, the major US services all charged $9.99. Today Spotify charges $2 more than Apple and YouTube. That premium is still small relative to most household budgets, but it changes the competitive story: Spotify can no longer argue that it is the default choice at the same price; it must argue that it is *worth more*.

Second, the only major service that has successfully sold a premium tier on top of a standard subscription is Tencent Music. Its Super VIP (SVIP) tier, priced at about RMB 40 a month against a standard price of around RMB 8, grew from 10 million subscribers in Q3 2024 to 15 million in Q2 2025 and more than 20 million at the end of 2025, and the company credits it for rising revenue per user (Music Business Worldwide, 2026). SVIP includes early concert access and artist-related merchandise, which are the same perks Spotify has been testing.

## SWOT

*Table 3.2. Spotify SWOT, October 2026*

| Strengths | Weaknesses |
|---|---|
| Largest user base (777M MAU) and subscriber base (300M) | Gross margin structurally capped by royalties (~33%) |
| Best-in-class personalization and data (Discover Weekly, Wrapped, DJ) | No hardware or ecosystem to bundle with |
| Proven pricing power: three US increases with continued subscriber growth | Ad business stagnant: ads ~11% of revenue, revenue flat while users grow |
| Record profitability and €9.4B cash | Paid conversion falling (46% of MAU in 2019, 39% in 2025) |
| Existing superfan infrastructure: Reserved tickets, Live Nation deal, Countdown Pages, merch integrations | History of tense artist relations (pay-per-stream criticism, 2024 1,000-stream threshold) |

| Opportunities | Threats |
|---|---|
| Superfans: 20% of listeners spend heavily on music outside streaming | YouTube Music's distribution and bundling |
| Licensed AI tools developed with major labels (announced Oct 2025) | AI-generated content diluting royalties and trust |
| Emerging-market growth (Latin America +17%) | Price-fairness backlash after repeated increases |
| Audiobooks, video podcasts, and learning as higher-margin content | Label renegotiations demanding a larger share of new revenue |
| Programmatic advertising (Spotify Ad Exchange) | Regulatory action on bundling, pricing, or AI |

## VRIO: what advantage can Spotify actually defend?

A resource is a sustainable advantage only if it is valuable, rare, hard to imitate, and the firm is organized to use it (VRIO). Applying this test sharpens the strategy question.

*Table 3.3. VRIO assessment*

| Resource | Valuable? | Rare? | Hard to imitate? | Organized to exploit? | Result |
|---|---|---|---|---|---|
| Music catalog | Yes | No (all rivals have it) | No | Yes | Competitive parity |
| Price | Yes | No | No (copied quickly) | Yes | Parity, and now a disadvantage in the US |
| Brand and user base | Yes | Yes | Partly (rivals have their own ecosystems) | Yes | Temporary advantage |
| Listening data on 777M people | Yes | Yes | Yes (built from each user's own history) | Yes | **Sustained advantage** |
| Fan-identification capability (who are an artist's top fans) | Yes | Yes | Yes (requires the same data) | Partly (Reserved is only a pilot) | **Unexploited advantage** |

The table shows why a superfan strategy deserves serious attention. Spotify's one resource that passes all four tests is its knowledge of individual listeners, and the most direct commercial use of that knowledge, identifying and serving each artist's most devoted fans, is still largely unexploited. Price-led growth, by contrast, relies on a resource that offers no lasting advantage.

\newpage
# Financial Diagnosis: How Spotify Became Profitable

This chapter asks two questions an investor or board member would ask before approving any new strategy: *What actually drove the turnaround?* and *How much room for error does the business have?*

## Ten years of results

Spotify's revenue grew almost six-fold in ten years, from €2.95 billion in 2016 to €17.19 billion in 2025, a compound annual growth rate of 21.6%. For most of that period, however, growth did not produce profit. The company lost money at the operating level in seven of the ten years, including a loss of €659 million in 2022, the year it invested heavily in podcasts. The turn came in 2024 (Figure 4.1).

![Figure 4.1. Revenue and operating income, 2016–2025](../figures/fig01_revenue_operating_income.png)

![Figure 4.2. Gross and operating margin, 2016–2025](../figures/fig02_margins.png)

*Table 4.1. Key ratios, 2019–2025*

| | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 |
|---|---|---|---|---|---|---|---|
| Revenue (€M) | 6,764 | 7,880 | 9,668 | 11,727 | 13,247 | 15,673 | 17,186 |
| Revenue growth | 28.6% | 16.5% | 22.7% | 21.3% | 13.0% | 18.3% | 9.7% |
| Gross margin | 25.5% | 25.6% | 26.8% | 25.0% | 25.6% | 30.1% | 32.0% |
| R&D / revenue | 9.1% | 10.6% | 9.4% | 11.8% | 13.0% | 9.5% | 8.1% |
| Sales & marketing / revenue | 12.2% | 13.1% | 11.7% | 13.4% | 11.6% | 8.9% | 8.3% |
| G&A / revenue | 5.2% | 5.6% | 4.7% | 5.3% | 4.4% | 3.1% | 2.8% |
| Operating margin | −1.1% | −3.7% | 1.0% | −5.6% | −3.4% | 8.7% | 12.8% |
| Free cash flow margin | 6.5% | 2.3% | 2.9% | 0.2% | 5.1% | 14.6% | 16.7% |
| Average employees | 4,405 | 5,584 | 6,617 | 8,359 | 9,123 | 7,691 | 7,287 |
| Revenue per employee (€M) | 1.54 | 1.41 | 1.46 | 1.40 | 1.45 | 2.04 | 2.36 |

*Source: Spotify Form 20-F filings via SEC XBRL company facts; author's calculations. Free cash flow = operating cash flow − capital expenditure. 2025 revenue growth was 13% at constant currency.*

## What drove the turnaround: a margin bridge

Between 2023 and 2025, operating margin rose by 16.2 percentage points, from −3.4% to +12.8%. Decomposing that change shows where the improvement came from.

*Table 4.2. Operating-margin bridge, 2023 to 2025*

| Driver | Change in margin (percentage points) | Share of improvement |
|---|---|---|
| Higher gross margin (25.6% → 32.0%) | +6.3 | 39% |
| Lower R&D as a share of revenue (13.0% → 8.1%) | +4.9 | 30% |
| Lower sales & marketing share (11.6% → 8.3%) | +3.3 | 20% |
| Lower G&A share (4.4% → 2.8%) | +1.6 | 10% |
| **Total** | **+16.2** | **100%** |

*Source: author's calculations from Spotify filings. Components may not sum exactly because of rounding.*

Sixty percent of the improvement came from operating-expense discipline, and that source is close to exhausted. Spotify reduced its average workforce by 20% between 2023 and 2025, and R&D now takes a smaller share of revenue than at any time since 2016. Further cuts of this size would put the product at risk. The remaining 40% came from gross margin, driven by price increases, the inclusion of audiobook hours in Premium (which changed how certain royalties are calculated in the US), and growth in "marketplace" tools that artists and labels pay for. Gross margin is where future improvement must come from, and that requires either new revenue with lower royalty rates or new revenue that labels agree to share differently.

![Figure 4.3. Operating expenses as a share of revenue, 2016–2025](../figures/fig05_opex_ratio.png)

## Revenue mix

Premium subscriptions produced €15.35 billion, or 89% of 2025 revenue. Advertising produced €1.84 billion, about the same as in 2024 (€1.86 billion), and its share of revenue has stayed between 9% and 13% for seven years (Figure 4.4). The ad business is not shrinking, but it has stopped growing even as the number of free users keeps climbing. In Q2 2026, ad-supported revenue rose just 1% while ad-supported users rose 14% (Spotify Technology S.A., 2026b). Spotify attributes some of the weakness to softer ad pricing and to a reclassification of certain revenue into the Premium segment from January 2026 (Music in Africa, 2026).

![Figure 4.4. Revenue by segment, 2019–2025](../figures/fig04_revenue_mix.png)

## Recent quarters

The first half of 2026 confirms that the turnaround is holding. Revenue was €9.31 billion and operating income €1.37 billion (14.7% margin) (Spotify Technology S.A., 2026b, 2026c). Q2 2026 gross margin reached an all-time high of 33.4%, and free cash flow for the twelve months to June was €3.3 billion (Spotify Technology S.A., 2026b). Guidance for Q3 2026 calls for €5.0 billion of revenue and €670 million of operating income.

![Figure 4.5. Quarterly revenue and operating income, Q1 2025 to Q3 2026 guidance](../figures/fig07_quarterly.png)

*Table 4.3. Q2 2026 compared with Q2 2025 (€ millions)*

| Line | Q2 2026 | Q2 2025 | Change |
|---|---|---|---|
| Revenue | 4,777 | 4,193 | +14% |
| Cost of revenue | 3,181 | 2,873 | +11% |
| Gross profit | 1,596 | 1,320 | +21% |
| Research and development | 403 | 415 | −3% |
| Sales and marketing | 390 | 364 | +7% |
| General and administrative | 148 | 135 | +10% |
| **Operating income** | **655** | **406** | **+61%** |

*Source: Spotify Technology S.A. (2026b).*

The pattern in Table 4.3 is operating leverage at work: revenue grew 14%, gross profit 21%, and operating income 61%. It is impressive, but it also shows how much of the profit growth depends on the top line continuing to grow faster than costs.

## Cash generation

Free cash flow reached €2.87 billion in 2025, a 16.7% margin (Figure 4.6). Spotify carries almost no capital expenditure because it rents its cloud infrastructure, so most of its operating profit turns into cash. At the end of June 2026 it held €9.4 billion in cash and short-term investments and had repurchased US$662 million of shares year to date (Spotify Technology S.A., 2026b). The company can afford to invest in a new product without borrowing; the question is which product earns the best return.

![Figure 4.6. Free cash flow, 2016–2025](../figures/fig06_free_cash_flow.png)

## Cost-volume-profit: how much room for error?

In my Managerial Accounting coursework I used cost-volume-profit (CVP) analysis to ask whether Spotify's first profitable year, 2024, was sustainable. Updating that analysis for 2025 shows how much the business has strengthened. As before, cost of revenue (mostly royalties, which are a percentage of revenue) is treated as variable, and operating expenses are treated as fixed. This is a simplification, since some marketing varies with sales, but it captures the structure of the business (Brewer et al., 2025).

*Table 4.4. CVP comparison, 2024 and 2025 (€ millions)*

| Measure | 2024 | 2025 | Change |
|---|---|---|---|
| Revenue | 15,673 | 17,186 | +9.7% |
| Variable costs (cost of revenue) | 10,949 | 11,690 | +6.8% |
| Contribution margin | 4,724 | 5,496 | +16.3% |
| Contribution margin ratio | 30.1% | 32.0% | +1.8 pts |
| Fixed costs (operating expenses) | 3,359 | 3,298 | −1.8% |
| Operating income | 1,365 | 2,198 | +61.0% |
| Break-even revenue | 11,144 | 10,313 | −7.5% |
| Margin of safety | 28.9% | 40.0% | +11.1 pts |
| Degree of operating leverage | 3.46 | 2.50 | −0.96 |

*Source: author's calculations from Spotify Form 20-F filings.*

![Figure 4.7. Cost-volume-profit graph, 2025](../figures/fig10_cvp_2025.png)

Two findings matter for strategy. First, the business is now far safer: revenue could fall 40% before Spotify returned to an operating loss, compared with 29% a year earlier. Spotify can afford to take a measured risk on a new product. Second, operating leverage has fallen from 3.46 to 2.50. Each 10% of revenue growth now adds about 25% to operating income rather than 35%. The easy gains from spreading fixed costs over more revenue are shrinking. **Future profit growth must come increasingly from a higher contribution margin, that is, from revenue that carries lower royalty costs or from customers who pay more for the same delivery cost.** That is the financial case for looking beyond the base subscription.

## Summary of the diagnosis

Spotify's turnaround is real, cash-backed, and well cushioned. But it was built mostly on one-time cost discipline and on price increases in its richest markets. The next phase of margin growth must come from the contribution margin itself. The options in Chapter 7 are judged on exactly that: how much contribution they add, how durable it is, and what it costs in customer goodwill.

\newpage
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
# Forces That Will Shape the Next Five Years

Four developments could change the economics of streaming during the planning period. Each one affects the options differently, so they are examined before the options are designed.

## Generative AI: a flood of supply

AI tools can now produce complete, listenable songs in seconds. The effect on upload volumes has been dramatic. Deezer, the only major service that publishes regular figures, reports that AI-generated tracks rose from about 10% of daily uploads in January 2025 to more than 50% (about 90,000 tracks a day) by July 2026 (Figure 6.1). Yet these tracks account for only 1–3% of streams, and Deezer says it demonetizes the large majority of them (DJ Mag, 2026; Rightstech, 2026).

![Figure 6.1. AI-generated tracks as a share of daily uploads at Deezer](../figures/fig13_ai_uploads.png)

The gap between uploads and listening tells the story. Listeners are not choosing AI music in large numbers, but the volume creates three problems for a platform:

1. **Royalty dilution.** Under the pro-rata model, every stream of a low-value or fraudulent track takes a share of the pool that would otherwise go to human artists.
2. **Discovery overload.** The core problem identified by Aguiar et al. (2024), too much music and too little attention, becomes worse.
3. **Trust.** Listeners and artists lose confidence if they cannot tell what is real or if artists' voices are copied without consent.

Spotify has responded on two fronts. In September 2025 it announced stricter policies against AI impersonation and spam, and in October 2025 it announced a partnership with Sony Music, Universal Music, Warner Music, Merlin, and Believe to build "artist-first" AI products based on four principles: licensing in advance, artist choice to participate, fair compensation and credit, and stronger artist-fan connections (Variety, 2025). Campos Valverde and Kaye (2026) describe the industry as split among protectionist, liberalizing, and conciliatory positions on AI; Spotify has chosen the conciliatory path.

**Implication for the options.** AI raises the value of anything that is verifiably *human and personal*, such as access to real artists and their live performances, and it creates an opportunity for *licensed* creative tools that labels approve. Both point toward the superfan option. It also makes undifferentiated price increases riskier, because the perceived value of the catalog could fall if it fills with low-quality content.

## Artist economics and legitimacy

Spotify reports that it paid more than US$11 billion to rights holders in 2025, up more than 10%. More than 13,800 artists earned at least US$100,000 from Spotify alone, and about 1,500 earned more than US$1 million (Spotify, 2026a). Critics point out that these payments go first to labels and distributors, and that most artists earn very little per stream. In 2024 Spotify also stopped paying royalties on tracks with fewer than 1,000 streams a year, a change it defended as a fight against fraud and micro-payments, but which many independent musicians experienced as a loss.

As a musician, I see this from the inside: for most performers, streaming is a promotional channel, and the real income comes from live performance, teaching, and direct support from fans. That is precisely the money superfans already spend. A product that routes more of that spending through Spotify, *and shares it with the artists who create the value*, would improve Spotify's legitimacy with artists rather than damage it. Price increases, by contrast, are shared with rights holders automatically through percentage royalties but do nothing to change how artists perceive the platform.

## The advertising reset

Spotify spent roughly eighteen months rebuilding its advertising technology, including launching the Spotify Ad Exchange (SAX) for automated, programmatic buying in April 2025. Programmatic channels now account for more than a third of ad-supported revenue, and the number of advertisers buying through them jumped 222% after the launch (PPC Land, 2026). Yet ad revenue fell 5% in Q1 2026 and rose only 1% in Q2 2026 because ad prices were soft, even as impressions grew (eMarketer, 2026; Spotify Technology S.A., 2026b). Digiday (2025) reports that buyers want better measurement and more video inventory before they shift larger budgets.

**Implication.** The ad business needs operational fixes, better measurement, video formats, and sales execution, more than a large new investment. Whether a large investment would pay off is tested as Option C.

## Leadership, governance, and regulation

Daniel Ek's move to Executive Chairman and the appointment of co-CEOs Alex Norström (business) and Gustav Söderström (product and technology) formalized a structure that already existed (Spotify, 2025). Co-CEO structures can slow decisions when the two leaders disagree, so a cross-functional initiative such as a new tier needs a single accountable owner and clear decision rights. Chapter 10 addresses this with a RACI chart.

Regulation is moving in Spotify's favor on distribution. The EU Digital Markets Act and US court rulings in 2025 allowed Spotify to show prices and link to its own website from its iPhone app, which lowers the cost of acquiring and upgrading subscribers. Regulation is moving against all platforms on pricing transparency and AI. Any new tier must be clearly priced, easy to cancel, and licensed before launch.

## Summary

*Table 6.1. How emerging forces affect each option*

| Force | A. Price-led | B. Superfan add-on | C. Ad-led | D. Platform verticals |
|---|---|---|---|---|
| Generative AI | Negative: lower perceived catalog value | Positive: human access becomes scarcer and more valuable | Neutral | Mixed: AI narration lowers audiobook costs |
| Artist legitimacy | Neutral | Positive if revenue is shared | Neutral | Neutral |
| Ad-market weakness | Neutral | Neutral | Negative | Neutral |
| Easier app-store linking | Neutral | Positive: easier upgrades in-app | Neutral | Positive |
| Price-transparency rules | Negative | Manageable with clear terms | Neutral | Manageable |

\newpage
# Strategic Options

Four options emerged from the analysis. They map to the four ways Spotify can grow profit: charge more for what it already sells (A), sell something new to its best customers (B), earn more from free users (C), or add new kinds of content (D). Each is defined precisely enough to be modeled, and each is compared with the same **base case**.

## The base case: no new strategic lever

The base case assumes Spotify continues on its current path. It is not a "do nothing" case: it already includes steady subscriber growth and modest annual price-and-mix increases.

*Table 7.1. Base-case assumptions*

| Driver | Assumption | Basis |
|---|---|---|
| Premium subscribers, end of 2026 | 313M | Q3 2026 guidance of 305M plus typical Q4 seasonality |
| Subscriber growth 2027–2031 | 7.0%, 6.0%, 5.5%, 5.0%, 4.5% | Slowing from 10% in 2025 as markets mature |
| Premium ARPU, 2026 | €4.86 | First-half 2026 run rate (Q2: €4.89) |
| ARPU drift | +3% a year | Inflation-level price increases and mix, already in the base |
| Ad-supported revenue, 2026 | €1.85B, then +4% a year | Recent trend after reclassification |
| Gross margin | 33.0% in 2026, +0.5 points a year | Continuation of recent improvement |
| Operating expenses | 18.6% of revenue in 2026, −0.4 points a year | Continued operating leverage |

*Table 7.2. Base-case forecast (€ millions)*

| | 2026E | 2027E | 2028E | 2029E | 2030E | 2031E |
|---|---|---|---|---|---|---|
| Premium subscribers, year end (M) | 313 | 335 | 355 | 375 | 393 | 411 |
| Premium ARPU (€/month) | 4.86 | 5.01 | 5.16 | 5.31 | 5.47 | 5.63 |
| Premium revenue | 17,584 | 19,460 | 21,343 | 23,246 | 25,199 | 27,186 |
| Ad-supported revenue | 1,850 | 1,924 | 2,001 | 2,081 | 2,164 | 2,251 |
| **Total revenue** | **19,434** | **21,384** | **23,344** | **25,327** | **27,363** | **29,437** |
| Operating income | 2,798 | 3,272 | 3,782 | 4,331 | 4,925 | 5,564 |
| Operating margin | 14.4% | 15.3% | 16.2% | 17.1% | 18.0% | 18.9% |

*Source: author's model. The 2026 estimate is consistent with first-half results (€9.31B revenue, €1.37B operating income) and Q3 guidance.*

## Option A: Price-led growth

**What it is.** Spotify raises Premium prices by an extra 8% globally in 2027 and again in 2029, on top of the 3% annual drift in the base case. In the US, that would take the Individual plan from $12.99 toward about $15 by 2029.

**Why it is attractive.** Price increases are the fastest and cheapest way to raise profit. They require no new product, no partner negotiation, and little investment. The evidence in Chapter 5 shows that past increases cost Spotify very few subscribers.

**Why it is risky.** Each increase uses up some of the goodwill that keeps elasticity low. Spotify is already the most expensive major service in the US. Labels share automatically in the extra revenue through percentage royalties, so only about 35% of each additional euro reaches gross profit.

*Table 7.3. Option A assumptions*

| Assumption | Value | Range tested |
|---|---|---|
| Size of each extra increase | 8% | Fixed |
| Elasticity, first increase (2027) | −0.25 | −0.10 to −0.60 |
| Elasticity, second increase (2029) | −0.50 | −0.20 to −1.40 |
| Variable cost on extra revenue (royalties) | 65% | 62% to 72% |
| Extra annual cost (communications, support) | €15M | — |

## Option B: Superfan add-on ("Spotify Encore")

**What it is.** An optional add-on for Premium subscribers, priced at about US$5.99 a month in the US and an average of €4.99 globally, that bundles benefits superfans already pay for elsewhere:

- **Priority access** to concert presales and the existing Reserved ticket allocations, with more allocations for add-on members.
- **Exclusive artist content**: early listening sessions, live recordings, behind-the-scenes video, and fan-club style updates.
- **Licensed creative tools**: remix, mash-up, and practice tools built under the October 2025 label partnership, with artist opt-in.
- **Collector perks**: first access to vinyl, merchandise, and limited editions through existing merchandise integrations.
- **Fan recognition**: verified "top fan" status within an artist's community and in Wrapped.

**Why it is attractive.** It applies price discrimination by self-selection: only those who value the extras pay for them, so the base price can stay competitive (Froeb, 2023). It builds on the one resource that passes the VRIO test, knowledge of who each artist's fans are. It also gives labels and artists a new revenue stream rather than a larger slice of the same one.

**Why it is risky.** It needs licensing agreements before launch, which have already delayed the concept once. The perks must feel genuinely new; if they appear to take away features from regular Premium, the product will create a backlash.

*Table 7.4. Option B assumptions*

| Assumption | 2027 | 2028 | 2029 | 2030 | 2031 | Basis |
|---|---|---|---|---|---|---|
| Share of subscribers in launch markets | 35% | 60% | 75% | 85% | 90% | Phased rollout (Chapter 10) |
| Attach rate among eligible subscribers | 4% | 8% | 11% | 13% | 14% | Below Tencent SVIP (~16% after 3 years) and Goldman's 20% superfan share |
| Average add-on price | €4.99 / month | | | | | US $5.99; lower elsewhere |
| Rights-holder share + delivery cost | 60% of add-on revenue | | | | | ~50% to rights holders, ~10% for perks and delivery |
| Fixed cost | €180M | €110M | €110M | €110M | €110M | Build, marketing, partner operations |
| Retention gain | Add-on users' annual churn falls by 11 points | | | | | Engaged users churn about half as often |

## Option C: Ad-led growth

**What it is.** Invest about €150 million a year in advertising technology, video ad formats, measurement, and sales to raise ad-revenue growth by 6 percentage points a year above the base case.

**Why it is attractive.** Ad-supported users are the majority (494 million) and are growing fastest. Better monetization would also support the free tier, which acts as the entry point for most future subscribers.

**Why it is risky.** Ad gross margins are low (19.1% in Q2 2026) because royalties still apply to ad-supported listening. Spotify competes for ad budgets against Google, Meta, and Amazon, which have more data and larger sales forces.

*Table 7.5. Option C assumptions*

| Assumption | Value | Range tested |
|---|---|---|
| Extra ad-revenue growth per year | +6 points | 0 to +10 points |
| Variable cost on extra ad revenue | 70% | 65% to 78% |
| Annual investment | €150M | €120M to €200M |

## Option D: Platform verticals

**What it is.** Expand paid add-ons outside music, including more audiobook hours, video courses and learning content, and premium video podcasts, building on Audiobooks+ and the Q2 2026 announcement of new tier options (Spotify Technology S.A., 2026b).

**Why it is attractive.** Non-music content carries lower royalty rates, so it can raise gross margin. It also widens Spotify's role from music app to general audio-and-video platform.

**Why it is risky.** It requires large content and technology spending, puts Spotify into direct competition with Audible, YouTube, and Netflix, and does not use its core advantage in music.

*Table 7.6. Option D assumptions*

| Assumption | Value | Range tested |
|---|---|---|
| Incremental revenue in 2027 | €250M | €150M to €350M |
| Annual revenue growth | 40% | 20% to 60% |
| Variable cost (publisher and creator share) | 50% | 45% to 60% |
| Annual fixed content and technology cost | €220M | €180M to €280M |

## Options considered and rejected

Two other ideas were considered and rejected before modeling:

- **Cutting royalty rates through confrontation with labels.** The five-forces analysis shows that suppliers hold the stronger alternatives. Spotify's attempts to change royalty terms unilaterally, such as the 2024 audiobook bundle that reduced certain US songwriter payments, triggered lawsuits and reputational damage.
- **Further deep cost cuts.** Research and development is already at a ten-year low as a share of revenue. A further cut would save money in the short run but weaken the personalization that keeps users loyal.

\newpage
# Financial Evaluation

This chapter puts a value on each option. It uses capital budgeting from Managerial Accounting, discounted cash flow from Managerial Finance, expected-value reasoning from Managerial Economics, and simulation and sensitivity analysis from Business Analytics.

## Method

For each option, the model calculates the *incremental* revenue and operating income compared with the base case for each year from 2027 to 2031. Incremental operating income is taxed at 21% and discounted to 2026 at Spotify's estimated cost of capital of 9.5%. That rate reflects a risk-free rate of about 4.2%, a beta of about 1.2, and an equity risk premium of 4.5%, with no meaningful debt. The result is the net present value (NPV) of each option. Following Brewer et al. (2025), only cash flows that differ between alternatives are counted; costs that occur under every option, such as the existing Premium product, are ignored.

The five-year horizon deliberately excludes any value after 2031. This is conservative and treats all options equally, but it penalizes options that are still growing in 2031. A second view that includes a terminal value is shown later in the chapter.

## Incremental profit by option

*Table 8.1. Incremental revenue and operating income versus the base case (€ millions)*

| Option | | 2027 | 2028 | 2029 | 2030 | 2031 | 5-year total |
|---|---|---|---|---|---|---|---|
| A. Price-led | Revenue | 1,136 | 1,246 | 2,263 | 2,453 | 2,647 | 9,745 |
| | Operating income | 383 | 421 | 777 | 844 | 911 | 3,336 |
| B. Superfan add-on | Revenue | 272 | 991 | 1,802 | 2,540 | 3,034 | 8,639 |
| | Operating income | −61 | 326 | 684 | 1,013 | 1,235 | 3,197 |
| C. Ad-led | Revenue | 115 | 247 | 398 | 568 | 761 | 2,089 |
| | Operating income | −115 | −76 | −31 | 20 | 78 | −123 |
| D. Platform verticals | Revenue | 250 | 350 | 490 | 686 | 960 | 2,736 |
| | Operating income | −95 | −45 | 25 | 123 | 260 | 268 |

*Source: author's model.*

![Figure 8.1. Incremental operating income by option, 2027–2031](../figures/fig17_option_profit_paths.png)

The shapes of the four profit paths tell different stories (Figure 8.1). **Option A** delivers profit immediately but levels off: after the second increase in 2029, there is nothing left to add except the base-case drift, and the subscriber losses compound. By 2031, the price-led path has about 24 million fewer subscribers than the base case, 6% of the base. **Option B** starts with a small loss in its launch year, crosses into profit in 2028, and overtakes Option A in 2030. In 2031 it is still growing by more than €200 million a year. **Options C and D** take years to turn positive under realistic assumptions.

*Table 8.2. Summary of financial results*

| | A. Price-led | B. Superfan add-on | C. Ad-led | D. Platform verticals |
|---|---|---|---|---|
| NPV 2027–2031 (base case) | €1,942M | €1,759M | −€101M | €115M |
| Incremental operating income in 2029 | €777M | €684M | −€31M | €25M |
| Incremental operating income in 2031 | €911M | €1,235M | €78M | €260M |
| Year cumulative profit turns positive | 2027 | 2028 | Not by 2031 | 2030 |
| NPV including terminal value (2% growth after 2031) | €8.2B | €10.2B | €0.4B | €1.9B |
| Subscribers lost vs base by 2031 | 24M | None (retention gain) | None | None |

*Source: author's model.*

On the five-year view, Option A has the highest NPV, about €180 million ahead of Option B. On the longer view, which assumes each option's 2031 profit continues, Option B is worth about €2 billion more. The choice between A and B therefore depends on how much weight one places on value beyond 2031, and on how confident one is in the assumptions behind each option. The next two sections test that confidence.

## Monte Carlo simulation

A single NPV hides uncertainty. Froeb (2023) argues that decisions under uncertainty should be judged by their expected value and the range of outcomes, not by a single "best guess." In the BVB case from my Economics coursework, a project with a higher projected profit lost to one with a higher expected profit once the probabilities of success were included. I applied the same logic with a Monte Carlo simulation: for each option, the model was run 10,000 times, drawing each uncertain input from a triangular distribution (minimum, most likely, maximum) shown in Chapter 7 and Appendix B.

*Table 8.3. Monte Carlo results, 10,000 runs per option (NPV, € millions)*

| | A. Price-led | B. Superfan add-on | C. Ad-led | D. Platform verticals |
|---|---|---|---|---|
| Mean | 1,468 | 1,496 | −170 | 75 |
| 5th percentile (bad case) | 782 | 661 | −397 | −208 |
| Median | 1,488 | 1,489 | −168 | 62 |
| 95th percentile (good case) | 2,095 | 2,379 | 54 | 402 |
| Standard deviation | 397 | 524 | 136 | 187 |
| Probability NPV > 0 | 100% | 100% | 11% | 63% |

*Source: author's model, random seed 2026.*

![Figure 8.2. Monte Carlo NPV by option](../figures/fig16_option_npv.png)

![Figure 8.3. Distribution of simulated NPVs](../figures/fig18_monte_carlo.png)

Three findings stand out.

1. **Once uncertainty is included, A and B are effectively tied.** Option A's mean NPV falls from €1,942 million to €1,468 million because the elasticity risk is lopsided: a second price increase can do much more harm than good, but it cannot do much more good than expected. Option B's mean (€1,496 million) is slightly higher. In a direct comparison of the simulated outcomes, B beats A 51% of the time.
2. **B has more upside and a slightly worse bad case.** B's range is wider, mainly because adoption is genuinely uncertain. But even its 5th-percentile outcome (€661 million) is solidly positive.
3. **C fails and D is marginal.** The ad-led option loses money in 89% of simulations: the extra revenue carries a 70% variable cost and cannot cover a €150 million annual investment. The platform-verticals option has a 63% chance of positive value over five years, a reasonable pilot but not a lead strategy.

## Sensitivity: what drives the superfan add-on's value?

A tornado chart shows how much the NPV changes when each input moves from a pessimistic to an optimistic value, holding the others constant (Figure 8.4).

![Figure 8.4. Sensitivity of Option B's NPV to key inputs](../figures/fig19_tornado.png)

**Adoption dominates.** If the attach rate is half of plan, NPV falls to €687 million; if it is 50% higher, NPV rises to €2.83 billion. Price and the rights-holder share matter about half as much, and fixed cost and the discount rate matter little. This tells management where to spend its effort before launch: on getting adoption right through research, perk design, and testing, and on negotiating a rights-holder share near 50%.

**Break-even adoption.** Solving for the attach rate at which NPV equals zero gives **18% of plan**. In 2029, that is about 2% of eligible subscribers, or roughly 5 million people. For comparison, Tencent Music's SVIP reached about 16% of its paying users within three years, and Luminate estimates that 20% of US listeners are superfans. The add-on would have to fail badly to destroy value.

## Adoption path

![Figure 8.5. Superfan add-on adoption path](../figures/fig25_superfan_adoption.png)

Under the base assumptions, the add-on reaches about 30 million subscribers in 2029 (8.2% of Premium subscribers) and 51 million in 2031 (12.6%). Both are below Tencent's benchmark and well below the share of listeners who already qualify as superfans. Diffusion theory supports a gradual curve: the first adopters will be the most engaged fans, who also influence others (Rogers, 2003). In my Marketing coursework I found that products whose benefits are private and slow to appear struggle with "observability"; the add-on avoids that problem because its main benefit, getting a concert ticket, is visible and shareable.

## Effect on Spotify's overall profit

![Figure 8.6. Operating income under the base case, price-led path, and recommended path](../figures/fig21_plan_paths.png)

*Table 8.4. Company-level operating results by path*

| | 2026E | 2027E | 2028E | 2029E | 2030E | 2031E |
|---|---|---|---|---|---|---|
| Base case: operating income (€M) | 2,798 | 3,272 | 3,782 | 4,331 | 4,925 | 5,564 |
| Base case: operating margin | 14.4% | 15.3% | 16.2% | 17.1% | 18.0% | 18.9% |
| Price-led (A): operating income | 2,798 | 3,654 | 4,203 | 5,108 | 5,769 | 6,475 |
| Price-led (A): operating margin | 14.4% | 16.2% | 17.1% | 18.5% | 19.3% | 20.2% |
| Superfan add-on (B): operating income | 2,798 | 3,211 | 4,108 | 5,015 | 5,938 | 6,799 |
| Superfan add-on (B): operating margin | 14.4% | 14.8% | 16.9% | 18.5% | 19.9% | 20.9% |

*Source: author's model.*

The recommended path costs about 0.5 points of operating margin in its launch year, 2027, matches the price-led path in 2029 at 18.5%, and finishes 2031 at 20.9%, compared with 20.2% for price-led and 18.9% for the base case.

## Valuation cross-check: what does the market already expect?

A strategy should be judged against the expectations already built into the share price. A discounted cash flow (DCF) valuation helps here. Starting from twelve-month free cash flow of €3.3 billion, I assumed free cash flow grows 16%, 14%, 12%, 10%, and 8% over the next five years, then 3% a year forever, discounted at 9.5%. Adding €9.4 billion of cash and short-term investments gives an equity value of about **€86 billion, or US$99 billion**, about 5% below Spotify's market value of US$105 billion in late September 2026 (Simply Wall St, 2026).

![Figure 8.7. DCF equity value under different discount and growth rates](../figures/fig22_dcf_sensitivity.png)

The sensitivity grid (Figure 8.7) shows that the valuation ranges from US$80 billion to US$135 billion depending on the discount rate and long-term growth. More useful is a *reverse* DCF: solving for the constant growth rate that would justify today's price. **The market price implies free cash flow growth of about 13.7% a year for five years.** That is close to what the base case already delivers: base-case operating income grows about 16% a year from 2026 to 2029. In other words, investors are already paying for the base case. The base case alone leaves no margin for error, and a credible new profit engine is what would make the current valuation safe. Note also that about 76% of the DCF value comes from the years after 2031, which is another reason to give weight to an option that is still growing at the end of the forecast.

## Conclusion of the financial evaluation

On money alone, Options A and B are close. A wins the five-year spreadsheet narrowly; B wins once uncertainty is included and wins clearly on value beyond 2031. C should not be pursued as a major investment, and D is a reasonable small pilot. Because the financial results do not separate A and B decisively, the choice depends on the non-financial criteria, which are evaluated in the next chapter.

\newpage
# The Decision

## Weighted decision matrix

A weighted decision matrix makes trade-offs explicit. Each option is scored from 1 (poor) to 5 (strong) on the six criteria set in Chapter 1, and each score is multiplied by the criterion's weight. The financial score is calculated directly from the Monte Carlo mean NPV, scaled so that the best option scores 5 and the worst scores 1. The other scores are my judgments, explained below so that a reader can disagree with a specific score rather than with the whole result.

![Figure 9.1. Weighted decision matrix](../figures/fig20_decision_matrix.png)

*Table 9.1. Scores and weighted totals*

| Criterion | Weight | A. Price-led | B. Superfan add-on | C. Ad-led | D. Platform verticals |
|---|---|---|---|---|---|
| Financial value (risk-adjusted NPV) | 25% | 4.9 | 5.0 | 1.0 | 1.6 |
| Margin quality and durability | 15% | 2 | 4 | 3 | 4 |
| Listener trust and price fairness | 15% | 1 | 4 | 4 | 4 |
| Artist and rights-holder alignment | 15% | 3 | 5 | 2 | 3 |
| Execution risk (5 = lowest risk) | 10% | 5 | 3 | 2 | 2 |
| Competitive differentiation | 20% | 1 | 5 | 3 | 4 |
| **Weighted score** | **100%** | **2.83** | **4.50** | **2.40** | **3.05** |

**Margin quality.** Price-led profit is real but finite; it cannot be repeated indefinitely, and each round raises the risk of the next (2). The add-on creates a new, recurring revenue stream with a 40% contribution margin, higher than the 35% on base Premium revenue (4). Advertising has low margins (3). Non-music content carries lower royalties and could lift gross margin over time (4).

**Listener trust.** Two extra increases on top of the base drift would take the US price toward $15, while competitors sit at $10.99. This directly attacks the perceived fairness that Li et al. (2025) identify as a key driver of satisfaction (1). The add-on is optional, so no one pays more unless they choose to; it scores 4 rather than 5 because a badly designed bundle could look like features taken away from regular Premium. C and D do not change what existing customers pay (4 each).

**Artist and rights-holder alignment.** Labels receive their percentage of any price increase, so they tolerate A (3). The add-on creates a new pool of money tied to specific artists and their fans, which is exactly what labels have publicly asked for as "Streaming 2.0," and it gives artists a reason to promote Spotify (5). More advertising increases ad-supported listening, which pays artists less per stream (2). Verticals are neutral for music rights holders (3).

**Execution risk.** A price increase is a decision, not a project (5). The add-on requires licensing, partnerships, and new features (3). C and D require new capabilities in markets where Spotify is not the leader (2 each).

**Differentiation.** Rivals can raise their prices too, or simply choose not to, which makes Spotify's increase a competitive opening for them (1). The add-on is built on fan-identification data that rivals cannot copy (5). Ad technology is a race against Google, Meta, and Amazon (3). Verticals widen the product but face strong specialists (4).

**Robustness of the result.** The add-on remains the highest-scoring option under any reasonable reweighting. Even if financial value were weighted at 50% and all other criteria scaled down proportionally, B would score 4.67 and A 3.52. For A to win, a decision-maker would have to give listener trust, artist alignment, and differentiation almost no weight at all.

## Game theory: how will rivals respond?

Froeb (2023) shows that when competitors' choices depend on each other, the right question is not "what is best for us?" but "what is best for us given how they will respond?" Consider the price-led option as a game between Spotify and Apple Music (or YouTube Music).

*Table 9.2. Simplified pricing game (illustrative payoffs to Spotify, Apple)*

| | Apple raises price | Apple holds at $10.99 |
|---|---|---|
| **Spotify raises price** | Both earn more (moderate gain, moderate gain) | Spotify loses switchers; Apple gains share (small gain, large gain) |
| **Spotify holds** | Spotify gains share (large gain, small gain) | Status quo (baseline, baseline) |

For Apple and YouTube, music supports a larger business, iPhone loyalty or YouTube Premium, so they can rationally hold their prices and let Spotify's price premium widen. Apple held its individual price at $10.99 through Spotify's 2024 and 2026 increases. The more Spotify relies on price, the more it hands its rivals a simple marketing message.

The superfan add-on changes the game rather than playing it harder, which Froeb (2023) recommends as the best response to a prisoner's dilemma. It is a differentiation move. If rivals respond with their own superfan tiers, they need the same fan data and the same label agreements, and Spotify will have a head start of a year or more. This is the same logic as the Best Buy price-matching example in my Economics coursework: the smartest move is one that removes a rival's incentive to compete on price.

## Bargaining: what labels will want

The add-on's biggest risk is licensing. Bargaining power comes from each side's alternatives (Froeb, 2023). In a negotiation over the add-on:

- **Spotify's alternative** is to keep selling Premium without an add-on, an acceptable but limited outcome.
- **Labels' alternative** is to wait for Apple, YouTube, or their own direct-to-fan platforms to build a superfan product. But none of those has Spotify's reach, and labels have said publicly that they want streaming services to monetize superfans.

Both sides gain from agreement, which means there is a deal to be made. The question is how to split the gains. My model assumes rights holders receive about 50% of add-on revenue, somewhat less than their roughly two-thirds share of Premium revenue, because some perks (Spotify's ticket allocation, fan recognition, software tools) are created by Spotify, not by the labels. The sensitivity analysis shows that even at a 60% rights-holder share (70% total variable cost including delivery), the add-on's NPV remains €1.27 billion. Spotify can afford to be generous: a share that makes labels enthusiastic partners is worth more than a few points of margin.

## Is this fair price discrimination?

Charging different customers different prices can feel unfair. Froeb (2023) notes that price discrimination tends to work only while customers do not notice it, because customers who learn they are paying more feel cheated. The add-on avoids this problem because it is *versioning*, not hidden discrimination: every customer sees the same menu and chooses openly. No one pays more for what they already have. The design principles in Chapter 10 make this explicit, including a rule that no current Premium feature moves behind the add-on.

## Recommendation

> **Spotify should lead its 2027–2031 growth plan with an optional superfan add-on, launched through a US and UK pilot in mid-2027 and rolled out globally by the end of 2028.**

Supporting decisions:

1. **Option A (price): moderate, do not accelerate.** Keep base-price increases at roughly inflation, already in the base case, and pause extra increases until the add-on is established. Revisit in 2029 using the price-fairness KPI in Chapter 12.
2. **Option C (advertising): fix within the existing budget.** Prioritize measurement, video ad formats, and sales execution on the Spotify Ad Exchange, but do not commit an extra €150 million a year until ad pricing recovers.
3. **Option D (verticals): run as a pilot.** Continue to expand Audiobooks+ tiers where they are already profitable and gate further investment on results.

**Why not do A and B together?** Because they compete for the same customers. Superfans are among the most engaged Premium subscribers. Raising their base price to about $15 and then asking them to pay another $6 would put the combined price above $20 and invite exactly the backlash that would reduce adoption of the add-on. Sequencing matters: build the new value first and then reconsider price.

**What would change this recommendation?** I would switch to a price-led plan if (a) licensing negotiations fail by the first stage gate in mid-2027, or (b) pilot attach rates come in below 2% of eligible subscribers, the break-even level. Both are tested before any large commitment, which is the purpose of the stage gates in the next chapter.

\newpage
# Implementation Plan

A good strategy that is badly executed is worth less than an average strategy that is executed well. This chapter turns the recommendation into a project, using the project-management tools from Project Risk & Quality Management and the change-management lessons from Management Consulting.

## Project charter

*Table 10.1. Project charter: Spotify Encore*

| Element | Definition |
|---|---|
| **Objective** | Launch an optional superfan add-on that reaches 8% of Premium subscribers and adds €680 million or more of annual operating income by 2029, without increasing Premium churn |
| **Scope (in)** | Add-on product and pricing; label, publisher, and live-event licensing; perks (tickets, content, tools, collectibles, recognition); pilot and phased global rollout; KPI dashboard |
| **Scope (out)** | Changes to the base Premium price beyond the planned inflation drift; changes to the free tier; new hardware |
| **Deliverables** | Willingness-to-pay study; signed licenses; perk partner agreements; AI-remix guardrails; pilot results; launch in 6, then 26, then all Premium markets |
| **Budget** | €180M in 2027 (build €70M, marketing €60M, partner operations €30M, research and pilot €20M); €110M a year thereafter |
| **Timeline** | October 2026 to December 2028 (Figure 10.1) |
| **Sponsor** | Co-CEO, Business (Alex Norström) |
| **Accountable owner** | General Manager, Spotify Encore (new role reporting to the sponsor) |
| **Success criteria** | Stage-gate targets met (Table 10.3); Premium churn unchanged; positive artist sentiment in partner surveys |

PMI (2017) defines a project as "a temporary endeavor undertaken to create a unique product, service, or result." The launch is a project, but the add-on itself becomes an ongoing product. The charter therefore ends at global availability, after which the General Manager runs Encore as a business line with its own profit and loss.

## Product design principles

The analysis in earlier chapters leads to five design rules. Each rule addresses a specific risk.

1. **Nothing is taken away.** No feature currently in Premium moves to the add-on. *(Addresses: perceived fairness, R3.)*
2. **Real access, not just content.** At least one perk must have value outside the app, such as a ticket, an event, or a physical item. *(Addresses: low attach rate, R2; observability.)*
3. **Artists opt in and share.** Every artist-specific perk requires the artist's consent, and add-on revenue is shared with rights holders and artists through a published model. *(Addresses: label terms, R1; artist backlash, R4, R7.)*
4. **Fans are verified as human.** Ticket perks go only to accounts that pass bot and resale checks, building on the controls in Reserved. *(Addresses: abuse, R6.)*
5. **One clear price, easy to cancel.** One add-on price per market, shown in full before purchase, and cancellable in two taps. *(Addresses: regulation, R8.)*

## Pricing architecture

*Table 10.2. Proposed add-on pricing*

| Market group | Example markets | Add-on price | Basis |
|---|---|---|---|
| Tier 1 | US, UK, Canada, Australia, Nordics | US$5.99 / £4.99 / equivalent | Reported Music Pro price point; about 46% of the US Individual price |
| Tier 2 | Germany, France, Japan, South Korea | €4.99 equivalent | Similar income, local pricing |
| Tier 3 | Brazil, Mexico, Southeast Asia | €1.99–2.99 equivalent | Local purchasing power; matches Tencent's model of a premium tier at a multiple of a low base |
| Launch offer | All markets | First month free for Premium members of 12+ months | Rewards loyalty, drives trial |

The global average price in the model (€4.99) reflects a mix weighted toward Tier 1 markets in the early years. The pilot will test three US price points ($4.99, $5.99, $6.99) before the final price is set.

## Rollout and timeline

The rollout follows a staged approach so that the largest commitments are made only after the riskiest assumptions are tested.

![Figure 10.1. Implementation roadmap, Q4 2026 to Q1 2029](../figures/fig24_roadmap.png)

- **Q4 2026 – Q1 2027: Discover.** Willingness-to-pay research and conjoint testing of perk bundles; open licensing talks with Universal, Sony, Warner, Merlin, and major publishers; extend the Live Nation agreement behind Reserved.
- **Q1 – Q2 2027: Build.** Build the add-on, the perk catalog, and fan-verification and AI-remix guardrails; sign artist launch partners across genres, with particular weight on K-pop, Latin, and pop, where superfan density is highest.
- **Q3 2027: Pilot.** Randomized test with US and UK cohorts (design in Chapter 12).
- **Q4 2027: Phase 1 launch** in six markets: US, UK, Canada, Australia, Sweden, and Germany.
- **Q2 2028: Phase 2** adds 20 markets, including Japan, South Korea, Brazil, and Mexico.
- **Q4 2028: Phase 3** offers global availability in all Premium markets.

## Stage gates

Each phase ends with a go/no-go review. A stage gate is valuable only if its criteria are set in advance and the team is prepared to stop.

*Table 10.3. Stage-gate criteria*

| Gate | Date | Go if… | Otherwise |
|---|---|---|---|
| G1: Licensing | End Q2 2027 | Agreements with at least two majors and Merlin covering ≥70% of US streams; rights-holder share ≤55% | Delay pilot; if still unsigned by Q4 2027, switch to price-led plan |
| G2: Build complete | End Q2 2027 | Perk catalog live for ≥200 artists; bot-detection false-positive rate <1% | Delay pilot by one quarter |
| G3: Pilot | End Q3 2027 | Attach rate ≥3% of eligible pilot users; add-on monthly churn ≤2%; no rise in base Premium churn | Redesign bundle and re-test; stop if attach rate <2% (break-even) |
| G4: Phase 2 | End Q1 2028 | Phase 1 attach rate ≥5% after 6 months; contribution margin ≥35% | Hold at Phase 1 markets; fix before expanding |
| G5: Global | End Q3 2028 | Phase 2 KPIs on plan; artist partner satisfaction ≥70% | Expand selectively |

## Roles and responsibilities (RACI)

A co-CEO structure makes clear decision rights especially important. Table 10.4 assigns who is Responsible, Accountable, Consulted, and Informed for each major activity.

*Table 10.4. RACI chart*

| Activity | Co-CEO (Business) | Co-CEO (Product) | GM, Encore | Music Partnerships | Product & Engineering | Marketing | Finance | Legal & Trust | Labels & Artists |
|---|---|---|---|---|---|---|---|---|---|
| Approve strategy and budget | A | C | R | C | C | I | C | I | I |
| Licensing and revenue share | A | I | C | R | I | I | C | C | C |
| Perk partnerships (tickets, merch) | I | I | A | R | C | C | C | C | C |
| Build product and guardrails | I | A | C | I | R | I | I | C | I |
| Pricing and pilot design | I | I | A | C | C | C | R | C | I |
| Launch communications | I | I | A | C | I | R | I | C | C |
| Stage-gate decisions | A | A | R | C | C | C | C | C | I |
| KPI reporting | I | I | A | I | C | C | R | I | I |

*R = Responsible, A = Accountable, C = Consulted, I = Informed.*

## Change management and communication

Newton (2019) argues that communication is the main tool of a consultant, because recommendations are implemented by people who must be persuaded. Different stakeholders need different messages, delivered in the right order:

1. **Labels and publishers (first).** The message is "a new pool of money, tied to the artists you represent." Present the model, the revenue-share proposal, and the guardrails before any public signal.
2. **Artists and managers.** The message is "tools to reach and reward your most loyal fans, with your consent." Recruit launch partners across genres and invite feedback on perks.
3. **Employees.** Explain why the company is building a new tier instead of raising prices again, and how success will be measured.
4. **Listeners.** The message is "more for the fans who want more; nothing changes for everyone else." Lead with the ticket benefit, which is easy to understand and to share.
5. **Investors.** Present the add-on at a capital markets day with the KPI framework and stage gates, so expectations are set on adoption metrics rather than on a single revenue number.

The most common reason new subscription tiers fail is not price but confusion about what customers get. The communications plan therefore uses one simple promise, *closer to the artists you love*, rather than a long list of features.

\newpage
# Risk and Quality Management

## Approach

Edwards et al. (2024) make a point that changed how I approach risk: risk exists only in relation to objectives, and most risk management fails before a single risk is named, because the organization skipped the work of setting context. The context here is the objective in the project charter: reach 8% attach and €680 million of incremental operating income by 2029 *without increasing Premium churn*. Every risk below is defined as an uncertain event that would threaten that objective, written as cause → event → consequence so that the response targets the cause, not just the symptom.

The process follows the ISO 31000 cycle used in my coursework: establish context, identify, analyze, evaluate, respond, monitor, and capture lessons.

## Risk register

*Table 11.1. Risk register for the superfan add-on (L = likelihood, I = impact, each 1–5; score = L × I)*

| ID | Risk (cause → event → consequence) | L | I | Score | Response | Owner | Residual |
|---|---|---|---|---|---|---|---|
| R1 | Labels seek a larger share → licensing delayed → launch slips and costs rise | 4 | 5 | **20** | *Mitigate:* open talks in Q4 2026; offer ~50% revenue share; sign Merlin and one major first to create momentum | Music Partnerships | 12 |
| R2 | Perks seen as weak → attach rate below 2% → NPV turns negative | 3 | 5 | **15** | *Mitigate:* conjoint research; real-world perks (tickets) at launch; pilot gate G3 | GM, Encore | 8 |
| R3 | Bundle appears to remove Premium features → backlash and churn | 3 | 4 | **12** | *Avoid:* design rule 1 (nothing taken away); public feature guarantee | Product | 4 |
| R4 | AI remix tools used without consent → artist backlash, legal claims | 3 | 4 | **12** | *Avoid/mitigate:* artist opt-in only; licensed models from the Oct 2025 partnership; takedown process | Legal & Trust | 6 |
| R5 | Apple or YouTube launch cheaper superfan perks → slower adoption | 4 | 3 | **12** | *Mitigate:* exclusive artist launch partners; speed to market; data-based fan verification rivals lack | GM, Encore | 8 |
| R6 | Bots and resellers target ticket perks → genuine fans miss out → reputational damage | 3 | 3 | 9 | *Mitigate:* human verification, non-transferable tickets, Ticketmaster controls | Legal & Trust | 4 |
| R7 | Few artists participate → thin perk catalog | 3 | 3 | 9 | *Mitigate:* revenue share to artists; simple self-service tools; label marketing support | Music Partnerships | 6 |
| R8 | Regulators challenge tiered pricing or auto-renewal → fines, redesign | 2 | 3 | 6 | *Avoid:* design rule 5; legal review in each market | Legal & Trust | 3 |
| R9 | Base subscribers downgrade from Family/Duo to save money for the add-on | 2 | 3 | 6 | *Accept and monitor:* track plan mix monthly | Finance | 6 |
| R10 | Perk delivery and AI compute cost more than planned | 2 | 2 | 4 | *Mitigate:* cost caps in partner contracts; usage limits on AI tools | Product | 3 |
| R11 | Currency weakness and recession reduce willingness to pay | 3 | 2 | 6 | *Accept:* local pricing tiers; price reviews at each gate | Finance | 6 |

![Figure 11.1. Risk heat map (inherent risk, before responses)](../figures/fig23_risk_heatmap.png)

The heat map shows that the two most serious risks, licensing (R1) and adoption (R2), are both tested early: R1 at gate G1 and R2 at gate G3. This is deliberate. The project is designed so that the most uncertain assumptions are resolved before most of the money is spent. By the end of the pilot, Spotify will have committed about €100 million of the €180 million first-year budget, a small fraction of the add-on's expected value, to find out whether the option is real.

## The second hat: risks for partners

Edwards et al. (2024) describe a "two-hat" problem: each party in a project carries its own risks, which are not the same as the project's risks. Labels worry that an add-on could slow growth of their main Premium royalties. Live Nation worries about ticket allocation fairness. Artists worry about losing control of their image or voice. Treating these as Spotify's problems too, rather than as negotiating positions, is the fastest way to reach agreement. The licensing proposal should therefore include a joint risk review and shared KPIs, such as artist participation and fan satisfaction, visible to partners.

## Quality management

Quality for a digital product means meeting customers' expectations every time. For the add-on, five critical-to-quality (CTQ) measures matter most:

*Table 11.2. Critical-to-quality measures and targets*

| CTQ measure | Why it matters | Target | Control method |
|---|---|---|---|
| Ticket perks delivered to verified humans | Fairness is the core promise | ≥99.5% of allocations to verified accounts | Bot-detection audit sample each sale |
| Perk catalog freshness | Value must feel ongoing | ≥1 new perk per enrolled artist per month | Weekly content calendar review |
| Licensed and consented AI outputs | Legal and artist trust | 100% of remix tools on licensed models with opt-in | Pre-release compliance checklist |
| App reliability for add-on features | A failed presale is a broken promise | ≥99.9% uptime during presale windows | Load tests before each major on-sale |
| Revenue-share accuracy | Partner trust | 100% of statements reconciled monthly | Automated reconciliation with exceptions report |

During the pilot and rollout, weekly attach and churn rates should be tracked on control charts (p-charts). A control chart distinguishes normal week-to-week noise from a real change: if a weekly attach rate falls outside its control limits, the team investigates the cause, for example a broken purchase flow, rather than reacting to random variation. The cycle follows Plan-Do-Check-Act: each phase plans changes, tests them in a subset of markets, checks the KPIs against the control limits, and adopts what works.

## Capturing lessons

The final stage of the risk cycle, often skipped, is capturing what was learned (Edwards et al., 2024). After each stage gate, the team should record which assumptions held, which failed, and how the model should change. Because the financial model in this project is published as code and as a spreadsheet, those lessons can be fed directly back into updated forecasts, so the next decision starts from better evidence than this one.

\newpage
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
# Stakeholders, Ethics, and Sustainability

Carroll and Brown (2023) describe the stakeholder approach as a shift from asking "what do our shareholders want?" to asking "who is affected by our decisions, and what do we owe them?" A platform like Spotify has an unusually wide set of stakeholders, and the success of the recommendation depends on several of them actively supporting it.

## Stakeholder map

*Table 13.1. Stakeholder analysis for the superfan add-on*

| Stakeholder | Main interests | Power over outcome | Likely position | Engagement strategy |
|---|---|---|---|---|
| Record labels (UMG, Sony, Warner) | New revenue; control of catalog; "Streaming 2.0" | Very high (can block) | Supportive if share is fair | Negotiate early; shared KPIs; joint launch partners |
| Independent labels and distributors (Merlin, Believe) | Equal access to new revenue | High | Supportive if included from day one | Sign alongside majors; same terms |
| Artists and songwriters | Fair pay, control of image and voice, connection with fans | Moderate (influence public opinion) | Mixed: positive for perks, wary of AI | Opt-in perks; transparent revenue share; artist advisory group |
| Superfan listeners | Access, recognition, fairness in ticketing | Moderate (adoption) | Positive if perks are real | Lead with tickets; verify humans |
| Standard Premium listeners | Stable price, no features removed | High (churn) | Neutral if nothing changes for them | Feature guarantee; clear messaging |
| Live Nation / Ticketmaster | Ticket demand, fairness reputation | High for ticket perks | Supportive (existing partner) | Extend the Reserved agreement |
| Employees | Clear direction after leadership change | Moderate | Supportive if well explained | Internal launch; clear ownership |
| Shareholders | Profit growth that justifies the valuation | High | Supportive if stage gates are credible | Capital markets day; adoption KPIs |
| Regulators (EU, US FTC, others) | Transparent pricing, data protection, competition | Moderate | Watchful | Design rules 4 and 5; proactive disclosure |

The map shows that the add-on can only succeed with the active support of labels and artists. This is the main reason it scores highly on rights-holder alignment and is also the main source of execution risk.

## Corporate social responsibility

Carroll's pyramid of corporate social responsibility describes four layers of responsibility: economic (be profitable), legal (obey the law), ethical (do what is right beyond the law), and philanthropic (be a good corporate citizen) (Carroll & Brown, 2023). Applying it to the decision:

- **Economic.** All four options aim to increase profit. The add-on does so while increasing total payments into the music ecosystem, rather than merely redistributing existing payments.
- **Legal.** The add-on must be fully licensed before launch, which is the lesson of the 2024 audiobook-bundle dispute over songwriter royalties.
- **Ethical.** Three ethical questions deserve explicit answers. *Is it fair to charge some fans more?* Yes, if the choice is voluntary, transparent, and nothing is taken away from others. *Is it fair to use listening data to decide who gets tickets?* Only if users are told how the data are used and can opt out. *Is it right to offer AI creative tools?* Only with artist consent and payment, consistent with the principles Spotify announced with the labels in 2025.
- **Philanthropic.** A modest share of add-on revenue could fund grants for emerging artists or music education. As someone who works in music education, I see real value in this. It would not change the financial case, but it would strengthen Spotify's relationship with the next generation of artists and fans.

## Ethics of the alternatives

The ethical comparison reinforces the financial one. Repeated price increases fall on every subscriber, including students and families on tight budgets, and offer them nothing new. Heavier advertising monetizes attention, which in my Marketing work on the MindShift app I argued can conflict with users' interests when a business earns more the longer people stay. The add-on asks only those who want more to pay more, and shares that money with the people who create the music.

## Environmental and governance notes

Streaming's environmental footprint comes mainly from data centers and devices. The add-on adds little to it, but physical perks such as vinyl and merchandise have a material footprint and should prioritize made-to-order production. On governance, the co-CEO structure and the founder's continuing role as Executive Chairman make it important that the add-on has a single accountable owner, published stage-gate criteria, and regular reporting to the board, so that success or failure is visible and decisions are not delayed.

\newpage
# Conclusion and Reflection

## Answer to the key question

The question was which growth lever Spotify should lead with in 2027–2031 to grow operating profit while protecting listener trust and its relationship with artists. The answer is the **superfan add-on**.

The case rests on five findings:

1. **The old levers are fading.** Sixty percent of the 2023–2025 margin improvement came from cost cuts that cannot be repeated, and Spotify is now the most expensive major music service in the US.
2. **Superfans are a large, under-served segment.** About one in five listeners are superfans who already spend heavily on music outside Spotify, and Spotify is the only company that can identify them at scale.
3. **The financial value is comparable to price increases, with more upside.** The add-on's simulated mean NPV (€1.50 billion) matches the price-led option's (€1.47 billion); it overtakes in annual profit by 2030 and is worth about €2 billion more once value after 2031 is included.
4. **It is the only option that builds a lasting advantage.** It turns Spotify's one resource that passes the VRIO test, knowledge of listeners, into revenue, and it makes labels and artists partners rather than opponents.
5. **The main risks can be tested cheaply.** Licensing and adoption are resolved at the first and third stage gates, before most of the investment is made, and the add-on breaks even at just 18% of planned adoption.

## Limitations

This analysis has the limitations of any outside-in study. Spotify's actual churn, elasticity, royalty rates, and margin by market are not public, so the model relies on benchmarks and stated assumptions. The superfan adoption path is projected from Tencent Music and industry surveys, not from Spotify customers. The weights in the decision matrix reflect my judgment. To limit these weaknesses, every assumption is listed in Appendix B and tested with sensitivity analysis, the decision matrix is tested under reweighting, and the recommendation includes an experiment designed to replace the most important assumption with real evidence before money is committed.

## What this project taught me

When I started the MBA, I thought of the courses as separate subjects. This project showed me that they are different lenses on the same decision. Managerial Accounting told me *how much room for error* Spotify had. Economics explained *why* labels hold so much power and *how* to price for customers who value the same product differently. Finance told me *what the market already expects*. Marketing told me *who* the customer really is. Analytics showed me *how confident* I could be. Consulting, risk management, and sustainability showed me that a correct answer is worthless unless the people who must implement it, and the people affected by it, can trust it.

The most important lesson was about honesty with data. The price-led option won the first spreadsheet I built. If I had stopped there, I would have recommended it. It was only by adding uncertainty, looking past the five-year horizon, and asking what each option did to customers and artists that the better answer appeared. I also learned to keep facts and assumptions visibly apart. Readers trust an analysis more when they can see exactly where the judgment calls are.

Finally, this project brought together two parts of my own life. As a musician, I know that the most valuable relationship in music is between an artist and the people who love their work. As an MBA student, I can now see how a business can be designed to strengthen that relationship rather than flatten it into a single monthly price. That is the kind of problem I want to work on in my career: decisions where good analysis serves both the business and the people who make the music.

\newpage
# References {.unnumbered}

Agrawal, A., Gans, J., & Goldfarb, A. (2018). *Prediction machines: The simple economics of artificial intelligence*. Harvard Business Review Press.

Aguiar, L., Reimers, I., & Waldfogel, J. (2024). Platforms and the transformation of the content industries. *Journal of Economics & Management Strategy, 33*(2), 317–326. https://doi.org/10.1111/jems.12519

Aguiar, L., & Waldfogel, J. (2021). Platforms, power, and promotion: Evidence from Spotify playlists. *The Journal of Industrial Economics, 69*(3), 653–691. https://doi.org/10.1111/joie.12263

BGR. (2026). *How much is Apple Music in 2026?* https://www.bgr.com/2265143/how-much-is-apple-music-2026/

Billboard. (2025). *Music streaming superfan tiers: Why Spotify & more don't have them yet.* https://www.billboard.com/pro/music-streaming-superfan-tiers-why-spotify-dont-have/

Brewer, P. C., Garrison, R. H., & Noreen, E. W. (2025). *Introduction to managerial accounting* (10th ed.). McGraw Hill.

Campos Valverde, R., & Kaye, D. B. V. (2026). "A safe, responsible, and profitable ecosystem of music": Analyzing perceptions and implementation of generative AI in the music industry. *New Media & Society*. https://doi.org/10.1177/14614448251411526

Carroll, A. B., & Brown, J. A. (2023). *Business & society: Ethics, sustainability & stakeholder management* (11th ed.). Cengage.

Consequence. (2026). *Spotify hikes US subscription prices, making it most expensive major music streamer.* https://concerts.consequence.net/articles/spotify-price-hike-us-2026

Digiday. (2025). *Spotify's ad exchange grew its programmatic ad base, but buyers want more.* https://digiday.com/media-buying/spotifys-ad-exchange-grew-its-programmatic-ad-base-but-buyers-want-more/

DJ Mag. (2026). *AI-generated music surpasses 50% of daily uploads: Deezer.* https://djmag.com/news/ai-generated-music-surpasses-50-of-daily-uploads-deezer

Edwards, P. J., Vaz Serra, P., & Edwards, M. (2024). *Managing project risks* (2nd ed.). Wiley.

eMarketer. (2026). *Spotify's Q1 results overshadowed by ad struggles and weak guidance.* https://www.emarketer.com/content/spotify-s-q1-results-overshadowed-by-ad-struggles-weak-guidance

Froeb, L. (2023). *Managerial economics: A problem solving approach* (6th ed.). Cengage Learning.

Gupta, S., Lehmann, D. R., & Stuart, J. A. (2004). Valuing customers. *Journal of Marketing Research, 41*(1), 7–18. https://doi.org/10.1509/jmkr.41.1.7.25084

Hracs, B. J., & Webster, J. (2021). From selling songs to engineering experiences: Exploring the competitive strategies of music streaming platforms. *Journal of Cultural Economy, 14*(2), 240–257. https://doi.org/10.1080/17530350.2020.1819374

Iacobucci, D. (2021). *Marketing management* (6th ed.). Cengage Learning.

IFPI. (2026). *Global music report 2026* [as reported by Music Business Worldwide]. https://www.musicbusinessworldwide.com/global-recorded-music-revenues-hit-31-7bn-in-2025-up-6-4-yoy-users-of-paid-music-subscriptions-reach-837m

Interspace Music. (2026). *Amazon Music raises subscription prices in the US and UK.* https://interspacemusic.com/blog/?p=4439

Li, Q., Liu, Y., & Chen, C. (2025). Satisfaction and continuation intention in music streaming services. *Frontiers in Psychology, 16*, Article 1552800. https://doi.org/10.3389/fpsyg.2025.1552800

Luminate. (2026). *2025 year-end music report.* https://luminatedata.com/reports/yearend-music-industry-report-2025

Mezha. (2024). *Spotify demonstrates record-breaking loyalty rates* [Antenna data]. https://mezha.ua/en/2024/06/03/spotify-demonstrates-record-breaking-loyalty-rates-the-service-practically-does-not-lose-users/

MIDiA Research. (2026). *Subscriber market shares.* https://www.midiaresearch.com/subscriber-market-shares

Music Business Worldwide. (2025). *Emerging markets, superfans, and price rises: 7 takeaways from Goldman Sachs' new "Music in the Air" report.* https://www.musicbusinessworldwide.com/emerging-markets-superfans-and-price-rises-7-takeaways-from-goldman-sachs-new-music-in-the-air-report

Music Business Worldwide. (2026). *Tencent Music now has 20m Super VIP subscribers.* https://www.musicbusinessworldwide.com/tencent-music-now-has-20m-super-vip-subscribers/

Music in Africa. (2026). *Spotify reports subscriber growth but ad revenue declines in Q1 2026 results.* https://www.musicinafrica.net/magazine/spotify-reports-subscriber-growth-ad-revenue-declines-q1-2026-results

Newton, R. (2019). *The management consultant: Mastering the art of consultancy* (2nd ed.). Pearson.

PMI. (2017). *A guide to the project management body of knowledge (PMBOK guide)* (6th ed.). Project Management Institute.

PPC Land. (2026). *Spotify hits 761M users as biddable ads top a third of ad revenue.* https://ppc.land/spotify-hits-761m-users-as-biddable-ads-top-a-third-of-ad-revenue/

Rightstech. (2026). *Music streamer Deezer says more than 50% of daily uploads are AI-generated.* https://rightstech.com/2026/07/music-streamer-deezer-says-more-than-50-of-daily-uploads-are-ai-generated/

Rogers, E. M. (2003). *Diffusion of innovations* (5th ed.). Free Press.

RouteNote. (2026). *Is Spotify's super premium tier still coming?* https://routenote.com/blog/is-spotifys-super-premium-tier-still-coming/

Simply Wall St. (2026). *Spotify Technology (NYSE:SPOT).* https://simplywall.st/stocks/us/media/nyse-spot/spotify-technology

SoundGuys. (2026). *Spotify confirms US subscription price hike.* https://www.soundguys.com/spotify-confirms-us-subscription-price-hike-151412/

Spotify. (2025). *Daniel Ek to become Executive Chairman* [Press release]. https://newsroom.spotify.com/2025-09-30/spotify-announcement-daniel-ek-executive-chairman/

Spotify. (2026a). *Loud & Clear 2026.* https://loudandclear.byspotify.com/

Spotify. (2026b). *Reserved by Spotify* [Newsroom]. https://newsroom.spotify.com/tag/reserved/

Spotify Technology S.A. (2026a). *Form 20-F for the fiscal year ended December 31, 2025.* https://www.sec.gov/Archives/edgar/data/1639920/000162828026006874/ck0001639920-20251231.htm

Spotify Technology S.A. (2026b). *Second quarter 2026 financial results* [Form 6-K, Exhibit 99.1]. https://www.sec.gov/Archives/edgar/data/0001639920/000114036126031044/ef20078867_ex99-1.htm

Spotify Technology S.A. (2026c). *First quarter 2026 financial results* [Form 6-K, Exhibit 99.1]. https://www.sec.gov/Archives/edgar/data/0001639920/000114036126017211/ef20071303_ex99-1.htm

U.S. Securities and Exchange Commission. (2026). *Company facts: Spotify Technology S.A. (CIK 0001639920)* [XBRL API]. https://data.sec.gov/api/xbrl/companyfacts/CIK0001639920.json

Variety. (2025). *Spotify partners with Sony, Universal, Warner and more to develop AI music products.* https://au.variety.com/2025/music/global/spotify-partners-sony-universal-warner-develop-ai-products-29053/

# Appendix: Assumptions and Reproducibility {.unnumbered}

All assumptions are listed with their values in `analysis/model.py` (the `ASSUMPTIONS` dictionary) and summarized in Tables 7.1 and 7.3–7.6. Monte Carlo ranges: Option A elasticities triangular(−0.6, −0.25, −0.1) and (−1.4, −0.5, −0.2), variable cost (62%, 65%, 72%); Option B attach-rate scale (0.35, 1.0, 1.5), price (€3.99, €4.99, €5.99), variable cost (55%, 60%, 72%), fixed-cost multiplier (0.8, 1.0, 1.6); Option C extra growth (0, 6%, 10%), variable cost (65%, 70%, 78%), fixed cost (€120M, €150M, €200M); Option D revenue (€150M, €250M, €350M), growth (20%, 40%, 60%), variable cost (45%, 50%, 60%), fixed cost (€180M, €220M, €280M). Random seed 2026.

To reproduce every number and figure: `pip install -r requirements.txt`, then `python analysis/model.py` and `python analysis/charts.py`.
