# Question: does Step 5 of the printed proof (Lemma 19 of the paper = Lemma 1 of CONSTRUCTOR6.md) exclude the
# "second bad event" of BLIND8-B.md, |q - 1/z_E| < 1/M with q = u(N+1)/u(N) (outside solution decays from N towards 0)?
# Part 1: exact rational arithmetic. Part 2: exact, constant background. Part 3: floating point, illustration.
from fractions import Fraction as F
import random, math
random.seed(20261222)

def s_solution(V, E, eps):            # s(0)=0, s(1)=1, eps(s(x+1)+s(x-1))+V_x s(x)=E s(x), x=1..N
    s=[F(0),F(1)]
    for v in V: s.append((E-v)/eps*s[-1]-s[-2])
    return s                          # s[0..N+1]

def solve_last(V, E, eps):            # (E-H_N)^{-1}(N,N), (E-H_N)^{-1}(N,1) by elimination, independent of s
    N=len(V); A=[[F(0)]*N for _ in range(N)]
    for i in range(N):
        A[i][i]=E-V[i]
        if i: A[i][i-1]=-eps; A[i-1][i]=-eps
    def sol(b):
        M=[r[:]+[b[i]] for i,r in enumerate(A)]
        for i in range(N):
            p=next(r for r in range(i,N) if M[r][i]!=0); M[i],M[p]=M[p],M[i]
            for r in range(N):
                if r!=i and M[r][i]!=0:
                    f=M[r][i]/M[i][i]; M[r]=[a-f*c for a,c in zip(M[r],M[i])]
        return [M[i][N]/M[i][i] for i in range(N)]
    eN=[F(int(i==N-1)) for i in range(N)]; e1=[F(int(i==0)) for i in range(N)]
    return sol(eN)[N-1], sol(e1)[N-1]

ok=0
for t in range(200):
    N=random.randint(1,9); eps=F(random.randint(1,9),random.randint(1,9))
    V=[F(random.randint(-20,20),17) for _ in range(N)]; E=2*eps+2+F(random.randint(1,50),23)
    uN,uN1=F(random.randint(1,30),7),F(random.randint(-30,30),11)     # outside data u(N), u(N+1)
    u=[uN1,uN]                                                        # continue to the left: u(N-1),...,u(0)
    for v in reversed(V): u.append((E-v)/eps*u[-1]-u[-2])
    u0=u[-1]; s=s_solution(V,E,eps); g,a=solve_last(V,E,eps)
    cN,aN,m=eps*g,eps*a,uN1/uN
    assert cN==s[N]/s[N+1] and aN==1/s[N+1] and cN>0
    assert 1-cN*m==u0/(s[N+1]*uN)                                     # Wronskian identity
    assert (1-cN*m)*uN==aN*u0                                         # first equation of (10.11)
    ok+=1
print("Part 1: 1-c_N m_+ = u(0)/(s(N+1)u(N)), c_N = s(N)/s(N+1), a_N = 1/s(N+1): exact in",ok,"random rational samples")

ok=0
for t in range(200):                  # V_x = v on 1..N: BLIND8-B Step 3, u = al z^{x-N} + be z^{N-x}
    z=F(random.randint(1,18),19); eps=F(random.randint(1,9),4); N=random.randint(1,12); v=F(random.randint(-9,9),5)
    E=v+eps*(z+1/z); m=F(random.randint(-40,40),7)
    al=(m-1/z)/(z-1/z); be=1-al
    s=s_solution([v]*N,E,eps); cN=s[N]/s[N+1]
    assert cN==z*(1-z**(2*N))/(1-z**(2*N+2))
    assert 1-cN*m==(al+be*z**(2*N))*(1-z*z)/(1-z**(2*N+2))
    assert al*(1-z*z)==1-z*m
    ok+=1
print("Part 2: constant background, c_N -> z_E and 1-c_N m_+ -> (1-z_E^2) alpha = 1-z_E q: exact in",ok,"samples")

print("Part 3: eps=1, v_0=0, V_0=1, V_x=0 for x>=1 except a second defect of height 1 at N+3; E = energy of its bound state")
print("        on the half-line {1,2,...} (this is a resonance with the outside). q_ = 2 eps/D of Step 4 with sigma,eta small")
Es=math.sqrt(5.0)                     # E_* = 2cosh(chi), 2 sinh(chi)=1
q_=2/Es
for N in (80,160,240):
    from decimal import Decimal as D, getcontext
    getcontext().prec=260
    K=N+3
    def data(E):                      # m_+, M_+ for the decaying solution outside, and u(0)/(s(N+1)u(N))
        z=(E-(E*E-4).sqrt())/2
        u={K+1:z,K:D(1)}
        for x in range(K,0,-1): u[x-1]=(E-(D(1) if x==K else D(0)))*u[x]-u[x+1]
        tail=sum(u[x]**2 for x in range(N+1,K+1))+z**2/(1-z**2)
        s=[D(0),D(1)]
        for x in range(1,N+1): s.append(E*s[-1]-s[-2])
        return u[N+1]/u[N], tail/u[N]**2, 1-s[N]/s[N+1]*u[N+1]/u[N], u[0]
    lo,hi=D("2.2"),D("2.3")
    for _ in range(840):              # u(0)=0: eigenvalue of the half-line operator
        mid=(lo+hi)/2
        if (data(mid)[3]>0)==(data(lo)[3]>0): lo=mid
        else: hi=mid
    m,M,bad,_=data(lo); th=q_**(N/4)
    z=(lo-(lo*lo-4).sqrt())/2
    print("  N=%d: M_+ = %.2f, threshold q_^(-N/4) = %.2f, so the condition on M_+ %s this resonance;  |q-1/z_E| = %.1e;  |1-c_N m_+| = %.1e, threshold q_^(N/4) = %.4f, so the condition on 1-c_N m_+ %s it"
          %(N,M,1/th,"excludes" if M>D(1/th) else "does NOT exclude",abs(m-1/z),abs(bad),th,"excludes" if abs(bad)<D(th) else "does NOT exclude"))
