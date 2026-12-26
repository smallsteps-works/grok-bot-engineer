#!/usr/bin/env python3
"""DoE recipe B: full-factorial CadQuery sweep of a hollow box wall.

ILLUSTRATIVE geometry for the recipe only.
Factors: outer size fixed 30 x 20 x 12 mm. Wall thickness and a through-hole diameter vary.
Checks: solid valid, wall >= minimum, hole fits inside with remaining wall, mass from volume * density.
"""
import csv
import itertools
import cadquery as cq

OUTER = (30.0, 20.0, 12.0)  # mm
WALLS = (1.2, 1.6, 2.0, 2.4, 3.0)  # mm
HOLES = (3.0, 4.0, 5.0, 6.0, 8.0)  # mm
MIN_WALL = 1.5  # mm
DENSITY = 1.24  # g/cm^3, PLA nominal, assumed
MAX_MASS_G = 8.0

rows = []
rid = 0
for wall, hole in itertools.product(WALLS, HOLES):
    outer = cq.Workplane("XY").box(*OUTER)
    inner_x = OUTER[0] - 2 * wall
    inner_y = OUTER[1] - 2 * wall
    inner_z = OUTER[2] - wall  # open? keep a floor: cavity from top
    shell = outer
    if inner_x > 0 and inner_y > 0 and inner_z > 0:
        cavity = (
            cq.Workplane("XY")
            .box(inner_x, inner_y, inner_z)
            .translate((0, 0, wall / 2))
        )
        shell = outer.cut(cavity)
    drilled = shell.faces(">Z").workplane().hole(hole)
    solid = drilled.val()
    vol_mm3 = solid.Volume()
    mass_g = vol_mm3 / 1000.0 * DENSITY
    # remaining wall beside the hole, along the short inner span
    side_wall = (min(inner_x, inner_y) - hole) / 2 if inner_x > 0 and inner_y > 0 else -1
    wall_ok = wall >= MIN_WALL and side_wall >= MIN_WALL
    mass_ok = mass_g <= MAX_MASS_G
    rows.append({
        "id": rid,
        "wall_mm": wall,
        "hole_mm": hole,
        "valid": bool(solid.isValid()),
        "volume_mm3": round(vol_mm3, 2),
        "mass_g": round(mass_g, 3),
        "side_wall_mm": round(side_wall, 3),
        "wall_ok": wall_ok,
        "mass_ok": mass_ok,
        "pass": bool(solid.isValid()) and wall_ok and mass_ok,
    })
    rid += 1

def dominates(a, b):
    # maximize side wall, minimize mass
    return (a["side_wall_mm"] >= b["side_wall_mm"] and a["mass_g"] <= b["mass_g"]
            and (a["side_wall_mm"] > b["side_wall_mm"] or a["mass_g"] < b["mass_g"]))

passing_rows = [r for r in rows if r["pass"]]
for r in rows:
    r["pareto"] = r["pass"] and not any(dominates(o, r) for o in passing_rows if o is not r)

with open("doe_cad_factorial.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"samples {len(rows)} pass {sum(r['pass'] for r in rows)} pareto {sum(r['pareto'] for r in rows)}")
fails = [r for r in rows if not r["pass"]]
print("fail ids", [r["id"] for r in fails])
print("wrote doe_cad_factorial.csv")
