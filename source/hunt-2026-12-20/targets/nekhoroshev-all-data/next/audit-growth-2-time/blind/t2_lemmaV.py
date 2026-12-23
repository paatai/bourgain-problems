#!/usr/bin/env python3
"""Audit of BLIND-GROWTH-TIME.md: resonant system for the chain with four low modes, Lemma V, and the choice of the parameters.
The formulas (4.1)-(4.4) are quoted there from another text; here they are derived again and tested."""
import numpy as np, itertools, random, math
from mpmath import mp, mpf, log10, ceil
rng = np.random.default_rng(7); random.seed(7)

def frequencies(J, B, N):
    """integers D_0*l at a random point of the box of Section 3.4 (with a free N instead of C_1 J^16)"""
    R = 30*N*J*J; Q = 2*N*J; D0 = 2*Q*R; ka = B/J; n0 = [1+j*ka for j in range(J+1)]; et = 1/(30*J**1.5); eq = 1/(2*J**.5)
    n = [round(R*(x+et*random.uniform(-1, 1))) for x in n0]; P = []
    for j in range(J):
        sg = n0[j]+n0[j+1]; w = (ka+math.sqrt(2*ka*sg-ka*ka))/2; be = round(R*(w-ka+et*random.uniform(-1, 1))); sl = round(Q*((w-sg)/(w-ka)+eq*random.uniform(-1, 1)))
        P.append((2*Q*n[j+1]+be*(sl+Q), Q*(n[j]+n[j+1])+(n[j+1]-n[j]+be)*sl-Q*be, 2*Q*n[j]+be*(sl-Q), Q*(n[j]+n[j+1])+(n[j+1]-n[j]+be)*sl+Q*be))
    return D0, [2*Q*x for x in n], P

def RS(b, a, g):
    """right side of the resonant system for l in L_+ : b[0..J], a[j,i]; the other half of L is given by the symmetry"""
    J = len(b)-1; I = np.abs(a)**2; Ib = np.abs(b)**2; M = 2*(I.sum()+Ib.sum()); M2 = 2*((I**2).sum()+(Ib**2).sum()); th = 6*M*M-3*M2
    rb = (th-6*M*Ib+4*Ib**2)*b; ra = (th-6*M*I+4*I**2)*a; z = a[:, 0]*a[:, 1]*(a[:, 2]*a[:, 3]).conj()
    rb[:-1] += 12*b[1:]*z.conj(); rb[1:] += 12*b[:-1]*z; Xb = b[:-1].conj()*b[1:]
    ra[:, 0] += 12*Xb*a[:, 2]*a[:, 3]*a[:, 1].conj(); ra[:, 1] += 12*Xb*a[:, 2]*a[:, 3]*a[:, 0].conj()
    ra[:, 2] += 12*Xb.conj()*a[:, 0]*a[:, 1]*a[:, 3].conj(); ra[:, 3] += 12*Xb.conj()*a[:, 0]*a[:, 1]*a[:, 2].conj()
    return g*rb, g*ra

