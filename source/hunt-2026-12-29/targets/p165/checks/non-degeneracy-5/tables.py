#!/usr/bin/env python3
"""Exponent bookkeeping for Lemma 7.2 (own derivation of the vertex costs).
Every quantity is M^x; x is an exact linear form in (1,c1,b,c,c5) with rational coefficients,
compared lexicographically (1 >> c1 >> b >> c >> c5 > 0), i.e. c5 << c << b << c1 << 1.
Factors M^{C c''} are dropped (they are <=_+ 1).

The tables are checked in two ways:
  (S) stability: source <= entry and (vertex A) o entry <= entry for all pairs of blocks;
  (F) the fixed point of the propagation is computed and compared with the entry of the text.
"""
from fractions import Fraction as Fr
from itertools import product

class E(tuple):
    names = ("", "c1", "b", "c", "c5")
    def __new__(cls, *a):
        a = list(a) + [0] * (5 - len(a))
        return tuple.__new__(cls, [Fr(x) for x in a])
    def __add__(s, o): return E(*[x + y for x, y in zip(s, o)])
    def __sub__(s, o): return E(*[x - y for x, y in zip(s, o)])
    def __neg__(s): return E(*[-x for x in s])
    def __mul__(s, r): return E(*[x * Fr(r) for x in s])
    __rmul__ = __mul__
    def __repr__(s):
        out = []
        for x, n in zip(s, s.names):
            if x == 0: continue
            out.append(("%s" % x) + ("*" + n if n else ""))
        return " + ".join(out) if out else "0"

O = E(0)
c1, b, c, c5 = E(0, 1), E(0, 0, 1), E(0, 0, 0, 1), E(0, 0, 0, 0, 1)
one = E(1)
half = Fr(1, 2)
eta = -half * c            # eta = M^{-c/2}
a = eta - half * one       # a = eta M^{-1/2}
H = -half * one + 2 * a    # H = M^{-1/2} a^2
W = one - c
Lam6 = 2 * one - 2 * c1

# ---- blocks -----------------------------------------------------------------------------------
S = [("s", k) for k in [b, 2 * b, E(0, 1), E(Fr(1, 10)), E(Fr(1, 4)), E(half), E(Fr(3, 4)), E(Fr(9, 10)),
                        one - c1, one - b, one - c, one - c5, one]]     # last = k ~ M_- (c''-loss dropped)
F = [("f", k) for k in [one, one + c5, one + c, one + b, one + c1, E(Fr(5, 4)), E(Fr(3, 2)), E(Fr(7, 4)), Lam6]]
N = [("U", one), ("UW", one), ("mU", one), ("N'", one), ("Nlow", one), ("Nhigh", one)]
# U = U_i without U_i^W, UW = window, mU = -U_i, N' = N minus (U_i u -U_i), Nlow/Nhigh = ends of N near M_-, M_+
L = [("L", O)]
BL = N + S + L + F
isN = lambda B: B[0] in ("U", "UW", "mU", "N'", "Nlow", "Nhigh")

def opA(B1, B2):
    """operator cost of  G A : B1 -> B2   (Lemma 2.2, (2.6), (A))."""
    t1, k1 = B1; t2, k2 = B2
    if t1 == "L" and t2 == "L": return -3 * b
    if t1 == "L": return -half * k2 if k2 > b else O           # L -> k
    if t2 == "L": return -3 * b + (-half * k1 if k1 > b else O)
    if isN(B1) and isN(B2):
        if t1 == t2: return E(-Fr(1, 4))
        s = {t1, t2}
        if s == {"U", "UW"}: return -half * (one + W)           # leaving the window: |k-k'| >= cW
        if s <= {"N'", "Nlow", "Nhigh"}: return E(-Fr(1, 4))
        # N' touches U and mU (border), but the history argument is used there (see text); large otherwise
        return -one
    # neighbours at the ends of N
    if {t1, t2} == {"s", "Nlow"} and (k1 if t1 == "s" else k2) == one: return E(-Fr(1, 4))
    if {t1, t2} == {"f", "Nhigh"} and (k1 if t1 == "f" else k2) == one: return E(-Fr(1, 4))
    if t1 == t2 and k1 == k2: return -Fr(1, 4) * k1
    return -half * (k1 + k2)

def fix(src, cost, blocks=BL, n=40):
    cur = dict(src)
    for _ in range(n):
        new = dict(cur)
        for B2 in blocks:
            for B1 in blocks:
                if B1 in cur:
                    v = cur[B1] + cost(B1, B2)
                    if B2 not in new or v > new[B2]: new[B2] = v
        if new == cur: break
        cur = new
    else:
        print("no convergence")
    return cur

