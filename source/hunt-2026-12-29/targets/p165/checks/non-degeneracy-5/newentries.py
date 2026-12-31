#!/usr/bin/env python3
"""Test of the entries for s_k in the author's corrections 49 (HS of xi,zeta), 50 (op of omega), 51 (HS of omega),
first version of the list, with the vertex costs of tables.py."""
import io, contextlib
from fractions import Fraction as Fr
with contextlib.redirect_stdout(io.StringIO()):
    import tables as T
one, b, c5, half = T.one, T.b, T.c5, T.half
def run(om, title):
    print("==", title)
    for B in T.S:
        k = B[1]
        new50 = -half * one + c5 - half * (k + b)
        rep = max(new50, -one + c5)
        print("  k = M^(%-10s) omega op: own bound %-26s corr. 50: %-28s %s   with '+M^(-1+c5)': %s"
              % (k, om[B], new50, "ok" if om[B] <= new50 else "NOT PROVED", "ok" if om[B] <= rep else "NOT PROVED"))
run(T.om, "vertex bound op(B, N<->s_k) <= M^{-1} as in (B)")
# source B zeta_{U_7} -> s_k with the phase >= cMk (one big wave) or two waves >= ck: M^{-1} k^{-1/2}
src = {}
for B1 in T.BL:
    for B2 in T.BL:
        if B1 in T.xi:
            cost = T.opB(B1, B2)
            if T.isN(B1) and B2[0] == "s" and not (B1[0] == "Nlow" and B2[1] == one): cost = -one - half * B2[1]
            v = T.xi[B1] + cost
            if B2 not in src or v > src[B2]: src[B2] = v
run(T.fix(src, T.opA), "improved vertex bound op(B, N<->s_k) <= M^{-1} k^{-1/2}")
print("== HS entries")
for B in T.S:
    k = B[1]
    n49 = -half * k + c5; n51 = 2 * c5 + min(-half * one, -k)
    print("  k = M^(%-10s) xi HS: own %-22s corr. 49: %-20s %s | omega HS: own %-24s corr. 51: %-20s %s"
          % (k, T.xiH[B], n49, "ok" if T.xiH[B] <= n49 else "NOT PROVED", T.omH[B], n51, "ok" if T.omH[B] <= n51 else "NOT PROVED"))
# stability of the corrected table for omega (op) with the repaired entry
def cl(B):
    if B[0] == "s": return max(-half * one + c5 - half * (B[1] + b), -one + c5)
    return T.cl_om(B)
bad = [(B1, B2) for B1 in T.BL for B2 in T.BL if cl(B1) + T.opA(B1, B2) > cl(B2)]
print("stability of the table with the repaired entry under G*A: violations:", bad)
