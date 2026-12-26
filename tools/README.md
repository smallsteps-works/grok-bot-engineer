# `engcalc` — Open-Source Unit-Aware Engineering Calculator

A stateless, parallel-safe CLI enforcing the **"No Mental Math"** rule for Engineering Grok Bots and human engineers. Every numeric claim is unit-checked in **Pint** and cross-checked against **Qalculate! (`qalc`)** so unit mismatches and arithmetic slips fail loudly (non-zero exit code) instead of quietly corrupting a design.

> **Open-Source Engineering Toolchain Atlas (All 13 Ontology Domains):** See [OPEN-SOURCE-TOOLCHAINS.md](OPEN-SOURCE-TOOLCHAINS.md) for verified CLI/Python/headless open-source toolchains across every discipline (including RTL-to-GDSII custom silicon and code-first PCB/ECAD).
>
> **Full Engineering Tool Playbooks & 3-Step Review Ritual:** See [TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md) for literal, verified HOW-TO playbooks across `engcalc`, CadQuery, FreeCAD, AnkusDrive, CalculiX, Gmsh, Blender, `trimesh`, numerical simulation, software verification, and benchtop physical testing — plus the mandatory 3-step Tool Review Ritual (read before first use, verify exit code/units/output, patch gotchas).

---

## Stack

- **Qalculate! (`qalc`)** — independent CAS & unit cross-checker for `--expr`
- **Pint** — strict dimensional analysis and unit conversions
- **SymPy** — exact symbolic algebra, differentiation, integration, and equation solving (`--sym`)
- **NumPy & SciPy** — numerical arrays, ODEs, optimization, and physics scripts (`--py`)
- **Uncertainties & mpmath** — error propagation and arbitrary-precision arithmetic

---

## Quick Setup

### 1. Install Qalculate! CLI (`qalc`)

- **Debian / Ubuntu:**
  ```bash
  sudo apt-get update && sudo apt-get install -y qalc
  ```
- **macOS (Homebrew):**
  ```bash
  brew install libqalculate
  ```

*(If `qalc` is not installed, `engcalc` still runs Pint unit-checking and marks the Qalculate! cross-check as skipped.)*

### 2. Create the Local Python Environment

From the repository root:

```bash
python3 -m venv tools/venv
tools/venv/bin/pip install --upgrade pip numpy scipy sympy pint uncertainties mpmath
chmod +x tools/engcalc tools/test_engcalc.py
```

*(Optional: to reuse an existing shared virtual environment instead of `tools/venv`, set `ENGCALC_VENV=/path/to/venv`.)*

### 3. Verify Installation

```bash
./tools/test_engcalc.py
```

All 30 checks should pass with exit code `0`.

---

## When to Use Native CAD / Addon Calculators vs. External `engcalc` CLI

Never force one tool to do the other's job. Pair native 3D CAD geometry queries with `engcalc` according to this split:

| Engineering Question / Task | Native CAD / Addon Calculator *(OpenSCAD / FreeCAD / CadQuery / FEM)* | External `engcalc` CLI *(Qalculate! + Pint + SymPy + NumPy/SciPy)* | Why |
|---|---|---|---|
| **3D B-rep dimensions, volume, bounding box & wall thickness** | **Primary** (CadQuery / FreeCAD B-rep queries) | Avoid re-typing geometry by hand | Reads exact solid topology directly — zero transcription drift. |
| **Mass, center of gravity (CG) & moments of inertia** | **Primary** (CAD density + B-rep inertia tensor) | Optional sanity-check on simple shapes | Complex ribs, pockets, and fillets require exact 3D integration. |
| **Clearances, boolean interference & move-and-subtract assemblability** | **Primary** (OpenCASCADE / CadQuery / FreeCAD boolean ops) | Not applicable | Requires exact 3D solid intersection and assembly-vector sweeps. |
| **3D structural / thermal FEM (stress, deflection, heat maps)** | **Primary** (FreeCAD FEM / CalculiX / Elmer) | **Pre-check bounds first** (`--expr`, `--py`) | Always verify order-of-magnitude bounds in `engcalc` before trusting a mesh. |
| **Fast unit-checked physics floors & order-of-magnitude bounds** | Too slow / lacks dual-engine unit check | **Primary** (`--expr` Pint + Qalculate!) | Catches dimensional errors loudly (non-zero exit) before opening CAD. |
| **Exact symbolic algebra, calculus & closed-form solving** | Limited / unavailable in CAD kernels | **Primary** (`--sym` SymPy) | Exact derivatives, integrals, and parametric trade equations. |
| **Worst-case & Root-Sum-Square (RSS) tolerance stack-ups** | Often manual or paid addon | **Primary** (`--rss`) | Instant, unit-checked worst-case and RSS ranges in one CLI call. |
| **Parallel parameter sweeps, ODEs & control/HIL simulations** | Heavyweight / GUI-bound | **Primary** (`--py` NumPy / SciPy / Uncertainties) | Stateless, scriptable, and parallel-safe across thousands of test cases. |

