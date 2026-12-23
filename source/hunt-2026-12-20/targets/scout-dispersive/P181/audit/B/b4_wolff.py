# Audit B, script 4: the inequality of A1 (b), Q = sum_j int A_j^2 <= 66 int (max_j A_j)^2, A_j(x) = t_j^{-2} mu(B_{t_j}(x)), t_j = 2^{-j}/32, j = -1..J,
# and (b1) sum_{j>=0} q_j/t_j <= (6/pi) Q, (c) sum_j int N dmu <= (6/pi) Q, for measures mu made of straight segments in R^3 (length measure).
# Importance sampling: x = point of a random segment + orthogonal vector of log-uniform length; the mixture density is evaluated exactly.
import numpy as np
rng = np.random.default_rng(11)
def rot_basis(d):
    d = d/np.linalg.norm(d); a = np.eye(3)[np.argmin(np.abs(d))]; u = np.cross(d, a); u /= np.linalg.norm(u); return d, u, np.cross(d, u)
def segs_parallel(pts2, L=1.0):        # vertical segments of length L through the points pts2 of the plane
    n = len(pts2); P = np.c_[pts2, np.full(n, -L/2)]; D = np.tile([0., 0., 1.], (n, 1)); return P, D, np.full(n, L)
def segs_random(n, L=1.0, spread=0.3):
    D = rng.normal(size=(n, 3)); D /= np.linalg.norm(D, axis=1)[:, None]; C = rng.uniform(-spread, spread, (n, 3)); return C-D*L/2, D, np.full(n, L)
def mass_balls(x, S, t):                # mu(B_t(x)) for every x and every segment, summed
    P, D, L = S; out = np.zeros(len(x))
    for p, d, l in zip(P, D, L):
        v = x-p; s = v@d; r2 = np.sum((v-s[:, None]*d)**2, 1); h = np.sqrt(np.maximum(t*t-r2, 0)); out += np.maximum(np.minimum(s+h, l)-np.maximum(s-h, 0), 0)
    return out
def test(name, S, J, M=60000):
    t = 2.0**(-np.arange(-1, J+1))/32; P, D, L = S; n = len(L)
    rmin, rmax = t[-1]/8, t[0]*1.0001; lg = np.log(rmax/rmin)
    k = rng.integers(n, size=M); s = rng.random(M)*L[k]; r = rmin*np.exp(rng.random(M)*lg); th = rng.random(M)*2*np.pi
    B = [rot_basis(d) for d in D]; U = np.array([b[1] for b in B]); W = np.array([b[2] for b in B])
    x = P[k]+s[:, None]*D[k]+r[:, None]*(np.cos(th)[:, None]*U[k]+np.sin(th)[:, None]*W[k])
    dens = np.zeros(M)
    for p, d, l in zip(P, D, L):
        v = x-p; ss = v@d; rr = np.sqrt(np.sum((v-ss[:, None]*d)**2, 1)); ok = (ss > -1e-9) & (ss < l+1e-9) & (rr > rmin*(1-1e-5)) & (rr < rmax*(1+1e-5))
        dens += np.where(ok, 1/(n*l*2*np.pi*rr**2*lg), 0)
    A = np.array([mass_balls(x, S, tt)/tt**2 for tt in t]); Q = np.mean(np.sum(A**2, 0)/dens); a = np.mean(np.max(A, 0)**2/dens)
    # q_j = int mu(B_{t_j}(y)) dmu(y), sampled on the segments
    kk = rng.integers(n, size=6000); y = P[kk]+(rng.random(6000)*L[kk])[:, None]*D[kk]; tot = L.sum()
    q = np.array([tot*np.mean(mass_balls(y, S, tt)) for tt in t]); b1 = np.sum(q[1:]/t[1:])
    print("%-58s J=%2d  Q/int A*^2 = %6.3f (<= 66)   sum q_j/t_j / Q = %6.3f (<= %.3f)   mean multiplicity N(y,t_J) = %6.2f" % (name, J, Q/a, b1/Q, 6/np.pi, np.mean(mass_balls(y, S, t[-1]))/(2*t[-1])))
for J in (4, 10, 20):
    test("one line", segs_parallel(np.zeros((1, 2))), J)
    test("20 parallel lines in a bundle of width t_J/2", segs_parallel(rng.normal(size=(20, 2))*2.0**-J/128), J)
    c = np.zeros((1, 2))
    for m in range(5): c = (c[:, None, :]+2.0**(-J*(m+1)/6)/32*np.array([[1, 0], [-1, 0]])[None, :, :]).reshape(-1, 2)
    test("32 parallel lines, hierarchical bundle", segs_parallel(c), J)
    test("40 parallel lines, random in a square of side 0.1", segs_parallel(rng.uniform(-.05, .05, (40, 2))), J)
    test("40 random lines", segs_random(40), J)
g = (np.arange(40)-19.5)/40*0.2
test("40 parallel lines in a plane (spacing 0.005)", segs_parallel(np.c_[g, 0*g]), 10)
