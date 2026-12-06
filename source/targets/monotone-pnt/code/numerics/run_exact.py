"""Exact extremal monotone functions (NUMERICAL; certified max-closure for rounded weights).

For each n: over ALL monotone f supported on odd numbers (= up-sets U of the (n-1)-cube),
  E_max = max_U 2^-n sum_{x in U} (Lambda(x) - 2),   E_min = min_U (same),
computed exactly (push-relabel min cut with a duality certificate) for weights rounded to 2^-16.
Also: layer profile of the optimisers, comparison with explicit constructions, and the same optimum
for random 'prime' models.  Usage: python3 run_exact.py <mode> n1 n2 ...   mode in {exact, param, random}.
"""
import json
import math
import os
import sys
import time

import numpy as np

import families as fam
import mpnt

OUT = os.path.join(mpnt.HERE, "results")
CACHE = "/agent/work/monotone-pnt/cache"
os.makedirs(OUT, exist_ok=True)
os.makedirs(CACHE, exist_ok=True)


def wait_for_memory(gb, max_wait=3 * 3600, poll=60):
    """Shared machine: block until MemAvailable >= gb (the n >= 25 closures need ~2-4 GB)."""
    t0 = time.time()
    while True:
        with open("/proc/meminfo") as fh:
            avail = next(int(l.split()[1]) for l in fh if l.startswith("MemAvailable")) / 2 ** 20
        if avail >= gb:
            return
        if time.time() - t0 > max_wait:
            raise SystemExit(f"gave up waiting for memory (MemAvailable={avail:.1f} GB)")
        print(f"waiting for memory: MemAvailable={avail:.1f} GB < {gb} GB", flush=True)
        time.sleep(poll)


def short(st):
    keys = ["mu", "R", "E", "I", "count", "nprimes_f", "DL", "UL", "DL_pred", "UL_pred", "S1_rhs", "S2_rhs",
            "S1_ok", "S2_ok", "dD", "dU", "S2_slack", "s1hat"]
    return {k: (bool(st[k]) if isinstance(st[k], (bool, np.bool_)) else float(st[k])) for k in keys}


def layer_profile(ctx, U):
    """per layer l of the (n-1)-cube: |U cap L_l| / |L_l|, and for primes / composites separately."""
    d = ctx.d
    pos = ctx.lam > 2.0
    cntL = np.bincount(ctx.pc, minlength=d + 1)
    cntU = np.bincount(ctx.pc[U.astype(bool)], minlength=d + 1)
    cntP = np.bincount(ctx.pc[pos], minlength=d + 1)
    cntUP = np.bincount(ctx.pc[U.astype(bool) & pos], minlength=d + 1)
    rows = []
    for l in range(d + 1):
        if cntL[l] == 0:
            continue
        fr = cntU[l] / cntL[l]
        frp = cntUP[l] / cntP[l] if cntP[l] else float("nan")
        frc = (cntU[l] - cntUP[l]) / (cntL[l] - cntP[l]) if cntL[l] > cntP[l] else float("nan")
        rows.append([l, int(cntL[l]), float(fr), float(frp), float(frc)])
    return rows


def solve(ctx, lam_odd, t, sign, verbose=False):
    w = mpnt.lambda_weights(lam_odd, t, sign)
    tt = time.time()
    for scale_try in range(3):
        try:
            val, U, info = mpnt.closure(ctx.d, w, verbose=verbose)
            break
        except AssertionError:
            w = mpnt.lambda_weights(lam_odd, t, sign, scale=mpnt.CLOSURE_SCALE >> (4 * (scale_try + 1)))
    dt = time.time() - tt
    return val, U, info, dt


