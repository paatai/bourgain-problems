# Compatibility of all exponent inequalities used in NOTE-NON-DEGENERACY-ODD-POWERS.md (version 2, all three parts), exact rational arithmetic.
# Every quantity is represented by its exponent (power of M).  Cp = constant hidden in "<~_+" and in C_6, C_9, C_9'.
# Hierarchy: c3 = 1/(100p), c1 = c3/R, b = c1/R, c = b/R, c'' = c/(R*Cp^3), c5 = Cp^2 c'', eps = c''/(R*Cp).
from fractions import Fraction as F

def run(p, Cp, R):
    c3 = F(1, 100*p); c1 = c3/R; b = c1/R; c = b/R
    cc = c/(R*Cp**3); c5 = Cp**2*cc; eps = cc/(R*Cp)
    C9 = C9p = Cp
    L = Cp*cc                      # loss M^{Cc''}
    a = -F(1,2)-c/2; eta = -c/2; H = -F(3,2)-c; W = 1-c; n1 = b
    delta = -F(1,2)+c3; Lam = 2-c1; L6 = 2-2*c1; m0 = -1+c/2; n2 = c/8
    M_minus = 1-cc; M_plus = 1+cc; mprime = -1+c1; jst = 3*c1
    neg = H-c/20                   # "negligible" in Section 7
    out = []
    def lt(name, lhs, rhs):
        out.append((name, lhs < rhs, lhs, rhs))
    # ---- Section 0, 4
    lt("4 c + Cc'' < 2c", c+L, 2*c)
    lt("4 2c < c1 - 8b", 2*c, c1-8*b)
    lt("4 net: 7b < 8b", 7*b, 8*b)
    lt("4 M^{2-2c} >> M l^{p+1}", F(1)+L, 2-2*c)
    lt("0 Lambda6 < L", L6, F(2))
    lt("0 Lambda < L", Lam, F(2))
    lt("5.2 Lambda6 M^{2c''} << Lambda", L6+2*cc+L, Lam)
    lt("0 eps << c''", Cp*eps, cc)
    # ---- Section 2
    lt("2.3 c5 << c", c5, c)
    lt("2.3 loss < c5/2", L, c5/2)
    lt("2.3 c5/2 + loss < b/4", c5/2+L, b/4)
    lt("2.3 M_-: 1/2 - c5 < 1/2 - c5/2 + loss: L< c5/2", L, c5/2)
    # ---- Section 3
    lt("3.1 W<=|I|<=M: M^{-1/4} loss -> M^{-1/5}", -F(1,4)+L, -F(1,5))
    lt("3.3 n2 < n1", n2, n1)
    lt("3.3 n2^2 << M m0", 2*n2+L, 1+m0)
    lt("3.3 M^{-c/4} <= M^{-c/16}", -c/4+L, -c/16)
    lt("3.3 (m0 M)^{1/2} M^{-1/4} <= M^{-1/5}", (m0+1)/2-F(1,4)+L, -F(1,5))
    lt("3.3 m0 W small", m0+W+L, F(0))
    lt("3.3 m0/W small", m0-W+L, -c/16)
    lt("3.3 St3 M^-1 m0^{1/2} a << a^2", -1+m0/2+a+L, 2*a)
    lt("3.3 St3 M^{-c/16+loss} small", -c/16+L, F(0))
    lt("3.4 g^{-1/4}+(g m')^{-1/2} <= M^{-1/2+c1/2+}", -(L6+mprime)/2+L, -F(1,2)+c1)
    lt("3.4 g^{-1/4} <= M^{-1/2+c1}", -L6/4+L, -F(1,2)+c1)
    lt("3.4 (m'M)^{1/2}(g^{-1/4}+W^{-1/2}) <= M^{-1/2+c1+}: g", (mprime+1)/2-L6/4+L, -F(1,2)+c1+c1/4)
    lt("3.4 j* m' < M^{-1/2+c1}", jst+mprime+L, -F(1,2)+c1)
    lt("3.4 g>=M^3 part", -3+cc+L, -L6-F(1,2)+c1)
    # ---- Section 5
    lt("5.1 contraction 2c3(p-1)-1/2 < -2/5", 2*c3*(p-1)-F(1,2)+L, -F(2,5))
    lt("5.1 -2/5 < -b/5", -F(2,5), -b/5)
    lt("5.1 loss < b/20", L, b/20)
    lt("5.3 |e| <= delta (C M^{-c/2} l <1)", -c/2+L, F(0))
    lt("5.3 delta < M^{-1/2+3c3/2}", delta, -F(1,2)+F(3,2)*c3)
    # ---- Section 6 : everything must be < -3+4c1
    P6 = -3+4*c1
    lt("6.4 Lambda6^{-3/2} M^{3c5}", -F(3,2)*L6+Cp*c5, P6)
    lt("6.5A Lambda6^{-1} M^{-1+3c5}", -L6-1+3*c5+L, P6)
    lt("6.5D M^{-1/2+Cc5} M Lambda6^{-2}", -F(1,2)+Cp*c5+1-2*L6, P6)
    lt("6.5D M^{-1/2+Cc5} Lambda6^{-3/2} M^{1/2}", Cp*c5-F(3,2)*L6, P6)
    lt("6.5D Lambda6^{-2}", -2*L6+L, P6)
    lt("6.5D M_+ << (M Lambda6)^{1/2}", M_plus+L, (M_minus+L6)/2)
    lt("6.5E Lambda6^{-1}M^{-1+c1+c5}", -L6-1+c1+Cp*c5, P6)
    lt("6.5E M_+ << (j* Lambda6)^{1/2}", M_plus+L, (jst+L6)/2)
    lt("6.5E middle", -L6-F(1,2)+c5-(jst+L6)/2+L, P6)
    lt("6.5E high", -L6-(M_minus+L6)/2+L, P6)
    # ---- Section 7
    lt("7 eta^2 vs n1: -b/2+4c5 <= -10c", -b/2+4*c5+L, -10*c)
    lt("7.5.1 e_{N-U6}", -1+eta-1+c5+L, neg)
    lt("7.5.1 e_{s,L}u_b", -1+eta-F(1,2)+c5-F(3,2)*b+L, neg)
    lt("7.5.1 two big waves", -1+eta-1+L, neg)
    lt("7.5.1 sharp M^{-1/4}", -1+eta-F(1,2)-F(1,4)+L, neg)
    lt("7.5.1 wave >= n1", -1+eta+a-b/2+L, neg)
    lt("7.5.1 non-resonant (h3)", F(1,2)-2+F(1,2)+2*a+L, neg)
    lt("7.5.1 omega -> i alpha S psi", -1+eta+a-c/16+L, neg)
    lt("7.5.1 u_x -> v_2", -F(1,2)+2*a-F(1,4)+L, neg)
    lt("7.5.2 large (h3)", -F(3,2)-F(1,2)+c5+L, neg)
    lt("7.5.2 large (h1)", -F(1,2)-1+c5-F(1,2)+c5+L, neg)
    lt("7.5.2 small", eta-F(3,2)+4*c5-F(3,2)*b+L, neg)
    lt("7.5.3", -1+c5-b+eta-F(1,2)+c5+L, neg)
    lt("7.5.4", -F(1,2)+2*c5-F(5,2)*b-1+c5+L, neg)
    lt("7.5.5 small", eta-F(3,2)+2*c5-F(3,2)*b+L, neg)
    lt("7.5.5 large", -2+4*c5+L, neg)
    lt("7.5.6 s->U7", -F(1,2)+c5-b/2-F(1,2)+eta-F(1,2)+L, neg)
    lt("7.5.6 s->s", -F(1,2)+2*c5+eta-F(1,2)+c5-b/2-F(1,2)+c5-b/2+L, neg)
    lt("7.5.7 L->U7", -F(1,2)+c5-F(3,2)*b-F(1,2)+c5+eta-F(1,2)+L, neg)
    lt("7.5.7 L->N", -F(1,2)+c5-F(3,2)*b+eta-1+c5+L, neg)
    lt("7.5.7 L->s,L", -F(1,2)+2*c5-F(1,2)+c5-F(3,2)*b-F(1,2)+c5+L, neg)
    lt("7.5.8", -2+4*c5+L, neg)
    lt("7.6.1 n1^{-1/2}", -F(1,2)+a-F(1,2)+c5-b/2+L, neg)
    lt("7.6.1 sharp", -1+a-F(1,4)+L, neg)
    lt("7.6.1 (d4)", -F(1,2)+2*a-c/16+L, neg)
    lt("7.6.1 two further", -F(1,2)+a-1+L, neg)
    lt("7.6.2 large", -F(1,2)+a-1+c5+L, neg)
    lt("7.6.2 beta=U7", F(1,2)-2+a+c5+L, neg)
    lt("7.6.2 border", -F(1,2)+c5-F(1,4)+a-F(1,2)+c5+L, neg)
    lt("7.6.2 beta=L", -F(1,2)+c5-F(3,2)*b+a-F(1,2)+c5+L, neg)
    lt("7.6.4 small", a-F(1,2)+c5-1+c5+L, neg)
    lt("7.6.5", -1+2*c5+a+c5-b/2+L, neg)
    lt("7.6.6 one", -1+2*c5+a+c5-F(1,2)+L, neg)
    lt("7.6.6 Lambda6", -1+2*c5-L6+L, neg)
    lt("7.6.6 both", -F(1,2)+c5-1+2*c5+a+c5+L, neg)
    lt("7.7 alpha^T+alpha^0", -F(1,2)+2*a-c/16+L, neg)
    lt("7.7 n1^{-3} replacement", -F(1,2)+2*a-3*b+Cp*L, neg)
    lt("7.1 M^{-c/20+loss} <= M^{-c/40}", -c/20+L, -c/40)
    lt("7.3 (s)", -2+3*c1+L, -F(7,4))
    lt("7.3 (d) large", -F(1,2)-L6+L, -F(7,4))
    lt("7.3 (d) f_k", -1-L6*(F(1,2)-c5)+L, -F(7,4))
    lt("7.3 M^{-7/4} negligible", -F(7,4), neg)
    # ---- Section 8
    lt("8.2 n1 << W", b+L, W)
    lt("8.2 n1 M << W M (displacement)", b+1+L, W+1)
    lt("8.2 r: M^{-3/8} N^C small", -F(3,8)+L, F(0))
    lt("8.2 r: a n1^{1/2} M^{-1} << a^2", a+b/2-1+L, 2*a)
    lt("8.2 beta time freq.: M m0 M^{-3/4} <= M^{-3/8}", 1+m0-F(3,4)+L, -F(3,8))
    lt("8.2 n1^2 << M^{3/4}", 2*b+L, F(3,4))
    lt("8.2 (T3) M^{-1} n1^{1/2} a << a^2", -1+b/2+a+L, 2*a)
    lt("8.2 O(W^2/M) << W", 2*W-1, W)
    # identities of Section 8 (checked as equalities below)
    ids = [("H^2 a^{-1}M^2 H^{-1} = (MW)^{1/2}", H-a+2, (1+W)/2),
           ("a M^{-2} = H (MW)^{-1/2}", a-2, H-(1+W)/2),
           ("H = M^{-1/2}a^2", H, -F(1,2)+2*a),
           ("H = M^{-1} eta a", H, -1+eta+a)]
    # ---- Section 9
    s = -C9p*cc+H-(1+W)/2; r = 1+W-C9*cc
    lt("9 rank of E", -c/20+2*C9p*cc+L+(1+W), r)
    varsig = delta-1+s; eps0 = -3+4*c1
    lt("9 Taylor M^{-10} << s", F(-10)-delta+1, s)
    ratio = eps0-(varsig+r/2)
    lt("9 ratio+binomials <= -c3/3", ratio+2*C9*cc+L, -c3/3)
    lt("9 4c1+c+Cc'' < c3/2", 4*c1+c+Cp*L, c3/2)
    ids.append(("varsigma sqrt(r0) = M^{-3+c3-c-(C9'+C9/2)c''}", varsig+r/2, -3+c3-c-(C9p+F(C9,2))*cc))
    bad = [x for x in out if not x[1]]
    badid = [x for x in ids if x[1] != x[2]]
    return out, bad, badid

for p in (5, 7, 9, 11, 21, 101):
    for Cp in (10, 100, 10**4):
        for R in (100, 1000):
            out, bad, badid = run(p, Cp, R)
            print(p, Cp, R, "inequalities:", len(out), "violated:", [(x[0], float(x[2]), float(x[3])) for x in bad], "wrong identities:", badid)
