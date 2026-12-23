#!/usr/bin/env python3
"""Audit of paper p151 version B, Lemma 15 (transport for approximate solutions) and Proposition 8 for q=2.
Part A: formula for R(v) on a chain (q=2) against the definition (3.1), brute force on integer chains with (C1),(C2).
Part B: explicit constants: all constants C in the proof of Lemma 15 are computed, and (c_*, J_*, c_2) are found for which
        every inequality that is stated in Step 6 holds, for all even J >= J_*.
Part C: the resonant system itself with data and equation perturbed, zeta_0 + J zeta_1 = K c_2 eta^2, adversarial errors."""
import numpy as np, itertools, sys
rng = np.random.default_rng(15)

def rhs(y, J, nu):
    """R(v) for y=(z_0..z_J, al_1..al_J, be_1..be_J, g_1..g_J)"""
    z = y[:J+1]; B = y[J+1:2*J+1]; C = y[2*J+1:3*J+1]; D = y[3*J+1:]; I = np.abs(y)**2; p1 = nu*I.sum(); p2 = nu*(I**2).sum()
    r = (6*p1**2-3*p2-6*p1*I+4*I**2)*y; zr, zm = z[1:], z[:-1]
    r[1:J+1] += 6*D.conj()**2*B*C*zm; r[:J] += 6*D**2*B.conj()*C.conj()*zr
    r[J+1:2*J+1] += 6*D**2*zr*zm.conj()*C.conj(); r[2*J+1:3*J+1] += 6*D**2*zr*zm.conj()*B.conj(); r[3*J+1:] += 12*D.conj()*zr.conj()*zm*B*C
    return r

def partA():
    print('Part A: formula for R(v), q=2, against the definition')
    for J, ab, M0 in ((1, [(7, 3)], 100), (2, [(1301, 437), (911, 263)], 6007), (2, [(5711, 11003), (17011, 6101)], 77003)):
        f = [M0]; al = []; be = []; g = []
        for a, b in ab: M = f[-1]+(a-b)**2; f.append(M); al.append(M-b*b); be.append(M-a*a); g.append(M-(a*a-a*b+b*b))
        modes = f+al+be+g
        for nu, kap in ((1, 1), (2, 1), (2, -1)):
            y = rng.normal(size=4*J+1)+1j*rng.normal(size=4*J+1); v = dict(zip(modes, y))
            if len(set(modes+[-m for m in modes])) < 8*J+2: print('  degenerate chain'); continue
            if nu == 2: v.update({-m: kap*c for m, c in zip(modes, y)})
            tr = {}
            for t in itertools.product(v, repeat=3): k = (sum(t), sum(x*x for x in t)); tr[k] = tr.get(k, 0)+v[t[0]]*v[t[1]]*v[t[2]]
            out = np.array([sum(tr.get((p+q+n, p*p+q*q+n*n), 0)*np.conj(v[p]*v[q]) for p in v for q in v) for n in modes])
            # anything outside Lambda_* ?
            outside = 0
            for (S, Q), c in tr.items():
                for p in v:
                    for q in v:
                        n = S-p-q
                        if n not in v and n*n == Q-p*p-q*q: outside += 1
            print('  J=%d %s nu=%d kappa=%+d: relative difference %.1e; terms outside Lambda_*: %d' % (J, ab, nu, kap, np.abs(out-rhs(y, J, nu)).max()/np.abs(out).max(), outside))

