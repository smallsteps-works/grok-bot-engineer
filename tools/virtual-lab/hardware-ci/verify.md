# verify.md

One command (run inside your CadQuery Python environment):

```bash
python3 verify_hardware.py
```

Expected: every line `PASS`, last line `HARDWARE_CI PASS`, exit `0`.
A regression prints `FAIL` and exits `1`. Do not edit `limits.json` to make a failing design pass.

A `PASS` checks the nominal limits only. It does not report the margin to failure; record the test-to-failure result separately ([VIRTUAL-LAB-AND-EXECUTION.md, Step 5](../../../VIRTUAL-LAB-AND-EXECUTION.md#step-5--test-to-failure-and-margin-discovery)).
Before trusting a `PASS` at a phase gate, check the headline numbers against an independent estimate (units, limiting case, size).
