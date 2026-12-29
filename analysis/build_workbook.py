"""Builds model/Spotify_options_model.xlsx: the whole decision model as Excel formulas.

Every number in the workbook is either an input (blue text) or a formula you can
click on and read. Change an input and everything recalculates, in Excel or
Google Sheets. The values Python computes (model.py) are stored as each
formula's starting result, so the file also previews correctly.

Run:  python analysis/build_workbook.py      (needs: pip install xlsxwriter)
"""
import os

import xlsxwriter
from xlsxwriter.utility import xl_col_to_name
from xlsxwriter.utility import xl_rowcol_to_cell as cell

import data as D
import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "model", "Spotify_options_model.xlsx")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

wb = xlsxwriter.Workbook(OUT)
F = {
    "title": wb.add_format({"bold": True, "font_size": 14, "font_color": "#1c5cab"}),
    "h": wb.add_format({"bold": True, "bg_color": "#e8f0fb", "border": 1, "text_wrap": True, "valign": "top"}),
    "block": wb.add_format({"bold": True, "font_color": "#1c5cab", "font_size": 12}),
    "label": wb.add_format({"text_wrap": True, "valign": "top"}),
    "note": wb.add_format({"italic": True, "font_color": "#666666", "text_wrap": True, "valign": "top"}),
    "in_num": wb.add_format({"font_color": "#0000ff", "num_format": "#,##0.00"}),
    "in_pct": wb.add_format({"font_color": "#0000ff", "num_format": "0.0%"}),
    "in_int": wb.add_format({"font_color": "#0000ff", "num_format": "#,##0"}),
    "num": wb.add_format({"num_format": "#,##0"}),
    "num1": wb.add_format({"num_format": "#,##0.0"}),
    "num2": wb.add_format({"num_format": "#,##0.00"}),
    "pct": wb.add_format({"num_format": "0.0%"}),
    "mult": wb.add_format({"num_format": "0.0000"}),
    "bold_num": wb.add_format({"bold": True, "num_format": "#,##0", "top": 1}),
    "bold": wb.add_format({"bold": True}),
    "text": wb.add_format({}),
}
YEARS_BASE = [2025] + M.A["forecast_years"]          # Base case columns B..H
OPT_YEARS = M.A["option_years"]                       # option sheets columns C..G


def base_col(year):
    return 1 + YEARS_BASE.index(year)


def fx(ws, r, c, formula, value, fmt="num"):
    ws.write_formula(r, c, formula, F[fmt], value)


# ---------------------------------------------------------------------------
# Read me
# ---------------------------------------------------------------------------
ws = wb.add_worksheet("Read me")
ws.set_column(0, 0, 110)
lines = [
    ("Spotify growth options: the capstone model in Excel", "title"),
    ("", "text"),
    ("What it does. For each of four growth options it works out the extra revenue and extra operating profit, year by year from 2027 to 2031, compared with a base case where Spotify changes nothing. Money is in € millions.", "label"),
    ("How to read it. Blue numbers are inputs (my assumptions or figures from Spotify's filings). Every black number is a formula: click it to see how it is calculated.", "label"),
    ("Inputs: every assumption, with a bad, expected and good value for each uncertain input.", "label"),
    ("Base case: Spotify's forecast with no new strategy.", "label"),
    ("A Price rises, B Add-on, C Ads, D Verticals: one sheet per option, each with three blocks (expected, bad and good case).", "label"),
    ("Summary: five-year totals for every option and case, and the year each option has earned back its start-up costs.", "label"),
    ("Decision: the weighted scoring matrix (SUMPRODUCT of weights and scores), tested under four sets of weights.", "label"),
    ("", "text"),
    ("To test a what-if, change one blue number in the Expected column of the Inputs sheet and watch the Summary sheet. The bad case sets every uncertain input to its worst value at once; the good case sets every one to its best.", "label"),
    ("Simplifications: a euro in 2031 counts the same as a euro in 2027, and figures are before tax.", "label"),
    ("Built by analysis/build_workbook.py from the same assumptions as analysis/model.py.", "note"),
]
for i, (t, f) in enumerate(lines):
    ws.write(i, 0, t, F[f])