def constants(c, J0, c2, nu, verbose=False):
    """explicit version of the proof of Lemma 15; everything in units of eta^2; valid for every even J>=J0"""
    ka = 3*c2                                   # |quantity (3.7)-value| <= 3 zeta <= 3 c2 eta^2  (3 zeta_0 at time 0, 8 zeta_1 J/240 later)
    e2 = (c/J0)**2; et = c/J0; s = 1+ka         # eta^2<=e2;  ||y||^2<=s eta^2
    l = (1+6*ka)*(1+3*e2)                       # |sqrt(I_al I_be) I_g -1| <= l eta^2
    n = nu**2.5*s**1.5*(6*3*(1+ka*e2)+s*e2/J0)  # gamma^-1 ||N|| <= n J eta^3
    p = (6*nu*(3+3*ka*e2+s*e2/J0)*(6*s+4*ka)+(4*2*(3*s+2*ka)*(2+4*e2)+36.5*s/2+2.1*c2)/J0)/6   # |Psi_j'-Psi_{j-1}'|/6 <= p J eta^2
    eX = 2*l*s*e2+2*s**.5*n*c*c+s**.5*c2*et/3
    IG = (2*p*s*c*c+4*s**.5*n*c*c)/40+8*l*s*c*et/40+s**.5*c2*et/60          # integral of the error of G' over [0,J/40]
    e0 = 2*l*s*e2+2*s**.5*n*c*c/J0+c2*et/3
    x1 = 2*s+eX; X0 = c2**2*c*et                                           # |X'|<=x1, X(0)<=J zeta_0^2
    m = (X0/J0+x1/40)/(0.5-1/J0); M = m/5
    y0 = s+e0; Y = 2*((1-2*c2)/2-1.5/8)
    g1 = Y-4*c2-M-IG; g0 = 4*c2+M+IG
    Xend = lambda J: (J/40-.5)*.5-1/16-J/40*eX
    conds = {"|w_n|<2 and first statement: 3 zeta<=1e-3 eta^2": ka <= 1e-3, "|X'|<=3": x1 <= 3, 'm<=10/40': m <= .25, "(|y0|^2)'>=-3/2": y0 <= 1.5, 'int 2|y0|^2>=9/16': Y >= 9/16, 'G>=1/2': g1 >= .5, 'G>=-1/8': g0 <= 1/8, 'X>=J/200': Xend(J0) >= J0/200 and .5/40-eX/40 >= 1/200}
    if verbose:
        print("  nu=%d c_*=%.4g J_*=%d c_2=%.1e: n=%.1f p=%.1f; |X'|<=%.4f, m<=%.4f, int 2|y0|^2>=%.4f, G>=%.4f, G>=-%.4f, X/J>=%.5f" % (nu, c, J0, c2, n, p, x1, m, Y, g1, g0, Xend(J0)/J0))
    conds_only = conds; constants.last = dict(l=l, n=n, p=p, s=s, eX=eX, e0=e0); return conds_only
def partB():
    print('Part B: explicit constants')
    for nu in (1, 2):
        for J0 in (100, 1000):
            best = 0
            for c in np.arange(0.001, 0.2, 0.0005):
                if all(constants(c, J0, 3e-4, nu).values()): best = c
            print('  nu=%d, J_*=%d, c_2=3e-4: all inequalities of Step 6 hold for c_* up to %.4f' % (nu, J0, best))
    for nu in (1, 2): cd = constants(0.02, 100, 3e-4, nu, True); print('     ', cd if not all(cd.values()) else 'all %d conditions hold' % len(cd))

