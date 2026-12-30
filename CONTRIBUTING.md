# Contributing

Thank you for helping improve `grok-bot-engineer`. Please keep personal names, private project names, internal bot names, local filesystem paths, and secrets out of every contribution.

## Pull-request workflow

Changes land on `main` through pull requests rather than direct pushes:

1. Create a working branch named `<topic>-work` from the latest `main`.
2. Make your edits and run the local verification gate and planted-fault tests:
   ```bash
   python3 scripts/test_verify_repo.py
   python3 scripts/verify_repo.py
   ```
   For staged notes or drafts containing numeric claims, also run:
   ```bash
   python3 scripts/verify_repo.py --check-staged <files...>
   ```
3. Commit, push your branch, and open a pull request. Fill in the PR checklist.
4. Wait for the required `verify` CI check to pass. Fix failures on the same branch.
5. Squash-merge once `verify` is green and delete the working branch.

## Checks must be seen to fail

A check you have never seen fail proves nothing. Whenever you add or modify a verification check, add a planted-fault test in `scripts/test_verify_repo.py` (or the relevant test file) proving the check catches a deliberate fault.

## Trust but verify (`consider_but_test`)

Do not discard an engineering idea, tool, or heuristic solely because it lacks official proof or a benchmark yet. Record it in `references/consider-but-test.jsonl` with a concrete test that would prove or refute it, and never report it as verified until tested.
