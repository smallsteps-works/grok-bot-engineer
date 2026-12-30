# Engineering taxonomy and ontology

Body of knowledge for the path from `<idea>` to `<product in a happy consumer's hands>`.
This file is the readable map. [ontology.json](ontology.json) is the same graph, for queries.

It sits beside [README.md](README.md), [ENGINEERING_BOT_MANUAL.md](ENGINEERING_BOT_MANUAL.md), and an optional local `GRAPH.md` chapter index. It does not replace domain chapters or skills.
If it disagrees with an active skill or with the project owner's own terms, the skill and the owner's terms win until they accept a change.

**Do not load this whole file on every task.** Enter at the stage you are in, read that stage's nodes, and follow only the edges that touch your decision. Specialists also pull the neighbor edges named in [TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md). When a design is stuck, or a change must not regress, use [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md): the DoE virtual lab, sim-to-real calibration, Hardware CI, ICDs and hard budgets, ugly prototypes, and the scar-tissue failure-to-test loop.

Graph size: **135 nodes**, **315 typed edges**.

Optional node fields: `evidence` (`measured` | `simulated` | `assumed` | `placeholder`; no `proven_in_lab` tier until a running lab gate exists) and `failure` (`symptom`, `root_cause`, `fix`, `self_check {method, recipe, pass_when}` on `failure_mode` nodes).

## Relation types

Every edge has exactly one of these types. Direction matters.

| Type | Meaning | Count |
|---|---|---|
| `constrains` | A constrains B: A sets a limit, interface, or condition that B must satisfy. B may not violate A without an explicit, recorded change to A. | 86 |
| `requires` | A requires B: A cannot be completed, trusted, or released without B. | 63 |
| `verifies` | A verifies B: A is evidence that B meets its stated criterion. A simulation verifies a model claim; only a physical or end-to-end measurement verifies a functional product claim. | 43 |
| `trades_off_against` | A trades_off_against B: improving A tends to worsen B. The choice must be explicit and quantified. | 17 |
| `hands_off_to` | A hands_off_to B: A is the upstream step that passes its artifact, decision, or constraint set to B. The lifecycle runs forward on these edges, and field learning returns on them. | 72 |
| `fails_via` | A fails_via B: A fails in design, build, or use through failure mode B. | 34 |

## Lifecycle

The forward path is carried by `hands_off_to`. Field learning returns by `v2_feedback` to `user_need` and `requirements`.

```text
idea
  -> user need -> human impact -> gestalt -> success metric
  -> requirements -> physics floor -> system architecture -> interfaces
  -> disciplines (mechanical, materials/thermal, electrical, embedded, software, specialized, industrial design)
  -> math bounds -> CAD B-rep -> FEA (when useful) -> cheap benchtop test -> proof-of-reality gate
  -> EVT -> DVT -> PVT
  -> IP and regulatory run beside this path; they do not replace the physical test
  -> DFM / DFA -> BOM -> supply chain -> manufacturing -> fulfillment -> go-to-market
  -> product in a happy consumer's hands -> field telemetry -> v2 feedback
  -> back to user need and requirements
```

A patent draft, a render, a CAD collision pass, or a roadmap can sit on this path. None of them is the product in a happy consumer's hands.

