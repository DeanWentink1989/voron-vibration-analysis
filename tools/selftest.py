#!/usr/bin/env python3
"""Self-test for analyse_resonance.py using synthetic signals with known answers.

Nothing here is measured data. The signals are made in memory (and in a temp
folder for the file-reading paths) from two second-order resonances, so the
expected peak frequencies and widths are known exactly.

    python3 tools/selftest.py
"""
import sys
import tempfile
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
import analyse_resonance as ar  # noqa: E402
import chopper_sim as cs  # noqa: E402

FS = 3200.0
# (frequency Hz, damping ratio, gain). Peak |H| is gain / (2 * zeta): 10 for the first mode and 5 for
# the second, so the 62.5 Hz mode is clearly the main peak.
MODES = [(62.5, 0.05, 1.0), (110.0, 0.03, 0.3)]


def synth_raw(seconds=120.0, seed=1):
    rng = np.random.default_rng(seed)
    n = int(seconds * FS)
    white = rng.standard_normal(n)
    spec = np.fft.rfft(white)
    f = np.fft.rfftfreq(n, 1.0 / FS)
    h = np.zeros_like(f, dtype=complex)
    for fn, z, g in MODES:
        r = f / fn
        h += g / (1 - r**2 + 2j * z * r)
    x = np.fft.irfft(spec * h, n)
    x = x / x.std() * 500.0  # mm/s^2, plausible magnitude
    noise = rng.standard_normal((n, 2)) * 5.0
    return np.arange(n) / FS, np.column_stack([x, noise[:, 0], noise[:, 1]])


def write_raw(path, t, a):
    with open(path, "w") as fh:
        fh.write("#time,accel_x,accel_y,accel_z\n")
        for ti, row in zip(t, a):
            fh.write(f"{ti:.6f},{row[0]:.4f},{row[1]:.4f},{row[2]:.4f}\n")


def check(name, ok, detail=""):
    print(("PASS " if ok else "FAIL ") + name + (f"  ({detail})" if detail else ""))
    return ok