def mode_exact(ns):
    for n in ns:
        ctx = fam.Ctx(n)
        lam = ctx.LD.dense_odd(np.float64)
        res = dict(n=n)
        for sign, tag in [(+1, "max"), (-1, "min")]:
            if n >= 25:
                wait_for_memory(8)
            val, U, info, dt = solve(ctx, lam, 2.0, sign)
            st = mpnt.stats(ctx.LD, U)
            prof = layer_profile(ctx, U)
            np.save(os.path.join(CACHE, f"opt_{tag}_n{n}.npy"), np.packbits(U))
            # best explicit constructions (scan the layer index)
            best = None
            for ell in range(max(0, ctx.d // 2 - 4), min(ctx.d, ctx.d // 2 + 5)):
                g = fam.layer_plus2(ctx, ell) if sign > 0 else fam.layer_minus2(ctx, ell)
                s2 = mpnt.stats(ctx.LD, g)
                g1 = fam.layer_plus(ctx, ell) if sign > 0 else fam.layer_minus(ctx, ell)
                s1 = mpnt.stats(ctx.LD, g1)
                cand = (sign * s2["E"], ell, short(s2), short(s1))
                if best is None or cand[0] > best[0]:
                    best = cand
            res[tag] = dict(opt=short(st), time=dt, relabels=int(info[1]), pushes=int(info[3]),
                            val_scaled=val, profile=prof,
                            construction=dict(ell=best[1], two_layer=best[2], one_layer=best[3]))
            print(f"n={n} {tag}: E={st['E']:+.6f} sqrt(n)E={st['E'] * math.sqrt(n):+.4f} mu={st['mu']:.4f} "
                  f"R={st['R']:.4f} I={st['I']:.3f} | constr(l={best[1]}): E2={best[2]['E']:+.6f} "
                  f"E1={best[3]['E']:+.6f} | {dt:.1f}s", flush=True)
        with open(os.path.join(OUT, f"exact_n{n}.json"), "w") as fh:
            json.dump(res, fh, indent=1)
        del ctx, lam


PARAM_T = [1.0, 1.4, 1.6, 1.8, 1.9, 2.0, 2.1, 2.2, 2.4, 2.6, 3.0, 4.0, 6.0]


def mode_param(ns):
    """Parametric frontier: U_t^+ = argmax sum_U (Lambda - t), U_t^- = argmax sum_U (t - Lambda)."""
    for n in ns:
        ctx = fam.Ctx(n)
        lam = ctx.LD.dense_odd(np.float64)
        rows = []
        for t in PARAM_T:
            for sign in (+1, -1):
                if (sign > 0 and t < 2.0) or (sign < 0 and t > 2.0):
                    continue  # trivial side (optimum is everything / close to everything)
                val, U, info, dt = solve(ctx, lam, t, sign)
                if U.sum() == 0:
                    rows.append(dict(t=t, sign=sign, empty=True))
                    continue
                st = mpnt.stats(ctx.LD, U)
                rows.append(dict(t=t, sign=sign, mu=st["mu"], R=st["R"], E=st["E"], I=st["I"],
                                 value=sign * val / mpnt.CLOSURE_SCALE / 2 ** n, time=dt))
                print(f"n={n} t={t} sign={sign:+d}: mu={st['mu']:.5f} R={st['R']:.4f} E={st['E']:+.5f} "
                      f"I={st['I']:.3f} ({dt:.1f}s)", flush=True)
        with open(os.path.join(OUT, f"param_n{n}.json"), "w") as fh:
            json.dump(rows, fh, indent=1)


def random_lambda(n, rng, sieve_z=0):
    """Cramer-type model on odd x in [3, 2^n): 'prime' with prob 2/log x (times the sieve correction for
    x coprime to the odd primes <= z when sieve_z > 0); weight log x."""
    M = 1 << (n - 1)
    lam = np.zeros(M)
    x = 2.0 * np.arange(M) + 1.0
    lx = np.log(np.maximum(x, 3.0))
    p = 2.0 / lx
    ok = np.ones(M, dtype=bool)
    if sieve_z:
        xi = 2 * np.arange(M, dtype=np.int64) + 1
        corr = 1.0
        for q in [3, 5, 7, 11, 13, 17, 19, 23]:
            if q > sieve_z:
                break
            ok &= (xi % q) != 0
            corr /= (1.0 - 1.0 / q)
        p = p * corr
    p = np.minimum(p, 1.0)
    hit = ok & (rng.random(M) < p)
    hit[0] = False
    lam[hit] = lx[hit]
    return lam


def mode_random(ns, seeds=(0, 1, 2)):
    rows = []
    for n in ns:
        ctx = fam.Ctx(n)
        for model, z in [("cramer", 0), ("sieved13", 13)]:
            for seed in (seeds if n < 24 else seeds[:1]):
                rng = np.random.default_rng(1000 * n + seed + (7 if z else 0))
                lam = random_lambda(n, rng, z)
                mean = lam.sum() / 2 ** n
                out = dict(n=n, model=model, seed=seed, mean=mean)
                for sign, tag in [(+1, "max"), (-1, "min")]:
                    # the random model's mean is not exactly 1 (=2 on odd numbers); centre at its own mean
                    t = 2.0 * mean
                    val, U, info, dt = solve(ctx, lam, t, sign)
                    Uf = U.astype(bool)
                    E = float((lam[Uf] - t).sum() / 2 ** n)
                    out[tag] = dict(E=E, mu=float(Uf.sum() / 2 ** n), time=dt)
                print(f"n={n} {model} seed={seed}: mean={mean:.5f} Emax={out['max']['E']:+.6f} "
                      f"Emin={out['min']['E']:+.6f} sqrt(n)*Emax={out['max']['E'] * math.sqrt(n):.4f}", flush=True)
                rows.append(out)
        with open(os.path.join(OUT, "random_models.json"), "w") as fh:
            json.dump(rows, fh, indent=1)


if __name__ == "__main__":
    mode = sys.argv[1]
    ns = [int(a) for a in sys.argv[2:]]
    if mode == "exact":
        mode_exact(ns)
    elif mode == "param":
        mode_param(ns)
    elif mode == "random":
        mode_random(ns)
