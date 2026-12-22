"""Checks of Section 4 of the note and of the examples.
L1: in finite groups, for D not k-connected with witness x: ||P||_1 <= 2 (computed on a grid in theta exactly by formula), nu*P = f, ||f||_4^4 <= 5k^2,
    ||1_D||_B >= sqrt(k/20), and for A = complement or A = D: ||1_A||_B >= sqrt(k/80).
L2: {1..N} and its complement in Z are 3-connected (tested on windows), {+-3^j} is not k-connected (witness powers), k=3..7.
"""
import itertools, random, math
import numpy as np
random.seed(11)
def chars(mods):
    G=list(itertools.product(*[range(m) for m in mods]))
    X=np.array([[sum(a*b/m for a,b,m in zip(x,t,mods)) for t in G] for x in G])
    return G,np.exp(2j*np.pi*X)   # E[x,t]=e_x(t)
def comb(e,xs,mods): return tuple(sum(a*x[i] for a,x in zip(e,xs))%m for i,m in enumerate(mods))
def witness(D,k,mods,EPS,tries=4000):
    D=sorted(D); S=set(D)
    for _ in range(tries):
        if len(D)<k: return None
        xs=random.sample(D,k)
        if all(comb(e,xs,mods) not in S for e in EPS): return xs
    return None
cnt=0; worst=9
for mods in [(31,),(41,),(64,),(2,)*6,(3,3,3),(4,4,2),(5,9),(2,2,3,5)]:
    G,E=chars(mods); n=len(G); idx={g:i for i,g in enumerate(G)}
    for k in (3,4,5,6):
        ALL=list(itertools.product((-1,0,1),repeat=k))
        EPS=[e for e in ALL if sum(e)==1 and sum(map(abs,e))>=3]
        for t in range(12):
            D={g for g in G if random.random()<random.choice((.1,.2,.3,.4))}
            xs=witness(D,k,mods,EPS)
            if xs is None: continue
            one=np.array([1.0 if g in D else 0.0 for g in G])
            # nu = density w.r.t. normalized Haar measure: nu(t)=sum_x 1_D(x) e_x(t)
            nu=one@E; normD=np.abs(nu).mean()
            P=np.zeros(n,complex)
            for e in ALL:
                if sum(e)==1: P+=2*2.0**(-sum(map(abs,e)))*E[idx[comb(e,xs,mods)]]
            assert np.abs(P).mean()<=2+1e-9
            f=sum(E[idx[x]] for x in xs)
            Phat=(P@E.conj().T)/n   # coefficient of e_x
            conv=(Phat*one)@E
            assert np.allclose(conv,f)
            assert abs((np.abs(f)**2).mean()-k)<1e-9
            assert (np.abs(f)**4).mean()<=5*k*k+1e-9
            assert np.abs(f).mean()>=math.sqrt(k/5)-1e-9 and np.abs(f).mean()<=2*normD+1e-9
            assert normD>=math.sqrt(k/20)-1e-9
            normC=np.abs((1-one)@E).mean()
            assert normC>=math.sqrt(k/80)-1e-9
            worst=min(worst,normD/math.sqrt(k)); cnt+=1
print('L1 ok, cases:',cnt,' min ||1_D||/sqrt k =',round(worst,3))
for N in (1,2,3,5,8):
    A=set(range(1,N+1)); W=range(-9,18)
    for xs in itertools.product(W,repeat=3):
        for inA in (True,False):
            if all((x in A)==inA for x in xs):
                a,b,c=xs
                assert any(((y in A)==inA) for y in (a+b-c,a-b+c,-a+b+c))
T={s*3**j for j in range(1,40) for s in (1,-1)}
for k in range(3,8):
    xs=[3**(j+1) for j in range(k)]
    assert all(sum(a*x for a,x in zip(e,xs)) not in T for e in itertools.product((-1,0,1),repeat=k) if sum(e)==1 and sum(map(abs,e))>=3)
print('L2 ok')
