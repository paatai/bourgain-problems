# Exponents (base M) of the bounds in Section 7 of NOTE-NON-DEGENERACY-ODD-POWERS-3.md (and of Sections 4, 6, 8, 9), compared with M^{-c/20} H.
# Prints for every p: bounds that are not small enough, conditions that fail (both lists have to be empty), number of bounds.
# Sample parameters with the required order  c'' << c << b << c1 << c3 = 1/(100p).
from fractions import Fraction as F
def run(p):
    c3=F(1,100*p); c1=c3/20; b=c1/40; c=b/100; cc=c/10**6   # cc = c''
    C=200*cc                                                 # losses M^{C c''}
    c5=1000*cc
    h=F(1,2)
    eta=-c/2; a=-h-c/2; n1=b; W=1-c
    H=-h+2*a
    assert H==-F(3,2)-c==-1+eta+a
    neg=H-c/20
    T=[]
    def t(name,e): T.append((name,e))
    # --- II
    t('II1 e_N\\U6', -1+eta-1+c5)
    t('II1 e_sL u_b', -1+eta-h+c5-F(3,2)*n1)
    t('II1 e_U6 two big', -1+eta-1)
    t('II1 one big, sharp', -1+eta-h-F(1,4))
    t('II1 u_y y>=n1', -1+eta+a-n1/2)
    t('II1 pure nonres h3', h-2+h+2*a)
    t('II1 omega->alpha', -1+eta+a-c/16)
    t('II1 alpha^(n)', -h+2*a-c/2)
    t('II1 u->v2', -h+2*a-F(1,4))
    t('II2 h3', -F(3,2)-h+c5)
    t('II2 h1', -h-1+c5-h+c5)
    t('II2 small', -1+3*c5+eta-h+c5-F(3,2)*n1)
    t('II3', -1+c5-n1+eta-h+c5)
    t('II4', -h+2*c5-F(5,2)*n1-1+c5)
    t('II5 large', -2+c5)
    t('II5 small', -h+c5+eta-h+c5-F(3,2)*n1-h)
    t('II5 rest', -2+4*c5)
    t('II6 ->U7', -h+c5-n1/2-h+eta-h)
    t('II6 s->s', -h+2*c5+eta-h+c5-n1/2-h+c5-n1/2)
    t('II7 ->U7', -h+c5-F(3,2)*n1-h+c5+eta-h)
    t('II7 ->N', -h+c5-F(3,2)*n1+eta-1+c5)
    t('II7 ->s,L', -h+2*c5-h+c5-F(3,2)*n1-h+c5)
    t('II8', -2+4*c5)
    # --- I
    t('I1 N\\U6 / low u_b', -h+a-h+c5-n1/2)
    t('I1 sharp', -1+a-F(1,4))
    t('I1 two more big', -h+a-1)
    t('I1 u_y', -h+2*a-n1/2)
    t('I1 pure nonres', h-2+2*a)
    t('I1 e^sharp Z_-2', -h+2*a-c/16)
    t('I2 large', -h+a-1+c5)
    t('I2 small b=U7 h3', h-2+a+c5)
    t('I2 small b=U7 h1', -h-h+a-h+c5)
    t('I2 small b=N large', -1+c5+a-h+c5)
    t('I2 small b=N small', -h+c5-F(1,4)+a-h+c5)
    t('I2 small b=s', -h+c5-h+a-h+c5)
    t('I2 small b=L', -h+c5-F(3,2)*n1+a-h+c5)
    t('I3 s', -h+a-h+c5-n1/2)
    t('I3 L', -h+c5-F(3,2)*n1+a-h+c5)
    t('I4 N->N large', -2+2*c5-h+a)
    t('I4 N->N small', a-h+c5-1+c5)
    t('I5 low->low', -1+2*c5+a+c5-n1/2)
    t('I5 low<->N', -1+c5-h+c5+a)
    t('7.7 alphaT+alpha0', -h+2*a-c/16)
    t('7.7 cell', -h+2*a-2*n1)
    t('Lemma 7.3 s', -2+3*c1)
    t('Lemma 7.3 d', -h-2+2*c1)
    bad=[(n,float(e-neg)) for n,e in T if e+C>neg]
    # --- Sections 4, 6, 8, 9
    tests={
     '4.2 cells':2-c1+8*b<2-2*c, '4.2 gain':2-2*c<2-c-C,
     '6.1 vs 9':4*c1+c+2*C<c3/2,
     '8 remainder 1': F(-3,8)+C<0, '8 remainder 2': b/2-1+a+C<2*a,
     '9 number of sv': -c/20+2*C<-C,
     '6.4': 3*c1-3+3*c5+C<-3+4*c1, '6.5': 3*c1-3+c5+C<-3+4*c1,
     'typ m0': -1+c/2<0, 'J1': 6*b+b<8*b,
     '2.3':  c5>C,
    }
    return bad,[k for k,v in tests.items() if not v],len(T)
for p in (5,7,9,21): print(p,run(p))
