# AI-generated (Cursor agent, audit of P185).  Independent test of (2), (3), (4) and of the rotation number argument of Lemma 1.
# Lift: A_tau(z) = [[-tau*lam*f,-1],[1,0]].  For v=(cos pi t, sin pi t) the second coordinate of A_tau v is cos(pi t) for every tau,
# so the image moves on a horizontal line, never crosses the origin and turns by less than pi.  Hence the lift that starts at
# t+1/2 (tau=0) is   G_z(t) = t + 1/2 + (1/pi) * angle(A_0 v, A_1 v)   with the principal angle.  Exact, no stepping in tau.
import math, random
pi=math.pi
def e2(x): return math.cos(2*pi*x)
F={"cos":lambda x,y:2*e2(x), "kruger":lambda x,y:e2(x)-e2(x+y), "3rd harm":lambda x,y:e2(x)+0.7*e2(3*x+2*y)-0.4*e2(x-5*y)}
def G(f,lam,z,t):
    v=(math.cos(pi*t),math.sin(pi*t)); a=(-v[1],v[0]); b=(-lam*f(*z)*v[0]-v[1],v[0])
    return t+.5+math.atan2(a[0]*b[1]-a[1]*b[0],a[0]*b[0]+a[1]*b[1])/pi
def G_steps(f,lam,z,t,N=2000):                       # brute force continuation in tau, as a check of G
    v=(math.cos(pi*t),math.sin(pi*t)); a=(-v[1],v[0]); s=t+.5
    for k in range(1,N+1):
        b=(-lam*k/N*f(*z)*v[0]-v[1],v[0]); s+=math.atan2(a[0]*b[1]-a[1]*b[0],a[0]*b[0]+a[1]*b[1])/pi; a=b
    return s
T=lambda z,om:(z[0]+z[1],z[1]+om)
S=lambda z:(z[0]+.5,z[1])
random.seed(1)
err=dict(lift=0,proj=0,eq2=0,eq3=0,eq4=0,per=0); mono=True
for name,f in F.items():
    for _ in range(4000):
        lam=random.uniform(-3,3); z=(random.random(),random.random()); t=random.uniform(-2,2); om=random.choice([random.random(),1/3,2/5,1/2,0.])
        if _<200: err["lift"]=max(err["lift"],abs(G(f,lam,z,t)-G_steps(f,lam,z,t)))
        g=G(f,lam,z,t); w=(-lam*f(*z)*math.cos(pi*t)-math.sin(pi*t),math.cos(pi*t)); r=math.hypot(*w)
        err["proj"]=max(err["proj"],abs(w[0]/r*math.sin(pi*g)-w[1]/r*math.cos(pi*g)))         # G lifts the projective action
        A=lambda z:((-lam*f(*z),-1.),(1.,0.)); a=A(z); b=A(S(z)); DAD=((a[0][0],-a[0][1]),(-a[1][0],a[1][1]))
        err["eq2"]=max(err["eq2"],max(abs(b[i][j]+DAD[i][j]) for i in (0,1) for j in (0,1)))
        err["eq3"]=max(err["eq3"],abs(G(f,lam,S(z),t)-(1-G(f,lam,z,-t))))
        err["per"]=max(err["per"],abs(G(f,lam,z,t+1)-G(f,lam,z,t)-1)); mono&=G(f,lam,z,t+1e-3)>G(f,lam,z,t)
        n=random.randint(1,8); u,v,p,q=t,-t,S(z),z
        for j in range(n): u=G(f,lam,p,u); v=G(f,lam,q,v); p=T(p,om); q=T(q,om)
        # rounding errors are amplified by the derivative of the inverse branch; keep n small and lam moderate
        if abs(lam)<1.5: err["eq4"]=max(err["eq4"],abs(u-(n-v)))
print("max errors:",{k:"%.1e"%v for k,v in err.items()},"monotone:",mono)
# Rotation number of the q-step cocycle at rational frequency p/q, irrational y:  rho = lim G^{(nq)}/n, prediction q/2 for all q.
print("rotation number rho (prediction q/2): obstruction k*q*y+m=q/2 solvable with integers (then k=0, m=q/2) iff q even")
for (p,q) in ((0,1),(1,3),(2,5),(1,2),(1,4)):
    for y0 in (math.sqrt(2)-1,(math.sqrt(5)-1)/2,0.1+math.pi/100):
        f=F["cos"]; lam=0.3/q; z=(0.123,y0); t=0.2; n=40000
        # exact reduction of the rational part of the phase: x_j = x + j y + (j(j-1)/2 * p mod q)/q
        for j in range(n*q): t=G(f,lam,((z[0]+j*y0+((j*(j-1)//2*p)%q)/q)%1.,0.),t)
        print("  p/q=%d/%d y=%.6f  rho=%.6f  T^q x-shift minus q*y (mod 1) = %s/2"%(p,q,y0,t/n,(p*(q-1))%2))
