# Open-Source Engineering Toolchain Atlas (All 13 Ontology Domains)

Index: [Repo home](../README.md) · [Engineering Manual](../ENGINEERING_BOT_MANUAL.md) · [Ontology](../ONTOLOGY.md) · [Tool playbooks](TOOL-PLAYBOOKS.md) · [Tools README](README.md) · [Virtual lab & execution](../VIRTUAL-LAB-AND-EXECUTION.md)

A curated, domain-by-domain map of **open-source, CLI/Python/headless engineering toolchains** that an autonomous Linux engineering agent can drive directly from the terminal — covering every discipline in the Stages 0–6 ontology ([ONTOLOGY.md](../ONTOLOGY.md) / [ontology.json](../ontology.json)).

## Status Legend

- **Core / Recommended:** Primary lightweight CLI/Python workhorse recommended for most autonomous engineering agent setups.
- **Installable CLI / Headless:** Verified active open-source tool with clean CLI/Python entrypoint (`apt`, `pip`/`uv`, `conda`, or binary release).
- **Reference / Specialized:** Requires container/Nix/PDK setup (e.g., Docker, Nix, foundry PDK) or heavier workstation resources; use when the domain specifically warrants it.

## Evidence Tiers (Mapped to Engineering Evidence Labels)

Every tool or library claim carries an explicit evidence tier: `measured` (run and verified on real hardware or live CLI output), `simulated` (verified in a solver/kernel only, not yet calibrated physically), `assumed` (from upstream docs/datasheets, not yet run locally), `placeholder` (scoping only), or `consider_but_test` (unproven idea/tool kept with a concrete test rather than discarded; see `references/consider-but-test.jsonl`).

> **Senior Rigor Rule:** Every tool below is a *model* or *automation engine*, not physical truth. Pair every domain toolchain with unit checks (`engcalc`), the 3-step Tool Review Ritual ([TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md)), a Sim-to-Real Calibration Gate, and Test-to-Failure margin discovery ([VIRTUAL-LAB-AND-EXECUTION.md](../VIRTUAL-LAB-AND-EXECUTION.md)).

---

## 1. Mechanical & Structural Engineering (`mechanical`)

Ontology stages: **Stage 2–3** · Subdisciplines: kinematics, mechanisms, exact constraint, GD&T, tolerances, vibrations, fatigue, acoustics, stiffness.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **CadQuery** | **Core / Recommended** | Parametric B-rep solid CAD on OpenCASCADE; exports STEP/STL, exact volume/mass/boolean interference | `pip install cadquery` / `import cadquery as cq` | Primary CAD + Hardware CI kernel. Gotcha: `box()` is centered at origin (`-h/2..+h/2`). | <https://github.com/CadQuery/cadquery> |
| **build123d** | Installable CLI / Headless | Modern Python code-first B-rep CAD on OpenCASCADE with clean algebra/context selectors | `pip install build123d` / `from build123d import *` | Great for agent-authored parametric assemblies & STEP export; newer API than CadQuery. | <https://github.com/build123d/build123d> |
| **FreeCAD (headless)** | **Core / Recommended** | Full parametric CAD, STEP inspection, TechDraw, FEM & CAM workbenches | `freecadcmd script.py` / AppImage or `apt install freecad` | Use headless `freecadcmd`; pair with STEP B-rep checks. | <https://github.com/FreeCAD/FreeCAD> |
| **OpenSCAD** | Installable CLI / Headless | Script-only CSG 3D solid modeler; terse declarative syntax | `openscad -o out.stl in.scad` / `apt install openscad` | Fast for simple 3D-printed brackets; outputs mesh (not B-rep STEP) and has no native unit checker. | <https://github.com/openscad/openscad> |
| **SolidCraft (`solidcraft-cli`)** | Installable CLI / Headless | Open-source parametric feature-timeline CAD in Rust (MIT OR Apache-2.0): sketches, assemblies, drawings, STEP/glTF export, JSON command scripts, and a built-in MCP server | `solidcraft-cli run design.json --out part.step` / `solidcraft-cli mcp` | Use when an agent needs MCP or a scripted feature tree. Keep CadQuery and build123d as the Hardware CI B-rep kernel. Early 0.x line (v0.73.0, 2026-12-26); the CLI invocation above is from upstream docs and was not re-run in this update. | <https://github.com/tangency-labs/solidcraft> |
| **PartCAD (`pc`)** | Installable CLI / Headless | Git-native CAD package manager & digital thread (Apache-2.0): declares CadQuery, build123d, OpenSCAD & STEP parts/assemblies in `partcad.yaml` with BOM, rendering, testing, and MCP/Docker support | `pip install partcad` / `pc --no-ansi --help` | Use for multi-part, multi-kernel assemblies and versioned BOMs. Verified `partcad` 0.10.152 (`pc --no-ansi --help`) in scratch venv (2026-12-28). Gotcha: pass `--no-ansi` in CI logs and `--offline` to skip public index fetches. | <https://github.com/partcad/partcad> |
| **Electronic Parts 3D** (`sin1n24/electronic-parts-3d`) | Reference / Specialized | Downloadable 3D component library, not a program: 303 electronic parts and boards in v1.14.0 (2026-12-28). 239 unofficial models drawn from public datasheets and catalog dimensions (STEP + STL, 265 files each, including connector pole variants), plus 64 M5Stack outlines extracted from the official `m5stack/M5_Hardware` STL files (STL + colored 3MF, no STEP). Machine-readable metadata in `データ/library.json`: grade A/B/C, named dimensions with tolerances, hole coordinates, datasheet URLs, estimated features. License: CC BY 4.0 (attribution required; commercial use allowed); `M5Stack/` and `catalog/mesh/m5_*`, `catalog/thumb/m5_*` are MIT, Copyright (c) 2021 M5Stack | `git clone --depth 1 https://github.com/sin1n24/electronic-parts-3d.git` then `cq.importers.importStep('electronic-parts-3d/STEP/<id>.step')` | Gives enclosure, bracket, and fixture design real component geometry instead of guessed boxes. Verified 2026-12-29 at commit `0fee7c1`: all 265 STEP files imported in CadQuery 2.8.0 as valid shapes; ESP32-WROOM-32E bounding box 18.000 x 25.500 x 3.100 mm matches the Espressif datasheet (18.0 x 25.5 x 3.1 mm); Pico width 21.000 mm and 51 mm body match the Raspberry Pi Pico datasheet (the 52.300 mm Y extent includes the 1.3 mm USB overhang). Gotchas: none of the 239 drawn parts has been measured on a real part (`measured_on_real_part: false` for all); grade C (18 parts) is for looks and rough size only; many STLs are multi-body and 70 of 265 are not closed per body in trimesh, so use STEP for B-rep and interference checks; the bounding box includes pins, leads, and overhangs, so compare named catalog dimensions, not the raw box. Clone is about 511 MB. See playbook section 16. | <https://github.com/sin1n24/electronic-parts-3d> |
| **Gmsh** | **Core / Recommended** | 3D tetrahedral/hexahedral mesh generator from STEP/BREP for FEA & CFD | `gmsh part.step -3 -format inp -o mesh.inp` / `pip install gmsh` | Scriptable via Python API; always check minimum Jacobian / element quality before solving. | <https://gmsh.info/> |
| **CalculiX (`ccx`)** | **Core / Recommended** | Open-source 3D structural, modal, buckling & thermal FEA solver (Abaqus input deck syntax) | `ccx jobname` / `apt install calculix-ccx` | Batch CLI workhorse for DoE FEA sweeps. Gotcha: keep `*CLOAD` inside `*STEP` and define `NSET=NALL`. | <https://github.com/Dhondtguido/CalculiX> |
| **Elmer FEM** | Installable CLI / Headless | Multiphysics FEM solver (structural, thermal, acoustics, electromagnetics, fluid-structure) | `ElmerSolver case.sif` / `apt install elmerfem-csc` | Strong for coupled thermal-structural and vibro-acoustics where CalculiX stops. | <https://github.com/ElmerCSC/elmerfem> |
| **FEniCSx (`dolfinx`)** | Reference / Specialized | Python/C++ finite element library for custom PDEs and topology optimization | `conda install -c conda-forge fenics-dolfinx` or Docker | Best for bespoke PDEs and differentiable/adjoint optimization; steeper mesh setup. | <https://github.com/FEniCS/dolfinx> |
| **trimesh + manifold3d** | **Core / Recommended** | Mesh watertightness, winding, volume, collision & boolean checks | `pip install trimesh manifold3d` | Fast STL sanity gate in Hardware CI; never substitute mesh checks for B-rep tolerance stacks. | <https://github.com/mikedh/trimesh> |

