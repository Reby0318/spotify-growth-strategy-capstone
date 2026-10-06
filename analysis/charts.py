"""Builds every figure in the report from data.py and model.py.

Run:  python analysis/charts.py   -> figures/*.png
Style: one y-axis per chart, thin marks, recessive grid, direct labels,
colour-blind-validated categorical order (blue, orange, aqua, yellow).
"""
import os

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle

import data as D
import model as M

HERE = os.path.dirname(os.path.abspath(__file__))
FIG = os.path.join(HERE, "..", "figures")
os.makedirs(FIG, exist_ok=True)

BLUE, ORANGE, AQUA, YELLOW = "#2a78d6", "#eb6834", "#1baf7a", "#eda100"
MAGENTA, VIOLET = "#e87ba4", "#4a3aa7"
INK, INK2, MUTED, GRID, SURF = "#0b0b0b", "#52514e", "#8a8984", "#e6e5e1", "#fcfcfb"
GOOD, WARN, SERIOUS, CRIT = "#0ca30c", "#fab219", "#ec835a", "#d03b3b"
SERIES = [BLUE, ORANGE, AQUA, YELLOW]

plt.rcParams.update({
    "font.family": ["Arial", "Helvetica", "DejaVu Sans"],
    "font.size": 10, "axes.titlesize": 12, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": GRID, "axes.labelcolor": INK2,
    "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
    "axes.grid": True, "axes.grid.axis": "y", "grid.color": GRID, "grid.linewidth": 0.8,
    "xtick.color": INK2, "ytick.color": INK2, "xtick.major.size": 0, "ytick.major.size": 0,
    "figure.facecolor": "white", "axes.facecolor": "white", "legend.frameon": False,
    "savefig.dpi": 200, "text.parse_math": False, "savefig.bbox": "tight", "lines.linewidth": 2,
})

R, MC_RAW = M.run()
H = R["history"]
SEG = [h for h in H if "mau" in h]


def save(fig, name, source):
    fig.text(0.01, -0.02, "Source: " + source, fontsize=7.5, color=MUTED, ha="left", va="top",
             transform=fig.transFigure)
    fig.savefig(os.path.join(FIG, name))
    plt.close(fig)


def eur(v):
    return f"€{v/1000:.1f}B" if abs(v) >= 1000 else f"€{v:,.0f}M"


# 1 Revenue and operating income (small multiples, shared x)
def fig01():
    yrs = [h["year"] for h in H]
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(7.5, 5.2), sharex=True,
                                 gridspec_kw=dict(height_ratios=[3, 2], hspace=0.35))
    a1.bar(yrs, [h["revenue"] / 1000 for h in H], color=BLUE, width=0.6)
    for y, h in zip(yrs, H):
        a1.text(y, h["revenue"] / 1000 + 0.3, f"{h['revenue']/1000:.1f}", ha="center", fontsize=8, color=INK2)
    a1.set_title("Revenue (€ billions)")
    a1.set_ylim(0, 20)
    oi = [h["operating_income"] / 1000 for h in H]
    a2.bar(yrs, oi, color=[AQUA if v > 0 else ORANGE for v in oi], width=0.6)
    for y, v in zip(yrs, oi):
        a2.text(y, v + (0.08 if v >= 0 else -0.25), f"{v:+.2f}", ha="center", fontsize=8, color=INK2)
    a2.axhline(0, color=INK2, lw=0.8)
    a2.set_title("Operating income (€ billions): loss in orange, profit in green")
    a2.set_ylim(-1, 2.6)
    a2.set_xticks(yrs)
    save(fig, "fig01_revenue_operating_income.png", "Spotify Form 20-F filings via SEC XBRL company facts.")


def fig02():
    yrs = [h["year"] for h in H]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    gm = [h["gross_margin"] for h in H]
    om = [h["operating_margin"] for h in H]
    ax.plot(yrs, gm, color=BLUE, marker="o", ms=5)
    ax.plot(yrs, om, color=ORANGE, marker="o", ms=5)
    ax.axhline(0, color=INK2, lw=0.8)
    ax.text(2025.15, gm[-1], f"Gross margin {gm[-1]:.1f}%", color=INK, va="center", fontsize=9)
    ax.text(2025.15, om[-1], f"Operating margin {om[-1]:.1f}%", color=INK, va="center", fontsize=9)
    ax.set_xlim(2015.6, 2027.8)
    ax.set_xticks(yrs)
    ax.set_ylabel("% of revenue")
    ax.set_title("Margins: the 2024 inflection")
    ax.annotate("Cost reset: headcount cut,\nprice rises, audiobooks bundle", xy=(2024, om[-2]), xytext=(2019.6, 18),
                fontsize=8.5, color=INK2, arrowprops=dict(arrowstyle="-", color=MUTED))
    save(fig, "fig02_margins.png", "Spotify Form 20-F filings via SEC XBRL; author's calculations.")


