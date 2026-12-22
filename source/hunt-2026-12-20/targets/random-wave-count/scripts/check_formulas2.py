# Numerical sanity checks for phi_2 (NOT part of the proof); explicit finite sums of plane waves, not the Gaussian law.
#  (A) (k+phi_2') from formula (S.3) against finite differences of phi_2 along a traced nodal line;  (B) turning of traced loops;
#  (C) length average of |k+phi_2'| over the nodal set, by conditioning on |f| < eps (expected: value of N/n divided by sqrt2/... , see below).
import numpy as np
exec(open('check_formulas.py').read().split('# (A)')[0])                          # wave, jet, trace, start (rng = default_rng(5))
def jet5(w, x, y):                                                                 # jet() and h = f_{tau tau tau nu}
    J = jet(w, x, y); p, q, ph, A = w; x = np.asarray(x)[..., None]; y = np.asarray(y)[..., None]
    n1, n2 = J[1][..., None], J[2][..., None]; T = p*n2-q*n1; N = p*n1+q*n2
    return J+((A*np.cos(p*x+q*y+ph)*T**3*N).sum(-1),)
def phi2(g, a, b, c, d):
    Q = 3*(g+2*d)**2+3*d*d+36*a*a+4*b*b+48*c*c; return 2*(5*(a*b+c*d)-c*np.sqrt(Q))/Q
def Xphi2(g, a, b, c, d, e, h):                                                    # k + phi_2' by (S.3), (S.6)-(S.8)
    x2, y2, x3, y3, x4, y4 = 2*a, 2*b, 4*c, 4*d+g, 8*(e+a), 8*h+4*b
    vg, vx2, vy2, vx3, vy3 = g*y2, g*x3-2*x2*y2, g*(y3-g)+2*x2**2, -x2*(g+3*y3), 3*x2*x3-g*y2
    Q = 12*(g+y3)**2+3*(g-y3)**2+144*x2**2+16*y2**2+48*x3**2; S = np.sqrt(Q); F = (40*x2*y2+10*x3*(y3-g))/Q-x3/S
    dB = 40*(vx2*y2+x2*vy2)+10*(vx3*(y3-g)+x3*(vy3-vg)); dQ = 24*(g+y3)*(vg+vy3)+6*(g-y3)*(vg-vy3)+288*x2*vx2+32*y2*vy2+96*x3*vx3
    M = (dB-2*S*vx3-F*dQ)/Q-x2; P = g*(10*(y3-g)-2*S-96*F*x3)/Q; R = g*(10*x3-F*(18*g+30*y3))/Q
    return (M+P*x4+R*y4)/(2*g)
idx = (3, 4, 5, 6, 7, 8, 9)
w = wave(60); x, y = start(w); h = 1e-3; P, _ = trace(w, x, y, h, 4000); J = jet5(w, P[:, 0], P[:, 1])
ph = phi2(*[J[i] for i in (3, 4, 5, 6, 7)]); fd = (ph[2:]-ph[:-2])/(2*h); th = np.unwrap(np.arctan2(-J[1], J[2])); kfd = (th[2:]-th[:-2])/(2*h)
print("(A) max |finite difference - formula| of k+phi2': %.2e,  max |k+phi2'|: %.3f" % (np.abs(kfd+fd-Xphi2(*[J[i] for i in idx])[1:-1]).max(), np.abs(kfd+fd).max()))
k = 0
while k < 8:
    w = wave(60); x, y = start(w); h = 0.01; P, closed = trace(w, x, y, h, 6000)
    if not closed: continue
    J = jet5(w, P[:-1, 0], P[:-1, 1]); X = Xphi2(*[J[i] for i in idx]); K = -J[4]/J[3]; k += 1
    print("(B) loop of length %6.2f: int k/2pi = %7.4f, int(k+phi2')/2pi = %7.4f, int|k|/2pi = %.4f, int|k+phi2'|/2pi = %.4f" % (h*len(K), K.sum()*h/2/np.pi, X.sum()*h/2/np.pi, np.abs(K).sum()*h/2/np.pi, np.abs(X).sum()*h/2/np.pi))
S = np.zeros(3); eps = 0.05
for r in range(3000):
    w = wave(300); J = jet5(w, rng.uniform(-1e3, 1e3, 2000), rng.uniform(-1e3, 1e3, 2000)); s = np.abs(J[0]) < eps
    J = [j[s] for j in J]; S += [J[3].sum(), np.abs(J[4]).sum(), (J[3]*np.abs(Xphi2(*[J[i] for i in idx]))).sum()]
print("(C) length averages: |k|: %.4f, so N/n bound %.4f (exact 0.2251);  |k+phi2'|: %.4f, so N/n bound %.4f (quadrature 0.1735)" % (S[1]/S[0], S[1]/S[0]/2**.5, S[2]/S[0], S[2]/S[0]/2**.5))
