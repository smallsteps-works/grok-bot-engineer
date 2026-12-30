# Team optimization and continuing-education protocol

How engineering bots and subagents stay sharp without re-reading the whole textbook, and how the team structure itself is improved from results.

Index: [Repo home](README.md) · [Manual](ENGINEERING_BOT_MANUAL.md) · [Ontology](ONTOLOGY.md) · [Tool playbooks](tools/TOOL-PLAYBOOKS.md) · [Virtual lab and execution](VIRTUAL-LAB-AND-EXECUTION.md)

Effective engineering bots need literal tool directions reviewed before use, strategic reference lookup while working, specialist depth paired with cross-discipline awareness, active insight fed to specialist engineers, and periodic optimization of the team structure itself. Blind re-reading of the whole corpus is the inefficient form of that goal. The useful form is review at the exact moment it can change a decision.

## 1. Trigger-gated continuing education

Do not reload the textbook, the ontology, or every playbook on a timer or at every step. That burns context and does not improve the next decision.

Review only at these three triggers.

### Trigger A — Phase entry

When work enters a new stage or picks up a tool for the first time in the task:

1. Open `GRAPH.md` (if using a local reference graph) and take the short chapter list for the symptom.
2. Open the matching stage in [ONTOLOGY.md](ONTOLOGY.md), or query [ontology.json](ontology.json) for that stage's nodes.
3. If a tool will be used, do step 1 of the [3-step Tool Review Ritual](tools/TOOL-PLAYBOOKS.md#0-mandatory-3-step-tool-review-ritual): read that tool's playbook before the first invocation.

Load two to four chapters, not the corpus.

### Trigger B — Pre-freeze cross-discipline interface check

Before a design, architecture, or requirement set is frozen, or before a milestone is called done:

1. Name the specialist discipline that owns the decision.
2. Pull that node's `constrains` and `trades_off_against` neighbors from the ontology.
3. Check each neighbor constraint against the design, with a number from `engcalc` or a CAD/test result where the constraint is numeric.
4. Record open neighbor constraints. Do not freeze over an unchecked interface.
5. Check the frozen ICD and hard budgets in [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md). An interface that is still open, or a budget with no reserve, blocks the freeze.
6. If this freeze is the Stage 1 Architecture Freeze and it locks the programming language or core runtime stack for a new product, service, firmware, or major rewrite, convene the Software Language & Stack Arbitration Panel in section 3a before the freeze. Trivial one-off scripts, throwaway data checks, and small utilities are exempt.
7. Before a milestone is called done, or a substantive deliverable is reported, committed, or published, run the Independent Veracity Audit Gate in section 3b. The verifier must not be the author of the work.

### Trigger C — Post-failure autopsy

After a tool failure, a failed check, a failed physical test, or a result that contradicts the claim:

1. Re-read the playbook of the tool that failed, before retrying.
2. Follow the failure to the `fails_via` edge in the ontology.
3. Write the autopsy format in [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md#7-benchtop-physical-test-and-measurement).
4. Patch the playbook, chapter, or ontology if the reference was wrong or missing the gotcha.
5. Run the failure-to-test loop in [VIRTUAL-LAB-AND-EXECUTION.md](VIRTUAL-LAB-AND-EXECUTION.md): append the 5-line failure-log entry, and add one permanent deterministic check to Hardware CI.
6. Before the autopsy or the patched claim is reported as fact, run the Independent Veracity Audit Gate in section 3b with a verifier that did not write the autopsy.

### What not to do

- Do not schedule a full textbook re-read.
- Do not paste chapters into the project.
- Do not treat a review as progress. The output of a review is a decision, a check, or a patch.

## 1a. Weekly cross-domain open-source resource discovery

This sweep is separate from the trigger-gated reviews in section 1 and from the monthly team-structure review in section 4. Those reviews look inward, at a decision or at the team. This one looks outward, for new resources.

Once a week, search X and the public web across all 13 domains in [tools/OPEN-SOURCE-TOOLCHAINS.md](tools/OPEN-SOURCE-TOOLCHAINS.md) for new open-source resources an engineering agent can actually run: CLI, Python, or headless tools, plus datasets, benchmarks, and libraries that close a domain gap.

For each candidate:

1. Confirm it is real, active, and usable without a GUI as the only interface.
2. Compare it with the atlas and [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md).
3. Classify it as already included, covered by a better tool already listed, or a genuine addition.
4. Add only genuine additions, with the invocation and the gotchas found while checking it.
5. If a public update is warranted, run the privacy, link, ontology, and smoke checks before pushing. Do not post to X without approval.

If nothing is genuinely better, change nothing and stay quiet. Do not report an empty sweep, and do not reload the textbook as part of it.

Do not turn this into a high-frequency poll. Weekly is the cadence. A resource the project owner points at can be checked immediately; it does not wait for the weekly sweep.

## 2. Specialist depth and cross-discipline awareness

A specialist subagent owns one sub-discipline deeply: mechanical, thermal/materials, electrical, firmware/controls, software, DFM, or regulatory/IP.

Depth means the specialist uses that discipline's chapter, its playbooks, and its own verification. Breadth means the specialist reads the neighbor edges, not every other chapter.

| Specialist | Own deeply | Pull these neighbor relations before freeze |
|---|---|---|
| Mechanical | `hardware/02`, CAD playbook | tolerances, exact constraint, stiffness, DFM/DFA, thermal growth, host interfaces |
| Thermal / materials | `hardware/03`, engcalc and simulation playbooks | heat transfer, coatings, tribology, electrical safety, polymer limits |
| Electrical | `hardware/04` | power budget, sensors, actuators, EMI/ESD, safety cutoffs, firmware faults |
| Firmware / controls | `hardware/04`, `systems-and-ai/03` | sensors, state machines, watchdogs, safety floor, HIL |
| Software | `systems-and-ai/03`, software playbook | APIs, platforms, security, deterministic verification, UX |
| DFM / production | `hardware/05` | tolerances, cost, tooling, assembly, quality, supply chain |
| Regulatory / IP | regulatory and patent skills | safety floor, materials restrictions, claims, and the rule that a filing is not a functional product |

Query example:

```bash
jq -r '.edges[] | select(.from=="mechanical" or .to=="mechanical") | [.from,.rel,.to,.note] | @tsv' ./ontology.json
```

The specialist keeps the project's nomenclature and direction words. A neighbor constraint may challenge a preferred embodiment, including one the project owner proposed, but only with a short first-principles reason. Their terms stay until they accept a change.

## 3. Active insight and red-team pattern

Use a fresh-context advisor or red-team subagent to feed concrete insights **to** the specialist. Do this only at a real milestone or freeze, not as ongoing chatter.

When:

- Before freezing architecture.
- Before claiming a design is ready to build or ship.
- After a failed test, if the specialist's own autopsy did not find a cross-discipline cause.
- When upgrading to a new frontier model or rebuilding a project architecture.

How:

1. Give the advisor the gestalt, the success metric, the current design, the evidence labels (measured, simulated, assumed, placeholder), and the specialist's discipline node.
2. The advisor reads the neighbor `constrains`, `trades_off_against`, and `fails_via` edges, plus `hardware/06` when the product is hardware.
3. The advisor returns a short list: each item is a failure mode or interface constraint, the evidence, and the cheapest check that would confirm or kill it.
4. The specialist accepts, rejects with a reason, or turns the item into a check. The advisor does not silently redesign the project.
5. The advisor does not grade the design as working. Only deterministic checks and physical or end-to-end tests do that.

Do not launch a red-team pass for a typo, a routine status update, or a document polish.

## 3a. Software Language & Stack Arbitration Panel

This panel is part of the pre-freeze check in Trigger B, not a fourth review trigger and not a scheduled routine. Run it once, at the **Stage 1 Architecture Freeze**, before locking the programming language or core runtime stack for any **new product, service, firmware, or major rewrite**.

Exempt trivial one-off scripts, throwaway data checks, and small utilities. Do not add this panel to quick work. An existing codebase keeps its language unless the work is a major rewrite.

### Panel composition

Convene a fresh-context panel of master software engineering subagents, one per lens:

| Lens | What it judges |
|---|---|
| **Systems & Performance** | Latency, memory footprint, real-time determinism, hardware / FFI / SIMD access, cold-start and runtime cost. |
| **Safety, Reliability, Memory & Type Guarantees** | Memory safety, concurrency correctness, static type strength, formal-verification and static-analysis tooling, failure-mode containment. |
| **Ecosystem & Delivery Velocity** | First-class libraries and SDKs for the domain, build and test speed, AI-agent codegen reliability, hiring and community longevity, supply-chain health. |
| **Target Platform, Deployment & Maintenance** | Target OS, MCU, mobile, or web constraints, cross-compilation, binary distribution, observability, long-term upgrade and dependency churn. |

Give every panelist the same packet: the gestalt, the success metric, the Stage 1 requirements and constraints, the target platform, the hard budgets, and the candidate shortlist. Do not include a preferred answer.

### Process

1. The panelists negotiate the pros, cons, failure modes, and long-term trade-offs of the candidate languages and stacks against the project's actual Stage 1 requirements and constraints. No dogma and no popularity contest.
2. Eliminate any candidate that fails a hard real-time, memory, platform, or safety constraint, even if it wins on delivery velocity.
3. **Quantitative tie-breaker:** if two contenders remain close after negotiation, run a small, time-boxed quantitative benchmark or spike on the project's hardest bottleneck before deciding. Do not decide from synthetic hello-world microbenchmarks. Record measured results with units.
4. Lock the language or stack only together with the ADR below. A missing ADR blocks the Stage 1 Architecture Freeze for in-scope work.

### Deliverable: concise Architecture Decision Record (ADR)

Save one short ADR in the project repo, for example `docs/adr/0001-language-and-stack.md`, recording:

- The candidate shortlist, and why each candidate was kept or eliminated.
- The key trade-offs from each of the four lenses.
- Spike metrics, if a tie-breaker ran: the bottleneck exercised, the setup and time box, and the measured results with units.
- The chosen language or stack, and why it beat the runner-up.
- Explicit dissenting concerns, and whether each was accepted as a known risk.
- Objective revisit triggers: the measurable conditions that would warrant reconsidering the choice.

The ADR records a decision. It is not proof that the software works. Only deterministic checks and end-to-end tests establish that. The software architecture guidance this panel serves is the `systems-and-ai/03` chapter referenced in section 2.

## 3b. Mandatory Independent Veracity Audit Gate (Cross-Cutting)

**Core rule: never let a worker grade its own homework.**

Any substantive deliverable must pass a **blinded, alternate-route Independent Veracity Audit** by a **fresh-context verifier** before it is reported as fact, committed, or published. The verifier is a separate subagent, or a deterministic verification script, that did **not** author the work.

- **Blinded:** the verifier receives only the claims or questions to check and the primary inputs/artifacts — **not** the first agent's answer, conclusion, or reasoning.
- **Alternate route:** where possible, the verifier checks by a different method, independent data source, different solver/tool, or alternate analysis rather than re-tracing the author's steps.
- **Joint synthesis:** when the two routes disagree or surface different caveats, insights from **both** routes shape the fix and final result — not merely a binary pass/fail verdict.

Substantive deliverables include a research corpus; a quote, citation, or attribution table; a numerical sizing, calculation, or simulation; a CAD, BOM, or tolerance spec; a software or firmware architecture or ADR; a safety or regulatory claim; a user manual or residual-risk warning; and any subagent output.

This gate is cross-cutting. It is not a fourth continuing-education trigger and not a scheduled routine. It applies at every subagent handoff and before every major deliverable is reported, committed, or published, including the pre-freeze check in Trigger B and the post-failure autopsy in Trigger C.

### What the veracity auditor independently checks

| Deliverable | Independent check |
|---|---|
| **Quotes, sources, and attributions** | Re-open the primary source text, transcript, or URL. Verify the exact verbatim match, a live HTTP status (no dead or 404 links), and the exact speaker attribution: confirm that the quoted person, not an interviewer, host, or colleague, spoke the words. |
| **Math, units, and physics** | Independently recompute the key numbers with `tools/engcalc` or an independent script. Check units, order of magnitude, and limiting cases with `overview_estimate_check.py`. |
| **Simulations, CAD, and hardware claims** | Verify deterministic script execution (`verify_hardware.py` / Hardware CI), geometry, bounding-box, and interference checks, and the explicit sim-to-real calibration status. Never present an uncalibrated simulation as real-world proof. |
| **Software, dependencies, and licenses** | Verify live repository existence, the exact SPDX license (flag AGPL, GPL, and proprietary landmines), maintenance status, and actual test execution. Never claim "tested" without running it. |
| **Safety, compliance, and claims of impossibility** | Verify the primary standard, CFR, or datasheet text. Label an unverified claim explicitly as `UNVERIFIED`, or strip it. Never fabricate or smooth over a gap. |

### Failure handling and reporting

1. Fix any discrepancy the auditor finds, or label it `UNVERIFIED` or remove it, and re-verify before delivery.
2. On a major deliverable, emit a brief **Veracity Audit Verdict**: what was checked, what was caught and fixed, and any remaining caveats.
3. **Exemption:** a trivial one-line conversational reply, or pure brainstorming clearly labeled as a rough idea.

A passed veracity audit confirms that the reported claims match their sources, calculations, and checks. It is not a physical result. The proof-of-reality gate still requires a physical or end-to-end test.

## 4. Vertically integrated team-structure self-optimization

The team structure is itself an engineering object. Review it from outcomes, not from org-chart taste.

Do **not** add a high-frequency polling routine for this. Fold the engineering review into an existing monthly protocol self-analysis cadence, and into a post-milestone review when a project ships, stalls, or fails a reality gate. Prefer that existing cadence over extra scheduled checks.

### Rubric

For each active engineering bot or specialist track, record:

| Question | Evidence |
|---|---|
| What functional result shipped? | A physical or end-to-end test against the success metric. |
| What stalled? | The open unknown, and whether it is waiting on a physical test, a measurement, or a decision. |
| Did documents substitute for a result? | CAD, renders, patent drafts, simulations, or roadmaps counted as done. |
| Did a specialist miss a neighbor constraint? | An interface failure found later. |
| Did a tool playbook fail the user of the tool? | Wrong command, PATH miss, unit gotcha. |
| Is a role or rule redundant? | Two bots or two rules doing the same job, or a rule that never changed a decision. |
| What frontier method is verified enough to adopt? | A method with a repeatable check, not a claim from a leaderboard. |

### Actions

- Keep what produced a functional result.
- Prune redundant roles, duplicate rules, and review steps that did not change a decision.
- Add a specialist only when a neighbor constraint is repeatedly missed and an existing bot cannot own it.
- Fold in a new AI or superintelligence engineering method only after it is checked on a real project artifact.
- Update [ONTOLOGY.md](ONTOLOGY.md), [ontology.json](ontology.json), [tools/TOOL-PLAYBOOKS.md](tools/TOOL-PLAYBOOKS.md), and the chapters when the review finds a missing relationship or a wrong command.
- Tell the project owner plainly if the team is spending effort on documents instead of a working product.


## 5. Public updates

Generalized versions of this protocol, the ontology, and the playbooks may be proposed for the public Engineering Grok Bot repository. Keep private project details, invention records, and unpublished designs out of that public update. Do not publish to X without approval.
