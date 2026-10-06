"""Decision model for the Spotify growth-strategy capstone.

All judgment calls (assumptions) are collected in ASSUMPTIONS at the top so a
reader can see, challenge, and change them. Sourced facts come from data.py.

Run:  python analysis/model.py      -> prints results, writes data/*.csv
"""
import csv
import json
import math
import os
import random

import data as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "data")

# ---------------------------------------------------------------------------
# Assumptions (author's estimates; every one is listed in Appendix B)
# ---------------------------------------------------------------------------
ASSUMPTIONS = {
    "wacc": 0.095,             # cost of capital: rf 4.2% + beta 1.2 x ERP 4.5%, no meaningful debt
    "tax_rate": 0.21,          # applied to incremental operating income
    "eur_usd": 1.15,           # translation rate used only for the valuation cross-check
    "forecast_years": [2026, 2027, 2028, 2029, 2030, 2031],
    "option_years": [2027, 2028, 2029, 2030, 2031],
    # Base case (no new strategic lever)
    "subs_2026_ye": 313,                       # Q3 guide 305M + typical Q4 seasonality
    "subs_growth": [0.07, 0.06, 0.055, 0.05, 0.045],
    "arpu_2026": 4.86,                         # H1 2026 run-rate (Q2: 4.89)
    "arpu_drift": 0.03,                        # price-and-mix drift already in the base
    "ad_rev_2026": 1850,
    "ad_rev_growth": 0.04,
    "gross_margin_2026": 0.330,
    "gross_margin_step": 0.005,
    "opex_pct_2026": 0.186,
    "opex_pct_step": -0.004,
    "premium_gross_margin": 0.349,             # Q2 2026 Premium gross margin
    # Option A - price-led: two extra global increases beyond the base drift
    "A_hike": 0.08, "A_hike_years": [2027, 2029],
    "A_elasticity": [-0.25, -0.50],            # second hike meets 'fairness fatigue'
    "A_variable_cost": 0.65,                   # royalties scale with revenue
    "A_fixed": 15,
    # Option B - superfan add-on ("Spotify Backstage")
    "B_price_eur": 4.99,                       # US $5.99; lower in other markets
    "B_eligible_share": [0.35, 0.60, 0.75, 0.85, 0.90],
    "B_attach_rate": [0.04, 0.08, 0.11, 0.13, 0.14],
    "B_variable_cost": 0.60,                   # ~50% rights-holder share + ~10% delivery
    "B_fixed": [180, 110, 110, 110, 110],
    "B_churn_reduction": 0.11,                 # attached users' annual churn falls ~21% -> ~10%
    # Option C - ad-led: rebuild ad yield
    "C_extra_growth": 0.06,                    # ad revenue growth above base, per year
    "C_variable_cost": 0.70,
    "C_fixed": 150,
    # Option D - platform-led: audiobooks / video / learning add-ons
    "D_rev_2027": 250, "D_growth": 0.40,
    "D_variable_cost": 0.50,
    "D_fixed": 220,
    # Monte Carlo
    "mc_runs": 10000, "mc_seed": 2026,
}
A = ASSUMPTIONS


def disc(year, rate=None):
    rate = A["wacc"] if rate is None else rate
    return 1 / (1 + rate) ** (year - 2026)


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


def cvp(year):
    rev = D.REVENUE[year]
    var = D.COST_OF_REVENUE[year]
    fixed = D.RND[year] + D.SALES_MARKETING[year] + D.GNA[year]
    cm = rev - var
    cmr = cm / rev
    be = fixed / cmr
    oi = cm - fixed
    return dict(year=year, revenue=rev, variable=var, fixed=fixed, contribution=cm,
                cm_ratio=cmr * 100, breakeven=be, margin_of_safety=rev - be,
                mos_pct=(rev - be) / rev * 100, operating_income=oi, dol=cm / oi)


