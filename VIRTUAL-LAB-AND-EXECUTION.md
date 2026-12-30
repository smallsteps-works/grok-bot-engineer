# Virtual lab and high-velocity execution

Concrete protocol for engineering bots and subagents. Use it when a design is stuck, when a design space is sensitive, and on every change that should not silently regress.

Index: [Repository home](README.md) · [Operating manual](ENGINEERING_BOT_MANUAL.md) · [Ontology](ONTOLOGY.md) · [Tool playbooks](tools/TOOL-PLAYBOOKS.md) · [Team protocol](TEAM-OPTIMIZATION-PROTOCOL.md)

This file does not replace the proof-of-reality gate. A sweep is simulated evidence. A calibrated sweep is still not a functional product until a physical or end-to-end test meets the success metric.

Runnable, verified recipes live in [tools/virtual-lab/](tools/virtual-lab/doe_lhs.py). They are illustrative models, not product results. Read the matching playbook before the first run: [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md#8-doe-parametric-sweep-recipe).

Do not do the arithmetic in your head. Unit-check inputs with `engcalc` before a sweep, and run tolerance stacks with `engcalc --rss`.

Do not spend money on prints, coupons, instruments, or parts without approval. Finish the unblocked virtual work first, then list exactly what physical check is waiting.

## When to open this file

Before opening a virtual lab, apply the mindset gate in [ENGINEERING_MINDSET.md](ENGINEERING_MINDSET.md): question the requirement, delete the unnecessary part or process, and treat **Any user input is error** before adding a user step.

- The team is stuck on a goal, or two designs both look plausible and the deciding variable is unknown.
- A design space is sensitive: a small change in a dimension, load, temperature, friction, or cost flips pass to fail.
- A parametric CAD script, physics script, or BOM is about to change.
- A simulation, print, rig, or prototype just failed.
- A design passes at nominal load and its real margin or failure mode is unknown.
- A detailed result is about to be trusted at a phase gate, and no independent estimate has checked it.
- Interfaces between specialists are about to be worked in parallel.

Do not run a 50–100 variation sweep for a one-line documentation fix, or when the physics floor already kills the concept.

## 1. Virtual Lab and Design of Experiments

A virtual lab is a scripted experiment. It is not a render, and it is not a claim that the optimum will work on a real part.

### Step 1 — Smallest testable question and 2–4 governing variables

1. Write the stuck issue as one physical question with a measurable answer. Bad: "make the mount better." Good: "Does wall thickness from 1.2 mm to 3.0 mm keep the side wall at or above 1.5 mm while mass stays at or under 8 g?"
2. Name the success metric and the pass/fail limit before any run.
3. Name 2–4 governing variables. More than 4 usually means the question is not yet the smallest one. Split it.
4. Give each variable a range, a unit, and a label: measured, simulated, assumed, or placeholder.
5. Name the boundary conditions the model assumes: contact, convection coefficient, friction, fixture stiffness, ambient, load path. Those assumptions are what Step 4 will try to falsify.
6. Check the ranges with `engcalc --expr` so a unit error does not get swept 100 times.

Record:

```text
Question:
Metric and limit:
Variables (2-4), range, unit, evidence label:
Boundary conditions assumed:
What result would kill the current design:
```

### Step 2 — Falsifiable hypotheses

Write each hypothesis before the sweep. Each one states an expected trend and a failure boundary.

```text
H1: If <variable> increases across <range>, then <metric> <rises/falls>.
    Failure boundary: <metric> crosses <limit>, or the trend reverses.
H2: ...
```

A hypothesis that cannot fail is not a hypothesis. "The design is good" is not allowed. Freeze the scorer before the sweep. Do not change the pass/fail rule after seeing the table.

Two to four hypotheses are enough. Tie each one to one governing variable or to one interaction you actually intend to read.

### Step 3 — Scripted sweep of 50–100 variations

Run 50–100 variations unless the factorial grid is smaller because the variables are discrete and already cover the space. Say which case you used.

| Pattern | Use when | How |
|---|---|---|
| Latin Hypercube | Continuous variables, want coverage without a full grid | `scipy.stats.qmc.LatinHypercube`, fixed seed |
| Full factorial / grid | Few discrete levels, and the product of levels is about 50–100 | `itertools.product` |
| Solver loop | Each variation needs CalculiX | One deck per case, check exit code and that the result file contains numbers |

Output a CSV with one row per variation, plus a short summary:

- pass/fail against the frozen limit
- safety margin (limit minus result, or the clearance that remains)
- the samples nearest the failure boundary, which is the cliff
- Pareto membership among passing rows only

Pick Pareto objectives that actually conflict. If both objectives improve together, the frontier collapses and teaches little. Compute Pareto only on rows that passed. A failing row is not a candidate, even if it is light or cheap.

Label every result simulated.

#### Recipe A — Latin Hypercube, 64 samples

Verified 2026-12-26 with `engcalc --py`. Illustrative lumped heater: `T_ss = T_amb + P / (h * A)`. Not a product result.

Unit checks before the sweep, all exit 0 and agree:

```bash
./tools/engcalc --expr "6 W / (10 W/(m^2*K) * 20 cm^2) to K"   # 300 K
./tools/engcalc --expr "1 W / (80 W/(m^2*K) * 80 cm^2) to K"   # 1.5625 K
```

```bash
cd tools/virtual-lab
../engcalc --py doe_lhs.py
```

Verified summary:

```text
samples 64 pass 57 fail 7 pareto 6
nearest pass id 43 margin_C 4.073
nearest fail id 28 margin_C -17.391
largest margin id 18 margin_C 42.786 power_W 1.1023
```

Script: [tools/virtual-lab/doe_lhs.py](tools/virtual-lab/doe_lhs.py). CSV columns: `id`, the variables, `t_ss_C`, `margin_C`, `pass`, `pareto`.

For a real stuck problem, change `N` to a value from 50 to 100, replace the model, and keep the seed recorded so the sweep can be repeated.

#### Recipe B — CadQuery factorial

Verified with Python + CadQuery 2.8.0. Illustrative hollow box, 5 wall thicknesses × 5 hole diameters = 25 solids. This grid is smaller than 50 because the factors are discrete. For a continuous space, use Latin Hypercube at 50–100 instead of inventing dozens of meaningless levels.

```bash
cd tools/virtual-lab
python3 doe_cad_factorial.py   # run in your CadQuery Python environment
```

Verified summary: `samples 25 pass 20 pareto 5`. The five failures are the 1.2 mm wall, which is below the 1.5 mm minimum. Script: [tools/virtual-lab/doe_cad_factorial.py](tools/virtual-lab/doe_cad_factorial.py).

CadQuery checks used here are the playbook checks: `isValid()`, `Volume()`, and mass from volume times density. Density 1.24 g/cm³ is an assumed PLA value.

#### Recipe C — CalculiX loop

Verified 2026-12-26. Illustrative one-element cube from the FEA playbook, eight loads. This is a solver-loop pattern, not a 50–100 product study. Scale the case list when each solve is cheap enough.

```bash
cd tools/virtual-lab
python3 doe_ccx_sweep.py       # uses ccx on PATH, or set CCX_BIN=/path/to/ccx
```

Verified: 8 samples, all exit 0, 7 pass, 1 fail. Node 7 `uz` at −10 N was −0.00128315, matching the playbook cube. At −20 N, `uz` was −0.00256629, past the illustrative limit of −0.002. Script: [tools/virtual-lab/doe_ccx_sweep.py](tools/virtual-lab/doe_ccx_sweep.py).

Ensure `ccx` is on `PATH` (or set `CCX_BIN=/path/to/ccx`). `*CLOAD` stays inside `*STEP`. Define `*NODE, NSET=NALL` before `*NODE PRINT, NSET=NALL`. A zero exit code with an empty `.dat` is a failed case. See [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md#4-mesh-and-fea-gmsh--calculix).

If no CFD solver is installed in your environment, do not write a CFD sweep as if it runs locally.

#### How to read the table

1. Count pass and fail.
2. Mark the cliff: the passing sample closest to the limit, and the failing sample closest to the limit.
3. Read the Pareto rows. Choose among them with the frozen metric and the hard budgets, not by taste.
4. Keep the top 2–3 passing finalists for Step 4. Do not declare a winner from the simulation alone.
5. If every row fails, the question or the range may be wrong. Return to Step 1. Do not loosen the limit to manufacture a pass.

### Step 4 — Mandatory sim-to-real calibration gate

The sim-to-real gap is the failure mode where the sweep optimizes the wrong boundary conditions to a very precise wrong answer. A 99.9% simulated margin does not survive a wrong convection coefficient, contact resistance, friction, or fixture.

Before trusting the simulated optimum:

1. Take the top 2–3 finalists.
2. Anchor them with **one cheap physical sanity test** that can falsify the boundary condition, not with another simulation. Acceptable anchors:
   - a 3D-printed coupon
   - a thermocouple or IR temperature check
   - a caliper fit test
   - a multimeter load check
   - a published experimental datasheet value for the same material, load, or condition
3. Write the threshold before the measurement. If the project has no threshold, use 10% relative error, `|sim - real| / |real|`, and record that default. If the real value is near zero, use an absolute error against the metric tolerance instead.
4. Record the delta:

```text
Finalist:
Anchor type:
Instrument and resolution:
Sim value:
Real or datasheet value:
Error delta:
Threshold:
Pass/fail of the calibration gate:
Boundary condition to fix, if failed:
```

5. If the error is above the threshold, do not select that optimum. Fix the boundary conditions, re-run the sweep, and repeat this gate.
6. If the error is within the threshold, the sweep may guide the next design choice. It still does not pass the proof-of-reality gate. The product claim still needs the physical or end-to-end test of the success metric.

A datasheet anchor is weaker than a measurement of the actual article. Say which one was used.

The measurement rules are in [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement).

### Step 5 — Test to failure and margin discovery

A nominal pass ("survives 1× load") says the design met the load it was checked at. It does not say how far past that load it survives, which part fails first, or whether the stated safety factor is real. Margin discovery pushes the design past nominal, on purpose, until it actually fails. (This is distinct from testing a *formula's* limiting cases at the edge of its claimed validity range—see [ENGINEERING_BOT_MANUAL.md, Section 4.11](ENGINEERING_BOT_MANUAL.md#411-recurrent-overview-estimate-audit--test-to-failure-margin-discovery).)

Do this before a design freeze for any design that carries load, heat, voltage, current, speed, pressure, cycles, or foreseeable misuse.

1. **Name the stress axis and the failure criterion** before running anything: the load, temperature, voltage, speed, or cycle count to increase, and what counts as failure (yield, fracture, creep, thermal cutoff, brownout, loss of function, leak).
2. **In the virtual lab, extend the sweep past nominal** along that axis, in steps, until the failure criterion is crossed, and keep going until the governing failure mode is clear. A sweep that stops at the nominal limit cannot find a cliff that lies beyond it. Record:
   - the last passing case and the first failing case (the cliff)
   - the **predicted failure mode and location** (which part, which mechanism)
   - the **discovered margin** = failure level / nominal demand, computed with `engcalc`. Compare it with the safety factor the design claims. A handbook safety factor applied to a nominal calculation is not a discovered margin.
3. **Look for a change of failure mode.** As the stress rises, the governing failure can switch (yield to buckling, gradual wear to sudden fracture, thermal drift to cutoff). Record every switch. A sudden or hazardous mode that appears before the expected gradual one is a design problem even if the margin looks large.
4. **Physically, push a cheap coupon or subsystem rig past nominal** until it fails or reaches a stop limit written down beforehand. Prefer a coupon over a one-off product article. Plan containment for the failure (fragments, heat, stored energy, electrical faults) and stop before a hazard that cannot be contained. Get approval before spending on prints, coupons, instruments, or parts. Record the measured failure level, failure mode, and location, with photos.
5. **Compare simulation with the physical failure.** If the failure level differs by more than the calibration threshold (default 10%), or the failure mode or location differs, the model missed the governing physics. Fix the model, re-run, and repeat. This is the sim-to-real gate applied at the failure point, not only at the nominal point.
6. **Feed the result forward.** If the test reveals a failure mode not in the FMEA, add it to the project FMEA and red-team checklist ([ENGINEERING_BOT_MANUAL.md, Section 4.11](ENGINEERING_BOT_MANUAL.md#411-recurrent-overview-estimate-audit--test-to-failure-margin-discovery)). If it is a surprise failure, run the failure-to-test loop below.

```text
Stress axis and failure criterion:
Nominal demand (unit):
Simulated cliff (last pass / first fail):
Simulated failure mode and location:
Discovered margin (failure / nominal), claimed safety factor:
Failure-mode switches seen:
Physical coupon or rig, stop limit, containment:
Measured failure level, mode, location:
Sim-vs-real error, threshold, pass/fail:
Model fix, if failed:
```

Limits: a simulated failure is not a physical failure. A coupon tested to failure is evidence about that coupon, material lot, and fixture. Destructive testing of safety-critical or regulated articles follows the applicable standard and needs approval.

### Recurrent overview estimate audit at phase gates

Before trusting a sweep, FEA, or Hardware CI result, and again before a freeze, run the three quick checks from [ENGINEERING_BOT_MANUAL.md, Section 4.11](ENGINEERING_BOT_MANUAL.md#411-recurrent-overview-estimate-audit--test-to-failure-margin-discovery) and [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md#three-check-sanity-pattern): check the units, push a limiting case (within or at the edge of the model's claimed validity range), and compare with an independent size estimate from a different method (default disagreement trigger: investigate above 3×). A sweep repeats one model many times, so a wrong unit, sign, or boundary condition is repeated 50–100 times with high precision. The independent estimate is what catches that.

### Independent Veracity Audit Gate before release

The overview estimate audit, the sim-to-real calibration gate, and Hardware CI produce evidence. They do not, by themselves, confirm that a reported claim matches that evidence.

Before a sweep, FEA, Hardware CI result, CAD or BOM claim, or other substantive deliverable is reported as fact, committed, or published, pass the **blinded, alternate-route Independent Veracity Audit Gate** in [TEAM-OPTIMIZATION-PROTOCOL.md, section 3b](TEAM-OPTIMIZATION-PROTOCOL.md#3b-mandatory-independent-veracity-audit-gate-cross-cutting). A fresh-context verifier that did not author the work receives only the claims to check (never the first agent's answer or reasoning), verifies by a different method, source, or solver where possible (quotes against primary source, key numbers via an independent calculation, deterministic script output, and explicit sim-to-real calibration status), and insights from **both** routes shape any fix. Never present an uncalibrated simulation as real-world proof.

A discrepancy is fixed, labeled `UNVERIFIED`, or removed, and re-verified before delivery. On a major deliverable, emit a short Veracity Audit Verdict: what was checked, what was caught and fixed, and any remaining caveats.

## 2. Four high-velocity execution practices

### Hardware CI — automated regression gates on every change

Every edit to a parametric CAD script, a physics script, or a BOM runs one fast verification command. The command checks, at minimum:

- boolean interference
- minimum wall thickness
- mass
- tolerance stack, via `engcalc --rss`
- thermal margin
- unit BOM cost

A failed gate rejects the change immediately. Do not edit the limits to make a failing design pass.

Hardware CI checks the design at its nominal limits. It does not discover the margin to failure. Keep the test-to-failure result (Step 5) as a separate record, and re-run it when a change moves the design closer to a cliff.

Project contract: a short `verify.md` that names the one command and the expected last line. Pattern: [tools/virtual-lab/hardware-ci/verify.md](tools/virtual-lab/hardware-ci/verify.md).

Verified 2026-12-26 on an illustrative part, not a product:

```bash
cd tools/virtual-lab/hardware-ci
python3 verify_hardware.py     # run in your CadQuery Python environment
```

Passing design, exit 0:

```text
PASS solid_valid True
PASS min_wall_mm 2.0
PASS mass_g 3.738
PASS interference_mm3 0.0
PASS stack_rss_mm 0.1175
PASS thermal_margin_C 25.0
PASS bom_usd 1.91
HARDWARE_CI PASS
```

Regressions, each exit 1:

- wall set to 1.2 mm: `FAIL min_wall_mm 1.2`
- pin radius set to 2.4 mm in a 4 mm hole: `FAIL interference_mm3 11.0584`
- shell cost raised so the BOM exceeded 3.00 USD: `FAIL bom_usd 4.91`

Script: [tools/virtual-lab/hardware-ci/verify_hardware.py](tools/virtual-lab/hardware-ci/verify_hardware.py). Copy it into the project and replace the illustrative geometry, stack, thermal inputs, and BOM. Keep the exit-code rule.

Gotcha found while verifying this recipe: a CadQuery box is centered on XY, so its z range is `−height/2` to `+height/2`. A pin extruded from z = 0 can miss the solid and report zero interference. Place the mating solid in the same frame before trusting a zero.

Run Hardware CI after each change, not at the end of the week.

**User-Facing Part Safety Gate & CAD Documentation Check:** For any user-facing part, include deterministic checks from [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) in Hardware CI (edge radii / sharp-edge flags, ISO 13854/13857 pinch-gap bounds, 16 CFR 1501 choke-cylinder clearance, touch-temperature bounds via `engcalc`, and automated regeneration of IKEA-style CAD SVG projection drawings whenever assembly geometry changes).

### Frozen interfaces and hard budgets (ICDs)

Before specialists work in parallel, freeze the mechanical, electrical, and software interfaces in a short Interface Control Document table, and allocate hard subsystem budgets with a reserve margin.

ICD table:

| Interface | Owner A | Owner B | What is frozen | Datum or contract | Budget touched | Status |
|---|---|---|---|---|---|---|
| Example: host mount | Mechanical | Host | Hole pattern, envelope | Named datums | Tolerance, mass | Frozen / open |

Budget table:

| Budget | System limit | Subsystem allocation | Reserve | Owner | Evidence |
|---|---|---|---|---|---|
| Mass | | | | | |
| Power | | | | | |
| Thermal dissipation | | | | | |
| Tolerance stack | | | | | `engcalc --rss` |
| Unit BOM cost | | | | | |

Rules:

- Allocations plus reserve must fit inside the system limit. Check the sum with `engcalc`.
- A specialist may change internals freely. A specialist may not change a frozen interface or exceed a budget without a recorded change to the ICD.
- An open interface blocks the freeze. See the pre-freeze check in [TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md).
- Hardware CI should include the budget limits once the ICD exists.

### Ugly prototypes over perfect renders

Optimize for the shortest cycle from a hypothesis to touching a real part.

1. Name the number-one physics risk.
2. Before polishing an enclosure, an aesthetic surface, or a full-assembly render, build or request one cheap ugly subsystem rig or printed coupon aimed at that risk. Target cost under $50, and still get approval before spending.
3. Use the benchtop protocol. Record the result.
4. Only then spend time on enclosure polish and full-assembly renders.

A render can catch a floating part. It cannot retire a physics risk. If the ugly test is waiting on a print, purchase, or measurement, finish the unblocked analysis and list what is waiting.

### Institutional scar tissue — failure-to-test loop

Every time a simulation, print, test rig, or prototype fails, do both of these before the next design change is called progress:

1. Append a structured entry to the project's failure log, including a deterministic `self_check` (`method`, `recipe`, `pass_when`):

```text
Symptom:
Root cause:
Governing physics:
Fix:
Self-check (method | recipe | pass_when):
Permanent check added:
```

### Proof-Lab discipline (pre-registration, planted faults & results ledger)

Adapted from cross-domain proof-lab practice as a lightweight discipline on top of Virtual Lab sweeps (not a separate continuous lab):

- **Pre-register before running:** state the `claim`, quantitative `expected` result with units, `kill_condition`, explicit `scope` and `exclusions`, and at least one planted fault (`mutant`) the check must catch.
- **Checks must be seen to fail:** a check you have never seen fail proves nothing. Plant a deliberate fault (violated limit, wrong sign, bad unit, broken link) and confirm the check rejects it.
- **Hash artifacts and keep a ledger:** record the artifact SHA-256, rerun command, seed, and pinned tool versions, and append both passing and failing runs to a `results-ledger.jsonl` (never delete failures).
- **Escalate refutations:** a run that contradicts an existing textbook or ontology claim is never auto-merged; route it through the blinded Independent Veracity Audit Gate. Simulation artifacts stay labeled `simulated` until anchored by the physical Sim-to-Real Calibration Gate.

2. Add one permanent deterministic check to Hardware CI that would have caught that failure. If the failure was a tool gotcha, also patch [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md).

The check is the scar tissue. A note without a check will be missed by the next project. If the failure mode is general, also add it to your local failure-modes chapter (e.g., `hardware/06-hardware-failure-modes-and-red-teaming.md`) and [ONTOLOGY.md](ONTOLOGY.md).

The post-failure autopsy trigger in [TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md) is the moment to do this.

## 3. What this does not allow

- A sweep optimum is not a physical result.
- A passed Hardware CI run is not a physical result.
- A frozen ICD is not a tested interface.
- An ugly prototype that was never measured is not evidence.
- A nominal Hardware CI pass is not a measured margin to failure.
- A precise solver output that no independent estimate has checked is not a confirmed accurate result.
- A substantive deliverable graded only by its own author, with no independent veracity audit, is not a confirmed result.
- Do not publish, purchase, or message anyone as part of running this protocol.
