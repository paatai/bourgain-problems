# AUDIT-GROWTH-3: hostile audit of `frozen/GROWTH-3-frozen-1742.md`

Auditor (AI, Grok Build), 22 December 2026. Audited file: sha256 `a95caa76cf102cdad55f73786df8a585b8820f4ffee02e55471161d7c28fbb52`, 392 lines (checked at the start and at the end). The later version `GROWTH-3-frozen-1746.md` has the same sections 0 to 5; only section 6 (sanity checks) is different. Scripts and outputs: `audit-growth-3/`. I wrote my own programs before I opened the author's script. I read `BLIND-GROWTH-3.md` only after the first verdict, for the comparison in section 8.

**FINAL VERDICT (19:00 UTC): VALID WITH MINOR FIXES. All six fixes are entered in the current file `GROWTH-3.md`** (18:49 UTC, sha256 `b8656ec70d9fb3c468a6bc7bf339892127087d87be3dc7638ed37a55e4fdc3fe`). The fixes concern only the text around the proof. The first verdict (18:18 UTC) was the same.

- **The proof is correct.** I checked sections 0 to 4 completely by hand, four times, the last time after the first verdict. I found no error and no gap. The proof uses only elementary facts, and all of them are proved in the text.
- **Most serious defect: the novelty sentence.** For \(q\ge3\) growth from small to large \(H^s\) norm is known for small positive \(s\) (\(0<s<\frac12-\frac1q\)). Section 5 refers to the credits of `GROWTH.md`, where growth "of positive order" is called new. For \(q\ge3\) this is false. Theorem 1 itself (\(\sigma>3\)) is not touched.
- **Label.** Related result in dimension one. It answers the recorded question of none of the sheets P151, P122, P152.

---

## 1. Claim as stated

Equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\mathbb T\); \(\varphi\) real analytic near 0, not constant, \(\varphi'(0)=0\); \(q\ge2\) is the order of the first derivative that is not zero at 0. Let \(\sigma>3\).

- (i) For all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) and \(T>0\) with \(\|u_0\|_{H^\sigma}\le\delta\) and \(\|u(T)\|_{H^\sigma}\ge K\).
- (ii) For every \(A>1\) there are \(C,\varepsilon_0\) (depending on \(\varphi,\sigma,A\)) such that for \(0<\varepsilon<\varepsilon_0\) some \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) has \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\) at a time \(T\le C\varepsilon^{-2q}\). The power of \(\varepsilon\) is optimal.
- In both parts \(u_0\) can be odd, or even.

Not claimed: an unbounded orbit, a rate, a bound for \(T\) in (i), typical data, \(\sigma\le3\), equations with a cubic term.

The equation and \(\sigma\) are fixed first; \(\delta,K\) are arbitrary. So for \(\sigma>3\) no bound \(\|u(t)\|_{H^\sigma}\le F(\|u_0\|_{H^\sigma})\) for all \(t\) can hold. The case \(q=2\) is Theorem 1 of `GROWTH.md`.

## 2. Does it answer the sheet's question?

| Sheet | Recorded question | Theorem 1 | Answer? |
|---|---|---|---|
| P151 | "Are there solutions in dimension 2 or higher with unbounded growth of \(H^s\)-norm for \(s>1\)?" | dimension one, not cubic, growth by every finite factor | **No** |
| P151, second quotation (PNAS 2002, section 9; \(d=1,2,3\); every power for \(d=1,2\)) | "Problem. True growth of Sobolev norms for \(s>1\)? Remark: Possible powerlike growth in IVP for 1D nonlinear wave equations […] No such examples are known for NLSs." | all powers \(\lvert u\rvert^{2q}u\), \(q\ge2\), \(d=1\), \(\sigma>3\): finite growth | **Not an answer.** Partial progress on this wording: before, the project had only the quintic power. No powerlike growth. |
| P122 | "Is exponential growth of higher Sobolev norms the true behavior?" | no rate | **No** |
| P152 | \(\lVert u(t)\rVert_{H^s}\ll t^\varepsilon\lVert u(0)\rVert_{H^s}\), \(t\to\infty\) | says nothing about \(t\to\infty\) | **No effect** |

The status of the sheets must not change. The label fixed for \(q=2\) can stay, with "every power \(|u|^{2q}u\), \(q\ge2\)" instead of "quintic".

## 3. Step-by-step check

Every item was checked by hand. Computations are in section 5.

**Section 0**

