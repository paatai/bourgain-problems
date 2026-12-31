# Exact check of (6.2) and of the complete list of second derivatives of the density of H_Phi
# z, zb treated as independent variables; Delta = 4 d_z d_zb ; real inner product Re(a conj b)
import sympy as sp, random
def run(q):
    z,zb,s,V0,st=sp.symbols('z zb s V0 st')
    F0=(z*zb)**(q+1)/(2*q+2)
    def heat(P,t,n=20):
        res=P; term=P
        for j in range(1,n):
            term=sp.expand(4*sp.diff(term,z,zb)*t/j)
            if term==0: break
            res=res+term
        return sp.expand(res)
    Fth=heat(F0,st)                 # F_theta = exp(s_theta Delta)F
    Ffl=heat(Fth,s)                 # F^flat = exp(s' Delta) F_theta
    V=sp.expand(2*sp.diff(Fth,z,zb)); U=sp.expand(2*sp.diff(Fth,zb,2)); d2F=sp.diff(Fth,z,2)
    f=sp.expand(2*sp.diff(Fth,zb))
    # f = grad F: V = d_z f, U = d_zb f
    assert sp.expand(sp.diff(f,z)-V)==0 and sp.expand(sp.diff(f,zb)-U)==0
    w,wb,h,hb,e=sp.symbols('w wb h hb e')
    ev=lambda P,a,b: P.subs({z:a,zb:b},simultaneous=True)
    # density, with h -> e*h, s' -> e^2*s  (s' counts as two h)
    dens=ev(Fth,w+e*h,wb+e*hb)-ev(Ffl,w,wb).subs(s,e**2*s)-V0/2*((w+e*h)*(wb+e*hb)-w*wb)
    dens=sp.expand(dens)
    c=lambda n: sp.expand(dens.coeff(e,n))
    assert c(0)==0
    lin=c(1)-(sp.expand(ev(sp.diff(Fth,z),w,wb)*h+ev(sp.diff(Fth,zb),w,wb)*hb)-V0*(wb*h+w*hb)/2)
    quad=c(2)-( (h*hb-4*s)*(ev(V,w,wb)-V0)/2 + (h**2*ev(d2F,w,wb)+hb**2*ev(sp.diff(Fth,zb,2),w,wb))/2 )
    print('p=',2*q+1,' linear part of (6.2) ok:',sp.expand(lin)==0,'; quadratic part minus (6.2) =',sp.expand(quad),'(constant)')
    # second derivatives in directions a (=Z') and b (=zeta): a=a_w+a_h etc.
    aw,awb,ah,ahb,bw,bwb,bh,bhb,x,y=sp.symbols('aw awb ah ahb bw bwb bh bhb x y')
    D=dens.subs({w:w+x*aw+y*bw, wb:wb+x*awb+y*bwb, h:h+(x*ah+y*bh)/e*1, hb:hb+(x*ahb+y*bhb)/e},simultaneous=True)
    # here ah,bh are *not* scaled with e (they are counted separately)
    D=sp.expand(D)
    D2=sp.expand(sp.diff(sp.diff(D,x),y).subs({x:0,y:0}))
    # my list, exact up to: >=3 of {h, s'(=2)} etc.
    Re=lambda A,Ab:(A+Ab)/2
    def dirD(P,a,ab): return sp.diff(P,z)*a+sp.diff(P,zb)*ab
    P=lambda expr: ev(expr,w,wb)
    d2Fb=sp.diff(Fth,zb,2)
    L=0
    # one h
    d3=dirD(dirD(dirD(Fth,h,hb),aw,awb),bw,bwb)
    L+=e*P(sp.expand(d3))
    # one a_h
    L+=P(sp.expand(dirD(dirD(Fth,ah,ahb),bw,bwb)))-V0*(bwb*ah+bw*ahb)/2
    L+=P(sp.expand(dirD(dirD(Fth,bh,bhb),aw,awb)))-V0*(awb*bh+aw*bhb)/2
    L+=(e**2*(h*hb-4*s))/2*P(sp.expand(dirD(dirD(V,aw,awb),bw,bwb)))
    L+=e*(hb*ah+h*ahb)/2*P(sp.expand(dirD(V,bw,bwb)))
    L+=e*(hb*bh+h*bhb)/2*P(sp.expand(dirD(V,aw,awb)))
    L+=(ah*bhb+ahb*bh)/2*(P(V)-V0)
    L+=e**2*(h**2*P(sp.expand(dirD(dirD(d2F,aw,awb),bw,bwb)))+hb**2*P(sp.expand(dirD(dirD(d2Fb,aw,awb),bw,bwb))))/2
    L+=e*(h*ah*P(sp.expand(dirD(d2F,bw,bwb)))+hb*ahb*P(sp.expand(dirD(d2Fb,bw,bwb))))
    L+=e*(h*bh*P(sp.expand(dirD(d2F,aw,awb)))+hb*bhb*P(sp.expand(dirD(d2Fb,aw,awb))))
    L+=(ah*bh*P(d2F)+ahb*bhb*P(d2Fb))
    R=sp.expand(D2-L)
    # R should contain only terms with >=3 "big" (h, s' counts two, a_h, b_h)
    bad=[]
    poly=sp.Poly(R,h,hb,s,ah,ahb,bh,bhb)
    for mon,co in poly.terms():
        n=mon[0]+mon[1]+2*mon[2]+mon[3]+mon[4]+mon[5]+mon[6]
        if n<3: bad.append((mon,co))
    print('   second-derivative list complete (remaining terms all have >=3 big factors):',len(bad)==0,'; number of remaining monomials',len(poly.terms()))
    if bad: print(bad[:5])
    # all monomials of D2 with exactly h-type factor h/hb and a_h/ahb and nothing else big : which combinations?
    poly2=sp.Poly(D2,h,hb,s,ah,ahb,bh,bhb)
    out={}
    for mon,co in poly2.terms():
        if sum(mon)==2 and mon[2]==0 and (mon[0]+mon[1])==1 and (mon[3]+mon[4])==1:
            out[mon]=sp.expand(co)
    keys=sorted(out)
    print('   pairs (h|hb)(ah|ahb):',keys)
    c1=out[(1,0,0,0,1,0,0)]; c2=out[(0,1,0,1,0,0,0)]
    print('   coefficient of h*conj(Z_h) equals coefficient of conj(h)*Z_h and equals (1/2) D_zeta V:',
          sp.expand(c1-c2)==0, sp.expand(c1-e*P(sp.expand(dirD(V,bw,bwb)))/2)==0)
    return
for q in (2,3): run(q)
