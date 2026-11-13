"""Data for the illustrated guide: the curves behind the paper's four figures, computed
as src/notebooks/Model_Comparisons.ipynb computes them (its cells, minus the plotting),
at the estimates in src/estimark/docs/tables/min/*G*_estimate_results.csv, i.e. the
estimates in the paper's table. Writes one JSON file.

Run from the repository root (see README.md in this folder), for example:
    uv run python docs/illustrated-guide/guide_data.py docs/illustrated-guide/guide_data.json
"""
import csv
import json
import sys

import numpy as np

from estimark.estimation import prepare_model

csv.field_size_limit(sys.maxsize)
RESULTS = "src/estimark/docs/tables/min/"
WEALTH_BINS = ["(25,30]", "(30,35]", "(35,40]", "(40,45]", "(45,50]", "(50,55]", "(55,60]",
               "(70,75]", "(75,80]", "(80,85]", "(85,90]", "(90,95]"]
SHARE_BINS = ["(70,75]_port", "(75,80]_port", "(80,85]_port", "(85,90]_port", "(90,95]_port"]
AGES_WEALTH = [28, 33, 38, 43, 48, 53, 58, 73, 78, 83, 88, 93]
AGES_SHARE = [73, 78, 83, 88, 93]


def estimates(run, params):
    with open(RESULTS + f"{run}_estimate_results.csv") as f:
        d = {r[0]: r[1] for r in csv.reader(f) if len(r) > 1}
    return [float(d[p]) for p in params]


def curves(moments):
    return ([float(moments[b]) for b in WEALTH_BINS], [float(moments[b]) for b in SHARE_BINS])


out = {"ages_wealth": AGES_WEALTH, "ages_share": AGES_SHARE, "models": {}, "beliefs": {}}
specs = {
    "LCP": ("Portfolio", "PortfolioG", ["CRRA"]),
    "WarmGlow": ("WarmGlowPortfolio", "WarmGlowPortfolioG", ["CRRA", "BeqMPC", "BeqInt"]),
    "TRP": ("WealthPortfolio", "WealthPortfolioG", ["CRRA", "WealthShare"]),
}
sims = {}
for key, (agent, run, params) in specs.items():
    _, emp, _, _, sim, _ = prepare_model(agent, params)
    est = estimates(run, params)
    w, s = curves(sim(est))
    out["models"][key] = {"params": dict(zip(params, est)), "wealth": w, "share": s}
    sims[key] = sim
    out["data"] = {"wealth": curves(emp)[0], "share": curves(emp)[1]}
    print(key, "done", flush=True)

# The Warm-Glow model with its bequest motive turned off (bequest intercept + 1000).
wg = out["models"]["WarmGlow"]["params"]
w, _ = curves(sims["WarmGlow"]([wg["CRRA"], wg["BeqMPC"], wg["BeqInt"] + 1000.0]))
out["models"]["WarmGlowNoBequest"] = {"wealth": w}
print("no-bequest done", flush=True)

# Subjective stock beliefs: estimates made under pessimistic beliefs, simulated under
# those beliefs and under the true return distribution.
for key, (agent, run, params) in [("WarmGlow", specs["WarmGlow"]), ("TRP", specs["TRP"])]:
    _, _, _, _, sim_stock, _ = prepare_model(f"{agent}(Stock)", params)
    est = estimates(f"{run}(Stock)", params)
    _, s_subj = curves(sim_stock(est))
    _, s_true = curves(sims[key](est))
    out["beliefs"][key] = {"params": dict(zip(params, est)), "share_subjective": s_subj, "share_correct": s_true}
    print(key, "beliefs done", flush=True)

with open(sys.argv[1], "w") as f:
    json.dump(out, f, indent=1)
print("wrote", sys.argv[1])