1. **Reduction and remarks. OK.** Constant \(\varphi\): linear equation. Affine \(\varphi\): the constant is removed by a phase, the rest is the cubic equation; its conserved quantities bound the \(H^\sigma\) norms with integers \(\sigma\ge1\) for both signs. The text says "integers", which is what these conservation laws give directly.
2. **Optimality of \(\varepsilon^{-2q}\). OK.** \(\|\varphi(|u|^2)u\|_{H^\sigma}\le C\|u\|^{2q+1}_{H^\sigma}\) for small \(u\) (algebra, \(\sigma>\frac12\)). As long as the norm is below \(A\varepsilon\), Duhamel's formula gives \(\|u(t)\|\le\varepsilon+C|t|(A\varepsilon)^{2q+1}\), which is less than \(A\varepsilon\) for \(|t|\le c\,\varepsilon^{-2q}\), \(c=c(A,\varphi,\sigma)\).

**Section 1**

3. **(1.2). OK.** Both sides of the quartic identity are \(s^4-4s^3t+8s^2t^2-4st^3+t^4\).
4. **\(\mathcal V\). OK.** The component of \(\sum m_re^{(r)}\) at \(\alpha_r\) is \(-m_r\), so real combinations with integer components have integer \(m_r\).
5. **Lemma 1. OK.** In both cases \(v_4=2v_1\). The other labels, and \(M_{J-1}\), do not depend on \(s_J,t_J\).
6. **Lemma 2. OK**, including the point of attack.
   - I recomputed (1.4) and (1.5). The five coefficients of \(Q_4\) are correct; \(6c_1+4c_2+4c_3+c_4=2\tilde A+2\tilde C-\tilde B\).
   - The five cases are complete. \(\tilde B=-2p^2,-2p^2,-2p^2,-p^2\) in the cases \(M_J,\alpha_J,\beta_J,g_J\), so \(\tilde Q=pQ\) always, and \(NQ=M\tilde Q\) with \(Q\not\equiv0\) gives \(N=pM\).
   - *Case \(A=B=C=0\).* Then \(\tilde A=\tilde C=0\), and the last equation of (1.5) gives \(\tilde B=0\). Hence \((c_1,\dots,c_4)=c_1(1,-1,-1,2)\) and \((e_1,\dots,e_4)=e_1(1,-1,-1,2)\). The sums \(c_1\) and \(e_1\) move to the label \(M_{J-1}\). The result is an identity (1.3) for \(J-1\) links.
   - *Induction.* The statement that is proved by induction has real coefficients and does not contain \(\sum c_\ell=1\). So no hypothesis is lost. \(p=0\) is allowed and does no harm.
   - Step 2 uses Lemma 1 for \(f_\ell^2\) (gives \(p^2=1\)) and for \(f_\ell\) (gives \(p=1\) if \(e=c\)). Correct.