# ---------------------------------------------------------------------------
# Inputs
# ---------------------------------------------------------------------------
wi = wb.add_worksheet("Inputs")
wi.set_column(0, 0, 44)
wi.set_column(1, 6, 12)
wi.set_column(7, 7, 60)
wi.write(0, 0, "Inputs (blue = change me)", F["title"])
IN = {}
r = 2
wi.write_row(r, 0, ["Base case", "Value", "", "", "", "", "", "Basis"], F["h"])
r += 1
A = M.A
base_inputs = [
    ("subs_2025", "Premium subscribers at end of 2025 (M)", D.SUBS_YE[2025], "in_int", "Spotify 2025 Form 20-F"),
    ("subs_2026", "Premium subscribers at end of 2026 (M)", A["subs_2026_ye"], "in_int", "Q3 guidance of 305M plus typical Q4 growth"),
] + [(f"growth_{y}", f"Subscriber growth in {y}", g, "in_pct", "Slowing as the market matures")
     for y, g in zip(OPT_YEARS, A["subs_growth"])] + [
    ("arpu_2026", "Premium revenue per subscriber, 2026 (€ a month)", A["arpu_2026"], "in_num", "H1 2026 run-rate"),
    ("arpu_drift", "Yearly rise in revenue per subscriber", A["arpu_drift"], "in_pct", "Price-and-mix drift already in the base"),
    ("ad_2026", "Ad revenue, 2026 (€M)", A["ad_rev_2026"], "in_int", "H1 2026 run-rate"),
    ("ad_growth", "Yearly ad revenue growth", A["ad_rev_growth"], "in_pct", "Recent trend"),
    ("gm_2026", "Gross margin, 2026", A["gross_margin_2026"], "in_pct", "H1 2026"),
    ("gm_step", "Gross margin change each year", A["gross_margin_step"], "in_pct", "Slow improvement"),
    ("opex_2026", "Operating expenses as share of revenue, 2026", A["opex_pct_2026"], "in_pct", "H1 2026"),
    ("opex_step", "Operating expenses change each year", A["opex_pct_step"], "in_pct", "Costs grow more slowly than revenue"),
    ("prem_gm", "Premium gross margin", A["premium_gross_margin"], "in_pct", "Q2 2026"),
]
for key, label, val, fmt, note in base_inputs:
    wi.write(r, 0, label, F["label"])
    wi.write_number(r, 1, val, F[fmt])
    wi.write(r, 7, note, F["note"])
    IN[key] = "Inputs!" + cell(r, 1, True, True)
    r += 1

r += 1
wi.write_row(r, 0, ["Option inputs", "Bad", "Expected", "Good", "", "", "", "Basis"], F["h"])
r += 1
NAMES = {
    ("A", "price_rise"): ("A: size of each extra price rise (2027 and 2029)", "in_pct", "Two extra 8% rises"),
    ("A", "subs_lost_rise1"): ("A: subscribers who leave after the first rise", "in_pct", "Past rises cost few subscribers (Chapter 5)"),
    ("A", "subs_lost_rise2"): ("A: subscribers who leave after the second rise", "in_pct", "'Fairness fatigue' doubles the loss"),
    ("A", "cost_share"): ("A: share of extra revenue paid out (royalties)", "in_pct", "Royalties grow with revenue"),
    ("A", "fixed_cost"): ("A: extra yearly cost (€M)", "in_int", "Communications and support"),
    ("B", "adoption_vs_plan"): ("B: adoption, share of the planned path", "in_pct", "Planned path in the table below"),
    ("B", "price"): ("B: add-on price (€ a month)", "in_num", "US $5.99 in the expected case"),
    ("B", "cost_share"): ("B: share of add-on revenue to rights holders and delivery", "in_pct", "~50% rights holders + ~10% delivery"),
    ("B", "fixed_cost_vs_plan"): ("B: fixed cost, share of plan", "in_pct", "Planned fixed costs in the table below"),
    ("B", "fewer_leave"): ("B: fewer add-on users who cancel each year", "in_pct", "~21% a year falls to ~10%"),
    ("C", "extra_ad_growth"): ("C: extra ad revenue growth a year", "in_pct", "Above the base case"),
    ("C", "cost_share"): ("C: share of extra ad revenue paid out", "in_pct", "Royalties apply to ad listening"),
    ("C", "fixed_cost"): ("C: yearly investment (€M)", "in_int", "Ad technology and sales"),
    ("D", "revenue_2027"): ("D: extra revenue in 2027 (€M)", "in_int", "Audiobooks, video, learning"),
    ("D", "growth"): ("D: yearly revenue growth", "in_pct", ""),
    ("D", "cost_share"): ("D: share paid to publishers and creators", "in_pct", ""),
    ("D", "fixed_cost"): ("D: yearly content and technology cost (€M)", "in_int", ""),
}
for opt, ins in M.INPUTS.items():
    for key, vals in ins.items():
        label, fmt, note = NAMES[(opt, key)]
        wi.write(r, 0, label, F["label"])
        for j, case in enumerate(M.SCENARIOS):
            wi.write_number(r, 1 + j, vals[j], F[fmt])
            IN[(opt, key, case)] = "Inputs!" + cell(r, 1 + j, True, True)
        wi.write(r, 7, note, F["note"])
        r += 1

