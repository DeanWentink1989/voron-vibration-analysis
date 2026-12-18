#!/usr/bin/env python3
"""Resonance peak tables and overlay graphs from Klipper accelerometer data.

Reads the CSV files Klipper writes on the host and makes the same numbers and
graphs every time, so two runs can be compared without eyeballing.

Two kinds of file are understood, detected from the header line:

* Raw accelerometer data, from ``TEST_RESONANCES AXIS=X OUTPUT=raw_data``.
  Header ``#time,accel_x,accel_y,accel_z``. The power spectral density (PSD) is
  computed here with Welch's method (numpy only).
* Processed frequency response, from ``SHAPER_CALIBRATE`` (``calibration_data_*.csv``)
  or ``TEST_RESONANCES`` (``resonances_*.csv``). Header ``freq,psd_x,psd_y,psd_z,psd_xyz``
  (shaper columns may follow and are ignored here).

What this tool does NOT do: it does not recommend an input shaper. Take the
shaper type and frequency from Klipper's own ``SHAPER_CALIBRATE`` output and
record them in the run notes. This tool is for comparing runs.

Usage:
    python3 tools/analyse_resonance.py peaks FILE [FILE ...] [--json out.json] [--plot out.png]
    python3 tools/analyse_resonance.py compare FILE [FILE ...] --labels A B ... -o compare.png

See docs/data-standard.md for how runs are stored and tools/README.md for examples.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np

# Colour-blind-safe categorical palette (Okabe-Ito), used in order.
PALETTE = ["#0072B2", "#D55E00", "#009E73", "#CC79A7", "#E69F00", "#56B4E9", "#000000"]


# --------------------------------------------------------------------------- loading
def read_header(path: Path) -> str:
    with open(path, "r", encoding="utf-8", errors="replace") as fh:
        return fh.readline().strip()


def kind_of(path: Path) -> str:
    h = read_header(path).lower().lstrip("#")
    cols = [c.strip() for c in h.split(",")]
    if cols[:1] == ["time"] and any(c.startswith("accel_") for c in cols):
        return "raw"
    if cols[:1] == ["freq"] and any(c.startswith("psd") for c in cols):
        return "processed"
    raise ValueError(f"{path}: unrecognised header {h!r}. Expected Klipper raw_data or resonances/calibration_data CSV.")


def load_table(path: Path):
    header = read_header(path).lstrip("#")
    cols = [c.strip() for c in header.split(",")]
    data = np.genfromtxt(path, delimiter=",", skip_header=1, dtype=float)
    if data.ndim == 1:
        data = data[None, :]
    return cols, data


def welch_psd(x: np.ndarray, fs: float, nperseg: int = 4096, overlap: float = 0.5):
    """One-sided PSD by Welch's method, Hann window, mean removed per segment.

    Returns (freq in Hz, PSD in units**2 / Hz).
    """
    x = np.asarray(x, dtype=float)
    nperseg = int(min(nperseg, len(x)))
    if nperseg < 64:
        raise ValueError("Not enough samples for a PSD")
    step = max(1, int(nperseg * (1.0 - overlap)))
    win = np.hanning(nperseg)
    scale = 1.0 / (fs * np.sum(win**2))
    acc = None
    n = 0
    for start in range(0, len(x) - nperseg + 1, step):
        seg = x[start : start + nperseg]
        seg = (seg - seg.mean()) * win
        p = np.abs(np.fft.rfft(seg)) ** 2 * scale
        p[1:-1] *= 2.0  # one-sided
        acc = p if acc is None else acc + p
        n += 1
    freq = np.fft.rfftfreq(nperseg, d=1.0 / fs)
    return freq, acc / n


def load_curve(path: Path, column: str | None, nperseg: int):
    """Return dict with freq, psd, label info, unit text and bin width."""
    kind = kind_of(path)
    cols, data = load_table(path)
    if kind == "raw":
        t = data[:, 0]
        # Mean rate over the whole record. The median step is biased by the
        # rounding of the time column (Klipper writes microsecond timestamps).
        fs = (len(t) - 1) / float(t[-1] - t[0])
        psd = None
        used = []
        for i, c in enumerate(cols):
            if c.startswith("accel_") and (column in (None, "xyz") or c == f"accel_{column.replace('psd_', '')}"):
                f, p = welch_psd(data[:, i], fs, nperseg)
                psd = p if psd is None else psd + p
                used.append(c)
        if psd is None:
            raise ValueError(f"{path}: column {column!r} not found in {cols}")
        return dict(kind=kind, freq=f, psd=psd, fs=fs, bin_hz=float(f[1] - f[0]), unit="(mm/s²)²/Hz", columns=used, samples=len(t), duration_s=float(t[-1] - t[0]))
    # processed
    want = column or "psd_xyz"
    if want not in cols:
        raise ValueError(f"{path}: column {want!r} not found in {cols}")
    f = data[:, cols.index("freq")]
    p = data[:, cols.index(want)]
    return dict(kind=kind, freq=f, psd=p, fs=None, bin_hz=float(np.median(np.diff(f))), unit="Klipper PSD", columns=[want], samples=len(f), duration_s=None)


# --------------------------------------------------------------------------- peaks
def find_peaks(freq, psd, n=5, fmin=5.0, fmax=200.0, rel_height=0.10, min_sep_hz=3.0, min_prominence=0.30):
    """Largest local maxima of the PSD inside [fmin, fmax].

    A peak must reach ``rel_height`` of the highest value in the band, and must
    stand clear of its surroundings: its prominence (height above the higher of
    the two valleys that separate it from a taller peak or the band edge) must be
    at least ``min_prominence`` of its own height. That drops bumps on the
    shoulder of a big peak, which are mostly noise. The
    frequency is refined by parabolic interpolation through three bins. The
    width is the full width at half the peak height (FWHM, linear PSD).
    """
    freq = np.asarray(freq)
    psd = np.asarray(psd)
    inband = (freq >= fmin) & (freq <= fmax)
    if not inband.any():
        return []
    top = psd[inband].max()
    cand = []
    for i in range(1, len(freq) - 1):
        if not inband[i]:
            continue
        if psd[i] > psd[i - 1] and psd[i] >= psd[i + 1] and psd[i] >= rel_height * top:
            if _prominence(psd, i, inband) >= min_prominence * psd[i]:
                cand.append(i)
    cand.sort(key=lambda i: psd[i], reverse=True)
    chosen = []
    for i in cand:
        if all(abs(freq[i] - freq[j]) >= min_sep_hz for j in chosen):
            chosen.append(i)
        if len(chosen) >= n:
            break
    out = []
    for i in chosen:
        y0, y1, y2 = psd[i - 1], psd[i], psd[i + 1]
        denom = y0 - 2 * y1 + y2
        delta = 0.5 * (y0 - y2) / denom if denom != 0 else 0.0
        delta = max(-1.0, min(1.0, delta))
        df = freq[i + 1] - freq[i]
        f_pk = freq[i] + delta * df
        p_pk = y1 - 0.25 * (y0 - y2) * delta
        out.append(dict(freq_hz=float(f_pk), psd=float(p_pk), fwhm_hz=_fwhm(freq, psd, i, p_pk)))
    out.sort(key=lambda d: d["psd"], reverse=True)
    for rank, d in enumerate(out, 1):
        d["rank"] = rank
    return out


def _prominence(psd, i, inband):
    """Height of the peak at i above the higher of its two bounding valleys."""
    lo = np.flatnonzero(inband)[0]
    hi = np.flatnonzero(inband)[-1]
    left_min = psd[i]
    j = i - 1
    while j >= lo and psd[j] <= psd[i]:
        left_min = min(left_min, psd[j])
        j -= 1
    right_min = psd[i]
    k = i + 1
    while k <= hi and psd[k] <= psd[i]:
        right_min = min(right_min, psd[k])
        k += 1
    return psd[i] - max(left_min, right_min)


def _fwhm(freq, psd, i, p_pk):
    half = p_pk / 2.0
    j = i
    while j > 0 and psd[j] > half:
        j -= 1
    k = i
    while k < len(psd) - 1 and psd[k] > half:
        k += 1
    if psd[j] > half or psd[k] > half:
        return float("nan")  # never fell to half height inside the data
    fl = freq[j] + (half - psd[j]) * (freq[j + 1] - freq[j]) / (psd[j + 1] - psd[j])
    fr = freq[k - 1] + (psd[k - 1] - half) * (freq[k] - freq[k - 1]) / (psd[k - 1] - psd[k])
    return float(fr - fl)


# --------------------------------------------------------------------------- output
def md_table(rows, header):
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    for r in rows:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def fmt(v, nd=1):
    return "n/a" if v is None or (isinstance(v, float) and math.isnan(v)) else f"{v:.{nd}f}"


def analyse_files(files, column, nperseg, n, fmin, fmax, min_prominence=0.30):
    results = []
    for f in files:
        path = Path(f)
        c = load_curve(path, column, nperseg)
        peaks = find_peaks(c["freq"], c["psd"], n=n, fmin=fmin, fmax=fmax, min_prominence=min_prominence)
        results.append(dict(file=str(path), curve=c, peaks=peaks))
    return results


def plot(results, labels, out, logy=True, fmin=5.0, fmax=200.0, title=None):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, ax = plt.subplots(figsize=(9, 4.8), dpi=150)
    for idx, (r, lab) in enumerate(zip(results, labels)):
        c = r["curve"]
        m = (c["freq"] >= fmin) & (c["freq"] <= fmax)
        col = PALETTE[idx % len(PALETTE)]
        ax.plot(c["freq"][m], c["psd"][m], color=col, lw=1.4, label=lab)
        if r["peaks"]:
            p = r["peaks"][0]
            ax.plot([p["freq_hz"]], [p["psd"]], "o", color=col, ms=5)
            ax.annotate(f'{p["freq_hz"]:.1f} Hz', (p["freq_hz"], p["psd"]), textcoords="offset points", xytext=(6, 6), fontsize=8, color=col)
    ax.set_xlim(fmin, fmax)
    if logy:
        ax.set_yscale("log")
    ax.set_xlabel("Frequency (Hz)")
    unit = results[0]["curve"]["unit"]
    ax.set_ylabel(f"PSD ({unit})")
    ax.grid(True, which="both", alpha=0.25)
    ax.legend(loc="best", fontsize=8, frameon=False)
    if title:
        ax.set_title(title, fontsize=10)
    fig.tight_layout()
    fig.savefig(out)
    plt.close(fig)


def print_peak_tables(results, labels):
    for r, lab in zip(results, labels):
        c = r["curve"]
        extra = f", {c['samples']} samples" + (f", {c['duration_s']:.1f} s at {c['fs']:.0f} Hz" if c["fs"] else "")
        print(f"\n### {lab}\n`{r['file']}` ({c['kind']}, {'+'.join(c['columns'])}, bin width {c['bin_hz']:.2f} Hz{extra})\n")
        rows = [[str(p["rank"]), fmt(p["freq_hz"]), f'{p["psd"]:.3g}', fmt(p["fwhm_hz"])] for p in r["peaks"]]
        print(md_table(rows, ["Peak", "Frequency (Hz)", "PSD", "FWHM (Hz)"]) if rows else "No peaks found in range.")


def to_json(results, labels):
    out = []
    for r, lab in zip(results, labels):
        c = r["curve"]
        out.append(dict(label=lab, file=r["file"], kind=c["kind"], columns=c["columns"], bin_width_hz=c["bin_hz"], samples=c["samples"], sample_rate_hz=c["fs"], duration_s=c["duration_s"], peaks=r["peaks"]))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("peaks", "compare"):
        sp = sub.add_parser(name)
        sp.add_argument("files", nargs="+")
        sp.add_argument("--labels", nargs="+", help="one label per file (default: file names)")
        sp.add_argument("--column", help="processed: psd_x, psd_y, psd_z or psd_xyz (default). raw: x, y, z or xyz (default)")
        sp.add_argument("--nperseg", type=int, default=4096, help="Welch segment length for raw data (default 4096)")
        sp.add_argument("--npeaks", type=int, default=5)
        sp.add_argument("--min-prominence", type=float, default=0.30, help="a peak must stand this fraction of its own height above its valleys (default 0.30)")
        sp.add_argument("--fmin", type=float, default=5.0)
        sp.add_argument("--fmax", type=float, default=200.0)
        sp.add_argument("--linear", action="store_true", help="linear y axis (default log)")
        sp.add_argument("--json", help="write peak tables to this JSON file")
        sp.add_argument("--title")
    sub.choices["peaks"].add_argument("--plot", help="write a PNG with all curves")
    sub.choices["compare"].add_argument("-o", "--out", required=True, help="output PNG")
    a = ap.parse_args(argv)

    labels = a.labels or [Path(f).stem for f in a.files]
    if len(labels) != len(a.files):
        ap.error("--labels needs one label per file")
    results = analyse_files(a.files, a.column, a.nperseg, a.npeaks, a.fmin, a.fmax, a.min_prominence)
    print_peak_tables(results, labels)
    if a.json:
        Path(a.json).write_text(json.dumps(to_json(results, labels), indent=2))
    out = a.out if a.cmd == "compare" else getattr(a, "plot", None)
    if out:
        plot(results, labels, out, logy=not a.linear, fmin=a.fmin, fmax=a.fmax, title=a.title)
        print(f"\nWrote {out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