---

## 2. Materials, Thermal, Fluid & Surface Engineering (`materials`)

Ontology stages: **Stage 2–3** · Subdisciplines: polymers, metals, coatings, heat transfer, rheology, fluids, corrosion, tribology.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **OpenFOAM** | Reference / Specialized | Industry-standard open-source finite-volume CFD & conjugate heat transfer solver | `blockMesh && simpleFoam` / apt repo or Docker | High-fidelity airflow, cooling, and pressure drop; always run mesh-independence & analytic Reynolds/Nusselt sanity check first. | <https://www.openfoam.com/> |
| **SU2** | Installable CLI / Headless | Open-source compressible/incompressible CFD, aero-thermal & adjoint shape optimization | `SU2_CFD config.cfg` / conda-forge or release binary | Excellent for aerodynamic/nozzle/fan optimization with discrete adjoints. | <https://github.com/su2code/SU2> |
| **CalculiX Thermal** | **Core / Recommended** | Steady-state and transient 3D conduction/convection/radiation heat transfer | `ccx thermal_job` (`*HEAT TRANSFER`) | Fast coupled thermo-mechanical thermal-growth checks; verify convection coefficient `h` against benchtop thermocouple data. | <https://github.com/Dhondtguido/CalculiX> |
| **CoolProp** | Installable CLI / Headless | Thermophysical & transport property database (fluids, refrigerants, humid air, mixtures) | `pip install CoolProp` / `PropsSI('D','T',300,'P',101325,'Air')` | Eliminates hand-typed fluid tables in `engcalc` / DoE scripts; check phase-boundary validity. | <https://github.com/CoolProp/CoolProp> |
| **Cantera** | Installable CLI / Headless | Chemical kinetics, thermodynamics, combustion, and transport phenomena | `pip install cantera` / `import cantera as ct` | Ideal for thermal/combustion, gas mixtures, and reacting surface flows. | <https://cantera.org/> |

---

## 3. Electrical, Power, PCB/ECAD & RF/EMC (`electrical`, `pcb_ecad`)

