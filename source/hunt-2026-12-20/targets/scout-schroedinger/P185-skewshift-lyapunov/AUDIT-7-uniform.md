# P185, uniform version of Theorem D (Theorem U and Corollary V, almost every frequency): hostile audit

Auditor A, 22 December 2026. This report was written by an AI agent. I had no part in finding the proof. No human has checked the object or this report. Times are system clock (UTC).

- **Object:** `CONSTRUCTOR-5-uniform.md`, final state of 19:47, 65268 bytes, 527 lines, sha256 `6255fc04d7759a2a283855d0be147ed85afc706ae62d42f393a2c724690f4e39` (my copy: `audit-uniform/frozen-sys1951.md`; the author's copy `uniform/CONSTRUCTOR-5-uniform_frozen.md` has the same hash). Author: the second referee of Theorem D.
- **Earlier states that I read:** `frozen-1945.md` (state of 19:28, `e5fc04b2…`: Section 1, Part A, Lemma B.1), `frozen-sys1940.md` (`097ec35d…`: Part C up to (C.5)), `frozen-sys1943.md` (`230b6146…`: Parts C and D complete). I compared all of them with the final state. In the old parts only the header, the definition of \(\Lambda(N)\) for \(N>q\), equation numbers and a few explanations have changed.
- **Protocol:** `AUDIT_PROTOCOL.md`. My programs, outputs and log: `audit-uniform/`.
- **Order of work:** I wrote my verdict on Section 1, Part A and Lemma B.1 at 19:37, before I opened the author's folder `uniform/` (`own-verdict-before-comparison.md`). I opened his programs `test_sums.py` and `check_identity.py` at 19:38 and his tests of Parts C and D at 19:51. With the final text I derived all formulas a second time (20:01 to 20:04) and found nothing new.
- **[D]** is `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md` (`799255cb…`), valid in two audits; one of them is mine.
- **Independence.** The object uses Theorem D of [D] with constants \(A_0,C_0\) that are not computed. It does not use the explicit version (\(A\ge70\), error \(63/A^2\)), which I found myself. So I can be the referee of the object, but not of a combination of the two (Section 7).

## 0. Verdict

| Part | Verdict |
|---|---|
| Section 1 (class \(\mathcal C_M\), counting) | **VALID**, trivial fixes F1, F2 |
| Part A (Weyl sums and iterated sums without \(\log q\)) | **VALID** |
| Part B (discrete sewing lemma) | **VALID** |
| Part C (Lemmas C.1 to C.6, the matrix of one cell) | **VALID** |
| Theorem U (Section 5.1) | **VALID** |
| Lemma 5.1 (good convergents for almost every \(\alpha\)) | **VALID** |
| Lemmas 5.2, 5.3 (density of states) | **VALID**, trivial fix F3 |
| Corollary V (almost every \(\alpha\)) | **VALID** |
| Part E (numerics, not part of the proof) | all programs in `uniform/` rerun, same numbers; own tests agree; one sentence is too strong (F5) |

On the scale of the protocol: **VALID WITH MINOR FIXES**. I found no gap and no error that touches a statement.

**The three most serious issues** (none of them touches the validity):

1. *Scope.* For a given \(\alpha\) the result holds only for couplings \(\lambda\asymp q_{k+1}^{-1/2}\) at those scales \(k\) where \(a_{k+1}\ge1/\eta_0\). The number \(\eta_0\) is not computed, and the proof gives only an extremely small value. The excluded energies change with \(k\). So this is not "all small \(\lambda\)", and the golden mean is not covered. The object says this correctly in 5.5. A short text has to say it too.
2. *Missing references (F4).* The bound (A.3) follows from a theorem of Fiedler, Jurkat and Körner (1977). Iterated theta sums as a rough path were studied by Cellarosi and Selk (arXiv:2406.05523). The method of Lemma B.1 is the one of Young, Lyons and Gubinelli. The object has no literature search of its own.
3. *Small slips (F1 to F3)*: a wrong constant in one line of Lemma 1.2, the choice of the integer part of \(\alpha\), and Lemma 5.3 for \(c_0\) very close to 1. All are repaired by one sentence.

## 1. Claim as stated

\(\theta_n=y+nx+\frac{n(n-1)}2\alpha\), \((H\psi)(n)=\psi(n+1)+\psi(n-1)+\lambda\cos(2\pi\theta_n)\psi(n)\), \(L_*(E)=\frac{\lambda^2}{4(4-E^2)}\). \(\mathcal C_M\) is the set of reduced fractions \(\frac pq=[0;a_1,\dots,a_k]\) with \(a_{k-j}\le M(1+j)^2\) for \(0\le j\le k-1\).

**Theorem U.** Let \(A_0,C_0\) be the absolute constants of Theorem D. For \(M\ge1\), \(0<\rho\le\frac14\), \(A_1\ge A_0\), \(0<c_0<1\) there is an \(\eta_0>0\), independent of \(q\), such that for every \(p/q\in\mathcal C_M\), every real \(\alpha\) with \(0<q^2|\alpha-\frac pq|\le\eta_0\), every \(\lambda=A\sqrt{q|\alpha-p/q|}\) with \(A_0\le A\le A_1\) and every \(E=2\cos\kappa\) with \(\sin\kappa\ge c_0\), \(\|2q\kappa/\pi\|\ge\rho\): \(|L/L_*-1|\le C_0\frac{\log A}A\).

**Corollary V.** For almost every \(\alpha\) and every \(\mu\in(0,\frac12)\) there are intervals \(J_k=[\lambda_k,\lambda_k/\mu]\), \(\lambda_k\to0\), and finite unions of intervals \(\mathcal X^{(k)}\subset[-2,2]\) of total length at most \(\mu\), such that for \(\lambda\in J_k\) and all \(E\in[-2,2]\setminus\mathcal X^{(k)}\): \((1-\mu)L_*\le L\le(1+\mu)L_*\). The energies in \([-2,2]\setminus\mathcal X^{(k)}\) carry at least the part \(1-\mu\) of the density of states, and for almost every \((x,y)\) there is no absolutely continuous spectrum there. The union of the \(J_k\) has positive lower logarithmic density at 0.

## 2. Does it answer the question of the sheet?

| Sheet P185 | Object |
|---|---|
| positive exponent for every irrational \(\alpha\), every \(\lambda>0\), every \(E\) | almost every \(\alpha\); a set of \(\lambda\) of positive lower logarithmic density at 0; all \(E\in[-2,2]\) outside a set of small measure that depends on the interval of couplings |
| localization | nothing |

So this is **partial progress**, and the question stays open. What is new inside of the project:

- Theorem D has an \(\varepsilon_0\) that depends on \(q\) in an unknown way. So it gives nothing for a typical fixed frequency at small couplings. Theorem U removes this for the class \(\mathcal C_M\).
- For almost every \(\alpha\) the project had two results: the theorem near the edges (\(|E|\ge2+\omega\), some arbitrarily small couplings) and the theorem on *means* of \(L\) over intervals of energies in the bulk (all small \(\lambda\)). Corollary V is the first statement for almost every \(\alpha\) about *single energies* inside \((-2,2)\). It covers most of the bulk, in length and in the density of states, with the right leading constant.

## 3. Step-by-step check

I derived every formula again by hand. "OK" means: right as written, with the reason.

**Section 1**

1. *Fact 1.1.* **OK**, including \(i=0\), \(a_1=1\) and \(\Delta_k=0\).
2. *Lemma 1.2 (counting with \(\alpha\) and a shift).* **OK up to F1.** The shift \(\gamma\) is harmless, because only the mutual distances of the points in one piece are used. \(L\) close to \(q\): \(\frac L{q_i}<a_{i+1}+1\). \(L\ge q\): the pieces have length \(q\) and distances \(\ge\frac1q\). The counts are at most \(14\,\mathsf a(L)L\Delta\) and \(30L\Delta\).
3. *Lemma 1.3 (square of the logarithm).* **OK** for all \(1\le L<q\), \(i=0\) included. \(1+j\le2.08\Lambda\), \(1+4.33M\Lambda^2\le6M\Lambda^2\).
4. *Is \(\mathcal C_M\) large enough, and is it compatible with small \(q^2|\alpha-p/q|\)?* **OK.** I first proved it in a different way (natural extension of the Gauss map, for \(M\ge3\)). The proof of Lemma 5.1 is also right, see 20.

**Part A**

5. *Lemma A.1, Proposition A.2, (A.2).* **OK.**
6. *Proposition A.3.* **OK**, also for \(N=1\). *Independent confirmation from the literature:* Theorem 6 of Fiedler, Jurkat and Körner says that \(|x-\frac{p'}{q'}|\le q'^{-2}\) implies \(S_N(x,\theta)=O(\frac N{\sqrt{q'}}+\sqrt{q'})\) for all real \(N\ge0\) and \(\theta\), where \(S_N(x,\theta)\) is the sum of \(e^{\pi i(n^2x+2n\theta)}\) over \(0\le n\le N\) (end terms halved). Since \(|\alpha-\frac pq|<\frac1{2q^2}\), \(p/q\) and its convergents are convergents of \(\alpha\). Take \(q'=q_i\le N<q_{i+1}\). This gives \(C\sqrt{N\,\mathsf a(N)}\), which is (A.3) by Lemma 1.3.
7. *Proposition A.4, partition of unity.* **OK.** The denominator is \(\ge1\). The two strips have at most \(8N\) points with total weight at most 1 at each point. The integer points in the supports of all other pieces lie in \(\Delta\), so the sharp cut-off disappears.
8. *Cases (c1), (c2), region a.* **OK.** The changes of variables \(h\mapsto g\) are unimodular; \(|g_1|<N\), \(|g_2|<2N\), so Lemma 1.2 applies (\(J\subset[-4q,4q]\)). In (c1) with \(D_1<D_2\) the inner interval is not centred at 0; the lemma allows this.
9. *Case (c3).* **OK.** This is the critical case. For fixed \(D_2\) every \(a\) lies in at most two of the bumps with \(D_1<D_2\). So the points \(a\in[1,D_2]\) are counted once, with the shift \(\gamma=\sigma(\beta+\beta')\). The total is \(\sum_{D_2}D_2\mathsf a(D_2)\), a geometric sum up to \(\Lambda^2\).
10. *Region b by reflection.* **OK.** \(\theta_{A+B-k}\) has the same \(\alpha\), a new \(x\) and \(y\), and \((\sigma,\beta)\), \((\sigma',\beta')\) change their roles. All bounds are uniform in \(x,y,\beta,\beta'\).
11. *Lemma A.5.* **OK.** The boundary term is an iterated sum over an initial segment, so (A.4) is used with \(N'\le N\), and \(\sqrt{N'}\Lambda(N')\le e\sqrt N\Lambda(N)\).

**Part B**

12. *(B.1), Lemma B.1.* **OK.** Only norms are used, no unitarity, so \(\tau\ne0\) is allowed. The constant depends only on the exponent, \(\omega_0\) is chosen after \(C_p\), and there is no \(\log q\). The induction uses the claim for all partitions of shorter sets.

**Part C**

13. *(C.1), Lemma C.1.* **OK.** \(\frac{\lambda}{4\sin\kappa}=\frac\delta{2\sqrt q}\). The factor \(\Lambda(N)\) in the first order is absorbed by \((N/q)^{1/10}\), and \(\Lambda(N)^2\) in the second order by \((N/q)^{1/5}\). The third-order remainder is \(CM^{3/2}\delta^3\) for a full block.
14. *(C.3), Lemma C.2.* **OK.** The amplitudes \(g_\nu(m)\) and \(\frac1qI_{\nu\nu'}(m)\) change by at most \(C\sqrt M\eta\), \(CM\eta\) per block, so their variation over a cell is bounded. This uses Lemma A.5 for the double sums.
15. *Lemma C.3 (phases).* **OK.** \(q^2\alpha\equiv\eta\) mod 1; \(c'_K=c_K/q\); at \(m_\pm\) the index \(K\) is replaced by \(K\mp h\); the squares and \(\chi'=-\frac{2\pi rh}q-\frac{2\pi\varrho^2}\eta\) agree with [D]. *(C.5)*: right, also at the ends of the cell (reflection).
16. *Lemma C.4.* **OK.** I also proved it in a second way: \(a(r+q)=a(r)e(qF)\), and the sums of \(a(r)\overline{a(r-d)}\) over a period vanish for \(d\not\equiv0\). So \(I=-e(qF)\bar I\), while \(I+\bar I=|G|^2-q\). This gives (C.6).
17. *Lemma C.5 (drift).* **OK.** \(qF\equiv\dot\Phi_\nu(m)+\sigma\eta(\frac12+\frac1{2q})\). The terms with \(|g_\nu|^2\) from the block and from \(Q_mX_m\) cancel up to \(\frac{CM}{\eta r^2}\). The rest is \(\frac{\delta^2}4\sum_\nu\gamma(\dot\Phi_\nu)E_\varsigma E_{-\varsigma}=-id_m\sigma_3\) with real \(d_m\), which depends only on \(\varrho,s,\eta\) and \(m-c'_K\).
18. *Lemma C.6.* **OK.**
   - *Windows:* the steps are \(1+\sqrt\eta B_\bullet(t_m)+O(C_{*,T}\eta)\), at most \(2T\eta^{-1/2}+1\) of them.
   - *(C.8), (C.9):* \(\sum|E_m|\le C_*(\frac1T+\sqrt\eta\log\frac1\eta)\). The remainders \(R_m\) sum up to \(C_*\sqrt\eta\), because there are \(\frac1\eta+O(1)\) blocks and \(|R_m|\le C_*\eta^{3/2}\). This is the place where the third order without \(\log q\) is needed.
   - *Unpaired terms:* they do have stationary points between the windows (for example where \(2u_m\pm\varrho\in\mathbb Z\)), but there the coefficient is of size \(\eta\) and the sum is \(O(\eta^{-1/2})\). The bound for \(V_m\) decays in \(r(m)\); this is needed, and it is proved. The new terms \(\frac1qI_{\nu\nu'}\), which do not exist in [D] for \(q=1\), are bounded with bounded variation, so they give \(O(\sqrt\eta)\).
   - *Step 4:* \(\sum_{\mathcal H}d_m\) differs from an integral independent of \(K,x,y\) by \(C_*\sqrt\eta/T\).
   - The order of the constants is right: \(C_*\) before \(T\), \(T\) before \(\eta_1(T)\).

**Part D**

19. *Theorem U.*
   - *Reductions:* **OK.** \(\alpha\to-\alpha\) maps \(p/q\) to \((q-p)/q\), which is in \(\mathcal C_{M+1}\) (the partial quotients at the end do not change). The text says this.
   - *What is used from [D]:* **OK.** I went through Lemma 3, Lemma 4 and Section 5 of [D] line by line with this question. They use: the form of \(T_K\), \(|a_T|\) and \(|F_T|\) in the given ranges, \(\chi'\) and \(\chi_i\) independent of \(K,x,y,\tau\), \(\operatorname{Im}z_K=\operatorname{Im}z_K^\pm=\tau\), an error of at most \(\frac1{100}\) for all \(|\tau|\le1\) and all \(x,y\), the order of the cells, the number of cells \(\frac n\ell+O(1)\), convexity, and \(\ell L_*=\frac{s^2}4\), \(s\ge\frac A2\). No other property of \(q\) or \(\varepsilon\) enters. With \(\frac q\eta=\frac1{q\varepsilon}=\ell\) all of this holds for cells of blocks. So \(A_0,C_0\) are the same.
   - *Where \(\sin\kappa\ge c_0\) is needed:* only for \(s\le s_1=\frac{A_1}{2c_0}\).
20. *Lemma 5.1.* **OK.** (D.2) is right (the density varies by a factor of at most 4 on a cylinder). \(\frac{4\pi^2}{6\cdot14}=0.47\). \(\mathsf P(\limsup\mathcal E_k)\ge\limsup\mathsf P(\mathcal E_k)\). \(\limsup\mathcal E_k\) is invariant because \(a_1\le Mk^2\) for large \(k\). Positive density: \(\mathsf m(\sqrt{a_1}\mathbf 1_{a_1>MJ^2})\le C/J\), so for \(J\ge32CK_0\) the density is at least \(\frac1{32K_0}\).
21. *Lemma 5.2 (rotation number).* **OK.** This replaces the min-max argument of [D], which would need \(q\sqrt\lambda\to0\).
   - *Sturm:* \(\kappa(n+1)+\varphi_n\) and \(\kappa(n+1)+\varphi_{n+1}\) are phases of the same number \(\psi(n+1)\) and differ by less than \(\frac\pi4\), so no sign change is lost.
   - *No hidden winding in a block:* \(|P_J-1|\le C_*\sqrt\eta\) for all initial pieces \(J\) (Lemma C.1), and the steps are smaller than \(\frac\pi4\).
   - *Between the windows:* the argument of \((w_m)_1\) is within \(\frac12\) of \(\varphi\), and both change by small steps, so no multiple of \(2\pi\) can appear. The sum of the \(d_m\) over one interval \(\mathcal H\) is of size \(\log\frac1\eta\), but the sum over all six is \(O(T\sqrt\eta/\rho)\), because the principal value over a period is 0.
   - *Windows:* at most \(C_*T\), and \(T\) is fixed.
   - Result: \(|N_\lambda-N_0|\le C'/\ell=C'\eta/q\).
22. *Lemma 5.3.* **OK up to F3.** The \(2q-1\) inner intervals have measure at most \(\frac\rho q+2C'\frac\eta q\) each, the two ends at most \(\frac{c_0}2+\frac\rho q+C'\frac\eta q\) each.
23. *Corollary V.* **OK.** \(4\pi\rho+4c_0^2=\frac{\pi\mu}{10}+\frac{\mu^2}4\le\mu\); \(4\rho+c_0+C''\eta\le\frac\mu{10}+\frac\mu4+\frac\mu4\). \(\eta_0\) depends on \(\mu\) only (through \(A_1=A_\mu/\mu\), \(\rho,c_0,M\)), and then Lemma 5.1 gives infinitely many \(k\) with \(q_k^2|\alpha-\frac{p_k}{q_k}|<\frac1{K_0}\le\eta_0\). The set \(\mathcal X^{(k)}\) is the same for all \(\lambda\in J_k\). Logarithmic density: \(\log\frac1\lambda=\frac12\log q_{k+1}+O(C_\mu)\), each \(\lambda\) is in at most \(C_\mu\) intervals, Lévy's theorem gives \(n\ge c\log\frac1t\). \(L\), \(L_*\) and the density of states are 1-periodic in \(\alpha\).
24. *Section 5.5 (what is not claimed).* **OK**, correct and complete. The remark that \(\mathcal C_M\) is probably not necessary is marked as a guess; my numerics support it (Section 4, tests 5, 6 and 8).

## 4. Computations

One core. Floating point, except the exact and high precision parts of tests 3, 7 and 10. In tests 5, 6, 8 and 9 the phases are computed exactly, as multiples of \(2^{-64}\). These are cross-checks, not parts of the proof. Programs and outputs: `audit-uniform/num/`.

| No. | Program | Test | Result |
|---|---|---|---|
| 1 | `partA_sup.py` | (A.3), (A.4): supremum over all \(x,\beta,\beta'\) and all starting points, on the grid of a zero-padded FFT; 16 to 19 lengths \(N\) from 1 to \(q\), \(q=292\) to 1002, \(\eta=\frac1{64}\) and 0 | in the class: \(\lvert\sum\rvert/(\sqrt N\Lambda)\le2.32\); iterated sums \(/(N\Lambda^2)\le3.02\) (opposite signs), \(\le2.58\) (equal signs) |
| 2 | `partA_nolog.py` | is there a hidden \(\log N\)? \(N=4\) to \(q\), \(q\) up to 4181 | iterated sums \(/N\) between 1.0 and 3.2 for the golden mean, no growth like \(\log N\). Outside the class: up to 43.6 for \(1/4001\), so the method needs a condition |
| 3 | `count12.py` | Lemmas 1.2, 1.3, Fact 1.1, 17892 random cases | count \(\le7.96\,\mathsf a(L)L\Delta\); \(\min\lVert hp/q\rVert\,2q_{i+1}=1.012\); \(\max\mathsf a(L)/(6M\Lambda^2)=0.61\) |
| 4 | `partB_block.py` | (C.2), supremum over all initial pieces of a block, \(\delta=0.1\), \(\tau=1\), 1500 random \((x,y,\kappa)\), \(q\) up to 2584 | \(\lvert X\rvert\), \(\lvert\mathbb X\rvert\), third-order remainder, divided by the bounds without the constants: at most 5.7, 10.2, 12.8, no growth with \(q\). For \(p=1\), \(q=4001\): 8.8, 38, 113 |
| 5 | `partC_cell.py` | exact cell product against \(\mathcal T_K\), \(q\) up to 1597, \(\eta=2^{-10}\) to \(2^{-16}\), \(\tau=0,1\), 4 samples each | the relative error decreases on the whole with \(\eta\) and \(1/T\) and shows no trend with \(q\) (for \(\eta=2^{-16}\), \(T=16\), \(\tau=0\): 0.04 to 0.19) |
| 6 | `partC_fixed.py`, `partC_fixed2.py` | the same with \(s=2\), \(\varrho=0.27\), \(\tau=\frac12\) and \(T\) fixed; maximum over \(\Gamma_K\) of \(\lVert T^{\rm ex}-\mathcal T_K\rVert\), where \(\lVert\mathcal T_K\rVert\) is up to 26 | \(\eta=2^{-12}\), \(T=5\), 48 values of \(\Gamma_K\), 11 fractions with \(q=1\) to 10946: 3.2 to 4.0, mean 1.7 to 2.0. \(\eta=2^{-14}\), \(T=10\), \(q\le1597\): 2.5 to 3.2. \(\eta=2^{-16}\), \(T=20\), \(q\le611\): 0.88 to 1.11. No trend in \(q\); \(p=1\) and \(305/611\) behave in the same way |
| 7 | `partC_identity.py` | (C.6), 60 random cases, 60 digits; Lemma C.5 for true blocks from the definition | deviation \(10^{-58}\); the constant in Lemma C.5 is at most 0.13 for \(\frac1\eta=10^2,10^4,10^6\), \(q\) up to 1597 |
| 8 | `partD_lyap.py`, `partD_match2.py` to `partD_match5.py` | \(L/L_*\) for true sequences | see below |
| 9 | `partD_rot.py`, `rot.c` | \((N_\lambda-N_0)\frac q\eta\) from sign changes | see below |
| 10 | `partD_conv.py` | Lemma 5.1, exact integers, 47105 convergents, condition \(q_k^2\lvert\alpha-p_k/q_k\rvert<1/K_0\) tested directly | share of good \(k\): 0.126, 0.0130, 0.0016 for \(K_0=10,100,1000\) (\(\frac1{K_0\log2}=0.144,0.0144,0.0014\)). \(\mathcal C_M\to\mathcal C_{M+1}\) under \(\alpha\to-\alpha\): 121631 cases, no violation |

*Test 8a* (`partD_lyap.py`). Minimum, mean and maximum of \(L/L_*\) over 12 random energies with \(\rho=0.1\), \(\sin\kappa\ge0.3\); the statistical error is at most 0.025; "–": not computed.

| \(p/q\) | \(A=6\), \(\frac1\eta=64.6\) | \(A=6\), \(\frac1\eta=512.6\) | \(A=6\), \(\frac1\eta=4096.6\) | \(A=12\), \(\frac1\eta=64.6\) | \(A=12\), \(\frac1\eta=512.6\) | \(A=12\), \(\frac1\eta=4096.6\) |
|---|---|---|---|---|---|---|
| 0/1 | 0.389, 1.024, 1.296 | 0.751, 1.032, 1.232 | 0.915, 0.995, 1.038 | 0.417, 0.825, 1.163 | 0.665, 1.004, 1.197 | 1.002, 1.047, 1.207 |
| 5/8 | 0.574, 0.907, 1.097 | 0.832, 0.990, 1.152 | 0.896, 1.005, 1.072 | 0.660, 0.982, 1.443 | 0.542, 0.977, 1.221 | 0.973, 1.006, 1.035 |
| 21/34 | 0.547, 0.946, 1.313 | 0.696, 0.946, 1.093 | 0.845, 0.977, 1.068 | 0.580, 1.038, 1.491 | 0.442, 0.981, 1.218 | 0.966, 1.016, 1.109 |
| 89/144 | 0.422, 1.023, 1.397 | 0.897, 1.018, 1.105 | 0.876, 1.000, 1.082 | 0.394, 1.014, 1.491 | 0.670, 1.029, 1.270 | 0.980, 1.031, 1.219 |
| 377/610 | 0.597, 1.017, 1.333 | 0.772, 1.045, 1.204 | – | 0.556, 1.060, 1.600 | 0.504, 0.998, 1.222 | – |
| 987/1597 | 0.349, 0.862, 1.385 | 0.372, 0.979, 1.125 | – | 0.747, 1.036, 1.446 | 0.413, 0.943, 1.281 | – |
| 83/1337 | 0.401, 1.033, 1.509 | 0.867, 1.025, 1.298 | – | 0.502, 1.000, 1.565 | 0.579, 0.967, 1.186 | – |
| 1/610 | 0.409, 0.973, 1.300 | 0.912, 1.047, 1.192 | – | 0.593, 0.963, 1.716 | 0.957, 1.107, 1.381 | – |

The mean is near 1 and the spread shrinks when \(\eta\) decreases. There is no trend in \(q\). The value 0.372 looks like an outlier, so I examined it (tests 8b and 8c).

*Test 8b: the same parameters, different fractions* (`partD_match2.py`). I took the same \(s,\varrho,\eta\) for seven fractions (0/1, 34/55, 89/144, 377/610, 987/1597, 83/1337, 1/610) and chose \(h\) such that \(\chi'\) is the same up to \(2\pi\cdot0.02\). The table gives the range of \(L/L_*\) over the fractions (for \(\frac1\eta=8192.6\) only over the first three).

| \(s\) | \(\varrho\) | \(\frac1\eta=512.6\) | \(\frac1\eta=2048.6\) | \(\frac1\eta=8192.6\) |
|---|---|---|---|---|
| 7.87 | 0.074 | 0.830 to 0.901 | 1.231 to 1.262 | 1.041 to 1.056 |
| 3.82 | 0.322 | 1.068 to 1.103 | 1.010 to 1.036 | 0.948 to 0.951 |
| 6.17 | 0.242 | 1.055 to 1.102 | 0.970 to 1.010 | 1.001 to 1.009 |
| 4.08 | 0.361 | 1.012 to 1.037 | 0.949 to 0.973 | 1.011 to 1.023 |
| 7.04 | 0.255 | 1.059 to 1.125 | 0.978 to 1.010 | 1.008 to 1.014 |

So \(L/L_*\) depends on \(s,\varrho,\eta,\chi'\), and only weakly on \(p/q\). The differences between the fractions are at most 0.07, 0.04 and 0.015 for the three values of \(\eta\). This agrees with Lemma C.6: when \(\eta\to0\), two fractions can only differ through the numbers mod 1 that are listed in test 8c. The cases \(q=1\) and \(1/610\) are not different from the others.

*Test 8c: the outlier 0.372* (`partD_match3.py`, `partD_match4.py`, `partD_match5.py`). It has \(s=7.87\), \(\varrho=0.074\), \(\frac1\eta=512.6\), so \(\varrho/\sqrt\eta=1.7\). The three resonances overlap, and Lemma C.6 says nothing for such an \(\eta\). By Lemmas C.3 and C.6 the product of the limit matrices \(\mathcal T_K\), after the mean over \(x\) and \(y\), depends on \(p/q\) and \(h\) only through three numbers mod 1: \(\frac1\eta+\frac{\bar p}q\), \(\frac{\bar ph}q-\frac\varrho\eta\) (with \(p\bar p\equiv1\) mod \(q\)) and \(\frac{\chi'}{2\pi}\). I took other fractions of the class \(\mathcal C_3\) with the same \(s,\varrho\), nearly the same \(\eta\), and the same three numbers up to 0.03:

| parameters of | its value | six fractions, \(q=89\) to 2003 | seven fractions, \(q=89\) to 1597 |
|---|---|---|---|
| 987/1597, \(h=1398\) (the outlier) | 0.373 | 0.38 to 0.41 | 0.36 to 0.53 |
| 377/610, \(h=133\) | 0.472 | 0.34 to 0.49 | 0.34 to 0.47 |
| 0/1 | 0.829 | 0.79 to 0.85 | 0.80 to 0.86 |

So small values occur for all sizes of \(q\). The differences between the fractions are effects of the finite \(\eta\) (for example, the amplitudes \(g_\nu(m)\) vary with \(m\) and depend on \(p/q\), Lemma C.2). They become small when \(\eta\) decreases: for these three sets of parameters and a fourth one (\(s=5\), \(\varrho=0.3\)) the largest spread over the fractions is 0.175 at \(\frac1\eta\approx512\), 0.069 at 2048 and 0.020 at 8192 (there \(q\le610\)). For two of the four sets the spread decreases only from 2048 to 8192, not from 512 to 2048.

*Test 9.* \((N_\lambda-N_0)\frac q\eta\) for 10 random energies and one with \(\|2q\kappa/\pi\|=\rho=0.1\); \(q=1,8,34,144,610,1337\):

| \(A\) | \(1/\eta\) | \(q\) up to | minimum | maximum | statistical error at most | largest modulus for each \(q\) |
|---|---|---|---|---|---|---|
| 3 | 64.6 | 1337 | -0.69 | 1.44 | 0.04 | 0.83, 0.17, 0.69, 1.23, 0.25, 1.44 |
| 3 | 1024.6 | 1337 | -0.45 | 0.15 | 0.07 | 0.10, 0.12, 0.09, 0.45, 0.15, 0.09 |
| 3 | 16384.6 | 34 | -0.12 | 0.09 | 0.03 | 0.09, 0.12, 0.07 |
| 6 | 64.6 | 1337 | -2.55 | 4.00 | 0.06 | 2.35, 4.00, 1.93, 1.27, 3.62, 2.55 |
| 6 | 1024.6 | 1337 | -2.97 | 2.16 | 0.12 | 2.97, 0.14, 0.15, 1.50, 0.55, 0.86 |
| 6 | 16384.6 | 34 | -0.21 | 0.14 | 0.14 | 0.12, 0.14, 0.21 |

The numbers stay bounded, they decrease on the whole with \(\eta\), and there is no growth with \(q\).

*Reruns.* I ran copies of all programs in `uniform/`: `check_identity.py`, `test_convergents.py`, `test_drift.py`, `test_sums.py`, `test_cell_uniform.py`, `test_dos.c`, `test_adversarial.py`, `check_outlier.py` and the computation `lyap5`. All numbers are the same as in his output files. Not rerun: `own_block_scales.py` (table E.2), which belongs to his audit of [D].

## 5. Literature check

What I looked for: positivity of the exponent for the skew-shift with cosine potential at small coupling, for a typical fixed frequency and energies in the bulk; and earlier versions of the tools. I made seven web searches between 19:51 and 19:54 and read parts of the texts that I found. The items marked with (P) are taken from the project's list of evidence, I did not open them again. **MathSciNet and zbMATH were not searched.**

**No earlier result of the kind of Corollary V found.** What is known for this potential at small coupling:

- J. Bourgain, Lecture Notes in Math. 1745 (2000), 37–66 (P): small \(\lambda\), frequencies \(|\alpha|<\varepsilon(\lambda)\), most energies of \([-2,2]\).
- J. Bourgain, J. Anal. Math. 87 (2002), 37–75 (P): every \(\lambda>0\), a set of small frequencies of positive measure.
- H. Krüger, preprint 2010 (P): a quantitative version of the first theorem, all irrational \(0<\alpha<\alpha_0(\lambda)\), outside a small set of energies.
- H. Krüger, Discrete Contin. Dyn. Syst., Suppl. 2011, 874–880 (P): frequencies near \(2a/p\), \(p\) prime, \(\lambda\) small depending on \(p\), in intervals of length of order \(\lambda/\sqrt p\) around \(2\cos\frac{\pi l}p\), outside a small set. This is the closest relative of Theorem D.
- C. Wang, Commun. Math. Res. (2026), doi:10.4208/cmr.2026-0041 (P): every \(\lambda>0\), a set of small frequencies of positive measure, energies near the upper end of the spectrum outside a small set; localization in a part of this region.
- R. Han, M. Lemm, W. Schlag, J. Spectr. Theory 10 (2020), 1139–1172 (arXiv:1807.00233): second order of perturbation theory at \(E=0\), no positivity. The same authors, Ergodic Theory Dynam. Systems 40 (2020), 2788–2853 (arXiv:1803.02034): a conditional theorem for the golden mean and \(\lambda\in[\frac12,1]\).

In all of these the frequency is small or is chosen after \(\lambda\), or positivity is not proved or only proved under a condition. Other models or other regimes: H. Krüger, J. Anal. Math. 115 (2011), 343–387 (arXiv:0905.1791), Theorem 3.14, skew-shift on a torus of large dimension with a different potential; arXiv:2606.23316 (several frequencies, large coupling); arXiv:2611.18320 (potential \(\tan\pi(\theta+n^2\alpha)\), localization for all couplings and almost every \((\alpha,\theta)\)). The introduction of arXiv:2611.18320 says that localization at all couplings for the cosine skew-shift is a conjecture of Bourgain. This agrees with the sheet.

**Tools that are known and should be cited (F4):**

- H. Fiedler, W. Jurkat, O. Körner, *Asymptotic expansions of finite theta series*, Acta Arith. 32 (1977), 129–146, Theorem 6 (read). It gives (A.3), see step 6.
- F. Cellarosi, Z. Selk, *Stochastic calculus for the theta process*, arXiv:2406.05523 (abstract and parts of the introduction and of Sections 8, 9, 12 read). They construct the iterated sums \(\sum_{m<n}\) as a rough path, in law for random \(\alpha\), and cut the triangle into dyadic pieces at its corners and edges and a smooth rest. The bound (A.4), for every fraction of the class and uniformly in \(x,\beta,\beta'\), is not there.
- For Lemma B.1: L. C. Young (1936), T. Lyons (1998), M. Gubinelli (2004). I did not open them for this audit.

## 6. Required fixes

All are small. None changes a statement.

- **F1 (Lemma 1.2).** The line "\(|h\varepsilon|\le\frac1{16q}\le\frac\Delta2\)" is false for \(L=8q+1\) and \(\Delta=\frac1L\), and it does not follow from \(\Delta\ge\frac1{9q}\). Fix: take \(\eta\le\frac1{72}\) everywhere, or count \(\|hp/q+\gamma\|\le2\Delta\).
- **F2 (start of Section 1).** Replace \(\alpha\) by \(\alpha-\lfloor p/q\rfloor\), not by \(\alpha-\lfloor\alpha\rfloor\). (For \(p/q=1\) and \(\alpha\) slightly smaller than 1 the two are different.) Also: \(\mathsf a(L)\) is defined for integers; for real \(2D\) read \(\lceil2D\rceil\), and \(\lceil D\rceil\) for \(D\).
- **F3 (Lemma 5.3).** If \(c_0\) is so close to 1 that \(\{\sin\kappa\ge c_0\}\) lies in the excluded interval around \(\kappa=\frac\pi2\), then \(\sin\kappa_1<c_0\) and Lemma 5.2 cannot be used at \(\kappa_1\). In this case \(4\rho+c_0\ge1\) and the claim is trivial. Say so, or assume \(c_0\le\frac12\).
- **F4 (references).** Add the references of Section 5: Fiedler, Jurkat and Körner; Cellarosi and Selk; Young, Lyons, Gubinelli; and for the comparison Krüger (DCDS Suppl. 2011).
- **F5 (wording).** (a) (F3) of Lemma C.6: "passes at most 4 integers" should be "at most 4 integers have distance \(\le\eta^{1/2}\) from the range of \(\dot\Phi\)", because points close to an integer have to be removed also if the integer is not passed. (b) The letter \(p\) is the numerator and the exponent in Lemma B.1. (c) Lemma B.1: say that \(\omega\ge0\) and that \(|\cdot|\) is the operator norm. (d) E.6 says that the corrections at finite \(\eta\) "do not depend visibly on \(q\)". They show no trend with \(q\), but they can depend on \(p/q\) when the resonances overlap (test 8c). Write "show no trend with \(q\)".

## 7. Label, accepted and forbidden sentences

**Label:** "partial result, passed one hostile audit, not independently reconstructed". The part [D] on which it rests has two audits. (A second audit by another agent is under way: `audit-uniform-2/`, `AUDIT-8-uniform-second.md`. I have not read it.)

**Accepted:**

- "For almost every frequency \(\alpha\) and every \(\mu\in(0,\frac12)\) there are arbitrarily small couplings (whole intervals \([\lambda_k,\lambda_k/\mu]\) with \(\lambda_k\to0\)) such that \((1-\mu)L_*(E)\le L(E)\le(1+\mu)L_*(E)\) for all \(E\in[-2,2]\) outside finitely many intervals of total length at most \(\mu\). The excluded intervals depend on \(k\). The energies outside of them carry at least the part \(1-\mu\) of the density of states."
- "The set of these couplings has positive lower logarithmic density at 0."
- "In Theorem D one can take \(\varepsilon_0=\eta_0/q^2\) with \(\eta_0\) independent of \(q\), if \(\sin\kappa\ge c_0\) and the partial quotients of \(p/q\) satisfy \(a_{k-j}\le M(1+j)^2\)."
- "For these \(\alpha,\lambda\) and almost every \((x,y)\) there is no absolutely continuous spectrum at these energies."
- "The numbers \(\eta_0\) and \(\lambda_k\) are not computed."

**Forbidden:**

- "for all small \(\lambda\)", "for every irrational \(\alpha\)", "for the golden mean", "for Diophantine \(\alpha\)" (if all partial quotients are below \(1/\eta_0\), nothing is proved);
- "positive on the spectrum", "at every energy", "at \(E=0\)", "near \(\pm2\)" (as consequences of this object);
- "Anderson localization", "pure point spectrum", "solves P185", "proves the conjecture of Bourgain";
- "verified" or "checked" without "by an AI audit"; any sentence that a human has checked it;
- Theorem U or Corollary V **with explicit constants** (\(A\ge70\) and \(63/A^2\), or \(A\ge30\) and \(34A^{-5/2}\)). Such a version is plausible: the explicit proofs also use only the form of \(T_K\) and an error that can be made as small as one likes depending on \(s_1\). But it is not in the object. I am the author of the first pair of constants, so I cannot be its referee. Corollary V does not need these constants.

**Texts that have to be changed if Corollary V is used** (states of 19:37):

- `SHEET-TEXT.md`, lines 14, 77, 92, 96 and 101. They say that nothing is proved for a typical fixed frequency at single energies in \((-2,2)\) and arbitrarily small couplings, or that such a sentence must not be used.
- `papers/p185-lyapunov-exponent-skew-shift-bulk.tex`, lines 101 and 156. They say that the paper does not claim the result for almost every \(\alpha\), and they list the uniform version as open. They stay right as statements about that paper, but the list of open questions would be out of date.