r += 1
wi.write_row(r, 0, ["Option B planned path"] + OPT_YEARS + ["", "Basis"], F["h"])
r += 1
for key, label, vals, fmt, note in [
        ("eligible", "Share of subscribers in launched markets", M.ELIGIBLE_B, "in_pct", "Phased rollout (Chapter 10)"),
        ("adopt", "Share of eligible subscribers who add it", M.ADOPTION_B, "in_pct", "Below Tencent's SVIP (~16% of paying users)"),
        ("fixed", "Fixed cost (€M)", M.FIXED_B, "in_int", "Launch year costs more")]:
    wi.write(r, 0, label, F["label"])
    for j, v in enumerate(vals):
        wi.write_number(r, 1 + j, v, F[fmt])
        IN[("Bpath", key, OPT_YEARS[j])] = "Inputs!" + cell(r, 1 + j, True, True)
    wi.write(r, 7, note, F["note"])
    r += 1

# ---------------------------------------------------------------------------
# Base case
# ---------------------------------------------------------------------------
wbse = wb.add_worksheet("Base case")
wbse.set_column(0, 0, 40)
wbse.set_column(1, 7, 11)
wbse.write(0, 0, "Base case: no new strategy (€ millions)", F["title"])
wbse.write_row(2, 0, ["Year"] + YEARS_BASE, F["h"])
ROW = dict(subs=3, growth=4, avg=5, arpu=6, prem=7, ad=8, rev=9, gm=10, opex=11, oi=12, margin=13)
labels = dict(subs="Subscribers at year end (M)", growth="Subscriber growth", avg="Average subscribers (M)",
              arpu="Revenue per subscriber (€ a month)", prem="Premium revenue", ad="Ad revenue", rev="Total revenue",
              gm="Gross margin", opex="Operating expenses, share of revenue", oi="Operating profit", margin="Operating margin")
for k, rr in ROW.items():
    wbse.write(rr, 0, labels[k], F["bold" if k in ("rev", "oi") else "label"])
B = M.BASE
fx(wbse, ROW["subs"], 1, "=" + IN["subs_2025"], D.SUBS_YE[2025])
for y in M.A["forecast_years"]:
    c = base_col(y)
    i = y - 2026
    prev = cell(ROW["subs"], c - 1)
    if y == 2026:
        fx(wbse, ROW["subs"], c, "=" + IN["subs_2026"], B[y]["subs_ye"], "num1")
    else:
        fx(wbse, ROW["growth"], c, "=" + IN[f"growth_{y}"], A["subs_growth"][i - 1], "pct")
        fx(wbse, ROW["subs"], c, f"={prev}*(1+{cell(ROW['growth'], c)})", B[y]["subs_ye"], "num1")
    fx(wbse, ROW["avg"], c, f"=({prev}+{cell(ROW['subs'], c)})/2", B[y]["avg_subs"], "num1")
    fx(wbse, ROW["arpu"], c, f"={IN['arpu_2026']}*(1+{IN['arpu_drift']})^{i}", B[y]["arpu"], "num2")
    fx(wbse, ROW["prem"], c, f"={cell(ROW['avg'], c)}*{cell(ROW['arpu'], c)}*12", B[y]["premium_revenue"])
    fx(wbse, ROW["ad"], c, f"={IN['ad_2026']}*(1+{IN['ad_growth']})^{i}", B[y]["ad_revenue"])
    fx(wbse, ROW["rev"], c, f"={cell(ROW['prem'], c)}+{cell(ROW['ad'], c)}", B[y]["revenue"])
    fx(wbse, ROW["gm"], c, f"={IN['gm_2026']}+{IN['gm_step']}*{i}", B[y]["gross_margin"] / 100, "pct")
    fx(wbse, ROW["opex"], c, f"={IN['opex_2026']}+{IN['opex_step']}*{i}", B[y]["opex_pct"] / 100, "pct")
    fx(wbse, ROW["oi"], c, f"={cell(ROW['rev'], c)}*({cell(ROW['gm'], c)}-{cell(ROW['opex'], c)})", B[y]["operating_income"])
    fx(wbse, ROW["margin"], c, f"={cell(ROW['oi'], c)}/{cell(ROW['rev'], c)}", B[y]["operating_margin"] / 100, "pct")


