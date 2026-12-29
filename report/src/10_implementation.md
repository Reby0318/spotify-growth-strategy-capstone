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
| G3: Pilot | End Q3 2027 | Attach rate ≥3% of eligible pilot users; add-on monthly churn ≤2%; no rise in base Premium churn | Redesign bundle and re-test; stop if attach rate <2% (the level at which the add-on stops making money) |
| G4: Phase 2 | End Q1 2028 | Phase 1 attach rate ≥5% after 6 months; add-on keeps ≥35% of its revenue after rights holders and delivery | Hold at Phase 1 markets; fix before expanding |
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
