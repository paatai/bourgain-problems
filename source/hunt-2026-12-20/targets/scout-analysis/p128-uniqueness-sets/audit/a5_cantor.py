"""Audit check A5 (P128, Theorem 4, Section 7): exact rational test of Step 1 and of the bound of N(b), and the numbers of the two examples.

Step 1/2 test: k = 0 (the general case is the same after scaling), I_0 = (0, 1), ratios eps_1, ..., eps_J (rational, small), eps_j = 0 for j > J.
  eta = sum eps_j^2, q = ceil(log2(1/eta)), theta = 1/(16(q+1)), theta_1 = theta/24.
  * |S_k| >= (3/4)|E_k| is checked by random sampling (exact arithmetic for each sample; sampling error about 0.006);
  * for x in S the point b of the proof is built, and (7.1) is checked exactly for j = 1..J;
  * N(b) = sum over all removed arcs |l|^2/dist(b,l)^2 is computed and compared with 8 eta/theta_1^2.
"""
import math
import random
from fractions import Fraction as Q

random.seed(128)


def run(eps, samples):
    J = len(eps)
    eta = sum(e * e for e in eps)
    q = math.ceil(math.log2(1 / eta))
    th = Q(1, 16 * (q + 1))
    th1 = th / 24
    assert all(e <= Q(1, 8) for e in eps) and q * eta <= Q(1, 64) and q + 4 <= J
    L = [Q(1)]
    for e in eps:
        L.append(L[-1] * (1 - e) / 2)
    good, worst, worstN = 0, Q(10 ** 6), 0.0
    for _ in range(samples):
        x = Q(random.randrange(1, 1 << 80), 1 << 80)
        # position of x with respect to the first q steps
        a, ok, inside = Q(0), x >= th and 1 - x >= th, True
        arcs = []
        for j in range(1, q + 1):
            l0, l1 = a + L[j], a + L[j] + eps[j - 1] * L[j - 1]
            if l0 < x < l1:
                inside = False
                break
            d = l0 - x if x <= l0 else x - l1
            ok = ok and d >= th * L[j - 1]
            arcs.append((l0, l1))
            if x >= l1:
                a = l1
        if not (inside and ok):
            continue
        good += 1
        # b: alternating address inside Q_0 = (a, a + L_q), left, right, left, ...
        path = list(arcs)
        for j in range(q + 1, J + 1):
            l0, l1 = a + L[j], a + L[j] + eps[j - 1] * L[j - 1]
            path.append((l0, l1))
            if (j - q) % 2 == 0:
                a = l1
        # after J steps the set contains the whole interval (a, a + L_J); continue the alternating choice with eps = 0
        b = a + L[J] / 3 if (J - q) % 2 == 0 else a + 2 * L[J] / 3
        for j in range(1, J + 1):
            l0, l1 = path[j - 1]
            d = l0 - b if b <= l0 else b - l1
            assert d >= th1 * L[j - 1], (j, float(d / L[j - 1]), float(th1))
            if j > q:
                assert d >= L[j - 1] / 12
            worst = min(worst, d / (th1 * L[j - 1]))
        assert min(b, 1 - b) >= th1
        if good <= 6:
            N, stack, bf = 0.0, [(0.0, 0)], float(b)
            Lf, ef = [float(t) for t in L], [float(e) for e in eps]
            while stack:
                s, j = stack.pop()
                if j == J:
                    continue
                l0 = s + Lf[j + 1]
                l1 = l0 + ef[j] * Lf[j]
                d = max(l0 - bf, bf - l1)
                N += (ef[j] * Lf[j] / d) ** 2
                stack += [(s, j + 1), (l1, j + 1)]
            bound = 8 * float(eta) / float(th1) ** 2
            assert N <= bound
            worstN = max(worstN, N / float(eta))
    frac = good / samples
    print("  J=%d, q=%d, eta=%.2e: |S_k|/|E_k| = %.3f (claimed >= 0.75);  min dist/(theta_1 L) = %.2f (>= 1);  max N(b)/eta = %.1f (bound %.1e)"
          % (J, q, eta, frac, float(worst), worstN, 8 / float(th1) ** 2), flush=True)


print("A5. Section 7, Step 1 and N(b)")
run([Q(1, 200)] * 17, 4000)
run([Q(1, 150 + 40 * (j % 3)) for j in range(17)], 4000)
run([Q(1, 60) if j == 13 else Q(1, 400) for j in range(17)], 4000)
run([Q(random.randrange(1, 9), 1500) for _ in range(17)], 4000)

print("  constant of Step 1: distance to the removed arc >= (7/16)^2/2 = %.4f >= 1/12 = %.4f" % (49 / 512, 1 / 12))

print("  example of (b): N_i = ceil(exp(5^i)), k = last step of block i:  lower bound of P_k log(1/eta_k)")
import mpmath as mp
mp.mp.dps = 60
for i in range(1, 8):
    logP = mp.mpf(0)
    for r in range(1, i + 1):
        N = mp.ceil(mp.e ** (mp.mpf(5) ** r)) if r <= 3 else mp.e ** (mp.mpf(5) ** r)
        logP += N * mp.log1p(-1 / N) if r <= 3 else -1
    logeta = -(mp.mpf(5) ** (i + 1))                     # eta_k = (1 + tiny)/N_{i+1}
    print("     i = %d:  P_k = %s,  log(1/eta_k) = %s,  product = %s" % (i, mp.nstr(mp.e ** logP, 5), mp.nstr(-logeta, 6), mp.nstr(-mp.e ** logP * logeta, 6)))

print("  example of (a): eps_j = 1/(2 sqrt i) for j = 4^i, 2^-j otherwise:  sum of eps_j^2, P_k, sum of P_j (j <= k)")
P, s2, sP, nxt, i = 1.0, 0.0, 0.0, 4, 1
for j in range(1, 4 ** 11 + 1):
    if j == nxt:
        e = 1 / (2 * math.sqrt(i))
        nxt, i = nxt * 4, i + 1
    else:
        e = 2.0 ** -j if j < 1000 else 0.0
    P *= 1 - e
    s2 += e * e
    sP += P
    if j == nxt // 4 and i % 2 == 0:
        print("     k = 4^%-2d:  sum eps^2 = %.4f,  P_k = %.5f,  sum P_j = %.4g" % (i - 1, s2, P, sP))
