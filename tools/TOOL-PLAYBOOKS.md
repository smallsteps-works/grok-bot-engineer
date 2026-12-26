# Engineering tool playbooks

Literal directions for the engineering tools on this shared computer, plus the benchtop measurement protocol. Review the matching playbook just in time. Do not re-read every playbook on every task.

Index: [Repo home](../README.md) · [Manual](../ENGINEERING_BOT_MANUAL.md) · [Ontology](../ONTOLOGY.md) · [Team protocol](../TEAM-OPTIMIZATION-PROTOCOL.md) · [Open-Source Toolchain Atlas](OPEN-SOURCE-TOOLCHAINS.md) · [Virtual lab and execution](../VIRTUAL-LAB-AND-EXECUTION.md) · [Calculator setup](README.md)

Inventory date: 2026-12-26. Commands below were run on this computer unless a line says otherwise.

## 0. Mandatory 3-step Tool Review Ritual

1. **Before the first invocation of a tool in a task**, read that tool's playbook section (about 10 lines of commands and gotchas). Do not start from memory of a flag.
2. **After the run**, verify the output deterministically: exit code, units, and the printed value or file. A zero exit code is not enough if the number has the wrong unit or the file is empty.
3. **If you discover a new gotcha or a better command**, patch this file immediately, with the command you actually ran and the result. Do not leave the correction only in a project note.

Review again after any tool failure, before the retry. That is the continuing-education loop. Blind re-reading of every playbook wastes context; see [TEAM-OPTIMIZATION-PROTOCOL.md](../TEAM-OPTIMIZATION-PROTOCOL.md).

## Verified tool stack & environment variables

| Tool | Status | How to invoke |
|---|---|---|
| `engcalc` | Installed | `./tools/engcalc` |
| Qalculate! `qalc` 5.5.2 | Installed on PATH | `qalc` |
| Engineering venv | Installed: Python 3.13.5, NumPy 2.5.5, SciPy 1.18.1, SymPy 1.14.0, Pint 0.26.2, uncertainties 3.2.3, mpmath 1.3.0 | `./tools/venv/bin/python` or `engcalc --py` |
| CadQuery 2.8.0, OCP 7.9.3.1 | Installed, not on PATH | `$CAD_PYTHON` (e.g., `./venv-cad/bin/python`, CadQuery 2.8.0) |
| trimesh 5.2.2, shapely 2.2.0, matplotlib 3.11.2 | Installed in system `python3` and in `$CAD_VENV`. **Not** in the engcalc venv. | `python3` |
| manifold3d | Installed for system Python. trimesh boolean engines: `manifold`. | `python3` |
| FreeCAD 26.3.0 | Installed, **not on PATH** | `$FREECADCMD` |
| CalculiX `ccx` 2.23 | Bundled with FreeCAD, **not on PATH** | `$CCX` |
| Gmsh 4.15.2 | Bundled with FreeCAD, **not on PATH** | `$GMSH` |
| Blender 4.5.17 LTS | Installed, **not on PATH** | `$BLENDER` |
| AnkusDrive 0.6.0 | Installed at `~/.local/bin/ankusdrive`. Works only when `ANKUSDRIVE_FREECADCMD` points at the bundled FreeCAD. Without that variable it looks for `~/.local/bin/freecadcmd` and fails. | `ANKUSDRIVE_FREECADCMD=$FREECADCMD ankusdrive ping` |
| ffmpeg 7.1.6 | Installed on PATH | `ffmpeg` |
| gcc 14.2.0 | Installed. `g++` is not installed. | `gcc` |
| Python `unittest` | Installed (stdlib) | `python3 -m unittest` |
| Node v24.24.0 test runner | Installed | `node --test` |
| Rust `cargo` / `rustc` 1.85.1 | Installed | `cargo test` |
| jq | Installed | `jq` |
| OpenSCAD | **Not installed.** `openscad` is not on PATH and no binary was found. apt candidate exists (2021.01-8) but was not installed. | Do not write OpenSCAD commands as if they run here. Use CadQuery. |
| ngspice | **Not installed.** apt candidate exists (44.2) but was not installed. | SPICE is an external or future install. |
| gnuplot | **Not installed** | Use matplotlib. |
| pytest, hypothesis, ruff, mypy | **Not installed** | Use `unittest` or `node --test`. |
| KiCad, PlatformIO, ARM GCC | **Not installed** | External. |
| build123d | **Not installed** | Use CadQuery. |
| OrcaSlicer | Present at `<orca-dir>/bin/orca-slicer`, **does not start**: missing `libmspack.so.0`. | Do not rely on it until the library is fixed. |
| FrontISTR | Present at `<frontistr-dir>/install/bin/fistr1`, **does not start**: missing `libmetis.so.5`. | Use CalculiX `ccx`. |
| CFD solver | **Not installed** | Do not claim a CFD result from this computer. |
| pyvista | Optional project-local venv only; not in the shared `engcalc` venv. | Install in a project-local venv if needed, or render with Blender / matplotlib. |

