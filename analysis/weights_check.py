"""Does the recommendation depend on how the six criteria are weighted?

Reads the scores saved by model.py and re-ranks the options under 20,000
random weightings. Run: python analysis/weights_check.py (standard library only)
"""
import json
import os
import random

HERE = os.path.dirname(os.path.abspath(__file__))
RUNS = 20_000

with open(os.path.join(HERE, "..", "data", "model_results.json"), encoding="utf-8") as f:
    results = json.load(f)
scores = {name: d["scores"] for name, d in results["decision"].items()}

rng = random.Random(2026)
wins = dict.fromkeys(scores, 0)
for _ in range(RUNS):
    # Exponential draws, scaled to sum to 1, make every mix of weights equally likely.
    w = [rng.expovariate(1) for _ in range(6)]
    total = {name: sum(a * b for a, b in zip(w, s)) for name, s in scores.items()}
    wins[max(total, key=total.get)] += 1

for name, n in wins.items():
    print(f"Option {name} ranks first in {100 * n / RUNS:.1f}% of weightings")
print(f"Add-on beats price rises in {results['p_b_beats_a']} of simulations (on money alone)")
