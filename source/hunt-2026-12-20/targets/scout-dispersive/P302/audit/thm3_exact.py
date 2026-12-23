# Exact integer checks for Theorem 3 (independent code; no complex arithmetic).
# A. Lemma 3.3 and formula (4.2) of P291: for the cone S_p = {l in F_p^d : |l|^2 = 0} and N_c(k) = #{l in S_p : k.l = c}
#    the cone is invariant under F_p^*, so N_c is constant for c != 0 and sum_{l in S_p} e(k.l/p) = N_0(k) - N_1(k).
#    Compare with chi p^{d/2-1}(p 1_{|k|^2=0} - 1) + p^{d-1} 1_{k=0}, chi = (-1/p)^{d/2}, for even d; for odd d and |k|^2 = 0, k != 0: 0.
# B. Global version: sum_{l in S_p^*} f_lambda(2 pi l/p) for true lambda divisible by p, by summing over all lattice points.
# C. Counts behind D_Q (Lemma 3.1), multiplicativity, all residues.
# D. r_3(lambda)/lambda^{1/2} and r_4(lambda)/lambda along multiples of Q: the average over lambda <= X is omega_d D_Q-like and the maximum grows.
import itertools
import math
from fractions import Fraction as Fr
import numpy as np


def cone(p, d):
    """all l in F_p^d with |l|^2 = 0, as an int array (built by splitting d = a + b)"""
    a = d // 2
    b = d - a
    A = np.array(list(itertools.product(range(p), repeat=a)), dtype=np.int64)
    B = np.array(list(itertools.product(range(p), repeat=b)), dtype=np.int64)
    na = (A ** 2).sum(1) % p
    nb = (B ** 2).sum(1) % p
    out = []
    for r in range(p):
        ia = np.nonzero(na == r)[0]
        ib = np.nonzero(nb == (-r) % p)[0]
        if len(ia) and len(ib):
            out.append(np.hstack([np.repeat(A[ia], len(ib), 0), np.tile(B[ib], (len(ia), 1))]))
    return np.vstack(out)


