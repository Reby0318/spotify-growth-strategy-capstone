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
