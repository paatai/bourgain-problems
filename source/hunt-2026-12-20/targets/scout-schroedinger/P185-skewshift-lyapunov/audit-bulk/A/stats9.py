"""Auditor A: summary of out_place9b_q*.txt"""
import re, numpy as np
rows = []
for q in (1, 2, 3):
    for l in open("out_place9b_q%d.txt" % q):
        m = re.match(r"\s+(\d)/(\d)\s+(\d)\s+([\d.]+)\s+([\d.]+)\s+([+-][\d.]+)\s+([\d.]+)\s+([\d.e+-]+)\s+([\d.]+)\s+([\d.]+) \| ([\d.]+) \(([\d.]+)\) \| ([\d.]+)", l)
        if m: g = m.groups(); rows.append([q, float(g[5]), float(g[6]), float(g[7]), float(g[8]), float(g[10]), float(g[11]), float(g[12])])
a = np.array(rows); print(len(a), "energies")
for lo, hi in ((5e-5, 1e-3), (0, 5e-5)):
    for Emax in (2.0, 1.95, 1.9):
        b = a[(a[:, 3] > lo) & (a[:, 3] < hi) & (abs(a[:, 1]) <= Emax)]
        print("eps %s, |E| <= %.2f: %3d energies, L/L_* in [%.3f, %.3f], rms(L/L_* - 1) = %.4f, rms((L-pred)/L_*) = %.4f, rms error bar %.4f" % ("1e-4" if lo > 1e-6 else "1e-5", Emax, len(b), b[:, 5].min(), b[:, 5].max(), np.sqrt(np.mean((b[:, 5] - 1)**2)), np.sqrt(np.mean((b[:, 5] - b[:, 7])**2)), np.sqrt(np.mean(b[:, 6]**2))))
