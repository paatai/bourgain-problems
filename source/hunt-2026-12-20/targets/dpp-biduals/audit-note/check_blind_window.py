# Test of BLIND-NOTE.md, Sections 5.4-5.6 along one path (own code; 5.2-5.6 are pathwise statements).
# usage: python3 check_blind_window.py
#
# Path: blocks of 10 labels with q_i = eta/10.  In turnover number m the block m falls (|x| = 1-r) while the
# block m+1 rises (|x| = r), 0 <= r <= 1; the signs are arbitrary.  So sum q_i |x_i| = eta all the time.
# With floor al -> 0 the formulas of 5.2, 5.3 give for the falling block  v = 1 (r < 1/2), v = 2(1-r) (r > 1/2),
# for the rising block v = r, and  Psi = (1/2 - r)^+ + r^2/2,  dR = 2(1-r) dr for r > 1/2 (1/4 per turnover).
#
# Part 1: J' random with P(i in J') = q_i.  Every J' has had many bad moments (Z > 2) before the end, but
#         E[G_{J'+k} - G_{J'}] must be close to x_k for small eta, for k in the last block (|x_k| = 1), in the
#         block before it, and in an old block.  Control: the same offset without the term u dR.
# Part 2: adversarial J with very small q_j (so R and Psi do not feel these labels): 3 positive labels rise,
#         3 negative labels rise, the positive ones fall, the negative ones fall, and so on.
#         The offset is pushed up in every cycle; the bounds |u| <= 26, |G| <= 55 must hold.
import math, sys, time
import numpy as np
from numba import njit

RR = 0.9; HH = 1 / (25 - RR)

@njit(cache=False)
def phi(z):
    if z <= 2: return 1.0
    if z >= 3: return 0.0
    s = z - 2
    return 1 - s * s * (3 - 2 * s)

@njit(cache=False)
def dphi(z):
    if z <= 2 or z >= 3: return 0.0
    s = z - 2
    return -6 * s * (1 - s)

@njit(cache=False)
def chi(u):
    s = abs(u) - 1
    if s <= 0: return 1.0
    if s >= 25: return 0.0
    if s < RR: return 1 - HH * s * s / (2 * RR)
    if s <= 25 - RR: return 1 - HH * (s - RR / 2)
    t = 25 - s
    return HH * t * t / (2 * RR)

@njit(cache=False)
def dchi(u):
    s = abs(u) - 1
    if s <= 0 or s >= 25: return 0.0
    if s < RR: d = HH * s / RR
    elif s <= 25 - RR: d = HH
    else: d = HH * (25 - s) / RR
    return -d if u > 0 else d

@njit(cache=False)
def rhs(r, up, u, nA, mA, nB, mB, clock):
    # up: the branch r > 1/2
    vA = 2 * (1 - r) if up else 1.0
    dvA = -2.0 if up else 0.0
    Z = nA * vA + nB * r
    dZ = nA * dvA + nB
    M = mA * (1 - r) + mB * r
    Psi = (0.0 if up else 0.5 - r) + r * r / 2
    dR = 2 * (1 - r) if up else 0.0
    kap = 1 + Psi + dchi(u) * phi(Z) * M
    return -(chi(u) * dphi(Z) * M * dZ + clock * u * dR) / kap

@njit(cache=False)
def turnover(u, nA, mA, nB, mB, clock, K, mx):
    # RK4 on [0,1/2] and [1/2,1]; mx[0] = max |u|, mx[1] = max |G|, mx[2] = max Z
    h = 0.5 / K
    for up in (False, True):
        r0 = 0.5 if up else 0.0
        for k in range(K):
            r = r0 + k * h
            k1 = rhs(r, up, u, nA, mA, nB, mB, clock)
            k2 = rhs(r + h / 2, up, u + h / 2 * k1, nA, mA, nB, mB, clock)
            k3 = rhs(r + h / 2, up, u + h / 2 * k2, nA, mA, nB, mB, clock)
            k4 = rhs(r + h, up, u + h * k3, nA, mA, nB, mB, clock)
            u += h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
            r += h
            vA = 2 * (1 - r) if up else 1.0
            Z = nA * vA + nB * r
            Psi = (0.0 if up else 0.5 - r) + r * r / 2
            G = chi(u) * phi(Z) * (mA * (1 - r) + mB * r) + u * (1 + Psi)
            mx[0] = max(mx[0], abs(u)); mx[1] = max(mx[1], abs(G)); mx[2] = max(mx[2], Z)
    return u

