<!-- Blind reconstruction for P218. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-66dfa9b4-746d-5815-9777-04fa17af24c3) that saw only
the statement, not our proof; final message of 11:30 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Statement copied on: Tue Dec 22 11:18:27 AM UTC 2026 (output of `date -u`)

Proof and checks finished on: Tue Dec 22 11:26:36 AM UTC 2026

## THE STATEMENT (word for word)

```
Setting. Let d >= 1, eps real, eps != 0, (Delta u)(x) = sum over the 2d nearest neighbours y of x of u(y), for functions u on Z^d. Let V = (V_x), x in Z^d, be independent real random variables, and let the law of every V_x be absolutely continuous with respect to Lebesgue measure on R (the laws may depend on x, they need not be bounded). H = eps Delta + V is self-adjoint on {u in l^2(Z^d) : Vu in l^2(Z^d)}. "Eigenvalue of H" means: there is an eigenfunction in l^2(Z^d), psi != 0. No localization is assumed; H may have other spectrum as well.

Theorem. Almost surely the following holds.
(a) No eigenfunction of H vanishes at any site of Z^d; so all eigenvalues are simple. (This part is known; you may use it if you quote it exactly, or prove it.)
(b) If E_1, ..., E_m are distinct eigenvalues of H with normalized eigenfunctions psi_1, ..., psi_m, then the functions |psi_1|^2, ..., |psi_m|^2 on Z^d are linearly independent.
(c) For every m >= 1 and every set B in R^m of Lebesgue measure zero that is fixed in advance: almost surely no m-tuple (E_1, ..., E_m) of distinct eigenvalues of H belongs to B.
Consequence of (c): almost surely every finite set of distinct eigenvalues E_1, ..., E_m of H is linearly independent over the rational numbers, and for every tau > m-1 there is gamma > 0 (depending on V and on the eigenvalues) with |k_1E_1 + ... + k_mE_m| >= gamma |k|^{-tau} for all k in Z^m, k != 0.

Remark. In a finite box all this is easy, because the exceptional potentials form a proper algebraic set. The content is infinite volume, where the eigenvalues can be dense in intervals and are not smooth functions of the potential.
```

## ANSWER

The statement is **true as it stands**: (a), (b), (c) and the consequence. Complete proofs follow. Part (a) is proved here too, not quoted.

**Idea for (c).** Two potentials that differ only on a finite set \(X\) satisfy an exact identity (Lemma 1). Cut the unit ball of \(\ell^2\) into countably many small pieces. On each piece the identity shows that the potential on \(X\) is a Lipschitz function of the eigenvalue tuple (Lemma 2), provided \(\det(|\psi_j(x)|^2)_{j,\,x\in X}\neq0\). Lipschitz maps \(\mathbb R^m\to\mathbb R^m\) send null sets to null sets. Nothing is differentiated, so dense eigenvalues do no harm.

**Idea for (b), which supplies the set \(X\).** A box of side \(R\) contains about \(R^d\) independent numbers \(V_x\), but for given \(V\) the solutions in the box are determined by only about \(R^{d-1}\) boundary values. So somewhere in the box a whole string of \(V_x\) is algebraically independent of everything that fixes the solutions up to there. A relation \(\sum_jc_j\psi_j^2=0\) would then be a polynomial identity in these \(V_x\), and that forces two of the eigenvalues to coincide.

Order of the proof: Lemma 1 → Lemma 2 → Lemma 3 → (a) → (b) → (c) → consequence.

## 0. Conventions

**0.1 The equation.** \(x\sim y\) means nearest neighbours. Let \(\Omega=\mathbb R^{\mathbb Z^d}\). For \(V\in\Omega\) and \(E\in\mathbb R\), a function \(\psi\) on \(\mathbb Z^d\) *solves* \((V,E)\) if
\[\varepsilon\sum_{y\sim x}\psi(y)+V_x\psi(x)=E\,\psi(x)\qquad\text{for all }x\in\mathbb Z^d.\tag{1}\]
If \(\psi\in\ell^2\) solves \((V,E)\), then \(V\psi=E\psi-\varepsilon\Delta\psi\in\ell^2\), so \(\psi\) is in the domain of \(H\). Hence the eigenfunctions of \(H\) are exactly the nonzero \(\ell^2\) solutions of (1). Eigenvalues are real because \(H\) is self-adjoint. The coefficients of (1) are real, so real and imaginary parts of solutions are solutions. From now on \(\ell^2\) is the space of *real* square-summable functions unless "complex" is written. \(|\cdot|\) is the Euclidean norm of a vector or the Lebesgue measure of a set.

**0.2 Probability.** Let \(\mu_x\) be the law of \(V_x\) and \(P=\bigotimes_x\mu_x\) the law of \(V\) on the Borel sets of \(\Omega\) (product topology; the product is countable, so this is also the product \(\sigma\)-algebra). A subset of \(\Omega\) is *negligible* if it is contained in a Borel set of \(P\)-measure 0. What holds for all \(V\) outside a negligible set holds almost surely on the original probability space. For finite \(X\subset\mathbb Z^d\) write \(V=(v,w)\) with \(v\in\mathbb R^X\), \(w\in\mathbb R^{X^c}\), and \(P=P_X\otimes P_{X^c}\). A finite product of absolutely continuous laws is absolutely continuous, so
\[P_X\ll\text{Lebesgue measure on }\mathbb R^X.\tag{AC}\]
For \(A\subset\Omega\) the section at \(w\) is \(A_w=\{v\in\mathbb R^X:(v,w)\in A\}\).