7. **Lemma 3. OK**, the list is complete.
   - *(C1).* \(\sum c_\ell=(q+1)-q=1\), \(\sum|c_\ell|,\sum|e_\ell|\le2q+1\). The number \(n'_{q+1}\) is an arbitrary integer here; nothing about it is assumed. Repeated entries, entries on both sides, and pairs \(n,-n\) are all covered by \(c\) and \(e\) (for example \(n\) and \(-n\) on the left give \(c_\ell=2\), \(e_\ell=0\)).
   - *(C2).* \(\sum|c_\ell|,\sum|e_\ell|\le2q+2\). \(v^\pm=\frac12(c\pm e)\) are integer vectors in \(\mathcal V_{\mathbb R}\).
   - *Labels.* \(\pm f_\ell\) are pairwise different and not zero, because \(f_\ell+f_\ell=2f_\ell\) is on the list. So the label and the sign of an element of \(\Lambda_*\) are unique, also for \(\Lambda\cup(-\Lambda)\).
   - *The number \(d\).* The list contains only homogeneous expressions in the \(f_\ell\), so it does not depend on \(d\). No circularity.
8. **Lemma 4. OK.** At the base point \(g_r=0\), \(\alpha_r=\frac1R\), \(\beta_r=-\frac{M_{r-1}}{RM_{r-1}+1}\). All inequalities with \(r,j\ge1\) are strict there; for \(j=0\) they hold identically, because \(M_0=1\). A finite union of zero sets of non-zero polynomials has no interior.

**Section 2**

9. **(2.4). OK.** The coefficients at \(M_j\) of \(\sum S_re^{(r)}\) are \(S_j-S_{j+1}\) and, for \(j=0\), \(-S_1\); with \(S_0=0\) this is \(k_{M_j}\).
10. **(2.5) for \(\nu=2\), \(\epsilon=\pm1\). OK.** \(-df_\ell\) has the amplitude \(\epsilon a_\ell\) and the angle \(\theta'_\ell\). Independence of \(\theta,\theta'\) gives the product of the two conditions \(v^+\in\mathcal V\), \(v^-\in\mathcal V\), which is (C2). The multiplicities agree, because (2.1) and the expansion both run over ordered tuples.
11. **(2.6). OK.** The exchange \(\theta\leftrightarrow\theta'\) maps \(w\) to \(\epsilon w\), and \(\epsilon^{2q+1}=\epsilon\). So both terms in the bracket have the same expectation.
12. **(2.8). OK.** In particular \(|a_\ell|^2\ge1-\eta^2\) for the low modes, so the phases \(\phi_\ell\) in section 3 are well defined.

**Section 3 (Proposition 5)**

13. **Step 1, (3.2). OK.** Signs recomputed.
14. **Step 2. OK.** The angles \(\theta_{M_0},\dots,\theta_{M_J}\) are independent. They are *not* independent of the low angles; the proof never uses that.
15. **Step 3, terms with one factor. OK.** Charge of \(\theta\): \(\#Z-\#\bar Z=1\), charge of \(\theta'\): \(\#Z=\#\bar Z\). So the number of factors is odd, and with one factor it is \(Z\), with \(\theta\) and not \(\theta'\). The constant is \(q+1\).
16. **(3.5). OK.** Products of \(2q+2\) functions, each in \(L^{2q+2}\). Hölder's inequality needs no independence.
17. **(3.6), (3.7). OK.** \(k-k'=\rho-\rho'\) with disjoint supports gives \(k=m+\rho\), \(k'=m+\rho'\), \(|m|=q-2s\).
    - \(|j-l|=s\ge2\) needs \(2s\le q\), so it occurs for \(q\ge4\). There are at most \((3J\nu)^{q-2s}\le CJ^{q-4}\) terms, so \(\kappa_{jl}\le CJ^{-2}\gamma\).
    - *Ends of the chain.* \(W\) contains all \(3J\) low modes for every link, and the sum for \(I\equiv1\) is symmetric in the labels. So \(\gamma\) is the same for \(j=1\) and \(j=J\). There is no boundary effect.
18. **Step 4 (a). OK.** The shifts keep \(\theta_{\alpha_j}+\theta_{\beta_j}\), respectively \(\theta_{\alpha_j}-2\theta_{g_j}\). So all \(\theta_{M_i}\), \(W_2\) and \(\theta'\) stay the same, and \(e^{-i\theta_n}\) gets a non-trivial factor. A term without \(W_1,\bar W_1\) therefore has expectation 0. For the remaining terms: one bounded factor, \(m\ge2\) factors \(Z,\bar Z\), and \(2q-m\) others, so \(C\eta^2J^{q-1}\). This factor \(W_1\) matters: without it the bound would be \(CJ^{q-1/2}\eta^2\), one would need \(\eta\lesssim J^{-5/4}\), and the method would give only \(\sigma>\frac72\).
19. **Step 4 (b), exchange argument. OK.** \(P_{n'}(I)=P_n(I^{\leftrightarrow})\), where \(I_n,I_{n'}\) are exchanged. The segment between \(I\) and \(I^{\leftrightarrow}\) stays in \([\frac12,2]^{3J}\). \(|I_n-I_{n'}|\le3T_j\).
20. **Step 5. OK.** I recomputed \(G=\langle\zeta,\mathsf B\zeta\rangle\), \(F'\), \(G'\), the sign of the diagonal part, \(w_j'\), and the summation by parts at both ends (\(\zeta_{-1}=\zeta_{J+1}=0\), \(\lambda_1=1\), \(\lambda_J=0\)). \(\frac8J=\frac4J+\frac4J\). The terms with \(\mathsf L\) use only that \(\mathsf L\) is real and symmetric. \(\kappa_0\) and \(\mathsf L\) depend on the time; this is allowed, because no derivative of them occurs.
21. **Step 6. OK.** \(\frac J{40}\cdot\frac8J\cdot\frac9{40}=\frac9{200}\); \(2(\frac12-\frac3{16})=\frac58\); \(\frac58-\frac9{200}=0.58\). At the end \(\frac14+\frac1{16}=\frac5{16}\), and \(\frac J{80}-\frac J{320}-\frac J{160}=\frac J{320}\ge\frac5{16}\) for \(J\ge100\). The conditions on \(C\omega\) are finitely many, and \(C\) depends only on \(q\) (maximum over \(\nu=1,2\) and \(\epsilon=\pm1\)). So \(c_*\) and \(J_*\) depend only on \(q\).

**Section 4**

22. **Local theory. OK.** \(\varphi\) is needed only on \(|u|^2\le r_\varphi^2\). The weight \(h_m\) satisfies \(h_{m_1+\dots+m_p}\le p^s\sum h_{m_i}\).
23. **Proposition 6. OK.** \(\Omega\) is a non-zero integer, so \(|k^2\Omega|\ge1\) for all \(k\ge1\). The error of \(\mathcal N\) is \(C\varrho^{2q+1}\), the error of \(\mathcal W\) is \(C\varrho^3\); both do not depend on \(k\). For the pure power \(\mathcal W=0\) and the error is \(O(\varrho^{2q+1})\).
24. **Order of the choices. OK.** \(\sigma,A\to N\to R\to J,\eta\to\) point, \(d\to a,\tau_*\to\varrho_0,C\to C',\varrho_1\to k,\varrho\). \(\varrho_1\) does not depend on \(k\), so in (i) one can let \(k\to\infty\), which makes \(\varrho\to0\) with \(\varepsilon=\delta\) fixed. \(J=320NR^2\) is even.
25. **(4.2)–(4.5). OK.** All constants recomputed: \(\frac12(1+N)^\sigma\cdot2^{-\sigma-1}=2^{-\sigma-2}(1+N)^\sigma\ge A^2\).

**Conflicts with known results.** None. Feola and Massetti (arXiv:2303.07459, Theorem 1.2) prove stability up to \(c\,\varepsilon^{-2p}\) for \(|u|^{2p}u\); this fits to (ii), where the constant \(C\) is large. Guardia, Haus and Procesi (end of their introduction) report "negative evidence" for the circle, for unions of resonances of any order \(k>2\), so for every degree; it concerns a full transfer of mass from one set of modes to the next one. Here only a small amplitude moves on a fixed background.

## 4. Answers to the eight points of the task

| Point | Answer |
|---|---|
| (1) Lemma 2, Lemma 3, brute force | correct (items 6, 7); brute force for \(q=1,\dots,6\): no exception (5.1) |
| (2) (2.4), (2.5), \(\nu=2\), \(\epsilon=-1\) | correct (items 9–11); exact integer test (5.2) |
| (3) one factor \(Z\), \(\kappa_{jl}\) for \(\lvert j-l\rvert\ge2\), ends | correct (items 15, 17); \(\kappa_{j,j-2}=720\) for \(q=4\), all \(J\) |
| (4) \(W_1\), Hölder, exchange | correct (items 16, 18, 19) |
| (5) signs, summation by parts, constants | correct (items 20, 21) |
| (6) uniformity in \(k\), small denominators, \(\varphi\) only near 0 | correct (items 22, 23); measured (5.4) |
| (7) order of the choices, \(k\to\infty\) | correct (item 24) |
| (8) optimality, affine \(\varphi\) | correct (items 1, 2) |

## 5. Computations

All programs are my own, except in 5.6.

**5.1 Arithmetic (`b1_relations.cpp`, `b2_count.py`, `b3_lemma12.py`).** All pairs of multisets (\(q+1\) left, \(q\) right entries from \(\Lambda_*\)) at random points modulo \(2^{61}-1\); the last entry is computed and can be any number.

| \(q\) | \(J\) for \(\Lambda\) | \(J\) for \(\Lambda\cup(-\Lambda)\) | last entry outside \(\Lambda_*\) | (C2) violated |
|---|---|---|---|---|
| 1 | – | 3 | 0 | 0 |
| 2 | 1, 2 | 1, 2, 3 | 0 | 0 |
| 3 | 1, 2, 3, 4, 5 | 1, 2, 3 | 0 | 0 |
| 4 | 1, 2, 3 | 1, 2, 3 (\(3.4\cdot10^9\) pairs) | 0 | 0 |
| 5 | 1, 2 | 1, 2 (\(2.7\cdot10^9\) pairs) | 0 | 0 |
| 6 | 1, 2 | 1 | 0 | 0 |

The number of relations of each type agrees with the number predicted from (C2) in all cases. For \(q\ge4\) relations over two links occur (\(v=\pm(e^{(r)}+e^{(r+1)})\), \(\sum|v_\ell|=10\)), for \(q\ge5\) also \(2e^{(r)}\) and \(e^{(r)}-e^{(r+1)}\) (\(\sum|v_\ell|=12\)), as they should.

Lemma 1: both families \(\{f_\ell\}\), \(\{f_\ell^2\}\) have rank \(3J+1\) for \(J\le12\). Lemma 2: complete search over all polynomials in the span, with coefficients in \(\mathbb F_p\): \(J=1\), \(p\le31\); \(J=2\), \(p=5,7,11\); \(J=3\), \(p=5,7\) (\(4.7\cdot10^7\) polynomials). The square is in the span of the \(f_\ell^2\) only for multiples of the \(4J+1\) functions.

**5.2 Resonant system (`b5_formula.py`, exact Gaussian integers).** (2.5), "nothing outside \(\Lambda_*\)", and (2.6) for \(q=2,\dots,5\), \(\nu=1,2\), \(\epsilon=\pm1\); (3.6), \(\gamma\) for every link, \(P_n\) and the exchange argument. No difference. A first run had two "BAD" lines for \(q=4\); the points had been certified only for \(q=3\), and at these points relations of degree ten exist that are not in the list (`b5x_exceptional.py`). This shows only that the condition of Lemma 3 depends on \(q\), as stated.

**5.3 Proposition 5 (`b6_transport.cpp`).** A program with transfer matrices; it agrees with the exact values up to \(3\cdot10^{-16}\). \(\eta=\frac1{2J}\), \(\nu=1\). Ratio of \(\sum j|z_j(t_*)|^2\) to the bound \(\frac J{160}\eta^2\):

| \(q\) | \(J=50\) | \(J=100\) | \(J=200\) | \(J=400\) |
|---|---|---|---|---|
| 2 | 3.979 | 5.291 | 6.014 | 6.393 |
| 3 | 3.980 | 5.292 | 6.016 | 6.396 |
| 4, 5, 6 | 3.980 | 5.292 | 6.016 | 6.397 |

The limit for a free chain is \(\frac{64}{3\pi}=6.79\). With \(\nu=2\) (\(q=2,\dots,5\)) the values are the same up to 0.01. The constants in (3.5), (3.7), (3.8), (3.10), (3.11), measured along the solution, hardly change with \(J\); for \(q=3\) and \(J\le400\) they are at most 608, 216, 1940, 0.0003, 0.3. \(\gamma/J^{q-2}\) tends to a constant (\(216\) for \(q=3\)).

*The condition \(\eta\lesssim1/J\) is really needed.* At \(J=100\) the ratio is at least 4.9 for \(\eta\le2/J\), but 0.44 (\(q=2\)) and 0.94 (\(q=3\)) for \(\eta=16/J\). So (3.1) fails there. The restriction \(\sigma>3\) belongs to this construction.

**5.4 The equation itself (`b7_pde.c`, `b7_more.py`, `b7_small.py`).** Direct integration of the equation against the resonant system, \(\eta=0.1\). Error \(\sup_t\|V-b\|_1/\varrho\):

| Case | \(\varrho\) | error | order | expected |
|---|---|---|---|---|
| \(q=3\), one link | 0.35, 0.3, 0.25, 0.2 | 0.0624, 0.0243, 0.00814, 0.00215 | 6.13, 5.99, 5.97 | 6 |
| \(q=3\), extra term \(0.05\lvert u\rvert^8u\) | 0.35, 0.3, 0.25, 0.2 | 1.229, 0.924, 0.650, 0.419 | 1.85, 1.92, 1.97 | 2 |
| \(q=4\), one link | 0.4, 0.35, 0.3 | 0.185, 0.0649, 0.0190 | 7.85, 7.98 | 8 |
| \(q=3\), one link, odd data | 0.22, 0.19, 0.165 | 1.512, 0.631, 0.274 | 5.97, 5.91 | 6 |
| \(q=3\), one link, even data | 0.22, 0.19, 0.165 | 1.500, 0.641, 0.276 | 5.80, 5.98 | 6 |
| \(q=3\), two links | 0.25, 0.21, 0.18 | 0.848, 0.299, 0.120 | 5.98, 5.94 | 6 |
| \(q=4\), two links | 0.22, 0.2, 0.18 | 5.69, 3.09, 1.44 | 6.40, 7.23 | 8 |

Dilation \(k=1,2,3\) at \(\varrho=0.35\): the error is 0.0624, 0.0155, 0.0069 for the pure power (like \(k^{-2}\)) and 1.23, 1.27, 1.27 with the extra term. So it does not grow with \(k\). The focusing sign gives the same error up to 0.02 %. For \(q=4\) with two links \(\varrho\) is not yet small enough: the order still rises towards 8. There the dilation \(k=2\) reduces the error at \(\varrho=0.22\) from 5.69 to 1.77.

In these runs up to 99.98 % of the small mass \(\eta^2\) moves from \(M_0\) to \(M_1\), and the \(H^{10}\) norm of the solution of the equation grows by the factor 20.2, as in the resonant system. (Modes 25, 34, −15, 18, −3.) Growth of the \(H^{10}\) norm in the later runs, equation at the smallest \(\varrho\) (resonant system in brackets): odd and even data 3.726 (3.726); two links, \(q=3\): 9.111 (9.114); two links, \(q=4\): 2.986 (2.992).

**5.5 Section 4 with the parameters of the proof (`b8_endtoend.cpp`).** \(N,R,J\) from the text, \(\eta=\frac1{2J}\), base point of Lemma 4.

| \(q,\nu,\sigma,A\) | \(N,R,J\) | ratio to the bound (3.1) | mean of \(M_j^2\) (needed \(1+N\)) | growth for \(k\to\infty\) |
|---|---|---|---|---|
| 3, 1, 40, 2 | 2, 3, 5760 | 6.762 | 51.2 (3) | \(2.1\cdot10^{35}\) |
| 3, 2, 40, 2 | 2, 3, 5760 | 6.758 | 51.2 (3) | \(2.1\cdot10^{35}\) |
| 4, 1, 40, 2 | 2, 3, 5760 | 6.762 | 51.2 (3) | \(2.1\cdot10^{35}\) |
| 5, 1, 40, 2 | 2, 3, 5760 | 6.763 | 51.2 (3) | \(2.1\cdot10^{35}\) |
| 3, 1, 20, 2 | 2, 5, 16000 | 6.779 | 52.8 (3) | \(5.1\cdot10^{17}\) |

(4.2) and (1.7) hold in all cases. Links that the wave has not reached were treated as identical spectators; for \(J=300\) (\(q=3\)) and \(J=200\) (\(q=4\)) the full chain gives the same ten digits. A first version of the program gave NaN because of rounding errors (the low modes turn very fast for large \(J\)); the failed output is kept at the top of `b8_endtoend.out`.

**5.6 The author's script.** The table for part C in the version of 17:46 agrees with my program in all digits (`b6_table_section6.out`); for the row \(q=4\), \(J=40\), which was missing in the text, I get 0.858, 2.477, 4.146, 5.830, 7.520. A complete rerun of a copy of `scripts/growth3_checks.py` (sha256 `0cff9ce09fec02798c58d1a6d5d2fe29dbd1c0d2e2ab35a2ca89afd9d05dc251`) gives "ALL OK"; its 33 result lines are the same, character by character, as those in `scripts/growth3_checks.out` (`author_script_rerun.out`).

## 6. Literature: what \(q\ge3\) adds

1. **Small positive orders are known for \(q\ge3\).**
   - R. Carles, L. Gassot (Ann. Inst. H. Poincaré C 42 (2025), 715–753, arXiv:2304.10958v2). Defocusing \(|\psi|^{2m}\psi\). Theorem 1.2: let \(0<s<s_c=\frac d2-\frac1m\), \(s\le2\). For all \(f_0\) in a dense subset of \(H^s\) there are smooth data \(f_k\to f_0\) in \(H^s\) (mollified \(f_0\)) and times \(t_k\to0\) such that the solutions satisfy \(\|\psi_k(t_k)\|_{H^\sigma}\to\infty\) for all \(\sigma>\frac s{1+m(s_c-s)}\), so also for \(\sigma=s\). Elements \(f_0\) close to 0 give growth from small to large \(H^s\) norm. Remark 1.3: "this result is also valid in \(\mathbb T^d\)"; the torus is treated in Appendix A. On the circle \(s_c=\frac12-\frac1m>0\) means \(m\ge3\). **I read these passages in the source.**
   - M. Christ, J. Colliander, T. Tao (arXiv:math/0311048, Theorem 2): the same type of growth in \(H^s\), \(0<s<\frac d2-\frac2{p-1}\), on \(\mathbb R^d\), both signs.
   - *No conflict and no anticipation.* These data are small in \(H^s\) with \(s<\frac12\), and large in \(H^\sigma\), \(\sigma>3\). The mechanism is concentration in a very short time. Theorem 1 needs small data in the *same* norm that grows, with \(\sigma>3\).
2. **Negative orders** are known for all \(q\ge2\): Carles and Kappeler (2017, Theorem 1.1, all \(d\sigma\ge2\)); Kishimoto (2019, Theorem 1.1, all powers). So the credit in `GROWTH.md` extends to all \(q\).
3. **Large data.** S. Kuksin (Geom. Funct. Anal. 7 (1997), 338–363): \(|u|^{2p}u\), every \(p\in\mathbb N\), \(n=1,2,3\), odd periodic, small dispersion. The credit in section 5 is right. (Known to me from the abstract, the review and later descriptions, not from the full text.)
4. **\(\mathbb T^2\).** Guardia, Haus and Procesi (Adv. Math. 301 (2016), Theorem 1.4) treat \(|u|^{2(d-1)}u\) for every \(d\ge2\) *plus higher analytic terms*; Remark 1.5 has the other sign. The sentence "for all defocusing powers" is correct but too narrow.
5. **The problem is known as a problem.** M. Procesi, slides of February 2015 (`audit-growth-2/refs/hp2015.txt`): "it would be interesting to study \(-i\partial_tu+u_{xx}=|u|^{2p}u\) on a circle, for \(p>1\). at present we have only negative results". This is a good reference for the interest of the general power.
6. **Exchange of energy on the circle** (Grébert–Thomann 2012, Haus–Thomann 2013, Haus–Procesi 2017, Nguyen 2019) was proved for the quintic equation only. I found no such paper for degree seven or higher.
7. **Giuliani** (Discrete Contin. Dyn. Syst. 41 (2021), 5057–5085): finite growth on the circle for a cubic equation with \(\cos(Nx)|u|^2u\) and a convolution potential, and for wave equations with high powers. The nonlinearity depends on \(x\) or on the growth factor. No anticipation.
8. **Upper bounds for all \(q\ge2\):** Sohinger 2011; Colliander, Kwon and Oh 2012; Berti, Planchon, Tzvetkov and Visciglia (J. Differential Equations 430 (2025)), \(t^{(k-1)/2+\varepsilon}\).

Searches for \(q\ge3\): 20 queries in arXiv (`refs/arxiv_q.out`, 26 different papers), 8 web searches, and the lists in `LIT-GROWTH.md`, which are not restricted to the quintic power. **I found nothing like Theorem 1.** This is not a proof of novelty.

## 7. Fixes

All of them concern the text, none the proof.

1. **Section 5, novelty (necessary).** Say: new, as far as we know, is growth of a norm of order at least \(\frac12\) (here \(\sigma>3\)) from data that are small in the same norm. Cite Carles–Gassot (circle, defocusing) and Christ–Colliander–Tao (line) for \(q\ge3\), \(0<s<\frac12-\frac1q\). The sentence "the credits there apply here as well" is not enough, because for \(q=2\) this range is empty. The paper drafts of the author for \(q=2\) (`paper/p151-version-A.tex`, state of 18:16 UTC) already have the right wording and both citations; one can copy them.
2. **Section 5, \(\mathbb T^2\).** "for all defocusing powers" should be "for all defocusing equations with an analytic nonlinearity \(|u|^{2(d-1)}u+\dots\), \(d\ge2\)". One sentence on their negative evidence for the circle should be added. `GROWTH.md` quotes the remark of Haus and Procesi on the quintic case; for \(q\ge3\) the remark of Guardia, Haus and Procesi on resonances of any order \(k>2\) is the right one.
3. **Section 0.** "The case \(\varphi'(0)\ne0\) stays open": add "as far as I know".
4. **Section 5, heuristic paragraph.** "the four low modes" of a link: there are three (\(\alpha_r,\beta_r,g_r\)); \(g_r\) enters twice. The estimate \(O(\delta^4)\) itself is right as a heuristic: two of the three actions are at most of the size \(\delta^2M_{r-1}^{-\sigma}\), the balance forces the third one to be of this size too, so \(\kappa\lesssim\delta^4M_{r-1}^{-2\sigma}\).
5. **Section 6.** In the audited version the text says that \(\Lambda\cup(-\Lambda)\) was tested for \(q=2,3\) and \(J=1,2\); the script has only \(J=1\) for \(q=3\). The two failed runs were not mentioned. The version of 17:46 corrects both. My section 5.1 covers the missing cases. The row \(q=4\), \(J=40\) can now be added.
6. **Section 5, "I made no separate search for \(q\ge3\)".** Can be replaced by a reference to this audit.

*Optional.* For publication one theorem for all \(q\ge2\) is enough; it contains Theorem 1 of `GROWTH.md`, and its arithmetic part is shorter. The explicit constants of `GROWTH.md` are needed only for the time bound in `GROWTH-2.md`. A free addition to the theorem: the data can also be real-valued. For even data \(u_0\) is real, because all \(a_\ell(0)\) are real; for odd data \(iu_0\) is real, and the equation is invariant under multiplication by \(i\).

## 8. Verdict

**VALID WITH MINOR FIXES** (section 7; fix 1 is necessary for every public text). All six fixes are entered in the current `GROWTH-3.md`.

*Current file.* `GROWTH-3.md` of 18:49 UTC, sha256 `b8656ec70d9fb3c468a6bc7bf339892127087d87be3dc7638ed37a55e4fdc3fe`. I compared it with the audited version by `diff`. Sections 1 to 4 are identical. In section 0 only "As far as I know" was added. I read the new sections 5 to 7 and the new status line; they are correct, except for one small point in section 6. Old: "The conserved quantities (2.6) changed by less than \(10^{-12}\) in the first four runs. I stopped my own run for the last row before its end. The five values of this row are from the program of the auditor (`audit-growth-3/b6_table_section6.out`), which gives the same numbers as my script in the other four rows." The output file of the author (17:47 UTC) does contain the last row, with the same five values and "ALL OK", and my rerun confirms it. New: "The conserved quantities (2.6) changed by less than \(10^{-12}\) in all five runs. The program of the auditor (`audit-growth-3/b6_table_section6.out`) gives the same numbers in all five rows." In section 7, item 5, delete "(values from the program of the auditor)".

*Comparison with the independent reconstruction.* `BLIND-GROWTH-3.md` (sha256 `f55909f036aedb048fa832a9db418a8990bcbf604c144d4b7022a06c8a060177`) proves the same statement: same equation and class of \(\varphi\), all \(q\ge2\), all \(\sigma>3\), (i), (ii) with the time \(C\varepsilon^{-2q}\), odd and even data. Only the remark that the power \(\varepsilon^{-2q}\) is optimal (section 0, two lines) is not part of the statement there. The outline is the same (a chain of links on a fixed background of low modes, a virial argument for the transport). The details are different: links with four different low modes, other data at time 0 (they already have a current), another choice of the frequencies. The threshold \(\sigma>3\) has the same reason there: with \(N\) links the square of the norm grows by a factor of size \(N^{\sigma-3}\). I compared the statements and read the outline; I did not audit that proof.

*The three most serious issues*

1. The novelty sentence is false for \(q\ge3\) as it stands ("positive order"); Carles–Gassot and Christ–Colliander–Tao must be cited.
2. The result does not answer P151, P122 or P152: dimension one, no cubic term, finite growth.
3. The credit for Guardia–Haus–Procesi is too narrow (they also have higher analytic terms), and their negative evidence for the circle, which includes all degrees, is not mentioned.

**Acceptable public sentence.** "Let \(\varphi\) be real analytic near 0 with \(\varphi'(0)=0\) and not constant, for example \(\varphi(y)=\pm y^q\) with an integer \(q\ge2\), and let \(\sigma>3\). For the equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle there is a proof (found by an AI system, audited by other AI agents, not refereed, not checked by a human) that for all \(0<\delta\le1\le K\) some trigonometric polynomial with \(H^\sigma\) norm at most \(\delta\) has a solution whose \(H^\sigma\) norm is at least \(K\) at a later time. This is finite growth from small data in dimension one. It gives no unbounded orbit and no rate, and it says nothing about the cubic equation on \(\mathbb T^2\)." The text around it must name Kuksin 1997 (large data, all powers), Bourgain 1995 (small data, constructed nonlinearity), Guardia–Haus–Procesi 2016 (\(\mathbb T^2\)), and, for \(q\ge3\), the known growth in norms of low order.

**Not acceptable**

- "answers", "solves" or "settles" Bourgain's question on growth of Sobolev norms (P151, P122, P152)
- "unbounded orbit", "infinite growth", "norm explosion", "energy cascade to infinity"
- "the first growth result on the circle", or "growth in norms of positive order is new for every power"
- "true growth", "rate of growth", "powerlike growth", or an explicit time in (i)
- "for all \(\sigma>1\)", or "\(\sigma>3\) is optimal"
- "typical" or "generic" data
- "for every nonlinearity", or any statement that includes a cubic term
- "growth holds if and only if the equation is not integrable" (known here only for \(\varphi'(0)=0\))
- "proved" without the words that the proof is AI-generated and not refereed

## 9. Files in `audit-growth-3/`

`b1_relations.cpp/.out` (C1), (C2); `b2_count.py/.out` number of relations; `b3_lemma12.py/.out` Lemmas 1, 2; `b4_points.cpp/.out` certified integer chains; `b5lib.py`, `b5_formula.py/.out`, `b5_formula_first_run.out`, `b5x_exceptional.py/.out` section 2 and (3.6) in exact arithmetic; `b6_transport.cpp/.out`, `b6_test_input.py`, `b6_transport_test.out`, `b6_table_section6.out` Proposition 5; `b7_pde.c`, `b7_compare.py/.out`, `b7_more.py/.out`, `b7_small.py/.out` Proposition 6; `b8_endtoend.cpp/.out`, `b8_compare.out` section 4; `refs/` downloads and search lists (not for the repository, except `arxiv_q.py`, `arxiv_q.out`).
