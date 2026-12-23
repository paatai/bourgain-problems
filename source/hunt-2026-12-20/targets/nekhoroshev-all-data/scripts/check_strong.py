# Theorem 4 with the time eps^{-4-delta}: check of the choices in Section 8.4 of the paper. Not used in the proof.
# (1) exact (Fractions): the recursion for M_j and the lower bound M_J^2 >= 1 + 2J/(r(1+r)).
# (2) floating point: for many (s, vartheta, B, delta): first r, then J, then the strict inequalities at zeta=0, xi_j=1+r M_{j-1};
#     the same inequalities at random nearby points; exponents of the time and of the growth.
import math, random
from fractions import Fraction as F
random.seed(1912)

def chain(xis):
    M=[1]; al=[]; be=[]
    for x in xis:
        a=M[-1]/(x-1); b=-M[-1]/x
        al.append(a); be.append(b); M.append(M[-1]+a+b)
    return M,al,be

bad=0; n=0
for r in [F(21,10),F(5,2),F(3),F(7),F(41,3),F(100)]:
    M=[F(1)]
    for j in range(1,13):
        xi=1+r*M[-1]; a=M[-1]/(xi-1); b=-M[-1]/xi; new=M[-1]+a+b
        ok = a==1/r and new-M[-1]==1/(r*(1+r*M[-1])) and new**2>=M[-1]**2+2/(r*(1+r)) and new**2==M[-1]**2+a*a+b*b and -a<b<0
        M.append(new); n+=1; bad+=not ok
        bad+= not (new**2>=1+2*j/(r*(1+r)))
print('exact recursion: cases',n,'violations',bad)

def params(s,th,B,de):
    r=(2+4/de)**(1/s)*1.01
    assert 4/(r**s-2)<de and r>2**(1/s)
    M=1.0; J=0; xis=[]
    while not th*M**s-1>(B+2)*(1-2*r**(-s)):
        xis.append(1+r*M); M+=1/(r*(1+r*M)); J+=1
        if J>4*10**6: return None
    return r,J,xis

def ineq(z,xis,s,th,B,de):
    M,al,be=chain(xis); L=max(al)
    g=(1+z)**s-2*(L+z)**s; G=th*(M[-1]+z)**s-(1+z)**s
    return g>0 and G>(B+2)*g and 4*(L+z)**s<de*g and L<0.5, g, G, L

sets=0; viol=0; near=0; nviol=0; skipped=0; worst=0; Jmax=0
for s in [1,0.75,0.5,1/3]:
    for th in [0.9,0.5,0.1]:
        for B in [1,5]:
            for de in [2,0.5,0.1]:
                p=params(s,th,B,de)
                if p is None: skipped+=1; continue
                r,J,xis=p; sets+=1; Jmax=max(Jmax,J)
                ok,g,G,L=ineq(0.0,xis,s,th,B,de)
                viol+=not ok
                worst=max(worst,4*L**s/g/de)
                # bound on J from M_J^2 >= 1+2J/(r(1+r)):
                Mneed=((1+(B+2)*(1-2*r**(-s)))/th)**(1/s)
                assert J<=math.ceil((Mneed**2-1)*r*(1+r)/2)+1
                for h in [1e-7]:
                    for _ in range(3):
                        z=random.random()*h; y=[x*(1+h*(2*random.random()-1)/max(1,J)) for x in xis]
                        near+=1; nviol+=not ineq(z,y,s,th,B,de)[0]
print('sets',sets,'skipped (J too large for the loop)',skipped,'violations',viol,'| nearby points',near,'violations',nviol,'| largest J',Jmax,'| max of (4L^s/gamma)/delta',round(worst,4))
