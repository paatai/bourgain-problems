"""Audit of THEOREM-F.md, Lemmas 1 and 2 (own code, does not use sparse/cell_check.py).
s is computed from s = e^{i psi} on the slit (u = -cos psi) and from the root with |s|<=1 elsewhere.
Tests: (a) p(i inf)=1, (b) both bounds, p real on R_e, (c) Hoelder quotient, g odd, p(-conj w)=conj p(w),
Lemma 2: p(w) = 1 + sum_m q(w-m) with q from quadrature of g_0 only, decay |q(w)|(1+|w|^2)."""
import numpy as np
rng = np.random.default_rng(5)

class Cell:
    def __init__(self, e, M, K=4000):
        self.e, self.M = e, M
        self.tau, self.sig = np.tan(np.pi*e/2), np.tan(np.pi*e/4)
        self.T = 2*M/np.pi
        k = 1
        while True:                       # smallest k with cosh >= e^{eM}/4 at r = 1-2^-k
            self.r = 1-2.0**(-k)
            if np.cosh(2*self.T*np.arctan(self.r*self.sig)) >= 0.25*np.exp(e*M): break
            k += 1
        self.norm = np.cosh(2*self.T*np.arctan(self.r*self.sig))
        psi = (np.arange(K)+0.5)*np.pi/K
        self.psi = psi
        self.t = np.arctan(-self.tau*np.cos(psi))/np.pi
        dt = self.tau*np.sin(psi)/(1+(self.tau*np.cos(psi))**2)/np.pi
        self.g = self.P(np.exp(1j*psi)).imag
        self.W = self.g*dt*np.pi/K        # weights: int g_0(x) F(x) dx = sum W F(t)
    def P(self, s):
        rs = self.r*s
        return np.cos(self.T*np.log((1+rs)/(1-rs)))/self.norm
    def s(self, w):
        w = np.asarray(w, dtype=complex)
        c, d = np.cos(np.pi*w), np.sin(np.pi*w)
        # s = -(u - sqrt(u^2-1)), u = d/(tau c); root with |s|<=1 of s^2 + 2us + 1 = 0
        root = np.sqrt(d*d-(self.tau*c)**2)
        s1 = -(self.tau*c)/(d+root); s2 = -(self.tau*c)/(d-root+1e-300)
        s = np.where(np.abs(s1) <= np.abs(s2), s1, s2)
        return s
    def p(self, w):
        return self.P(self.s(w))
    def p_real(self, x):                  # boundary values from above on the real line
        x = np.asarray(x, dtype=float); y = x-np.round(x)
        u = np.tan(np.pi*y)/self.tau
        s = np.empty_like(u, dtype=complex)
        inn = np.abs(u) < 1
        s[inn] = -u[inn]+1j*np.sqrt(1-u[inn]**2)
        uo = u[~inn]; s[~inn] = -np.sign(uo)/(np.abs(uo)+np.sqrt(uo*uo-1))
        return self.P(s)
    def q(self, w):
        w = np.asarray(w, dtype=complex)
        return (self.W[None, :]/(self.t[None, :]-w.reshape(-1, 1))).sum(1).reshape(w.shape)/np.pi

if __name__ == '__main__':
    for e, M in [(0.5, 0.0), (0.5, 2), (0.49, 9), (0.3, 6), (0.2, 15), (0.07, 40), (0.02, 100), (0.9, 5)]:
        c = Cell(e, M)
        x = np.sort(np.concatenate([np.linspace(-.5, .5, 200001), e/2+np.linspace(-1e-3, 1e-3, 2001)*min(1, e)]))
        px = c.p_real(x); R = np.abs(x) >= e/2
        w = rng.uniform(-3, 3, 400)+1j*rng.uniform(0.05, 1.5, 400)
        ser = 1+sum(c.q(w-m) for m in range(-400, 401))
        ser += 2*0  # tail of the series is O(1/400) times int x g_0
        tail = np.abs(c.W@c.t)/np.pi*2/400
        big = c.q(np.array([3+1j, 10+0.1j, -50+2j, 200j, 1000+0j]))
        wb = np.array([3+1j, 10+0.1j, -50+2j, 200j, 1000+0j])
        d = 10.0**(-np.arange(2, 9)); tip = np.array([np.abs(c.p_real(np.array([e/2-h]))-c.p_real(np.array([e/2])))[0]/np.sqrt(h) for h in d])
        print(f'e={e} M={M} r={c.r:.8f} | p(8i)-1={abs(c.p(np.array([8j]))[0]-1):.1e} | sup_R|p|/(4e^-eM)={np.abs(px[R]).max()/(4*np.exp(-e*M)):.3f}'
              f' sup|p|/(4e^(1-e)M)={np.abs(px).max()/(4*np.exp((1-e)*M)):.3f} | max|Im p| on R={np.abs(px[R].imag).max():.1e}'
              f' | odd: {np.abs(c.p_real(x).imag+c.p_real(-x).imag).max()/max(1e-300,np.abs(px).max()):.1e} sym: {np.abs(c.p(-np.conj(w))-np.conj(c.p(w))).max()/np.abs(px).max():.1e}'
              f' | Lemma 2, max error/max|p|: {np.abs(ser-c.p(w)).max()/np.abs(px).max():.1e} (tail {tail/np.abs(px).max():.0e})'
              f' | |q|(1+|w|^2)/max|p|: {(np.abs(big)*(1+np.abs(wb)**2)).max()/np.abs(px).max():.2f} | int g0={c.W.sum():.0e} | Hoelder at tip, spread of quotients: {tip.min():.2e}..{tip.max():.2e}')
