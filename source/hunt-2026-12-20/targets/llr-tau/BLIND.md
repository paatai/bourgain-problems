# BLIND.md

**Date and time:** Tuesday 22 December 2026, 07:12 UTC (work started 06:15 UTC).

## 0. Statement, copied word for word

> Definition. Let Gamma be a finitely generated group, S a finite symmetric generating set containing 1, and L = {N_i} a family of normal subgroups of finite index. Gamma has property (tau) with respect to L if there is kappa > 0 such that for every i the averaging operator f -> (1/|S|) sum_{s in S} f(s^{-1} x) has norm at most 1 - kappa on the space of functions with mean zero in l^2(Gamma/N_i). (This does not depend on S.) L is nested if N_1 contains N_2 contains N_3 ..., and co-final here means that the intersection of all N_i is {1}.
>
> Published theorem that you may use as a black box (read it at the source first): E. Breuillard, A. Gamburd, "Strong uniform expansion in SL(2,p)", Geom. Funct. Anal. 20 (2010), 1201-1209 (arXiv:0911.3022), Corollary 1.1: "There is a function eps(c) > 0 with eps(c) -> 0 as c -> 0 such that for all c > 0 and all X > 1 the number of rational primes p less than X for which some Cayley graph of SL(2,p) fails to be a c-expander is at most X^{eps(c)}."
>
> Unrefereed theorem for part (B) only (arXiv:2608.00755v1, O. Becker, E. Breuillard, "Uniform expansion in finite groups of Lie type", Theorem 3.1; read the precise statement there): for given rank bounds and every delta > 0 there are M_0, eps > 0 and a set of primes B_delta with at most X^delta elements below X (X large) such that every M_0-dense subgroup of the F_q-points of a semisimple Chevalley group (q = p^s, s bounded, p not in B_delta) is eps-expanding with respect to all its generating sets containing 1.
>
> STATEMENT TO DECIDE (it may be true or false; find out which):
>
> (A) "Let Gamma be a finitely generated subgroup of SL(2, C) that is not virtually solvable. Then there is a nested co-final sequence N_1 > N_2 > ... of finite-index normal subgroups of Gamma with respect to which Gamma has property (tau)."
>
> (B) "The same holds for every finitely generated subgroup Gamma of GL(n, C) whose Zariski closure is semisimple, if the unrefereed theorem quoted above is correct."
>
> (Background: this is a conjecture of Long, Lubotzky and Reid, J. Topol. 1 (2008), Section 4. For groups with algebraic entries it is known. The entries may be transcendental here.)

## 1. Result and idea

**(A) is true. (B) is true**, as an implication from the quoted Theorem 3.1.

In both quoted theorems the bad primes are sparse. A finitely generated ring \(A\subset\mathbf C\), on the other hand, has maximal ideals with residue field \(\mathbf F_p\) for a positive proportion of all primes \(p\), even if one given nonzero element of \(A\) has to be avoided. So good primes \(p_1,p_2,\dots\) can be chosen one after the other, such that the \(k\)-th reduction does not kill the \(k\)-th element of \(\Gamma\) and \(p_k\) is enormous compared with the quotient built so far. With growth that fast the step from single primes to products is elementary (Lemma 2). It needs only a trace computation and the fact that \(SL_2(\mathbf F_p)\) has no small nontrivial representations.

## 2. Conventions and general lemmas

"Representation" means finite-dimensional complex representation. Let \(G\) be a finite group and \((s_1,\dots,s_m)\) a family of elements of \(G\), repetitions allowed, which is symmetric (the inverses form the same family up to order). Put
\[T_Gf(x)=\frac1m\sum_{i=1}^m f(s_i^{-1}x),\qquad f\in l^2(G).\]
This operator is self-adjoint of norm at most 1. Let \(l^2_0(G)\) be the space of functions with mean zero and \(\|T_G\|_0\) the norm of \(T_G\) on \(l^2_0(G)\). If \(\Lambda\) is a group with a finite symmetric generating set \(S\ni1\) and \(\Lambda\to G\) is onto, I always use the family of images of the \(s\in S\), so \(m=|S|\). Then \(T_{\Lambda/N}\) is exactly the operator in the definition of (τ).

**Lemma 1 (vertex expansion gives a gap).** Let the symmetric family \((s_1,\dots,s_m)\) in \(G\) contain 1. Let \(\bar S=\{s_1,\dots,s_m\}\) and \(0<\eta\le1\). If \(|\bar SX\setminus X|\ge\eta|X|\) for all nonempty \(X\subset G\) with \(|X|\le|G|/2\), then \(\|T_G\|_0\le1-\eta^2/(2m^2)\).