`freecad`, `freecadcmd`, `ccx`, `gmsh`, and `blender` are absent from PATH. Calling those bare names fails even though the binaries exist.

System `python3` has trimesh and matplotlib, but not SymPy or Pint. The engcalc venv has SymPy and Pint, but not trimesh or CadQuery. Pick the interpreter named in the playbook.

## 1. engcalc

Path: `./tools/engcalc`.

Exit codes: `0` ok, `2` usage error, `3` calculation or unit error, `4` Pint and Qalculate disagree.

```bash
E=./tools/engcalc
$E --versions
$E --expr "5 mm + 2 cm"
$E --expr "24 V * 2 A to W"
$E --expr "20 degC to K"
$E --sym "diff(x**3, x)"
$E --sym "solve(x**2 - 2, x)"
$E --rss 10mm,0.10mm 2mm,0.05mm
$E --py "import numpy as np; print(np.sqrt(2))"
$E --py /path/to/script.py
```

Verified 2026-12-26:

- `--versions` prints qalc 5.5.2 and the library versions, exit 0.
- `--expr "20 degC to K"` prints `293.15 K` and `agree`, exit 0.
- `--rss 10mm,0.10mm 2mm,0.05mm` prints nominal `12 mm`, worst-case `+/-0.15 mm`, RSS `+/-0.1118033989 mm`, exit 0.
- `--sym "diff(x**3, x)"` prints `3*x**2`.
- `tools/test_engcalc.py` via `--py`: **30 passed, 0 failed**.
- `--expr "20 degC + 5 K"` is rejected, exit 3 (offset temperature).

### Temperature-difference gotcha

Do **not** trust a Celsius difference converted with `--expr`.

Verified:

```bash
$E --expr "(220 degC - 40 degC) to K"
# prints 180 K, then: DISAGREE: qalc gave '453.15 K', pint gave 180 K
# exit 4
```

Qalculate treats that Celsius subtraction as an absolute temperature. Pint treats it as a difference. The cross-check correctly fails.

Safe method: convert each absolute temperature to kelvin in Python, then subtract. A difference already expressed in kelvin is fine.

```bash
$E --py "import pint
ureg = pint.UnitRegistry()
a = ureg.Quantity(220, 'degC').to('K')
b = ureg.Quantity(40, 'degC').to('K')
print(a - b)"
# 180.0 kelvin

$E --expr "493.15 K - 313.15 K"
# 180 K, agree, exit 0
```

`(220 degC to K) - (40 degC to K)` is a syntax error (exit 3). Do not use `to` inside parentheses.

### Dual-engine check

`--expr` is accepted only when Pint accepts the units and, when the results are comparable, Qalculate agrees. Exit 4 means stop and rewrite the expression. Do not pick the engine you prefer.

`--rss` arguments are `value,tolerance`, same dimension. Mixed units are rejected.

