<!-- Blind reconstruction for P027. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-e208e518-7a1a-556e-bf65-524d74844f8d) that saw only
the statement, not our proof; final message of 11:32 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

## 0. The statement

Written into this file on Tue Dec 22 11:11:25 UTC 2026 (`date -u`), copied word for word from the task:

> THE STATEMENT (it may be true or false; find out which)
>
> Notation. T is the unit circle with normalised Lebesgue measure, C(T) the space of complex continuous functions on T with the maximum norm, A(D) the disc algebra, seen as the closed linear span of 1, z, z^2, ... in C(T). B(l^2) is the space of bounded linear operators on the Hilbert space l^2 with the operator norm; B(C^N, C^m) is the space of m x N matrices with the operator norm between Euclidean spaces. "Operator" = bounded linear operator between Banach spaces.
>
> Theorem. There is a bounded linear operator u : A(D) -> B(l^2) that has no extension to a bounded linear operator C(T) -> B(l^2). More precisely, there is an absolute constant c > 0, and for every n >= 1 there are natural numbers N, m and a linear operator u_n : A(D) -> B(C^N, C^m) with ||u_n|| <= 1 such that every bounded linear operator U : C(T) -> B(C^N, C^m) with U(f) = u_n(f) for all f in A(D) satisfies ||U|| >= c n^{1/4} (1 + log n)^{-1/2} - 2.
>
> Background, true and well known: every bounded operator from A(D) into a Banach space of finite cotype extends to C(T) (Bourgain 1984), and so does every operator into l^infinity (Hahn-Banach). B(l^2) contains l^infinity and does not have finite cotype.

Two facts about how independent this is:

- I had already thought the problem through before I created this file. The timestamp shows when the statement was written down, not when the thinking began.
- The task text itself helped. The shape of the bound and the list of admissible theorems (Riesz products, Gaussian vectors, Paley) pointed to the type of construction.

I opened no file of the repository, ran no git command, made no web search and used no sub-agent.

## 1. Answer

**The theorem is true, both sentences.** I prove slightly more: for every \(n\ge1\) there are \(N,m\) and \(u_n\) with \(\|u_n\|\le1\) such that every bounded extension \(U:C(T)\to B(\mathbb C^N,\mathbb C^m)\) satisfies

\[
\|U\|\ \ge\ \tfrac1{80}\,n^{1/3}(1+\log n)^{-1/2}-\tfrac2{15}. \tag{1}
\]

Since \(n^{1/3}\ge n^{1/4}\) and \(2/15\le2\), this contains the stated inequality with \(c=1/80\).

**Idea.** For \(1\le N\le m\) let \(X\) be \(\mathbb C^m\) with the norm \(\max(\|a\|_\infty,\,N^{-1/2}\|a\|_2)\). Up to a factor of order \((1+\log(m/N))^{1/2}\), \(X\) is a complemented subspace of \(B(\mathbb C^N,\mathbb C^m)\) (Lemmas 3 and 4). Take a function \(\rho\) on \(T\) and send \(f\) to the values of \(f*\rho\) at the \(m\)-th roots of unity.

- The sup part of the norm is controlled by \(\|\rho\|_1\).
- The \(\ell_2\) part is controlled by the Fourier coefficients of \(\rho\), and for \(f\in A(D)\) only those at \(q\ge0\) matter.

I choose \(\rho\) as an averaged Riesz product with \(\|\rho\|_1\le2\) whose coefficients at all \(q\ge0\) are much smaller than those at \(-3,-9,\dots,-3^n\) (Lemma 2). On \(C(T)\) each half of the norm can be handled by an extension of its own. One extension that handles both halves has to change \(\rho\) by a function whose coefficients live on \(q<0\) and nearly cancel these \(n\) coefficients. By Paley's inequality, the \(L^1\) norm of such a function is at least of order \(\sqrt n\) times their size.

## 2. Conventions and textbook theorems used

