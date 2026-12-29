# Risk and Quality Management

## Approach

Edwards et al. (2024) make a point that changed how I approach risk: risk exists only in relation to objectives, and most risk management fails before a single risk is named, because the organization skipped the work of setting context. The context here is the objective in the project charter: reach 8% attach and €680 million of incremental operating income by 2029 *without increasing Premium churn*. Every risk below is defined as an uncertain event that would threaten that objective, written as cause → event → consequence so that the response targets the cause, not just the symptom.

The process follows the ISO 31000 cycle used in my coursework: establish context, identify, analyze, evaluate, respond, monitor, and capture lessons.

## Risk register

*Table 11.1. Risk register for the superfan add-on (L = likelihood, I = impact, each 1–5; score = L × I)*

| ID | Risk (cause → event → consequence) | L | I | Score | Response | Owner | Residual |
|---|---|---|---|---|---|---|---|
| R1 | Labels seek a larger share → licensing delayed → launch slips and costs rise | 4 | 5 | **20** | *Mitigate:* open talks in Q4 2026; offer ~50% revenue share; sign Merlin and one major first to create momentum | Music Partnerships | 12 |
| R2 | Perks seen as weak → attach rate below 2% → five-year profit turns negative | 3 | 5 | **15** | *Mitigate:* conjoint research; real-world perks (tickets) at launch; pilot gate G3 | GM, Encore | 8 |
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