def main():
    ok = True
    t, a = synth_raw()
    with tempfile.TemporaryDirectory() as d:
        raw = Path(d) / "raw_data_x_synthetic.csv"
        write_raw(raw, t, a)
        res = ar.analyse_files([raw], None, 4096, 5, 5.0, 200.0)[0]
        pk = res["peaks"]
        ok &= check("raw file detected", res["curve"]["kind"] == "raw")
        ok &= check("sample rate recovered", abs(res["curve"]["fs"] - FS) < 1.0, f'{res["curve"]["fs"]:.1f} Hz')
        found = [p["freq_hz"] for p in pk]
        for fn, z, _ in MODES:
            near = min(found, key=lambda f: abs(f - fn)) if found else None
            ok &= check(f"peak near {fn} Hz found within 1 Hz", near is not None and abs(near - fn) < 1.0, f"found {near:.2f} Hz" if near else "none")
        main_pk = pk[0]
        ok &= check("only the two real modes are reported, no shoulder bumps", len(pk) == 2, f"{len(pk)} peaks: " + ", ".join(f"{q['freq_hz']:.1f}" for q in pk))
        ok &= check("main peak is the 62.5 Hz mode", abs(main_pk["freq_hz"] - 62.5) < 1.0, f'{main_pk["freq_hz"]:.2f} Hz')
        # half-power width of |H|^2 for a lightly damped mode is about 2*zeta*fn
        expect = 2 * MODES[0][1] * MODES[0][0]
        ok &= check("FWHM of main peak within 35% of 2*zeta*fn", abs(main_pk["fwhm_hz"] - expect) < 0.35 * expect, f'{main_pk["fwhm_hz"]:.2f} Hz vs {expect:.2f} Hz')
        second = min(pk, key=lambda p: abs(p["freq_hz"] - 110.0))
        ok &= check("second mode is ranked below the main mode", second["psd"] < main_pk["psd"] and second["rank"] > main_pk["rank"])
        ok &= check("peak heights keep the right ratio (power 4:1, within 40%)", abs(main_pk["psd"] / second["psd"] - 4.0) < 1.6, f'{main_pk["psd"] / second["psd"]:.2f}')

        # processed file path: write the PSD in Klipper's resonances format
        f = res["curve"]["freq"]
        p = res["curve"]["psd"]
        proc = Path(d) / "resonances_x_synthetic.csv"
        with open(proc, "w") as fh:
            fh.write("freq,psd_x,psd_y,psd_z,psd_xyz\n")
            for fi, pi in zip(f, p):
                fh.write(f"{fi:.4f},{pi:.6g},0,0,{pi:.6g}\n")
        res2 = ar.analyse_files([proc], None, 4096, 5, 5.0, 200.0)[0]
        ok &= check("processed file detected", res2["curve"]["kind"] == "processed")
        ok &= check("processed and raw give the same main peak", abs(res2["peaks"][0]["freq_hz"] - main_pk["freq_hz"]) < 0.05)

        # a shifted copy must be reported as shifted by the right amount
        shifted = Path(d) / "resonances_x_shifted.csv"
        with open(shifted, "w") as fh:
            fh.write("freq,psd_x,psd_y,psd_z,psd_xyz\n")
            fs_ = np.asarray(f)
            ps_ = np.interp(fs_, fs_ * 1.10, p)  # whole spectrum moved up 10 percent
            for fi, pi in zip(fs_, ps_):
                fh.write(f"{fi:.4f},{pi:.6g},0,0,{pi:.6g}\n")
        res3 = ar.analyse_files([shifted], None, 4096, 5, 5.0, 200.0)[0]
        shift = res3["peaks"][0]["freq_hz"] / main_pk["freq_hz"]
        ok &= check("a +10% frequency shift is measured as +10%", abs(shift - 1.10) < 0.01, f"ratio {shift:.3f}")

        # plotting runs without error
        out = Path(d) / "cmp.png"
        ar.plot([res, res3], ["synthetic", "synthetic +10%"], str(out))
        ok &= check("overlay plot written", out.exists() and out.stat().st_size > 5000)

        # bad file is rejected with a clear error
        bad = Path(d) / "bad.csv"
        bad.write_text("a,b,c\n1,2,3\n")
        try:
            ar.kind_of(bad)
            ok &= check("unrecognised header rejected", False)
        except ValueError:
            ok &= check("unrecognised header rejected", True)

    # --- chopper simulation: physics it must respect (not measured data) ---
    kt = cs.kt_of(cs.MOTORS["2504"])
    lane = cs.case("2504", 48.0, 1.4, alpha_deg=0.0, toff=3, tbl=2, hstrt=0, hend=6)
    res = cs.run([lane], fe=500.0, n_cycles=1.25, settle=0.25)
    ideal = kt * 1.4 * 2 ** 0.5
    ok &= check("simulated torque at low speed is the ideal Kt x Ipk within 3 %",
                abs(res["torque"][0] / ideal - 1) < 0.03, f"{res['torque'][0]:.3f} vs {ideal:.3f} N.m")
    slow = cs.run([cs.case("2504", 48.0, 1.4)], fe=500.0, n_cycles=1.25, settle=0.25)["torque"][0]
    best_fast = max(cs.run([cs.case("2504", 48.0, 1.4, a)], fe=3000.0, n_cycles=3.0, settle=0.5)["torque"][0]
                    for a in (0, 30, 60))
    ok &= check("pull-out torque falls by at least 10 % once the supply runs out", best_fast < 0.9 * slow,
                f"{best_fast:.3f} vs {slow:.3f} N.m")
    lo = cs.run([cs.case("2504", 24.0, 2.0, 40.0)], fe=1500.0, n_cycles=3.0, settle=0.5)["torque"][0]
    hi = cs.run([cs.case("2504", 48.0, 2.0, 40.0)], fe=1500.0, n_cycles=3.0, settle=0.5)["torque"][0]
    ok &= check("48 V gives more torque than 24 V at speed", hi > 1.3 * lo, f"{hi:.3f} vs {lo:.3f} N.m")
    two = cs.run([cs.case("2504", 48.0, 1.4, 0, 3, 2), cs.case("2504", 48.0, 1.4, 0, 2, 2)],
                 fe=50.0, n_cycles=0.03, settle=0.002, th0=-0.2)
    ok &= check("a shorter off time raises the chopper frequency", two["f_chop"][1] > 1.15 * two["f_chop"][0],
                f"{two['f_chop'][0]/1e3:.0f} to {two['f_chop'][1]/1e3:.0f} kHz")
    rip = cs.run([cs.case("2504", 48.0, 1.4), cs.case("2804", 48.0, 1.4)],
                 fe=50.0, n_cycles=0.03, settle=0.002, th0=-0.2)["ripple_pp"]
    ok &= check("current ripple grows as inductance falls (2804 against 2504)", rip[1] > 1.8 * rip[0],
                f"{rip[0]*1e3:.0f} and {rip[1]*1e3:.0f} mA")

    print("\nALL PASS" if ok else "\nFAILURES")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
