<!-- Blind reconstruction for P069, second part (bodies of revolution). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-eb103d28-b900-5a39-89a1-23f294b914f5) that saw only
the statement, not our proof; final message of 10:13 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied: Tue Dec 22 2026, 09:24 UTC (`date -u`). Proof finished: Tue Dec 22 2026, 10:07 UTC.

## 0. The statement (word for word)

```text
Notation. n >= 3. A convex body is a compact convex set K in R^n with interior points; |K| is its volume, S_K its surface area measure on S^{n-1}. The projection body Pi K is the convex body with support function h_{Pi K}(x) = (1/2) int_{S^{n-1}} |<x,v>| dS_K(v), x in R^n; Pi^1 = Pi, Pi^{k+1} K = Pi(Pi^k K). A body of revolution is a convex body that is invariant under all rotations of R^n that fix every point of some line (the line need not contain the origin). A cylinder is a set g{(y,z) in R^{n-1} x R : |y| <= r, |z| <= h} + v with r, h > 0, g in O(n), v in R^n; its centre is v. An ellipsoid with centre 0 is a linear image A(B) of the closed unit ball B with A in GL(n). For origin-symmetric convex bodies L, M let d(L,M) = inf{ t >= 1 : M is contained in A L, and A L in t M, for some A in GL(n) } (Banach-Mazur distance). P(K) = |Pi K| / |K|^{n-1}.

Statement 1. For a body of revolution K in R^n the following are equivalent: (a) Pi^2 K = cK for some c > 0; (b) Pi^i K = A(K) for some integer i >= 1 and some A in GL(n); (c) K is an ellipsoid with centre 0 or a cylinder with centre 0.

Statement 2. If K in R^n is a body of revolution and not a cylinder, then d(Pi^k K, B) -> 1 as k -> infinity.

Statement 3. Let X be an n-dimensional real normed space whose closed unit ball B_X is a linear image of a body of revolution. Say that X has property (Q) if for every k >= 1 there is a convex body K_k with B_X = Pi^k(K_k). Then X has property (Q) if and only if
(i) X is isometric to l_2^n, or (ii) X is isometric to R^{n-1} x R with the norm max(|y|_2, |z|), or (iii) there is a sequence (X_j), j in Z, of n-dimensional normed spaces whose unit balls are linear images of bodies of revolution, with X_0 = X, such that for every j the space X_{j+1} is isometric to the space with unit ball Pi(B_{X_j}), and the Banach-Mazur distance of X_j to the space in (ii) tends to 1 as j -> -infinity and that of X_j to l_2^n tends to 1 as j -> +infinity.
Moreover, for every number v strictly between P(B) and P({|y| <= 1, |z| <= 1}) there is a space X of type (iii) with P(B_X) = v.
```

## 1. Answer

**All three statements are true as stated, for every n ≥ 3.** Nothing has to be changed.

Idea. For a symmetric body of revolution with profile \(r(z)\), let σ = slope · radius / height, which is minus the slope of \(r^2\) as a function of \(z^2\). It is constant exactly for ellipsoids. The value of σ for ΠK at slope \(t\) is a weighted mean of 1/σ for K over the slopes in \((0,1/t)\) (Lemma 1). So Π obeys a maximum principle. This gives Statement 1, after flat tops and cylindrical parts are excluded by AM–GM. P is a Lyapunov function, so every normalised orbit converges to B or to the cylinder. An explicit test function shows that the cylinder repels, which gives Statement 2. Statement 3 follows by injectivity of Π and a connectedness argument.

## 2. Textbook facts and two consequences

\(\kappa_j\) is the volume of the unit ball of \(\mathbb R^j\), and \(C=\{|y|\le1,|z|\le1\}\). [S] is R. Schneider, *Convex Bodies: The Brunn–Minkowski Theory*, 2nd ed. (theorem numbers quoted from memory; the statements used are given in full).

- **(T1)** Minkowski's first inequality [S, Thm 7.2.1]: \(V_1(K,M):=\frac1n\int h_M\,dS_K\) satisfies \(V_1(K,M)^n\ge|K|^{n-1}|M|\) for convex bodies with interior points, with equality iff K and M are homothetic. Also \(V_1(K,K)=|K|\) and \(V_1(AK+v,AM)=|\det A|\,V_1(K,M)\).
- **(T2)** An even signed measure μ on \(S^{n-1}\) with \(\int|\langle x,v\rangle|\,d\mu(v)=0\) for all x is 0 [S, Thm 3.5.4]. If \(S_K=S_M\), then K and M are translates [S, Thm 8.1.1]. Hence: if K, M are origin-symmetric (so \(S_K,S_M\) are even) and ΠK = ΠM, then K = M.
- **(T3)** Blaschke's selection theorem [S, Thm 1.8.7]. If \(K_j\to K\) in the Hausdorff metric, then \(|K_j|\to|K|\) and \(S_{K_j}\to S_K\) weakly [S, Thm 4.2.1]. So \(h_{\Pi K_j}\to h_{\Pi K}\) pointwise, hence uniformly on \(S^{n-1}\) (convex functions). So Π and P are continuous.
- **(T4)** \(S_K(\omega)\) is the (n−1)-dimensional Hausdorff measure of the set of boundary points of K that have an outer unit normal in ω [S, Sec. 4.2].

