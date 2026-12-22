# P191: for the parameter-free NLS on the circle, "most" small data cannot be replaced by "all" (Gevrey and analytic norms)

Curated by Paata Ivanisvili

**Status: SOLVED-CLAIM (for the item "all (not most) data for equations without parameters" of sheet P191, nonlinearities with \(\varphi''(0)\ne0\)); not audited, not reconstructed.** Written by an AI worker (Grok Build), 22 December 2026. The numerical experiments in section 8 are sanity checks and are not used in the proofs.

## 0. Results

\(\mathbb T=\mathbb R/2\pi\mathbb Z\). \(\varphi\) is a real-valued function, real analytic in a neighbourhood of \(0\in\mathbb R\), and
\[
iu_t+u_{xx}=\varphi(|u|^2)u,\qquad x\in\mathbb T. \tag{NLS}
\]
\(u_n=\frac1{2\pi}\int_{\mathbb T}u\,e^{-inx}dx\) are the Fourier coefficients. For \(a>0\), \(0<s\le1\), \(1\le p\le\infty\) let
\[
\|u\|_{a,s,p}=\big\|(e^{a|n|^s}u_n)_{n\in\mathbb Z}\big\|_{\ell^p(\mathbb Z)}
\]
(\(s=1\): analytic norms, \(s<1\): Gevrey norms). All unstable data below are trigonometric polynomials with at most 8 non-zero coefficients, and the growth is seen in one Fourier coefficient which is zero at time 0. If a norm is infinite, a lower bound for it is regarded as true.

**Theorem 1.** Let \(\varphi''(0)\ne0\), \(a>0\), \(0<s\le1\), \(1\le p\le\infty\), \(\|\cdot\|=\|\cdot\|_{a,s,p}\).

(i) For every \(A>1\) and \(\delta>0\) there is \(\varepsilon_0>0\) such that for every \(0<\varepsilon\le\varepsilon_0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|\le\varepsilon\) whose solution satisfies \(\|u(t)\|\ge A\varepsilon\) for some \(0<t\le\varepsilon^{-4-\delta}\).

(ii) For every \(B>0\) there are \(C,\varepsilon_0>0\) such that for every \(0<\varepsilon\le\varepsilon_0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|\le\varepsilon\) whose solution satisfies \(\|u(t)\|\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-C}\).

