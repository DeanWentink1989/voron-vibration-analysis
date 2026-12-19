#!/usr/bin/env python3
"""Time-domain model of a two-phase stepper motor on a spreadCycle-style current chopper.

THIS IS A MODEL, NOT A MEASUREMENT. It shows how supply voltage, motor inductance and the
chopper registers (TOFF, TBL, HSTRT, HEND) shape the current wave, the chopper frequency and
the torque against speed, so that the bench tests can be aimed. Read the assumptions it
prints and the list in printers/red/motor-driver-tuning.md before trusting any number.

What is modelled
  * Two motor phases, each a resistance, an inductance and a back-EMF (no mutual coupling).
  * Torque = Kt x (-iA sin(theta) + iB cos(theta)), back-EMF peak = Kt x mechanical speed.
  * A full H-bridge per phase with ideal switches: +VM, slow decay (0 V), fast decay (-VM).
  * A chopper in the shape the TMC5160 datasheet describes: on until the upper threshold,
    slow decay for TOFF, fast decay until the lower threshold, slow decay for TOFF, on again.
    Blank time TBL stops the comparator from acting at the start of each on phase.
    The hysteresis window starts at HSTRT+HEND units and shrinks by one unit every 16 clocks
    to HEND (the hysteresis decrement).
  * One hysteresis unit is taken as the peak run current divided by 248 (the sine table
    amplitude). The datasheet does not give a unit in amperes, so this is an ASSUMPTION; use
    --unit-scale to test other values.

What is NOT modelled
  * Passive fast decay (TPFD), the comparator's real delay, FET resistance and dead time,
    magnetic saturation, iron loss, mutual inductance, resonance of rotor and load.
  * Anything about the mechanical side: the rotor is driven at a fixed speed.
  * Real Leviathan values that are not published (sense resistor, driver clock): the clock is
    taken as 12 MHz, the figure Klipper uses for the TMC5160.

Examples
  python3 tools/chopper_sim.py calibrate
  python3 tools/chopper_sim.py lowspeed --motor 2804
  python3 tools/chopper_sim.py torque --motor 2504 --plot out_dir
"""
import argparse
import itertools
import math
import os
import sys

import numpy as np

FCLK_DEFAULT = 12.0e6
ROTOR_TEETH = 50
TBL_CLK = (16, 24, 36, 54)
HDEC_CLK = 16
KG_CM = 0.0980665

# Motor data. 2504: LDO product page. 2804: resistance and inductance come from the community
# klipper_tmc_autotune motor database (not LDO's own datasheet): verify by measurement.
MOTORS = {
    "2504": dict(label="LDO-42STH48-2504AH (Kraken V3 base)", r=1.2, l=1.5e-3, i_rated=2.5, t_hold=5.5 * KG_CM),
    "2804": dict(label="LDO-42STH48-2804AH", r=0.7, l=0.6e-3, i_rated=2.8, t_hold=4.2 * KG_CM),
    # Trinamic AN-001 example motor as summarised from the note (0.5 ohm, 0.6 mH); holding torque assumed.
    "an001": dict(label="QSH4218-47-28-040 (AN-001 example)", r=0.5, l=0.6e-3, i_rated=2.8, t_hold=0.4),
}


def kt_of(m):
    """Torque constant, N.m per A of peak phase current, from the holding torque at rated RMS current."""
    return m["t_hold"] / (math.sqrt(2) * m["i_rated"])


def case(motor, vm, i_rms, alpha_deg=0.0, toff=3, tbl=2, hstrt=0, hend=6, r_extra=0.275, unit_scale=1.0):
    """One simulation lane. hstrt/hend are the register values (0..7, 0..15)."""
    m = MOTORS[motor]
    ipk = math.sqrt(2) * i_rms
    h_start_eff = max(hstrt + 1 + hend - 3, 0)   # HSTRT +1, HEND -3 (datasheet offsets)
    h_end_eff = max(hend - 3, 0)
    return dict(
        r=m["r"] + r_extra, r_motor=m["r"], l=m["l"], kt=kt_of(m), vm=vm, ipk=ipk, alpha=math.radians(alpha_deg),
        toff=toff, tbl=tbl, h_start=h_start_eff, h_end=h_end_eff, unit=unit_scale * ipk / 248.0,
    )


