# Financial Evaluation

This chapter puts a money value on each option. It uses relevant-cost thinking from Managerial Accounting, the range of possible outcomes from Managerial Economics, and scenario and what-if analysis from Business Analytics. All of it is arithmetic that can be checked in the Excel workbook published with this report.

## Method

For each option, the model calculates the *extra* revenue and *extra* operating profit compared with the base case for each year from 2027 to 2031, then adds up the five years. Following Brewer et al. (2025), only revenue and costs that differ between alternatives are counted; costs that occur under every option, such as the existing Premium product, are ignored. To keep the comparison simple, a euro earned in 2031 counts the same as a euro earned in 2027, and all figures are before tax.

The five-year window leaves out anything after 2031. That treats all options equally, but it is hard on options that are still growing in 2031, so each option's profit in 2031 is reported alongside its total.

## Extra profit by option

*Table 8.1. Extra revenue and operating profit versus the base case (€ millions)*

| Option | | 2027 | 2028 | 2029 | 2030 | 2031 | 5-year total |
|---|---|---|---|---|---|---|---|
| A. Price-led | Revenue | 1,136 | 1,246 | 2,263 | 2,453 | 2,647 | 9,745 |
| | Operating profit | 383 | 421 | 777 | 844 | 911 | 3,336 |
| B. Superfan add-on | Revenue | 272 | 991 | 1,802 | 2,540 | 3,034 | 8,639 |
| | Operating profit | −61 | 326 | 684 | 1,013 | 1,235 | 3,197 |
| C. Ad-led | Revenue | 115 | 247 | 398 | 568 | 761 | 2,089 |
| | Operating profit | −115 | −76 | −31 | 20 | 78 | −123 |
| D. Platform verticals | Revenue | 250 | 350 | 490 | 686 | 960 | 2,736 |
| | Operating profit | −95 | −45 | 25 | 123 | 260 | 268 |

*Source: author's model.*

![Figure 8.1. Extra operating profit by option, 2027–2031](../figures/fig17_option_profit_paths.png)

The shapes of the four profit paths tell different stories (Figure 8.1). **Option A** delivers profit immediately but levels off: after the second increase in 2029, there is nothing left to add except the base-case drift, and the subscriber losses compound. By 2031, the price-led path has about 24 million fewer subscribers than the base case, 6% of the base. **Option B** starts with a small loss in its launch year, crosses into profit in 2028, and overtakes Option A in 2030. In 2031 it is still growing by more than €200 million a year. **Options C and D** take years to turn positive under realistic assumptions.

*Table 8.2. Summary of financial results (expected case)*

| | A. Price-led | B. Superfan add-on | C. Ad-led | D. Platform verticals |
|---|---|---|---|---|
| Extra operating profit, 2027–2031 total | €3,336M | €3,197M | −€123M | €268M |
| Extra operating profit in 2029 | €777M | €684M | −€31M | €25M |
| Extra operating profit in 2031 | €911M | €1,235M | €78M | €260M |
| Year the running total turns positive | 2027 | 2028 | Not by 2031 | 2030 |
| Subscribers lost vs base by 2031 | 24M | None (retention gain) | None | None |

*Source: author's model.*

Over five years, Option A adds about €140 million more profit than Option B, a difference of about 4%. But B earns more than A every year from 2030, and by 2031 it is ahead by more than €300 million a year and still growing. The choice between A and B therefore depends on how much weight one places on the years after 2031, and on how confident one is in the assumptions behind each option. The next two sections test that confidence.

## Bad, expected and good cases

A single forecast hides uncertainty. Froeb (2023) argues that decisions under uncertainty should be judged by the range of outcomes, not by a single "best guess." In the BVB case from my Economics coursework, a project with a higher projected profit lost to one with a better chance of success. I applied the same idea with three cases for each option. In the *bad case*, every uncertain input takes its worst value at the same time; in the *good case*, every input takes its best value. The ranges are in Chapter 7 and Appendix B. The bad case is deliberately harsh, because it is unlikely that everything goes wrong at once.

*Table 8.3. Five-year extra operating profit by case (€ millions)*

