#!/usr/bin/env python3
"""Audit of GROWTH-2, Lemma 14 and (2.10).

Part A: (2.10) by brute force: Im sum_{n not in L} conj(z_n) R(z)_n = (1/6i) sum (l'-l) m over all relations, random z on a
        random finite set of integers, random subset L (nothing about chains is used).
Part B: the full reduced system (the 4J+1 modes of the chain; formula [G,(2.3)]) at J = 400 with
        (i) a perturbation of the data with sum |z(0)-a(0)| = eps0, (ii) an error term with sum |e_n| = eps1 chosen
        ADVERSARIALLY (it pushes sum_j j|z_j|^2 down, or it is a random phase field), with J*eps1 + eps0 = K*c7*J^-2.
        K = 1 is allowed by (2.13); K = 10^2 ... 10^9 shows how much room there is.
Checks: |sum|z_j|^2 - eta^2| <= 1e-6 eta^2 and sum j|z_j|^2 >= J eta^2/200 at tau_1 = J/80."""
import numpy as np, itertools, sys
rng = np.random.default_rng(14)

def part_A():
    worst = 0
    for trial in range(6):
        X = [int(v) for v in rng.choice(np.arange(-9, 10), size=9, replace=False)]; z = {n: complex(*rng.normal(size=2)) for n in X}; Lset = set(X[:int(rng.integers(2, 7))])
        trip = {}
        for t in itertools.product(X, repeat=3): trip.setdefault((sum(t), sum(v*v for v in t)), []).append(t)
        lhs = 0; rhs = 0; nrel = 0; two = 0
        for key, l in trip.items():
            for a in l:
                pa = z[a[0]]*z[a[1]]*z[a[2]]; la = sum(v not in Lset for v in a)
                for b in l:
                    pb = z[b[0]]*z[b[1]]*z[b[2]]; lb = sum(v not in Lset for v in b); m = pa*pb.conjugate(); nrel += 1
                    if b[2] not in Lset: lhs += m   # conj(z_n) R(z)_n with n = b[2]
                    rhs += (lb - la)*m; two += (la + lb == 2 and la != lb)
        worst = max(worst, abs(lhs.imag - (rhs/6j).real)/abs(lhs)); assert abs((rhs/6j).imag) < 1e-9*abs(rhs) + 1e-9
    print('Part A: (2.10), 6 random cases, last one with %d relations (%d with l+l\'=2, l != l\'): largest relative error %.1e' % (nrel, two, worst))

def rhs_chain(y, J, nu, err):
    """y = (z_0..z_J, B_1..B_J, C, D); R from [G,(2.3)] with p1,p2 computed from y"""
    z = y[:J + 1]; B = y[J + 1:2*J + 1]; C = y[2*J + 1:3*J + 1]; D = y[3*J + 1:]
    I = np.abs(y)**2; p1 = nu*I.sum(); p2 = nu*(I**2).sum(); w = (6*p1**2 - 3*p2) - 6*p1*I + 4*I**2
    r = w*y; zr, zm = z[1:], z[:-1]
    # relation r: {M_r, g, g} <-> {M_{r-1}, alpha, beta}
    r[1:J + 1] += 6*D.conj()**2*B*C*zm; r[:J] += 6*D**2*B.conj()*C.conj()*zr
    r[J + 1:2*J + 1] += 6*D**2*zr*zm.conj()*C.conj(); r[2*J + 1:3*J + 1] += 6*D**2*zr*zm.conj()*B.conj(); r[3*J + 1:] += 12*D.conj()*zr.conj()*zm*B*C
    e = err(y)
    return -1j*(r + e)

def run(J, nu, K, mode, nst):
    eta = 1/(40*J); c7 = 1e-10; tot = K*c7/J**2; eps0 = tot/2 if K else 0; eps1 = tot/2/J if K else 0
    y = np.ones(4*J + 1, complex); y[:J + 1] = 0; y[0] = eta
    if K:
        d = rng.normal(size=4*J + 1) + 1j*rng.normal(size=4*J + 1); y = y + d*eps0/np.abs(d).sum()/nu
    ph = np.exp(2j*np.pi*rng.random(4*J + 1)); j = np.arange(J + 1)
    def err(y):
        if not eps1: return 0
        if mode == 'random': e = ph/len(ph)
        else:  # i z' = ... + e, so d/dtau sum j|z_j|^2 = 2 Im sum j conj(z_j) e_j: choose e to make it as negative as possible, on one mode
            e = np.zeros_like(y); k = int(np.argmax(j*np.abs(y[:J + 1]))); k = k if abs(y[k]) > 0 else J; e[k] = -1j*np.exp(1j*np.angle(y[k]))
        return e*eps1/nu
    # rotating frame: one common phase for the chain modes and one for the low modes.  Every relation has one chain mode and
    # two low modes on each side, so the equations keep their form.
    T = J/80; h = T/nst; P1 = nu*(3*J + eta**2); P2 = nu*(3*J + eta**4); om = np.full(4*J + 1, 6*P1**2 - 3*P2); om[J + 1:] += -6*P1 + 4
    f = lambda y: rhs_chain(y, J, nu, err) + 1j*om*y
    for k in range(nst):
        k1 = f(y); k2 = f(y + h/2*k1); k3 = f(y + h/2*k2); k4 = f(y + h*k3); y = y + h/6*(k1 + 2*k2 + 2*k3 + k4)
    s = (np.abs(y[:J + 1])**2).sum(); m = (j*np.abs(y[:J + 1])**2).sum()
    return s/eta**2 - 1, m/(J*eta**2)

if __name__ == '__main__':
    part_A()
    print('Part B: J, nu, K, kind of error: sum|z_j|^2/eta^2 - 1  (allowed 1e-6);  sum j|z_j|^2/(J eta^2)  (needed 1/200 = 0.005)')
    J = 400
    for nu, K, mode in ((1, 0, '-'), (1, 1, 'random'), (1, 1, 'adverse'), (1, 1e4, 'adverse'), (1, 1e8, 'random'), (1, 1e8, 'adverse'), (1, 1e9, 'adverse'), (2, 1, 'adverse')):
        nst = 6000
        a, b = run(J, nu, K, mode, nst); print('  %d %d %.0e %-8s %+.2e  %.5f' % (J, nu, K, mode, a, b), flush=True)
