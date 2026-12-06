#!/usr/bin/env python3
"""Summarize and fit the output files of energy.c.

Usage: python3 fit.py RUNDIR [F|S]
Reads RUNDIR/<norm>_<N>.txt, prints per-N statistics and two fits of E/|S_N|^2 over N >= 40:
  (A) C + c log N      (B) C + c N^(-beta)  (beta scanned on a grid)
plus least-squares log-log slopes of E and of the det M = 0 and det M = 4 classes.
"""
import glob, math, re, sys
import numpy as np


def load(rundir, norm):
    rows = []
    for f in glob.glob(f"{rundir}/{norm}_*.txt"):
        t = open(f).read()
        g = lambda k: re.search(r"^" + k + r"=([-0-9.]+)", t, re.M)
        if not g("E"):
            continue
        cl = {m.group(1): int(m.group(2)) for m in re.finditer(r"cls_(\w+): sum_r2=(\d+)", t)}
        big = int(re.search(r"generic_maxr_normM_ge_N=(\d+)", t).group(1))
        rows.append((int(g("N").group(1)), int(g("size").group(1)), int(g("E").group(1)),
                     int(g("E_nontrivial").group(1)), cl, big))
    return sorted(rows)


def main():
    rundir = sys.argv[1]
    norm = sys.argv[2] if len(sys.argv) > 2 else "F"
    R = load(rundir, norm)
    print("N size E E/size^2 E_nontriv/size^2 generic_r2/size^2 det0/N^3 det4/N^3 maxr(||M||>=N)/N")
    for N, S, E, Ent, cl, big in R:
        print(N, S, E, "%.4f" % (E / S**2), "%.4f" % (Ent / S**2), "%.4f" % (cl["generic"] / S**2),
              "%.2f" % (cl["det0"] / N**3), "%.2f" % (cl["det4"] / N**3), "%.2f" % (big / N))
    Ns = np.array([r[0] for r in R], float)
    y = np.array([r[2] / r[1] ** 2 for r in R])
    m = Ns >= 40
    A = np.vstack([np.ones(m.sum()), np.log(Ns[m])]).T
    cA = np.linalg.lstsq(A, y[m], rcond=None)[0]
    print("fit A: E/size^2 = %.4f + %.4f log N   rms=%.2e" % (cA[0], cA[1], np.sqrt(np.mean((A @ cA - y[m]) ** 2))))
    best = None
    for beta in np.linspace(0.1, 2, 191):
        B = np.vstack([np.ones(m.sum()), Ns[m] ** (-beta)]).T
        cB = np.linalg.lstsq(B, y[m], rcond=None)[0]
        rms = np.sqrt(np.mean((B @ cB - y[m]) ** 2))
        if best is None or rms < best[0]:
            best = (rms, beta, cB)
    print("fit B: E/size^2 = %.4f + %.4f N^-%.3f   rms=%.2e" % (best[2][0], best[2][1], best[1], best[0]))
    for name, vals in [("E", [r[2] for r in R]), ("det0", [r[4]["det0"] for r in R]), ("det4", [r[4]["det4"] for r in R])]:
        s = np.linalg.lstsq(A, np.log(np.array(vals, float))[m], rcond=None)[0][1]
        print("log-log slope (N>=40) of %s: %.4f" % (name, s))


if __name__ == "__main__":
    main()
