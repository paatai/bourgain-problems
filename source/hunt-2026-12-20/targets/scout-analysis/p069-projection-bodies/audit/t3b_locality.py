# Audit of P069: Lemma 5 (growth of I near C), tested with the geometric map of t3_dynamics_geometry.py
# (areas of projections computed from planar figures; no Lemma 1, no surface area measure in the map).
# Part A: chamfered cylinders of size A -> 0 with chamfer normal t0.  (4.1) predicts
#         I(Phi K)/I(K) -> sqrt(pi) m E_Q(M^2-(s-Y)^2)_+/(M^2-s^2),  s = t0-d/2.
# Part B: other deformations of C, amplitude -> 0; ratios are printed only where I(K) is above 1000 x the rounding
#         level (the value of |I| on the cylinder itself, where the exact value is 0).
import numpy as np
from t3_dynamics_geometry import *
Na = 200000
x = (np.arange(Na)+0.5)/Na; w = 3*(1-x)**2; a = np.sin(np.pi/2*(1-x)**3); w = w*np.sqrt(a); w /= w.sum(); Y = -np.log(a)-float(d)
g = float(np.sqrt(PI)*m)
pred = lambda M, s: g*(w*np.maximum(M*M-(s-Y)**2, 0)).sum()/(M*M-s*s)
Ms = (2, 4, 6, 9)
C0 = SS + h0*CC
def Iabs(H, M):
    ww, _, _ = surf(H); return float(np.sum(np.abs(ww)*np.sqrt(S*Cc)*np.maximum(M*M-(tg-d/2)**2, 0)))
noise = {M: max(Iabs(C0, LD(M)), Iabs(Phi(C0)[0], LD(M))) for M in Ms}
print("rounding level of I_M on C (exact value 0):", noise)
print("min over s of the predicted ratio:", "  ".join("M=%d: %.4f" % (M, min(pred(M, s) for s in np.linspace(-M, M, 402)[1:-1])) for M in Ms))

print("\nPart A: chamfer at t0, ratio measured / predicted by (4.1)")
def chamfer(k, A):
    s, c = S[k], Cc[k]; e = A*min(s, c)
    return np.maximum((1-e/s)*SS+h0*CC, SS+(h0-e/c)*CC)
for t0 in (-7.5, -5, -3, -1.5, 0, 0.5, 1.5, 3, 5, 7.5):
    k = int(np.argmin(np.abs(tg-t0))); t1 = float(tg[k]); s = t1-float(d)/2
    for A in (LD('1e-2'), LD('1e-3'), LD('1e-4')):
        K = chamfer(k, A); K1, _, _ = Phi(K)
        print("t0=%+.3f A=%.0e " % (t1, float(A)), "  ".join("M=%d %8.4f / %8.4f" % (M, float(I(K1, LD(M))/I(K, LD(M))), pred(M, s)) for M in Ms if abs(s) < M), flush=True)

print("\nPart B: other deformations (three successive one-step ratios; '-' = no mass in the window above rounding level)")
xs = np.concatenate([[LD(0)], np.exp(np.linspace(-14, 0, 6000, dtype=LD))])
fam = {"barrel": lambda A: np.array([np.max((1-A*xs**2)*s + h0*xs*c) for s, c in zip(SS, CC)], dtype=LD),
       "lens": lambda A: np.array([np.max(xs*s + h0*(1-A*xs**2)*c) for s, c in zip(SS, CC)], dtype=LD),
       "shallow cones": lambda A: np.maximum(C0, h0*(1+A)*CC), "rim": lambda A: np.maximum(C0, (1+A)*SS),
       "C + A*ball": lambda A: C0 + A, "(1-A)C + A*double cone": lambda A: (1-A)*C0 + A*np.maximum(SS, h0*CC)}
for name, f in fam.items():
    for A in (LD('1e-2'), LD('1e-3'), LD('1e-4'), LD('1e-5'), LD('1e-6')):
        B = [f(A)]
        for _ in range(3): B.append(Phi(B[-1])[0])
        out = []
        for i in range(3):
            out.append(" ".join("%8.3g" % float(I(B[i+1], LD(M))/I(B[i], LD(M))) if float(I(B[i], LD(M))) > 1000*noise[M] else "       -" for M in Ms))
        print("%-24s A=%.0e " % (name, float(A)), " | ".join(out), flush=True)
