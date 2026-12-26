"""Three-check sanity pattern: units, limiting case, independent size estimate.

Illustrative example: candidate formulas for the period of a simple pendulum.
Not a product result. Run with:
  ./tools/engcalc --py tools/virtual-lab/overview_estimate_check.py
"""
import math
import pint
import sympy as sp

ureg = pint.UnitRegistry()
L = 1.0 * ureg.meter
g = 9.80665 * ureg.meter / ureg.second**2

# Reference: the accepted small-angle period, used only as the known size anchor.
reference = (2 * math.pi * (L / g) ** 0.5).to("s")

candidates = {
    "2*pi*sqrt(g/l)": 2 * math.pi * (g / L) ** 0.5,
    "2*pi*sqrt(l/g)*cos(theta0)": 2 * math.pi * (L / g) ** 0.5 * math.cos(math.pi / 2),
    "2*pi^3*sqrt(l/g)": 2 * math.pi**3 * (L / g) ** 0.5,
    "2*pi*sqrt(l/g)": 2 * math.pi * (L / g) ** 0.5,
}

# Limiting-case check uses SymPy on the angle-dependent candidate.
theta0 = sp.symbols("theta_0", real=True)
limit_cos = sp.limit(2 * sp.pi * sp.sqrt(sp.Symbol("l") / sp.Symbol("g")) * sp.cos(theta0), theta0, sp.pi / 2)

RATIO_LIMIT = 3.0  # default disagreement tolerance, set before comparing

for name, value in candidates.items():
    # 1. Units: a period must be a time.
    try:
        seconds = value.to("s")
        units_ok = True
    except pint.DimensionalityError:
        seconds = None
        units_ok = False
    # 2. Limiting case: only the cos candidate depends on theta0.
    if "cos" in name:
        limit_ok = limit_cos != 0
        limit_note = f"T(theta0=90deg) -> {limit_cos}"
    else:
        limit_ok = True
        limit_note = "no angle term"
    # 3. Independent size estimate: compare with the ~2 s reference for 1 m.
    if units_ok:
        ratio = float(seconds / reference)
        size_ok = (1 / RATIO_LIMIT) <= ratio <= RATIO_LIMIT and float(seconds.magnitude) > 0
        size_note = f"{seconds.magnitude:.4f} s, ratio {ratio:.3f}"
    else:
        size_ok = False
        size_note = f"{value:~P} is not a time"
    verdict = "SURVIVES" if (units_ok and limit_ok and size_ok) else "REJECT"
    print(f"{verdict} {name} | units {'ok' if units_ok else 'FAIL'} | limit {'ok' if limit_ok else 'FAIL'} ({limit_note}) | size {'ok' if size_ok else 'FAIL'} ({size_note})")
