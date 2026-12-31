#!/usr/bin/env python3
"""Exponents of every term of Lemma 7.3, 7.5, 7.6, 7.7: claimed in the text / own derivation / ratio to H.
Exact linear forms in (1,c1,b,c,c5), lexicographic order (1>>c1>>b>>c>>c5).  Losses M^{Cc''} are dropped.
A term is negligible iff ratio to H <= -c/20.   'python3 items2.py md' writes the markdown table,
'python3 items2.py sens' the admissible loss for every entry of Lemma 7.2."""
import io, contextlib, sys
from fractions import Fraction as Fr
with contextlib.redirect_stdout(io.StringIO()):
    from tables import E, one, c1, b, c, c5, half, eta, a, H, W, Lam6, O
q = lambda x, y=1: Fr(x, y)
m = lambda x, y=1: Fr(x, y) * one
h1 = -half * one
g16, g4 = -q(1, 16) * c, -m(1, 4)

BASE = dict(
    xiN=-one + c5, xiL=-half * one + c5 - 2 * b, xis=-half * one + c5,            # op(xi_{s_k}) = xis - k/2
    xif=-half * one + 2 * c5,                                                     # op(xi_{f_k}) = xif - k/2
    xiHN=O, xiHNp=-half * one + c5, xiHf=c5,                                      # HS(xi_{f_k}) = xiHf - k/2
    omU=-half * one, omN=-one + c5, oms=-half * one + c5 - b, omL=-half * one + c5 - 3 * b, omf=-half * one + 2 * c5,
    omHN=-half * one + c5, omHNp=-one + 3 * c5, omHs=-half * one + 2 * c5, omHL=-half * one + 2 * c5 - q(5, 2) * b,
    omHf=-half * one + 2 * c5,
    etU=eta, etN=eta - one + c5, ets=eta - half * one + c5, etL=eta - half * one + c5 - 2 * b,
    dzU=a, dzN=a - half * one + c5 - half * b, dzs=a + c5 - half * b, dzL=a + c5 - q(7, 2) * b)

