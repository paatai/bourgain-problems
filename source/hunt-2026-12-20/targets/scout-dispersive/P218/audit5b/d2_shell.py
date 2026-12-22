"""Paper on Theorem D (223a17c6 and cd97b694), Proposition 7: weighted bounds with localization only in a shell.
d = 1, box |x| <= R, shell R-l <= |x| <= R, weight w = exp(dist(x, box minus shell)).
Interior: constant potential (extended states). Shell: (a) random potential (localized), (b) constant (extended).
Vectors: (mu + H) g = h, |h_x| <= 1/w_x, mu inside the band of the interior, gamma = distance of -mu to
spec(H_X + M) and spec(H_Om). Matrices: mu B + H B - B H = Y, |Y| <= 1/(w w'), same gamma for the double differences.
Claim of the paper: w|g| <= C Q^6 gamma^-2 and w w'|B| <= C Q^17 gamma^-3. Without localization this must fail for large l."""
import numpy as np
rng=np.random.default_rng(11)
R=30; eps=0.05
x=np.arange(-R,R+1); S=[-5,0,7]; keep=np.array([i for i,a in enumerate(x) if a not in S]); X=x[keep]
for l in (5,10,15,20):
    Om=np.abs(X)>=R-l; w=np.where(Om,np.exp(np.maximum(np.abs(X)-(R-l)+1,0.)),1.0)
    for shell in ('random','constant'):
        rv=[];rm=[];gs=[]
        for t in range(200):
            V=np.full(len(x),0.0)
            if shell=='random': V[np.abs(x)>=R-l]=rng.uniform(-20,20,(np.abs(x)>=R-l).sum())*1.0
            H=np.diag(V)+eps*(np.eye(len(x),k=1)+np.eye(len(x),k=-1)); H=H[np.ix_(keep,keep)]; n=len(X)
            Z=rng.uniform(-1,1,(n,n)); M=1e-4*(Z+Z.T)/2/np.outer(w,w); Hh=H+M
            nu,U=np.linalg.eigh(Hh); En=np.linalg.eigvalsh(H[np.ix_(Om,Om)]); al=np.concatenate([nu,En])
            mu=rng.uniform(-1.9*eps,1.9*eps); g=min(abs(mu+al).min(),1)
            h=rng.choice([-1,1],n)/w; v=U@((U.T@h)/(mu+nu)); rv.append((abs(v)*w).max()*g**2)
            if l<=10:
                df=mu+al[:,None]-al[None,:]; g2=min(abs(df).min(),g,abs(mu))
                Y=rng.choice([-1,1],(n,n))/np.outer(w,w)
                B=U@((U.T@Y@U)/(mu+nu[:,None]-nu[None,:]))@U.T; rm.append((abs(B)*np.outer(w,w)).max()*g2**3); gs.append(g2)
        print(f"l={l:2d} shell {shell:8s}: vectors, max of gamma^2 w|g| = {max(rv):.2e}"+(f"; matrices, max of gamma^3 ww'|B| = {max(rm):.2e}, median gamma {np.median(gs):.0e}" if rm else ''))