def fig03():
    yrs = [h["year"] for h in SEG]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.plot(yrs, [h["mau"] for h in SEG], color=BLUE, marker="o", ms=5)
    ax.plot(yrs, [h["subs"] for h in SEG], color=ORANGE, marker="o", ms=5)
    ax.text(2025.15, 751, "Monthly active users 751M", va="center", fontsize=9)
    ax.text(2025.15, 290, "Premium subscribers 290M", va="center", fontsize=9)
    for h in SEG:
        ax.text(h["year"], h["subs"] - 45, f"{h['conversion']:.0f}%", ha="center", fontsize=8, color=MUTED)
    ax.text(2018.8, 30, "Grey labels = paid conversion (subs / MAU)", fontsize=8, color=MUTED)
    ax.set_xticks(yrs)
    ax.set_xlim(2018.6, 2027.6)
    ax.set_ylim(0, 820)
    ax.set_ylabel("Millions (year end)")
    ax.set_title("Users nearly tripled; the paid share drifted down")
    save(fig, "fig03_users.png", "Spotify quarterly shareholder releases and Form 20-F.")


def fig04():
    yrs = [h["year"] for h in SEG]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    p = [h["premium_revenue"] / 1000 for h in SEG]
    a = [h["ad_revenue"] / 1000 for h in SEG]
    ax.bar(yrs, p, color=BLUE, width=0.6, label="Premium")
    ax.bar(yrs, a, bottom=[x + 0.08 for x in p], color=ORANGE, width=0.6, label="Ad-supported")
    for y, h in zip(yrs, SEG):
        ax.text(y, h["revenue"] / 1000 + 0.35, f"ads {h['ad_share']:.0f}%", ha="center", fontsize=8, color=INK2)
    ax.legend(loc="upper left")
    ax.set_ylabel("€ billions")
    ax.set_ylim(0, 19.5)
    ax.set_title("Premium carries the business; ads stuck near 11% of revenue")
    save(fig, "fig04_revenue_mix.png", "Spotify shareholder releases and Form 20-F.")


def fig05():
    yrs = [h["year"] for h in H]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    for key, c, lab, dy in (("rnd", BLUE, "Research & development", -0.35), ("sales_marketing", ORANGE, "Sales & marketing", 0.35),
                            ("gna", AQUA, "General & administrative", 0)):
        v = [h[key] / h["revenue"] * 100 for h in H]
        ax.plot(yrs, v, color=c, marker="o", ms=4)
        ax.text(2025.15, v[-1] + dy, f"{lab} {v[-1]:.1f}%", va="center", fontsize=8.5)
    ax.set_xlim(2015.6, 2028.6)
    ax.set_xticks(yrs)
    ax.set_ylabel("% of revenue")
    ax.set_title("Operating leverage: every expense line fell as a share of revenue")
    save(fig, "fig05_opex_ratio.png", "Spotify Form 20-F filings via SEC XBRL; author's calculations.")


def fig06():
    yrs = [h["year"] for h in H]
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    v = [h["fcf"] / 1000 for h in H]
    ax.bar(yrs, v, color=AQUA, width=0.6)
    for y, h in zip(yrs, H):
        ax.text(y, h["fcf"] / 1000 + 0.06, f"{h['fcf_margin']:.0f}%", ha="center", fontsize=8, color=INK2)
    ax.set_xticks(yrs)
    ax.set_ylabel("€ billions")
    ax.set_title("Free cash flow (operating cash flow − capex); labels show FCF margin")
    save(fig, "fig06_free_cash_flow.png", "Spotify Form 20-F filings via SEC XBRL; author's calculations.")


