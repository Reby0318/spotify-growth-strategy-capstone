"""Decision model for the Spotify growth-strategy capstone (plain-arithmetic edition).

Everything here is arithmetic you can redo in Excel: growth rates, sums,
percentages and weighted averages. The same model is built with formulas in
model/Spotify_options_model.xlsx.

All judgment calls (assumptions) are collected in ASSUMPTIONS at the top so a
reader can see, challenge and change them. Sourced facts come from data.py.

Run:  python analysis/model.py      -> prints results, writes data/*.csv
"""
import csv
import json
import os

import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data")

# ---------------------------------------------------------------------------
# Assumptions (author's estimates; every one is listed in Appendix B)
# Money is in € millions unless stated.
# ---------------------------------------------------------------------------
ASSUMPTIONS = {
    "forecast_years": [2026, 2027, 2028, 2029, 2030, 2031],
    "option_years": [2027, 2028, 2029, 2030, 2031],
    # Base case (no new strategic lever)
    "subs_2026_ye": 313,                       # Q3 guide 305M + typical Q4 seasonality
    "subs_growth": [0.07, 0.06, 0.055, 0.05, 0.045],
    "arpu_2026": 4.86,                         # € per subscriber per month, H1 2026 run-rate
    "arpu_drift": 0.03,                        # price-and-mix drift already in the base
    "ad_rev_2026": 1850,
    "ad_rev_growth": 0.04,
    "gross_margin_2026": 0.330,
    "gross_margin_step": 0.005,
    "opex_pct_2026": 0.186,
    "opex_pct_step": -0.004,
    "premium_gross_margin": 0.349,             # Q2 2026 Premium gross margin
}
A = ASSUMPTIONS

# Each option's uncertain inputs, as (bad case, expected, good case).
INPUTS = {
    "A": {
        "price_rise": (0.08, 0.08, 0.08),           # two extra 8% rises, in 2027 and 2029
        "subs_lost_rise1": (0.048, 0.02, 0.008),    # share of subscribers who leave after the 1st rise
        "subs_lost_rise2": (0.112, 0.04, 0.016),    # ... after the 2nd rise ("fairness fatigue")
        "cost_share": (0.72, 0.65, 0.62),           # royalties and costs that grow with revenue
        "fixed_cost": (15, 15, 15),                 # € millions a year
    },
    "B": {
        "adoption_vs_plan": (0.35, 1.0, 1.5),       # 1.0 = the adoption path in ADOPTION below
        "price": (3.99, 4.99, 5.99),                # € a month (US$5.99 in the expected case)
        "cost_share": (0.72, 0.60, 0.55),           # ~50% rights holders + ~10% delivery
        "fixed_cost_vs_plan": (1.6, 1.0, 0.8),      # 1.0 = FIXED_B below
        "fewer_leave": (0.11, 0.11, 0.11),          # add-on users: ~21% leave a year -> ~10%
    },
    "C": {
        "extra_ad_growth": (0.0, 0.06, 0.10),       # ad revenue growth above the base, per year
        "cost_share": (0.78, 0.70, 0.65),
        "fixed_cost": (200, 150, 120),
    },
    "D": {
        "revenue_2027": (150, 250, 350),
        "growth": (0.2, 0.4, 0.6),
        "cost_share": (0.60, 0.50, 0.45),
        "fixed_cost": (280, 220, 180),
    },
}
ELIGIBLE_B = [0.35, 0.60, 0.75, 0.85, 0.90]      # share of subscribers in launched markets
ADOPTION_B = [0.04, 0.08, 0.11, 0.13, 0.14]      # share of eligible subscribers who add it
FIXED_B = [180, 110, 110, 110, 110]              # launch year costs more
SCENARIOS = ("bad", "expected", "good")


def inputs(option, case="expected", **override):
    i = SCENARIOS.index(case)
    p = {k: v[i] for k, v in INPUTS[option].items()}
    p.update(override)
    return p


