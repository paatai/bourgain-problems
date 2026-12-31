# Exponents (powers of M) of the author's corrections 47, 50, 51, 54-57, 83, 84, 95, 96, 98, 102, 104 and of finding F11.
# Exact rational arithmetic. A check of arithmetic only, not of the estimates.
from fractions import Fraction as F
def hier(p,R,Cp):
    c3=F(1,100*p); c1=c3/R; b=c1/R; c=b/R; c2=c/(R*Cp**3); c5=Cp**2*c2
    return c3,c1,b,c,c2,c5
def checks(p,R,Cp):
    c3,c1,b,c,c2,c5=hier(p,R,Cp)
    a=-F(1,2)-c/2; W=1-c; H=-F(1,2)+2*a; L6=2-2*c1; eta=-c/2; n1=b; C=Cp
    s=H-(1+W)/2; T=[]
    T.append(('F11: a^2 M^-2 * W/M = H^2', 2*(a-1)+(W-1)==2*H))
    T.append(('104: delta M^-11 << delta M^-1 s', -11 < -1+s))
    T.append(('84 first alternative', -L6-F(1,2)+c5-1-c1/2 < -3+4*c1))
    T.append(('84 second alternative', -L6-1-c1/2 < -3+4*c1))
    T.append(('83 kappa >> mu', L6/2-F(3,2)*L6-1+3*c5 < -F(3,2)*L6))
    T.append(('102 mu=M', F(1,2)-2*L6 < -F(3,2)*L6))
    T.append(('102 mu>=M_+', -L6-1+3*c5 < -F(3,2)*L6))
    T.append(('96: Lambda_6^-1 <= M^-7/4', -L6 < -F(7,4)))
    T.append(('98', a-F(1,2)-W/2 < 2*a-F(1,4)))
    T.append(('95 op', F(1,2)-F(3,2)*L6 < -1+c5))
    T.append(('95 HS', 1-F(3,2)*L6 < -1+3*c5))
    T.append(('54 window part', -1+a < a-F(1,2)+c5-n1/2))
    T.append(('54 outer part', -F(1,2)+eta-1+c < a-F(1,2)+c5-n1/2))
    T.append(('47 in 7.5', -2+C*c5 < H-c/20))
    T.append(('47 in 7.6', a-F(3,2)+C*c5 < H-c/20))
    T.append(('55', -2+3*c5 < H-c/20))
    T.append(('57 e_f', -1-L6-F(1,2) < H-c/20))
    # 56: sup over j=M^x of min(trivial bound, modulation bound), relative to a M^{c5}
    xs=[F(i,2000) for i in range(-2000,2001)]+[6*n1-1]
    f=lambda x: min(x/2-F(7,2)*n1, max(-x/2-1+F(5,2)*n1,-F(1,2)-F(7,2)*n1))
    T.append(('56', max(f(x) for x in xs) <= -F(1,2)))
    Mm=1-c2; Mp=1+c2
    rows={'xi op':(-1+c5,-F(1,2)+c5-Mm/2,(Mp+1)*(-F(1,2)+c5)),
          'xi HS':(-F(1,2)+c5,-Mm/2+c5,-Mp/2+c5),
          'omega op':(-1+c5,max(-F(1,2)+c5-(Mm+n1)/2,-1+c5),-F(1,2)+2*c5-Mp/2),
          'omega HS':(-1+3*c5,2*c5+min(-F(1,2),-Mm),(Mp+1)*(-F(1,2)+c5)),
          'e tilde':(eta-1+c5,eta-F(1,2)+c5-Mm/2,max(eta+(Mp+1)*(-F(1,2)+c5),-L6)),
          'Delta Z':(a-F(1,2)+c5-n1/2,max(a+c5-(Mm+n1)/2,a-F(1,2)),max(a+c5-Mp/2,-L6+(Mp-1)/2))}
    for r,v in rows.items():
        # an entry may be smaller than its neighbour by at most M^{1/4-2c5}
        T.append(('corrected table, neighbours of N, row '+r, max(v)-min(v) <= F(1,4)-2*c5))
    old=-F(1,2)+c5-n1
    T.append(('v2 entry of omega op in s_k is NOT stable at k~M_- (true)', old-F(1,4) > -1+c5))
    T.append(('new entry of omega op <= old one (up to a constant)', max(-F(1,2)+c5-n1,-1+c5) <= old))
    return T
n=0;bad=[]
for p in (5,7,9,11,21,101):
    for R in (100,1000):
        for Cp in (10,100,10**4):
            for name,v in checks(p,R,Cp):
                n+=1
                if not v: bad.append((p,R,Cp,name))
print(len(checks(5,100,100)),'statements, 36 choices of (p,R,C_p),',n,'checks; violations:',bad)
