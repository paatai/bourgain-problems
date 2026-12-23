# Audit B, script 2: the averaged competitor of Step 3 with the true projections Pi_a^kap (v_0 = 1, h = 1, one tangential variable y).
# The average over a is done in polar coordinates a = W - r e^{i beta} around W(x), so that kap can be as small as 1e-6.
# Compared: (A) average energy in {0<z<1} between two values of kap, divided by log of their ratio;
#           (B) the main term of (3.2): int F_1^2 dy + int F_1^2/(4 sin^2(phi/2)) |U'|^2 dy;  (C) (pi/2) int rho(W)|grad W|^2.
import numpy as np
pi = np.pi
eta, th = 0.10, 0.012          # 8 th < eta
al = np.sqrt(pi/(2*(pi-eta)**3/3))
F = lambda p: al*np.maximum(np.minimum(p, 2*pi-p)-eta, 0)
F1 = lambda p: al*np.maximum(np.minimum(np.minimum(p, 2*pi-p)-eta+8*th, pi-eta), 0)
sig = lambda s: np.maximum(0, 1-np.abs((s-(1-1.5*th))/(0.5*th)))/(0.5*th)
def rho(a):
    # a = 1 + s(e^{i phi}-1): exit point of the ray from 1 through a.  phi from the direction: (a-1)/|a-1| = i e^{i phi/2}
    b = a-1; ab = np.abs(b)
    ph = np.mod(2*np.angle(-1j*b), 2*pi)
    s = ab/np.maximum(2*np.sin(ph/2), 1e-300)
    return np.where((s > 0) & (s < 1), sig(s)*F(ph)**2/(pi*np.maximum(s*(1-np.cos(ph)), 1e-300)), 0.0)
def shell(W, dW1, dW2, r, nb=512):
    # int d beta rho(a) r^2 (|dPsi(dW1)|^2+|dPsi(dW2)|^2)/2 at |W-a| = r  (then integrate against dr/r)
    b = (np.arange(nb)+.5)/nb*2*pi; e = np.exp(1j*b)
    out = np.zeros(W.shape)
    for k in range(nb):
        a = W-r*e[k]; R = rho(a)
        m = R > 0
        if not m.any(): continue
        am, Wm = a[m], W[m]
        q = 1/(Wm-am); p = -np.conj(am)/(1-np.conj(am)*Wm)
        d1 = np.imag(dW1[m]*(q+p)); d2 = np.imag(dW2[m]*(q+p))
        out[m] += R[m]*r*r*(d1*d1+d2*d2)/2
    return out*2*pi/nb
ny = 360
y = (np.arange(ny)+.5)/ny*2*pi
# z grid refined in (1-3th,1): rho(W) can be nonzero only for z > 1-2th
za, zb = 1-3*th, 1.0
z = np.concatenate([(np.arange(150)+.5)/150*za, za+(np.arange(250)+.5)/250*(zb-za)])
wz = np.concatenate([np.full(150, za/150), np.full(250, (zb-za)/250)])
def run(name, U, dU):
    print("--", name, " max|U|", np.abs(U).max(), " min|U|", np.abs(U).min())
    Z, Y = np.meshgrid(z, y, indexing='ij')
    W = 1+Z*(U[None, :]-1); dWz = np.broadcast_to(U[None, :]-1, W.shape); dWy = Z*dU[None, :]
    cell = (2*pi/ny)*wz[:, None]
    phi = np.mod(np.angle(U), 2*pi); star = np.abs(U) >= 1-4*th
    B1 = np.sum(F1(phi)**2*star)*2*pi/ny
    B2 = np.sum(np.where(star, F1(phi)**2/np.maximum(4*np.sin(phi/2)**2, 1e-12)*np.abs(dU)**2, 0))*2*pi/ny
    C = pi/2*np.sum(rho(W)*(np.abs(dWz)**2+np.abs(dWy)**2)*cell)
    lr = np.linspace(np.log(1e-6), np.log(2.0), 60)
    val = np.array([(shell(W, dWz, dWy, np.exp(t), 96 if t > np.log(1e-3) else 48)*cell).sum() for t in lr])
    cum = np.concatenate([[0], np.cumsum((val[1:]+val[:-1])/2*np.diff(lr))])   # from 1e-6 upwards
    tot = cum[-1]-cum
    for kap in (1e-1, 1e-2, 1e-3, 1e-4, 1e-5, 1e-6):
        E = np.interp(np.log(kap), lr, tot)
        print("   kap %7.0e  average energy off the core %9.4f   minus (B) log(1/kap) %9.4f   minus (C) log(1/kap) %9.4f" % (kap, E, E-(B1+B2)*np.log(1/kap), E-C*np.log(1/kap)))
    print("   slope at small kap %.5f   (C) = %.5f   (B) = %.5f = %.5f + %.5f" % (val[0], C, B1+B2, B1, B2))
run("U = exp(iy)", np.exp(1j*y), 1j*np.exp(1j*y))
m = 1-0.95*np.exp(-(y-2.0)**2/0.05); dm = 0.95*np.exp(-(y-2.0)**2/0.05)*2*(y-2.0)/0.05
run("U = m(y) exp(iy), m has a dip to 0.05", m*np.exp(1j*y), (dm+1j*m)*np.exp(1j*y))
rng = np.random.default_rng(5); c = (rng.normal(size=9)+1j*rng.normal(size=9)); n = np.arange(-4, 5)
U = sum(c[i]*np.exp(1j*n[i]*y) for i in range(9)); dU = sum(1j*n[i]*c[i]*np.exp(1j*n[i]*y) for i in range(9))
# retraction to the unit disc, so that |U| = 1 on part of the circle
A = np.abs(U)/1.2; big = A > 1; U = U/1.2; dU = dU/1.2
dA = np.real(np.conj(U)*dU)/np.maximum(np.abs(U), 1e-12)
dU = np.where(big, dU/np.maximum(A, 1e-12)-U*dA/np.maximum(A, 1e-12)**2, dU); U = np.where(big, U/np.maximum(A, 1e-12), U)
run("random trigonometric polynomial of degree 4, retracted to the disc", U, dU)