Ontology stages: **Stage 2–3** · Subdisciplines: power electronics, analog/digital, PCB/ECAD, sensors, actuators, electrical safety, EMI/EMC/ESD.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **KiCad CLI (`kicad-cli`)** | Installable CLI / Headless | Headless schematic ERC, PCB DRC, Gerber/drill/BOM/STEP/PDF/SVG export | `kicad-cli pcb drc --exit-code-violations board.kicad_pcb` / `apt install kicad` | Gold-standard Hardware CI gate for PCBs; export STEP straight into mechanical enclosure interference CI. | <https://docs.kicad.org/master/en/cli/cli.html> |
| **Kelvin (`kelvin-cli`)** | Installable CLI / Headless | Fast Rust PCB editor & headless CLI/MCP server for KiCad 10 projects (GPL-3.0): `kelvin-cli mcp`, `do`, `pcb autoroute`, `pcb xray`, `pcb fab`, `sch sim` (ngspice), `fab check`, and Altium/Eagle import | Linux release tarball `Kelvin/kelvin-cli` / `kelvin-cli mcp [PROJECT]` | Use for fast agentic KiCad 10 edits/checks over stdio MCP; keep `kicad-cli` for canonical fab DRC/ERC sign-off. Verified `kelvin-cli` v0.2.8 (`version` & `--help`) headlessly on Linux (2026-12-28). Gotcha: early 0.2.x beta; tarball is `.tar.xz` and binary is not auto-added to `PATH`. | <https://github.com/hridaya423/kelvin> |
| **`kicad-tools` (`kct`)** | Installable CLI / Headless | Pure-Python headless KiCad CLI & API (MIT): `kct check` (DRC without `kicad-cli`), `kct creepage` (HV surface-path creepage/clearance census), `kct impedance`, `kct bom`, `kct route-auto`, and `kct tapeout-sign-off` | `pip install kicad-tools` / `kct --help` | Strong fit for headless PCB Hardware CI and HV creepage pre-compliance. Verified `kicad-tools` 0.39.0 (`kct --version` & `kct --help`) in scratch venv (2026-12-28). Gotcha: rapid 0.x release cadence; pair `kct check` with final `kicad-cli` DRC/ERC before fab. | <https://github.com/2AMLogic/kicad-tools> |
| **atopile** | Installable CLI / Headless | Code-first hardware/PCB language compiling to KiCad with physical unit & tolerance assertions | `pip install atopile` / `ato build` | Git-diffable, reusable circuit modules with automated component picking & constraint checks. | <https://github.com/atopile/atopile> |
| **tscircuit** | Installable CLI / Headless | Open-source TypeScript/React framework for programmatic schematics, PCBs & BOM cost optimization | `npm i -g tscircuit` / `tsci build` | Clean agent workflow for code-generated PCBs, footprints, and automated routing/BOM export. | <https://github.com/tscircuit/tscircuit> |
| **SKiDL** | Installable CLI / Headless | Python programmatic circuit/netlist authoring with ERC and KiCad/SPICE export | `pip install skidl` / `import skidl` | Great when generating repetitive sensor arrays, LED matrices, or mux trees in Python. | <https://github.com/devbisme/skidl> |
| **FreeRouting** | Installable CLI / Headless | Open-source headless PCB autorouter operating on Specctra DSN/SES files | `java -jar freerouting.jar -de board.dsn -do board.ses` | Speeds up routing iteration; always review high-current power paths, return planes & differential pairs via DRC. | <https://github.com/freerouting/freerouting> |
| **ngspice (+ PySpice)** | Installable CLI / Headless | Open-source mixed-signal SPICE circuit simulator (DC, AC, transient, noise, Monte Carlo) | `ngspice -b circuit.cir` / `apt install ngspice` | Essential deterministic verification for power stages, filters & analog front-ends. Sweep component tolerances & temperature. | <https://ngspice.sourceforge.io/> |
| **OpenEMS** | Reference / Specialized | FDTD 3D electromagnetic field solver (Python/Octave) for antennas, RF traces & EMC | `pip install openEMS` or build/conda | Verified open-source path for S-parameters, impedance matching & pre-compliance EMI; validate on a real VNA. | <https://github.com/thliebig/openEMS-Project> |
| **coilEM** | Installable CLI / Headless | Open-source 2D finite-element electric-motor design (AGPL-3.0-or-later) with a Python client and headless CLI for check, solve, and thermal estimates | `pip install coilem gmsh` then `coilem check design.json` / `coilem solve design.json --quality quick --out result.json` | Linux-native motor solve. Gmsh is required. If `import gmsh` fails on missing `libGLU.so.1`, set `LD_LIBRARY_PATH` to a directory that contains that library. Gotcha: on the bundled LRK 12s14p reference, a quick solve reported weighted-stress average torque 0.0526 N·m, while the energy and coenergy finite-difference averages in the same result were about -0.0027 N·m. Compare torque methods and calibrate before using the number. Developer preview 0.6.2. | <https://github.com/coilemdev/coilem> |
| **Pyleecan** | Reference / Specialized | Open-source Python framework for multiphysics design and optimization of electrical machines and drives (Apache-2.0) | `pip install pyleecan` | Broader machine-topology and optimization framework, but PyPI 1.5.2 requires Python `<3.11`, the README carries a maintenance notice, and nonlinear magnetostatic FEMM coupling is Windows-only. Prefer coilEM for a Linux headless motor solve. | <https://github.com/Eomys/pyleecan> |

**EDA agent MCP caveat:** Third-party agent MCP front-ends (`KiCAD-MCP-Server`, MIT; `easyeda-agent`, MIT, which requires the proprietary EasyEDA Pro GUI) are optional convenience layers only. `kicad-cli` ERC/DRC remains the deterministic Hardware CI gate. Closed or cloud-gated EDA MCPs (Flux, hosted HeyPCB) are not adopted.

---

## 4. Custom Silicon, ASIC, FPGA & Open-Source EDA (`silicon_eda`)