---

## Usage Examples

```bash
# Unit-checked arithmetic + Qalculate! cross-check
./tools/engcalc --expr "24 V * 2 A to W"
./tools/engcalc --expr "5 N / 2 mm^2 to MPa"
./tools/engcalc --expr "(50 um)^2 / (1.0e-7 m^2/s) to s"

# Exact symbolic math (SymPy)
./tools/engcalc --sym "diff(x**3, x)"
./tools/engcalc --sym "x**2 - 4 = 0"

# Worst-case and Root-Sum-Square (RSS) tolerance stack-up
./tools/engcalc --rss 0,0.10mm 0,0.05mm 0,0.02mm 0,0.03mm

# Run a Python / SciPy physics script inside the engineering environment
./tools/engcalc --py "import numpy as np, scipy; print(np.sqrt(2))"

# Print installed tool and library versions
./tools/engcalc --versions
```

### Exit Codes

- `0` — Success (Pint unit check passed, and Qalculate! agreed when comparable)
- `2` — Usage error
- `3` — Calculation or dimensional/unit mismatch error
- `4` — Cross-check disagreement between Pint and Qalculate!

---

## Virtual Lab & Hardware CI Recipes (`tools/virtual-lab/`)

Portable, runnable reference recipes accompanying [VIRTUAL-LAB-AND-EXECUTION.md](../VIRTUAL-LAB-AND-EXECUTION.md) and [TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md#8-doe-parametric-sweep-recipe):

| Path | Purpose | Run Command |
|---|---|---|
| [virtual-lab/doe_lhs.py](virtual-lab/doe_lhs.py) | 64-sample Latin Hypercube sweep (lumped thermal model) with cliff & Pareto output | `cd tools/virtual-lab && ../engcalc --py doe_lhs.py` |
| [virtual-lab/doe_cad_factorial.py](virtual-lab/doe_cad_factorial.py) | 5×5 full-factorial CadQuery B-rep wall/hole/mass sweep | `cd tools/virtual-lab && python3 doe_cad_factorial.py` |
| [virtual-lab/doe_ccx_sweep.py](virtual-lab/doe_ccx_sweep.py) | 8-case CalculiX FEA load sweep (`CCX_BIN` or `ccx` on `PATH`) | `cd tools/virtual-lab && python3 doe_ccx_sweep.py` |
| [virtual-lab/overview_estimate_check.py](virtual-lab/overview_estimate_check.py) | Three-check phase-gate sanity pattern (units, SymPy limiting case, independent size estimate with 3× tolerance) | `./tools/engcalc --py tools/virtual-lab/overview_estimate_check.py` |
| [virtual-lab/hardware-ci/verify_hardware.py](virtual-lab/hardware-ci/verify_hardware.py) | One-command Hardware CI nominal regression gate (B-rep, wall, mass, interference, `engcalc --rss`, thermal, BOM) | `cd tools/virtual-lab/hardware-ci && python3 verify_hardware.py` |