**0.3 Compactness.** \(\mathsf B=\{u\in\ell^2:\|u\|\le1\}\) carries the topology of pointwise convergence. It is a closed subset of \([-1,1]^{\mathbb Z^d}\), because \(\sum_{x\in F}u(x)^2\le1\) is a closed condition for each finite \(F\). So \(\mathsf B\) is compact and metrizable. For the same reason \(\{u\in\mathsf B:\|u-\varphi\|\le r\}\) is closed in \(\mathsf B\) for \(\varphi\in\ell^2\). I use repeatedly: if \(Y\) is metrizable, \(K\) is compact metrizable and \(C\subset Y\times K\) is closed, then the projection of \(C\) to \(Y\) is closed (pass to a convergent subsequence in \(K\)).

## 1. Two potentials

**Lemma 1.** Let \(V,V'\in\Omega\) agree outside a finite set \(X\). Let \(\psi,\psi'\in\ell^2\) solve \((V,E)\) and \((V',E')\) respectively. Then
\[(E-E')\,\langle\psi',\psi\rangle=\sum_{x\in X}(V_x-V'_x)\,\psi'(x)\psi(x).\tag{2}\]

*Proof.* Multiply (1) for \(\psi\) by \(\psi'(x)\), multiply (1) for \(\psi'\) by \(\psi(x)\), and subtract:
\[\varepsilon\big[\psi'\Delta\psi-\psi\Delta\psi'\big](x)+(V_x-V'_x)\psi(x)\psi'(x)=(E-E')\psi(x)\psi'(x).\]
Sum over \(x\in\mathbb Z^d\). The middle term vanishes outside \(X\). The other sums converge absolutely, since \(\psi,\psi',\Delta\psi,\Delta\psi'\in\ell^2\). The bracket sums to 0 because \(\Delta\) is bounded and symmetric on \(\ell^2\). ∎

## 2. Piece by piece, the potential is a Lipschitz function of the eigenvalues

Fix \(m\ge1\) and \(X\subset\mathbb Z^d\) with \(|X|=m\). For \(\psi=(\psi_1,\dots,\psi_m)\in\mathsf B^m\) let \(M(\psi)=(\psi_j(x)^2)_{1\le j\le m,\;x\in X}\), an \(m\times m\) matrix. Let \(\mathsf D\subset\mathsf B\) be countable and dense in norm. For \(N\in\mathbb N\) and \(\varphi\in\mathsf D^m\) let
\[W_{N,\varphi}=\Big\{\psi\in\mathsf B^m:\ \|\psi_j-\varphi_j\|\le\tfrac{1}{4N\sqrt m}\ \text{for all }j,\quad |M(\psi)a|\ge\tfrac1N|a|\ \text{for all }a\in\mathbb R^X\Big\},\]
\[\mathcal G_{N,\varphi}=\big\{(V,E)\in\Omega\times\mathbb R^m:\ \text{there is }\psi\in W_{N,\varphi}\text{ such that }\psi_j\text{ solves }(V,E_j)\text{ for }j=1,\dots,m\big\}.\]
Every \(\psi\in\mathsf B^m\) with \(\det M(\psi)\ne0\) lies in some \(W_{N,\varphi}\): first choose \(N\), then \(\varphi\).

**Lemma 2.** (i) \(\mathcal G_{N,\varphi}\) is closed in \(\Omega\times\mathbb R^m\). (ii) If \((v,w,E)\) and \((v',w,E')\) are in \(\mathcal G_{N,\varphi}\), with the same \(w\in\mathbb R^{X^c}\), then \(|v-v'|\le2N\,|E-E'|\).

*Proof.* (i) \(W_{N,\varphi}\) is closed in the compact metrizable space \(\mathsf B^m\), by 0.3 and because \(M(\psi)\) depends continuously on finitely many coordinates. For fixed \(x\) and \(j\), both sides of (1) are continuous in \((V,E,\psi)\in\Omega\times\mathbb R^m\times\mathsf B^m\), since only finitely many coordinates occur. So the set of \((V,E,\psi)\) with \(\psi\in W_{N,\varphi}\) and \(\psi_j\) solving \((V,E_j)\) for all \(j\) is closed. Its projection along the compact factor \(\mathsf B^m\) is closed.

(ii) Let \(\psi,\psi'\in W_{N,\varphi}\) belong to the two points. Then \(\|\psi_j-\psi'_j\|\le\delta:=\frac1{2N\sqrt m}\), \(|\psi_j(x)|\le1\) and \(|\langle\psi'_j,\psi_j\rangle|\le1\). By (2),
\[\sum_{x\in X}\psi_j(x)^2(v_x-v'_x)=(E_j-E'_j)\langle\psi'_j,\psi_j\rangle+\sum_{x\in X}(v_x-v'_x)\,\psi_j(x)\big(\psi_j(x)-\psi'_j(x)\big).\]
The left side is the \(j\)-th entry of \(M(\psi)(v-v')\). By Cauchy–Schwarz the last sum is at most \(\delta|v-v'|\) in absolute value. Take Euclidean norms over \(j\):
\[\tfrac1N|v-v'|\le|M(\psi)(v-v')|\le|E-E'|+\sqrt m\,\delta\,|v-v'|=|E-E'|+\tfrac1{2N}|v-v'|.\]
Subtract the last term and multiply by \(2N\). ∎

For \(B\subset\mathbb R^m\) let \(\mathcal A_X(B)\) be the set of all \(V\in\Omega\) for which there are \(E\in B\) and \(\psi\in\mathsf B^m\) with \(\det M(\psi)\ne0\) such that \(\psi_j\) solves \((V,E_j)\) for all \(j\).

**Lemma 3.** Let \(B\subset\mathbb R^m\) have Lebesgue measure 0. Then
(i) for **every** \(w\in\mathbb R^{X^c}\) the section \(\mathcal A_X(B)_w\) has Lebesgue measure 0 in \(\mathbb R^X\);
(ii) \(\mathcal A_X(B)\) is negligible.

*Proof.* For \(S\subset\mathbb R^m\) let \(\mathcal A_{N,\varphi}(S)=\{V:\exists E\in S,\ (V,E)\in\mathcal G_{N,\varphi}\}\). Then \(\mathcal A_X(B)=\bigcup_{N,\varphi}\mathcal A_{N,\varphi}(B)\) is a countable union, so fix \(N,\varphi\).

Let \(O\subset\mathbb R^m\) be open. For compact \(K\) the set \(\mathcal A_{N,\varphi}(K)\) is closed (Lemma 2(i) and 0.3). Since \(O\) is a countable union of compact sets, \(\mathcal A_{N,\varphi}(O)\) is a Borel set. Fix \(w\). By Lemma 2(ii), for each \(E\in O\) there is at most one \(v\) with \((v,w,E)\in\mathcal G_{N,\varphi}\), and where it exists, \(v\) is a Lipschitz function of \(E\) with constant \(2N\). The range of this function is \(\mathcal A_{N,\varphi}(O)_w\). Write \(O\) as a countable union of closed cubes \(Q_1,Q_2,\dots\) with disjoint interiors and sides \(l_1,l_2,\dots\), so \(\sum_\nu l_\nu^m=|O|\). The part of the range coming from \(E\in Q_\nu\) has diameter at most \(2N\sqrt m\,l_\nu\), so it lies in a cube of side \(4N\sqrt m\,l_\nu\). Therefore
\[|\mathcal A_{N,\varphi}(O)_w|\le(4N\sqrt m)^m\,|O|\qquad\text{for every }w.\tag{3}\]
Choose open sets \(O_i\supset B\) with \(|O_i|\to0\).

(i) \(\mathcal A_{N,\varphi}(B)_w\subset\bigcap_i\mathcal A_{N,\varphi}(O_i)_w\), which has measure 0 by (3).

(ii) By (AC), \(\sup\{P_X(S):S\subset\mathbb R^X\text{ Borel},\,|S|\le\kappa\}\to0\) as \(\kappa\to0\). With (3) and Tonelli's theorem for the Borel sets \(\mathcal A_{N,\varphi}(O_i)\),
\[P(\mathcal A_{N,\varphi}(O_i))=\int P_X\big(\mathcal A_{N,\varphi}(O_i)_w\big)\,dP_{X^c}(w)\longrightarrow0 .\]
So the Borel set \(\bigcap_i\mathcal A_{N,\varphi}(O_i)\), which contains \(\mathcal A_{N,\varphi}(B)\), has \(P\)-measure 0. ∎

## 3. Proof of (a)

For neighbours \(x\sim y\) let \(A_{xy}\) be the set of \(V\in\Omega\) for which there are \(E\in\mathbb R\) and \(\psi\in\mathsf B\) solving \((V,E)\) with \(\psi(x)=0\) and \(\psi(y)\ne0\).

**Claim.** \(A_{xy}\) is a Borel set and \(P(A_{xy})=0\).

*The claim implies (a).* Let \(V\notin\bigcup_{x\sim y}A_{xy}\). Suppose a complex eigenfunction vanishes at some site. Its real or its imaginary part is, after normalization, a real solution \(\psi\in\mathsf B\), \(\psi\ne0\), vanishing at that site. Since \(\mathbb Z^d\) is connected, there are neighbours \(x\sim y\) with \(\psi(x)=0\ne\psi(y)\), so \(V\in A_{xy}\), a contradiction. If an eigenvalue had two linearly independent eigenfunctions, a nontrivial combination would vanish at the site 0. So all eigenvalues are simple, and every eigenfunction is a complex multiple of a real one.

*Proof of the claim.* Borel: \(A_{xy}\) is the union over \(N\in\mathbb N\) of the sets
\[\{V:\exists(E,\psi)\in[-N,N]\times\mathsf B,\ \psi\text{ solves }(V,E),\ \psi(x)=0,\ |\psi(y)|\ge1/N\},\]
and each of these is closed by 0.3.

Measure 0: fix \(w\in\mathbb R^{\mathbb Z^d\setminus\{x,y\}}\). Let \(H_0\) be the operator with potential \((V_x,V_y,w)=(0,0,w)\), acting in complex \(\ell^2\). Let \(R(z)=(H_0-z)^{-1}\) and \(g(z)=\langle\delta_x,R(z)\delta_y\rangle\) for \(\operatorname{Im}z>0\). Put
\[Z(w)=\{\text{eigenvalues of }H_0\}\cup\{E\in\mathbb R:\lim_{\eta\downarrow0}g(E+i\eta)=0\}.\]

*Step 1: \(|Z(w)|=0\).* The first set is countable, since \(\ell^2\) is separable. For the second, \(H_0\) is real, so \(\langle\delta_x,R(z)\delta_y\rangle=\langle\delta_y,R(z)\delta_x\rangle\) and therefore \(g=g_+-g_-\) with \(g_\pm(z)=\frac14\langle\delta_x\pm\delta_y,R(z)(\delta_x\pm\delta_y)\rangle\), and \(\operatorname{Im}g_\pm>0\) in the upper half plane. Put \(h=g/\big((g_++i)(g_-+i)\big)\). Since \(|g_\pm+i|\ge1\) and \(|g_\pm/(g_\pm+i)|=|1-i/(g_\pm+i)|\le2\), we get \(|h|\le4\) and \(|h|\le|g|\). Moreover \(g\not\equiv0\): using \(R(z)=-z^{-1}+z^{-1}R(z)H_0\) twice on finitely supported vectors,
\[R(z)\delta_y=-z^{-1}\delta_y-z^{-2}H_0\delta_y+z^{-2}R(z)H_0^2\delta_y,\]
so \(z^2g(z)\to-\langle\delta_x,H_0\delta_y\rangle=-\varepsilon\ne0\) for \(z=i\eta\), \(\eta\to\infty\). So \(h\) is bounded, holomorphic and not identically 0 in the upper half plane. By the classical theorem of Fatou and F. and M. Riesz, \(\lim_{\eta\downarrow0}h(E+i\eta)\) exists and is nonzero for Lebesgue-almost every \(E\). (See Duren, *Theory of \(H^p\) Spaces*, Theorem 2.2, for the disc; the number is quoted from memory. The Cayley map carries it over: it preserves boundary null sets, and vertical approach becomes non-tangential approach.) Short proof of the part used here: suppose \(h\) has boundary value 0 on a set \(S\) with \(|S|>0\), and scale so that \(|h|\le1\). Let \(\omega>0\) be the Poisson integral of \(1_S\) and \(\tilde\omega\) a conjugate function. Then \(he^{n(\omega+i\tilde\omega)}\) is bounded, and its boundary values have modulus \(\le1\) almost everywhere: they are 0 on \(S\), and \(\omega\) has boundary value 0 almost everywhere off \(S\). A bounded holomorphic function is the Poisson integral of its boundary values, so \(|h|\le e^{-n\omega}\) for all \(n\), and \(h=0\). Finally, where \(g(E+i\eta)\to0\) also \(h(E+i\eta)\to0\). So the second set has measure 0.

*Step 2: the energies in question lie in \(Z(w)\).* Let \(V=(v_x,v_y,w)\in A_{xy}\) with \(E,\psi\) as in the definition. Since \(\psi(x)=0\), the number \(v_x\) enters (1) only through \(v_x\psi(x)=0\). So \(\psi\) also solves \(((0,v_y,w),E)\), that is, \((H_0-E)\psi=a\delta_y\) with \(a=-v_y\psi(y)\). If \(a=0\), then \(E\) is an eigenvalue of \(H_0\) and \(E\in Z(w)\). Let \(a\ne0\) and let \(E\) not be an eigenvalue of \(H_0\). From \((H_0-E-i\eta)\psi=a\delta_y-i\eta\psi\) we get
\[0=\psi(x)=a\,g(E+i\eta)+\langle\delta_x,\,-i\eta R(E+i\eta)\psi\rangle .\]
As \(\eta\downarrow0\), \(-i\eta R(E+i\eta)\) converges strongly to the spectral projection of \(H_0\) onto \(\{E\}\), because \(-i\eta/(t-E-i\eta)\) is bounded by 1 and tends to \(1_{\{t=E\}}\). This projection is 0. Hence \(g(E+i\eta)\to0\) and \(E\in Z(w)\).

*Step 3.* By Step 2, the potential \((0,v_y,w)\) belongs to \(\mathcal A_{\{y\}}(Z(w))\), with \(m=1\) and \(X=\{y\}\). By Lemma 3(i), applied to the section at \((0,w)\in\mathbb R^{\mathbb Z^d\setminus\{y\}}\), \(v_y\) lies in a Lebesgue null set \(\mathcal N_w\subset\mathbb R\) that depends only on \(w\). So \((A_{xy})_w\subset\mathbb R\times\mathcal N_w\) is a Lebesgue null set in \(\mathbb R^{\{x,y\}}\), and \(P_{\{x,y\}}((A_{xy})_w)=0\) by (AC), for every \(w\). By Tonelli, \(P(A_{xy})=0\). ∎

## 4. Proof of (b)

Put \(U_x=V_x/\varepsilon\). For almost every \(V\) the numbers \(U_x\), \(x\in\mathbb Z^d\), are algebraically independent over \(\mathbb Q\). Indeed the exceptional set is the countable union, over finite \(X\subset\mathbb Z^d\) and nonzero polynomials \(\pi\) with rational coefficients in the variables \((T_x)_{x\in X}\), of the closed sets \(\{V:\pi((U_x)_{x\in X})=0\}\). The zero set of a nonzero real polynomial has Lebesgue measure 0, so each of these sets has \(P\)-measure 0 by (AC).

**Proposition 4 (deterministic).** Let \(V\in\Omega\) be such that the \(U_x\) are algebraically independent over \(\mathbb Q\). Let \(\lambda_1,\dots,\lambda_m\) be distinct real numbers and \(\psi_1,\dots,\psi_m:\mathbb Z^d\to\mathbb R\) functions **without zeros** with
\[\sum_{y\sim x}\psi_j(y)+U_x\psi_j(x)=\lambda_j\psi_j(x)\qquad(x\in\mathbb Z^d).\tag{4}\]
No decay of the \(\psi_j\) is assumed. Then \(\psi_1^2,\dots,\psi_m^2\) are linearly independent.

*Proposition 4 implies (b).* For \(V\) outside a negligible set, (a) holds and the \(U_x\) are algebraically independent. By (a) the normalized eigenfunction for \(E_j\) is, up to a constant of modulus 1, a real function without zeros, and it satisfies (4) with \(\lambda_j=E_j/\varepsilon\).

*Proof of Proposition 4.* Suppose \(\sum_jc_j\psi_j(x)^2=0\) for all \(x\in\mathbb Z^d\), with \(c\ne0\). Omit the indices with \(c_j=0\) and call the number of remaining indices \(m\) again. So all \(c_j\neq0\) and \(m\ge1\).

**4.1 Geometry.** Write \(x=(t,\xi)\in\mathbb Z\times\mathbb Z^{d-1}\), where \(\mathbb Z^0=\{0\}\) and sums over neighbours in \(\mathbb Z^0\) are empty. Then (4) at \((t,\xi)\) reads
\[\psi_j(t+1,\xi)=(\lambda_j-U_{(t,\xi)})\,\psi_j(t,\xi)-\psi_j(t-1,\xi)-\sum_{\zeta\sim\xi}\psi_j(t,\zeta).\tag{5}\]
Let \(n=m\), let \(\rho\ge1\) be an integer, \(R=(n+1)\rho\), \(K_r=\{\xi\in\mathbb Z^{d-1}:|\xi|_\infty\le r\}\) and \(\Lambda=\{1,\dots,R\}\times K_R\). \(\Lambda\) is the disjoint union of the *layers* \(L_i=\{s_i,\dots,s_i+n\}\times K_R\), with \(s_i=1+i(n+1)\) and \(0\le i<\rho\). For \(\eta\in Y:=(n+1)\mathbb Z^{d-1}\cap K_{R-n-1}\) call \(a_i(\eta)=\{(s_i+l,\eta):0\le l\le n\}\subset L_i\) an *axis*. The axes are pairwise disjoint, and there are \(\rho(2\rho-1)^{d-1}\ge\rho^d\) of them.

**4.2 Parameters.** Let \(p\) be the finite list of these real numbers, for all \(j\): \(\lambda_j\) and \(c_j\); \(\psi_j(0,\xi)\) and \(\psi_j(1,\xi)\) for \(\xi\in K_R\); \(\psi_j(t,\zeta)\) for \(1\le t\le R\), \(\zeta\in K_{R+1}\setminus K_R\). Its length is
\[q=2m+2m(2R+1)^{d-1}+mR\big((2R+3)^{d-1}-(2R+1)^{d-1}\big)\le C(m,d)\,R^{d-1}.\]
Since \(n=m\) is fixed, \(q=O(\rho^{d-1})\). Fix \(\rho\) so large that the number of axes is larger than \(q\).

**4.3 A free axis.** Order the sites of \(\Lambda\) as \(x_1,\dots,x_r\), \(r=|\Lambda|\), in this way: layer after layer; within \(L_i\) first all sites that lie on no axis, then the axes one after the other, each axis in the order of increasing \(t\). Let \(F_0=\mathbb Q(p)\) and \(F_\nu=F_{\nu-1}(U_{x_\nu})\), subfields of \(\mathbb R\). Call \(x_\nu\) *free* if \(U_{x_\nu}\) is transcendental over \(F_{\nu-1}\). Since \(F_r\) contains the \(r\) algebraically independent numbers \(U_{x_\nu}\), and transcendence degrees add up in towers,
\[r\le\operatorname{trdeg}_{\mathbb Q}F_r=\operatorname{trdeg}_{\mathbb Q}F_0+\#\{\text{free sites}\}\le q+\#\{\text{free sites}\}.\]
So at most \(q\) sites are not free. There are more than \(q\) disjoint axes, so all sites of some axis \(a_i(\eta)\) are free. Fix it and write \(s=s_i\). Let \(F\) be the field \(F_\nu\) reached just before the first site of this axis. Then:

* \(u_l:=U_{(s+l,\eta)}\), \(0\le l\le n\), are algebraically independent over \(F\), since \(u_l\) is transcendental over \(F(u_0,\dots,u_{l-1})\).
* \(F\) contains \(p\), all \(U_x\) with \(x\in L_0\cup\dots\cup L_{i-1}\), and all \(U_x\) with \(x\in L_i\) on no axis.

**4.4 Solutions near the axis are polynomials in \(u_0,\dots,u_n\).** First, \(\psi_j(t,\zeta)\in F\) for \(0\le t\le s\), \(\zeta\in K_R\). For \(t\le1\) these numbers are in \(p\). For \(2\le t\le s\) use induction on \(t\) and (5) at the site \((t-1,\zeta)\in L_0\cup\dots\cup L_{i-1}\): the right side contains only \(\lambda_j\), \(U_{(t-1,\zeta)}\), values of \(\psi_j\) on \(\{t-2,t-1\}\times K_R\), and values \(\psi_j(t-1,\zeta')\) with \(\zeta'\in K_{R+1}\setminus K_R\), which are in \(p\).

Let \(\tau=(\tau_0,\dots,\tau_n)\) be indeterminates. Define \(\Psi_j(l,\zeta)\in F[\tau]\) as follows. For \(|\zeta-\eta|_1\le n+1\) put \(\Psi_j(-1,\zeta)=\psi_j(s-1,\zeta)\) and \(\Psi_j(0,\zeta)=\psi_j(s,\zeta)\). For \(0\le l\le n\) and \(|\zeta-\eta|_1\le n-l\) put
\[\Psi_j(l+1,\zeta)=(\lambda_j-\omega_l(\zeta))\Psi_j(l,\zeta)-\Psi_j(l-1,\zeta)-\sum_{\zeta'\sim\zeta}\Psi_j(l,\zeta'),\tag{6}\]
where \(\omega_l(\eta)=\tau_l\) and \(\omega_l(\zeta)=U_{(s+l,\zeta)}\) for \(\zeta\neq\eta\). This makes sense for three reasons:

* If \(|\zeta-\eta|_1\le n+1\), then \(\zeta\in K_R\), because \(|\eta|_\infty\le R-n-1\). So the initial values are in \(F\).
* For \(0\le l\le n+1\), \(\Psi_j(l,\zeta)\) is defined for \(|\zeta-\eta|_1\le n+1-l\), and \(\Psi_j(-1,\zeta)\) for \(|\zeta-\eta|_1\le n+1\). So all terms on the right of (6) are defined when \(|\zeta-\eta|_1\le n-l\).
* If \(0<|\zeta-\eta|_1\le n\), then \(\zeta\notin Y\), because distinct points of \(Y\) have \(|\cdot|_1\)-distance at least \(n+1\). So \((s+l,\zeta)\in L_i\) is on no axis and \(U_{(s+l,\zeta)}\in F\).

By (5), substituting \(\tau=u:=(u_0,\dots,u_n)\) in \(\Psi_j(l,\zeta)\) gives \(\psi_j(s+l,\zeta)\). So the assumed relation at the site \((s+n+1,\eta)\) says that the polynomial
\[\Theta=\sum_jc_j\,\Psi_j(n+1,\eta)^2\in F[\tau]\]
vanishes at \(u\). Since \(u_0,\dots,u_n\) are algebraically independent over \(F\), \(\Theta\) is the zero polynomial.

**4.5 Some coefficients.** By (6) and induction on \(l\), \(\Psi_j(l,\zeta)\) contains only \(\tau_0,\dots,\tau_{l-1}\) and has degree at most 1 in each of them. Let \([\,\cdot\,]_k\) denote the coefficient of the monomial \(\tau_0\tau_1\cdots\tau_k\).

*Claim.* For \(0\le k\le n\) there is a **monic polynomial \(P_k\in F[z]\) of degree \(n-k\), independent of \(j\)**, with
\[[\Psi_j(n+1,\eta)]_k=(-1)^{k+1}\,\psi_j(s,\eta)\,P_k(\lambda_j)\qquad(1\le j\le m).\tag{7}\]

*Proof.* Fix \(k\). For \(l\le k\), \([\Psi_j(l,\zeta)]_k=0\), since \(\tau_k\) does not occur. For \(l=k+1\) use (6) with \(l\) replaced by \(k\): the variable \(\tau_k\) occurs only in \(\omega_k(\eta)\). So \([\Psi_j(k+1,\zeta)]_k=0\) for \(\zeta\ne\eta\), and \([\Psi_j(k+1,\eta)]_k\) is \(-1\) times the coefficient of \(\tau_0\cdots\tau_{k-1}\) in \(\Psi_j(k,\eta)\) (for \(k=0\): \(-1\) times \(\Psi_j(0,\eta)=\psi_j(s,\eta)\)). By induction on \(k\), \([\Psi_j(k+1,\eta)]_k=(-1)^{k+1}\psi_j(s,\eta)\).

For \(l\ge k+1\) take the coefficient of \(\tau_0\cdots\tau_k\) in (6). The term \(\tau_l\Psi_j(l,\eta)\) contributes nothing, because all its monomials contain \(\tau_l\) and \(l>k\). With \(\hat\omega_l(\eta)=0\) and \(\hat\omega_l(\zeta)=\omega_l(\zeta)\in F\) for \(\zeta\ne\eta\),
\[[\Psi_j(l+1,\zeta)]_k=(\lambda_j-\hat\omega_l(\zeta))[\Psi_j(l,\zeta)]_k-[\Psi_j(l-1,\zeta)]_k-\sum_{\zeta'\sim\zeta}[\Psi_j(l,\zeta')]_k .\]
Hence \([\Psi_j(l,\zeta)]_k=(-1)^{k+1}\psi_j(s,\eta)\,G_l(\zeta)(\lambda_j)\) for \(l\ge k\), where \(G_l(\zeta)\in F[z]\) does not depend on \(j\) and is given by \(G_k=0\), \(G_{k+1}(\zeta)=1_{\{\zeta=\eta\}}\) and
\[G_{l+1}(\zeta)=(z-\hat\omega_l(\zeta))G_l(\zeta)-G_{l-1}(\zeta)-\sum_{\zeta'\sim\zeta}G_l(\zeta').\]
By induction \(\deg G_l(\zeta)\le l-k-1\) for all \(\zeta\), and \(G_l(\eta)\) is monic of degree \(l-k-1\): in \(G_{l+1}(\eta)\) only \(zG_l(\eta)\) has degree \(l-k\). Put \(P_k=G_{n+1}(\eta)\). ∎

**4.6 Contradiction.** \(\Psi_j(n+1,\eta)\) has degree at most 1 in each \(\tau_l\). So in its square the monomial \(\tau_0^2\cdots\tau_k^2\) arises only as \((\tau_0\cdots\tau_k)(\tau_0\cdots\tau_k)\), and \(\tau_0^2\cdots\tau_{k-1}^2\tau_k\) (for \(1\le k\le n\)) arises only as \((\tau_0\cdots\tau_{k-1})(\tau_0\cdots\tau_k)\), twice. These coefficients of \(\Theta\) are 0. With \(b_j=c_j\psi_j(s,\eta)^2\), (7) gives
\[\sum_jb_jP_k(\lambda_j)^2=0\quad(0\le k\le n),\qquad\sum_jb_jP_{k-1}(\lambda_j)P_k(\lambda_j)=0\quad(1\le k\le n).\]
The \(2n+1\) polynomials \(P_n^2,\ P_{n-1}P_n,\ P_{n-1}^2,\ \dots,\ P_0P_1,\ P_0^2\) are monic of degrees \(0,1,2,\dots,2n\), so they span all real polynomials of degree at most \(2n\). Hence \(\sum_jb_jf(\lambda_j)=0\) for every such \(f\). Since \(2n\ge m-1\) and the \(\lambda_j\) are distinct, we may take the Lagrange polynomial \(f\) with \(f(\lambda_1)=1\) and \(f(\lambda_j)=0\) for \(j\ge2\). This gives \(b_1=0\). But \(b_1=c_1\psi_1(s,\eta)^2\ne0\), because \(c_1\neq0\) and \(\psi_1\) has no zeros. Contradiction. ∎

## 5. Proof of (c)

Let \(B\subset\mathbb R^m\) have measure 0. Let \(V\) lie outside the negligible set where (a) or (b) fails, and outside \(\bigcup_X\mathcal A_X(B)\), the union over all \(X\subset\mathbb Z^d\) with \(|X|=m\). This is a countable union of negligible sets, by Lemma 3(ii).

Suppose \((E_1,\dots,E_m)\in B\) is a tuple of distinct eigenvalues of \(H\), with real normalized eigenfunctions \(\psi_1,\dots,\psi_m\). By (b) the \(m\) rows \((\psi_j(x)^2)_{x\in\mathbb Z^d}\) are linearly independent. Then the columns \((\psi_j(x)^2)_{1\le j\le m}\in\mathbb R^m\), \(x\in\mathbb Z^d\), span \(\mathbb R^m\), because a nonzero vector orthogonal to all columns would be a linear relation between the rows. So there is a set \(X\) of \(m\) sites with \(\det(\psi_j(x)^2)_{j,\,x\in X}\ne0\). Hence \(V\in\mathcal A_X(B)\), a contradiction. ∎

## 6. Proof of the consequence

*Rational independence.* For \(k\in\mathbb Z^m\setminus\{0\}\) the hyperplane \(\{E\in\mathbb R^m:k\cdot E=0\}\) has measure 0. Apply (c) to these countably many sets (all \(m\ge1\), all \(k\ne0\)). Almost surely no finite set of distinct eigenvalues satisfies a nontrivial linear relation with integer coefficients, hence none with rational coefficients.

*Diophantine bound.* Let \(|k|=\max_i|k_i|\); another norm changes only \(\gamma\). For \(\tau>m-1\) let \(D_{m,\tau}=\{E\in\mathbb R^m:\inf_{k\ne0}|k|^\tau|k\cdot E|=0\}\). Let \(L,\gamma>0\), \(k\neq0\) and \(|k_i|=|k|\). Integrating first over \(E_i\),
\[\big|\{E\in[-L,L]^m:|k\cdot E|<\gamma|k|^{-\tau}\}\big|\le(2L)^{m-1}\,2\gamma\,|k|^{-\tau-1}.\]
There are at most \(2m\,3^{m-1}r^{m-1}\) vectors \(k\) with \(|k|=r\ge1\), and \(\sum_rr^{m-1}r^{-\tau-1}<\infty\) because \(\tau>m-1\). So the union of these sets over \(k\ne0\) has measure at most \(C(L,m,\tau)\gamma\). For every \(\gamma>0\) this union contains \(D_{m,\tau}\cap[-L,L]^m\). Hence \(|D_{m,\tau}|=0\). Apply (c) to \(B=D_{m,\tau}\) for all \(m\) and all rational \(\tau>m-1\). For real \(\tau>m-1\) take a rational \(\tau'\in(m-1,\tau)\) and use \(|k|^{-\tau'}\ge|k|^{-\tau}\). ∎

## 7. Checks (reading as a hostile referee)

1. **Where is absolute continuity used?** Only through (AC), at exactly three lines: the first sentence of the proof of Lemma 3(ii) (small Lebesgue measure implies small \(P_X\)-measure); Step 3 of the proof of (a) (the Lebesgue null section \((A_{xy})_w\) is \(P_{\{x,y\}}\)-null); and the last sentence of the first paragraph of Section 4 (polynomial zero sets have \(P\)-measure 0). At the third place laws without atoms would be enough. At the first, something of this kind is needed: if the \(V_x\) are constants and \(H\) has an eigenvalue \(E_0\), then (c) fails for \(B=\{E_0\}\).
2. **Where is independence used?** Only in \(P=P_X\otimes P_{X^c}\) for finite \(X\) and in (AC).
3. **Dense eigenvalues, no smoothness.** The proof never follows an eigenvalue as a function of \(V\). It compares two arbitrary solutions that lie in the same small piece of \(\mathsf B^m\), using the exact identity (2). The index \(j\) pairs \(\psi_j\) with \(\psi'_j\) because both are close to the same \(\varphi_j\). Isolated eigenvalues, localization and absence of other spectrum are not used.
4. **Measurability.** No measurable choice of eigenvalues or eigenfunctions is made. Tonelli is applied only to the Borel sets \(\mathcal A_{N,\varphi}(O_i)\) and \(A_{xy}\). The set \(B\) may be any null set, since it enters only through open supersets. In (a) the null set \(Z(w)\) depends on \(w\). That is allowed, because Lemma 3(i) is a statement for each fixed \(w\), and the measurability of \(A_{xy}\) is shown separately.
5. **No circularity.** Lemmas 1–3 use neither (a) nor (b). (a) uses Lemma 3(i) with \(m=1\). (b) uses (a) only for simplicity, real eigenfunctions and \(\psi_j(s,\eta)\neq0\). (c) uses (a), (b) and Lemma 3(ii).
6. **The parameters \(p\) depend on \(V\) in an uncontrolled way.** This is harmless: 4.3 is a count of transcendence degrees for one fixed \(V\).
7. **Infinite volume in (b).** Proposition 4 uses (4) and the relation only in the finite box \(\{0,\dots,R+1\}\times K_{R+1}\), whose size depends only on \(m\) and \(d\), with arbitrary boundary values. So it does not matter what the solutions do outside.
8. **Unbounded \(V\).** (2) is derived from the pointwise equation and needs only \(\psi,\psi'\in\ell^2\). In (a) the resolvent expansion is applied only to finitely supported vectors.
9. **Special cases.** \(m=1\) is included; there (c) is the usual spectral averaging statement. For \(d=1\) there are no side boundary values, \(q=4m\), and there are \(\rho\) axes.
10. **A test that genericity is needed.** For \(V=0\), \(d=1\), the functions \(\psi_1=1\) and \(\psi_2=(-1)^x\) solve (4) with \(\lambda=2\) and \(\lambda=-2\), and \(\psi_1^2=\psi_2^2\). So Proposition 4 fails without algebraic independence. The step that breaks is 4.3.
11. **A test by hand, \(d=1\), \(m=2\).** Scale so that \(|\psi_1|=|\psi_2|\), and let \(a=\frac{\lambda_1+\lambda_2}2\), \(b=\frac{\lambda_1-\lambda_2}2\neq0\). Half the sum and half the difference of the two equations show: the sum of \(\psi_1\) over the neighbours of \(x\) where \(\psi_2/\psi_1\) has the same sign as at \(x\) is \((a-U_x)\psi_1(x)\), and the sum over the other neighbours is \(b\psi_1(x)\). So, except at one site at most (where \(U_x=a\)), each \(x\) has exactly one neighbour of each kind. For adjacent sites \(x,x+1\) at which \(\psi_2/\psi_1\) has the same sign this gives \((a-U_x)(a-U_{x+1})=1\), so \(a\) and \(U_x\) determine \(U_{x+1}\). With two disjoint pairs of this kind, four algebraically independent numbers would lie in a field of transcendence degree at most 3, which is impossible. This agrees with Proposition 4.
12. **Computer checks (not part of the proof).** Formula (7), the degree of \(P_k\), its leading coefficient and its independence of the initial data were confirmed in exact rational arithmetic with random data for \(d=1\) (\(n=1,2,3,5\)), \(d=2\) (\(n=1,\dots,4\)), \(d=3\) (\(n=1,2,3\)) and \(d=4\) (\(n=2\)). Identity (2) was confirmed numerically in boxes with \(d=1,2,3\), with error below \(10^{-14}\). The inequality of Lemma 2(ii) held in 300 random examples (\(6\times6\) box, \(m=3\)). In small boxes the matrix \((|\psi_j(x)|^2)\) was invertible in all random samples and singular for \(V=0\).

External theorems used: self-adjointness and the spectral theorem; Tonelli; the boundary uniqueness theorem for bounded holomorphic functions (Fatou, F. and M. Riesz), only in (a); additivity of transcendence degree. Nothing was looked up, and the repository was not opened.

## 8. VERDICT

(a): RECONSTRUCTED

(b): RECONSTRUCTED

(c): RECONSTRUCTED

The consequence of (c) is proved as well (Section 6). Nothing in the statement has to be changed.
