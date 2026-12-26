#!/usr/bin/env python3
"""DoE recipe C: CalculiX load sweep on the verified one-element cube.

ILLUSTRATIVE solver loop only. The cube is the playbook's one-element example,
not a product mesh. Each case writes its own deck, runs ccx, and reads node 7 uz.
"""
import csv
import os
import shutil
import subprocess
from pathlib import Path

CCX = os.environ.get("CCX_BIN") or shutil.which("ccx") or "ccx"
LOADS = [-2.0, -4.0, -6.0, -8.0, -10.0, -12.0, -15.0, -20.0]  # N, node 7, direction 3
LIMIT_UZ = -0.002  # illustrative displacement limit, model units

TEMPLATE = """*NODE, NSET=NALL
1, 0., 0., 0.
2, 1., 0., 0.
3, 1., 1., 0.
4, 0., 1., 0.
5, 0., 0., 1.
6, 1., 0., 1.
7, 1., 1., 1.
8, 0., 1., 1.
*ELEMENT, TYPE=C3D8, ELSET=EALL
1, 1, 2, 3, 4, 5, 6, 7, 8
*MATERIAL, NAME=STEEL
*ELASTIC
210000., 0.3
*SOLID SECTION, ELSET=EALL, MATERIAL=STEEL
*BOUNDARY
1, 1, 3, 0.
2, 2, 3, 0.
4, 2, 3, 0.
5, 3, 3, 0.
*STEP
*STATIC
*CLOAD
7, 3, {load}
*NODE PRINT, NSET=NALL
U
*END STEP
"""

def node7_uz(dat_text):
    lines = dat_text.splitlines()
    for line in lines:
        parts = line.split()
        if len(parts) == 4 and parts[0] == "7":
            return float(parts[3])
    raise RuntimeError("node 7 displacement not found")

rows = []
root = Path("ccx_sweep")
root.mkdir(exist_ok=True)
for i, load in enumerate(LOADS):
    job = root / f"case_{i}"
    job.mkdir(exist_ok=True)
    (job / "cube.inp").write_text(TEMPLATE.format(load=load))
    proc = subprocess.run([CCX, "cube"], cwd=job, capture_output=True, text=True)
    dat = (job / "cube.dat").read_text() if (job / "cube.dat").exists() else ""
    uz = node7_uz(dat) if proc.returncode == 0 and dat.strip() else None
    rows.append({
        "id": i,
        "load_N": load,
        "exit": proc.returncode,
        "uz": None if uz is None else round(uz, 8),
        "pass": uz is not None and uz >= LIMIT_UZ,
    })

with open("doe_ccx_sweep.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader()
    w.writerows(rows)

print(f"samples {len(rows)} pass {sum(r['pass'] for r in rows)} exit_nonzero {sum(r['exit'] != 0 for r in rows)}")
for r in rows:
    print(r)
