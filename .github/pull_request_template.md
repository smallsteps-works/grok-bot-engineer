## What this PR changes

<!-- One or two sentences summarizing the change. -->

## Checklist

- [ ] **Privacy scan:** `python3 scripts/verify_repo.py` reports 0 privacy/local-path hits (no personal names, private projects, internal bot names, local paths, or secrets).
- [ ] **Ontology & links:** `ontology.json` validates against `ONTOLOGY.md` and all relative Markdown links/anchors resolve (0 broken).
- [ ] **Smoke tests:** `engcalc` (30/30), `overview_estimate_check.py`, `doe_lhs.py`, and (locally) Hardware CI + CAD/FEA checks pass.
- [ ] **Checks seen to fail:** `python3 scripts/test_verify_repo.py` passes; any new or changed check was tested against a planted fault.
- [ ] **Evidence & veracity:** Claims carry honest evidence labels (`measured`, `simulated`, `assumed`, `placeholder`, or `consider_but_test`), and substantive deliverables passed the blinded, alternate-route Independent Veracity Audit Gate.
- [ ] **CI:** The required `verify` workflow check is green on the latest commit.
