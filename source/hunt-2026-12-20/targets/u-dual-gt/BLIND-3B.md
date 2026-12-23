<!-- Blind reconstruction for P032, U contains uniformly complemented copies of l^1_n (blind without hint). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-341ebe7d-ca81-5412-8557-5e560491e555) that saw only
the statement, not our proof; final message of 14:36 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md

Start of the work, output of `date -u`: `Tue Dec 22 01:55:11 PM UTC 2026`

## 0. The statement, word for word

```text
SETTING. U is the Banach space of all power series f(z) = sum_{k>=0} \hat f(k) z^k that converge uniformly on the circle |z| = 1, with the norm ||f||_U = sup_{n>=0} ||S_n f||_infty, S_n f = sum_{k<=n} \hat f(k) z^k. Scalars are complex. l^1_n is C^n with the norm sum |x_j|. A Banach space Y has the Grothendieck property (in the sense of this task) if every bounded linear operator from Y to l^2 is 1-summing (absolutely summing).

THE STATEMENT (it may be true or false; find out which).
(1) There is an absolute constant C such that for every n there are linear operators J : l^1_n -> U and Q : U -> l^1_n with QJ = identity and ||J|| ||Q|| <= C.
(2) The dual space U* has no finite cotype, and U* does not have the Grothendieck property.

For orientation: for the disc algebra A in place of U both (1) and (2) are false (Bourgain 1984: A* has cotype 2 and the Grothendieck property). So a proof has to use the partial sums, and a disproof has to handle them.

What I need: for (1) and (2) a verdict (RECONSTRUCTED: you have a complete proof; PARTLY RECONSTRUCTED: say exactly what is missing; FAILED; or STATEMENT FALSE, with a proof). Work on both directions before you decide. Proofs must be complete, with all constants uniform in n and with a clear order of the choices of the parameters; every lemma with proof or with a precise reference to a textbook or standard paper. Do not forget that ALL partial sums of the functions in the image of J must be bounded. Read your text once more as a hostile referee before you finish, test the key inequalities numerically in a small case if you can, and list what you checked.
```

## 1. Verdict

- **(1) is TRUE: RECONSTRUCTED.** Complete proof in sections 2–7. The constant \(C=6560\) works (not optimised).
- **(2) is TRUE: RECONSTRUCTED.** Section 8; it follows from (1) by a short standard argument.

**Idea.** Let \(A(\mathbb T)\) be the absolutely convergent Fourier series and \(K\) a large number. The sum space \(L^1+K^{-1}A(\mathbb T)\) contains \(\ell^\infty_n\)'s uniformly. They are spanned by unimodular functions \(P_1,\dots,P_n\) with all Fourier coefficients \(\le 1/K\), chosen so that every product of at least two of the \(P_j,\bar P_j\) has an \(A(\mathbb T)\)-norm much smaller than \(K\). Then the Riesz product \(\prod_j(1+\mathrm{Re}\,\varepsilon_jP_j)\) has \(L^1\)-norm about 1, and it equals \(1+\sum_j\mathrm{Re}\,\varepsilon_jP_j\) up to an error of \(A(\mathbb T)\)-norm \(\le K\). On suitable functionals the norm of \(U^*\) is controlled by this sum norm: the functional "\(K^{-1}\) times the difference of two partial sums at one point", with \(K\sim\log(\text{length of the block})\), behaves like an \(L^1\)-normalised measure on \(C(\mathbb T)\), but on \(U\) it also has the much smaller bound \(2/K\). This second bound is false for the disc algebra.

## 2. Conventions