def basecell(key, year):
    return "'Base case'!" + cell(ROW[key], base_col(year), True, True)


# ---------------------------------------------------------------------------
# Option sheets: three blocks each (expected, bad, good)
# ---------------------------------------------------------------------------
TOTALS = {}   # (opt, case) -> five-year total cell
FLAGS = {}    # (opt, case) -> (first flag cell, last flag cell)
CELLS = {}    # (opt, case, rowname, year) -> cell


def option_sheet(opt, sheet_name, title, rows_spec):
    ws = wb.add_worksheet(sheet_name)
    ws.set_column(0, 0, 4)
    ws.set_column(1, 1, 46)
    ws.set_column(2, 7, 11)
    ws.write(0, 1, title, F["title"])
    r = 2
    for case in ("expected", "bad", "good"):
        rows = getattr(M, f"option_{opt}")(M.inputs(opt, case))
        ws.write(r, 1, f"{case.capitalize()} case", F["block"])
        r += 1
        ws.write_row(r, 1, ["Year"] + OPT_YEARS + ["2027–2031"], F["h"])
        r += 1
        local = {}
        for name, label, fmt, total, make in rows_spec:
            ws.write(r, 1, label, F["bold" if name == "profit" else "label"])
            local[name] = r
            for j, y in enumerate(OPT_YEARS):
                c = 2 + j
                formula, value = make(case, y, j, c, local, rows)
                fx(ws, r, c, formula, value, fmt)
                CELLS[(opt, case, name, y)] = f"'{sheet_name}'!" + cell(r, c, True, True)
            if total:
                fx(ws, r, 7, f"=SUM({cell(r, 2)}:{cell(r, 6)})", sum(rr[total] for rr in rows), "bold_num")
                if name == "profit":
                    TOTALS[(opt, case)] = f"'{sheet_name}'!" + cell(r, 7, True, True)
            r += 1
        # running total and "above zero" flag
        ws.write(r, 1, "Running total of extra operating profit", F["label"])
        run = 0
        for j, y in enumerate(OPT_YEARS):
            c = 2 + j
            run += rows[j]["d_oi"]
            f = f"={cell(local['profit'], c)}" + (f"+{cell(r, c - 1)}" if j else "")
            fx(ws, r, c, f, run)
        r += 1
        ws.write(r, 1, "Running total above zero? (1 = yes)", F["label"])
        run = 0
        for j, y in enumerate(OPT_YEARS):
            c = 2 + j
            run += rows[j]["d_oi"]
            fx(ws, r, c, f"=IF({cell(r - 1, c)}>0,1,0)", 1 if run > 0 else 0)
        FLAGS[(opt, case)] = (f"'{sheet_name}'!" + cell(r, 2, True, True), f"'{sheet_name}'!" + cell(r, 6, True, True))
        r += 2
    ws.write(r, 1, "Blue inputs are on the Inputs sheet; base-case figures come from the Base case sheet.", F["note"])
    return ws


