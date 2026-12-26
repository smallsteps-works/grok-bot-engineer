#!/usr/bin/env python3
"""End-to-end verification for engcalc. Exit 0 only if every check passes."""
import math
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.realpath(__file__))
CALC = os.path.join(HERE, "engcalc")
fails = []
passes = 0


def run(args):
    p = subprocess.run([CALC] + args, capture_output=True, text=True)
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def check(name, cond, detail=""):
    global passes
    if cond:
        passes += 1
        print(f"PASS  {name}")
    else:
        fails.append(name)
        print(f"FAIL  {name}  {detail}")


def first_line(out):
    return out.splitlines()[0] if out else ""


def number_of(text):
    tok = text.strip().split()[0]
    return float(tok)


# --- versions ---
code, out, err = run(["--versions"])
check("versions exit 0", code == 0, err)
print(out)

# --- unit-checked expressions ---
cases = [
    ("5 mm + 2 cm", 25.0, "mm"),
    ("24 V * 2 A to W", 48.0, "W"),
    ("5 N * 3 mm to mJ", 15.0, "mJ"),
    ("3 m / 2 s to mm/s", 1500.0, "mm/s"),
    ("1 kg * 9.81 m/s^2 to N", 9.81, "N"),
    ("5 N / 2 mm^2 to MPa", 2.5, "MPa"),
    ("1 inch to mm", 25.4, "mm"),
    ("20 degC to K", 293.15, "K"),
    ("sin(30 deg)", 0.5, None),
    ("sqrt(2)", math.sqrt(2), None),
    ("pi * (5 mm)^2 to mm^2", math.pi * 25.0, "mm"),
]
for expr, expect, unit in cases:
    code, out, err = run(["--expr", expr])
    line = first_line(out)
    ok = code == 0 and abs(number_of(line) - expect) <= 1e-6 * max(1.0, abs(expect))
    if unit:
        ok = ok and unit in line
    ok = ok and "agree" in out
    check(f"expr {expr} -> {line}", ok, f"exit {code} stderr {err} out {out}")

for expr in ["1 m + 1 s", "5 mm + 2 kg", "foo * 3", "20 degC + 5 K"]:
    code, out, err = run(["--expr", expr])
    check(f"expr rejects {expr} (exit {code})", code != 0, f"out {out}")

# --- symbolic ---
code, out, err = run(["--sym", "diff(x**3, x)"])
check("sym diff(x**3, x) = 3*x**2", code == 0 and first_line(out).replace(" ", "") == "3*x**2", out)
code, out, err = run(["--sym", "integrate(x**2, x)"])
check("sym integrate(x**2, x) = x**3/3", code == 0 and first_line(out).replace(" ", "") == "x**3/3", out)
code, out, err = run(["--sym", "x**2 - 4 = 0"])
check("sym solve x**2 - 4 = 0 -> -2, 2", code == 0 and "-2" in out and "2" in out, out)
code, out, err = run(["--sym", "simplify((x**2-1)/(x-1))"])
check("sym simplify (x**2-1)/(x-1) = x + 1", code == 0 and first_line(out).replace(" ", "") == "x+1", out)

# --- rss ---
code, out, err = run(["--rss", "0.10,0.02", "0.05,0.01"])
wc = math.sqrt(0.02**2 + 0.01**2)
check("rss plain worst-case 0.03 and rss sqrt", code == 0 and "worst_case_tol: +/-0.03" in out and f"{wc:.10g}" in out, out)

# --- python mode ---
code, out, err = run(["--py", "import sys, numpy, scipy, sympy, pint, uncertainties, mpmath; print('OK:' + sys.prefix)"])
check("py runs with full engineering stack", code == 0 and out.startswith("OK:"), out + err)