def clv(arpu_month, margin, monthly_churn, rate=None):
    rate = A["wacc"] if rate is None else rate
    r = (1 - monthly_churn) ** 12
    m = arpu_month * 12 * margin
    return dict(annual_margin=m, retention=r, multiplier=r / (1 + rate - r), clv=m * r / (1 + rate - r))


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
# Strategic options: incremental revenue and operating income vs the base
# ---------------------------------------------------------------------------
def option_A(p=None):
    p = p or {}
    hike = p.get("hike", A["A_hike"])
    e = p.get("elasticity", A["A_elasticity"])
    vc = p.get("vc", A["A_variable_cost"])
    rows = []
    price_mult, vol_mult = 1.0, 1.0
    for y in A["option_years"]:
        if y in A["A_hike_years"]:
            k = A["A_hike_years"].index(y)
            price_mult *= 1 + hike
            vol_mult *= 1 + e[k] * hike
        b = BASE[y]
        new_prem = b["premium_revenue"] * price_mult * vol_mult
        d_rev = new_prem - b["premium_revenue"]
        d_oi = d_rev * (1 - vc) - A["A_fixed"]
        lost_subs = b["subs_ye"] * (1 - vol_mult)
        rows.append(dict(year=y, d_revenue=d_rev, d_oi=d_oi, lost_subs=lost_subs))
    return rows


def option_B(p=None):
    p = p or {}
    scale = p.get("attach_scale", 1.0)
    price = p.get("price", A["B_price_eur"])
    vc = p.get("vc", A["B_variable_cost"])
    fx = p.get("fixed_mult", 1.0)
    rows = []
    for i, y in enumerate(A["option_years"]):
        b = BASE[y]
        attached = b["avg_subs"] * A["B_eligible_share"][i] * A["B_attach_rate"][i] * scale
        rev = attached * price * 12
        retention_gain = attached * A["B_churn_reduction"] * b["arpu"] * 12 * A["premium_gross_margin"]
        d_oi = rev * (1 - vc) + retention_gain - A["B_fixed"][i] * fx
        rows.append(dict(year=y, d_revenue=rev, d_oi=d_oi, attached=attached,
                         retention_gain=retention_gain))
    return rows


def option_C(p=None):
    p = p or {}
    g = p.get("extra_growth", A["C_extra_growth"])
    vc = p.get("vc", A["C_variable_cost"])
    fixed = p.get("fixed", A["C_fixed"])
    rows = []
    for i, y in enumerate(A["option_years"]):
        b = BASE[y]
        d_rev = b["ad_revenue"] * ((1 + g) ** (i + 1) - 1)
        rows.append(dict(year=y, d_revenue=d_rev, d_oi=d_rev * (1 - vc) - fixed))
    return rows


def option_D(p=None):
    p = p or {}
    r0 = p.get("rev0", A["D_rev_2027"])
    g = p.get("growth", A["D_growth"])
    vc = p.get("vc", A["D_variable_cost"])
    fixed = p.get("fixed", A["D_fixed"])
    rows = []
    for i, y in enumerate(A["option_years"]):
        d_rev = r0 * (1 + g) ** i
        rows.append(dict(year=y, d_revenue=d_rev, d_oi=d_rev * (1 - vc) - fixed))
    return rows


OPTIONS = {
    "A": ("A. Price-led", option_A),
    "B": ("B. Superfan add-on", option_B),
    "C": ("C. Ad-led", option_C),
    "D": ("D. Platform verticals", option_D),
}


def npv(rows, rate=None):
    return sum(r["d_oi"] * (1 - A["tax_rate"]) * disc(r["year"], rate) for r in rows)


def npv_with_terminal(rows, g=0.02):
    """NPV plus a terminal value that assumes the 2031 profit continues, growing at g."""
    last = rows[-1]["d_oi"] * (1 - A["tax_rate"])
    return npv(rows) + last * (1 + g) / (A["wacc"] - g) * disc(rows[-1]["year"])


def payback_year(rows):
    cum = 0
    for r in rows:
        cum += r["d_oi"]
        if cum > 0:
            return r["year"]
    return None


