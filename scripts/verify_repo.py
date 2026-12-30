#!/usr/bin/env python3
"""Consolidated verification gate for grok-bot-engineer.

Checks:
  0. Prerequisite preflight (qalc, engcalc Python venv with pint/sympy/numpy/scipy,
     and optional heavy tools CadQuery + CalculiX ccx). Fails loudly with fix commands;
     heavy tools are skipped only when --allow-skip-heavy is passed (with explicit SKIP).
  1. Privacy & local-path scan (0 hits across committed public repo files).
  2. ontology.json schema, counts, edge endpoints, chapter/playbook paths, optional
     evidence/failure fields, and agreement with ONTOLOGY.md header counts.
  3. 100% of internal relative Markdown links and heading anchors resolve.
  4. Smoke tests in a scratch temp dir (never dirties the working tree):
     - tools/test_engcalc.py (30/30)
     - tools/virtual-lab/overview_estimate_check.py
     - tools/virtual-lab/doe_lhs.py
     - tools/virtual-lab/hardware-ci/verify_hardware.py (heavy: CadQuery)
     - tools/virtual-lab/doe_cad_factorial.py (heavy: CadQuery)
     - tools/virtual-lab/doe_ccx_sweep.py (heavy: ccx)
  5. Optional pre-staging check (--check-staged FILE...): flags sentences that state a
     numeric claim while also calling it unverified, snippet-only, or not confirmed.

Usage:
  python3 scripts/verify_repo.py [--allow-skip-heavy] [--skip-privacy] [--root DIR]
  python3 scripts/verify_repo.py --check-staged FILE [FILE ...]
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
from collections import Counter
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent

VALID_EVIDENCE_TIERS = {"measured", "simulated", "assumed", "placeholder"}
VALID_SELF_CHECK_METHODS = {"static", "log", "runtime", "measure", "build", "simulation", "calc"}

# Privacy patterns: local filesystem paths, personal emails, secret tokens.
# Constructed without embedding personal names in the public repository.
PRIVACY_PATTERNS = [
    ("local_workspace_path", re.compile(r"(?<![A-Za-z0-9_.-])/" + "work" + "space/", re.IGNORECASE)),
    ("local_home_box_path", re.compile(r"/" + "home" + "/" + "box" + r"", re.IGNORECASE)),
    ("local_windows_user_path", re.compile(r"[A-Za-z]:\\Users\\[A-Za-z0-9_.-]+", re.IGNORECASE)),
    ("local_macos_user_path", re.compile(r"/Users/[A-Za-z0-9_.-]+/")),
    ("secret_token", re.compile(r"\b(gho_[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|sk-[A-Za-z0-9]{20,}|AKIA[0-9A-Z]{16})\b")),
    ("private_email", re.compile(r"\b[A-Za-z0-9._%+-]+@(gmail|yahoo|hotmail|outlook|icloud|protonmail)\.com\b", re.IGNORECASE)),
]

TEXT_EXTS = {".md", ".json", ".jsonl", ".py", ".sh", ".yml", ".yaml", ".txt", ".csv", ".toml"}
SKIP_DIRS = {".git", "venv", ".venv", "__pycache__", "node_modules", "ccx_sweep", ".cache"}

# Pre-staging unverified numeric claim detection
NUM_RE = re.compile(r"\b\d+(?:\.\d+)?\s*(?:%|mm|cm|m|km|g|kg|N|kN|MPa|GPa|Pa|W|kW|V|mV|A|mA|Hz|kHz|MHz|GHz|ms|s|min|h|K|degC|C|F|USD|\$|x|×)\b|\b\d+(?:\.\d+)?%")
UNVERIFIED_RE = re.compile(r"\b(unverified|snippet-only|not opened|not confirmed|unconfirmed)\b", re.IGNORECASE)

LINK_RE = re.compile(r"(?<!!)\[([^\]]*)\]\(([^)]+)\)|!\[([^\]]*)\]\(([^)]+)\)")
HEADING_RE = re.compile(r"^(#{1,6})\s+(.*?)\s*#*\s*$")


def slug(text: str) -> str:
    text = re.sub(r"<[^>]+>", "", text).replace("`", "")
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.strip().lower()
    out = [ch for ch in text if ch.isalnum() or ch in ("-", "_", " ")]
    return "".join(out).replace(" ", "-")


def md_headings(path: Path) -> set[str]:
    hs: set[str] = set()
    seen: dict[str, int] = {}
    in_code = False
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        m = HEADING_RE.match(line)
        if m:
            base = slug(m.group(2))
            n = seen.get(base, 0)
            seen[base] = n + 1
            hs.add(base if n == 0 else f"{base}-{n}")
    return hs


def iter_repo_text_files(root: Path) -> list[Path]:
    files: list[Path] = []
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fn in sorted(filenames):
            p = Path(dirpath) / fn
            if p.suffix.lower() in TEXT_EXTS or p.name in ("engcalc", "LICENSE"):
                files.append(p)
    return files


def check_privacy(root: Path) -> list[str]:
    hits: list[str] = []
    for p in iter_repo_text_files(root):
        rel = p.relative_to(root).as_posix()
        text = p.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, pat in PRIVACY_PATTERNS:
                if pat.search(line):
                    hits.append(f"{rel}:{lineno}: {label}: {line.strip()[:120]}")
    return hits


def check_unverified_numeric(paths: list[Path]) -> list[str]:
    problems: list[str] = []
    for p in paths:
        text = p.read_text(encoding="utf-8", errors="replace")
        for lineno, line in enumerate(text.splitlines(), 1):
            for sent in re.split(r"(?<=[.!?])\s+", line):
                if UNVERIFIED_RE.search(sent) and NUM_RE.search(sent):
                    problems.append(f"{p.name}:{lineno}: unverified numeric claim: {sent.strip()[:160]}")
    return problems


def check_ontology(root: Path) -> tuple[list[str], dict]:
    errors: list[str] = []
    onto_path = root / "ontology.json"
    if not onto_path.exists():
        return ["ontology.json missing"], {}
    try:
        data = json.loads(onto_path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"ontology.json JSON parse error: {exc}"], {}

    for key in ("schema_version", "title", "updated", "authority", "relation_types", "stages", "counts", "nodes", "edges"):
        if key not in data:
            errors.append(f"ontology.json missing top-level key: {key}")
    if errors:
        return errors, {}

    nodes = data["nodes"]
    edges = data["edges"]
    rel_types = set(data["relation_types"].keys())
    stage_ids = {s["id"] for s in data["stages"]}

    node_ids: set[str] = set()
    for n in nodes:
        nid = n.get("id")
        if not nid:
            errors.append(f"node missing id: {n}")
            continue
        if nid in node_ids:
            errors.append(f"duplicate node id: {nid}")
        node_ids.add(nid)
        if n.get("stage") not in stage_ids:
            errors.append(f"node {nid} invalid stage: {n.get('stage')}")
        has_chapter_dirs = (root / "hardware").is_dir() and (root / "systems-and-ai").is_dir()
        for ch in n.get("chapters", []):
            ch_path, _, ch_frag = ch.partition("#")
            if not has_chapter_dirs and ch_path.startswith(("hardware/", "systems-and-ai/")):
                continue
            dest = root / ch_path
            if not dest.exists():
                errors.append(f"node {nid} missing chapter path: {ch}")
            elif ch_frag and dest.is_file() and dest.suffix == ".md" and ch_frag not in md_headings(dest):
                errors.append(f"node {nid} bad chapter anchor: {ch}")
        for pb in n.get("playbooks", []):
            pb_path, _, pb_frag = pb.partition("#")
            dest = root / pb_path
            if not dest.exists():
                errors.append(f"node {nid} missing playbook path: {pb}")
            elif pb_frag and dest.is_file() and dest.suffix == ".md" and pb_frag not in md_headings(dest):
                errors.append(f"node {nid} bad playbook anchor: {pb}")
        if "evidence" in n and n["evidence"] not in VALID_EVIDENCE_TIERS:
            errors.append(f"node {nid} invalid evidence tier: {n['evidence']}")
        if "failure" in n:
            fb = n["failure"]
            for req in ("symptom", "root_cause", "fix", "self_check"):
                if req not in fb or not fb[req]:
                    errors.append(f"node {nid} failure block missing {req}")
            sc = fb.get("self_check", {})
            if isinstance(sc, dict):
                if sc.get("method") not in VALID_SELF_CHECK_METHODS:
                    errors.append(f"node {nid} failure.self_check invalid method: {sc.get('method')}")
                for req in ("recipe", "pass_when"):
                    if not sc.get(req):
                        errors.append(f"node {nid} failure.self_check missing {req}")
            else:
                errors.append(f"node {nid} failure.self_check must be an object")

    for i, e in enumerate(edges):
        for end in ("from", "to"):
            if e.get(end) not in node_ids:
                errors.append(f"edge[{i}] dangling {end}: {e.get(end)}")
        if e.get("rel") not in rel_types:
            errors.append(f"edge[{i}] unknown rel: {e.get('rel')}")

    counts = data["counts"]
    if counts.get("nodes") != len(nodes):
        errors.append(f"counts.nodes={counts.get('nodes')} != actual {len(nodes)}")
    if counts.get("edges") != len(edges):
        errors.append(f"counts.edges={counts.get('edges')} != actual {len(edges)}")
    rel_c = Counter(e["rel"] for e in edges)
    for k, v in counts.get("by_relation", {}).items():
        if rel_c[k] != v:
            errors.append(f"counts.by_relation[{k}]={v} != actual {rel_c[k]}")
    stage_c = Counter(str(n["stage"]) for n in nodes)
    for k, v in counts.get("by_stage", {}).items():
        if stage_c[k] != v:
            errors.append(f"counts.by_stage[{k}]={v} != actual {stage_c[k]}")

    onto_md = root / "ONTOLOGY.md"
    if onto_md.exists():
        md_text = onto_md.read_text(encoding="utf-8", errors="replace")
        expected = f"**{len(nodes)} nodes**, **{len(edges)} typed edges**"
        if expected not in md_text:
            errors.append(f"ONTOLOGY.md header does not match '{expected}'")

    return errors, {"nodes": len(nodes), "edges": len(edges)}


def check_links(root: Path) -> tuple[int, list[str]]:
    broken: list[str] = []
    total = 0
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fn in sorted(filenames):
            if not fn.endswith(".md"):
                continue
            src = Path(dirpath) / fn
            in_code = False
            for lineno, line in enumerate(src.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if line.strip().startswith("```"):
                    in_code = not in_code
                    continue
                if in_code:
                    continue
                for m in LINK_RE.finditer(line):
                    target = (m.group(2) or m.group(4) or "").strip()
                    if not target:
                        continue
                    target = target.split()[0]
                    if target.startswith(("http://", "https://", "mailto:", "<!--")):
                        continue
                    total += 1
                    path_part, _, frag = target.partition("#")
                    path_part = urllib.parse.unquote(path_part)
                    dest = src if path_part == "" else (src.parent / path_part).resolve()
                    if not dest.exists():
                        broken.append(f"{src.relative_to(root)}:{lineno}: missing {target}")
                        continue
                    if frag and dest.is_file() and dest.suffix == ".md":
                        if frag not in md_headings(dest):
                            broken.append(f"{src.relative_to(root)}:{lineno}: bad anchor {target}")
    return total, broken


def resolve_engcalc_python(root: Path) -> tuple[str | None, str | None]:
    candidates: list[tuple[str, str | None]] = []
    env_venv = os.environ.get("ENGCALC_VENV")
    if env_venv:
        candidates.append((str(Path(env_venv) / "bin" / "python"), env_venv))
    local_venv = root / "tools" / "venv"
    if (local_venv / "bin" / "python").exists():
        candidates.append((str(local_venv / "bin" / "python"), str(local_venv)))
    candidates.append((sys.executable, None))
    for py, venv_dir in candidates:
        if not Path(py).exists():
            continue
        p = subprocess.run([py, "-c", "import pint, sympy, numpy, scipy"], capture_output=True, text=True)
        if p.returncode == 0:
            return py, venv_dir
    return None, None


def resolve_cad_python() -> str | None:
    candidates = [os.environ.get("CAD_PYTHON"), sys.executable]
    for py in candidates:
        if py and Path(py).exists():
            p = subprocess.run([py, "-c", "import cadquery"], capture_output=True, text=True)
            if p.returncode == 0:
                return py
    return None


def resolve_ccx() -> str | None:
    env_ccx = os.environ.get("CCX_BIN") or os.environ.get("CCX")
    if env_ccx and Path(env_ccx).exists():
        return env_ccx
    return shutil.which("ccx")


def run_preflight(root: Path, allow_skip_heavy: bool) -> tuple[list[str], dict[str, str | None]]:
    errors: list[str] = []
    env_info: dict[str, str | None] = {}

    qalc = shutil.which("qalc")
    if not qalc:
        errors.append("PREFLIGHT FAIL: 'qalc' (Qalculate!) not found on PATH. Fix: sudo apt-get update && sudo apt-get install -y qalc")
    else:
        env_info["qalc"] = qalc

    eng_py, eng_venv = resolve_engcalc_python(root)
    if not eng_py:
        errors.append("PREFLIGHT FAIL: Python with pint, sympy, numpy, scipy not found. Fix: pip install pint sympy numpy scipy uncertainties mpmath (or set ENGCALC_VENV)")
    else:
        env_info["eng_py"] = eng_py
        env_info["eng_venv"] = eng_venv

    cad_py = resolve_cad_python()
    env_info["cad_py"] = cad_py
    if not cad_py and not allow_skip_heavy:
        errors.append("PREFLIGHT FAIL: CadQuery Python not found. Fix: set CAD_PYTHON=/path/to/cadquery/bin/python or install cadquery (or pass --allow-skip-heavy in CI)")

    ccx = resolve_ccx()
    env_info["ccx"] = ccx
    if not ccx and not allow_skip_heavy:
        errors.append("PREFLIGHT FAIL: CalculiX 'ccx' not found. Fix: set CCX_BIN=/path/to/ccx or apt install calculix-ccx (or pass --allow-skip-heavy in CI)")

    return errors, env_info


def run_smoke_tests(root: Path, env_info: dict[str, str | None], allow_skip_heavy: bool) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    notes: list[str] = []
    env = os.environ.copy()
    if env_info.get("eng_venv"):
        env["ENGCALC_VENV"] = str(env_info["eng_venv"])
    eng_py = str(env_info["eng_py"])

    # 1. engcalc 30/30
    p = subprocess.run([eng_py, str(root / "tools" / "test_engcalc.py")], env=env, capture_output=True, text=True)
    if p.returncode != 0 or "30 passed, 0 failed" not in p.stdout:
        errors.append(f"engcalc smoke failed (exit {p.returncode}): {(p.stdout + p.stderr).strip()[-300:]}")
    else:
        notes.append("PASS engcalc (30 passed, 0 failed)")

    # 2. overview_estimate_check.py
    p = subprocess.run([eng_py, str(root / "tools" / "virtual-lab" / "overview_estimate_check.py")], env=env, capture_output=True, text=True)
    out = p.stdout
    ok_overview = (
        p.returncode == 0
        and "SURVIVES 2*pi*sqrt(l/g)" in out
        and out.count("REJECT ") == 3
        and out.count("SURVIVES ") == 1
    )
    if not ok_overview:
        errors.append(f"overview_estimate_check failed: {(out + p.stderr).strip()[-300:]}")
    else:
        notes.append("PASS overview_estimate_check (3 rejected, 1 survives)")

    # 3. doe_lhs.py in scratch temp dir
    with tempfile.TemporaryDirectory(prefix="eng-verify-") as tmp:
        p = subprocess.run([eng_py, str(root / "tools" / "virtual-lab" / "doe_lhs.py")], cwd=tmp, env=env, capture_output=True, text=True)
        if p.returncode != 0 or not (Path(tmp) / "doe_lhs.csv").exists():
            errors.append(f"doe_lhs failed: {(p.stdout + p.stderr).strip()[-300:]}")
        else:
            notes.append("PASS doe_lhs")

        # 4. Hardware CI (CadQuery)
        cad_py = env_info.get("cad_py")
        if cad_py:
            hw_script = root / "tools" / "virtual-lab" / "hardware-ci" / "verify_hardware.py"
            p = subprocess.run([cad_py, str(hw_script)], env=env, capture_output=True, text=True)
            if p.returncode != 0 or "HARDWARE_CI PASS" not in p.stdout:
                errors.append(f"verify_hardware failed: {(p.stdout + p.stderr).strip()[-300:]}")
            else:
                notes.append("PASS verify_hardware (HARDWARE_CI PASS)")

            p = subprocess.run([cad_py, str(root / "tools" / "virtual-lab" / "doe_cad_factorial.py")], cwd=tmp, env=env, capture_output=True, text=True)
            if p.returncode != 0 or not (Path(tmp) / "doe_cad_factorial.csv").exists():
                errors.append(f"doe_cad_factorial failed: {(p.stdout + p.stderr).strip()[-300:]}")
            else:
                notes.append("PASS doe_cad_factorial")
        elif allow_skip_heavy:
            notes.append("SKIP [heavy] verify_hardware & doe_cad_factorial (CadQuery not installed)")

        # 5. CalculiX sweep
        ccx = env_info.get("ccx")
        if ccx:
            ccx_env = env.copy()
            ccx_env["CCX_BIN"] = ccx
            p = subprocess.run([eng_py, str(root / "tools" / "virtual-lab" / "doe_ccx_sweep.py")], cwd=tmp, env=ccx_env, capture_output=True, text=True)
            if p.returncode != 0 or not (Path(tmp) / "doe_ccx_sweep.csv").exists() or "exit_nonzero 0" not in p.stdout:
                errors.append(f"doe_ccx_sweep failed: {(p.stdout + p.stderr).strip()[-300:]}")
            else:
                notes.append("PASS doe_ccx_sweep (8/8 cases exit 0)")
        elif allow_skip_heavy:
            notes.append("SKIP [heavy] doe_ccx_sweep (CalculiX ccx not installed)")

    return errors, notes


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Verify engineering repository gates.")
    ap.add_argument("--root", type=Path, default=REPO_ROOT, help="Repository root to verify")
    ap.add_argument("--allow-skip-heavy", action="store_true", help="Emit explicit SKIP for CadQuery/ccx if absent (for CI)")
    ap.add_argument("--skip-privacy", action="store_true", help="Skip privacy/local-path scan (internal textbook mirror only)")
    ap.add_argument("--check-staged", nargs="+", type=Path, help="Run privacy + unverified-numeric-claim check on staged files and exit")
    args = ap.parse_args(argv)

    if args.check_staged:
        errs = check_unverified_numeric(args.check_staged)
        for p in args.check_staged:
            text = p.read_text(encoding="utf-8", errors="replace")
            for lineno, line in enumerate(text.splitlines(), 1):
                for label, pat in PRIVACY_PATTERNS:
                    if pat.search(line):
                        errs.append(f"{p.name}:{lineno}: {label}: {line.strip()[:120]}")
        for e in errs:
            print("FAIL", e)
        print(f"staged_check: {len(args.check_staged)} file(s), {len(errs)} issue(s)")
        return 1 if errs else 0

    root = args.root.resolve()
    all_errors: list[str] = []

    pre_errs, env_info = run_preflight(root, allow_skip_heavy=args.allow_skip_heavy)
    if pre_errs:
        for e in pre_errs:
            print(e)
        return 1
    print(f"PASS preflight (qalc={env_info['qalc']}, eng_py={env_info['eng_py']}, cad_py={env_info['cad_py'] or 'SKIP'}, ccx={env_info['ccx'] or 'SKIP'})")

    if args.skip_privacy:
        print("SKIP privacy scan (--skip-privacy)")
    else:
        priv_hits = check_privacy(root)
        if priv_hits:
            all_errors.extend(f"PRIVACY: {h}" for h in priv_hits)
        else:
            print("PASS privacy scan (0 hits)")

    onto_errs, counts = check_ontology(root)
    if onto_errs:
        all_errors.extend(f"ONTOLOGY: {e}" for e in onto_errs)
    else:
        print(f"PASS ontology ({counts['nodes']} nodes, {counts['edges']} edges)")

    total_links, broken_links = check_links(root)
    if broken_links:
        all_errors.extend(f"LINK: {b}" for b in broken_links)
    else:
        print(f"PASS relative links ({total_links}/{total_links} valid, 0 broken)")

    smoke_errs, smoke_notes = run_smoke_tests(root, env_info, allow_skip_heavy=args.allow_skip_heavy)
    for note in smoke_notes:
        print(note)
    all_errors.extend(f"SMOKE: {e}" for e in smoke_errs)

    if all_errors:
        print("\nFAILURES:")
        for e in all_errors:
            print("  -", e)
        return 1

    print("\nALL CHECKS PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