def fig07():
    q = D.QUARTERS
    x = range(len(q))
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8, 3.6))
    cols = [BLUE] * 6 + ["#9ec5f4"]
    a1.bar(x, [v / 1000 for v in D.Q_REVENUE], color=cols, width=0.6)
    a1.set_title("Revenue (€B)")
    a1.set_ylim(3.5, 5.2)
    for i, v in enumerate(D.Q_REVENUE):
        a1.text(i, v / 1000 + 0.02, f"{v/1000:.2f}", ha="center", fontsize=7.5)
    cols2 = [AQUA] * 6 + ["#a8e3cd"]
    a2.bar(x, D.Q_OPERATING_INCOME, color=cols2, width=0.6)
    a2.set_title("Operating income (€M)")
    for i, v in enumerate(D.Q_OPERATING_INCOME):
        a2.text(i, v + 8, f"{v}", ha="center", fontsize=7.5)
    for a in (a1, a2):
        a.set_xticks(list(x))
        a.set_xticklabels([s.replace(" (guide)", "\nguide") for s in q], fontsize=7.5)
    fig.suptitle("Last seven quarters (lighter bar = company guidance)", x=0.02, ha="left", fontweight="bold")
    fig.tight_layout()
    save(fig, "fig07_quarterly.png", "Spotify quarterly shareholder releases, Q1 2025 to Q2 2026; Q3 2026 guidance.")


def fig08():
    items = sorted(D.COMPETITOR_PRICES_2026.items(), key=lambda kv: kv[1])
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    ax.barh([k for k, _ in items], [v for _, v in items],
            color=[ORANGE if k.startswith("Spotify") else "#b9b8b2" for k, _ in items], height=0.55)
    for i, (_, v) in enumerate(items):
        ax.text(v + 0.1, i, f"${v:.2f}", va="center", fontsize=9)
    ax.set_xlim(0, 15)
    ax.set_xlabel("US$ per month, individual plan")
    ax.set_title("Spotify is now the most expensive major US music service")
    save(fig, "fig08_price_benchmark.png", "Company pricing pages and press coverage, 2026 (see references).")


def fig09():
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    xs = [2011, 2023.5, 2024.5, 2026.1, 2026.8]
    ys = [9.99, 10.99, 11.99, 12.99, 12.99]
    ax.step(xs, ys, where="post", color=BLUE)
    for x, y, lab in zip(xs[:-1], ys[:-1], ["Launch $9.99", "Jul 2023 $10.99", "Jul 2024 $11.99", "Feb 2026 $12.99"]):
        ax.plot(x, y, "o", color=BLUE, ms=6)
        ax.text(x, y + 0.18, lab, fontsize=8.5, ha="center" if x > 2012 else "left")
    ax.set_ylim(9, 14)
    ax.set_xlim(2010.5, 2027.3)
    ax.set_ylabel("US$ per month")
    ax.set_title("Twelve years flat, then three increases in thirty months")
    save(fig, "fig09_price_history.png", "Spotify announcements; SoundGuys, Consequence (2026).")


def fig10():
    c = R["cvp_2025"]
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    cmr = c["cm_ratio"] / 100
    xs = [0, 20000]
    ax.plot(xs, [x / 1000 for x in xs], color=BLUE, label="Revenue")
    ax.plot(xs, [(c["fixed"] + x * (1 - cmr)) / 1000 for x in xs], color=ORANGE, label="Total cost")
    ax.axhline(c["fixed"] / 1000, color=MUTED, lw=1, ls="--")
    ax.text(400, c["fixed"] / 1000 + 0.35, f"Fixed operating costs €{c['fixed']/1000:.1f}B", fontsize=8.5, color=INK2)
    be = c["breakeven"]
    ax.plot(be, be / 1000, "o", color=INK, ms=6)
    ax.annotate(f"Break-even revenue €{be/1000:.1f}B", xy=(be, be / 1000), xytext=(2500, 13.5),
                fontsize=9, arrowprops=dict(arrowstyle="-", color=MUTED))
    ax.axvline(c["revenue"], color=AQUA, lw=1.5)
    ax.text(c["revenue"] - 300, 1.0, f"2025 revenue €{c['revenue']/1000:.1f}B\nMargin of safety {c['mos_pct']:.0f}%",
            fontsize=8.5, ha="right")
    ax.set_xlim(0, 20000)
    ax.set_ylim(0, 20)
    ax.set_xticks(range(0, 20001, 5000))
    ax.set_xticklabels([f"€{x//1000}B" for x in range(0, 20001, 5000)])
    ax.set_xlabel("Revenue")
    ax.set_ylabel("€ billions")
    ax.legend(loc="upper left")
    ax.set_title("Cost-volume-profit, 2025")
    save(fig, "fig10_cvp_2025.png", "Spotify 2025 Form 20-F; author's CVP model (cost of revenue variable, opex fixed).")


