# AUDIT check 13 (the number 0.1743): are the interval bounds for the second derivatives right?  Test of my program (a12) AND of the author's cert4d.py.
# A second derivative bound that is too small would not be seen in the final numbers, so it is tested directly:
# on random boxes, at random points of the box, V and V'' (5-point difference quotient, from the independent formula MPR of a10) must lie in the intervals.
# Usage: python3 a13_phi2_jettest.py
import sys
import numpy as np
import a12_phi2_cert as mine
from a10_phi2_value import MPR
sys.path.insert(0, 'frozen-cert4d')
import cert4d as his
HALF = np.pi/2; QU = np.array([1, 1, 1, 4.0]); H = 2e-3

def V_mine(z):                                            # my coordinates (u,v,p,q)
    u, v, p, q = z; g, r2, r3 = np.sin(u)*np.cos(v), np.sin(u)*np.sin(v), np.cos(u); w = np.sin(u)*g*r2*r3
    return np.array([w*t for t in MPR(g, r2*np.cos(p)/2, r2*np.sin(p)/2, r3*np.cos(q)/4, (r3*np.sin(q) - g)/4)])
def V_his(z):                                             # the author's coordinates (theta,chi,psi1,psi2); his (M,P,R) is twice (M0,P0,R0)
    th, ch, p, q = z; g, r2, r3 = np.cos(th), np.sin(th)*np.cos(ch), np.sin(th)*np.sin(ch); w = np.sin(th)*g*r2*r3
    return np.array([2*w*t for t in MPR(g, r2*np.cos(p)/2, r2*np.sin(p)/2, r3*np.cos(q)/4, (r3*np.sin(q) - g)/4)])
def second(V, z, k):
    e = np.zeros_like(z); e[k] = H; return (-V(z + 2*e) + 16*V(z + e) - 30*V(z) + 16*V(z - e) - V(z - 2*e))/(12*H*H)

def report(name, val, d2, I0, I2):                        # I0, I2: arrays (3, n, 2)
    s0 = np.minimum(val - I0[..., 0], I0[..., 1] - val).min(); s2 = np.minimum(d2 - I2[..., 0], I2[..., 1] - d2).min()
    sup = np.abs(I2).max(axis=-1).max(axis=0); ex = np.abs(d2).max(axis=0)
    print("   %-22s smallest distance to the ends: value %.1e, second derivative %.1e;   mean bound / mean |V''| = %.2f" % (name, s0, s2, sup.mean()/ex.mean()))
    return s0 > -1e-13 and s2 > -1e-7

r = np.random.default_rng(3); ok = True
for bx in ([12, 12, 8, 24], [64, 64, 48, 128]):
    print("boxes", bx)
    for k in range(4):
        n = 3000; idx = np.array([r.integers(0, b, n) for b in bx]); hb = HALF*QU/np.array(bx)
        t = r.uniform(0, 1, (4, n)); t[:, :300] = np.round(t[:, :300])                                  # some points at the corners of the boxes
        z = (idx + t)*hb[:, None]
        # my jets
        tb = [mine.hull(mine.table(fn, mine.nodes(bx[i], QU[i].astype(int).item()))) for i in range(4) for fn in (mine.mp.cos, mine.mp.sin)]
        I0 = np.empty((3, n, 2)); I2 = np.empty((3, n, 2))
        for m in range(n):
            J = []
            for i in range(4): J += list(mine.jet_of(tb[2*i], tb[2*i + 1], int(idx[i, m]), i == k))
            out = mine.Vj(*J, True)
            for l in range(3): I0[l, m] = out[l][0]; I2[l, m] = out[l][2]
        ok &= report("direction %d, mine" % k, V_mine(z), second(V_mine, z, k), I0, I2)
        # the author's jets
        T = [his.trig(bx[i], int(QU[i]), 1, 0) for i in range(4)]
        pick = lambda a, i: his.I(a.lo[idx[i]], a.hi[idx[i]])
        out = his.W(*[x for i in range(4) for x in his.jet([pick(a, i) for a in T[i]], i == k)], 1.0)
        A0 = np.stack([np.stack([o.a.lo, o.a.hi], axis=-1) for o in out]); A2 = np.stack([np.stack([o.c.lo, o.c.hi], axis=-1) for o in out])
        ok &= report("direction %d, author" % k, V_his(z), second(V_his, z, k), A0, A2)
print("all values and second derivatives inside the intervals:", ok)
