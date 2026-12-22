# Exact check (sympy) of the formulas used in the box lemma of CONSTRUCTOR2.md, Section 3, with a GENERAL potential in the cone.
# psi(x+u1) = (e - v_x/eps) psi(x) - psi(x-u1) - sum_{i>=2}( psi(x+u_i)+psi(x-u_i) ),   p_x = -v_x/eps.
# Claim: psi(z+l u1) = psi0_l + c A_l p1 + (psi0_1 + c p1) B_l p2, A_l monic of degree l-1 in e, B_l monic of degree l-2, B_1 = 0,
# A_l, B_l independent of p1 = p_z, p2 = p_{z+u1} and of the initial data.
import sympy as sp, itertools, sys
e,p1,p2=sp.symbols('e p1 p2')
def run(d,lmax):
    R=lmax+1
    lat=[w for w in itertools.product(range(-R,R+1),repeat=d-1)]
    nb=[]
    for i in range(d-1):
        for s in (1,-1):
            t=[0]*(d-1); t[i]=s; nb.append(tuple(t))
    zero=tuple([0]*(d-1))
    pot={}
    def p(i,w):
        if (i,w)==(0,zero): return p1
        if (i,w)==(1,zero): return p2
        if (i,w) not in pot: pot[(i,w)]=sp.Symbol('q_%d_%s'%(i,'_'.join(str(a).replace('-','m') for a in w)))
        return pot[(i,w)]
    cone=lambda i:[w for w in lat if sum(map(abs,w))<=lmax-i]
    # full solution with general data on layers -1 and 0
    data={}
    def dat(i,w):
        if (i,w) not in data: data[(i,w)]=sp.Symbol('f_%s_%s'%(str(i).replace('-','m'),'_'.join(str(a).replace('-','m') for a in w)))
        return data[(i,w)]
    def evolve(L0,L1,start,pp):
        # returns dict layer -> dict w -> value ; L0 = layer start-1, L1 = layer start
        lay={start-1:L0,start:L1}
        for i in range(start,lmax):
            new={}
            for w in cone(i+1):
                val=(e+pp(i,w))*lay[i].get(w,0)-lay[i-1].get(w,0)
                for n in nb:
                    w2=tuple(a+b for a,b in zip(w,n)); val-=lay[i].get(w2,0)
                new[w]=sp.expand(val)
            lay[i+1]=new
        return lay
    Lm={w:dat(-1,w) for w in lat if sum(map(abs,w))<=lmax}
    L0={w:dat(0,w) for w in lat if sum(map(abs,w))<=lmax}
    full=evolve(Lm,L0,0,p)
    p0=lambda i,w: 0 if (i,w) in ((0,zero),(1,zero)) else p(i,w)
    base=evolve(Lm,L0,0,p0)
    Y1=evolve({},{zero:sp.Integer(1)},1,p0)
    Y2=evolve({},{zero:sp.Integer(1)},2,p0) if lmax>=2 else {}
    c=dat(0,zero)
    for l in range(1,lmax+1):
        A=sp.expand(Y1[l].get(zero,0)); B=sp.expand(Y2[l].get(zero,0)) if l>=2 else sp.Integer(0)
        rhs=base[l][zero]+c*A*p1+(base[1][zero]+c*p1)*B*p2
        diff=sp.expand(full[l][zero]-rhs)
        PA=sp.Poly(A,e); okA=(PA.degree()==l-1 and PA.LC()==1)
        if l>=2:
            PB=sp.Poly(B,e); okB=(PB.degree()==l-2 and PB.LC()==1)
        else: okB=True
        indep=not (sp.sympify(A).has(p1,p2) or sp.sympify(B).has(p1,p2))
        # coefficient of p1^2 of psi^2 is c^2 (A + p2 B)^2
        sq=sp.Poly(sp.expand(full[l][zero]**2),p1).coeff_monomial(p1**2)
        k=sp.expand(sq-c**2*(A+p2*B)**2)
        print('d=%d l=%d: difference %s, A monic of degree l-1: %s, B monic of degree l-2: %s, independent of p1,p2: %s, p1^2-coefficient of psi^2 minus c^2(A+p2 B)^2: %s'%(d,l,diff,okA,okB,indep,k))
        sys.stdout.flush()
run(1,4); run(2,3); run(3,2)
