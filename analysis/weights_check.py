"""Does the recommendation depend on how the six criteria are weighted?

Re-scores the four options under four sets of weights (a weighted average,
like SUMPRODUCT in Excel) and prints which option ranks first under each.
Run: python analysis/weights_check.py (standard library only)
"""
import model as M

R = M.run()
for name, w in R["weight_check"].items():
    scores = ", ".join(f"{k} {v:.2f}" for k, v in w["totals"].items())
    print(f"{name:32s} {scores}   ranks first: {M.OPTIONS[w['first']][0]}")