- \(dt\) is normalised Lebesgue measure on \(T\), \(L^p=L^p(T,dt)\), and \(\hat g(q)=\int_T g(w)\,w^{-q}\,dt(w)\) for \(q\in\mathbb Z\).
- \(H^1\) and \(H^2\) are the spaces of \(h\in L^1\), respectively \(h\in L^2\), with \(\hat h(q)=0\) for all \(q<0\).
- \(\lambda_k=3^k\) for \(k\ge1\).
- Inner products are linear in the first variable, \(|x|\) is the Euclidean norm, \(e_1,\dots,e_m\) is the standard basis of \(\mathbb C^m\), and \(\log\) is the natural logarithm.
- For a trigonometric polynomial \(\rho\) and \(f\in C(T)\), \((f*\rho)(z)=\int_T f(z\bar w)\rho(w)\,dt(w)=\sum_q\hat f(q)\hat\rho(q)z^q\), a finite sum.

Textbook theorems (see W. Rudin, *Real and Complex Analysis*, Chapters 6 and 17):

- **(T1) Riesz representation.** The dual of \(C(T)\) is the space \(M(T)\) of complex Borel measures with the total variation norm.
- **(T2) F. and M. Riesz.** If \(\sigma\in M(T)\) and \(\int z^q\,d\sigma=0\) for \(q=1,2,3,\dots\), then \(\sigma\) is absolutely continuous with respect to \(dt\).
- **(T3) Factorisation.** Every \(h\in H^1\) is a product \(h=g_1g_2\) with \(g_1,g_2\in H^2\) and \(\|g_1\|_2^2=\|g_2\|_2^2=\|h\|_1\).

Remark C, which the theorem does not need, also uses Bernstein's inequality and the Hahn–Banach theorem.

## 3. Three lemmas