def run(cases, fe, n_cycles=2.0, settle=0.25, th0=0.0, fclk=FCLK_DEFAULT, block=1200, keep_series=False):
    """Run all cases at electrical frequency fe (Hz). Returns a dict of arrays, one value per case."""
    keys = ["r", "r_motor", "l", "kt", "vm", "ipk", "alpha", "toff", "tbl", "h_start", "h_end", "unit"]
    a = {k: np.array([c[k] for c in cases], dtype=float) for k in keys}
    n = len(cases)
    dt = 1.0 / fclk
    w_e = 2 * math.pi * fe
    w_m = w_e / ROTOR_TEETH
    toff_clk = (24 + 32 * a["toff"]).astype(np.int64)
    tbl_clk = np.array(TBL_CLK)[a["tbl"].astype(int)].astype(np.int64)
    h_end = a["h_end"].astype(np.int64)
    h_sum = a["h_start"].astype(np.int64)
    r = a["r"][None, :]
    dtl = (dt / a["l"])[None, :]
    nsteps = int((settle + n_cycles) / fe * fclk)
    k_settle = int(settle / fe * fclk)

    # state per phase: 0 on, 1 first slow decay, 2 fast decay, 3 second slow decay
    state = np.zeros((2, n), dtype=np.int8)
    cnt = np.zeros((2, n), dtype=np.int64)
    blank = np.tile(tbl_clk, (2, 1))
    hcnt = np.zeros((2, n), dtype=np.int64)
    i = np.zeros((2, n))
    # start on the reference so the first cycle is not wasted
    th_start = th0
    i[0] = -a["ipk"] * np.sin(th_start + a["alpha"])
    i[1] = a["ipk"] * np.cos(th_start + a["alpha"])

    t_sum = np.zeros(n)
    p_sum = np.zeros(n)
    i2_sum = np.zeros(n)
    on_sum = np.zeros(n)
    starts = np.zeros(n)
    meas = 0
    series_t, series_e = [], []
    blk_t = np.zeros(n)
    blk_e = np.zeros(n)
    blk_n = 0
    rip_max = np.full(n, -1e9)
    rip_min = np.full(n, 1e9)
    vm = a["vm"][None, :]
    kt = a["kt"][None, :]
    ipk = a["ipk"][None, :]
    unit = a["unit"][None, :]
    toff_c = toff_clk[None, :]
    h_end_b = h_end[None, :]
    h_sum_b = h_sum[None, :]
    tbl_b = tbl_clk[None, :]
    alpha = a["alpha"]

    chunk = 4096
    for k0 in range(0, nsteps, chunk):
        ks = np.arange(k0, min(k0 + chunk, nsteps))
        th = th0 + w_e * ks * dt
        s_th, c_th = np.sin(th)[:, None], np.cos(th)[:, None]
        s_ta = np.sin(th[:, None] + alpha[None, :])
        c_ta = np.cos(th[:, None] + alpha[None, :])
        ref = np.stack([-ipk * s_ta, ipk * c_ta], axis=1)            # (steps, 2, n)
        emf = np.stack([-kt * w_m * s_th, kt * w_m * c_th], axis=1)  # (steps, 2, n) after broadcast
        emf = np.broadcast_to(emf, ref.shape)
        sgn = np.where(ref >= 0, 1.0, -1.0)
        aref = np.abs(ref)
        for j, k in enumerate(ks):
            x = sgn[j] * i
            h = np.maximum(h_end_b, h_sum_b - (hcnt >> 4))
            half = 0.5 * unit * h
            hi = aref[j] + half
            lo = aref[j] - half
            on = state == 0
            s1 = state == 1
            fa = state == 2
            s3 = state == 3
            v = sgn[j] * vm * (on.astype(np.float64) - fa.astype(np.float64))
            # transitions use the current at the start of the step
            sw_off = on & (blank <= 0) & (x >= hi)
            cnt -= (s1 | s3)
            end1 = s1 & (cnt <= 0)
            end3 = s3 & (cnt <= 0)
            end_f = fa & (x <= lo)
            go_fast = end1 & (x > lo)
            go_on = end3 | (end1 & ~(x > lo))
            state[sw_off] = 1
            cnt[sw_off | end_f] = np.broadcast_to(toff_c, cnt.shape)[sw_off | end_f]
            state[go_fast] = 2
            state[end_f] = 3
            state[go_on] = 0
            blank -= on
            blank[go_on] = np.broadcast_to(tbl_b, blank.shape)[go_on]
            hcnt += 1
            hcnt[go_on] = 0
            i += dtl * (v - r * i - emf[j])
            if k >= k_settle:
                tq = kt[0] * (-i[0] * s_th[j, 0] + i[1] * c_th[j, 0])
                t_sum += tq
                i2_sum += i[0] ** 2 + i[1] ** 2
                p_sum += a["r_motor"] * (i[0] ** 2 + i[1] ** 2)
                on_sum += on.mean(axis=0)
                starts += go_on.sum(axis=0)
                err = x - aref[j]
                big = aref[j] > 0.6 * ipk
                rip_max = np.maximum(rip_max, np.where(big, err, -1e9).max(axis=0))
                rip_min = np.minimum(rip_min, np.where(big, err, 1e9).min(axis=0))
                meas += 1
                if keep_series:
                    blk_t += tq
                    blk_e += (sgn[j][0] * i[0] - aref[j][0])
                    blk_n += 1
                    if blk_n == block:
                        series_t.append(blk_t / block)
                        series_e.append(blk_e / block)
                        blk_t = np.zeros(n)
                        blk_e = np.zeros(n)
                        blk_n = 0
    t_meas = meas * dt
    out = dict(
        torque=t_sum / meas,
        i_rms=np.sqrt(i2_sum / meas / 2.0),
        p_cu=p_sum / meas,
        f_chop=starts / 2.0 / t_meas,
        on_frac=on_sum / meas,
        ripple_pp=rip_max - rip_min,
    )
    if keep_series:
        out["series_torque"] = np.array(series_t)
        out["series_err"] = np.array(series_e)
    return out


