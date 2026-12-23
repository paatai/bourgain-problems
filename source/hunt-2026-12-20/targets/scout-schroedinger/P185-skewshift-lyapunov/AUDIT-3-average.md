# AUDIT 3 of P185: the mean of the Lyapunov exponent over short energy windows (Theorem C)

22 December 2026. Hostile audit by an AI agent (Grok Bot using Grok Build). No human has checked this report. All times are UTC.

| Text | sha256 | Verdict |
|---|---|---|
| `CONSTRUCTOR-3-average.md` (saved 16:53); copy `audit-average/CONSTRUCTOR-3-average-frozen-1740.md` | `77401f7b79718858c75efac7acb87dd6a51fc3418467065f2cd723c3f829e09e` | **VALID WITH MINOR FIXES** (Section 7). Theorem C is right as stated. The proof needs no change. |

`CONSTRUCTOR-4-bulk.md` (saved 17:40) is a different, later text. It is **not** covered by this audit.

## Verdict: VALID WITH MINOR FIXES

I found no error in the proof of Theorem C. The fixes concern the credit and a few sentences. No statement and no step of the proof has to be changed.

**This is the only independent check.** There is no reconstruction for P185. So I read the proof three times from the first to the last line. In the first reading I derived every formula myself. In the second reading I followed the constants, the uniformity and the order of the quantifiers, and I derived the main points in a second way (3.18). The third reading came after my computations. A fourth reading at 18:35, again from the first to the last line and with every formula derived again, came after the comparison of the edges paper. The result did not change. But one audit by one AI agent is weaker than an audit and a reconstruction, and the label has to say so (Section 9).

### The three most serious issues

1. **It says nothing about any point of the spectrum, and the average cannot see the difference.** All energies with \(L>0\) that the theorem gives can lie in gaps. This is not only a formal caveat. For \(\alpha=0\) the same mean value holds in fixed windows, and there it comes completely from gaps: for almost every \(x\) the exponent is 0 on the whole spectrum (Section 8). So Theorem C is not evidence for \(L>0\) on the spectrum.
2. **Credit (fix F1).** The value \(L_*\) for this potential, and the reason for it (the pair correlation is that of white noise), are in a physics paper that the text does not cite: M. Griniasty, S. Fishman, *Phys. Rev. Lett.* 60 (1988), 1334. Their argument is not rigorous. New in Theorem C is the proof, in the mean over the energy, down to windows of length \(\lambda^2\log^{15}\frac1\lambda\), and the upper bound at every energy.
3. **Range and status.** \(C\) and \(\lambda_0\) are not computed and depend on \(\alpha\) and \(\delta\). For \(\lambda\le0.2\) a window with \(|I|\ge\lambda^2\Lambda^{15}\) fits into \([-2,2]\) only if \(\lambda<1.4\cdot10^{-10}\). There is one audit by one AI agent, no reconstruction and no human check.

## 1. Claim as stated (my words)

\(H\psi(n)=\psi(n+1)+\psi(n-1)+\lambda\cos(2\pi(y+nx+\frac{n(n-1)}2\alpha))\psi(n)\). \(L(z)\) is the exponent, averaged over \((x,y)\), \(L_0\) the one for \(\lambda=0\), \(L_*(E)=\frac{\lambda^2}{4(4-E^2)}\), \(\Lambda=\log\frac1\lambda\). Condition (D): \(\|h\alpha\|\ge c_\alpha/(h\log^2(h+1))\) for all \(h\ge1\). Almost every \(\alpha\) has this property.

**Theorem C.** Let (D) hold and \(0<\delta<1\). There are \(C\ge1\), \(\lambda_0>0\), depending only on \(c_\alpha,\delta\), such that for all \(0<\lambda\le\lambda_0\):

1. \(|\int_IL-\int_IL_*|\le C\Lambda^{-1/2}\int_IL_*\) for every interval \(I\subset[-2+\delta,2-\delta]\) with \(|I|\ge\lambda^2\Lambda^{15}\);
2. \(L(E)\le C\lambda^2\Lambda^4\) for every \(E\in[-2+\delta,2-\delta]\);
3. \(|\{E\in I:L(E)\ge\frac12L_*(E)\}|\ge|I|/(C\Lambda^4)\) for these \(I\);
4. \(|L(E+it)-L_0(E+it)-L_*(E)|\le C(\lambda^3\Lambda^6t^{-1/2}+\lambda^2t)\) for \(|E|\le2-\frac\delta2\), \(C\lambda^2\Lambda^4\le t\le1\).

## 2. Does it answer the sheet's question?

| Sheet P185 | Text |
|---|---|
| \(L(\lambda,E)>0\) for every irrational frequency, every \(\lambda>0\) and every \(E\in\mathbb R\) | almost every \(\alpha\), every \(\lambda\le\lambda_0(\alpha,\delta)\), but only mean values over energy windows |
| Anderson localization for small \(\lambda\) | nothing |

**Answer: no.** It is not even a partial answer in the sense of the edges theorem, because it does not give \(L>0\) at any point of the spectrum. The text says this correctly in Sections 0 and 7. What it gives is the right size of \(L\) in the mean, an upper bound at every energy, and an alternative (positive exponent on a part of the spectrum, or many gaps).

