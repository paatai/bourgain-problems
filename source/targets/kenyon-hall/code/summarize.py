#!/usr/bin/env python3
"""Summarize a TSV produced by kenyon_numerics.py: binned trends per bound A.

Usage: python3 summarize.py FILE.tsv [bin edges, comma separated]
"""
import sys
from collections import Counter
import numpy as np

# computed by hausdorff_dim.py (Chebyshev collocation, N = 40 and 60 agree to 1e-14)
DELTA = {2: 0.531280506277205, 3: 0.705660908028738, 4: 0.788945557483155, 5: 0.836829443681210,
         6: 0.867619173240111, 7: 0.888955316671875, 8: 0.904552689531531, 9: 0.916421112513764,
         10: 0.925737591146765, 11: 0.933234863817272, 12: 0.939391824260991}


def load(fn):
    rows = []
    meta = ""
    with open(fn) as fh:
        for line in fh:
            if line.startswith("#"):
                meta = line.strip()
                continue
            if line.startswith("q\t"):
                hdr = line.strip().split("\t")
                continue
            rows.append(line.strip().split("\t"))
    return meta, hdr, rows


def val(x):
    return float("inf") if x == "inf" else float(x)


def main():
    fn = sys.argv[1]
    meta, hdr, rows = load(fn)
    alist = sorted({int(h[1:]) for h in hdr if h.startswith("Z") and h[1:].isdigit()})
    qs = np.array([int(r[0]) for r in rows])
    edges = [int(x) for x in sys.argv[2].split(",")] if len(sys.argv) > 2 else \
        [0, 500, 1000, 2000, 3000, 4000, 5001]
    col = {h: i for i, h in enumerate(hdr)}
    print(meta, " file:", fn, " #q =", len(qs))
    for A in alist:
        d = DELTA.get(A)
        print("\n=== A = %d   (2*delta_A - 1 = %.4f)" % (A, 2 * d - 1))
        print("  q-bin        #q  med|Z|  med|Z|/q^(2d-1)  #(Z=0)  Kint-distribution          "
              "frac(miss2=0) med(miss2/win) frac(miss3=0)  kmod<=:dist   kmod=:dist")
        for lo, hi in zip(edges[:-1], edges[1:]):
            sel = [i for i in range(len(qs)) if lo <= qs[i] < hi]
            if not sel:
                continue
            Z = np.array([val(rows[i][col["Z%d" % A]]) for i in sel])
            q = qs[sel].astype(float)
            K = Counter(rows[i][col["Kint%d" % A]] for i in sel)
            m2 = np.array([val(rows[i][col["miss2_%d" % A]]) for i in sel])
            m3 = np.array([val(rows[i][col["miss3_%d" % A]]) for i in sel])
            alpha, beta = [float(t.split("=")[1]) for t in meta.split()[1:3]]
            win = (beta - alpha) * q + 1
            ka = Counter(rows[i][col["kmodAtMost%d" % A]] for i in sel)
            ke = Counter(rows[i][col["kmodExact%d" % A]] for i in sel)
            ok = m2 >= 0
            print("  [%5d,%5d) %4d %7.1f %10.3f %10d   %-26s %8.3f %12.4f %10.3f   %-12s %-12s" % (
                lo, hi, len(sel), np.median(Z), np.median(Z / q ** (2 * d - 1)), int((Z == 0).sum()),
                dict(sorted(K.items(), key=lambda t: val(t[0]))),
                (m2[ok] == 0).mean() if ok.any() else float("nan"),
                np.median(m2[ok] / win[ok]) if ok.any() else float("nan"),
                (m3[ok] == 0).mean() if ok.any() else float("nan"),
                dict(sorted(ka.items(), key=lambda t: val(t[0]))),
                dict(sorted(ke.items(), key=lambda t: val(t[0])))))


if __name__ == "__main__":
    main()