# ---------------------------------------------------------------------------
# Historical KPIs
# ---------------------------------------------------------------------------
def history():
    rows = []
    for y in D.YEARS:
        rev = D.REVENUE[y]
        gp = rev - D.COST_OF_REVENUE[y]
        fcf = D.OPERATING_CASH_FLOW[y] - D.CAPEX[y]
        r = dict(year=y, revenue=rev, gross_profit=gp, gross_margin=gp / rev * 100,
                 rnd=D.RND[y], sales_marketing=D.SALES_MARKETING[y], gna=D.GNA[y],
                 operating_income=D.OPERATING_INCOME[y],
                 operating_margin=D.OPERATING_INCOME[y] / rev * 100,
                 net_income=D.NET_INCOME[y], fcf=fcf, fcf_margin=fcf / rev * 100,
                 employees=D.EMPLOYEES_AVG[y],
                 revenue_per_employee_k=rev / D.EMPLOYEES_AVG[y] * 1000)
        if y in D.SUBS_YE:
            prev = D.SUBS_YE.get(y - 1, D.SUBS_YE_2018)
            avg = (prev + D.SUBS_YE[y]) / 2
            r.update(mau=D.MAU_YE[y], subs=D.SUBS_YE[y],
                     premium_revenue=D.PREMIUM_REVENUE[y], ad_revenue=D.AD_REVENUE[y],
                     implied_arpu=D.PREMIUM_REVENUE[y] / avg / 12,
                     conversion=D.SUBS_YE[y] / D.MAU_YE[y] * 100,
                     ad_share=D.AD_REVENUE[y] / rev * 100)
        rows.append(r)
    for i in range(1, len(rows)):
        rows[i]["revenue_growth"] = (rows[i]["revenue"] / rows[i - 1]["revenue"] - 1) * 100
    return rows


def cost_split(year):
    """Where each euro of revenue went in a year (shares of revenue)."""
    rev = D.REVENUE[year]
    return dict(year=year, revenue=rev,
                cost_of_revenue_pct=D.COST_OF_REVENUE[year] / rev * 100,
                rnd_pct=D.RND[year] / rev * 100,
                sales_marketing_pct=D.SALES_MARKETING[year] / rev * 100,
                gna_pct=D.GNA[year] / rev * 100,
                operating_income_pct=D.OPERATING_INCOME[year] / rev * 100)


def subscriber_value(years=3):
    """Gross profit a subscriber brings each year, and over three years once
    cancellations are counted. Plain multiplication, no discounting."""
    arpu = D.PREMIUM_ARPU_REPORTED_2025
    gm = A["premium_gross_margin"]
    price, cost = inputs("B")["price"], inputs("B")["cost_share"]
    out = {}
    for name, yearly, monthly_leave in [
            ("standard", arpu * 12 * gm, 0.02),
            ("with_addon", arpu * 12 * gm + price * 12 * (1 - cost), 0.01)]:
        stay = (1 - monthly_leave) ** 12          # share still subscribed a year later
        still = [stay ** k for k in range(years)]  # year 1 = everyone, year 2 = stay, ...
        out[name] = dict(yearly_gross_profit=yearly, monthly_leave_pct=monthly_leave * 100,
                         still_subscribed_after_1yr_pct=stay * 100,
                         three_year_gross_profit=sum(yearly * s for s in still))
    return out


# ---------------------------------------------------------------------------
# Base forecast
# ---------------------------------------------------------------------------
def base_forecast():
    yrs = A["forecast_years"]
    subs = {2025: D.SUBS_YE[2025], 2026: A["subs_2026_ye"]}
    for i, y in enumerate(yrs[1:]):
        subs[y] = subs[y - 1] * (1 + A["subs_growth"][i])
    out = []
    for i, y in enumerate(yrs):
        avg = (subs[y - 1] + subs[y]) / 2
        arpu = A["arpu_2026"] * (1 + A["arpu_drift"]) ** i
        prem = avg * arpu * 12
        ad = A["ad_rev_2026"] * (1 + A["ad_rev_growth"]) ** i
        rev = prem + ad
        gm = A["gross_margin_2026"] + A["gross_margin_step"] * i
        opex = A["opex_pct_2026"] + A["opex_pct_step"] * i
        oi = rev * (gm - opex)
        out.append(dict(year=y, subs_ye=subs[y], avg_subs=avg, arpu=arpu, premium_revenue=prem,
                        ad_revenue=ad, revenue=rev, gross_margin=gm * 100, opex_pct=opex * 100,
                        operating_income=oi, operating_margin=oi / rev * 100))
    return out


