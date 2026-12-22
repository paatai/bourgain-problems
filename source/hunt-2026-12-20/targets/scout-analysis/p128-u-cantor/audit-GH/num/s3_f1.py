"""Independent tests for BLIND-F-1.md.
(1) One-step lemma (Lemma 1) with an own implementation (FFT, 2^21 points): E_0=[0,L_0], Phi_0=iH[b], n small steps, then a step of relative length e.
    Checked: Im=0 on F+, integrals over all gaps, Phi+(0), (3.1), (3.2) off and on F_{3 delta}, (3.3).
(2) (S) without lambda: 2f(x)+t<=f(2x-2e*D), f=log cosh, t=min(x^2,1)/5, x=eY, 0<e<=1/2, Y>=5, 0<=D<=1/4  (used in II.5 of AUDIT-SPARSE.md).
(3) solutions of s_i-log cosh(e_i s_i)=s_{i-1}: bounded or not, for some sequences (e_i)."""
import numpy as np, math
G = 2**21; th = 2*np.pi*np.arange(G)/G; k = np.fft.fftfreq(G, 1/G); dth = 2*np.pi/G
conj = lambda f: np.fft.ifft(-1j*np.sign(k)*np.fft.fft(f)).real
def step(x, a=0., b=1.):                                     # smooth, 0 for x<=a, 1 for x>=b
    t = np.clip((x-a)/(b-a), 0, 1); u = np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0); v = np.where(t < 1, np.exp(-1/np.maximum(1-t, 1e-300)), 0); return u/(u+v)
def phi(x, kap): w = (1-kap); return step(.5-np.abs(x), 0, w)   # even, 1 on |x|<=1/2-w, integral = kap by symmetry of the step (w=1-kap)
def at(vals, z): c = np.fft.fft(vals)/G; n = np.arange(400); return (c[n]*z**n).sum()     # value of an analytic function from boundary values
def arcs(c, L, eps):
    for x in eps: d = L*(1+x)/4; c = np.sort(np.concatenate([c-d, c+d])); L = L*(1-x)/2
    return c, L
L0, e, kap, Lam, de = 3., .5, .8, 3., .15; q = kap*e; A = np.cosh(q*Lam)
xx = np.linspace(-.5, .5, 200001); print('(1) integral of the bump:', phi(xx, kap).mean(), ' (kappa =', kap, ')')
g = (th-3.2)/(2*np.pi-.2-3.2); b = np.where((g > 0) & (g < 1), np.sin(2*np.pi*g)*step(g, 0, .3)*step(1-g, 0, .3), 0.); b -= 0
P0 = -conj(b)+1j*b; inF = th <= L0; dist = np.where(inF, 0, np.minimum(th-L0, 2*np.pi-th)); P0 = P0/np.abs(P0[inF]).max(); rho = 1.; z0 = .3*np.exp(4.6j)
print('   rho=1, max|Phi_0| on F_{3delta}:', round(np.abs(P0[dist <= 3*de]).max(), 3), '(must be <=2)  rho/A=%.4f  2rho cosh(Lam)/A=%.3f  Phi_0(z0)=%s' % (1/A, 2*np.cosh(Lam)/A, np.round(at(P0, z0), 4)))
eta = step(2*de-dist, 0, de)
for n in range(3, 10):
    N = 2**n; h = L0/N; eps = [1e-5/n]*n; c, L = arcs(np.array([L0/2]), L0, eps)
    s = np.where(th > (L0+2*np.pi)/2, th-2*np.pi, th); r = (s/h-np.floor(s/h)-.5)/e; chi0 = q+eta*(phi(r, kap)-q)
    j = np.clip(np.searchsorted(c, th), 1, N-1); j = np.where(np.abs(th-c[j-1]) < np.abs(th-c[j]), j-1, j); chi = np.where(inF, phi((th-c[j])/(e*L), kap), chi0)
    Q = np.cosh(Lam*(chi+1j*conj(chi)))/A; Psi = P0*Q; new = inF & (np.abs(th-c[j]) < e*L/2)
    bn = np.bincount(j[new], Psi.imag[new], N)*dth; bo = Psi.imag[~inF].sum()*dth
    psi = np.where(new, phi((th-c[j])/(e*L), kap)/(kap*e*L)*bn[j], 0); pso = np.where(~inF, step((th-L0)/(2*np.pi-L0), .2, .5)*step(1-(th-L0)/(2*np.pi-L0), .2, .5), 0); pso /= pso.sum()*dth
    cor = psi+bo*pso; V = -conj(cor)+1j*cor; Pp = Psi-V; Fp = inF & ~new; off = dist > 3*de
    print(f'   n={n} h={h:.4f}: max|Phi+| on F+ {np.abs(Pp[Fp]).max():.4f}; |Im| there {np.abs(Pp.imag[Fp]).max():.0e}; max|beta|/(h|l|) new {np.abs(bn).max()/(h*e*L):.3f}, |beta| old {abs(bo):.1e}; correction {np.abs(V).max():.1e}; |Phi+ - Phi| off F_3d {np.abs((Pp-P0)[off]).max():.1e}; |Phi+| on F_3d {np.abs(Pp[~off]).max():.3f}; at z0 {abs(at(Pp, z0)-at(P0, z0)):.1e}; |Phi+(0)| {abs(Pp.mean()):.0e}; sum beta {abs(bn.sum()+bo):.0e}')
