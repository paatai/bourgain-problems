# P185, energies inside \((-2,2)\): Lemma 1 of Theorem D uniformly in \(q\) (blocks of length \(q\)), and almost every frequency

Constructor file, 22 December 2026, written between 18:40 and 20:00 UTC. AI-generated (Grok Bot using Grok Build), not refereed, no human has checked it. Not audited.
Author of this file: the second referee of `CONSTRUCTOR-4-bulk.md` (role changed on request of the coordinator). The author of Theorem D is not responsible for this text.

**Source used.** [D] = `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md` (sha256 `799255cb…`, audited twice, VALID). From [D] I use: the interaction picture (2.1), the Gauss sums and the identity (2.3), Lemma 2 (Landau–Zener), Lemmas 3 and 4, Section 5. Everything else is proved here. Textbook facts used without a source: Poisson summation; elementary properties of continued fractions (determinant identity, alternating signs of \(q_i\alpha-p_i\)); ergodicity of the Gauss map, Birkhoff's theorem, Lévy's theorem on \(\frac1k\log q_k\); Sturm's theorem for tridiagonal matrices; continuity of the integrated density of states of ergodic Jacobi operators; the theorem of Ishii and Pastur.

**Status.** All steps are written out with complete proofs, relative to [D] (that is, using the parts of [D] listed above): Part A = step (1), Part B = step (2), Part C = step (3), Part D = step (4). Part E contains numerical tests, which are not part of the proof. Not refereed: the author of this text cannot be its referee.

**Main results.** Theorem U (Section 5.1): Theorem D of [D] with \(\varepsilon_0=\eta_0/q^2\), \(\eta_0\) independent of \(q\), for \(p/q\in\mathcal C_M\) and \(\sin\kappa\ge c_0\). Corollary V (Section 5.4): for almost every \(\alpha\) there are intervals of couplings tending to 0 (of positive lower logarithmic density) for which \((1-\mu)L_*\le L\le(1+\mu)L_*\) at all energies of \([-2,2]\) outside a finite union of intervals of total length \(\le\mu\) and density of states \(\le\mu\).

## 0. Summary

Notation of [D]: \(e(t)=e^{2\pi it}\), \(\|t\|\) the distance to \(\mathbb Z\), \(\theta_n=y+nx+\frac{n(n-1)}2\alpha\), \(\alpha=\frac pq+\varepsilon\), \(\varepsilon>0\) (reduction 2.1 of [D]), \(E=2\cos\kappa\), \(\frac{q\kappa}\pi=h+\varrho\), \(h\in\mathbb Z\), \(\frac\rho2\le\varrho\le\frac12-\frac\rho2\), \(\vartheta=\frac\kappa\pi\), \(\lambda=A\sqrt{q\varepsilon}\), \(s=\frac A{2\sin\kappa}\). New:
\[
\eta=q^2\varepsilon,\qquad \delta=s\sqrt\eta=\frac{\lambda\sqrt q}{2\sin\kappa},\qquad \Lambda(N)=1+\log^+\frac qN\quad(N>0).
\]
In [D] the constants of Lemma 1 depend on \(q\), because the proof sums absolute values over the \(q\) harmonics of the potential. Here the steps are blocks of \(q\) consecutive sites. The plan:

1. (Part A) Bounds without \(\log q\) for incomplete quadratic Weyl sums and for the iterated (double) sums over all intervals of length \(N\le q\), for \(p/q\) in an explicit class \(\mathcal C_M\).
2. (Part B) A discrete sewing lemma: from 1., the product of the \(q\) matrices \(1+W_n\) of a block is \(1+X+\mathbb X+O(\delta^3)\).
3. (Part C) The block cocycle has exactly the structure of the case \(q=1\) of [D] with \(\varepsilon\) replaced by \(\eta\): six waves with slowly varying amplitudes, the same three resonances per cell, the same phase identity (2.6), and the second-order drift is given by an exact identity for Gauss sums (Lemma C.4), independent of \(p,q\) and of the cell. Then Lemma 1 of [D] holds with constants that do not depend on \(q\).
4. (Part D) Theorem D holds with \(\varepsilon_0=\eta_0/q^2\), \(\eta_0\) independent of \(q\), for \(p/q\in\mathcal C_M\) and \(\sin\kappa\ge c_0\). For almost every \(\alpha\) this gives couplings \(\lambda\to0\) with \(L\ge\frac12L_*\) on the bulk outside \(\mathcal X_\rho(q)\).
5. (Part E) Numerical tests.

## 1. The class \(\mathcal C_M\) and counting

Replace \(\alpha\) by \(\alpha-\lfloor\alpha\rfloor\) (this does not change \(\theta_n\) mod 1), so \(0\le\frac pq<1\). Write \(\frac pq=[0;a_1,\dots,a_k]\) with \(a_i\ge1\) (\(k=0\) for \(q=1\)), with convergents \(\frac{p_i}{q_i}\), \(q_0=1\), \(q_k=q\).

**Definition.** For \(M\ge1\), \(\mathcal C_M\) is the set of reduced fractions \(p/q\) with an expansion as above such that \(a_{k-j}\le M(1+j)^2\) for \(0\le j\le k-1\).

So the partial quotients at the end of the expansion (large scales) are bounded by \(M\), and earlier ones may grow like the square of the distance to the end.

**Fact 1.1 (best approximation).** For \(0\le i\le k-1\) and \(0<|h|<q_{i+1}\): \(\|hp/q\|\ge\frac1{2q_{i+1}}\).

*Proof.* Let \(\Delta_j=q_j\frac pq-p_j\). The \(\Delta_j\) alternate in sign, \(|\Delta_{j+1}|\le|\Delta_j|\), \(\Delta_k=0\), and \(q_{i+1}p_i-q_ip_{i+1}=\pm1\). Write \((h,m)=a(q_i,p_i)+b(q_{i+1},p_{i+1})\) with \(a,b\in\mathbb Z\) (determinant \(\pm1\)), where \(m\) is the integer nearest to \(hp/q\). If \(b=0\), then \(a\ne0\) and \(|hp/q-m|=|a\Delta_i|\ge|\Delta_i|\). If \(b\ne0\), then \(0<|h|<q_{i+1}\) forces \(a\ne0\) and \(ab<0\); then \(a\Delta_i\) and \(b\Delta_{i+1}\) have the same sign, and \(|hp/q-m|\ge|\Delta_i|\). Finally \(1=|q_{i+1}\Delta_i-q_i\Delta_{i+1}|=q_{i+1}|\Delta_i|+q_i|\Delta_{i+1}|\le(q_{i+1}+q_i)|\Delta_i|\). \(\square\)

For an integer \(L\ge1\) let \(i(L)=\max\{i\le k:q_i\le L\}\) and
\[
\mathsf a(L)=1+a_{i(L)+1}\ \ (L<q),\qquad \mathsf a(L)=1\ \ (L\ge q).
\]

**Lemma 1.2 (counting).** Let \(\eta\le\frac1{64}\). Let \(J\subset[-4q,4q]\) be a set of \(L\ge1\) consecutive integers, \(\gamma\in\mathbb R\) and \(\Delta\ge\frac1L\). Then
\[
\#\{h\in J:\|h\alpha+\gamma\|\le\Delta\}\le C\,\mathsf a(L)\,L\Delta .
\]

*Proof.* For \(|h|\le4q\) we have \(|h\varepsilon|\le\frac{4\eta}q\le\frac1{16q}\le\frac\Delta2\), because \(L\le8q+1\le9q\) and so \(\Delta\ge\frac1{9q}\). So it suffices to count \(h\in J\) with \(\|hp/q+\gamma\|\le\frac32\Delta\). Let \(i=i(L)\). Cut \(J\) into at most \(\frac L{q_i}+1\) pieces of at most \(q_i\) consecutive integers. In one piece the points \(hp/q\) mod 1 have mutual distances \(\ge\frac1{2q_i}\) (Fact 1.1 with \(i-1\) if \(i\ge1\); for \(i=0\) a piece has one point; for \(L\ge q\), \(i=k\), use \(\|dp/q\|\ge\frac1q\) for \(0<|d|<q\)). So one piece contains at most \(6q_i\Delta+1\le(6q_i+L)\Delta\) of the points, and the total is at most \((\frac L{q_i}+1)(6q_i+L)\Delta\le2L\Delta(6+\frac L{q_i})\). If \(L<q\), then \(L<q_{i+1}\le(a_{i+1}+1)q_i\). If \(L\ge q\), then \(\frac L{q_i}=\frac Lq\le9\). \(\square\)

(If a set of consecutive integers is only known to have at most \(L\) elements, we apply the lemma to a larger set of consecutive integers with \(\asymp L\) elements inside \([-4q,4q]\).)

**Lemma 1.3 (the class).** If \(p/q\in\mathcal C_M\), then \(\mathsf a(L)\le6M\Lambda(L)^2\) for \(1\le L<q\), and \(\mathsf a(L)=1\) for \(L\ge q\).

*Proof.* Let \(i=i(L)\), \(j=k-i-1\ge0\), so \(\mathsf a(L)=1+a_{k-j}\le1+M(1+j)^2\). Since \(q_{n+1}\ge q_n+q_{n-1}\), \(q=q_{i+1+j}\ge\phi^{j-1}q_{i+1}>\phi^{j-1}L\) (\(\phi\) the golden ratio), so \(j<1+\log_\phi\frac qL\le1+2.08\log\frac qL\) and \(1+j\le2.08\Lambda(L)\). \(\square\)

## 2. Part A: quadratic Weyl sums at all scales \(N\le q\)