Ontology stages: **Stage 2–3** · Subdiscipline under `electrical` · Headless CLI recipes in [TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md#9-open-source-eda-custom-silicon-rtl-to-gdsii--pcbecadspice).

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **Yosys** | Installable CLI / Headless | Open-source Verilog/SystemVerilog RTL synthesis to gate-level netlists (FPGA & ASIC) | `yosys -p "read_verilog top.v; synth; stat"` / OSS CAD Suite or `apt install yosys` | Core synthesis engine for both FPGA (`nextpnr`) and ASIC (`LibreLane`). | <https://github.com/YosysHQ/yosys> |
| **Chisel** | Installable CLI / Headless | Scala-embedded hardware construction language for parameterized RTL & RISC-V SoCs | `sbt "runMain ..."` -> emits SystemVerilog | Industry-proven for complex SoC generators; JVM/Scala build overhead. | <https://github.com/chipsalliance/chisel> |
| **Amaranth** | Installable CLI / Headless | Python-based HDL with clean synchronous semantics, simulator & Verilog/RTLIL export | `pip install amaranth` / `import amaranth` | Very agent-friendly Python HDL; eliminates many Verilog latch/width footguns. | <https://github.com/amaranth-lang/amaranth> |
| **Verilator** | Installable CLI / Headless | Ultra-fast open-source Verilog/SystemVerilog linter & C++ cycle-accurate simulator | `verilator --lint-only -Wall top.sv` / `apt install verilator` | Primary RTL CI linter & high-speed sim backend for `cocotb`. Note: 2-state simulation by default (watch X-propagation). | <https://github.com/verilator/verilator> |
| **Icarus Verilog** | Installable CLI / Headless | Lightweight event-driven 4-state Verilog compiler & simulator | `iverilog -o sim.vvp tb.v dut.v && vvp sim.vvp` / `apt install iverilog` | Fast 4-state (`0/1/X/Z`) sanity check & VCD waveform generation. | <https://github.com/steveicarus/iverilog> |
| **cocotb** | Installable CLI / Headless | Python coroutine-based RTL verification testbench framework (drives Verilator/Icarus) | `pip install cocotb` / `pytest` or `make SIM=verilator` | Lets agents write golden Python models, scoreboards & constrained-random CI suites. | <https://github.com/cocotb/cocotb> |
| **SymbiYosys (`sby`)** | Installable CLI / Headless | Formal verification front-end for Yosys (BMC, induction, cover) using SMT solvers | `sby -f design.sby` / OSS CAD Suite | Proves protocol invariants and absence of deadlock before synthesis/tape-out. | <https://github.com/YosysHQ/sby> |
| **SkyWater 130nm PDK** | Reference / Specialized | Google's open-source manufacturable 130nm CMOS foundry PDK (`sky130`) | Installed via `volare` / `open_pdks` / LibreLane Nix | Real manufacturable silicon (MPW & Tiny Tapeout); 130nm node ceiling. | <https://github.com/google/skywater-pdk> |
| **IHP Open PDK (`sg13g2`)** | Reference / Specialized | Open-source 130nm BiCMOS foundry PDK with fast SiGe HBTs for RF/mixed-signal | Clone / `volare` / LibreLane Nix | Strong for RF/mixed-signal tape-outs; packaging & VNA test costs can match silicon cost. | <https://github.com/IHP-GmbH/IHP-Open-PDK> |
| **OpenROAD** | Reference / Specialized | DARPA-backed autonomous RTL-to-GDSII floorplanning, placement, CTS, routing & STA | `openroad -exit flow.tcl` / Docker or Nix | Core physical-design engine; verify timing across all PVT corners (OpenSTA). | <https://github.com/The-OpenROAD-Project/OpenROAD> |
| **LibreLane** | Reference / Specialized | Automated end-to-end ASIC RTL-to-GDSII flow; official successor to OpenLane / OpenLane 2 | `pip install librelane` + Nix or `--dockerized` / `librelane config.json` | Orchestrates Yosys + OpenROAD + Magic + Netgen + KLayout cleanly in CI. | <https://github.com/librelane/librelane> |
| **KLayout** | Installable CLI / Headless | High-speed GDSII/OASIS mask layout viewer & Python/Ruby batch DRC/LVS engine | `klayout -b -r drc.drc -rd input=chip.gds` / `apt install klayout` | Essential headless mask verification & GDSII XOR diff tool. | <https://github.com/KLayout/klayout> |
| **Magic VLSI** | Reference / Specialized | Transistor-level VLSI layout, RC parasitic extraction & foundry DRC | `magic -dnull -noconsole -rcfile ...` / Nix or source | Standard SKY130 signoff DRC & parasitic extractor inside LibreLane. | <https://github.com/RTimothyEdwards/magic> |
| **Netgen** | Reference / Specialized | Layout-vs-Schematic (LVS) netlist comparison engine | `netgen -batch lvs "layout.spice top" "schem.spice top" setup.tcl` | Proves extracted GDSII matches intended schematic/netlist before tape-out. | <https://github.com/RTimothyEdwards/netgen> |
| **Xschem** | Installable CLI / Headless | Open-source analog & mixed-signal VLSI schematic capture with batch SPICE netlisting | `xschem -n -q -x --netlist_path ... top.sch` / source or Nix | Pairs with `ngspice` for SKY130/SG13G2 analog blocks; always run PVT corner sweeps. | <https://github.com/StefanSchippers/xschem> |
| **Tiny Tapeout** | Reference / Specialized | Low-cost (~$300–$1k) shared open-silicon MPW shuttle on SKY130 & IHP SG13G2 | GitHub Actions template + LibreLane CI | Fastest, cheapest path to real fabricated custom silicon for proof-of-reality. | <https://tinytapeout.com/> |

---

## 5. Embedded, Controls & Robotics (`embedded`)

Ontology stages: **Stage 2–3** · Subdisciplines: real-time firmware, PID/MPC, state machines, watchdogs, HIL, robotics.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **Zephyr RTOS** | Installable CLI / Headless | Production real-time OS for MCUs with `west` CLI, devicetree, and `twister` test runner | `west build -b ... && west twister` / `pip install west` | Clean hardware abstraction & automated unit/emulated CI across ARM/RISC-V/ESP32. | <https://github.com/zephyrproject-rtos/zephyr> |
| **PlatformIO CLI** | Installable CLI / Headless | Multi-board embedded build, library management & unit-test CLI | `pip install platformio` / `pio run && pio test` | Fast headless firmware compilation & CI for Arduino/ESP-IDF/STM32/RP2040. | <https://github.com/platformio/platformio-core> |
| **Renode** | Installable CLI / Headless | Deterministic headless multi-node MCU/SoC & peripheral emulator for firmware CI / virtual HIL | `renode-test suite.robot` / release package or Docker | Lets agents boot real compiled firmware binaries & fault-inject sensors in CI before hardware arrives. | <https://github.com/renode/renode> |
| **python-control** | Installable CLI / Headless | Classical & modern control systems (Bode, Nyquist, LQR, state-space, PID margins) | `pip install control` / `import control as ct` | Verify phase/gain margins analytically before tuning on physical actuators. | <https://github.com/python-control/python-control> |
| **MuJoCo** | Installable CLI / Headless | High-accuracy rigid-body, contact & tendon physics simulator for robotics & RL | `pip install mujoco` / `import mujoco` | Headless fast DoE & contact-rich robotics sim; always calibrate friction/damping against physical rig. | <https://github.com/google-deepmind/mujoco> |
| **Drake (`pydrake`)** | Installable CLI / Headless | Model-based robotics, multibody dynamics, trajectory optimization & MPC | `pip install drake` / `import pydrake` | Ideal for rigorous kinematics, inverse dynamics, and certifiable controllers. | <https://github.com/RobotLocomotion/drake> |
| **Pinocchio** | Installable CLI / Headless | Ultra-fast rigid-body dynamics & analytical derivatives for manipulators/humanoids | `pip install pin` / `import pinocchio` | Sub-microsecond kinematics/dynamics for real-time MPC & inverse kinematics. | <https://github.com/stack-of-tasks/pinocchio> |
| **ROS 2** | Reference / Specialized | Standard robotics middleware, TF2 transforms, bag replay & Gazebo simulation | `colcon build && colcon test` / apt or Docker | Best for multi-node autonomous robots; overkill for single-MCU consumer appliances. | <https://github.com/ros2/ros2> |
| **NVIDIA Warp (`warp-lang`)** | Installable CLI / Headless | Apache-2.0 Python framework that JIT-compiles `@wp.kernel` functions (via bundled LLVM) to CPU or NVIDIA CUDA kernels; differentiable (reverse-mode `wp.Tape`), with arrays, meshes, sparse/FEM (`warp.fem`) helpers; base of MuJoCo Warp and Newton | `pip install warp-lang` (Python >= 3.11) / `import warp as wp` | **CPU path verified 2026-12-26** on a CPU-only Linux x86-64 host (warp-lang 1.20.1): spring-mass, 1,000,000-particle free fall, and a gradient check all matched analytical values. No NVIDIA GPU/driver here, so GPU speed is unverified. First launch of each kernel pays a CPU JIT compile (~0.2–1.9 s); later processes load the cache in ~2 ms. Default scalars are float32. It is a low-level kernel framework, not a ready-made simulator. See [TOOL-PLAYBOOKS.md §11](TOOL-PLAYBOOKS.md#11-nvidia-warp-cpu-first-differentiable-kernels). | <https://github.com/NVIDIA/warp> · docs <https://nvidia.github.io/warp/> |
| **MuJoCo MJX (`mujoco-mjx`)** | Installable CLI / Headless | MuJoCo re-implemented in JAX/XLA for batched simulation on GPU/TPU (and CPU JAX) | `pip install mujoco-mjx` / `from mujoco import mjx` | DeepMind stack. Not yet run here; head-to-head ranking queued for the Grok 4.8+ competitive benchmark. | <https://github.com/google-deepmind/mujoco> |
| **MuJoCo Warp (MJWarp, `mujoco-warp`)** | Installable CLI / Headless | GPU-optimized MuJoCo built on NVIDIA Warp (DeepMind + NVIDIA, part of the Newton project); rigid bodies with contacts, soft bodies, cloth, SDFs | `pip install mujoco-warp` | Apache-2.0. README: needs an NVIDIA GPU for fast simulation, "supports CPU for development and debugging". Not yet run here; queued for competitive benchmark. | <https://github.com/google-deepmind/mujoco_warp> |
| **MuJoCo Menagerie** | Installable CLI / Headless | Curated MuJoCo models of arms, quadrupeds, and humanoids | `pip install mujoco-menagerie` or clone | Code/other content Apache-2.0, but **each model's XML/assets carry their own license** in that model's folder; check before redistribution. Queued for benchmark use as shared robot models. | <https://github.com/google-deepmind/mujoco_menagerie> |
| **MuJoCo Playground (`playground`)** | Reference / Specialized | Robot environments, RL tasks, and sim/real hardware workflows (system identification, Sim2Real) on `reaf-sim`/MuJoCo | `uv pip install "playground>=1.1"` (Python 3.12–3.15) | Apache-2.0. The original RSS 2025 JAX/MJX environments now live only under `rss2025/` and left PyPI after `playground==0.2.0`. GPU-oriented; queued for benchmark. | <https://github.com/google-deepmind/mujoco_playground> |
| **Gemini Robotics SDK ("Safari SDK")** | Reference / Specialized | Lifecycle tooling for Gemini Robotics models: serving, sim/real evaluation, data upload, fine-tuning | `pip` package from repo | Apache-2.0 source, **but "not an officially supported Google product" and most functionality requires the Gemini Robotics Trusted Tester Program**, so model access is gated. Not a physics engine; low priority for hardware engineering checks. | <https://github.com/google-deepmind/gemini-robotics-sdk> |
| **Open X-Embodiment** | Reference / Specialized | Large cross-lab robot-learning dataset in RLDS format, plus RT-1-X checkpoints | `gsutil` download from `gs://gdm-robotics-open-x-embodiment/` | Apache-2.0 repo; dataset is large and aimed at policy training, not engineering verification. | <https://github.com/google-deepmind/open_x_embodiment> |
| **`dm_robotics` / Robotics Transformer (RT-1)** | Reference / Specialized | Older DeepMind robotics libraries / RT-1 code | — | **Both repositories are archived** (`dm_robotics`: "no longer maintained", last release 0.10.0, Python 3.8–3.10; RT-1 last push 2024-01). Do not adopt for new work. | <https://github.com/google-deepmind/dm_robotics> · <https://github.com/google-research/robotics_transformer> |
| **OpenCV (`opencv/opencv`)** | Reference / Specialized | Computer vision & camera processing (Apache-2.0) | `import cv2` / distribution packages or source build | Use Apache-2.0 OpenCV DNN / RT-DETR rather than AGPL-3.0 Ultralytics for commercial products. | <https://github.com/opencv/opencv> |
| **Open3D (`isl-org/Open3D`)** | Reference / Specialized | 3D point-cloud and mesh processing (MIT) | `pip install open3d` / `import open3d as o3d` | Point-cloud and mesh processing for perception pipelines; calibrate sensor noise before trusting reconstructed geometry. | <https://github.com/isl-org/Open3D> |
| **slam_toolbox (`SteveMacenski/slam_toolbox`)** | Reference / Specialized | ROS 2 2D lidar SLAM (LGPL-2.1) | `apt install ros-<distro>-slam-toolbox` | LGPL-2.1; keep dynamically linked as a separate library in commercial products. | <https://github.com/SteveMacenski/slam_toolbox> |
| **MCAP (`foxglove/mcap`)** | Reference / Specialized | Robotics log/telemetry container and replay format (MIT) | `pip install mcap` / MCAP CLI | Portable robotics log container for replay and offline analysis. | <https://github.com/foxglove/mcap> |
| **MoveIt 2 (`moveit/moveit2`)** | Reference / Specialized | ROS 2 robotic arm motion planning (BSD-3-Clause) | ROS 2 binary install or source build | Motion planning for manipulators; validate planned trajectories against collision geometry and joint limits. | <https://github.com/moveit/moveit2> |
| **Nav2 (`ros-navigation/navigation2`)** | Reference / Specialized | ROS 2 mobile robot navigation stack (mixed LGPL-2.1-or-later / Apache-2.0 / BSD-3-Clause) | ROS 2 binary install or source build | Verify per-package license before shipping. | <https://github.com/ros-navigation/navigation2> |
| **Pico SDK (`raspberrypi/pico-sdk`)** | Reference / Specialized | Official RP2040 / RP2350 C/C++ firmware SDK (BSD-3-Clause) | `git clone` + CMake (`PICO_SDK_PATH`) | Official firmware SDK for RP2040 / RP2350; pair with host-side tests before flashing. | <https://github.com/raspberrypi/pico-sdk> |
| **SimpleFOC (`simplefoc/Arduino-FOC`)** | Reference / Specialized | Field-oriented motor-control (FOC) firmware library (MIT) | Arduino Library Manager or PlatformIO (`Simple FOC`) | FOC firmware library for BLDC and stepper motors; verify current sensing and torque limits on the physical motor. | <https://github.com/simplefoc/Arduino-FOC> |
| **PX4 Autopilot (`PX4/PX4-Autopilot`)** | Reference / Specialized | Permissive autopilot firmware stack (BSD-3-Clause) | `git clone https://github.com/PX4/PX4-Autopilot.git --recursive` | Preferred over GPL-3.0 ArduPilot for commercial distribution. | <https://github.com/PX4/PX4-Autopilot> |


**Robotics-simulator triage (2026-12-26):** NVIDIA Warp and the Google DeepMind open-source robotics stack were reviewed from their X posts and upstream repositories. Only the Warp CPU path has been run and checked here. MuJoCo (already listed), MJX, MuJoCo Warp, Menagerie, and Playground are real, active, open-source pieces; the Gemini Robotics SDK is open source but its models are gated behind a trusted-tester program; `dm_robotics` and RT-1 are archived. A full adversarial head-to-head benchmark of MuJoCo / MJX / MuJoCo Warp against NVIDIA Isaac Lab, Genesis, Drake, PyBullet, and Gazebo is queued for Grok 4.8+ and has **not** been run, so no ranking is claimed yet.
---

## 6. Software, Systems, Formal Verification & AI (`software`)

Ontology stages: **Stage 1–3** · Subdisciplines: software architecture, APIs, platforms, formal verification, security, AI components.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **Z3 SMT Solver** | Installable CLI / Headless | Satisfiability Modulo Theories solver for constraint solving, scheduling & formal proofs | `pip install z3-solver` / `import z3` | Proves safety interlocks, pinmux feasibility, and state-machine invariants deterministically. | <https://github.com/Z3Prover/z3> |
| **CBMC** | Installable CLI / Headless | Bounded Model Checker for C/C++ firmware (buffer overflows, integer overflow, assertions) | `cbmc --bounds-check --pointer-check file.c` / `apt install cbmc` | Catches undefined behavior & safety-critical bugs in bare-metal C firmware. | <https://github.com/diffblue/cbmc> |
| **TLA+ (TLC)** | Installable CLI / Headless | Formal specification & model checking for concurrent/distributed protocols & state machines | `java -cp tla2tools.jar tlc2.TLC Spec.tla` | Finds rare race conditions & recovery deadlocks; keep specs synced to implementation. | <https://github.com/tlaplus/tlaplus> |
| **StrictDoc** | Installable CLI / Headless | Git-native requirements-as-code & bidirectional traceability (req -> design -> test) | `pip install strictdoc` / `strictdoc export ...` | Replaces brittle requirement spreadsheets; integrates cleanly into Hardware CI & compliance audits. | <https://github.com/strictdoc-project/strictdoc> |
| **Python `unittest` / Rust `cargo` / Node `node --test`** | **Core / Recommended** | Native deterministic unit & property test runners | `python3 -m unittest`, `cargo test`, `node --test` | Mandatory CI gate for all engineering scripts, firmware host-tests & companion apps. | — |

---

## 7. Optical & Photonics Engineering (`optical`)

Ontology stages: **Stage 2–3** · Lens design, geometric raytracing, wave optics, diffraction, photonic ICs & spectral rendering.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **Optiland** | Installable CLI / Headless | Python/GPU-accelerated sequential optical design, Snell raytracing, MTF & lens optimization | `pip install optiland` / `import optiland` | Scriptable Zemax-class core workflow for multi-element lens DoE & aberration budgets. | <https://github.com/optiland/optiland> |
| **Ray-Optics** | Installable CLI / Headless | Geometric optical raytracing & multi-element lens modeling in Python | `pip install rayoptics` / `import rayoptics` | Clean paraxial/first-order layout & glass-catalog sanity checks. | <https://github.com/mjhoptics/ray-optics> |
| **MIT MEEP** | Reference / Specialized | Open-source FDTD electromagnetic & nanophotonic wave solver | `conda install -c conda-forge pymeep` | Full-wave Maxwell simulation for waveguides, gratings, and metasurfaces; heavy compute. | <https://github.com/NanoComp/meep> |
| **EMpy (`ElectroMagneticPython`)** | Installable CLI / Headless | Pure-Python/SciPy computational electromagnetics & photonics (MIT): 2×2 isotropic & 4×4 anisotropic multilayer transfer matrices, RCWA gratings, 2D waveguide mode solvers (`SVFDModeSolver`/`VFDModeSolver`), and optical ring resonators | `pip install ElectroMagneticPython` / `import EMpy` | Lightweight pip-installable bridge between ray optics (Optiland) and heavy 3D FDTD (MEEP). Verified `ElectroMagneticPython` 3.0.2 in scratch venv (2026-12-28): air-to-glass (`n=1.0->1.5`, `1.55 um`) `IsotropicTransferMatrix` gave exact Fresnel `Rp=Rs=0.04, Tp=0.96`. Gotcha: read `sol.Rp`/`sol.Rs` (not `sol.R`) and pass wavelength as a NumPy array in meters. | <https://github.com/lbolla/EMpy> |
| **POPPY & prysm** | Installable CLI / Headless | Physical optics diffraction propagation (STScI/JWST) & wavefront/MTF analysis | `pip install poppy prysm` | Ideal for telescope, LiDAR, laser & PSF/wavefront error budgets. | <https://github.com/spacetelescope/poppy> · <https://github.com/brandondube/prysm> |
| **gdsfactory** | Installable CLI / Headless | Python layout & verification framework for photonic integrated circuits (PICs) & MEMS | `pip install gdsfactory` / `import gdsfactory as gf` | Outputs foundry GDSII + KLayout DRC for silicon photonics & MEMS. | <https://github.com/gdsfactory/gdsfactory> |
| **Mitsuba 3** | Installable CLI / Headless | Differentiable physically-based spectral raytracer for light transport & radiometry | `pip install mitsuba` / `import mitsuba as mi` | Great for stray-light analysis, optical sensor radiometry & inverse rendering. | <https://github.com/mitsuba-renderer/mitsuba3> |

---

## 8. Biomedical & Human-Factors Engineering (`biomedical`)

Ontology stages: **Stage 2–4** · Biomechanics, soft-tissue FEA, medical imaging geometry & ergonomics.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **OpenSim** | Reference / Specialized | Musculoskeletal modeling, inverse kinematics/dynamics & human-motion simulation | `conda install -c opensim-org opensim` | Quantitative joint loads & ergonomic force bounds for wearables/assistive devices. | <https://github.com/opensim-org/opensim-core> |
| **FEBio** | Installable CLI / Headless | Nonlinear finite element solver tailored for biomechanics, soft tissue & hyperelastic contact | `febio4 -i model.feb` / release binary | Handles large-deformation biological tissues where linear structural FEA fails. | <https://github.com/febiosoftware/FEBio> |
| **3D Slicer (headless)** | Reference / Specialized | Open-source medical image (DICOM/CT/MRI) segmentation & anatomical STL/mesh generation | `Slicer --no-main-window --python-script proc.py` | Converts anatomical scans into reference meshes for custom-fit medical/wearable CAD. | <https://github.com/Slicer/Slicer> |

---

## 9. Chemical & Process Engineering (`chemical_process`)

Ontology stages: **Stage 2–3** · Reaction kinetics, battery electrochemistry, process simulation & thermophysical properties.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **PyBaMM** | Installable CLI / Headless | Physics-based continuum battery modeling (DFN, SPM, thermal & degradation/SEI) | `pip install pybamm` / `import pybamm` | Predicts C-rate voltage sag, cell heating & cycle life; calibrate to real cell datasheet/discharge curve. | <https://github.com/pybamm-team/PyBaMM> |
| **Cantera** | Installable CLI / Headless | Multiphase thermodynamics, chemical kinetics, catalysis & reactor networks | `pip install cantera` / `import cantera as ct` | Deterministic reactor & combustion bounds in Python DoE sweeps. | <https://cantera.org/> |
| **CoolProp** | Installable CLI / Headless | Pure/pseudo-pure fluid & humid-air equations of state | `pip install CoolProp` | Standard property backend for thermal/fluid/process sizing. | <https://github.com/CoolProp/CoolProp> |
| **DWSIM** | Reference / Specialized | Open-source CAPE-OPEN chemical process flowsheet simulator (CLI/Python automation) | `dwsim-cli` / cross-platform release | Flowsheet mass/energy balances for chemical/water/separation processes. | <https://github.com/DanWBR/dwsim> |

---

## 10. Industrial Design, Ergonomics, UX & Packaging (`industrial_design`)

Ontology stages: **Stage 2–5** · Photoreal visualization, 2D technical/packaging graphics & ergonomic jigs.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **Blender (headless)** | **Core / Recommended** | Headless Cycles/EEVEE multi-angle rendering & exploded-view inspection from STL/GLB | `blender -b -P render.py` | Use for visual sanity checks (floating parts, orientation, UX ergonomics) — never as proof of physical function. | <https://www.blender.org/> |
| **Inkscape CLI** | Installable CLI / Headless | Headless SVG-to-PDF/DXF/PNG conversion for die-lines, front panels, silkscreens & packaging | `inkscape --export-type=pdf panel.svg` / `apt install inkscape` | Deterministic packaging die-lines, labels & laser-cut enclosures. | <https://inkscape.org/> |

---

## 11. Regulatory & Safety Compliance (`regulatory`)

Ontology stages: **Stage 4** · Pre-compliance modeling, hazard traceability, fault analysis & documentation.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **StrictDoc** | Installable CLI / Headless | Bidirectional requirements, hazard/FMEA & verification traceability in Git | `pip install strictdoc` / `strictdoc export ...` | Generates audit-ready compliance matrices (UL/CE/FCC/ISO 13485/IEC 62304). Not a substitute for accredited lab testing. | <https://github.com/strictdoc-project/strictdoc> |
| **OpenEMS + ngspice** | Installable / Specialized | Pre-compliance radiated/conducted EMI checks & single-fault electrical stress analysis | See Section 3 | Catches obvious EMC/safety failures before paying for an accredited chamber; accredited lab test remains mandatory. | See Section 3 |

---

## 12. Design for Manufacturing & Assembly (`dfm`, `dfa`)

Ontology stages: **Stage 5** · CNC CAM toolpaths, 3D printing slicing, G-code controllers & automated DFM/DFA checks.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **PrusaSlicer / OrcaSlicer CLI** | Installable CLI / Headless | Headless 3D-printing slicing, overhang/support analysis, print-time & filament-mass estimation | `prusa-slicer --export-gcode --load cfg.ini part.stl` | Automates print-time, mass & overhang DFM checks inside Hardware CI. | <https://github.com/prusa3d/PrusaSlicer> · <https://github.com/SoftFever/OrcaSlicer> |
| **OpenCAMLib** | Installable CLI / Headless | C++/Python 3D CNC milling cutter-path algorithms (drop-cutter, waterline) | `pip install opencamlib` / C++ library | Scriptable CNC toolpath kernel (also used under FreeCAD CAM). | <https://github.com/aewallin/opencamlib> |
| **Kiri:Moto** | Installable CLI / Headless | Open-source CAM slicer/toolpath engine for CNC mills, lasers, and 3D printers | Node/CLI or browser (`grid-apps`) | Rapid headless G-code generation for 2.5D/3D CNC & laser-cut prototypes. | <https://github.com/GridSpace/grid-apps> |
| **LinuxCNC & GRBL / FluidNC** | Reference / Specialized | Open-source real-time CNC machine controller (LinuxCNC) & embedded motion firmware (GRBL/FluidNC) | Shop-floor controller / ESP32 firmware | Standard execution targets for G-code produced by FreeCAD CAM / OpenCAMLib. | <https://github.com/LinuxCNC/linuxcnc> · <https://github.com/bdring/FluidNC> |
| **CadQuery / trimesh DFM-DFA CI** | **Core / Recommended** | Automated min wall thickness, clearance, boolean interference & move-and-subtract assemblability | `tools/virtual-lab/hardware-ci/verify_hardware.py` | Deterministic DFA/DFM gate on every CAD commit. | [TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md) |
| **Klipper (`Klipper3d/klipper`)** | Reference / Specialized | High-speed 3D-printer motion firmware (GPL-3.0) | Host install per upstream docs; MCU firmware build | GPL-3.0 source-offer obligation if modified firmware is distributed. | <https://github.com/Klipper3d/klipper> |

---

## 13. Quality Assurance, Metrology & Hardware CI (`quality`)

Ontology stages: **Stage 3–6** · Unit-aware calculations, statistical process control, DoE sweeps & regression gates.

| Tool | Status | What It Does | CLI / Python Entrypoint & Install | Virtual Lab / CI Fit & Gotchas | Official URL |
|---|---|---|---|---|---|
| **`engcalc` (`qalc` + `pint` + `sympy` + `scipy`)** | **Core / Recommended** (`./tools/engcalc`) | Stateless dual-engine unit-checked calculator, symbolic algebra & worst-case/RSS tolerance stack-up | `./tools/engcalc --expr ...` / `--rss ...` / `--py ...` | Mandatory anti-mental-math gate across every discipline and phase gate. | [TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md#1-engcalc) |
| **Virtual Lab & Hardware CI Suite** | **Core / Recommended** (`tools/virtual-lab/`) | LHS DoE, factorial CAD, CalculiX sweep, 3-check Overview Estimate Audit & nominal Hardware CI | `tools/virtual-lab/overview_estimate_check.py`, `hardware-ci/verify_hardware.py` | Automates phase-gate sanity checks, Pareto sweeps & scar-tissue regression tests. | [VIRTUAL-LAB-AND-EXECUTION.md](../VIRTUAL-LAB-AND-EXECUTION.md) |

---

## Maintenance Rule

The weekly outward sweep that looks for new resources is defined in [TEAM-OPTIMIZATION-PROTOCOL.md](../TEAM-OPTIMIZATION-PROTOCOL.md#1a-weekly-cross-domain-open-source-resource-discovery). When a new open-source tool is verified on a real task:
1. Add its exact CLI/Python invocation and any discovered gotchas to [TOOL-PLAYBOOKS.md](TOOL-PLAYBOOKS.md) (Step 3 of the Tool Review Ritual).
2. Update its status tag in this Atlas only after actually running and verifying it on the target environment.
