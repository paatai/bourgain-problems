# P110 (segments of equal length, zonoid approximation of the ball): blind reconstruction

Reconstructed by an independent AI worker on a separate machine from the statement alone (it did not open the repository and searched no literature for the question), received 22 December 2026, 08:51 UTC. Verdict: **RECONSTRUCTED** (every n >= 3, in particular n = 3 and n = 4). Text as received.

# BLIND.md

Date and time: Tuesday 22 December 2026, 08:36 UTC (start of the write-up).

## Statement to decide (copied word for word)

```text
"For every n >= 3 there is a constant c(n) such that for every 0 < eps < 1/2 there are N <= c(n) eps^{-2(n-1)/(n+2)} and N segments in R^n of equal length whose Minkowski sum is within Hausdorff distance eps of the Euclidean unit ball B_n."

(The new cases are n = 3 and n = 4. An equivalent form on the sphere S^d, d = n - 1: there are N points z_1, ..., z_N on S^d, repetitions allowed, with sup_{x in S^d} |N^{-1} sum_j |<x,z_j>| - integral over S^d of |<x,y>| dmu(y)| <= C(d) N^{-1/2-3/(2d)}, for all N in a sequence with bounded ratios.)
```

## Answer

The statement is **TRUE for every n ≥ 3**. The proof below treats all dimensions n ≥ 3 at once; n = 3 and n = 4 need no special treatment.

**Idea.** Cut the sphere into N cells of diameter about r = N^{-1/d} and in each cell use a pair of points that is symmetric about the centre of the cell. Replacing one such pair by another one changes x ↦ Σ|⟨x,z⟩| only by O(r), and essentially only for x in the zone |⟨x,y⟩| ≲ r, y the centre of the cell. So the last few elements of a colouring cost O(r) each. (If single points were coloured they would cost O(1) each, which is too much for d = 2, 3, where the target for the unnormalised sum is N^{-1/4} and 1.) Start with very many pairs per cell and halve repeatedly, each time with a full ±1 colouring obtained by iterating the partial colouring lemma. The logarithm would come from zones that keep too many uncoloured elements. But two zones cross transversally, so a second moment computation shows: if a proportion η of the elements is uncoloured, then all but O(η^{5/4}N) of the N zones contain at most a proportion η^{1/8} of their full load. The exceptional zones are far fewer than the uncoloured elements, so they can be given discrepancy exactly 0. The errors then form a convergent geometric series.

## 0. Notation and reduction

Let \(d=n-1\ge 2\). \(\sigma\) is the rotation invariant probability measure on \(S^d\subset\mathbb R^{d+1}\) (called mu in the statement), \(|\cdot|\) the Euclidean norm, \(\log\) the natural logarithm, and \(c_d=\int_{S^d}|\langle x,y\rangle|\,d\sigma(y)>0\), which does not depend on \(x\in S^d\). \(C\) denotes a constant \(\ge 1\) depending only on \(d\), possibly different at each occurrence; \(C_0,C_1,\dots\) are fixed constants of the same kind. No constant depends on the parameters \(M,N,r,s,K,J,\eta,\ell,L\) introduced below.

Standard facts, for \(y\in S^d\):

- (0.1) \(\sigma\{y':|y'-y|\le\rho\}\le C\rho^d\) for \(\rho>0\), and \(\sigma\{y':|y'-y|<\rho\}\ge C^{-1}\rho^d\) for \(0<\rho\le 1\).
- (0.2) Under \(\sigma(dx)\), \(\langle x,y\rangle\) has density \(\kappa_d(1-\tau^2)^{(d-2)/2}\le\kappa_d\) on \([-1,1]\). Hence \(\sigma\{x:|\langle x,y\rangle|\le t\}\le Ct\) for \(t>0\).
- (0.3) If \(e\perp e'\) are unit vectors, then under \(\sigma(dx)\) the pair \((\langle x,e\rangle,\langle x,e'\rangle)\) has density \(\frac{d-1}{2\pi}(1-\tau_1^2-\tau_2^2)^{(d-3)/2}\) on the open unit disc.

**Theorem A.** Let \(d\ge2\). There is \(C_A=C_A(d)\) such that for every integer \(M\ge1\) there are \(N'=4(d+1)M^d\) points \(z_1,\dots,z_{N'}\in S^d\) with
\[
\sup_{x\in S^d}\Bigl|\frac1{N'}\sum_{i=1}^{N'}|\langle x,z_i\rangle|-c_d\Bigr|\le C_A\,N'^{-\frac12-\frac3{2d}} .
\]