Throughout Part A: \(p/q\in\mathcal C_M\), \(\eta\le\frac1{64}\), and \(x,y,\beta,\beta'\in\mathbb R\), \(\sigma,\sigma'\in\{1,-1\}\) are arbitrary. \(C\) denotes absolute constants. Nothing depends on \(q,p,x,y,\beta,\beta'\).

**Lemma A.1 (smooth sums).** Let \(d\in\{1,2\}\), \(D_1,\dots,D_d\ge1\), and let \(w\in C^\infty(\mathbb R^d)\) be supported in a box with side lengths \(D_i\), with \(|\partial^\kappa w|\le B\prod_iD_i^{-\kappa_i}\) for all multi-indices with \(\kappa_i\le4\). Then for \(\xi\in\mathbb R^d\)
\[
\Bigl|\sum_{z\in\mathbb Z^d}w(z)e(\xi\cdot z)\Bigr|\le CB\prod_iD_i\bigl(1+D_i\|\xi_i\|\bigr)^{-4}.
\]

*Proof.* By Poisson summation the sum is \(\sum_{k\in\mathbb Z^d}\hat w(k-\xi)\), \(\hat w(\zeta)=\int w(t)e(-\zeta\cdot t)dt\). Integration by parts in each variable (0 or 4 times) gives \(|\hat w(\zeta)|\le CB\prod_iD_i(1+D_i|\zeta_i|)^{-4}\). In each coordinate the nearest \(k_i\) gives \(D_i(1+D_i\|\xi_i\|)^{-4}\), and the others together at most \(CD_i^{-3}\le CD_i(1+D_i\|\xi_i\|)^{-4}\), since \(1+D_i\|\xi_i\|\le\frac32D_i\). \(\square\)

A function as in Lemma A.1 is called a *bump of scales \((D_1,\dots,D_d)\) and size \(B\)*. If \(w\) is a bump of scale \(D\) and size \(B\), so is \(w(\cdot+h)\overline{w}\) with size \(16B^2\) (Leibniz rule), and the same in two variables.

**Proposition A.2 (smooth single sums).** Let \(w\) be a bump of scale \(D\le q\) and size \(B\) in one variable. Then
\[
\Bigl|\sum_nw(n)e(\sigma\theta_n+\beta n)\Bigr|\le CB\sqrt{D\,\mathsf a(2D)} .
\]

*Proof.* Expanding the square and putting \(n=n'+h\),
\[
|S|^2=\sum_{|h|<D}e\bigl(\sigma(hx+\tfrac{h(h-1)}2\alpha)+\beta h\bigr)\sum_{n'}w(n'+h)\overline{w(n')}e(\sigma h\alpha n'),
\]
because \(\theta_{n'+h}-\theta_{n'}=hx+\frac{h(h-1)}2\alpha+h\alpha n'\). By Lemma A.1 the inner sum is at most \(CB^2D(1+D\|h\alpha\|)^{-4}\). By Lemma 1.2 (\(J\supset(-D,D)\), \(L\asymp2D\), \(\Delta=2^t/D\), \(\gamma=0\)), \(\#\{|h|<D:\|h\alpha\|\le2^t/D\}\le C\mathsf a(2D)2^t\) for \(t\ge0\). Hence
\[
\sum_{|h|<D}(1+D\|h\alpha\|)^{-4}\le C\mathsf a(2D)\Bigl(1+\sum_{t\ge1}2^{-4(t-1)}2^t\Bigr)\le C\mathsf a(2D), \tag{A.2}
\]
which we call *dyadic counting*. \(\square\)

**A partition of unity.** Fix \(\chi\in C^\infty(\mathbb R)\), \(0\le\chi\le1\), \(\chi=0\) on \((-\infty,\frac12]\), \(\chi=1\) on \([1,\infty)\), and put \(\psi_l(t)=\chi(2^lt)-\chi(2^{l-1}t)\) (\(l\ge1\)), \(\psi_0=\chi\). For \(t>0\): \(\sum_{l\ge0}\psi_l(t)=1\), \(\psi_l\) is supported in \([2^{-l-1},2^{-l+1}]\) and \(|\psi_l^{(\kappa)}|\le C2^{l\kappa}\).

**Proposition A.3 (sharp single sums).** For every set \(I\) of \(N\le q\) consecutive integers
\[
\Bigl|\sum_{n\in I}e(\sigma\theta_n+\beta n)\Bigr|\le C_A\sqrt{MN}\,\Lambda(N). \tag{A.3}
\]

*Proof.* Let \(I=\{A,\dots,B\}\), \(d_L(n)=(n-A+\frac12)/N\), \(d_R(n)=(B-n+\frac12)/N\), so \(d_L+d_R=1\) on \(I\) and both are in \((0,1)\). On \(I\)
\[
1=\chi(4d_L)\chi(4d_R)+\bigl(1-\chi(4d_L)\bigr)+\bigl(1-\chi(4d_R)\bigr),
\]
because \(d_L\) and \(d_R\) cannot both be \(<\frac14\). The first term is a bump of scale \(N\) (as a function of the real variable \(n\)) and size \(C\). For \(t>0\), \(1-\chi(4t)=\sum_{l\ge1}\psi_l(4t)\), and \(n\mapsto\psi_l(4d_L(n))\) is a bump of scale \(D_l=2^{-l-1}N\) and size \(C\), supported in \(n-A+\frac12\in[2^{-l-3}N,2^{-l-1}N]\). Let \(l_0\) be the largest \(l\ge1\) with \(D_l\ge1\) (\(l_0=0\) if there is none). The sum \(\sum_{l>l_0}\psi_l(4d_L(n))\) is supported in \(n-A+\frac12\le2^{-l_0-2}N<1\), so on at most one point of \(I\), with weight \(\le1\). The same holds for \(d_R\). By Proposition A.2
\[
|S|\le C\sqrt{N\mathsf a(2N)}+2C\sum_{l=1}^{l_0}\sqrt{D_l\,\mathsf a(2D_l)}+2 .
\]
By Lemma 1.3, \(\mathsf a(2D_l)\le6M\Lambda(D_l)^2\le6M(\Lambda(N)+(l+1)\log2)^2\) if \(2D_l<q\), and \(\mathsf a(2D_l)=1\) otherwise. Summing the geometric series in \(l\) gives (A.3). \(\square\)

**Proposition A.4 (iterated sums).** For every set \(I\) of \(N\le q\) consecutive integers
\[
\Bigl|\sum_{m<n;\ m,n\in I}e(\sigma\theta_n+\beta n+\sigma'\theta_m+\beta'm)\Bigr|\le C_AMN\Lambda(N)^2 . \tag{A.4}
\]

*Proof.* Let \(I=\{A,\dots,B\}\) and \(\Delta=\{(m,n)\in I^2:m<n\}\). For \((m,n)\in\Delta\) put \(a=n-m\ge1\), \(b=m-A\ge0\), \(c=B-n\ge0\); \(a+b+c=N-1\). Let \(F(m,n)=\sigma\theta_n+\beta n+\sigma'\theta_m+\beta'm\).

*Partition.* Let \(\varpi\in C^\infty\) with \(\varpi=1\) on \([\frac13,\infty)\), \(\varpi=0\) on \((-\infty,\frac14]\). On \(\Delta\) put \(a'=a\), \(b'=b+\frac12\), \(c'=c+\frac12\) (so \(a'+b'+c'=N\)) and
\[
\omega_\bullet=\frac{\varpi(\bullet'/N)}{\varpi(a'/N)+\varpi(b'/N)+\varpi(c'/N)}\qquad(\bullet=a,b,c).
\]
The denominator is \(\ge1\), since one of \(a',b',c'\) is \(\ge\frac N3\). So \(\omega_a+\omega_b+\omega_c=1\) on \(\Delta\), and \(\omega_\bullet\) is supported where \(\bullet'\ge\frac N4\). In any two of the three coordinates the \(\omega_\bullet\) are smooth with \(|\partial^\kappa\omega_\bullet|\le CN^{-|\kappa|}\).

*Region c* (\(c'\ge\frac N4\)); coordinates \((a,b)\), an affine unimodular change of \((m,n)\). Decompose \(\omega_c=\sum_{l_1,l_2\ge0}\omega_c\,\psi_{l_1}(a'/N)\psi_{l_2}(b'/N)\). The terms with \(2^{-l_1-1}N<1\) are supported in \(\{a'<4\}\), those with \(2^{-l_2-1}N<1\) in \(\{b'<4\}\). These two strips contain at most \(8N\) points of \(\Delta\), and the weights add up to at most 1 at each point, so these terms contribute at most \(8N\). Each other term is a bump \(w\) of scales \((D_1,D_2)=(2^{-l_1+1}N,2^{-l_2+1}N)\), \(D_i\ge4\), of size \(C\) in \((a,b)\), and all integer points of its support lie in \(\Delta\). Write \(\Sigma(w)=\sum w\,e(F)\). In the coordinates \((a,b)\), \(n=A+a+b\), \(m=A+b\), and the quadratic part of \(F\) is \(\frac\alpha2\bigl(\sigma(a+b)^2+\sigma'b^2\bigr)\).

(c1) *\(\sigma'=\sigma\).* Expanding \(|\Sigma(w)|^2\) as in A.2 with \(h=(h_1,h_2)\): \(F(z+h)-F(z)\) is, up to terms that depend only on \(h\), equal to \(\sigma\alpha\bigl((h_1+h_2)a+(h_1+2h_2)b\bigr)\). By Lemma A.1
\[
|\Sigma(w)|^2\le CD_1D_2\sum_{|h_1|<D_1,|h_2|<D_2}\bigl(1+D_1\|\alpha g_1\|\bigr)^{-4}\bigl(1+D_2\|\alpha g_2\|\bigr)^{-4},\quad g_1=h_1+h_2,\ g_2=h_1+2h_2 .
\]
The map \(h\mapsto g\) is unimodular. Also \(g_1=h_n\) and \(g_2=h_n+h_m\) are a difference of two \(n\)'s and a sum of differences of an \(n\) and of an \(m\), so \(|g_1|<N\), \(|g_2|<2N\). If \(D_1\ge D_2\): \(g_1\) runs through an interval of length \(\le4D_1\) (and \(\le2N\)), and for fixed \(g_1\), \(g_2=g_1+h_2\) through an interval of length \(\le2D_2\). If \(D_1<D_2\): \(g_2\) runs through an interval of length \(\le\min(6D_2,4N)\), and for fixed \(g_2\), \(g_1\) (with \(2g_1-g_2=h_1\)) through an interval of length \(\le2D_1\). In both cases Lemma 1.2 and the dyadic summation of A.2 give
\[
|\Sigma(w)|\le C\sqrt{D_1D_2\,\mathsf a(L_1)\mathsf a(L_2)},\qquad L_i\in[D_i,6D_i] .
\]
(c2) *\(\sigma'=-\sigma\), \(D_1\ge D_2\).* Now the quadratic part is \(\sigma\alpha(\frac{a^2}2+ab)\), and \(F(z+h)-F(z)=\sigma\alpha\bigl((h_1+h_2)a+h_1b\bigr)+(\text{terms in }h)\). With \(g_1=h_1+h_2=h_n\) (interval of length \(\le4D_1\)) and, for fixed \(g_1\), \(h_1=g_1-h_2\) (interval of length \(\le2D_2\)), the same argument gives the same bound.

(c3) *\(\sigma'=-\sigma\), \(D_1<D_2\).* Here we sum over \(b\) first. Since \(\theta_n-\theta_m=ax+\frac a2(2A+2b+a-1)\alpha\),
\[
F=f(a)+\gamma_ab,\qquad \gamma_a=\sigma a\alpha+\beta+\beta' .
\]
For fixed \(a\), \(b\mapsto w(a,b)\) is a bump of scale \(D_2\), so \(|\Sigma(w)|\le CD_2\sum_{a\in\operatorname{supp}}(1+D_2\|\gamma_a\|)^{-4}\). The \(a\)-supports of the bumps with \(D_1<D_2\) lie in \(\{1\le a\le D_2\}\), and every \(a\) lies in at most two of them. So, for fixed \(D_2\),
\[
\sum_{D_1<D_2}|\Sigma(w_{D_1,D_2})|\le CD_2\sum_{1\le a\le D_2}\bigl(1+D_2\|a\alpha+\sigma(\beta+\beta')\|\bigr)^{-4}\le CD_2\,\mathsf a(D_2),
\]
by Lemma 1.2 with the inhomogeneous shift \(\gamma=\sigma(\beta+\beta')\) and \(\Delta=2^t/D_2\). This is the place where summing first over all scales \(D_1\) of the distance to the diagonal and counting once avoids a factor \(\log N\).

*Region b* (\(b'\ge\frac N4\)). The reflection \((m,n)\mapsto(A+B-n,A+B-m)\) maps \(\Delta\) onto itself and exchanges \(b\) and \(c\). It maps \(F\) to a phase of the same form: \(\theta_{A+B-k}\) is \(\tilde y+k\tilde x+\frac{k(k-1)}2\alpha\) for suitable \(\tilde x,\tilde y\), and the roles of \((\sigma,\beta)\) and \((\sigma',\beta')\) are exchanged. So region b is region c for another phase of the same class.

*Region a* (\(a'\ge\frac N4\)); coordinates \((b,c)\), \(m=A+b\), \(n=B-c\). The quadratic part \(\frac\alpha2(\sigma'b^2+\sigma c^2)\) has no mixed term. The differencing gives the frequencies \(\sigma'\alpha h_b\) and \(\sigma\alpha h_c\), with \(|h_b|<D_1\), \(|h_c|<D_2\), and the bound of (c1).

*Summation.* By Lemma 1.3, \(\mathsf a(L)\le6M\Lambda(D)^2\) for \(L\ge D\). Hence the sum over all bumps of the bounds (c1), (c2), region a is at most \(CM\bigl(\sum_{D\text{ dyadic}\le2N}\sqrt D\Lambda(D)\bigr)^2\le CMN\Lambda(N)^2\), and the sum of (c3) over \(D_2\) is at most \(CM\sum_{D_2}D_2\Lambda(D_2)^2\le CMN\Lambda(N)^2\). The strips give \(O(N)\). \(\square\)

*Remark.* The bound (c3) is the only one that is not of the form \(\sqrt{D_1D_2}\). Without the summation over \(D_1\) before the counting, every pair of scales would contribute \(D_2\), and the total would be \(N\log N\). This is the "log lost in the double sums" of `ATTEMPTS.md`.

**Lemma A.5 (weights).** Let \(I\) be as above, \(\phi_1,\phi_2:I\to\mathbb C\) with \(|\phi_i|\le\Phi_i\) and \(\sum_n|\phi_i(n+1)-\phi_i(n)|\le\Phi_i\). Then
\[
\Bigl|\sum_{n\in I}\phi_1(n)e(\sigma\theta_n+\beta n)\Bigr|\le C\Phi_1\sqrt{MN}\Lambda(N),\qquad
\Bigl|\sum_{m<n}\phi_1(n)\phi_2(m)e(F(m,n))\Bigr|\le C\Phi_1\Phi_2MN\Lambda(N)^2 .
\]

*Proof.* The first is Abel summation and (A.3) for the initial segments of \(I\) (\(\sqrt{N'}\Lambda(N')\le e\sqrt N\Lambda(N)\) for \(N'\le N\)). For the second, Abel summation in \(m\) for fixed \(n\) gives \(\sum_{m<n}\phi_2(m)b_m=\phi_2(n-1)B_{n-1}-\sum_{m<n-1}(\phi_2(m+1)-\phi_2(m))B_m\), with \(b_m=e(\sigma'\theta_m+\beta'm)\), \(B_m=\sum_{A\le m'\le m}b_{m'}\). The second part gives \(\sum_m(\phi_2(m+1)-\phi_2(m))B_m\sum_{n>m+1}\phi_1(n)a_n\), at most \(\Phi_2\cdot C\sqrt{MN}\Lambda\cdot C\Phi_1\sqrt{MN}\Lambda\) by the first bound. The first part is \(\sum_n\psi(n)(T_n-T_{n-1})\) with \(\psi(n)=\phi_1(n)\phi_2(n-1)\) and \(T_n=\sum_{m<n'\le n}a_{n'}b_m\), an iterated sum over \(\{A,\dots,n\}\); Abel summation and (A.4) bound it by \(C\Phi_1\Phi_2MN\Lambda^2\). \(\square\)

## 3. Part B: a discrete sewing lemma

Let \(Y_1,\dots,Y_N\) be complex \(2\times2\) matrices. For a set \(J\) of consecutive indices let \(P_J=\prod_{n\in J}(1+Y_n)\) (larger \(n\) on the left), \(X_J=\sum_{n\in J}Y_n\), \(\mathbb X_J=\sum_{m<n;\,m,n\in J}Y_nY_m\), and \(\Xi_J=1+X_J+\mathbb X_J\). If \(J=J_1\cup J_2\) with \(J_2\) to the right of \(J_1\), then (Chen's relation)
\[
\mathbb X_J=\mathbb X_{J_1}+\mathbb X_{J_2}+X_{J_2}X_{J_1},\qquad \Xi_{J_2}\Xi_{J_1}-\Xi_J=X_{J_2}\mathbb X_{J_1}+\mathbb X_{J_2}X_{J_1}+\mathbb X_{J_2}\mathbb X_{J_1}. \tag{B.1}
\]

**Lemma B.1.** Let \(2<p<3\), \(C_p=48\cdot2^{3/p}\zeta(3/p)\), \(\omega_0=\min(1,C_p^{-p/3})\). Let \(\omega\) be a function on sets of consecutive indices with \(\omega(J_1)+\omega(J_2)\le\omega(J_1\cup J_2)\) for adjacent \(J_1,J_2\), \(\omega(\{1,\dots,N\})\le\omega_0\), and
\[
|X_J|\le\omega(J)^{1/p},\qquad|\mathbb X_J|\le\omega(J)^{2/p}\qquad\text{for all }J .
\]
Then \(|P_J-\Xi_J|\le C_p\,\omega(J)^{3/p}\) for all \(J\).

*Proof.* We show by induction on \(\#J\): for every partition \(\pi=(J_1,\dots,J_r)\) of \(J\) into consecutive pieces (from left to right), \(|\Pi_\pi-\Xi_J|\le C_p\omega(J)^{3/p}\), where \(\Pi_\pi=\Xi_{J_r}\cdots\Xi_{J_1}\). For the partition into single points, \(\Pi_\pi=P_J\) (since \(\mathbb X_{\{n\}}=0\)), which is the claim. For \(\#J=1\) there is only the trivial partition.

Let \(\#J\ge2\) and \(\pi\) with \(r\ge2\) pieces. Superadditivity for the disjoint sets \(J_i\cup J_{i+1}\), \(i\) odd, and for \(i\) even, gives \(\sum_{i=1}^{r-1}\omega(J_i\cup J_{i+1})\le2\omega(J)\). So there is an \(i\) with \(\omega(J_i\cup J_{i+1})\le\frac{2\omega(J)}{r-1}\). Merging \(J_i\) and \(J_{i+1}\) gives a partition \(\pi'\) with \(r-1\) pieces and
\[
\Pi_\pi-\Pi_{\pi'}=\Pi_{\rm right}\bigl(\Xi_{J_{i+1}}\Xi_{J_i}-\Xi_{J_i\cup J_{i+1}}\bigr)\Pi_{\rm left},
\]
where \(\Pi_{\rm left}\), \(\Pi_{\rm right}\) are products of \(\Xi\) over partitions of the sets \(J'=J_1\cup\dots\cup J_{i-1}\) and \(J''=J_{i+2}\cup\dots\cup J_r\), which have fewer points than \(J\). By the induction hypothesis \(|\Pi_{\rm left}|\le|\Xi_{J'}|+C_p\omega(J')^{3/p}\le1+\omega_0^{1/p}+\omega_0^{2/p}+1\le4\), and the same for \(\Pi_{\rm right}\) (empty products are 1). By (B.1) the middle factor is at most \(3\omega(J_i\cup J_{i+1})^{3/p}\) (all \(\omega\le1\)). Repeating until one piece is left,
\[
|\Pi_\pi-\Xi_J|\le\sum_{r'=2}^{r}48\Bigl(\frac{2\omega(J)}{r'-1}\Bigr)^{3/p}\le48\cdot2^{3/p}\zeta(3/p)\,\omega(J)^{3/p}=C_p\omega(J)^{3/p}. \qquad\square
\]

*Remark.* The induction uses \(C_p\omega_0^{3/p}\le1\) to bound the partial products by 4; this is why \(\omega_0\) is chosen after \(C_p\).

## 4. Part C: Lemma 1 for the block cocycle

**Standing assumptions of Part C.** \(p/q\in\mathcal C_M\), \(0<\eta\le\frac1{64}\), \(\tau\in[-1,1]\), \(\frac\rho2\le\varrho\le\frac12-\frac\rho2\), \(0<s\le s_1\). \(C\) is absolute, \(C_*\) depends only on \(M,\rho,s_1\), and \(C_{*,T}\) only on \(M,\rho,s_1,T\). They change from line to line. Nothing depends on \(p,q,x,y,\kappa,\tau,K\).

### C.1 One block

By (2.1) of [D] and \(\cos(2\pi\theta+i\tau)=\frac12\sum_{\sigma=\pm1}e^{-\sigma\tau}e(\sigma\theta)\),
\[
W_n=\sum_{\sigma=\pm1}\ \sum_{\varsigma\in\{-1,0,1\}}c_\sigma\,e(\sigma\theta_n+\varsigma\vartheta n)\,E_\varsigma,\qquad c_\sigma=\frac{i\delta e^{-\sigma\tau}}{2\sqrt q},\qquad E_0=\sigma_3,\ E_{-1}=e_{12},\ E_{1}=-e_{21}, \tag{C.1}
\]
because \(\frac\lambda{4\sin\kappa}=\frac s2\sqrt{q\varepsilon}=\frac\delta{2\sqrt q}\). Here \(e_{12},e_{21}\) are the matrix units. We write \(\nu=(\sigma,\varsigma)\), \(\bar\nu=(-\sigma,-\varsigma)\). For a set \(J\) of consecutive integers let \(P_J,X_J,\mathbb X_J\) be as in Part B with \(Y_n=W_n\).

**Lemma C.1.** There is an absolute \(\delta_0>0\) such that for \(\delta\le\delta_0/\sqrt M\) and every set \(J\) of \(N\le q\) consecutive integers
\[
|X_J|\le C\sqrt M\delta\,(\tfrac Nq)^{2/5},\qquad|\mathbb X_J|\le CM\delta^2(\tfrac Nq)^{4/5},\qquad|P_J-1-X_J-\mathbb X_J|\le CM^{3/2}\delta^3(\tfrac Nq)^{6/5}. \tag{C.2}
\]
In particular \(|P_J-1|\le C\sqrt M\,\delta\) for all such \(J\).

*Proof.* \(X_J\) is a sum of 6 terms and \(\mathbb X_J\) of 36 terms. By (A.3), (A.4) and \(|c_\sigma|\le2\delta q^{-1/2}\), \(|X_J|\le C\sqrt M\delta(\frac Nq)^{1/2}\Lambda(N)\) and \(|\mathbb X_J|\le CM\delta^2\frac Nq\Lambda(N)^2\). Since \(t^{1/10}(1+\log\frac1t)\le C\) for \(0<t\le1\), the first two bounds follow. Put \(\omega(J)=(C_3\sqrt M\delta)^{5/2}\frac{\#J}q\) with the larger of the two constants. It is additive, and the first two bounds say \(|X_J|\le\omega(J)^{1/p}\), \(|\mathbb X_J|\le\omega(J)^{2/p}\) with \(p=\frac52\) (exponent of Lemma B.1, not the numerator). If \(C_3\delta_0\le\omega_0^{2/5}\), then \(\omega(J)\le\omega_0\), and Lemma B.1 gives the third bound. \(\square\)

### C.2 Structure of the blocks

For \(m\in\mathbb Z\) let \(P_m,X_m,\mathbb X_m\) belong to the block \(\{qm,qm+1,\dots,qm+q-1\}\), and \(R_m=P_m-1-X_m-\mathbb X_m\). Let \(\Theta_m=\theta_{qm}\) and \(\beta_m=x+q\varepsilon m\). For \(0\le r<q\)
\[
\theta_{qm+r}=\Theta_m+r(x+qm\alpha)+\tfrac{r(r-1)}2\alpha\equiv\Theta_m+r\beta_m+\tfrac{r(r-1)}2\alpha,\qquad\vartheta(qm+r)\equiv\varrho m+\vartheta r\pmod1,
\]
since \(qm\alpha=mp+mq\varepsilon\) and \(q\vartheta=h+\varrho\). Define for real \(m\)
\[
G_\nu(m)=\sum_{r=0}^{q-1}e\bigl(\sigma(r\beta_m+\tfrac{r(r-1)}2\alpha)+\varsigma\vartheta r\bigr),\qquad g_\nu=q^{-1/2}G_\nu,\qquad \Phi_\nu(m)=\sigma\Theta_m+\varsigma\varrho m,
\]
\[
I_{\nu\nu'}(m)=\sum_{0\le r'<r<q}e\bigl(\sigma(r\beta_m+\tfrac{r(r-1)}2\alpha)+\varsigma\vartheta r+\sigma'(r'\beta_m+\tfrac{r'(r'-1)}2\alpha)+\varsigma'\vartheta r'\bigr).
\]
Then for integers \(m\)
\[
X_m=\frac{i\delta}2\sum_\nu e^{-\sigma\tau}e(\Phi_\nu(m))g_\nu(m)E_\varsigma,\qquad
\mathbb X_m=-\frac{\delta^2}4\sum_{\nu,\nu'}e^{-(\sigma+\sigma')\tau}e\bigl(\Phi_\nu(m)+\Phi_{\nu'}(m)\bigr)\frac{I_{\nu\nu'}(m)}qE_\varsigma E_{\varsigma'} . \tag{C.3}
\]
We have \(G_{\bar\nu}=\overline{G_\nu}\) and \(\Phi_{\bar\nu}=-\Phi_\nu\).

**Lemma C.2 (slowly varying amplitudes).** For real \(m,m'\) with \(|m-m'|\le\frac1\eta\)
\[
|g_\nu(m)|\le C\sqrt M,\quad|g_\nu(m)-g_\nu(m')|\le C\sqrt M\eta|m-m'|,\qquad\tfrac1q|I_{\nu\nu'}(m)|\le CM,\quad\tfrac1q|I_{\nu\nu'}(m)-I_{\nu\nu'}(m')|\le CM\eta|m-m'|.
\]

*Proof.* The sums are of the type of Part A with \(N=q\) (with \(x\) replaced by \(\beta_m\)), so the bounds without differences are (A.3), (A.4) with \(\Lambda(q)=1\). Passing from \(m\) to \(m'\) multiplies the terms by \(\phi(r)=e(\sigma rq\varepsilon(m'-m))\), and by \(\phi(r)\phi'(r')\) in the double sum. The function \(\phi-1\) has modulus and total variation at most \(2\pi q^2\varepsilon|m-m'|=2\pi\eta|m-m'|\) on \(\{0,\dots,q-1\}\). Now use Lemma A.5, for the double sum with \(\phi(r)\phi'(r')-1=(\phi(r)-1)\phi'(r')+(\phi'(r')-1)\). \(\square\)

**Lemma C.3 (phases).** Let \(x'=qx+\frac{q(q-1)}2\alpha\) and \(c'_K=\frac12-\frac{x'+K}\eta\), \(K\in\mathbb Z\). Then \(c'_K=c_K/q\) with \(c_K\) from [D], and for all integers \(m\) (mod 1)
\[
\Theta_m-\Theta_{m-1}\equiv\eta(m-\tfrac12-c'_K)=:u_m,\qquad\Theta_m\equiv y-\tfrac\eta2c_K'^2+\tfrac\eta2(m-c'_K)^2. \tag{C.4}
\]
Let \(m_0=c'_K\), \(m_\pm=c'_K\mp\frac\varrho\eta\). Let \(b_j\), \(z_K,z_K^\pm\) be as in [D], that is \(\sum_{r<q}e(\frac{pr(r-q)}{2q}-\frac{jr}q)=\sqrt q\,e^{ib_j}\), \(z_K=2\pi(y-\frac\eta2c_K'^2)+b_K+i\tau\) and \(z_K^\pm=z_K+b_{K\mp h}-b_K\pm2\pi\varrho c'_K-\frac{\pi\varrho^2}\eta\). Then \(z_K^++z_K^-=2z_K+\chi'\) with a real \(\chi'\) that does not depend on \(K,x,y,\tau\), and
\[
e^{-\tau}e(\Phi_{(1,0)}(m))g_{(1,0)}(m_0)=\bigl(e^{iz_K}+O(\sqrt M\eta)\bigr)e(\tfrac\eta2(m-m_0)^2),
\]
\[
e^{-\tau}e(\Phi_{(1,1)}(m))g_{(1,1)}(m_+)=\bigl(e^{iz_K^+}+O(\sqrt M\eta)\bigr)e(\tfrac\eta2(m-m_+)^2),\quad
e^{-\tau}e(\Phi_{(1,-1)}(m))g_{(1,-1)}(m_-)=\bigl(e^{iz_K^-}+O(\sqrt M\eta)\bigr)e(\tfrac\eta2(m-m_-)^2).
\]

*Proof.* \(\theta_{qm}-\theta_{qm-q}=qx+\frac\alpha2(2q^2m-q^2-q)\), and \(q^2\alpha\equiv\eta\) mod 1. So it is \(\equiv qx-\frac{q(q+1)}2\alpha+\eta m\equiv qx+\frac{q(q-1)}2\alpha+\eta(m-1)=x'+\eta(m-1)\equiv\eta(m-\frac12-c'_K)\). The second formula in (C.4) holds at \(m=0\) (\(\Theta_0=y\)) and has the right differences. With \(\xi=qx+\frac{(q-1)p}2\) as in [D], \(x'=\xi+\frac{q(q-1)\varepsilon}2\), so \(c'_K=\frac12-\frac{q-1}{2q}-\frac{\xi+K}\eta=\frac1q\bigl(\frac12-\frac{\xi+K}{q\varepsilon}\bigr)=\frac{c_K}q\).

At \(m=c'_K\): \(q\beta_m=qx+\eta c'_K=qx+\frac\eta2-x'-K=-K-\frac{(q-1)p}2+\frac{q\varepsilon}2\). Hence, with \(r(r-1)=r(r-q)+r(q-1)\),
\[
r\beta_m+\tfrac{r(r-1)}2\alpha=-\tfrac{Kr}q+\tfrac{pr(r-q)}{2q}+\tfrac{r\varepsilon}2+\tfrac{r(r-1)\varepsilon}2=\tfrac{pr(r-q)}{2q}-\tfrac{Kr}q+\tfrac{r^2\varepsilon}2 .
\]
So \(\sum_re(\frac{pr(r-q)}{2q}-\frac{Kr}q)\) arises from \(G_{(1,0)}(c'_K)\) by the weight \(e(-\frac{r^2\varepsilon}2)\), and by Lemma A.5 (applied to \(e(-\frac{r^2\varepsilon}2)-1\), of modulus and variation \(\le\pi\eta\)) \(g_{(1,0)}(c'_K)=e^{ib_K}+O(\sqrt M\eta)\). At \(m_+\), \(\beta_{m_+}+\vartheta=\beta_{c'_K}-\frac\varrho q+\frac{h+\varrho}q=\beta_{c'_K}+\frac hq\), which replaces \(K\) by \(K-h\); at \(m_-\), \(\beta_{m_-}-\vartheta=\beta_{c'_K}-\frac hq\), which replaces \(K\) by \(K+h\). Further \(\frac\eta2(m-c'_K)^2\pm\varrho m=\frac\eta2(m-m_\pm)^2\pm\varrho c'_K-\frac{\varrho^2}{2\eta}\). This gives the three formulas. Finally \(z_K^++z_K^-=2z_K+(b_{K+h}+b_{K-h}-2b_K)-\frac{2\pi\varrho^2}\eta\), and the bracket is \(-2\pi\frac{rh}q\) with \(pr\equiv h\) mod \(q\), by (2.3) of [D]. \(\square\)

*Cells and resonances.* Let \(\mathcal C'_K\) be the set of integers in \((c'_K-\frac1{2\eta},c'_K+\frac1{2\eta}]\). Since \(c'_{K-1}=c'_K+\frac1\eta\), these cells of blocks are a partition of \(\mathbb Z\). We have \(\Phi_\nu(m)-\Phi_\nu(m-1)\equiv\sigma u_m+\varsigma\varrho=:\dot\Phi_\nu(m)\), an arithmetic progression with difference \(\pm\eta\). It is an integer at the real points \(m-\frac12\in\operatorname{Res}_\nu\), an arithmetic progression with spacing \(\frac1\eta\), and \(\|\dot\Phi_\nu(m)\|=\eta\operatorname{dist}(m-\frac12,\operatorname{Res}_\nu)\). The union of the \(\operatorname{Res}_\nu\) is \(\{c'_{K'},c'_{K'}\pm\frac\varrho\eta:K'\in\mathbb Z\}\). In the cell \(\mathcal C'_K\) these are \(m_+<m_0<m_-\); their mutual distances and their distances to the ends are at least \(\frac\rho{2\eta}\). The union is symmetric with respect to the reflections at the end points of the cells. So the distance of a point of the cell to a resonance point outside is at least its distance to the mirror image inside. With \(r(m)=\min_\bullet|m-m_\bullet|\) this gives, for all \(m\in\mathcal C'_K\) and all \(\nu\),
\[
\|\dot\Phi_\nu(m)\|\ge\eta\bigl(r(m)-\tfrac12\bigr)\ge\tfrac\eta2r(m)\quad\text{if }r(m)\ge1. \tag{C.5}
\]
The waves with a resonance at \(m_0\) are \((\pm1,0)\), at \(m_+\): \(\pm(1,1)\), at \(m_-\): \(\pm(1,-1)\). For all other \(\nu\), \(\|\dot\Phi_\nu\|\ge\frac\rho2\) at that point (the values are \(\pm\varrho\), \(\pm2\varrho\) mod 1).

### C.3 The paired second-order terms: an exact identity

Let \(\gamma(f)=\dfrac1{1-e(-f)}=\frac12-\frac i2\cot\pi f\) for \(f\notin\mathbb Z\) (called \(g\) in [D]).

**Lemma C.4.** Let \(\beta'\in\mathbb R\), \(a(r)=e\bigl(\sigma(r\beta'+\frac{pr(r-q)}{2q})+\varsigma\vartheta r\bigr)\), \(F=\sigma\beta'+\varsigma\vartheta\), \(qF\notin\mathbb Z\), \(G=\sum_{r=0}^{q-1}a(r)\). Then
\[
\sum_{0\le r'<r<q}a(r)\overline{a(r')}=\bigl(|G|^2-q\bigr)\,\gamma(qF). \tag{C.6}
\]

*Proof.* The function \(r\mapsto e(\frac{pr(r-q)}{2q})\) is \(q\)-periodic with Fourier coefficients of modulus \(q^{-1/2}\) (2.4 of [D]). So \(a(r)=\sum_{j\bmod q}b_je(f_jr)\) with \(f_j=F+\frac jq\), \(|b_j|^2=\frac1q\). Let \(D(f)=\sum_{r=0}^{q-1}e(fr)\). Since \(\sum_{r'=0}^{r-1}e(-f'r')=\gamma(f')(1-e(-f'r))\), the left side of (C.6) is
\[
\sum_{j,j'}b_j\overline{b_{j'}}\,\gamma(f_{j'})\bigl[D(f_j)-D(f_j-f_{j'})\bigr],\qquad D(f_j-f_{j'})=D(\tfrac{j-j'}q)=q\mathbf 1_{j=j'} .
\]
Now \(\sum_jb_jD(f_j)=G\), and \(\overline{D(f_{j'})}=\frac{1-e(-qF)}{1-e(-f_{j'})}\) gives \(\gamma(f_{j'})=\gamma(qF)\overline{D(f_{j'})}\), so \(\sum_{j'}\overline{b_{j'}}\gamma(f_{j'})=\gamma(qF)\overline G\). Finally \(\sum_j\gamma(F+\frac jq)=q\gamma(qF)\) (the identity \(\sum_{\zeta^q=1}\frac1{1-\zeta z}=\frac q{1-z^q}\)). \(\square\)

For \(m\in\mathcal C'_K\) with \(r(m)\ge4\) let
\[
Q_m=\frac{i\delta}2\sum_\nu e^{-\sigma\tau}e(\Phi_\nu(m))g_\nu(m)\gamma(\dot\Phi_\nu(m))E_\varsigma . \tag{C.7}
\]
In a product of two sums over \(\nu\) and \(\nu'\) we call the terms with \(\nu'=\bar\nu\) *paired*. Their phases and their factors \(e^{\pm\tau}\) cancel.

**Lemma C.5 (drift).** For \(m\in\mathcal C'_K\) with \(r(m)\ge4\) the sum of the paired terms of \(\mathbb X_m-Q_mX_m\) is
\[
-id_m\sigma_3+O\Bigl(M\delta^2\bigl(\eta+\tfrac1{r(m)}+\tfrac1{\eta r(m)^2}\bigr)\Bigr),\qquad d_m=\frac{\delta^2}8\bigl[\cot\pi(\varrho-u_m)+\cot\pi(\varrho+u_m)\bigr]=\frac{\delta^2}4\,\frac{\sin2\pi\varrho}{\cos2\pi u_m-\cos2\pi\varrho}\in\mathbb R .
\]

*Proof.* The paired part of \(Q_mX_m\) is \(-\frac{\delta^2}4\sum_\nu|g_\nu(m)|^2\gamma(\dot\Phi_\nu(m))E_\varsigma E_{-\varsigma}\). The paired part of \(\mathbb X_m\) is \(-\frac{\delta^2}4\sum_\nu\frac1qI_{\nu\bar\nu}(m)E_\varsigma E_{-\varsigma}\). Let \(\beta'=\beta_m+\frac{(q-1)p}{2q}\) and \(a(r)\) as in Lemma C.4. The summand of \(G_\nu(m)\) is \(a(r)e(\sigma\frac{r(r-1)}2\varepsilon)\). The weight has distance \(\le\pi\eta\) from 1 and variation \(\le\pi\eta\). So by Lemma A.5 and (C.6)
\[
\tfrac1qI_{\nu\bar\nu}(m)=\bigl(|g_\nu(m)|^2-1\bigr)\gamma(qF)+O(M\eta)\bigl(1+|\gamma(qF)|\bigr),\qquad qF=\sigma\bigl(q\beta_m+\tfrac{(q-1)p}2\bigr)+\varsigma(h+\varrho).
\]
By the formulas in the proof of Lemma C.3, \(q\beta_m+\frac{(q-1)p}2=qx+\frac{(q-1)p}2+\eta m\equiv u_m+\eta-\frac{q(q-1)\varepsilon}2\), so \(qF\equiv\dot\Phi_\nu(m)+\sigma\eta'\) with \(\frac\eta2\le\eta'\le\eta\). By (C.5), \(\|\dot\Phi_\nu(m)\|\ge\frac\eta2r(m)\ge2\eta\), hence \(\|qF\|\ge\frac\eta4r(m)\), \(|\gamma(qF)|\le\frac C{\eta r(m)}\) and \(|\gamma(qF)-\gamma(\dot\Phi_\nu(m))|\le\frac C{\eta r(m)^2}\). The terms with \(|g_\nu|^2\) cancel in \(\mathbb X_m-Q_mX_m\). What remains is, up to the stated error, \(\frac{\delta^2}4\sum_\nu\gamma(\sigma u_m+\varsigma\varrho)E_\varsigma E_{-\varsigma}\). Here \(E_0E_0=1\), \(E_1E_{-1}=-e_{22}\), \(E_{-1}E_1=-e_{11}\). With \(\gamma(f)=\frac12-\frac i2\cot\pi f\) and \(\mathsf c=\cot\pi(\varrho-u_m)+\cot\pi(\varrho+u_m)\) the sum is
\[
1-e_{22}\bigl(1-\tfrac i2\mathsf c\bigr)-e_{11}\bigl(1+\tfrac i2\mathsf c\bigr)=-\tfrac i2\mathsf c\,\sigma_3 . \qquad\square
\]

So the real parts cancel, and the drift \(d_m\) is \(q\) times the drift \(d_n\) of [D], because \(\sum_{j\bmod q}\cot\pi(f+\frac jq)=q\cot\pi qf\). It depends only on \(\varrho,s,\eta\) and \(m-c'_K\).

### C.4 The matrix of one cell

Let \(B_\bullet(t)\) and \(\mathcal U_\bullet^T\) (\(\bullet=+,0,-\)) be as in [D], with \(z_K,z_K^\pm\) from Lemma C.3.

**Lemma C.6 (Lemma 1 of [D] for blocks).** Let \(s_2>0\). There are \(C_*\) (depending on \(M,\rho,s_1,s_2\)), for each \(T\ge C_*\) constants \(C_{*,T}\) and \(\eta_1(T)\) (depending on \(M,\rho,s_1,s_2,T\)), and real numbers \(\chi_1,\dots,\chi_4\) which do not depend on \(K,x,y,\tau\), such that for \(s_2\le s\le s_1\), \(|\tau|\le1\), \(\eta\le\eta_1(T)\)
\[
\Bigl\|\prod_{m\in\mathcal C'_K}P_m-\mathcal T_K\Bigr\|\le\frac{C_*}T+C_{*,T}\sqrt\eta\log\frac1\eta,\qquad \mathcal T_K=e^{i\chi_4\sigma_3}\mathcal U_-^Te^{i\chi_3\sigma_3}\mathcal U_0^Te^{i\chi_2\sigma_3}\mathcal U_+^Te^{i\chi_1\sigma_3}.
\]

*Proof.* \(\eta_1(T)\) is so small that \(\delta=s\sqrt\eta\le\delta_0/\sqrt M\), \(T\sqrt\eta\le\frac\rho{16}\) and \(\eta\le\frac\rho{64}\). By Lemma 2 of [D] (and \(|\operatorname{Im}z_K^\pm|\le1\)), \(\|\mathcal U_\bullet^T\|\le C_*\) for \(T\ge C_*\).

*Facts on sums.* Let \(\Phi\) be a phase on an interval of integers and \(\dot\Phi(m)=\Phi(m)-\Phi(m-1)\).
(F1) If \(\dot\Phi\) is constant mod 1 with \(\|\dot\Phi\|\ge\omega\), then \(|\sum e(\Phi)|\le\frac1{2\omega}\).
(F2) For \(\dot\Phi(m),\dot\Phi(m-1)\notin\mathbb Z\)
\[
e(\Phi(m))\gamma(\dot\Phi(m))-e(\Phi(m-1))\gamma(\dot\Phi(m-1))=e(\Phi(m))+e(\Phi(m-1))\bigl[\gamma(\dot\Phi(m))-\gamma(\dot\Phi(m-1))\bigr],
\]
because \(e(\Phi(m-1))=e(\Phi(m))e(-\dot\Phi(m))\). We have \(|\gamma(f)|\le\frac1{2\|f\|}\) and \(|\gamma(f)-\gamma(f')|\le\frac{C|f-f'|}{\|f\|^2}\) if \(|f-f'|\le\frac12\|f\|\). So, if \(\dot\Phi\) is an arithmetic progression with difference \(\pm\eta\) or \(\pm2\eta\) which stays in one interval between two integers and \(\|\dot\Phi\|\ge\omega\ge4\eta\), then \(|\sum e(\Phi)|\le\frac C\omega\).
(F3) If the difference is \(\pm2\eta\) and the interval has at most \(\frac1\eta+1\) points, then \(|\sum e(\Phi)|\le C\eta^{-1/2}\). Indeed \(\dot\Phi\) passes at most 4 integers; remove the points at distance \(\le\eta^{-1/2}\) from these passages, at most \(C\eta^{-1/2}\) points, and use (F2) with \(\omega=\eta^{1/2}\) on the remaining at most 5 intervals (\(\eta^{1/2}\ge4\eta\)).

*Step 1: windows.* Let \(I_\bullet=\{m\in\mathbb Z:|m-m_\bullet|\le T/\sqrt\eta\}\). Since \(T/\sqrt\eta\le\frac\rho{16\eta}\), the three windows are disjoint and lie in the cell. For \(m\in I_\bullet\) put \(t_m=\sqrt\eta(m-m_\bullet)\). By (C.3), Lemma C.2 and Lemma C.3, the sum of the resonant terms of \(X_m\) is \(\sqrt\eta B_\bullet(t_m)+O(C_{*,T}\eta)\): the amplitudes \(g_\nu(m)\) differ from \(g_\nu(m_\bullet)\) by at most \(C\sqrt M\eta\cdot\frac T{\sqrt\eta}\), and \(\delta=s\sqrt\eta\). (The terms \(\bar\nu\) are treated by complex conjugation: \(e^{\tau}\overline{e^{-\tau}e(\Phi_\nu)g_\nu}\cdot e^{\tau}\) has the leading factor \(e^{-iz}\), \(z=z_K,z_K^\pm\).) Let \(\sqrt\eta Z_m\) be the sum of the other terms of \(X_m\). For their \(\nu\) we have \(\|\dot\Phi_\nu\|\ge\frac\rho2-T\sqrt\eta-\eta\ge\frac\rho4\) in \(I_\bullet\). By (F2), by Lemma C.2 and Abel summation, \(S_m=\sqrt\eta\sum_{m'\le m,m'\in I_\bullet}Z_{m'}\) satisfies \(|S_m|\le C\delta\frac{\sqrt M}\rho\le C_*\sqrt\eta\). By Lemma C.1, \(P_m=1+X_m+O(C_*\eta)\) and \(|P_m-1|\le C_*\sqrt\eta\). Hence
\[
(1-S_m)P_m(1-S_{m-1})^{-1}=\bigl[(1-S_{m-1})-\sqrt\eta Z_m+X_m+O(C_*\eta)\bigr](1-S_{m-1})^{-1}=1+\sqrt\eta B_\bullet(t_m)+O(C_{*,T}\eta).
\]
There are at most \(\frac{2T}{\sqrt\eta}+1\) factors, and \(B_\bullet\) is bounded with bounded derivative on \([-T,T]\) (constants \(C_{*,T}\)). So \(\prod_{I_\bullet}P_m=\mathcal U_\bullet^T+O(C_{*,T}\sqrt\eta)\).

*Step 2: between the windows, first order.* The complement of the windows in the cell consists of four intervals. We divide the two inner ones at their midpoints and get six intervals \(\mathcal H\), each with a near end (next to a window) and a far end; on \(\mathcal H\), \(r(m)\) is the distance to the centre of this window. For \(m\in\mathcal H\), \(r(m)\ge T/\sqrt\eta\). By (C.5), Lemma C.2 and (F2)
\[
|Q_m|\le\frac{C\sqrt M\delta}{\eta r(m)}=\frac{C\sqrt Ms}{\sqrt\eta\,r(m)}\le\frac{C_*}T,\qquad Q_m-Q_{m-1}=X_m+E_m,\qquad|E_m|\le C\sqrt M\delta\Bigl(\frac1{\eta r(m)^2}+\frac1{r(m)}\Bigr). \tag{C.8}
\]
(The first term in \(E_m\) comes from the difference of \(\gamma\), the second from the difference of \(g_\nu\). The same bounds hold for \(Q_{m-1}\) at the left end of \(\mathcal H\).) So \(\sum_{\mathcal H}|E_m|\le C_*(\frac1T+\sqrt\eta\log\frac1\eta)\). For \(T\ge C_*\) we have \(|Q_m|\le\frac12\). Since \((1-Q_m)P_m=(1-Q_{m-1})-E_m-Q_mX_m+(1-Q_m)(\mathbb X_m+R_m)\),
\[
(1-Q_m)P_m(1-Q_{m-1})^{-1}=1+\mathbb X_m-Q_mX_m+E_m^{(1)}, \tag{C.9}
\]
\[
|E_m^{(1)}|\le C\bigl(|E_m|+|R_m|+|Q|(|\mathbb X_m|+|Q_mX_m|)\bigr),\qquad|Q|=\max(|Q_m|,|Q_{m-1}|).
\]
By Lemma C.1, \(|R_m|\le C_*\eta^{3/2}\), \(|\mathbb X_m|\le C_*\eta\), and \(|Q_mX_m|\le\frac{C_*}{r(m)}\). There are at most \(\frac1\eta+1\) blocks in the cell. So \(\sum_{\mathcal H}|E_m^{(1)}|\le C_*(\frac1T+\sqrt\eta\log\frac1\eta)\).

*Step 3: second order.* By Lemma C.5
\[
\mathbb X_m-Q_mX_m=-id_m\sigma_3+U_m+E_m^{(2)},\qquad\sum_{\mathcal H}|E_m^{(2)}|\le C_*\eta\sum_{\mathcal H}\Bigl(\eta+\frac1{r(m)}+\frac1{\eta r(m)^2}\Bigr)\le C_*\Bigl(\eta\log\frac1\eta+\frac{\sqrt\eta}T\Bigr),
\]
where \(U_m\) is the sum of the unpaired terms. These are \(U_m=U_m^{(1)}+U_m^{(2)}\), from \(-Q_mX_m\) and from \(\mathbb X_m\):
\[
U_m^{(1)}=\frac{\delta^2}4\sum_{\nu'\ne\bar\nu}e^{-(\sigma+\sigma')\tau}e(\Phi_\nu+\Phi_{\nu'})\,g_\nu g_{\nu'}\gamma(\dot\Phi_\nu)E_\varsigma E_{\varsigma'},\qquad
U_m^{(2)}=-\frac{\delta^2}4\sum_{\nu'\ne\bar\nu}e^{-(\sigma+\sigma')\tau}e(\Phi_\nu+\Phi_{\nu'})\frac{I_{\nu\nu'}}qE_\varsigma E_{\varsigma'}.
\]
The phases \(\Phi_\nu+\Phi_{\nu'}\), \(\nu'\ne\bar\nu\), are of two kinds.

- \(\sigma'=-\sigma\), \(\varsigma+\varsigma'\ne0\): the frequency is the constant \((\varsigma+\varsigma')\varrho\in\{\pm\varrho,\pm2\varrho\}\), at distance \(\ge\frac\rho2\) from \(\mathbb Z\). By (F1) all partial sums of \(e(\Phi_\nu+\Phi_{\nu'})\) are at most \(\frac1\rho\).
- \(\sigma'=\sigma\): the frequency is an arithmetic progression with difference \(\pm2\eta\). By (F3) all partial sums over subintervals of the cell are at most \(C\eta^{-1/2}\).

The coefficients: on \(\mathcal H\cap\{r\ge r_0\}\), \(r_0\ge T/\sqrt\eta\), the function \(g_\nu g_{\nu'}\gamma(\dot\Phi_\nu)\) is at most \(\frac{CM}{\eta r_0}\), and its total variation is at most \(CM\sum\bigl(\frac1{\eta r^2}+\frac1r\bigr)\le CM\bigl(\frac1{\eta r_0}+\log\frac C{\eta r_0}\bigr)\le\frac{CM}{\eta r_0}\) (as \(r\le\frac1\eta\)). The function \(\frac1qI_{\nu\nu'}\) is at most \(CM\) and has total variation at most \(CM\) on the cell (Lemma C.2). Abel summation gives for the sum of \(U_{m'}\) over all \(m'\in\mathcal H\) between \(m\) and the far end the bound \(C_*\delta^2\eta^{-1/2}\bigl(\frac1{\eta r(m)}+1\bigr)\le C_*\bigl(\frac1{\sqrt\eta r(m)}+\sqrt\eta\bigr)\). Let \(V_m\) be *minus* the sum of \(U_{m'}\) over \(m'\le m\) in \(\mathcal H\), if the far end is the left end, and *plus* the sum over \(m'>m\) in \(\mathcal H\), if the far end is the right end. Then
\[
V_m-V_{m-1}=-U_m,\qquad|V_m|,|V_{m-1}|\le C_*\Bigl(\frac1{\sqrt\eta\,r(m)}+\sqrt\eta\Bigr)\le C_*\Bigl(\frac1T+\sqrt\eta\Bigr). \tag{C.10}
\]
With \(A_m=-id_m\sigma_3+U_m+E_m^{(1)}+E_m^{(2)}\) we have \((1+V_m)(1+A_m)=(1+V_{m-1})-id_m\sigma_3+E_m^{(1)}+E_m^{(2)}+V_mA_m\). So for \(T\ge C_*\) and small \(\eta\)
\[
(1+V_m)(1+A_m)(1+V_{m-1})^{-1}=1-id_m\sigma_3+E_m^{(3)},\qquad|E^{(3)}_m|\le C\bigl(|E_m^{(1)}|+|E_m^{(2)}|+(|V_m|+|V_{m-1}|)(|d_m|+|U_m|)\bigr).
\]
Since \(|d_m|+|U_m|\le C_*(\frac1{r(m)}+\eta)\), the last product is at most \(C_*\bigl(\frac1{\sqrt\eta r^2}+\frac{\sqrt\eta}r+\eta^{3/2}\bigr)\), and \(\sum_{\mathcal H}|E_m^{(3)}|\le C_*(\frac1T+\sqrt\eta\log\frac1\eta)\). Now \(d_m\) is real and \(\sum_{\mathcal H}d_m^2\le C_*\frac{\sqrt\eta}T\), so \(1-id_m\sigma_3=e^{-id_m\sigma_3}(1+O(d_m^2))\) and
\[
\prod_{m\in\mathcal H}P_m=\exp\Bigl(-i\sigma_3\sum_{\mathcal H}d_m\Bigr)+O\Bigl(C_*\bigl(\tfrac1T+\sqrt\eta\log\tfrac1\eta\bigr)\Bigr);
\]
the transformations \(1-Q\) and \(1+V\) at the two ends of \(\mathcal H\) are of the form \(1+O(C_*(\frac1T+\sqrt\eta))\).

*Step 4: independence of \(K\).* On \(\mathcal H\), \(d_m=D(m-c'_K)\) with a function \(D\) that does not depend on \(K,x,y,\tau\); \(|D|\le C_*\frac{\sqrt\eta}T\), and \(D\) is monotone on each of at most two pieces, because \(u\mapsto\cos2\pi u-\cos2\pi\varrho\) is monotone and without zeros on each of the intervals between \(0,\varrho,\frac12\) (and \(D\) is even up to the shift by \(\frac12\)). The ends of \(\mathcal H\) have fixed positions relative to \(c'_K\) up to rounding. So \(\sum_{\mathcal H}d_m\) differs from the integral of \(D\) between these positions by at most \(C_*\frac{\sqrt\eta}T\). Collecting the integrals between consecutive windows and at the two ends gives \(\chi_1,\dots,\chi_4\). Since the factors are bounded by \(C_*\), Steps 1 to 4 give the lemma. \(\square\)

**What is uniform.** \(\eta_1(T)\), \(C_*\), \(C_{*,T}\) do not depend on \(q\). The number of sites of a cell of blocks is \(q\,\#\mathcal C'_K=\frac q\eta+O(q)=\ell+O(q)\) with \(\ell=\frac1{q\varepsilon}\) as in [D].

## 5. Part D: the theorem and almost every frequency

\(H=H_{\alpha,\lambda;x,y}\) is the operator \((H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos(2\pi\theta_n)\psi(n)\) on \(\ell^2(\mathbb Z)\), \(L_{\alpha,\lambda}(E)\) its Lyapunov exponent (mean over \(x,y\)), and \(L_*(E)=\frac{\lambda^2}{16\sin^2\kappa}=\frac{\lambda^2}{4(4-E^2)}\) for \(E=2\cos\kappa\), \(0<\kappa<\pi\).

### 5.1 The theorem

**Theorem U.** Let \(A_0,C_0\) be the absolute constants of Theorem D in [D]. Let \(M\ge1\), \(0<\rho\le\frac14\), \(A_1\ge A_0\), \(0<c_0<1\). There is an \(\eta_0=\eta_0(M,\rho,A_1,c_0)>0\), **independent of \(q\)**, such that for every \(p/q\in\mathcal C_M\), every real \(\alpha\) with \(0<q^2|\alpha-\frac pq|\le\eta_0\), every
\[
\lambda=A\sqrt{q|\alpha-\tfrac pq|},\qquad A_0\le A\le A_1,
\]
and every \(E=2\cos\kappa\) with \(\sin\kappa\ge c_0\) and \(\|2q\kappa/\pi\|\ge\rho\):
\[
\Bigl|\frac{L_{\alpha,\lambda}(E)}{L_*(E)}-1\Bigr|\le C_0\frac{\log A}A . \tag{D.1}
\]

*Proof.* *Reductions* (2.1 of [D]). \(L\) does not change under \(E\to-E\), which changes \(\varrho\) to \(-\varrho\), and under \(\alpha\to-\alpha\). If \(\alpha<\frac pq\), then \(-\alpha=\frac{q-p}q+|\alpha-\frac pq|\) mod 1. If \(\frac pq=[0;a_1,\dots,a_k]\), then \(1-\frac pq=[0;1,a_1-1,a_2,\dots,a_k]\) for \(a_1\ge2\) and \(=[0;a_2+1,a_3,\dots,a_k]\) for \(a_1=1\), \(k\ge2\). In both cases \(\frac{q-p}q\in\mathcal C_{M+1}\). (For \(\frac pq=\frac11\), i.e. \(q=1\), there is nothing to show.) So we may assume \(\alpha=\frac pq+\varepsilon\), \(\varepsilon>0\), \(\frac\rho2\le\varrho\le\frac12-\frac\rho2\), with \(\mathcal C_{M+1}\) in place of \(\mathcal C_M\).

*Constants.* \(s=\frac A{2\sin\kappa}\) lies in \([s_2,s_1]=[\frac{A_0}2,\frac{A_1}{2c_0}]\). Let \(C_*,C_{*,T},\eta_1(T)\) be as in Lemma C.6 for \(M+1,\rho,s_1,s_2\). Fix \(T\ge C_*\) with \(\frac12e^{s^2/8}\le|a_T|\le2e^{s^2/8}\) for \(s_2\le s\le s_1\), \(\frac12\le|F_T|\le2\) (Lemma 2 of [D]; \(F_T=\int_{-T}^Te^{i\pi t^2}dt\)) and \(\frac{C_*}T\le\frac1{200}\). Then let \(\eta_0\le\min(\frac1{64},\eta_1(T))\) be such that \(C_{*,T}\sqrt\eta\log\frac1\eta\le\frac1{200}\) for \(\eta\le\eta_0\). For \(\eta\le\eta_0\), Lemma C.6 gives \(\|\prod_{\mathcal C'_K}P_m-\mathcal T_K\|\le\frac1{100}\) for all \(K,x,y\) and \(|\tau|\le1\).

*Conclusion.* Lemma 3, Lemma 4 and Section 5 of [D] use only the following: the form of \(T_K\) with \(\chi_1,\dots,\chi_4\) and \(\chi'\) independent of \(K\) (Lemmas C.3, C.6); \(\operatorname{Im}z_K=\operatorname{Im}z_K^\pm=\tau\); the bounds for \(|a_T|,|F_T|\); the bound \(\frac1{100}\) for the error; that the cells follow each other in the order of decreasing \(K\) and that \(n\) sites contain \(\frac n\ell+O(1)\) cells with \(\ell=\frac1{q\varepsilon}\); and \(\ell L_*=\frac{s^2}4\), \(s\ge\frac A2\). For the cells \(\mathcal C'_K\) of blocks this is true: they have \(\frac1\eta+O(1)\) blocks, \(c'_{K-1}-c'_K=\frac1\eta\), and \(\frac q\eta=\ell\). The incomplete blocks and cells at the two ends of \(\{1,\dots,n\}\) give factors that are bounded with bounded inverses for fixed \(\alpha,\lambda\). So the proof of (1.1) in [D] gives (D.1) with the same absolute constants. \(\square\)

### 5.2 Almost every frequency has infinitely many good convergents

**Lemma 5.1.** Let \(M=14\). For almost every \(\alpha\in(0,1)\) the following holds for every \(K_0\ge1\). There are infinitely many \(k\) such that the convergent \(\frac{p_k}{q_k}\) of \(\alpha\) is in \(\mathcal C_M\) and \(0<q_k^2|\alpha-\frac{p_k}{q_k}|<\frac1{K_0}\). Moreover the set of these \(k\) has positive lower density in \(\mathbb N\).

*Proof.* Let \(\alpha=[0;a_1,a_2,\dots]\) be irrational, \(\mathsf P\) the Lebesgue measure on \((0,1)\). On a cylinder \(\{a_1,\dots,a_k\text{ given}\}\) we have \(\alpha=\frac{p_k+tp_{k-1}}{q_k+tq_{k-1}}\), \(t\in(0,1)\), \(a_{k+1}=\lfloor\frac1t\rfloor\) and \(|\frac{d\alpha}{dt}|=(q_k+tq_{k-1})^{-2}\in[\frac1{4q_k^2},\frac1{q_k^2}]\). So for integers \(n\ge1\)
\[
\frac1{4n}\le\mathsf P(a_{k+1}\ge n\mid a_1,\dots,a_k)\le\frac4n. \tag{D.2}
\]
Let \(\mathcal B_k=\{a_{k-j}\le M(1+j)^2,\ 0\le j\le k-1\}\) and \(\mathcal E_k=\mathcal B_k\cap\{a_{k+1}\ge K_0\}\). By (D.2), \(\mathsf P(\mathcal B_k^c)\le\sum_{j\ge0}\frac4{M(1+j)^2}=\frac{4\pi^2}{6M}<\frac12\). Since \(\mathcal B_k\) is a union of cylinders of order \(k\), \(\mathsf P(\mathcal E_k)\ge\frac1{8K_0}\). On \(\mathcal E_k\) the convergent is in \(\mathcal C_M\) and \(0<|\alpha-\frac{p_k}{q_k}|<\frac1{q_kq_{k+1}}\le\frac1{K_0q_k^2}\).

*Infinitely many \(k\).* \(\mathcal E=\limsup_k\mathcal E_k\) has measure \(\ge\frac1{8K_0}\). Let \(\mathsf G\) be the Gauss map, \(\mathsf G\alpha=[0;a_2,a_3,\dots]\). If \(\alpha\in\mathcal E_k\), then \(\mathsf G\alpha\in\mathcal E_{k-1}\). If \(\mathsf G\alpha\in\mathcal E_{k-1}\) and \(a_1\le Mk^2\), then \(\alpha\in\mathcal E_k\), and \(a_1\le Mk^2\) holds for all large \(k\). So \(\mathsf G^{-1}\mathcal E=\mathcal E\), and \(\mathcal E\) has full measure, since \(\mathsf G\) is ergodic for the Gauss measure \(\mathsf m=\frac{d\alpha}{(1+\alpha)\log2}\), which is equivalent to \(\mathsf P\) (\(\frac12\mathsf P\le\mathsf m\le2\mathsf P\)).

*Positive density.* For \(J\ge1\) let \(\mathcal E^{(J)}\) be the set of \(\alpha\) with \(a_{J+1-j}\le M(1+j)^2\) for \(0\le j\le J\) and \(a_{J+2}\ge K_0\). As above \(\mathsf P(\mathcal E^{(J)})\ge\frac1{8K_0}\), so \(\mathsf m(\mathcal E^{(J)})\ge\frac1{16K_0}\) for all \(J\). If \(k>J\) and \(\mathsf G^{k-J-1}\alpha\in\mathcal E^{(J)}\), then \(\alpha\in\mathcal E_k\), unless \(a_{k-j}>M(1+j)^2\) for some \(J<j\le k-1\). The number of \(k\le n\) for which the latter happens is at most
\[
\sum_{i\le n}\#\{j>J:a_i>M(1+j)^2\}\le\sum_{i\le n}\sqrt{a_i}\,\mathbf 1_{a_i>MJ^2}.
\]
By Birkhoff's theorem, for almost every \(\alpha\) this is at most \(n\bigl(\mathsf m(\sqrt{a_1}\mathbf 1_{a_1>MJ^2})+o(1)\bigr)\le n\bigl(\frac CJ+o(1)\bigr)\), by (D.2) for \(k=0\), and the number of \(k\le n\) with \(\mathsf G^{k-J-1}\alpha\in\mathcal E^{(J)}\) is \(n(\mathsf m(\mathcal E^{(J)})+o(1))\). For \(J\ge32CK_0\) the set of \(k\) with \(\alpha\in\mathcal E_k\) has lower density \(\ge\frac1{32K_0}\).

Finally take the intersection over \(K_0\in\mathbb N\). \(\square\)

### 5.3 The density of states of the excluded energies

Let \(\alpha\) be irrational and \(N_\lambda(E)=\lim_n\frac1n\#\{\text{eigenvalues}\le E\text{ of }H\text{ restricted to }\{1,\dots,n\}\}\) (Dirichlet conditions) the integrated density of states; it does not depend on \((x,y)\). \(N_0(2\cos\kappa)=1-\frac\kappa\pi\).

**Lemma 5.2.** In the situation of Theorem U let \(\alpha\) be irrational. There is a constant \(C'=C'(M,\rho,A_1,c_0)\) such that, if \(\eta_0\) is small enough (depending on the same parameters),
\[
|N_\lambda(E)-N_0(E)|\le C'\,\frac\eta q\qquad\text{for every }E=2\cos\kappa\text{ with }\sin\kappa\ge c_0,\ \|2q\kappa/\pi\|\ge\rho .
\]

*Proof.* The reductions of 5.1 are compatible with the statement (\(N_\lambda\) is continuous, \(N_\lambda(-E)=1-N_\lambda(E)\), and \(N_\lambda\) does not change under \(\alpha\to-\alpha\); the same holds for \(N_0\)). Let \(\tau=0\), and let \(\psi\) be the real solution of \(H\psi=E\psi\) with \(\psi(0)=0,\psi(1)=1\). In 2.3 of [D], \(u_n=(a_n,\bar a_n)\), \(a_n\ne0\), and \(\psi(n)=2|a_n|\cos(\kappa n+\varphi_n)\), \(\psi(n+1)=2|a_n|\cos(\kappa(n+1)+\varphi_n)\), \(\varphi_n=\arg a_n\).

*Sturm.* Since \(|W_n|\le\frac{C\lambda}{c_0}\) is small, we can choose the branches with \(|\varphi_n-\varphi_{n-1}|\le\frac{C\lambda}{c_0}<\frac\pi4\). The numbers \(\kappa(n+1)+\varphi_n\) and \(\kappa(n+1)+\varphi_{n+1}\) are phases of the same number \(\psi(n+1)\); they differ by less than \(\pi\), so they lie in the same interval between two consecutive zeros of the cosine (or both at the same zero). Hence from \(n\) to \(n+1\) the sequence \(\psi\) changes its sign if and only if a zero of the cosine lies between \(\kappa n+\varphi_n\) and \(\kappa(n+1)+\varphi_{n}\), and the number of sign changes of \(\psi\) on \(\{1,\dots,n+1\}\) is \(\frac1\pi(\kappa n+\varphi_{n+1}-\varphi_1)+O(1)\). By Sturm's theorem it is, up to \(O(1)\), the number of eigenvalues \(>E\) of \(H\) on \(\{1,\dots,n\}\). So
\[
N_\lambda(E)-N_0(E)=-\frac1\pi\lim_{n\to\infty}\frac{\varphi_n}n. \tag{D.3}
\]
It remains to show that \(\varphi\) changes by at most \(C'\) over a cell. (A cell has \(\ell+O(q)\) sites and \(\frac1\ell=\frac\eta q\).)

*Blocks.* If \(u=(a,\bar a)^T\) and \(Y\) is a matrix with \(|Y|\le\frac14\), then the first component of \((1+Y)u\) is \(a(1+w)\), \(|w|\le\sqrt2|Y|\), so its argument differs from \(\arg a\) by at most \(3|Y|\). By Lemma C.1, \(|P_J-1|\le C_*\sqrt\eta\) for *all* initial pieces \(J\) of a block. So \(\varphi\) stays within \(C_*\sqrt\eta\) of its value before the block, and there is no hidden winding inside of a block. In particular \(\varphi\) changes by at most \(C_*\sqrt\eta\cdot(\frac{2T}{\sqrt\eta}+1)\le C'\) in a window (\(T\) is fixed as in 5.1).

*Between the windows.* On an interval \(\mathcal H\) let \(w_m=(1+V_m)(1-Q_m)u\), \(u=(a,\bar a)^T\) the vector after the block \(m\). For \(T\ge C_*\) and small \(\eta\) we have \(|w_m-u|\le\frac1{10}|u|\). So the first component of \(w_m\) is not 0, its argument differs from \(\arg a\) by less than \(\frac12\), and \(|w_m|\le3|(w_m)_1|\). By Step 3 of C.4, \(w_m=(1-id_m\sigma_3+E_m^{(3)})w_{m-1}\). So the argument of \((w_m)_1\) changes by \(-d_m+O(d_m^2+|E_m^{(3)}|)\), and over \(\mathcal H\) by \(-\sum_{\mathcal H}d_m+O(C_*)\). The sums over single intervals are of size \(\log\frac1\eta\), but their total over the six intervals is bounded: with \(d_m=\frac{\delta^2}8[\cot\pi(\varrho-u_m)+\cot\pi(\varrho+u_m)]\), \(u_m=\eta(m-\frac12-c'_K)\) and \(\delta^2=s^2\eta\), Step 4 of C.4 gives
\[
\sum_{\text{all }\mathcal H}d_m=\frac{s^2}8\int_{\mathcal V}\bigl[\cot\pi(\varrho-u)+\cot\pi(\varrho+u)\bigr]du+O\Bigl(C_*\frac{\sqrt\eta}T\Bigr),\quad \mathcal V=\bigl[-\tfrac12,\tfrac12\bigr]\setminus\bigcup_{b\in\{0,\pm\varrho\}}[b-T\sqrt\eta,b+T\sqrt\eta],
\]
and the principal value of \(\int\cot\pi(\varrho\mp u)du\) over a period is 0. The interval around the pole is symmetric and contributes 0 to the principal value; on the two other intervals the cotangent is at most \(\frac C\rho\). So the integral is \(O(\frac{T\sqrt\eta}\rho)\). Altogether \(\varphi\) changes by at most \(C'\) over a cell. \(\square\)

**Lemma 5.3 (excluded energies).** In the situation of Lemma 5.2 let \(\mathcal X=\mathcal X_\rho(q)\cup\{E\in[-2,2]:\sin\kappa<c_0\}\), \(\mathcal X_\rho(q)=\{2\cos\kappa:\|2q\kappa/\pi\|<\rho\}\). Then \(\mathcal X\) is a union of at most \(2q+3\) intervals,
\[
|\mathcal X|\le4\pi\rho+4c_0^2,\qquad N_\lambda\bigl(\mathbb R\setminus([-2,2]\setminus\mathcal X)\bigr)\le4\rho+c_0+C''\eta,\qquad C''=C''(M,\rho,A_1,c_0).
\]
Here \(N_\lambda(\cdot)\) is the density of states measure of \(H\).

*Proof.* \(|\mathcal X_\rho(q)|\le2\cdot|\{\kappa\in[0,\pi]:\|2q\kappa/\pi\|<\rho\}|=4\pi\rho\), and \(2-2\sqrt{1-c_0^2}\le2c_0^2\) for each edge. Let \(\kappa_1\) be the smallest \(\kappa\ge\arcsin c_0\) with \(\|2q\kappa/\pi\|\ge\rho\); \(\kappa_1\le\frac\pi2c_0+\frac{\pi\rho}q\). By Lemma 5.2 at \(\kappa_1\), \(N_\lambda((2\cos\kappa_1,\infty))\le\frac{\kappa_1}\pi+C'\frac\eta q\le\frac{c_0}2+\frac\rho q+C'\frac\eta q\), and the same for \((-\infty,-2\cos\kappa_1)\). The rest of \(\mathcal X\) consists of at most \(2q+1\) open intervals \(\{2\cos\kappa:|\kappa-\frac{\pi j}{2q}|<\frac{\pi\rho}{2q}\}\) between \(\pm2\cos\kappa_1\). At their end points \(\|2q\kappa/\pi\|=\rho\), so Lemma 5.2 applies there, and each has \(N_\lambda\)-measure at most \(\frac\rho q+2C'\frac\eta q\). As \(j=0\) and \(j=2q\) belong to the edges, the sum is at most \(2\rho+4C'\eta\). \(\square\)

(The min-max argument of [D] for the density of states needs \(q\sqrt\lambda\to0\), which is not available here. Lemma 5.2 replaces it.)

### 5.4 Almost every frequency

**Corollary V.** There is a set \(\mathcal G\subset\mathbb R\) of frequencies of full Lebesgue measure with the following property. For every \(\alpha\in\mathcal G\) and every \(\mu\in(0,\frac12)\) there is a sequence of intervals \(J_k=[\lambda_k,\lambda_k/\mu]\), \(\lambda_k\to0\), and for each \(k\) a set \(\mathcal X^{(k)}\subset[-2,2]\), a finite union of intervals of total length at most \(\mu\), such that for all \(\lambda\in J_k\)
\[
(1-\mu)L_*(E)\le L_{\alpha,\lambda}(E)\le(1+\mu)L_*(E)\qquad\text{for all }E\in[-2,2]\setminus\mathcal X^{(k)},
\]
and the energies in \([-2,2]\setminus\mathcal X^{(k)}\) carry at least the part \(1-\mu\) of the density of states of \(H_{\alpha,\lambda}\). For almost every \((x,y)\), \(H\) has no absolutely continuous spectrum in \([-2,2]\setminus\mathcal X^{(k)}\).
Moreover \(\bigcup_kJ_k\) can be chosen with positive lower logarithmic density at 0: \(\displaystyle\liminf_{t\to0}\frac1{\log(1/t)}\int_t^1\mathbf 1_{\bigcup J_k}(\lambda)\frac{d\lambda}\lambda>0\).

*Proof.* \(L\), \(L_*\) and the density of states are 1-periodic in \(\alpha\). Let \(\mathcal G\) be the set of irrational \(\alpha\) with \(\alpha-\lfloor\alpha\rfloor\) in the full measure set of Lemma 5.1 and \(\frac1k\log q_k\to\frac{\pi^2}{12\log2}\) (Lévy's theorem). Given \(\mu\), choose \(A_\mu\ge A_0\) with \(C_0\frac{\log A}A\le\mu\) for \(A\ge A_\mu\), \(A_1=\frac{A_\mu}\mu\), \(\rho=\frac\mu{40}\), \(c_0=\frac\mu4\), \(M=14\). Let \(K_0\ge\frac1{\eta_0}\), with \(\eta_0\) small enough for Theorem U, for Lemma 5.2 and for \(C''\eta_0\le\frac\mu4\). For each \(k\) as in Lemma 5.1 put \(\varepsilon_k=|\alpha-\frac{p_k}{q_k}|\), \(\lambda_k=A_\mu\sqrt{q_k\varepsilon_k}\) and \(\mathcal X^{(k)}=\mathcal X\) of Lemma 5.3 for \(q=q_k\). Then \(\lambda_k\le A_\mu q_k^{-1/2}\to0\). Theorem U with \(\frac pq=\frac{p_k}{q_k}\) applies to all \(\lambda\in J_k\) (these are the \(\lambda=A\sqrt{q_k\varepsilon_k}\) with \(A_\mu\le A\le A_1\)) and gives the bounds for \(L\). By Lemma 5.3, \(|\mathcal X^{(k)}|\le\frac{4\pi\mu}{40}+\frac{\mu^2}4\le\mu\), and the complement of \([-2,2]\setminus\mathcal X^{(k)}\) in \(\mathbb R\) has density of states measure at most \(\frac\mu{10}+\frac\mu4+\frac\mu4\le\mu\). The statement on the absolutely continuous spectrum is the theorem of Ishii and Pastur, as in [D].

*Density.* We have \(\frac1{2q_{k+1}}<q_k\varepsilon_k<\frac1{q_{k+1}}\). So \(\log\frac1\lambda=\frac12\log q_{k+1}+O(C_\mu)\) for \(\lambda\in J_k\), and since \(q_{k+2}\ge2q_k\), each \(\lambda\) is in at most \(C_\mu\) of the intervals \(J_k\). For \(t\to0\) let \(n\) be the largest integer with \(\frac12\log q_{n+1}\le\log\frac1t-C_\mu\); then \(n\ge c\log\frac1t\) with an absolute \(c>0\) for small \(t\), by Lévy's theorem. All \(J_k\) with \(k\le n\) are in \([t,\infty)\) and all but finitely many are in \((0,1]\). Their number among \(k\le n\) is at least \(c_\mu n\) by Lemma 5.1. So the integral is at least \(\frac{\log(1/\mu)}{C_\mu}(c_\mu n-C)\). \(\square\)

### 5.5 What is not claimed

- Not all small \(\lambda\) for a given \(\alpha\): only the couplings \(\lambda\asymp q_{k+1}^{-1/2}\) at those scales \(k\) where \(a_{k+1}\ge K_0\) is large and the digits before are not too large. For \(\alpha\) with all partial quotients below \(1/\eta_0\) (for example the golden mean) nothing is proved.
- Nothing at the energies of \(\mathcal X^{(k)}\), in particular at \(E=0\) and near \(\pm2\).
- No value for \(\eta_0\), and nothing on localization.
- The class \(\mathcal C_M\) is probably not necessary for Theorem U (see 6), but the proof of Lemma C.1 needs it: for \(p=1\) the intermediate bounds (A.3), (A.4) are false at the scales \(N\approx\sqrt q\).

## 6. Part E: numerical tests (floating point, not part of the proof)

Programs and outputs are in `uniform/`; phases are exact integers mod \(2^{64}\) or exact residues mod \(q\).

**E.1 Quadratic sums, (A.3) and (A.4)** (`test_sums.py`, \(\eta=\frac1{64}\)). For all intervals \(I\subset\{0,\dots,q-1\}\) of length \(N=2^k\le q\) and 12 random \((x,\beta,\beta',\sigma,\sigma')\): maxima of \(\mathsf r_1=|\sum_I|/(\sqrt N\Lambda(N))\) and \(\mathsf r_2=|\text{iterated sum}|/(N\Lambda(N)^2)\) over all \(N\).

| \(p/q\) | type | \(\max\mathsf r_1\) | \(\max\mathsf r_2\) |
|---|---|---|---|
| 89/144, 987/1597, 10946/17711 | golden | 1.72, 1.30, 1.61 | 1.38, 1.04, 1.13 |
| 876/23809 (\(a_1=27\)), 8385/15403, 707/1538 | class, \(M=2\) | 1.23, 0.96, 1.16 | 0.92, 0.66, 0.88 |
| 13361/14652, 3050/4857, 2615/7654 | class, \(M=5\) | 1.28, 1.41, 1.15 | 0.69, 0.89, 0.67 |
| 1/4001, 2000/4001 | outside of the class | 1.56, 1.60 | 1.30, 1.13 |

The maxima are at \(N\approx q\) in the class, and there is no growth with \(q\). Outside of the class the maxima are at \(N\approx\sqrt q\). (The random \(\beta,\beta'\) do not search for the worst case. For \(p=1\) the worst case is \(|\sum_I|\approx N\) for \(N\le\sqrt q\), which contradicts (A.3) for large \(q\).)

Adversarial search (`test_adversarial.py`: local maximization over \((x,\beta,\beta')\), started at random points and at the coherent lines \(\beta+\beta'\equiv-\sigma a_0\alpha\) of case (c3); \(N=16,64,256,1024\)): in the class (987/1597, 10946/17711, 3050/4857, 876/23809) \(\mathsf r_1\le1.25\) and \(\mathsf r_2\le1.18\), the largest values at \(N\) close to \(q\). For \(p=1\), \(q=17711\): \(\mathsf r_1=2.06\), \(\mathsf r_2=3.44\) at \(N=256\).

**E.2 One block, (C.2)** (`audit-bulk/B/own_block_scales.py`, made for my audit of [D]). \(\eta=10^{-3}\), \(s=2.5\), 600 random blocks. The maxima over all scales \(N=2^j\le q\) of \(|X_J|/(\delta(\frac Nq)^{1/2})\), \(|\mathbb X_J|/(\delta^2\frac Nq)\) and \(|P_J-1-X_J-\mathbb X_J|/(\delta^3(\frac Nq)^{3/2})\): 3.1, 3.2, 2.2 for 6765/10946 and 3.4, 3.1, 2.3 for 28657/46368. For \(p=1\), \(q=10946\) they are 11.4, 45.6, 122 (at \(N\approx\sqrt q\)).

**E.3 The identity (C.6) and Lemma C.5** (`check_identity.py`, `test_drift.py`). (C.6): 400 random cases, maximal relative deviation \(2\cdot10^{-10}\). Lemma C.5 for real blocks (with \(\alpha\), not \(p/q\)), 60 random blocks per line, \(r(m)\ge3\eta^{-1/2}\): the deviation from \(-id_m\sigma_3\), divided by \(\delta^2(\eta+\frac1r+\frac1{\eta r^2})\), is at most 0.12 in all cases (\(q=13\) to \(23809\), \(\eta=10^{-3},10^{-4},10^{-5}\)). The median of the deviation divided by \(|d_m|\) is \(1.8\)–\(2.8\cdot10^{-3}\), \(2.0\)–\(2.7\cdot10^{-4}\), \(1.5\)–\(3.0\cdot10^{-5}\) for these \(\eta\) and \(p\ne1\), with no trend in \(q\).

**E.4 The cell matrix, Lemma C.6** (`test_cell_uniform.py`). Relative error \(\|\prod P_m-\mathcal T_K^\infty\|/\|\mathcal T_K^\infty\|\), where \(\mathcal T_K^\infty\) is the limit \(T\to\infty\) in closed form (the formula of my audit report); \(A=5\), \(\tau=0.4\), 8 random \((x,y,K,\kappa)\), \(\varrho\in[0.1,0.4]\); median / maximum.

| \(q\) | \(p\) | \(\eta=10^{-2}\) | \(\eta=10^{-3}\) | \(\eta=10^{-4}\) |
|---|---|---|---|---|
| 1 | 0 | 0.85 / 1.84 | 0.23 / 0.65 | 0.065 / 0.117 |
| 13 | 8 | 1.31 / 4.36 | 0.35 / 0.96 | 0.148 / 0.281 |
| 144 | 89 | 0.68 / 4.78 | 0.26 / 1.09 | 0.119 / 0.175 |
| 1597 | 987 | 1.30 / 2.93 | 0.28 / 0.73 | 0.115 / 0.193 |
| 4181 | 2584 | 1.59 / 4.13 | 0.32 / 1.48 | 0.081 / 0.209 |
| 4857 | 3050 | 1.67 / 10.4 | 0.25 / 0.57 | 0.073 / 0.213 |
| 17711 | 10946 | 1.38 / 15.1 | 0.30 / 0.77 | – |
| 23809 | 876 | 1.33 / 2.54 | 0.39 / 2.48 | – |
| 4001 | 1 | 1.54 / 3.15 | 0.26 / 0.95 | 0.118 / 0.227 |

The errors decrease like \(\sqrt\eta\) up to a logarithm and do not grow with \(q\). The line \(p=1\) suggests that Theorem U is true without the condition \(p/q\in\mathcal C_M\).

**E.5 Density of states, Lemma 5.2** (`test_dos.c`, Sturm's count). \(\varrho\in\{0.05,0.25,0.45,0.95\}\), \(A=5\) (for \(q=1\): \(s=2.5\)). Maximum of \(|N_\lambda-N_0|\frac q\eta\) over these energies (the resolution of the count is 1/(number of cells)):

| \(q\) | 1 | 13 | 144 | 1597 | 4181 | 23809 |
|---|---|---|---|---|---|---|
| \(\eta=10^{-2}\) | 0.37 | 0.26 | 0.33 | 0.32 | 0.26 | 0.43 |
| \(\eta=10^{-3}\) | 0.09 | 0.06 | 0.12 | 0.12 | 0.23 | 0.10 |

**E.6 Lyapunov exponent** (`lyap5.*`, programs `own_lyap`, `own_predict.py` of my audit). \(\ell L=L/(q\varepsilon)\) from a direct iteration, against the value from the limit \(T\to\infty\) of the product structure; \(\kappa\approx0.3\pi,\varrho=0.3\) and \(\kappa\approx0.42\pi,\varrho=0.12\) (for \(q=1\) the same \(\varrho\), \(s=2.245,4.489\)); standard errors in brackets.

| \(p/q\), \(\eta\) | \(A=4,\varrho=0.3\) | \(A=4,\varrho=0.12\) | \(A=8,\varrho=0.3\) | \(A=8,\varrho=0.12\) |
|---|---|---|---|---|
| 0/1, \(10^{-3}\) | 1.495(1) / 1.454 | 1.184(4) / 1.163 | 5.176(5) / 5.089 | 5.264(6) / 4.979 |
| 89/144, \(10^{-3}\) | 1.554(21) / 1.459 | 1.027(25) / 0.905 | 6.097(25) / 6.191 | 4.083(36) / 4.396 |
| 2584/4181, \(10^{-3}\) | 1.53(8) / 1.49 | 0.99(5) / 0.90 | 6.23(11) / 6.27 | 4.09(10) / 4.34 |
| 3050/4857, \(10^{-3}\) | 1.57(7) / 1.65 | 1.07(6) / 0.90 | 5.73(9) / 5.80 | 4.29(11) / 4.32 |
| 10946/17711, \(3\cdot10^{-3}\) | 1.53(6) / 1.50 | 1.20(9) / 1.27 | 6.06(15) / 6.29 | **5.24(17) / 4.19** |
| 876/23809, \(3\cdot10^{-3}\) | 1.42(10) / 1.54 | 0.85(7) / 0.91 | 5.91(16) / 5.80 | 3.98(18) / 4.24 |

The value in bold deviates from the limit formula by 6 standard errors. It is an effect of finite \(\eta\) (\(\varrho/\sqrt\eta=2.2\), so the three resonances are not well separated), and it is *the same for \(q=1\)*: with the same \(s,\varrho\), the same \(\chi'\) mod \(2\pi\) and \(\eta=2.96\cdot10^{-3}\) one gets 5.295(16) for \(q=1\) and 5.471(31) for 89/144; a longer run for 10946/17711 gives 5.280(87) (`check_outlier.py`). So also the corrections at finite \(\eta\) do not depend visibly on \(q\).

**E.7 Good convergents, Lemma 5.1** (`test_convergents.py`). For one random \(\alpha\) with 20000 partial quotients the fraction of \(k\) with \(\frac{p_k}{q_k}\in\mathcal C_{14}\), \(a_{k+1}\ge K_0\) is 0.119, 0.0128, 0.00136 for \(K_0=10,100,1000\), that is about \(0.9/(K_0\log2)\).

## 7. For the referee

The steps where an error would do most damage, in my opinion:

1. Proposition A.4, case (c3) (opposite signs, close to the diagonal): sum over \(b\) first, and count once for all scales \(D_1<D_2\). Also the claim that regions a and b reduce to region c or to a form without mixed term.
2. Lemma 1.2 with \(\mathsf a(L)\) and its use for \(L\asymp D\), and Lemma 1.3 (why the growth \((1+j)^2\) of the class costs only \(\Lambda^2\) and is absorbed by the geometric sums over scales).
3. The order of choices in Lemma B.1 (\(C_p\) before \(\omega_0\)).
4. Lemma C.4 and the cancellation of \(|g_\nu|^2\) and of the real parts in Lemma C.5.
5. Step 3 of Lemma C.6: \(|V_m|\) must decay in \(r(m)\); a bound \(C_*/T\) alone would not be summable.
6. Lemma 5.2: no hidden winding inside of a block (this uses \(|P_J-1|\le C_*\sqrt\eta\) for *all* initial pieces \(J\)), and the cancellation of the logarithms \(\sum_{\mathcal H}d_m\).
7. That Lemmas 3, 4 and Section 5 of [D] use nothing else about \(q\) and \(\varepsilon\) than what is listed in 5.1.

No literature search was made for this file. The remarks on literature in Section 8 of [D] and in my audit report apply.