BASE = {r["year"]: r for r in base_forecast()}


# ---------------------------------------------------------------------------
# Strategic options: extra revenue and extra operating profit vs the base
# ---------------------------------------------------------------------------
def option_A(p=None):
    p = p or inputs("A")
    rows = []
    price_mult, subs_mult = 1.0, 1.0
    for y in A["option_years"]:
        if y == 2027:
            price_mult *= 1 + p["price_rise"]
            subs_mult *= 1 - p["subs_lost_rise1"]
        if y == 2029:
            price_mult *= 1 + p["price_rise"]
            subs_mult *= 1 - p["subs_lost_rise2"]
        b = BASE[y]
        extra_rev = b["premium_revenue"] * price_mult * subs_mult - b["premium_revenue"]
        extra_profit = extra_rev * (1 - p["cost_share"]) - p["fixed_cost"]
        rows.append(dict(year=y, d_revenue=extra_rev, d_oi=extra_profit,
                         lost_subs=b["subs_ye"] * (1 - subs_mult)))
    return rows


def option_B(p=None):
    p = p or inputs("B")
    rows = []
    for i, y in enumerate(A["option_years"]):
        b = BASE[y]
        users = b["avg_subs"] * ELIGIBLE_B[i] * ADOPTION_B[i] * p["adoption_vs_plan"]
        rev = users * p["price"] * 12
        kept = users * p["fewer_leave"] * b["arpu"] * 12 * A["premium_gross_margin"]
        profit = rev * (1 - p["cost_share"]) + kept - FIXED_B[i] * p["fixed_cost_vs_plan"]
        rows.append(dict(year=y, d_revenue=rev, d_oi=profit, attached=users, retention_gain=kept))
    return rows


def option_C(p=None):
    p = p or inputs("C")
    rows = []
    for i, y in enumerate(A["option_years"]):
        extra_rev = BASE[y]["ad_revenue"] * ((1 + p["extra_ad_growth"]) ** (i + 1) - 1)
        rows.append(dict(year=y, d_revenue=extra_rev,
                         d_oi=extra_rev * (1 - p["cost_share"]) - p["fixed_cost"]))
    return rows


def option_D(p=None):
    p = p or inputs("D")
    rows = []
    for i, y in enumerate(A["option_years"]):
        rev = p["revenue_2027"] * (1 + p["growth"]) ** i
        rows.append(dict(year=y, d_revenue=rev, d_oi=rev * (1 - p["cost_share"]) - p["fixed_cost"]))
    return rows


OPTIONS = {
    "A": ("A. Price-led", option_A),
    "B": ("B. Superfan add-on", option_B),
    "C": ("C. Ad-led", option_C),
    "D": ("D. Platform verticals", option_D),
}


def five_year_profit(rows):
    return sum(r["d_oi"] for r in rows)


def earned_back_year(rows):
    """First year in which the option's running total of extra profit is above zero."""
    running = 0
    for r in rows:
        running += r["d_oi"]
        if running > 0:
            return r["year"]
    return None


def summarize_options():
    res = {}
    for k, (name, fn) in OPTIONS.items():
        rows = fn()
        by = {r["year"]: r for r in rows}
        res[k] = dict(name=name, rows=rows, five_year_profit=five_year_profit(rows),
                      five_year_revenue=sum(r["d_revenue"] for r in rows),
                      rev_2029=by[2029]["d_revenue"], oi_2029=by[2029]["d_oi"],
                      oi_2031=by[2031]["d_oi"], earned_back=earned_back_year(rows))
    return res


# ---------------------------------------------------------------------------
# Three scenarios per option: every uncertain input at its bad, expected or good value
# ---------------------------------------------------------------------------
def scenarios():
    out = {}
    for k, (_, fn) in OPTIONS.items():
        out[k] = {case: five_year_profit(fn(inputs(k, case))) for case in SCENARIOS}
    return out


