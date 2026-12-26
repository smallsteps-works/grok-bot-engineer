# verify.md

One command (run inside your CadQuery Python environment):

```bash
python3 verify_hardware.py
```

Expected: every line `PASS`, last line `HARDWARE_CI PASS`, exit `0`.
A regression prints `FAIL` and exits `1`. Do not edit `limits.json` to make a failing design pass.
