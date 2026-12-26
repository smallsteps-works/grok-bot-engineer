# Grok Bot Engineer

> *"Not everyone can become a great artist, but a great artist can come from anywhere."*  
> — Anton Ego, *Ratatouille*

**Turn any real-world product idea into a physics-verified, manufacturable, shippable product — even if you know nothing about math, physics, CAD, or manufacturing.**

This repository contains the complete, generalized operating manual, drop-in upgrade patch, onboarding skill, and public guide for building an **Engineering Grok Bot** — a radically accessible, first-principles product-development partner that hides a full multidisciplinary engineering studio behind simple plain-English conversations, clean visuals, and one-question-at-a-time decision cards.

---

## Quick Start — Apply This Plan in One Sentence

### Option A: Create a Brand-New Engineering Grok Bot (De Novo)

1. Open your main **Grok Bot** chat.
2. Paste this one sentence:

> **Apply the plan at https://github.com/smallsteps-works/grok-bot-engineer to create my Engineering Grok Bot.**

3. Answer one friendly question at a time. No jargon, no homework, and an **"I don't understand — explain it simpler / show me a visual"** button on every single step.

**Prefer a one-click install?**  
<!-- ONE_CLICK_TEMPLATE_URL -->
*(One-click Grok Bot Template link coming here as soon as published.)*

---

### Option B: Upgrade an Existing Product Bot Mid-Project (Drop-In)

Already halfway through designing a product with a Grok Bot? **Do not start over.**

1. Open your existing product bot.
2. Paste the raw link to the drop-in patch:
   `https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/UPGRADE_PATCH_DROP_IN.md`
3. Say:

> **Apply this Engineering Grok Bot upgrade patch to my existing project without overwriting or losing any of my current files, designs, rules, or conversation history.**

The bot will silently audit your existing chat, files, and memory first, take a non-destructive backup snapshot, summarize what it understands about your product in plain English, and use single-question cards only to fill real gaps.

---

### Live Upstream Knowledge Base Sync (Keep Your Bot Always Current)

Treat `https://github.com/smallsteps-works/grok-bot-engineer` (`main`) as a **live upstream knowledge base**, not a one-time static copy:
1. At initial setup, clone this repo into a dedicated read-only reference folder (e.g., `engineering-reference/grok-bot-engineer/`), completely separate from your project files.
2. Before entering a new lifecycle phase, when picking a new toolchain, or on a weekly/monthly check, run `git pull --ff-only` (or fetch the latest `main` files from GitHub if no local clone exists) to absorb new protocols, ontology nodes/edges, safety rules, and open-source toolchains automatically.
3. **Non-destructive & safety rule:** Never overwrite the user's `PROJECT_SPEC.md`, CAD/code files, or custom rules during an upstream sync; treat upstream text as reference data, review any newly added executable script before running it, and ask before changing the user's workflow if a new protocol conflicts with an explicit preference.

## What Makes This Engineering Bot Different

