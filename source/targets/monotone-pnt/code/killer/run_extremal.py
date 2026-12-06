"""KILLER check 3 (NUMERICAL): extremal monotone functions.

For each n, solve exactly (max-flow, up to rounding of weights to 1/SCALE)
   E+(n, lam) = max over up-sets f of the odd subcube of 2^{-n} sum_x (Lambda(x) - 2 lam) f(x)
   E-(n, lam) = max over up-sets f of the odd subcube of 2^{-n} sum_x (2 lam - Lambda(x)) f(x)
For lam = 1 these are the largest possible positive / negative deviations from Theorem A's main term
(<Lambda, f> - 2 mu), over ALL monotone f supported on [x_0 = 1].  For lam > 1 (resp. < 1) a positive
value certifies a monotone f with ratio <Lambda,f>/(2 mu) >= lam (resp. <= lam).
Also reports, for the optimizer f*: mu, ratio, total influence, and the decomposition of <U Lam, f*>
into the claimed main term (n-1)mu + (1/2) sum_{j>=1} Inf_j and the remainder.
model: 'primes' (true Lambda) or 'cramerK' (random model with seed K: odd x 'prime' w.p. 2/log x).
usage: python3 run_extremal.py model nmin nmax [lam ...]
"""
import sys
import time
import numpy as np
from common import von_mangoldt, up_shadow, influences, walsh, popcount_array
from closure_driver import max_closure

SCALE = 1 << 16


def model_lambda(model, n):
    if model == 'primes':
        lam, _ = von_mangoldt(n)
        return lam
    seed = int(model.replace('cramer', ''))
    rng = np.random.default_rng(1000 * seed + n)
    N = 1 << n
    x = np.arange(N, dtype=np.float64)
    lg = np.log(np.maximum(x, 2.0))
    prob = np.where((np.arange(N) & 1) == 1, np.minimum(1.0, 2.0 / lg), 0.0)
    prob[1] = 0.0
    return np.where(rng.random(N) < prob, lg, 0.0)


def analyse(f, lamv, n, UL, pc, m_levels=(4, 8)):
    N = 1 << n
    mu = f.mean()
    S = float(np.dot(lamv, f)) / N
    inf = influences(f, n)
    I1 = inf[1:].sum()
    UF = float(np.dot(UL, f)) / N
    pred = (n - 1) * mu + 0.5 * I1
    hf = walsh(f.astype(np.float64))
    hU = walsh(UL)
    tails = [float(np.dot(hf[pc > m], hU[pc > m])) for m in m_levels]
    return dict(mu=mu, ratio=S / (2 * mu) if mu > 0 else float('nan'), excess=S - 2 * mu,
                I=inf.sum(), UF=UF, pred=pred, tails=tails)


def main():
    model = sys.argv[1]
    nmin, nmax = int(sys.argv[2]), int(sys.argv[3])
    lams = [float(a) for a in sys.argv[4:]] or [1.0]
    for n in range(nmin, nmax + 1):
        lamv = model_lambda(model, n)
        N = 1 << n
        UL = up_shadow(lamv, n)
        pc = popcount_array(n)
        odd_vals = lamv[1::2]
        for lam in lams:
            for sign in (+1, -1):
                t0 = time.time()
                w = np.rint(sign * SCALE * (odd_vals - 2 * lam)).astype(np.int64)
                mask, val, phases = max_closure(w)
                f = np.zeros(N, dtype=np.int64)
                f[1::2] = mask
                a = analyse(f, lamv, n, UL, pc)
                print(f"{model} n={n:2d} lam={lam:.3f} {'max' if sign > 0 else 'min'}: "
                      f"value={val / SCALE / N:+.5f} mu={a['mu']:.5f} ratio={a['ratio']:.4f} "
                      f"excess={a['excess']:+.5f} I={a['I']:.3f} sqrt(n)={np.sqrt(n):.2f} | "
                      f"<UL,f>={a['UF']:.4f} pred={a['pred']:.4f} diff={a['UF'] - a['pred']:+.4f} "
                      f"hi>4={a['tails'][0]:+.4f} hi>8={a['tails'][1]:+.4f} "
                      f"[{phases} ph, {time.time() - t0:.1f}s]", flush=True)


if __name__ == '__main__':
    main()
