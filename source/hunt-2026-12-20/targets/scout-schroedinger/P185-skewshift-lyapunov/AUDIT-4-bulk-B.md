# AUDIT 4-bulk, referee B: Theorem D and Corollary E (P185, skew-shift, energies inside \((-2,2)\))

22 December 2026. AI-generated report (Grok Bot using Grok Build), no human has checked it.
Audited text: `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md`, sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9` (identical with `CONSTRUCTOR-4-bulk.md`).
I have not opened the files of the other referee (`audit-bulk/A/`), nor any earlier audit report of P185 (a few source files of papers were copied from `audit-edges/refs/`). My programs and outputs are in `audit-bulk/B/`.

## 0. Verdict

**VALID.** I derived every step again by hand and found no gap and no error. My own programs confirm each part of the structure separately (cell matrix, phases, cone field, exponent at several complex heights). Only wording points remain (Section 4), none of them touches the proof.

*Lemma 1 uniform in \(q\) (Section 6, opinion):* **yes, very probably, for \(\sin\kappa\ge c\) and \(q^2\varepsilon\le\eta_0(c,\rho,A_1)\)**, at least for those \(p/q\) that are needed for almost every \(\alpha\). I give a route with three short steps. The numerics support it up to \(q=1597\) for the cells and \(q=46368\) for the blocks. This is not a proof and must not be announced.

## 1. Claim as stated

*Theorem D.* There are absolute \(A_0,C_0\). For \(q\ge1\), \(0<\rho\le\frac14\), \(A_1\ge A_0\) there is \(\varepsilon_0(q,\rho,A_1)>0\) such that for all reduced \(p/q\), all \(0<\varepsilon=|\alpha-p/q|\le\varepsilon_0\), all \(\lambda=A\sqrt{q\varepsilon}\) with \(A_0\le A\le A_1\) and **all** \(E=2\cos\kappa\) with \(\|2q\kappa/\pi\|\ge\rho\): \(|L(E)/L_*(E)-1|\le C_0\frac{\log A}A\le\frac12\), \(L_*=\frac{\lambda^2}{4(4-E^2)}\).

*Corollary E.* (a) \(q=1\): positivity for all \(\alpha\in[\lambda^2/A_1^2,\lambda^2/A_0^2]\), \(\lambda\le\lambda_0\), on energies that carry at least \(1-3\rho\) of the density of states. (b) no absolutely continuous spectrum there. (c) a dense \(G_\delta\) set of frequencies with arbitrarily small couplings.

## 2. Does it answer the question of the sheet?

Sheet (P185): "*Skew-shift Schrödinger operators: positive Lyapunov exponent and Anderson localization at small (all) coupling*"; conjecture as quoted there from Kielstra and Lemm: "*Let \(\omega\) be irrational. For every \(\lambda>0\) and every \(E\in\mathbb R\), it holds that \(L(\lambda,E)>0\).*"

**No, it is a partial result**, and the text says so (Sections 1 and 9). What is missing: a fixed typical \(\alpha\) with small couplings; all small couplings for one \(\alpha\); the energies in \(\mathcal X_\rho(q)\) (always \(0,\pm2\)); localization. The status of the sheet stays OPEN.

## 3. Step-by-step check

My notation: \(\eta=q^2\varepsilon\), \(\ell=\frac1{q\varepsilon}=\frac q\eta\), \(u=(n-\frac12-c_K)/\ell\in[-\frac12,\frac12]\), \(\nu=\frac{s^2}{8\pi}\). I write \(D(t)=\mathrm{diag}(e^{it},e^{-it})\).

| Step | Result |
|---|---|
| 2.1 reductions | OK |
| 2.2 convexity | OK |
| 2.3 interaction picture (2.1) | OK |
| 2.4 Gauss sums (2.2), (2.3) | OK |
| 2.5 resonances (2.5), identity (2.6) | OK |
| Lemma 1 | OK |
| Lemma 2 | OK |
| Choice of \(T\), \(\varepsilon_0\) | OK |
| Lemma 3 | OK |
| Lemma 4 | OK |
| Section 5 | OK |
| Corollary E (a), (b), (c) | OK |

**3.1 Reductions.** \((\alpha,x,y)\to(-\alpha,-x,-y)\) changes the sign of \(\theta_n\), and \(E\to-E\) is the pair \(\psi\to(-1)^n\psi\), \(y\to y+\frac12\); \(\kappa\to\pi-\kappa\) changes the signed distance \(\varrho\) of \(q\kappa/\pi\) to \(\mathbb Z\) into \(-\varrho\). \(\|2q\kappa/\pi\|\ge\rho\iff\frac\rho2\le|\varrho|\le\frac12-\frac\rho2\). \(\sin\kappa\ge\sin\frac{\pi\rho}{2q}\), so \(s\) stays in a compact interval that depends on \(q,\rho,A_1\) only. The size of \(\mathcal X_\rho(q)\): the \(\kappa\)-length is \(2\pi\rho\), \(|dE|\le2\,d\kappa\); both numbers \(4\pi\rho\) and \(2\rho\) are right.

**3.2 Convexity.** \(\det M_n=1\), so \(\log\|M_n\|\ge0\). For fixed \(x\) it is subharmonic in \(y+\frac{i\tau}{2\pi}\) and 1-periodic in \(y\). Means are convex in \(\tau\), and so is the limit.

**3.3 Interaction picture.** With \(\delta=\delta a\,e^{i\kappa n}=-\delta b\,e^{-i\kappa n}\) the equation gives \(2i\sin\kappa\,\delta=-V\psi(n)\), hence \(\delta a=iv_n(a+be^{-2i\kappa n})\), \(\delta b=-iv_n(ae^{2i\kappa n}+b)\). This is (2.1). Trace and determinant of \(W_n\) vanish.

**3.4 Gauss sums.** Shift \(n\to n+r\) in \(\beta_j\): \(\beta_{j-pr}=\beta_je(\frac{rj}q-\frac{pr(r-q)}{2q})\). So all \(|\beta_j|\) are equal, \(=q^{-1/2}\). The relation at \(j\) and at \(j+h\) gives \(b_{j-h}-b_j=2\pi(\frac{rj}q-\ast)\), \(b_{j+h}-b_j=-2\pi(\frac{r(j+h)}q-\ast)\) with the same \(\ast\); the sum is \(-2\pi rh/q\). This is (2.3). Checked numerically for all \(q\le40\), all \(p,h,j\) (error \(4\cdot10^{-14}\)). (2.2) is the completed square with \(c_K=\frac12-\frac{\xi+K}{q\varepsilon}\).

**3.5 Resonances.** \(\dot\varphi_\nu\in\mathbb Z\) only at \(u\in\mathbb Z\) (diagonal) or \(u\in\pm\varrho+\mathbb Z\) (off-diagonal), after division by the period \(\ell\) of the cells. At \(u=-\varrho\): entry 12 with \(\sigma=1\) would need \(2\varrho\in\mathbb Z\), so only \(\sigma=-1\), \(j\equiv-h\) remains; at \(u=\varrho\): entry 12 has \(\sigma=1\), \(j\equiv h\). So each window has exactly the terms listed in the text. The completed squares give
\[
z_K^\pm=z_K+b_{K\mp h}-b_K\pm2\pi\tfrac\varrho qc_K-\pi\tfrac{\varrho^2\ell}q ,\qquad
z_K^++z_K^-=2z_K-\tfrac{2\pi rh}q-\tfrac{2\pi\varrho^2\ell}q .
\]
The terms \(\pm2\pi\varrho c_K/q\) cancel and (2.3) removes the dependence on \(K\). So (2.6) is correct, with \(\chi'=-\frac{2\pi rh}q-\frac{2\pi\varrho^2\ell}q\), \(pr\equiv h\) mod \(q\).

**3.6 Lemma 1.** All orders derived again.

- *Windows.* The non-resonant terms have \(\|\dot\varphi\|\ge\frac\rho{5q}\), so their partial sums (with the factor \(\sqrt\varepsilon\)) are \(O(C_1\sqrt\varepsilon)\). One transformation \(1-S_n\) leaves \(O(C_1\varepsilon)\) per step, and there are \(O(T/\sqrt\varepsilon)\) steps. The Euler method for \(u'=B_\bullet u\) on \([-T,T]\) gives \(O(C_{1,T}\sqrt\varepsilon)\).
- *Between the windows, first order.* \(|Q_n|\le\frac{C_1}{\sqrt\varepsilon r}\), \(|E_n|+|W_n||Q|^2\le\frac{C_1}{\sqrt\varepsilon r^2}\), sum \(\le\frac{C_1}T\).
- *Second order.* The products \(Q_nW_n\) contain four classes of terms: (i) paired; (ii) constant frequency \(\frac{j-j'}q\), or \(\frac{j-j'}q\mp\vartheta\), at distance \(\ge\frac\rho{2q}\) from \(\mathbb Z\); (iii) \(\ddot\varphi=\pm2\varepsilon\), partial sums \(O(\varepsilon^{-1/2})\) by (3.2); there is no fourth class, because \(\sigma'=-\sigma\), \(j=j'\), \(\varsigma+\varsigma'\ne0\) belongs to (ii) with frequency \(\mp\vartheta\). For the paired terms \(g(f)+g(-f)=1\) gives \(-1\) from \(Q_{11}W_{11}\) and \(1+\frac i2[\dots]\) from \(Q_{12}W_{21}\), so the real parts cancel. With \(\sum_{j\bmod q}\cot\pi(x+\frac jq)=q\cot\pi qx\) I get the closed form
\[
d_n=\frac{s^2}{8\ell}\bigl[\cot\pi(\varrho-u)+\cot\pi(\varrho+u)\bigr], \tag{B1}
\]
  which contains \(q\) only through \(\ell\), and does not contain \(p\). Its antiderivative in \(u\) is \(\frac1\pi\log\bigl|\frac{\sin\pi(\varrho+u)}{\sin\pi(\varrho-u)}\bigr|\) (times \(\frac{s^2}8\)). (ii) and (iii) are removed by \(1+R_n\), \(|R_n|\le\frac{C_1}{\sqrt\varepsilon r}\); the remainder is \(\frac{C_1}{\sqrt\varepsilon r^2}\) again.
- *Third order.* Nothing is left: \(\sum(|E_n''|+d_n^2)\le C_1(\frac1T+\frac{\sqrt\varepsilon}T)\).
- *Order of the constants.* \(C_1(q,\rho,A_1)\), then \(T\), then \(\varepsilon_1(T,q,\rho,A_1)\). \(C_1\) contains no \(T\): this uses \(\|\mathcal U^T_\pm\|\le C_1\) for all \(T\) from Lemma 2, and \(|F_T|\le2\). No circularity.
- The \(\chi_i\) are real and depend only on \(s,\varrho,\ell,T\varepsilon^{-1/2}\). This is needed later (same \(f_1\) in all cells), and it is true.

**3.7 Lemma 2.** \(w_1''+2\pi itw_1'-\frac{s^2}4w_1=0\); the integral with \(\xi^{-1+i\nu}\) solves it. For \(t\to-\infty\) the path passes the saddle \(\xi_0=-2\pi t>0\) with argument 0, for \(t\to+\infty\) with argument \(-\pi\), so \(|w_1'|\) grows from \(2\pi\) to \(2\pi e^{\pi\nu}\), \(\pi\nu=\frac{s^2}8\). This agrees with the classical Landau–Zener formula. The passage from \(|w_2(T)/w_2(-T)|\) to \(|a_T|\) uses \(w_1(-T)=O(\frac1T)\) and \(|b_T|\le|a_T|\). OK.

**3.8 Lemma 3.** \(h=1+\kappa_1e^{2iz-2i\zeta}\), \(|h(z_b)|\ge1-e^{-3/4}>\frac12\); Jensen between the radii 6.4 and 13; \(h/B\) with the Blaschke product; Harnack on the half disc: \(\sqrt{\pi^2+\frac1{64}}<3.15<3.2\). The excluded heights have measure \(<\frac18\). All constants are absolute. OK.

**3.9 Lemma 4.** The two rank-one formulas (4.1), (4.2) are identities. \(f_1\) is the same function for all cells because of (2.6) *and* because the \(\chi_i\) do not depend on \(K\). The coupling to the next cell is \(1+\kappa_2e^{-i(z^+_{K-1}+z^-_K)}\) with \(|\kappa_2|=\frac{|b|^2}{|a|^2}\) and \(|e^{-i(\cdot)}|=e^{2\tau}\ge e^{1/2}\); here no relation between the phases of different cells is needed. The numbers \(0.6\), \(0.29\), \(\frac1{10}\), \(\frac1{20}\), \(\frac1{40}\) are consistent. The vector \((1,0)^T\) is in the cone. OK.

**3.10 Section 5.** \(\|M_\pm\|\le3.1|a|\) for \(|\tau|\le1\); (5.1) holds; Fatou needs \(\log\|M_n\|\ge0\), which is true. With \(\tau\in[\frac14,\frac12]\): \(\mathcal L(0)\ge\frac{\mathcal L(\tau)-\tau\mathcal L(1)}{1-\tau}\ge\frac1\ell(\frac{s^2}4-Cs\log s)\). Since \(s\ge\frac A2\), (1.1) follows. \(A_0\) and \(C_0\) are absolute, because \(q,\rho,A_1\) enter only through \(T\) and \(\varepsilon_0\). OK.

**3.11 Corollary E.** (a) \(\varepsilon=\alpha\le\lambda_0^2/A_0^2=\varepsilon_0\). The min-max estimate \(N_\lambda(X)\le N_0(X)+Cm\sqrt\lambda\) is right, \(m=3\), \(N_0(\mathcal X_\rho(1))=2\rho\). (b) Ishii–Pastur; the skew-shift is ergodic for irrational \(\alpha\). (c) The sets \(\mathcal O_n\) are open and dense; \(\frac{A_0+n}2\ge A_0\) for large \(n\); the sizes \(4\pi\rho_n<\frac1n\) and \(2\rho_n+\frac1{2n}<\frac1n\) are right. OK.

## 4. Remarks on the text (none affects the validity)

- **R1.** (3.1) needs \(\|\dot\varphi(n)\|\ge4\varepsilon\). This is said only one line later. Please put the condition into (3.1).
- **R2.** State (B1) in Lemma 1. It is shorter than the sum over \(j\), and it shows at once that the \(\chi_i\) do not depend on \(p,q\). It is also the first step to uniformity in \(q\).
- **R3.** (b): what is proved is that the absolutely continuous part of the spectral measures gives no mass to \([-2,2]\setminus\mathcal X_\rho(q)\). If "no absolutely continuous spectrum" is read as "\(\sigma_{ac}\) does not meet this set", the end points of the (closed) set are not covered. Use the sentence of the proof in the statement.
- **R4.** The excluded set is not an artefact of the proof (numerics, `lyap1_pred.txt`, `lyap3_table.txt`). With \(q=3\), \(\varepsilon=1.15\cdot10^{-6}\), exactly at the centres, for \(A=4\) and \(A=8\): \(L/L_*=6.9\) and \(6.5\) at \(E=2\cos\frac\pi3=1\) (\(q\kappa/\pi\) an integer); \(0.49\) and \(0.28\) at \(E=2\cos\frac\pi6\); \(0.76\) and \(0.49\) at \(E=0\) (\(q\kappa/\pi\) a half-integer; here the convergence is slow and the values depend on the initial phase). At distance \(0.03\) in \(q\kappa/\pi\) the ratio is between 0.8 and 1.07 again. So (1.1) seems to be false at the centres, and the true width of the anomaly seems to be of order \(\sqrt{q^2\varepsilon}\). One sentence in Section 1 would be useful.
- **R5.** The error term is far from sharp. The structure of Lemma 1 gives, up to \(O(e^{-cs^2})\) and for \(\varepsilon\to0\), \(\ell L(E)=\frac{s^2}4+\frac1{2\pi}\int_0^{2\pi}\log|f_1(\Gamma)|\,d\Gamma\), and the last integral is \(O(s^{-1/2})\). My numerics agree with this formula (Section 5.2). This is only a remark; no change is needed.
- **R6.** Section 7, item 4: in Han–Schlag, Theorem 1.7, the operator has the potential \(2\lambda\cos2\pi(x+ny+n(n-1)\frac pq)\), so \(\alpha=\frac{2p}q\), \(q\ge3\); the exponent is averaged over the phase only, for a *fixed Diophantine* linear frequency \(y\), and it vanishes on the spectrum of that operator. The comparison in the text is still right, because the proof of Theorem D works for each fixed \(x\). Please add "for each fixed Diophantine \(x\)" and the factor 2 of the coupling.
- **R7.** Section 8 should also name: H. Krüger, *Asymptotic of gaps at small coupling and applications to the skew-shift Schrödinger operator*, DCDS Supplement 2011, 874–880 (it is on the sheet). It treats frequencies near \(\frac{2a}p\), \(p\) prime, and energies in windows of length of order \(\lambda/\sqrt p\) around \(2\cos\frac{\pi l}p\). These points are centres of \(\mathcal X_\rho(q)\), so the two results complement each other. Without this reference the sentence "it works near every rational number" gives a wrong picture.
- **R8.** Credit for the value \(L_*\) and for the mechanism. Griniasty and Fishman (PRL 60 (1988), 1334–1337) state, from numerics and perturbation theory for \(\lambda\cos\pi\alpha|n|^\nu\), that for \(\nu\ge2\) the localization length equals that of the random model. Thouless (PRL 61 (1988), 2141–2143) explains localization for a slowly varying period, away from the band centre, "by local regions in which the Bragg condition allows backward scattering". This is the resonance mechanism used here. (I read only the two abstracts.) The author should read and cite both.

## 5. Computations (floating point, not part of the proof)

In `own_cell.py` and `own_lyap.c` all phases are exact integers mod \(2^{64}\), with dyadic \(\alpha,x,y\); in the block programs of Section 6 only the rational part of the phase is exact. One core.

**5.1 Exact cell matrix against the product of three matrices** (`own_cell.py`). \(\mathcal U_\pm^T\) from the ODE, \(\chi_i\) from (B1), random \((x,y,K)\). Relative error \(\|T^{ex}_K-T_K\|/\|T_K^{ex}\|\) / largest entry of the difference divided by \(\|T^{ex}_K\|\), mean of 8 samples, \(\tau=0\):

| | \(q^2\varepsilon\) | \(T=2.5\) | 5 | 10 | 20 | 40 | 80 |
|---|---|---|---|---|---|---|---|
| \(q=1\), \(s=2.47\), \(\varrho=0.30\) | \(10^{-6}\) | .251/.132 | .201/.104 | .091/.048 | .049/.025 | .088/.044 | .209/.106 |
| | \(10^{-7}\) | .492/.259 | .471/.240 | .202/.104 | .103/.054 | .044/.023 | .093/.047 |
| \(q=2\), \(s=2.10\), \(\varrho=0.20\) | \(10^{-6}\) | .693/.359 | .314/.159 | .176/.092 | .192/.101 | .400/.206 | .863/.442 |
| | \(10^{-7}\) | .304/.158 | .129/.065 | .057/.030 | .031/.018 | .040/.023 | .078/.042 |
| \(q=3\), \(s=2.04\), \(\varrho=0.32\) | \(10^{-6}\) | .183/.100 | .121/.061 | .052/.026 | .023/.012 | .015/.009 | .040/.023 |
| | \(10^{-7}\) | .410/.217 | .208/.105 | .089/.046 | .043/.022 | .023/.011 | .028/.015 |
| \(q=5\), \(s=2.03\), \(\varrho=0.21\) | \(10^{-6}\) | .257/.139 | .153/.078 | .070/.037 | .068/.037 | .132/.072 | .287/.154 |
| | \(10^{-7}\) | .230/.122 | .124/.063 | .055/.029 | .027/.015 | .030/.018 | .064/.034 |

So the error is about \(\frac cT\) as long as \(T\sqrt{q^2\varepsilon}\) is small, and then it grows like \(T\sqrt{q^2\varepsilon}\): exactly the form \(\frac{C_1}T+C_{1,T}\sqrt\varepsilon\) of Lemma 1. The same holds for \(\tau=0.4\) (file `own_cell_T.out`). \(|a_T|e^{-s^2/8}=0.995\) to \(1.0015\) for \(T\ge40\).

*A sharper form.* For \(T\to\infty\) the phases \(\chi_i\) combine with \(b_T\), and I find
\[
T_K^{ex}\to\begin{pmatrix}a&-\bar be^{iz_K^-}\\-be^{-iz_K^-}&a\end{pmatrix}D(\zeta)\begin{pmatrix}a&be^{-iz_K^+}\\\bar be^{iz_K^+}&a\end{pmatrix},\qquad a=e^{\pi\nu},\quad\zeta=s\cos(z_K+\tfrac\pi4), \tag{B2}
\]
\[
b=-\tfrac s{2\pi}e^{\pi\nu/2}\sinh(\pi\nu)\Gamma(i\nu)e^{-i\pi/4}\exp\Bigl(i\nu\log\frac{\pi q^2\varepsilon}{2\sin^2(2\pi\varrho)}\Bigr).
\]
(Checked numerically only.) Relative error, maximum of 8 samples, \(q^2\varepsilon=10^{-3},\dots,10^{-6}\): \(q=1\): .68, .13, .064, .016; \(q=2\): 1.4, .17, .027, .010; \(q=3\): .58, .29, .031, .011; \(q=5\): 1.1, .55, .082, .018. This is \(O(\sqrt{q^2\varepsilon})\), perhaps with a logarithm, in the norm and so for every entry.

**5.2 The exponent** (`own_lyap.c`, `own_predict.py`). Direct iteration of the Schrödinger transfer matrix, 2000 to 4000 cells, against the formula of R5 with (B2) (no fit parameter). \(\varepsilon q^2=1.04\cdot10^{-5}\), \(\tau=0\):

| \(q\) | \(E\) | \(A=4\): \(\ell L\), formula, \(L/L_*\) | \(A=8\): \(\ell L\), formula, \(L/L_*\) |
|---|---|---|---|
| 1 | 1.902 | 10.554(12), 10.581, 1.008 | 42.000(31), 41.992, 1.003 |
| 1 | 1.618 | 3.008(15), 3.045, 1.039 | 11.721(19), 11.744, 1.012 |
| 1 | 1.176 | 1.478(10), 1.482, 0.967 | 6.297(17), 6.283, 1.030 |
| 1 | 0.618 | 1.170(10), 1.238, 1.058 | 4.449(20), 4.440, 1.006 |
| 2 | 1.705 | 3.806(13), 3.822, 1.039 | 14.566(18), 14.623, 0.994 |
| 2 | 1.176 | 1.704(16), 1.664, 1.115 | 6.100(23), 6.073, 0.998 |
| 3 | 1.932 | 14.903(20), 14.739, 0.998 | 59.776(19), 59.755, 1.001 |
| 3 | 1.338 | 1.779(14), 1.803, 0.983 | 7.197(18), 7.297, 0.994 |
| 5 | 1.458 | 2.212(13), 2.234, 1.037 | 8.502(20), 8.497, 0.996 |
| 5 | 0.188 | 0.973(12), 0.970, 0.964 | 4.193(18), 4.200, 1.039 |

At the heights \(\tau=0.1,0.25,0.5,0.75,1\) (\(q=1,2,3,5\), 20 values, `lyap2_pred.txt`) the direct exponent agrees with the product of the matrices (B2) within 2 percent (largest difference: \(q=1\), \(\tau=0.5\), 3.785 against 3.861).

**5.3 Lemmas 3 and 4 on exact matrices** (`own_small.py`). For \(s=4,8,16,32\) the best height in \([\frac14,\frac12]\) has \(\min|f_1|\ge0.67\), with 0 to 2 zeros in the strip: much better than \(e^{-C_2s\log s}\). For \(q=3\), \(A=6,9,12\) and 60 consecutive *exact* cell matrices at this height, the cone ratio is always \(\ge0.36\) (the proof needs 0.1 and predicts at least 0.29), and \(\|T_Kv\|/(|a|^2|\ell_+\cdot v||f_1|)\) is between 1.47 and 2.22, for \(A\ge9\) between 1.53 and 1.71; the theory gives \(\|\mathbf e\|\approx1.63\).

**5.4 The author's programs.** I ran `cell.py`, `ltau.c` and `special.c` again (`rerun/`). All five output files are reproduced identically.

## 6. Can Lemma 1 be made uniform in \(q\)? (opinion with reasons, not a proof)

**Opinion: yes**, for energies with \(\sin\kappa\ge c>0\) and \(\eta=q^2\varepsilon\le\eta_0(c,\rho,A_1)\), with an error of the form \(\frac CT+C_T\sqrt\eta\log\frac1\eta\), at least for all \(p/q\) whose partial quotients satisfy \(a_{k-j}\le M(1+j)^2\) (counted from the last one backwards; \(\eta_0\) then depends on \(M\) too). This class is enough for almost every \(\alpha\).

*What does not work.* The present proof sums absolute values over the \(q\) Fourier terms, so \(C_1\) grows with \(q\). Even the best first-order bound does not repair this: \(\sum_{n\in\mathcal C_K}|W_n|\) grows like \(\sqrt q\) at fixed \(\eta\), so finitely many transformations are not enough. Near \(E=\pm2\) uniformity fails for a simple reason: \(s=\frac A{2\sin\kappa}\) can be of order \(qA\).

*What works, I think.* Use blocks of \(q\) consecutive steps as new steps. There are \(\frac1\eta\) blocks in a cell. Put \(\delta=\frac{\lambda\sqrt q}{2\sin\kappa}=s\sqrt\eta\). For an interval \(I\) let \(P_I=\prod_I(1+W_n)\), \(X_I=\sum_IW_n\), \(\mathbb X_I=\sum_{m<n\in I}W_nW_m\).

1. *Two estimates for exponential sums*, for all \(I\) with \(|I|\le q\), uniformly in \(q,p,x,y,\vartheta\) in the class above:
\[
|X_I|\le C\delta\sqrt{\tfrac{|I|}q}\,\bigl(1+\log\tfrac q{|I|}\bigr)^C,\qquad|\mathbb X_I|\le C\delta^2\,\tfrac{|I|}q\bigl(1+\log\tfrac q{|I|}\bigr)^C. \tag{B3}
\]
   The first is the classical bound for incomplete Gauss sums. For the second I cut the triangle \(m<n\) smoothly into dyadic boxes \(D_1\times D_2\) in the coordinates "distances to the two nearest edges" (unimodular coordinates), and use Weyl differencing in two variables. The number of \(h\in\mathbb Z^2\) with \(|h_i|\le D_i\), \(\|\alpha(Sh)_i\|\le D_i^{-1}\) (\(S\) an integer matrix with determinant \(\pm1\)) is bounded, up to the logarithmic factors, and each box contributes \(O(\sqrt{D_1D_2})\). The only exception is the pair of opposite signs close to the diagonal; there the sum over the other variable is a geometric series and can be done directly. The dyadic sums converge, so there is no factor \(\log q\).
2. *Discrete sewing lemma.* By (B3) the control \(\omega(I)=(C\delta)^p\frac{|I|}q\) with a fixed \(2<p<3\) satisfies \(|X_I|\le\omega(I)^{1/p}\), \(|\mathbb X_I|\le\omega(I)^{2/p}\). Chen's relation \(\mathbb X_{I\cup J}=\mathbb X_I+\mathbb X_J+X_JX_I\) and the usual removal of points give \(|P_I-1-X_I-\mathbb X_I|\le C\omega(I)^{3/p}\le C\delta^3\). This replaces the infinitely many transformations.
3. *Lemma 1 for the block cocycle.* A block matrix is \(1+\delta\sum_\nu A_\nu(u)e(\varphi_\nu)+\delta^2\sum B_{\nu\mu}(u)e(\varphi_\nu+\varphi_\mu)+O(\delta^3)\), with six phases of the type of the case \(q=1\) (second difference \(\pm\eta\), frequencies \(\sigma u+\varsigma\varrho\)). The amplitudes are, as functions of \(u\), exponential sums with frequencies in \([-2,2]\), and they are bounded by (B3), so their derivatives are bounded too (Bernstein). The proof of Lemma 1 then goes through with \(\varepsilon\) replaced by \(\eta\). The total third-order error is \(\frac1\eta\delta^3=s^3\sqrt\eta\). One point needs care: the second-order terms with block frequency zero now contain also the pairs \(j\ne j'\) with \(\sigma'=-\sigma\), and their coefficients depend on \(K\). For frozen \(u\) their mean over a block of length \(q\) is zero, because \(\sum_{n}e(\frac{(j-j')n}q)=0\). So the drift per block is again given by (B1), up to an error with an additional factor \(\eta\), and it is real, diagonal and independent of \(K\).

Sections 4 and 5 use only Lemma 1 and \(s\le\frac{A_1}{2c}\), so they need no change.

*Consequence, if this is carried out.* For almost every \(\alpha\) there are infinitely many convergents \(p_k/q_k\) with \(q_k^2|\alpha-\frac{p_k}{q_k}|\le\eta_0\) and \(a_{k-j}\le M(1+j)^2\) for all \(0\le j<k\) (ergodicity of the Gauss map; the event has positive measure if \(M\) is large). So for almost every \(\alpha\) there would be intervals of couplings tending to 0 with \(L\ge\frac12L_*\) on \(\{|E|\le2-c'\}\setminus\mathcal X_\rho(q_k)\). *Not* all small couplings, and nothing for \(\alpha\) with all partial quotients below \(\frac1{\eta_0}\). Warning: the density-of-states estimate of Corollary E does not carry over (\(q\sqrt\lambda\to\infty\) at fixed \(\eta\)). Use the rotation number at the end points of \(\mathcal X_\rho(q)\) instead: there Lemma 1 bounds the extra rotation per cell, which gives \(|N_\lambda-N_0|\le\frac{C}{\ell}\) at each end point and \(2\rho+C\eta\) in total.

*Numerical support.*
- Cells (`own_cell_q.out`): maximum over 6 samples of the relative error of (B2), \(s=2.5\), \(\varrho=0.3\), \(\tau=0.3\), up to five values of \(p\) for each \(q\in\{1,2,3,5,8,13,34,89,233,610,1597\}\). For \(q^2\varepsilon=10^{-4}\) it is between 0.08 and 0.23 for all \(q\), without growth (\(q=1\): 0.12; \(q=1597\): 0.10 to 0.14). For \(q^2\varepsilon=10^{-3}\): 0.18 to 0.82, without growth.
- Blocks (`own_block.out`): the maxima of \(|X_I|/\delta\), \(|\mathbb X_I|/\delta^2\), \(|P_I-1-X_I-\mathbb X_I|/\delta^3\) over \(|I|\le q\) and 400 random blocks stay below 3.5, 3.5, 3.1 for \(q=13,\dots,10946\) and golden, extreme (\(p=1\), \(p\approx\frac q2\)) and random \(p\); the means are constant (about 1.7, 1.2, 0.7).
- All scales (`own_block_scales.out`): for golden and random \(p/q\), \(q=10946\) and \(46368\), the three ratios with the powers \((|I|/q)^{1/2},|I|/q,(|I|/q)^{3/2}\) are flat over all dyadic lengths. For \(p=1\) they are large at intermediate lengths (\(\sim q^{1/4}\) for the first), as they must be, and bounded again at \(|I|=q\).
- Exponents (`lyap4_pred.txt`): \(q=233\) and \(987\) with \(q^2\varepsilon=10^{-4}\): \(L/L_*\) between 0.88 and 1.22 for \(A=4\), between 0.94 and 1.02 for \(A=8\), in agreement with the formula of R5; one of the values (\(q=987\), \(A=8\), \(E=-0.39\): 3.89(8) against 4.18) is 3.7 standard errors away from it.

## 7. Literature

Read at the place cited: Krüger arXiv:0905.1791, Theorem 2.6; Krüger 2010 preprint (`SkewLamSq`), abstract and Theorem 1.1; Krüger, DCDS Suppl. 2011, Introduction; Han–Schlag arXiv:2309.03423 (Adv. Math. 490 (2026) 110832), Theorem 1.7 and Remark 1.8; C. Wang, Theorem 1.1; Bourgain LNM 1745, pages 37–38. Abstracts only: Thouless 1988, Griniasty–Fishman 1988. arXiv searches ("skew-shift" with Lyapunov, Schrödinger, localization; Landau–Zener with Lyapunov exponent) on 22 December 2026.

- Section 8 describes Bourgain's Proposition 5 correctly (page 37: positivity for \(E\in\mathcal E_\lambda\), \(|[-2,2]\setminus\mathcal E_\lambda|\to0\), if the frequency is \(<\varepsilon(\lambda)\)). Krüger's Theorem 2.6 states it slightly differently ("\(\alpha(\lambda)\) from a set of positive measure"). Krüger 2010, Theorem 1.1 is described correctly (potential \(2\lambda\cos2\pi\alpha n^2\)).
- I found no earlier theorem that gives positivity at *all* energies of a part of the spectrum inside \((-2,2)\) for this operator at small coupling. The novelty sentence is acceptable with "as far as we know", together with R7 and R8.

## 8. Label and public sentences

Label: **partial result**; the question stays **OPEN**.

*I accept:* "For the skew-shift operator with cosine potential and coupling \(\lambda=A\sqrt{q|\alpha-p/q|}\) (\(A\) large and bounded, \(\alpha\) sufficiently close to \(p/q\), depending on \(q\)), the Lyapunov exponent is positive, and equal to the Figotin–Pastur value up to a relative error \(O(\log A/A)\), at every energy in \((-2,2)\) outside small explicit intervals around the points \(2\cos\frac{\pi m}{2q}\)."

*I accept:* "For small \(\lambda\) and every \(\alpha\) between \(\lambda^2/A_1^2\) and \(\lambda^2/A_0^2\) the exponent is at least \(\lambda^2/32\) outside small neighbourhoods of \(E=0\) and \(E=\pm2\)."

*I do not accept:* "positive Lyapunov exponent at small coupling" without the relation between \(\lambda\) and \(\alpha\); "for typical frequencies" or "for almost every frequency" (Section 6 is an opinion); "localization"; "at all energies" without the excluded intervals; "most energies" as the new point (this was known for \(\alpha\) small, depending on \(\lambda\)).

## 9. What I did not check

The files `CONSTRUCTOR.md` (exponent at \(E=0\)), `CONSTRUCTOR-2-edges.md` and `CONSTRUCTOR-3-average.md`, which the text mentions but does not use in the proof. The full texts of Thouless, Griniasty–Fishman and Brenner–Fishman. A proof of (B2) and of the statements in Section 6.