**(2.1)** \(\Pi(AK+v)=|\det A|\,A^{-T}\Pi K\) for \(A\in GL(n)\), because \(h_{\Pi K}(x)=\frac n2V_1(K,[-x,x])\). Hence \(P(AK+v)=P(K)\). Also, for all k ≥ 1, \(A\in GL(n)\) and M there is \(A'\in GL(n)\) with \(A\,\Pi^kM=\Pi^k(A'M)\): for k = 1 take \(A'=|\det A|^{1/(n-1)}A^{-T}\), then use induction.

**(2.2)** \(P(\Pi K)\le P(K)\) for every convex body K, with equality iff \(\Pi^2K=cK+v\) for some c > 0 and v.
*Proof.* By Fubini, \(V_1(K,\Pi M)=\frac1{2n}\iint|\langle u,v\rangle|\,dS_M(v)\,dS_K(u)=V_1(M,\Pi K)\). With M = ΠK this gives \(V_1(K,\Pi^2K)=V_1(\Pi K,\Pi K)=|\Pi K|\). By (T1), \(|\Pi K|^n\ge|K|^{n-1}|\Pi^2K|\) with equality iff K and Π²K are homothetic. Divide by \(|K|^{n-1}|\Pi K|^{n-1}\). ∎

## 3. Bodies of revolution

**3.1. The random variable Q.** Fix a unit vector \(u\in\mathbb R^{n-1}\), let ξ be uniform on \(S^{n-2}\), \(Q=|\langle u,\xi\rangle|\), and let Q′ be an independent copy of Q. E[Y;F] means E[Y·1_F]. Q has density \(d_n(1-q^2)^{(n-4)/2}\) on (0,1). Put \(w(s)=(1-s^2)_+^{(n-2)/2}\) and \(\gamma=\kappa_{n-1}/(2\kappa_{n-2})\). Then

(3.1) \(E[Q;Q>s]=E[Q]\,w(s)\), \(d_n=(n-2)E[Q]\), \((n-1)\kappa_{n-1}E[Q]=2\kappa_{n-2}\), and so \((n-1)E[Q]=1/\gamma>1\).

The first two follow by integrating \(q(1-q^2)^{(n-4)/2}\). Projecting the unit ball of \(\mathbb R^{n-1}\) along u gives \(\kappa_{n-2}=\frac12\int_{S^{n-2}}|\langle u,v\rangle|dv\), which is the third. Finally \(\kappa_{n-1}=\kappa_{n-2}\int_{-1}^1(1-s^2)^{(n-2)/2}ds<2\kappa_{n-2}\).

**3.2. Formulas for ΠK.** Let K be a body of revolution. By (2.1) we may assume that its axis is \(\mathbb Re_n\). The rotations about the axis are transitive on the spheres of \(\mathbb R^{n-1}\) (n ≥ 3), so \(K=\{(y,z):a\le z\le b,\ |y|\le r(z)\}\) with r concave and continuous on [a,b] and r > 0 on (a,b). The lateral boundary points (r(z)v, z), \(v\in S^{n-2}\), have area element \(r^{n-2}(1+r'^2)^{1/2}dv\,dz\) and normal \((v,-r'(z))/(1+r'^2)^{1/2}\) almost everywhere. The two faces are balls of radius r(a), r(b) with normals \(\mp e_n\). Since \(\frac12(|x-c|+|x+c|)=\max(|x|,|c|)\), (T4) gives for t ≥ 0

(3.2) \(f(t):=h_{\Pi K}(u,t)=\frac{(n-1)\kappa_{n-1}}2\int_a^bE[\max(Q,t|r'|)]\,r^{n-2}dz+\frac{\kappa_{n-1}}2\big(r(a)^{n-1}+r(b)^{n-1}\big)t.\)

Here \(\int|r'|r^{n-2}dz<\infty\), and Q has no atoms. So f is C¹ on (0,∞) and, by (3.1),

(3.3) \(f'(t)=\frac{(n-1)\kappa_{n-1}}2\int_a^b|r'|\,P(Q<t|r'|)\,r^{n-2}dz+\frac{\kappa_{n-1}}2\big(r(a)^{n-1}+r(b)^{n-1}\big),\)

(3.4) \(f(t)-tf'(t)=\kappa_{n-2}\int_a^bw(t|r'|)\,r^{n-2}dz.\)

**3.3. The class 𝒮.** 𝒮 is the set of origin-symmetric bodies of revolution with axis \(\mathbb Re_n\). For K ∈ 𝒮 write [a,b] = [−H,H], R = r(0) (also H(K), R(K)). Then r is even and nonincreasing on [0,H], and the slope \(p(z)=-r'(z)\ge0\) is nondecreasing on (0,H). For t ≥ 0 put

\(z_K(t)=|\{z\in(0,H):p(z)\le t\}|,\qquad G_K(t)=r(z_K(t)).\)

\(z_K\) is nondecreasing and right-continuous with \(z_K(\infty)=H\). \(G_K\) is nonincreasing with \(G_K(0+)=R\) and \(G_K(\infty)=r(H)\). Since \(z_K(t)\) is the largest maximiser of r(z)+tz on [0,H], the function \(g_K(t):=h_K(u,t)=\max_z(r(z)+tz)\) equals \(G_K(t)+tz_K(t)\) and has right derivative \(z_K(t)\). The image of Lebesgue measure on {p > 0} under p is the measure \(dz_K\) on (0,∞).

Call K *regular* if \(g_K\in C^1(0,\infty)\), i.e. \(z_K\) is continuous on (0,∞). By 3.2, ΠK is in 𝒮 and regular for every body of revolution K with axis \(\mathbb Re_n\). If K is regular, then \(G_K=g_K-tg_K'\) gives

(3.5) \(dG_K=-t\,dz_K\) on (0,∞), and \(z=z_K(p(z))\), \(r(z)=G_K(p(z))\) whenever p(z) > 0

(since \(|\{p<p(z)\}|\le z\le|\{p\le p(z)\}|\) and \(z_K\) is continuous at p(z)).

For K ∈ 𝒮 and L = ΠK, (3.3) and (3.4) become, for t > 0,

(3.6) \(z_L(t)=\kappa_{n-1}E\big[G_K(Q/t)^{n-1}\big],\)

(3.7) \(G_L(t)=2\kappa_{n-2}\int_0^Hw(t\,p(z))\,r(z)^{n-2}dz,\)

(3.8) \(dz_L=(n-1)\kappa_{n-1}\int_{\{p>0\}}p\,r^{n-2}\,\mathrm{Law}(Q/p)\,dz\) on (0,∞),

(3.9) \(R(L)=2\kappa_{n-2}\int_0^Hr^{n-2}dz,\qquad H(L)=\kappa_{n-1}R(K)^{n-1}.\)

For (3.6): {p > s} is \((z_K(s),H)\) up to a null set and \((n-1)p\,r^{n-2}=-(r^{n-1})'\). For (3.9): t → 0 in (3.7) and t → ∞ in (3.6).

**(3.10) Examples.** If r ≡ R (cylinder), then by (3.7) and (3.9) ΠK is the cylinder with radius \(2\kappa_{n-2}R^{n-2}H\) and half-height \(\kappa_{n-1}R^{n-1}\). Applying this twice, Π²K has the ratio radius/half-height R/H, so Π²K = cK. Since \(\Pi B=\kappa_{n-1}B\), (2.1) gives Π²(AB) = c·AB for \(A\in GL(n)\).

**3.4. The maximum principle.** If K ∈ 𝒮 is regular and \(z_K,G_K>0\) on (0,∞), put \(\sigma_K(t)=t\,G_K(t)/z_K(t)\). This is unchanged if K is replaced by cK.

**Lemma 1.** Let K be as above, L = ΠK, \(M=G_K^{n-1}\). For t > 0 let \(m_t\) be the positive measure on (0,1/t)

\(dm_t(p)=(n-1)t^2p^2(1-t^2p^2)^{\frac{n-4}2}M(p)\,dp+w(tp)\,p\,(-dM)(p).\)

Then \(|m_t|=\int_0^{1/t}(1-t^2p^2)^{\frac{n-4}2}M\,dp\), \(z_L(t)=\kappa_{n-1}d_n\,t\,|m_t|\), and

\(\sigma_L(t)=\frac1{|m_t|}\int_{(0,1/t)}\frac1{\sigma_K}\,dm_t .\)

So \(\sigma_L(t)\) is a mean of \(1/\sigma_K\) over (0,1/t), with a weight that has positive density on all of (0,1/t).

*Proof.* By parts (the boundary terms vanish), \(\int w(tp)p(-dM)=\int_0^{1/t}M\,\big[w(tp)-(n-2)t^2p^2(1-t^2p^2)^{\frac{n-4}2}\big]dp\). Add the first part and use \((n-1)x+(1-x)-(n-2)x=1\) with \(x=t^2p^2\): this is the formula for \(|m_t|\). (3.6) with q = tp gives \(z_L(t)\). By (3.7) and (3.5), \(G_L(t)=2\kappa_{n-2}\{z_K(0)R^{n-2}+\int_{(0,1/t)}w(tp)G_K^{n-2}dz_K\}\). Integrate by parts; the boundary term at 0 cancels \(z_K(0)R^{n-2}\), the one at 1/t is 0. With \(-dG_K=p\,dz_K\) and \(z_K=pG_K/\sigma_K\),

\(G_L(t)=2\kappa_{n-2}(n-2)\int_{(0,1/t)}z_K\Big\{t^2p(1-t^2p^2)^{\frac{n-4}2}G_K^{n-2}dp+w(tp)G_K^{n-3}p\,dz_K\Big\}=2\kappa_{n-2}\frac{n-2}{n-1}\int\frac{dm_t}{\sigma_K},\)

since \(-dM=(n-1)G_K^{n-2}p\,dz_K\). By (3.1), \(2\kappa_{n-2}\frac{n-2}{n-1}=\kappa_{n-1}d_n\). Divide \(tG_L(t)\) by \(z_L(t)\). ∎

## 4. Proof of Statement 1

**(c)⇒(a)⇒(b).** The first is (3.10) together with Π(gK) = gΠK for g ∈ O(n). For the second take i = 2, A = c·Id.

**(b)⇒(a).** \(K=A^{-1}\Pi^iK\) is origin-symmetric. By (2.1) and (2.2), \(P(K)=P(AK)=P(\Pi^iK)\le P(\Pi K)\le P(K)\). So P(ΠK) = P(K), hence Π²K = cK+v by (2.2), and v = 0 since both bodies are origin-symmetric.

**(a)⇒(c).** Let Π²K = cK. Then K = −K. Its centroid 0 is fixed by all rotations about the axis, so it lies on the axis. After a rotation, K ∈ 𝒮. Put L = ΠK. Then \(K=c^{-1}\Pi L\) and \(\Pi^2L=c^{n-1}L\). So K and L are both regular, and whatever is proved for K also holds for L (with other constants).

*Step 1 (flat tops and cylindrical parts).* For K ∈ 𝒮 let a(K) = r(H)/R and b(K) = z_K(0)/H, both in [0,1], and u(x) = r(Hx)/R. Let t → 0 in (3.6) and t → ∞ in (3.7), and use (3.9):

(4.1) \(b(\Pi K)=a(K)^{n-1},\qquad a(\Pi K)=b(K)\big/\int_0^1u^{n-2}dx.\)

Let \(s:=b(\Pi K)=a(K)^{n-1}<1\). The normalised profile of ΠK is 1 on [0,s], concave, and ≥ 0 at 1. So it is ≥ (1−x)/(1−s) on [s,1], and the integral in (4.1) for ΠK is at least s+(1−s)/(n−1). Hence \(a(\Pi^2K)\le(n-1)s/(1+(n-2)s)\). If Π²K = cK and 0 < a := a(K) < 1, this reads \(1+(n-2)a^{n-1}\le(n-1)a^{n-2}\). That contradicts the strict AM–GM inequality for the n−1 numbers \(1,a^{n-1},\dots,a^{n-1}\). So a(K) ∈ {0,1}, and likewise a(L) ∈ {0,1}.
If a(K) = 1, then K is a cylinder with centre 0. If a(L) = 1, then L is a cylinder and so is \(K=c^{-1}\Pi L\). From now on a(K) = a(L) = 0. Then (4.1) gives \(b(L)=a(K)^{n-1}=0\) and \(b(K)=b(\Pi L)=a(L)^{n-1}=0\). So \(G_K(\infty)=G_L(\infty)=0\) and \(z_K(0+)=z_L(0+)=0\).

*Step 2 (decay).* Claim: \(J_K:=\int_0^\infty G_K^{n-1}dp<\infty\) and \(G_K(p)\le C/p\). By (3.7) for L and (3.6) for K,

\(c\,G_K(p)=G_{\Pi L}(p)\le2\kappa_{n-2}R(L)^{n-2}\,|\{p_L<1/p\}|\le C_1z_L(1/p)=C_2\,E[G_K(Qp)^{n-1}].\)

Let \(I(p)=\int_0^pG_K^{n-1}\). The density of Q is bounded on (0,1/2). On {Q ≥ 1/2}, \(G_K(Qp)^{n-1}\le G_K(p/2)^{n-1}\le\frac2pI(p/2)\). So \(G_K(p)\le C_3I(p)/p\) for all p > 0, and \(I'=G_K^{n-1}\le C_3G_K^{n-2}\,I/p\le I/(4p)\) for p ≥ p₀, because \(G_K\to0\) and n ≥ 3. So \(I(p)=O(p^{1/4})\), \(G_K(p)=O(p^{-3/4})\) and \(G_K^{n-1}=O(p^{-3/2})\). Hence \(J_K=I(\infty)<\infty\) and \(G_K(p)\le C_3J_K/p\).

*Step 3 (σ extends to [0,∞]).* By (3.6), \(z_L(t)/t=\kappa_{n-1}d_n\int_0^{1/t}(1-t^2p^2)^{\frac{n-4}2}G_K(p)^{n-1}dp\). As t → 0 this tends to \(\lambda:=\kappa_{n-1}d_nJ_K>0\), by dominated convergence on p ≤ 1/(2t); the rest is at most \((Ct)^{n-1}\cdot C/t\to0\). So \(\sigma_L(t)=tG_L(t)/z_L(t)\to R(L)/\lambda\in(0,\infty)\) as t → 0. Next, by (3.7) for L with b(L) = 0,

\(c\,p\,G_K(p)=2\kappa_{n-2}\,p\int_{(0,1/p)}w(pt)\,G_L(t)^{n-2}dz_L(t).\)

As p → ∞, \(G_L\to R(L)\) uniformly on (0,1/p), and \(p\int_{(0,1/p)}w(pt)dz_L(t)=\int_0^1p\,z_L(q/p)\,(-w'(q))\,dq\to\lambda\int_0^1w>0\) (dominated, since \(z_L(t)\le Ct\)). So \(pG_K(p)\), and with \(z_K\to H(K)\) also \(\sigma_K(p)\), has a limit in (0,∞) as p → ∞. The same holds with K and L exchanged. By monotonicity \(z_K,z_L,G_K,G_L>0\) on (0,∞). So \(\sigma_K,\sigma_L\) are continuous and positive on the compact interval [0,∞].

*Step 4 (endpoints).* With \(M=G_K^{n-1}\):

(4.2) \(\sigma_L(0)=\frac1{J_K}\int_{(0,\infty)}\frac1{\sigma_K}\,p\,(-dM)\), \(\int_{(0,\infty)}p(-dM)=J_K\), and p(−dM) charges every open subinterval of (0,∞); the same with K and L exchanged. (4.3) \(\sigma_K(\infty)=1/\sigma_L(0)\).

Proof of (4.2): let t → 0 in Lemma 1. Since \(M\le C/p^2\), the first part of \(m_t\) has mass at most \(Ct^2\int_0^{1/t}(1-t^2p^2)^{\frac{n-4}2}dp=O(t)\). Also \(|m_t|\to J_K\) by Step 3, and \(w(tp)\uparrow1\). This gives the two formulas. Next, \(p(-dM)=(n-1)p^2G_K^{n-2}dz_K\), and (3.8) for L reads \(c\,dz_K=(n-1)\kappa_{n-1}\int_{(0,\infty)}s\,G_L(s)^{n-2}\mathrm{Law}(Q/s)\,dz_L(s)\). Since \(z_L(\varepsilon)>0=z_L(0+)\), \(dz_L\) charges (0,ε) for every ε > 0, and Law(Q/s) has positive density on (0,1/s). So \(dz_K\) charges every open interval. Proof of (4.3): by Lemma 1 for L, \(\sigma_K(p)\) is a mean of \(1/\sigma_L\) over (0,1/p); let p → ∞.

*Step 5 (strong maximum principle).* Let \(S=\max_{[0,\infty]}\sigma_K=\sigma_K(p_0)\). By Lemma 1, \(\sigma_L\ge1/S\), i.e. \(1/\sigma_L\le S\), on [0,∞].
If 0 < p₀ < ∞, then S = σ_K(p₀) is a mean of \(1/\sigma_L\le S\) over (0,1/p₀) with positive density. So \(1/\sigma_L=S\) there, and \(\sigma_L(0)=1/S\). If p₀ = ∞, then \(\sigma_L(0)=1/S\) by (4.3). In both cases (4.2) says that the mean of \(1/\sigma_K\ge1/S\) is 1/S, so \(\sigma_K\equiv S\).
If p₀ = 0, then (4.2) with K and L exchanged says that the mean of \(1/\sigma_L\le S\) is S, so \(\sigma_L\equiv1/S\).
If \(\sigma_K\equiv S\), then by (3.5) \(-r(z)r'(z)=Sz\) for almost all z ∈ (0,H) (note p(z) > 0 since b(K) = 0). So \(r^2=R^2-Sz^2\), and r(H) = 0: K is an ellipsoid with centre 0. If \(\sigma_L\) is constant, then L is such an ellipsoid, and so is \(K=c^{-1}\Pi L\) by (2.1). ∎

**(4.4)** The proof shows: if K ∈ 𝒮 and Π²K = cK, then r ≡ R or \(r^2=R^2(1-z^2/H^2)\).

## 5. Normalised iteration

**(5.1) P(C) > P(B) for all n ≥ 3.** We have \(P(B)=\kappa_{n-1}^n\kappa_n^{2-n}\), and by (3.10) \(P(C)=2\kappa_{n-2}^{n-1}\kappa_{n-1}^{3-n}\). With \(I_j=\kappa_j/\kappa_{j-1}=\int_{-1}^1(1-s^2)^{(j-1)/2}ds\) this gives \(P(C)/P(B)=\varrho_n:=2I_n^{n-2}/I_{n-1}^{n-1}\). Now \(\varrho_2=2/I_1=1\), and \(\varrho_{n+1}/\varrho_n=(I_{n+1}I_{n-1}/I_n^2)^{n-1}>1\) by the strict Cauchy–Schwarz inequality.

**(5.2) The map T.** Let 𝒮₁ = {K ∈ 𝒮 : R(K) = H(K) = 1}. For K ∈ 𝒮 let \(N(K)=\mathrm{diag}(1/R,\dots,1/R,1/H)K\in\) 𝒮₁, and put T(K) = N(ΠK). Every K ∈ 𝒮₁ contains the double cone \(\mathrm{conv}((B\cap e_n^\perp)\cup\{\pm e_n\})\) and lies in C. So 𝒮₁ is compact, and T : 𝒮₁ → 𝒮₁ is continuous by (T3). By (2.1), N(ΠDK) = N(ΠK) for D = diag(α,…,α,β) with α, β > 0. Hence \(N(\Pi^kK)=T^k(N(K))\) for K ∈ 𝒮, and P(TK) = P(ΠK).

**Lemma 2.** (i) If K ∈ 𝒮₁, then P(TK) ≤ P(K), with equality iff K ∈ {B, C}. (ii) If \(K_{j+1}=TK_j\) in 𝒮₁ for all j ≥ 0, then \(\lim_{j\to\infty}K_j\) exists and is B or C. (iii) If \(K_{j+1}=TK_j\) in 𝒮₁ for all j < 0, then \(\lim_{j\to-\infty}K_j\) exists and is B or C.

*Proof.* (i) By (2.2), equality holds iff Π²K = cK+v; then v = 0 by symmetry, and (4.4) with R = H = 1 applies. The converse is (3.10). (ii), (iii): \(P(K_j)\) is monotone in j and bounded (P is continuous on the compact set 𝒮₁), so it has a limit ℓ. If a subsequence tends to K′, then \(TK_j\to TK'\) along it, so P(K′) = ℓ = P(TK′) and K′ ∈ {B, C} by (i). Since P(B) ≠ P(C), ℓ determines K′. So all limit points coincide, and compactness gives convergence. ∎

## 6. The cylinder repels

**Proposition 3.** If K₀ ∈ 𝒮₁, K₀ ≠ C and \(K_j=T^jK_0\), then \(K_j\to B\).

By Lemma 2 it suffices to show that \(K_j\to C\) is impossible.

*Step 1 (two-step formula).* For K ∈ 𝒮₁ let \(A_K=\int_0^1r^{n-2}dz\in(0,1]\). For L = ΠK, N multiplies slopes by \(H(L)/R(L)=\gamma/A_K\), by (3.9). So (3.8) gives, for Borel φ ≥ 0 on (0,∞),

(6.1) \(\int\varphi\,dz_{TK}=(n-1)\int_{\{p>0\}}p\,r^{n-2}\,E\big[\varphi\big(\tfrac{\gamma Q}{A_Kp}\big)\big]dz.\)

For the regular body TK this and (3.5) give \(\int\varphi\,dz_{T^2K}=(n-1)\int\psi\,dz_{TK}\) with \(\psi(s)=s\,G_{TK}(s)^{n-2}E[\varphi(\gamma Q'/(A_{TK}s))]\). Apply (6.1) once more with φ replaced by ψ. Since (n−1)γ = 1/E[Q],

(6.2) \(\int\varphi\,dz_{T^2K}=\frac{n-1}{A_KE[Q]}\int_{\{p>0\}}r^{n-2}\,E\Big[Q\,G_{TK}\big(\tfrac{\gamma Q}{A_Kp}\big)^{n-2}\varphi\big(\theta p\tfrac{Q'}Q\big)\Big]dz,\qquad\theta=A_K/A_{TK}.\)

*Step 2 (test function).* Since 0 < Q ≤ 1, \(E[\sqrt Q]\ge E[Q]\), so by (3.1) \((n-1)E[\sqrt Q]^2/E[Q]\ge(n-1)E[Q]>1\). For ω ≥ 0 and q₀ ∈ (0,1) let \(\chi(\omega)=E[Q^{1/2+i\omega};Q\ge q_0]\). Fix q₀ so small that \((n-1)\chi(0)^2>E[Q]\). Then fix ω > 0 and δ ∈ (0,1) with log(1/q₀) ≤ π/ω and \((n-1)|\chi(\omega)|^2/E[Q]\ge1+3\delta\). Put X = π/(2ω), \(N_0=e^X\), and

\(W(e^x)=e^{x/2}\cos(\omega x)\) for |x| ≤ X, \(W(e^x)=0\) for |x| > X.

W is continuous, bounded, ≥ 0, and > 0 on \((1/N_0,N_0)\). Let \(\Psi(\tau,x)=\frac{n-1}{E[Q]}E\big[Q\,W(e^{x+\tau}Q'/Q)\big]\), which is continuous on ℝ².
Since cos ≤ 0 on [π/2, 3π/2], \(W(e^y)\ge e^{y/2}\cos(\omega y)\) for |y| ≤ 3X. If |x| ≤ X and Q, Q′ ≥ q₀, then |x+log(Q′/Q)| ≤ 3X. Hence

\(E[QW(e^xQ'/Q)]\ge e^{x/2}\,\mathrm{Re}\Big(e^{i\omega x}E[Q'^{\frac12+i\omega};Q'\ge q_0]\,E[Q^{\frac12-i\omega};Q\ge q_0]\Big)=e^{x/2}\cos(\omega x)\,|\chi(\omega)|^2 .\)

So \(\Psi(0,x)\ge(1+3\delta)W(e^x)\) for |x| ≤ X. Also Ψ(0,x) > 0 there, because Q′/Q has positive density on (0,∞). So \(\Psi(0,x)-(1+2\delta)W(e^x)>0\) on the compact interval [−X,X]. By uniform continuity there is τ₀ > 0 with

(6.3) \(\Psi(\tau,x)\ge(1+2\delta)W(e^x)\) for |τ| ≤ τ₀, |x| ≤ X.

*Step 3 (growth).* Suppose \(K_j\to C\). Then \(1\ge G_{K_j}(N_0)\ge g_{K_j}(N_0)-N_0\to g_C(N_0)-N_0=1\), and \(A_{K_j}=R(\Pi K_j)/(2\kappa_{n-2})\to A_C=1\). Choose η > 0 with \((1-\eta)^{2(n-2)}(1+2\delta)\ge1+\delta\), and j₀ ≥ 2 such that for all j ≥ j₀: \(G_{K_j}(N_0)\ge1-\eta\), \(\gamma\le A_{K_j}\) and \(|\log(A_{K_j}/A_{K_{j+1}})|\le\tau_0\). Put \(\Phi(K)=\int_{(0,\infty)}W\,dz_K\le\max W\).
Use (6.2) with K = K_j, j ≥ j₀, φ = W, and keep only the z with \(1/N_0\le p(z)\le N_0\). There \(r(z)\ge G_{K_j}(N_0)\ge1-\eta\). Also \(\gamma Q/(A_{K_j}p)\le N_0\), so the factor \(G_{TK_j}\) is ≥ 1−η. With \(A_{K_j}\le1\) and (6.3),

\(\Phi(K_{j+2})\ge(1-\eta)^{2(n-2)}\int_{\{1/N_0\le p\le N_0\}}\Psi(\log\theta,\log p(z))\,dz\ge(1+\delta)\int W(p(z))\,dz=(1+\delta)\,\Phi(K_j).\)

So \(\Phi(K_{j_0+2i})\ge(1+\delta)^i\Phi(K_{j_0})\) for all i. As Φ is bounded, \(\Phi(K_{j_0})=0\).
But this is false. Since K₀ ≠ C, {p > 0} has positive measure for K₀, so by (6.1) \(dz_{K_1}\) has positive density on some interval (0,s₀). In particular K₁ ≠ C and \(dz_{K_1}\) charges (0,ε) for every ε > 0. By (6.1) for K₁, \(dz_{K_2}\) then has positive density on \((0,\gamma/(A_{K_1}\varepsilon))\) for every small ε, i.e. on (0,∞). Inductively this holds for all \(K_j\), j ≥ 2. So \(\Phi(K_{j_0})>0\), a contradiction. ∎

## 7. Proof of Statement 2

Let K be a body of revolution that is not a cylinder. K need not be symmetric. As in 3.2 its axis is \(\mathbb Re_n\). Put K₀ := N(ΠK) ∈ 𝒮₁. Then K₀ ≠ C: otherwise \(G_{\Pi K}(t)=R(\Pi K)\) for all t > 0, and (3.4) together with (3.2) at t = 0 gives \(\int_a^b\big(1-w(t|r'|)\big)r^{n-2}dz=0\), so r′ = 0 a.e. and K is a cylinder, a contradiction. By (5.2) and Proposition 3, \(N(\Pi^kK)=T^{k-1}K_0\to B\). Here \(N(\Pi^kK)=D_k\Pi^kK\) with \(D_k\in GL(n)\). For ε > 0 and large k, \((1-\varepsilon)B\subset D_k\Pi^kK\subset(1+\varepsilon)B\), so \(d(\Pi^kK,B)\le(1+\varepsilon)/(1-\varepsilon)\). ∎

## 8. Proof of Statement 3

Two normed spaces are isometric iff their unit balls are linear images of each other. If \(B_X\) is a linear image of a body of revolution K′, then K′ = −K′, its axis contains 0 (as in Section 4), and so \(B_X=AK\) with \(A\in GL(n)\), K ∈ 𝒮₁. By (2.1), \(\Pi(B_X)\) is then a linear image of TK.

**(i), (ii), (iii) ⇒ (Q).** ΠB is a multiple of B, and ΠC is a diagonal image of C. In case (iii), \(B_{X_{j+1}}\) is a linear image of \(\Pi(B_{X_j})\). So in each case, for every k, \(B_X=A_1\Pi(A_2\Pi(\cdots A_k\Pi(Y)))\) with \(A_i\in GL(n)\) and Y = B, C or \(B_{X_{-k}}\). By (2.1), \(B_X=\Pi^k(A'Y)\).

**(Q) ⇒ (i), (ii) or (iii).** *Backward orbit.* Let \(B_X=\Pi^kK_k\) for all k. For 0 ≤ i < k put \(Y_i^{(k)}=\Pi^{k-i}K_k\). This is origin-symmetric, \(Y_0^{(k)}=B_X\), and \(\Pi Y_{i+1}^{(k)}=Y_i^{(k)}\). By (T2) and induction on i, \(Y_i^{(k)}\) does not depend on k > i. So there are origin-symmetric Y₀ = B_X, Y₁, Y₂, … with ΠY_{i+1} = Y_i.
Claim: \(Y_i=A_iK_{-i}\) with \(A_i\in GL(n)\), \(K_{-i}\in\) 𝒮₁ and \(K_{-i}=TK_{-i-1}\). For i = 0 the first part was shown above. Suppose \(Y_i=A_iK_{-i}\). Let ϱ ∈ SO(n) fix e_n, and put \(E=A_i^{-T}\varrho A_i^T\). By (2.1), \(\Pi(EY_{i+1})=E^{-T}Y_i=A_i\varrho A_i^{-1}A_iK_{-i}=Y_i=\Pi Y_{i+1}\), so \(EY_{i+1}=Y_{i+1}\) by (T2). So \(A_i^TY_{i+1}\) is invariant under all such ϱ, i.e. it is in 𝒮, and \(A_i^TY_{i+1}=DK_{-i-1}\) with D = diag(α,…,α,β) and \(K_{-i-1}\in\) 𝒮₁. Put \(A_{i+1}=A_i^{-T}D\). By (2.1), \(A_iK_{-i}=\Pi Y_{i+1}=c'A_iD^{-1}\Pi K_{-i-1}\). So \(K_{-i}\) is a diagonal image of \(\Pi K_{-i-1}\), and since \(K_{-i}\in\) 𝒮₁, \(K_{-i}=TK_{-i-1}\).

*Limits.* Put \(K_j=T^jK_0\) for j > 0. Then \(K_{j+1}=TK_j\) for all j ∈ ℤ. If K₀ = B we have (i), if K₀ = C we have (ii). Otherwise Lemma 2(i) gives P(K₁) < P(K₀), so

\(\lim_{j\to+\infty}P(K_j)\le P(K_1)<P(K_0)\le\lim_{j\to-\infty}P(K_j).\)

By Lemma 2(ii),(iii) both limits are in {P(B), P(C)}, and P(B) < P(C) by (5.1). So \(K_j\to B\) as j → +∞ and \(K_j\to C\) as j → −∞. Let X₀ = X and let \(X_j\) (j ≠ 0) be ℝⁿ with unit ball \(K_j\). Then \(X_{j+1}\) is isometric to the space with unit ball \(\Pi(B_{X_j})\) for every j. Hausdorff convergence to B or C gives convergence of the Banach–Mazur distances to 1, as in Section 7. This is (iii).

**Moreover.** 𝒮₁ is path connected: convex combinations of profiles on [0,1] are again profiles, and they depend continuously on the parameter. So \(T^k(\mathcal S_1)\), k ≥ 0, is a decreasing sequence of nonempty compact connected sets, and \(\Lambda=\bigcap_kT^k(\mathcal S_1)\) is compact and connected. B, C ∈ Λ, since TB = B and TC = C. P is continuous, so P(Λ) contains [P(B), P(C)]. Let P(B) < v < P(C), choose K ∈ Λ with P(K) = v, and let X be ℝⁿ with unit ball K. For every k, \(K=T^kM_k\) with \(M_k\in\) 𝒮₁, so \(K=\Pi^k(A_kM_k)\) for some \(A_k\in GL(n)\) by (2.1), and X has (Q). Since P is GL(n)-invariant and v ≠ P(B), P(C), X is not of type (i) or (ii). So X is of type (iii), and P(B_X) = v. ∎

## 9. Numerical sanity checks (Python, polygonal profiles)

- (3.2)–(3.4), n = 3: areas of projections computed directly from the support function of K in three directions agree with \(h_{\Pi K}\) to about 6·10⁻⁶ (e.g. 3.106147 both ways).
- Lemma 1, n = 3, 4, 5, 7, projection bodies of random concave profiles, four values of t each: the two sides of the formula for \(\sigma_L(t)\) agree with relative error at most 7·10⁻⁵ (e.g. n = 3, t = 2: 0.90324 and 0.90318).
- (2.2) and Statement 2, n = 3: for the double cone P = 9.000, 7.590, 7.466, 7.430, … → 7.4022 = P(B). Near-cylinders with cap height or slope 10⁻³ (with and without flat top) start at P ≈ 8.000 = P(C). They leave the cylinder slowly: the sup-distance of the normalised profile to that of B is 0.37–0.61 after 24 steps and about 10⁻⁴ or less after 60 steps. P decreased strictly in all 60 steps, down to 7.4022.
- (6.2) for n = 3, 4, 6 with φ Gaussian in log p, left/right side: 0.42291/0.42291, 0.42087/0.42087, 0.42105/0.42105.
- The growth constant \((n-1)E[\sqrt Q]^2/E[Q]\) is 1.828, 2.667, 3.509 for n = 3, 4, 5. P(C)/P(B) = 1.081, 1.171, 1.260.
- Statement 3, n = 3, v = 7.7: solving \(P(T^{2m}K^{(m)})=7.7\) with \(K^{(m)}\) near C gives backward histories that stabilise as m grows: P = 7.700, 7.762, 7.821, 7.871, 7.911, 7.941, 7.962, … → 8.

## 10. Hostile-referee pass: what I checked

1. *n = 3.* The exponent (n−4)/2 = −1/2 is singular at tp = 1 but integrable. It enters only (3.6), Lemma 1 and Steps 2–4 of Section 4, where the part near tp = 1 is estimated separately or has mass O(t).
2. *Flat tops, cylindrical parts, corners.* Formulas (3.2)–(3.9) hold for all concave profiles. Lemma 1 is applied only to regular bodies with \(z_K,G_K>0\). For fixed points this is proved (Steps 1–3), not assumed. Segments in the profile cause no problem, since a fixed point is a multiple of a projection body and hence regular.
3. *Boundary extrema of σ* (p₀ = 0 or ∞) are treated separately, by (4.2) and (4.3).
4. *Convergence to C for bodies without flat top.* The flat-top ratio is not continuous in the Hausdorff metric, so Step 1 of Section 4 does not exclude it. This is why Section 6 is needed. Its test function lives on slopes in [1/N₀, N₀], where both profiles are uniformly close to 1 near C, so no saturation at the top enters.
5. *Non-symmetric K.* In Statement 1, (a) and (b) force K = −K. In Statement 2, (3.4) is used for arbitrary concave r on [a,b].
6. *Arbitrary K_k in (Q).* They need not be bodies of revolution. Only \(\Pi^jK_k\) with j ≥ 1 is used, and (T2) forces the symmetry. The matrices \(A_i\) are chosen so that the normalised bodies form an exact T-orbit.
7. *P(B) ≠ P(C)* is used in Lemma 2 and Section 8. It is proved for all n ≥ 3 in (5.1).
8. *n ≥ 3 is really used.* For n = 2, Π²K = 4K for every K = −K, so the theorem is false there. The proof does fail there: AM–GM in Step 1 becomes an equality, \(G_K^{n-2}\) does not tend to 0 in Step 2, and P(C) = P(B).
9. *Not used:* any literature on Petty's conjecture or on fixed points of Π beyond (T1)–(T4). (By-product: P(K) ≥ P(B) for all bodies of revolution, by (2.2) and Statement 2.)

## 11. Verdicts

- **Statement 1: RECONSTRUCTED** (true as stated, all n ≥ 3)
- **Statement 2: RECONSTRUCTED** (true as stated, all n ≥ 3)
- **Statement 3: RECONSTRUCTED** (true as stated, including the "Moreover" part, all n ≥ 3)