def fig11():
    yrs = [h["year"] for h in SEG]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(8, 3.5))
    a1.plot(yrs, [h["implied_arpu"] for h in SEG], color=BLUE, marker="o", ms=5)
    for y, h in zip(yrs, SEG):
        a1.text(y, h["implied_arpu"] + 0.03, f"{h['implied_arpu']:.2f}", ha="center", fontsize=7.5)
    a1.set_ylim(4.0, 4.9)
    a1.set_title("Premium ARPU (€ / month)")
    growth = []
    prev = D.SUBS_YE_2018
    for h in SEG:
        growth.append((h["subs"] / prev - 1) * 100)
        prev = h["subs"]
    a2.bar(yrs, growth, color=ORANGE, width=0.6)
    for y, g in zip(yrs, growth):
        a2.text(y, g + 0.5, f"{g:.0f}%", ha="center", fontsize=7.5)
    a2.set_title("Subscriber growth (% per year)")
    a2.set_ylim(0, 35)
    for a in (a1, a2):
        a.set_xticks(yrs)
        a.tick_params(axis="x", labelsize=8)
    fig.suptitle("Price rises lifted ARPU while subscriber growth held near 10%", x=0.02, ha="left", fontweight="bold")
    fig.tight_layout()
    save(fig, "fig11_arpu_subs.png", "Spotify releases; ARPU derived as Premium revenue / average subscribers / 12.")


def fig12():
    fig, ax = plt.subplots(figsize=(7.5, 3))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    labels = ["Spotify", "YouTube Music", "All other services"]
    vals = [D.MIDIA["spotify_share"], D.MIDIA["youtube_share"],
            100 - D.MIDIA["spotify_share"] - D.MIDIA["youtube_share"]]
    ax.barh(labels[::-1], vals[::-1], color=["#b9b8b2", ORANGE, BLUE], height=0.55)
    for i, v in enumerate(vals[::-1]):
        ax.text(v + 0.8, i, f"{v:.1f}%", va="center", fontsize=9)
    ax.set_xlim(0, 65)
    ax.set_xlabel("Share of 921.6M global music subscribers, end of 2025")
    ax.set_title("Spotify leads; YouTube Music is the fastest climber (7.9% in 2020)")
    save(fig, "fig12_subscriber_share.png", "MIDiA Research, Subscriber Market Shares 2025.")


def fig13():
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    labs = [a for a, _ in D.DEEZER_AI]
    vals = [b for _, b in D.DEEZER_AI]
    ax.plot(range(len(vals)), vals, color=ORANGE, marker="o", ms=6)
    for i, v in enumerate(vals):
        ax.text(i, v + 2.5, f"{v}%", ha="center", fontsize=8.5)
    ax.set_xticks(range(len(vals)))
    ax.set_xticklabels(labs)
    ax.set_ylim(0, 62)
    ax.set_ylabel("% of daily uploads")
    ax.set_title("AI-generated tracks as a share of new uploads at Deezer")
    ax.text(0, 52, "Yet AI tracks are only 1–3% of streams", fontsize=9, color=INK2)
    save(fig, "fig13_ai_uploads.png", "Deezer press statements, Jan 2025 – Jul 2026.")


def fig14():
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    segs = [("Superfans (est. 20% of Premium)", 58, ORANGE),
            ("Core Premium listeners", 232, BLUE),
            ("Ad-supported listeners", 476, "#9ec5f4")]
    for i, (lab, v, c) in enumerate(segs):
        ax.barh(i, v, color=c, height=0.55)
        ax.text(v + 6, i, f"{v}M", va="center", fontsize=9)
    ax.set_yticks(range(len(segs)))
    ax.set_yticklabels([s[0] for s in segs])
    ax.set_xlim(0, 560)
    ax.set_xlabel("Millions of users, end of 2025")
    ax.set_title("One price, three very different listeners")
    save(fig, "fig14_segments.png", "Spotify Q4 2025 release (476M ad MAU, 290M subs); superfan share from Luminate (2026).")


