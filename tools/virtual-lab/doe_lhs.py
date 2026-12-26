#!/usr/bin/env python3
"""DoE recipe A: Latin Hypercube sweep of a lumped steady-state heater model.

ILLUSTRATIVE model for the recipe only. Not a product result.
T_ss = T_amb + P / (h * A)
Inputs are unit-checked with engcalc --expr before the sweep.
"""
import csv
import numpy as np
from scipy.stats import qmc

N = 64
SEED = 20261226
# variable: (low, high, unit)
VARS = {
    "power_W": (1.0, 6.0, "W"),
    "h_W_m2K": (10.0, 80.0, "W/(m^2*K)"),
    "area_cm2": (20.0, 80.0, "cm^2"),
}
T_AMB_C = 25.0
T_LIMIT_C = 70.0

sampler = qmc.LatinHypercube(d=len(VARS), seed=SEED)
unit = sampler.random(N)
lows = np.array([v[0] for v in VARS.values()])
highs = np.array([v[1] for v in VARS.values()])
pts = qmc.scale(unit, lows, highs)

rows = []
for i, (p, h, a_cm2) in enumerate(pts):
    area_m2 = a_cm2 * 1e-4
    t_ss = T_AMB_C + p / (h * area_m2)
    margin = T_LIMIT_C - t_ss
    rows.append({
        "id": i,
        "power_W": round(p, 4),
        "h_W_m2K": round(h, 4),
        "area_cm2": round(a_cm2, 4),
        "t_ss_C": round(t_ss, 3),
        "margin_C": round(margin, 3),
        "pass": margin >= 0.0,
    })

# Boundary: passing and failing samples closest to zero margin.
passing_near = min((r for r in rows if r["pass"]), key=lambda r: r["margin_C"], default=None)
failing_near = max((r for r in rows if not r["pass"]), key=lambda r: r["margin_C"], default=None)

# Pareto among passing rows only.
# Objectives that conflict: deliver more power, keep more thermal margin.
def dominates(a, b):
    better_or_equal = a["margin_C"] >= b["margin_C"] and a["power_W"] >= b["power_W"]
    strictly = a["margin_C"] > b["margin_C"] or a["power_W"] > b["power_W"]
    return better_or_equal and strictly

passing_rows = [r for r in rows if r["pass"]]
for r in rows:
    r["pareto"] = r["pass"] and not any(dominates(o, r) for o in passing_rows if o is not r)

with open("doe_lhs.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

n_pass = sum(r["pass"] for r in rows)
n_pareto = sum(r["pareto"] for r in rows)
passing = [r for r in rows if r["pass"]]
best = max(passing, key=lambda r: r["margin_C"]) if passing else None
print(f"samples {len(rows)} pass {n_pass} fail {len(rows)-n_pass} pareto {n_pareto}")
if passing_near:
    print(f"nearest pass id {passing_near['id']} margin_C {passing_near['margin_C']} power_W {passing_near['power_W']} h {passing_near['h_W_m2K']} area_cm2 {passing_near['area_cm2']}")
if failing_near:
    print(f"nearest fail id {failing_near['id']} margin_C {failing_near['margin_C']} power_W {failing_near['power_W']} h {failing_near['h_W_m2K']} area_cm2 {failing_near['area_cm2']}")
if best:
    print(f"largest margin id {best['id']} margin_C {best['margin_C']} power_W {best['power_W']} t_ss_C {best['t_ss_C']}")
for r in rows:
    if r["pareto"]:
        print(f"pareto id {r['id']} power_W {r['power_W']} margin_C {r['margin_C']}")
print("wrote doe_lhs.csv")
