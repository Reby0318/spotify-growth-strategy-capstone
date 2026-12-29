# Turning Listeners into Profit: Spotify Growth Strategy Capstone

**Live:** [interactive summary on my portfolio](https://reby0318.github.io/#capstone) · **[Read the full report (PDF)](report/Spotify_Growth_Strategy_Capstone.pdf)**

MBA integrative capstone by **Ting-Yun (Rebecca) Wu**, University of the Cumberlands (October 2026).

**Update, December 2026:** a check against public sources found a few facts the market overtook or the report got wrong (US prices, Reserved, Spotify's add-ons). They are listed, with sources, in [CORRECTIONS.md](CORRECTIONS.md). The model and report were also rebuilt with plain arithmetic in place of NPV and simulation; the recommendation did not change.

**Question:** Which growth lever should Spotify lead with in 2027–2031 to grow profit without eroding listener trust or artist relationships?

**Answer:** Launch an optional superfan add-on ("Spotify Encore," ~US$5.99/mo), keep base price rises at inflation, and fix ads within the existing budget.

| Option | Extra operating profit, 2027–2031 | Bad case to good case | Decision score |
|---|---|---|---|
| A. Price-led | €3.34B | −€0.05B to €5.01B | 2.85 |
| **B. Superfan add-on** | **€3.20B** | **−€0.19B to €7.05B** | **4.45** |
| C. Ad-led | −€0.12B | −€1.00B to €0.69B | 2.40 |
| D. Platform verticals | €0.27B | −€0.95B to €2.14B | 3.02 |

**How close is it?** On money alone, options A and B nearly tie: price rises add about 4% more profit over five years, but the add-on earns more every year from 2030 and has the bigger good case. The add-on leads on the decision score because of my judgment-based scores for listener trust, artist relationships, fit and risk. That lead holds under equal weights and with money at 50% of the score; only if money is the *only* criterion do price rises come first (`analysis/weights_check.py`).

**Methods.** Plain arithmetic only: growth rates, five-year sums, percentages, bad/expected/good cases, one-at-a-time what-ifs and a weighted scoring matrix (SUMPRODUCT). No discounting, simulation or statistical models.

- Model in Excel: [`model/Spotify_options_model.xlsx`](model/Spotify_options_model.xlsx). Every number is an input or a formula you can click; change an input and it all recalculates (Excel or Google Sheets).
- Report: [`report/Spotify_Growth_Strategy_Capstone.pdf`](report/Spotify_Growth_Strategy_Capstone.pdf) (also `.docx` and `.md`)
- Same model in Python: `analysis/model.py`, data sourced in `analysis/data.py`; `analysis/build_workbook.py` writes the Excel file
- Charts: `figures/` (25 figures, rebuilt by `analysis/charts.py`)
- Outputs: `data/*.csv`

Data: SEC filings (XBRL API), IFPI, MIDiA, Luminate, Goldman Sachs, Deezer, Tencent Music. Assumptions are kept separate from sourced data. Reproduce: open the workbook, or `pip install -r requirements.txt && python analysis/model.py && python analysis/charts.py`.
