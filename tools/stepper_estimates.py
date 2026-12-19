#!/usr/bin/env python3
"""Back-of-envelope numbers for a stepper motor on a belt drive. Uses numpy-free Python only.

ESTIMATES, not measurements. They show how current, supply voltage, inductance and
microstepping trade against torque, heat and step rate, so that the tests can be
aimed. Every assumption is printed. Change an input with the options below.

Examples
  python3 tools/stepper_estimates.py                      # Kraken V3 (LDO-42STH48-2504AH), 20T and 22T pulleys
  python3 tools/stepper_estimates.py --preset 2804 --j 7e-6
      (the 2804 preset takes resistance and inductance from a community database and has no rotor inertia:
       measure or read them from LDO's datasheet and pass --r --l --j)
"""
import argparse
import math

KG_CM_TO_NM = 0.0980665

PRESETS = {
    # LDO product page for the 2504AH (see printers/red/components/kraken-v3-motors.md)
    "2504": dict(name="LDO-42STH48-2504AH (Kraken V3 base)", i_rated=2.5, t_hold_nm=5.5 * KG_CM_TO_NM,
                 r=1.2, l=1.5e-3, j=8.45e-6),
    # Retailer listing: 2.8 A, 4.2 kg-cm. Resistance and inductance (0.7 ohm, 0.6 mH) come from the community
    # klipper_tmc_autotune motor database, not from LDO: measure them. Rotor inertia is unknown (None).
    "2804": dict(name="LDO-42STH48-2804AH", i_rated=2.8, t_hold_nm=4.2 * KG_CM_TO_NM,
                 r=0.7, l=0.6e-3, j=None),
}

ROTOR_TEETH = 50  # 200 full steps per revolution / 4 = 50 electrical cycles per revolution


def pulley(teeth, pitch=2.0):
    circumference = teeth * pitch
    return circumference, circumference / (2 * math.pi)  # mm per revolution, radius in mm


def report(m, supply_v, teeth_list, mass_kg, usable, v_factor):
    kt = m["t_hold_nm"] / (math.sqrt(2) * m["i_rated"])   # N.m per A (peak, per phase)
    print(f"Motor: {m['name']}")
    print(f"  rated {m['i_rated']} A, holding torque {m['t_hold_nm']:.3f} N.m, "
          f"R={m['r']} ohm, L={m['l']} H, J={m['j']} kg.m2")
    print(f"  torque constant from holding torque (assumes sine drive, rated current is RMS-equivalent): "
          f"{kt:.4f} N.m per A peak")
    print(f"  Assumed: moving mass {mass_kg} kg (planning figure), {usable:.0%} of torque usable without losing steps, "
          f"phase voltage available = {v_factor:.0%} of the supply")
    print()

    print("Electrical period (the length of belt per magnetic cycle, where VFA from the motor repeats)")
    for t in teeth_list:
        circ, _ = pulley(t)
        print(f"  {t}T GT2: {circ:.0f} mm per revolution, {circ/200:.3f} mm per full step, "
              f"{circ/50:.2f} mm per electrical cycle")
    print("  Hum range quoted by the TMC5160 datasheet for too little chopper hysteresis: 100 to 400 full steps per second")
    for t in teeth_list:
        circ, _ = pulley(t)
        print(f"    on {t}T that is {100*circ/200:.0f} to {400*circ/200:.0f} mm/s of belt speed")
    print()

    if m["r"] is None or m["l"] is None:
        print("Resistance and inductance are unknown for this motor, so heat, voltage and acceleration")
        print("estimates are skipped. Pass --r and --l.")
        return
    if m["j"] is None:
        m["j"] = PRESETS["2504"]["j"]
        print(f"Rotor inertia is unknown for this motor: the 2504's {m['j']:.2e} kg.m2 is used as a placeholder. Pass --j.")
        print()

    print("Torque and copper heat against run current (sine drive, two phases, RMS current)")
    print("  current  torque   %rated  copper loss at R   at R+20%")
    for i in (1.0, 1.4, 1.8, 2.2, m["i_rated"]):
        torque = kt * math.sqrt(2) * i
        p = 2 * i * i * m["r"]
        print(f"  {i:4.2f} A  {torque:5.3f} N.m  {i/m['i_rated']:5.0%}   {p:5.1f} W            {p*1.2:5.1f} W")
    print("  Torque goes with current, heat goes with its square: 10% more torque costs about 21% more copper heat.")
    print()

    v_avail = v_factor * supply_v
    print(f"Voltage needed per phase at the belt speed (peak volts), to hold the current; the supply gives about {v_avail:.0f} V peak")
    for t in teeth_list:
        circ, r_mm = pulley(t)
        print(f"  {t}T pulley")
        print("    belt speed   " + "   ".join(f"{i:.1f} A RMS" for i in (1.4, 2.0, m["i_rated"])))
        for v_belt in (100, 250, 500, 750, 1000, 1250):
            rev_s = v_belt / circ
            w_m = 2 * math.pi * rev_s
            w_e = ROTOR_TEETH * w_m
            cells = []
            for i in (1.4, 2.0, m["i_rated"]):
                ipk = math.sqrt(2) * i
                e = kt * w_m
                vpk = math.hypot(e + m["r"] * ipk, w_e * m["l"] * ipk)
                flag = " " if vpk <= v_avail else "!"
                cells.append(f"{vpk:6.1f} V{flag}")
            print(f"    {v_belt:5d} mm/s   " + "   ".join(cells))
        print("    ('!' means the supply cannot hold that current at that speed)")
    print()

    print("Speed where the supply stops holding the current (belt speed, mm/s)")
    for t in teeth_list:
        circ, _ = pulley(t)
        row = [f"  {t}T:"]
        for volts in (24, 48):
            va = v_factor * volts
            for i in (1.4, m["i_rated"]):
                ipk = math.sqrt(2) * i
                lo, hi = 0.0, 5000.0
                for _ in range(60):
                    mid = (lo + hi) / 2
                    w_m = 2 * math.pi * mid / circ
                    vpk = math.hypot(kt * w_m + m["r"] * ipk, ROTOR_TEETH * w_m * m["l"] * ipk)
                    lo, hi = (mid, hi) if vpk <= va else (lo, mid)
                row.append(f"{volts} V at {i:.1f} A: {lo:5.0f}")
        print("   ".join(row))
    print()

    print("Acceleration the motor can give a CoreXY toolhead through four motors (low speed, torque limited)")
    print("  a = usable x torque / (mass x radius / 4 + rotor inertia / radius)")
    for t in teeth_list:
        _, r_mm = pulley(t)
        r_m = r_mm / 1000
        load_term = mass_kg * r_m / 4
        rotor_term = m["j"] / r_m
        for i in (1.4, 2.0, m["i_rated"]):
            torque = kt * math.sqrt(2) * i
            a = usable * torque / (load_term + rotor_term)
            print(f"  {t}T, {i:.1f} A: {a*1000:8.0f} mm/s2   (rotor inertia is {rotor_term/(load_term+rotor_term):.0%} of the load)")
    print()