def fig15():
    s, f = R["clv_standard"], R["clv_superfan"]
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    ax.bar([0, 1], [s["clv"], f["clv"]], color=[BLUE, ORANGE], width=0.5)
    ax.text(0, s["clv"] + 4, f"€{s['clv']:.0f}", ha="center", fontsize=10, fontweight="bold")
    ax.text(1, f["clv"] + 4, f"€{f['clv']:.0f}", ha="center", fontsize=10, fontweight="bold")
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Standard Premium\n€4.63/mo, 2.0% monthly churn",
                        "Premium + superfan add-on\n€9.62/mo, 1.0% monthly churn"])
    ax.set_ylim(0, 215)
    ax.set_ylabel("Customer lifetime value (€ gross profit)")
    ax.set_title(f"A superfan is worth about {f['clv']/s['clv']:.1f}× a standard subscriber")
    save(fig, "fig15_clv.png", "Author's CLV model; ARPU and margin from Spotify filings, churn from Antenna; 9.5% discount rate.")


def fig16():
    keys = list(M.OPTIONS)
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.axhline(0, color=INK2, lw=0.8)
    for i, k in enumerate(keys):
        st = R["mc"][k]
        ax.plot([i, i], [st["p5"], st["p95"]], color=MUTED, lw=6, solid_capstyle="round", alpha=0.5)
        ax.plot(i, st["mean"], "o", color=SERIES[i], ms=11)
        ax.text(i + 0.12, st["mean"], f"mean €{st['mean']/1000:.2f}B\n{st['prob_positive']:.0f}% chance > 0",
                fontsize=8, va="center")
    ax.set_xticks(range(len(keys)))
    ax.set_xticklabels([M.OPTIONS[k][0] for k in keys])
    ax.set_xlim(-0.4, 3.9)
    ax.set_ylabel("NPV of incremental after-tax\noperating income, € millions")
    ax.set_title("Monte Carlo NPV, 2027–2031 (dot = mean, bar = 5th–95th percentile)")
    save(fig, "fig16_option_npv.png", "Author's decision model, 10,000 simulations per option.")


def fig17():
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.axhline(0, color=INK2, lw=0.8)
    for i, k in enumerate(M.OPTIONS):
        rows = R["options"][k]["rows"]
        ys = [r["d_oi"] for r in rows]
        ax.plot([r["year"] for r in rows], ys, color=SERIES[i], marker="o", ms=5)
        ax.text(2031.15, ys[-1], M.OPTIONS[k][0], va="center", fontsize=8.5)
    ax.set_xlim(2026.7, 2033.2)
    ax.set_xticks(M.A["option_years"])
    ax.set_ylabel("€ millions per year")
    ax.set_title("Incremental operating income by option (base-case assumptions)")
    save(fig, "fig17_option_profit_paths.png", "Author's decision model.")


def fig18():
    fig, axes = plt.subplots(2, 2, figsize=(8, 5), sharex=True)
    lo = min(min(v) for v in MC_RAW.values())
    hi = max(max(v) for v in MC_RAW.values())
    bins = [lo + (hi - lo) * i / 50 for i in range(51)]
    for i, (k, ax) in enumerate(zip(M.OPTIONS, axes.flat)):
        ax.hist(MC_RAW[k], bins=bins, color=SERIES[i], edgecolor="white", linewidth=0.5)
        ax.axvline(0, color=INK2, lw=0.8)
        ax.set_title(M.OPTIONS[k][0], fontsize=10)
        ax.set_yticks([])
        ax.grid(False)
    for ax in axes[1]:
        ax.set_xlabel("NPV, € millions")
    fig.suptitle("Distribution of 10,000 simulated NPVs per option", x=0.02, ha="left", fontweight="bold")
    fig.tight_layout()
    save(fig, "fig18_monte_carlo.png", "Author's decision model; triangular distributions in Appendix B.")