def summarize_options():
    res = {}
    for k, (name, fn) in OPTIONS.items():
        rows = fn()
        res[k] = dict(name=name, rows=rows, npv=npv(rows),
                      rev_2029=[r for r in rows if r["year"] == 2029][0]["d_revenue"],
                      oi_2029=[r for r in rows if r["year"] == 2029][0]["d_oi"],
                      oi_2031=rows[-1]["d_oi"],
                      cum_rev=sum(r["d_revenue"] for r in rows),
                      cum_oi=sum(r["d_oi"] for r in rows),
                      npv_tv=npv_with_terminal(rows),
                      payback=payback_year(rows))
    return res


# ---------------------------------------------------------------------------
# Monte Carlo
# ---------------------------------------------------------------------------
def tri(rng, lo, mode, hi):
    return rng.triangular(lo, hi, mode)


def monte_carlo():
    rng = random.Random(A["mc_seed"])
    out = {k: [] for k in OPTIONS}
    for _ in range(A["mc_runs"]):
        out["A"].append(npv(option_A(dict(
            elasticity=[tri(rng, -0.6, -0.25, -0.1), tri(rng, -1.4, -0.5, -0.2)],
            vc=tri(rng, 0.62, 0.65, 0.72)))))
        out["B"].append(npv(option_B(dict(
            attach_scale=tri(rng, 0.35, 1.0, 1.5), price=tri(rng, 3.99, 4.99, 5.99),
            vc=tri(rng, 0.55, 0.60, 0.72), fixed_mult=tri(rng, 0.8, 1.0, 1.6)))))
        out["C"].append(npv(option_C(dict(
            extra_growth=tri(rng, 0.0, 0.06, 0.10), vc=tri(rng, 0.65, 0.70, 0.78),
            fixed=tri(rng, 120, 150, 200)))))
        out["D"].append(npv(option_D(dict(
            rev0=tri(rng, 150, 250, 350), growth=tri(rng, 0.2, 0.4, 0.6),
            vc=tri(rng, 0.45, 0.50, 0.60), fixed=tri(rng, 180, 220, 280)))))
    stats = {}
    for k, v in out.items():
        s = sorted(v)
        n = len(s)
        stats[k] = dict(mean=sum(s) / n, p5=s[int(0.05 * n)], p50=s[n // 2], p95=s[int(0.95 * n)],
                        prob_positive=sum(1 for x in s if x > 0) / n * 100,
                        downside_p5=s[int(0.05 * n)])
    return out, stats


# ---------------------------------------------------------------------------
# Sensitivity (tornado) for option B
# ---------------------------------------------------------------------------
def tornado_B():
    base = npv(option_B())
    tests = [
        ("Attach rate (-50% / +50%)", dict(attach_scale=0.5), dict(attach_scale=1.5)),
        ("Add-on price (EUR 3.99 / 5.99)", dict(price=3.99), dict(price=5.99)),
        ("Rights-holder + delivery cost (70% / 55%)", dict(vc=0.70), dict(vc=0.55)),
        ("Fixed cost (+50% / -20%)", dict(fixed_mult=1.5), dict(fixed_mult=0.8)),
    ]
    rows = []
    for label, lo, hi in tests:
        rows.append(dict(label=label, low=npv(option_B(lo)), high=npv(option_B(hi))))
    rows.append(dict(label="Cost of capital (11.5% / 7.5%)", low=npv(option_B(), 0.115),
                     high=npv(option_B(), 0.075)))
    rows.sort(key=lambda r: abs(r["high"] - r["low"]), reverse=True)
    return base, rows


def breakeven_attach_B():
    """Attach-rate scale at which option B's NPV is zero (bisection)."""
    lo, hi = 0.0, 2.0
    for _ in range(60):
        mid = (lo + hi) / 2
        if npv(option_B(dict(attach_scale=mid))) > 0:
            hi = mid
        else:
            lo = mid
    return hi


# ---------------------------------------------------------------------------
# Weighted decision matrix
# ---------------------------------------------------------------------------
CRITERIA = [
    ("Financial value (risk-adjusted NPV)", 0.25),
    ("Margin quality and durability", 0.15),
    ("Listener trust and price fairness", 0.15),
    ("Artist and rights-holder alignment", 0.15),
    ("Execution risk", 0.10),
    ("Competitive differentiation", 0.20),
]
# Scores 1-5. Financial value is filled from the Monte Carlo mean; the rest are
# judgment scores explained criterion by criterion in Chapter 9.
JUDGMENT = {
    "A": [None, 2, 1, 3, 5, 1],
    "B": [None, 4, 4, 5, 3, 5],
    "C": [None, 3, 4, 2, 2, 3],
    "D": [None, 4, 4, 3, 2, 4],
}


def decision_matrix(mc_stats):
    means = {k: v["mean"] for k, v in mc_stats.items()}
    lo, hi = min(means.values()), max(means.values())
    table = {}
    for k in OPTIONS:
        s = list(JUDGMENT[k])
        s[0] = round(1 + 4 * (means[k] - lo) / (hi - lo), 1)
        total = sum(score * w for score, (_, w) in zip(s, CRITERIA))
        table[k] = dict(scores=s, total=total)
    return table


# ---------------------------------------------------------------------------
# DCF and reverse DCF (valuation cross-check)
# ---------------------------------------------------------------------------
def dcf(growth_path, wacc=None, g_term=0.03, fcf0=None):
    wacc = A["wacc"] if wacc is None else wacc
    fcf = fcf0 if fcf0 is not None else D.Q2_26["ltm_fcf"]
    pv = 0
    for i, g in enumerate(growth_path, start=1):
        fcf *= 1 + g
        pv += fcf / (1 + wacc) ** i
    tv = fcf * (1 + g_term) / (wacc - g_term)
    pv_tv = tv / (1 + wacc) ** len(growth_path)
    ev = pv + pv_tv
    equity = ev + D.Q2_26["cash_and_investments"]
    return dict(ev=ev, equity_eur=equity, equity_usd_bn=equity * A["eur_usd"] / 1000,
                tv_share=pv_tv / ev * 100)


DCF_GROWTH = [0.16, 0.14, 0.12, 0.10, 0.08]


def dcf_grid():
    waccs = [0.085, 0.090, 0.095, 0.100, 0.105]
    gs = [0.020, 0.025, 0.030, 0.035, 0.040]
    return waccs, gs, [[dcf(DCF_GROWTH, w, g)["equity_usd_bn"] for g in gs] for w in waccs]


def reverse_dcf():
    """Constant 5-year FCF growth the market cap implies (terminal 3%, WACC 9.5%)."""
    target = D.MARKET["market_cap_usd_bn"]
    lo, hi = -0.1, 0.6
    for _ in range(80):
        mid = (lo + hi) / 2
        if dcf([mid] * 5)["equity_usd_bn"] < target:
            lo = mid
        else:
            hi = mid
    return mid


# ---------------------------------------------------------------------------
# Recommended plan vs base
# ---------------------------------------------------------------------------
def recommended_path(opts):
    """Base vs base + B (the recommendation) vs base + A (the default path).

    C is treated as an operating fix inside the base budget and D as a pilot,
    so neither adds incremental cash flows to the plan."""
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
    mc_raw, mc = monte_carlo()
    dm = decision_matrix(mc)
    tb_base, tb = tornado_B()
    plan = recommended_path(opts)
    waccs, gs, grid = dcf_grid()
    results = dict(
        history=hist, cvp_2024=cvp(2024), cvp_2025=cvp(2025),
        clv_standard=clv(D.PREMIUM_ARPU_REPORTED_2025, A["premium_gross_margin"], 0.02),
        clv_superfan=dict(**clv(D.PREMIUM_ARPU_REPORTED_2025 + A["B_price_eur"],
                                (D.PREMIUM_ARPU_REPORTED_2025 * A["premium_gross_margin"]
                                 + A["B_price_eur"] * (1 - A["B_variable_cost"]))
                                / (D.PREMIUM_ARPU_REPORTED_2025 + A["B_price_eur"]), 0.01)),
        base=base_forecast(), options={k: {kk: vv for kk, vv in v.items()} for k, v in opts.items()},
        mc=mc, decision=dm, tornado_base=tb_base, tornado=tb, breakeven_attach=breakeven_attach_B(),
        plan=plan, dcf_base=dcf(DCF_GROWTH), dcf_grid=dict(waccs=waccs, gs=gs, grid=grid),
        implied_growth=reverse_dcf(), assumptions=A,
        p_b_beats_a=sum(1 for b, a in zip(mc_raw["B"], mc_raw["A"]) if b > a) / len(mc_raw["A"]))
    write_csv("spotify_history_2016_2025.csv", hist)
    write_csv("spotify_quarterly_2025_2026.csv", [dict(quarter=q, revenue=r, operating_income=o, subs=s, mau=m, gross_margin=g)
                                                   for q, r, o, s, m, g in zip(D.QUARTERS, D.Q_REVENUE, D.Q_OPERATING_INCOME, D.Q_SUBS, D.Q_MAU, D.Q_GROSS_MARGIN)])
    write_csv("base_forecast_2026_2031.csv", results["base"])
    rows = []
    for k, o in opts.items():
        for r in o["rows"]:
            rows.append(dict(option=o["name"], year=r["year"], d_revenue=r["d_revenue"], d_operating_income=r["d_oi"]))
    write_csv("option_cashflows.csv", rows)
    write_csv("monte_carlo_summary.csv", [dict(option=OPTIONS[k][0], **v) for k, v in mc.items()])
    write_csv("recommended_plan.csv", plan)
    with open(os.path.join(OUT, "model_results.json"), "w") as f:
        json.dump({k: v for k, v in results.items() if k != "history"}, f, indent=1, default=float)
    return results, mc_raw


if __name__ == "__main__":
    R, _ = run()
    print("CVP 2025:", {k: round(v, 2) for k, v in R["cvp_2025"].items()})
    print("CVP 2024:", {k: round(v, 2) for k, v in R["cvp_2024"].items()})
    print("CLV std:", {k: round(v, 2) for k, v in R["clv_standard"].items()})
    print("CLV superfan:", {k: round(v, 2) for k, v in R["clv_superfan"].items()})
    for r in R["base"]:
        print("BASE", {k: round(v, 1) for k, v in r.items()})
    for k, o in R["options"].items():
        print(k, o["name"], "NPV", round(o["npv"]), "rev29", round(o["rev_2029"]), "oi29", round(o["oi_2029"]),
              "oi31", round(o["oi_2031"]), "cumOI", round(o["cum_oi"]), "payback", o["payback"], "npv_tv", round(o["npv_tv"]))
        print("   ", [(r["year"], round(r["d_revenue"]), round(r["d_oi"])) for r in o["rows"]])
    for k, s in R["mc"].items():
        print("MC", k, {kk: round(vv) for kk, vv in s.items()})
    for k, d in R["decision"].items():
        print("DM", k, d)
    print("Tornado base", round(R["tornado_base"]), [(t["label"], round(t["low"]), round(t["high"])) for t in R["tornado"]])
    print("P(B>A)", round(R["p_b_beats_a"], 3))
    print("Breakeven attach scale", round(R["breakeven_attach"], 3))
    for r in R["plan"]:
        print("PLAN", {k: round(v, 1) for k, v in r.items()})
    print("DCF", {k: round(v, 1) for k, v in R["dcf_base"].items()})
    print("Implied FCF growth", round(R["implied_growth"] * 100, 1))
    print("Option A lost subs", [(r["year"], round(r["lost_subs"], 1)) for r in R["options"]["A"]["rows"]])
    print("Option B attached", [(r["year"], round(r["attached"], 1)) for r in R["options"]["B"]["rows"]])
    for h in R["history"]:
        print({k: round(v, 2) if isinstance(v, float) else v for k, v in h.items()})