def A_rows():
    def price_mult(case, y, j, c, L, rows):
        rise = IN[("A", "price_rise", case)]
        mult = (1 + M.inputs("A", case)["price_rise"]) ** (1 if y < 2029 else 2)
        if y == 2027:
            return f"=1+{rise}", mult
        if y == 2029:
            return f"={cell(L['price'], c - 1)}*(1+{rise})", mult
        return f"={cell(L['price'], c - 1)}", mult

    def subs_mult(case, y, j, c, L, rows):
        p = M.inputs("A", case)
        mult = (1 - p["subs_lost_rise1"]) * ((1 - p["subs_lost_rise2"]) if y >= 2029 else 1)
        if y == 2027:
            return f"=1-{IN[('A', 'subs_lost_rise1', case)]}", mult
        if y == 2029:
            return f"={cell(L['subs'], c - 1)}*(1-{IN[('A', 'subs_lost_rise2', case)]})", mult
        return f"={cell(L['subs'], c - 1)}", mult

    def rev(case, y, j, c, L, rows):
        b = basecell("prem", y)
        return f"={b}*{cell(L['price'], c)}*{cell(L['subs'], c)}-{b}", rows[j]["d_revenue"]

    def profit(case, y, j, c, L, rows):
        return (f"={cell(L['rev'], c)}*(1-{IN[('A', 'cost_share', case)]})-{IN[('A', 'fixed_cost', case)]}",
                rows[j]["d_oi"])

    def lost(case, y, j, c, L, rows):
        return f"={basecell('subs', y)}*(1-{cell(L['subs'], c)})", rows[j]["lost_subs"]

    return [("price", "Price compared with the base case", "mult", None, price_mult),
            ("subs", "Subscribers compared with the base case", "mult", None, subs_mult),
            ("rev", "Extra revenue", "num", "d_revenue", rev),
            ("profit", "Extra operating profit", "num", "d_oi", profit),
            ("lost", "Subscribers lost (M)", "num1", None, lost)]


def B_rows():
    def users(case, y, j, c, L, rows):
        return (f"={basecell('avg', y)}*{IN[('Bpath', 'eligible', y)]}*{IN[('Bpath', 'adopt', y)]}*{IN[('B', 'adoption_vs_plan', case)]}",
                rows[j]["attached"])

    def rev(case, y, j, c, L, rows):
        return f"={cell(L['users'], c)}*{IN[('B', 'price', case)]}*12", rows[j]["d_revenue"]

    def kept(case, y, j, c, L, rows):
        return (f"={cell(L['users'], c)}*{IN[('B', 'fewer_leave', case)]}*{basecell('arpu', y)}*12*{IN['prem_gm']}",
                rows[j]["retention_gain"])

    def fixed(case, y, j, c, L, rows):
        return (f"={IN[('Bpath', 'fixed', y)]}*{IN[('B', 'fixed_cost_vs_plan', case)]}",
                M.FIXED_B[j] * M.inputs("B", case)["fixed_cost_vs_plan"])

    def profit(case, y, j, c, L, rows):
        return (f"={cell(L['rev'], c)}*(1-{IN[('B', 'cost_share', case)]})+{cell(L['kept'], c)}-{cell(L['fixed'], c)}",
                rows[j]["d_oi"])

    return [("users", "Add-on subscribers (M)", "num1", None, users),
            ("rev", "Add-on revenue", "num", "d_revenue", rev),
            ("kept", "Profit kept because add-on users cancel less", "num", "retention_gain", kept),
            ("fixed", "Fixed cost", "num", None, fixed),
            ("profit", "Extra operating profit", "num", "d_oi", profit)]


def C_rows():
    def rev(case, y, j, c, L, rows):
        return f"={basecell('ad', y)}*((1+{IN[('C', 'extra_ad_growth', case)]})^{j + 1}-1)", rows[j]["d_revenue"]

    def profit(case, y, j, c, L, rows):
        return (f"={cell(L['rev'], c)}*(1-{IN[('C', 'cost_share', case)]})-{IN[('C', 'fixed_cost', case)]}",
                rows[j]["d_oi"])

    return [("rev", "Extra ad revenue", "num", "d_revenue", rev),
            ("profit", "Extra operating profit", "num", "d_oi", profit)]


def D_rows():
    def rev(case, y, j, c, L, rows):
        return f"={IN[('D', 'revenue_2027', case)]}*(1+{IN[('D', 'growth', case)]})^{j}", rows[j]["d_revenue"]

    def profit(case, y, j, c, L, rows):
        return (f"={cell(L['rev'], c)}*(1-{IN[('D', 'cost_share', case)]})-{IN[('D', 'fixed_cost', case)]}",
                rows[j]["d_oi"])

    return [("rev", "Extra revenue", "num", "d_revenue", rev),
            ("profit", "Extra operating profit", "num", "d_oi", profit)]


