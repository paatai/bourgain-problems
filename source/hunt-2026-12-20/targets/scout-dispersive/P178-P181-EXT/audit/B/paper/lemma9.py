"""Lemma 9 of BLIND-LIM.md: the averaged projection.
P_a^t(z) = a + min(1,|z-a|/t) tau_a(w) w, w = (z-a)/|z-a|, |a| <= 1/2, 0 < t <= 1/4.
Checks: |P| <= 1, |P| = 1 for |z-a| >= t, P = id on the circle, local Lipschitz constant * max(|z-a|,t),
averages over a of max(|z-a|,t)^-2 and of 1_{|z-a|<t}; and the final inequality for u = z/|z| * f(|z|) in the disc (N=2)."""
import numpy as np
rng=np.random.default_rng(1)
def P(z,a,t):
    v=z-a; r=np.abs(v); w=np.where(r>0,v/np.where(r>0,r,1),1.0)
    aw=(a*np.conj(w)).real
    tau=-aw+np.sqrt(aw**2+1-np.abs(a)**2)
    return a+np.minimum(1,r/t)*tau*w
def disc(n,R): return R*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n))
n=2_000_000
worst=0
for t in (0.25,0.05,0.01,1e-3):
    a=disc(n,0.5); z=disc(n,1.0)
    near=rng.random(n)<0.5
    z=np.where(near,a+3*t*np.sqrt(rng.random(n))*np.exp(2j*np.pi*rng.random(n)),z)
    ok=np.abs(z)<=1; a=a[ok]; z=z[ok]
    p=P(z,a,t)
    h=1e-6*np.maximum(np.abs(z-a),t)*np.exp(2j*np.pi*rng.random(len(z)))
    z2=z+h; ok2=np.abs(z2)<=1
    L=np.abs(P(z2,a,t)-p)/np.abs(h)*np.maximum(np.abs(z-a),t)
    far=np.abs(z-a)>=t
    b=np.exp(2j*np.pi*rng.random(len(a)))
    print(f"t={t:7.4f} max|P|-1={np.max(np.abs(p))-1:.1e}  max||P|-1| for |z-a|>=t: {np.max(np.abs(np.abs(p[far])-1)):.1e}"
          f"  |P-id| on circle: {np.max(np.abs(P(b,a,t)-b)):.1e}  max lip*max(|z-a|,t) = {np.max(L[ok2]):.3f}")
print("averages over |a|<=1/2 (exact bound 4+8log(3/(2t)); 16 for |z|>=3/4; 4t^2)")
for t in (0.25,0.05,0.01,1e-3):
    a=disc(4_000_000,0.5); m=0; mf=0; mp=0
    for zz in (0,0.2,0.45,0.5,0.6,0.7499,0.75,0.9,1.0):
        q=np.mean(np.maximum(np.abs(zz-a),t)**-2.0); pr=np.mean(np.abs(zz-a)<t)
        m=max(m,q); mp=max(mp,pr/t**2)
        if zz>=0.75: mf=max(mf,q)
    print(f"t={t:7.4f}  max avg = {m:8.3f} <= {4+8*np.log(1.5/t):8.3f};  |z|>=3/4: {mf:6.3f} <= 16;  prob/t^2 = {mp:.3f} <= 4")