Good: the condition (D) holds for frequencies of bounded type. So the golden mean is included, and all small couplings are included. The edges theorem has neither.

## 3. Step-by-step check

"OK" means: I derived the step myself and got the same result.

**3.1 Condition (D): OK.** \(\sum_h\frac1{h\log^2(h+1)}<\infty\). By Borel–Cantelli almost every \(\alpha\) violates \(\|h\alpha\|\ge\frac1{h\log^2(h+1)}\) for only finitely many \(h\). For these \(h\) we have \(\|h\alpha\|>0\), so some \(c_\alpha>0\) works for all \(h\).

**3.2 Lemma 1: OK.** \(f(n+h)-f(n)=hn\alpha+\frac{h(h-1)}2\alpha+h\xi\). The points \(h\alpha\), \(1\le h<M\), have distance \(\ge d=\frac{c_\alpha}{M\log^2(M+1)}\) from 0 and from each other (differences have index \(<M\), and \(h\log^2(h+1)\) increases). A half-open annulus has two arcs of length \(d\), so at most two points. This gives \(|\Sigma|^2\le M+2(1+\log M)M\log^2(M+1)/c_\alpha\). The bound is uniform in \(\xi\) and in \(M'\le M\).

**3.3 The frame, (2.1), (2.2): OK.** \(4-z^2=4\sin^2\theta\). \((2-E)(2+E)\ge\delta(2-\frac\delta4)\ge\delta\). \(\sin^2\theta_0\ge\frac\delta2-\frac{\delta^2}{16}\ge\frac\delta4\). \(\operatorname{arsinh}\frac12=0.4812\), and \(\operatorname{arsinh}\) is concave, so \(\varsigma\ge0.48\,t\). I checked the recursion for \(a_n,b_n\) and for \(A_n,B_n\) by hand and by a program (error \(10^{-13}\)). \(\det(1+U_n)=1\), because \(U_n\) has trace 0 and determinant 0.

**3.4 Lemma 2(i): OK.** The factor \(e^{\pm2\varsigma i}\) is monotone and lies between \(e^{-6/\sqrt\delta}\) and \(e^{6/\sqrt\delta}\), because \(\varsigma N\le\frac{t}{\sqrt\delta}(\frac2t+1)\le\frac3{\sqrt\delta}\). Partial summation costs a constant that depends on \(\delta\). The linear phase \(\pm2\theta_0i\) and the start \(m\) go into \(\xi\). So the bound is uniform in \(E,t,x,y,m\). \(\log(M+2)\le(2+\log5)\Lambda\).

**3.5 Lemma 2(ii): OK.** (2.3) is an identity (both indices left, both right, or one on each side). \(\lceil\log_2\lceil\frac M2\rceil\rceil=\lceil\log_2M\rceil-1\) for \(M\ge2\), so the induction closes with the constant \(\frac b2\).

**3.6 Lemma 2(iii), third-order terms: OK.** I multiplied out \((1+S''+\mathbb S''+D'')(1+S'+\mathbb S'+D')\). All terms that are not in \(1+S+\mathbb S\) are in the formula of the text, and no other. The maximum of \(\rho^{3/2}+(1-\rho)^{3/2}\) on \([\frac13,\frac12]\) is \(0.7368\) at \(\rho=\frac13\) (\(M=3\)). With \(K=30C^2\): \(0.737+0.1+0.1<0.94\). The assumption \(\kappa\le c_1\) is inherited by shorter windows.

**3.7 Part 2: OK.** The matrix over a block of length \(N=\lfloor c\lambda^{-2}\Lambda^{-4}\rfloor\) has norm \(\le2\) for every \((x,y)\), in coordinates that do not depend on \(n\). So \(\|M_{kN}\|\le C2^k\), and \(L\le\frac{\log2}N\).

**3.8 Block length for \(t>0\): OK.** \(N=\lceil\frac1t\rceil\le\frac2t\), \(\kappa_N^2\le2/C_2\), \(N\le2\lambda^{-2}\).

**3.9 Invariant direction: OK.** \(\varsigma N\ge0.48\), so \(|e^{-2i\theta N}|\le e^{-0.96}=0.383\). The derivative of \(g_p\) on the disk is at most \(0.383/(1-C\kappa)^2\le0.4\). The map \(R\mapsto g_{\tau^{-1}p}(R(\tau^{-1}p))\) is a contraction of \(C(\mathbb T^2,\text{disk})\), because \(\tau\) is a homeomorphism.

**3.10 (3.1): OK.** Two vectors in the disk have growth factors whose quotient is \(\prod_j(1+O(\kappa^20.4^j))\). For every \(R(p)\) in the disk there is a point \(r\) of the disk with \(|r-R(p)|\ge C_3\kappa\). So the norm of the product is comparable to the growth of one vector, uniformly in \(p\). This gives the exponent and not only an upper bound.

**3.11 \(R^{(1)}\), \(\zeta\) and the logarithm: OK.** \(e^{-2i\theta Nj}e^{2i\theta i}=e^{2i\theta(i-Nj)}\), \(V_{\tau^{-j}p}(i)=V_p(i-jN)\). \(\log|1+\zeta|=\operatorname{Re}(\zeta-\frac12\zeta^2)+O(\kappa^3)\) and \(\zeta^2=S_{11}^2+O(\kappa^3)\).

**3.12 Mean values, (3.2): OK.** (3.2) is exact, for every \(\alpha\). The means of \(S_{11}\), \(\mathbb S_{11}\) and \(S_{12}R^{(1)}\) contain only pairs \(n\ne m\), so they are 0. \(-\frac12\langle S_{11}^2\rangle=\frac12\cdot N\frac{\lambda^2}2\cdot\frac1{4\sin^2\theta}=\frac{N\lambda^2}{4(4-z^2)}\). \(\kappa^3/N\le\sqrt2\,\lambda^3\Lambda^6t^{-1/2}\).

**3.13 Thouless and Poisson formula: OK.** The skew-shift with irrational \(\alpha\) is ergodic. The Thouless formula holds for every \(z\in\mathbb C\) (Craig–Simon). \(\log|E+it-u|\) is the Poisson integral of \(\log|\cdot-u|\). The double integral converges absolutely.

**3.14 (4.1): OK.** Conjugation with \(\operatorname{diag}(1,s)\) multiplies the upper right entry by \(s\) and the lower left one by \(s^{-1}\). So the norm is at most \(1+3s+2\lambda(2+\frac1s)\), and \(3\sqrt\lambda+4\lambda+2\sqrt\lambda\le9\sqrt\lambda\). Outside: \(N_0(\cdot-\lambda)\le N_\lambda\le N_0(\cdot+\lambda)\), and \(\log(E'-u)\) decreases in \(u\). Both signs are right.

**3.15 (4.2), (4.3): OK.** \(\int_{|E'|>2}P_t(E-E')\,dE'\le2\cdot\frac t\pi\cdot\frac2\delta\). With \(t=\lambda^2\Lambda^{13}\): \(\lambda^3\Lambda^6t^{-1/2}=\lambda^2\Lambda^{-1/2}\) exactly, and \(\sqrt\lambda\,t=\lambda^{5/2}\Lambda^{13}\le\lambda^2\Lambda^{-1/2}\) for small \(\lambda\).

**3.16 The average: OK.** \(|P_t*\mathbf 1_I-\mathbf 1_I|\le\min(1,\frac t{d})\). By (4.3) each interval of length \(2t\) has \(\int f\le C\lambda^2t\), so the end points of \(I\) cost \(C\lambda^2t\sum_{j\le4/t}\frac1{1+j}\le C\lambda^2t\Lambda\). This is \(\le C\lambda^2|I|\Lambda^{-1}\) for \(|I|\ge t\Lambda^2\). (Covering intervals that stick out of \(|E'|\le2-\frac\delta2\) have to be moved inside. This is trivial.) In fact \(|I|\ge\lambda^2\Lambda^{14.5}\) is enough.

**3.17 Part 3 and the alternative: OK.** \(\frac34\int_IL_*\le\frac12\int_IL_*+C\lambda^2\Lambda^4|G|\). If \(|G\cap\Sigma|=0\), then the gaps have length \(\ge|G|\) in \(I\).

**3.18 Second derivations.**
- *Leading coefficient.* Expansion of \(\int\log|\det|\) with the free Green's function: the second-order term is \(-\frac12\langle V(0)^2\rangle\operatorname{Re}G_0(0,0)^2\) with \(G_0(0,0)^2=\frac1{z^2-4}\), because the potential is uncorrelated. This is \(\operatorname{Re}\frac{\lambda^2}{4(4-z^2)}\). The third-order mean is 0, because an odd number of signs \(\pm y\) does not cancel. *Exact test:* I computed \(\langle(H^m)(0,0)\rangle\), \(m\le10\), as a polynomial in \(\lambda\) for \(\alpha=0,\frac13\) and the golden mean (`own_soft.py`). The coefficient of \(\lambda^2\) is \(\frac m4\,4^{m/2-1}\) for even \(m\) and 0 for odd \(m\), as it must be for \(\frac1{4(4-z^2)}\), and the coefficients of \(\lambda\) and \(\lambda^3\) are 0.
- *Part 2 from part 4.* \(L(E)\le L(E+it)\) by the Thouless formula. With \(t=C\lambda^2\Lambda^4\) part 4 gives \(L(E)\le C\lambda^2\Lambda^4\).
- *Section 5, last remark.* The fourth moment formula, the bound \(\frac53\) and the oscillating term \(\frac{\lambda^4}8\cos(2\pi\alpha(n_3n_4-n_1n_2))\) are right (by hand and by a program). The identity in the item "Open" is right, because \(\partial_tL(E+it)=\pi(P_t*dN)(E)\) and \(L(E+it)\downarrow L(E)\). For the shortest windows "\(dN\approx\rho_0dE\)" would need an error bound; for \(|I|\ge\lambda^{1-\epsilon}\) the trivial bound \(|N_\lambda-N_0|\le C\lambda\) is enough.

## 4. The places that I was asked to attack

| Place | Result |
|---|---|
| Weyl sums: phase, energy, block length | Uniform. Phase, energy and start of the block only change \(\xi\) in Lemma 1, and the bound is a supremum over \(\xi\) and over all lengths \(\le M\). The arithmetic of \(\alpha\) enters only here. |
| Third-order terms | \(\le C\kappa^3\) by halving, not by the trivial bound \((\lambda M)^3\). Per site this is \(\lambda^3\Lambda^6t^{-1/2}\), and it is smaller than \(L_*\) by \(\Lambda^{-1/2}\) at \(t=\lambda^2\Lambda^{13}\). |
| Upper bound against lower bound | The upper bound (blocks) holds at every energy, with a loss \(\Lambda^4\). A lower bound at a single energy is not claimed and not proved. In the mean it comes from the Poisson formula and \(L\ge0\). |
| Harmonicity, density of states in \((-2,2)\) | No assumption on the density of states is used. Only \(L\ge0\), (4.1) and the Poisson formula. |
| End points of \(I\) | They cost one factor \(\log\frac1t\le2\Lambda\). The window length has a reserve of \(\Lambda^{1/2}\). |
| Constants in \(\delta\) | Finite for every \(\delta>0\), but they grow like \(e^{C/\sqrt\delta}\) (from 3.4). So the theorem gives nothing for windows that approach \(\pm2\) with \(\lambda\). |
| "All small \(\lambda\)" for one set of \(\alpha\) | Right. (D) contains neither \(\lambda\) nor \(\delta\). \(\lambda_0\) depends on \(\alpha\) and \(\delta\). |

*The hidden size of "small".* For \(\lambda\le0.2\) the condition \(\lambda^2\Lambda^{15}\le4\) needs \(\lambda\le1.34\cdot10^{-10}\). The step \(\sqrt\lambda\,t\le\lambda^2\Lambda^{-1/2}\) needs \(\lambda\le6\cdot10^{-58}\), or a constant \(C\ge3\cdot10^{13}\) (`audit-average/own_thresholds.txt`). This is not an error, and a better bound near \(\pm2\) would remove it. But the theorem is a purely asymptotic statement.

## 5. Computations (floating point, evidence only)

**5.1 Programs of the author.** I ran `avg.c`, `zlyap.c`, `fixE.c` and `m4.py` again. All outputs are reproduced exactly. One sentence does not agree with `avg.out` (fix F5).

**5.2 Part 4** (`own_complex.c`, `complex_table.txt`). Five frequencies (golden mean, \(\sqrt2-1\), \(e-2\), \(\sqrt[3]3-1\), \(\pi-3\)), \(\lambda=0.1,0.03,0.01\), \(E=0,0.5,1,1.7\), exact orbits. Quotient \((L(E+it)-L_0)/\operatorname{Re}\frac{\lambda^2}{4(4-z^2)}\):

| \(t/\lambda^2\) | 0.25 | 1 | 4 | 16 | 64 |
|---|---|---|---|---|---|
| largest deviation from 1 | 0.45 | 0.20 | 0.058 | 0.017 | 0.009 |

The deviation is at most \(0.051(\lambda^3t^{-1/2}+\lambda^2t)\) in all 305 values. So part 4 is confirmed, and the true constants are small.

**5.3 Lemma 2** (`own_lemma2.py`). \(\lambda=0.0271\), \(N=4085\). The identities hold up to \(10^{-13}\). The three quantities have the claimed size. The constants are larger for \(\pi-3\) (very close to \(\frac{16}{113}\)) than for the golden mean, as expected from \(c_\alpha\).

**5.4 Part 1** (`own_grid.c`, `grid.txt`). 60 windows, 400 energies each, \(\lambda=0.2,0.1,0.05,0.02\). Mean of \(L\) divided by the mean of \(L_*\): between 0.909 and 1.071 for \(|I|=10\lambda^2\), and between 0.986 and 1.014 for the 25 windows with \(|I|\ge100\lambda^2\). At single energies \(L/L_*\) lies between 0.07 and 4.5, and the spread does not become smaller from \(\lambda=0.2\) to \(0.02\). Example (`points.txt`): \(E=0\), \(\alpha=\sqrt2-1\) and \(\lambda=0.2,0.1,0.05,0.025\) give \(L/L_*=1.56,0.17,1.53,1.09\). So the average is necessary, and the doubt of the author about single energies is supported.

**5.5 Rational frequencies** (`own_zero.c`, `zero.txt`; `own_zero_center.c`, `zero_center.txt`). Mean of \(L\) over random \((x,y)\), divided by \(L_*\).
- \(\alpha=0\), \(\lambda=0.1\), windows around 1: \(1.04\pm0.05\) and \(0.97\pm0.03\). But \(L>\frac15L_*\) for only about 4 % of the \((x,y)\).
- \(\alpha=0\), energies of size \(\lambda\), where two first-order resonances meet: the quotient is a function of \(E/\lambda\), the same for \(\lambda=0.05\) and \(0.02\):

| \(E/\lambda\) | 0 | 0.02 | 0.1 | 0.2 | 0.5 | 1 | 2 | 8 |
|---|---|---|---|---|---|---|---|---|
| mean of \(L\) divided by \(L_*\) | 0.03 | 0.27 | 0.48 | 0.66 | 1.05 | 1.10 | 1.02 | 1.00 |

(The statistical error is about 10 % of the value.) So for \(\alpha=0\) the average law is false in windows around 0 that are short compared with \(\lambda\). For \(\alpha=\frac13\), \(\lambda=0.05\) and \(|E|\le\frac\lambda4\) the quotient is \(0.65\pm0.13\), which agrees with this.

**5.6 Density of states and gaps** (`own_ids.c`, `ids.txt`; `own_gapzoom.c`, `gapzoom.txt`). Windows of length \(100\lambda^2\) in 4000 cells, one long chain, eigenvalues counted in each cell (about 92 per cell), \(\lambda=0.1,0.05,0.02\), the five frequencies of 5.2.
- For the four frequencies other than \(\pi-3\) (16 cases) no cell is empty. So no gap longer than about \(\frac{\lambda^2}{20}\) is seen, and \(L\ge\frac12L_*\) on 94 to 96 % of the cells.
- For \(\pi-3\) up to 0.2 % of the length has no eigenvalue. This is no proof of a gap. I tested the longest one (\(\lambda=0.05\), \(E\approx1.0319\)): it becomes shorter in longer chains, and the density of states there is not \(m\alpha\) mod 1 for any \(|m|\le400\), as it would be in a gap with a small label. So the density of states is only very small there.
- The quotient of the density of states of \(J\) and that of the free operator lies between 0.45 and 1.28 for \(|J|=\lambda^2\), and between 0.88 and 1.10 for \(|J|=4\lambda^2\).

So in these cases the computation speaks for the first alternative (\(L>0\) on most of the spectrum). This is evidence at a few couplings, not more. It is also not covered by Theorem C.

## 6. Literature

| Source | Read | Result |
|---|---|---|
| M. Griniasty, S. Fishman, *Localization by pseudorandom potentials in one dimension*, Phys. Rev. Lett. 60 (1988), 1334–1337 | whole letter, machine-made text of a web site | **Not cited, has to be cited (F1).** \(V_n=\lambda\cos(\pi\alpha\lvert n\rvert^\nu)\), \(E=2\cos\theta\), \(\lambda\ll1\), "for generic values of \(\alpha\) and \(\nu\)". Second-order formula (4): \(L=\lim\frac{\lvert S_N\rvert^2}{8N\sin^2\theta}\), \(S_N\) the sums of \(V_ne^{\pm2in\theta}\). For \(\nu=2\) they quote Hardy and Littlewood for \(S_N\). They compute the pair correlation, it is \(\frac12\delta_{r0}\) for \(\nu>1\), and conclude that \(L\) is that of the random model. In their normalization this is \(\frac{\lambda^2}{16\sin^2\theta}=L_*\) (my calculation from (4)). Abstract: "for \(\nu\ge2\) all the states are localized and the localization length is equal to that of the corresponding random model". No rigorous proof: limits are interchanged, and for \(\nu=2\) the limit in (4) does not exist in general, because \(\lvert S_N\rvert^2/N\) oscillates. |
| R. Han, M. Lemm, W. Schlag, J. Spectr. Theory 10 (2020), 1139–1172 | arXiv source | Quoted correctly. They study \(E=0\) and an upper bound for \(L\) in second-order perturbation theory. No statement on \(L\) itself for small \(\lambda\), no average over \(E\). |
| R. Han, M. Lemm, W. Schlag, Ergodic Theory Dynam. Systems 40 (2020), 2788–2853 | Introduction, theorems | Conditional on finite-scale conditions, golden mean, \(\lambda\in[\frac12,1]\); "our methods apply to any given interval of the form \([\lambda_0,1]\)" with growing initial scale. No asymptotics for \(\lambda\to0\), no overlap. |
| P. M. Kielstra, M. Lemm, Commun. Math. Sci. 18 (2020), 1305–1314 | arXiv source | Numerical, golden mean, one coupling (\(\lambda=1\) in the notation of the text), \(E=0\) and \(E=-2.495\dots\), averages over blocks of length 30000 and 60000. At \(E=0\) they find 0.0807; \(L_*\) is 0.0625 there. Nothing for \(\lambda\to0\), no average over \(E\), no overlap. |
| V. Chulaevsky, T. Spencer, Comm. Math. Phys. 168 (1995), 455–466 | abstract | Hyperbolic toral automorphisms, coupling \(g\): "for \(g\ge0\) small and \(g^{1/2}\le\lvert E\rvert\le2-g^{1/2}\)" the exponent "is proportional to \(g^2\)", with a formula of Pastur and Figotin. Pointwise in \(E\), so much stronger, but only for strongly mixing maps. The energy range is larger than the one in the text (F2). |
| J. Bourgain, W. Schlag, Comm. Math. Phys. 215 (2000), 143–175 | abstract | Localization for the same type of potentials at small \(\lambda\). They note that \([-2+\delta,2-\delta]\) is contained in the spectrum "as a simple consequence of known techniques". **This fact is not known for the skew-shift, and it is exactly what is missing in Theorem C.** |
| J. Bourgain, E. Bourgain-Chang, J. Spectr. Theory 5 (2015), 1–15 | arXiv source | Remark 1 is quoted correctly. The paper is published (F2). |
| C. Sadel, H. Schulz-Baldes, Adv. Theor. Math. Phys. 12 (2008), 1377–1399 | Introduction | Perturbative formula for \(L\) at small coupling for strongly mixing potentials, at all energies. Not cited (F3). |
| M. Shamis, T. Spencer, Comm. Math. Phys. 338 (2015), 705–720 | Introduction | Skew-shift at **large** coupling: lower bounds for \(L\) outside a small set of energies from the Thouless formula. The nearest result in method. Not cited (F3). |
| H. Krüger, preprint 2010, and J. Anal. Math. 115 (2011) | Introduction, theorems | \(L(E)\ge\gamma_0\lambda^2\) for most \(E\), for frequencies \(\alpha<\alpha_0(\lambda)\). A pointwise bound outside of a small set of energies, but no fixed \(\alpha\) with all small \(\lambda\). No average. |
| J. Bourgain (2000, 2002), C. Wang (2026) | as in `AUDIT-2-edges.md`, Section 6 | Special small frequencies. No overlap. |

*Searches* (22 December 2026): arXiv, 32 queries (`audit-average/refs/search_arxiv.txt`, `search2.txt`), Crossref, OpenAlex. I found no rigorous result of the type of Theorem C, neither for the skew-shift nor for other deterministic potentials. So "new as far as we know" is acceptable for the **proof** and for the short windows. It is not acceptable for the value \(L_*\) or for the idea of the pair correlation.

*How much is new.* For a fixed window \(I\) and \(\lambda\to0\) the average law is ordinary perturbation theory and holds for **every** real \(\alpha\), also for \(\alpha=0\). Proof: let \(g\) be smooth with compact support in \((-2,2)\). By the Thouless formula \(\int gL\,dE=\int G\,dN_\lambda=\langle G(H)(0,0)\rangle\) with the smooth function \(G=g*\log|\cdot|\). The map \(V\mapsto G(H_0+V)\) is three times differentiable in norm. The mean of the first-order term is 0, and the mean of the second-order term depends only on (3.2). So \(\int gL\,dE=\int gL_*\,dE+O_g(\lambda^3)\). Since \(L\ge0\), one can pass from \(g\) to \(\mathbf 1_I\). If \(g\) lives on the scale \(w\), the error is \(O(\lambda^3w^{-2})\), so this simple argument works for \(|I|\gg\lambda^{1/3}\). The new points of Theorem C are the short windows (\(\lambda^2\) up to logarithms), the rate, and \(L\le C\lambda^2\Lambda^4\) at every energy. For windows shorter than \(\lambda\) a condition on \(\alpha\) is really needed: for \(\alpha=0\) the law is false in such windows around 0 (5.5, numerical). So Theorem C is more than the soft argument. The proof is short and uses known tools. The text says this honestly.

## 7. Fixes

**F1 (credit, necessary).** Section 5, new item before "Skew-shift":

> *Physics.* M. Griniasty and S. Fishman, Phys. Rev. Lett. 60 (1988), 1334–1337, study \(V_n=\lambda\cos(\pi\alpha|n|^\nu)\) for small \(\lambda\) and generic \(\alpha\) and \(\nu\) in second order perturbation theory and by computation. For \(\nu\ge2\), so also for the skew-shift \(\nu=2\), they conclude that the localization length is that of the random model, that is \(L=\frac{\lambda^2}{16\sin^2\theta}=L_*(E)\) for \(E=2\cos\theta\). Their reason is the pair correlation of the potential, which is that of white noise, as in (3.2). The argument is not rigorous. Theorem C proves this formula in the mean over the energy. At single energies it is doubtful (see the remark at the end of this section and Section 6). Bourgain refers to the work of Fishman and coauthors for the conjecture of localization at small coupling (Discrete Contin. Dyn. Syst. 10 (2004), p. 80; he cites N. Brenner, S. Fishman, Nonlinearity 5 (1992), 211–235).

(Corrected on 22 December 2026, 19:05 UTC: "generic \(\alpha\) and \(\nu\)" and the bars in \(|n|^\nu\) were missing here.)

And in the item "Search", old: "As far as I know Theorem C is new." New: "The value \(L_*\) was predicted in 1988 (see above). As far as I know the proof of Theorem C, the short windows and the upper bound in part 2 are new."

**F2 (sources).** Section 5, second item. Old: "the energies are restricted to \([-2+\delta,-\delta]\cup[\delta,2-\delta]\). I quote this from J. Bourgain, E. Bourgain-Chang, arXiv:1312.6164 (preprint; Summary and Remark 1 read); I did not read the two originals." New: "the energies are restricted to \([-2+\delta,-\delta]\cup[\delta,2-\delta]\) (in the abstract of Chulaevsky and Spencer, Comm. Math. Phys. 168 (1995), 455–466: \(g^{1/2}\le|E|\le2-g^{1/2}\) for the coupling \(g\)). I quote this from J. Bourgain, E. Bourgain-Chang, J. Spectr. Theory 5 (2015), 1–15 (arXiv:1312.6164; Summary and Remark 1 read) and from the abstracts of the two originals. For these potentials the interval \([-2+\delta,2-\delta]\) is contained in the spectrum for small \(\lambda\) (Bourgain and Schlag, Comm. Math. Phys. 215 (2000), 143–175, abstract). For the skew-shift this is not known."

**F3 (sources, recommended).** Section 5, add: "C. Sadel, H. Schulz-Baldes, Adv. Theor. Math. Phys. 12 (2008), 1377–1399 (small coupling, strongly mixing potentials, all energies); M. Shamis, T. Spencer, Comm. Math. Phys. 338 (2015), 705–720 (skew-shift at large coupling: lower bounds for \(L\) outside a small set of energies from the Thouless formula)."

**F4 (range).** Title and Section 7. Old: "for almost every frequency and every small coupling". New: "for almost every frequency \(\alpha\) and every coupling \(0<\lambda\le\lambda_0(\alpha,\delta)\)". Section 0, after "The exponents 4 and 15 are not optimized", add: "\(C\) and \(\lambda_0\) are not computed. For \(\lambda\le0.2\) a window as in part 1 exists only if \(\lambda<1.4\cdot10^{-10}\)."

**F5 (number).** Section 6. Old: "varies between about \(0.27\) and \(1.85\)". New: "varies between about \(0.25\) and \(1.85\)" (`avg.out`: minimum 0.246 for \(\sqrt2-1\), \(\lambda=0.1\)).

**F6 (status).** Header. Old: "not yet audited". New: "one hostile audit by another AI agent (`AUDIT-3-average.md`), no independent reconstruction". I would also delete "Confidence in the proof: 97 %".

## 8. What Theorem C does not give

- No positivity at any point of the spectrum. No positivity at almost every point of the spectrum. The set in part 3 can lie outside of the spectrum.
- No lower bound at any given energy, inside or outside of the spectrum.
- No evidence for the pointwise conjecture. *The example \(\alpha=0\).* Then \(V(n)=\lambda\cos2\pi(y+nx)\), an almost Mathieu operator for every \(x\). (3.2) holds without change. By the short argument in Section 6 ("How much is new") \(\int_I\int_0^1L_x(E)\,dx\,dE=(1+o(1))\int_IL_*\,dE\) for every fixed window \(I\) and \(\lambda\to0\). But for every irrational \(x\) and \(0<\lambda<2\) the exponent \(L_x\) is 0 on the whole spectrum (J. Bourgain, S. Jitomirskaya, J. Stat. Phys. 108 (2002), 1203–1218). So the complete mean value comes from the gaps.
- Nothing for \(2-\delta<|E|\) with \(\delta\to0\), nothing at \(\pm2\), nothing on the region of the edges theorem.
- Nothing on localization, on the absence of absolutely continuous spectrum, or on gaps.
- No numbers for \(C\) and \(\lambda_0\), and no uniformity in \(\alpha\).

What would be enough for a result on the spectrum: gaps of total length less than \(|I|/(C\Lambda^4)\) in one window \(I\).

## 9. Accepted sentences, label, place

**Label:** "audited, not independently reconstructed". Theorem C does **not** change the mark of the sheet (partial progress because of the edges theorem; the question stays open).

**Accepted text for the sheet (one paragraph, after the edges theorem):**

> *Remark: the mean over energies (passed one hostile audit; not reconstructed independently).* For almost every frequency \(\alpha\) and every \(\delta\in(0,1)\) there are \(C,\lambda_0>0\), depending on \(\alpha\) and \(\delta\), such that the following holds for all \(0<\lambda\le\lambda_0\). For every interval \(I\subset[-2+\delta,2-\delta]\) of length at least \(\lambda^2\log^{15}\frac1\lambda\) the mean of \(L\) over \(I\) differs from the mean \(m_I\) of \(\frac{\lambda^2}{4(4-E^2)}\) over \(I\) by at most \(C\log^{-1/2}(\frac1\lambda)\,m_I\). The function \(\frac{\lambda^2}{4(4-E^2)}\) is the leading term of the exponent for a random potential with the same variance (Figotin and Pastur); for the present potential Griniasty and Fishman predicted this value in 1988. Moreover \(L(E)\le C\lambda^2\log^4\frac1\lambda\) for every \(E\in[-2+\delta,2-\delta]\). This does not show that \(L>0\) at any point of the spectrum: the energies with \(L(E)>0\) could all lie in gaps. It only follows that \(L>0\) on a part of the spectrum in \(I\) of positive measure, or that the gaps fill at least the part \(1/(C\log^4\frac1\lambda)\) of \(I\).

**Short form (list, README):** "For almost every frequency and all sufficiently small couplings the mean of \(L\) over short energy windows inside \((-2,2)\) has the value for a random potential. This says nothing about points of the spectrum."

**Not to be used:** "positive for almost every frequency and all small couplings" without the sentence on gaps; "positive on most (or on a positive part) of the spectrum"; "the Figotin–Pastur formula holds" without "in the mean over the energy"; "evidence for the conjecture"; "first derivation of the value"; "verified", "confirmed", "independently reconstructed".

**Place: one paragraph on the sheet, and the proof as a separate short note. Not a section of the edges paper.** Reasons: (i) the regimes are different (all small couplings and mean values here; special couplings, single energies and points of the spectrum there); (ii) the proofs have nothing in common; (iii) the abstract and Section 1.5 of the edges paper say that nothing is obtained for \(|E|<2+\omega\) and for all small \(\lambda\), so a new section would change its main message, and the paper would need a new audit; (iv) the strong and the weak result would be mixed. One sentence with a reference to the note in Section 1.5 (i) of the paper is possible, but not necessary. If a separate paper on energies inside \((-2,2)\) is written later, the note can become a section there.

*Where on the sheet.* Directly before "A remark on uniformity". There is no conflict with that remark: it says that at \(E=0\) a law \(L\sim c\lambda^2\) cannot hold for every irrational frequency. Theorem C speaks about almost every frequency and about means over the energy, not about \(E=0\). The paragraph "What stays open" of the sheet does not change.

## 10. Optional remarks (not needed for the verdict)

**O1. The gaps are short, so the second case needs very many gaps.** This follows from parts 3 and 4 in a few lines. I checked it myself, nobody else did. If it is used, it needs its own check.

*Claim.* Under (D), for \(\lambda\le\lambda_0(c_\alpha,\delta)\): every gap of \(\Sigma\) that meets \([-2+\delta,2-\delta]\) has length at most \(C\lambda^2\Lambda^4\). And \(C^{-1}|J|\le N_\lambda(J)\le C|J|\) for the measure \(N_\lambda(J)\) of the density of states of every interval \(J\subset[-2+\delta,2-\delta]\) with \(|J|\ge C\lambda^2\Lambda^4\). So in the second case of the alternative the window \(I\) contains at least \(|I|/(C\lambda^2\Lambda^8)\) gaps, that is at least \(\Lambda^7/C\).

*Proof.* Let \(|E|\le2-\frac\delta2\) and \(m(t)=t\,\partial_tL(E+it)=\int\frac{t^2}{(E-u)^2+t^2}dN_\lambda(u)\). This increases in \(t\). So \(m(t)\log2\le L(E+2it)-L(E+it)\le m(2t)\log2\). For \(\lambda=0\) the middle term is \(\int_t^{2t}\operatorname{Re}\frac1{2\sin\theta}ds\in[0.3t,\delta^{-1/2}t]\) for \(2t\le1\). By part 4 the change of the middle term is at most \(C(\lambda^3\Lambda^6t^{-1/2}+\lambda^2t)\le C(K^{-3/2}+\lambda^2)t\) for \(t\ge K\lambda^2\Lambda^4\). With a large \(K\): \(m(t)\le C_\delta t\) and \(m(2t)\ge0.4t\) for \(K\lambda^2\Lambda^4\le t\le\frac12\). The first bound gives \(N_\lambda([E-t,E+t])\le2C_\delta t\). With this bound the part \(|u-E|>At\) of the integral \(m(2t)\) is at most \(C_\delta(\frac tA+t^2)\) (dyadic rings). So \(N_\lambda([E-At,E+At])\ge0.1t>0\) for a large \(A=A(\delta)\) and small \(t\). Take \(t=K\lambda^2\Lambda^4\). \(\square\)

**O2.** The example \(\alpha=0\) of Section 8 could be added to the paragraph "What this does not say". It shows better than a caveat why the average is not enough.

**O3.** With \(N=\lceil1/\varsigma\rceil\) in place of \(\lceil1/t\rceil\) the factor \(e^{\pm2\varsigma i}\) is bounded by \(e^{4}\) and not by \(e^{6/\sqrt\delta}\). Then the constants depend on \(\delta\) only like a power.

## 11. What I did not check

- The page numbers of the textbook facts (Khinchin, Thouless formula, Schur). The facts are standard.
- The full texts of Chulaevsky–Spencer and Bourgain–Schlag (abstracts only), and N. Brenner, S. Fishman, *Nonlinearity* 5 (1992), 211–235 (abstract only in this audit).
- `CONSTRUCTOR-4-bulk.md` and the folder `bulk/`.
- The computations are floating point computations at couplings that are much too large for the theorem. They support the formulas, not the limit \(\lambda\to0\).

## 12. Files

All in `audit-average/`: frozen text and frozen programs of the author; `own_complex.c`, `own_grid.c`, `own_zero.c`, `own_zero_center.c`, `own_ids.c`, `own_gapzoom.c`, `own_lemma2.py`, `own_soft.py`, `own_thresholds.py`, `own_table_complex.py` with outputs; `rerun/` (author's programs again); `refs/` (sources and searches); `hashes_start.txt`. I changed no file of the author.