# ---------------------------------------------------------------------------------------------

def cmd_calibrate(args):
    print("Calibration against Trinamic AN-001, eval-board example (summary read from the note):")
    print("  QSH4218 motor 0.5 ohm 0.6 mH, Rsense 0.15 ohm, IRUN 23 of 31 => peak current about 1.63 A")
    print("  note's results: TOFF5/TBL2/HSTRT5/HEND3 -> 27 kHz and about 300 mA ripple;")
    print("                  TOFF2/TBL2 -> about 240 mA; TOFF2/TBL1 -> about 60 kHz and about 200 mA")
    print("  supply voltage and driver clock are NOT given in the note, so both are scanned here.\n")
    ipk = 1.625
    i_rms = ipk / math.sqrt(2)
    rows = []
    for fclk in (12e6, 16e6):
        for vm in (12.0, 24.0, 36.0):
            cs = [case("an001", vm, i_rms, 0, toff, tbl, 5, 3, r_extra=0.25, unit_scale=args.unit_scale)
                  for toff, tbl in ((5, 2), (2, 2), (2, 1))]
            # the reference peaks at th = -alpha: put the sample window on the flat top of phase B
            res = run(cs, fe=50.0, n_cycles=0.03, settle=0.002, th0=-0.2, fclk=fclk)
            rows.append((fclk, vm, res))
    print("  clock   VM    TOFF5/TBL2        TOFF2/TBL2        TOFF2/TBL1")
    print("                 f_chop  ripple    f_chop  ripple    f_chop  ripple")
    for fclk, vm, res in rows:
        cells = "    ".join(f"{res['f_chop'][c]/1e3:5.1f}k  {res['ripple_pp'][c]*1e3:4.0f}mA" for c in range(3))
        print(f"  {fclk/1e6:4.0f}M  {vm:4.0f}V  {cells}")
    print("\n  Read it as a shape check, not a fit: the note gives 27 kHz / 300 mA, then 240 mA, then 60 kHz / 200 mA.")