def items(t):
    g = lambda n: t[n]
    xis = lambda k: g("xis") - half * k
    ets = g("ets") - half * b                     # op norm of et_s (k=n1 is the worst case)
    supL = g("etL") + half * b                    # |et_L|
    supet = -half * one + c5                      # |et| on N, s, L
    sm = max(supL, ets - half * one, -one, g("etN"), -m(3, 2))                      # (7.4)
    aU = max(g("etU") - half * one, g("dzU"))     # et_{U6}Z_{<=cM_-}, DZ_{U6} in L^2
    low = max(ets - half * b, supL, g("dzs") - half * b, g("dzL"))                  # low part of C in L^2
    Nrest = max(g("etN") - half * one, g("dzN"))  # et_{N-U6}Z, DZ_{N-U6} in L^2
    big = aU - half * one                         # with one more big factor
    LJ = max(g("dzL") + 3 * b - half * one, -half * one + g("dzL"))                 # DZ_L in (7.7): min over j at jM=n1^6
    Csm = max(ets - one, supL - half * one, g("dzs") - half * b - half * one, big, Nrest, aU - one, LJ)
    CL2 = max(supet - half * one, g("dzs"), g("dzL") + half * b, aU, Nrest)
    G47 = max(big, Nrest, low - half * one)       # coefficients with frequency 3M,4M,7M,10M: a further big factor
    T = []
    def it(p, w, cl, me): T.append((p, w, cl, me))
    # Lemma 7.3
    it("7.3", "ζ·s·Z·ξ, ω·s·ξ (h2)", m(-2) + 3 * c1, half * one + half * one - q(3, 2) * Lam6)
    it("7.3", "terms with s and 𝖿_k", m(-2) + 2 * c1, half * Lam6 + half * Lam6 - q(3, 2) * Lam6 + half * (Lam6 - one) + g("xif") - half * Lam6)
    it("7.3", "ζ·d·ξ, large (h1)", h1 - Lam6, h1 - Lam6)
    it("7.3", "ζ·d·ξ, small (HS(ξ)≲1)", half * b - Lam6, max(half * b - Lam6, O - Lam6) + g("xiHN"))
    it("7.3", "ζ·d·ξ, 𝗌, 𝖫 (h2)", -half * one + c5 - Lam6, max(g("xis"), g("xiL") + half * b) - Lam6)
    it("7.3", "terms with d and 𝖿_k", -one - half * Lam6 + 2 * c5, half * Lam6 + half * (Lam6 - one) - Lam6 + g("xif") - half * Lam6)
    # 7.5
    P = "7.5.1"
    it(P, "ẽ_{𝖭∖U6}", -one + eta - one + c5, g("omU") + h1 + g("etN"))
    it(P, "ẽ_𝗌 u_b", -one + eta - half * one + c5 - q(3, 2) * b, g("omU") + h1 + ets - half * one)
    it(P, "ẽ_𝖫 u_b", -one + eta - half * one + c5 - q(3, 2) * b, g("omU") + h1 + g("etL") - half * one)
    it(P, "ẽ_{U6} and two big waves", -one + eta - one, g("omU") + h1 + g("etU") - one)
    it(P, "ẽ_{U6}u_x with ẽ♯, ξ♯ or ω outside U7^W", -one + eta - half * one + g4, g("omU") + h1 + g("etU") - half * one + g4)
    it(P, "ẽ_{U6}u_x u_y, y≥n1", -one + eta + a - half * b, g("omU") + h1 + g("etU") + a - half * b)
    it(P, "pure, 7 non-resonant patterns (h3)", half * one - 2 * one + half * one + 2 * a, half * one - 2 * one + half * one + 2 * a)
    it(P, "**pure, resonant: main term (7.5)**", -one + eta + a, h1 + a + a)
    it(P, "error ω → iα_7Sψ", -one + eta + a + g16, h1 + (eta + a) + g("omU") + g16)
    it(P, "error α^{(n)}, n≥1", -half * one + 2 * a - half * c, h1 + 2 * a - half * c)
    it(P, "error u_x → v_2", h1 + a - half * one + half * one + a + g4, h1 + a - half * one + half * one + a + g4)
    P = "7.5.2"
    it(P, "large, ẽ_{U6}·(waves ≤c_*M) (h3)", -m(3, 2) - half * one + c5, half * one - 2 * one + half * one - half * one + (-half * one + c5))
    it(P, "large, others (h1)", -half * one - one + c5 - half * one + c5, h1 + g("omN") + max(g("etU") - half * one, g("etN"), ets, g("etL")))
    it(P, "small: HS(ω_{N7'})·(7.4)", eta - m(3, 2) + 4 * c5 - q(3, 2) * b, g("omHNp") + sm)
    it("7.5.3", "U3→𝗌", -one + c5 - b + eta - half * one + c5, g("oms") + h1 + max(g("etU") - half * one, g("etN"), ets - half * one, supL - half * one))
    it("7.5.4", "U3→𝖫", -half * one + 2 * c5 - q(5, 2) * b - one + c5, g("omHL") + max(a - half * one, g("etN"), supL - half * one, ets - half * one))
    P = "7.5.5"
    it(P, "𝖭∖U3→U7, large", g("xiN") - one, g("xiN") + h1 + g("etU") + g("omU"))
    it(P, "𝖭∖U3→U7, small", eta - m(3, 2) + 2 * c5 - q(3, 2) * b, g("xiHNp") + sm + g("omU"))
    it(P, "𝖭∖U3→𝖭∖U7, 𝗌, 𝖫", -2 * one + 4 * c5, max(g("omHN"), g("omHs"), g("omHL")) + supet + g("xiN"))
    P = "7.5.6"
    it(P, "𝗌→U7", -half * one + c5 - half * b - half * one + eta - half * one, xis(b) + h1 + max(g("etU") - half * one, g("etN"), ets - half * one, supL - half * one) + g("omU"))
    it(P, "𝗌→𝖭∖U7", None, max(xis(b) + h1 + g("etU") + g("omN"), g("omHNp") + supet + xis(one)))
    it(P, "𝗌→𝗌", -half * one + 2 * c5 + eta - half * one + c5 - half * b - half * one + c5 - half * b, g("omHs") + max(ets, supL, -one, g("etN")) + xis(b))
    it(P, "𝗌→𝖫", None, g("omHL") + max(ets, supL, -one, g("etN")) + xis(b))
    P = "7.5.7"
    it(P, "𝖫→U7", -half * one + c5 - q(3, 2) * b - half * one + (-half * one + c5 + eta), g("xiL") + half * b + max(g("etU") - half * one, g("etN"), ets - half * one, g("etL") - half * one) + g("omU"))
    it(P, "𝖫→𝖭∖U7", -half * one + c5 - q(3, 2) * b + eta - one + c5, g("xiL") + half * b + g("etU") + g("omN"))
    it(P, "𝖫→𝗌, 𝖫", -half * one + 2 * c5 - half * one + c5 - q(3, 2) * b - half * one + c5, max(g("omHs"), g("omHL")) + g("xiL") + half * b + max(ets, g("etL"), g("etU") - half * one))
    k = one
    it("7.5.8", "one block 𝖿_k (worst case k=M_+)", -2 * one + 2 * c5, max(g("omf") - half * k, g("omU") + g("xif") - half * k, g("xiL") + half * b + g("omf") - half * k + half * k) - half * k - half * k)
    it("7.5.8", "two blocks 𝖿_k (k=M_+)", -2 * one + 4 * c5, g("omHf") - half * k + supet + g("xif") - half * k)
    # 7.6
    P = "7.6.1"
    it(P, "ẽ_{𝖭∖U6}Z, ΔZ_{𝖭∖U6}, (low part)·u_b", h1 + a - half * one + c5 - half * b, h1 + max(Nrest, low - half * one))
    it(P, "ẽ_{𝗌,𝖫}Z_b (not named in the text)", None, h1 + max(ets - one, supL - half * one))
    it(P, "U6, big factor, with ♯-part or ΔZ outside U6^W", -one + a + g4, h1 + big + g4)
    it(P, "ẽ♯_{U6^W}Z_b, b≈−2M: remainder of (d4)", None, h1 + a + a + g16)
    it(P, "ẽ♯_{U6^W}α_{−2}u_b", h1 + eta + g4 - half * one + a, h1 + g("etU") + g4 - half * one + a)
    it(P, "U6 and two further big factors", None, h1 + big - half * one)
    it(P, "U6, x and a wave y≥n1", None, h1 + 2 * a - half * b)
    it(P, "pure, non-resonant (h3)", half * one - 2 * one + 2 * a, half * one - 2 * one + 2 * a)
    it(P, "**pure, resonant: main term (7.8)**", h1 + 2 * a, h1 + 2 * a)
    it(P, "errors of (d4), Lemma 7.2(e)", None, h1 + 2 * a + g16)
    it(P, "error u_x → v_2", None, h1 + 2 * a + g4)
    P = "7.6.2"
    it(P, "large (h1)", -half * one + a - one + c5, h1 + max(aU, low) + g("xiN"))
    it(P, "small, β=U7, one big wave (h3)", half * one - 2 * one + a + c5, half * one - 2 * one + half * one - half * one + CL2)
    it(P, "small, β=U7, two big waves (h1)", -one + a - half * one + c5, h1 + half * one - one + Csm)
    it(P, "small, β=𝖭∖(U∪U7), β=U large", -one + c5 + a - half * one + c5, g("xiN") + Csm)
    it(P, "small, border of U", -half * one + c5 - m(1, 4) + a - half * one + c5, g("xiHNp") - m(1, 4) + Csm)
    it(P, "small, β=𝗌", -half * one + c5 - half * one + a - half * one + c5, xis(b) - half * one + Csm)
    it(P, "small, β=𝖫 (h2)", -half * one + c5 - q(3, 2) * b + a - half * one + c5, g("xiL") + half * b + Csm)
    it(P, "small, β=𝖿_k", None, g("xif") - half * one - half * one + Csm)
    it("7.6.3", "U3→𝗌 (h1)", -half * one + a - half * one + c5 - half * b, h1 + G47 + xis(b))
    it("7.6.3", "U3→𝖫 (h2)", -half * one + c5 - q(3, 2) * b + a - half * one + c5, g("xiL") + half * b + G47)
    P = "7.6.4"
    it(P, "𝖭∖U3→𝖭∖U7, large", -2 * one + 2 * c5 - half * one + a, 2 * g("xiN") + h1 + max(aU, low))
    it(P, "𝖭∖U3→𝖭∖U7, small", a - half * one + c5 - one + c5, g("xiHN") + Csm + g("xiN"))
    it(P, "𝖫→U7 (h2)", None, g("xiL") + half * b + G47)
    it(P, "𝗌→U7 (h1)", None, h1 + G47 + xis(b))
    it("7.6.5", "𝗌,𝖫→𝗌,𝖫 (h2)", -one + 2 * c5 + a + c5 - half * b, max(xis(b) + xis(b) + half * b, 2 * g("xiL") + half * b, xis(b) + g("xiL") + half * b) + max(low, big, Nrest))
    it("7.6.5", "𝗌,𝖫↔𝖭∖U", -one + c5 - half * one + c5 + a, g("xiN") + max(g("xis"), g("xiL") + half * b) + max(aU, low))
    it("7.6.6", "one block 𝖿_k (k=M_+)", -one + 2 * c5 + a + c5 - half * one, g("xif") - half * one + max(aU - half * one, low - half * one, -Lam6) - half * one)
    it("7.6.6", "two blocks 𝖿_k (k=M_+)", -half * one + c5 - one + 2 * c5 + a + c5, g("xiHf") - half * one + g("xif") - half * one + max(aU, low, g("dzs"), g("dzL") + half * b))
    it("7.7", "α^T → −α^0 (d4)", -half * one + 2 * a + g16, h1 + 2 * a + g16)
    it("7.7", "p, z, β → representative truth", None, h1 + 2 * a - 3 * b)
    return T