## Stage 0: Problem Gestalt, User Value, Market and Human-Impact Framing

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `idea` | Idea | lifecycle | A proposed product, feature, or process, before the need and the success test are separated from the proposed solution. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `user_need` | User need and job to be done | concept | The outcome a real user is trying to get, stated apart from any particular mechanism. Intake restates the underlying outcome rather than a literal workaround, and confirms it before requirements lock. For an unresolved issue, find why it remains unresolved and separate symptoms from the fundamental bottleneck. | `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `human_impact` | Human-impact framing | concept | How the idea could help people, and whether pursuing it is worth the effort. Standing rule: explore realistic benefit to humanity before committing. For a novel uplift or protection idea, name who is uplifted or what good is protected and how the world is measurably better if it works, while protecting the spark and stress-testing it from first principles. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `market_context` | Market and alternatives | concept | Existing products, substitutes, and the gap the new product must beat on the user's actual outcome. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `gestalt` | Problem gestalt | gate | A short restatement of the intended outcome, the constraints actually set, and what working would look like, taken from the owner's own inputs. Stage 0 intake separates a described workaround from the desired outcome, confirms that outcome with the user, and asks whether the idea is standalone or mates with an existing host product. Classify the idea as a novel uplift or protection idea, an unresolved-issue idea, or a hybrid; investigate it with the user while running massive background research in parallel; and guide vision development by that track before requirements lock. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `success_metric` | Measurable success metric | artifact | A pass/fail number or observable outcome named before design and before any test. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `stated_vs_root` | Stated solution versus root need | concept | The proposed embodiment is a hypothesis. The root need may be met by a simpler embodiment. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `fm_wrong_problem` | Solving the stated solution instead of the need | failure_mode | Effort goes into an embodiment the user did not need. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `engineering_mindset` | Engineering mindset and operating maxims | concept | Foundational operating rules for every domain: first principles, question requirements, delete before simplify, urgency, negative feedback, truth-seeking, and Any user input is error. | [ENGINEERING_MINDSET.md](ENGINEERING_MINDSET.md), [references/ELON_INTERVIEW_CORPUS.md](references/ELON_INTERVIEW_CORPUS.md) | — |
| `veracity_audit_gate` | Independent veracity audit gate | gate | Mandatory cross-cutting gate: never let a worker grade its own homework. Before a substantive deliverable or subagent output is reported as fact, committed, or published, a fresh-context verifier that did not author the work runs a blinded, alternate-route check (without seeing the first agent's answer or reasoning, using a different method, source, or solver where possible) on quotes, attributions, numbers, simulations, licenses, and safety claims. Insights from both routes shape any fix; unresolved gaps are labeled UNVERIFIED or removed and re-verified. | [TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md), [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), [ENGINEERING_MINDSET.md](ENGINEERING_MINDSET.md) | — |

## Stage 1: First-Principles Physics, Requirements and System Architecture

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `requirements` | Requirements | artifact | Must and want requirements, each with a reason, a metric, and a label of measured, assumed, or placeholder. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `hardware/01-first-principles-physics-and-bounds.md` | — |
| `physics_floor` | Physics and logic floor | gate | Order-of-magnitude bounds that kill impossible specs before CAD: energy, force, heat, time, bandwidth, cost. | `hardware/01-first-principles-physics-and-bounds.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `system_architecture` | System architecture | artifact | The simplest partition of functions, interfaces, and energy or information flows that can meet the metric. Lock the primary programming language and stack at Stage 1 freeze via the Software Language & Stack Arbitration Panel + ADR. | `hardware/01-first-principles-physics-and-bounds.md`, `systems-and-ai/03-software-and-embedded-architecture.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `interfaces` | Interfaces and datums | concept | Named boundaries between subsystems and to the host, user, power, and environment. When a product mates with an existing host, look up OEM specifications and dimensions first; if they are missing, use orthographic-first photo-overlay CAD metrology with provenance tags, and do not lock mating dimensions from an unverified verbal description. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `systems-and-ai/03-software-and-embedded-architecture.md` | [12-photo-overlay-cad-metrology-headless-opencv--engcalc](tools/TOOL-PLAYBOOKS.md#12-photo-overlay-cad-metrology-headless-opencv--engcalc) |
| `nomenclature` | Project language and reference frames | artifact | One name per part, standard direction words, and a versioned labeled reference design. | `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `safety_floor` | Safety floor | gate | Hazards that must be impossible or independently cut off: burn, pinch, shock, runaway heat, data loss, unsafe motion. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md`, `systems-and-ai/03-software-and-embedded-architecture.md` | — |
| `inherent_user_safety` | Inherent user safety engineering | concept | First-principles design protocol that eliminates or physically bounds user hazards (cuts, pinches, burns, shock, radiation, toxic/choking, misuse) across every user-facing part, independent of and upstream of CFR/regulatory compliance. | [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) | — |
| `hazard_control_hierarchy` | Hierarchy of hazard controls | concept | Enforced 5-level engineering order: (1) eliminate hazard by physics/geometry, (2) substitute safer material/energy, (3) inherent engineering controls and independent hardware interlocks, (4) guarding/containment, (5) explicit residual-risk warnings and PPE as last resort only. | [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) | — |
| `cost_target` | Cost and simplicity target | concept | Target cost, part count, and customer effort. Delete before optimizing. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `reference_design` | Versioned reference design | artifact | The labeled baseline everyone checks against, with a change list. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `fm_impossible_spec` | Spec that violates a physics floor | failure_mode | A requirement that energy, heat, strength, time, or cost cannot meet. | `hardware/01-first-principles-physics-and-bounds.md` | — |
| `icd_budgets` | Frozen interfaces and hard budgets (ICD) | artifact | A short interface control document that freezes mechanical, electrical, and software interfaces, and allocates mass, power, thermal, tolerance, and unit-cost budgets with a reserve, so specialists can work in parallel. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |

## Stage 2: Core Engineering Disciplines and Sub-Disciplines

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `mechanical` | Mechanical and structural engineering | discipline | Shape, constraint, motion, strength, and fit. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |
| `kinematics` | Kinematics and motion | subdiscipline | Degrees of freedom, ranges, speeds, and clearances through the motion. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification), [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `mechanisms` | Mechanisms | subdiscipline | Linkages, flexures, cams, and transmissions that turn an input into the needed motion. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification) |
| `exact_constraint` | Exact constraint | subdiscipline | Each degree of freedom constrained once. Over-constraint binds; under-constraint rattles. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification) |
| `gdt` | GD&T and datums | subdiscipline | Geometric tolerances tied to datums that match how the part is located in use. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc), [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification) |
| `tolerances` | Tolerances and stack-up | subdiscipline | Worst-case and RSS stacks, including thermal growth, against the real host. Include photo-measurement uncertainty from the independent scale cross-check in the mating stack. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `hardware/05-dfm-prototyping-and-path-to-production.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `vibrations` | Vibrations | subdiscipline | Natural frequencies, excitation, and resonance that loosen, blur, or fatigue a product. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [3-numerical-physics-thermal-control-and-tolerance-simulation](tools/TOOL-PLAYBOOKS.md#3-numerical-physics-thermal-control-and-tolerance-simulation), [4-mesh-and-fea-gmsh--calculix](tools/TOOL-PLAYBOOKS.md#4-mesh-and-fea-gmsh--calculix) |
| `fatigue` | Fatigue and durability | subdiscipline | Cyclic stress, stress concentrations, and life under repeated use. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | [4-mesh-and-fea-gmsh--calculix](tools/TOOL-PLAYBOOKS.md#4-mesh-and-fea-gmsh--calculix), [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `acoustics` | Acoustics and noise | subdiscipline | Airborne and structure-borne noise, rattle, and tonal annoyance. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `stiffness` | Stiffness and load path | subdiscipline | Deflection under load, closed sections, and a continuous path to the host or ground. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `hardware/01-first-principles-physics-and-bounds.md` | [4-mesh-and-fea-gmsh--calculix](tools/TOOL-PLAYBOOKS.md#4-mesh-and-fea-gmsh--calculix), [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `materials` | Materials, thermal, fluid, and surface engineering | discipline | What the part is made of, how heat and fluids move, and how surfaces touch. | `hardware/03-materials-thermal-and-contact-physics.md` | — |
| `polymers` | Polymers | subdiscipline | Creep, heat deflection, anisotropy of printed parts, and melt behavior. | `hardware/03-materials-thermal-and-contact-physics.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `metals` | Metals | subdiscipline | Strength, stiffness, conductivity, corrosion, and joining. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `coatings` | Coatings and surface finish | subdiscipline | Non-stick, wear, and corrosion coatings, and the finish the user sees and touches. | `hardware/03-materials-thermal-and-contact-physics.md` | — |
| `heat_transfer` | Heat transfer | subdiscipline | Conduction, convection, radiation, thermal resistance, and temperature uniformity. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/01-first-principles-physics-and-bounds.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc), [3-numerical-physics-thermal-control-and-tolerance-simulation](tools/TOOL-PLAYBOOKS.md#3-numerical-physics-thermal-control-and-tolerance-simulation) |
| `rheology` | Rheology and melt flow | subdiscipline | How a soft or molten material flows, relaxes, and sets under shear and pressure. | `hardware/03-materials-thermal-and-contact-physics.md` | [3-numerical-physics-thermal-control-and-tolerance-simulation](tools/TOOL-PLAYBOOKS.md#3-numerical-physics-thermal-control-and-tolerance-simulation) |
| `fluids` | Fluid mechanics | subdiscipline | Pressure drop, flow rate, sealing, and cooling flow. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/01-first-principles-physics-and-bounds.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc), [3-numerical-physics-thermal-control-and-tolerance-simulation](tools/TOOL-PLAYBOOKS.md#3-numerical-physics-thermal-control-and-tolerance-simulation) |
| `corrosion` | Corrosion and environmental degradation | subdiscipline | Galvanic couples, humidity, UV, chemicals, and aging. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `tribology` | Tribology, friction, and wear | subdiscipline | Friction, sticking, lubrication, abrasion, and release. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `electrical` | Electrical, power, and RF/EMC engineering | discipline | Power delivery, signals, sensing, actuation drive, and electromagnetic compatibility. | `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `power_electronics` | Power electronics and power budget | subdiscipline | Supplies, conversion, current limits, wiring, and connectors. | `hardware/04-ee-embedded-sensors-and-actuators.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `analog_digital` | Analog and digital circuits | subdiscipline | Signal conditioning, logic levels, timing, and noise margins. | `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `sensors` | Sensors | subdiscipline | What is measured, accuracy, drift, placement, and failure detection. | `hardware/04-ee-embedded-sensors-and-actuators.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `actuators` | Actuators | subdiscipline | Motors, heaters, solenoids, and the force, torque, speed, and heat they can deliver. | `hardware/04-ee-embedded-sensors-and-actuators.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `electrical_safety` | Electrical and thermal safety | subdiscipline | Insulation, fusing, independent thermal cutoffs, and safe failure. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `emi_esd` | EMI, EMC, and ESD | subdiscipline | Emissions, immunity, grounding, shielding, and electrostatic discharge. | `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `pcb_ecad` | PCB layout and ECAD-as-code | subdiscipline | Schematic capture, PCB layout, headless ERC/DRC, Gerber/BOM/STEP export, and code-first ECAD (KiCad CLI, atopile, tscircuit, SKiDL). | `tools/TOOL-PLAYBOOKS.md`, `tools/OPEN-SOURCE-TOOLCHAINS.md` |
| `silicon_eda` | Custom silicon (ASIC/FPGA) and open-source EDA | subdiscipline | RTL synthesis, HDL construction, verification, open foundry PDKs (SKY130, IHP SG13G2), and RTL-to-GDSII flows (Yosys, Verilator, cocotb, OpenROAD, LibreLane, KLayout, Magic, Xschem). | `tools/TOOL-PLAYBOOKS.md`, `tools/OPEN-SOURCE-TOOLCHAINS.md` |
| `embedded` | Embedded, controls, and robotics | discipline | Real-time behavior that senses, decides, and acts on hardware. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `systems-and-ai/03-software-and-embedded-architecture.md` | — |
| `firmware` | Real-time firmware | subdiscipline | Timing, interrupts, startup, and bounded behavior on the controller. Target firmware language/RTOS choices require a Stage 1 Software Language & Stack Arbitration Panel + ADR before lock. | `systems-and-ai/03-software-and-embedded-architecture.md`, `hardware/04-ee-embedded-sensors-and-actuators.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `pid_mpc` | Feedback control: PID and MPC | subdiscipline | Closed-loop control used only where passive design cannot hold the metric. | `hardware/04-ee-embedded-sensors-and-actuators.md` | [3-numerical-physics-thermal-control-and-tolerance-simulation](tools/TOOL-PLAYBOOKS.md#3-numerical-physics-thermal-control-and-tolerance-simulation) |
| `state_machines` | State machines | subdiscipline | Explicit modes, transitions, and illegal-state handling. | `systems-and-ai/03-software-and-embedded-architecture.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `watchdogs` | Watchdogs and fault handling | subdiscipline | Independent detection of hangs, sensor loss, and runaway outputs, with a safe state. | `systems-and-ai/03-software-and-embedded-architecture.md`, `hardware/04-ee-embedded-sensors-and-actuators.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `hil` | Hardware-in-the-loop | subdiscipline | Controller tested against real or emulated hardware I/O before the product is trusted. | `systems-and-ai/02-simulation-and-deterministic-verification.md`, `hardware/04-ee-embedded-sensors-and-actuators.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement), [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `robotics` | Robotics | subdiscipline | Coordinated sensing, planning, and actuation on a moving machine. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |
| `software` | Software, systems, and AI engineering | discipline | Applications, services, data, and AI components of a product. | `systems-and-ai/03-software-and-embedded-architecture.md`, `systems-and-ai/04-ai-agent-engineering-workflows.md` | — |
| `sw_architecture` | Software architecture | subdiscipline | Minimum viable structure, module boundaries, and the shared core versus each product wedge. Primary language and runtime choices require a Stage 1 Software Language & Stack Arbitration Panel + ADR before implementation. | `systems-and-ai/03-software-and-embedded-architecture.md` | — |
| `apis` | APIs and data contracts | subdiscipline | Stable interfaces, schemas, versioning, and error behavior. | `systems-and-ai/03-software-and-embedded-architecture.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `platforms` | Mobile, desktop, and cloud | subdiscipline | Platform shipping constraints: install, permissions, offline behavior, updates. | `systems-and-ai/03-software-and-embedded-architecture.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `formal_verification` | Formal and property verification | subdiscipline | Invariants, property tests, and formal checks for critical logic. | `systems-and-ai/02-simulation-and-deterministic-verification.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification) |
| `security` | Security and privacy | subdiscipline | Least privilege, secrets handling, update integrity, and protection of user data. | `systems-and-ai/03-software-and-embedded-architecture.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `ai_components` | AI components | subdiscipline | Models and agents inside the product, with deterministic checks around their outputs. | `systems-and-ai/04-ai-agent-engineering-workflows.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | — |
| `optical` | Optical and photonics | discipline | Imaging, illumination, lenses, alignment, and measurement by light. | `systems-and-ai/02-simulation-and-deterministic-verification.md`, `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |
| `biomedical` | Biomedical and human-factors engineering | discipline | Contact with the body, clinical claims, biocompatibility, and safe use by people. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `chemical_process` | Chemical and process engineering | discipline | Reactions, mixing, separations, process safety, and scale-up. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/01-first-principles-physics-and-bounds.md` | — |
| `industrial_design` | Industrial design, ergonomics, UX, and packaging | discipline | How the product is understood, held, installed, serviced, and unboxed. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `ergonomics` | Ergonomics and human factors | subdiscipline | Reach, force, posture, visibility, and error-proof use. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `ux` | User experience and usability | subdiscipline | The customer's path from first touch to the outcome, including setup. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/03-software-and-embedded-architecture.md` | — |
| `packaging` | Packaging and unboxing | subdiscipline | Protection in shipping and a first experience that does not require a manual to start. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `serviceability` | Serviceability | subdiscipline | Access, fasteners, replacement, and repair without destroying the product. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |
| `fm_floating` | Floating or colliding parts | failure_mode | No load path, no host attachment, or interference through the motion. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `fm_overconstraint` | Over-constraint or tolerance bind | failure_mode | Parts bind, rattle, or miss the host because constraints or stacks were not designed. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |
| `fm_thermal_runaway` | Thermal runaway or burn | failure_mode | A heater or power stage exceeds safe temperature because control or the independent cutoff failed. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `fm_stick_wear` | Sticking, wear, or release damage | failure_mode | Contact physics ruins the surface, jams motion, or wears the tool. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `fm_emi` | EMI, ESD, or power integrity failure | failure_mode | Noise, discharge, or wiring drops reset or damage electronics. | `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `fm_control_fault` | Unsafe or unstable control | failure_mode | A control loop, state machine, or missing watchdog leaves the product in a bad state. | `systems-and-ai/03-software-and-embedded-architecture.md`, `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `fm_user_injury_hazard` | Preventable user injury hazard | failure_mode | User-facing part causes laceration, pinch/crush/entrapment, tip-over/stored-energy impact, burn/scald, electric shock, radiation/optical/acoustic injury, ingestion/choking/asphyxiation, or foreseeable-misuse harm that geometry or physics could have prevented. | [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) | — |
| `fm_software_only_interlock` | Software-only safety interlock | failure_mode | Safety-critical hazard (thermal runaway, radiation/laser emission, crush/pinch motion, HV energization) is gated solely by firmware or software without an independent hardware cutoff or mechanical interlock (Therac-25 anti-pattern). | [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) | — |

## Stage 3: Verification, Simulation and Physical Prototyping

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `math_bounds` | Math bounds and unit-checked calculation | verification | engcalc and scripted models that bound the design before geometry is trusted. | `hardware/01-first-principles-physics-and-bounds.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc), [3-numerical-physics-thermal-control-and-tolerance-simulation](tools/TOOL-PLAYBOOKS.md#3-numerical-physics-thermal-control-and-tolerance-simulation) |
| `cad_brep` | CAD B-rep verification | verification | Scripted solid checks: validity, volume, envelope, interference, assemblability. Host dimensions taken from photo-overlay metrology still need a physical fit check before they are treated as verified mating geometry. | `hardware/02-mechanical-cad-tolerances-and-mechanisms.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification), [5-visual-render-inspection](tools/TOOL-PLAYBOOKS.md#5-visual-render-inspection), [12-photo-overlay-cad-metrology-headless-opencv--engcalc](tools/TOOL-PLAYBOOKS.md#12-photo-overlay-cad-metrology-headless-opencv--engcalc) |
| `fea` | FEA | verification | Structural or thermal finite-element analysis of a meshed solid. | `systems-and-ai/02-simulation-and-deterministic-verification.md`, `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [4-mesh-and-fea-gmsh--calculix](tools/TOOL-PLAYBOOKS.md#4-mesh-and-fea-gmsh--calculix) |
| `cfd` | CFD | verification | Flow and conjugate heat-transfer simulation. No CFD solver is installed on the shared box. | `systems-and-ai/02-simulation-and-deterministic-verification.md`, `hardware/03-materials-thermal-and-contact-physics.md` | — |
| `spice` | SPICE circuit simulation | verification | Circuit simulation. ngspice is not installed on the shared box. | `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `rtl_gdsii_signoff` | RTL-to-GDSII and mixed-signal signoff | verification | Deterministic RTL linting, cocotb regression, formal proof (SymbiYosys), static timing, PVT corner SPICE, Magic/KLayout DRC, and Netgen LVS before tape-out. | `tools/TOOL-PLAYBOOKS.md`, `tools/OPEN-SOURCE-TOOLCHAINS.md` |
| `benchtop_test` | Cheap benchtop physical test | gate | A physical test, preferably under a small budget, of the number-one physics risk against the success metric. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `evt` | EVT engineering validation | verification | Engineering builds that prove the design intent on real parts. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `dvt` | DVT design validation | verification | Design-intent builds that prove requirements, reliability, and compliance readiness. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `pvt` | PVT production validation | verification | Production-process builds that prove the factory can make the validated design. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `proof_of_reality` | Proof-of-reality gate | gate | A functional result is a physical or end-to-end test against the success metric. Renders, CAD audits, patent drafts, and roadmaps do not pass this gate. | `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | — |
| `user_facing_safety_gate` | User-facing part safety gate | gate | Mandatory 6-step verification gate for every user-facing part, surface, emission, or interface: contact-mode triage, quantitative physical floors, single-fault and foreseeable-misuse audit, hardware-independent interlock check, deterministic CAD/engcalc/CI check, and physical proof-of-reality test. | [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md), [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md) | — |
| `deterministic_verification` | Deterministic verification | concept | A frozen check another run can repeat: script, solver, test suite, or measurement. A model does not grade its own design. | `systems-and-ai/02-simulation-and-deterministic-verification.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | [6-software-and-firmware-verification](tools/TOOL-PLAYBOOKS.md#6-software-and-firmware-verification), [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification) |
| `fm_self_grade` | Self-graded or unverified claim | failure_mode | A design is called working because its author, a render, or an unchecked simulation said so. | `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | — |
| `fm_doc_substitute` | Documents substituted for a physical test | failure_mode | CAD, patent drafts, simulations, or roadmaps are treated as a functional product. | `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md`, `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `doe_virtual_lab` | DoE virtual lab | verification | When stuck or exploring a sensitive design space: reduce the issue to the smallest physical question, write falsifiable hypotheses, and run a scripted 50-100 variation sweep that reports pass/fail, margins, cliffs, and the Pareto frontier. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `systems-and-ai/02-simulation-and-deterministic-verification.md` | [8-doe-parametric-sweep-recipe](tools/TOOL-PLAYBOOKS.md#8-doe-parametric-sweep-recipe) |
| `sim_to_real` | Sim-to-real calibration gate | gate | Before trusting a simulated optimum, anchor the top 2-3 finalists with one cheap physical sanity test or a published datasheet, and record the sim-versus-real error. If the error exceeds the threshold, fix the boundary conditions and re-sweep. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `hardware_ci` | Hardware CI | verification | One fast verification command on every edit to a parametric CAD script, physics script, or BOM: interference, minimum wall, mass, RSS tolerance stack, thermal margin, and unit BOM cost. A regression is rejected immediately. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `systems-and-ai/02-simulation-and-deterministic-verification.md` | [8-doe-parametric-sweep-recipe](tools/TOOL-PLAYBOOKS.md#8-doe-parametric-sweep-recipe), [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification) |
| `ugly_prototype` | Ugly prototype | gate | A cheap subsystem rig or printed coupon, targeted under $50, that retires the number-one physics risk before enclosure polish, aesthetics, or a full-assembly render. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `hardware/05-dfm-prototyping-and-path-to-production.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `scar_tissue` | Scar-tissue failure-to-test loop | concept | After a simulation, print, rig, or prototype fails: append a 5-line failure-log entry and add one permanent deterministic check to Hardware CI, and patch the tool playbook if the failure was a tool gotcha. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `hardware/06-hardware-failure-modes-and-red-teaming.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `fm_sim_gap` | Sim-to-real gap | failure_mode | A sweep optimizes wrong boundary conditions to a precise wrong answer, and the simulated optimum fails when the real contact, convection, friction, or fixture differs. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `test_to_failure` | Test-to-failure and margin discovery | verification | Before a freeze, push a design past its nominal load, heat, voltage, speed, or cycles, in simulation sweeps and on cheap physical coupons or rigs, until it fails. Record the real failure mode and location, the cliff, and the discovered margin (failure level / nominal demand), and compare it with the claimed safety factor. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `hardware/06-hardware-failure-modes-and-red-teaming.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `overview_estimate_audit` | Recurrent overview estimate audit | verification | At every major phase gate, audit headline results with a different, simpler method: check the units, push a limiting case inside or at the edge of the model's claimed validity range, and compare the size with an independent conservation-law, scaling, or reference estimate. Catches accuracy errors hidden behind high precision. | `hardware/01-first-principles-physics-and-bounds.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md`, [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md) | [three-check-sanity-pattern](tools/TOOL-PLAYBOOKS.md#three-check-sanity-pattern) |
| `fm_precise_but_inaccurate` | Precise but inaccurate result | failure_mode | A detailed CAD, FEA, or sweep result is reported with many digits but is wrong because a unit, sign, boundary condition, load, or assumption is wrong. Repeating or refining the same model does not reveal it. | `hardware/01-first-principles-physics-and-bounds.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | — |
| `fm_untested_margin` | Margin assumed, never tested to failure | failure_mode | A design passes at nominal load and its safety factor is treated as known, but the real failure mode, cliff, and margin were never found by pushing it to failure, so it fails in use at a lower level or in a different mode than assumed. | [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md), `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |

## Stage 4: IP/Patents and Regulatory/Safety Compliance

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `prior_art` | Prior art and freedom to operate | concept | What already exists, and whether the product can be made and sold without infringing. Generic searches only. | `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `provisional` | Provisional patent filing | artifact | A dated disclosure. It does not prove the product works. | `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `utility_filing` | Utility patent filing | artifact | A non-provisional filing. Filing and payment need the owner's approval. | `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `ul` | UL and product-safety listing | compliance | Safety listing where the product class requires it. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `fcc` | FCC and radio compliance | compliance | Emissions and radio authorization for electronic and wireless products. | `hardware/04-ee-embedded-sensors-and-actuators.md` | — |
| `ce` | CE marking | compliance | EU conformity, including applicable directives for safety, EMC, and substances. | `hardware/04-ee-embedded-sensors-and-actuators.md`, `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `fda` | FDA and medical claims | compliance | Applies when the product is a medical device or makes a clinical claim. | `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `cpsc` | CPSC and consumer product safety | compliance | Consumer-product hazards, including products used by children. | `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `rohs` | RoHS and restricted substances | compliance | Material restrictions that constrain coatings, solders, and purchased parts. | `hardware/03-materials-thermal-and-contact-physics.md`, `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `regulatory` | Regulatory and safety compliance | discipline | The set of rules that must be designed in before production, not inspected in afterward. | `hardware/06-hardware-failure-modes-and-red-teaming.md`, `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `fm_compliance_late` | Compliance discovered after design freeze | failure_mode | A safety, radio, substance, or medical rule forces a redesign late. | `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |

## Stage 5: DFM, DFA, Supply Chain, Costing and Quality Assurance

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `dfm` | Design for manufacturing | discipline | Geometry and process choices the chosen factory can hold at the target cost. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `dfa` | Design for assembly | discipline | Part count, insertion direction, fasteners, and poka-yoke. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | [2-parametric-cad-and-b-rep-verification](tools/TOOL-PLAYBOOKS.md#2-parametric-cad-and-b-rep-verification) |
| `supply_chain` | Supply chain | concept | Sources, lead times, and continuity of purchased parts and materials. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `costing` | Costing and COGS | concept | Unit cost from BOM, process, yield, labor, packaging, and scrap. | `hardware/05-dfm-prototyping-and-path-to-production.md` | [1-engcalc](tools/TOOL-PLAYBOOKS.md#1-engcalc) |
| `bom` | Bill of materials | artifact | Every part, material, and purchased item, with source and cost. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `tooling` | Tooling | concept | Molds, dies, fixtures, and the volume at which custom tooling pays back. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `dual_sourcing` | Dual sourcing | concept | A second qualified source for parts whose loss would stop shipment. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `incoming_qc` | Incoming quality control | concept | Checks on received parts against the drawing before they enter assembly. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/02-mechanical-cad-tolerances-and-mechanisms.md` | — |
| `eol_test` | End-of-line test fixtures | concept | A production test that catches functional defects before the unit ships. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `systems-and-ai/02-simulation-and-deterministic-verification.md` | [7-benchtop-physical-test-and-measurement](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement) |
| `user_manual_and_qsg` | User manual, quick start guide, and CAD assembly drawings | artifact | Federally compliant (ANSI Z535.6/ISO 3864 + CPSC/FCC/UL/FDA/CE/RoHS) yet plain, common-sense Quick Start Guide and full User Manual with simplified IKEA-style hidden-line CAD projection drawings and explicit Level-5 residual-risk warnings. | [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) | [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md) |
| `quality` | Quality assurance | discipline | The system that keeps shipped units inside the success metric. | `hardware/05-dfm-prototyping-and-path-to-production.md`, `hardware/06-hardware-failure-modes-and-red-teaming.md` | — |
| `fm_unmakeable` | Design that cannot be made or assembled at cost | failure_mode | Tooling, tolerances, or assembly steps the process cannot hold. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |

## Stage 6: Manufacturing, Fulfillment, Go-To-Market, Field Telemetry and Customer Delight

| ID | Name | Kind | What it is | Chapters | Playbooks |
|---|---|---|---|---|---|
| `manufacturing` | Manufacturing | lifecycle | Making units with the validated process, tooling, and quality checks. | `hardware/05-dfm-prototyping-and-path-to-production.md` | — |
| `fulfillment` | Fulfillment | lifecycle | Packing and delivering the unit so it arrives usable, under a distribution plan customized to the product profile (size, weight, fragility, shelf life, hazmat/battery limits, SKU count, margin), the scope and volume (small-batch validation, growing DTC, high-volume consumer, or B2B), and the owner's preferred hands-on vs. hands-off workload. Candidate channels: Etsy, brand-owned Shopify, Fulfillment by Amazon (FBA), Amazon Multi-Channel Fulfillment (MCF), independent 3PL, or direct/B2B freight, chosen after a live fee lookup and an engcalc landed-unit-economics model, with owner approval before creating accounts, spending, or publishing listings. | `hardware/05-dfm-prototyping-and-path-to-production.md`, [ENGINEERING_BOT_MANUAL.md](ENGINEERING_BOT_MANUAL.md#64-customized-stage-6-distribution--fulfillment-planning) | — |
| `gtm` | Go-to-market | lifecycle | How the product reaches the customer, including setup instructions and support. | `systems-and-ai/01-gestalt-and-problem-framing.md` | — |
| `field_telemetry` | Field telemetry and returns | concept | What units do in real use: failures, returns, support contacts, measured performance. | `hardware/06-hardware-failure-modes-and-red-teaming.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `customer_delight` | Product in a happy consumer's hands | lifecycle | The end of the lifecycle: the customer gets the promised outcome with little effort, and is glad to have it. | `systems-and-ai/01-gestalt-and-problem-framing.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |
| `v2_feedback` | v2 feedback loop | lifecycle | Field evidence returned to the need, the requirements, and the next design. | `hardware/06-hardware-failure-modes-and-red-teaming.md`, `systems-and-ai/05-senior-rigor-junior-curiosity.md` | — |
| `fm_field_escape` | Defect escapes to the customer | failure_mode | A unit reaches the customer and fails the promised outcome. | `hardware/06-hardware-failure-modes-and-red-teaming.md`, `systems-and-ai/06-anti-patterns-and-proof-of-reality-gate.md` | — |

## Edges by relation

Read an edge as `from` —relation→ `to`.

### `constrains`

| From | To | Note |
|---|---|---|
| `engineering_mindset` | `gestalt` | Mindset constrains how the problem gestalt is framed. |
| `engineering_mindset` | `requirements` | Question requirements and make them less dumb before design. |
| `engineering_mindset` | `physics_floor` | Physics is the law; everything else is a recommendation. |
| `engineering_mindset` | `ux` | Any user input is error: remove user actions the product can do itself. |
| `engineering_mindset` | `cost_target` | Compare cost with the raw-material floor and delete before optimizing. |
| `engineering_mindset` | `dfm` | Delete parts and process steps before designing manufacturing around them. |
| `engineering_mindset` | `manufacturing` | Manufacturing is the machine that makes the machine. |
| `engineering_mindset` | `user_manual_and_qsg` | Remove user input before documenting what remains. |
| `user_need` | `requirements` | Requirements must serve the need, not the first embodiment. |
| `success_metric` | `requirements` | Each must-requirement needs a measurable criterion tied to success. |
| `physics_floor` | `requirements` | A requirement outside the physics floor is not a requirement; it is an impossibility. |
| `physics_floor` | `system_architecture` | Architecture cannot assume power, heat, force, or time the floor forbids. |
| `safety_floor` | `system_architecture` | Safety limits are architecture constraints, not later patches. |
| `safety_floor` | `electrical_safety` | The safety floor sets cutoff and insulation requirements. |
| `safety_floor` | `watchdogs` | The safety floor requires a safe state on fault. |
| `cost_target` | `dfm` | Process and part choices must land inside the cost target. |
| `cost_target` | `bom` | BOM cost is constrained by the target. |
| `nomenclature` | `reference_design` | The reference design uses the project's one set of names and frames. |
| `nomenclature` | `cad_brep` | CAD checks use the same names and axes as the reference design. |
| `interfaces` | `tolerances` | Interface datums define which dimensions enter the stack. |
| `interfaces` | `apis` | System interfaces become software contracts. |
| `exact_constraint` | `mechanisms` | A mechanism must constrain each degree of freedom once. |
| `gdt` | `tolerances` | GD&T defines the allowable variation the stack must absorb. |
| `tolerances` | `dfa` | Assembly must still go together at worst-case stack. |
| `tolerances` | `incoming_qc` | Incoming checks measure the dimensions the stack depends on. |
| `stiffness` | `kinematics` | Deflection changes the motion the kinematics assumed. |
| `heat_transfer` | `coatings` | Coating choice is limited by operating temperature and adhesion. |
| `heat_transfer` | `polymers` | Polymer use is limited by heat deflection and creep. |
| `heat_transfer` | `electrical_safety` | Heater power and cutoff design follow the thermal path. |
| `rheology` | `tribology` | Melt or soft-material flow changes friction, sticking, and release. |
| `tribology` | `coatings` | Friction and wear set the coating requirement. |
| `power_electronics` | `actuators` | Available power and current limit actuator choice. |
| `sensors` | `pid_mpc` | Control quality cannot exceed what the sensor can observe. |
| `actuators` | `kinematics` | Actuator force, speed, and stroke limit the motion. |
| `emi_esd` | `sensors` | Noise and discharge constrain sensor accuracy and survival. |
| `watchdogs` | `firmware` | Firmware must reach a safe state when the watchdog fires. |
| `state_machines` | `firmware` | Firmware behavior is constrained to legal states and transitions. |
| `security` | `platforms` | Platform shipping includes secret handling, updates, and data protection. |
| `ergonomics` | `industrial_design` | Human reach, force, and error limits constrain form. |
| `ux` | `industrial_design` | The use sequence constrains controls, labels, and setup. |
| `serviceability` | `dfa` | Assembly choices must leave a service path. |
| `regulatory` | `materials` | Substance and safety rules constrain materials and coatings. |
| `rohs` | `bom` | Restricted substances constrain purchased parts and finishes. |
| `fcc` | `emi_esd` | Radio and emissions limits constrain EMC design. |
| `fda` | `biomedical` | A medical claim constrains evidence, labeling, and design controls. |
| `cpsc` | `industrial_design` | Consumer hazards constrain edges, small parts, heat, and warnings. |
| `ul` | `electrical_safety` | Listing requirements constrain insulation, spacing, and cutoffs. |
| `tooling` | `dfm` | The chosen process and tooling constrain features, draft, and tolerances. |
| `dfm` | `mechanical` | Manufacturable geometry constrains mechanical features. |
| `packaging` | `fulfillment` | Packaging must protect the product through shipment. |
| `success_metric` | `customer_delight` | Delight is judged by the promised outcome, not by feature count. |
| `optical` | `sensors` | Optical measurement constrains sensor choice, alignment, and calibration. |
| `biomedical` | `safety_floor` | Body contact and clinical use raise the safety floor. |
| `chemical_process` | `safety_floor` | Process hazards raise the safety floor. |
| `vibrations` | `fatigue` | Vibration loads drive fatigue. |
| `vibrations` | `acoustics` | Structural vibration drives audible noise. |
| `corrosion` | `metals` | Corrosion limits metal choice and protection. |
| `fluids` | `heat_transfer` | Fluid flow constrains convective cooling. |
| `analog_digital` | `sensors` | Analog and digital front ends constrain sensor readout. |
| `robotics` | `kinematics` | Robotics constrains coordinated motion. |
| `sw_architecture` | `apis` | Architecture constrains API boundaries. |
| `ai_components` | `deterministic_verification` | AI outputs are constrained by deterministic checks around them. |
| `ce` | `emi_esd` | CE EMC requirements constrain emissions and immunity design. |
| `icd_budgets` | `mechanical` | Mechanical design may change internals, not a frozen interface or an allocated budget. |
| `icd_budgets` | `electrical` | Electrical design stays inside the frozen power, signal, and safety interfaces and budgets. |
| `icd_budgets` | `software` | Software stays inside the frozen data and platform contracts. |
| `icd_budgets` | `embedded` | Controls stay inside the frozen sensor, actuator, and timing interfaces. |
| `icd_budgets` | `bom` | Unit BOM cost stays inside the allocated cost budget. |
| `cost_target` | `icd_budgets` | Subsystem cost allocations plus reserve must fit the cost target. |
| `sim_to_real` | `doe_virtual_lab` | A calibration error above threshold sends the sweep back to corrected boundary conditions. |
| `pcb_ecad` | `dfm` | Board stackup, trace/space rules, and STEP envelope constrain enclosure and fab. |
| `inherent_user_safety` | `mechanical` | Enforce edge radii (UL 1439), ISO 13854/13857 pinch/crush gaps, tip-over CG stability, and stored-energy containment. |
| `inherent_user_safety` | `materials` | Enforce ISO 13732-1/IEC 62368-1 touch-temperature effusivity limits, non-toxic contact surfaces, and shatter-safe/fire-retardant materials. |
| `inherent_user_safety` | `electrical` | Enforce SELV/ES1 limits, Class II insulation, creepage/clearance, ALCI/GFCI wet cutoffs, and HV capacitor bleed. |
| `inherent_user_safety` | `pcb_ecad` | Enforce mains-to-SELV creepage/clearance rules, thermal-cutoff placement, and safe-fault routing in ECAD DRC. |
| `inherent_user_safety` | `silicon_eda` | Enforce hardware ESD/latch-up protection, fail-safe power-on/reset states, and independent safety-cutoff paths. |
| `inherent_user_safety` | `embedded` | Require independent hardware E-stops, TCOs, dead-man controls, and force/torque-reversal limits; never firmware-only interlocks. |
| `inherent_user_safety` | `software` | Prevent mode confusion, unguarded remote actuation, and silent interlock bypass; enforce safe-state fallback independent of software. |
| `inherent_user_safety` | `optical` | Enforce IEC 60825-1 Class 1 interlocked enclosures, physical beam stops, and UV-C lid/occupancy hardware cutoffs. |
| `inherent_user_safety` | `biomedical` | Enforce ISO 80369 poka-yoke connectors, biocompatibility, radiation hardware interlocks, and vulnerable-user anthropometry. |
| `inherent_user_safety` | `chemical_process` | Enforce non-toxic material substitution, CO auto-shutoff (ANSI/PGMA G300), pressure relief, and battery CID/PTC barriers. |
| `inherent_user_safety` | `industrial_design` | Enforce ergonomic grip/vibration limits (ISO 5349), poka-yoke affordances, child-resistant enclosures, and wrap-rage-free breathable packaging. |
| `inherent_user_safety` | `dfm` | Eliminate sharp stamped burrs, mold flash, and detachable small parts at tooling rather than relying on manual deburring. |
| `inherent_user_safety` | `dfa` | Enforce poka-yoke assembly keys, captive fasteners, and tool-required battery compartments so safety features cannot be omitted. |
| `inherent_user_safety` | `quality` | Incoming QC and EOL tests must verify sharp-edge compliance, hi-pot/insulation, interlock trip, and pinch/tip clearances. |
| `engineering_mindset` | `veracity_audit_gate` | Truth-seeking requires that a substantive claim be checked by a verifier who did not author it. |

### `requires`

| From | To | Note |
|---|---|---|
| `gestalt` | `stated_vs_root` | A gestalt is incomplete until the stated solution is separated from the root need. |
| `requirements` | `success_metric` | Requirements without a success metric cannot be verified. |
| `system_architecture` | `nomenclature` | Architecture handoff requires one project language. |
| `system_architecture` | `interfaces` | An architecture is not usable downstream until interfaces are named. |
| `mechanical` | `exact_constraint` | A mechanism design requires an explicit constraint count. |
| `mechanical` | `tolerances` | A fit to a real host requires a tolerance stack. |
| `mechanisms` | `kinematics` | A mechanism requires a defined motion and clearance through that motion. |
| `actuators` | `power_electronics` | An actuator requires a power path that can drive it safely. |
| `pid_mpc` | `sensors` | Closed-loop control requires a sensor that observes the controlled quantity. |
| `firmware` | `state_machines` | Real-time firmware requires explicit states for modes and faults. |
| `hil` | `firmware` | Hardware-in-the-loop requires firmware that can run on the target or its emulator. |
| `software` | `deterministic_verification` | A software result requires a repeatable check. |
| `cad_brep` | `reference_design` | B-rep checks require a labeled baseline to compare against. |
| `benchtop_test` | `success_metric` | A bench test requires the pass/fail metric named first. |
| `proof_of_reality` | `benchtop_test` | For hardware, the reality gate requires a physical test. Software requires an end-to-end run. |
| `proof_of_reality` | `deterministic_verification` | The reality gate requires recorded deterministic evidence, not an impression. |
| `evt` | `proof_of_reality` | EVT claims require the reality gate, not a render. |
| `dvt` | `regulatory` | Design validation requires the applicable compliance criteria to be known. |
| `pvt` | `eol_test` | Production validation requires an end-of-line test that can catch functional defects. |
| `manufacturing` | `quality` | Manufacturing release requires a quality system. |
| `manufacturing` | `incoming_qc` | Production requires incoming checks on critical parts. |
| `supply_chain` | `dual_sourcing` | A part that can stop shipment requires a second source or an accepted risk. |
| `utility_filing` | `prior_art` | A filing decision requires prior-art research. |
| `customer_delight` | `ux` | A happy customer requires a usable path to the outcome. |
| `v2_feedback` | `field_telemetry` | A v2 change requires field evidence, not only internal opinion. |
| `fea` | `cad_brep` | FEA requires a valid solid and known loads and materials. |
| `industrial_design` | `ergonomics` | Industrial design requires human-factors limits. |
| `mechanical` | `vibrations` | Vibration is part of mechanical and structural design. |
| `mechanical` | `fatigue` | Fatigue is part of mechanical and structural design. |
| `mechanical` | `acoustics` | Noise and rattle are part of mechanical design. |
| `materials` | `metals` | Metals are a materials sub-discipline. |
| `materials` | `fluids` | Fluid behavior is part of materials, thermal, and fluid engineering. |
| `materials` | `corrosion` | Corrosion is part of materials and environmental design. |
| `materials` | `polymers` | Polymers are a materials sub-discipline. |
| `electrical` | `analog_digital` | Analog and digital circuits are part of electrical design. |
| `embedded` | `robotics` | Robotics combines embedded control with mechanisms. |
| `software` | `sw_architecture` | Software architecture is part of software and systems engineering. |
| `software` | `ai_components` | AI components are part of software and systems engineering. |
| `regulatory` | `ce` | CE marking is part of regulatory compliance where the market requires it. |
| `icd_budgets` | `interfaces` | An ICD cannot freeze interfaces that have not been named. |
| `doe_virtual_lab` | `math_bounds` | Sweep inputs are unit-checked before the variations run. |
| `doe_virtual_lab` | `success_metric` | The pass/fail limit is frozen before the sweep. |
| `sim_to_real` | `benchtop_test` | Calibration requires one cheap physical sanity test or a published experimental datasheet anchor. |
| `hardware_ci` | `deterministic_verification` | Hardware CI is a frozen command another run can repeat. |
| `ugly_prototype` | `benchtop_test` | An ugly rig counts only when it is measured against the named risk. |
| `scar_tissue` | `hardware_ci` | Scar tissue is not permanent until the check is in Hardware CI. |
| `test_to_failure` | `success_metric` | The failure criterion and stress axis are named before the design is pushed past nominal. |
| `test_to_failure` | `benchtop_test` | The simulated failure point is confirmed on a physical coupon or rig pushed to failure, where feasible. |
| `overview_estimate_audit` | `math_bounds` | The independent estimate is a unit-checked calculation from a simpler method. |
| `pcb_ecad` | `spice` | Verify power stages, filters, and analog margins in SPICE before fab. |
| `pcb_ecad` | `emi_esd` | Enforce return planes, clearances, and ESD protection before board release. |
| `silicon_eda` | `rtl_gdsii_signoff` | Pass Verilator/cocotb, formal, STA, Magic/KLayout DRC, and Netgen LVS before tape-out. |
| `safety_floor` | `inherent_user_safety` | Operationalize the Stage 1 safety floor across every user-facing part from first principles. |
| `inherent_user_safety` | `hazard_control_hierarchy` | Enforce elimination, substitution, and hardware engineering controls before guarding or warnings. |
| `inherent_user_safety` | `user_facing_safety_gate` | Every user-facing part must pass the 6-step safety gate before release. |
| `proof_of_reality` | `user_facing_safety_gate` | No user-facing design passes proof of reality without physical hazard verification. |
| `user_manual_and_qsg` | `cad_brep` | Simplified IKEA-style exploded and orthographic line-art drawings are projected directly from the authoritative parametric CAD assembly. |
| `user_manual_and_qsg` | `regulatory` | Include ANSI Z535.6/ISO 3864 signal-word hierarchy and applicable CPSC/FCC/UL/FDA/CE/RoHS user disclosures alongside plain-English guidance. |
| `user_manual_and_qsg` | `ux` | Structure the Quick Start Guide for minimum-friction first safe success in plain, common-sense language. |
| `user_manual_and_qsg` | `dfa` | Assembly steps, exact part counts, orientation cues, and correct-vs-incorrect checks mirror the verified DFA sequence. |
| `system_architecture` | `veracity_audit_gate` | An architecture or language-and-stack ADR is not reported or frozen as fact until an independent veracity audit passes. |
| `proof_of_reality` | `veracity_audit_gate` | A reality-gate claim is not reported until a fresh-context verifier checks the evidence behind it. |
| `user_facing_safety_gate` | `veracity_audit_gate` | Safety and residual-risk claims are independently checked against the primary standard before release. |

### `verifies`

| From | To | Note |
|---|---|---|
| `test_to_failure` | `engineering_mindset` | A test to failure checks whether the mindset claims survive physical reality. |
| `proof_of_reality` | `engineering_mindset` | Proof of reality checks that the mindset produced a working result. |
| `math_bounds` | `physics_floor` | Unit-checked bounds verify whether the floor is met. |
| `math_bounds` | `requirements` | Bounds verify that requirements are physically possible. |
| `cad_brep` | `mechanical` | B-rep checks verify validity, envelope, interference, and assemblability. |
| `cad_brep` | `interfaces` | B-rep checks verify clearance at named interfaces. |
| `cad_brep` | `dfa` | Move-and-subtract checks verify straight-line assemblability. |
| `fea` | `stiffness` | FEA verifies deflection and stress against the stiffness and strength claim. |
| `fea` | `fatigue` | FEA stress ranges support a fatigue claim, which still needs test evidence for life. |
| `fea` | `heat_transfer` | Thermal FEA verifies temperature distribution when a solver is set up for it. |
| `deterministic_verification` | `software` | Repeatable tests verify software behavior. |
| `deterministic_verification` | `firmware` | Repeatable tests verify firmware behavior. |
| `formal_verification` | `state_machines` | Property or formal checks verify that illegal states are unreachable. |
| `hil` | `embedded` | Hardware-in-the-loop verifies embedded behavior on real I/O. |
| `benchtop_test` | `tribology` | A physical contact test verifies friction, sticking, and release. |
| `benchtop_test` | `heat_transfer` | Measured temperatures verify the thermal model. |
| `benchtop_test` | `tolerances` | Measured host and part dimensions verify the stack. |
| `benchtop_test` | `success_metric` | A physical test against the metric verifies the product claim. |
| `proof_of_reality` | `success_metric` | The reality gate verifies that the success metric was actually met. |
| `evt` | `system_architecture` | EVT verifies that the architecture works on real parts. |
| `dvt` | `requirements` | DVT verifies the requirements on design-intent builds. |
| `pvt` | `dfm` | PVT verifies that the manufacturing process makes the validated design. |
| `eol_test` | `quality` | End-of-line results verify that shipped units meet the functional checks. |
| `incoming_qc` | `tolerances` | Incoming measurements verify supplier dimensions against the stack. |
| `field_telemetry` | `customer_delight` | Field results verify whether customers actually got the outcome. |
| `field_telemetry` | `quality` | Returns and failures verify whether quality escaped. |
| `cfd` | `fluids` | CFD verifies a flow or cooling claim when a solver is available. It is not installed on this box. |
| `spice` | `analog_digital` | SPICE verifies circuit behavior when a simulator is available. ngspice is not installed on this box. |
| `benchtop_test` | `sim_to_real` | The measured or datasheet anchor is the evidence that the simulation error is within threshold. |
| `hardware_ci` | `cad_brep` | Hardware CI rechecks validity, interference, wall, and mass after each CAD change. |
| `hardware_ci` | `tolerances` | Hardware CI rechecks the RSS tolerance stack after each change. |
| `hardware_ci` | `bom` | Hardware CI rechecks unit BOM cost after each BOM change. |
| `hardware_ci` | `icd_budgets` | Hardware CI checks the design against the allocated budgets. |
| `test_to_failure` | `dvt` | A measured failure level and failure mode are evidence for the margin claimed at design validation. |
| `overview_estimate_audit` | `fea` | An independent estimate checks whether a precise FEA result is also accurate. |
| `overview_estimate_audit` | `doe_virtual_lab` | An independent estimate checks the sweep's headline results before they are trusted. |
| `overview_estimate_audit` | `hardware_ci` | An independent estimate checks the numbers behind a Hardware CI pass at a phase gate. |
| `rtl_gdsii_signoff` | `silicon_eda` | Deterministic RTL-to-GDSII signoff verifies mask readiness, not physical silicon. |
| `user_facing_safety_gate` | `inherent_user_safety` | Quantitative floors, single-fault audit, CI checks, and physical proof-of-reality verify inherent user safety. |
| `user_facing_safety_gate` | `safety_floor` | Confirms every user-facing part meets the Stage 1 safety floor under normal use and foreseeable misuse. |
| `hardware_ci` | `user_facing_safety_gate` | Automated CAD and engcalc checks flag sharp edges, pinch gaps, choke-cylinder sizes, and touch-temp violations on every commit. |
| `veracity_audit_gate` | `overview_estimate_audit` | An independent auditor rechecks the overview estimate's units, limiting cases, and size comparison. |
| `veracity_audit_gate` | `hardware_ci` | An independent auditor confirms Hardware CI was actually run and the reported result matches the command output. |

### `trades_off_against`

| From | To | Note |
|---|---|---|
| `cost_target` | `tolerances` | Tighter tolerances usually cost more. |
| `cost_target` | `materials` | Higher-performance materials usually cost more. |
| `stiffness` | `cost_target` | More stiffness often adds mass, material, or process cost. |
| `mechanisms` | `exact_constraint` | Added adjustment or compliance can trade against exact location. |
| `pid_mpc` | `mechanisms` | Active control trades against a passive mechanism that may hold the metric with fewer failures. |
| `heat_transfer` | `power_electronics` | Faster heating or cooling trades against power, mass, and safety margin. |
| `coatings` | `cost_target` | Specialty coatings trade performance against cost and process complexity. |
| `serviceability` | `dfa` | Easy service can add fasteners or parts that assembly would rather delete. |
| `security` | `ux` | Stronger security can add steps the customer must perform. |
| `tooling` | `cost_target` | Custom tooling lowers unit cost only after volume pays back the tool. |
| `dual_sourcing` | `cost_target` | A second source costs qualification effort and sometimes unit price. |
| `packaging` | `cost_target` | Protective packaging and unboxing quality add cost. |
| `regulatory` | `system_architecture` | Compliance constraints can force architecture changes and cost. |
| `acoustics` | `stiffness` | Noise treatments can trade against stiffness, mass, or cooling. |
| `industrial_design` | `dfm` | Appearance features can fight draft, parting lines, and cost. |
| `ugly_prototype` | `industrial_design` | Time spent polishing appearance delays touching a real part that can retire the top physics risk. |
| `inherent_user_safety` | `cost_target` | Physical guards, hardware interlocks, and safer materials can add BOM cost; solve by geometry elimination first. |

### `hands_off_to`

| From | To | Note |
|---|---|---|
| `idea` | `user_need` | Separate the proposed solution from the need. |
| `user_need` | `human_impact` | Ask whether meeting the need helps people. |
| `human_impact` | `gestalt` | Carry the human outcome into the gestalt. |
| `market_context` | `gestalt` | Alternatives bound what 'better' means. |
| `gestalt` | `success_metric` | The gestalt becomes a measurable success test. |
| `success_metric` | `requirements` | Requirements inherit the success metric. |
| `requirements` | `physics_floor` | Every hard requirement is checked against a floor. |
| `physics_floor` | `system_architecture` | Only architectures inside the floors proceed. |
| `system_architecture` | `interfaces` | Architecture names the interfaces. |
| `interfaces` | `mechanical` | Mechanical design receives geometry and datum interfaces. |
| `interfaces` | `materials` | Material and thermal design receives contact and temperature interfaces. |
| `interfaces` | `electrical` | Electrical design receives power, signal, and safety interfaces. |
| `interfaces` | `embedded` | Controls receive sensor, actuator, and timing interfaces. |
| `interfaces` | `software` | Software receives data, platform, and user-flow interfaces. |
| `interfaces` | `industrial_design` | Industrial design receives the user-facing envelope and use sequence. |
| `mechanical` | `math_bounds` | Mechanical claims go to unit-checked bounds. |
| `materials` | `math_bounds` | Thermal and material claims go to unit-checked bounds. |
| `electrical` | `deterministic_verification` | Electrical claims go to deterministic checks. |
| `embedded` | `deterministic_verification` | Firmware claims go to deterministic checks. |
| `software` | `deterministic_verification` | Software claims go to deterministic checks. |
| `math_bounds` | `cad_brep` | Verified parameters are fed into CAD. |
| `cad_brep` | `fea` | A checked solid may be meshed for FEA. |
| `cad_brep` | `benchtop_test` | A checked model still needs a physical test of the top risk. |
| `fea` | `benchtop_test` | FEA narrows the physical test; it does not replace it. |
| `benchtop_test` | `proof_of_reality` | The bench result is the evidence the reality gate reads. |
| `proof_of_reality` | `evt` | Only a passed reality gate justifies calling the next build an engineering validation. |
| `evt` | `dvt` | EVT hands a design that works to design validation. |
| `dvt` | `pvt` | DVT hands a validated design to production validation. |
| `proof_of_reality` | `prior_art` | IP work runs beside engineering and does not replace the reality gate. |
| `prior_art` | `provisional` | Prior-art findings inform what a provisional discloses. |
| `provisional` | `utility_filing` | A provisional may be followed by a utility filing, with approval. |
| `regulatory` | `dvt` | Compliance criteria are part of design validation. |
| `pvt` | `dfm` | Production validation confirms the manufacturing design. |
| `dvt` | `dfm` | A validated design is released to manufacturing design. |
| `dfm` | `dfa` | Manufacturing design and assembly design proceed together. |
| `dfa` | `bom` | Assembly choices fix the BOM. |
| `bom` | `costing` | The BOM is the basis of unit cost. |
| `bom` | `supply_chain` | The BOM names what must be sourced. |
| `supply_chain` | `manufacturing` | Sourced parts and a qualified process enter manufacturing. |
| `quality` | `manufacturing` | Quality checks travel with the process. |
| `manufacturing` | `fulfillment` | Finished units are packed and shipped. |
| `fulfillment` | `gtm` | Delivered units reach the customer through the go-to-market path. |
| `gtm` | `customer_delight` | The customer receives and uses the product. |
| `customer_delight` | `field_telemetry` | Use, delight, and complaints become field evidence. |
| `field_telemetry` | `v2_feedback` | Field evidence is turned into the next change. |
| `v2_feedback` | `user_need` | v2 returns to the need, not only to the last embodiment. |
| `v2_feedback` | `requirements` | Confirmed field gaps become requirement changes. |
| `cfd` | `benchtop_test` | A CFD result still hands off to a physical check of the flow or thermal claim. |
| `spice` | `benchtop_test` | A SPICE result still hands off to a measured circuit check. |
| `system_architecture` | `icd_budgets` | Architecture hands frozen interfaces and budget allocations to the specialists. |
| `icd_budgets` | `hardware_ci` | Frozen budget limits become Hardware CI limits. |
| `math_bounds` | `doe_virtual_lab` | When bounds do not settle a stuck or sensitive variable, hand the question to a virtual lab. |
| `cad_brep` | `doe_virtual_lab` | A parametric solid can be swept across the governing variables. |
| `doe_virtual_lab` | `sim_to_real` | The top 2-3 simulated finalists go to the calibration gate. |
| `sim_to_real` | `ugly_prototype` | A calibrated finalist still needs a cheap physical test of the top physics risk. |
| `ugly_prototype` | `benchtop_test` | The ugly rig is the article the cheap physical test measures. |
| `ugly_prototype` | `proof_of_reality` | A measured ugly prototype is evidence the reality gate can read. An unmeasured rig is not. |
| `benchtop_test` | `scar_tissue` | A failed or surprising physical test enters the failure-to-test loop. |
| `scar_tissue` | `hardware_ci` | Each failure adds one permanent deterministic check. |
| `sim_to_real` | `test_to_failure` | After the nominal model is calibrated, push the design past nominal to find the failure point. |
| `test_to_failure` | `scar_tissue` | A failure mode or cliff found by testing to failure enters the failure log and becomes a permanent check. |
| `field_telemetry` | `scar_tissue` | A field failure also becomes a permanent check, not only a note. |
| `electrical` | `pcb_ecad` | Board-level schematic, layout, and headless ERC/DRC. |
| `electrical` | `silicon_eda` | Escalate to FPGA or open-PDK ASIC only when COTS/PCB cannot meet physics, power, or BOM targets. |
| `rtl_gdsii_signoff` | `proof_of_reality` | Physical silicon bring-up, shmoo plots, and benchtop measurement prove real hardware. |
| `inherent_user_safety` | `regulatory` | Inherent physical safety built in Stages 1–2 makes Stage 4 CFR/UL/IEC/CPSC/FDA compliance a confirmation rather than a late redesign. |
| `fm_user_injury_hazard` | `scar_tissue` | Every near-miss, injury report, or recall becomes a permanent deterministic check in the safety gate and Hardware CI. |
| `inherent_user_safety` | `user_manual_and_qsg` | Irreducible functional hazards that cannot be eliminated at Levels 1–4 hand off into explicit Level-5 residual-risk warnings. |
| `user_manual_and_qsg` | `packaging` | Print-ready Quick Start Guide, safety sheet, and digital manual link ship inside product packaging. |
| `user_manual_and_qsg` | `serviceability` | Clear maintenance, wear-part replacement, and safe troubleshooting guides enable field serviceability. |
| `user_manual_and_qsg` | `gtm` | Verified user documentation and setup visuals ship with launch and customer-support materials. |
| `user_manual_and_qsg` | `customer_delight` | Effortless, frustration-free unboxing and clear safety guidance turn first setup into customer delight. |

### `fails_via`

| From | To | Note |
|---|---|---|
| `idea` | `fm_wrong_problem` | An idea fails when the team builds the stated solution and misses the need. |
| `gestalt` | `fm_wrong_problem` | A weak gestalt carries the wrong problem into requirements. |
| `requirements` | `fm_impossible_spec` | Requirements fail when they demand what the physics floor forbids. |
| `mechanical` | `fm_floating` | Mechanical design fails when parts float, collide, or have no load path. |
| `mechanical` | `fm_overconstraint` | Mechanical design fails when fits bind or rattle. |
| `tolerances` | `fm_overconstraint` | A stack fails when worst-case variation closes a clearance. |
| `tribology` | `fm_stick_wear` | Contact design fails by sticking, smearing, wear, or bad release. |
| `heat_transfer` | `fm_thermal_runaway` | Thermal design fails when temperature is not limited independently of software. |
| `electrical` | `fm_emi` | Electrical design fails through noise, discharge, connectors, or power drops. |
| `electrical_safety` | `fm_thermal_runaway` | Safety design fails when the independent cutoff is missing or untested. |
| `embedded` | `fm_control_fault` | Embedded design fails through unstable control, illegal states, or hangs. |
| `firmware` | `fm_control_fault` | Firmware fails when faults are not driven to a safe state. |
| `software` | `fm_self_grade` | Software fails when passing is declared without a repeatable check. |
| `cad_brep` | `fm_doc_substitute` | A passed CAD check fails as evidence if it is treated as a physical result. |
| `proof_of_reality` | `fm_doc_substitute` | The reality gate fails when documents are accepted in place of a test. |
| `proof_of_reality` | `fm_self_grade` | The reality gate fails when the designer grades the design. |
| `regulatory` | `fm_compliance_late` | Compliance fails when it is checked only after the design is frozen. |
| `dfm` | `fm_unmakeable` | Manufacturing design fails when the process cannot hold the geometry or cost. |
| `dfa` | `fm_unmakeable` | Assembly design fails when the product cannot be assembled or serviced as drawn. |
| `quality` | `fm_field_escape` | Quality fails when a defective unit reaches the customer. |
| `customer_delight` | `fm_field_escape` | The customer outcome fails when the delivered unit misses the promised result. |
| `manufacturing` | `fm_field_escape` | Manufacturing fails when process drift ships a bad unit. |
| `doe_virtual_lab` | `fm_sim_gap` | A virtual lab fails when it optimizes the wrong boundary conditions. |
| `doe_virtual_lab` | `fm_doc_substitute` | A sweep fails as evidence if its optimum is treated as a physical result. |
| `sim_to_real` | `fm_sim_gap` | The calibration gate fails when a simulated optimum is trusted without an anchor. |
| `hardware_ci` | `fm_untested_margin` | Hardware CI checks nominal limits only; a pass does not show how far past nominal the design survives. |
| `dvt` | `fm_untested_margin` | Design validation fails when the margin is assumed from a nominal pass and never tested to failure. |
| `fea` | `fm_precise_but_inaccurate` | FEA fails when a wrong boundary condition, unit, sign, or load gives a precise wrong answer. |
| `doe_virtual_lab` | `fm_precise_but_inaccurate` | A sweep repeats one model's systematic error across every variation. |
| `deterministic_verification` | `fm_precise_but_inaccurate` | A repeatable check confirms the model it was given, not that the model's inputs are right. |
| `inherent_user_safety` | `fm_user_injury_hazard` | Skipping inherent hazard elimination leaves preventable injury modes in user-facing parts. |
| `embedded` | `fm_software_only_interlock` | Gating a physical hazard only in firmware fails dangerously on race conditions, lockups, or bit flips. |
| `software` | `fm_software_only_interlock` | Software-only safety interlocks violate the hierarchy of controls and cannot stop hardware energy release. |
| `veracity_audit_gate` | `fm_self_grade` | The audit fails when the author grades the author's own work. |

## How to query `ontology.json`

```bash
python3 -m json.tool ./ontology.json > /dev/null && echo JSON_OK

# Edges that constrain mechanical design, or that mechanical design constrains
jq -r '.edges[] | select(.rel=="constrains") | select(.from=="mechanical" or .to=="mechanical") | [.from,.rel,.to,.note] | @tsv' ./ontology.json

# Failure modes of the proof-of-reality gate
jq -r '.edges[] | select(.rel=="fails_via") | [.from,.to,.note] | @tsv' ./ontology.json

# Chapters and playbooks for one node
jq '.nodes[] | select(.id=="benchtop_test") | {chapters, playbooks}' ./ontology.json
```

## Specialist use

A specialist owns one discipline node deeply, then reads:

1. `constrains` edges into and out of that node.
2. `trades_off_against` edges that touch it.
3. `fails_via` edges from it.
4. `requires` and `verifies` edges that say what evidence the discipline owes.

The review triggers and the cross-discipline red-team pattern are in [TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md). Tool commands are in [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md).

## Maintenance

- Add a node only when a real concept is missing. Give it a stage, chapters, and at least one edge.
- Keep `ONTOLOGY.md` and `ontology.json` in agreement. The JSON is the source for counts.
- Do not copy confidential invention detail into this graph.