def cmd_lowspeed(args):
    m = MOTORS[args.motor]
    circ = args.teeth * 2.0
    fe = args.belt_speed / (circ / ROTOR_TEETH)
    print(f"Low-speed current wave: {m['label']}, {args.vm:.0f} V, {args.teeth}T pulley, belt speed {args.belt_speed:.0f} mm/s")
    print(f"  electrical frequency {fe:.0f} Hz; hysteresis unit = peak current / 248 x {args.unit_scale}")
    print("  torque ripple = slow part of the torque wave (chopper ripple averaged out over 100 us), peak to peak / mean\n")
    sweep = []
    for i_rms in args.current:
        for toff, tbl in ((3, 2), (3, 1), (2, 1)):
            for hstrt, hend in ((0, 3), (0, 6), (0, 9), (0, 12), (5, 2)):
                sweep.append((i_rms, toff, tbl, hstrt, hend))
    cs = [case(args.motor, args.vm, i, 0, toff, tbl, hs, he, unit_scale=args.unit_scale) for i, toff, tbl, hs, he in sweep]
    res = run(cs, fe=fe, n_cycles=0.5, settle=0.0, th0=0.0, keep_series=True)
    ser = res["series_torque"]
    print("  I(A)  TOFF TBL HSTRT HEND  eff.hyst   f_chop   ripple p-p   slow torque ripple   copper W")
    for n, (i_rms, toff, tbl, hstrt, hend) in enumerate(sweep):
        s = ser[1:-1, n]
        tr = (s.max() - s.min()) / max(abs(s.mean()), 1e-9) * 100
        eff = hstrt + 1 + hend - 3
        print(f"  {i_rms:3.1f}   {toff}    {tbl}    {hstrt}     {hend:2d}     {eff:3d}    {res['f_chop'][n]/1e3:6.1f}k   "
              f"{res['ripple_pp'][n]*1e3:6.0f} mA        {tr:5.1f} %          {res['p_cu'][n]:5.2f}")


def torque_curves(args):
    m = MOTORS[args.motor]
    circ = args.teeth * 2.0
    speeds = [float(s) for s in args.speeds]
    alphas = list(range(0, 91, 10))
    results = {}
    for v_belt in speeds:
        fe = v_belt / (circ / ROTOR_TEETH)
        cs = []
        index = []
        for vm in args.vm:
            for i_rms in args.current:
                for toff, tbl, hs, he in args.settings:
                    for al in alphas:
                        cs.append(case(args.motor, vm, i_rms, al, toff, tbl, hs, he, unit_scale=args.unit_scale))
                        index.append((vm, i_rms, (toff, tbl, hs, he), al))
        res = run(cs, fe=fe, n_cycles=1.25, settle=0.25)
        best = {}
        for idx, key in enumerate(index):
            vm, i_rms, st, al = key
            kk = (vm, i_rms, st)
            if kk not in best or res["torque"][idx] > best[kk][0]:
                best[kk] = (res["torque"][idx], al, res["i_rms"][idx], res["f_chop"][idx], res["on_frac"][idx])
        results[v_belt] = best
        print(f"  ...{v_belt:.0f} mm/s done", file=sys.stderr)
    return results