def fig19():
    base, rows = R["tornado_base"], R["tornado"]
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    for i, r in enumerate(rows[::-1]):
        ax.barh(i, r["low"] - base, left=base, color=ORANGE, height=0.5)
        ax.barh(i, r["high"] - base, left=base, color=BLUE, height=0.5)
        ax.text(min(r["low"], r["high"]) - 40, i, f"€{min(r['low'], r['high']):,.0f}M", ha="right", va="center", fontsize=8)
        ax.text(max(r["low"], r["high"]) + 40, i, f"€{max(r['low'], r['high']):,.0f}M", ha="left", va="center", fontsize=8)
    ax.axvline(base, color=INK, lw=1)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([r["label"] for r in rows[::-1]], fontsize=8.5)
    ax.set_xlim(0, 3400)
    ax.set_xlabel("NPV, € millions (orange = downside case, blue = upside case)")
    ax.set_title(f"What moves the superfan add-on's value (base NPV €{base:,.0f}M)")
    save(fig, "fig19_tornado.png", "Author's decision model.")


def fig20():
    dm = R["decision"]
    keys = list(M.OPTIONS)
    crit = [c for c, _ in M.CRITERIA]
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.axis("off")
    ramp = {1: "#f0efec", 2: "#cde2fb", 3: "#9ec5f4", 4: "#5598e7", 5: "#256abf"}
    cw, rh = 1.25, 0.5
    x0 = 3.2
    for j, k in enumerate(keys):
        ax.text(x0 + j * cw + cw / 2, len(crit) * rh + 0.25, M.OPTIONS[k][0].split(". ")[1], ha="center",
                fontsize=9, fontweight="bold")
    for i, (c, w) in enumerate(M.CRITERIA):
        y = (len(crit) - 1 - i) * rh
        ax.text(0, y + rh / 2, f"{c} ({w*100:.0f}%)", va="center", fontsize=8.5)
        for j, k in enumerate(keys):
            s = dm[k]["scores"][i]
            col = ramp[max(1, min(5, round(s)))]
            ax.add_patch(Rectangle((x0 + j * cw + 0.03, y + 0.03), cw - 0.06, rh - 0.06, color=col))
            ax.text(x0 + j * cw + cw / 2, y + rh / 2, f"{s:g}", ha="center", va="center",
                    color="white" if s >= 3.5 else INK, fontsize=9)
    y = -rh
    ax.text(0, y + rh / 2, "Weighted score (out of 5)", va="center", fontsize=9, fontweight="bold")
    for j, k in enumerate(keys):
        ax.text(x0 + j * cw + cw / 2, y + rh / 2, f"{dm[k]['total']:.2f}", ha="center", va="center",
                fontsize=11, fontweight="bold", color=ORANGE if k == "B" else INK)
    ax.set_xlim(0, x0 + cw * 4 + 0.1)
    ax.set_ylim(-rh - 0.1, len(crit) * rh + 0.5)
    ax.set_title("Weighted decision matrix (1 = poor, 5 = strong)")
    save(fig, "fig20_decision_matrix.png", "Author's scoring; financial score scaled from Monte Carlo mean NPV.")


def fig21():
    P = R["plan"]
    yrs = [p["year"] for p in P]
    fig, ax = plt.subplots(figsize=(7.5, 4))
    ax.plot(yrs, [p["base_oi"] / 1000 for p in P], color=MUTED, marker="o", ms=4)
    ax.plot(yrs, [p["price_oi"] / 1000 for p in P], color=BLUE, marker="o", ms=4)
    ax.plot(yrs, [p["plan_oi"] / 1000 for p in P], color=ORANGE, marker="o", ms=5)
    ax.text(2031.15, P[-1]["plan_oi"] / 1000 + 0.08, f"Base + superfan add-on (B)  {P[-1]['plan_margin']:.1f}%", va="center", fontsize=8.5)
    ax.text(2031.15, P[-1]["price_oi"] / 1000 - 0.08, f"Base + price-led (A)  {P[-1]['price_margin']:.1f}%", va="center", fontsize=8.5)
    ax.text(2031.15, P[-1]["base_oi"] / 1000, f"Base case  {P[-1]['base_margin']:.1f}%", va="center", fontsize=8.5)
    ax.set_xticks(yrs)
    ax.set_xlim(2025.7, 2034.4)
    ax.set_ylabel("Operating income, € billions")
    ax.set_title("B overtakes A in 2030 and keeps compounding (labels: 2031 margin)")
    save(fig, "fig21_plan_paths.png", "Author's decision model.")


