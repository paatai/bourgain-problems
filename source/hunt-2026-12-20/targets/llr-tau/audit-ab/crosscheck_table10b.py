"""Recompute the constructor's table 10(b) with the auditor's code: the norm of Av on l^2_0(SL(2,F_p)) for the
generators 1, u^{+-1}, v_t^{+-1} and every t in F_p^*, from the sectors c in {0, 1, nonsquare} (see lemma2_check.py)."""
import numpy as np
import lemma2_check as L

TABLE = {5: (.8000, .8236, .8472, .8472, -1), 7: (.8236, .8472, .8828, .8828, 1), 11: (.8504, .8754, .9236, .9236, -1),
         13: (.8657, .8996, .9330, .9350, -1), 17: (.8828, .9032, .9432, .9445, 2), 19: (.8757, .8960, .9277, .9509, -1),
         23: (.8792, .8974, .9276, .9587, -1), 29: (.8895, .9066, .9302, .9636, -1), 31: (.8871, .9061, .9315, .9545, 1),
         37: (.8880, .9100, .9304, .9658, -1)}
ONE = [np.zeros(1, dtype=np.int64)] * 4


def dense_norm(p, t):
    """exact diagonalisation of the three sectors (dimension p^2 - 1 each)"""
    a, b = (1, 1, 0, 1), (1, 0, t % p, 1)
    mats = [a, L.mat_inv(a, p), b, L.mat_inv(b, p)]
    best = 0.0
    for c in (0, 1, L.nonsquare(p)):
        if p > 13:
            best = max(best, L.norm_on_sector(1, ONE, L.sector_ops(p, mats, c), c == 0)[0])
            continue
        n = p * p - 1
        M = np.eye(n, dtype=complex)
        for idx, ph in L.sector_ops(p, mats, c):
            E = np.zeros((n, n), dtype=complex)
            E[np.arange(n), idx] = 1 if ph is None else ph
            M += E
        M /= L.K
        assert np.allclose(M, M.conj().T)
        if c == 0:
            P = np.eye(n) - 1.0 / n
            M = P @ M @ P
        best = max(best, np.abs(np.linalg.eigvalsh(M)).max())
    return best


if __name__ == '__main__':
    for p, (mn, md, q9, mx, tm) in TABLE.items():
        v = np.array([dense_norm(p, t) for t in range(1, p)])
        at = [t if t <= p // 2 else t - p for t in range(1, p) if v[t - 1] > v.max() - 1e-7]
        # the 90% quantile depends on the convention, so the nearest order statistics are printed as well
        s = np.sort(v)
        k = 0.9 * (len(s) - 1)
        print(f'p={p:2d} min={v.min():.4f} ({mn:.4f}) median={np.median(v):.4f} ({md:.4f}) q90={np.quantile(v, .9):.4f} '
              f'[{s[int(np.floor(k))]:.4f},{s[int(np.ceil(k))]:.4f}] ({q9:.4f}) max={v.max():.4f} ({mx:.4f}) at t={at} ({tm}) '
              f'agree={max(abs(v.min() - mn), abs(np.median(v) - md), abs(v.max() - mx)) < 6e-5 and tm in at}', flush=True)