**Lemma 1 (Paley's inequality, constant 2).** For every \(h\in H^1\): \(\big(\sum_{k\ge1}|\hat h(\lambda_k)|^2\big)^{1/2}\le2\|h\|_1\).

*Proof.* Write \(h=g_1g_2\) as in (T3). Then \(\|g_1\|_2\|g_2\|_2=\|h\|_1\) and \(\hat h(\lambda_k)=\sum_{j=0}^{\lambda_k}\hat g_1(j)\,\hat g_2(\lambda_k-j)\). Put \(I_k=[\lambda_k/2,\lambda_k]\). These intervals are pairwise disjoint, because \(\lambda_{k+1}/2=\frac32\lambda_k>\lambda_k\). For \(0\le j\le\lambda_k\) at least one of \(j\) and \(\lambda_k-j\) lies in \(I_k\). By Cauchy–Schwarz,

\[
|\hat h(\lambda_k)|\le A_k\|g_2\|_2+\|g_1\|_2B_k,\qquad A_k^2=\sum_{j\in I_k}|\hat g_1(j)|^2,\quad B_k^2=\sum_{j\in I_k}|\hat g_2(j)|^2 .
\]

By disjointness \(\sum_kA_k^2\le\|g_1\|_2^2\) and \(\sum_kB_k^2\le\|g_2\|_2^2\). The triangle inequality in \(\ell^2\) gives the bound \(2\|g_1\|_2\|g_2\|_2=2\|h\|_1\). ∎

**Lemma 2 (the kernel).** Let \(n\ge1\), \(0<\varepsilon\le1\) and \(\Delta=\lambda_1+\dots+\lambda_n\). There is a trigonometric polynomial \(\rho\) with frequencies in \([-\Delta,\Delta]\) such that

- (a) \(\|\rho\|_1\le2\);
- (b) \(\hat\rho(-\lambda_k)=\varepsilon\) for \(k=1,\dots,n\);
- (c) \(|\hat\rho(q)|\le\varepsilon^3/4\) for every \(q\ge0\).

*Proof.* For \(w\in W=\{-1,0,1\}^n\) put \(|w|=\sum_k|w_k|\), \(s(w)=\sum_kw_k\) and \(q(w)=\sum_kw_k\lambda_k\).

*The map \(q\) is injective on \(W\).* Suppose \(q(w)=q(w')\) with \(w\ne w'\), and let \(K\) be the largest index with \(w_K\ne w'_K\). Then \(3^K\le|w_K-w'_K|\,3^K=\big|\sum_{k<K}(w_k-w'_k)3^k\big|\le2\sum_{k=1}^{K-1}3^k=3^K-3\), a contradiction.

For \(\zeta\in T\) let

\[
R_\zeta(z)=\prod_{k=1}^n\big(1+\varepsilon\,\mathrm{Re}(\zeta z^{\lambda_k})\big)=\prod_{k=1}^n\Big(1+\tfrac\varepsilon2\zeta z^{\lambda_k}+\tfrac\varepsilon2\bar\zeta z^{-\lambda_k}\Big)=\sum_{w\in W}(\varepsilon/2)^{|w|}\,\zeta^{s(w)}z^{q(w)} .
\]

Since \(\varepsilon\le1\), \(R_\zeta\ge0\). By injectivity \(q(w)=0\) only for \(w=0\), so the mean of \(R_\zeta\) is 1 and \(\|R_\zeta\|_1=1\). Define \(\rho(z)=2\int_T\zeta R_\zeta(z)\,dt(\zeta)\). Then (a) holds. Integration over \(\zeta\) keeps exactly the words with \(s(w)=-1\):

\[
\rho(z)=2\sum_{w\in W,\ s(w)=-1}(\varepsilon/2)^{|w|}z^{q(w)} .
\]

By injectivity, \(\hat\rho(q(w))=2(\varepsilon/2)^{|w|}\) for these \(w\), and all other coefficients are 0. If \(s(w)=-1\), then \(|w|\) is odd. The case \(|w|=1\) means \(w=-e_k\) for some \(k\), so \(q(w)=-\lambda_k<0\) with coefficient \(\varepsilon\); this is (b). In all other cases \(|w|\ge3\), and the coefficient is at most \(2(\varepsilon/2)^3=\varepsilon^3/4\); this gives (c). ∎

**Lemma 3 (random unit vectors).** For integers \(1\le N\le m\) there are unit vectors \(g_1,\dots,g_m\in\mathbb C^N\) such that for all \(x\in\mathbb C^N\) and all real \(b_1,\dots,b_m\) with \(0\le b_j\le1\) and \(\sum_jb_j\le N\):

\[
\sum_{j=1}^mb_j|\langle x,g_j\rangle|^2\le48\,(1+\log(m/N))\,|x|^2 .
\]

*Proof.* *(i) An exponential moment.* Let \(\omega\) be uniformly distributed on the unit sphere of \(\mathbb C^N\) and \(|x|=1\). Then \(E\exp(\frac N2|\langle x,\omega\rangle|^2)\le2\). To see this, let \(\gamma\) be a standard complex Gaussian vector in \(\mathbb C^N\) (independent coordinates, \(E|\gamma_i|^2=1\)). By unitary invariance \(\gamma=|\gamma|\,\omega\) with \(|\gamma|\) and \(\omega\) independent and \(\omega\) uniform. The variable \(|\langle x,\gamma\rangle|^2\) is exponential with mean 1, so \(E|\langle x,\gamma\rangle|^{2p}=p!\). The variable \(|\gamma|^2\) has the Gamma distribution with parameter \(N\), so \(E|\gamma|^{2p}=N(N+1)\cdots(N+p-1)\ge N^p\). By independence \(E|\langle x,\gamma\rangle|^{2p}=E|\gamma|^{2p}\cdot E|\langle x,\omega\rangle|^{2p}\). Hence \(E|\langle x,\omega\rangle|^{2p}\le p!\,N^{-p}\), and the exponential series gives \(E\exp(\frac N2|\langle x,\omega\rangle|^2)\le\sum_{p\ge0}2^{-p}=2\).

*(ii) Sets of size \(N\).* Let \(g_1,\dots,g_m\) be independent and uniform on the sphere, and put \(\tau=12+2\log(m/N)\). For a fixed set \(S\subset\{1,\dots,m\}\) with \(|S|=N\) and a fixed unit vector \(x\), Markov's inequality and (i) give

\[
P\Big(\sum_{j\in S}|\langle x,g_j\rangle|^2\ge\tau\Big)\le e^{-N\tau/2}\,2^N .
\]

Let \(\mathcal N\) be a maximal subset of the unit sphere of \(\mathbb C^N=\mathbb R^{2N}\) whose points have mutual distance at least \(1/2\). Every unit vector is within \(1/2\) of a point of \(\mathcal N\). The balls of radius \(1/4\) around the points of \(\mathcal N\) have disjoint interiors and lie in the ball of radius \(5/4\), so \(|\mathcal N|\le5^{2N}=25^N\). The number of sets \(S\) is \(\binom mN\le(em/N)^N\). So the probability that \(\sum_{j\in S}|\langle x,g_j\rangle|^2\ge\tau\) for some \(S\) and some \(x\in\mathcal N\) is at most

\[
\Big(\frac{em}N\cdot25\cdot2\cdot e^{-6-\log(m/N)}\Big)^N=(50\,e^{-5})^N<1 .
\]

Fix vectors \(g_j\) for which this event does not occur. For \(|S|=N\) let \(A_Sx=(\langle x,g_j\rangle)_{j\in S}\). For a unit vector \(x\) choose \(x'\in\mathcal N\) with \(|x-x'|\le1/2\). Then \(|A_Sx|\le|A_Sx'|+\frac12\|A_S\|\le\tau^{1/2}+\frac12\|A_S\|\), hence \(\|A_S\|\le2\tau^{1/2}\) and \(\|A_S\|^2\le4\tau=48+8\log(m/N)\le48(1+\log(m/N))\).

*(iii) General weights.* Fix \(x\), put \(t_j=|\langle x,g_j\rangle|^2\), let \(S\) be a set of \(N\) indices carrying the \(N\) largest \(t_j\), and \(t_*=\min_{j\in S}t_j\). Then

\[
\sum_jb_jt_j-\sum_{j\in S}t_j=\sum_{j\notin S}b_jt_j-\sum_{j\in S}(1-b_j)t_j\le t_*\Big(\sum_{j\notin S}b_j-\sum_{j\in S}(1-b_j)\Big)=t_*\Big(\sum_jb_j-N\Big)\le0 .
\]

So \(\sum_jb_jt_j\le\|A_S\|^2|x|^2\), and (ii) finishes the proof. ∎

## 4. The step that uses B(C^N, C^m)

Fix \(1\le N\le m\), vectors \(g_j\) as in Lemma 3, and \(L=\big(48(1+\log(m/N))\big)^{1/2}\). For \(a\in\mathbb C^m\) and \(B\in B(\mathbb C^N,\mathbb C^m)\) define

\[
V_a\in B(\mathbb C^N,\mathbb C^m),\quad V_ax=\big(a_j\langle x,g_j\rangle\big)_{j=1}^m,\qquad\qquad Q(B)=\big(\langle Bg_j,e_j\rangle\big)_{j=1}^m\in\mathbb C^m .
\]

**Lemma 4.**

- (a) If \(M>0\), \(|a_j|\le M\) for all \(j\) and \(\sum_j|a_j|^2\le M^2N\), then \(\|V_a\|\le ML\).
- (b) \(Q(V_a)=a\).
- (c) \(|Q(B)_j|\le\|B\|\) for every \(j\), and \(\sum_j|Q(B)_j|^2\le N\|B\|^2\).

*Proof.* (a) \(|V_ax|^2=M^2\sum_j\frac{|a_j|^2}{M^2}|\langle x,g_j\rangle|^2\le M^2L^2|x|^2\), by Lemma 3 with \(b_j=|a_j|^2/M^2\).

(b) \(\langle V_ag_j,e_j\rangle=a_j\langle g_j,g_j\rangle=a_j\).

(c) The first claim holds because \(|g_j|=|e_j|=1\). For the second, \(|\langle Bg_j,e_j\rangle|=|\langle g_j,B^*e_j\rangle|\le|B^*e_j|\). So the sum is at most \(\sum_j|B^*e_j|^2\), which is the squared Hilbert–Schmidt norm of \(B\). That norm is also the sum of the squared lengths of the \(N\) columns of \(B\), and each column has length at most \(\|B\|\). ∎

## 5. The main proposition

**Proposition 5.** Let \(n\ge1\), let \(\rho\) be a trigonometric polynomial with frequencies in \([-\Delta,\Delta]\), and let \(0<\eta\le M\) and \(\kappa\ge0\) be such that

\[
\|\rho\|_1\le M,\qquad|\hat\rho(q)|\le\eta\ \text{ for all }q\ge0,\qquad|\hat\rho(-\lambda_k)|\ge\kappa\ \text{ for }k=1,\dots,n .
\]

Take an integer \(m>\Delta\) with \(m\ge M^2/\eta^2\), and let \(N=\lceil m\eta^2/M^2\rceil\). Then \(1\le N\le m\) and

\[
m\eta^2/M^2\le N\le2m\eta^2/M^2 . \tag{2}
\]

Let \(g_j,L,V_a,Q\) be as in Section 4, \(\omega=e^{2\pi i/m}\), and for \(f\in A(D)\)

\[
a(f)=\big((f*\rho)(\omega^j)\big)_{j=1}^m\in\mathbb C^m,\qquad u(f)=\frac1{ML}V_{a(f)} .
\]

Then \(u:A(D)\to B(\mathbb C^N,\mathbb C^m)\) is linear with \(\|u\|\le1\), and every bounded linear \(U:C(T)\to B(\mathbb C^N,\mathbb C^m)\) that extends \(u\) satisfies

\[
\sqrt n\,\big(\kappa-\sqrt2\,\eta L\|U\|\big)\le2M\big(1+L\|U\|\big). \tag{3}
\]

Moreover \(48\le L^2\le48\,(1+2\log(M/\eta))\).

*Proof.* The bounds for \(L\) follow from \(1\le m/N\le M^2/\eta^2\).

**Step 1: \(\|u\|\le1\).** Linearity is clear. Let \(f\in A(D)\) with \(\|f\|_\infty\le1\). First, \(|a_j(f)|\le\|\rho\|_1\le M\). Second, \(\hat f(q)=0\) for \(q<0\), so \(f*\rho=\sum_{q=0}^{\Delta}\hat f(q)\hat\rho(q)z^q\). Since \(m>\Delta\), the functions \(j\mapsto\omega^{jq}\), \(0\le q\le\Delta\), are orthogonal on \(\{1,\dots,m\}\). Hence

\[
\sum_{j=1}^m|a_j(f)|^2=m\sum_{q=0}^{\Delta}|\hat f(q)\hat\rho(q)|^2\le m\eta^2\|f\|_2^2\le m\eta^2\le M^2N .
\]

By Lemma 4(a), \(\|V_{a(f)}\|\le ML\), so \(\|u(f)\|\le1\).

**Step 2: coordinates of an extension.** Let \(U\) be an extension and \(K=\|U\|\). For \(f\in C(T)\) put \(b(f)=ML\cdot Q(U(f))\in\mathbb C^m\), which is linear in \(f\). By Lemma 4(b), \(b(f)=a(f)\) for \(f\in A(D)\). By Lemma 4(c), for all \(f\in C(T)\),

\[
\max_j|b_j(f)|\le MLK\|f\|_\infty,\qquad\Big(\sum_j|b_j(f)|^2\Big)^{1/2}\le\sqrt N\,MLK\|f\|_\infty . \tag{4}
\]

**Step 3: averaging.** For \(f\in C(T)\) let \(f_j(z)=f(\omega^{-j}z)\) and \(\beta(f)=\frac1m\sum_{j=1}^mb_j(f_j)\). By (4), \(\beta\) is a bounded functional on \(C(T)\) with \(\|\beta\|\le MLK\).

If \(f\in A(D)\), then \(f_j\in A(D)\) and \(b_j(f_j)=a_j(f_j)=\int f(\omega^{-j}\omega^j\bar w)\rho(w)\,dt(w)\) for every \(j\). Therefore

\[
\beta(f)=\int_Tf(\bar w)\rho(w)\,dt(w)\qquad(f\in A(D)). \tag{5}
\]

If \(f=z^q\) with any \(q\in\mathbb Z\), then \(f_j=\omega^{-jq}z^q\). By Cauchy–Schwarz, (4) and (2),

\[
|\beta(z^q)|\le\frac1m\sum_j|b_j(z^q)|\le m^{-1/2}\Big(\sum_j|b_j(z^q)|^2\Big)^{1/2}\le(N/m)^{1/2}MLK\le\sqrt2\,\eta LK . \tag{6}
\]

**Step 4: F. and M. Riesz, and Paley.** Let \(\sigma\in M(T)\) represent the functional \(f\mapsto\beta(f)-\int f(\bar w)\rho(w)\,dt(w)\) on \(C(T)\). Then \(\|\sigma\|\le MLK+M\), and by (5) \(\int z^q\,d\sigma=0\) for all \(q\ge0\). By (T2), \(d\sigma=h\,dt\) with \(h\in L^1\). Since \(\hat h(-q)=\int hz^q\,dt=0\) for \(q\ge0\), we have \(h\in H^1\), and \(\|h\|_1\le M(1+LK)\). For \(k\le n\),

\[
\hat h(\lambda_k)=\int z^{-\lambda_k}\,d\sigma=\beta(z^{-\lambda_k})-\int_Tw^{\lambda_k}\rho(w)\,dt(w)=\beta(z^{-\lambda_k})-\hat\rho(-\lambda_k),
\]

so \(|\hat h(\lambda_k)|\ge\kappa-\sqrt2\,\eta LK\) by (6). If the right-hand side is negative, (3) is trivial. Otherwise Lemma 1 gives

\[
\sqrt n\,(\kappa-\sqrt2\,\eta LK)\le\Big(\sum_{k=1}^n|\hat h(\lambda_k)|^2\Big)^{1/2}\le2\|h\|_1\le2M(1+LK),
\]

which is (3). ∎

## 6. Proof of the theorem

**Second sentence.** Let \(n\ge1\) and take \(\rho\) from Lemma 2 with \(\varepsilon=n^{-1/6}\). Proposition 5 applies with

\[
M=2,\qquad\kappa=n^{-1/6},\qquad\eta=\varepsilon^3/4=\tfrac14n^{-1/2} .
\]

Let \(u_n\) be the operator \(u\) it provides, and let \(U\) be a bounded extension with \(K=\|U\|\). Then (3) reads \(n^{1/3}-\frac{\sqrt2}4LK\le4+4LK\). As \(4+\frac{\sqrt2}4<5\), this gives

\[
LK\ge\tfrac15\,(n^{1/3}-4),
\]

which is trivial if \(n^{1/3}<4\). Here \(M/\eta=8n^{1/2}\), so \(L^2\le48(1+2\log8+\log n)\le48(1+2\log 8)(1+\log n)\le256(1+\log n)\), that is \(L\le16(1+\log n)^{1/2}\). Also \(L\ge\sqrt{48}>6\). Dividing by \(L\),

\[
\|U\|\ \ge\ \frac{n^{1/3}}{5L}-\frac4{5L}\ \ge\ \frac{n^{1/3}}{80\,(1+\log n)^{1/2}}-\frac2{15}\ \ge\ \frac1{80}\,n^{1/4}(1+\log n)^{-1/2}-2 .
\]

This is (1) and the stated inequality with \(c=1/80\).

**First sentence.** Let \(u_n:A(D)\to B(\mathbb C^{N_n},\mathbb C^{m_n})\), \(n=1,2,\dots\), be these operators. Put \(H=\bigoplus_n\mathbb C^{N_n}\) and \(H'=\bigoplus_n\mathbb C^{m_n}\) (Hilbert sums). Both are separable and infinite dimensional, so \(B(H,H')\) can be identified with \(B(\ell^2)\) by unitary maps. The operator \(u(f)=\bigoplus_nu_n(f)\) satisfies \(\|u(f)\|=\sup_n\|u_n(f)\|\le\|f\|_\infty\).

Suppose \(U:C(T)\to B(H,H')\) is a bounded extension of \(u\). Let \(J_n:\mathbb C^{N_n}\to H\) be the inclusion and \(P_n:H'\to\mathbb C^{m_n}\) the orthogonal projection. Then \(f\mapsto P_nU(f)J_n\) is a bounded extension of \(u_n\) with norm at most \(\|U\|\). By (1), \(\|U\|\ge\frac1{80}n^{1/3}(1+\log n)^{-1/2}-\frac2{15}\) for every \(n\). The right-hand side tends to infinity, a contradiction. So \(u\) has no bounded extension. ∎

## 7. Remarks (not needed for the theorem)

**A. An upper bound for the same operators.** Choose \(m>2\Delta\) in addition. The formula \(U_0(f)=\frac1{ML}V_{a(f)}\) then defines an extension of \(u_n\) to all of \(C(T)\), and \(\|U_0\|\le4n^{1/3}\). Indeed all coefficients of \(\rho\) are at most \(\varepsilon\), so \(|a_j(f)|\le2\|f\|_\infty\) and \(\sum_j|a_j(f)|^2\le m\varepsilon^2\|f\|_\infty^2\). With \(M'=2\varepsilon/\eta\ge2\) we have \(M'^2N\ge m\varepsilon^2\). Lemma 4(a) with \(M'\) in place of \(M\) gives \(\|V_{a(f)}\|\le M'L\|f\|_\infty\), so \(\|U_0\|\le M'/M=\varepsilon/\eta=4n^{1/3}\). For these \(u_n\) the bound (1) is therefore sharp up to a factor \(C(1+\log n)^{1/2}\).

**B. The exponent 1/4.** Without the average over \(\zeta\) one can use \(\rho=R_1-iR_2-(1-i)\) with \(R_1=\prod_k(1+\varepsilon\,\mathrm{Re}\,z^{\lambda_k})\) and \(R_2=\prod_k(1+\varepsilon\,\mathrm{Im}\,z^{\lambda_k})\). Then \(M=4\), \(\kappa=\varepsilon\), \(\eta=\varepsilon^2/2\), and \(\varepsilon=n^{-1/4}\) gives exactly the power \(n^{1/4}\) of the statement. The average over \(\zeta\) also removes the words of length 2, which gives \(n^{1/3}\).

**C. The power 1/2 up to logarithms.** For every \(n\ge1\) one can choose \(u_n\) such that every extension satisfies \(\|U\|\ge\frac1{160}n^{1/2}(1+\log n)^{-3/2}-\frac2{15}\).

*Proof.* Let \(r=\lceil\log_2(2n)\rceil\ge1\). Bernstein's inequality gives \(|p'(0)|\le r\max_{[-1,1]}|p|\) for polynomials \(p\) of degree at most \(r\). By Hahn–Banach and Riesz representation there is a complex measure \(\theta\) on \([-1,1]\) with \(\|\theta\|\le r\), \(\int s\,d\theta(s)=1\), and \(\int s^l\,d\theta(s)=0\) for \(0\le l\le r\), \(l\ne1\). Put

\[
\rho(z)=2\int_{[-1,1]}\int_T\zeta\prod_{k=1}^n\big(1+s\,\mathrm{Re}(\zeta z^{\lambda_k})\big)\,dt(\zeta)\,d\theta(s) .
\]

As in Lemma 2, \(\|\rho\|_1\le2r\), and \(\hat\rho(q(w))=2^{1-|w|}\int s^{|w|}\,d\theta(s)\) if \(s(w)=-1\), while all other coefficients vanish. So \(\hat\rho(-\lambda_k)=1\). For \(|w|\ge3\) the coefficient is 0 if \(|w|\le r\), and at most \(2^{-r}r\) if \(|w|>r\). Proposition 5 applies with \(M=2r\), \(\kappa=1\), \(\eta=r2^{-r}\).

Since \(2^{-r}\le1/(2n)\), we have \(\sqrt{2n}\,\eta\le r\), and (3) gives \(LK\ge(\sqrt n-4r)/(5r)\). Further, \(r\le2+\log_2n\le2(1+\log n)\) and \(L^2\le48(1+2\log(2^{r+1}))\le256(1+\log n)\), while \(L>6\). Dividing by \(L\) gives the claim. ∎

## 8. The proof read as a hostile referee

1. **Signs.** Everything depends on \(\rho\) being small at \(q\ge0\) and large at \(-\lambda_k\). In (5), \(f=z^q\) gives \(\int\bar w^q\rho\,dt=\hat\rho(q)\), not \(\hat\rho(-q)\). In Step 4, \(\hat h(\lambda_k)\) involves \(\beta\) and \(\rho\) at \(-\lambda_k\), where \(\rho\) is large. I also tested this numerically with a random extension (Section 9).
2. **No hidden assumption on \(U\).** \(U\) is an arbitrary bounded linear extension. The average in Step 3 is a finite sum, so there is no question of measurability or weak limits. Complete boundedness is not used.
3. **Role of \(m>\Delta\).** It makes \(\sum_j|(f*\rho)(\omega^j)|^2=m\|f*\rho\|_2^2\) exact. For smaller \(m\), different frequencies could coincide modulo \(m\). Rounding \(N\) up costs only the factor \(\sqrt2\) in (6).
4. **Union bound in Lemma 3.** All three counts are \(N\)-th powers, with base \(50e^{-5}<0.34\), so the bound holds for every \(N\ge1\) and every \(m\ge N\). Part (iii) needs \(N\) to be an integer, which it is.
5. **(3) is neither empty nor contradictory.** It has content because \(\sqrt n\,\kappa=n^{1/3}\) grows while \(M=2\) and \(\sqrt n\,\eta=1/4\) stay bounded. It does not prove too much, because Remark A gives an extension with norm at most \(4n^{1/3}\).
6. **Small \(n\).** For \(n=1,2\) the kernel has no coefficient at \(q\ge0\), so \(u_n=0\). This is consistent, because the right-hand side of (1) is negative there.
7. **Paley's inequality.** It is applied to \(h\), whose coefficients vanish at all \(q\le0\), and not to \(\rho\) or \(\beta\), for which it would be false.
8. **First known positive result: target \(\ell^\infty\).** The step that uses \(B(\mathbb C^N,\mathbb C^m)\) is Lemma 4. The space \(X\) of Section 1 also embeds isometrically into \(\ell^\infty\), and there the operator extends without loss by Hahn–Banach. The extension then takes values outside \(X\), and there is no analogue of the map \(Q\) with the second estimate in Lemma 4(c). So the second half of (4) is missing, (6) fails, and no contradiction arises: \(f\mapsto f*\rho\) itself is a good extension for the sup norm.
9. **Second known positive result: finite cotype.** The vectors supported on \(N\) fixed coordinates form an isometric copy of \(\ell_\infty^N\) in \(X\), and \(N\ge m\eta^2/M^2>\Delta/(64n)\to\infty\). So \(X\) does not embed uniformly into a space of finite cotype, and Lemma 4(a) has no analogue there. If only the \(\ell_2\) half of the norm is kept, the first half of (4) is missing. The operator then does extend without loss, by \(f\mapsto f*\rho_+\) with \(\rho_+=\sum_{q\ge0}\hat\rho(q)z^q\).
10. **Summary of 8 and 9.** Each half of the norm has its own good extension, \(f*\rho\) for the sup half and \(f*\rho_+\) for the \(\ell_2\) half. The proof shows that no single extension serves both. \(B(\ell^2)\) is a target in which both halves can be imposed at once and read off again from an arbitrary extension.

## 9. Numerical checks (Python with numpy and scipy; the proof does not depend on them)

- **Lemma 2**, \(n=1,\dots,6\), \(\varepsilon=n^{-1/6}\): the coefficients agree with the formula up to \(4\cdot10^{-16}\), and \(\|\rho\|_1\le1.42\). The maximum over \(q\ge0\) is 0 for \(n\le2\) and \(\varepsilon^3/4\) for \(n\ge3\).
- **Lemma 1** (bound 2): the largest ratio over 400 random products \(g_1g_2\) was 0.89. In the dual form, the Hankel matrices with symbol \(\sum_kx_kz^{3^k}\), \(|x|=1\), had norm at most 1.34 for \(n\le10\).
- **Lemma 3**, seven pairs \((N,m)\) up to \((32,32000)\): a heuristic maximisation over \(x\) found at most \(1.84\,(1+\log(m/N))\), against the proven constant 48. The exponential moment in (i) stayed below 2.
- **Proposition 5**, \(n=3\), \((N,m)=(3,400)\) and \((16,3000)\), with an extension given by random matrices on the negative frequencies: \(\beta(z^q)=\hat\rho(q)\) for \(q\ge0\) up to \(2\cdot10^{-14}\). The \(\ell_2\) bound in (4) and the bound (6) held in every case.
- **Constants** in Section 6 and Remark C: checked for \(n\) from 1 to \(10^{40}\).
- **Is the effect visible at small size?** Not with the kernels of the proof. For \(n=3,\dots,6\) and \(\varepsilon=n^{-1/6}\) the convolution operator extends without loss, up to the computed accuracy of 0.2 percent. The explicit bound (1) is positive only from about \(n=5\cdot10^4\) on, so these runs neither confirm nor contradict the growth. A crude random search over real coefficient sequences of degree at most 12 also found nothing.
- **A structured search did find it.** I used kernels \(z^{-r}p(z)^2\) with \(p\) a polynomial of degree \(r\) without zeros in the disc, on a discretised circle. The norm of the target was scaled so that the operator on \(A(D)\) has norm 1. The dual lower bounds for the norm of the best extension were 1.0003, 1.008, 1.021, 1.031, 1.058, 1.052 for \(r=6,8,12,16,24,32\). So simultaneous extension already costs something at small size. The growth to infinity rests on the proof alone.

## 10. Verdict

VERDICT: RECONSTRUCTED