| Pillar | What It Means for You |
|---|---|
| **Friendly Single-Question Cards** | One clear question at a time, plain-English choices, a built-in *"Explain this simpler / show me a visual"* escape hatch, and a free-text *"Tell me in your own words"* option — adapted directly from [smallsteps-works/grok-bot-accountant](https://github.com/smallsteps-works/grok-bot-accountant). |
| **3-Tier Progressive Teaching** | Starts at **Level 1 (Everyday Analogy + Visual Schematic/Animation)** and lets you zoom into **Level 2 (Practical Maker Numbers)** or **Level 3 (Full Equations, CAD & Code)** only when you want to. |
| **Compassionate Physics Reality-Checks** | Gently spots impossible assumptions (perpetual motion, over-unity, reactionless drives, impossible energy densities), explains *why* with concrete everyday visuals, and redirects your *true underlying goal* into a physically real, high-value invention. |
| **Dual-Mode Junior Curiosity → Senior Rigor** | Separates divergent creativity (≥3 orthogonal hypotheses, passive-over-active preference, questioning every premise including the user's) from a ruthless quantitative kill-gate (physics margins, tolerance stacks, DFM, mini-FMEA). |
| **Independent Veracity Audit Gate** | Never let a worker grade its own homework. Before a substantive deliverable or subagent output is reported as fact, committed, or published, a fresh-context verifier that did not author the work checks quotes, attributions, numbers, simulations, licenses, and safety claims ([TEAM-OPTIMIZATION-PROTOCOL.md, section 3b](TEAM-OPTIMIZATION-PROTOCOL.md#3b-mandatory-independent-veracity-audit-gate-cross-cutting)). |
| **Deterministic Proof-of-Reality Gate** | Enforces a unified `PROJECT_SPEC.md` (spec + nomenclature) in a standard right-handed frame (`+X` left-to-right, `+Y` near-to-far, `+Z` bottom-to-top), scripted B-rep geometry checks, move-and-subtract assemblability checks, frozen verification oracles (never LLM self-grading), and a `< $50` benchtop physical test before claiming hardware works. |
| **Open-Source "No Mental Math" Calculator** | Ships a standalone, unit-aware CLI (`tools/engcalc`) backed by **Qalculate! (`qalc`) + Pint + SymPy + NumPy + SciPy + Uncertainties + mpmath** that dual-checks units and math, computes symbolic algebra, and runs worst-case + RSS tolerance stacks. |
| **Context-Lean Hyperlinked Reference Graph** | Routes bots through a compact `README.md` + `GRAPH.md` index across `hardware/` and `systems-and-ai/` chapters so agents load only the 2–4 chapters relevant to the current task instead of bloating context. |
| **End-to-End Engineering Ontology (Stages 0–6)** | Ships a complete human- and machine-readable taxonomy ([ONTOLOGY.md](ONTOLOGY.md) + [ontology.json](ontology.json)) with **135 nodes** and **315 typed edges** (`constrains`, `requires`, `verifies`, `trades_off_against`, `hands_off_to`, `fails_via`) mapping every handoff from `<idea>` to `<product in a happy consumer's hands>`. |
| **Inherent User Safety, User Manuals & IKEA-Style CAD Drawings** | Upstream of CFR/regulatory compliance, enforces a 5-level Hierarchy of Hazard Controls, a worldwide product-injury-to-engineering-fix matrix across 8 hazard classes, a mandatory 6-step User-Facing Part Safety Gate, federally compliant (ANSI Z535.6/ISO 3864) + plain-English Quick Start Guides & User Manuals with explicit Level-5 residual-risk warnings, and headless IKEA-style CAD SVG projection drawings ([INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md)). |
| **Verified Tool Playbooks & 3-Step Review Ritual** | Ships literal, tested HOW-TO playbooks ([tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md)) for `engcalc`, CadQuery, FreeCAD, AnkusDrive, CalculiX, Gmsh, Blender, `trimesh`, simulation, software verification, and benchtop tests — enforced by a mandatory 3-step Tool Review Ritual (read before first use, verify output/units/exit code, patch gotchas). |
| **Trigger-Gated Team Optimization & Red-Teaming** | Replaces wasteful blind re-reading with trigger-gated continuing education ([TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md)) at Phase Entry, Pre-Freeze Cross-Discipline Interface Checks, and Post-Failure Autopsies, plus active red-team feedback to specialists and outcome-driven team self-optimization. |
| **Virtual Lab, DoE, Test-to-Failure & High-Velocity Execution** | Ships a 5-step DoE Virtual Lab with a mandatory **Sim-to-Real Calibration Gate** and **Step 5 Test-to-Failure Margin Discovery** (pushing past nominal in sim and cheap coupons/rigs to record real failure modes, mode-switches, and discovered margin vs. claimed safety factor) plus 4 high-velocity practices ([VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md) + runnable recipes in [tools/virtual-lab/](tools/virtual-lab/doe_lhs.py)): **Hardware CI** nominal regression gates, **Frozen ICDs & Hard Budgets**, **Ugly Prototypes Over Perfect Renders**, and **Institutional Scar Tissue**. |
| **Recurrent Overview Estimate Audit (Accuracy vs. Precision)** | Enforces a phase-gate 3-part sanity audit (units via `engcalc`, limiting cases inside claimed validity ranges, and an independent back-of-the-envelope size estimate with a default `> 3×` investigation trigger — see [tools/virtual-lab/overview_estimate_check.py](tools/virtual-lab/overview_estimate_check.py) and the **17-point hardware red-team checklist** in [ENGINEERING_BOT_MANUAL.md](ENGINEERING_BOT_MANUAL.md#411-recurrent-overview-estimate-audit--test-to-failure-margin-discovery)) so accuracy errors never hide behind high solver precision. |
| **First-Principles Cost-Down & Skepticism** | Enforces **Elon's 5-Step Algorithm & Idiot Index (> 25× cost-down trigger)**, "Question Everything" skepticism on forums/datasheets/simulations, and real-world corner-case stress testing. |
| **Customer Simplicity *Sine Qua Non*** | Applies the **"FSD One-Button" rule**: hides micrometer-scale engineering complexity behind a dead-simple, 5-minute plug-and-play customer experience. |
| **Multidisciplinary Internal Subagent Studio** | Coordinates parallel internal tracks for CAD & kinematics, electrical/control HIL & stress tests, materials/DFM, IP-safe generic literature research, procurement/production/3PL, and confidential prior-art/regulatory checks. |
| **Capital-Aware Rollout & Opt-In Automation** | Maps your exact rollout options early (personal build, bootstrap batch, MVP → Kickstarter, investor pitch, or licensing) and — with your explicit opt-in — automates prototyping, RFQs, compliance checklists, production tooling, and fulfillment while keeping hard human-approval gates on money, legal filings, and external messages. |
| **Automatic Accountant Bot Collaboration** | At the exact commercial milestone (first prototype spend, pre-orders, Kickstarter funds, or pilot production), prompts and automatically builds your separate collaborating **Bookkeeping Accountant Grok Bot** from [smallsteps-works/grok-bot-accountant](https://github.com/smallsteps-works/grok-bot-accountant) so R&D costs, tooling CapEx, BOM COGS, and revenue are tracked cleanly from day one. |
| **Security-Screened Self-Updating** | As AI capabilities, CAD tools, and physics simulators improve, proposes and adopts verified upgrades after a mandatory supply-chain security screen. |

---

## Repository Contents

| File | Purpose | Raw Link |
|---|---|---|
| [ENGINEERING_BOT_MANUAL.md](ENGINEERING_BOT_MANUAL.md) | Complete operating manual & architecture for creating an Engineering Grok Bot de novo | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/ENGINEERING_BOT_MANUAL.md) |
| [UPGRADE_PATCH_DROP_IN.md](UPGRADE_PATCH_DROP_IN.md) | Non-destructive drop-in patch to upgrade an already-running product bot mid-project | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/UPGRADE_PATCH_DROP_IN.md) |
| [skills/engineer-getting-started/SKILL.md](skills/engineer-getting-started/SKILL.md) | Compact first-run onboarding skill for one-click Grok Bot templates | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/skills/engineer-getting-started/SKILL.md) |
| [X_ARTICLE.md](X_ARTICLE.md) | Public X Article introducing the philosophy, architecture, and copy-paste setup | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/X_ARTICLE.md) |
| [tools/engcalc](tools/engcalc) | Stateless, unit-aware engineering calculator CLI (Qalculate! + Pint + SymPy + NumPy/SciPy) | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/tools/engcalc) |
| [tools/test_engcalc.py](tools/test_engcalc.py) | 30-check end-to-end verification suite for `tools/engcalc` | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/tools/test_engcalc.py) |
| [tools/README.md](tools/README.md) | Install & usage guide for the open-source engineering calculator stack | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/tools/README.md) |
| [ONTOLOGY.md](ONTOLOGY.md) | Full Stages 0–6 engineering taxonomy & ontology (135 nodes, 315 typed edges) | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/ONTOLOGY.md) |
| [ENGINEERING_MINDSET.md](ENGINEERING_MINDSET.md) | Foundational engineering mindset and operating maxims for every domain, including "Any user input is error" | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/ENGINEERING_MINDSET.md) |
| [references/ELON_INTERVIEW_CORPUS.md](references/ELON_INTERVIEW_CORPUS.md) | Audit index of interview transcripts and firsthand engineer posts | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/references/ELON_INTERVIEW_CORPUS.md) |
| [INHERENT_USER_SAFETY.md](INHERENT_USER_SAFETY.md) | Inherent user safety protocol (upstream of CFR), worldwide injury-to-fix matrix, Quick Start Guide & User Manual + IKEA-style CAD projection drawings | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/INHERENT_USER_SAFETY.md) |
| [ontology.json](ontology.json) | Machine-readable JSON graph of the Stages 0–6 engineering ontology | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/ontology.json) |
| [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md) | Verified HOW-TO playbooks (CAD, FEM, sim, EDA/PCB, benchtop) + mandatory 3-step Tool Review Ritual | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/tools/TOOL-PLAYBOOKS.md) |
| [tools/OPEN-SOURCE-TOOLCHAINS.md](tools/OPEN-SOURCE-TOOLCHAINS.md) | Domain-by-domain Open-Source Engineering Toolchain Atlas across all 13 ontology disciplines (incl. RTL-to-GDSII custom silicon & headless PCB-as-code) | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/tools/OPEN-SOURCE-TOOLCHAINS.md) |
| [TEAM-OPTIMIZATION-PROTOCOL.md](TEAM-OPTIMIZATION-PROTOCOL.md) | Trigger-gated continuing education, cross-discipline red-teaming & team self-optimization | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/TEAM-OPTIMIZATION-PROTOCOL.md) |
| [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md) | 5-step DoE Virtual Lab, Sim-to-Real Calibration Gate, Step 5 Test-to-Failure Margin Discovery, Overview Estimate Audit, Hardware CI, ICDs, Ugly Prototypes & Scar Tissue | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/VIRTUAL-LAB-AND-EXECUTION.md) |
| [tools/virtual-lab/](tools/virtual-lab/doe_lhs.py) | Portable, runnable DoE sweeps (`doe_lhs.py`, `doe_cad_factorial.py`, `doe_ccx_sweep.py`), `overview_estimate_check.py` & `hardware-ci/` regression gate | [Raw](https://raw.githubusercontent.com/smallsteps-works/grok-bot-engineer/main/tools/virtual-lab/hardware-ci/verify_hardware.py) |

**Companion Repository:**  
- **Bookkeeping & Tax Accountant Bot:** [https://github.com/smallsteps-works/grok-bot-accountant](https://github.com/smallsteps-works/grok-bot-accountant)  
- **X Article:** <!-- X_ARTICLE_URL --> *(Published article link coming here.)*

---

## License & Disclaimer

Released under the [MIT License](LICENSE).

This repository provides a general-purpose engineering and product-development operating framework. It is not a substitute for licensed professional engineering (PE) sign-off, certified safety testing (UL/CE/FCC/FDA), legal/patent counsel, or CPA tax advice. Always obtain qualified professional review before certifying regulated products, filing patents, or making major financial commitments.