def show(name, comp, claim):
    print("==", name)
    bad = 0
    for B in BL:
        v = comp.get(B); w = claim(B)
        if w is None: continue
        ok = v is None or v <= w
        bad += (not ok)
        print("  %-6s %-14s computed %-34s claimed %-34s %s" % (B[0], B[1] if B[0] in "sf" else "", v, w, "ok" if ok else "<<<<<<<< LARGER"))
    print("  ->", "all entries ok" if not bad else "%d entries larger than claimed" % bad)
    return bad

# ---- row xi, zeta (op) --------------------------------------------------------------------------
src = {("UW", one): O}
xi = fix(src, opA)
def cl_xi(B):
    t, k = B
    if t in ("U", "UW"): return O
    if isN(B): return -one + c5
    if t == "s": return -half * one + c5 - half * k
    if t == "L": return -half * one + c5 - 2 * b
    if t == "f": return -half * (k + one) + 2 * c5
show("xi,zeta op", xi, cl_xi)

# ---- (B): operator cost of B = D^2N(w)[Z,.] : X -> X' ------------------------------------------------
def opB(B1, B2):
    """my own bounds.  Z_y has X-norm M^{-y/2}, u_y sup M^{-y/2}; (2.2), L4L4L2, sup."""
    t1, k1 = B1; t2, k2 = B2
    if isN(B1) and isN(B2):
        if t1 == t2 or {t1, t2} == {"U", "UW"}:
            return -half * one if t1 == t2 else -half * one - half * W      # leaving the window needs y >= cW
        if {t1, t2} <= {"N'", "Nlow", "Nhigh"}: return -half * one
        return -one
    if t1 == "L" or t2 == "L":
        # slaved factor by its sup norm n_1^{1/2}|| ||_{L2}; result in L2_x (then K gives n_1^{-3})
        other = B2 if t1 == "L" else B1
        k = other[1]
        big = -half * k if k > b else O                       # Z_k or u_k Z_low in L2
        if t1 == "L" and t2 == "L": return half * b - 3 * b
        if t1 == "L": return half * b + big
        # k -> L :  ||P_{<=2n1} B F_k||_{L2}: Z_k F_k in L4L4, u_k Z F_k
        return -3 * b + big
    same = (t1 == t2 and k1 == k2) or ({t1, t2} == {"s", "Nlow"} and k1 == k2) or ({t1, t2} == {"f", "Nhigh"} and k1 == k2)
    kb, ks = max(k1, k2), min(k1, k2)
    reg = O
    if t1 == "f" or t2 == "f": reg = half * (kb - one)        # ||Z||_{(k)} <= (k/M)^{1/2}
    if same: return -half * kb + reg                          # Z_{<=k/8} F (2.2), Z_y (y>=k/8) L4L4
    # separated: Z_{kb}: ||Z_kb||_{L2} ||F H||_{L2} = -kb/2 - kb/2 ; u_kb Z: the same
    if t1 != "f" and t2 != "f": return -kb
    # one of them f: if only one of them is f the other one (without a visit) lives in R_M -> no loss
    if (t1 == "f") != (t2 == "f"): return -kb + (reg if t1 == "f" else O)
    return -kb + reg

# ---- row omega (op) ----------------------------------------------------------------------------
src = {}
for B1 in BL:
    for B2 in BL:
        if B1 in xi:
            v = xi[B1] + opB(B1, B2)
            if B2 not in src or v > src[B2]: src[B2] = v
om = fix(src, opA)
def cl_om(B):
    t, k = B
    if t in ("U", "UW"): return -half * one
    if isN(B): return -one + c5
    if t == "s": return -half * one + c5 - b
    if t == "L": return -half * one + c5 - 3 * b
    if t == "f": return -half * one + 2 * c5 - half * k
show("omega op", om, cl_om)
print("  omega in U_i outside of the window: ", om[("U", one)], " (claim (c): <= -3/4)")

# is the TABLE itself (uniform entries) stable under G*A ?
print("== stability of the table omega (uniform entry in s_k) under G*A")
for B1 in BL:
    for B2 in BL:
        v = cl_om(B1) + opA(B1, B2)
        if v > cl_om(B2): print("   not stable:", B1, "->", B2, v, ">", cl_om(B2))

# ---- HS rows --------------------------------------------------------------------------------------
def hsA(B1, B2):
    """HS cost of A on op-bounded states:  (h1) sep^{-1/2} ||G||_{L2(R_M)}, (h2) n^{1/2}||G||.  None = not available."""
    t1, k1 = B1; t2, k2 = B2
    if t1 == "L" or t2 == "L":
        o = B2 if t1 == "L" else B1
        G = half * (one - o[1])                              # ||u_k||_{(R_M)}
        if t1 == "L" and t2 == "L": return -3 * b + half * b + half * one
        return half * b + G + (-3 * b if t2 == "L" else O)
    if isN(B1) and isN(B2):
        if t1 == t2 or {t1, t2} == {"U", "UW"} or {t1, t2} <= {"N'", "Nlow", "Nhigh"}:
            return None                                      # small transitions: no HS bound
        if {t1, t2} <= {"U", "UW", "mU"}: return O           # conj. transition with low coefficient, ||G|| <= M^{1/2}
        return -half * one                                   # needs a big wave
    kb = max(k1, k2)
    if k1 == k2: return None
    G = half * (one - kb)                                    # u_kb
    return -half * kb + G