*Proof.* \(T_G\) is the transition operator of the Markov chain \(P(x,y)=\frac1m\#\{i:s_i^{-1}x=y\}\). It is symmetric, hence reversible for the uniform measure. The conductance of \(X\) is \(\frac1{m|X|}\#\{(x,i):x\in X,\ s_i^{-1}x\notin X\}\). Since the family is symmetric, every \(y\in\bar SX\setminus X\) equals \(s_i^{-1}x\) for such a pair \((x,i)\), and different \(y\) belong to different pairs. So the conductance is at least \(\eta/m\). By Cheeger's inequality for reversible chains (Jerrum–Sinclair, Lawler–Sokal; see Levin, Peres, Wilmer, *Markov Chains and Mixing Times*, 2nd ed., Theorem 13.10) the largest eigenvalue of \(T_G\) on \(l^2_0(G)\) is at most \(1-\eta^2/(2m^2)\). Since 1 occurs in the family, \(T_G\) is \(\frac1m\) times the identity plus \(\frac1m\) times a sum of \(m-1\) unitary operators. So all eigenvalues are at least \(\frac1m-\frac{m-1}m=-1+\frac2m\), and \(\frac2m\ge\frac{\eta^2}{2m^2}\). ∎

**Lemma 2 (product lemma).** Let \(G=G'\times H\) be a product of finite groups, with a symmetric family in \(G\) and its image families in \(G'\) and \(H\). Let \(p\ge11\), \(D\ge1\), \(0<c\le1\) be such that

- (a) \(\|T_H\|_0\le1-c\);
- (b) every nontrivial irreducible representation of \(H\) has dimension at least \((p-1)/2\);
- (c) \(1<|H|\le p^D\) and \(p-1\ge16|G'|^2\).

Then \(\|T_G\|_0\le\max\bigl(\|T_{G'}\|_0,\ 1-\frac c{6D}\bigr)\).

*Proof.* Let \(\mu=\frac1m\sum_i\delta_{s_i}\), let \(\mu_H\) be its image on \(H\), and let \(\mu^{(n)}\) denote convolution powers. \(T_G^{2\ell}\) is left convolution by \(\mu^{(2\ell)}\), so its trace is \(|G|\mu^{(2\ell)}(1)\). Since \(\mu^{(2\ell)}(1)\le\mu^{(2\ell)}(G'\times\{1\})=\mu_H^{(2\ell)}(1)\),
\[\operatorname{tr}T_G^{2\ell}\le|G|\,\mu_H^{(2\ell)}(1)=|G'|\operatorname{tr}T_H^{2\ell}.\tag{1}\]
By (a), \(\operatorname{tr}T_H^{2\ell}\le1+|H|(1-c)^{2\ell}\le1+|H|e^{-2c\ell}\). For \(\ell=\lceil\ln|H|/(2c)\rceil\ge1\) this is at most 2, so \(\operatorname{tr}T_G^{2\ell}\le2|G'|\).

The functions on \(G\) that depend only on the first coordinate form a copy of \(l^2(G')\), and \(T_G\) acts on it as \(T_{G'}\). They are exactly the \(H\)-invariant functions. So the orthogonal complement \(V\) of \(l^2(G')\) in \(l^2(G)\) is the sum of all irreducible constituents \(\rho'\otimes\sigma\) of the left regular representation with \(\sigma\ne1\) an irreducible representation of \(H\). Let \(\lambda\) be an eigenvalue of \(T_G\) on \(V\). It is an eigenvalue of \(\rho(\mu)\) for some such \(\rho=\rho'\otimes\sigma\). Since \(\rho\) occurs \(\dim\rho\) times in \(l^2(G)\), \(\lambda\) has multiplicity at least \(\dim\rho\ge\dim\sigma\ge(p-1)/2\) as an eigenvalue of \(T_G\). All eigenvalues of \(T_G^{2\ell}\) are nonnegative, so by (c)
\[\frac{p-1}2\,\lambda^{2\ell}\le\operatorname{tr}T_G^{2\ell}\le2|G'|,\qquad\lambda^{2\ell}\le\frac{4|G'|}{p-1}\le(p-1)^{-1/2}.\tag{2}\]
Now \(\ell\le1+\frac{D\ln p}{2c}\le\frac{D\ln p}c\), because \(2c\le2<\ln11\le D\ln p\). Also \(\ln(p-1)\ge0.9\ln p\) for \(p\ge11\). Hence
\[|\lambda|\le\exp\Bigl(-\frac{\ln(p-1)}{4\ell}\Bigr)\le\exp\Bigl(-\frac{0.9\,c}{4D}\Bigr)\le\exp\Bigl(-\frac c{5D}\Bigr)\le1-\frac c{6D}.\]
The last step is \(e^{-x}\le1-x+\frac{x^2}2\le1-\frac56x\) for \(0\le x\le\frac13\). ∎

**Lemma 3 (towers).** Let \(\Lambda\) be a group with a finite symmetric generating set \(S\ni1\). For \(k\ge1\) let \(\pi_k\) be a homomorphism from \(\Lambda\) onto a nontrivial finite group \(H_k\), and \(p_k\) a prime. Put \(N_0=\Lambda\) and \(N_k=\ker\pi_1\cap\dots\cap\ker\pi_k\). Suppose there are \(0<c\le1\) and \(D\ge1\) such that for all \(k\ge1\)

- (i) \(\|T_{H_k}\|_0\le1-c\);
- (ii) \(H_k\) is generated by elements of order \(p_k\), its nontrivial irreducible representations have dimension at least \((p_k-1)/2\), and \(|H_k|\le p_k^D\);
- (iii) \(p_k\ge11\) and \(p_k-1\ge16|\Lambda/N_{k-1}|^2\).

Then \(N_1\supsetneq N_2\supsetneq\cdots\), and \(\|T_{\Lambda/N_k}\|_0\le1-\frac c{6D}\) for all \(k\).

*Proof.* \(K=\pi_k(N_{k-1})\) is normal in \(H_k\), and \(H_k/K\) is a quotient of \(\Lambda/N_{k-1}\). So \(|H_k/K|\le|\Lambda/N_{k-1}|<p_k\), and every element of order \(p_k\) of \(H_k\) lies in \(K\). By (ii), \(K=H_k\). Hence \(\Lambda\to\Lambda/N_{k-1}\times H_k\) is onto: given \((xN_{k-1},h)\), choose \(n\in N_{k-1}\) with \(\pi_k(n)=\pi_k(x)^{-1}h\); then \(xn\) maps to it. The kernel is \(N_k\), so \(\Lambda/N_k\cong\Lambda/N_{k-1}\times H_k\) and \(N_k\ne N_{k-1}\). Lemma 2 with \(G'=\Lambda/N_{k-1}\) and \(H=H_k\) gives \(\|T_{\Lambda/N_k}\|_0\le\max(\|T_{\Lambda/N_{k-1}}\|_0,1-\frac c{6D})\). The claim follows by induction, starting from the trivial group \(\Lambda/N_0\). ∎

**Lemma 4 (many maximal ideals with prime residue field).** Let \(A\subset\mathbf C\) be a subring that is finitely generated as a ring, and \(0\ne f\in A\). Let \(P(A,f)\) be the set of primes \(p\) for which \(A\) has a maximal ideal \(\mathfrak m\) with \(A/\mathfrak m\cong\mathbf F_p\) and \(f\notin\mathfrak m\). Then there is \(b>0\) with \(|P(A,f)\cap[1,X]|\ge bX/\ln X\) for all large \(X\).

*Proof.* Put \(B=A[1/f]\subset\mathbf C\). \(B\otimes\mathbf Q\) is a nonzero finitely generated \(\mathbf Q\)-algebra, so its quotient by a maximal ideal is a number field \(L\) (Nullstellensatz). The image of the finitely generated ring \(B\) in \(L\) lies in \(\mathcal O_L[1/N]\) for some integer \(N\ge1\). Let \(p\nmid N\) be a prime such that \(\mathcal O_L\) has a prime ideal \(\mathfrak p\) of norm \(p\). The composition \(A\subset B\to\mathcal O_L[1/N]\to\mathcal O_L/\mathfrak p=\mathbf F_p\) is a ring homomorphism. It is onto, because 1 generates \(\mathbf F_p\), and it does not kill \(f\), which is a unit of \(B\). Its kernel shows \(p\in P(A,f)\). By Landau's prime ideal theorem \(\mathcal O_L\) has \((1+o(1))X/\ln X\) prime ideals of norm at most \(X\). At most \([L:\mathbf Q]X^{1/2}\) of them have norm \(p^j\) with \(j\ge2\), and at most \([L:\mathbf Q]\) of them lie over the same \(p\). So every \(b<1/[L:\mathbf Q]\) works. ∎

**Lemma 5 (Frobenius).** For a prime \(p\ge5\) every nontrivial representation of \(SL_2(\mathbf F_p)\) has dimension at least \((p-1)/2\).

*Proof.* Let \(\rho\) be nontrivial and \(u=\begin{pmatrix}1&1\\0&1\end{pmatrix}\). The conjugates of the powers of \(u\) generate the group, so \(\rho(u)\ne1\), and \(\rho(u)\) has an eigenvalue \(\zeta\ne1\) with \(\zeta^p=1\). Conjugation by \(\operatorname{diag}(a,a^{-1})\) maps \(u\) to \(u^{a^2}\), so \(\rho(u)\) and \(\rho(u)^{a^2}\) have the same eigenvalues. So all \(\zeta^{a^2}\), \(a\in\mathbf F_p^\times\), are eigenvalues of \(\rho(u)\), and these are \((p-1)/2\) different numbers. ∎

## 3. Proof of (A)

Let \(\Gamma\subset SL_2(\mathbf C)\) be finitely generated and not virtually solvable. Let \(S\ni1\) be a finite symmetric generating set, \(m=|S|\), and \(A\subset\mathbf C\) the ring generated by the entries of the elements of \(S\). Then \(\Gamma\subset SL_2(A)\). For a maximal ideal \(\mathfrak m\) of \(A\) with \(A/\mathfrak m\cong\mathbf F_p\) let \(\pi_{\mathfrak m}:\Gamma\to SL_2(\mathbf F_p)\) be reduction modulo \(\mathfrak m\).

**Claim 1.** There is \(0\ne g_0\in A\) such that \(\pi_{\mathfrak m}(\Gamma)=SL_2(\mathbf F_p)\) whenever \(A/\mathfrak m\cong\mathbf F_p\), \(p\ge5\) and \(g_0\notin\mathfrak m\).

*Proof.* The second derived group \(\Gamma''\) is not contained in \(\{\pm1\}\), since otherwise \(\Gamma\) would be solvable. Choose \(\delta\in\Gamma''\), \(\delta\ne\pm1\). Some \(\gamma\in\Gamma\) has \(\gamma^{120}\ne1\): otherwise \(\Gamma\) would be a complex linear group of finite exponent, hence finite (Burnside), hence virtually solvable. Let \(g_0\) be the product of a nonzero entry of \(\delta-1\), a nonzero entry of \(\delta+1\) and a nonzero entry of \(\gamma^{120}-1\).

Let \(\mathfrak m\) be as in the claim, \(Q=\pi_{\mathfrak m}(\Gamma)\), and \(\bar Q\) the image of \(Q\) in \(PSL_2(\mathbf F_p)\). Since \(\pi_{\mathfrak m}(\delta)\in Q''\) is not \(\pm1\), \(\bar Q''\ne1\). Since \(\pi_{\mathfrak m}(\gamma)^{120}\ne1\), the exponent of \(\bar Q\) does not divide 60. By Dickson's theorem (Huppert, *Endliche Gruppen I*, II.8.27) a proper subgroup of \(PSL_2(\mathbf F_p)\), \(p\ge5\) prime, lies in a Borel subgroup, or is cyclic or dihedral, or is isomorphic to \(A_4\), \(S_4\) or \(A_5\). In the first two cases and for \(A_4\) the second derived group is trivial. \(S_4\) and \(A_5\) have exponents 12 and 30. So \(\bar Q=PSL_2(\mathbf F_p)\), and \(Q\) has index at most 2 in \(SL_2(\mathbf F_p)\). For \(p\ge5\) this group is perfect and has no subgroup of index 2, so \(Q=SL_2(\mathbf F_p)\). ∎

**The gap at good primes.** At the source, the Cayley graph of \(G\) for a symmetric generating set \(\bar S\) joins \(x\) and \(\sigma x\) (\(\sigma\in\bar S\); whether \(1\in\bar S\) plays no role). It is a \(c\)-expander if \(|\partial X|\ge c|X|\) for all \(X\) with \(|X|<|G|/2\), where \(\partial X\) is the set of points at distance 1 from \(X\), so \(\partial X=\bar SX\setminus X\). Let \(\varepsilon(\cdot)\) be the function of Corollary 1.1. Fix \(0<c\le1\) with \(\varepsilon(c)\le\frac12\), and let \(E\) be the set of primes \(p\) for which some Cayley graph of \(SL_2(\mathbf F_p)\) fails to be a \(c\)-expander. Then \(|E\cap[1,X)|\le X^{1/2}\) for all \(X>1\).

**Claim 2.** Put \(c_\ast=c^2/(8m^2)\). If \(p\notin E\), \(H=SL_2(\mathbf F_p)\), \(|H|\ge4(1+c)/c\) and \(\pi:\Gamma\to H\) is onto, then \(\|T_H\|_0\le1-c_\ast\).

*Proof.* Let \(\bar S=\pi(S)\) and \(\emptyset\ne X\subset H\), \(|X|\le|H|/2\). If \(|X|<|H|/2\), then \(|\bar SX\setminus X|\ge c|X|\). If \(|X|=|H|/2\), remove a point \(x\) from \(X\) and apply this to \(X'=X\setminus\{x\}\). Since \(\bar SX'\setminus X'\subset(\bar SX\setminus X)\cup\{x\}\), we get \(|\bar SX\setminus X|\ge c(|X|-1)-1\ge\frac c2|X|\), because \(|X|=|H|/2\ge2(1+c)/c\). Now use Lemma 1 with \(\eta=c/2\). ∎

**Construction.** \(\Gamma\) is infinite and countable. Write \(\Gamma\setminus\{1\}=\{\gamma_1,\gamma_2,\dots\}\) and let \(a_k\in A\) be a nonzero entry of \(\gamma_k-1\). Choose maximal ideals \(\mathfrak m_1,\mathfrak m_2,\dots\) of \(A\) inductively. When \(\mathfrak m_i\) is chosen for \(i<k\), put \(N_{k-1}=\bigcap_{i<k}\ker\pi_{\mathfrak m_i}\) (\(N_0=\Gamma\)), a normal subgroup of finite index. By Lemma 4 the set \(P(A,g_0a_k)\) has at least \(bX/\ln X\) elements up to \(X\) for large \(X\), while \(E\) has at most \(X^{1/2}\) elements below \(X\). So \(P(A,g_0a_k)\setminus E\) is infinite, and there is a maximal ideal \(\mathfrak m_k\) with
\[g_0a_k\notin\mathfrak m_k,\quad A/\mathfrak m_k\cong\mathbf F_{p_k},\quad p_k\notin E,\quad p_k\ge11,\quad|SL_2(\mathbf F_{p_k})|\ge\frac{4(1+c)}c,\quad p_k-1\ge16|\Gamma/N_{k-1}|^2.\]

**Conclusion.** Apply Lemma 3 with \(\Lambda=\Gamma\), \(\pi_k=\pi_{\mathfrak m_k}\), \(H_k=SL_2(\mathbf F_{p_k})\), \(D=3\) and the constant \(c_\ast\). \(\pi_k\) is onto by Claim 1. (i) is Claim 2. (ii): \(SL_2(\mathbf F_p)\) is generated by elementary matrices, which have order \(p\); the dimension bound is Lemma 5; and \(|SL_2(\mathbf F_p)|=p^3-p\). (iii) holds by choice. So \(\Gamma\) has (τ) with respect to \(N_1\supsetneq N_2\supsetneq\cdots\), with \(\kappa=c_\ast/18=c^2/(144m^2)\). Finally \(\gamma_k\notin\ker\pi_{\mathfrak m_k}\supset N_k\), because \(a_k\notin\mathfrak m_k\). So \(\bigcap_kN_k=\{1\}\). **This proves (A).** ∎

## 4. Proof of (B)

Assume Theorem 3.1 of Becker–Breuillard. At the source it says the following, in the present notation. For all \(r,d\ge1\) and \(\delta>0\) there are \(M_0=M_0(d,r)\), \(\varepsilon=\varepsilon(d,r,\delta)>0\) and a set of primes \(B_\delta\) with \(|\{p\in B_\delta:p<X\}|\le X^\delta\) for \(X\gg_\delta1\), such that: if \(\mathbf G\) is a semisimple Chevalley \(\mathbf Z\)-scheme of \(GL_d\), \(q=p^s\) with \(s\le r\), \(p\notin B_\delta\), and \(G\le\mathbf G(\mathbf F_q)\) is an \(M_0\)-dense subgroup, then \(|XY|\ge(1+\varepsilon)|Y|\) for all \(X,Y\subset G\) with \(|Y|\le|G|/2\) and \(X\ni1\) generating \(G\). Here \(M_0\)-dense means: not contained in a proper closed subvariety of degree at most \(M_0\) of the algebraic group.

Let \(\Gamma\subset GL_n(\mathbf C)\) be finitely generated with semisimple Zariski closure \(\mathcal G\). I only use that the identity component \(\mathcal G^\circ\) is semisimple; \(\mathcal G\) may be disconnected.

**Step 0 (finite groups).** If \(\mathcal G^\circ=1\), then \(\Gamma\) is finite. Take \(N_k=\{1\}\) for all \(k\); the definition of "nested" only asks for "contains". If \(\|T_\Gamma f\|=\|f\|\), then by strict convexity all functions \(f(s^{-1}\,\cdot)\), \(s\in S\), are equal, and equal to \(f\) since \(1\in S\), so \(f\) is constant. Hence \(\|T_\Gamma\|_0<1\). From now on \(\mathcal G^\circ\ne1\), and the sequence below will be strictly decreasing.

**Step 1 (simply connected cover).** Let \(\psi\) be the simply connected cover of \(\mathcal G^\circ\), a central isogeny with finite kernel \(Z\). By the classification of split semisimple groups (Chevalley; SGA 3, Exp. XXV) its source is \(\mathbf G_{\mathbf C}\) for a Chevalley group scheme \(\mathbf G=\prod_j\mathbf G_j\) over \(\mathbf Z\) (a finite product), where the \(\mathbf G_j\) are simply connected with irreducible root systems. Fix closed embeddings \(\mathbf G_j\subset SL_{d_j,\mathbf Z}\) (they exist: \(\mathbf G_j\) is affine, flat and of finite type over \(\mathbf Z\), SGA 3, Exp. VI_B, §13, and has no nontrivial characters) and the block-diagonal embedding \(\mathbf G\subset SL_{d,\mathbf Z}\), \(d=\sum d_j\). The coordinate ring of \(\mathbf G\) is then generated by the matrix coordinates \(x_{ab}\). Let \(f_1,\dots,f_s\in\mathbf Z[X_{ab}]\) generate the ideal of \(\mathbf G\), with degrees at most \(D_1\).

\(\Gamma_0=\Gamma\cap\mathcal G^\circ\) is normal of finite index in \(\Gamma\), so it is finitely generated, and it is Zariski dense in \(\mathcal G^\circ\) (its closure has finite index in \(\mathcal G\)). \(\tilde\Gamma=\psi^{-1}(\Gamma_0)\subset\mathbf G(\mathbf C)\) is an extension of \(\Gamma_0\) by the finite group \(Z\), so it is finitely generated. It is Zariski dense in \(\mathbf G_{\mathbf C}\), because its closure maps onto \(\mathcal G^\circ\), so it has full dimension in the connected group \(\mathbf G_{\mathbf C}\).

Since \(\mathbf G_{\mathbf C}\) is simply connected, for \(\gamma\in\Gamma\) the automorphism \(\operatorname{Int}(\gamma)\) of \(\mathcal G^\circ\) lifts uniquely to an automorphism \(\alpha_\gamma\) of \(\mathbf G_{\mathbf C}\), i.e. \(\psi\circ\alpha_\gamma=\operatorname{Int}(\gamma)\circ\psi\). By uniqueness \(\alpha_{\gamma\gamma'}=\alpha_\gamma\alpha_{\gamma'}\), and clearly \(\alpha_\gamma(\tilde\Gamma)=\tilde\Gamma\).

By Mal'cev, \(\tilde\Gamma\) is residually finite, so it has a subgroup of some finite index \(b\) that meets \(Z\) only in 1. Let \(\Lambda\) be the intersection of all subgroups of \(\tilde\Gamma\) of index at most \(b\). There are finitely many of them, so \(\Lambda\) is a characteristic subgroup of finite index with \(\Lambda\cap Z=1\). Consequently:

- \(\psi\) maps \(\Lambda\) isomorphically onto a finite-index subgroup \(\psi(\Lambda)\) of \(\Gamma\);
- \(\alpha_\gamma(\Lambda)=\Lambda\), so \(\psi(\Lambda)\) is normal in \(\Gamma\), and conjugation by \(\gamma\) on \(\psi(\Lambda)\) corresponds to \(\alpha_\gamma\) on \(\Lambda\);
- \(\Lambda\) is Zariski dense in \(\mathbf G_{\mathbf C}\), since it has finite index in \(\tilde\Gamma\) and \(\mathbf G_{\mathbf C}\) is connected.

**Step 2 (the ring \(A\), and normality in \(\Gamma\)).** Let \(S_\Lambda\ni1\) and \(\Sigma\) be finite symmetric generating sets of \(\Lambda\) and \(\Gamma\). For \(\gamma\in\Sigma\) choose polynomials \(P_{\gamma,ab}\) over \(\mathbf C\) such that \(\alpha_\gamma(x)_{ab}=P_{\gamma,ab}(x)\) on \(\mathbf G(\mathbf C)\). Let \(A\subset\mathbf C\) be the ring generated by the entries of the elements of \(S_\Lambda\) and the coefficients of all these polynomials. It is a finitely generated ring and \(\Lambda\subset\mathbf G(A)\). For a maximal ideal \(\mathfrak m\) with \(A/\mathfrak m\cong\mathbf F_p\) let \(\theta_{\mathfrak m}:\Lambda\to\mathbf G(\mathbf F_p)\) be reduction.

*\(\psi(\ker\theta_{\mathfrak m})\) is normal in \(\Gamma\).* If \(x\in\ker\theta_{\mathfrak m}\) and \(\gamma\in\Sigma\), then \(\alpha_\gamma(x)_{ab}=P_{\gamma,ab}(x)\equiv P_{\gamma,ab}(1)=\delta_{ab}\) modulo \(\mathfrak m\), since \(\alpha_\gamma(1)=1\). So \(\alpha_\gamma(\ker\theta_{\mathfrak m})\subset\ker\theta_{\mathfrak m}\) for all \(\gamma\in\Sigma=\Sigma^{-1}\), hence equality for all \(\gamma\in\Gamma\).

**Step 3 (the finite groups \(\mathbf G(\mathbf F_p)\), \(p\ge5\)).** Let \(D_0=\dim\mathbf G_{\mathbf C}\).

- (3.1) *\(\mathbf G(\mathbf F_p)\) is generated by its root subgroups \(U_\alpha(\mathbf F_p)\cong\mathbf F_p\), hence by elements of order \(p\).* For every root \(\alpha\) there is a homomorphism \(\varphi_\alpha:SL_2\to\mathbf G\) over \(\mathbf Z\) that maps the upper and lower unipotent subgroups isomorphically onto \(U_\alpha\) and \(U_{-\alpha}\). By the Bruhat decomposition \(\mathbf G(\mathbf F_p)\) is generated by the \(U_\alpha(\mathbf F_p)\) and \(T(\mathbf F_p)\), where \(T\) is the split maximal torus. As \(\mathbf G\) is simply connected, the simple coroots are a basis of the cocharacter lattice. So \(T(\mathbf F_p)\) is generated by the elements \(\varphi_\alpha(\operatorname{diag}(t,t^{-1}))\), \(\alpha\) simple, \(t\in\mathbf F_p^\times\), which lie in \(\varphi_\alpha(SL_2(\mathbf F_p))=\langle U_\alpha(\mathbf F_p),U_{-\alpha}(\mathbf F_p)\rangle\). (Steinberg, *Lectures on Chevalley groups*.)
- (3.2) *Every nontrivial representation \(\sigma\) of \(\mathbf G(\mathbf F_p)\) has dimension at least \((p-1)/2\).* By (3.1) \(\sigma\) is nontrivial on some \(U_\alpha(\mathbf F_p)\). So \(\sigma\circ\varphi_\alpha\) is a nontrivial representation of \(SL_2(\mathbf F_p)\), and Lemma 5 applies.
- (3.3) *\((p-1)^{D_0}\le|\mathbf G(\mathbf F_p)|\le p^{d^2}\).* The upper bound is trivial. The big cell \(U^-TU\) has at least \((p-1)^{D_0}\) points over \(\mathbf F_p\).

**Step 4 (reduction is onto).**

**Proposition 6.** There are \(0\ne g_0\in A\) and \(p_0\) such that \(\theta_{\mathfrak m}(\Lambda)=\mathbf G(\mathbf F_p)\) whenever \(A/\mathfrak m\cong\mathbf F_p\), \(p\ge p_0\) and \(g_0\notin\mathfrak m\).

*Choice of \(g_0\).* Let \(\mathfrak g_j\) be the Lie algebra of \(\mathbf G_j\). It is a free \(\mathbf Z\)-module of rank \(n_j=\dim\mathbf G_j\) and commutes with base change, because \(\mathbf G_j\) is smooth. Let \(\operatorname{Ad}_j:\mathbf G\to GL(\mathfrak g_j)\) be the adjoint representation through the \(j\)-th factor, a homomorphism over \(\mathbf Z\). The \(\mathbf G(\mathbf C)\)-modules \(\mathfrak g_j\otimes\mathbf C\) are irreducible, because these Lie algebras are simple, and pairwise non-isomorphic, because \(\mathbf G_j\) acts nontrivially only on \(\mathfrak g_j\). Since \(\Lambda\) is Zariski dense, the same holds for them as \(\Lambda\)-modules. By Burnside's density theorem the elements \((\operatorname{Ad}_j(\lambda))_j\), \(\lambda\in\Lambda\), span \(\prod_j\operatorname{End}(\mathfrak g_j\otimes\mathbf C)\). Choose \(\lambda_1,\dots,\lambda_\nu\in\Lambda\), \(\nu=\sum n_j^2\), that give a basis, and let \(g_1\in A\) be the determinant of the \(\nu\times\nu\) matrix of their coordinates with respect to \(\mathbf Z\)-bases of the \(\mathfrak g_j\). So \(g_1\ne0\).

By Jordan's theorem there is \(J\) such that for all \(d'\le d\) every finite subgroup of \(GL_{d'}(\mathbf C)\) has an abelian normal subgroup of index at most \(J\). Put \(e=J!\) and let \(\operatorname{pr}_j:\mathbf G\to\mathbf G_j\) be the projection. For every \(j\) there are \(u_j,v_j\in\Lambda\) with \(w_j=[\operatorname{pr}_j(u_j)^e,\operatorname{pr}_j(v_j)^e]\ne1\). Otherwise \([x^e,y^e]=1\) for all \(x,y\in\mathbf G_j(\mathbf C)\), because \(\operatorname{pr}_j(\Lambda)\times\operatorname{pr}_j(\Lambda)\) is Zariski dense in \(\mathbf G_j\times\mathbf G_j\). Every element of a maximal torus is an \(e\)-th power in this torus, so any two maximal tori would centralize each other, and since a maximal torus is its own centralizer they would be equal. The only maximal torus would then be normal, hence central in the connected group \(\mathbf G_j\), which is impossible in a nontrivial semisimple group. Let \(g_{2,j}\in A\) be a nonzero entry of \(w_j-1\) and put \(g_0=g_1\prod_jg_{2,j}\).

*Nori's theorem.* Let \(p\ge d\). If \(x\in GL_d(\mathbf F_p)\) and \(x^p=1\), then \((x-1)^p=0\), so \((x-1)^d=0\), and \(\log x=\sum_{i=1}^{d-1}(-1)^{i-1}(x-1)^i/i\) is nilpotent. The formula \(x(t)=\exp(t\log x)=\sum_{i<d}t^i(\log x)^i/i!\) defines a homomorphism \(\mathbf G_a\to GL_d\) over \(\mathbf F_p\). It has degree at most \(d-1\) in \(t\), derivative \(\log x\) at \(t=0\), and \(x(k)=x^k\) for integers \(k\). For \(H\le GL_d(\mathbf F_p)\) let \(\hat H\) be the algebraic subgroup of \(GL_{d,\mathbf F_p}\) generated by the one-parameter groups \(x(t)\) for all \(x\in H\) with \(x^p=1\); it is closed and connected. Theorem B of M. V. Nori, *On subgroups of \(GL_n(\mathbf F_p)\)*, Invent. Math. 88 (1987), 257–275, says: there is \(c(d)\) such that for \(p>c(d)\) and all \(H\), the elements of order \(p\) of \(H\) and the elements of order \(p\) of \(\hat H(\mathbf F_p)\) generate the same group.

*Proof of Proposition 6.* Let \(p_0\) be larger than \(5\), \(d\), \(c(d)\) and \(D_1(d-1)\). Let \(\mathfrak m\) be as in the proposition and \(H=\theta_{\mathfrak m}(\Lambda)\).

(a) *\(\hat H\subset\mathbf G_{\mathbf F_p}\).* Let \(x\in H\), \(x^p=1\). Each \(f_i(x(t))\) is a polynomial in \(t\) of degree at most \(D_1(d-1)<p\) with the \(p\) zeros \(t=0,1,\dots,p-1\), because \(x(k)=x^k\in\mathbf G(\mathbf F_p)\). So it vanishes identically.

(b) *The Lie algebra \(W\) of \(\hat H\).* By (a), \(W\subset\operatorname{Lie}(\mathbf G_{\mathbf F_p})=\bigoplus_j\mathfrak g_j\otimes\mathbf F_p\). \(H\) normalizes \(\hat H\), because \(hx(t)h^{-1}=(hxh^{-1})(t)\), so \(W\) is stable under \(\operatorname{Ad}(H)\). The reduction of \(\operatorname{Ad}_j(\lambda_i)\) is \(\operatorname{Ad}_j(\theta_{\mathfrak m}(\lambda_i))\), and \(g_1\notin\mathfrak m\). So the elements \((\operatorname{Ad}_j(h))_j\), \(h\in H\), span \(\prod_j\operatorname{End}(\mathfrak g_j\otimes\mathbf F_p)\). Hence \(W=\bigoplus_{j\in I}\mathfrak g_j\otimes\mathbf F_p\) for some set \(I\) of indices.

(c) *\(I\) contains every \(j\).* Suppose \(j\notin I\). First, \(\operatorname{pr}_j(H)\) has order prime to \(p\). Otherwise there is \(h\in H\) such that the order of \(\operatorname{pr}_j(h)\) is divisible by \(p\). Let \(b\) be the prime-to-\(p\) part of the order of \(h\), and \(x=h^b\). Then \(x\) has \(p\)-power order, so it is unipotent and \(x^p=1\) (as \(p\ge d\)), and \(\operatorname{pr}_j(x)\ne1\). Now \(\log x\in W\). The embedding of \(\mathbf G\) is block-diagonal, so the \(j\)-th block of \(\log x\) is \(\log\operatorname{pr}_j(x)\), and it is 0 because \(j\notin I\). So \(\operatorname{pr}_j(x)=\exp(0)=1\), a contradiction.

So \(\operatorname{pr}_j(H)\subset GL_{d_j}(\mathbf F_p)\) has order prime to \(p\). Such a group lifts isomorphically to a finite subgroup of \(GL_{d_j}(\mathbf Z_p)\) (Serre, *Linear Representations of Finite Groups*, §15.5), so it is isomorphic to a finite subgroup of \(GL_{d_j}(\mathbf C)\). It therefore has an abelian normal subgroup of index at most \(J\), which contains all \(e\)-th powers. Hence \([x^e,y^e]=1\) for all \(x,y\in\operatorname{pr}_j(H)\). But the reduction of \(w_j\) modulo \(\mathfrak m\) is not 1, because \(g_{2,j}\notin\mathfrak m\). Contradiction.

(d) *End.* By (b) and (c), \(\dim\hat H=\dim W=\dim\mathbf G_{\mathbf F_p}\). Since \(\mathbf G_{\mathbf F_p}\) is connected, \(\hat H=\mathbf G_{\mathbf F_p}\). By Nori's theorem \(H\) contains all elements of order \(p\) of \(\mathbf G(\mathbf F_p)\), and by (3.1) \(H=\mathbf G(\mathbf F_p)\). ∎

**Step 5 (the gap; the only use of the unrefereed theorem).** Apply Theorem 3.1 with \(r=1\), the \(d\) of Step 1 and \(\delta=\frac12\). It gives \(M_0\), \(\varepsilon\), which we may take \(\le1\), and \(B=B_{1/2}\).

*\(\mathbf G(\mathbf F_p)\) is \(M_0\)-dense for all \(p\ge p_1\), with \(p_1\) depending only on \(M_0\) and \(D_0\).* First, for a closed \(V\subset\mathbf A^n\) over \(\bar{\mathbf F}_p\), with \(\deg V\) the sum of the degrees of its components, \(|V\cap\mathbf F_p^n|\le\deg(V)\,p^{\dim V}\). This follows by induction on \(\dim V\), dimension 0 being clear. We may assume \(V\) irreducible of positive dimension. Choose a coordinate \(x_i\) that is not constant on \(V\). By Bezout each section \(V\cap\{x_i=c\}\), \(c\in\mathbf F_p\), has degree at most \(\deg V\), and it has smaller dimension. Now let \(V\) be a proper closed subvariety of \(\mathbf G_{\bar{\mathbf F}_p}\) of degree at most \(M_0\). Its dimension is at most \(D_0-1\), so by (3.3)
\[|V\cap\mathbf G(\mathbf F_p)|\le M_0p^{D_0-1}<(p-1)^{D_0}\le|\mathbf G(\mathbf F_p)|\qquad\text{for }p\ge p_1.\]
(If degree is measured by the degree of defining equations instead, \(M_0\) is multiplied by \(\deg\mathbf G_{\bar{\mathbf F}_p}\), which is bounded independently of \(p\) by Bezout.)

So if \(p\ge p_1\), \(p\notin B\), and \(\theta_{\mathfrak m}:\Lambda\to\mathbf G(\mathbf F_p)\) is onto, then the theorem with \(X=\theta_{\mathfrak m}(S_\Lambda)\) and Lemma 1 with \(\eta=\varepsilon\) give
\[\|T_{\mathbf G(\mathbf F_p)}\|_0\le1-c_\ast,\qquad c_\ast=\frac{\varepsilon^2}{2|S_\Lambda|^2}.\]

**Step 6 (the tower in \(\Lambda\)).** Write \(\Lambda\setminus\{1\}=\{y_1,y_2,\dots\}\) and let \(a_k\in A\) be a nonzero entry of \(y_k-1\). As in Section 3, Lemma 4 and the bound \(|B\cap[1,X)|\le X^{1/2}\) for large \(X\) allow us to choose inductively maximal ideals \(\mathfrak m_k\) with
\[g_0a_k\notin\mathfrak m_k,\quad A/\mathfrak m_k\cong\mathbf F_{p_k},\quad p_k\notin B,\quad p_k\ge\max(11,p_0,p_1),\quad p_k-1\ge16|\Lambda/N_{k-1}|^2,\]
where \(N_k=\bigcap_{i\le k}\ker\theta_{\mathfrak m_i}\) and \(N_0=\Lambda\). Lemma 3 with \(\pi_k=\theta_{\mathfrak m_k}\), \(H_k=\mathbf G(\mathbf F_{p_k})\), \(D=d^2\) and the constant \(c_\ast\) applies, by Proposition 6, Step 5 and Step 3. So \(N_1\supsetneq N_2\supsetneq\cdots\) and
\[\|T_{\Lambda/N_k}\|_0\le1-\kappa_\Lambda\quad\text{for all }k,\qquad\kappa_\Lambda=\frac{c_\ast}{6d^2}.\]
As \(a_k\notin\mathfrak m_k\), \(y_k\notin N_k\), so \(\bigcap_kN_k=\{1\}\). By Step 2 the groups \(\psi(N_k)\) are normal in \(\Gamma\). They have finite index and intersect in \(\{1\}\), because \(\psi\) is injective on \(\Lambda\).

**Step 7 (from \(\Lambda\) to \(\Gamma\)).** Identify \(\Lambda\) with \(\psi(\Lambda)\). Let \(R\ni1\) be a set of representatives of \(\Gamma/\Lambda\) and \(S_\Gamma\) a finite symmetric generating set of \(\Gamma\) that contains \(S_\Lambda\cup R\). Write \((sf)(x)=f(s^{-1}x)\). Let \(f\in l^2_0(\Gamma/N_k)\), \(\|f\|=1\), and \(\eta=\max_{s\in S_\Gamma}\|sf-f\|\).

Write \(f=f_0+f_1\), where \(f_0\) is the orthogonal projection of \(f\) to the \(\Lambda\)-invariant functions. Since \(\Lambda\) is normal, this projection commutes with \(\Gamma\), so \(\|sf_i-f_i\|\le\eta\) for \(s\in S_\Gamma\), \(i=0,1\).

- *\(f_1\).* As a \(\Lambda\)-representation \(l^2(\Gamma/N_k)\) is a direct sum of \(|R|\) copies of \(l^2(\Lambda/N_k)\), via the bijections \(\Lambda/N_k\to\Lambda r/N_k\), \(\lambda N_k\mapsto\lambda rN_k\) (well defined because \(N_k\) is normal in \(\Gamma\)). \(f_1\) lies in the sum of the copies of \(l^2_0(\Lambda/N_k)\). So the average \(Tf_1\) of the \(sf_1\), \(s\in S_\Lambda\), satisfies \(\|Tf_1\|\le(1-\kappa_\Lambda)\|f_1\|\), and \(\kappa_\Lambda\|f_1\|\le\|f_1-Tf_1\|\le\eta\).
- *\(f_0\).* \(f_0\) is a function on \(\Gamma/\Lambda\) with mean zero, so \(\sum_{r\in R}rf_0=0\), and \(\|f_0\|=\bigl\|f_0-\frac1{|R|}\sum_rrf_0\bigr\|\le\eta\).

Hence \(1\le\|f_0\|+\|f_1\|\le\eta(1+1/\kappa_\Lambda)\le2\eta/\kappa_\Lambda\), i.e. \(\eta\ge\kappa_\Lambda/2\). Choose \(s\in S_\Gamma\) with \(\|sf-f\|=\eta\); then \(s\ne1\). From \(\|f+sf\|^2=4-\|f-sf\|^2\) we get \(\|f+sf\|\le2-\eta^2/4\). Since \(1\) and \(s\) are two different elements of \(S_\Gamma\),
\[\|T_{\Gamma/N_k}f\|\le\frac{(|S_\Gamma|-2)+\|f+sf\|}{|S_\Gamma|}\le1-\frac{\eta^2}{4|S_\Gamma|}\le1-\frac{\kappa_\Lambda^2}{16|S_\Gamma|}.\]
This bound does not depend on \(k\) or \(f\). So \(\Gamma\) has (τ) with respect to the nested co-final sequence \((N_k)\). **This proves (B)**, assuming Theorem 3.1. ∎

**Remark.** Of Theorem 3.1 only this is used: for primes \(p\) outside a set of relative density zero in the primes, the full groups \(\mathbf G(\mathbf F_p)\) of a fixed simply connected Chevalley group are uniformly expanding for all generating sets.

## 5. Numerical checks

These are sanity checks. The proof does not use them. Test group: \(\Gamma=\langle a,b_t\rangle\) with \(a=\begin{pmatrix}1&1\\0&1\end{pmatrix}\), \(b_t=\begin{pmatrix}1&0\\t&1\end{pmatrix}\), \(t\) transcendental, \(S=\{1,a^{\pm1},b_t^{\pm1}\}\), specialized by \(t\mapsto u\in\mathbf F_p^\times\). Norms were computed by Lanczos iteration on the whole finite group.

**5.1.** Largest value of \(\|T\|_0\) on \(SL_2(\mathbf F_p)\) over all \(u\ne0\):

| p | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| norm | .8472 | .8828 | .9236 | .9350 | .9445 | .9509 | .9587 | .9636 | .9545 | .9658 | .9638 | .9668 | .9639 | .9651 |

**5.2.** Inequalities (1) and (2) for \(G=SL_2(\mathbf F_{p_1})\times SL_2(\mathbf F_{p_2})\), \(t\mapsto(u_1,u_2)\), with \(V\) as in Lemma 2:

| \(p_1,u_1\) | \(p_2,u_2\) | norm on \(l^2_0(G')\) | norm on \(l^2_0(H)\) | norm on \(V\) |
|---|---|---|---|---|
| 5, 1 | 7, 3 | .8472 | .8236 | .9133 |
| 5, 2 | 7, 2 | .8000 | .8472 | .9470 |
| 5, 1 | 13, 5 | .8472 | .8657 | .9239 |
| 7, 2 | 11, 7 | .8472 | .8548 | .9181 |
| 5, 1 | 29, 3 | .8472 | .9088 | .9208 |

In all five cases \(\frac{p_2-1}2\lambda^{2\ell}\le\operatorname{tr}T_G^{2\ell}\le|G'|\operatorname{tr}T_H^{2\ell}\), with \(\lambda\) the norm on \(V\), was confirmed for every \(\ell\) from 1 to \(\ell_0+10\), where \(\ell_0=\lceil\ln|H|/(2c)\rceil\), and \(\operatorname{tr}T_H^{2\ell_0}\le1.03\). These primes are too small for condition (c), so Lemma 2 claims nothing here. The table shows that the norm on \(V\) can be larger than both factor norms, so the lemma is not vacuous.

**5.3.** Lemma 2 inside its range. For \(G'=\mathbf Z/2\) (\(a\mapsto1\), \(b\mapsto1\) or \(0\)) and \(p=67,71,73,79,83\) (12 runs) the norm on \(V\) lies between .9016 and .9672, and the bound \(1-c/18\) between .9940 and .9982. For \(G'=\mathbf Z/3\) and \(p=149\) (2 runs, 3.3 million group elements) the norm on \(V\) is .9361 and .9256, against bounds .9964 and .9959.

**5.4.** A semisimple but not simple example for Proposition 6: \(\Lambda=\langle(a,a),(b_t,b_{t+1})\rangle\subset SL_2\times SL_2\). For \(p=5,7,11\) and all \(u\ne0,-1\) the image is all of \(SL_2(\mathbf F_p)^2\), and the largest value of \(\|T\|_0\) is .9583, .9276, .9236 respectively.

## 6. Referee pass

Points I attacked, and what came of it.

1. *The case \(|X|=|G|/2\).* The source tests only \(|X|<|G|/2\), while Cheeger's inequality needs \(|X|\le|G|/2\). Repaired in Claim 2, at the cost of a factor 2.
2. *Collapsing generators and eigenvalues near \(-1\).* Different elements of \(S\) may coincide modulo \(N\). So I use families with repetitions, and \(1\in S\) keeps the spectrum above \(-1+2/m\).
3. *Uniformity in \(k\).* The bound on \(V\) in Lemma 2 does not involve the gap of \(G'\), so nothing is lost from one step to the next.
4. *Surjectivity onto the product* is not assumed. Lemma 3 proves it from \(p_k>|\Lambda/N_{k-1}|\).
5. *Enough good primes.* Lemma 4 gives a positive proportion of all primes, and at most \(X^{1/2}\) primes below \(X\) are bad. The ring \(A\), the constants and the set of bad primes are fixed before the \(\mathfrak m_k\) are chosen.
6. *Normality in \(\Gamma\), not only in \(\Lambda\).* If \(\mathcal G\) is disconnected, conjugation by \(\Gamma\) can permute the factors of \(\mathbf G\) or act by outer automorphisms. This is why the coefficients of the \(\alpha_\gamma\) are put into \(A\) in Step 2.
7. *The kernel of the simply connected cover.* It is removed by \(\Lambda\cap Z=1\).
8. *A step that was replaced.* My first version of Step 4 applied Theorem 3.1 to the image of \(\Gamma\) itself and needed a long argument that this image is \(M_0\)-dense. Proposition 6 is shorter and gives the full group \(\mathbf G(\mathbf F_p)\).
9. *Small primes.* Nori's theorem, \(M_0\)-density and "for \(X\) large" in (3.1) of the source exclude only finitely many primes or small \(X\). This is harmless, because \(p_k\) may be taken as large as we like.
10. *Finite \(\Gamma\) in (B).* The statement holds with the given definition of "nested" (Step 0). It would fail for a trivial reason if strict inclusions were required.
11. *What is conditional.* (A) uses only published results. (B) depends on Theorem 3.1 of arXiv:2608.00755v1. I read its statement at the source and did not check its proof.

## 7. Verdicts

**(A): RECONSTRUCTED.** The statement is true. Complete proof in Section 3, from Corollary 1.1 of Breuillard–Gamburd.

**(B): RECONSTRUCTED.** The implication is true. Complete proof in Section 4, conditional on Theorem 3.1 of Becker–Breuillard, exactly as the statement allows.