def partD():
    print("Part D: the bounds of Steps 3-5 of the proof with the explicit constants, at random states that satisfy (6.19); largest value of actual/allowed")
    for J, nu, c in ((100, 1, .02), (100, 2, .02), (400, 2, .02), (100, 1, .5), (100, 2, .5)):
        c2 = 3e-4; constants(c, J, c2, nu); k = constants.last; eta = c/J; ze = c2*eta**2; z1 = ze/J; mx = np.zeros(7)
        lam = np.array([1. if i <= J/2 else 2*(J-i)/J for i in range(1, J+1)]); chi = np.concatenate([[0], np.cumsum(lam)])
        for trial in range(1500):
            kind = trial % 5; z = rng.normal(size=J+1)+1j*rng.normal(size=J+1)
            if kind == 1: z = np.exp(-1j*np.pi/2*np.arange(J+1)*rng.choice([1, -1]))*np.exp(-((np.arange(J+1)-rng.uniform(0, J))/rng.uniform(1, J/3))**2)
            if kind == 2: z = z*(rng.random(J+1) < 3/J); z[0] += 1e-3
            if kind == 3: z = z*np.exp(-np.arange(J+1)/rng.uniform(.2, 5))
            if kind == 4: z = z*np.exp(-(J-np.arange(J+1))/rng.uniform(.2, 5))
            z *= eta/np.linalg.norm(z)*np.sqrt(1+3*c2*rng.uniform(-1, 1)); Tr = np.cumsum((np.abs(z)**2)[::-1])[::-1][1:]
            I = np.concatenate([1-Tr, 1-Tr, 1+2*Tr])+3*ze*rng.uniform(-1, 1, 3*J); ph = rng.uniform(0, 2*np.pi, 3*J)
            y = np.concatenate([z, np.sqrt(I)*np.exp(1j*ph)]); e = rng.normal(size=4*J+1)+1j*rng.normal(size=4*J+1)
            if trial % 2: e = e*(rng.random(4*J+1) < 2/J); e[rng.integers(J+1)] += 1
            e *= z1/np.abs(e).sum()/nu; F = (rhs(y, J, nu)+e)/6           # i dy/dtau
            dphi = -(F[J+1:]*np.exp(-1j*ph)).real/np.sqrt(I); jump = dphi[:J]+dphi[J:2*J]-2*dphi[2*J:]; Psi = np.concatenate([[0], np.cumsum(ph[:J]+ph[J:2*J]-2*ph[2*J:])])
            Y = np.exp(-1j*Psi)*z; iY = np.exp(-1j*Psi)*F[:J+1]+np.concatenate([[0], np.cumsum(jump)])*Y         # i Y' = e^{-i Psi} i z' + Psi' Y
            p1 = nu*I.sum(); p2 = nu*(I**2).sum(); h = np.sqrt(I[:J]*I[J:2*J])*I[2*J:]; lin = 3*(2*p1**2-p2)*Y; lin[1:] += 6*h*Y[:-1]; lin[:-1] += 6*h*Y[1:]
            N = 6*(np.exp(-1j*Psi)*(F[:J+1]-e[:J+1]/6))-lin
            w = 2*(Y[1:].conj()*Y[:-1]).imag; G = (lam*w).sum(); dY = -1j*iY; dX = 2*(chi*(Y.conj()*dY).real).sum()
            dG = (lam*2*(dY[1:].conj()*Y[:-1]+Y[1:].conj()*dY[:-1]).imag).sum(); m = (np.abs(Y[J//2-1:])**2).sum(); y0 = abs(Y[0])**2; dy0 = 2*(Y[0].conj()*dY[0]).real
            eG = (2*k['p']*k['s']+4*k['s']**.5*k['n'])*J*eta**2+8*k['l']*k['s']*eta**2+2/3*k['s']**.5*c2*eta/J
            mx = np.maximum(mx, [np.abs(h-1).max()/(k['l']*eta**2), np.linalg.norm(N)/6/(k['n']*J*eta**3), np.abs(jump).max()/(k['p']*J*eta**2), abs(dX-G)/(k['eX']*eta**2), (2*y0-8/J*m-dG)/(eG*eta**2), (-2*abs(Y[0]*Y[1])-dy0)/(k['e0']*eta**2), abs(G)/(2*k['s']*eta**2)])
        print('  J=%d nu=%d c_*=%.2f: |sqrt(I_a I_b)I_g-1| %.3f, |N| %.3f, |Psi_j\'-Psi_(j-1)\'| %.3f, |X\'-G| %.3f, G\' from below %.3f, (|y_0|^2)\' from below %.3f, |G| %.3f' % ((J, nu, c)+tuple(mx)), flush=True)

def run(J, nu, eta, zeta, mode, T, nst):
    y = np.ones(4*J+1, complex); y[:J+1] = 0; y[0] = eta; j = np.arange(J+1); z0 = zeta/2; z1 = zeta/2/J
    if zeta:
        if mode == 'random': d = rng.normal(size=4*J+1)+1j*rng.normal(size=4*J+1); y = y+d*z0/np.abs(d).sum()/nu
        else: y[0] -= z0/nu/2; y[1] += 1j*z0/nu/2         # less mass at 0 and a current in the wrong direction (G(0)<0)
    ph = np.exp(2j*np.pi*rng.random(4*J+1)); P1 = nu*(3*J+eta**2); P2 = nu*(3*J+eta**4); om = np.full(4*J+1, 6*P1**2-3*P2); om[J+1:] += -6*P1+4
    def F(y, t):
        r = rhs(y, J, nu)
        if zeta:
            if mode == 'random': r = r+z1/nu*ph/len(ph)
            else:                                        # pushes sum j|z_j|^2 down as fast as possible
                k = int(np.argmax(j*np.abs(y[:J+1]))); k = k if y[k] != 0 else J; e = np.zeros_like(y); e[k] = -1j*np.exp(1j*np.angle(y[k]))*z1/nu; r = r+e
        return -1j*(r-om*y)
    h = T/nst
    for i in range(nst):
        k1 = F(y, 0); k2 = F(y+h/2*k1, 0); k3 = F(y+h/2*k2, 0); k4 = F(y+h*k3, 0); y = y+h/6*(k1+2*k2+2*k3+k4)
    a = np.abs(y[:J+1])**2; I = np.abs(y[J+1:])**2; Tr = np.cumsum(a[::-1])[::-1][1:]
    dev = max(np.abs(I[:J]-1+Tr).max(), np.abs(I[J:2*J]-1+Tr).max(), np.abs(I[2*J:]-1-2*Tr).max())
    return a.sum()/eta**2-1, (j*a).sum()/(J*eta**2), dev
def partC():
    print('Part C: Lemma 15 at t_*=J/240: sum|z|^2/eta^2-1 (allowed 1e-3), sum j|z_j|^2/(J eta^2) (needed 1/200=0.005), largest deviation in (6.19) / zeta')
    for J, nu, c, c2K, mode in ((100, 1, .02, 0, '-'), (100, 1, .02, 1, 'random'), (100, 1, .02, 1, 'adverse'), (100, 2, .02, 1, 'adverse'), (400, 1, .02, 1, 'adverse'), (400, 2, .02, 1, 'adverse'), (400, 1, .5, 1, 'adverse'), (400, 2, .5, 1, 'adverse'), (100, 1, .02, 1e2, 'adverse'), (400, 1, .02, 1e3, 'adverse'), (400, 2, .02, 1e3, 'adverse')):
        eta = c/J; ze = c2K*3e-4*eta**2; a, b, d = run(J, nu, eta, ze, mode, J/240, max(400, 4*J))
        print('  J=%d nu=%d c_*=%.2f zeta=%.0e c_2 eta^2 %-8s: %+.1e  %.5f  %s' % (J, nu, c, c2K, mode, a, b, '%.2f' % (d/ze) if ze else '%.1e (absolute)' % d), flush=True)
    print('Numbers quoted in the paper (Sections 7 and Provenance), quotient of the two sides of (3.10) at t_*=J/240:')
    print('  eta=1/(2J), J=50,100,200,400:', ['%.2f' % (160*run(J, 1, .5/J, 0, '-', J/240, max(400, 4*J))[1]) for J in (50, 100, 200, 400)], '(paper: 4.0, 5.3, 6.0, 6.4)')
    for k in (4, 16, 32): print('  eta=%d/J, J=100,200,400:' % k, ['%.2f' % (160*run(J, 1, k/J, 0, '-', J/240, max(2000, 16*J))[1]) for J in (100, 200, 400)], {4: '(paper: about 2.8)', 16: '(paper: less than 0.6)', 32: '(paper: less than 0.25)'}[k], flush=True)
if __name__ == '__main__': partA(); partB(); partD(); partC()
