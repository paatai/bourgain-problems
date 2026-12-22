# Numerical sanity checks (NOT part of the proof).  Everything is computed from explicit finite sums of plane waves, not from the Gaussian law (6.3).
#  (A) k + phi_1' from the jet formulas (6.1)-(6.2) against finite differences of phi_1 along a traced nodal line;
#  (B) turning angles of traced loops: int k = +-2 pi, int (k+phi') = +-2 pi, int |k+phi'| >= 2 pi;
#  (C) length averages of |k| and |k+phi_1'| over the nodal set, by conditioning on |f| < eps; expected 1/pi and 0.27141.
import numpy as np
rng = np.random.default_rng(5)
def wave(M):
    t = rng.uniform(0, 2*np.pi, M); return np.cos(t), np.sin(t), rng.uniform(0, 2*np.pi, M), np.sqrt(2/M)
def jet(w, x, y):
    """f, unit normal (n1,n2), g, a, b, c, d, e in the frame (tau,nu), tau = (n2,-n1)"""
    p, q, ph, A = w; x = np.asarray(x)[..., None]; y = np.asarray(y)[..., None]
    th = p*x+q*y+ph; C = A*np.cos(th); S = A*np.sin(th)
    f = C.sum(-1); f1 = -(S*p).sum(-1); f2 = -(S*q).sum(-1); g = np.hypot(f1, f2)
    n1, n2 = f1/g, f2/g; T = p*n2[..., None]-q*n1[..., None]; N = p*n1[..., None]+q*n2[..., None]
    a = -(C*T*T).sum(-1); b = -(C*T*N).sum(-1); c = (S*T**3).sum(-1); d = (S*T*T*N).sum(-1); e = (C*T**4).sum(-1)
    return f, n1, n2, g, a, b, c, d, e
def phi1(g, a, c): return -1.6*c/np.sqrt(g*g+24*a*a+16*c*c)
def X1(g, a, b, c, d, e):
    al, be, ga, de, ep = a/g, b/g, c/g, d/g, e/g; D = 1+24*al**2+16*ga**2
    pa = 1.6*ga*24*al/D**1.5; pg = -1.6*(1+24*al**2)/D**1.5
    return -al + pa*(ga-3*al*be) + pg*(ep-3*al*de-be*ga)
def trace(w, x, y, h, nmax):
    P = []
    for i in range(nmax):
        P.append((x, y))
        def tan(x, y): J = jet(w, x, y); return J[2], -J[1]
        k1 = tan(x, y); k2 = tan(x+h/2*k1[0], y+h/2*k1[1]); k3 = tan(x+h/2*k2[0], y+h/2*k2[1]); k4 = tan(x+h*k3[0], y+h*k3[1])
        x = x+h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); y = y+h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
        if i > 20 and np.hypot(x-P[0][0], y-P[0][1]) < h: P.append((x, y)); return np.array(P), True
    return np.array(P), False
def start(w):
    x, y = rng.uniform(-50, 50, 2)
    for _ in range(60):
        J = jet(w, x, y); x -= J[0]*J[1]/J[3]; y -= J[0]*J[2]/J[3]
    return (x, y) if abs(jet(w, x, y)[0]) < 1e-12 else start(w)
# (A)
w = wave(60); x, y = start(w); h = 1e-3; P, _ = trace(w, x, y, h, 4000); J = jet(w, P[:, 0], P[:, 1])
ph = phi1(J[3], J[4], J[6]); fd = (ph[2:]-ph[:-2])/(2*h); th = np.unwrap(np.arctan2(-J[1], J[2])); kfd = (th[2:]-th[:-2])/(2*h)
print("(A) max |finite difference - formula| of k+phi1':", np.abs(kfd+fd-X1(*[J[i] for i in (3, 4, 5, 6, 7, 8)])[1:-1]).max(), " max |k+phi1'|:", np.abs(kfd+fd).max(), " max |f| on the line:", np.abs(J[0]).max())
# (B)
k = 0
while k < 8:
    w = wave(60); x, y = start(w); h = 0.01; P, closed = trace(w, x, y, h, 6000)
    if not closed: continue
    J = jet(w, P[:-1, 0], P[:-1, 1]); X = X1(*[J[i] for i in (3, 4, 5, 6, 7, 8)]); K = -J[4]/J[3]; k += 1
    print("(B) loop of length %6.2f: int k/2pi = %7.4f, int(k+phi1')/2pi = %7.4f, int|k|/2pi = %.4f, int|k+phi1'|/2pi = %.4f" % (h*len(K), K.sum()*h/2/np.pi, X.sum()*h/2/np.pi, np.abs(K).sum()*h/2/np.pi, np.abs(X).sum()*h/2/np.pi))
# (C)
S = np.zeros(3); eps = 0.05
for r in range(3000):
    w = wave(300); J = jet(w, rng.uniform(-1e3, 1e3, 2000), rng.uniform(-1e3, 1e3, 2000)); s = np.abs(J[0]) < eps
    J = [j[s] for j in J]; S += [J[3].sum(), np.abs(J[4]).sum(), (J[3]*np.abs(X1(*[J[i] for i in (3, 4, 5, 6, 7, 8)]))).sum()]
print("(C) mean |k| = %.4f (1/pi = %.4f), mean |k+phi1'| = %.4f (quadrature 0.2714)" % (S[1]/S[0], 1/np.pi, S[2]/S[0]))
