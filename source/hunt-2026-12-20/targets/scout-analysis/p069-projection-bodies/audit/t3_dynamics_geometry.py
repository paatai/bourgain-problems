# Audit of P069: independent test of the dynamics K -> N(Pi K) for bodies of revolution in R^3.
# No use of Lemma 1, of surface area measures or of the scout's kernel in the map itself:
#   K = {(x_h,x_3)}: convex hull of finitely many horizontal discs (radius rho_j, heights +-zeta_j);
#   h_{Pi K}(u) = area of the projection of K to u^perp, computed EXACTLY from the planar figure
#   (convex hull of ellipses: elliptic arcs + bitangent segments);
#   Pi K is then replaced by the polytope-of-revolution with the same support values at the grid normals;
#   normalisation = John position, computed from the definition (maximal a^2 b).
# Grid: normals (sin al, cos al), t = log tan al in [-T,T].  long double throughout.
import numpy as np, sys
LD = np.longdouble
PI = LD('3.14159265358979323846264338327950288')
h0 = np.sqrt(PI)/2
T, N = LD(12), 361
tg = np.linspace(-T, T, N, dtype=LD)
def sc(t): return 1/np.sqrt(1+np.exp(-2*t)), 1/np.sqrt(1+np.exp(2*t))
S, Cc = sc(tg)                                   # sin al_k, cos al_k,  k = 1..N ; plus al=0 and al=pi/2
SS = np.concatenate([[LD(0)], S, [LD(1)]]); CC = np.concatenate([[LD(1)], Cc, [LD(0)]])
sd = SS[1:]*CC[:-1] - CC[1:]*SS[:-1]             # sin(al_{k+1}-al_k)

def profile(H):
    """vertices v_k = l_k ∩ l_{k+1} of the profile polygon with support values H at the N+2 normals"""
    rho = (H[1:]*CC[:-1] - H[:-1]*CC[1:])/sd
    zet = (H[:-1]*SS[1:] - H[1:]*SS[:-1])/sd
    return rho, zet

def edge(H):
    """edge lengths L_k (k = 1..N) by the second-difference formula; >= 0 iff H is a support function on the grid"""
    s2 = SS[2:]*CC[:-2] - CC[2:]*SS[:-2]
    return H[:-2]/sd[:-1] + H[2:]/sd[1:] - H[1:-1]*s2/(sd[:-1]*sd[1:])

def surf(H):
    """surface area measure: masses on the pair of circles with normal al_k (k=1..N), poles (both), equator"""
    rho, zet = profile(H); L = edge(H)
    w = 2*PI*(rho[:-1]+rho[1:])*L
    return w, 2*PI*rho[0]**2, 4*PI*rho[-1]*zet[-1]

def vol(H):
    w, a, b = surf(H)
    return (np.sum(w*H[1:-1]) + a*H[0] + b*H[-1])/3

def proj_area(H, t):
    """area of the projection of K to u^perp, u = (sin al,0,cos al), tan al = e^t: exact planar geometry"""
    rho, zet = profile(H)                         # vertex j lies between normals j and j+1 (0..N)
    s, c = sc(t)
    out = np.empty(len(t), dtype=LD)
    for i in range(len(t)):
        # transition between vertices k-1 and k at the normal al_k (k=1..N): cos(theta_k) = cot(al_k) cot(al)
        x = np.exp(-tg - t[i])
        act = x < 1
        th = np.where(act, np.arccos(np.minimum(x, 1)), LD(0))
        lo = np.concatenate([[LD(0)], th]); hi = np.concatenate([th, [PI/2]])     # arc of vertex j: theta in [lo_j, hi_j]
        arcs = zet*s[i]*rho*(np.sin(hi)-np.sin(lo)) + rho**2*c[i]*(hi-lo)
        segs = np.sin(th)*s[i]*(zet[:-1]*rho[1:] - zet[1:]*rho[:-1])
        out[i] = 4*(np.sum(arcs)+np.sum(segs)+zet[-1]*s[i]*rho[-1])/2
    return out

def john(H):
    """maximal a^2 b with a^2 sin^2 + b^2 cos^2 <= H^2 at all normals (golden section in log b^2)"""
    H2 = H**2
    def A(B): return np.min((H2[1:]-B*CC[1:]**2)/SS[1:]**2)
    f = lambda y: (lambda B: np.log(max(A(B), LD('1e-300'))) + y/2)(np.exp(y))
    hi = np.log(H2[0]); lo = hi - 6
    g = (np.sqrt(LD(5))-1)/2
    p, q = hi-g*(hi-lo), lo+g*(hi-lo); fp, fq = f(p), f(q)
    for _ in range(120):
        if fp < fq: lo, p, fp = p, q, fq; q = lo+g*(hi-lo); fq = f(q)
        else: hi, q, fq = q, p, fp; p = hi-g*(hi-lo); fp = f(p)
    B = np.exp((lo+hi)/2)
    return np.sqrt(A(B)), np.sqrt(B)