@njit(cache=False)
def part1(eta, T, samples, K, seed):
    np.random.seed(seed)
    q = eta / 10
    dec = math.exp(-quad())                      # u(1)/u(0) for |u| <= 1 and phi' = 0
    mx = np.zeros(3)
    bad = 0.0; late = 0.0; gmax = 0.0; umax = 0.0; ctrl = 0.0
    D = np.zeros((samples, 3))
    old = 60                                     # an old label k: falls 60 turnovers before the end
    u = np.zeros(5)                              # J', J'+k (last block), J'+k (block before), J'+k (old), control
    for s in range(samples):
        u[:] = 0.0
        nA = 0; mA = 0; nz = 0
        nb = 0
        for m in range(T):
            nB = 0; mB = 0
            if np.random.random() > (1 - q) ** 10:
                while nB == 0:
                    nB = 0; mB = 0
                    for i in range(10):
                        if np.random.random() < q:
                            nB += 1
                            mB += 1 if np.random.random() < 0.5 else -1
            last = m == T - 1; prev = m == T - 2; oldB = m == T - 1 - old; oldA = m == T - old
            for c in range(5):
                a = nA; ma = mA; b = nB; mb = mB
                if c == 1 and last: b += 1; mb += 1
                if c == 2:
                    if prev: b += 1; mb += 1
                    if last: a += 1; ma += 1
                if c == 3:
                    if oldB: b += 1; mb += 1
                    if oldA: a += 1; ma += 1
                if a + b <= 2 and (abs(u[c]) <= 1 or c == 4):
                    if c < 4: u[c] *= dec
                else:
                    mx[2] = 0
                    u[c] = turnover(u[c], a, ma, b, mb, 0.0 if c == 4 else 1.0, K, mx)
                    if c == 0:
                        if mx[2] > 2: nb += 1
            nA = nB; mA = mB
        # end: block A has x = 0, v = 0; block B has |x| = v = 1; Psi = 1/2
        G = np.zeros(4)
        for c in range(4):
            Z = nA + (1 if c == 1 else 0); M = mA + (1 if c == 1 else 0)
            G[c] = chi(u[c]) * phi(Z) * M + 1.5 * u[c]
        D[s, 0] = G[1] - G[0]; D[s, 1] = G[2] - G[0]; D[s, 2] = G[3] - G[0]
        bad += nb; late += abs(u[0]) > 0.05; ctrl += abs(u[4]) > 0.5
    return D, bad / samples, late / samples, ctrl / samples, mx

@njit(cache=False)
def quad():
    s = 0.0
    for k in range(2000):
        r = 0.5 + (k + 0.5) / 4000
        s += 2 * (1 - r) / (1 + r * r / 2) / 4000
    return s

@njit(cache=False)
def part2(cycles, K, amp):
    # labels of J with q_j -> 0: R = 0 and Psi = amp (a constant portfolio value of the other labels)
    u = 0.0; um = 0.0; gm = 0.0; km = 9.0
    h = 1.0 / K
    for c in range(cycles):
        sg = 1.0
        for stage in range(4):
            for k in range(K):
                def_r = (k + 0.5) * h
                r0 = k * h; r1 = r0 + h
                if stage == 0:   z0 = 3 * r0; z1 = 3 * r1; M = 3 * def_r
                elif stage == 1: z0 = 3 + 3 * r0; z1 = 3 + 3 * r1; M = 3 - 3 * def_r
                elif stage == 2: z0 = 3 + 3 * min(1, 2 - 2 * r0); z1 = 3 + 3 * min(1, 2 - 2 * r1); M = 3 * (1 - def_r) - 3
                else:            z0 = 3 * min(1, 2 - 2 * r0); z1 = 3 * min(1, 2 - 2 * r1); M = -3 * (1 - def_r)
                Z = (z0 + z1) / 2
                unew = u
                for it in range(2):
                    um1 = u if it == 0 else (u + unew) / 2
                    kap = 1 + amp + dchi(um1) * phi(Z) * M
                    unew = u - chi(um1) * dphi(Z) * M * (z1 - z0) / kap
                u = unew
                km = min(km, kap)
                um = max(um, abs(u)); gm = max(gm, abs(chi(u) * phi(Z) * M + u * (1 + amp)))
    return um, gm, km

ok = True
t0 = time.time()
print("Part 1: random J'; error of (q2) at the end for k in the last block (x_k = 1), the block before (x_k = 0), an old block (x_k = 0)")
prev = None
for eta, T, samples in ((0.3, 300, 40000), (0.1, 3000, 40000), (0.05, 20000, 20000)):
    D, bad, late, ctrl, mx = part1(eta, T, samples, 40, 11)
    e = np.abs(D.mean(0) - np.array([1.0, 0, 0])); se = D.std(0) / math.sqrt(samples)
    print("eta = %-5g %6d turnovers, R(S) = %5.0f: bad turnovers per J' = %5.2f; P(|u(S)| > 0.05) = %.4f; errors %.4f %.4f %.4f (+- %.4f); max|u| = %.2f, max|G| = %.2f; control without clock: P(|u(S)| > 0.5) = %.3f"
          % (eta, T, T / 4, bad, late, e[0], e[1], e[2], se.max(), mx[0], mx[1], ctrl))
    ok &= mx[0] <= 26 and mx[1] <= 55 and (prev is None or e.max() < prev)
    prev = e.max()
ok &= prev < 0.02
print("Part 2: adversarial J (every crossing of [2,3] pushes the offset in the same direction, R = 0)")
for amp in (0.0, 0.9):
    um, gm, km = part2(400, 400, amp)
    print("Psi = %.1f: after 400 cycles max|u| = %.3f (bound 26), max|G| = %.3f (bound 55), min kap = %.3f" % (amp, um, gm, km))
    ok &= um <= 26 and gm <= 55 and km >= 0.75
print("ALL CHECKS PASSED" if ok else "SOME CHECK FAILED", "(%.0f s)" % (time.time() - t0))
sys.exit(0 if ok else 1)
