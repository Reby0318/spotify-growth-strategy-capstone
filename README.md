# Turning Listeners into Profit: Spotify Growth Strategy Capstone

**Live:** [interactive summary on my portfolio](https://reby0318.github.io/#capstone) · **[Read the full report (PDF)](report/Spotify_Growth_Strategy_Capstone.pdf)**

MBA integrative capstone by **Ting-Yun (Rebecca) Wu**, University of the Cumberlands (October 2026).

**Update, December 2026:** a check against public sources found a few facts the market overtook or the report got wrong (US prices, Reserved, Spotify's add-ons). They are listed, with sources, in [CORRECTIONS.md](CORRECTIONS.md). The submitted report is unchanged.

**Question:** Which growth lever should Spotify lead with in 2027–2031 to grow profit without eroding listener trust or artist relationships?

**Answer:** Launch an optional superfan add-on ("Spotify Encore," ~US$5.99/mo), keep base price rises at inflation, and fix ads within the existing budget.

| Option | 5-yr NPV | Monte Carlo mean | Decision score |
|---|---|---|---|
| A. Price-led | €1.94B | €1.47B | 2.83 |
| **B. Superfan add-on** | **€1.76B** | **€1.50B** | **4.50** |
| C. Ad-led | −€0.10B | −€0.17B | 2.40 |
| D. Platform verticals | €0.12B | €0.08B | 3.05 |

**How close is it?** On money alone, options A and B nearly tie: the add-on beats price rises in only about 51% of simulations. The add-on leads on the decision score because of my judgment-based scores for listener trust, artist relationships, fit and risk. That lead doesn't depend on the exact weights: the add-on ranks first in about 97% of 20,000 random weightings (`analysis/weights_check.py`).

- Report: [`report/Spotify_Growth_Strategy_Capstone.pdf`](report/Spotify_Growth_Strategy_Capstone.pdf) (also `.docx` and `.md`)
- Model: `analysis/model.py` (forecast, NPV, 10,000-run Monte Carlo, CVP, CLV, DCF); data sourced in `analysis/data.py`
- Charts: `figures/` (26 figures, rebuilt by `analysis/charts.py`)
- Outputs: `data/*.csv`

Data: SEC filings (XBRL API), IFPI, MIDiA, Luminate, Goldman Sachs, Deezer, Tencent Music. Assumptions are kept separate from sourced data. Reproduce: `pip install -r requirements.txt && python analysis/model.py && python analysis/charts.py`.