def partA():
    print('Part A: properties of the frequencies and formula for RS_l by brute force')
    for J, B, N in ((1, 1., 10**6), (2, 1., 10**6), (3, 1., 10**6)):
        D0, n, P = frequencies(J, B, N); Lp = n+[x for p in P for x in p]; L = Lp+[-x for x in Lp]; assert len(set(L)) == 10*J+2 and 0 not in L
        for j in range(J): p = P[j]; assert n[j]+p[0]+p[1] == n[j+1]+p[2]+p[3] and n[j]**2+p[0]**2+p[1]**2 == n[j+1]**2+p[2]**2+p[3]**2
        sq = tr = 0
        for x in itertools.combinations_with_replacement(L, 3):
            s = sum(x); h = sum(t*t for t in x)
            for y in L:
                D = 2*(h-y*y)-(s-y)**2
                if D >= 0 and math.isqrt(D)**2 == D: sq += 1; tr += y in x
        for th in (1, -1):
            b = rng.normal(size=J+1)+1j*rng.normal(size=J+1); a = rng.normal(size=(J, 4))+1j*rng.normal(size=(J, 4)); v = dict(zip(Lp, list(b)+list(a.ravel()))); v.update({-k: th*c for k, c in list(v.items())}); T = {}
            for t in itertools.product(L, repeat=3): k = (sum(t), sum(x*x for x in t)); T[k] = T.get(k, 0)+v[t[0]]*v[t[1]]*v[t[2]]
            br = np.array([sum(T.get((p+q+l, p*p+q*q+l*l), 0)*np.conj(v[p]*v[q]) for p in L for q in L) for l in Lp]); rb, ra = RS(b, a, 1.)
            print('  J=%d theta=%+d: relative error of the formula %.1e; integers DD*D_0^2 that are squares: %d (trivial %d, other %d; chain expected 12J=%d)' % (J, th, np.abs(br-np.concatenate([rb, ra.ravel()])).max()/np.abs(br).max(), sq, tr, sq-tr, 12*J))

def quant(b, a, g):
    z = a[:, 0]*a[:, 1]*(a[:, 2]*a[:, 3]).conj(); X = b[:-1]*b[1:].conj()*z; return z, X, np.sign(g)*X.sum().imag, (np.arange(len(b))*np.abs(b)**2).sum()
def partB():
    print('Part B: (4.1), (4.3), (4.4) against the derivative along -i RS')
    for g in (1., -2.):
        for J in (4, 25):
            b = rng.normal(size=J+1)+1j*rng.normal(size=J+1); a = rng.normal(size=(J, 4))+1j*rng.normal(size=(J, 4)); rb, ra = RS(b, a, g); db, da = -1j*rb, -1j*ra; h = 1e-6
            z, X, V, P = quant(b, a, g); sc = h/np.abs(rb).max(); Vp = (quant(b+sc*db, a+sc*da, g)[2]-quant(b-sc*db, a-sc*da, g)[2])/(2*sc); Pp = 2*(np.arange(J+1)*(b.conj()*db).real).sum()
            I = np.abs(a)**2; Ib = np.abs(b)**2; M = 2*(I.sum()+Ib.sum()); nu = lambda t: -6*M*t+4*t*t
            K = nu(Ib[:-1])-nu(Ib[1:])+nu(I[:, 0])+nu(I[:, 1])-nu(I[:, 2])-nu(I[:, 3]); Rj = 1/I[:, 0]+1/I[:, 1]-1/I[:, 2]-1/I[:, 3]
            F = 12*abs(g)*(np.abs(z)**2*(Ib[:-1]-Ib[1:])).sum()-abs(g)*(K*X.real).sum()-12*abs(g)*(Rj*np.abs(X)**2).sum(); Y = np.concatenate([[0], 24*g*X.imag, [0]])
            e1 = np.abs(2*(b.conj()*db).real-(Y[:-1]-Y[1:])).max()/np.abs(Y).max(); e2 = max(np.abs(2*(a.conj()*da).real[:, i]-(-1 if i < 2 else 1)*Y[1:-1]).max() for i in range(4))/np.abs(Y).max()
            print('  g=%+d J=%d: (4.1) %.0e %.0e, (4.3) %.0e, (4.4) %.0e (relative errors)' % (g, J, e1, e2, abs(Pp-24*abs(g)*V)/abs(Pp), abs(Vp-F)/abs(F)))