def full(H, p, q):
    """support values at the N+2 grid normals of diag(p,p,q) Pi K"""
    rho, zet = profile(H)
    r = np.sqrt((p*S)**2+(q*Cc)**2)
    mid = r*proj_area(H, tg+np.log(p/q))
    pole = q*PI*rho[-1]**2
    r2, z2 = np.concatenate([[LD(0)], rho, [rho[-1]]]), np.concatenate([[zet[0]], zet, [LD(0)]])
    eq = p*4*np.sum(r2[1:]*z2[:-1]-r2[:-1]*z2[1:])/2
    return np.concatenate([[pole], mid, [eq]])

def Phi(H):
    p = q = LD(1)
    for _ in range(4):
        G = full(H, p, q)
        a, b = john(G)
        p, q = p/a, q*h0/b
    return full(H, p, q), p, q

def normalise(H):
    """John position by re-sampling the polygon body itself (used only for the starting bodies)"""
    for _ in range(4):
        a, b = john(H); p, q = 1/a, h0/b
        rho, zet = profile(H)
        H = np.array([np.max(p*rho*s+q*zet*c) for s, c in zip(SS, CC)], dtype=LD)
    return H

m = LD('0.762759763501813188062325980964'); d = LD('0.42920367320510338076867830836'); tau2 = LD('0.33613762329112393978158594027')
def I(H, M):
    w, a, b = surf(H)
    return np.sum(w*np.sqrt(S*Cc)*np.maximum(M*M-(tg-d/2)**2, 0))

if __name__ == "__main__":
    # checks of the geometry routine; the dynamics are in t3b, t3c, t4
    cyl = SS + h0*CC
    G = full(cyl, LD(1), LD(1))
    print("Pi C = 2 sqrt(pi) C: max rel. error %.1e" % float(np.max(np.abs(G/(2*np.sqrt(PI)*cyl)-1))))
    G = full(np.ones(N+2, dtype=LD), LD(1), LD(1))
    print("Pi B = pi B        : max rel. error %.1e (grid error, step %.4f in t = log(r/z))" % (float(np.max(np.abs(G/PI-1))), float(tg[1]-tg[0])))
    print("John ellipsoid of C: a = %.12f, b = %.12f (h_0 = %.12f)" % (*[float(x) for x in john(cyl)], float(h0)))
    # Lemma 1 for bodies of revolution: S_{Pi K} read off from the computed body Pi K, against the cross-product measure
    print("Lemma 1: int psi dS_{Pi K} from the geometry of Pi K  /  double integral of psi(x x y) dS_K dS_K")
    al = np.pi*(np.arange(20000)+0.5)/20000
    def lemma1(H, psi):
        w, a, b = surf(H); keep = w > 1e-12
        comp = [(0., 1., float(a)), (1., 0., float(b))]+[(float(r), float(z), float(m_)) for r, z, m_, k in zip(S, Cc, w, keep) if k]
        tot = 0.
        for r1, z1, m1 in comp:
            for r2, z2, m2 in comp:
                for e in (1, -1):
                    hor = np.sqrt(np.maximum((z1*r2)**2+(r1*z2)**2-2*e*r1*r2*z1*z2*np.cos(al), 0)); ver = r1*r2*np.sin(al)
                    tot += m1*m2*0.5*np.mean(psi(hor, ver))
        return tot
    def geo(H, psi):
        w, a, b = surf(full(H, LD(1), LD(1)))
        return float(np.sum(w*psi(S, Cc)) + a*psi(LD(0), LD(1)) + b*psi(LD(1), LD(0)))
    psis = {"|x|": lambda r, z: np.sqrt(r*r+z*z), "sqrt(rz)": lambda r, z: np.sqrt(r*z), "r": lambda r, z: r+0*z, "z": lambda r, z: z+0*r}
    k0 = int(np.argmin(np.abs(tg))); k1 = int(np.argmin(np.abs(tg-1)))
    bodies = {"double cone": np.maximum(SS, h0*CC),
              "chamfered cylinder": np.maximum(LD('0.6')*SS+h0*CC, SS+LD('0.5')*CC),
              "three discs": np.max(np.stack([LD('0.3')*SS+LD('1.1')*CC, LD('0.8')*SS+LD('0.7')*CC, LD('1.05')*SS]), axis=0)}
    for name, H in bodies.items():
        print("  %-20s" % name, "  ".join("%s: %.5f / %.5f" % (q, geo(H, f), lemma1(H, f)) for q, f in psis.items()))