def fig22():
    g = R["dcf_grid"]
    fig, ax = plt.subplots(figsize=(7, 3.8))
    ax.axis("off")
    ramp = ["#f0efec", "#cde2fb", "#9ec5f4", "#6da7ec", "#3987e5", "#256abf"]
    vals = [v for row in g["grid"] for v in row]
    lo, hi = min(vals), max(vals)
    for j, gg in enumerate(g["gs"]):
        ax.text(1.6 + j, 5.6, f"g = {gg*100:.1f}%", ha="center", fontsize=9, fontweight="bold")
    for i, w in enumerate(g["waccs"]):
        ax.text(0.9, 4.5 - i, f"WACC {w*100:.1f}%", ha="right", va="center", fontsize=9, fontweight="bold")
        for j, gg in enumerate(g["gs"]):
            v = g["grid"][i][j]
            idx = int((v - lo) / (hi - lo + 1e-9) * (len(ramp) - 1))
            ax.add_patch(Rectangle((1.1 + j, 4.05 - i), 0.96, 0.9, color=ramp[idx]))
            ax.text(1.6 + j, 4.5 - i, f"${v:.0f}B", ha="center", va="center", fontsize=9,
                    color="white" if idx >= 4 else INK,
                    fontweight="bold" if (abs(w - 0.095) < 1e-9 and abs(gg - 0.03) < 1e-9) else "normal")
    ax.set_xlim(-0.6, 6.2)
    ax.set_ylim(-0.2, 6)
    ax.set_title(f"DCF equity value, US$ billions (market cap Sep 2026: ${D.MARKET['market_cap_usd_bn']:.0f}B)")
    save(fig, "fig22_dcf_sensitivity.png", "Author's DCF; LTM FCF €3.3B, net cash €9.4B, EUR/USD 1.15.")


RISKS = [
    ("R1", "Label terms delay or block launch", 4, 5),
    ("R2", "Attach rate below 2% of eligible subs", 3, 5),
    ("R3", "Seen as paywalling existing features", 3, 4),
    ("R4", "AI remix tools trigger artist backlash", 3, 4),
    ("R5", "Rivals copy perks or bundle cheaper", 4, 3),
    ("R6", "Ticket perks abused by bots/resellers", 3, 3),
    ("R7", "Low artist participation in perks", 3, 3),
    ("R8", "Regulatory scrutiny of tiered pricing", 2, 3),
    ("R9", "Base subscribers downgrade or churn", 2, 3),
    ("R10", "Delivery cost overrun (hi-fi, AI compute)", 2, 2),
    ("R11", "FX / macro squeeze on willingness to pay", 3, 2),
]


def fig23():
    fig, ax = plt.subplots(figsize=(7.5, 5.2))
    ax.grid(False)
    for L in range(1, 6):
        for I in range(1, 6):
            s = L * I
            col = "#e9f5e9" if s <= 4 else "#fff3d6" if s <= 9 else "#fde3d8" if s <= 14 else "#f8d4d4"
            ax.add_patch(Rectangle((L - 0.5, I - 0.5), 1, 1, color=col, ec="white", lw=2))
    from collections import defaultdict
    cell = defaultdict(list)
    for rid, _, L, I in RISKS:
        cell[(L, I)].append(rid)
    for (L, I), ids in cell.items():
        for n, rid in enumerate(ids):
            ax.text(L, I + 0.22 - n * 0.24, rid, ha="center", va="center", fontsize=9, fontweight="bold")
    ax.set_xlim(0.5, 5.5)
    ax.set_ylim(0.5, 5.5)
    ax.set_xticks(range(1, 6))
    ax.set_yticks(range(1, 6))
    ax.set_xticklabels(["1 Rare", "2 Unlikely", "3 Possible", "4 Likely", "5 Almost\ncertain"], fontsize=8)
    ax.set_yticklabels(["1 Minor", "2 Moderate", "3 Significant", "4 Major", "5 Severe"], fontsize=8)
    ax.set_xlabel("Likelihood")
    ax.set_ylabel("Impact")
    ax.set_title("Risk heat map for the superfan add-on (inherent risk, before responses)")
    save(fig, "fig23_risk_heatmap.png", "Author's risk register (Table 11.1).")


