"""Exponent check of the imports of Section 7 from Sections 2.5 and 3 (own estimates, exact linear forms).
Exponents of M as linear forms in (1,b,c); W=1-c, a=-1/2-c/2, m0=-1+c/2, n2=c/8. Tested at small admissible (b,c)."""
from fractions import Fraction as Fr
class L:
    def __init__(s,k=0,b=0,c=0): s.v=(Fr(k),Fr(b),Fr(c))
    def __add__(s,o): o=o if isinstance(o,L) else L(o); r=L(); r.v=tuple(x+y for x,y in zip(s.v,o.v)); return r
    __radd__=__add__
    def __mul__(s,q): r=L(); r.v=tuple(x*Fr(q) for x in s.v); return r
    __rmul__=__mul__
    def __neg__(s): return s*-1
    def __sub__(s,o): return s+(-(o if isinstance(o,L) else L(o)))
    def ev(s,b,c): return s.v[0]+s.v[1]*b+s.v[2]*c
    def __repr__(s): return "%s%+gb%+gc"%(s.v[0],float(s.v[1]),float(s.v[2]))
pts=[(Fr(1,1000),Fr(1,10**6)),(Fr(1,10**4),Fr(1,10**7)),(Fr(1,500),Fr(1,10**5))]
def le(name,x,y):
    ok=all(x.ev(*p)<=y.ev(*p) for p in pts); print("%-66s %-22s <= %-22s %s"%(name,x,y,"ok" if ok else "FAILS")); return ok
W=L(1,0,-1); a=L(Fr(-1,2),0,Fr(-1,2)); m0=L(-1,0,Fr(1,2)); n2=L(0,0,Fr(1,8)); H=Fr(1,2)
err=a+L(0,0,Fr(-1,16)); q14=a+L(Fr(-1,4))
allok=True
print("Lemma 3.1, l=W: gains and the inhomogeneous terms (must be <= a)")
allok&=le("(1) M^-1/4 against M^-1/5",L(Fr(-1,4)),L(Fr(-1,5)))
allok&=le("(2) (M W)^-1/2 against M^-1/5",-H*(L(1)+W),L(Fr(-1,5)))
allok&=le("(4) M^-1",L(-1),a); allok&=le("(5) M^-3/2",L(Fr(-3,2)),a)
print("Lemma 3.3, Step 1: (1),(2),(4),(5) <= a M^-1/4; (3) <= a M^-c/16")
allok&=le("(1)",a+L(Fr(-1,4)),q14); allok&=le("(2)",a-H*(L(1)+W),q14); allok&=le("(4)",L(-1),q14); allok&=le("(5)",L(Fr(-3,2)),q14)
allok&=le("(3) a wave y or k >= n2, largest length W",a-H*n2,err); allok&=le("(3) y or k the largest: M^-1",L(-1),err)
allok&=le("(3) |j|>=m0, H of high modulation: a (M m0)^-1/2",a-H*(L(1)+m0),err)
allok&=le("    time frequencies n2^2 against the phase M m0",2*n2,L(1)+m0-L(0,0,Fr(1,8)))
allok&=le("    commutator of P_I with v': a (m0/W)^1/2",a+H*(m0-W),err)
print("Lemma 3.3, Step 2"); allok&=le("v' D_t: (m0 M)^1/2 a M^-1/4 against a M^-1/5",H*(m0+L(1))+q14,a+L(Fr(-1,5)))
allok&=le("power series: W m0 against M^-c/2",W+m0,L(0,0,Fr(-1,2)))
print("Lemma 3.3, Step 3"); allok&=le("(T3) fluctuation M^-1 m0^1/2 a against a^2 M^-1/4",L(-1)+H*m0+a,2*a+L(Fr(-1,4)))
print("Lemma 2.6 at g=M, |I|=W, without the factor M^1/2"); t=a+L(Fr(-1,4))
allok&=le("(i) M^-1",L(-1),t); allok&=le("(ii) (T2) part: a M^-1/4",a+L(Fr(-1,4)),t); allok&=le("(ii) free H, phase M^1/2: a M^-1/2",a+L(Fr(-1,2)),t)
print("F7 (ii): a M^-1/2 W^-1/2 against a^2 n1^-1/2"); allok&=le("",a+L(Fr(-1,2))-H*W,2*a-L(0,Fr(1,2),0))
print("ALL OK" if allok else "SOMETHING FAILS")