f = lambda x: np.logaddexp(x, -x)-np.log(2)
rng = np.random.default_rng(3); ee = .5*rng.random(10**7)**3; Y = 5*np.exp(8*rng.random(10**7)**2); D = .25*rng.random(10**7)**.2; x = ee*Y; ok = x > 1e-3   # smaller x: only rounding errors
m = ((f(2*x-2*ee*D)-2*f(x)-np.minimum(x*x, 1)/5)/np.minimum(x*x, 1))[ok]
ee = np.linspace(2e-4, .5, 4000)[:, None]; Y = 5*np.exp(np.linspace(0, 8, 2500))[None]; x = ee*Y; m2 = (f(2*x-ee/2)-2*f(x)-np.minimum(x*x, 1)/5)/np.minimum(x*x, 1)
print('(2) min of (f(2x-2eD)-2f(x)-t)/min(x^2,1), random and D=1/4:', m.min(), m2.min())
def rec(e, S, i0, n):
    s = S; mark = []
    for i in range(i0+1, n+1):
        E = e(i); z = s*(1+E)
        for _ in range(7): t = math.tanh(E*z); z -= (z-E*z-math.log1p(math.exp(-2*E*z))+math.log(2)-s)/(1-E*t)
        s = z
        if s > 1e250: return mark+['>1e250 at i=%d' % i]
        if i in (10**2, 10**3, 10**4, 10**5, n): mark.append(float('%.4g' % s))
    return mark
big = {}; l, R, i = 0, 1., 0
while i < 10**6: l += 1; i += 1; big[i] = 2/(l+3); R *= 1-2/(l+3); i += int(math.ceil(1/R))
seqs = {'min(.5,.9/i)': lambda i: min(.5, .9/i), 'min(.5,1/i)': lambda i: min(.5, 1/i), 'min(.5,1.3/i)': lambda i: min(.5, 1.3/i), '1/i+2/(i log i)': lambda i: min(.5, 1/i+2/(i*math.log(i+2))), 'min(.5,i^-.5), sum e^2=oo': lambda i: min(.5, i**-.5), 'recounted 2/(l+3), sum R=oo': lambda i: big.get(i, 1e-12)}
print('(3) start S=5 at i=10; values at i=10^2,...,10^5, 3*10^5')
for name, ef in seqs.items(): print('  ', name, rec(ef, 5., 10, 3*10**5))
print('    the same with start S=60 at i=10')
for name, ef in seqs.items(): print('  ', name, rec(ef, 60., 10, 3*10**5))