def what_if_B():
    """Change one input at a time to its bad or good value; keep the rest as expected."""
    labels = {"adoption_vs_plan": "Adoption (35% / 150% of plan)",
              "price": "Add-on price (€3.99 / €5.99)",
              "cost_share": "Rights-holder + delivery cost (72% / 55%)",
              "fixed_cost_vs_plan": "Fixed cost (+60% / −20%)"}
    rows = []
    for key, label in labels.items():
        bad, _, good = INPUTS["B"][key]
        rows.append(dict(label=label,
                         low=five_year_profit(option_B(inputs("B", **{key: bad}))),
                         high=five_year_profit(option_B(inputs("B", **{key: good})))))
    rows.sort(key=lambda r: abs(r["high"] - r["low"]), reverse=True)
    return five_year_profit(option_B()), rows


def adoption_table_B():
    return [dict(adoption_vs_plan=s, five_year_profit=five_year_profit(option_B(inputs("B", adoption_vs_plan=s))))
            for s in (0.1, 0.2, 0.25, 0.5, 0.75, 1.0, 1.5)]


# ---------------------------------------------------------------------------
# Weighted decision matrix (scores 1-5, weighted average = SUMPRODUCT in Excel)
# ---------------------------------------------------------------------------
CRITERIA = [
    ("Financial value (expected five-year profit)", 0.25),
    ("Margin quality and durability", 0.15),
    ("Listener trust and price fairness", 0.15),
    ("Artist and rights-holder alignment", 0.15),
    ("Execution risk", 0.10),
    ("Competitive differentiation", 0.20),
]
# Financial value is scaled from the expected five-year profit; the rest are
# judgment scores explained criterion by criterion in Chapter 9.
JUDGMENT = {
    "A": [None, 2, 1, 3, 5, 1],
    "B": [None, 4, 4, 5, 3, 5],
    "C": [None, 3, 4, 2, 2, 3],
    "D": [None, 4, 4, 3, 2, 4],
}
WEIGHT_SETS = {
    "Report weights": [w for _, w in CRITERIA],
    "Equal weights": [1 / 6] * 6,
    "Money 50%, the rest 10% each": [0.5, 0.1, 0.1, 0.1, 0.1, 0.1],
    "Money only": [1, 0, 0, 0, 0, 0],
}


def decision_matrix(opts):
    profit = {k: v["five_year_profit"] for k, v in opts.items()}
    lo, hi = min(profit.values()), max(profit.values())
    table = {}
    for k in OPTIONS:
        s = list(JUDGMENT[k])
        s[0] = round(1 + 4 * (profit[k] - lo) / (hi - lo), 1)   # lowest = 1, highest = 5
        table[k] = dict(scores=s, total=sum(a * w for a, (_, w) in zip(s, CRITERIA)))
    return table


def weight_check(dm):
    out = {}
    for name, w in WEIGHT_SETS.items():
        totals = {k: sum(a * b for a, b in zip(w, dm[k]["scores"])) for k in dm}
        out[name] = dict(totals=totals, first=max(totals, key=totals.get))
    return out


# ---------------------------------------------------------------------------
# Recommended plan vs base
# ---------------------------------------------------------------------------
def recommended_path(opts):
    """Base vs base + B (the recommendation) vs base + A (the default path).

    C is treated as an operating fix inside the base budget and D as a pilot,
    so neither adds extra profit to the plan."""
    def add(k, y, field):
        return sum(r[field] for r in opts[k]["rows"] if r["year"] == y)

    rows = []
    for y in A["forecast_years"]:
        b = BASE[y]
        pr, po = b["revenue"] + add("B", y, "d_revenue"), b["operating_income"] + add("B", y, "d_oi")
        ar, ao = b["revenue"] + add("A", y, "d_revenue"), b["operating_income"] + add("A", y, "d_oi")
        rows.append(dict(year=y, base_revenue=b["revenue"], base_oi=b["operating_income"],
                         base_margin=b["operating_margin"], plan_revenue=pr, plan_oi=po,
                         plan_margin=po / pr * 100, price_revenue=ar, price_oi=ao,
                         price_margin=ao / ar * 100))
    return rows