def fmt(x):
    if x is None: return "–"
    s = ""
    for v, n in zip(x, ("", "c₁", "b", "c", "c₅")):
        if v == 0: continue
        sg = "−" if v < 0 else ("+" if s else "")
        v = abs(v)
        if n and v == 1: t = n
        elif v.denominator == 1: t = "%d%s" % (v.numerator, n)
        elif n: t = ("%s%s/%d" % (v.numerator if v.numerator != 1 else "", n, v.denominator))
        else: t = "%d/%d" % (v.numerator, v.denominator)
        s += sg + t
    return s or "0"

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "md"
    T = items(BASE)
    if mode == "md":
        print("| place | term | claimed exponent | my exponent | claimed/H | mine/H |\n|---|---|---|---|---|---|")
        for p, w, cl, me in T:
            print("| %s | %s | %s | %s | %s | %s |" % (p, w, fmt(cl), fmt(me), fmt(cl - H) if cl is not None else "–", fmt(me - H)))
        bad = [(p, w) for p, w, cl, me in T if me - H > -q(1, 20) * c and "main" not in w]
        worse = [(p, w, fmt(cl), fmt(me)) for p, w, cl, me in T if cl is not None and me > cl]
        print("\nnumber of terms:", len(T), "\nnot negligible (except the main terms):", bad, "\nown bound larger than the claim:", worse)
        print("\nclosest to the border (mine/H):")
        for p, w, cl, me in sorted(T, key=lambda r: r[3], reverse=True)[:16]: print("  ", p, w, fmt(me - H))
        print("\nclosest to the border (claimed/H):")
        for p, w, cl, me in sorted([r for r in T if r[2] is not None], key=lambda r: r[2], reverse=True)[:16]: print("  ", p, w, fmt(cl - H))
    else:
        print("| entry | value | largest admissible extra factor | term that breaks first |\n|---|---|---|---|")
        for n in BASE:
            best = None
            for num in range(1, 401):
                d = Fr(num, 16) * b if num <= 200 else Fr(num - 200, 200) * one
                t = dict(BASE); t[n] = t[n] + d
                br = [(p, w) for p, w, cl, me in items(t) if "main" not in w and me - H > -q(1, 20) * c]
                if br: best = (d, br[0]); break
            print("| %s | %s | %s | %s |" % (n, fmt(BASE[n]), ("< M^{%s}" % fmt(best[0])) if best else "≥ M", ("%s %s" % best[1]) if best else "–"))