option_sheet("A", "A Price rises", "Option A: two extra 8% price rises (€ millions)", A_rows())
option_sheet("B", "B Add-on", "Option B: superfan add-on (€ millions)", B_rows())
option_sheet("C", "C Ads", "Option C: invest to grow ad revenue (€ millions)", C_rows())
option_sheet("D", "D Verticals", "Option D: audiobooks, video and learning (€ millions)", D_rows())

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------
R = M.run()
ws = wb.add_worksheet("Summary")
ws.set_column(0, 0, 26)
ws.set_column(1, 7, 14)
ws.write(0, 0, "Summary (€ millions)", F["title"])
ws.write_row(2, 0, ["Five-year extra operating profit", "Bad case", "Expected", "Good case", "Profit in 2029 (expected)",
                    "Profit in 2031 (expected)", "Year running total turns positive (expected)"], F["h"])
ws.set_row(2, 45)
for i, (k, (name, _)) in enumerate(M.OPTIONS.items()):
    r = 3 + i
    ws.write(r, 0, name, F["label"])
    for j, case in enumerate(("bad", "expected", "good")):
        fx(ws, r, 1 + j, "=" + TOTALS[(k, case)], R["scenarios"][k][case])
    fx(ws, r, 4, "=" + CELLS[(k, "expected", "profit", 2029)], R["options"][k]["oi_2029"])
    fx(ws, r, 5, "=" + CELLS[(k, "expected", "profit", 2031)], R["options"][k]["oi_2031"])
    first, last = FLAGS[(k, "expected")]
    sheet = first.split("!")[0]
    years_rng = f"{sheet}!$C$4:$G$4"
    eb = R["options"][k]["earned_back"]
    ws.write_formula(r, 6, f'=IF(COUNTIF({first}:{last.split("!")[1]},1)=0,"Not by 2031",INDEX({years_rng},MATCH(1,{first}:{last.split("!")[1]},0)))',
                     F["text"], eb if eb else "Not by 2031")
ws.write(8, 0, "Bad case: every uncertain input at its worst value at once. Good case: every one at its best.", F["note"])

# ---------------------------------------------------------------------------
# Decision matrix
# ---------------------------------------------------------------------------
ws = wb.add_worksheet("Decision")
ws.set_column(0, 0, 44)
ws.set_column(1, 9, 13)
ws.write(0, 0, "Weighted decision matrix (scores 1 = poor, 5 = strong)", F["title"])
keys = list(M.OPTIONS)
ws.write_row(2, 0, ["Criterion", "Report weights", "Equal weights", "Money 50%, the rest 10% each", "Money only"]
             + [M.OPTIONS[k][0] for k in keys], F["h"])
ws.set_row(2, 45)
dm = R["decision"]
for i, (crit, _) in enumerate(M.CRITERIA):
    r = 3 + i
    ws.write(r, 0, crit, F["label"])
    for j, (wname, weights) in enumerate(M.WEIGHT_SETS.items()):
        ws.write_number(r, 1 + j, weights[i], F["in_pct"])
    for j, k in enumerate(keys):
        c = 5 + j
        if i == 0:
            rng = "Summary!$C$4:$C$7"
            fx(ws, r, c, f"=ROUND(1+4*(Summary!$C${4 + j}-MIN({rng}))/(MAX({rng})-MIN({rng})),1)", dm[k]["scores"][0], "num1")
        else:
            ws.write_number(r, c, dm[k]["scores"][i], F["in_int"])
ws.write(9, 0, "Financial value is scaled from the expected five-year profit: lowest option = 1, highest = 5. The other scores are my judgments, explained in Chapter 9.", F["note"])
ws.write_row(11, 0, ["Weighted score (SUMPRODUCT)"] + [M.OPTIONS[k][0] for k in keys] + ["Ranks first"], F["h"])
ws.set_row(11, 30)
wc = R["weight_check"]
for j, (wname, weights) in enumerate(M.WEIGHT_SETS.items()):
    r = 12 + j
    ws.write(r, 0, wname, F["label"])
    wcol = xl_col_to_name(1 + j, True)
    for jj, k in enumerate(keys):
        scol = xl_col_to_name(5 + jj, True)
        fx(ws, r, 1 + jj, f"=SUMPRODUCT({wcol}4:{wcol}9,{scol}4:{scol}9)", wc[wname]["totals"][k], "num2")
    ws.write_formula(r, 5, f"=INDEX($B$12:$E$12,MATCH(MAX({cell(r, 1)}:{cell(r, 4)}),{cell(r, 1)}:{cell(r, 4)},0))",
                     F["text"], M.OPTIONS[wc[wname]["first"]][0])

wb.close()
print("wrote", os.path.relpath(OUT, os.path.join(HERE, "..")))