(iii) If \(\varphi'(0)=0\), then in (i) the time \(\varepsilon^{-4-\delta}\) can be replaced by \(C\varepsilon^{-4}\), with \(C=C(A,a,s,\varphi)\).

(iv) Loss of regularity does not help: let \(\xi_s=1+2^{1/s}\) and \(\vartheta_s=\big(\frac{\xi_s^2-\xi_s}{\xi_s^2-\xi_s+1}\big)^s<1\) (for \(s=1\): \(\vartheta_1=6/7\)). For every \(\vartheta\in(\vartheta_s,1)\) statement (ii) holds with \(\|u_0\|_{a,s,p}\le\varepsilon\) and \(\|u(t)\|_{\vartheta a,s,p}\ge\varepsilon^{-B}\).

So for *all* small data no stability time longer than \(\varepsilon^{-4-\delta}\) is possible, with any constant in front of \(\varepsilon\). The exponent 4 is optimal:

**Theorem 2.** Let \(\varphi\) be real analytic near 0, \(a>0\), \(0<s\le1\), \(\|\cdot\|=\|\cdot\|_{a,s,1}\). For every \(A>1\) there are \(c,\varepsilon_0>0\), depending only on \(\varphi\) and \(A\), such that every \(u_0\) with \(\|u_0\|\le\varepsilon\le\varepsilon_0\) has a solution with \(\|u(t)\|\le A\varepsilon\) for all \(|t|\le c\,\varepsilon^{-4}\).

**Theorem 3 (Dirichlet and Neumann conditions).** Theorem 1 remains true if \(u_0\) is required to be odd (then \(u(t)\) is odd and solves (NLS) on \([0,\pi]\) with \(u(t,0)=u(t,\pi)=0\)), and also if \(u_0\) is required to be even (\(u_x(t,0)=u_x(t,\pi)=0\)).

**Consequence for the "most data" theorems.** Theorem 2.1 of Liu and Xiang (quoted in section 7) gives \(\|u(t)\|\le2\varepsilon\) for \(|t|\le\varepsilon^{-|\ln\varepsilon|^\beta}\), for data in an open set \(\mathcal V\) of almost full measure, in the norm \(\|\cdot\|_{a,s,2}\), \(0<s<1\), when \(\varphi'(0)\ne0\). By Theorem 1(i), if also \(\varphi''(0)\neq0\), the set \(\mathcal V\) cannot be replaced by the full ball, whatever constant is written in place of 2 and even if the time is reduced to \(\varepsilon^{-4-\delta}\).

**Idea.** The resonance of degree six \(\{N,0,0\}\leftrightarrow\{m,n_+,n_-\}\), with \(n_+=K\xi\), \(n_-=K(1-\xi)\), \(m=K(\xi^2-\xi)\), \(N=m+K\) (equal sums, equal sums of squares), has three *low* modes \(0,n_+,n_-\) and two *high* modes \(m,N\). Give the low modes the same amplitude \(\rho\). Then the frequency shifts \(\lambda|v_n|^2\) that come from the cubic term cancel in the resonant combination. Give the mode \(m\) the amplitude \(\eta\) (that is, most of its share of the weighted norm). On the time scale \(\rho^{-4}\) the mode \(N\) reaches an amplitude comparable to \(\eta\). Its weight is larger than that of \(m\) by \(e^{a(N^s-m^s)}\), and this is a negative power of \(\varepsilon\) when \(K^s\sim\log(1/\varepsilon)\). The frequency shift produced by \(\eta\) is harmless if \(e^{am^s}\ge e^{2aK^s\xi^s}/\varepsilon\), and this can be arranged for every \(s\in(0,1]\) by taking \(\xi\) large.

## 1. The equation in \(\ell^1\) and a normal form

**1.1 Conventions.** Replacing \(u\) by \(e^{i\varphi(0)t}u\) we may assume \(\varphi(0)=0\); this does not change \(|u_n(t)|\). Write
\[
\varphi(y)=\lambda y+\mu y^2+\sum_{j\ge3}\varphi_jy^j,\qquad \lambda=\varphi'(0),\quad\mu=\tfrac12\varphi''(0).
\]
Fix \(r_*\in(0,1]\) such that \(\sum_j|\varphi_j|(2r_*)^{2j}<\infty\). For a sequence \(h=(h_n)_{n\in\mathbb Z}\) let \(|h|=\sum_n|h_n|\) (no weight!). \(C\) denotes constants \(\ge1\) which depend only on \(\varphi\) and may change from line to line, and \(O(X)\) denotes a quantity bounded by \(CX\). **The constants \(C\) never depend on the modes, on \(k,K,\xi\), on \(a,s,p\), nor on the amplitudes.**

**1.2 The equation.** If \(u\) has coefficients \(u_n\) with \(\sum|u_n|<r_*\), then \([\varphi(|u|^2)u]_n\) is given by absolutely convergent sums. Put \(u_n=e^{-in^2t}\tilde h_n\). Then (NLS) is the ordinary differential equation \(i\tilde h_n'=e^{in^2t}[\varphi(|u|^2)u]_n\) in \(\ell^1\). Its right side is continuous in \((t,\tilde h)\) (continuity in \(t\) by dominated convergence), and on every ball \(|\tilde h|\le r<r_*\) it is bounded and Lipschitz in \(\tilde h\), uniformly in \(t\). So for every datum in the ball there is a unique maximal solution, and if its (forward) life time is finite, then \(|\tilde h(t)|\) leaves every ball \(|\tilde h|\le r\), \(r<r_*\). By "solution" we mean this one; for trigonometric polynomials as data it is the usual smooth solution (which has the same coefficients by uniqueness).

The quantity \(M=\sum_n|u_n|^2\) is constant in time, because \(\sum_n\bar u_n[\varphi(|u|^2)u]_n=\frac1{2\pi}\int\varphi(|u|^2)|u|^2dx\) is real.

*Cubic term.* If \(n_1-n_2+n_3=n\), then
\[
\omega:=n^2-n_1^2+n_2^2-n_3^2=2(n-n_1)(n-n_3). \tag{1.1}
\]
\(\omega=0\) means \(n_1=n\) (and then \(n_2=n_3\)) or \(n_3=n\) (and then \(n_1=n_2\)). The sum of \(\tilde h_{n_1}\overline{\tilde h_{n_2}}\tilde h_{n_3}\) over these triples is \((2M-|\tilde h_n|^2)\tilde h_n\). Put \(h_n=e^{2i\lambda Mt}\tilde h_n\), that is
\[
u_n(t)=e^{-in^2t-2i\lambda Mt}\,h_n(t),\qquad |u_n|=|h_n|. \tag{1.2}
\]
All terms of the nonlinearity have one more factor \(u\) than \(\bar u\); so the factor \(e^{2i\lambda Mt}\) drops out and
\[
ih_n'=-\lambda|h_n|^2h_n+\lambda\sum_{(3)}e^{i\omega t}h_{n_1}\bar h_{n_2}h_{n_3}+\mu\sum_{(5)}e^{i\Omega t}h_{n_1}\bar h_{n_2}h_{n_3}\bar h_{n_4}h_{n_5}+P_n . \tag{1.3}
\]
Here \(\sum_{(3)}\) is the sum over \(n_1-n_2+n_3=n\) with \(\omega\ne0\), \(\sum_{(5)}\) is the sum over \(n_1-n_2+n_3-n_4+n_5=n\),
\[
\Omega=n^2-n_1^2+n_2^2-n_3^2+n_4^2-n_5^2 ,
\]
and \(|P|\le C|h|^7\) for \(|h|\le r_*\).

*Invariant subspaces.* If \(h_n(0)=0\) for all \(n\notin k\mathbb Z\) (\(k\ge1\) an integer), then \(h_n(t)=0\) for all \(n\notin k\mathbb Z\), because the right side maps this closed subspace into itself. In the same way \(h_{-n}=-h_n\) for all \(n\) (odd sequences) and \(h_{-n}=h_n\) (even sequences) are preserved.

**1.3 Lemma 1 (normal form by differentiation by parts).** *There are \(r_1\in(0,r_*]\) and \(C\), depending only on \(\varphi\), such that the following holds. Let \(k\ge1\), let \(h\) be a solution of (1.3) on \([0,T]\) with \(h_n=0\) for \(n\notin k\mathbb Z\) and \(|h(t)|\le r_1\). Then there is \(v\in C^1([0,T];\ell^1)\), \(v_n=0\) for \(n\notin k\mathbb Z\), with*
\[
|v(t)-h(t)|\le C|h(t)|^3 , \tag{1.4}
\]
\[
iv_n'=-\lambda|v_n|^2v_n+\sum_{\mathrm{res}}\mu_{n_1\dots n_5}\,v_{n_1}\bar v_{n_2}v_{n_3}\bar v_{n_4}v_{n_5}+R_n,\qquad |R(t)|\le C|h(t)|^7. \tag{1.5}
\]
*The sum is over the "resonant 5-tuples ending at \(n\)", i.e. all \((n_1,\dots,n_5)\in(k\mathbb Z)^5\) with*
\[
n_1-n_2+n_3-n_4+n_5=n,\qquad n_1^2-n_2^2+n_3^2-n_4^2+n_5^2=n^2. \tag{1.6}
\]
*The \(\mu_{n_1\dots n_5}\) are real numbers which do not depend on \(t\), and*
\[
|\mu_{n_1\dots n_5}-\mu|\le C\lambda^2k^{-2}. \tag{1.7}
\]
*If \(h\) is odd (even), then \(v\) is odd (even).*

*Proof.* *Step 1.* Put
\[
D_n=\sum_{(3)}\frac{e^{i\omega t}}{\omega}h_{n_1}\bar h_{n_2}h_{n_3},\qquad g_n=h_n+\lambda D_n .
\]
On \(k\mathbb Z\) the number \(\omega\ne0\) in (1.1) is a multiple of \(2k^2\), so \(|D|\le|h|^3/(2k^2)\). \(D\) is differentiable in \(t\) as an \(\ell^1\)-valued function, and the derivative may be computed term by term: the difference quotients of \(e^{i\omega t}/\omega\) are bounded by 1 (dominated convergence), and \(D\) is a bounded trilinear expression in \(h,\bar h,h\) with \(h\in C^1([0,T];\ell^1)\). Since \(i\bar h'=-\overline{(ih')}\),
\[
ig_n'=ih_n'-\lambda\sum_{(3)}e^{i\omega t}h_{n_1}\bar h_{n_2}h_{n_3}+\lambda\sum_{(3)}\frac{e^{i\omega t}}\omega\Big[(ih'_{n_1})\bar h_{n_2}h_{n_3}-h_{n_1}\overline{(ih'_{n_2})}h_{n_3}+h_{n_1}\bar h_{n_2}(ih'_{n_3})\Big]. \tag{1.8}
\]
By (1.3) \(ih'=\lambda Q+Y\) with \(Q_n=-|h_n|^2h_n+\sum_{(3)}e^{i\omega t}h_{n_1}\bar h_{n_2}h_{n_3}\) and \(|Y|\le C|h|^5\). In the bracket of (1.8) the part \(Y\) contributes \(O(|h|^7)\) in \(\ell^1\). Moreover, with \(h_n=g_n-\lambda D_n\),
\[
-\lambda|h_n|^2h_n=-\lambda|g_n|^2g_n+\lambda^2\big(2|h_n|^2D_n+h_n^2\bar D_n\big)+O_n,\qquad \sum_n|O_n|\le C(|h||D|^2+|D|^3)\le C|h|^7 .
\]
Altogether
\[
ig_n'=-\lambda|g_n|^2g_n+\mu\sum_{(5)}e^{i\Omega t}h_{n_1}\bar h_{n_2}h_{n_3}\bar h_{n_4}h_{n_5}+\lambda^2W_n+O(|h|^7), \tag{1.9}
\]
\[
W_n=2|h_n|^2D_n+h_n^2\bar D_n+\sum_{(3)}\frac{e^{i\omega t}}\omega\Big[Q_{n_1}\bar h_{n_2}h_{n_3}-h_{n_1}\bar Q_{n_2}h_{n_3}+h_{n_1}\bar h_{n_2}Q_{n_3}\Big].
\]

*Claim:* \(W_n=\sum_{(5)}c_{n_1\dots n_5}e^{i\Omega t}h_{n_1}\bar h_{n_2}h_{n_3}\bar h_{n_4}h_{n_5}\) with real \(c_{n_1\dots n_5}\), \(|c_{n_1\dots n_5}|\le5k^{-2}\). Insert the definitions of \(D\) and \(Q\). Every term becomes a real number \(\pm1/\omega\) times a unimodular factor times a product of three factors \(h\) and two factors \(\bar h\), in which (sum of the indices of the \(h\)) minus (sum of the indices of the \(\bar h\)) is \(n\). We have to see that the unimodular factor is \(e^{i\Omega t}\), where \(\Omega=n^2-\sum(\text{indices of }h)^2+\sum(\text{indices of }\bar h)^2\).
 - \(|h_n|^2D_n\): \(h_n\bar h_nh_{n_1}\bar h_{n_2}h_{n_3}\) has \(\Omega=\omega\), the exponent of \(D_n\).
 - \(h_n^2\bar D_n\): \(\bar D_n\) contains \(e^{-i\omega t}\bar h_{n_1}h_{n_2}\bar h_{n_3}\), and \(h_nh_nh_{n_2}\bar h_{n_1}\bar h_{n_3}\) has \(\Omega=n^2-2n^2-n_2^2+n_1^2+n_3^2=-\omega\).
 - \(Q_{n_1}\): the term \(-|h_{n_1}|^2h_{n_1}\) does not change \(\Omega=\omega\). A term \(e^{i\omega't}h_{m_1}\bar h_{m_2}h_{m_3}\) of \(Q_{n_1}\) has \(\omega'=n_1^2-m_1^2+m_2^2-m_3^2\), and the product \(h_{m_1}\bar h_{m_2}h_{m_3}\bar h_{n_2}h_{n_3}\) has \(\Omega=n^2-m_1^2+m_2^2-m_3^2+n_2^2-n_3^2=\omega+\omega'\). The same for \(Q_{n_3}\).
 - \(\bar Q_{n_2}\): a term \(e^{-i\omega't}\bar h_{m_1}h_{m_2}\bar h_{m_3}\), \(\omega'=n_2^2-m_1^2+m_2^2-m_3^2\), gives \(\Omega=n^2-n_1^2-n_3^2-m_2^2+m_1^2+m_3^2=\omega-\omega'\).

 Each of these sums (nine, if \(2|h_n|^2D_n\) is counted twice) attaches to an ordered 5-tuple at most one coefficient, of size at most \(1/(2k^2)\) (after ordering the factors as \(h\bar hh\bar hh\) in the order in which they appear). This proves the claim.

Put \(\mu_{n_1\dots n_5}=\mu+\lambda^2c_{n_1\dots n_5}\). In the terms of degree five of (1.9) we may replace \(h\) by \(g\), because \(|h-g|\le C|h|^3\) and the coefficients are bounded; the error is \(O(|h|^7)\). Hence
\[
ig_n'=-\lambda|g_n|^2g_n+\sum_{(5)}\mu_{n_1\dots n_5}e^{i\Omega t}g_{n_1}\bar g_{n_2}g_{n_3}\bar g_{n_4}g_{n_5}+O(|h|^7). \tag{1.10}
\]

*Step 2.* Put \(v_n=g_n+\sum_{(5),\,\Omega\neq0}\frac{\mu_{n_1\dots n_5}}{\Omega}e^{i\Omega t}g_{n_1}\bar g_{n_2}g_{n_3}\bar g_{n_4}g_{n_5}\). \(\Omega\) is an integer, so \(|\Omega|\ge1\), and \(|v-g|\le C|h|^5\). Differentiating as in Step 1, the terms with \(\Omega\ne0\) in (1.10) cancel, and the terms in which the derivative falls on a factor \(g\) are \(O(|h|^4|g'|)=O(|h|^7)\), since \(|g'|\le C|h|^3\) by (1.10). Finally \(|g_n|^2g_n\) and the products of degree five in \(g\) may be replaced by the same expressions in \(v\), with an error \(O(|h|^2|v-g|)=O(|h|^7)\) in \(\ell^1\). For \(\Omega=0\) the conditions are exactly (1.6). This gives (1.5), and (1.4) is clear from \(|D|\le C|h|^3\).

*Symmetry.* \(\omega\), \(\Omega\) and the coefficients are unchanged if all indices change sign. So the maps \(h\mapsto g\mapsto v\) commute with the reflection \(n\mapsto-n\) and with multiplication by \(-1\). \(\square\)

**1.4 Moduli.** The term \(-\lambda|v_n|^2v_n\) only turns the phase. Put \(\theta_n(t)=\lambda\int_0^t|v_n|^2\). Then (1.5) gives
\[
i\big(e^{-i\theta_n}v_n\big)'=e^{-i\theta_n}\Big(\sum_{\rm res}\mu_{n_1\dots n_5}v_{n_1}\bar v_{n_2}v_{n_3}\bar v_{n_4}v_{n_5}+R_n\Big). \tag{1.11}
\]
In particular \(|v_n(t)|\le|v_n(0)|+\int_0^t(|\text{resonant sum}_n|+|R_n|)\).

## 2. Arithmetic

**Lemma 2.** *Let \(\xi\ge3\) be a real number, \(X=\{0,\xi,1-\xi\}\), \(m=\xi^2-\xi\), \(N=m+1\).*

*(a) Let \(n_1,\dots,n_6\) be real numbers with*
\[
n_1+n_3+n_5=n_2+n_4+n_6,\qquad n_1^2+n_3^2+n_5^2=n_2^2+n_4^2+n_6^2 ,
\]
*and suppose that at least five of the six lie in \(X\). Then \(\{n_1,n_3,n_5\}=\{n_2,n_4,n_6\}\) as multisets. In particular all six lie in \(X\).*

*(b) Let \(n_1-n_2+n_3-n_4+n_5=N\), where exactly one of \(n_1,\dots,n_5\) equals \(m\) and the other four lie in \(X\). Then \(n_2=n_4=0\), and \((n_1,n_3,n_5)\) is one of the six permutations of \((m,\xi,1-\xi)\). Conversely these six 5-tuples satisfy also \(n_1^2-n_2^2+n_3^2-n_4^2+n_5^2=N^2\).*

Note that \(m\ge2\xi>\xi=\max X\), so \(m,N\notin X\).

*Proof of (a).* Let \(\mathcal P=\{n_1,n_3,n_5\}\), \(\mathcal Q=\{n_2,n_4,n_6\}\) (multisets). The assumptions are symmetric in the two sides, so we may assume \(\mathcal P\subset X\) and that two elements of \(\mathcal Q\) lie in \(X\). If \(\mathcal P\) and \(\mathcal Q\) have a common element, remove it from both. The remaining pairs \(\{p,p'\}\), \(\{q,q'\}\) have the same sum and the same sum of squares, hence the same product, hence they are equal. So suppose that \(\mathcal P\) and \(\mathcal Q\) have no common element.

 - \(\mathcal P=\{x,x,x\}\). Then \(\sum_{q\in\mathcal Q}(q-x)^2=3x^2-2x\cdot3x+3x^2=0\), so \(\mathcal Q=\{x,x,x\}\), a contradiction.
 - \(\mathcal P=\{x,x,y\}\), \(x\ne y\). The two elements of \(\mathcal Q\) in \(X\) are both equal to the third element \(z\) of \(X\), so \(\mathcal Q=\{z,z,n\}\). Put \(p=x-z\ne0\), \(q=y-z\), \(r=n-z\). Then \(2p+q=r\) and \(2p^2+q^2=r^2\). So \(2p^2+4pq=0\), \(p=-2q\), i.e. \(x+2y=3z\). For the six arrangements of \(0,\xi,1-\xi\) this reads:
   \(z=0\): \(\xi+2(1-\xi)=0\), \(\xi=2\), or \((1-\xi)+2\xi=0\), \(\xi=-1\);
   \(z=\xi\): \(2(1-\xi)=3\xi\), \(\xi=\frac25\), or \(1-\xi=3\xi\), \(\xi=\frac14\);
   \(z=1-\xi\): \(2\xi=3-3\xi\), \(\xi=\frac35\), or \(\xi=3-3\xi\), \(\xi=\frac34\).
   None of these is possible for \(\xi\ge3\).
 - \(\mathcal P=\{0,\xi,1-\xi\}\). Then two elements of \(\mathcal Q\) lie in \(X=\mathcal P\), a contradiction.

*Proof of (b).* Suppose first \(n_2=m\) or \(n_4=m\). Then \(n_1+n_3+n_5=N+m+x\) with \(x\in X\). The left side is at most \(3\xi\), and the right side is at least \(2\xi^2-2\xi+1+(1-\xi)\). But \(2\xi^2-3\xi+2-3\xi=2\xi(\xi-3)+2>0\), a contradiction. So \(m\) is one of \(n_1,n_3,n_5\). Let \(z,w\in X\) be the two others; then \(z+w=1+n_2+n_4\). Let \(\alpha,\beta\) be the numbers of entries equal to \(\xi\) and to \(1-\xi\) in the pair \((z,w)\), and \(\alpha',\beta'\) the same numbers for \((n_2,n_4)\). With \(P=\alpha-\alpha'\), \(Q=\beta-\beta'\) we get \(P\xi+Q(1-\xi)=1\), i.e. \((P-Q)\xi=1-Q\), where \(|Q|\le2\).
 If \(P=Q\), then \(P=Q=1\), so \(\alpha\ge1\), \(\beta\ge1\), and since \(\alpha+\beta\le2\) we have \(\alpha=\beta=1\), \(\alpha'=\beta'=0\). This is the assertion.
 If \(P\ne Q\), then \(|1-Q|\ge\xi\ge3\) with \(|Q|\le2\) gives \(Q=-2\), and then \((P-Q)\xi=3\) gives \(P-Q=1\), \(P=-1\). But \(Q=-2\) means \(\beta'=2\), so \(\alpha'=0\) and \(P\ge0\), a contradiction.
 The last statement: \(\xi^2+(1-\xi)^2=2\xi^2-2\xi+1=2m+1=N^2-m^2\). \(\square\)

**Configurations.** Let \(\mathcal S\) be one of the three spaces: all sequences, odd sequences, even sequences. A *configuration* in \(k\mathbb Z\) (for \(\mathcal S\)) consists of finite sets \(X,Y\subset k\mathbb Z\), \(|X|\le6\), \(|Y|\le2\), \(X\cap Y=\emptyset\), a number \(N\in k\mathbb Z\setminus(X\cup Y)\), three elements \(x_0,x_1,x_2\in X\) and \(m\in Y\), such that:

(C1) If \((n_1,\dots,n_5)\) is a resonant 5-tuple ending at \(n\), and at least five of the six numbers \(n_1,\dots,n_5,n\) lie in \(X\), then all six lie in \(X\), and for every \(w\in\mathcal S\) the product \(w_{n_1}\bar w_{n_2}w_{n_3}\bar w_{n_4}w_{n_5}\) equals \(\pm|w_p|^2|w_q|^2w_n\) with some \(p,q\in X\).

(C2) There are exactly six resonant 5-tuples ending at \(N\) with exactly one entry in \(Y\) and four entries in \(X\): \(n_2=n_4=x_0\), and \((n_1,n_3,n_5)\) is a permutation of \((m,x_1,x_2)\).

**Example (periodic case).** Let \(\xi\ge3\) be rational, \(q\ge1\) an integer with \(q\xi\in\mathbb Z\), \(k\ge1\) and \(K=kq^2\). Then
\[
X=\{0,K\xi,K(1-\xi)\},\quad Y=\{m\},\ m=K(\xi^2-\xi),\quad N=m+K,\quad x_0=0,\ x_1=K\xi,\ x_2=K(1-\xi)
\]
is a configuration in \(k\mathbb Z\) for \(\mathcal S\) = all sequences. Indeed all these numbers are multiples of \(k\); the conditions (1.6) are homogeneous, so we may divide all indices by \(K\) and apply Lemma 2. In (C1), \(\{n_1,n_3,n_5\}=\{n_2,n_4,n\}\), so the product is \(|w_{n_2}|^2|w_{n_4}|^2w_n\).

## 3. Transfer of energy to the mode \(N\)

**Proposition 3.** *Let \(\mu\neq0\). There are \(\tau_0,c_0\in(0,1)\) and an integer \(k_0\ge1\), depending only on \(\varphi\) (\(k_0=1\) if \(\lambda=0\)), such that the following holds. Let \(k\ge k_0\), let \((X,Y,N,x_0,x_1,x_2,m)\) be a configuration in \(k\mathbb Z\) for \(\mathcal S\), and let \(\rho,\eta>0\) satisfy*
\[
\rho\le c_0,\qquad \eta\le c_0\rho,\qquad \rho^3\le c_0\eta,\qquad\text{and, if }\lambda\ne0,\quad \eta\le8\rho^2 . \tag{3.1}
\]
*Let \(u_0\in\mathcal S\) have coefficients of modulus \(\rho\) for \(n\in X\), of modulus \(\eta\) for \(n\in Y\), and 0 for all other \(n\). Then the solution of (NLS) with \(u(0)=u_0\) exists on \([0,T]\), \(T=\tau_0\rho^{-4}\), and*
\[
|u_N(T)|\ge4|\mu|\tau_0\,\eta .
\]
*Moreover \(\sum_n\big||u_n(t)|^2-|u_n(0)|^2\big|\le C(\rho^4+\eta^2)\) for \(0\le t\le T\).*

*Proof.* We assume throughout \(\tau_0,c_0\le1\); they are chosen at the end, first \(\tau_0\), then \(c_0\), then \(k_0\). The constants \(C\) do not depend on them. We use \(h\), \(v\), \(R\), \(\theta_n\) from section 1. All sequences are supported on \(k\mathbb Z\) and belong to \(\mathcal S\).

*Step 1 (bounds in \(\ell^1\)).* \(|h(0)|\le6\rho+2\eta\le8\rho\). Let \([0,T_1)\subset[0,T]\) be the maximal interval on which the solution exists and \(|h|<16\rho\); we take \(c_0\) so small that \(16\rho\le r_1/2\). On this interval Lemma 1 applies. By (1.4) \(|v(0)|\le8\rho+C\rho^3\le9\rho\) and \(|v|\le17\rho\) (for \(c_0\) small). Summing the last inequality of 1.4 over \(n\), for \(t<T_1\)
\[
|v(t)|\le9\rho+C\int_0^t(|v|^5+|h|^7)\le9\rho+CT\rho^5=9\rho+C\tau_0\rho\le10\rho ,
\]
if \(C\tau_0\le1\). So \(|h(t)|\le10\rho+C\rho^3\le11\rho\). Hence \(T_1=T\), the solution exists on \([0,T]\), and there \(|h|\le16\rho\), \(|v|\le10\rho\), \(|R|\le C\rho^7\).

*Step 2 (modes outside \(X\)).* Let \(y=\sum_{n\notin X}|v_n|\) and \(z=\sum_{n\notin X\cup Y}|v_n|\). By (C1) every resonant 5-tuple ending at some \(n\notin X\) has at least one entry outside \(X\). So \(\sum_{n\notin X}|\text{resonant sum}_n|\le C|v|^4y\le C\rho^4y\). By 1.4
\[
y(t)\le y(0)+\int_0^t(C\rho^4y+C\rho^7),\qquad y(0)\le2\eta+C\rho^3 .
\]
Since \(T\rho^4=\tau_0\le1\), Gronwall's lemma and \(\rho^3\le\eta\) give \(y\le C(\eta+\rho^3)\le C\eta\) on \([0,T]\). Inserting this once more, and using \(z(0)\le C\rho^3\) (because \(h_n(0)=0\) for \(n\notin X\cup Y\)),
\[
y\le C\eta,\qquad z\le z(0)+\int_0^T(C\rho^4y+C\rho^7)\le C(\tau_0\eta+\rho^3)\qquad\text{on }[0,T]. \tag{3.2}
\]

*Step 3 (modes in \(X\)).* Let \(n\in X\). By (C1) the resonant 5-tuples ending at \(n\) are of two kinds. If all entries lie in \(X\), the product is \(\pm|v_p|^2|v_q|^2v_n\), a real multiple of \(v_n\). Otherwise at least two entries lie outside \(X\) (exactly one is impossible). Hence
\[
iv_n'=\big(-\lambda|v_n|^2+\Theta_n(t)\big)v_n+r_n,\qquad \Theta_n\text{ real},\ |\Theta_n|\le C\rho^4,\qquad |r_n|\le C(\rho^3y^2+\rho^7)\le C(\rho^3\eta^2+\rho^7).
\]
With \(\psi_n(t)=\int_0^t(\lambda|v_n|^2-\Theta_n)\) we have \(|e^{-i\psi_n(t)}v_n(t)-v_n(0)|\le\int_0^T|r_n|\le C\tau_0(\eta^2/\rho+\rho^3)\). Since \(|v_n(0)-h_n(0)|\le C\rho^3\) and \(|h_n(0)|=\rho\),
\[
v_n(t)=e^{i\psi_n(t)}\big(h_n(0)+O(\rho^3+\tau_0\eta^2/\rho)\big),\qquad |v_n(t)|^2=\rho^2+O(\rho^4+\tau_0\eta^2). \tag{3.3}
\]
So \(\psi_n(t)=\lambda\rho^2t+O\big(|\lambda|T(\rho^4+\tau_0\eta^2)\big)+O(T\rho^4)\). By (3.1), \(|\lambda|T\eta^2\le64|\lambda|T\rho^4=64|\lambda|\tau_0\). Hence
\[
\psi_n(t)=\lambda\rho^2t+O(\tau_0),\qquad v_n(t)=e^{i\lambda\rho^2t}\,h_n(0)\,\big(1+O(\tau_0+c_0)\big)\qquad(n\in X,\ 0\le t\le T), \tag{3.4}
\]
where we used \(\rho^2\le c_0\) and \(\eta\le c_0\rho\). **The phase \(e^{i\lambda\rho^2t}\) is the same for all \(n\in X\).**

*Step 4 (modes in \(Y\)).* Let \(n\in Y\). By (1.11), and since every resonant 5-tuple ending at \(n\notin X\) has an entry outside \(X\),
\[
|e^{-i\theta_n(t)}v_n(t)-v_n(0)|\le\int_0^T(C\rho^4y+C\rho^7)\le C\tau_0(\eta+\rho^3).
\]
Here \(|\theta_n|\le|\lambda|Ty^2\le C|\lambda|T\eta^2\le C\tau_0\), and \(v_n(0)=h_n(0)+O(\rho^3)\), \(|h_n(0)|=\eta\). So
\[
v_n(t)=h_n(0)\big(1+O(\tau_0+\rho^3/\eta)\big)=h_n(0)\big(1+O(\tau_0+c_0)\big). \tag{3.5}
\]

*Step 5 (the mode \(N\)).* \(N\notin X\cup Y\). The resonant 5-tuples ending at \(N\) have at least one entry outside \(X\). We split the resonant sum in (1.11) for \(n=N\) into three parts.
 - Exactly one entry outside \(X\), and it lies in \(Y\): by (C2) this part is \(6\mu_*\,v_mv_{x_1}v_{x_2}\bar v_{x_0}^2\), where \(\mu_*\) is the mean of the six coefficients, real, \(|\mu_*-\mu|\le C\lambda^2k^{-2}\).
 - Exactly one entry outside \(X\), and it is not in \(Y\): at most \(C\rho^4z\).
 - At least two entries outside \(X\): at most \(C\rho^3y^2\).

By (3.4), (3.5) the first part equals \(6\mu_*\Gamma(1+O(\tau_0+c_0))\) with the constant \(\Gamma=h_m(0)h_{x_1}(0)h_{x_2}(0)\overline{h_{x_0}(0)}^2\), \(|\Gamma|=\rho^4\eta\), because the phases \(e^{i\lambda\rho^2t}\) cancel (\(1+1-2=0\)). Moreover \(|\theta_N|\le|\lambda|Tz^2\le C|\lambda|T(\eta^2+\rho^6)\le C\tau_0\). Integrating (1.11) from 0 to \(T\), with \(|v_N(0)|\le C\rho^3\) and (3.2),
\[
\big|e^{-i\theta_N(T)}v_N(T)+6i\mu_*\Gamma T\big|\le C\rho^4\eta T(\tau_0+c_0)+CT\big(\rho^4(\tau_0\eta+\rho^3)+\rho^3\eta^2+\rho^7\big)+C\rho^3 .
\]
Now \(\rho^4T=\tau_0\), \(\rho^3\le c_0\eta\), \(\eta\le c_0\rho\). So the right side is at most \(C\tau_0\eta(\tau_0+c_0)+Cc_0\eta\), and since \(|u_N|=|h_N|\ge|v_N|-C\rho^3\),
\[
|u_N(T)|\ge6|\mu_*|\tau_0\eta-C_*\tau_0\eta(\tau_0+c_0)-C_*c_0\eta
\]
with a constant \(C_*\) that depends only on \(\varphi\). Choose \(\tau_0\) so small that Step 1 works and \(C_*\tau_0\le\frac12|\mu|\). Then choose \(c_0\) so small that the requirements \(c_0\) small above hold and \(C_*c_0\le\frac14|\mu|\tau_0\). Then choose \(k_0\) such that \(C\lambda^2k_0^{-2}\le\frac16|\mu|\) in (1.7) (\(k_0=1\) if \(\lambda=0\)). So \(6|\mu_*|\ge5|\mu|\) and \(|u_N(T)|\ge(5-\frac12-\frac14-\frac14)|\mu|\tau_0\eta=4|\mu|\tau_0\eta\).

*Actions.* \(\sum_n||h_n|^2-|v_n|^2|\le|h-v|(|h|+|v|)\le C\rho^4\). For \(n\in X\) use (3.3), and for \(n\notin X\) use \(\sum_{n\notin X}|v_n|^2\le y^2\le C\eta^2\). \(\square\)

*Remark.* The phases of the initial coefficients are arbitrary. The weights \(e^{a|n|^s}\) do not occur in Proposition 3: they only measure the result.

## 4. Proof of Theorem 1

Let \(w_n=e^{a|n|^s}\). Since \(\|\cdot\|_{a,s,p}\le\|\cdot\|_{a,s,1}\) and \(\|u\|_{a,s,p}\ge w_N|u_N|\), it is enough to bound the initial norm for \(p=1\) and to bound \(w_N|u_N(t)|\) from below.

**4.1 The data.** Let \(\xi\ge3\) be rational, \(q,k,K=kq^2,X,m,N\) as in the example of section 2. Put
\[
E=w_{K\xi}=\max_{n\in X}w_n,\qquad \rho=\frac{\varepsilon}{4E},\qquad \eta=\frac{\varepsilon}{4w_m},\qquad u_0=\rho\big(1+e^{iK\xi x}+e^{iK(1-\xi)x}\big)+\eta\,e^{imx}.
\]
Then \(\|u_0\|_{a,s,1}\le3\rho E+\eta w_m=\varepsilon\). Put also
\[
\gamma=(\xi^2-\xi)^s-2\xi^s,\qquad G=(\xi^2-\xi+1)^s-(\xi^2-\xi)^s>0 .
\]
Then
\[
\frac{w_m}{E^2}=e^{aK^s\gamma},\qquad \frac{w_N}{w_m}=e^{aK^sG},
\]
and if Proposition 3 applies, then at the time \(T=\tau_0\rho^{-4}=256\,\tau_0E^4\varepsilon^{-4}\)
\[
w_N|u_N(T)|\ge4|\mu|\tau_0\eta w_N=|\mu|\tau_0\,\varepsilon\,e^{aK^sG}. \tag{4.1}
\]

**4.2 Proof of (i), (ii), (iv).** \(\gamma>0\) if and only if \((\xi-1)^s>2\), i.e. \(\xi>\xi_s=1+2^{1/s}\). Note \(\xi_s\ge3\). Fix a rational \(\xi>\xi_s\) (and \(q\)). Given \(\varepsilon<1\) let \(k\) be the least positive integer with
\[
aK^s\gamma=a(kq^2)^s\gamma\ge\log\tfrac1\varepsilon .
\]
Since \(k^s\le(k-1)^s+1\), we have, with \(C_1=aq^{2s}\gamma\),
\[
\log\tfrac1\varepsilon\le aK^s\gamma\le\log\tfrac1\varepsilon+C_1,\qquad\text{so}\qquad \frac{E^2}\varepsilon\le w_m\le e^{C_1}\frac{E^2}{\varepsilon}. \tag{4.2}
\]
*Check of (3.1):* \(\rho\le\varepsilon\); \(\ \eta/\rho=E/w_m\le\varepsilon/E\le\varepsilon\); \(\ \rho^3/\eta=\varepsilon^2w_m/(16E^3)\le e^{C_1}\varepsilon\); \(\ \eta/\rho^2=4E^2/(\varepsilon w_m)\le4\). As \(\varepsilon\to0\) we have \(k\to\infty\). So for all sufficiently small \(\varepsilon\) Proposition 3 applies. From (4.1) and \(aK^s\ge\gamma^{-1}\log\frac1\varepsilon\)
\[
w_N|u_N(T)|\ge|\mu|\tau_0\,\varepsilon^{1-G/\gamma}. \tag{4.3}
\]
From (4.2) \(E^4=e^{4aK^s\xi^s}\le e^{4C_1\xi^s/\gamma}\varepsilon^{-4\xi^s/\gamma}\), and \(\xi^s/\gamma=1/((\xi-1)^s-2)\). So
\[
T\le C_2\,\varepsilon^{-4-\kappa},\qquad \kappa=\frac4{(\xi-1)^s-2}, \tag{4.4}
\]
with \(C_2\) independent of \(\varepsilon\).

(i) Take an integer \(\xi\) so large that \(\kappa<\delta\). For small \(\varepsilon\) we have \(C_2\varepsilon^{-4-\kappa}\le\varepsilon^{-4-\delta}\) and \(|\mu|\tau_0\varepsilon^{1-G/\gamma}\ge A\varepsilon\).

(ii) Let \(\xi\downarrow\xi_s\) through rational numbers. Then \(\gamma\downarrow0\), and \(G\) tends to a positive limit. So there is a rational \(\xi>\xi_s\) with \(G/\gamma\ge B+2\). By (4.3) the norm at time \(T\) is at least \(|\mu|\tau_0\varepsilon^{-B-1}\ge\varepsilon^{-B}\) for small \(\varepsilon\), and \(T\le C_2\varepsilon^{-4-\kappa}\).

(iv) Let \(G_\vartheta=\vartheta(\xi^2-\xi+1)^s-(\xi^2-\xi)^s\). Then \(e^{\vartheta aN^s}|u_N(T)|\ge4|\mu|\tau_0\eta e^{\vartheta aN^s}=|\mu|\tau_0\varepsilon\,e^{aK^sG_\vartheta}\). At \(\xi=\xi_s\) the number \(G_\vartheta\) is positive exactly when \(\vartheta>\vartheta_s\). So for \(\vartheta>\vartheta_s\) there is a rational \(\xi>\xi_s\) close to \(\xi_s\) with \(G_\vartheta>0\) and \(G_\vartheta/\gamma\ge B+2\), and one concludes as in (ii).

**4.3 Proof of (iii).** Let \(\lambda=0\). Take \(\xi=3\), \(q=1\), \(K=k\): the modes are \(0,3k,-2k\) (amplitude \(\rho\)), \(m=6k\) (amplitude \(\eta\)) and \(N=7k\). Fix \(k\), depending on \(A,a,s,\varphi\), so large that
\[
|\mu|\tau_0e^{ak^s(7^s-6^s)}\ge A,\qquad \frac\eta\rho=\frac E{w_m}=e^{-ak^s(6^s-3^s)}\le c_0 .
\]
Now let \(\varepsilon\to0\) with this fixed \(k\): \(\rho=\varepsilon/(4E)\to0\) and \(\rho^3/\eta=\varepsilon^2w_m/(16E^3)\to0\). The last condition in (3.1) is not needed because \(\lambda=0\), and \(k_0=1\). So Proposition 3 applies for small \(\varepsilon\), and (4.1) gives \(w_N|u_N(T)|\ge A\varepsilon\) with \(T=256\tau_0E^4\varepsilon^{-4}\). \(\square\)

**4.4 Remarks.** (1) *Open sets.* The solution at time \(T\) depends continuously on \(u_0\in\ell^1\). So for each \(\varepsilon\) the unstable data (with \(A\) replaced by any smaller constant) contain a non-empty open set of the ball \(\{\|u_0\|<\varepsilon\}\) (start from \((1-\epsilon')u_0\)-type data, i.e. use Theorem 1 with a slightly smaller \(\varepsilon\)).

(2) *A sharper time.* In (i) one can take \(t\le\varepsilon^{-4}\exp\big(C(\log\frac1\varepsilon)^{1-s/2}\big)\), \(C=C(A,a,s,\varphi)\). Take \(q=1\) and \(\xi=l=\lfloor(c_1\log\frac1\varepsilon)^{1/2}\rfloor\) with a small constant \(c_1=c_1(A,a,s,\varphi)\), and \(k\) as in 4.2 (now \(C_1=a\gamma\le al^{2s}\)). *Gain:* \(G\ge s(l^2-l+1)^{s-1}\ge s\,l^{2s-2}\) and \(\gamma\le l^{2s}\), so \(aK^sG\ge\frac G\gamma\log\frac1\varepsilon\ge s\,l^{-2}\log\frac1\varepsilon\ge s/c_1\), and this is \(\ge\log\frac A{|\mu|\tau_0}\) if \(c_1\) is small. *Check of (3.1):* the first, second and fourth conditions are as before. For the third, \(\rho^3/\eta\le e^{C_1}\varepsilon\) and \(C_1\le a(c_1\log\frac1\varepsilon)^s\le\frac12\log\frac1\varepsilon\) for small \(\varepsilon\), if \(ac_1\le\frac12\). *Size of \(k\):* \(k^s\ge\log\frac1\varepsilon/(al^{2s})\ge(\log\frac1\varepsilon)^{1-s}/(ac_1^s)\ge k_0^s\) if \(c_1\) is small. *Time:* \(\xi^s/\gamma=1/((l-1)^s-2)\le Cl^{-s}\), so \(E^4\le\exp\big(C\,l^{-s}(\log\frac1\varepsilon+C_1)\big)\le\exp\big(C(\log\frac1\varepsilon)^{1-s/2}\big)\).

(3) *Other weights.* Only the ratios \(w_m/E^2\) and \(w_N/w_m\) were used. So (i) and (ii) hold also for the weights \(w_n=e^{\alpha|n|+a|n|^\theta}\), \(\alpha>0\), \(0<\theta<1\) (the analytic spaces in a remark of Liu and Xiang): here \(\log(w_m/E^2)=\alpha K(\xi^2-3\xi)+aK^\theta((\xi^2-\xi)^\theta-2\xi^\theta)\), and for fixed \(\xi>3\) the first term dominates as \(K\to\infty\). If \(\varphi'(0)=0\), then (iii) holds for every weight with \(w_n=w_{-n}\) nondecreasing in \(|n|\) for which there are \(k\) with \(w_{7k}/w_{6k}\) and \(w_{6k}/w_{3k}\) arbitrarily large, for instance \(w_n=\exp\big(a(\log(2+|n|))^b\big)\), \(b>1\).

## 5. Proof of Theorem 2

Let \(w_n=e^{a|n|^s}\) and \(\|h\|=\sum_nw_n|h_n|\). Since \(|n|^s\le\sum_j|n_j|^s\) if \(n=\pm n_1\pm\dots\pm n_j\) (\(0<s\le1\)), \(\|\cdot\|\) is an algebra norm: all estimates of section 1 for \(|\cdot|\) hold for \(\|\cdot\|\) with the same constants. In particular the initial value problem is solved in the weighted space as long as \(\|h\|\) stays small. We use only Step 1 of Lemma 1 with \(k=1\): \(g=h+\lambda D\), \(\|D\|\le\|h\|^3\). By (1.8), (1.3), and since all terms of degree at least five are \(O(\|h\|^5)\),
\[
ig_n'=-\lambda|g_n|^2g_n+Z_n,\qquad \|Z\|\le C\|h\|^5 .
\]
As in 1.4, \(|g_n(t)|\le|g_n(0)|+\int_0^t|Z_n|\), so \(\|g(t)\|\le\|g(0)\|+C\int_0^t\|h\|^5\). Suppose \(\|h(0)\|\le\varepsilon\) and \(\|h\|\le A\varepsilon\) on \([0,t]\). Then
\[
\|h(t)\|\le\|g(t)\|+C(A\varepsilon)^3\le\varepsilon+2C(A\varepsilon)^3+Ct(A\varepsilon)^5 ,
\]
and this is \(<A\varepsilon\) if \(t\le c\varepsilon^{-4}\) with \(c=(A-1)/(2CA^5)\) and \(\varepsilon\) is small. By continuity \(\|h\|\le A\varepsilon\) on \([0,c\varepsilon^{-4}]\). Negative times: \(\overline{u(-t)}\) solves the same equation. \(\square\)

## 6. Dirichlet and Neumann conditions: proof of Theorem 3

We use the same resonance, translated by a number \(\zeta\). For real \(\zeta,\xi\) put
\[
x_0=\zeta,\quad x_1=\xi+\zeta,\quad x_2=1-\xi+\zeta,\quad m=\xi^2-\xi+\zeta,\quad N=m+1 .
\]
Then \(N+2x_0=m+x_1+x_2\) and \(N^2+2x_0^2=m^2+x_1^2+x_2^2\); the second relation is
\[
x_1^2+x_2^2-2x_0^2=(\xi+\zeta)^2+(1-\xi+\zeta)^2-2\zeta^2=2\xi^2-2\xi+1+2\zeta=2m+1=N^2-m^2 . \tag{6.1}
\]
We consider \(0<\zeta<1\), \(\xi\ge3\). Then \(|x_2|=\xi-1-\zeta>0\), \(0<x_0<x_1\), and \(m-x_1=\xi(\xi-2)>0\). Let
\[
X=\{\pm x_0,\pm x_1,\pm x_2\},\qquad Y=\{\pm m\} .
\]

**Lemma 4.** *There are finitely many polynomials \(p_1,\dots,p_J\) in \((\zeta,\xi)\), none of them identically zero, such that the following holds for all \(0<\zeta<1\), \(\xi\ge3\) with \(p_1p_2\cdots p_J(\zeta,\xi)\ne0\).*

*(a) Let \(n_1+n_3+n_5=n_2+n_4+n_6\) and \(n_1^2+n_3^2+n_5^2=n_2^2+n_4^2+n_6^2\), and let at least five of these six real numbers lie in \(X\). Then all six lie in \(X\), and \(\{|n_1|,|n_3|,|n_5|\}=\{|n_2|,|n_4|,|n_6|\}\) as multisets.*

*(b) Let \(n_1-n_2+n_3-n_4+n_5=N\), \(n_1^2-n_2^2+n_3^2-n_4^2+n_5^2=N^2\), where exactly one of \(n_1,\dots,n_5\) lies in \(Y\) and the other four lie in \(X\). Then \(n_2=n_4=x_0\) and \((n_1,n_3,n_5)\) is a permutation of \((m,x_1,x_2)\).*

*Proof.* The map \((\zeta,\xi)\mapsto(x_0,x_1,x_2)\) is an affine bijection of \(\mathbb R^2\) onto the plane \(\Pi=\{x_1+x_2-2x_0=1\}\subset\mathbb R^3\). We use:

(*) *A homogeneous polynomial in \((x_0,x_1,x_2)\) which vanishes on \(\Pi\) is zero.* Indeed it vanishes on all lines through 0 and a point of \(\Pi\), and these fill the dense set \(\{x_1+x_2-2x_0\ne0\}\).

(a) By symmetry we may assume that \(n_1,\dots,n_5\in X\) (exchange the two sides and permute inside a side). So \(n_i=\pm x_{j_i}\) with \(j_i\in\{0,1,2\}\); there are \(6^5\) choices of signs and labels. For each choice write \(n_1-n_2+n_3-n_4+n_5=\sum_je_jx_j\) and \(n_1^2-n_2^2+n_3^2-n_4^2+n_5^2=\sum_jc_jx_j^2\), with integers \(e_j,c_j\), \(c_0+c_1+c_2=1\). The two equations give
\[
p:=\Big(\sum_je_jx_j\Big)^2-\sum_jc_jx_j^2=0 .
\]
\(p\) is a polynomial in \((\zeta,\xi)\). If it is not identically zero, put it on the list. If it is identically zero, then by (*) \(\big(\sum e_jx_j\big)^2=\sum c_jx_j^2\) on \(\mathbb R^3\). So \(e_ie_j=0\) for \(i\ne j\) and \(c_j=e_j^2\ge0\). Since \(\sum c_j=1\), exactly one \(c_j\) equals 1 and the other two are 0. Then \(n_6^2=x_j^2\), so \(n_6=\pm x_j\in X\). And \(c_l=\delta_{lj}\) for all \(l\) says that the label \(l\) occurs among \(n_1,n_3,n_5\) as often as among \(n_2,n_4,n_6\).

(b) Again there are finitely many choices of signs and labels. For each choice consider the polynomials in \((\zeta,\xi)\)
\[
p'=N-(n_1-n_2+n_3-n_4+n_5),\qquad p''=N^2-(n_1^2-n_2^2+n_3^2-n_4^2+n_5^2) .
\]
If one of them is not identically zero, put it on the list. Suppose both are identically zero. If the entry \(\pm m\) is \(n_2\) or \(n_4\), then \(p''=N^2+m^2-(\text{a quadratic form in }x_0,x_1,x_2)\) contains the monomial \(2\xi^4\), a contradiction. So \(\pm m\) is one of \(n_1,n_3,n_5\), and by (6.1) \(p''=x_1^2+x_2^2-2x_0^2-\sum c_jx_j^2\), where \(\sum c_jx_j^2\) comes from the four other entries (two with sign \(+\), two with sign \(-\)). By (*) \(c_1=c_2=1\), \(c_0=-2\). So \(n_2,n_4\in\{\pm x_0\}\), and the two other odd-numbered entries are \(s_1x_1\) and \(s_2x_2\), \(s_i=\pm1\), in some order. Write \(n_2=s_3x_0\), \(n_4=s_4x_0\) and \(sm\) for the entry in \(Y\). The coefficient of \(\xi^2\) in \(p'\) is \(1-s\), so \(s=1\), and \(p'\equiv0\) becomes \(1=s_1x_1+s_2x_2-(s_3+s_4)x_0\). On \(\Pi\) we have \(1=x_1+x_2-2x_0\). Subtracting and using (*), \(s_1=s_2=1\) and \(s_3+s_4=2\). This is the assertion. \(\square\)

**Configurations.** Let \((\zeta,\xi)\) be a rational point as in Lemma 4, \(q\ge1\) an integer with \(q\zeta,q\xi\in\mathbb Z\), \(k\ge1\), \(K=kq^2\). Multiply \(x_0,x_1,x_2,m,N\), \(X\), \(Y\) by \(K\). All numbers become multiples of \(k\), and we get a configuration in \(k\mathbb Z\) for \(\mathcal S\) = odd sequences and also for \(\mathcal S\) = even sequences: (C2) is Lemma 4(b) (the six permutations are resonant by (6.1), and \(m,x_1,x_2\) are distinct). For (C1), if \(\{|n_1|,|n_3|,|n_5|\}=\{|n_2|,|n_4|,|n|\}\), then, because \(w_{-j}=\pm w_j\), the product \(w_{n_1}\bar w_{n_2}w_{n_3}\bar w_{n_4}w_{n_5}\) equals \(\pm|w_{n_2}|^2|w_{n_4}|^2w_n\).

**End of the proof.** Let \(E=w_{Kx_1}=\max_Xw\), \(\rho=\varepsilon/(8E)\), \(\eta=\varepsilon/(8w_{Km})\), and let \(u_0\) be the odd (even) trigonometric polynomial with \(u_{0,Kx}=\rho\) for \(x\in\{x_0,x_1,|x_2|\}\), \(u_{0,Km}=\eta\), extended to negative indices by oddness (evenness), and no other coefficients. Then \(\|u_0\|_{a,s,1}\le6\rho E+2\eta w_{Km}=\varepsilon\). Put
\[
\gamma(\zeta,\xi)=(\xi^2-\xi+\zeta)^s-2(\xi+\zeta)^s,\qquad G(\zeta,\xi)=(\xi^2-\xi+\zeta+1)^s-(\xi^2-\xi+\zeta)^s .
\]
Again \(w_{Km}/E^2=e^{aK^s\gamma}\) and \(w_{KN}/w_{Km}=e^{aK^sG}\). If \(\gamma>0\), choose \(k\) as in 4.2. The conditions (3.1) hold for small \(\varepsilon\): \(\eta/\rho=E/w_{Km}\le\varepsilon\), \(\rho^3/\eta=\varepsilon^2w_{Km}/(64E^3)\le e^{C_1}\varepsilon\), \(\eta/\rho^2=8E^2/(\varepsilon w_{Km})\le8\). As in 4.2 we get, at \(T=\tau_0\rho^{-4}\),
\[
w_{KN}|u_{KN}(T)|\ge\tfrac12|\mu|\tau_0\,\varepsilon^{1-G/\gamma},\qquad T\le C_2\,\varepsilon^{-4-4(\xi+\zeta)^s/\gamma}. \tag{6.2}
\]
It remains to choose \((\zeta,\xi)\). The zero set of a non-zero polynomial is closed and has empty interior. So every non-empty open subset of \((0,1)\times(3,\infty)\) contains a rational point with \(p_1\cdots p_J\ne0\).
 - (i): \((\xi+\zeta)^s/\gamma\to0\) as \(\xi\to\infty\), uniformly in \(\zeta\in(0,1)\). So \(\{\gamma>0,\ 4(\xi+\zeta)^s/\gamma<\delta\}\) contains a non-empty open set.
 - (ii): it is enough that the open set \(\{\gamma>0,\ G/\gamma>B+2\}\) is not empty. \(\gamma(0,\xi)=\xi^s((\xi-1)^s-2)\) vanishes at \(\xi_s\) and is positive for \(\xi>\xi_s\), and \(G(0,\xi_s)>0\). So \(\gamma>0\) and \(G/\gamma>B+2\) at \((0,\xi)\) for \(\xi>\xi_s\) close to \(\xi_s\), and by continuity also at \((\zeta,\xi)\) with small \(\zeta>0\).
 - (iv): the same with \(G\) replaced by \(\vartheta(\xi^2-\xi+\zeta+1)^s-(\xi^2-\xi+\zeta)^s\), which is positive at \((0,\xi_s)\) for \(\vartheta>\vartheta_s\).
 - (iii): \(\lambda=0\). Fix any admissible rational point \((\zeta,\xi)\) with \(\xi>3\), and then \(k\) so large that \(\frac12|\mu|\tau_0e^{aK^sG}\ge A\) and \(E/w_{Km}\le c_0\) (possible since \(m>x_1\)). Let \(\varepsilon\to0\).

An odd \(2\pi\)-periodic function vanishes at 0 and at \(\pi\), and an even one has \(u_x=0\) there. \(\square\)

## 7. What is known, what is new, and what this does and does not settle

**The theorem that is complemented (question (a)).** J. Liu, D. Xiang, *Exact global control of small divisors in rational normal form*, Nonlinearity 37 (2024) 075020, arXiv:2307.12652, Theorem 2.1: "Fix \(\rho>0\) and \(\theta\in(0,1)\). For any \(\beta\in(0,1)\), there exist \(\varepsilon_0>0\) and an open set \(\mathcal V_{\rho,\theta,\beta}\subseteq B_{\rho,\theta}(\varepsilon_0)\) such that for any \(0<\varepsilon\le\varepsilon_0\), if the initial datum \(u(0,x)\in\mathcal V_{\rho,\theta,\beta}\cap B_{\rho,\theta}(\varepsilon)\), then for any \(|t|\le\varepsilon^{-|\ln\varepsilon|^\beta}\), the solution \(u(t,x)\) of the nonlinear Schrödinger equation satisfies \(\|u(t,x)\|_{\rho,\theta}\le2\varepsilon\), \(\sup_{a\in\mathbb Z}e^{2\rho|a|^\theta}|I_a(t)-I_a(0)|\le\varepsilon^{5/2}\), where the action \(I_a=|u_a|^2\). Moreover, one has the measure estimate \(\mu(\varepsilon u\in\mathcal V_{\rho,\theta,\beta})\ge1-\varepsilon^{1/8}\)." The norm is \(\|u\|_{\rho,\theta}^2=\sum e^{2\rho|a|^\theta}|u_a|^2\), i.e. \(\|\cdot\|_{\rho,\theta,2}\) in our notation, and \(\varphi\) is real analytic near 0 with \(\varphi(0)=0\), \(\varphi'(0)\ne0\). A remark extends the theorem to the norms \(\sum e^{2\alpha|a|+2\rho|a|^\theta}|u_a|^2\).

If in addition \(\varphi''(0)\ne0\), Theorem 1 (with \(p=2\)) shows: for every constant \(A\) and all small \(\varepsilon\) the ball \(B_{\rho,\theta}(\varepsilon)\) contains data with \(\|u(t)\|_{\rho,\theta}\ge A\varepsilon\) at some \(t\le\varepsilon^{-4-\delta}\). For these data the second estimate fails too: \(e^{2\rho|N|^\theta}|I_N(t)-I_N(0)|\ge A^2\varepsilon^2\). By 4.4(3) the same is true in the analytic spaces of the remark. So both conclusions of the theorem are false for all data, with any constants, and the excluded set is really unstable. For the cubic equation itself (\(\varphi\) affine) this argument gives nothing (\(\mu=0\)), as it must be since that equation is integrable.

**Not affected.** Bernier, Faou and Grébert (Ann. PDE 6 (2020), art. 14, arXiv:1812.11414, Theorem 2.2) prove stability for most data in *Sobolev*-type norms. Our solutions do not contradict an all-data version in Sobolev norms when \(\varphi'(0)\neq0\): there \(w_N/w_m\) is bounded, and with polynomial weights \(w_m\ge E^2/\varepsilon\) is impossible for large \(K\) and fixed \(\xi\). **All small data in Sobolev norms, \(\varphi'(0)\ne0\), remains open.** For \(\varphi'(0)=0\) (quintic equation) these authors point out that the solutions of Grébert and Thomann already violate the estimate in \(H^s\): "Even in one dimension of space, it is proved in [GT12] that the quintic nonlinear Schrödinger equation on the circle does not satisfy (1) (but without arbitrary growth of the high Sobolev norms ...)".

**Relation to P136 (question (b)).** Theorem 1.1 of J. Pöschel (Nonlinearity 12 (1999) 1587–1600, after Bambusi) bounds \(\|I(t)-I^0\|_0\), an *unweighted* norm of the actions, by \(c_1\delta^{2+2a}\) over exponentially long times, for Dirichlet conditions and data concentrated on finitely many modes. Remark 3 there: "It is an open question, however, whether the result extends to general analytic initial data". This question is **not** answered here. By Proposition 3 our solutions satisfy \(\sum_n||u_n(t)|^2-|u_n(0)|^2|\le C(\rho^4+\eta^2)\le C'\rho^4\) up to the time \(T\) (if \(\lambda\neq0\)), so all actions are preserved up to a relative error \(O(\rho^2)\). The same is true with polynomial weights \(\langle n\rangle^{2\sigma}\), because the modes involved are of size \((\log\frac1\varepsilon)^{1/s}\). What is contradicted, also for Dirichlet conditions (Theorem 3), is any extension to all analytic data in which the solution or its actions are controlled in the analytic norm itself, or in the norm of a strip which is only slightly narrower (Theorem 1(iv): any width larger than \(\frac67a\)).

**What is known about the mechanism.** Resonances of degree six and the energy exchange on the time scale \(\varepsilon^{-4}\) for the quintic NLS: B. Grébert, L. Thomann, Ann. IHP (C) 29 (2012) 455–477, arXiv:1111.6827 (Theorems 1.3 and 1.4); E. Haus, L. Thomann, arXiv:1210.7291; E. Haus, M. Procesi, arXiv:1609.01684. They use the four-mode resonances \(\{n,n+3k,n+3k\}\leftrightarrow\{n+4k,n+k,n+k\}\). In both theorems of Grébert and Thomann the mode of largest modulus is populated from the beginning, and they state that the growth of the \(H^s\) norm is bounded by \(c^s\). They do not consider Gevrey or analytic norms. The creation of new modes by one Duhamel step appears in R. Carles, E. Faou, DCDS 32 (2012) 2063–2077 (cubic equation, \(\mathbb T^d\), \(d\ge2\)). Unstable solutions that show the sharpness of stability times for *other* equations (nonlocal, constructed for the purpose, with non-resonant frequencies) are in B. Yu, Y. Li, arXiv:2610.29307, Theorem 1.1 (preprint, not refereed).

**What seems to be new.** Theorem 1 for \(\varphi'(0)\neq0\) in all Gevrey and analytic norms, by the choice of a five-mode resonance with three equal low modes, for which the twist of the cubic term cancels; growth to \(\varepsilon^{-B}\) and the loss of a fixed part of the strip; the sharp exponent 4 (Theorems 1 and 2); Theorem 3. I found no statement of this kind in the literature (searches on arXiv and on the web on 22 December 2026; log in `LOG.md`).

**What this does not settle.**
 - The other items of sheet P191: the Bourgain time \(\exp(c|\log\varepsilon|^2/\log|\log\varepsilon|)\) for most data and local nonlinearities, and higher dimensions.
 - Sobolev norms for \(\varphi'(0)\ne0\), and for \(\varphi'(0)\neq0\) also weights between Sobolev and Gevrey, such as \(\exp(a(\log(2+|n|))^b)\).
 - Nonlinearities with \(\varphi''(0)=0\) that are not affine (the present proof needs \(\mu\ne0\)).
 - The size of the unstable set (only: it contains open sets).
 - P136 (see above).

## 8. Sanity checks (not used in the proofs)

`scripts/check_resonances.py` (exact integers; output `scripts/check_resonances.out`) runs over all \(\xi=\alpha/\beta\ge2\) in lowest terms with \(\alpha\le13\). Lemma 2(a) has no violation for \(\xi\ge3\) (it fails for \(\xi=2\), as the proof predicts), there are always exactly 6 resonant 5-tuples in Lemma 2(b), and the \(\lambda^2\)-part of the six coefficients adds up to 0 (integrability of the cubic equation; not used).

`scripts/nls_sim.c` integrates (NLS) with \(\varphi(y)=\lambda y+\mu y^2\) (splitting method of order four, 64 modes) for \(\xi=3\), \(K=1\): modes \(0,3,-2\) with amplitude \(\rho=0.05\), mode 6 with \(\eta=\rho^2/2\). Predicted: \(|u_7(t)|\approx6|\mu|\rho^4\eta t\) for \(\rho^4t\) small.

| \(t\) | \(6\rho^4\eta t\) | \(\lambda=1,\mu=1\) | \(\lambda=-1,\mu=1\) | \(\lambda=0,\mu=1\) | \(\lambda=1,\mu=0\) |
|---|---|---|---|---|---|
| 5000 | 2.344e-4 | 2.340e-4 | 2.321e-4 | 2.331e-4 | 5.9e-9 |
| 10000 | 4.688e-4 | 4.598e-4 | 4.560e-4 | 4.579e-4 | 4.2e-9 |
| 20000 | 9.375e-4 | 8.558e-4 | 8.484e-4 | 8.522e-4 | 1.9e-9 |

For \(\lambda=\mu=1\) the mode 7 reaches 1.249e-3 at \(t=40000\), i.e. almost all of \(\eta=1.25\cdot10^{-3}\).

## 9. Sources

Read at the cited place:
 - Liu, Xiang, arXiv:2307.12652 (source file), Theorem 2.1, the three remarks after it, and equation (1.1). Refereed (Nonlinearity 37 (2024) 075020).
 - Bernier, Faou, Grébert, arXiv:1812.11414 and the published text, introduction and Theorems 2.1–2.4. Refereed (Ann. PDE 6 (2020), art. 14).
 - Pöschel, Nonlinearity 12 (1999) 1587–1600, Theorem 1.1 and Remarks 1–4. Refereed.
 - Grébert, Thomann, arXiv:1111.6827, section 1 (Theorems 1.3, 1.4) and section 2 (Lemma on common elements). Refereed (Ann. IHP (C) 29 (2012)).
 - Haus, Thomann, arXiv:1210.7291, section 1. Haus, Procesi, arXiv:1609.01684, abstract and introduction. I did not check where they appeared.
 - Carles, Faou, DCDS 32 (2012) 2063–2077, section 1 (Theorem 1.1). Refereed.
 - Giuliani, DCDS 2021, arXiv:2009.04228, section 1 and Theorems 2.1–2.3 (growth of Sobolev norms on the circle, for equations which depend on the growth factor). Refereed.
 - Yu, Li, arXiv:2610.29307, section 1. Yu, Li, arXiv:2512.16299, section 1. Preprints, not refereed.
 - Bernier, Camps, Grébert, Wang (Schrödinger–Poisson), introduction (HAL text): no all-data statement, no instability.

Not accessible to me: J. Bourgain, ETDS 24 (2004) 1331–1357 (the source of the conjecture). It is quoted here only through sheet P191.
