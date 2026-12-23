# AUDIT 2 of P185: the Lyapunov exponent of the skew-shift operator near the edges of the spectrum

22 December 2026. Hostile audit by an AI agent (Grok Bot using Grok Build). No human has checked this report. All times are UTC.

| Text | sha256 | Verdict |
|---|---|---|
| `CONSTRUCTOR-2-edges.md`, state of 16:00 (saved 15:47, 46872 bytes); copy `audit-edges/CONSTRUCTOR-2-edges_frozen_1600.md` | `db390ca91c52260ce76c05948957f56a67a0f067893164a85d6295256ef57638` | **VALID WITH MINOR FIXES** (Section 7). Theorem A and Corollary B are right as stated. |
| The same file at the end of the audit (Section 10) | the same | no change |

There is no paper on P185 in `papers/` yet. (State of 16:56. The paper of 17:15 is compared with the audited text in **Section 12**, added at 18:40; the corrected paper of 18:45 is checked in 12.9.)

## Verdict: VALID WITH MINOR FIXES

I found no error in the proof of Theorem A and Corollary B. The fixes concern the credit, the description of what is not proved, and the wording of part (e).

**This is the only independent check.** The blind reconstruction was stopped by the platform and is not repeated. So I read the main proof (Sections 3 to 7 of the text) four times from the first to the last line. In the last two readings, after I knew this, I derived every formula again by hand, in the last one also Section 8 and everything that is used from [SG]. I also added a test of 1000 energies (4.3) and tests of the hardest case of Lemma 5 (4.7). The result did not change. But one audit by one AI agent is weaker than an audit and a reconstruction. The label has to say so (Section 8).

### The three most serious issues

1. **Credit (fixes F1 to F3).** Section 11 does not say clearly that positivity at small coupling was known before for most energies, also near an edge of the spectrum, and there even with localization in a part of the region: J. Bourgain (2000, 2002), H. Krüger (preprint 2010, missing in the text), C. Wang (2026, missing in the text). There the frequencies are small and depend on \(\lambda\), and a small set of energies is excluded. The potential in Bourgain's Theorem 2 is quoted wrongly.
2. **Scope (fix F4).** The theorem speaks only about \(|E|\ge2+\omega\). This is a very small part of the spectrum: it lies within \(C\varepsilon\) of \(\pm2\), and it carries only \(O(q\varepsilon)\) of the density of states. Section 12 says that nothing is proved for \(|E|\le2\). It must say: for \(|E|<2+\omega\). The couplings are special, and all constants are not explicit and extremely small (Section 5). At these energies the exponent is to leading order that of the free operator, so the method gives no mechanism for the bulk.
3. **Status.** One audit by one AI agent, no reconstruction, no human check. From the unrefereed AI-generated note [SG] the proof uses only (3.3) to (3.6). I derived these again, so nothing else in [SG] is needed, in particular not its computer-assisted part. Part (e) needs the unrefereed AI-generated note [N]; there the choice of \(\kappa_N\) is described too loosely (fix F5; the statement is right).

## 1. Claim as stated (my words)

Operator: \(H\psi(n)=\psi(n+1)+\psi(n-1)+\lambda\cos(2\pi(y+nx+\frac{n(n-1)}2\alpha))\psi(n)\). \(L(E)\) is the Lyapunov exponent, averaged over \((x,y)\).

**Theorem A.** Fix \(\mu_1>0\), \(0<k_0<k_1\), \(\delta>0\). There is an \(\eta_0>0\), depending only on these, such that for every reduced fraction \(p/q\), every real \(\alpha\) with \(0<\varepsilon:=|\alpha-p/q|\le\eta_0/q^2\), every \(\lambda=\pi\mu\sqrt q\,\varepsilon\) with \(0\le\mu\le\mu_1\), and every \(E\) with \(|E|=2+\pi\varepsilon k^2\), \(k_0\le k\le k_1\):
\[
(k-\delta)\sqrt{\pi\varepsilon}\le L(E)\le(k+\delta)\sqrt{\pi\varepsilon}.
\]
No energy is excluded, and \(\eta_0\) does not depend on \(p,q\).