def legendre(a, p):
    a %= p
    return 0 if a == 0 else (1 if pow(a, (p - 1) // 2, p) == 1 else -1)


print("A. character sums over the cone (exact)")
rng = np.random.default_rng(7)
for d, primes in [(4, (3, 5, 7, 11, 13)), (6, (3, 5, 7, 11, 13)), (8, (3, 5, 7)), (3, (3, 5, 7, 13)), (5, (3, 5, 7, 13))]:
    for p in primes:
        S = cone(p, d)
        size = len(S)
        chi = legendre(-1, p) ** (d // 2)
        # test vectors: zero, vectors on the cone, vectors off the cone (all of F_p^d if small)
        if p ** d <= 3000:
            K = np.array(list(itertools.product(range(p), repeat=d)), dtype=np.int64)
        else:
            on = S[rng.integers(0, size, 40)]
            off = rng.integers(0, p, (60, d))
            K = np.vstack([np.zeros((1, d), dtype=np.int64), on, off])
        ok = True
        n_on = 0
        for k in K:
            cnt = np.bincount((S @ k) % p, minlength=p)
            assert (cnt[1:] == cnt[1]).all()
            val = int(cnt[0] - cnt[1])
            k2 = int((k ** 2).sum() % p)
            zero = not (k % p).any()
            n_on += (k2 == 0) and not zero
            if d % 2 == 0:
                pred = chi * p ** (d // 2 - 1) * (p * (k2 == 0) - 1) + (p ** (d - 1) if zero else 0)
                ok &= (val == pred)
            else:
                if k2 == 0:
                    ok &= (val == (p ** (d - 1) if zero else 0))
        print(f"  d={d} p={p:2d} p mod 4={p%4} |S_p|={size} chi={chi if d%2==0 else 'n/a'} tested {len(K)} k ({n_on} on the cone, k!=0): formula {'OK' if ok else 'FAILS'}"
              + (f"; min over |k|^2=0 of sum over S_p^* = {chi*p**(d//2-1)*(p-1)-1}, p^(d/2)/2 = {p**(d//2)/2}" if d % 2 == 0 else ""))
        assert ok


def lattice(d, lam):
    """all k in Z^d with |k|^2 = lam"""
    r = math.isqrt(lam)
    if d == 1:
        return [(s,) for s in ({r, -r}) if r * r == lam]
    out = []
    for a in range(-r, r + 1):
        for rest in lattice(d - 1, lam - a * a):
            out.append((a,) + rest)
    return out


print("B. sum over l in S_p^* of f_lambda(2 pi l/p), lattice points by enumeration, exact")
for d, lam, ps in [(4, 65, (5, 13)), (4, 325, (5, 13)), (6, 65, (5, 13)), (6, 45, (3, 5)), (6, 21, (3, 7)), (6, 30, (3, 5))]:
    pts = np.array(lattice(d, lam), dtype=np.int64)
    r = len(pts)
    for p in ps:
        S = cone(p, d)
        S = S[S.any(axis=1)]
        chi = legendre(-1, p) ** (d // 2)
        kk, mult = np.unique(pts % p, axis=0, return_counts=True)
        tot = 0
        for k, m in zip(kk, mult):
            cnt = np.bincount((S @ k) % p, minlength=p)
            tot += int(m) * int(cnt[0] - cnt[1])
        div = int((~(pts % p).any(axis=1)).sum())
        pred = r * (chi * p ** (d // 2 - 1) * (p - 1) - 1) + p ** (d - 1) * div
        print(f"  d={d} lambda={lam} r_d={r} p={p:2d} chi={chi:2d}: sum={tot} predicted={pred} {'OK' if tot == pred else 'FAIL'};"
              f"  mean of f_lambda/r over S_p^* = {tot/(r*len(S)):.5f}, chi p^(-(d-2)/2) = {chi*p**(-(d-2)/2):.5f}")
        assert tot == pred

print("C. D_Q by exact counting")


def zeros_mod(Q, d):
    c = np.zeros(Q, dtype=object)
    for a in range(Q):
        c[a * a % Q] += 1
    tot = np.zeros(Q, dtype=object)
    tot[0] = 1
    for _ in range(d):
        new = np.zeros(Q, dtype=object)
        for i in range(Q):
            if tot[i]:
                for j in range(Q):
                    if c[j]:
                        new[(i + j) % Q] += tot[i] * c[j]
        tot = new
    return int(tot[0])


D = lambda Q, d: Fr(Q * zeros_mod(Q, d), Q ** d)
for p in (3, 5, 7, 11, 13):
    assert D(p, 4) == 1 + Fr(1, p) - Fr(1, p * p)
    assert D(p * p, 3) == 1 + Fr(1, p) - Fr(1, p * p)
    assert D(p, 3) == 1
    assert D(p, 6) == 1 + legendre(-1, p) ** 3 * (Fr(1, p ** 2) - Fr(1, p ** 3))
print("  D_p(d=4) = D_{p^2}(d=3) = 1 + 1/p - 1/p^2, D_p(d=3) = 1, D_p(d=6) = 1 + chi(p^-2 - p^-3): OK for p = 3,5,7,11,13")
assert D(15, 4) == D(3, 4) * D(5, 4) and D(105, 4) == D(3, 4) * D(5, 4) * D(7, 4)
assert D(225, 3) == D(9, 3) * D(25, 3)
print("  multiplicativity: Q = 15, 105 (d = 4), Q = 225 (d = 3): OK;  D_105(4) =", D(105, 4), " D_225(3) =", D(225, 3))

print("D. true values of r_d along multiples of Q")
X = 6_000_000
R = math.isqrt(X)
sq = np.zeros(X + 1, dtype=np.int64)
for a in range(-R, R + 1):
    sq[a * a] += 1
r2 = np.zeros(X + 1, dtype=np.int64)
for a in range(-R, R + 1):
    r2[a * a:] += sq[: X + 1 - a * a]
r3 = np.zeros(X + 1, dtype=np.int64)
for a in range(-R, R + 1):
    r3[a * a:] += r2[: X + 1 - a * a]
lam = np.arange(X + 1)
om3 = 4 * math.pi / 3
for Q in (1, 9, 225, 11025):
    idx = np.arange(Q, X + 1, Q)
    ratio = r3[idx] / np.sqrt(idx)
    DQ = float(D(Q, 3)) if Q <= 225 else float(D(9, 3) * D(25, 3) * D(49, 3))
    predicted_average = om3 * X ** 1.5 * DQ / Q
    i = ratio.argmax()
    print(f"  d=3 Q={Q:6d}: sum r_3 over multiples <= X / predicted = {r3[idx].sum()/predicted_average:.4f};  max r_3/sqrt(lambda) = {ratio[i]:.3f} at lambda={idx[i]};"
          f"  bound of Lemma 3.1: (1/2) omega_3 D_Q = {om3*DQ/2:.3f};  max >= bound: {ratio[i] >= om3*DQ/2}")
# d = 4: Jacobi r_4(n) = 8 sum_{4 not| d | n} d
Y = 2_000_000
sig = np.zeros(Y + 1, dtype=np.int64)
for m in range(1, Y + 1):
    if m % 4:
        sig[m::m] += m
r4 = 8 * sig
chk = [len(lattice(4, n)) for n in (1, 2, 3, 4, 5, 12, 25, 45)]
assert chk == [int(r4[n]) for n in (1, 2, 3, 4, 5, 12, 25, 45)]
om4 = math.pi ** 2 / 2
for Q in (1, 3, 15, 105, 1155, 15015):
    idx = np.arange(Q, Y + 1, Q)
    ratio = r4[idx] / idx
    DQ = 1.0
    for p in (3, 5, 7, 11, 13):
        if Q % p == 0:
            DQ *= 1 + 1 / p - 1 / p ** 2
    i = ratio.argmax()
    print(f"  d=4 Q={Q:6d}: sum r_4 over multiples <= X / predicted = {r4[idx].sum()/(om4*Y**2*DQ/Q):.4f};  max r_4/lambda = {ratio[i]:.3f} at {idx[i]};"
          f"  (1/2) omega_4 D_Q = {om4*DQ/2:.3f};  max >= bound: {ratio[i] >= om4*DQ/2}")
print("ALL ASSERTIONS PASSED")