def write_csv(name, rows):
    if not rows:
        return
    with open(os.path.join(OUT, name), "w", newline="") as f:
        fields = []
        for r in rows:
            fields += [k for k in r if k not in fields]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in rows:
            w.writerow({k: (round(v, 4) if isinstance(v, float) else v) for k, v in r.items()})


def run():
    os.makedirs(OUT, exist_ok=True)
    hist = history()
    opts = summarize_options()
    sc = scenarios()
    dm = decision_matrix(opts)
    wi_base, wi = what_if_B()
    plan = recommended_path(opts)
    results = dict(
        history=hist, cost_split_2025=cost_split(2025), subscriber_value=subscriber_value(),
        base=base_forecast(), options=opts, scenarios=sc, decision=dm,
        weight_check=weight_check(dm), what_if_base=wi_base, what_if=wi,
        adoption_table=adoption_table_B(), plan=plan, assumptions=A, inputs=INPUTS)
    write_csv("spotify_history_2016_2025.csv", hist)
    write_csv("spotify_quarterly_2025_2026.csv", [dict(quarter=q, revenue=r, operating_income=o, subs=s, mau=m, gross_margin=g)
                                                   for q, r, o, s, m, g in zip(D.QUARTERS, D.Q_REVENUE, D.Q_OPERATING_INCOME, D.Q_SUBS, D.Q_MAU, D.Q_GROSS_MARGIN)])
    write_csv("base_forecast_2026_2031.csv", results["base"])
    write_csv("option_profit_2027_2031.csv",
              [dict(option=o["name"], year=r["year"], extra_revenue=r["d_revenue"], extra_operating_profit=r["d_oi"])
               for o in opts.values() for r in o["rows"]])
    write_csv("scenarios_five_year_profit.csv",
              [dict(option=OPTIONS[k][0], **{c: v[c] for c in SCENARIOS}) for k, v in sc.items()])
    write_csv("decision_matrix.csv",
              [dict(option=OPTIONS[k][0], **{c: s for (c, _), s in zip(CRITERIA, d["scores"])}, weighted_score=d["total"])
               for k, d in dm.items()])
    write_csv("recommended_plan.csv", plan)
    with open(os.path.join(OUT, "model_results.json"), "w") as f:
        json.dump({k: v for k, v in results.items() if k != "history"}, f, indent=1, default=float)
    return results


if __name__ == "__main__":
    R = run()
    print("Cost split 2025:", {k: round(v, 1) for k, v in R["cost_split_2025"].items()})
    print("Subscriber value:", {k: {kk: round(vv, 2) for kk, vv in v.items()} for k, v in R["subscriber_value"].items()})
    for r in R["base"]:
        print("BASE", {k: round(v, 1) for k, v in r.items()})
    for k, o in R["options"].items():
        print(k, o["name"], "5yr profit", round(o["five_year_profit"]), "5yr rev", round(o["five_year_revenue"]),
              "oi29", round(o["oi_2029"]), "oi31", round(o["oi_2031"]), "earned back", o["earned_back"])
        print("   ", [(r["year"], round(r["d_revenue"]), round(r["d_oi"])) for r in o["rows"]])
    for k, s in R["scenarios"].items():
        print("SCENARIO", k, {c: round(v) for c, v in s.items()})
    for k, d in R["decision"].items():
        print("DM", k, d["scores"], round(d["total"], 2))
    for name, w in R["weight_check"].items():
        print("WEIGHTS", name, {k: round(v, 2) for k, v in w["totals"].items()}, "first:", w["first"])
    print("What-if B, expected", round(R["what_if_base"]), [(t["label"], round(t["low"]), round(t["high"])) for t in R["what_if"]])
    print("Adoption table B", [(a["adoption_vs_plan"], round(a["five_year_profit"])) for a in R["adoption_table"]])
    for r in R["plan"]:
        print("PLAN", {k: round(v, 1) for k, v in r.items()})
    print("Option A lost subs", [(r["year"], round(r["lost_subs"], 1)) for r in R["options"]["A"]["rows"]])
    print("Option B users", [(r["year"], round(r["attached"], 1)) for r in R["options"]["B"]["rows"]])
