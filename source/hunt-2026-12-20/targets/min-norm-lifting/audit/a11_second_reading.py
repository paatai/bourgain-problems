"""Audit, part 11: the second reading of the question (lift the random sums, not the vectors).

Put F_eps = sigma(sum_k eps_k x_k) and f_m = Exp[eps_m F_eps]; then q(f_m) = x_m.  Corollary 3, applied to the 2^n classes
2^(-n/2) sum_k eps_k x_k, together with Theorem 4 gives
    int (sum_m |f_m|^2)^{1/2}  <=  int (Exp |F_eps|^2)^{1/2}  <=  C  Exp || sum_k eps_k x_k ||.
Printed: the largest values found for
    Q1 = int (Exp |F_eps|^2)^{1/2} / Exp ||F_eps||_1      and      Q2 = int (sum_m |f_m|^2)^{1/2} / Exp ||F_eps||_1,
and, as a check of the solver, the largest relative gap and the largest deviation of q(f_m) from x_m (Fourier coefficients
with index <= 0).  The families are those of a10_theorem1_end_to_end.py.
Usage: python3 a11_second_reading.py SEED
"""
import itertools
import numpy as np
import a10_theorem1_end_to_end as a10

print("seed", a10.seed, " M =", a10.M, " K =", a10.K)
for n in (2, 3, 4, 6, 8):
    S = np.array(list(itertools.product((1.0, -1.0), repeat=n)))
    half = S[: len(S) // 2]                                      # F_{-eps} = -F_eps
    out = []
    for kind in ('poly', 'lacunary', 'bumps', 'tree', 'mixed'):
        q1 = q2 = gm = dv = 0.0
        for _ in range(4 if n < 6 else 2):
            X, _B = a10.family(kind, n)
            F, nrm, _y, gap = a10.best(half @ X)
            f = half.T @ F / len(half)
            den = nrm.mean()
            q1 = max(q1, np.sqrt((np.abs(F) ** 2).mean(0)).mean() / den)
            q2 = max(q2, np.sqrt((np.abs(f) ** 2).sum(0)).mean() / den)
            low = np.fft.fft(f - X, axis=-1)[:, a10.freq <= 0] / a10.M
            dv = max(dv, np.abs(low).max() / np.abs(X).mean())
            gm = max(gm, gap)
        out.append("%s %.3f %.3f" % (kind, q1, q2))
    print("n=%d  Q1 Q2:  " % n + "   ".join(out) + "   (gap %.0e, lifting error %.0e)" % (gm, dv), flush=True)
