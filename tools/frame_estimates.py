#!/usr/bin/env python3
"""Back-of-envelope frame numbers for Red. Uses numpy only.

These are estimates from textbook formulas and a small finite-difference plate
solver. They are NOT measurements. Their job is to show which parts of the
frame can matter at the frequencies that input shaping works at, so the
accelerometer tests can be aimed at them. Every input is printed so a reader
can change it.

Run:  python3 tools/frame_estimates.py
"""
import math
import numpy as np

# Inputs. The alloy, temper and wall thickness of the Moduism PG20 profile are
# not known yet (TBC in printers/red/frame.md), so a generic structural
# aluminium is assumed.
E = 69e9        # Young's modulus, Pa
RHO = 2700.0    # density, kg/m3
NU = 0.33       # Poisson's ratio
SPAN = 0.470    # member length between uprights, m

# Section data from the Moduism table quoted in printers/red/frame.md:
# second moment of area about the bending axis (m4) and mass per metre (kg/m).
SECTIONS = {
    "2020": (0.8e-8, 0.5),
    "2040 (major axis)": (5.1e-8, 0.9),
    "4040": (8.9e-8, 1.3),
}


def member_modes():
    """First bending mode of a 470 mm member, pinned and clamped ends."""
    rows = []
    for name, (inertia, mass_per_m) in SECTIONS.items():
        k = math.sqrt(E * inertia / mass_per_m)
        pinned = (math.pi / (2 * SPAN ** 2)) * k
        clamped = (22.373 / (2 * math.pi * SPAN ** 2)) * k
        rows.append((name, pinned, clamped))
    return rows


def plate_first_mode(a, b, h, edges, n=30):
    """First natural frequency (Hz) of a flat rectangular plate, a x b x h metres.

    edges: 'ss' simply supported (pinned) on all edges, or 'cl' clamped.
    Finite differences on the biharmonic equation, n x n interior points.
    """
    d_stiff = E * h ** 3 / (12 * (1 - NU ** 2))
    mass_area = RHO * h
    dx, dy = a / (n + 1), b / (n + 1)
    ghost = -1.0 if edges == "ss" else 1.0   # mirror rule for the ghost row

    cx, cy, cxy = 1 / dx ** 4, 1 / dy ** 4, 1 / (dx ** 2 * dy ** 2)
    stencil = {
        (0, 0): 6 * cx + 6 * cy + 8 * cxy,
        (1, 0): -4 * cx - 4 * cxy, (-1, 0): -4 * cx - 4 * cxy,
        (0, 1): -4 * cy - 4 * cxy, (0, -1): -4 * cy - 4 * cxy,
        (2, 0): cx, (-2, 0): cx, (0, 2): cy, (0, -2): cy,
        (1, 1): 2 * cxy, (1, -1): 2 * cxy, (-1, 1): 2 * cxy, (-1, -1): 2 * cxy,
    }

    def lookup(i, j):
        factor = 1.0
        if i < 0:
            i, factor = -i, factor * ghost
        if i > n + 1:
            i, factor = 2 * (n + 1) - i, factor * ghost
        if j < 0:
            j, factor = -j, factor * ghost
        if j > n + 1:
            j, factor = 2 * (n + 1) - j, factor * ghost
        if i in (0, n + 1) or j in (0, n + 1):
            return None, 0.0                 # the plate edge itself: deflection is zero
        return (i - 1) * n + (j - 1), factor

    matrix = np.zeros((n * n, n * n))
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            row = (i - 1) * n + (j - 1)
            for (di, dj), coeff in stencil.items():
                col, factor = lookup(i + di, j + dj)
                if col is not None:
                    matrix[row, col] += coeff * factor
    eig = np.linalg.eigvalsh((matrix + matrix.T) / 2)
    lowest = eig[eig > 0][0]
    return math.sqrt(d_stiff * lowest / mass_area) / (2 * math.pi)


def plate_first_mode_exact_ss(a, b, h):
    d_stiff = E * h ** 3 / (12 * (1 - NU ** 2))
    return (math.pi / 2) * math.sqrt(d_stiff / (RHO * h)) * (1 / a ** 2 + 1 / b ** 2)


def main():
    print("Assumed: E = %.0f GPa, density = %.0f kg/m3, Poisson = %.2f (alloy TBC)" % (E / 1e9, RHO, NU))
    print()
    print("Member bending, %.0f mm span, first mode (Moduism section data in frame.md)" % (SPAN * 1000))
    for name, pinned, clamped in member_modes():
        print("  %-18s pinned %5.0f Hz   clamped %5.0f Hz" % (name, pinned, clamped))

    print()
    print("3 mm aluminium panel, first mode. Real edges sit between pinned and clamped.")
    h = 0.003
    for a, b, label in [(0.550, 0.655, "whole panel 550 x 655"),
                        (0.510, 0.550, "span between floor and top screw lines 510 x 550")]:
        pinned = plate_first_mode(a, b, h, "ss")
        exact = plate_first_mode_exact_ss(a, b, h)
        clamped = plate_first_mode(a, b, h, "cl")
        assert abs(pinned - exact) / exact < 0.02, "solver check against the exact pinned formula failed"
        print("  %-50s pinned %5.1f Hz   clamped %5.1f Hz" % (label, pinned, clamped))

    panel = 0.55 * 0.655 * h * RHO
    base = 0.55 * 0.55 * h * RHO
    print()
    print("Mass: one panel %.2f kg, base sheet %.2f kg, three panels + base %.1f kg, extrusion 10.0 kg (frame.md)"
          % (panel, base, 3 * panel + base))

    print()
    print("Shaper length in time = factor / frequency (Klipper resonance compensation page)")
    for f in (30, 50, 80, 120):
        print("  %3d Hz:  ZV %4.1f ms   MZV %4.1f ms   ZVD/EI %4.1f ms   2HUMP_EI %4.1f ms"
              % (f, 500 / f, 750 / f, 1000 / f, 1500 / f))

    print()
    print("Scaling: frequency goes as sqrt(stiffness / mass).")
    print("  Double the stiffness: x%.2f.  Double the moving mass at the same stiffness: x%.2f."
          % (math.sqrt(2), 1 / math.sqrt(2)))


if __name__ == "__main__":
    main()