def hsprop(op, srcHS):
    cur = dict(srcHS)
    for B1 in BL:
        for B2 in BL:
            h = hsA(B1, B2)
            if h is None or B1 not in op: continue
            v = op[B1] + h
            if B2 not in cur or v > cur[B2]: cur[B2] = v
    return fix(cur, lambda x, y: None if False else opA(x, y))

# E_3 states: U_i itself carries HS ~ M (all of E): exclude it as a source of HS
def fixHS(src):
    cur = dict(src)
    for _ in range(40):
        new = dict(cur)
        for B1 in cur:
            if B1[0] in ("U", "UW"): continue
            for B2 in BL:
                if B2[0] in ("U", "UW"): continue
                v = cur[B1] + opA(B1, B2)
                if B2 not in new or v > new[B2]: new[B2] = v
        if new == cur: return cur
        cur = new
    print("HS no convergence"); return cur
def hs0(op, srcHS):
    cur = dict(srcHS)
    for B1 in BL:
        for B2 in BL:
            if B2[0] in ("U", "UW"): continue
            h = hsA(B1, B2)
            if h is None or B1 not in op: continue
            v = op[B1] + h
            if B2 not in cur or v > cur[B2]: cur[B2] = v
    return fixHS(cur)
xiH = hs0(xi, {})
def cl_xiH(B):
    t, k = B
    if t in ("U", "UW"): return None
    if t == "mU": return O
    if isN(B): return -half * one + c5
    if t == "f": return -half * k + c5
    return None
show("xi,zeta HS", xiH, cl_xiH)
print("   (blank entries of the text) s:", [(str(B[1]), str(xiH[B])) for B in S], " L:", xiH[L[0]])

def hsB(B1, B2):
    """HS of B on op-bounded states."""
    t1, k1 = B1; t2, k2 = B2
    if t1 == "L" or t2 == "L":
        o = B2 if t1 == "L" else B1
        G = -half * o[1] if o[1] > b else O
        if t1 == "L" and t2 == "L": return -3 * b + half * b
        return half * b + G + (-3 * b if t2 == "L" else O)
    if isN(B1) and isN(B2):
        if t1 == t2 or {t1, t2} == {"U", "UW"} or {t1, t2} <= {"N'", "Nlow", "Nhigh"}: return None
        if {t1, t2} <= {"U", "UW", "mU"}: return -half * one         # G = R Z, ||Z|| <= 1
        return -one
    if t1 == "s" and t2 == "s":                                   # (h2) with n = min, ||G|| = ||Z_{max}|| or ||Z||
        if k1 == k2: return half * k1
        kb = max(k1, k2); return min(half * min(k1, k2) - half * kb, -half * kb - half * kb)
    kb = max(k1, k2)
    if k1 == k2: return None
    reg = half * (kb - one) if t1 == "f" else O
    return -half * kb - half * kb + reg
srcH = {}
for B1 in BL:
    for B2 in BL:
        if B2[0] in ("U", "UW"): continue
        h = hsB(B1, B2)
        if h is not None and B1 in xi:
            v = xi[B1] + h
            if B2 not in srcH or v > srcH[B2]: srcH[B2] = v
        if B1 in xiH and B1[0] not in ("U", "UW"):
            v = xiH[B1] + opB(B1, B2)
            # both bounds are bounds for the same term: take the better one for same-block terms, else both valid -> min
            if h is not None:
                v = min(v, xi[B1] + h)
                # replace: recompute max properly below
            if h is None and (B2 not in srcH or v > srcH[B2]): srcH[B2] = v
# proper max over B1 of min(of the available bounds)
srcH = {}
for B2 in BL:
    if B2[0] in ("U", "UW"): continue
    best = None
    for B1 in BL:
        cand = []
        h = hsB(B1, B2)
        if h is not None: cand.append(xi[B1] + h)
        if B1 in xiH and B1[0] not in ("U", "UW"): cand.append(xiH[B1] + opB(B1, B2))
        if not cand:
            print("no HS bound available for B:", B1, "->", B2); continue
        v = min(cand)
        if best is None or v > best: best = v
    srcH[B2] = best