\(e(t)=\exp(2\pi i t)\), \(\mathbb T=\mathbb R/\mathbb Z\) with \(dt\). A function on \(|z|=1\) is written as a function of \(t\), \(z=e(t)\). \(\hat h(k)=\int_0^1h(t)e(-kt)\,dt\). \(A(\mathbb T)\) is the Banach algebra of all \(h\) with \(\|h\|_A=\sum_{k\in\mathbb Z}|\hat h(k)|<\infty\). We have \(\|h\|_\infty\le\|h\|_A\), and \(h(Lt)\) has the same \(A\)-norm as \(h\) for every integer \(L\ge1\). For \(h\in A(\mathbb T)\), \(k\in\mathbb Z\):
\[ S_{<k}h(t)=\sum_{k'<k}\hat h(k')e(k't)\qquad\text{(one-sided partial sum; } S_{<+\infty}h=h). \]
For \(f\in U\) and \(q\in\mathbb Z\): \(S_qf=\sum_{0\le k\le q}\hat f(k)z^k\) (\(=0\) for \(q<0\)), and \(\hat f(k)=0\) for \(k<0\). Clearly \(\|f\|_\infty\le\|f\|_U\) and \(\|S_qf\|_\infty\le\|f\|_U\).

## 3. Step 1: a family of functionals on U (the only place where the U-norm helps)

**Lemma 1.** Let \(d\ge1\), \(H\ge0\) be integers, \(M=2d+1\), \(K=3+\log d\). For \(f\in U\), \(c\in\mathbb Z\) let \(\Lambda_c(f)=\sum_{r=-d}^{0}\hat f(H+Mc+r)\), and for \(a\in A(\mathbb T)\) let
\[ \varphi_a(f)=K^{-1}\sum_{c\in\mathbb Z}\hat a(c)\,\Lambda_c(f). \]
Then \(\varphi_a\in U^*\), \(a\mapsto\varphi_a\) is linear, and for \(a=a'+a''\) with \(a',a''\in A(\mathbb T)\)
\[ \|\varphi_a\|_{U^*}\le\|a'\|_{1}+2K^{-1}\|a''\|_A . \]

*Proof.* (i) \(\Lambda_c(f)=(S_{H+Mc}f-S_{H+Mc-d-1}f)(1)\), so \(|\Lambda_c(f)|\le2\|f\|_U\). Hence the series converges and \(|\varphi_a(f)|\le2K^{-1}\|a\|_A\|f\|_U\).

(ii) Let \(D(t)=\sum_{r=-d}^{0}e(rt)\) and \(G(t)=e(Ht)\,a(Mt)\,D(t)\in A(\mathbb T)\). Every integer \(q\) has exactly one representation \(q=H+Mc+r\) with \(c\in\mathbb Z\), \(|r|\le d\). So \(\hat G(H+Mc+r)=\hat a(c)\) for \(-d\le r\le0\), and \(=0\) for \(1\le r\le d\). For \(f\in U\) we get, since \(G\in A(\mathbb T)\),
\[ \int_0^1f(t)G(-t)\,dt=\sum_q\hat G(q)\hat f(q)=\sum_c\hat a(c)\Lambda_c(f)=K\varphi_a(f). \]
So \(|\varphi_a(f)|\le K^{-1}\|f\|_\infty\int_0^1|a(Mt)||D(t)|\,dt\). With \(t=(u+j)/M\),
\[ \int_0^1|a(Mt)||D(t)|\,dt=\int_0^1|a(u)|\Big[\frac1M\sum_{j=0}^{M-1}\big|D\big(\tfrac{u+j}M\big)\big|\Big]du . \]
Here \(|D(t)|\le d+1\) and \(|D(t)|=|\sin(\pi(d+1)t)/\sin(\pi t)|\le1/(2\,\mathrm{dist}(t,\mathbb Z))\). The terms \(j=0\) and \(j=M-1\) give at most \(2(d+1)=M+1\). For \(1\le j\le M-2=2d-1\) and \(0\le u<1\) we have \(\mathrm{dist}((u+j)/M,\mathbb Z)\ge\min(j,2d-j)/M\), so these terms give at most \(\sum_{j=1}^{2d-1}\frac{M}{2\min(j,2d-j)}\le M\sum_{v=1}^{d}\frac1v\le M(1+\log d)\). So the bracket is at most \(\frac{M+1}M+1+\log d\le3+\log d=K\). Hence \(|\varphi_a(f)|\le\|a\|_1\|f\|_\infty\).

Apply (ii) to \(a'\) and (i) to \(a''\). ∎

## 4. Step 2: test functions with bounded partial sums

**Lemma 2.** Let \(d,M,K\) be as in Lemma 1, \(\log d\ge3\). Let \(g=\sum_{|c|\le\Gamma}\hat g(c)e(ct)\) be a trigonometric polynomial, \(H=M\Gamma+d\), \(\theta(t)=\sum_{k=1}^{d}\frac{\sin2\pi kt}{k}\) and
\[ f_g(t)=e(Ht)\,g(Mt)\,\theta(t). \]
Then \(f_g\) is an analytic polynomial (an element of \(U\)),
\[ \|f_g\|_U\le5\sup_{c}\|S_{<c}g\|_\infty+K\max_c|\hat g(c)|\qquad(c\in\mathbb Z\cup\{+\infty\}), \]
and for the functionals of Lemma 1 (same \(d\), \(H\)) and every \(a\in A(\mathbb T)\)
\[ \varphi_a(f_g)=\kappa\sum_c\hat a(c)\hat g(c),\qquad\kappa=\frac{i\,h_d}{2K},\quad h_d=\sum_{k=1}^d\frac1k,\quad|\kappa|\ge\frac14 . \]

*Proof.* \(|\theta|\le5\): \(\theta\) is odd and periodic, so let \(0<x=2\pi t<\pi\) and \(\nu=\lfloor1/x\rfloor\). The terms \(k\le\nu\) contribute at most \(\nu x\le1\). By Abel summation the terms \(k>\nu\) contribute at most \(\frac1{\nu+1}\max\big|\sum\sin kx\big|\le\frac1{(\nu+1)\sin(x/2)}\le x\cdot\frac\pi x=\pi\). So \(|\theta|\le1+\pi<5\).

\(\hat\theta(r)=1/(2ir)\) for \(1\le|r|\le d\) and \(0\) otherwise. So \(\sum_r|\hat\theta(r)|=h_d\le1+\log d\le K\). By the uniqueness of \(q=H+Mc+r\) we have \(\hat f_g(H+Mc+r)=\hat g(c)\hat\theta(r)\) for \(|r|\le d\). All frequencies lie in \([H-M\Gamma-d,H+M\Gamma+d]=[0,2H]\). Let \(q\ge0\) be arbitrary, \(q=H+Mc+s\) with \(|s|\le d\). Then
\[ S_qf_g(t)=e(Ht)\Big[(S_{<c}g)(Mt)\,\theta(t)+\hat g(c)e(Mct)\sum_{-d\le r\le s}\hat\theta(r)e(rt)\Big]. \]
This gives the bound for \(\|S_qf_g\|_\infty\) for **all** \(q\ge0\). Finally \(\varphi_a(f_g)=K^{-1}\sum_c\hat a(c)\hat g(c)\sum_{r=-d}^{0}\hat\theta(r)\) and \(\sum_{r=-d}^{-1}\frac1{2ir}=\frac i2h_d\). Also \(|\kappa|\ge\frac{\log d}{2(3+\log d)}\ge\frac14\). ∎

## 5. Step 3: a unimodular function with flat spectrum and bounded partial sums

**Lemma 3** (van der Corput, quadratic phases). Let \(\psi\) be a real quadratic polynomial with \(|\psi''|=\mu>0\). Then \(\big|\int_a^be(\psi(t))dt\big|\le3\mu^{-1/2}\) for all \(a<b\), and \(\big|\int_a^be(\psi(t))\frac{dt}t\big|\le3\mu^{-1/2}/\min(|a|,|b|)\) if \(0<a<b\) or \(a<b<0\).

*Proof.* Let \(\phi=2\pi\psi\). Then \(\phi'\) is affine with slope \(\pm2\pi\mu\) and a zero \(t_0\). The part \(|t-t_0|<\delta\) contributes at most \(2\delta\). On each of the at most two remaining intervals \([p,p']\) the function \(\phi'\) has a fixed sign, is monotone and satisfies \(|\phi'|\ge2\pi\mu\delta\). Integration by parts bounds the integral there by \(\frac1{|\phi'(p)|}+\frac1{|\phi'(p')|}+\big|\frac1{\phi'(p)}-\frac1{\phi'(p')}\big|\le\frac2{2\pi\mu\delta}\). The total is \(\le2\delta+\frac4{2\pi\mu\delta}=4\sqrt2\,(2\pi\mu)^{-1/2}<3\mu^{-1/2}\) for \(\delta=(2/(2\pi\mu))^{1/2}\). For the second claim let \(0<a<b\) and \(I(t)=\int_a^te(\psi)\). Then \(\int_a^be(\psi)\frac{dt}t=\frac{I(b)}b+\int_a^b\frac{I(t)}{t^2}dt\) is bounded by \(3\mu^{-1/2}(\frac1b+\frac1a-\frac1b)\). The case \(a<b<0\) follows by \(t\to-t\). ∎

Let \(w\) be the 1-periodic function with \(w(t)=\frac12t(\frac12-t)\) on \([0,\frac12]\) and \(w(t)=-\frac12(t-\frac12)(1-t)\) on \([\frac12,1]\). Then \(w'=\frac14-t\) on \([0,\frac12]\) and \(w'=t-\frac34\) on \([\frac12,1]\). So \(w\) is \(C^1\) on \(\mathbb T\), \(|w'|\le\frac14\), \(w'\) is Lipschitz with constant 1, and \(w''=-1\) on \((0,\frac12)\), \(w''=+1\) on \((\frac12,1)\).

**Lemma 4.** Let \(\lambda\ge4\) and \(R(t)=e(\lambda w(t))\). For every integer \(m\ne0\) the function \(R^m=e(m\lambda w)\) satisfies

- (a) \(|R^m|=1\);
- (b) \(|\widehat{R^m}(k)|\le7(|m|\lambda)^{-1/2}\) for all \(k\in\mathbb Z\);
- (c) \(\|R^m\|_A\le3(|m|\lambda)^{1/2}\);
- (d) \(\|S_{<k}R^m\|_\infty\le5\) for all \(k\in\mathbb Z\).

*Proof.* Put \(\mu=|m|\lambda\ge4\), \(h=R^m\).

(b) On \((0,\frac12)\) and on \((\frac12,1)\) the phase \(m\lambda w(t)-kt\) is a quadratic polynomial with second derivative \(\pm\mu\). Lemma 3 gives \(|\hat h(k)|\le6\mu^{-1/2}\).

(c) By Cauchy–Schwarz \(\sum_{|k|\le\mu}|\hat h(k)|\le(2\mu+1)^{1/2}\|h\|_2\le(3\mu)^{1/2}\). Further \(\sum_{|k|>\mu}k^{-2}\le4/\mu\) and \(\big(\sum_kk^2|\hat h(k)|^2\big)^{1/2}=\|h'\|_2/(2\pi)\le\mu/4\), so \(\sum_{|k|>\mu}|\hat h(k)|\le(4/\mu)^{1/2}\mu/4=\frac12\mu^{1/2}\). The sum is \(\le(\sqrt3+\frac12)\mu^{1/2}\le3\mu^{1/2}\).

(d) For \(k\in\mathbb Z\) let \(T_kh(x)=\lim_{\delta\to0}\int_{\delta<|t|\le1/2}h(x-t)e(kt)\cot(\pi t)\,dt\). For \(h=e(k'x)\) one gets \(T_kh=i\,\mathrm{sgn}(k-k')\,e(k'x)\), because \(\int_0^{1/2}\sin(2\pi qt)\cot(\pi t)dt=\frac12\) for integers \(q\ge1\) (use \(\sin(2\pi qt)\cot(\pi t)=1+2\sum_{p=1}^{q-1}\cos2\pi pt+\cos2\pi qt\)). Write \(\cot(\pi t)=\frac1{\pi t}+\omega(t)\), where \(|\omega|\le\frac2\pi\) on \(|t|\le\frac12\), and recall \(|\int_0^X\frac{\sin s}sds|\le\pi\) for all \(X\). So the truncated integrals \(\int_{\delta<|t|\le1/2}e(qt)\cot(\pi t)dt\) are bounded uniformly in \(q\in\mathbb Z\) and \(\delta\). By dominated convergence, and by checking \(k'<k\), \(k'=k\), \(k'>k\), we get for all \(h\in A(\mathbb T)\)
\[ S_{<k}h(x)=\tfrac12h(x)-\tfrac12\hat h(k)e(kx)+\tfrac1{2i}T_kh(x).\tag{*} \]
Now let \(h=R^m\). Then \(h(x-t)e(kt)=e(\psi(t))\) with \(\psi(t)=m\lambda w(x-t)+kt\); \(\psi\) is \(C^1\) and \(\psi'\) is Lipschitz with constant \(\mu\). Let \(\tau=\mu^{-1/2}\le\frac12\).

- \(|t|<\tau\): \(|\psi(t)-\psi(0)-\psi'(0)t|\le\mu t^2/2\). So replacing \(\psi\) by its linear part changes \(\mathrm{p.v.}\int_{|t|<\tau}e(\psi)\frac{dt}t\) by at most \(\int_{|t|<\tau}\pi\mu|t|dt=\pi\mu\tau^2=\pi\). The linear phase gives \(\big|2\int_0^\tau\sin(2\pi\psi'(0)t)\frac{dt}t\big|\le2\pi\).
- \(\tau\le|t|\le\frac12\): each of the two intervals is shorter than \(\frac12\), so its interior contains at most one point with \(x-t\in\frac12\mathbb Z\). This gives at most 4 intervals on which \(\psi\) is a quadratic polynomial with \(|\psi''|=\mu\). By Lemma 3 each contributes at most \(3\mu^{-1/2}/\tau=3\).

So \(\big|\mathrm{p.v.}\int_{|t|\le1/2}e(\psi)\frac{dt}t\big|\le3\pi+12<21.5\), \(|T_kh|\le\frac{21.5}\pi+\frac2\pi<7.6\), and (*) gives \(|S_{<k}h|\le\frac12+\frac12+3.8<5\). ∎

(Remark, not used in the proof: the simpler phase \(\lambda t^2\) on \([-\frac12,\frac12)\) has a kink at \(\pm\frac12\). By a heuristic computation the one-sided partial sums grow there like \(\frac1{4\pi}\log\lambda\); numerically their supremum is 1.45, 1.57, 1.58, 1.67, 1.83 for \(\lambda=16,64,256,1024,4096\). The \(C^{1,1}\) function \(w\) avoids this.)

## 6. Step 4: the functions \(P_1,\dots,P_n\)

**Lemma 5** (combinatorial). Let \(V=\{1,-1,2,-2\}^n\), \(N=|V|=4^n\). For \(l\in\{-1,0,1\}^n\), \(v\in V\) put \(m_v(l)=\sum_jl_jv_j\). Then \(|m_v(l)|\le2n\). If \(l\ne0\), there is \(v\in V\) with \(m_v(l)\ne0\). If \(l\) has at least two non-zero coordinates, there is \(v\in V\) with \(m_v(l)=0\).

*Proof.* The first claim is clear. For the second take \(v_j=l_j\) if \(l_j\ne0\) and \(v_j=1\) otherwise; then \(m_v(l)=|\mathrm{supp}\,l|\). For the third let \(B=\mathrm{supp}\,l\), \(|B|\ge2\). Take \(v_j=l_js_j\) for \(j\in B\) and \(v_j=1\) for \(j\notin B\); then \(m_v(l)=\sum_{j\in B}s_j\). If \(|B|\) is even, let half of the \(s_j\) be \(1\) and half \(-1\). If \(|B|\ge3\) is odd, take \(1,1,-2\) for three indices and equally many \(1\) and \(-1\) for the others. ∎

**Lemma 6** (lexicographic partial sums). Let \(D\ge1\), let \(\omega_1,\dots,\omega_N\) be trigonometric polynomials of degree \(\le D\), \(L_s=(2D+1)^{s-1}\), \(W(t)=\prod_{s=1}^N\omega_s(L_st)\). Then every \(c\in\mathbb Z\) has at most one representation \(c=\sum_sk_sL_s\) with integers \(|k_s|\le D\); so \(\hat W(c)=\prod_s\hat\omega_s(k_s)\) for this representation, or \(\hat W(c)=0\) if there is none. If moreover \(|\hat\omega_s(k)|\le\frac14\), \(\|\omega_s\|_\infty\le1+\eta\) with \((1+\eta)^N\le2\), and \(\|S_{<k}\omega_s\|_\infty\le6\) for all \(s,k\), then \(\|S_{<c}W\|_\infty\le16\) for all \(c\in\mathbb Z\cup\{+\infty\}\).

*Proof.* Since \(2D\sum_{l<s}L_l=L_s-1<L_s\), the order of \(\sum k_sL_s\) and \(\sum k_s'L_s\) is decided by the largest \(s\) with \(k_s\ne k_s'\). This gives uniqueness, and (by counting) the represented numbers are exactly the integers in \([-\Gamma,\Gamma]\), \(\Gamma=\frac{(2D+1)^N-1}2\). For \(c>\Gamma\) we have \(S_{<c}W=W\), bounded by 2; for \(c<-\Gamma\) it is 0. Let \(c=\sum_sb_sL_s\), \(|b_s|\le D\). The set of all \(k\) with \(\sum k_sL_s<c\) is the disjoint union over \(s=1,\dots,N\) of the sets \(\{k:\ k_l=b_l\ (l>s),\ k_s<b_s,\ k_l\text{ arbitrary }(l<s)\}\). Hence
\[ S_{<c}W(t)=\sum_{s=1}^N\Big[\prod_{l>s}\hat\omega_l(b_l)e(b_lL_lt)\Big]\,(S_{<b_s}\omega_s)(L_st)\,\prod_{l<s}\omega_l(L_lt), \]
and \(|S_{<c}W|\le\sum_s4^{-(N-s)}\cdot6\cdot2\le12\cdot\frac43=16\). ∎

**Choice of the parameters.** Let \(n\) be given. Choose in this order (every item depends only on the earlier ones):

1. \(V\) and \(N=4^n\) as in Lemma 5. Let \(v^{(1)},\dots,v^{(N)}\) be the elements of \(V\).
2. \(\lambda\ge1024\) with (P1) \(2^n7^N(3\sqrt{2n})^{N-1}\le\lambda^{1/2}\), (P2) \(8\cdot2^n\le\lambda^{1/2}\), (P3) \(18n\le\lambda^{1/2}\). Let \(R=e(\lambda w)\) and \(b=1+\max_{|m|\le2n}\|R^m\|_A\).
3. \(\eta\in(0,1)\) with \((1+\eta)^N\le2\) and \(Nb^{N-1}\eta\le\lambda^{-1/2}\).
4. \(D\ge1\) such that \(\rho_m(t)=\sum_{|k|\le D}\widehat{R^m}(k)e(kt)\) satisfies \(\|R^m-\rho_m\|_A\le\eta\) for all \(|m|\le2n\) (\(\rho_0=1\)). Let \(L_s=(2D+1)^{s-1}\), \(\Gamma=\frac{(2D+1)^N-1}2\).
5. \(K_0=(\lambda^{1/2}/7)^N\) (which is \(>400\)), \(d\) = the smallest integer \(\ge\exp(K_0-3)\), \(M=2d+1\), \(K=3+\log d\). Then \(K_0\le K\le K_0+1\) and \(\log d\ge3\).
6. \(H=M\Gamma+d\).

**Definition.** For \(j=1,\dots,n\)
\[ P_j(t)=\prod_{s=1}^NR(L_st)^{v^{(s)}_j},\qquad\tilde P_j(t)=\prod_{s=1}^N\rho_{v_j^{(s)}}(L_st),\qquad g_j(t)=\overline{\tilde P_j(-t)} . \]
So \(\hat g_j(c)=\overline{\widehat{\tilde P_j}(c)}\) and \(S_{<c}g_j(t)=\overline{(S_{<c}\tilde P_j)(-t)}\). For \(l\in\{-1,0,1\}^n\) let (using \(|R|=1\))
\[ P^l=\prod_{l_j=1}P_j\prod_{l_j=-1}\bar P_j=\prod_{s=1}^NR(L_st)^{m_s(l)},\qquad m_s(l)=\sum_jl_jv_j^{(s)} . \]

**Facts.**

- **(F1)** \(|P_j|=1\), \(P^l\in A(\mathbb T)\), and \(\big\|P^l-\prod_s\rho_{m_s(l)}(L_s\cdot)\big\|_A\le Nb^{N-1}\eta\le\lambda^{-1/2}\) (replace the \(N\) factors one after the other; all their \(A\)-norms are \(\le b\)). In particular \(\|P_j-\tilde P_j\|_\infty\le\lambda^{-1/2}\).
- **(F2)** If \(l\ne0\), then \(\big|\int_0^1P^l\,dt\big|\le8\lambda^{-1/2}\). By Lemma 6 (unique representation of 0) \(\int\prod_s\rho_{m_s(l)}(L_st)dt=\prod_s\hat\rho_{m_s(l)}(0)\). All factors are \(\le1\) in modulus, and by Lemma 5 and Lemma 4(b) at least one is \(\le7\lambda^{-1/2}\). Add the error from (F1).
- **(F3)** If \(l\) has at least two non-zero coordinates, then \(\|P^l\|_A\le\big(3(2n\lambda)^{1/2}\big)^{N-1}\). By Lemma 5 at least one of the \(N\) exponents \(m_s(l)\) is 0 and gives the factor 1. The others give at most \(3(2n\lambda)^{1/2}\) each, by Lemma 4(c).
- **(F4)** \(|\hat g_j(c)|\le(7\lambda^{-1/2})^N=1/K_0\) for all \(c\), by Lemma 6 and Lemma 4(b) (the exponents \(v_j^{(s)}\) are never 0). So \(K\max_c|\hat g_j(c)|\le(K_0+1)/K_0\le2\).
- **(F5)** \(\sup_c\|S_{<c}g_j\|_\infty\le16\). This is Lemma 6 with \(\omega_s=\rho_{v_j^{(s)}}\): \(|\hat\omega_s(k)|\le7/32<\frac14\), \(\|\omega_s\|_\infty\le1+\eta\), and \(\|S_{<k}\omega_s\|_\infty\le5+\eta\le6\) by Lemma 4(d).

**Proposition 7.** For all complex \(\varepsilon_1,\dots,\varepsilon_n\) with \(|\varepsilon_j|\le1\) the function \(a=\sum_j\varepsilon_jP_j\) satisfies \(\|\varphi_a\|_{U^*}\le10\) (\(\varphi_a\) from Lemma 1 with the \(d\) and \(H\) chosen above).

*Proof.* Let first \(a_1=\sum_j\mathrm{Re}(\varepsilon_jP_j)\) and
\[ \alpha=\prod_{j=1}^n\big(1+\mathrm{Re}(\varepsilon_jP_j)\big)=\sum_{l\in\{-1,0,1\}^n}2^{-|\mathrm{supp}\,l|}\varepsilon^{[l]}P^l,\qquad\varepsilon^{[l]}=\prod_{l_j=1}\varepsilon_j\prod_{l_j=-1}\bar\varepsilon_j . \]
Since \(|\varepsilon_jP_j|\le1\), we have \(\alpha\ge0\). So by (F2), (P2) and \(\sum_l2^{-|\mathrm{supp}\,l|}=2^n\)
\[ \|\alpha\|_1=\int\alpha\le1+2^n\cdot8\lambda^{-1/2}\le2 . \]
The terms with \(|\mathrm{supp}\,l|=1\) add up to \(a_1\). Hence \(a_1=a'+a''\) with \(a'=\alpha-1\) and \(a''=-\sum_{|\mathrm{supp}\,l|\ge2}2^{-|\mathrm{supp}\,l|}\varepsilon^{[l]}P^l\). We have \(\|a'\|_1\le3\), and by (F3), \(K\ge K_0\) and (P1)
\[ K^{-1}\|a''\|_A\le7^N\lambda^{-N/2}\cdot2^n\cdot(3\sqrt{2n})^{N-1}\lambda^{(N-1)/2}=2^n7^N(3\sqrt{2n})^{N-1}\lambda^{-1/2}\le1 . \]
Lemma 1 gives \(\|\varphi_{a_1}\|\le3+2=5\). In general \(\sum_j\varepsilon_jP_j=\sum_j\mathrm{Re}(\varepsilon_jP_j)+i\sum_j\mathrm{Re}(-i\varepsilon_jP_j)\), so \(\|\varphi_a\|\le10\). ∎

## 7. Step 5: end of the proof of (1)

Define \(J:\ell^1_n\to U\) by \(Je_j=f_{g_j}\) (Lemma 2 with \(g=g_j\); the same \(d\), \(H\), \(\Gamma\) for all \(j\)). By Lemma 2, (F4) and (F5)
\[ \|J\|=\max_j\|f_{g_j}\|_U\le5\cdot16+2=82 . \]
All partial sums are included here, because Lemma 2 estimates \(\|S_qf_g\|_\infty\) for every \(q\ge0\).

Define \(Q_0:U\to\ell^1_n\) by \(Q_0f=(\varphi_{P_i}(f))_{i\le n}\). By Proposition 7
\[ \|Q_0\|=\sup_{\|f\|_U\le1}\sum_i|\varphi_{P_i}(f)|=\sup_{|\varepsilon_i|=1}\big\|\varphi_{\sum_i\varepsilon_iP_i}\big\|_{U^*}\le10 . \]
By Lemma 2
\[ \varphi_{P_i}(f_{g_j})=\kappa\sum_c\hat P_i(c)\overline{\widehat{\tilde P_j}(c)}=\kappa\int_0^1P_i\overline{\tilde P_j}\,dt=\kappa(\delta_{ij}+E_{ij}). \]
Here \(P_i\bar P_i=1\), and for \(i\ne j\) the function \(P_i\bar P_j\) is \(P^l\) with \(l=e_i-e_j\ne0\). So \(|E_{ij}|\le9\lambda^{-1/2}\) by (F1), (F2), and \(\sum_i|E_{ij}|\le9n\lambda^{-1/2}\le\frac12\) by (P3). This means \(\|E\|_{\ell^1_n\to\ell^1_n}\le\frac12\), so \(I+E\) is invertible with \(\|(I+E)^{-1}\|\le2\). Put \(Q=\kappa^{-1}(I+E)^{-1}Q_0\). Then \(Q_0J=\kappa(I+E)\), hence \(QJ=\) identity, and \(\|Q\|\le4\cdot2\cdot10=80\). So \(\|J\|\|Q\|\le82\cdot80=6560\) for every \(n\). This proves (1). ∎

## 8. Step 6: (1) implies (2)

Let \(J,Q\) be as in (1) for a given \(n\). Then \(J^*Q^*=(QJ)^*\) is the identity of \(\ell^\infty_n\), where \(Q^*:\ell^\infty_n\to U^*\) and \(J^*:U^*\to\ell^\infty_n\).

**No finite cotype.** Suppose \(U^*\) has cotype \(q<\infty\) with constant \(C_q\): \((\sum\|x_j\|^q)^{1/q}\le C_q(\mathbb E\|\sum r_jx_j\|^2)^{1/2}\) for all finite families, \(r_j\) independent signs. Put \(x_j=Q^*e_j\), \(j\le n\). Then \(\|x_j\|\ge\|J^*Q^*e_j\|/\|J^*\|=1/\|J\|\) and \(\|\sum\pm x_j\|\le\|Q\|\). So \(n^{1/q}\le C_q\|J\|\|Q\|\le C_qC\) for all \(n\), a contradiction.

**No Grothendieck property.** Suppose every bounded operator \(U^*\to\ell^2\) is 1-summing. The space \(\Pi_1(U^*,\ell^2)\) with the norm \(\pi_1\) is a Banach space and \(\|T\|\le\pi_1(T)\) (Diestel–Jarchow–Tonge, *Absolutely Summing Operators*, Ch. 2). By the open mapping theorem there is \(B\) with \(\pi_1(T)\le B\|T\|\) for all \(T:U^*\to\ell^2\). Let \(T_n:\ell^\infty_n\to\ell^2_n\), \(T_nx=n^{-1/2}x\). Then \(\|T_n\|=1\). The unit vectors satisfy \(\sup_{|\varepsilon_k|=1}\|\sum\varepsilon_ke_k\|_\infty=1\) and \(\sum_k\|T_ne_k\|=n^{1/2}\), so \(\pi_1(T_n)\ge n^{1/2}\). Since \(T_n=(T_nJ^*)Q^*\),
\[ n^{1/2}\le\pi_1(T_nJ^*)\|Q\|\le B\|T_nJ^*\|\|Q\|\le B\|J\|\|Q\|\le BC\quad\text{for all }n, \]
a contradiction. This proves (2). ∎

## 9. The other direction, and consistency with the disc algebra (remarks, not used in the proof)

- Before the construction was found I tried to prove cotype 2 of \(U^*\) with the usual test functions \(\prod_j(1+in^{-1/2}r_jH_j)\), where \(H_j\in U\) norms the \(j\)-th functional. The obstacle is that products \(H_iH_j\) can have large partial sums. In the simple cases I looked at (heuristically: functionals with densities with respect to good weights, one-point functionals, one oscillating character) this obstacle can be avoided and one gets no counterexample. In the construction above it cannot be avoided: by Proposition 7 no \(f\) in the unit ball of \(U\) has \(\sum_j|\varphi_{P_j}(f)|>10\), although each single \(\varphi_{P_j}\) has norm \(\ge|\kappa|(1-9\lambda^{-1/2})/82\).
- For the disc algebra part (ii) of the proof of Lemma 1 stays true, but part (i) fails: on \(A\) the functional \(\Lambda_c\), \(|c|\le\Gamma\), has a norm comparable with \(\log d\), so with \(K\) (test it on \(e((H+Mc)t)\,\theta(t)\in A\), which is bounded by 5). Only \(\|\varphi_a\|_{A^*}\le\|a\|_1\) remains, and \(\|\sum\varepsilon_jP_j\|_1\) is of order \(\sqrt n\) on average over the signs (Khinchin). So there is no contradiction to Bourgain's theorem on \(A^*\).

## 10. Numerical checks (python with numpy/scipy; scripts in /tmp/blind)

1. **Lemma 4** for \(\lambda=4,16,64,256,1024,4096\) and \(m=1,2,3,5,8\): \(\max_k|\widehat{R^m}(k)|(m\lambda)^{1/2}\le2.07\) (proved: 7); \(\|R^m\|_A(m\lambda)^{-1/2}\le0.91\) (proved: 3); \(\sup_k\|S_{<k}R^m\|_\infty\le1.42\) for \(m=1,2\) (proved: 5).
2. **Lemma 1**: \(\sup_uM^{-1}\sum_j|D((u+j)/M)|=2.30,\ 2.68,\ 3.30,\ 4.02,\ 4.74,\ 5.78\) for \(d=21,50,200,1000,5000,50000\), against \(K=3+\log d=6.04,\ 6.91,\ 8.30,\ 9.91,\ 11.52,\ 13.82\). **Lemma 2**: \(|\theta|\le1.852\) (proved: 5).
3. **Complete construction on \(\mathbb T\) for \(n=2\)**, with the smaller set \(V=\{(1,1),(1,-1)\}\), \(\lambda=36\), \(D=30\), \(K_0=9.26\), \(d=523\), \(M=1047\), degree about 3.9 million, computed from the definitions (Fourier coefficients, FFT with \(2^{23}\) points). \(\|f_{g_j}\|_\infty=1.853\). The maximum over 49 true partial sums (random ones, and the dangerous ones at the largest \(|\hat g_j(c)|\)) is 2.54; the bound of Lemma 2 with the computed constants is 3.69. The matrix \(\varphi_{P_i}(f_{g_j})/\kappa\) is \(\begin{pmatrix}1&0.165\\0.165&1\end{pmatrix}\), \(|\kappa|=0.369\). For four random choices of \(\varepsilon\): \(\min\alpha\ge-0.004\) (truncation error), \(\int\alpha\) between 0.84 and 1.02, \(K^{-1}\|a''\|_A\) between 0.34 and 0.42.
4. **Decay in \(\lambda\)** of \(K_0^{-1}\sum_{|\mathrm{supp}\,l|\ge2}2^{-|\mathrm{supp}\,l|}\|P^l\|_A\), with the computed norms of the \(R^m\) and the computed maximal coefficients. For \(n=2\) (2-element \(V\)): 0.65, 0.39, 0.12, 0.037, 0.012 for \(\lambda=36,10^2,10^3,10^4,10^5\). For \(n=3\) (a set \(V\) with 6 elements): 13.8, 3.6, 1.06, 0.33 for \(\lambda=10^2,\dots,10^5\). This is the decay \(\lambda^{-1/2}\) of the proof.
5. **Lemma 5** (existence of a zero coordinate) checked by enumeration for \(n\le6\).
6. **The mechanism as a linear program**, in a real toy model: the group \(\prod_{i=0}^n\{0,1\}^{2b}\), \(n\) odd, \(B=2^b\), \(R_i(x,y)=(-1)^{x_i\cdot y_i}\) (values \(\pm1\), all Fourier coefficients \(\pm1/B\)), \(P_j=\prod_{i\ne j}R_i\) for \(1\le j\le n\), \(K=B^n\). Every product of at least two different \(P_j\) has \(A\)-norm \(\le K/B\). I computed \(\sup\{\sum_j\langle f,P_j\rangle:|f|\le1,\ |\hat f|\le1/K\}\); by symmetry this is a linear program with \(3^{n+1}\) variables, without loss.
   - \(n=3\), \(B=2,4,8,16,32,64\): 1.875, 1.25, 1.0625, 1.0156, 1.0039, 1.0010. Without the condition on \(\hat f\) (the \(L^1\)-norm of \(\sum_jP_j\)): 1.875, 1.594, 1.523, 1.506, 1.502, 1.500.
   - \(n=5\), \(B=2,4,8,16\): 2.656, 1.807, 1.314, 1.078. Without the condition: 2.773, 2.107, 1.933, 1.890.
   - A simplified program for \(n=7\) (only \(f=\sum_Tc_T\prod_{i\in T}R_i\) with \(|c_T|\le B^{|T|-n}\), and the \(R_i\) treated as independent signs), \(B=2,4,16,64,1024\): 1.89, 1.78, 1.137, 1.0085, 1.0000. Without the condition: 2.19.
7. **The exact formulas on random data**: the identity in part (ii) of Lemma 1, the formula for \(S_qf_g\) and the value \(\varphi_a(f_g)\) in Lemma 2 (\(d=21\), \(\Gamma=6\)), formula (*), and the formula for \(S_{<c}W\) in Lemma 6 for all \(c\) (\(N=4\), \(D=2\)). All errors are below \(10^{-11}\). Both bounds of Lemma 1 and the bound of Lemma 2 for all \(q\) held in every trial.

The checks are small cases. For the parameters of the proof (\(\lambda\) and \(d\) are astronomically large already for \(n=2\) with the full \(V\)) only the proof itself is evidence.

## 11. Hostile reading: points checked

- The representation \(q=H+Mc+r\), \(|r|\le d\), is unique and covers all integers, since \(M=2d+1\). For \(q<0\) we have \(\hat f(q)=0\) and \(S_qf=0\), so Lemma 1 holds for all \(c\in\mathbb Z\), also when \(a\) has infinitely many frequencies (\(P_i\) is not a polynomial).
- All partial sums of \(Je_j\): every \(q\ge0\) is \(H+Mc+s\). The formula in Lemma 2 needs the partial sums of \(g_j\) (bounded by Lemma 6 and Lemma 4(d)) and the partial sums of \(\theta\). The latter are only \(O(\log d)=O(K)\), but they are multiplied by \(|\hat g_j(c)|\le1/K_0\). For general \(x\in\ell^1_n\): \(\|Jx\|_U\le\sum|x_j|\|f_{g_j}\|_U\).
- Lemma 4(d) is used for one-sided sums over all \(k'<k\) with arbitrary \(k\in\mathbb Z\). Formula (*) is checked on characters in three cases and extended by dominated convergence.
- No circle in the parameters: \(\lambda\) depends only on \(n\); \(\eta,D,L_s,\Gamma\) on \(n,\lambda\); \(K_0\) on \(N,\lambda\); \(d,M,K\) on \(K_0\); \(H\) on \(M,\Gamma,d\). The \(P_j\) do not depend on \(d,M,K,H\). (P1)–(P3) can be satisfied because their left sides depend on \(n\) only.
- The decomposition \(a_1=a'+a''\) may depend on \(\varepsilon\), because only a bound for each fixed \(\varepsilon\) is needed. Complex \(\varepsilon_j\) are treated through real and imaginary parts.
- The pairing \(\sum_c\hat a(c)\hat g(c)\) has no conjugation; this is the reason for \(g_j(t)=\overline{\tilde P_j(-t)}\).
- The constants 82 and 80 do not depend on \(n\).
- External facts used: \(A(\mathbb T)\) is a Banach algebra; \(\Pi_1\) is a Banach space; the open mapping theorem; Khinchin only in a remark. Everything else is proved above.

I know of no gap.

## 12. Way of working

The repository was not opened, no git command was run, nothing was searched on the web, no other agent was started. The only network access was the installation of scipy with pip (for the linear programs); pip also replaced the installed numpy by a newer version. Times (UTC): start 13:55; key idea 14:07; plan of the proof 14:11; first numerical checks 14:18; text complete 14:22; exact linear programs and tests on random data 14:31; after that a second complete reading and small corrections, without any change in the proof.

End of the work, output of `date -u`: `Tue Dec 22 02:34:42 PM UTC 2026`
