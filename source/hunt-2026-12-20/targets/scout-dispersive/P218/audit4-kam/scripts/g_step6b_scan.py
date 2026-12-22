#!/usr/bin/env python3
"""Step 6 (b): brute-force minimum over all positions of n (old mode) and m (new mode) of the exponent e(n,m) in
      eps_{nu(n)}^{1-14 iota} e^{-(mu/4)|x_n-x_m|} |I_m|  =  eps_{nu+1}^{e(n,m)}.
The claim needs e > 1 with a margin that absorbs the slow factors.  mu/4 is replaced by its lower bound kap used in the
text (weak version) and by 2 kap (true, because kap <= mu/8).  Lengths in units of L_0, log(1/eps_0) = 1.
Negative control: the same scan with S_nu := {|x_s| <= L_nu} instead of 2 L_nu must fail."""
import numpy as np

iota = 1e-3
NU = 45


def scan(facS, weight, facN=1.0):
    """facS: S_nu = {|x_s| <= facS*L_nu};  weight: mu/4 = weight*kap"""
    ell = np.array([(6 / 5) ** nu for nu in range(NU + 2)])          # log(1/eps_nu)
    L = ell.copy()                                                      # L_nu in units of L_0: kap*L_nu = (12/5) ell_nu
    out = {}
    for nu in list(range(0, 12)) + [20, 30, NU]:
        ln1 = ell[nu + 1]
        for ntype in ("normal", "S"):
            R = L if ntype == "normal" else facS * L
            xn = np.linspace(0, R[nu], 4001)
            first = np.searchsorted(R[:nu + 1], xn - 1e-12)             # nu(n) = first index with |x_n| <= R
            assert (first <= nu).all()
            small = (1 - 14 * iota) * ell[first]
            for mtype in ("normal", "S"):
                Rm = L if mtype == "normal" else facS * L
                xm = np.linspace(Rm[nu], Rm[nu + 1], 401)
                D = np.abs(xm[None, :] - xn[:, None])                    # smallest possible |x_n-x_m|
                if ntype == "S" and mtype == "S":                        # sparseness: |x_n| <= |x_m|/2
                    adm = xn[:, None] <= xm[None, :] / 2
                else:
                    adm = np.ones_like(D, dtype=bool)
                Im = 0.75 * ln1 if mtype == "normal" else 0.0            # |I_m| <= eps_{nu+1}^{3/4}, resp. <= 1
                e = (small[:, None] + weight * (12 / 5) * D + Im) / ln1
                e = np.where(adm, e, np.inf)
                i, j = np.unravel_index(e.argmin(), e.shape)
                key = (ntype, mtype)
                if key not in out or e[i, j] < out[key][0]:
                    out[key] = (e[i, j], nu, xn[i] / L[nu], xm[j] / L[nu], first[i])
    return out


ok = True
for facS, weight, name in ((2.0, 1.0, "text: S_nu with 2L_nu, mu/4 replaced by kap"), (2.0, 2.0, "S_nu with 2L_nu, mu/4 replaced by 2 kap"),
                           (1.0, 1.0, "NEGATIVE CONTROL: S_nu with L_nu")):
    r = scan(facS, weight)
    print(name)
    for (nt, mt), (e, nu, a, b, f) in sorted(r.items()):
        print(f"   n {nt:6s}  m {mt:6s}: smallest exponent {e:.4f} at nu = {nu}, |x_n| = {a:.3f} L_nu, |x_m| = {b:.3f} L_nu, nu(n) = {f}")
    worst = min(v[0] for v in r.values())
    print(f"   worst {worst:.4f}")
    ok = ok and ((worst > 1.1) if facS == 2.0 else (worst < 1.0))
print("lower bound of the text for m normal: (5/12)(1-14 iota)+3/4 =", 5 / 12 * (1 - 14 * iota) + 0.75)
print("ALL OK (text: > 1.1; control fails as it must)" if ok else "PROBLEM")
