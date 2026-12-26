# Inherent User Safety, Hazard Engineering & User Documentation Protocol

**Core Principle:** Even completely apart from the Code of Federal Regulations (CFR), UL, CE, or any formal regulatory compliance (Stage 4), every product must be engineered from first principles to protect users from physical harm. **Every user-facing part, surface, seam, opening, emission, consumable, and control** must pass this structural safety protocol starting at Stage 1—before prototypes are ordered and long before certification labs see the hardware.

Regulatory compliance is the legal floor. **Inherent user safety** is the engineering floor: if geometry, physics, or material choice can make an injury impossible, do not leave the hazard in the product and hope a warning label or compliance waiver covers it.

---

## 1. Enforced Hierarchy of Hazard Controls

Work strictly from **Level 1 down to Level 5**. Never jump to Level 4 or Level 5 until you have proven in writing why higher levels cannot be achieved without destroying the product's core function.

| Level | Control Type | Engineering Action | Example |
|---|---|---|---|
| **1. Eliminate** | Remove the hazard by physics or geometry | Change kinematics, voltage, chemistry, or shape so harm cannot occur | Cordless window blinds (eliminates strangulation loop); SELV < 30 V RMS / 60 V DC; zero-pinch hinge geometry |
| **2. Substitute** | Replace with a lower-energy or non-toxic alternative | Swap hazardous materials, heat sources, or chemicals | Non-toxic food-grade/biocompatible polymers; magnetic refrigerator door latches replacing mechanical latches; LiFePO4 where thermal margin matters |
| **3. Engineering Controls** | Independent hardware interlocks, physical barriers, fail-safe cutoffs | Hardware-only cutoffs that work even if firmware hangs or the user misuses the device | Independent bimetal/thermal fuse (TCO); dual mechanical microwave door interlock switches; ALCI/GFCI; automatic CO shutoff sensor; poka-yoke keyed connectors |
| **4. Guarding & Containment** | Physically block access or contain failure energy | Enclosures, shrouds, recessed blades, blast/fragment containment | IEC 60825 Class 1 laser enclosure; double-wall air-gap thermal housing; finger-probe-proof grilles; bursting-wheel containment shroud |
| **5. Explicit Residual-Risk Warnings & PPE** | Clear, specific warnings for irreducible functional hazards | ANSI Z535.6 / ISO 3864 signal-word warnings on the product and in the manual + Quick Start Guide | Explicitly warning about an exposed kitchen knife blade, heated soldering/ironing tip, or high-speed router bit—stating exact hazard, consequence, and safe-handling rule |

> **Hard Rule (Therac-25 Lesson):** Software or firmware alone is **never** an acceptable primary safety interlock for a hazard capable of causing serious injury (burns, crush, radiation/laser emission, electric shock, toxic release). Always place an independent hardware or mechanical cutoff in series with the energy source.

---

## 2. Worldwide Product-Injury-to-Engineering-Solution Matrix

Every rule below is drawn from documented worldwide product-injury history, recalls, and the concrete engineering solutions that permanently eliminated or bounded the hazard.

