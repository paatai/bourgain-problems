"""Natural and adversarial monotone families: R, E, influence, comparison inequalities S1/S2 and the
predicted shadow pairings (NUMERICAL). Usage: python3 run_families.py n1 n2 ..."""
import json
import math
import os
import sys
import time

import numpy as np

import families as fam
import mpnt

OUT = os.path.join(mpnt.HERE, "results")


def tribes_width(n):
    best = None
    for w in range(2, 12):
        m = (n - 1) // w
        p = 1 - (1 - 2.0 ** -w) ** m
        if best is None or abs(p - 0.5) < abs(best[1] - 0.5):
            best = (w, p)
    return best[0]


def build_families(ctx, rng):
    n, d = ctx.n, ctx.d
    sq = math.sqrt(n)
    F = []
    for a in [-1.0, -0.5, 0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0]:
        k = math.ceil(n / 2 + a * sq - 1e-12)
        if k <= n:
            F.append((f"thr |x|>=n/2+{a:g}sqrt(n) (k={k})", "threshold", lambda k=k: fam.digit_threshold(ctx, k)))
    wu = rng.random(d)
    we = rng.exponential(size=d)
    for q in [0.5, 0.9, 0.99]:
        F.append((f"wthr uniform w, top {100 * (1 - q):g}%", "weighted",
                  lambda q=q: fam.weighted_threshold(ctx, wu, q, rng)))
    for q in [0.5, 0.9]:
        F.append((f"wthr exponential w, top {100 * (1 - q):g}%", "weighted",
                  lambda q=q: fam.weighted_threshold(ctx, we, q, rng)))
    for r in [1.1, 1.3, 1.6]:
        wg = r ** np.arange(d)
        for q in [0.5, 0.9]:
            F.append((f"wthr geometric r={r}, top {100 * (1 - q):g}%", "weighted",
                      lambda wg=wg, q=q: fam.weighted_threshold(ctx, wg, q, rng)))
    for fr in [0.5, 0.75, 0.9]:
        F.append((f"interval x>={fr}*2^n (r=2)", "weighted", lambda fr=fr: fam.interval(ctx, fr)))
    tw = tribes_width(n)
    F.append((f"tribes w={tw} consecutive", "tribes", lambda: fam.tribes(ctx, tw)))
    F.append((f"tribes w={tw} interleaved", "tribes", lambda: fam.tribes(ctx, tw, interleave=True)))
    F.append((f"tribes w={tw - 1} consecutive", "tribes", lambda: fam.tribes(ctx, tw - 1)))
    for w in [2, 3, 4, 6, 8, 10]:
        if w >= d:
            continue
        m = max(1, int(round(math.log(2) * 2 ** w)))
        F.append((f"random DNF width {w}, {m} terms", "dnf", lambda w=w, m=m: fam.random_dnf(ctx, w, m, rng)))
        m2 = max(1, int(round(0.1 * 2 ** w)))
        F.append((f"random DNF width {w}, {m2} terms (sparse)", "dnf",
                  lambda w=w, m2=m2: fam.random_dnf(ctx, w, m2, rng)))
    low9, high9 = list(range(1, 10)), list(range(n - 9, n))
    low12, high12 = list(range(1, 13)), list(range(n - 12, n))
    F.append(("junta: maj of digits 1..9", "junta-low", lambda: fam.junta_threshold(ctx, low9, 5)))
    F.append(("junta: >=7 of digits 1..9", "junta-low", lambda: fam.junta_threshold(ctx, low9, 7)))
    F.append(("junta: random monotone, digits 1..12", "junta-low",
              lambda: fam.junta_random_monotone(ctx, low12, rng)))
    F.append(("junta: maj of top 9 digits", "junta-high", lambda: fam.junta_threshold(ctx, high9, 5)))
    F.append(("junta: >=7 of top 9 digits", "junta-high", lambda: fam.junta_threshold(ctx, high9, 7)))
    F.append(("junta: random monotone, top 12 digits", "junta-high",
              lambda: fam.junta_random_monotone(ctx, high12, rng)))
    s = n // 2
    hl, hh = s - 1, n - s
    F.append(("AND: low half >= med, high half >= med", "and-thr",
              lambda: fam.and_thresholds(ctx, math.ceil(hl / 2), math.ceil(hh / 2))))
    F.append(("AND: low half >= med+2, high half >= med-2", "and-thr",
              lambda: fam.and_thresholds(ctx, math.ceil(hl / 2) + 2, math.ceil(hh / 2) - 2)))
    F.append(("AND: low half >= med-2, high half >= med+2", "and-thr",
              lambda: fam.and_thresholds(ctx, math.ceil(hl / 2) - 2, math.ceil(hh / 2) + 2)))
    F.append(("OR: low half >= med+1, high half >= med+1", "and-thr",
              lambda: fam.and_thresholds(ctx, math.ceil(hl / 2) + 1, math.ceil(hh / 2) + 1, op="or")))
    F.append(("quadratic: sum x_j x_{j+1} >= (n-2)/4", "other",
              lambda: fam.quad_threshold(ctx, math.ceil((n - 2) / 4))))
    for k in [2, 3, 4, 5, 6]:
        F.append((f"upclose primes |p|<={k}", "upclose-P", lambda k=k: fam.upclose_small_primes(ctx, k)))
        F.append((f"upclose odd composites |x|<={k}", "upclose-C", lambda k=k: fam.upclose_small_composites(ctx, k)))
    for ell in [d // 2 - 1, d // 2, (d + 1) // 2]:
        F.append((f"adv: layer {ell} primes + above", "adv+", lambda ell=ell: fam.layer_plus(ctx, ell)))
        F.append((f"adv: layer {ell} primes + above, 2-layer", "adv+", lambda ell=ell: fam.layer_plus2(ctx, ell)))
        F.append((f"adv: layer {ell} composites + above", "adv-", lambda ell=ell: fam.layer_minus(ctx, ell)))
        F.append((f"adv: layer {ell} composites + above, 2-layer", "adv-",
                  lambda ell=ell: fam.layer_minus2(ctx, ell)))
    # far-tail adversarial: primes of a high layer + everything above
    for a in [1.0, 2.0]:
        ell = min(d - 1, math.ceil(d / 2 + a * math.sqrt(d) / 2))
        F.append((f"adv: layer {ell} (a={a:g}) primes + above", "adv+tail", lambda ell=ell: fam.layer_plus(ctx, ell)))
        F.append((f"adv: layer {ell} (a={a:g}) composites + above", "adv-tail",
                  lambda ell=ell: fam.layer_minus(ctx, ell)))
    return F


def run(n):
    t0 = time.time()
    ctx = fam.Ctx(n)
    rng = np.random.default_rng(20261205 + n)
    rows = []
    for name, kind, builder in build_families(ctx, rng):
        f = builder()
        st = mpnt.stats(ctx.LD, f)
        del f
        if st["count"] == 0:
            continue
        row = dict(name=name, kind=kind)
        for k in ["mu", "R", "E", "I", "count", "nprimes_f", "DL", "UL", "DL_pred", "UL_pred", "S1_rhs", "S2_rhs",
                  "dD", "dU", "S2_slack", "s1hat"]:
            row[k] = float(st[k])
        row["S1_ok"] = bool(st["S1_ok"])
        row["S2_ok"] = bool(st["S2_ok"])
        rows.append(row)
        print(f"n={n} {name:52s} mu={st['mu']:.4g} R={st['R']:.5f} E={st['E']:+.3e} I={st['I']:.3f} "
              f"S1={st['S1_ok']} S2={st['S2_ok']} dD/n={st['dD'] / n:+.2e} dU/n={st['dU'] / n:+.2e}", flush=True)
    # layer histogram of Lambda on odd numbers (all digit-sum thresholds at once)
    H = np.bincount(1 + np.bitwise_count(ctx.LD.X >> 1).astype(np.int64), weights=ctx.LD.L, minlength=n + 1)
    C = np.array([math.comb(n - 1, k - 1) if k >= 1 else 0 for k in range(n + 1)], dtype=np.float64)
    layers = [dict(k=k, count=C[k], sumL=float(H[k]), local_ratio=float(H[k] / (2 * C[k])) if C[k] else None)
              for k in range(n + 1)]
    with open(os.path.join(OUT, f"families_n{n}.json"), "w") as fh:
        json.dump(dict(n=n, rows=rows, layers=layers, psi=ctx.LD.psi, pi=ctx.LD.pi), fh, indent=1)
    print(f"n={n} done in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        run(int(a))