def cmd_torque(args):
    m = MOTORS[args.motor]
    kt = kt_of(m)
    results = torque_curves(args)
    circ = args.teeth * 2.0
    print(f"Pull-out torque against belt speed: {m['label']}, {args.teeth}T pulley, simulated")
    print(f"  Kt = {kt:.4f} N.m/A peak, R = {m['r']} ohm, L = {m['l']*1e3:.2f} mH; ideal torque = Kt x peak current")
    print("  pull-out torque = best average torque over a sweep of the current-vector lead angle (0 to 90 degrees)\n")
    keys = sorted({k for r in results.values() for k in r}, key=lambda k: (k[0], k[1], str(k[2])))
    for key in keys:
        vm, i_rms, st = key
        ideal = kt * math.sqrt(2) * i_rms
        print(f"  {vm:.0f} V, {i_rms:.1f} A RMS, TOFF{st[0]} TBL{st[1]} HSTRT{st[2]} HEND{st[3]}   (ideal {ideal:.3f} N.m)")
        print("    belt mm/s   torque N.m   % of ideal   best lead   current A rms   f_chop   chopper on-time")
        for v in sorted(results):
            t, al, irms, fch, onf = results[v][key]
            print(f"    {v:7.0f}     {t:6.3f}      {t/ideal*100:5.1f}       {al:3d} deg      {irms:5.2f}       {fch/1e3:5.1f}k      {onf*100:4.0f} %")
        print()
    if args.plot:
        plot_torque(args, results, kt)
    return results


