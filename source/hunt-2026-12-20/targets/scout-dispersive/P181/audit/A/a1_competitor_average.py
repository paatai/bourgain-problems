# Auditor A, test 1. Independent check of Step 3 / (3.2): the average over a (density rho) of the energy of the
# regularised projection Pi_a^kap(W), W = 1 + (z/h)(U_h(y)-1), INCLUDING the core and the potential, for given U_h at one point y.
# Everything is computed by brute force quadrature from the definition of Pi_a^kap (no use of Lemma 3.2, I_1, I_2).
# Claim to be tested: per unit area of S_h, with h = 1, zeta = U_h(y), zeta_y = tangential derivative,
#   A(kap) := int_0^1 dz int rho(a) da [ (1/2)|grad Pi_a^kap(W)|^2 ]  =  log(1/kap) * M + O(1),
#   M <= (1+O(th)) { F_1(phi)^2 + F_1(phi)^2/(4 sin^2(phi/2)) |zeta_y|^2 }        (*)
# and O(1) <= C(|zeta-1|^2 + |zeta_y|^2).
import numpy as np
from numpy import pi, sin, cos, exp, log
eta, th = 0.10, 0.02
al2 = 3*pi/(2*(pi-eta)**3)                       # int_0^{2pi} F^2 = pi, F = al (min(phi,2pi-phi)-eta)_+
F = lambda p: np.sqrt(al2)*np.maximum(np.minimum(p, 2*pi-p)-eta, 0)
def sig(s):                                       # tent, support (1-2th,1-th), mass 1
    return np.maximum(0, 1-np.abs((s-(1-1.5*th))/(0.5*th)))/(0.5*th)
def rho(a):
    # a = 1 + s (e^{i phi}-1): exit point e^{i phi} of the ray 1 -> a.  Solve |1 + (a-1)/s| = 1 for s.
    b = a-1.0
    bb = np.abs(b)**2
    s = np.where(bb > 0, -bb/np.minimum(2*b.real, -1e-300), 0.0)   # |1+b/s|^2 = 1  <=>  2 Re b / s + |b|^2/s^2 = 0
    e = 1 + b/np.maximum(s, 1e-300)
    ph = np.mod(np.angle(e), 2*pi)
    ok = (s > 0) & (s < 1) & (b.real < 0)
    return np.where(ok, sig(s)*F(ph)**2/(pi*np.maximum(s*(1-cos(ph)), 1e-300)), 0.0)

def average_energy(W, dW, kaps):
    """for one point: int rho(a) (1/2)|grad Pi_a^kap(W)|^2 da for all kap in kaps; dW = list of derivatives"""
    nr, nb = 1500, 720
    r = exp(np.linspace(log(1e-7), log(2.0), nr)); b = (np.arange(nb)+0.5)/nb*2*pi
    R, B = np.meshgrid(r, b, indexing='ij')
    a = W - R*exp(1j*B)
    ra = rho(a)
    g2 = 0.0; gm2 = 0.0
    for d in dW:
        q = d/(W-a)
        g2 = g2 + (q.imag - (np.conj(a)*d/(1-np.conj(a)*W)).imag)**2      # |d arg Pi_a|^2
        gm2 = gm2 + (np.real(d*np.conj(W-a))/np.abs(W-a))**2              # |d |W-a||^2
    out = []
    for kap in kaps:
        core = R < kap
        dens = np.where(core, gm2/kap**2 + (R/kap)**2*g2, g2)*0.5
        f = (ra*dens*R*R).mean(axis=1)*2*pi                               # da = r dr db = r^2 dlog r db
        out.append(np.trapezoid(f, log(r)))
    return np.array(out)

print("mass of rho by Monte Carlo grid:", end=" ")
n = 2400; g = (np.arange(n)+.5)/n*2-1; X, Y = np.meshgrid(g, g)
print(rho(X+1j*Y).sum()*(2/n)**2)

kaps = np.array([1e-2, 1e-3, 1e-4, 1e-5])
rng = np.random.default_rng(3)
print("eta, th =", eta, th, "; columns: phi, |zeta|, |zeta_y|, slope per log(1/kap) [last decade], bound (*), ratio, A(1e-5)-slope*log(1e5)")
for (phi, mod, zy) in [(1.0, 1.0, 0.0), (1.0, 1.0, 3.0), (2.0, 1.0, 0.0), (2.0, 1.0, 1.0), (pi, 1.0, 0.0), (pi, 1.0, 2.0),
                       (2.5, 0.985, 1.0), (2.5, 0.97, 1.0), (2.5, 0.90, 1.0), (4.0, 1.0, 1.5)]:
    zeta = mod*exp(1j*phi)
    dirn = 1j*exp(1j*phi)*zy                       # tangential derivative of U_h along the circle
    # z-quadrature: only z with W(z) near supp rho matter for the log; use fine midpoint grid near z ~ 1
    zs = np.concatenate([np.linspace(0, 1-6*th, 25)[:-1], np.linspace(1-6*th, 1, 121)])
    zm = 0.5*(zs[1:]+zs[:-1]); dz = np.diff(zs)
    A = np.zeros(len(kaps))
    for z, w in zip(zm, dz):
        W = 1+z*(zeta-1)
        A += w*average_energy(W, [zeta-1, z*dirn], kaps)
    slope = (A[-1]-A[-2])/log(10)
    F1 = F(np.clip(np.linspace(phi-8*th, phi+8*th, 201), 0, 2*pi)).max() if mod >= 1-4*th else 0.0
    bound = F1**2*(1+zy**2/(4*sin(phi/2)**2))
    exact = F(phi)**2*(1+zy**2/(4*sin(phi/2)**2))
    print(f"{phi:6.3f} {mod:6.3f} {zy:5.2f}  slope {slope:9.5f}  F^2-value {exact:9.5f}  F_1^2-bound {bound:9.5f}  "
          f"slope/F^2-value {slope/exact:7.4f}   O(1)-part {A[-1]-slope*log(1e5):9.4f}  (|zeta-1|^2+|zeta_y|^2 = {abs(zeta-1)**2+zy**2:7.3f})")