Use `engcalc` for physics bounds, conversions, symbolic algebra, tolerance stacks, and sweeps. Use CAD for volume, bounding box, clearance, and interference. See the decision table in [README.md](../README.md).

### Three-check sanity pattern

Use this at each phase gate to audit a detailed CAD, FEA, or sweep result with a different, simpler method. Why, and the record format: [ENGINEERING_BOT_MANUAL.md, Section 4.11](../ENGINEERING_BOT_MANUAL.md#411-recurrent-overview-estimate-audit--test-to-failure-margin-discovery).

Verified on the illustrative pendulum-period candidates:

```bash
# Run from the repository root
E=./tools/engcalc

# 1. Units: a period must be a time.
$E --expr "2*pi*sqrt(9.80665 m/s^2 / 1 m) to s"
# error: cannot convert result 1/s to s: incompatible units
# exit 3  -> reject the candidate

# 2. Limiting case: released from rest at 90 degrees.
$E --sym "limit(2*pi*sqrt(l/g)*cos(theta0), theta0, pi/2)"
# 0  -> swings in zero time -> reject the candidate

# 3. Independent size estimate: a 1 m pendulum takes about 2 s.
$E --expr "2*pi^3*sqrt(1 m / 9.80665 m/s^2) to s"
# 19.80246598 s  -> about 10x too large -> reject the candidate
$E --expr "2*pi*sqrt(1 m / 9.80665 m/s^2) to s"
# 2.006409293 s  -> survives
```

All three checks in one script:

```bash
./tools/engcalc --py tools/virtual-lab/overview_estimate_check.py
```

Verified output, exit 0:

```text
REJECT 2*pi*sqrt(g/l) | units FAIL | limit ok (no angle term) | size FAIL (19.676153689168313 1/s is not a time)
REJECT 2*pi*sqrt(l/g)*cos(theta0) | units ok | limit FAIL (T(theta0=90deg) -> 0) | size FAIL (0.0000 s, ratio 0.000)
REJECT 2*pi^3*sqrt(l/g) | units ok | limit ok (no angle term) | size FAIL (19.8025 s, ratio 9.870)
SURVIVES 2*pi*sqrt(l/g) | units ok | limit ok (no angle term) | size ok (2.0064 s, ratio 1.000)
```

Script: [tools/virtual-lab/overview_estimate_check.py](virtual-lab/overview_estimate_check.py). Replace the candidates, the reference value, and the limiting case for the project. Keep the disagreement tolerance (default factor of 3) written before the comparison.

Notes:

- Exit 3 on a `to <unit>` conversion is a units failure of the result, not a tool failure. Read the message before retrying.
- Only apply a limiting case inside, or at the edge of, the range the model claims. The small-angle period is not refuted by a 90 degree release.
- The independent estimate must come from a different method than the detailed model. Re-running the same model with more digits is not an independent check.

## 2. Parametric CAD and B-rep verification

Interpreter: `$CAD_PYTHON` (CadQuery 2.8.0).

OpenSCAD is not installed. FreeCAD is available headless at the path in the inventory.

### Build, export, measure

```bash
$CAD_PYTHON - << 'PY'
import cadquery as cq
box = cq.Workplane("XY").box(20, 10, 5)
solid = box.val()
print("valid", solid.isValid(), "volume_mm3", solid.Volume())
bb = solid.BoundingBox()
print("bbox_mm", bb.xlen, bb.ylen, bb.zlen)
cq.exporters.export(box, "box.step")
cq.exporters.export(box, "box.stl")
PY
```

Verified: valid solid, volume 1000 mm³, bounding box 20 × 10 × 5 mm, STEP and STL written.

### Boolean interference

```python
import cadquery as cq

def intersection_volume(a, b):
    inter = a.intersect(b)
    solids = inter.solids().vals()
    if not solids:
        return 0.0
    return sum(s.Volume() for s in solids)
```

Verified:

- Two 10 mm cubes offset by 8 mm: intersection volume 200 mm³.
- Same cubes offset by 12 mm: intersection volume 0, no solids.
- Clearance pin (radius 2.8 mm) in a 6 mm hole: intersection 0.
- Fat pin (radius 3.4 mm) in that hole: intersection about 32.17 mm³.

An empty intersection can have no solids. Do not call `.Volume()` on a missing solid without checking.

**Verified gotcha (CadQuery box centering):** A CadQuery `Workplane("XY").box(x, y, z)` is centered on XY and Z, so its Z range runs from `-z/2` to `+z/2`. A mating pin or shaft extruded from `z = 0` can miss part or all of the solid and report false zero interference. Always place the mating solid in the same coordinate frame (e.g., `.workplane(offset=-z/2).circle(r).extrude(z)`) before trusting a zero interference result.

### Move-and-subtract assemblability

Translate the moving part along its assembly vector and measure intersection with the rest at several distances. If intersection volume becomes positive, that straight-line path collides.

Verified headed-pin case: a head larger than the hole has zero interference while seated, then collides when withdrawn in +Z (about 50 mm³ at 1 mm, about 101 mm³ at 2 mm), and withdraws freely in −Z. A clearance pin withdraws in +Z with zero intersection.

Cutting the rest by the moved part is equivalent: the remaining volume drops only when the moved part overlaps the rest. Prefer the intersection volume; it is the collision itself.

A straight-line check does not prove a path that must rotate or tilt. Say which vector was tested.

### FreeCAD headless read of STEP

```bash
$FREECADCMD -c "import Part; s=Part.Shape(); s.read('box.step'); print(s.Volume, s.isValid()); bb=s.BoundBox; print(bb.XLength, bb.YLength, bb.ZLength)"
```

Verified on the CadQuery STEP: volume 1000, valid, bounding box 20 × 10 × 5. FreeCAD prints STEP-loading trace lines; read the printed numbers, and check the exit code.


### AnkusDrive (FreeCAD CLI)

AnkusDrive 0.6.0 is installed, but it does not find FreeCAD by itself. Set the bundled FreeCAD path.

```bash
export QT_QPA_PLATFORM=offscreen
export ANKUSDRIVE_FREECADCMD=$FREECADCMD
ankusdrive ping
ankusdrive box --w 20 --d 10 --h 5 -o part.FCStd
ankusdrive export part.FCStd -o part.step
```

Verified 2026-12-26: `ping` returned `ping=pong freecad=26.3.0`. A 20 × 10 × 5 mm box was written and exported to STEP. FreeCAD then read that STEP as a valid solid of volume 1000 mm³.

Without `ANKUSDRIVE_FREECADCMD`, `box` and `export` fail with `FileNotFoundError` for `~/.local/bin/freecadcmd`. Prefer CadQuery for scripted B-rep checks. Use AnkusDrive when the job is a FreeCAD document or a STEP export from `.FCStd`.

### Mesh check with trimesh

Use system `python3` or `$CAD_PYTHON`, not the engcalc venv.

```bash
python3 - << 'PY'
import trimesh
m = trimesh.load("box.stl")
print("watertight", m.is_watertight, "volume", m.volume, "extents", m.extents)
a = trimesh.creation.box(extents=(10, 10, 10))
b = trimesh.creation.box(extents=(10, 10, 10))
b.apply_translation((8, 0, 0))
inter = trimesh.boolean.intersection([a, b], engine="manifold")
print("overlap", inter.volume)
PY
```

Verified: STL watertight, volume 1000, extents 20 × 10 × 5. Mesh overlap 200. Separated boxes: overlap volume 0.

Mesh booleans are approximate compared with B-rep. Prefer CadQuery for clearance claims. Use trimesh for STL sanity (watertight, extents, volume).

A CAD pass is not a physical test. See `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md`.

## 3. Numerical physics, thermal, control, and tolerance simulation

Run scripts with `engcalc --py` so NumPy, SciPy, SymPy, Pint, and uncertainties are present.

```bash
./tools/engcalc --py "from scipy.integrate import solve_ivp
sol = solve_ivp(lambda t, y: -(y - 25) / 30.0, [0, 60], [200.0], t_eval=[0, 30, 60])
print(sol.success, sol.y[0])"
```

Verified: success, temperatures about `[200, 89.35, 48.70]` for that first-order cooling example. This is a model, not a measurement.

```bash
./tools/engcalc --py "from uncertainties import ufloat
x = ufloat(10.0, 0.1)
print(x**2)"
```

Verified: `100.0+/-2.0`.

Parameter sweep pattern:

```bash
./tools/engcalc --py "import numpy as np
for t in (0.05, 0.10, 0.20):
    print(t, t**2)"
```

Rules:

- Put units in the model notes. SciPy itself does not check units. Check the inputs with `--expr` first.
- Freeze the scorer before tuning. See `systems-and-ai/02-simulation-and-deterministic-verification.md`.
- Label the result simulated.
- Sensitivity: change one input across its tolerance and record the change in the metric. Do not do that arithmetic by hand.

Plots: system `python3` has matplotlib. The engcalc venv does not.

```bash
python3 - << 'PY'
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
plt.plot([0, 1], [0, 1])
plt.savefig("plot.png")
PY
```

Verified: `plot.png` written.

## 4. Mesh and FEA: Gmsh + CalculiX

```bash
GM=$GMSH
CCX=$CCX
$GM --version    # 4.15.2
$CCX -v          # Version 2.23
```

Verified mesh:

```bash
$GM beam.geo -3 -o beam.msh -format msh2
```

A 20 × 4 × 4 box meshed to 110 nodes and 530 elements.

CalculiX gotchas verified:

- `*CLOAD` must be inside `*STEP`. Outside the step, ccx exits 201.
- `*NODE PRINT, NSET=NALL` fails to print if `NALL` was not defined. Define `*NODE, NSET=NALL`.
- A finished job can still have an empty `.dat` if the print request was rejected. Read the log for `WARNING` and `ERROR`, and confirm the `.dat` or `.frd` contains numbers.

A one-element cube static solve exited 0 and wrote displacements to `cube.dat` after `NALL` was defined. That proves the solver runs. It is not a product analysis.

FrontISTR is present but does not start (missing `libmetis.so.5`). ngspice is not installed, so there is no SPICE playbook command that runs here.

## 5. Visual render inspection

Numbers miss upside-down parts and floating bosses. Render and look at the image.

Blender headless, verified:

```bash
$BLENDER --background --factory-startup --python-expr '
import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.wm.stl_import(filepath="./box.stl")
bpy.ops.object.camera_add(location=(40, -40, 30), rotation=(1.1, 0, 0.8))
bpy.context.scene.camera = bpy.context.object
bpy.ops.object.light_add(type="SUN", location=(10, -10, 20))
scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.render.resolution_x = 320
scene.render.resolution_y = 240
scene.render.filepath = "/tmp/box_blender.png"
bpy.ops.render.render(write_still=True)
'
```

Verified: imported object `box`, wrote a PNG. Use the project's own STL path. Inspect front, side, top, isometric, and a section before calling CAD done.

Matplotlib can also draw an STL with system `python3` (`mpl_toolkits.mplot3d`). Verified on the same box STL. Blender is the clearer inspection render.

## 6. Software and firmware verification

Write a short `verify.md` in the project: the exact commands to build, run, and check each critical path, and the expected result.

Available runners:

```bash
python3 -m unittest discover -v
node --test
cargo test
python3 -m py_compile path/to/file.py
```

Verified: `python3 -m unittest` ran one passing test. `node --test` ran one passing test. `python3 -m py_compile` succeeded on `tools/test_engcalc.py`.

Not installed: pytest, hypothesis, ruff, mypy, cppcheck. Do not put those commands in a verify contract unless they are installed first.

Rules:

- Freeze the oracle. Do not edit the test to make a failing design pass.
- Test invariants, not only the happy path.
- A model does not grade its own code.
- Firmware safety claims need a fault case: sensor loss, hang, and the safe state.

## 7. Benchtop physical test and measurement

This is a physical protocol. The shared computer cannot measure a part.

1. Name the success metric and the pass/fail limit before the test.
2. Name the one physics risk the test can falsify.
3. Record instrument, resolution, and calibration or a known reference. A caliper reading is a measurement. A CAD dimension is not, unless it was taken from a measured host.
4. Measure the real host. Placeholder dimensions stay labeled placeholder.
5. Temperature: say whether the reading is contact thermocouple or IR, the surface, and the emissivity assumption for IR. Cross-check the sensor against the datasheet range.
6. Electrical: multimeter range, and whether the circuit was powered. Do not infer a cutoff works because the schematic shows one.
7. Photograph or otherwise record the setup and the result.
8. Write an autopsy if the test fails or surprises:

```text
Date:
Article / version:
Metric and limit:
Instrument and resolution:
Measured value:
Pass/fail:
What failed:
Suspected cause:
What this rules out:
Next cheapest test:
Playbook or chapter to patch:
```

9. If the test reveals a tool gotcha, patch this file. If it reveals a design failure mode, add it to the project log and, if it is general, to `hardware/06-hardware-failure-modes-and-red-teaming.md`.

Do not spend money on instruments, prints, or parts without approval. Finish unblocked analysis first and list what is waiting.

## 8. DoE parametric sweep recipe

Use this when [VIRTUAL-LAB-AND-EXECUTION.md](../VIRTUAL-LAB-AND-EXECUTION.md) calls for a 50–100 variation sweep, or when a CAD, physics, or BOM change must pass Hardware CI.

Verified runnable recipes live in `tools/virtual-lab/` (illustrative models, not product results):

```bash
cd tools/virtual-lab
../engcalc --py doe_lhs.py
# samples 64 pass 57 fail 7 pareto 6

python3 doe_cad_factorial.py    # run in your CadQuery Python environment
# samples 25 pass 20 pareto 5

python3 doe_ccx_sweep.py        # uses ccx on PATH, or set CCX_BIN=/path/to/ccx
# 8 CalculiX cases, all exit 0, 7 pass, 1 fail

cd hardware-ci
python3 verify_hardware.py      # run in your CadQuery Python environment
# HARDWARE_CI PASS, exit 0
```

- **Latin Hypercube:** `scipy.stats.qmc.LatinHypercube` in the `engcalc` environment. Always record the seed.
- **Factorial:** `itertools.product` in CadQuery. A discrete grid may be smaller than 50 if the levels already cover the space; state that explicitly.
- **CalculiX:** one deck per case. Keep `*CLOAD` inside `*STEP`, and define `NSET=NALL`.
- Compute Pareto membership on passing rows only.
- A sweep does not pass the sim-to-real calibration gate by itself.

Gotcha: a CadQuery box is centered, so Z runs from `-height/2` to `+height/2`. A mating pin extruded from `z = 0` can miss the solid and report zero interference.

Full procedure, hypotheses, calibration threshold, ICD tables, and the failure-log format: [VIRTUAL-LAB-AND-EXECUTION.md](../VIRTUAL-LAB-AND-EXECUTION.md).

## 9. Open-Source EDA: Custom Silicon (RTL-to-GDSII) & PCB/ECAD/SPICE

Status: **Install-on-Demand / Reference** (verify tool availability with `which <tool>` before invoking). Full 13-domain tool catalog: [OPEN-SOURCE-TOOLCHAINS.md](OPEN-SOURCE-TOOLCHAINS.md).

### Digital RTL Lint, Simulation & Formal Gate (ASIC / FPGA)

```bash
# 1. Strict SystemVerilog lint (fail on warnings)
verilator --lint-only -Wall top.sv

# 2. Quick 4-state Verilog simulation (Icarus Verilog)
iverilog -g2012 -o sim.vvp tb_top.sv top.sv && vvp sim.vvp

# 3. Python cocotb regression suite (drives Verilator or Icarus)
SIM=verilator pytest -q test_top.py

# 4. Formal verification (SymbiYosys BMC + induction)
sby -f top.sby

# 5. RTL synthesis sanity check (Yosys)
yosys -p "read_verilog -sv top.sv; synth -top top; stat"
```

### Automated RTL-to-GDSII ASIC Flow (LibreLane / OpenROAD / KLayout)

```bash
# Run full RTL-to-GDSII flow on SKY130 or IHP SG13G2 (Dockerized or Nix shell)
librelane --dockerized config.json

# Batch GDSII DRC verification (KLayout headless)
klayout -b -r sky130A_mr.drc -rd input=runs/latest/final/gds/top.gds -rd report=drc.lyrdb

# Batch LVS comparison (Netgen)
netgen -batch lvs "extracted.spice top" "schematic.spice top" sky130A_setup.tcl lvs_report.out
```

### Headless PCB-as-Code & SPICE Verification Gate

```bash
# Code-first PCB compilation (atopile -> KiCad)
ato build

# KiCad headless ERC, DRC, Gerber & 3D STEP export (fail CI on any violation)
kicad-cli sch erc --exit-code-violations --output erc.rpt board.kicad_sch
kicad-cli pcb drc --exit-code-violations --output drc.rpt board.kicad_pcb
kicad-cli pcb export step --subst-models --output board.step board.kicad_pcb

# Batch SPICE simulation (ngspice)
ngspice -b -o sim.log circuit.cir
```

Gotchas:
- **Verilator is 2-state by default:** uninitialized `X` propagation can hide reset bugs — always pair with 4-state Icarus Verilog or `--x-initial unique`.
- **Analog SPICE signoff:** never trust a single nominal corner; sweep Process-Voltage-Temperature (PVT) corners and component tolerances.
- **PCB-to-Enclosure CI:** import `board.step` from `kicad-cli` directly into your CadQuery/FreeCAD enclosure interference check so tall capacitors, USB connectors, and mounting holes cannot collide.

## 10. Electric-motor 2D FEM (coilEM)

Use this when the design question is motor torque, torque ripple, or a 2D magnetic field, and a Linux headless solve is required. Pyleecan remains a broader machine-design framework, but its FEMM magnetostatic coupling is Windows-only and PyPI 1.5.2 requires Python `<3.11`.

```bash
pip install coilem gmsh
coilem check design.json
coilem solve design.json --quality quick --analyses torque --out result.json --progress none
```

Checked on coilEM 0.6.2 with the bundled LRK 12s14p reference design: `coilem check` exited 0, and `coilem solve --quality quick --analyses torque` exited 0 in about 21 s.

Gotchas:

- Gmsh is required. If Python cannot load Gmsh because `libGLU.so.1` is missing, set `LD_LIBRARY_PATH` to a directory that already contains that library, then retry.
- On that LRK 12s14p quick solve, weighted-stress average torque was 0.0526 N·m, while the energy and coenergy finite-difference averages in the same result were about -0.0027 N·m. Do not trust one torque method. Compare the methods, and calibrate against a measurement or an independent model before using the number.
- coilEM 0.6.2 is a developer preview. Re-read `coilem solve --help` after an upgrade.
- A solved field is a model, not a dyno measurement.

## 11. NVIDIA Warp (CPU-first differentiable kernels)

Use this when a project needs a custom, batched, or differentiable physics/geometry kernel (particle systems, contact or spring models, parameter gradients for optimization) and a ready simulator is not the right fit. Warp is a kernel framework, not a simulator. For robot contact dynamics, start from MuJoCo and treat Warp/MuJoCo Warp as candidates pending the queued competitive benchmark.

```bash
python3 -m venv .venv-warp && . .venv-warp/bin/activate
pip install warp-lang          # warp-lang 1.20.1 needs Python >= 3.11
python -c "import warp as wp; wp.init(); print(wp.__version__, wp.get_devices())"
```

CPU-first pattern (run headless; check every result against an analytical formula):

```python
import warp as wp

wp.init()
print(wp.get_devices(), wp.get_cuda_devices())   # CPU-only host: ['cpu'], []

@wp.kernel
def spring_step(x: wp.array(dtype=float), v: wp.array(dtype=float),
                k: float, m: float, dt: float):
    i = wp.tid()
    v[i] = v[i] + (-k / m * x[i]) * dt      # semi-implicit Euler
    x[i] = x[i] + v[i] * dt

x = wp.array([0.01], dtype=float, device="cpu")
v = wp.zeros(1, dtype=float, device="cpu")
wp.launch(spring_step, dim=1, inputs=[x, v, 200.0, 0.5, 1.5707963e-5], device="cpu")
wp.synchronize_device("cpu")
```

Verified on warp-lang 1.20.1, Python 3.13.5, NumPy 2.5.5, CPU-only Linux x86-64 (8 cores, no NVIDIA driver, no CUDA device):

- Devices reported: `['cpu']`, CUDA devices `[]`. Startup prints `Warp CUDA warning: Could not find or load the NVIDIA CUDA driver. GPU execution will not be available.` and `CUDA driver not available`. This warning is expected on a CPU-only host.
- Spring-mass (m = 0.5 kg, k = 200 N/m, x0 = 0.01 m, 20,000 semi-implicit Euler steps = one period): x = 0.0100000016 m vs analytical 0.01 m; energy drift 3.3e-7 relative.
- Free fall, 1,000,000 particles, 1,000 steps of 1 ms: z = -4.90822077 m vs the exact semi-implicit-Euler result -4.908228325 m (max error 7.6e-6 m, float32 rounding); continuous -0.5·g·t² = -4.903325 m. Throughput about 1.3–1.5 ms per step for 1M particles on CPU.
- Gradient: `wp.Tape` gave dE/dk = 4.99999987e-05 for E = 0.5·k·x², vs analytical 0.5·x0² = 5e-05.
- Timing: first launch of a kernel compiles it (about 1.9 s for the spring kernel, 0.23–0.28 s for the others). A later process loads the cached kernel in about 2 ms. Whole smoke script about 2.1–2.3 s warm. Peak memory about 206 MB.
- `wp.get_device("cuda:0")` on this host raises `ValueError: Invalid device identifier: cuda:0`. Catch it and fall back to `"cpu"`.
- `import warp.fem` succeeded on CPU; FEM accuracy was not tested.

Gotchas:

- **Kernel cache:** compiled kernels are cached per Warp version (default under the user cache directory; override with `WARP_CACHE_PATH`). Budget the first-compile latency in CI, and do not count it as simulation time.
- **float32 by default:** `float` and `wp.vec3` are single precision. Use `wp.float64` / `wp.vec3d` when a tolerance check needs more digits, and compare against the discrete scheme actually integrated, not only the continuous formula.
- **Device choice:** pass `device="cpu"` explicitly on hosts without an NVIDIA GPU. GPU performance claims from posts or vendors are unverified here.
- **License:** Warp is Apache-2.0, but the wheel bundles third-party components (CUDA runtime pieces, LLVM, and others) under their own licenses listed in the package.
- A Warp result is a model. Calibrate contact, friction, and damping against a physical measurement before trusting it (sim-to-real gate).

## After a failure

1. Record the command, exit code, and stderr.
2. Re-read this tool's section.
3. Check the inventory: the tool may be off PATH, missing a library, or in a different Python environment.
4. Retry only after the cause is named.
5. Patch this file if the playbook was wrong or incomplete.