**Theorem A implies the statement.** Put \(p=\frac12+\frac3{2d}=\frac{n+2}{2(n-1)}\). Given the points of Theorem A let \(\lambda=1/(c_dN')\) and \(Z=\sum_i[-\lambda z_i,\lambda z_i]\), a Minkowski sum of \(N'\) segments, all of length \(2\lambda\). Its support function is \(h_Z(x)=\lambda\sum_i|\langle x,z_i\rangle|\), and \(h_{B_n}=1\) on \(S^d\). For convex bodies, \(P\subset Q+\varepsilon B_n\) iff \(h_P\le h_Q+\varepsilon\) on \(S^d\), so the Hausdorff distance of \(Z\) and \(B_n\) is \(\sup_{S^d}|h_Z-1|\le B N'^{-p}\) with \(B=C_A/c_d\). Given \(0<\varepsilon<1/2\) take the least integer \(M\ge1\) with \(B(4(d+1)M^d)^{-p}\le\varepsilon\). If \(M=1\), then \(N'=4n\le4n\,\varepsilon^{-1/p}\). If \(M\ge2\), then \(M-1\ge M/2\) and minimality give \(\varepsilon<B(4(d+1)(M-1)^d)^{-p}\le B(2^{-d}N')^{-p}\), that is \(N'<2^dB^{1/p}\varepsilon^{-1/p}\). Since \(1/p=2(n-1)/(n+2)\), this is the statement with \(c(n)=\max(4n,2^{n-1}B^{1/p})\). ∎

It remains to prove Theorem A.

## 1. Cells

For \(u\in[0,1]^d\) write \(\bar u=(1,\dots,1)-u\), and let \(m=(\frac12,\dots,\frac12)\).

**Lemma 1.** There is \(C_0\ge1\) such that for every integer \(M\ge1\), with \(r=1/M\) and \(N=2(d+1)M^d\), there are \(C^2\) maps \(\Phi_j:[0,1]^d\to S^d\), \(1\le j\le N\), such that, with \(y_j=\Phi_j(m)\), for all \(u,u'\in[0,1]^d\):

- (C1) \(\sum_{j=1}^N(\Phi_j)_*\mathrm{Leb}=N\sigma\), where Leb is Lebesgue measure on \([0,1]^d\);
- (C2) \(|\Phi_j(u)-\Phi_j(u')|\le C_0r|u-u'|\) and \(|\Phi_j(u)-y_j|\le C_0r\);
- (C3) \(|\Phi_j(u)+\Phi_j(\bar u)-2y_j|\le C_0r^2\).

*Proof.* Let \(Q=[-1,1]^d\) and \(G=\{y\in S^d:y_1=\max_l|y_l|\}\). The sphere is the union of \(2(d+1)\) images \(O_iG\) of \(G\) under orthogonal maps \(O_i\) (the sets where \(\pm y_k=\max_l|y_l|\)), and these overlap in \(\sigma\)-null sets, so \(\sigma(G)=1/(2(d+1))\). The map \(\omega(v)=(1,v)/\sqrt{1+|v|^2}\) is \(C^\infty\) on \(\mathbb R^d\), maps \(Q\) bijectively onto \(G\), and carries \(w(v)\,dv|_Q\) to \(2(d+1)\sigma|_G\), where \(w(v)=\kappa(1+|v|^2)^{-(d+1)/2}\) is a positive \(C^\infty\) function on \(\mathbb R^d\) with \(\int_Qw=1\).

Next, a triangular (Knothe) map turns \(w\,dv\) into Lebesgue measure. For \(0\le k\le d\) let \(W_k(v_1,\dots,v_k)=\int_{[-1,1]^{d-k}}w(v_1,\dots,v_k,t)\,dt\), so \(W_0=1\), \(W_d=w\), and for \(1\le k\le d\) let
\[
T_k(v)=W_{k-1}(v_1,\dots,v_{k-1})^{-1}\int_{-1}^{v_k}W_k(v_1,\dots,v_{k-1},t)\,dt,\qquad T=(T_1,\dots,T_d).
\]
\(T\) is \(C^\infty\) on \(\mathbb R^d\); \(T_k\) depends only on \(v_1,\dots,v_k\) and \(\partial T_k/\partial v_k=W_k/W_{k-1}>0\). Hence \(T\) is injective, \(\det DT=\prod_kW_k/W_{k-1}=w>0\), and \(T^{-1}\) is \(C^\infty\) on the open set \(T(\mathbb R^d)\). For \(v_1,\dots,v_{k-1}\in[-1,1]\) the function \(T_k\) increases from 0 to 1 as \(v_k\) goes from \(-1\) to \(1\), so \(T(Q)=[0,1]^d\). By the change of variables formula \(T_*(w\,dv|_Q)=\mathrm{Leb}\). So \(\Psi=\omega\circ T^{-1}:[0,1]^d\to G\) is \(C^\infty\) with bounded first and second derivatives on the compact cube, and \(\Psi_*\mathrm{Leb}=2(d+1)\sigma|_G\). With \(\Psi_i=O_i\circ\Psi\) we get \(\sum_i(\Psi_i)_*\mathrm{Leb}=2(d+1)\sigma\).

For \(j=(i,q)\), \(1\le i\le2(d+1)\), \(q\in\{0,\dots,M-1\}^d\), put \(\Phi_j(u)=\Psi_i((q+u)/M)\). Then \((\Phi_j)_*\mathrm{Leb}=M^d(\Psi_i)_*(\mathrm{Leb}|_{(q+[0,1]^d)/M})\), and summation over \(q\) and \(i\) gives (C1). The first derivatives of \(\Phi_j\) are \(O(r)\) and the second ones \(O(r^2)\). This gives (C2), and (C3) follows from Taylor's formula at \(m\), since with \(h=u-m\) the first order terms of \(\Phi_j(m+h)\) and \(\Phi_j(m-h)\) cancel. ∎

*Consequences.* If \(E\subset S^d\) is a Borel set, then by (C1) the number of \(j\) with \(\Phi_j([0,1]^d)\subset E\) is at most \(\sum_j(\Phi_j)_*\mathrm{Leb}(E)=N\sigma(E)\). By (C2), if \(|y_j-y|\le\rho\) with \(\rho\ge r\), then \(\Phi_j([0,1]^d)\) lies in the cap of radius \((1+C_0)\rho\) about \(y\); if \(|\langle x,y_j\rangle|\le\beta r\), then it lies in the zone \(|\langle x,\cdot\rangle|\le(\beta+C_0)r\). By (0.1), (0.2) and \(N=2(d+1)r^{-d}\) therefore

- (C4) \(\#\{j:|y_j-y|\le\rho\}\le C(\rho/r)^d\) for \(y\in S^d\), \(\rho\ge r\);
- (C5) \(\#\{j:|\langle x,y_j\rangle|\le\beta r\}\le C(\beta+C_0)Nr\) for \(x\in S^d\), \(\beta\ge0\).

From now on \(M,r,N,\Phi_j,y_j\) are as in Lemma 1 and
\[
s:=Nr=2(d+1)r^{1-d}\ge1 .
\]

## 2. The partial colouring lemma

This is a form of Theorem 4 of Lovett and Meka [LM] (\(\sum_j e^{-c_j^2/16}\le n/16\) there, \(|x_i|\ge1-\delta\) for half of the coordinates). I give a complete proof, with Brownian motion instead of small Gaussian steps; it gives \(|x_i|=1\) exactly.

**Lemma 2.** Let \(v_1,\dots,v_q\in\mathbb R^\nu\), \(c_1,\dots,c_q\ge0\), \(\sum_{i=1}^qe^{-c_i^2/8}\le\nu/8\), and \(\xi\in[-1,1]^\nu\). Then there is \(\xi'\in[-1,1]^\nu\) with \(|\langle\xi'-\xi,v_i\rangle|\le c_i|v_i|\) for all \(i\), and \(|\xi'_a|=1\) for at least \(\nu/2\) coordinates \(a\).

*Proof.* We may assume \(v_i\ne0\). Let \(B_t\) be a standard Brownian motion in \(\mathbb R^\nu\). We define a continuous process \(X_t\) with \(X_0=\xi\). At time \(t\) call the coordinate \(a\) *fixed* if \(|X_t(a)|=1\), and the index \(i\) *tight* if \(|\langle X_t-\xi,v_i\rangle|=c_i|v_i|\). Let \(V_t\) be the orthogonal complement of the span of all \(e_a\) with \(a\) fixed and all \(v_i\) with \(i\) tight at time \(t\). Starting from time \(\tau_0=0\), let \(X_t=X_{\tau_k}+P_{V_{\tau_k}}(B_t-B_{\tau_k})\) for \(\tau_k\le t\le\tau_{k+1}\), where \(\tau_{k+1}\in(\tau_k,\infty]\) is the first time at which a new coordinate becomes fixed or a new index becomes tight. In this motion \(X_t(a)\) is constant for fixed \(a\) and \(\langle X_t,v_i\rangle\) is constant for tight \(i\), so fixed and tight remain so for ever. Hence there are at most \(\nu+q\) finite times \(\tau_k\), \(X_t\) is defined for all \(t\ge0\), and always \(X_t\in[-1,1]^\nu\) and \(|\langle X_t-\xi,v_i\rangle|\le c_i|v_i|\). Moreover \(X_t=\xi+\int_0^tP_u\,dB_u\) with a bounded predictable process \(P_u\) of orthogonal projections, whose rank \(\dim V_u\) is non-increasing in \(u\).

If \(c_i>0\), then \(Y_t=\langle X_t-\xi,v_i\rangle\) is a continuous martingale, \(Y_0=0\), with quadratic variation \(\int_0^t|P_uv_i|^2du\le t|v_i|^2\). By Doob's inequality for the exponential supermartingales \(\exp(\pm\theta Y_t-\frac{\theta^2}2\langle Y\rangle_t)\), \(\mathbb P(\sup_{t\le4}|Y_t|\ge c_i|v_i|)\le2e^{-c_i^2/8}\). So \(\mathbb P(i\text{ tight at time }4)\le2e^{-c_i^2/8}\), which is trivial for \(c_i=0\). The expected number of tight indices at time 4 is therefore at most \(2\cdot\nu/8=\nu/4\). By Itô's isometry
\[
\nu\ge\mathbb E|X_4|^2=|\xi|^2+\mathbb E\int_0^4\dim V_u\,du\ge4\,\mathbb E\dim V_4\ge4\bigl(\nu-\mathbb E\#\{\text{fixed at }4\}-\mathbb E\#\{\text{tight at }4\}\bigr).
\]
Hence \(\mathbb E\#\{\text{fixed at }4\}\ge\nu-\frac\nu4-\frac\nu4=\frac\nu2\). Some outcome has at least \(\nu/2\) fixed coordinates at time 4; take \(\xi'=X_4\) for this outcome. ∎

Indices with \(c_i=0\) are allowed: they contribute 1 to the sum, and \(\langle\xi'-\xi,v_i\rangle=0\) for them. We shall say that such rows are *blocked*.

## 3. Few zones are overloaded

**Lemma 3.** For \(y,y'\in S^d\) let \(\delta(y,y')=\min(|y-y'|,|y+y'|)\). For \(t>0\),
\[
\sigma\{x:|\langle x,y\rangle|\le t,\ |\langle x,y'\rangle|\le t\}\le C\min\bigl(t,\,t^2/\delta(y,y')\bigr)\qquad(t^2/0:=\infty).
\]

*Proof.* The bound \(Ct\) is (0.2). It implies the other one if \(\delta:=\delta(y,y')\le16t\). Let \(\delta>16t\). Changing \(y'\) to \(-y'\) we may assume \(\langle y,y'\rangle\ge0\). Let \(\theta\in(0,\pi/2]\) be the angle between \(y,y'\); then \(\delta=2\sin(\theta/2)\le\theta\le2\sin\theta\). Write \(y'=\cos\theta\,y+\sin\theta\,e\) with a unit vector \(e\perp y\), and \(x_1=\langle x,y\rangle\), \(x_2=\langle x,e\rangle\). On the set in question \(|x_1|\le t\) and \(|x_1\cos\theta+x_2\sin\theta|\le t\). So for given \(x_1\) the coordinate \(x_2\) lies in an interval of length \(2t/\sin\theta\le4t/\delta\), and \(|x_2|\le2t/\sin\theta\le4t/\delta<1/4\), \(|x_1|\le t<\delta/16<1/4\). There the density in (0.3) is at most \(C\). Hence the measure is at most \(C\cdot2t\cdot4t/\delta\). ∎

Let \(K\ge1\) be an integer, \(\mathcal A=\{1,\dots,N\}\times\{1,\dots,K\}\), and \(y_a=y_j\) for \(a=(j,\kappa)\in\mathcal A\). For \(J\subset\mathcal A\) and \(\beta>0\) let
\[
s_{J,\beta}(x)=\#\{a\in J:|\langle x,y_a\rangle|\le\beta r\}.
\]
By (C5), \(s_{J,\beta}(x)\le C_\beta Ks\) for all \(x\); this is the "full load" of a zone.

**Lemma 4.** For \(\beta\ge1\) there is \(C_\beta=C(d,\beta)\) such that for all \(M,K\ge1\) and all \(\emptyset\ne J\subset\mathcal A\), with \(\eta=|J|/(KN)\in(0,1]\),
\[
\int_{S^d}s_{J,\beta}(x)^2\,d\sigma(x)\le C_\beta\,(Ks)^2\,\eta^{2-\frac1d}.
\]

*Proof.* (\(C_\beta\) may change from line to line.) The integral equals \(\sum_{a\in J}S_a\) with \(S_a=\sum_{b\in J}\sigma\{x:|\langle x,y_a\rangle|\le\beta r,|\langle x,y_b\rangle|\le\beta r\}\). By Lemma 3, \(S_a\le C_\beta\sum_{b\in J}\min(r,r^2/\delta(y_a,y_b))\). I claim that
\[
S_a\le C_\beta\,K\,r^{2-d}\,\eta^{1-\frac1d}.\tag{3.1}
\]
Recall \(|J|=\eta KN=2(d+1)\eta Kr^{-d}\).

*Case \(\eta^{1/d}\le r\).* Then \(S_a\le C_\beta|J|r=2(d+1)C_\beta K\eta\,r^{1-d}\), and \(r^{-1}\le\eta^{-1/d}\) gives (3.1).

*Case \(\eta^{1/d}>r\).* Let \(R=\eta^{1/d}\le1\) and let \(I\ge1\) be the integer with \(2^{I-1}r<R\le2^Ir\). By (C4), applied to \(y=\pm y_a\), at most \(CK2^{id}\) elements \(b\) satisfy \(\delta(y_a,y_b)\le2^ir\) (\(i\ge0\)). Split \(J\) according to \(\delta(y_a,y_b)\le r\); \(2^{i-1}r<\delta(y_a,y_b)\le2^ir\) for \(1\le i\le I\); and \(\delta(y_a,y_b)>2^Ir\ge R\). This gives
\[
\sum_{b\in J}\min\Bigl(r,\frac{r^2}{\delta(y_a,y_b)}\Bigr)\le CKr+\sum_{i=1}^ICK2^{id}\frac r{2^{i-1}}+|J|\frac{r^2}R\le CKr\,2^{I(d-1)}+\frac{|J|r^2}R ,
\]
because \(d-1\ge1\) and so the geometric sum is at most twice its last term. Here \(2^I<2R/r\), so the first term is at most \(CKr(R/r)^{d-1}=CKr^{2-d}\eta^{1-1/d}\), and the second is \(2(d+1)\eta Kr^{2-d}\eta^{-1/d}\). This is (3.1).

Summing (3.1) over the \(\eta KN\) elements \(a\in J\) and using \(r^{2-d}=r^2N/(2(d+1))\) we get \(\int s_{J,\beta}^2d\sigma\le C_\beta K^2N^2r^2\eta^{2-1/d}\). ∎

## 4. Full colouring

For \(1\le j\le N\) and \(u\in[0,1]^d\) let
\[
F_{j,u}(x)=|\langle x,\Phi_j(u)\rangle|+|\langle x,\Phi_j(\bar u)\rangle|,\qquad x\in S^d .
\]

**Proposition 5.** There is \(C_6=C_6(d)\) with the following property. Let \(M,K\ge1\), and for each \(a=(j,\kappa)\in\mathcal A\) let \(u_a,u_a'\in[0,1]^d\) be arbitrary and \(g_a=F_{j,u_a}-F_{j,u_a'}\). Then there are signs \(\chi_a\in\{-1,1\}\), \(a\in\mathcal A\), with
\[
\sup_{x\in S^d}\Bigl|\sum_{a\in\mathcal A}\chi_ag_a(x)\Bigr|\le C_6\,r\sqrt{Ks}.
\]

*Proof.* **4.1. Properties of \(g_a\).** Let \(a=(j,\kappa)\) and \(w_a=\Phi_j(u_a)+\Phi_j(\bar u_a)-\Phi_j(u_a')-\Phi_j(\bar u_a')\). Then for \(x,x'\in S^d\)

- (g1) \(|g_a(x)|\le4C_0r\);
- (g2) \(|g_a(x)-g_a(x')|\le4|x-x'|\);
- (g3) \(|w_a|\le2C_0r^2\), and if \(|\langle x,y_a\rangle|>C_0r\) then \(g_a(x)=\operatorname{sgn}\langle x,y_a\rangle\cdot\langle x,w_a\rangle\).

(g1) and (g2) follow from \(||\langle x,z\rangle|-|\langle x,z'\rangle||\le|z-z'|\), (C2), and the same inequality with the roles of the variables exchanged. The bound for \(w_a\) is (C3). If \(\langle x,y_j\rangle>C_0r\), then by (C2) \(\langle x,\Phi_j(u)\rangle>0\) for all \(u\), so all four absolute values in \(g_a(x)\) can be dropped; similarly if \(\langle x,y_j\rangle<-C_0r\).

**4.2. Nets and rows.** The following nets and maps are chosen once and for all, before any colouring. For \(\ell\ge0\) let \(X_\ell\) be a maximal subset of \(S^d\) with mutual distances \(\ge2^{-\ell}r\). Every point of \(S^d\) has distance \(<2^{-\ell}r\) from \(X_\ell\). The open caps of radius \(2^{-\ell-1}r\) about the points of \(X_\ell\) are disjoint, so by (0.1)
\[
|X_\ell|\le C_1\,2^{\ell d}N .\tag{4.1}
\]
For \(\ell\ge1\) and \(x\in X_\ell\) choose \(p(x)\in X_{\ell-1}\) with \(|x-p(x)|\le2^{1-\ell}r\). Define the rows \(v_{\ell,x}\in\mathbb R^{\mathcal A}\), \(x\in X_\ell\), by
\[
v_{0,x}(a)=g_a(x),\qquad v_{\ell,x}(a)=g_a(x)-g_a(p(x))\quad(\ell\ge1).
\]
Let \(\beta=C_0+1\) and \(s_J=s_{J,\beta}\). For \(J\subset\mathcal A\), \(\ell\ge0\), \(x\in X_\ell\) we have
\[
\sum_{a\in J}v_{\ell,x}(a)^2\le C_2\,4^{-\ell}r^2\bigl(s_J(x)+r^2|J|\bigr).\tag{4.2}
\]
Indeed, for the \(s_J(x)\) elements with \(|\langle x,y_a\rangle|\le\beta r\) we have \(|v_{\ell,x}(a)|\le C2^{-\ell}r\) by (g1) (\(\ell=0\)) or (g2) (\(\ell\ge1\)). For the other elements \(|\langle x,y_a\rangle|>(C_0+1)r\). If \(\ell=0\), then \(|v_{0,x}(a)|\le|w_a|\le2C_0r^2\) by (g3). If \(\ell\ge1\), then \(|x-p(x)|\le r\), so \(\langle p(x),y_a\rangle\) has the same sign as \(\langle x,y_a\rangle\) and modulus \(>C_0r\), and (g3) gives \(|v_{\ell,x}(a)|=|\langle x-p(x),w_a\rangle|\le2^{1-\ell}r\cdot2C_0r^2\le C2^{-\ell}r^2\).

By (C5) and since \(|J|\le KN\), \(r\le1\), with \(\eta=|J|/(KN)\):
\[
s_J(x)\le C_3Ks\quad\text{for all }x,\qquad r^2|J|=\eta r\cdot Ks\le\eta Ks .\tag{4.3}
\]

**4.3. Overloaded net points.** If \(\emptyset\ne J\subset\mathcal A\), \(\eta=|J|/(KN)\), \(\ell\ge0\), then
\[
\#\{x\in X_\ell:s_J(x)>\eta^{1/8}Ks\}\le C_4\,2^{\ell d}\,\eta^{5/4}N .\tag{4.4}
\]
Indeed, if \(x\) is such a point and \(|x'-x|<2^{-\ell-1}r\), then \(s_{J,\beta+1}(x')\ge s_{J,\beta}(x)>\eta^{1/8}Ks\). The caps \(\{x':|x'-x|<2^{-\ell-1}r\}\), \(x\in X_\ell\), are disjoint and have measure \(\ge C^{-1}2^{-\ell d}r^d\). So the number in (4.4) is at most \(C2^{\ell d}r^{-d}\,\sigma\{s_{J,\beta+1}>\eta^{1/8}Ks\}\). By Lemma 4 and Chebyshev's inequality this measure is at most \(C\eta^{2-1/d-1/4}\le C\eta^{5/4}\), because \(d\ge2\) and \(\eta\le1\).

**4.4. One step.** *Claim.* There is \(C_5=C_5(d)\) such that, with \(\gamma=1/(16d)\): for every \(\emptyset\ne J\subset\mathcal A\), \(\eta=|J|/(KN)\), every \(\xi\in[-1,1]^J\) and every \(L\ge0\) there is \(\xi'\in[-1,1]^J\) with \(|\xi'_a|=1\) for at least \(|J|/2\) elements \(a\in J\) and
\[
\Bigl|\sum_{a\in J}(\xi'_a-\xi_a)g_a(x)\Bigr|\le C_5\,\eta^\gamma\,r\sqrt{Ks}\qquad\text{for all }x\in X_L .
\]

*Proof of the claim.* Let \(\ell_0\) be the largest integer \(\ell\ge0\) with \(32C_42^{\ell d}\eta^{1/4}\le1\), and \(\ell_0=-1\) if there is none. In both cases \(32C_42^{(\ell_0+1)d}\eta^{1/4}>1\), i.e.
\[
2^{-(\ell_0+1)}<(32C_4)^{1/d}\,\eta^{1/(4d)} .\tag{4.5}
\]
Consider the rows \(v_{\ell,x}\), \(0\le\ell\le L\), \(x\in X_\ell\), restricted to \(J\). *Block* the row \((\ell,x)\) (put \(c_{\ell,x}=0\)) if \(\ell\le\ell_0\) and \(s_J(x)>\eta^{1/8}Ks\). By (4.4) the number of blocked rows is at most
\[
\sum_{\ell=0}^{\ell_0}C_42^{\ell d}\eta^{5/4}N\le2C_42^{\ell_0d}\eta^{5/4}N\le\frac{\eta N}{16}.
\]
For all other rows put \(c_{\ell,x}=c_\ell:=\bigl(8\log(32C_12^{(d+1)\ell}/\eta)\bigr)^{1/2}\). By (4.1)
\[
\sum_{\text{not blocked}}e^{-c_{\ell,x}^2/8}\le\sum_{\ell\ge0}C_12^{\ell d}N\cdot\frac{\eta\,2^{-(d+1)\ell}}{32C_1}=\frac{\eta N}{16}.
\]
Altogether \(\sum e^{-c^2/8}\le\eta N/8\le|J|/8\). Lemma 2 with \(\nu=|J|\) gives \(\xi'\in[-1,1]^J\) with at least \(|J|/2\) coordinates \(\pm1\) and, for all rows,
\[
\Bigl|\sum_{a\in J}(\xi'_a-\xi_a)v_{\ell,x}(a)\Bigr|\le c_{\ell,x}\Bigl(\sum_{a\in J}v_{\ell,x}(a)^2\Bigr)^{1/2}.
\]
The right side is \(0\) for blocked rows. By (4.2) and (4.3) it is at most \(c_\ell\,C2^{-\ell}r\,(\eta^{1/8}Ks)^{1/2}\) for the other rows with \(\ell\le\ell_0\), and at most \(c_\ell\,C2^{-\ell}r\,(Ks)^{1/2}\) for rows with \(\ell>\ell_0\).

Given \(x\in X_L\) let \(x_L=x\) and \(x_{\ell-1}=p(x_\ell)\) for \(\ell=L,\dots,1\). Then \(g_a(x)=\sum_{\ell=0}^Lv_{\ell,x_\ell}(a)\). Also \(c_\ell\le C(1+\log\frac1\eta)^{1/2}(1+\ell)^{1/2}\). So
\[
\Bigl|\sum_{a\in J}(\xi'_a-\xi_a)g_a(x)\Bigr|\le C\Bigl(1+\log\frac1\eta\Bigr)^{1/2}r\sqrt{Ks}\,\Bigl\{\eta^{1/16}\sum_{\ell\ge0}2^{-\ell}(1+\ell)^{1/2}+\sum_{\ell>\ell_0}2^{-\ell}(1+\ell)^{1/2}\Bigr\}.
\]
The first sum is at most \(C\). Since \((1+\ell)^{1/2}\le C2^{\ell/2}\), the second is at most \(C2^{-(\ell_0+1)/2}\le C\eta^{1/(8d)}\) by (4.5). As \(d\ge2\), \(\eta^{1/16}\le\eta^{1/(8d)}\). Finally \((1+\log\frac1\eta)^{1/2}\eta^{1/(8d)}\le C\eta^{1/(16d)}\). This proves the claim; the constant does not depend on \(L\).

**4.5. Iteration.** Fix \(L\) with \(4KN\,2^{-L}\le\sqrt{Ks}\). Start with \(\xi^{(0)}=0\in[-1,1]^{\mathcal A}\) and \(J_0=\mathcal A\). Given \(\xi^{(i)}\in[-1,1]^{\mathcal A}\), let \(J_i=\{a:|\xi^{(i)}_a|<1\}\). If \(J_i\ne\emptyset\), apply the claim to \(J_i\) and \(\xi^{(i)}|_{J_i}\), and let \(\xi^{(i+1)}\) be the resulting vector on \(J_i\) and equal to \(\xi^{(i)}\) off \(J_i\). Then \(|J_{i+1}|\le|J_i|/2\), so \(\eta_i:=|J_i|/(KN)\le2^{-i}\), and after finitely many steps \(J_i=\emptyset\). The last vector is a full colouring \(\chi\in\{-1,1\}^{\mathcal A}\), and for \(x\in X_L\)
\[
\Bigl|\sum_{a\in\mathcal A}\chi_ag_a(x)\Bigr|\le\sum_{i\ge0}C_52^{-\gamma i}\,r\sqrt{Ks}=\frac{C_5}{1-2^{-\gamma}}\,r\sqrt{Ks}.
\]
For arbitrary \(x\in S^d\) take \(x'\in X_L\) with \(|x-x'|<2^{-L}r\); by (g2) the sum changes by at most \(4KN2^{-L}r\le r\sqrt{Ks}\). ∎

## 5. Proof of Theorem A (halving)

**Start.** By (C1), and since \(u\mapsto\bar u\) preserves Lebesgue measure,
\[
\sum_{j=1}^N\int_{[0,1]^d}F_{j,u}(x)\,du=2N\int_{S^d}|\langle x,y\rangle|\,d\sigma(y)=2Nc_d .
\]
Let \(k\ge1\) and let \(\Gamma_k\subset[0,1]^d\) be the set of the \(2^{kd}\) centres of the dyadic cubes of side \(2^{-k}\). By (C2), \(u\mapsto F_{j,u}(x)\) has Lipschitz constant \(\le2C_0r\). Hence the function
\[
H_{kd}(x)=2^{-kd}\sum_{j=1}^N\sum_{u\in\Gamma_k}F_{j,u}(x)
\]
satisfies \(|H_{kd}(x)-2Nc_d|\le2C_0rN\sqrt d\,2^{-k}\). Fix \(k\) so large that this is \(\le r\sqrt s\).

**Halving.** For \(i=kd,kd-1,\dots,0\) we construct for each \(j\) a sequence \(u^{(i)}_{j,1},\dots,u^{(i)}_{j,2^i}\) in \([0,1]^d\); for \(i=kd\) it is an enumeration of \(\Gamma_k\). Let
\[
H_i=2^{-i}\sum_{j=1}^N\sum_{\kappa=1}^{2^i}F_{j,u^{(i)}_{j,\kappa}} .
\]
Given the sequences for some \(i\ge1\), apply Proposition 5 with \(K=2^{i-1}\) and, for \(a=(j,\kappa)\), \(u_a=u^{(i)}_{j,2\kappa-1}\), \(u'_a=u^{(i)}_{j,2\kappa}\). Let \(u^{(i-1)}_{j,\kappa}=u_a\) if \(\chi_a=1\) and \(=u'_a\) if \(\chi_a=-1\). The chosen function is \(\frac12(F_{j,u_a}+F_{j,u_a'}+\chi_ag_a)\) in both cases, so \(H_{i-1}=H_i+2^{-i}\sum_a\chi_ag_a\) and
\[
\sup_{S^d}|H_{i-1}-H_i|\le2^{-i}C_6\,r\sqrt{2^{i-1}s}\le C_6\,2^{-i/2}\,r\sqrt s .
\]
Summation over \(i\ge1\) gives \(\sup|H_0-H_{kd}|\le3C_6r\sqrt s\).

**End.** For \(i=0\) each cell has one point \(u_j:=u^{(0)}_{j,1}\), and \(H_0(x)=\sum_j\bigl(|\langle x,\Phi_j(u_j)\rangle|+|\langle x,\Phi_j(\bar u_j)\rangle|\bigr)\) is a sum over \(N'=2N=4(d+1)M^d\) points \(z_1,\dots,z_{N'}\) of \(S^d\), all with coefficient 1. We have \(\sup_x|H_0(x)-2Nc_d|\le(3C_6+1)\,r\sqrt s\). Dividing by \(2N\) and using \(s=Nr\), \(r=(2(d+1)/N)^{1/d}\),
\[
\sup_{x\in S^d}\Bigl|\frac1{N'}\sum_{i=1}^{N'}|\langle x,z_i\rangle|-c_d\Bigr|\le C\,\frac{r\sqrt{Nr}}N=C\,r^{3/2}N^{-1/2}\le C_A\,N'^{-\frac12-\frac3{2d}} .
\]
This proves Theorem A, and with Section 0 the statement, for every \(n\ge3\). ∎

For n = 3 (d = 2) the error is \(O(N^{-5/4})\) and \(N=O(\varepsilon^{-4/5})\); for n = 4 (d = 3) it is \(O(N^{-1})\) and \(N=O(\varepsilon^{-1})\). The admissible numbers of points \(N'=4(d+1)M^d\), \(M=1,2,\dots\), have consecutive ratios at most \(2^d\), as required in the equivalent form.

## 6. Numerical checks (not used in the proof)

1. *Lemma 4 and (4.4).* For d = 2 (M up to 64, N up to 24576) and d = 3 (M up to 18, N up to 46656), with cubed-sphere cell centres, K = 1 and β = 1, I computed by Monte Carlo over x the ratio \(\int s_J^2d\sigma/(s^2\eta^{2-1/d})\) for J = cap, double cap, eight caps, band around a great subsphere, tube around a great circle, random set, and η = 1, 1/2, 1/4, … . The ratio never exceeded 1.01 (d = 2) and 1.63 (d = 3), with the maximum at η = 1. For caps it stays nearly constant as η decreases (0.48–0.61 for d = 2, η ≤ 1/4), so the exponent 2 − 1/d is the right one. The proportion of x with more than η^{1/8} times the full load was at most 0.03 η in the table for η = 2^0, 2^{-2}, …, 2^{-12}.
2. *The construction on S^2 (n = 3).* I ran it with the explicit map Ψ, 4 starting pairs per cell, two halvings, and the walk of Lemma 2 (small steps, the heaviest |J|/16 rows blocked, three net levels). For M = 3, 4, 6, 8, 12, 16 (N' = 108 to 3072 points) the sup error times N'^{5/4} was 1.6, 3.0, 2.5, 2.5, 3.6, 3.2. This is consistent with the normalisation N'^{-5/4} and with (C1)–(C3). It says nothing about the logarithm: random choices gave similar values (2.3 to 3.2) at these sizes.

## 7. Points rechecked as a hostile referee

- *Independence of constants.* The constants of Lemmas 1–4 and of (4.1)–(4.4) depend only on d. The claim in 4.4 has a constant independent of J, η, K, M, and of L (the sums over ℓ converge). So the number of halving steps kd and the depth L, which depend on N, do no harm.
- *Number of blocked rows.* It is compared with |J| = ηKN, not with N. This is the point where a logarithm could enter. Rows of all net levels ℓ ≤ ℓ_0 are counted. For ℓ > ℓ_0 nothing is blocked, and the factor 2^{-ℓ} ≤ Cη^{1/(4d)} replaces the missing gain.
- *η close to 1.* Then ℓ_0 = −1, no row is blocked and the claim is the usual partial colouring bound. *Very small J* (even |J| = 1): Lemma 2 holds for every ν ≥ 1, and Lemma 4 was proved also for η^{1/d} ≤ r.
- *Terms far from the zone.* A pair is symmetric about the centre of its cell only up to O(r^2) because of the curvature. This is the term w_a in (g3). Its total contribution r^2|J| in (4.2) is at most ηKs by (4.3), hence harmless.
- *Case d = 2.* The density in (0.3) is unbounded near the boundary of the disc; Lemma 3 uses it only where \(\tau_1^2+\tau_2^2\le1/8\). The condition d ≥ 2 is used in the geometric sum in Lemma 4, in (4.4) (2 − 1/d − 1/4 ≥ 5/4), and in η^{1/16} ≤ η^{1/(8d)}.
- *Equal weights.* Every halving keeps exactly one of two pairs in each group. So in the end each cell has exactly one pair, all N' points have the same weight, and all segments have the same length 2λ. No normalisation or rounding step is left.
- *Uniform distribution.* The start is an average over a grid in each cell, compared with the exact identity (C1); no probability is used there.

## References

- [LM] S. Lovett, R. Meka, *Constructive discrepancy minimization by walking on the edges*, arXiv:1203.5747v2, Theorem 4 (p. 3), proof in Section 5. Read there; Lemma 2 above is proved in full, so the proof does not depend on it.
- Otherwise only textbook facts are used: densities of coordinates on the sphere, support functions, Itô's isometry, Doob's maximal inequality.

I used no other source: no search for this question was made and the repository on the machine was not opened.

## Verdict

**RECONSTRUCTED** — the statement is true, with a complete proof for every n ≥ 3, in particular for the new cases n = 3 and n = 4.