# --- generic thermal & tolerance stack worked checks ---
print("\n--- thermal & mechanical worked checks ---")
# Heated polymer ribbon: rho=1240 kg/m^3, w=10 mm, delta=50 um, v=50 mm/s,
# cp=1800 J/(kg K), dT=160 K, Lf=35 kJ/kg.
code, out, err = run(["--expr", "1240 kg/m^3 * 10 mm * 50 um * 50 mm/s to kg/s"])
mdot = number_of(first_line(out)) if code == 0 else None
print(f"mass flow: {out}")
check("polymer mass flow 3.1e-5 kg/s", code == 0 and mdot is not None and abs(mdot - 3.1e-5) < 1e-10, f"exit {code} {err}")

code, out, err = run(["--expr", "3.1e-5 kg/s * (1800 J/(kg*K) * 160 K + 35 kJ/kg) to W"])
pmelt = number_of(first_line(out)) if code == 0 else None
print(f"melt power: {out}")
expected_p = 3.1e-5 * (1800 * 160 + 35000)
check(f"polymer melt power {expected_p:.6g} W", code == 0 and pmelt is not None and abs(pmelt - expected_p) < 1e-6 and "agree" in out, f"exit {code} {err}")

code, out, err = run(["--expr", "5 mm / 50 mm/s to s"])
tr = number_of(first_line(out)) if code == 0 else None
print(f"residence time: {out}")
check("contact residence time 0.1 s", code == 0 and tr is not None and abs(tr - 0.1) < 1e-12, f"exit {code} {err}")

code, out, err = run(["--expr", "sqrt(4 * 1.0e-7 m^2/s * 0.10 s) to mm"])
depth = number_of(first_line(out)) if code == 0 else None
print(f"thermal penetration: {out}")
expected_depth = math.sqrt(4 * 1.0e-7 * 0.10) * 1000
check(f"thermal penetration depth {expected_depth:.6g} mm", code == 0 and depth is not None and abs(depth - expected_depth) < 1e-6 and "mm" in first_line(out), f"exit {code} {err} line {first_line(out)}")

# Thermal diffusion time constant: tau = delta^2 / alpha
code, out, err = run(["--expr", "(50 um)^2 / (1.0e-7 m^2/s) to s"])
tau = number_of(first_line(out)) if code == 0 else None
print(f"skin thermal time constant: {out}")
expected_tau = (50e-6) ** 2 / 1.0e-7
check(f"skin thermal time constant {expected_tau:.6g} s", code == 0 and tau is not None and abs(tau - expected_tau) < 1e-12 and "agree" in out, f"exit {code} {err}")

# Lumped aluminum block thermal time constant: tau = m*cp/(h*A), m=8 g, cp=900 J/(kg K), h=25 W/(m^2 K), A=20 cm^2
code, out, err = run(["--expr", "8 g * 900 J/(kg*K) / (25 W/(m^2*K) * 20 cm^2) to s"])
tau2 = number_of(first_line(out)) if code == 0 else None
print(f"lumped block thermal time constant: {out}")
expected_tau2 = 0.008 * 900 / (25 * 0.002)
check(f"lumped thermal time constant {expected_tau2:.6g} s", code == 0 and tau2 is not None and abs(tau2 - expected_tau2) < 1e-6 and "agree" in out, f"exit {code} {err}")

# Z-axis assembly tolerance stack: base 0.10 mm, bracket 0.05 mm, plate flatness 0.02 mm, thermal growth 0.03 mm
code, out, err = run(["--rss", "0,0.10mm", "0,0.05mm", "0,0.02mm", "0,0.03mm"])
print(f"Z tolerance stack:\n{out}")
wc = 0.10 + 0.05 + 0.02 + 0.03
rss = math.sqrt(0.10**2 + 0.05**2 + 0.02**2 + 0.03**2)
check(f"Z RSS stack worst-case +/-{wc:.2f} mm, RSS +/-{rss:.6g} mm",
      code == 0 and f"worst_case_tol: +/-{wc:.10g} mm" in out and f"rss_tol: +/-{rss:.10g} mm" in out,
      f"exit {code} {err} {out}")

code, out, err = run(["--rss", "1mm,0.1mm", "1s,0.1s"])
check("rss rejects mixed units", code != 0, out)

print(f"\n{passes} passed, {len(fails)} failed")
if fails:
    print("failed:", "; ".join(fails))
    sys.exit(1)
sys.exit(0)