def step_rates(teeth_list, toolhead_speed):
    print(f"Step rate per motor at {toolhead_speed} mm/s toolhead speed (worst case is a diagonal move: belt speed = 1.414 x toolhead speed)")
    print("  microsteps   " + "   ".join(f"{t}T" for t in teeth_list))
    for micro in (16, 32, 64, 128, 256):
        cells = []
        for t in teeth_list:
            circ, _ = pulley(t)
            mm_per_ustep = circ / (200 * micro)
            cells.append(f"{1.414 * toolhead_speed / mm_per_ustep:9.0f}")
        print(f"  {micro:6d}      " + "   ".join(cells) + "  steps/s")
    print("  Compare with the MCU's step rate. Klipper's benchmark page gives timer ticks, not steps per second,")
    print("  so the safe rate for a given board has to be found by running it and watching for 'Timer too close'.")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--preset", choices=sorted(PRESETS), default="2504")
    ap.add_argument("--r", type=float, help="phase resistance, ohm")
    ap.add_argument("--l", type=float, help="phase inductance, henry")
    ap.add_argument("--j", type=float, help="rotor inertia, kg.m2")
    ap.add_argument("--supply", type=float, default=48.0, help="motor supply, volts")
    ap.add_argument("--teeth", type=int, nargs="+", default=[20, 22], help="pulley tooth counts")
    ap.add_argument("--mass", type=float, default=0.95, help="moving mass, kg (planning figure)")
    ap.add_argument("--usable", type=float, default=0.67, help="fraction of torque usable without losing steps")
    ap.add_argument("--vfactor", type=float, default=0.85, help="fraction of supply voltage the chopper can use")
    ap.add_argument("--speed", type=float, default=750.0, help="toolhead speed for the step-rate table, mm/s")
    a = ap.parse_args()

    m = dict(PRESETS[a.preset])
    for key in ("r", "l", "j"):
        if getattr(a, key) is not None:
            m[key] = getattr(a, key)
    report(m, a.supply, a.teeth, a.mass, a.usable, a.vfactor)
    step_rates(a.teeth, a.speed)


if __name__ == "__main__":
    main()
