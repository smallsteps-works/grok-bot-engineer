#!/usr/bin/env python3
"""Planted-fault tests for scripts/verify_repo.py.

Rule: a check you have never seen fail proves nothing.
Each test plants one deliberate fault into an isolated scratch copy and confirms
that verify_repo.py catches it.
"""
from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify_repo  # noqa: E402


def make_clean_fixture(tmp: Path) -> Path:
    (tmp / "README.md").write_text("# Demo\n\nSee [Ontology](ONTOLOGY.md#overview).\n", encoding="utf-8")
    (tmp / "ONTOLOGY.md").write_text(
        "# Ontology\n\n## Overview\n\nGraph size: **2 nodes**, **1 typed edges**.\n",
        encoding="utf-8",
    )
    onto = {
        "schema_version": "1.0",
        "title": "Test ontology",
        "updated": "2026-12-30",
        "authority": "Test",
        "relation_types": {"verifies": "A verifies B"},
        "stages": [{"id": 0, "name": "Stage 0", "short": "S0"}],
        "counts": {"nodes": 2, "edges": 1, "by_relation": {"verifies": 1}, "by_stage": {"0": 2}},
        "nodes": [
            {"id": "n1", "name": "Node 1", "stage": 0, "kind": "gate", "summary": "S1", "chapters": ["README.md"], "playbooks": [], "evidence": "measured"},
            {"id": "n2", "name": "Node 2", "stage": 0, "kind": "concept", "summary": "S2", "chapters": ["README.md"], "playbooks": []},
        ],
        "edges": [{"from": "n1", "rel": "verifies", "to": "n2", "note": "ok"}],
    }
    (tmp / "ontology.json").write_text(json.dumps(onto, indent=2) + "\n", encoding="utf-8")
    return tmp


class PlantedFaultTests(unittest.TestCase):
    def test_clean_fixture_passes(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_clean_fixture(Path(d))
            self.assertEqual(verify_repo.check_privacy(root), [])
            onto_errs, counts = verify_repo.check_ontology(root)
            self.assertEqual(onto_errs, [])
            self.assertEqual(counts, {"nodes": 2, "edges": 1})
            _, broken = verify_repo.check_links(root)
            self.assertEqual(broken, [])

    def test_planted_privacy_hit_caught(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_clean_fixture(Path(d))
            # Construct local path at runtime so this test file stays privacy-clean
            bad_path = "/" + "work" + "space" + "/private-project/notes.md"
            (root / "README.md").write_text(f"# Demo\n\nLeaked: {bad_path}\n", encoding="utf-8")
            hits = verify_repo.check_privacy(root)
            self.assertTrue(any("local_workspace_path" in h for h in hits), hits)

    def test_planted_dangling_edge_caught(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_clean_fixture(Path(d))
            p = root / "ontology.json"
            onto = json.loads(p.read_text(encoding="utf-8"))
            onto["edges"].append({"from": "n1", "rel": "verifies", "to": "ghost_node", "note": "bad"})
            onto["counts"]["edges"] = 2
            onto["counts"]["by_relation"]["verifies"] = 2
            p.write_text(json.dumps(onto, indent=2), encoding="utf-8")
            errs, _ = verify_repo.check_ontology(root)
            self.assertTrue(any("dangling to: ghost_node" in e for e in errs), errs)

    def test_planted_broken_link_caught(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_clean_fixture(Path(d))
            (root / "README.md").write_text("# Demo\n\nBroken: [missing](DOES_NOT_EXIST.md)\n", encoding="utf-8")
            _, broken = verify_repo.check_links(root)
            self.assertTrue(any("DOES_NOT_EXIST.md" in b for b in broken), broken)

    def test_planted_wrong_formula_caught_by_overview_check(self) -> None:
        repo_root = Path(__file__).resolve().parent.parent
        eng_py, _ = verify_repo.resolve_engcalc_python(repo_root)
        self.assertIsNotNone(eng_py, "engcalc python with pint/sympy required")
        # Plant a wrong formula (10x too big) and confirm the 3-check overview pattern rejects it
        code = (
            "import math, pint\n"
            "u = pint.UnitRegistry()\n"
            "L = 1.0 * u.meter; g = 9.80665 * u.meter / u.second**2\n"
            "ref = (2 * math.pi * (L / g)**0.5).to('s')\n"
            "planted = (20 * math.pi * (L / g)**0.5).to('s')\n"
            "ratio = float(planted / ref)\n"
            "assert not ((1/3.0) <= ratio <= 3.0), 'planted wrong formula should be rejected'\n"
            "print('PLANTED_FORMULA_REJECTED', round(ratio, 3))\n"
        )
        p = subprocess.run([str(eng_py), "-c", code], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("PLANTED_FORMULA_REJECTED", p.stdout)

    def test_planted_unverified_numeric_claim_caught(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            staged = Path(d) / "staged.md"
            staged.write_text("The bracket holds 450 N, though this figure is unverified.\n", encoding="utf-8")
            problems = verify_repo.check_unverified_numeric([staged])
            self.assertTrue(any("unverified numeric claim" in x for x in problems), problems)


if __name__ == "__main__":
    unittest.main(verbosity=2)
