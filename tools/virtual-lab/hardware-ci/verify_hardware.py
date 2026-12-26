#!/usr/bin/env python3
"""Hardware CI recipe. One command, exit 0 only if every gate passes.

Run with your CadQuery Python interpreter, which also has the stdlib needed here:
  python3 verify_hardware.py
"""
import csv
import json
import os
import subprocess
import sys
from pathlib import Path

import cadquery as cq
import design

ROOT = Path(__file__).resolve().parent
ENGCALC = os.environ.get("ENGCALC_BIN") or str(ROOT.parents[1] / "engcalc")

def intersection_volume(a, b):
    inter = a.intersect(b)
    solids = inter.solids().vals()
    if not solids:
        return 0.0
    return sum(s.Volume() for s in solids)

def rss_mm():
    proc = subprocess.run(
        [ENGCALC, "--rss", "0,0.10mm", "0,0.05mm", "0,0.02mm", "0,0.03mm"],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stdout + proc.stderr)
    for line in proc.stdout.splitlines():
        if line.strip().startswith("rss_tol:"):
            # Example: rss_tol: +/-0.1174734012 mm   range [...]
            token = line.split("+/-", 1)[1].split()[0]
            return abs(float(token)), line.strip()
    raise RuntimeError("RSS line not found:\n" + proc.stdout)

def bom_cost():
    total = 0.0
    with open(ROOT / "bom.csv", newline="") as f:
        for row in csv.DictReader(f):
            total += float(row["qty"]) * float(row["unit_cost_usd"])
    return total

def main():
    limits = json.loads((ROOT / "limits.json").read_text())
    part = design.build()
    solid = part.val()
    mass_g = solid.Volume() / 1000.0 * design.DENSITY_G_CM3
    interference = intersection_volume(part, design.pin())
    stack, stack_line = rss_mm()

    # Illustrative thermal margin, same lumped model as the DoE recipe.
    # Values are assumed inputs, labeled as such.
    power_w, h, area_cm2, t_amb, t_limit = 2.0, 25.0, 40.0, 25.0, 70.0
    t_ss = t_amb + power_w / (h * area_cm2 * 1e-4)
    thermal_margin = t_limit - t_ss

    cost = bom_cost()
    checks = [
        ("solid_valid", bool(solid.isValid()), True),
        ("min_wall_mm", design.WALL, design.WALL >= limits["min_wall_mm"]),
        ("mass_g", round(mass_g, 3), mass_g <= limits["max_mass_g"]),
        ("interference_mm3", round(interference, 4), interference <= limits["max_interference_mm3"]),
        ("stack_rss_mm", round(stack, 4), stack <= limits["max_stack_rss_mm"]),
        ("thermal_margin_C", round(thermal_margin, 3), thermal_margin >= limits["min_thermal_margin_C"]),
        ("bom_usd", round(cost, 2), cost <= limits["max_bom_usd"]),
    ]
    failed = False
    for name, value, ok in checks:
        status = "PASS" if ok else "FAIL"
        if not ok:
            failed = True
        print(f"{status} {name} {value}")
    print("rss_line", stack_line)
    if failed:
        print("HARDWARE_CI FAIL")
        return 1
    print("HARDWARE_CI PASS")
    return 0

if __name__ == "__main__":
    sys.exit(main())