**Corollary B.** \(\Lambda^+(\alpha)\) is the set of all \(\lambda>0\) for which there is an \(\omega>0\) such that the spectrum meets \((-\infty,-2-\omega)\) and \((2+\omega,\infty)\), and \(L(E)>0\) for all real \(|E|\ge2+\omega\). (a) If the partial quotients of \(\alpha\) are unbounded, \(\Lambda^+(\alpha)\) contains intervals that converge to 0. (b) For almost every \(\alpha\) it has lower logarithmic density at 0 at least \(c>0\). (c) For every small \(\lambda\) the set of \(\alpha\in(0,1)\) with \(\lambda\in\Lambda^+(\alpha)\) has measure at least \(c'>0\). (d) No absolutely continuous spectrum in \(|E|>2+\omega\), for almost every \((x,y)\). (e) With [N]: for almost every \(\alpha\) and every \(N\) there are arbitrarily small \(\lambda\) with at least \(N\) gaps below some \(E_N<-2\), and \(L(E)>0\) for all \(E\le E_N\).

## 2. Does it answer the sheet's question?

| Sheet P185 | Text |
|---|---|
| "Skew-shift Schrödinger operators: positive Lyapunov exponent and Anderson localization at small (all) coupling" (Question) | positive exponent, no localization |
| "Let \(\omega\) be irrational. For every \(\lambda>0\) and every \(E\in\mathbb R\), it holds that \(L(\lambda,E)>0.\)" (Conjecture 1 of arXiv:1904.08871, quoted on the sheet) | almost every \(\alpha\) (more exactly: all \(\alpha\) with unbounded partial quotients); some arbitrarily small \(\lambda\), not all; only \(\lvert E\rvert\ge2+\omega(\alpha,\lambda)\) |
| "there is typically AL for any \(\lambda>0\) (also if \(\lambda\) is small)" (Bourgain 2004) | nothing |

**Answer: no, it is a partial result, and the text says so.** It is a true special case of the conjecture: for almost every frequency and for arbitrarily small couplings the exponent is positive on a non-empty part of the spectrum. This is not automatic. For the almost Mathieu operator with \(0<\lambda<2\) the spectrum also has points outside of \([-2,2]\), and there the exponent is zero.

I checked that the statement is not empty: (8.2) gives spectrum in \(|E|>2+\omega\), and my numbers confirm it (4.8).

## 3. Step-by-step check

"OK" means: I derived the step myself and got the same result.

**3.1 Reductions (Section 3): OK.** \((\alpha,x,y)\to(-\alpha,-x,-y)\) gives the same operator. \((-1)^nH_{x,y}(-1)^n=-H_{x,y+1/2}\). With \(\psi=(-1)^n\varphi\) the equation is \((L+V+\pi\varepsilon k^2)\varphi=0\).

**3.2 Existence and convexity of \(\mathcal L(\tau)\), (3.2): OK.** The map \((x,y)\mapsto(x+\alpha,y+x)\) keeps the imaginary part of \(y\), and \(\theta_{n+m}(x,y)=\theta_n(T^m(x,y))\). So the sequence is subadditive. \(\log\|M_n\|\) is finite, because \(\det M_n=1\), and it is a continuous subharmonic function of \(z=y+\frac{i\tau}{2\pi}\) with period 1. So its mean over \(y\) is convex in \(\tau\). Integration in \(x\) and the limit keep this.

**3.3 The decomposition (3.3), (3.4): OK.** I derived it from \(e(\frac pq\binom n2)=\sum_mb_me(\frac{n(m+\sigma)}q)\), \(|b_m|=q^{-1/2}\), \(\sigma=\frac{(q-1)p}2\). One gets \(c_K=\frac12-\frac{qx+\sigma+K}{q\varepsilon}\), so the step is \(\ell=\frac1{q\varepsilon}\), and \(\gamma_K=e(y-\frac\varepsilon2c_K^2)\). This agrees with (3.3) to (3.5) of [SG]. \(|\Lambda_\tau(X)|\le\lambda\cosh\tau\,|X|\le2\lambda|X|\) for \(|\tau|\le1\).

**3.4 The two estimates (3.5): OK.** [SG], Lemmas 9 and 10, are quoted correctly. I also derived both estimates directly from (3.3), for the complex phase and for \(0\le\mu\le\mu_1\).
- *All \(0\le\mu\le\mu_1\):* in the proofs \(\mu\) enters only through \(\lambda\le C\sqrt q\,\varepsilon\) and \(|V_K|\le C\varepsilon\). I went through both proofs again with this in mind.
- *Complex phase:* \(V_{K,\tau}=\cosh\tau\,V_K[y]-i\sinh\tau\,V_K[y-\frac14]\), with the same \(x\), so the same \(c_K\) and \(\beta_K\). The same holds for \(V'_{K,\tau}\).
- *Complex \(f,g\):* split into real and imaginary parts.
- *Uniform in \(q\):* the sum over \(j\) gives \(\sum\frac{q^2}{j^2}\), and Parseval's identity on blocks of \(q\) sites gives \(\sum_{\mathcal B}|P|^2\le Cq^2\). Then \(\lambda\bigl(\sum|P|^2|g|^2\bigr)^{1/2}\le C\sqrt\eta\,(\sqrt\varepsilon\|g\|+\|Dg\|)\).

**3.5 The bounds in (3.6): OK.** The bound for \(a_0(n+1)-a_0(n)\) needs \(a_0\) at \(n+1\) too. This only changes the constants (optional remark O1).

**3.6 The primitive (3.7), (3.8): OK.** The product rule is right, including the shift \(n+1\) in the bracket. \(g=\vartheta_SV_{K,\tau}+\Lambda_\tau(\beta_K\{\dots\}e(\psi_0(\cdot+1))-Q)\). The powers are right: \(\lambda q^{3/2}\varepsilon\le C\eta\varepsilon\), \(\lambda^2q^2\le Cq\varepsilon\,\eta\), and the part with \(a_0\) gives \(\frac{Cq\varepsilon}{S^2}\) on a block.

**3.7 Lemma 1: OK.**
- *Recursion:* \(Z(n)=(1-p)Z(n-1)+(G-pG-p^2)\varphi(n)\) is right. So \(B_n=a\sigma_x+B_n'\) with \(B_n'=\begin{pmatrix}G+p&0\\(g-pG-p^2)/a&-p\end{pmatrix}\), and \(\log\|1+B_n\|\le a+\|B_n'\|\).
- *Change of the cell:* in a block of \(q\) sites near the midpoint there is a site where \(|\mathcal P_K|+|\mathcal P_{K+1}|\le C\sqrt\varepsilon\), by (3.8) for \(K\) and \(K+1\). The matrix of the change is \(\begin{pmatrix}1&0\\ *&1\end{pmatrix}\) with \(|*|\le C\), because \(a\ge k_0\sqrt{\pi\varepsilon}\). The condition \(2q+1\le\frac\ell4\) holds for \(\eta\le\frac1{32}\).
- *Sums:* per cell \(a\cdot\#\text{steps}+C\ell\sqrt\varepsilon(\sqrt\eta+S^{-1})+CS\). After division by \(\ell\) the last term is \(CS\sqrt\eta\sqrt\varepsilon\). \(S=\eta^{-1/4}\) gives \(C\eta^{1/4}\sqrt\varepsilon\).
- *Uniform in \(x,y\):* all constants are; the two incomplete cells give a bounded amount for fixed parameters.

**3.8 Lemma 2 (discrete set of phases): OK.** This is the heart of the proof.
- *Analytic Fredholm theory:* \(K_\pm=\Gamma e^{\pm is^2}\Gamma\) is compact, because the part \(|s|>R\) has norm \(O(1/R)\) by integration by parts. \(K(z)\) is entire. So the set is \(\mathbb C\) or closed and discrete, and one good \(z\) is enough.
- *First part of the curve:* on \(s=e^{-i\pi/4}\sigma\) one has \(s^2=-i\sigma^2\) and \(-i(v+k^2)=\mu\sinh(\tau-\sigma^2)-ik^2\). So \(\Re B'\ge|g'|^2\) and \(-\Im B'=k^2|g|^2\) for \(\sigma\le\sqrt\tau\). \(B(0)=0\) holds for even \(f\) (\(g'(0)=0\)) and for odd \(f\) (\(g(0)=0\)). \(f'=e^{i\pi/4}g'\), so \(\Re(f'\bar f)=\frac1{\sqrt2}(\Re B-\Im B)\): both terms have the good sign. (5.2) is right with \(c_k=\frac1{\sqrt2}\min(1,\frac{k^2}2)\).
- *Second part:* on \(s=\sqrt{t-i\tau}\) the potential \(v=\mu\sin t\) is real, \(\arg s'\in(0,\frac\pi4]\), and \(|s'|\le\sqrt2\,\Re s'\). The formula for \(F'\) is right: the terms with \(v\) cancel because \(w'=vs'\). \(F'\ge0\) needs \(\sqrt2|w|\le k\), and \(|w|\le C\mu\tau^{-1/2}\). \(F(0)>0\) needs \(|w(0)|\le\frac{c_k}2\). So \(\tau\) has to be large, and this is really used: for \(\mu=4.5\), \(k=0.1\), \(\tau=4\) the function \(F\) is not monotone in my computation (4.6).
- *The limit \(t\to\infty\):* \(2\Re s\,\Im s=-\tau\), so \(|\Im s(t)|\to0\). On the segment to the real axis \(|v|\le\mu\cosh\tau\), and Gronwall's inequality gives \(F(t)\to0\). This contradicts \(F(t)\ge F(0)>0\).

**3.9 Corollary 3 (compactness): OK.** For fixed \((\mu_*,k_*)\) only finitely many points of \(N\) lie in \([0,2\pi]\times[0,\frac12]\), so a \(\tau\in(0,\frac12]\) is free. Invertibility is an open condition, uniformly in \(\varphi\in[0,2\pi]\). \(\overline{h_{\mu,z}f}=h_{\mu,\bar z}\bar f\) gives the same \(\tau\) with the minus sign. \(\mu=0\) is included.

**3.10 Lemma 4: OK.**
- *Adjoint:* \((L^\rho)^*=L^{-\rho}\), \(\overline{V_\tau}=V_{-\tau}\). So the adjoint has the parameters \((-\rho,-\tau)\), which are allowed.
- *(6.2) to (6.4):* right. In (6.3) the gain is \(k^2-r^2\ge\delta'k_0\).
- *No loss of mass, (6.5):* the error in (6.4) is \(\le\frac CR\varepsilon\|f\|^2\). Then (6.3) and both parts of (3.5) apply to \(f_R\), which lives in \(|s|\ge R\).
- *Limit equation (6.6):* the four terms are right, with the drift \(2r_*u_0'\) and with \(-r_*^2u_0\). The factor \((\pi\varepsilon)^{1/4}r\) in the drift term is right. \(\zeta_K=1\) on the support of \(g\), because \(\frac{|n-c_K|}\ell\le C_g\sqrt\eta\).
- *Step 3:* \(W=e^{-r_*s}u_0\) solves \(W''=(v+k_*^2)W\). The two functions \(\xi_\pm\) satisfy the stated system with an error that tends to 0. If the growing one ever dominates, \(W\) grows at least like \(e^{(k_*-2\kappa_*)s}\) with \(k_*-2\kappa_*>|r_*|\). This contradicts \(|W|\le Ce^{|r_*||s|}\). So \(W\) decays exponentially at both ends, \(W\) is in the kernel, and \(W=0\) by Corollary 3.
- *\(q\to\infty\) in the sequence:* allowed, because only \(\eta\to0\) and the uniform bounds (3.5) are used. The limit problem does not contain \(q\).

**3.11 Lemma 5: OK.** \(B^\rho\chi_K=\chi_KB^\rho_K+[L^\rho,\chi_K]\) on the range of \(R_K\). The commutator formula is right. The sizes are \(\frac{q\varepsilon}{\sqrt\varepsilon}=\sqrt\eta\), \(\frac{(q\varepsilon)^2}\varepsilon=\eta\), \(\frac{q\varepsilon^{3/2}}\varepsilon=\sqrt\eta\). At most two terms are different from zero at each \(n\).

**3.12 Lemma 6: OK.**
- *Combes–Thomas:* \(B^{\rho+it}=e^{itn}B^\rho e^{-itn}\), so \(B^\rho\) is invertible for \(|\Re\rho|\le b\). The matrix elements \(e^{\rho(n-m)}\mathcal G(n,m)\) agree on the imaginary axis, hence in the strip.
- *Growth for every \((x,y)\):* if both Green's functions vanished to the right, their Wronskian on \(n\le-1\) would be \(-\varphi_0(-1)\varphi_1(0)=-1\), but it tends to 0. So one of them gives a non-zero decaying solution, and \(\|M_n\|=\|M_n^{-1}\|\ge c'e^{bn}\). There is no exceptional \((x,y)\). Fatou's lemma applies, because \(\log\|M_n\|\ge0\).

**3.13 End of the proof of Theorem A: OK.** \(\mathcal L(\tau)\le(1-\tau)\mathcal L(0)+\tau\mathcal L(1)\), and \(\mathcal L(1)\) is bounded by Lemma 1, which holds up to \(|\tau|=1\). \(\frac{1+\tau}{1-\tau}\le3\) holds for \(\tau\le\frac12\), and all \(\tau_i\) are in \((0,\frac12]\). They need not be small.

**3.14 Corollary B, (8.1) to (8.3): OK.** \(\int\cos(s^2+b)ds=\sqrt\pi\cos(b+\frac\pi4)\), which is \(-\sqrt\pi\) for \(b=\frac{3\pi}4\). A long test function makes the form negative. \(\varphi_K-2\pi y\) does not depend on \(y\), so one can choose \(y\) with \(\varphi_0=\frac{3\pi}4\), and the spectrum does not depend on \((x,y)\). The spectrum below \(-2-\omega\) follows, and above \(2+\omega\) by symmetry. The IMS formula is (6.4) with \(\rho=0\); it gives \(L+V\ge-C\varepsilon\). For \(|E|\) beyond the spectrum the exponent is positive by the same argument as in 3.12.

**3.15 Parts (a), (b), (c): OK.** \(q_n^2\varepsilon_n<\frac1{a_{n+1}}\le\eta_0\). The intervals \(J_n\) are disjoint, because \(\eta_0\le\frac1{16}\). \(\int_{J_n}\frac{d\lambda}\lambda=\log2\). The number of fractions is \((\frac9{4\pi^2}+o(1))Q^2\), and \(\frac9{4\pi^2}=0.228>\frac15\). The intervals around different fractions are disjoint. The total length is \(\frac{\eta_0}5\). Measurability is harmless (O2).

**3.16 Part (d): OK.** Ishii–Pastur holds for every ergodic operator, and the skew-shift is ergodic for irrational \(\alpha\).

**3.17 Part (e): the statement is OK if [N] is right; the wording needs a fix (F5).** I read the last part of the proof of [N, Theorem 1] (version 2, sha256 `d1036e60…`). \(I_j=-2+\pi\varepsilon[-e^{\sigma/2}k_j^2,-e^{-\sigma/2}k_j^2]\), \(k_j\) does not depend on \(\varepsilon,q\) and is bounded from below on \(\mathcal M\), and \(\mathcal M\subset[\frac74,\frac{19}4]\), so \(\mu_1=5\) is fine. But the gap that contains \(I_{N+1}\) can be longer than \(I_{N+1}\). So one needs one more interval, \(I_{N+2}\), to bound it from above. The audit of [N] (`P192-skewshift-interval/AUDIT-2-many-gaps.md`) says VALID.

**3.18 Sections 9 and 10: OK.** The numbers in the table are confirmed (4.1). All places in [SG] are given correctly.

**3.19 Consistency with known theorems: OK.** R. Han and W. Schlag (Adv. Math. 490 (2026), 110832, Theorem 1.7) prove for \(\alpha=\frac PQ\), \(Q\ge3\), Diophantine linear phase and \(0<|\lambda|<\lambda_0(\frac PQ)\) that the exponent is zero on the spectrum. The proof of Theorem A works for rational \(\alpha\) and every fixed \(x\) too, so I checked for a conflict. There is none: Theorem A only says that their \(\lambda_0(\frac PQ)\) is at most \(\pi\sqrt q\,|\frac PQ-\frac pq|\). The remark in `RELATION-2-edges.md` on this point is right.

## 4. Computations

One core, no run longer than 7 minutes. Floating point; nothing here is a proof.

### 4.1 The author's programs, run again
`edges/lyap.c`, `edges/lyapc.c`: 47 seconds. All values for the real phase agree with `edges/out.txt` in every digit. The values for the complex phase agree within \(5\cdot10^{-4}\); `out.txt` does not say how many steps were used there (I used \(10^8\)).

### 4.2 My own program for the exponent (`own_lyap.c`)
The phases are integers modulo \(2^{64}\), so the orbit is exact. The recursion is written in differences. My independent prediction, from the Jost function of the model operator:
\[
\frac{L}{\sqrt{\pi\varepsilon}}=k+\sqrt{\frac\eta\pi}\;\bigl\langle\log|T(\varphi,k)|\bigr\rangle_\varphi+O(\eta),\qquad T(z,k)=-\frac{u_+(0)\,u_+'(0)}k ,
\]
where \(u_+\) is the solution of \(-u''+\mu\cos(s^2+z)u=-k^2u\) with \(u_+\sim e^{-ks}\). The zeros of \(T\) are the set \(N(\mu,k)\) of Lemma 2. The logarithm is integrable at the zeros, and this is why there are no exceptional energies.

Values of \(L/\sqrt{\pi\varepsilon}\) for \(p/q=0/1\), \(k=0.1,\ 0.2,\ 0.3,\ 0.5,\ 1.0,\ 1.6\) (statistical error at most \(10^{-4}\)). For \(p/q=\frac12,\frac13,\frac25\) the values differ from these by at most \(5\cdot10^{-5}\) (\(\eta=10^{-4}\)), \(5\cdot10^{-4}\) (\(\eta=10^{-3}\)) and \(0.017\) (\(\eta=10^{-2}\)), so by \(O(\eta)\), as the prediction says.

| \(\mu\) | \(\langle\log\lvert T\rvert\rangle\) | \(\eta=10^{-2}\) | \(\eta=10^{-3}\) | \(\eta=10^{-4}\) |
|---|---|---|---|---|
| 0.5 | .606 −.105 −.549 −.236 −.050 −.019 | .1335 .1943 .2693 .4865 .9959 1.5936 | .1109 .1981 .2903 .4958 .9990 1.5991 | .1034 .1994 .2969 .4987 .9997 1.5998 |
| 2 | −.559 −.875 −.574 −.625 −1.071 −.323 | .0833 .1542 .2670 .4648 .9386 1.5768 | .0902 .1845 .2897 .4888 .9808 1.5937 | .0969 .1951 .2968 .4965 .9939 1.5981 |
| 4 | −2.350 −1.891 −2.067 −2.010 −2.362 −1.619 | .0961 .1358 .1929 .3871 .8665 1.5048 | .0604 .1667 .2630 .4641 .9577 1.5707 | .0868 .1894 .2883 .4886 .9867 1.5908 |
| 4.5 | −2.344 −2.298 −2.256 −2.279 −2.494 −1.775 | .1376 .1240 .1875 .3713 .8592 1.4959 | .0606 .1591 .2594 .4594 .9554 1.5678 | .0868 .1871 .2873 .4872 .9859 1.5899 |

For \(\eta=10^{-4}\) the scaled differences \((L/\sqrt{\pi\varepsilon}-k)\sqrt{\pi/\eta}\) agree with the second column in 2 to 3 digits. So \(L/\sqrt{\pi\varepsilon}\to k\), and the error is of order \(\sqrt\eta\).

*Energies where a single well has a bound state.* Band edges of the bound-state branches for \(\mu=4\) are \(k=1.7115,\ 1.01401,\ 0.27760,\ 0.20617,\ 0.18209\). There the density of states is largest. For \(\eta=10^{-5}\), \(p/q=0/1\): \(L/\sqrt{\pi\varepsilon}=1.7086,\ 1.0098,\ 0.2739,\ 0.2025,\ 0.1785\). For \(\frac37\), \(\eta=10^{-4}\): \(1.7024,\ 1.0006,\ 0.2659,\ 0.1949,\ 0.1706\). No exceptional energy.

### 4.3 Is there an exceptional energy? A scan
For each of five cases I computed \(L\) at 200 energies, \(k=0.06,0.07,\dots,2.05\) (statistical error at most \(3\cdot10^{-4}\)), and the law of 4.2 at the same energies (`run_scan.sh`, `scan_compare.txt`). "Difference" is \(L/\sqrt{\pi\varepsilon}\) minus \(k+\sqrt{\eta/\pi}\,\langle\log|T|\rangle\).

| \(\mu\), \(p/q\), \(\eta\) | difference: smallest | difference: largest | smallest \(L/\sqrt{\pi\varepsilon}\) | \((L/\sqrt{\pi\varepsilon}-k)\sqrt{\pi/\eta}\) lies in |
|---|---|---|---|---|
| 4, 0/1, \(10^{-3}\) | −.0039 (\(k=.11\)) | +.0167 (\(k=.06\)) | .0399 (\(k=.06\)) | [−2.38, −0.87] |
| 4, 2/5, \(10^{-3}\) | −.0036 (\(k=.11\)) | +.0164 (\(k=.06\)) | .0395 (\(k=.06\)) | [−2.38, −0.81] |
| 4, 0/1, \(10^{-2}\) | −.0099 (\(k=2.05\)) | +.1736 (\(k=.06\)) | .1089 (\(k=.13\)) | [−2.39, 1.02] |
| 2, 1/2, \(10^{-3}\) | −.0003 (\(k=.23\)) | +.0007 (\(k=.06\)) | .0520 (\(k=.06\)) | [−1.16, −0.20] |
| 5, 1/3, \(10^{-3}\) | −.0022 (\(k=.24\)) | +.0349 (\(k=.06\)) | .0498 (\(k=.06\)) | [−2.86, −0.57] |

So \(L\) is positive at all 1000 energies, and it is never clearly below the law. No exceptional energy. The large positive differences are at very small \(k\): there \(\sqrt{\eta/\pi}\,|\langle\log|T|\rangle|\) is as large as \(k\), the law gives a number near 0 or below 0, but \(L\) stays positive. A scan with the step 0.01 in \(k\) cannot exclude a narrower dip. Only the proof does this.

### 4.4 Large denominators
Scaled differences \((L/\sqrt{\pi\varepsilon}-k)\sqrt{\pi/\eta}\) at the same six values of \(k\) (3000 cells; errors .005 to .06, estimated from the fluctuations in the run):

| \(\mu\) | \(p/q\) | \(\eta=10^{-3}\) | \(\eta=10^{-4}\) |
|---|---|---|---|
| 2 | 5/13 | −.545 −.874 −.586 −.623 −1.084 −.326 | −.559 −.880 −.581 −.630 −1.074 −.324 |
| 2 | 34/89 | −.625 −.897 −.608 −.605 −1.063 −.323 | −.593 −.881 −.590 −.626 −1.058 −.317 |
| 4 | 5/13 | −2.217 −1.867 −2.065 −2.010 −2.372 −1.621 | −2.345 −1.890 −2.063 −2.014 −2.370 −1.613 |
| 4 | 34/89 | −2.168 −1.880 −2.094 −2.039 −2.375 −1.595 | −2.316 −1.857 −2.049 −2.019 −2.354 −1.601 |

44 of the 48 values agree with the model column of 4.2 within two errors. The other four: for \(\mu=4\), \(k=0.1\), \(\eta=10^{-3}\) (two values) the difference is an effect of the finite \(\eta\), because the value for \(\frac01\) is also \(-2.22\) there. For \(\frac{34}{89}\), \(\eta=10^{-3}\), I repeated the runs with three times more steps (`lattice_bigq_repeat.txt`): at \(\mu=2\), \(k=0.1\) three runs give \(-.579,\ -.569,\ -.551\) instead of \(-.625\), and at \(\mu=4\), \(k=0.5\) one run gives \(-1.98\) (model \(-2.01\)). So the errors of the short runs are a little too optimistic, and there is no sign of a loss for large \(q\).

### 4.5 Complex phase, and the formulas of Section 3
*Convexity.* \(\mu=4\), \(\eta=10^{-3}\), \(p/q=0/1\); the same for \(\frac12\) and for \(\alpha<\frac25\) up to \(5\cdot10^{-3}\). Scaled differences at \(\tau=0,\ 0.1,\ 0.2383,\ 0.4,\ 0.5,\ 1\): for \(k=0.2\): \(-1.865,\ -1.865,\ -1.853,\ -1.595,\ -1.395,\ -0.395\); for \(k=1\): \(-2.369,\ -2.169,\ -1.893,\ -1.569,\ -1.369,\ -0.369\). They are convex, with the slopes 0 and 2 that Jensen's formula for \(T\) predicts.

*Identities* (`own_identities.py`, \(q\) up to 317, \(\tau=0.37\)): (3.3), (3.4), the recursion of Lemma 1, (6.2), (6.4) and the commutator formula hold up to rounding errors (the largest one is \(4\cdot10^{-4}\) in (3.3) for \(q=317\), where the numbers \(n^2\alpha\) are very large). The constants are uniformly bounded in \(q\): \(|Q|\le2.8\,q^{3/2}\varepsilon\), \(\sum_{\mathcal B}|P|^2\le0.46\,q^2\), the constant for \(g\) in (3.8) is at most 13.1, that for \(\mathcal P\) at most 8.7, and that for \(B_n'\) at most 1.05.

### 4.6 Lemma 2
`own_lemma2.py`: \(\mu=0.5,2,4.5\); \(k=0.1,0.5,1.6\); \(\tau=4,25,100\); even and odd \(f\). In all 54 cases \(\Re B\ge\int|g'|^2\), \(-\Im B=k^2\int|g|^2\), (5.2) and \(F(0)>0\) hold. Whenever the two conditions "\(\tau\) large" hold, \(F\) is increasing. In three cases where they fail (\(\mu=4.5\), and \((k,\tau)=(0.1,4),(0.1,25),(0.5,4)\)) \(F\) decreases slightly at some points (by at most \(2\cdot10^{-3}\) from one output point to the next).

### 4.7 Lemmas 4 and 5
`own_resolvent.py`: the smallest singular value of \(B^\rho_K\), divided by \(\pi\varepsilon\), tends to a positive number for \(\eta\to0\), and it is the same for \(q=1,2,5\): 0.0295 (\(\mu=1\), \(k=0.5\), \(\tau=0.3\), \(|r|=0.4\)); 0.0088 (4, 1, 0.3, 0.8); 0.335 (2, 1.6, 0.5, 1.3); 0.0003 (4, 0.2, 0.1, 0.15; only 24 phases, see below). For \(\tau=0\) and an energy inside a band it goes to 0. So the complex phase is really needed.

*The hardest of these four cases, \(\mu=4\), \(k=0.2\), \(\tau=0.1\), \(|r|=0.15\).* For the limit operator with the weight the minimum is 0.00021 (240 phases, two step sizes, two lengths). For the full operator \(B^\rho\) the smallest value over many random \((x,y)\), divided by \(\pi\varepsilon\), is

| \(p/q\) | \(\eta=10^{-3}\) | \(\eta=3\cdot10^{-4}\) | \(\eta=10^{-4}\) | \(\eta=3\cdot10^{-5}\) |
|---|---|---|---|---|
| 0/1 | .00000 | .00021 | .00022 | .00025 |
| 1/2 | .00002 | .00025 | .00023 | .00021 |
| 2/5 | .00001 | .00004 | .00020 | .00021 |
| 5/13 | – | – | .00022 | .00021 |

So for small \(\eta\) the full operator has the lower bound of the limit operator, for every \(q\) that I tried, as Lemma 5 says. For \(\eta\ge3\cdot10^{-4}\) it can be almost singular, because neighbouring cells still interact: the factor \(e^{-(k-|r|)\sqrt{\pi/\eta}}\) is \(6\cdot10^{-3}\) for \(\eta=3\cdot10^{-4}\) and \(10^{-7}\) for \(\eta=3\cdot10^{-5}\). This is no contradiction, because Lemma 5 is a statement for \(\eta\le\eta_0\). It shows that \(\eta_0\) has to be small.

### 4.8 Corollary B
`own_corB.py`: the lowest eigenvalue of \(h_{\mu,3\pi/4}\) is \(-0.141\) (\(\mu=0.5\)), \(-0.4235\) (1), \(-0.759\) (1.5), \(-1.121\) (2). The lowest point of the spectrum of \(L+V\), divided by \(\pi\varepsilon\), is about \(-0.443\) (\(\mu=1\)) and \(-1.20\) (\(\mu=2\)) for \(\frac01,\frac12,\frac25,\frac5{13}\) and \(\eta=10^{-2},10^{-3}\). (Three of the 16 runs gave a clearly higher value, \(-0.027\), \(-0.279\) and \(-1.12\), because the phases of their few cells did not come near the best one. With 8 random \((x,y)\) each, the lowest values in these cases are \(-0.444\), \(-0.443\), \(-1.202\); `own_corB_repeat.txt`.) So (8.2) holds with \(k_*^2\approx0.2\).

## 5. How large are the constants?

The proof gives no explicit \(\eta_0\), because Corollary 3 and Lemma 4 use compactness. The numbers in 4.7 give an idea. The gluing in Lemma 5 needs \(\|T\|\le\frac12\), and \(\|T\|\) is about \(\sqrt\eta\) times 10 to 100 divided by the smallest singular value. For the parameters of Corollary B (\(1\le\mu\le2\)) this means that \(\eta_0\) is about \(10^{-6}\) or smaller. This is my rough estimate, not a proof. Then
- the constant in (c) is \(c'=\frac{\eta_0}5\), about \(10^{-7}\) or smaller;
- the constant in (b) is \(c\approx\log(1+\eta_0)\cdot\frac23\cdot\frac{12\log2}{\pi^2}\approx0.56\,\eta_0\), so it is of the same size;
- in (a) one needs partial quotients larger than \(\frac1{\eta_0}\), about \(10^6\).

This does not touch the statements. But "positive density" and "positive measure" must not be read as "a good part". The numbers in 4.2 suggest that the law itself is good for \(\eta\le10^{-2}\).

## 6. Literature check

**Question: is it known that for almost every frequency there are arbitrarily small couplings with a positive exponent at ALL energies near the edges of the spectrum? Does it follow from one of the papers in the task?** I found no such result, and it does not follow from these papers. In all of them the frequency is small depending on \(\lambda\) (or \(\lambda\) is fixed and \(\alpha\) tends to a rational number), so for a fixed \(\alpha\) the couplings are bounded from below. And in all of them a small set of energies is excluded; near an edge this set could contain the spectrum.

| Source | What I read | Result |
|---|---|---|
| J. Bourgain, LNM 1745 (2000), 37–66, Prop. 5 (refereed) | first two pages | \(L>0\) for \(E\in\mathcal E_\lambda\subset[-2,2]\), \(\operatorname{mes}([-2,2]\setminus\mathcal E_\lambda)\to0\) for \(\lambda\to0\), "provided we assume" \(|\omega|<\varepsilon(\lambda)\) |
| J. Bourgain, J. Anal. Math. 87 (2002), 37–75, Theorem 2 (refereed) | first two pages | "For all \(\lambda>0\), there is a set \(\omega\) of positive measure such that \(H=\lambda(\cos\frac{n(n-1)}2\omega)\delta_{nn'}+\Delta\) has some point spectrum whose closure has positive measure." |
| J. Bourgain, J. Anal. Math. 88 (2002), 221–254 (refereed) | first two pages | two frequencies. On the method: "similar to the method used in [B] (in the context of the skew shift—see [B], Theorem 2). Notice that also here, the frequency vector \(\omega\) will be assumed small. First we construct a tiny set \(\mathcal E\) … such that if \(E\in\mathcal E_0\setminus\mathcal E\), there is positivity of the Lyapounov exponent" |
| H. Krüger, *On positive Lyapunov exponent for the skew-shift potential*, preprint, April 2010, not published | TeX from the web archive of his page at Rice University: Introduction, Section 3 | Theorem 1.1: potential \(2\lambda\cos(2\pi\alpha n^2)\); for small \(\lambda\) and all irrational \(0<\alpha<\alpha_0(\lambda)\): \(L(E)\ge\gamma_0\lambda^2\) for \(E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]\) outside a set of measure at most \(\tau\). **Missing in the text.** |
| H. Krüger, DCDS Suppl. 2011, 874–880 | full text | quoted correctly in the text; \(\lambda\) small depending on the prime \(p\), \(\alpha\to\frac{2a}p\) |
| R. Han, M. Lemm, W. Schlag, Ergodic Theory Dynam. Systems 40 (2020), 2788–2853 (refereed) | Introduction | on Bourgain's Theorem 2: "a set of \(\omega\in\mathbb T\) with positive measure (which decreases to 0 as \(\lambda\to0\))"; on Bourgain 2000: "for small \(\lambda>0\), and most energies, the Lyapunov exponent is positive if \(0<\omega<\omega_0(\lambda)\) (which decreases to 0 as \(\lambda\to0\))"; both "require the smallness of \(\omega\)" |
| R. Han, M. Lemm, W. Schlag, J. Spectr. Theory 10 (2020) (refereed) | Introduction | quotations in the text are right; no lower bound for \(L\) |
| C. Wang, Commun. Math. Res. (2026), doi:10.4208/cmr.2026-0041 (refereed) | full text; proof not checked | Theorem 1.1: for \(\lambda f\) with a class of \(f\) that contains the cosine, every \(\lambda>0\), and \(\omega\) in a set of positive measure: \(L(E)>c(\lambda,\omega)>0\) for \(E\in I_f\setminus A_\omega\), \(I_f=[\lambda\lVert f\rVert_\infty+2-\frac{\delta_f}2,\lambda\lVert f\rVert_\infty+2]\), and localization in a part of \(I_f\) of positive measure. Section 3.1: \(\omega\in[N_0^{-3},2N_0^{-3}]\) with \(N_0\) large depending on \(\lambda\). **So positivity and localization near the upper edge, for every \(\lambda>0\), are known for special small frequencies. Missing in the text.** |
| R. Han, W. Schlag, Adv. Math. 490 (2026), 110832 (refereed) | Theorem 1.7 | rational \(\alpha\), zero exponent; no conflict (3.19) |
| Y. Shi, L. Wen, arXiv:2611.18320 (unrefereed) | Introduction | tangent potential, all couplings; they write that for the cosine Bourgain's Theorem 2 is what is known |

I also searched arXiv, Crossref, the web, and the papers that cite the three papers of Bourgain. I found nothing else at small coupling.

**What is new, as far as I can see:** no exceptional energies; the asymptotic value; uniformity in \(q\), and so almost every \(\alpha\) and, for every small \(\lambda\), a set of frequencies whose measure does not tend to 0. L¹-continuity of the exponent in \(\alpha\), as in Krüger 2011, cannot give this. It gives positivity at most energies only, and the same argument works for the almost Mathieu operator, where the exponent is zero on the spectrum.

## 7. Fixes, exact old and new text

### 7.1 Required

**F1 (Section 11, "Known", item on J. Anal. Math. 87).**
Old: "- J. Bourgain, J. Anal. Math. 87 (2002), Theorem 2 (first two pages read): for every \(\lambda>0\) there is a set of frequencies of positive measure for which \(\lambda\cos(2\pi\alpha n^2)\) gives an operator with some point spectrum."
New: "- J. Bourgain, *On the spectrum of lattice Schrödinger operators with deterministic potential*, J. Anal. Math. 87 (2002), 37–75, Theorem 2 (first two pages read): for every \(\lambda>0\) there is a set of frequencies \(\omega\) of positive measure for which the operator with the potential \(\lambda\cos(\frac{n(n-1)}2\omega)\) has some point spectrum whose closure has positive measure. The frequencies are small, and their measure tends to \(0\) for \(\lambda\to0\) (R. Han, M. Lemm, W. Schlag, Ergodic Theory Dynam. Systems 40 (2020), 2788–2853, Introduction). In part II (J. Anal. Math. 88 (2002), p. 221) he describes a similar method, in which the exponent is positive on an interval of energies outside of a "tiny set"."

**F2 (Section 11, "Known", two new items after F1).**
New: "- H. Krüger, *On positive Lyapunov exponent for the skew-shift potential*, preprint, April 2010, not published (TeX in the web archive of his page at Rice University), Theorem 1.1, potential \(2\lambda\cos(2\pi\alpha n^2)\): for given \(\delta,\tau>0\) and small \(\lambda\) there is an \(\alpha_0(\lambda)>0\) such that for every irrational \(\alpha\in(0,\alpha_0(\lambda))\) one has \(L(E)\ge\gamma_0\lambda^2\) for all \(E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]\) outside a set of measure at most \(\tau\)."
New: "- C. Wang, *Anderson localization for the skew-shift Schrödinger operators with arbitrary coupling*, Commun. Math. Res. (2026), doi:10.4208/cmr.2026-0041 (refereed; proof not checked by us), Theorem 1.1, for potentials \(\lambda f\) with a class of functions \(f\) that contains the cosine: for every \(\lambda>0\) and a set of frequencies of positive measure the exponent is bounded from below by a positive number on a short interval of energies that ends at \(\lambda\|f\|_\infty+2\), outside an exceptional set of small measure, and there is localization in a part of this interval of positive measure. In the proof the frequencies lie in \([N_0^{-3},2N_0^{-3}]\), where \(N_0\) is large depending on \(\lambda\)."

**F3 (Section 11, "New, as far as I know").**
Old: "**New, as far as I know:** Theorem A (positivity without exceptional energies, with the asymptotic value, near \(\pm2\), uniformly in the denominator \(q\)); positivity on a non-empty part of the spectrum for almost every frequency and arbitrarily small couplings (Corollary B(a), (b)); absence of absolutely continuous spectrum there (d)."
New: "**New, as far as I know:** Theorem A (positivity without exceptional energies, with the asymptotic value, near \(\pm2\), uniformly in the denominator \(q\)); positivity at all energies \(|E|\ge2+\omega\), and so on a non-empty part of the spectrum, for almost every frequency and arbitrarily small couplings (Corollary B(a), (b)), and for every small \(\lambda\) for a set of frequencies whose measure is bounded from below independently of \(\lambda\) (Corollary B(c)); absence of absolutely continuous spectrum there (d). **Not new** is that for every small \(\lambda\) and some frequencies the exponent is positive at most energies of an interval that contains spectrum, also near an edge of the spectrum, with localization in a part of it (Bourgain 2000 and 2002, Krüger 2010, Wang 2026, see above). There the frequencies are small depending on \(\lambda\), their measure tends to \(0\) for \(\lambda\to0\), and a small set of energies is excluded."

**F4 (Section 12 and Section 11, "Open").**
Old (Section 12): "Nothing is proved for \(|E|\le2\), nothing for all small \(\lambda\) with a fixed \(\alpha\), and nothing about localization."
New: "Nothing is proved here for \(|E|<2+\omega\) (this contains the bulk of the spectrum, and it can contain spectrum just outside of \([-2,2]\)), nothing for all small \(\lambda\) with a fixed \(\alpha\), and nothing about localization."
Old (Section 11): "**Open:** energies in \([-2,2]\) (the bulk of the spectrum);"
New: "**Open:** energies with \(|E|<2+\omega\), in particular \([-2,2]\) (the bulk of the spectrum);"

**F5 (proof of Corollary B(e)).**
Old: "In the proof of [N, Theorem 1] (last section of its proof, with \(\mu\) in the compact set \(\mathcal M\) of [N]) the gaps are the intervals \(I_j\), \(j\ge2\), and they lie around the energies \(-2-\pi\varepsilon k_j^2\) with numbers \(k_2>k_3>\dots\) that do not depend on \(\varepsilon,q\) and that are bounded from below for \(\mu\in\mathcal M\), for each \(j\). The interval \(I_j\) is in a gap if \(\eta\) is smaller than a number that depends only on \(j\). The integrated density of states takes different positive values in them, so there is spectrum below the first one and between two of them. So for given \(N\) the first \(N\) of these gaps lie below \(-2-\pi\varepsilon\kappa_N^2\) with a number \(\kappa_N>0\) that depends only on \(N\)."
New: "The proof of [N, Theorem 1] (last section, with \(\mu\) in the compact set \(\mathcal M\) of [N]) gives intervals \(I_j\), \(j\ge2\), around the energies \(-2-\pi\varepsilon k_j^2\), with numbers \(k_2>k_3>\dots\) that do not depend on \(\varepsilon,q\) and that are bounded from below for \(\mu\in\mathcal M\), for each \(j\). If \(\eta\) is smaller than a number that depends only on \(j\), then \(I_2,\dots,I_j\) contain no spectrum, and there is spectrum below \(I_2\) and between \(I_i\) and \(I_{i+1}\) for \(2\le i<j\), because the integrated density of states takes different positive values in them. Let \(N\) be given, and let \(\eta\) be so small that this holds for \(j=N+2\). The \(N\) gaps that contain \(I_2,\dots,I_{N+1}\) lie below \(I_{N+2}\), because there is spectrum between \(I_{N+1}\) and \(I_{N+2}\). So they lie below \(-2-\pi\varepsilon\kappa_N^2\) with \(\kappa_N:=\inf_{\mu\in\mathcal M}k_{N+2}>0\)."

**F6 (header).**
Old: "AI-generated (Grok Bot using Grok Build), not refereed, no human has checked it. Not audited yet."
New: "AI-generated (Grok Bot using Grok Build), not refereed, no human has checked it. One hostile audit by another AI agent (`AUDIT-2-edges.md`: valid with minor fixes). Not independently reconstructed."

### 7.2 Optional

- **O1.** (3.6): say that the bounds for \(a_0\) also hold at \(n+1\) if \(\varepsilon\) is smaller than an absolute constant. In the proof of Theorem A: "so small that Lemma 1 and Lemma 5 hold" (Lemma 1 uses \(\eta\le\frac1{32}\), Section 3 only \(\eta_0\le\frac1{16}\)).
- **O2.** One sentence on measurability after the definition of \(\Lambda^+(\alpha)\): "\(\Lambda^+(\alpha)\) is measurable: the exponent is upper semicontinuous in \((\alpha,\lambda,E)\) and \(\omega\) can be taken rational. For (b) and (c) one only needs the explicit unions of intervals in the proof."
- **O3.** Say in Section 12 that \(\eta_0\), \(c\), \(c'\), \(\lambda_0\) are not explicit and very small (\(c\approx0.56\,\eta_0\), \(c'=\eta_0/5\)).
- **O4.** The printed title of Krüger 2011 is "Asymptotic of gaps at small coupling and applications **to** the skew-shift Schrödinger operator".
- **O5.** The sentence "So far, however, there has been little concrete evidence for Conjecture 1.1" goes on in [HLS] with the results of Bourgain and Krüger. Say this, so that the quotation is not misleading.
- **O6.** Section 9: the error is \(\sqrt{\eta/\pi}\,\langle\log|T|\rangle+O(\eta)\) at all energies (4.2). This is more exact than the remark on the Thouless formula.
- **O7.** Write the number of steps of `lyapc` into `edges/out.txt`.

### 7.3 The drafts `SHEET-TEXT.md` (sha256 `98a9b9bb…`) and `RELATION-2-edges.md` (`f3db4bc9…`)

The mathematics in both drafts is right, and the draft of the sheet already states that there was no reconstruction. Required changes:

- **S1** (`SHEET-TEXT.md`, first paragraph). Old: "It is small, and we prove nothing for energies in \([-2,2]\), nothing for all small couplings with a fixed frequency, and nothing on localization." New: "It is small. We prove nothing for energies inside of this interval, which contains the bulk of the spectrum, nothing for all small couplings with a fixed frequency, and nothing on localization."
- **S2** ("What was known"). Old: "For small \(\lambda\) there are theorems of Bourgain for frequencies near \(0\) that are chosen after \(\lambda\), with exceptional sets of energies (see the list of evidence: Lecture Notes in Math. 1745 (2000), 37--66, and J. Anal. Math. 87 (2002), 37--75; also C.~Wang, 2026), and a theorem of H.~Kr\"uger" New: "For small \(\lambda\) there are theorems of Bourgain for frequencies near \(0\) that are chosen after \(\lambda\), with exceptional sets of energies (see the list of evidence: Lecture Notes in Math. 1745 (2000), 37--66, and J. Anal. Math. 87 (2002), 37--75). H.~Kr\"uger has a quantitative version of the first one (preprint 2010, not published), and C.~Wang (2026) extended the second one to other potentials: for every \(\lambda>0\) and special small frequencies this paper proves positivity near the upper end of the spectrum, outside of a small set of energies, and localization in a part of this region. There is also a theorem of H.~Kr\"uger"
- **S3** ("What stays open"). Old: "The energies in \([-2,2]\);" New: "The energies with \(|E|<2+\omega\), in particular all of \([-2,2]\);"
- **S4** (list of evidence, new item). "H.~Kr\"uger, `On positive Lyapunov exponent for the skew-shift potential', preprint, April 2010, not published (Introduction and Section 3 read), Theorem 1.1: for small \(\lambda\) and all irrational \(0<\alpha<\alpha_0(\lambda)\) one has \(L(E)\ge\gamma_0\lambda^2\) for the potential \(2\lambda\cos(2\pi\alpha n^2)\) and all \(E\in[-2+\delta,-\delta]\cup[\delta,2-\delta]\) outside a set of measure at most \(\tau\)." The same as a new row in the table of `RELATION-2-edges.md`.
- **S5** (`problems.yaml`). Old: "nothing for energies in [-2,2]" New: "nothing for energies with |E| < 2 + omega, which contain the bulk of the spectrum"
- **S6** (README line). Old: the line in Section 4 of the draft. New: the short sentence in 8.2.

## 8. Label, public sentence, sentences not accepted

### 8.1 Label
Half disk, **"partial progress (audited, not independently reconstructed)"**. I accept the half disk: the result is a true special case of the question (positivity on a non-empty part of the spectrum, at arbitrarily small coupling, for almost every frequency), it is new as far as I found, and it is not automatic (Section 2). The sheet stays OPEN. The word "verified" must not be used, because in this project it means audit and blind reconstruction. If the sheet cannot show the restrictions next to the label, then I would not use the half disk.

### 8.2 Accepted public sentence
For the sheet:

> **Partial progress (audited, not independently reconstructed).** For almost every frequency \(\alpha\) there are arbitrarily small couplings \(\lambda>0\) for which the Lyapunov exponent is positive at every energy with \(|E|\ge2+\omega\), where \(\omega>0\) depends on \(\alpha\) and \(\lambda\), and a non-empty part of the spectrum lies at these energies. This result says nothing about energies with \(|E|<2+\omega\), where the bulk of the spectrum lies, nothing about the other small couplings at the same \(\alpha\), and nothing about localization. The question stays open.

These two paragraphs have to stand next to it:

> Known before: for small \(\lambda\), positivity at most energies for small frequencies that depend on \(\lambda\) (J. Bourgain 2000, 2002; H. Krüger 2010, unpublished), and for every \(\lambda>0\) and special small frequencies positivity near the upper edge of the spectrum outside of a small set of energies, with localization in a part of this region (C. Wang 2026, after J. Bourgain 2002).
>
> The proof was generated by an AI system (Grok Bot using Grok Build) and checked by one other AI agent. An attempt of an independent reconstruction was stopped before it gave a result. The proof is not refereed, and no human has checked it.

Short form for the README:

> P185, skew-shift: for almost every frequency there are couplings that tend to 0 for which the Lyapunov exponent is positive at all energies near the two ends of the spectrum; the bulk of the spectrum, all small couplings and localization stay open (partial progress, audited, not independently reconstructed).

### 8.3 Sentences that must not be used
- "The Lyapunov exponent is positive at small coupling for almost every frequency", without the restriction to \(|E|\ge2+\omega\) and to special couplings.
- "for all energies", "on the whole spectrum", "on most of the spectrum", "on a positive proportion of the spectrum".
- "for all small couplings" or "for every small \(\lambda\)" at a fixed frequency.
- "Anderson localization near the edges", "pure point spectrum".
- "The first positivity result at small coupling", "the first result near the edge of the spectrum".
- "verified", "independently reconstructed", "blind reconstruction", "two independent checks" for Theorem A or Corollary B.
- "for Diophantine frequencies", "for the golden mean".
- "\(L\sim\lambda^2\)". Here \(L\approx k\sqrt{\pi\varepsilon}\), which is of the order \(\sqrt\lambda\,q^{-1/4}\).
- "a large set of couplings" or "a large set of frequencies". The constants are extremely small (Section 5).
- "P185 is solved" or "Bourgain's conjecture is proved for almost every frequency".

## 9. What I did not check

- The full texts of Bourgain's three papers. I read only the first two pages of each and what later papers say about them.
- The proofs in Krüger 2010 and Wang 2026. I only use their statements.
- [N] beyond the last part that (e) uses. Its own audit says VALID.
- The third band end \(-0.0007\) in Section 9 of the text (floating point, not used).
- The computer-assisted part of [SG]. It is not used here.
- `CONSTRUCTOR-3-average.md` (new at 16:38, another theorem, about averages over energies inside of the band). It does not use the audited text and is not covered by this audit.
- No formal proof check. No human has read this report.

## 10. Comparison at the end

16:56 UTC:
- `CONSTRUCTOR-2-edges.md` is byte for byte the same as the frozen copy, sha256 `db390ca91c52260ce76c05948957f56a67a0f067893164a85d6295256ef57638`. The author's file `VERSION-2-edges.txt` calls this state "final version for the audit". So the verdict holds for the file on the disk.
- The programs and the output in `edges/` have not changed.
- `RELATION-2-edges.md` and `SHEET-TEXT.md` have the hashes of Section 7.3. All "Old" texts in Section 7 occur in the files word for word (checked by a program).
- The sources are the ones that I used: [SG] sha256 `8f99dddb6b76e70b5376292a5795ef1dc75459c5dcd3ce83dba6ccbddf09ec5d`, [N] sha256 `d1036e601f2340ee9e26085b9c002d397ee9e123c4aa613accceedfac0f72db9`.
- The paper that `SHEET-TEXT.md` names (`papers/p185-lyapunov-exponent-skew-shift-edges.tex`) is not in `papers/` yet. This report says nothing about it. It has to be compared with the frozen text first.
- `CONSTRUCTOR-3-average.md` (16:38) is new. It is not covered (Section 9).

## 11. Files in `audit-edges/`

| File | Content |
|---|---|
| `CONSTRUCTOR-2-edges_frozen_1600.md`, `frozen-edges/` | the audited text and the author's programs (sha256: `lyap.c` `07b5d1b1…`, `lyapc.c` `6250f975…`, `out.txt` `88d75b3c…`) |
| `rerun/` | the author's programs, run again |
| `own_lyap.c`, `run_lattice.sh`, `run_bigq.sh`, `lattice_*.txt` | my program for the exponent and its results |
| `own_model.c`, `model_*.txt` | Jost function of the model operator |
| `run_scan.sh`, `scan_*.txt`, `scan_compare.py` | the scan in 4.3 |
| `own_identities.py`, `own_lemma2.py`, `own_eig.py`, `own_corB.py`, `own_corB_repeat.py` and their `.txt` files | checks of the formulas, of Lemma 2, of the band edges and of (8.2) |
| `own_resolvent.py`, `own_resolvent_small_eta.py`, `own_resolvent_more_phases.py`, `own_resolvent_uniform_q.py` and their `.txt` files | checks of Lemmas 4 and 5 (4.7) |
| `refs/` | downloaded papers and extracts (not for the repository) |

## 12. Comparison with the paper (22 December 2026, 18:40 UTC)

| File | sha256 | Result |
|---|---|---|
| `papers/p185-lyapunov-exponent-skew-shift-edges.tex` (17:15, 15 pages); copy `audit-edges/paper-1715/paper_frozen_dc249a2b.tex` | `dc249a2bdb5fce3d7de0d42ae0ae28a8c93237d728d862e78d0e052bd7d67d00` | **VALID WITH MINOR FIXES.** The theorem, the corollary, all proofs and all constants agree with the audited text. No formula and no step has to be changed. Two sentences in Remark 3 and one missing credit have to be corrected (12.6). |
| `papers/p185-lyapunov-exponent-skew-shift-edges.pdf` | `d15bbf48e10d08fd7610cb9f3a11f9dc589ce983ce74bf64e61bc606812da9ce` | compiled from this file (12.7) |
| `CONSTRUCTOR-2-edges.md`, state of 17:15 | `188923d6ddd35374b8956f5d3735c26d05f331bb4bfb6714e2ece1611277ff77` | F1 to F6 are entered word for word (checked by a program). Otherwise only Section 13 is new. |

*Names.* [SG] = `papers/p192-skew-shift-spectral-gaps.tex`. [MG] in the paper is [N] in the text: `papers/p192-many-gaps-skew-shift.tex`. P1 to P5 are the corrections in 12.6.

*How I compared.* I read Sections 2 to 7 of the paper three times from the first to the last line against the frozen text, and I derived every step again. A program (`audit-edges/paper-1715/compare_formulas.py`) compared all formulas, 732 in the text and 780 in the paper. It found 125 formulas of the text without a literal copy in the paper. I looked at each of them. They are the same formulas with other names (\(M\to N\), \(k_1\to k^*\), \(G\to\mathcal G\), \(L\to L_0\), \(\vartheta\to\chi\), \(\mathcal K_i\to M_i\)), or \(\frac1{16}\) is replaced by \(\frac1{32}\), or they belong to a place that the paper proves in more detail (12.3).

### 12.1 Statements and steps

| Text | Paper | Result |
|---|---|---|
| Theorem A | Theorem 1 | the same |
| Corollary B, definition of \(\Lambda^+(\alpha)\), (a) to (d) | Corollary 2 | the same. In (c) the paper says that the set contains all irrational points of an open set of measure at least \(c'\). This is a little stronger, and the proof gives it. |
| Corollary B (e) | Remark 3 | the same, with the numbers of F5 (\(j=N+2\), \(\kappa_N=\inf k_{N+2}\)). It agrees with the proof of [N, Theorem 1]. Wording: 12.6, P1 |
| Section 3, reductions, complex phase, (3.1) to (3.4) | Sections 2.1 to 2.3, (2.1) to (2.6), Lemma 4 | the same; the Gauss sums are now proved |
| (3.5), (3.6), (3.7), (3.8) | Section 2.4, (2.7) to (2.13), Lemmas 5 and 6 | the same estimates, now with full proofs |
| Lemma 1 | Lemma 7 | the same |
| Lemma 2, Corollary 3 | Lemma 8, Corollary 9 | the same |
| Lemmas 4, 5 | Lemmas 10, 11 | the same |
| Lemma 6, proof of Theorem A | Lemma 12, end of Section 6 | the same |
| no counterpart | Remark 13 (rational \(\alpha\), fixed \(x\)) | new and right: Lemma 4 holds for fixed \(x\), and the bounds in Lemmas 7 and 12 hold for all \((x,y)\) |
| Section 8 | Section 7 | the same |
| Section 9 | Section 8 | all numbers agree with the text, with `edges/out.txt` and with `papers/ancillary/p192-many-gaps/model_eigenvalues_out.txt`. [N, Section 7] agrees with the three intervals. |

### 12.2 Constants

I checked these one by one: \(\eta_0\le\frac1{32}\) (then \(q\sqrt\varepsilon\le\frac14\), \(\ell\ge32q\), \(8q+4\le\ell\)); \(\frac7{8q}\) and \(|a_j|\le\frac{2q}{|j|}\); the blocks in \(W_K\); \(S=\eta^{-1/4}\) and the error \(C\eta^{1/4}\sqrt\varepsilon\); \(c_k=\frac1{\sqrt2}\min(1,\frac{k^2}2)\); \(\kappa_*=\frac14\min(\delta',k_*)\) with \(k_*-2\kappa_*>|r_*|\); \(\delta'=\min(\frac\delta3,\frac{k_0}2)\) and \(\frac{1+\tau}{1-\tau}\le3\); \(-2k_*^2\), \(-\frac32k_*^2\), \(\omega=\pi\varepsilon k_*^2\); in Section 7.3 the intervals \(J_n\), the condition \(4\eta_0<1\), \(\frac9{4\pi^2}>\frac15\) and \(c'=\frac{\eta_0}5\). All of them are right. The letters \(C\) depend only on \(\mu_1,k_0,k_1,\delta\), as the paper says; from Section 5 on they also depend on \(\delta'\) and on the \(\tau_i\), which are functions of these four numbers.

### 12.3 What is new in the paper

The text quoted (3.3) to (3.6) from [SG]. The paper proves them (Sections 2.3 and 2.4). **So Theorem 1 and Corollary 2 do not depend on [SG] any more.** I derived all these steps by hand: the Fourier expansion of the Gauss sum and \(|\beta_j|=q^{-1/2}\), \(c_K\), \(\gamma_K\), \(\varphi_K\); the bounds for \(a_j\) and \(a_0\); \(Q\); the mean square of \(P\) on blocks by Parseval; Lemmas 5 and 6; the primitive with the cut-off. They are right. The case \(q=1\) is right too (there the sums over \(j\ne0\) are empty).

I also tested them with a program (`check_new_parts.py`): 160 random sets of parameters, \(1\le q\le200\), \(6\cdot10^{-4}\le\eta\le\frac1{32}\), \(0.2\le\mu\le5\), \(|\tau|\le1\). The expansion (2.4) holds with an error of \(10^{-8}\) (rounding). The explicit bounds in (2.7) and before (2.10) hold. All constants \(C\) in (2.8) to (2.10), (2.12), (2.13) and in Lemmas 5 and 6 were at most 5 (Lemma 5: 0.42, Lemma 6: 0.18, after division by \(\mu\)).

Also right: the sentence on the measurability of \(\Lambda^+(\alpha)\) (O2); the paragraph on the size of the constants (O3); \(\alpha\in(0,1)\) without loss of generality in part (a).

### 12.4 Fixes F1 to F6 and optional points

| Fix | Where in the paper | Done? |
|---|---|---|
| F1 (Bourgain 2002, I and II) | Section 1.4, "Energies near the top" | yes. The potential, "point spectrum whose closure has positive measure", the small measure of the set of frequencies and the "tiny set" are right. One word is missing: P4 |
| F2 (Krüger 2010, Wang 2026) | Section 1.4 | yes. The numbers of the theorems, the energy intervals and the conditions agree with the sources |
| F3 (new and not new) | end of Section 1.4 | yes |
| F4 (\(|E|<2+\omega\)) | abstract, Section 1.5 (i) | yes |
| F5 (\(\kappa_N\)) | Remark 3 | yes |
| F6 (status) | abstract, Provenance | yes |
| O1 to O5 | Sections 1.2, 1.4, 2.1, 2.4, references | done. O6 and O7 are not used, this is fine |

*Quotations and references.* I compared with the sources again: Han–Lemm–Schlag 2020 (both papers), Han–Schlag 2026 (Theorem 1.7), Krüger 2010, 2011 (J. Anal. Math., Theorems 2.6 to 2.8) and 2011 (DCDS), Wang 2026, Bourgain 2002 II (p. 221), Wang–Peng–Piao 2026 (title and authors, version 2), and the volume and page data of the journals (Crossref). No error.

### 12.5 Section 8 of this report

The abstract, Section 1.2 and Section 1.5 contain all restrictions of 8.2: \(|E|\ge2+\omega\), special couplings, nothing on the bulk, nothing on localization. None of the sentences of 8.3 occurs in the paper. The Provenance says: one hostile audit by another AI agent, one attempt of a reconstruction stopped and not repeated, no human check. This is right. The abstract says "unrefereed". The sheet (`problem.tex`, sha256 `447ed3be…`) contains the accepted sentence of 8.2 word for word, and the lines in `README.md` and `project_status.yaml` contain the restrictions.

### 12.6 Corrections, exact old and new text

I tested all of them together in a copy: it compiles, 15 pages, no undefined reference.

**P1 (Remark 3, required).** The first sentence gives [SG] a result that only [MG] has: [SG] proves one gap, [MG] proves \(N\) gaps. In the last sentence "one step of which" is unclear: each of the two papers has its own computer-assisted step, and the remark needs only the one of [MG].

Old:
```latex
In \cite{SG,MG} it is shown that for almost every $\alpha$ and every $N$ there are arbitrarily small $\lambda$ for which the spectrum of $H$ has at least $N$ gaps near $-2$.
```
New:
```latex
In \cite{MG} it is shown that for almost every $\alpha$ and every $N$ there are arbitrarily small $\lambda$ for which the spectrum of $H$ has at least $N$ gaps near $-2$; for $N=1$ this was proved in \cite{SG}.
```
Old:
```latex
This remark uses the unrefereed texts \cite{SG,MG}, one step of which is computer-assisted; the rest of the paper does not depend on them.
```
New:
```latex
This remark uses the unrefereed text \cite{MG}, one step of which is computer-assisted, and \cite{MG} uses some elementary statements from \cite{SG}. The rest of the paper does not depend on these two texts.
```

**P2 (credit, required).** The abstract says that the question goes back to Bourgain. But Bourgain himself gives the credit to physicists (Discrete Contin. Dyn. Syst. 10 (2004), p. 80, quoted on the sheet P185): "Models such as (5.2) were studied by Fishman and coauthors, who conjectured (and provided certain numerical and analytical evidence in it's favor, see [B-F]) that […] there is typically AL for any \(\lambda>0\) (also if \(\lambda\) is small)." I found this when I audited Theorem C. My Section 6 did not mention it. (The new text for Section 1.1 below is incomplete, see 12.9.)

Old (abstract):
```latex
It is an open question, going back to Bourgain, whether its Lyapunov exponent
```
New:
```latex
It is an open question, asked by Bourgain and before him in the physics literature, whether its Lyapunov exponent
```
Old (Section 1.1):
```latex
It is expected that $H$ behaves like a Schr\"odinger operator with a random potential for every $\lambda\ne0$. For the exponent
```
New:
```latex
It is expected that $H$ behaves like a Schr\"odinger operator with a random potential for every $\lambda\ne0$. For small $\lambda$ and the potentials $\lambda\cos(\pi\alpha n^\nu)$, $\nu\ge2$, Griniasty and Fishman \cite{GF} concluded in 1988, from perturbation theory and computations, that all states are localized, with the localization length of the random model; see also \cite{BrF} and \cite[p.~80]{Bo04}. For the exponent
```
New references (before `Da17` and before `HLS20a`):
```latex
\bibitem[BrF92]{BrF} N.~Brenner and S.~Fishman, \emph{Pseudo-randomness and localization}, Nonlinearity \textbf{5} (1992), no.~1, 211--235. We read only the abstract.

\bibitem[GF88]{GF} M.~Griniasty and S.~Fishman, \emph{Localization by pseudorandom potentials in one dimension}, Phys. Rev. Lett. \textbf{60} (1988), no.~13, 1334--1337.
```

**P3 (abstract, recommended).** Section 7.1 proves this for irrational \(\alpha\) and \(1\le\mu\le2\). (For irrational \(\alpha\) and \(1\le\mu\le\mu_1\) the same proof works, with constants that depend on \(\mu_1\).) For rational \(\alpha\) the spectrum depends on \((x,y)\), and nothing is proved for a given \((x,y)\).

Old: `and for $\mu\ge1$ a part of the spectrum of $H$ lies in this region.`
New: `and for irrational $\alpha$ and $1\le\mu\le2$ a part of the spectrum of $H$ lies in this region.`

**P4 (Section 1.4, recommended).** Part II of Bourgain's paper is about quasi-periodic potentials with two frequencies, not about the skew-shift.

Old: `he describes a proof that is similar to the one of this theorem: the frequencies are small,`
New: `he describes a similar proof for quasi-periodic potentials with two frequencies: the frequencies are small,`

**P5 (Remark 3, optional).** Inside of a gap \(L>0\) is trivial. So "at the same energies" says less than is meant.

Old: `and the positive exponent occur at the same energies.`
New: `and the positive exponent occur in the same range of energies.`

### 12.7 Compilation

`pdflatex` (two passes) in an empty folder: no error, 15 pages, no undefined reference, one overfull box of 1.2 pt (abstract). The text of the new PDF is the same as the text of the PDF in `papers/`.

### 12.8 Result

The verdict of this report holds for the paper: **Theorem 1 and Corollary 2 are right as stated, and their proofs are complete.** The label stays "partial progress (audited, not independently reconstructed)". The accepted sentences of Section 8 do not change. After P1 and P2 (and, better, P3 and P4) are entered, it is enough to compare the changed lines with 12.6. A new audit is needed only if something else is changed.

*Not checked in the comparison:* the points of Section 9; [SG] and [MG] beyond the places that Remark 3 uses; Brenner–Fishman 1992 beyond the abstract. `CONSTRUCTOR-3-average.md` is audited in `AUDIT-3-average.md`. `CONSTRUCTOR-4-bulk.md` is not covered.

*New files:* `audit-edges/paper-1715/` with the frozen paper, `compare_formulas.py`, `compare_formulas.txt`, `check_new_parts.py`, `check_new_parts.txt`.

### 12.9 Check of the corrected paper (22 December 2026, 19:05 UTC)

`papers/p185-lyapunov-exponent-skew-shift-edges.tex` (`97b8b4ac8fdf41b9b711a13bbbc11865a3091b2bec7d66917cc5b9300ab636d2`), `.pdf` (`b0b7ff1006b914cf8741ae7ee12acf79a7104007fb4b6f7f0732fdf78ae7bb86`): P1 to P5 are entered word for word (a program applied 12.6 to the committed version `dc249a2b…` and compared). The only other change is the sentence "We read a machine-made text of the letter." at [GF88]. A new build gives the same 15 pages, pixel by pixel, and no undefined reference.

**One line still has to change. The omission is mine (P2, Section 1.1).** The conclusion is attributed to the right authors, but they state it "for generic values of \(\alpha\) and \(\nu\)" and for \(|n|^\nu\) (abstract of the letter, publisher's text in OpenAlex). For rational \(\alpha\) and \(\nu=2\) the potential is periodic, and no state is localized. Old: `For small $\lambda$ and the potentials $\lambda\cos(\pi\alpha n^\nu)$, $\nu\ge2$, Griniasty and Fishman` New: `For small $\lambda$, generic $\alpha$ and the potentials $\lambda\cos(\pi\alpha|n|^\nu)$, $\nu\ge2$, Griniasty and Fishman` With exactly this change the tex has the sha256 `1f37ae450fcb7926ac765f038d199ab4c0c8fa89099e3216900157f2c9fead9d`. I compiled it: 15 pages, no undefined reference. The paper is then **RELEASED**, without a new check.
