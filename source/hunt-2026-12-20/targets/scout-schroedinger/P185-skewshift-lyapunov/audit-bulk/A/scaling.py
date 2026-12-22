"""Auditor A: which parameter controls the finite-eps deviation of ell L from the prediction?
x = s^2 sqrt(q eps) (amplitude of the second order resonances, i.e. the terms sigma' = sigma in Step 3 of Lemma 1).
Data: out_place9b_q*.txt (eps = 1e-4, 1e-5), out_place9c.txt (eps = 1e-6), out_bigA.txt (A = 70, 110)."""
import math, numpy as np
rows = []
for q in (1, 2, 3):
    for l in open("out_place9b_q%d.txt" % q):
        t = l.replace("|", " ").replace("(", " ").replace(")", " ").split()
        try: rows.append((q, float(t[6]), float(t[7]), float(t[12]), float(t[13]), float(t[9])))        # q, eps, s, ell(L-pred), error bar, L/L_*
        except (ValueError, IndexError): pass
n1 = len(rows)
for l in open("out_place9c.txt"):
    t = l.replace("|", " ").replace("(", " ").replace(")", " ").split()
    try: q = int(t[0].split("/")[1]); s = float(t[6]); rows.append((q, 1e-6, s, float(t[10]) * s * s / 4, float(t[8]) * s * s / 4, float(t[7])))
    except (ValueError, IndexError): pass
n2 = len(rows)
for l in open("out_bigA.txt"):
    t = l.replace("|", " ").replace("(", " ").replace(")", " ").replace("[", " ").replace("]", " ").replace(",", " ").split()
    try: q = int(t[0].split("/")[1]); s = float(t[5]); d = float(t[7]); P = float(t[13]); rows.append((q, float(t[6]), s, d - (0 if math.isnan(P) else P), float(t[8]), float(t[9])))
    except (ValueError, IndexError): pass
print("rows: place9b %d, place9c %d, bigA %d" % (n1, n2 - n1, len(rows) - n2)); a = np.array(rows); x = a[:, 2]**2 * np.sqrt(a[:, 0] * a[:, 1])
print("   x = s^2 sqrt(q eps)   | number | rms of ell(L - prediction) | rms error bar | largest | L/L_* from..to")
for lo, hi in ((0, .03), (.03, .06), (.06, .12), (.12, .25), (.25, .5), (.5, 1), (1, 2), (2, 4), (4, 1000)):
    b = a[(x >= lo) & (x < hi)]
    if len(b): print("   [%5.2f, %7.2f)       |  %4d  |  %8.3f                  |  %.3f        | %7.3f | %.3f..%.3f" % (lo, hi, len(b), np.sqrt(np.mean(b[:, 3]**2)), np.sqrt(np.mean(b[:, 4]**2)), np.max(np.abs(b[:, 3])), b[:, 5].min(), b[:, 5].max()))
