"""Random test of (b), (c), Corollary 4 (auditor's own program).

For several maps A: random even potentials with c_{k_u}, c_{k_s} = +-1 that satisfy ALL conditions in (b).
crit.zeros decides exactly whether (c) predicts a zero. Then lyap.c is used:
  predicted zero   -> L at the predicted energies, and the minimum over E of L (is it at the predicted energy?)
  no zero predicted -> the minimum over E of L (coarse grid, refinement at the six lowest separated minima).
"""
import random, sys, json, time
from fractions import Fraction as Fr
from itertools import product
import numpy as np
from crit import Aut, cosines, cond_b, zeros, extremes, in_lattice, box
from numerics import lyap, supnorm_bound

MAPS = [(2, 1, 1, 1), (3, 1, -1, 0), (2, 1, 3, 2), (1, 1, 2, 3), (3, 2, 4, 3), (0, 1, -1, 5),
        (-2, -1, -1, -1), (0, 1, -1, -3), (-2, 1, 3, -2)]


def pairs(A, R=3):
    ks = [k for k in product(range(-R, R + 1), repeat=2) if k != (0, 0)]
    out = []
    for ku in ks:
        if A.u(ku).sign() <= 0:
            continue
        if A.t > 0 and not in_lattice(A, (2 * ku[0], 2 * ku[1])):
            continue
        for k in ks:
            if A.s(k).sign() <= 0:
                continue
            wu, ws = A.u(ku), A.s(k)
            if not (abs(A.s(ku)) * A.absmu <= ws and abs(A.u(k)) * A.absmu <= wu):
                continue
            if in_lattice(A, (k[0] - ku[0], k[1] - ku[1])) or in_lattice(A, (k[0] + ku[0], k[1] + ku[1])):
                out.append((ku, k))
    return out


def inner(A, ku, ks, R=4):
    wu, ws = A.u(ku), A.s(ks)
    res = []
    for k in product(range(-R, R + 1), repeat=2):
        if k > (0, 0) and abs(A.u(k)) < wu and abs(A.s(k)) < ws:
            res.append(k)
    return res


def minimum(m, f, step=0.01, N=300000, seed=1, nbest=6):
    B = supnorm_bound(f, 1.0) + 2.0
    n = int(2 * B / step) + 1
    r = lyap(m, f, 1.0, (n, -B, B), N, 1, seed)
    L = r[:, 1]
    order = np.argsort(L)
    chosen = []
    for i in order:
        if all(abs(r[i, 0] - e) > 5 * step for e in chosen):
            chosen.append(r[i, 0])
            if len(chosen) == nbest:
                break
    best = None
    for E0 in chosen:
        h = 3 * step
        for _ in range(4):
            rr = lyap(m, f, 1.0, (33, E0 - h, E0 + h), 600000, 1, seed + 7)
            j = int(np.argmin(rr[:, 1]))
            E0 = rr[j, 0]
            h /= 8
        fin = lyap(m, f, 1.0, [E0], 2000000, 2, seed + 100)
        if best is None or fin[0, 1] < best[1]:
            best = (float(fin[0, 0]), float(fin[0, 1]), float(fin[0, 2]))
    return best


def show(f):
    return " ".join("%s:%s" % (k, c) for k, c in sorted(f.items()) if k > (0, 0))


if __name__ == "__main__":
    nno, nyes, sd = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
    rng = random.Random(sd)
    COEF = [Fr(1), Fr(-1), Fr(1), Fr(-1), Fr(1, 2), Fr(-1, 2), Fr(2), Fr(-2), Fr(1, 3), Fr(3, 2)]
    for m in MAPS:
        A = Aut(*m)
        P = pairs(A)
        no = yes = tried = 0
        t0 = time.time()
        print("### A =", m, "trace", A.t, " admissible pairs (k_u,k_s) with entries <= 3:", len(P), flush=True)
        if not P:
            continue
        seen = set()
        while (no < nno or yes < nyes) and time.time() - t0 < 240 and tried < 6000:
            tried += 1
            ku, ks = rng.choice(P)
            I = inner(A, ku, ks)
            s1 = rng.choice([1, -1])
            s2 = s1 if A.t > 0 else rng.choice([1, -1])
            if ku in (ks, (-ks[0], -ks[1])):
                s2 = s1
            terms = {ku: Fr(s1), ks: Fr(s2)}
            for k in rng.sample(I, min(len(I), rng.choice([0, 1, 1, 2, 2, 2, 3, 3]))):
                kk = (-k[0], -k[1])
                if k not in terms and kk not in terms:
                    terms[k] = rng.choice(COEF)
            if (-ks[0], -ks[1]) == ku or ks == ku:
                terms = {k: c for k, c in terms.items() if k != ks} if ks != ku else terms
            f = cosines(terms)
            key = tuple(sorted(f.items()))
            if key in seen:
                continue
            seen.add(key)
            c = cond_b(A, f)
            if not c["all"]:
                continue
            z = zeros(A, f)
            if z and yes < nyes:
                yes += 1
                Es = sorted(set(e for _, e, _ in z))
                r = lyap(m, f, 1.0, Es, 2000000, 2, 5)
                b = minimum(m, f)
                print("ZERO  ku=%s ks=%s f: %s | predicted E: %s | L there: %s | min over E: %.6f at %.5f" % (
                    c["ku"], c["ks"], show(f), [round(e, 6) for e in Es], ["%.6f" % x for x in r[:, 1]], b[1], b[0]), flush=True)
            elif not z and no < nno:
                no += 1
                b = minimum(m, f)
                print("NONE  ku=%s ks=%s f: %s | min over E: %.6f at %.5f" % (c["ku"], c["ks"], show(f), b[1], b[0]), flush=True)
        print("   tried", tried, "none", no, "zero", yes, "time %.0fs" % (time.time() - t0), flush=True)