def partC():
    print('Part C: Lemma V at t_1=J/(52|g|): sum_{j>=J/12}|b_j|^2/mu (needed 0.1), P/(mu J) (needed 0.21), min V/mu (needed 0.46), |b_J|^2 J^3/mu (allowed 3)')
    for g, J, m, fac in ((1., 20, 1/200, 1), (1., 20, 1/200, 1e8), (-2., 40, 1/200, 1), (-2., 40, 1/200, 1e8), (1., 80, 1/200, 1e8), (1., 160, 1/200, 1e10)):
        mu = m/J**2; eps = fac*mu/(100*J**8); b = np.zeros(J+1, complex); a = np.ones((J, 4), complex); b[0] = np.sqrt(mu/2); b[1] = -1j*np.sign(g)*np.sqrt(mu/2)
        z, X, V0, P0 = quant(b, a, g); assert abs(V0-mu/2) < 1e-15
        b = b-eps*np.exp(1j*np.angle(b+1e-300)); a = a+eps*np.exp(2j*np.pi*rng.random((J, 4)))
        M = 2*((np.abs(a)**2).sum()+(np.abs(b)**2).sum()); M2 = 2*((np.abs(a)**4).sum()); th = 6*M*M-3*M2; sh = np.full((J, 4), th-6*M+4.); mv = 1e9; top = 0; Y = [b, a]
        def F(b, a):
            rb, ra = RS(b, a, g); rb = rb-g*th*b; ra = ra-g*sh*a; k = int(np.argmax(np.arange(J+1)*np.abs(b))); eb = np.zeros(J+1, complex)
            if abs(b[k]) > 0: eb[:] = -1j*np.exp(1j*np.angle(b))*abs(g)*eps*(np.abs(b) > 0)
            return -1j*(rb+eb), -1j*(ra+abs(g)*eps)
        T = J/(52*abs(g)); nst = 60*J; h = T/nst
        for i in range(nst):
            k1 = F(b, a); k2 = F(b+h/2*k1[0], a+h/2*k1[1]); k3 = F(b+h/2*k2[0], a+h/2*k2[1]); k4 = F(b+h*k3[0], a+h*k3[1])
            b = b+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); a = a+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
            if i % 20 == 0: mv = min(mv, quant(b, a, g)[2]/mu); top = max(top, abs(b[J])**2*J**3/mu)
        j0 = math.ceil(J/12); print('  g=%+d J=%d eps=%.0e*mu/(100J^8): %.3f  %.3f  %.3f  %.1e' % (g, J, fac, (np.abs(b[j0:])**2).sum()/mu, quant(b, a, g)[3]/mu/J, mv, top), flush=True)
def partD():
    print('Part D: choice of the parameters in Section 2, c_2=1e-12, C_1=1e40: log10 of T/(A^b delta^-4) must stay bounded; slope; b'); mp.dps = 60; bad = 0; c2 = mpf(10)**-12
    for s in ('3.2', '3.5', '4', '6', '20'):
        sg = mpf(s); bb = (280*sg-6)/(sg-3); row = []
        for A in ('1', '1e10', '1e40', '1e160', '1e640'):
            A = mpf(A); d = mpf('1e-3'); B = 12*(12*2**sg*(1+4**sg)*A**2)**(1/(2*sg)); J = max(20, 1/c2, ceil((800*(2+2*B)**(2*sg))**(1/(sg-3)))); q = 2*(1+B)/mp.sqrt(J); mu = 4*J*q**(2*sg); D = 120*mpf(10)**80*J**35
            r2 = d**2/(2**(sg+1)*(1+4**sg)*D**(2*sg)*mu); T = J/(52*r2**2); ok = J >= 4*(1+B)**2 and J**2*mu <= mpf(1)/200*(1+mpf(10)**-30) and mu >= J**(1-sg) and r2 <= c2*mu*J**-16/D**2
            fin = 2*D**(2*sg)*(B/12)**(2*sg)*r2*mu/12; ok = ok and fin >= A**2*d**2*(1-mpf(10)**-30) and r2*2**sg*D**(2*sg)*2*mu*(1+4**sg) <= d**2*(1+mpf(10)**-30); bad += not ok; row.append((log10(A), log10(T), log10(T)-bb*log10(A)+4*log10(d)))
        print('  sigma=%-4s' % s, ' '.join('%9.1f' % float(r[2]) for r in row), ' slope %.2f  b %.2f' % (float((row[-1][1]-row[-2][1])/(row[-1][0]-row[-2][0])), float(bb)))
    print('  violated inequalities:', bad)
partA(); partB(); partC(); partD()
