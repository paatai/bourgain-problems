"""Explicit threshold for (Loc) in every dimension (Lemmas 1, 2 of the base text with the best constant):
sup_v E|V-v|^(-1/2) <= (8 D0)^(1/2) (bathtub), so with q := 2d (8 D0 |eps|)^(1/2) < 1, i.e. 32 d^2 D0 |eps| < 1:
E sum_n |psi_n(x)||psi_n(y)| <= D0 |I| q^{|x-y|}, |I| = 2V*+4d|eps|, x != y, every finite Lambda.
Test: d = 1, 2, 3 at eps = 0.9 of the threshold; also the single-site moment for three densities."""
import numpy as np, itertools
rng = np.random.default_rng(5)
def moment(sample, D0, name):
    v = sample(400000); vs = np.linspace(v.min()-.2, v.max()+.2, 61)
    m = max(np.mean(np.abs(v-a)**-0.5) for a in vs)
    print("sup_v E|V-v|^(-1/2) %-14s %.3f <= (8 D0)^(1/2) = %.3f" % (name, m, (8*D0)**.5))
moment(lambda n: rng.uniform(-1,1,n), .5, "uniform[-1,1]")
moment(lambda n: np.where(rng.random(n)<.5,-1,1)*rng.uniform(.8,1,n), 2.5, "two bumps")
moment(lambda n: rng.beta(2,2,n), 1.5, "beta(2,2)")
def test(d, L, a, b, samples):
    D0 = 1/(b-a); Vs = max(abs(a),abs(b)); eps = 0.9/(32*d*d*D0); q = 2*d*(8*D0*eps)**.5
    pts = np.array(list(itertools.product(range(L), repeat=d))); n = len(pts)
    dist = np.abs(pts[:,None,:]-pts[None,:,:]).sum(-1)
    H0 = eps*(dist == 1); S = np.zeros((n,n))
    for _ in range(samples):
        w, U = np.linalg.eigh(H0+np.diag(rng.uniform(a,b,n))); A = np.abs(U); S += A@A.T
    S /= samples
    row = [(r, S[dist==r].max(), D0*(2*Vs+4*d*eps)*q**r) for r in range(1,7) if (dist==r).any()]
    print("d=%d L=%d V in [%g,%g] eps=%.4f q=%.3f: r, max E S, bound: " % (d,L,a,b,eps,q)+"; ".join("%d %.1e %.2f" % t for t in row))
test(1, 60, -1, 1, 400); test(1, 60, 0, .25, 400); test(2, 12, -1, 1, 200); test(3, 6, -1, 1, 100)