def cmd_accel(args):
    """Acceleration a CoreXY toolhead can get from the simulated torque curve."""
    m = MOTORS[args.motor]
    kt = kt_of(m)
    jrot = args.j
    results = torque_curves(args)
    circ = args.teeth * 2.0
    r_m = circ / (2 * math.pi) / 1000.0
    load_term = args.mass * r_m / 4.0           # four motors share the toolhead mass
    rotor_term = jrot / r_m
    speeds = sorted(results)
    print(f"Acceleration from the simulated torque curve: {m['label']}, {args.teeth}T pulley")
    print(f"  assumptions: mass {args.mass} kg (planning figure), rotor inertia {jrot:.2e} kg.m2, "
          f"{args.usable:.0%} of pull-out torque usable, belt speed = toolhead speed on an axis move")
    print("  a(v) = usable x torque(v) / (mass x r / 4 + J / r). Time and distance integrate a(v) from rest.\n")
    keys = sorted({k for r in results.values() for k in r}, key=lambda k: (k[0], k[1], str(k[2])))
    targets = args.targets
    head = "  ".join(f"a at {int(v)}" for v in (speeds[0], speeds[len(speeds) // 2], speeds[-1]))
    print(f"  volts amps setting            {head}  (mm/s2)   " + "  ".join(f"to {int(t)} mm/s: s, mm" for t in targets))
    for key in keys:
        vm, i_rms, st = key
        vv = np.array(speeds)
        tt = np.array([results[v][key][0] for v in speeds])
        acc = args.usable * tt / (load_term + rotor_term) * 1000.0   # mm/s2
        grid = np.linspace(0.0, max(targets), 2001)
        a_g = np.interp(grid, vv, acc)
        cells = []
        for t in targets:
            sel = grid <= t
            vg, ag = grid[sel], a_g[sel]
            tsec = np.trapezoid(1.0 / ag, vg)
            dist = np.trapezoid(vg / ag, vg)
            cells.append(f"{tsec:5.3f} s {dist:5.0f} mm")
        mid = acc[len(acc) // 2]
        print(f"  {vm:4.0f}  {i_rms:4.1f}  {str(st):16s} {acc[0]:8.0f}  {mid:8.0f}  {acc[-1]:8.0f}      " + "    ".join(cells))


def plot_torque(args, results, kt):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(args.plot, exist_ok=True)
    fig, ax = plt.subplots(figsize=(7.2, 4.2), dpi=150)
    speeds = sorted(results)
    keys = sorted({k for r in results.values() for k in r}, key=lambda k: (k[0], k[1], str(k[2])))
    for key in keys:
        vm, i_rms, st = key
        ideal = kt * math.sqrt(2) * i_rms
        ys = [results[v][key][0] / ideal * 100 for v in speeds]
        ax.plot(speeds, ys, marker="o", ms=3, lw=1.4, label=f"{vm:.0f} V, {i_rms:.1f} A")
    ax.set_xlabel("belt speed (mm/s)")
    ax.set_ylabel("pull-out torque, % of ideal (Kt x peak current)")
    ax.set_title(f"Simulated torque against speed, {MOTORS[args.motor]['label']}, {args.teeth}T", fontsize=9)
    ax.grid(alpha=0.3)
    ax.legend(fontsize=8)
    ax.set_ylim(0, 105)
    fig.tight_layout()
    path = os.path.join(args.plot, f"torque-speed-{args.motor}-{args.teeth}T.png")
    fig.savefig(path)
    print(f"  wrote {path}")


def parse_settings(text):
    out = []
    for item in text:
        parts = [int(p) for p in item.split(",")]
        if len(parts) != 4:
            raise SystemExit("settings are TOFF,TBL,HSTRT,HEND, for example 3,2,0,6")
        out.append(tuple(parts))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("calibrate", help="shape check against the Trinamic AN-001 eval example")
    p.add_argument("--unit-scale", type=float, default=1.0)
    p.set_defaults(fn=cmd_calibrate)
    p = sub.add_parser("lowspeed", help="current wave and torque ripple at a low belt speed")
    p.add_argument("--motor", choices=sorted(MOTORS), default="2504")
    p.add_argument("--vm", type=float, default=48.0)
    p.add_argument("--teeth", type=int, default=20)
    p.add_argument("--belt-speed", type=float, default=60.0)
    p.add_argument("--current", type=float, nargs="+", default=[1.4, 2.0])
    p.add_argument("--unit-scale", type=float, default=1.0)
    p.set_defaults(fn=cmd_lowspeed)
    p = sub.add_parser("torque", help="pull-out torque against belt speed")
    p.add_argument("--motor", choices=sorted(MOTORS), default="2504")
    p.add_argument("--teeth", type=int, default=20)
    p.add_argument("--vm", type=float, nargs="+", default=[24.0, 48.0])
    p.add_argument("--current", type=float, nargs="+", default=[1.4, 2.0, 2.5])
    p.add_argument("--speeds", type=float, nargs="+", default=[250, 400, 550, 700, 850, 1000, 1200, 1400])
    p.add_argument("--settings", nargs="+", default=["3,2,0,6"], type=str)
    p.add_argument("--unit-scale", type=float, default=1.0)
    p.add_argument("--plot", help="directory for a PNG figure")
    p.set_defaults(fn=cmd_torque)
    p = sub.add_parser("accel", help="acceleration, time and distance from the simulated torque curve")
    p.add_argument("--motor", choices=sorted(MOTORS), default="2504")
    p.add_argument("--teeth", type=int, default=20)
    p.add_argument("--vm", type=float, nargs="+", default=[48.0])
    p.add_argument("--current", type=float, nargs="+", default=[1.4, 2.0, 2.5])
    p.add_argument("--speeds", type=float, nargs="+", default=[250, 550, 850, 1100, 1400])
    p.add_argument("--settings", nargs="+", default=["3,2,0,6"], type=str)
    p.add_argument("--unit-scale", type=float, default=1.0)
    p.add_argument("--mass", type=float, default=0.95, help="moving mass, kg (planning figure)")
    p.add_argument("--usable", type=float, default=0.67, help="fraction of pull-out torque usable")
    p.add_argument("--j", type=float, default=8.45e-6, help="rotor inertia, kg.m2 (2504 value; the 2804's is unknown)")
    p.add_argument("--targets", type=float, nargs="+", default=[500.0, 750.0])
    p.set_defaults(fn=cmd_accel)
    args = ap.parse_args()
    if hasattr(args, "settings"):
        args.settings = parse_settings(args.settings)
    args.fn(args)


if __name__ == "__main__":
    main()