omH = dict(srcH)
for B2 in BL:
    if B2[0] in ("U", "UW"): continue
    for B1 in BL:
        h = hsA(B1, B2)
        if h is None: continue
        # term A omega_{B1}: HS(A) op(omega) -- only needed for B1 = U_i; for the other blocks HS(omega) op(A) by fixHS
        if B1[0] in ("U", "UW"):
            v = om[B1] + h
            if v > omH[B2]: omH[B2] = v
omH = fixHS(omH)
def cl_omH(B):
    t, k = B
    if t in ("U", "UW"): return None
    if t == "mU": return -half * one + c5
    if isN(B): return -one + 3 * c5
    if t == "s": return -half * one + 2 * c5
    if t == "L": return -half * one + 2 * c5 - Fr(5, 2) * b
    if t == "f": return -half * (k + one) + 2 * c5
show("omega HS", omH, cl_omH)

# ---- row etilde -----------------------------------------------------------------------------------
src = {("UW", one): eta}
et = fix(src, opA)
phi = lambda B: half * max(one, B[1]) - Fr(3, 2) * Lam6 if B[0] != "L" else half * one - Fr(3, 2) * Lam6 - b
for B in BL: et[B] = max(et[B], phi(B))
et = fix(et, opA)
def cl_et(B):
    t, k = B
    if t in ("U", "UW"): return eta
    if isN(B): return eta - one + c5
    if t == "s": return eta - half * one + c5 - half * k
    if t == "L": return eta - half * one + c5 - 2 * b
    if t == "f": return max(eta - half * (k + one) + 2 * c5, -Lam6)
show("etilde", et, cl_et)

# ---- row Delta Z : source B'_{et} Z + r_Phi -----------------------------------------------------------
def srcDZ():
    s = {}
    def put(B, v):
        if B not in s or v > s[B]: s[B] = v
    supet = lambda B: (min(half * B[1] + et[B], -half * B[1]) if B[0] == "s" else half * b + et[B])
    for B2 in BL:
        t2, k2 = B2
        fac = -3 * b if t2 == "L" else O
        # et_{U^W} (sup a, X-norm eta), et_{U minus window} (X-norm et[U])
        if t2 == "UW": put(B2, eta - half * one)                                 # et_6 Z_low, (2.2)
        elif t2 == "U": put(B2, max(eta - half * one - half * W, et[("U", one)] - half * one))
        elif isN(B2): put(B2, -one + eta - half * one)                            # one more big factor or non-resonant
        elif t2 == "s" or t2 == "L": put(B2, fac + max(a - half * one, et[("U", one)] - half * one))
        elif t2 == "f": put(B2, max(a - half * k2, et[("U", one)] - half * k2))
        for B1 in BL:                                                             # et_{B1} Z_y, et_{B1} u_y Z
            t1, k1 = B1
            if t1 in ("U", "UW"): continue
            if t1 == "s" or t1 == "L":
                kk = k1 if t1 == "s" else O
                if t2 in ("L",): out = O
                else: out = k2
                if out > kk: y = out                                                # the other factor carries the output
                elif out == kk: y = None
                else: y = kk
                if t1 == "s":
                    if y is None: v = et[B1] - half * kk                            # (2.2) with Z_low, L4L4 with Z_y
                    else: v = max(et[B1] - half * y - half * max(y, kk) if y != kk else et[B1] - half * y,
                                  et[B1] - half * kk - half * y)                    # Z_y ; u_y Z_low
                else:
                    v = supet(B1) + (-half * out if out > b else O)
                put(B2, v + fac)
            elif isN(B1):
                if isN(B2): v = et[B1] - half * one
                elif t2 == "f": v = et[B1] - half * k2 - half * one
                else: v = et[B1] - half * one
                put(B2, v + fac)
            else:                                                                 # f
                reg = half * (k1 - one)
                if t2 == "f" and k1 == k2: v = et[B1] - half * k1 + reg
                else:
                    y = max(k1, k2) if t2 == "f" else k1
                    v = et[B1] - half * y - half * y + reg if y != k1 else et[B1] - half * y + reg
                put(B2, v + fac)
        # r_Phi
        put(B2, (half * (k2 - one) if t2 == "f" else O) - Lam6)
    return s
dZ = fix(srcDZ(), opA)
def cl_dZ(B):
    t, k = B
    if t in ("U", "UW"): return a
    if isN(B): return a - half * one + c5 - half * b
    if t == "s": return max(a + c5 - half * k - half * b, a - half * one)
    if t == "L": return a + c5 - Fr(7, 2) * b
    if t == "f": return max(a + c5 - half * k, -Lam6 + half * (k - one))
show("Delta Z", dZ, cl_dZ)
print("  Delta Z in U_6 outside of the window:", dZ[("U", one)], "(claim (c): <= a - 1/4 =", a - E(Fr(1, 4)), ")")