GANTT = [
    ("Willingness-to-pay research", 2026.83, 2027.17, BLUE),
    ("Label & publisher licensing", 2026.83, 2027.5, ORANGE),
    ("Perk partnerships (Live Nation, artists)", 2027.0, 2027.5, ORANGE),
    ("Product build & AI-remix guardrails", 2027.0, 2027.5, BLUE),
    ("Pilot: US + UK test cohorts", 2027.5, 2027.75, AQUA),
    ("Phase 1 launch: 6 markets", 2027.75, 2028.0, AQUA),
    ("Phase 2: 20 more markets", 2028.25, 2028.5, AQUA),
    ("Phase 3: global availability", 2028.75, 2029.0, AQUA),
]


def fig24():
    fig, ax = plt.subplots(figsize=(8, 3.9))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    for i, (lab, s, e, c) in enumerate(GANTT[::-1]):
        ax.barh(i, e - s, left=s, color=c, height=0.5)
    gates = [2027.17, 2027.5, 2027.75, 2028.25, 2028.75]
    for g in gates:
        ax.axvline(g, color=INK2, lw=0.8, ls=":")
    ax.set_yticks(range(len(GANTT)))
    ax.set_yticklabels([g[0] for g in GANTT[::-1]], fontsize=8.5)
    ticks = [2026.75, 2027.0, 2027.25, 2027.5, 2027.75, 2028.0, 2028.25, 2028.5, 2028.75, 2029.0]
    ax.set_xticks(ticks)
    ax.set_xticklabels(["Q4\n2026", "Q1\n2027", "Q2", "Q3", "Q4", "Q1\n2028", "Q2", "Q3", "Q4", "Q1\n2029"], fontsize=8)
    ax.set_xlim(2026.7, 2029.1)
    ax.set_title("Roadmap: blue = build, orange = partners, green = launch; dotted = stage gates")
    save(fig, "fig24_roadmap.png", "Author's implementation plan (Chapter 10).")


def fig25():
    rows = R["options"]["B"]["rows"]
    fig, ax = plt.subplots(figsize=(7.5, 3.6))
    ax.bar([r["year"] for r in rows], [r["attached"] for r in rows], color=ORANGE, width=0.6)
    for r in rows:
        share = r["attached"] / M.BASE[r["year"]]["avg_subs"] * 100
        ax.text(r["year"], r["attached"] + 1, f"{r['attached']:.0f}M\n({share:.1f}% of subs)", ha="center", fontsize=8)
    ax.set_ylim(0, 65)
    ax.set_ylabel("Add-on subscribers, millions")
    ax.set_title("Superfan add-on adoption path (Tencent Music's SVIP reached ~16% in 3 years)")
    save(fig, "fig25_superfan_adoption.png", "Author's model; TME SVIP benchmark from Tencent Music results.")


FORCES = [("Supplier power\n(labels, publishers)", 5), ("Rivalry\n(Apple, YouTube, Amazon)", 4),
          ("Threat of substitutes\n(TikTok, YouTube, radio)", 4), ("Buyer power\n(listeners)", 3),
          ("Threat of new entrants", 2)]


def fig26():
    fig, ax = plt.subplots(figsize=(7.5, 3.4))
    ax.grid(axis="x", color=GRID)
    ax.grid(axis="y", visible=False)
    labs = [f[0] for f in FORCES][::-1]
    vals = [f[1] for f in FORCES][::-1]
    ax.barh(labs, vals, color=[BLUE if v < 4 else ORANGE for v in vals], height=0.55)
    for i, v in enumerate(vals):
        ax.text(v + 0.05, i, ["", "Low", "Low–moderate", "Moderate", "High", "Very high"][v], va="center", fontsize=8.5)
    ax.set_xlim(0, 6)
    ax.set_xticks(range(0, 6))
    ax.tick_params(axis="y", labelsize=8.5)
    ax.set_xlabel("Intensity (1 = weak, 5 = very strong)")
    ax.set_title("Five forces: profit is squeezed from the supply side")
    save(fig, "fig26_five_forces.png", "Author's assessment (Chapter 3).")


if __name__ == "__main__":
    for f in (fig01, fig02, fig03, fig04, fig05, fig06, fig07, fig08, fig09, fig10, fig11, fig12, fig13,
              fig14, fig15, fig16, fig17, fig18, fig19, fig20, fig21, fig22, fig23, fig24, fig25, fig26):
        f()
    print("figures:", len([n for n in os.listdir(FIG) if n.endswith('.png')]))