| Hazard Class | Landmark Injury Mechanism / Historical Case | Root Design Flaw | Proven Structural Engineering Fix | Quantitative Design Floor / Verification Test |
|---|---|---|---|---|
| **1. Mechanical — Cuts, Lacerations, Sharp Edges & Burrs** | Stamped sheet-metal housings, injection-mold parting-line flash, broken annealed glass, clamshell blister-pack "wrap rage", exposed utility blades | Unbroken 90° stamped/machined edges, brittle glazing, unguarded cutting edges | Rolled hems, generous edge fillets/chamfers, mold parting lines placed away from grip zones, tempered/laminated glazing, recessed/self-retracting shrouded blades, frustration-free tear-strip packaging | **UL 1439** Sharp Edge Test (SET-50 tape test: must not cut through simulated-skin outer tape layers under 0.68 kg / 1.5 lb force); chamfer/fillet accessible metal edges (typical R >= 0.5 mm, rolled hem on sheet metal) |
| **2. Mechanical — Pinch, Crush, Shear, Entrapment & Entanglement** | Folding umbrella strollers (2009 Maclaren ~1M-unit recall after fingertip amputations in hinge mechanism); treadmills (rear-roller child entrapment); garage doors (crush); rotating shafts/escalators (hair/clothing/drawstring entanglement); corded window blinds (strangulation) | Scissor-action hinge exposed to user fingers; unguarded rear pinch point between belt and frame; high-force motorized closing without obstacle reversal; accessible hanging loops | Zero-pinch/shrouded hinge kinematics; rear breakaway/pivoting guard bars; optical + torque/force-reversal clutches; smooth shrouded rotating shafts & breakaway couplings; cordless tensioned blinds | **ISO 13854 / EN 349** & **ISO 13857**: accessible moving gaps must be either **impenetrable** (< 4 mm for finger tip / < 5 mm per UL child probe) OR **non-crushing** (>= 25 mm for fingers, >= 100 mm for hand/wrist, >= 120 mm for arm/head clearance); verify with articulated probe in CAD & physical test |
| **3. Mechanical — Impact, Tip-Over, Structural Collapse & Stored Energy** | Tall chests/dressers tipping onto children (IKEA Malm recalls -> STURDY Act); collapsing step stools; bursting grinding wheels; flying coil springs / unvented pressurized vessels | High center of gravity when multiple drawers open; reliance on user-installed wall anchors alone; uncontained elastic/pneumatic energy | Intrinsic low-CG geometry, drawer-interlock mechanisms (only one drawer opens at a time), rear counterweights, secondary retention tethers, over-pressure relief valves / burst discs, fragment-containment shrouds, positive mechanical over-travel stops | Stable under worst-case loaded tip test without relying solely on user wall-anchoring; pressurized vessels rated with verified relief valve set below proof pressure; structural static/cyclic safety factor verified by FEA + test-to-failure |
| **4. Thermal — Contact Burns, Scalds & Thermal Runaway** | Hot appliance housings/irons; scalding pressure cookers opened under pressure; Li-ion battery thermal runaway fires (hoverboards, e-bikes, consumer electronics) | High thermal-effusivity metal surfaces exposed to user grip; lid able to unlock under internal pressure; single-cell fault propagating to pack fire | Double-wall air-gap insulation or low-effusivity polymer overmold on grip zones; mechanical pressure-interlocked lid; independent hardware thermal cutoff (TCO) + tip-over kill switch; cell-level CID/PTC/venting, fire-retardant enclosure, inter-cell thermal barriers | **ISO 13732-1 / IEC 62368-1 Table 38 (TS1)**: sustained touch (> 1 min) **<= 48 °C** for both metal & plastic (referenced to 25 °C ambient); brief 1–10 s touch significantly stricter for bare metal than plastic (e.g., plastic up to 77 °C for 1–10 s; always check material effusivity & duration). Independent TCO trips below enclosure ignition/melt point |
| **5. Electrical — Shock, Arc Flash, Ground Fault & Wet Hazards** | Hair dryers dropped into sinks/tubs (electrocution); unisolated counterfeit USB chargers (mains-to-USB breakdown); exposed mains terminals; frayed power cords | Lack of ground-fault immersion cutoff; insufficient primary-to-secondary creepage/clearance; missing strain relief; lingering HV capacitor charge | **ALCI / GFCI** immersion/ground-fault plug; Class II double/reinforced insulation; enforced mains-to-SELV creepage & clearance in PCB DRC; tamper-resistant outlet shutters; molded strain relief; passive bleed resistors on HV bus capacitors | **IEC 62368-1 ES1 (SELV)** accessible steady-state limits: <= 30 V RMS / 42.4 V peak AC or <= 60 V DC (dry) and <= 0.5 mA AC / 2 mA DC touch current; HV capacitors discharged to safe voltage within 1–2 s of unplugging; hi-pot & ground-continuity EOL test |
| **6. Radiation, Optical & Acoustic — Ionizing, Laser, UV, RF & Hearing** | **Therac-25** radiation therapy machine (fatal overdoses after hardware interlocks were removed in favor of software checks); microwave oven door leakage; consumer laser pointers & UV-C sanitizers (retinal/corneal/skin burns); high-SPL earbuds & loud power tools (permanent hearing loss) | Software-only safety interlock; single-point door switch failure; unenclosed Class 3B/4 laser or open UV-C emitter; uncapped acoustic output | Independent hardware/mechanical interlocks in series with emission power; microwave dual redundant mechanical door interlocks + quarter-wave RF choke seal; **IEC 60825-1 Class 1** interlocked enclosures & physical beam stops; UV-C lid/occupancy hardware cutoff; hardware/firmware SPL limiters & acoustic damping | Zero single-fault emission escape; microwave leakage below regulatory limit with door warped/cycled; Class 1 eye-safe accessible emission limit (AEL); continuous audio/tool exposure targeted **< 85 dBA** (or explicit hearing-protection requirement where physics prevents damping) |
| **7. Chemical, Toxicological, Choking, Ingestion & Asphyxiation** | Button/coin-cell battery ingestion (fatal esophageal caustic burns in < 2 hours -> **Reese's Law**); high-powered rare-earth magnet ingestion (bowel perforation); small-parts choking in children; portable generator carbon monoxide poisoning indoors; children trapped in latched refrigerators (1956 Refrigerator Safety Act); toxic leaching (lead, phthalates, BPA, VOCs) | Tool-free snap-off battery doors; loose high-flux magnets; detachable small caps/fasteners; unmonitored exhaust CO buildup; mechanical inside-unopenable latches; hazardous plasticizers/coatings | Tool-required / two-independent-action child-resistant battery compartments + bitterant coatings; permanent magnet encapsulation or low-flux geometry; captive fasteners & oversized parts; automatic CO shutoff sensor; magnetic door gaskets openable from inside with light push; breathable/perforated polybags; inherently non-toxic food/skin-contact materials | **16 CFR 1501 / ISO 8124** choke cylinder: no detachable part fits wholly inside **31.7 mm dia × 57.1 mm** (1.25 in × 2.25 in) cylinder for child-accessible products; **16 CFR 1262** loose magnets flux index **< 50 kG²·mm²**; **ANSI/PGMA G300** generator CO auto-shutoff at **600 ppm** instantaneous or **400 ppm** 10-min rolling average; **IEC 60086-4 / Reese's Law** captive battery door |
| **8. Control, Software, Ergonomics, Packaging & Foreseeable Misuse** | Medical tubing misconnections (enteral fluid injected IV -> **ISO 80369**); unintended power-tool / appliance activation; mode confusion; hand-arm vibration syndrome (HAVS) & pinch-grip RSI; vulnerable users (children, elderly, low-vision, one-handed) | Identical Luer connectors for incompatible fluids; unguarded flush power buttons; silent failure to dangerous state; excessive tool vibration; assuming an alert, expert adult user | **Poka-yoke** physically keyed connectors (incompatible fluids/voltages cannot mate); recessed/guarded or two-step actuation; dead-man switches; physical hardware E-stop independent of MCU; fail-safe de-energized default; vibration-isolated handles (**ISO 5349**) | Cross-mating physically impossible by geometry; single-fault control failure enters safe de-energized state; hand-arm vibration & grip force checked against ergonomic bounds; test usability with non-expert / one-handed / low-vision edge cases |

---

## 3. Mandatory 6-Step User-Facing Part Safety Gate

Run this compact gate on **every user-facing part, surface, opening, emission, consumable, or control** at Stage 1 (architecture), Stage 2 (detail design), and Stage 3 (before EVT/DVT freeze):

1. **Contact & Exposure Triage:** List every way a human (including a child, elderly, tired, wet-handed, or distracted user) can touch, grip, insert a finger into, drop, tip, ingest, breathe, view, or hear the part—during **unboxing, assembly, normal use, maintenance, and foreseeable misuse**.
2. **Apply Hierarchy of Controls (Levels 1–4 first):** For every identified hazard, apply the quantitative floors from Section 2. Eliminate by geometry or substitute material first. Record any hazard that *cannot* be eliminated without breaking the core function as an explicit **Residual Risk** (Level 5).
3. **Single-Fault & Foreseeable-Misuse Audit:** Assume one component fails (shorted MOSFET, stuck relay, frozen MCU, broken spring, loosened screw, blocked vent, wet hand, overturned unit). Verify the product transitions to a **safe state**—never a burn, shock, crush, or uncontrolled-energy state.
4. **Hardware-Independent Interlock Check:** Verify that every high-energy hazard (mains electricity, high temperature, high force/pinch, laser/UV/RF emission, pressurized fluid) has an **independent hardware or mechanical cutoff** that does not depend on firmware or software execution.
5. **Deterministic CAD / `engcalc` / Hardware CI Check:** Encode safety geometry and physics limits as automated checks (minimum edge radii, pinch-gap `< 4 mm` or `>= 25 mm`, choke-cylinder bounding box, creepage/clearance DRC rules, thermal touch-temp calculation via `engcalc` / FEA). See [VIRTUAL-LAB-AND-EXECUTION.md](./VIRTUAL-LAB-AND-EXECUTION.md).
6. **Physical Proof-of-Reality Verification:** Verify on physical hardware—sharp-edge tape test, finger-probe check, thermocouple touch-temp soak at max ambient, single-fault trip test, tip-stability test, and real human unboxing/setup observation—before locking design freeze.

---

## 4. Federally Compliant + Common-Sense User Manual, Quick Start Guide & IKEA-Style CAD Projection Drawings


### Pre-Documentation Elimination Gate — Any user input is error

Before writing the Quick Start Guide, the User Manual, or an assembly drawing, treat every user action as an error to eliminate. Operating rule: **Any user input is error.** Recorded wording is "all input is error" or "all user input is error."

1. List every setup, calibration, confirmation, mode choice, and assembly action the user is asked to perform.
2. Delete or automate each action the product can do itself.
3. Only then document the actions that remain, and only then add residual-risk warnings for hazards that cannot be designed out.

See [ENGINEERING_MINDSET.md](ENGINEERING_MINDSET.md).


Every shipped product must include **two complementary user documents** generated directly from the authoritative engineering design—never as an afterthought written from memory:

### 4.1 Two-Document Architecture
1. **Quick Start Guide (QSG) — Minimum-Friction Path to First Safe Success:**
   - Fits on a single folded card or 1–2 pages inside the top of the box.
   - Leads immediately with: (a) what's in the box (visual parts inventory with exact counts), (b) critical "Do Not Skip" safety callouts (max 3–5 plain-English items), (c) numbered visual setup/assembly steps (IKEA-style CAD drawings), and (d) first-use verification ("how you know it's working safely").
   - Plain, common-sense human language—short active sentences, zero corporate filler, zero buried wall of legalese.
2. **Full User Manual — Federally Compliant + Human-Readable Reference:**
   - **Federally & Standards-Compliant Safety Section (ANSI Z535.6 / ISO 3864):** Uses the standard signal-word hierarchy consistently:
     - **DANGER:** Imminently hazardous situation that, if not avoided, *will* result in death or serious injury.
     - **WARNING:** Potentially hazardous situation that, if not avoided, *could* result in death or serious injury.
     - **CAUTION:** Potentially hazardous situation that, if not avoided, *could* result in minor or moderate injury.
     - **NOTICE:** Practices not related to physical injury (property/equipment damage only).
   - **Mandatory Regulatory Disclosures:** Integrates applicable CPSC, FCC (Part 15/RF statements), UL/IEC, FDA, CE, RoHS/WEEE, and battery-transport/disposal disclosures cleanly in dedicated, clearly labeled sections—never interleaved in a way that hides practical safety steps.
   - **Complete Lifecycle Coverage:** Normal operation, cleaning & maintenance, wear-part replacement, plain-English troubleshooting, storage/transport, safe disposal/recycling, and contact/warranty/recall registration info.

### 4.2 Explicit Residual-Risk Warnings (Level 5 — Strictly Downstream of Levels 1–4)
Where a hazard is **inherent to the product's core function** and cannot be fully engineered out without breaking the function (for example: a heated smoothing/soldering tip, an exposed cutting blade, a high-speed rotating bit, a pressurized steam outlet, or a functional UV emitter):
- **Name the exact part and exact hazard** (never vague "use caution" boilerplate).
- **State the concrete consequence** (e.g., *"Heated soleplate reaches 180 °C during operation and stays hot for 10 minutes after shutoff — touching it causes immediate severe burns."*).
- **State the exact safe-handling action** (e.g., *"Hold only by the insulated handle behind the finger guard; rest on the included silicone stand until the cool-down indicator turns off."*).
- **Place the warning at the point of action:** On-product indelible marking/icon near the hazardous part *and* immediately before the relevant step in both the Quick Start Guide and full User Manual.
- **Anti-Pattern Gate:** Never use a Level-5 manual warning to excuse a pinch point, sharp stamped burr, tip-over instability, or missing thermal cutoff that could have been fixed at Levels 1–4.

### 4.3 Simplified, Accurate IKEA-Style CAD Projection Drawings
Where user assembly, setup, battery replacement, or maintenance applies, **never hand-draw guesses or let illustrations drift from the real geometry**. Generate clean, simplified hidden-line orthographic and isometric exploded-view drawings **directly from the authoritative parametric CAD assembly** (CadQuery / build123d / FreeCAD TechDraw) and regenerate them automatically in Hardware CI whenever the CAD changes.

**Drawing Standards (IKEA-Style Clarity):**
- **Clean line art:** High-contrast black visible edges, suppressed or faint hidden lines, no photorealistic shadows or noisy mesh triangulation.
- **One action per numbered step:** Show only the parts involved in that step; use dashed alignment/insertion vectors and bold rotation/click arrows.
- **Exact parts & hardware callouts:** Balloon numbers matching the parts-inventory table, with exact fastener counts (`x4`) and 1:1 screw-length silhouettes where hardware sizes could be confused.
- **Orientation & poka-yoke cues:** Zoomed inset callouts highlighting keying tabs, alignment notches, or polarity markings.
- **Correct vs. Incorrect visual checks:** Paired green-check / red-X line-art vignettes for any step where wrong orientation or partial seating could cause a hazard or failure.

**Verified Headless CadQuery SVG Projection Recipe (see also [tools/TOOL-PLAYBOOKS.md](./tools/TOOL-PLAYBOOKS.md)):**
```python
import cadquery as cq

# Load authoritative parametric assembly or exploded step compound
part = cq.importers.importStep("assembly_step1_exploded.step")

# Export clean IKEA-style isometric line-art SVG (no hidden-line clutter)
cq.exporters.export(
    part,
    "docs/figures/step01_exploded.svg",
    exportType="SVG",
    opt={
        "width": 600,
        "height": 450,
        "marginLeft": 20,
        "marginTop": 20,
        "showAxes": False,
        "projectionDir": (1, -1, 0.8),  # clean isometric view
        "strokeWidth": 0.45,
        "strokeColor": (20, 20, 20),
        "hiddenColor": (180, 180, 180),
        "showHidden": False,            # set True only when internal alignment matters
    },
)
```
*For multi-view engineering sheets or native callout balloons, FreeCAD headless TechDraw (`freecadcmd`) or post-processing the CadQuery SVG with numbered step callouts and dashed assembly arrows keeps figures 100% locked to the B-rep geometry.*

---

## 5. Cross-Domain Ontology Routing Table

Every engineering subdomain owns specific pieces of inherent user safety and user documentation (see [ONTOLOGY.md](./ONTOLOGY.md) and `ontology.json`):

| Engineering Domain | Ontology Node(s) | Mandatory Safety & Documentation Ownership | Primary Reference |
|---|---|---|---|
| **1. Mechanical & Structural** | `mechanical`, `mechanisms`, `tolerances`, `stiffness` | Edge radii (UL 1439), pinch/crush safe gaps (ISO 13854/13857), tip-over CG stability, stored-energy containment, exploded CAD projections | [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md), [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md) |
| **2. Materials, Thermal & Surface** | `materials`, `heat_transfer`, `coatings`, `polymers` | Touch-temperature limits by thermal effusivity (ISO 13732-1 / IEC 62368-1), fire-retardant housings, shatter-safe glazing, non-toxic contact surfaces | [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md) |
| **3. Electrical, Power & PCB/ECAD** | `electrical`, `electrical_safety`, `pcb_ecad` | SELV/ES1 limits, Class II double/reinforced insulation, mains-to-SELV creepage & clearance DRC, ALCI/GFCI, HV capacitor bleed | [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md) |
| **4. Custom Silicon (ASIC/FPGA) & EDA** | `silicon_eda`, `rtl_gdsii_signoff` | Hardware ESD/latch-up protection, fail-safe reset & power-on pin states, independent hardware safety-cutoff paths | [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md) |
| **5. Embedded, Controls & Robotics** | `embedded`, `watchdogs`, `robotics`, `pid_mpc` | Independent hardware E-stops, TCOs, dead-man switches, torque/force-reversal limits; **zero software-only safety interlocks** | [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md) |
| **6. Software, Systems & AI** | `software`, `security`, `formal_verification` | Prevent mode confusion, unguarded remote actuation, or silent interlock bypass; enforce safe-state fallback independent of software | [ENGINEERING_BOT_MANUAL.md](./ENGINEERING_BOT_MANUAL.md) |
| **7. Optical & Photonics** | `optical` | IEC 60825-1 Class 1 interlocked enclosures, physical beam stops, UV-C lid/occupancy hardware cutoffs | [ONTOLOGY.md](./ONTOLOGY.md) |
| **8. Biomedical & Human Factors** | `biomedical` | ISO 80369 poka-yoke connectors, biocompatibility, radiation hardware interlocks, vulnerable-user anthropometric bounds | [ONTOLOGY.md](./ONTOLOGY.md) |
| **9. Chemical & Process** | `chemical_process` | Inherently non-toxic material substitution, CO auto-shutoff (ANSI/PGMA G300), pressure relief/venting, Li-ion CID/PTC propagation barriers | [ONTOLOGY.md](./ONTOLOGY.md) |
| **10. Industrial Design, Ergonomics, UX & Packaging** | `industrial_design`, `ergonomics`, `ux`, `packaging`, `user_manual_and_qsg` | Ergonomic grip/vibration limits (ISO 5349), poka-yoke affordances, wrap-rage-free & breathable packaging, plain-English QSG & User Manual | [ONTOLOGY.md](./ONTOLOGY.md) |
| **11. Regulatory & Safety Compliance** | `regulatory`, `ul`, `fcc`, `ce`, `fda`, `cpsc`, `rohs` | Upstream inherent safety makes Stage 4 certification a confirmation; ANSI Z535.6 / ISO 3864 warnings & required federal disclosures | [ONTOLOGY.md](./ONTOLOGY.md) |
| **12. DFM & DFA** | `dfm`, `dfa` | Eliminate sharp burrs, mold flash, and loose small parts at tooling; poka-yoke assembly keys, captive fasteners, DFA-matched IKEA-style drawings | [ONTOLOGY.md](./ONTOLOGY.md) |
| **13. Quality Assurance & Hardware CI** | `quality`, `hardware_ci`, `user_facing_safety_gate` | Automated CAD/engcalc safety regression checks, SVG drawing regeneration, incoming QC & EOL hi-pot/interlock/sharp-edge verification | [VIRTUAL-LAB-AND-EXECUTION.md](./VIRTUAL-LAB-AND-EXECUTION.md) |
