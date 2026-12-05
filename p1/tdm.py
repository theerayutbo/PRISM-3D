"""Offline PRISM-MUX8 TDM scan manifest; never controls an instrument."""
import argparse
import csv
from pathlib import Path
import numpy as np

PILOT = [672, 1600, 4000, 10000, 18900]
FIELDS = ["kind", "pose_id", "frequency_hz", "tx", "rx", "a2", "a1", "a0", "repeat", "waveform"]

def address(rx):
    if not isinstance(rx, int) or not 1 <= rx <= 6:
        raise ValueError("RX must be an integer from 1 to 6")
    code = rx - 1
    return ((code >> 2) & 1, (code >> 1) & 1, code & 1)

def make_plan(path, freqs, tx=("X",), repeats=2, pose="center"):
    freqs = [float(f) for f in freqs]
    tx = tuple(tx)
    if not freqs or len(set(freqs)) != len(freqs) or any(not np.isfinite(f) or f < 100 or f > 100000 for f in freqs):
        raise ValueError("Unique finite frequencies from 100 Hz to 100 kHz required")
    if not tx or len(set(tx)) != len(tx) or any(x not in ("X", "Y", "Z") for x in tx):
        raise ValueError("Unique TX labels from X/Y/Z required")
    if not isinstance(repeats, int) or repeats < 2:
        raise ValueError("At least two repeats required")
    if not pose or any(not(c.isalnum() or c in "-_") for c in pose):
        raise ValueError("Pose must be a safe identifier")
    count = 0
    with Path(path).open("w", newline="") as h:
        w = csv.DictWriter(h, FIELDS)
        w.writeheader()
        for kind in ("blank", "sample"):
            for f in freqs:
                for axis in tx:
                    for rx in range(1, 7):
                        a2, a1, a0 = address(rx)
                        for repeat in range(1, repeats + 1):
                            count += 1
                            w.writerow(dict(kind=kind, pose_id=pose, frequency_hz=f, tx=axis, rx=rx,
                                            a2=a2, a1=a1, a0=a0, repeat=repeat,
                                            waveform=f"{kind}_{pose}_{count:06d}.csv"))
    return count

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--output", required=True)
    p.add_argument("--tx", nargs="+", default=["X"])
    p.add_argument("--repeats", type=int, default=2)
    p.add_argument("--pose", default="center")
    g = p.add_mutually_exclusive_group()
    g.add_argument("--freqs", nargs="+", type=float)
    g.add_argument("--count", type=int)
    a = p.parse_args()
    if a.count is not None and a.count < 2:
        p.error("--count must be at least 2")
    freqs = np.geomspace(100, 100000, a.count) if a.count is not None else (a.freqs or PILOT)
    print("Planned captures (offline):", make_plan(a.output, freqs, a.tx, a.repeats, a.pose))

if __name__ == "__main__":
    main()