| | A. Price-led | B. Superfan add-on | C. Ad-led | D. Platform verticals |
|---|---|---|---|---|
| Bad case | −49 | −188 | −1,000 | −954 |
| Expected | 3,336 | 3,197 | −123 | 268 |
| Good case | 5,013 | 7,047 | 688 | 2,143 |
| Spread (good minus bad) | 5,062 | 7,235 | 1,688 | 3,097 |

*Source: author's model.*

![Figure 8.2. Five-year extra profit by option: bad, expected and good cases](../figures/fig16_option_scenarios.png)

Three findings stand out.

1. **A and B are close on money.** Their expected totals differ by about 4%, and both lose a little money only if everything goes wrong at once.
2. **B has much more upside and a slightly worse bad case.** In the good case B adds €7.0 billion against A's €5.0 billion, mainly because adoption is genuinely uncertain. In the bad case both land just below zero: −€188 million for B and −€49 million for A.
3. **C fails and D is marginal.** The ad-led option loses money even in the expected case: the extra revenue carries a 70% cost and cannot cover a €150 million annual investment. The platform-verticals option makes a small profit in the expected case but loses almost €1 billion in the bad case, a reasonable pilot but not a lead strategy.

## What if one input changes?

The cases above move every input together. A what-if table moves one input at a time to its bad or good value, keeps the others at their expected values, and shows which input matters most for the add-on (Table 8.4 and Figure 8.3).

*Table 8.4. Option B five-year extra operating profit when one input changes (€ millions)*

| Input changed | Bad value | Five-year profit | Good value | Five-year profit |
|---|---|---|---|---|
| Adoption | 35% of plan | 716 | 150% of plan | 5,106 |
| Rights-holder and delivery share | 72% | 2,161 | 55% | 3,629 |
| Add-on price | €3.99 | 2,505 | €5.99 | 3,890 |
| Fixed cost | 60% higher | 2,825 | 20% lower | 3,321 |

*Expected case: €3,197 million. Source: author's model.*

![Figure 8.3. What if one input changes? Superfan add-on](../figures/fig19_what_if.png)

**Adoption dominates.** If adoption is 35% of plan, five-year profit falls to €716 million; if it is 50% higher, profit rises to €5.1 billion. The rights-holder share and the price matter about a third as much, and fixed cost matters little. This tells management where to spend its effort before launch: on getting adoption right through research, perk design, and testing, and on negotiating a rights-holder share near 50%.

**How low can adoption go?** Table 8.5 repeats the calculation at lower adoption levels. The add-on still adds profit over five years at a fifth of plan (€143 million) and loses money at a tenth (−€238 million). A fifth of plan is about 2% of eligible subscribers in 2029, or roughly 6 million people. For comparison, Tencent Music's SVIP held about 16% of its paying users at the end of 2025, and Luminate estimates that 20% of US listeners are superfans. The add-on would have to fail badly to lose money.

*Table 8.5. Option B five-year extra operating profit at different adoption levels*

| Adoption, share of plan | 10% | 20% | 25% | 50% | 75% | 100% | 150% |
|---|---|---|---|---|---|---|---|
| Five-year extra profit (€ millions) | −238 | 143 | 334 | 1,289 | 2,243 | 3,197 | 5,106 |

*Source: author's model.*

## Adoption path

![Figure 8.4. Superfan add-on adoption path](../figures/fig25_superfan_adoption.png)

Under the base assumptions, the add-on reaches about 30 million subscribers in 2029 (8.2% of Premium subscribers) and 51 million in 2031 (12.6%). Both are below Tencent's benchmark and well below the share of listeners who already qualify as superfans. Diffusion theory supports a gradual curve: the first adopters will be the most engaged fans, who also influence others (Rogers, 2003). In my Marketing coursework I found that products whose benefits are private and slow to appear struggle with "observability"; the add-on avoids that problem because its main benefit, getting a concert ticket, is visible and shareable.

## Effect on Spotify's overall profit

![Figure 8.5. Operating income under the base case, price-led path, and recommended path](../figures/fig21_plan_paths.png)

*Table 8.6. Company-level operating results by path*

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

## Conclusion of the financial evaluation

On money alone, Options A and B are close. A adds slightly more over five years; B has more upside, earns more each year from 2030, and is still growing in 2031. C should not be pursued as a major investment, and D is a reasonable small pilot. Because the financial results do not separate A and B decisively, the choice depends on the non-financial criteria, which are evaluated in the next chapter.

\newpage
