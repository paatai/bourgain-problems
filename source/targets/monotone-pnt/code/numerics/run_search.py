"""Heuristic adversarial searches (NUMERICAL), to compare with the exact optimum (run_exact.py):
  (a) single-flip local search over up-sets from digit-sum threshold starts and from the 2-layer construction;
  (b) layer-synchronous greedy up-closure of primes (generators = points with Lambda > t);
  (c) Lagrangian variants t = 2(1+s) to push R(f) away from 1 at lower density.
Usage: python3 run_search.py n1 n2 ..."""
import json
import math
import os
import sys
import time

import numpy as np

import extra
import families as fam
import mpnt

OUT = os.path.join(mpnt.HERE, "results")


def brief(st):
    return dict(mu=float(st["mu"]), R=float(st["R"]), E=float(st["E"]), I=float(st["I"]))


def run(n):
    t0 = time.time()
    ctx = fam.Ctx(n)
    d = ctx.d
    lam = ctx.LD.dense_odd(np.float64)
    res = dict(n=n, flip={}, greedy={}, lagrange=[])
    for sign, tag in [(+1, "max"), (-1, "min")]:
        w = sign * (lam - 2.0)
        best = None
        starts = [(f"thr l={l}", (ctx.pc >= l).astype(np.uint8)) for l in range(d // 2 - 2, d // 2 + 3)]
        if sign > 0:
            starts += [(f"2layer l={l}", fam.layer_plus2(ctx, l)) for l in (d // 2 - 1, d // 2)]
        else:
            starts += [(f"2layer l={l}", fam.layer_minus2(ctx, l)) for l in (d // 2, (d + 1) // 2)]
        rows = []
        for name, U in starts:
            mv = extra.local_flip(d, w, U)
            st = mpnt.stats(ctx.LD, U, check_monotone=True)
            rows.append(dict(start=name, moves=mv, **brief(st)))
            if best is None or sign * st["E"] > sign * best["E"]:
                best = rows[-1]
            print(f"n={n} flip {tag} from {name}: moves={mv} E={st['E']:+.6f} mu={st['mu']:.4f} R={st['R']:.4f}",
                  flush=True)
            del U
        res["flip"][tag] = dict(rows=rows, best=best)
        # greedy up-closure of the positive points (primes for max, composites for min)
        U = np.zeros(ctx.M, dtype=np.uint8)
        ng = extra.greedy_upclose(d, w.astype(np.float32), U, max(0, d // 2 - 4))
        st = mpnt.stats(ctx.LD, U)
        res["greedy"][tag] = dict(generators=ng, **brief(st))
        print(f"n={n} greedy {tag}: generators={ng} E={st['E']:+.6f} mu={st['mu']:.4f} R={st['R']:.4f}", flush=True)
        del U
    # Lagrangian flips: maximise sum_U (Lambda - t) (high R) or sum_U (t - Lambda) (low R) from threshold starts
    for t, sign in [(2.5, +1), (3.0, +1), (4.0, +1), (1.6, -1), (1.2, -1), (0.8, -1)]:
        w = sign * (lam - t)
        best = None
        for l in range(d // 2 - 1, d // 2 + 6) if sign > 0 else range(d // 2 - 1, d // 2 + 6):
            U = (ctx.pc >= l).astype(np.uint8)
            extra.local_flip(d, w, U)
            st = mpnt.stats(ctx.LD, U)
            val = sign * (st["sumLf"] - t * st["count"])
            if best is None or val > best[0]:
                best = (val, l, brief(st))
            del U
        res["lagrange"].append(dict(t=t, sign=sign, start_l=best[1], **best[2]))
        print(f"n={n} lagrange t={t} sign={sign:+d}: mu={best[2]['mu']:.5f} R={best[2]['R']:.4f} "
              f"E={best[2]['E']:+.5f}", flush=True)
    with open(os.path.join(OUT, f"search_n{n}.json"), "w") as fh:
        json.dump(res, fh, indent=1)
    print(f"n={n} search done in {time.time() - t0:.1f}s", flush=True)


if __name__ == "__main__":
    for a in sys.argv[1:]:
        run(int(a))
