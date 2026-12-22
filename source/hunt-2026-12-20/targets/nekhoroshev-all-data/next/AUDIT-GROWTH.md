# AUDIT-GROWTH: hostile audit of `frozen/GROWTH-frozen-1601.md`

Auditor 1 (AI, Grok Build), 22 December 2026. Audited file: sha256 `36dbf29a68e3f97aa6a9c8daccc6c80b71466445b92b1eea2ff0704a7224d9ee` (checked at the start and at the end). My scripts and outputs are in `audit-growth/`. I wrote and ran my own checks before I opened the author's scripts. I did not read AUDIT-GROWTH-2. I read `LIT-GROWTH.md` (literature worker, not an auditor) only after my own literature search; what I took from it is marked.

**FINAL VERDICT (22 Dec 2026, 17:04 UTC): VALID WITH MINOR FIXES.** The first verdict (16:37 UTC) was the same.

- **The proof.** I read sections 0 to 4 three times, line by line, and recomputed every constant and every sign. I found no error and no gap. Independent computations, among them a direct integration of the equation, agree with it.
- **The most serious defect is a false novelty sentence**, not a mathematical one. Section 5 says that nothing "of this kind for a translation invariant semilinear Schrödinger equation on the circle" was found. Bourgain proved a theorem of this form in 1995, for a specially constructed local nonlinearity (section 5.3 below). On a page about Bourgain's problems this omission must not stay.
- **Label.** Related result in dimension one. It answers the recorded question of none of the sheets P151, P122, P152.

---

## 1. Claim as stated

For \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\mathbb T\), \(\varphi\) real analytic near 0, \(\varphi'(0)=0\), \(\varphi''(0)\ne0\) (main example \(\pm|u|^4u\)), and \(\sigma>3\):

- (i) for all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) and \(T>0\) with \(\|u_0\|_{H^\sigma}\le\delta\), \(\|u(T)\|_{H^\sigma}\ge K\);
- (ii) for every \(A>1\) there are \(C,\varepsilon_0\) (depending on \(\varphi,\sigma,A\)) such that for \(0<\varepsilon<\varepsilon_0\) some \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) has \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\) at a time \(T\le C\varepsilon^{-4}\);
- in both parts \(u_0\) can be taken odd, or even.

What is *not* claimed: an unbounded orbit, a growth rate, generic data, \(\sigma\le3\), an explicit time in (i).

The order of the quantifiers is the strong one: the equation and \(\sigma\) are fixed first, then \(\delta,K\) are arbitrary. The theorem is purely qualitative. With the recipe of section 4 and \(A=2\) the chain has about \(10^{8.6}\) steps for \(\sigma=6\), \(10^{18}\) for \(\sigma=4\) and \(10^{155}\) for \(\sigma=3.1\).

## 2. Does it answer the sheet's question?

| Sheet | Recorded question (quoted from `problem.tex`) | Theorem 1 | Answer? |
|---|---|---|---|
| P151 | "Are there solutions in dimension 2 or higher with unbounded growth of \(H^s\)-norm for \(s>1\)?" Short form: "Growth of Sobolev norms for periodic NLS (cubic defocusing NLS on T\(^2\)): are there solutions with unbounded H\(^s\) growth, and what is the true growth?" | dimension **one**, **not** cubic, \(\sigma>3\), growth by every **finite** factor | **No.** Three mismatches: dimension, nonlinearity, finite instead of unbounded. |
| P151, further quotation (PNAS 2002, Section 9, \(d=1,2,3\)) | "Problem. True growth of Sobolev norms for \(s>1\)? Remark: Possible powerlike growth in IVP for 1D nonlinear wave equations of the form […] No such examples are known for NLSs." | an NLS with \(d=1\) of the class of that section, with finite growth | **Not an answer, but progress on this version.** It shows that no bound \(\|u(t)\|_{H^\sigma}\le F(\|u_0\|_{H^\sigma})\) for all \(t\) holds for \(\sigma>3\). "Such examples" means power-like growth in time; Theorem 1 does not give that. |
| P122 | "Is exponential growth of higher Sobolev norms the true behavior?" | no rate; the polynomial upper bounds stay as they are | **No.** At most a remark. |
| P152 | \(\|u(t)\|_{H^s}\ll t^\varepsilon\|u(0)\|_{H^s}\) for \(t\to\infty\), all \(\varepsilon>0\) | says nothing about \(t\to\infty\) | **No effect.** No contradiction to the conjecture. |

I checked the PNAS text: Section 9 treats the periodic problem for \(d=1,2,3\) (with every power for \(d=1,2\)), so the quintic equation on the circle is in the class of that "Problem".

**My label:** *related result in dimension one; partial progress only with respect to the PNAS 2002 wording.* The status of P151, P122 and P152 must not be changed because of it. This agrees with the coordinator's impression, with one restriction: on P151 the words "partial progress" need the addition "dimension one, finite growth; the recorded question (dimension 2 or higher, unbounded) is not touched".

## 3. Step-by-step check

Each item was checked by hand. The computations that are mentioned are described in section 4.

1. **(1.1)–(1.4), chain of identities. OK.** \(a_r+b_r=P_r/(\xi_r(\xi_r-1))\), \(a_rb_r=-P_r(a_r+b_r)\), and (1.3), (1.4) follow. Confirmed symbolically with a free symbol for \(M_{r-1}\), and at 240 random rational points, \(J\le12\).
2. **(1.5). OK.** The third identity is \(\sum_\ell c_\ell=s_0+\sum_r(p_r+p_r'+p_r'')\), because the \(s_r\) cancel (\(+s_r+s_r-2s_r\)).
3. **Lemma 1. OK.** For the largest index \(i\) that occurs, the poles at \(\xi_i=1\) and \(\xi_i=0\) belong to \(\alpha_i\) and \(\beta_i\) only; then \(g_i\) (or \(g_i^2\)) would depend on earlier variables. Ranks confirmed exactly: \(3J+1\) for both families, \(J\le12\).
4. **Lemma 2. OK.** The total variation of a path from \(s_0=0\) to \(s_{J+1}=0\) is at least \(2\max|s_r|\). Exhaustive search over all integer vectors with \(\sum|c_\ell|\le6\): \(J=1\): 3652 vectors, 2 solutions; \(J=2\): 75516 vectors, 4 solutions; exactly \(\pm e^{(r)}\).
5. **Lemma 3. OK.** I redid the reduction: with \(q=p^2\), \(q'=p'^2\) the coefficients of \(a\), \(b\) are \(2p(L-p'P-pg)\) and \(2p'(L-pP-p'g)\). The four cases are complete; \(P-g=M_{i-1}-2g_i\not\equiv0\); in the last case \((p'',q'')\ne(0,0)\) and \(q''=p''^2\) give \(p''\ne0\). Step 2 is correct, also for real (not only integer) coefficients.
6. **Lemma 4. OK**, including the points of attack named in the task:
   - *Double and triple entries* are covered by the multiplicity vectors. (C1) needs \(\sum c_\ell=3-2=1\), which holds also when an entry occurs on both sides.
   - *The sixth entry 0* is impossible: by Lemma 3 the sixth entry is \(\pm df_{\ell_*}\), and \(f_{\ell_*}\ne0\) because \(2f_\ell\) is on the list.
   - *Independence of \(d\).* The list contains only functions of the \(f_\ell\). A relation is homogeneous, so \(d\) cancels. No circularity.
   - *\(\Lambda\cup(-\Lambda)\).* \(v^\pm=\frac12(c\pm e)\) are integer vectors that satisfy the linear system (1.6), and \(\sum|v^+|+\sum|v^-|\le6\), so at most one of them is not zero. Hence no relation mixes the two signs. The label and the sign of an element of \(\Lambda_*\) are unique because the \(\pm f_\ell\) are pairwise different.
7. **Lemma 5. OK.** At the base point \(g_r=0\), \(\xi_r=1+RM_{r-1}\) all inequalities of (1.9) with \(r,j\ge1\) are strict and \(M_0\equiv1\), so (1.9) holds in a neighbourhood. A non-zero polynomial has a zero set without interior, so there are admissible rational points in it. The base point itself is degenerate (all \(g_r\) equal), so the perturbation is needed. I produced explicit admissible rational points that satisfy (1.9), for \(J=5,6,8,10\).
8. **(2.1), (2.2), invariance of the finite-dimensional spaces. OK.** The parity argument uses \(\epsilon^5=\epsilon\).
9. **(2.3), combinatorial factors. OK**, for \(\nu=1\) and \(\nu=2\). Trivial relations: \(12\), \(3\), \(6\), \(1\) for the types \(\{n,m,m'\}\), \(\{n,m,m\}\), \(\{n,n,m\}\), \(\{n,n,n\}\), which gives \(\omega\). Non-trivial: \(6,6,6,12\). For \(\nu=2\) and \(n\in\Lambda\) only \(\theta=1\) contributes, and \(p_1,p_2\) are sums over \(\Lambda_*\). Confirmed in exact Gaussian-integer arithmetic, 14 points, no mismatch.
10. **Prop. 6, step 1. OK.** \(\frac d{dt}|z_j|^2=Y_j-Y_{j+1}\), \(\frac d{dt}|D_r|^2=2Y_r\) (from the factor 12). So \(p_1=\nu\big(\eta^2+\sum_r[2(1-T_r)+1+2T_r]\big)=\nu(3J+\eta^2)\) is exactly constant.
11. **(2.7). OK.** I derived \(\dot\Gamma_r\) again and get the same two terms; the bracket is \(12\,h(T_r)h'(T_r)\). The bound is \((216J+6+72\eta^2)(1+\eta^2)\le218J\) for \(J\ge5\) (in fact for \(J\ge4\)). My integration gives \(\max_t|\dot\Gamma_r|\le214.8\,J\eta^2\) (\(J=40\), \(\nu=2\)), so the constant 218 is nearly sharp and correct.
12. **(2.8)–(2.11), signs. OK.** \([\mathsf S,\mathsf X]=\mathsf S\), \([\mathsf S^*,\mathsf X]=-\mathsf S^*\), \(i[\mathsf K,\mathsf X]=\mathsf V\), \(i[\mathsf K,\mathsf V]=72[\mathsf S,\mathsf S^*]\), \(\mathsf V^2+\mathsf K^2=72(\mathsf S\mathsf S^*+\mathsf S^*\mathsf S)\ge72\), and (2.11) with \(\mathsf N=i[\mathsf E,\mathsf V]+\dot{\mathsf V}\). The lower bound 72 holds also at the ends \(j=0\) and \(j=J\).
13. **Terms (a)–(d). OK.** Recomputed: (a) \(10388.9+62836.3=73225.2\le73300\), and \(73300/80=916.25\le917\). (b) \(144\cdot2.01=289.44\le290\), \(290/5=58\). (c) \(12.01\,e/80=0.40808\le0.4081\); the value at \(J=5\) is \(0.2657<0.27\). (d) \(864.96+2616=3480.96\le3481\). Sum \(8854/1600=5.534\le5.6\). So \(\mathcal X''\ge66.1\,\eta^2\ge64\eta^2\) and \(\mathcal X(t_*)\ge32\eta^2t_*^2=J^2\eta^2/200\).
14. **The light-cone estimate for \(z_J\). OK.** \(\mathsf U\) is diagonal and unitary, so \(\tilde{\mathsf K}\) is still tridiagonal with zero diagonal, and the first \(J\) Picard terms (\(n=0,\dots,J-1\)) have no component \(J\).
15. **Role of \(\eta\le1/(40J)\) and \(J\ge5\). OK.** \(J\eta\) small is needed twice: the change of the actions of the low modes detunes the resonances (\(\|\mathsf E\|\), \(\|\dot{\mathsf K}\|\sim J\eta^2\)) over a time \(\sim J\), and \(\|\mathsf X\|=J\). At \(t=0\) there is no detuning because \(|B_r|=|C_r|=|D_r|\). This is the point where the choice of equal low amplitudes matters.
16. **2.3, sign of \(\mu\). OK.** \(\mathcal R(\bar a)=\overline{\mathcal R(a)}\); the initial values are real.
17. **Section 3, reductions and local theory. OK.** The gauge \(e^{i\varphi(0)t}\) removes \(\varphi(0)\). Persistence of smoothness with truncated weights: \(\sum_j|\varphi_j|(2j+1)^{\sigma+1}\|U\|_1^{2j}<\infty\) on the ball used, so Gronwall is uniform in \(W\).
18. **Prop. 7. OK, and the constants are uniform as claimed.** They use only \(\|\cdot\|_1\), \(|k^2\Omega|\ge1\) for \(\Omega\in\mathbb Z\setminus\{0\}\), and \(\sup\|a\|_1\), \(\tau_*\), \(\varphi\). The support of \(a\), \(d\) and \(k\) do not enter. The integration by parts is legitimate: \(V\in C^1\) with values in \(\ell^1\), and the quintic sum converges absolutely in \(\ell^1\), so the boundary terms and the derivative terms can be summed with a uniform bound. The error is \(C\varrho^5\) from \(\mathcal N\) and \(C\varrho^3\) from \(\mathcal W\) (degree 7 and higher). The bootstrap closes: \(\|V\|_1\le A_0\varrho<2A_0\varrho\). No term of degree 3 exists, because \(\varphi'(0)=0\). The order \(\varrho^3\) is the true one when \(\varphi\) has a term of degree 7 (section 4).
19. **Section 4, order of the choices. OK.** \(\sigma,A\to N\to R\to J,\eta\to\) rational point, \(d\to a,\tau_*\to\varrho_0,C\to C',\varrho_1\to\) then \(k\) and \(\varrho\). Nothing chosen earlier depends on something later. \(J=400NR^2\ge400\), so \(J\ge5\).
20. **(4.1). OK.** \(3J(2/R)^{2\sigma}/\eta^2=4800\,J^3\,4^\sigma R^{-2\sigma}=4800(400N)^3\,4^\sigma R^{6-2\sigma}\to0\) as \(R\to\infty\) exactly when \(\sigma>3\).
21. **(4.2). OK.** Jensen for \(y\mapsto y^\sigma\) (\(\sigma\ge1\)), then \(M_j^2\ge1+j/(2R^2)\) and (2.4): \(1+\frac J{400R^2}=1+N\).
22. **Norms at \(0\) and \(T\), (4.3), (4.4). OK.** The low modes are included at time 0 (they are at most \(\eta^2(kd)^{2\sigma}\varrho^2\) by (4.1)) and are dropped at time \(T\), which is allowed for a lower bound. The factor is \(2^{-\sigma-2}(1+N)^\sigma\ge A^2\).
23. **(ii) with \(k=1\). OK.** Chain, \(d\), \(\tau_*\), \(\varrho_1\) are fixed once for \((\varphi,\sigma,A)\), so \(C=\tau_*(\nu2^{\sigma+1})^2d^{4\sigma}\eta^4\) and \(\varepsilon_0\) do not depend on \(\varepsilon\).
24. **(i) with \(k\to\infty\). OK.** \(A=K/\delta\), \(\varrho\sim\delta(kd)^{-\sigma}/\eta\to0\), and \(\varrho_1\) does not depend on \(k\). The role of \(k\) is only to make the \(\ell^1\) norm small while the \(H^\sigma\) norm is \(\delta\).
25. **Odd and even data, Dirichlet and Neumann. OK.**
26. **Optimality of \(\varepsilon^{-4}\) in (ii). OK** (Duhamel in \(H^\sigma\), after removing \(\varphi(0)\)).
27. **Consistency with known facts. OK.** The conservation laws are respected: the high modes gain energy and the low modes pay for it (\(|D_r|^2\) grows, \(|B_r|^2,|C_r|^2\) decrease, and \(\alpha_r^2+\beta_r^2-2g_r^2=M_r^2-M_{r-1}^2\)). There is no conflict with the polynomial upper bounds, with the integrable cubic case, or with stability results for generic small data: here the data are special and resonant.
28. **Conflict with the "negative evidence" in the literature? No.** Guardia, Haus and Procesi argue that a set of many resonances of order \(k>2\) with amplitudes of the same size gives "a small perturbation of an action preserving system", so there is no full transfer. I tested this on the four modes \(\{3,-3,-3\}\leftrightarrow\{-5,1,1\}\) (`a8_fourmodes.py`):
    - If the two groups have the shares \(K\) and \(1-K\) of the mass (the family of Grébert and Thomann), an orbit through \(K=\frac12\) stays in \(0.208<K<0.792\) (exact, from the reduced Hamiltonian \(2x+\frac89x^{3/2}\cos\theta\), \(x=K(1-K)\)), and an orbit that starts at \(K=0.01\) stays below \(0.012\). So the \(H^\sigma\) norm grows less than by a factor 2, for every \(\sigma\). The obstruction is real.
    - If \(-3\) and \(1\) carry the amplitude 1 and only \(3\) carries a small \(\eta\), then the share of \(\eta^2\) that arrives at \(-5\) is \(0.94\), \(0.9993\), \(1.0000\) for \(\eta=0.3,\ 0.1,\ 0.03\). The transfer is complete.

    The claim uses the second situation. Only a small amplitude \(\eta\ll1/J\) moves, the actions of the background change by at most \(2\eta^2\), and in \(H^\sigma\), \(\sigma>3\), the background does not count. The price is \(\sigma>3\). The author's own run shows that the transport is much weaker already for \(\eta=1/J\).

**Statements in the text that are wrong or not proved (all outside the proof of Theorem 1).**

- **(E1)** Section 5, first bullet: "So a condition like \(\varphi''(0)\ne0\) is necessary." This does not follow. The cubic equation is excluded by \(\varphi'(0)=0\) already. That it is integrable shows only that *some* condition is needed. The last item of "Open" says rather the opposite.
- **(E2)** Section 5, "the same chain works in principle" (degree 8 and higher) is plausible (Lemma 3 holds for any number of entries, and by Lemma 2 a relation with \(\sum|c_\ell|\le8\) is \(\pm e^{(r)}\) plus common entries), but it is not proved. It must stay a remark and say so.
- **(E3)** Section 5, "New, as far as I know": the searches "gave no result of this kind for a translation invariant semilinear Schrödinger equation on the circle". **False as a statement about the literature.** Bourgain 1995, Corollary 2, is a result of exactly this form for a translation invariant semilinear Schrödinger equation on the circle, with a constructed nonlinearity (section 5.3 below).
- **(E4)** Section 5, fourth item: exchange "between four modes, which changes the \(H^\sigma\) norm by a bounded factor" is cited also for Haus–Thomann (2013). That paper has arbitrarily many groups of four modes, and it says: "In our example, for all \(s\ge0\), \(\|u\|_{H^s}\) is almost preserved during the time."

## 4. Computations rerun

All runs on one core. Own code, independent of the author's.

| File | What | Result |
|---|---|---|
| `a1_identities.py` | (1.2)–(1.5), Lemmas 1, 2, 3 (symbolic reduction), 5; exact | all correct |
| `a2_relations.cpp` | **all** (triple, pair) from \(\Lambda_*\) at 3 random points mod \(2^{61}-1\), \(J=1,\dots,6\), \(\Lambda\) and \(\Lambda\cup-\Lambda\), up to \(2.8\cdot10^7\) tuples each | only the trivial relations and \(5J\) (\(10J\)) chain relations; (C1) and (C2) without exception |
| `a2_pt.cpp`, `a3_points_formula.py` | explicit rational points near the base point of Lemma 5 with (1.9), \(J=5,6,8,10\) (\(d\) has 33 to 80 digits); (2.3) in exact Gaussian integers, \(J=1,2,3\), \(\nu=1,2\), \(\epsilon=\pm1\) | (1.9) exact; (2.3): 0 mismatches, nothing outside \(\Lambda_*\); two of my hand-picked points are exceptional |
| `a3b_exceptional.py` | why these two points fail | they lie on zero sets of polynomials of the list; after a perturbation of size \(10^{-3}\) (C1), (C2) and (1.9) hold |
| `a4_prop6.py` | Prop. 6 with DOP853, \(J=5,6,8,12,20,40\), \(\nu=1,2\), \(\eta=1/(40J)\); and the **raw** system from the list of all relations (\(J=5\): 51861 and 429180 ordered relations), without (2.3) | table below; raw system \(=\) (2.3) up to \(3\cdot10^{-12}\) |
| `a5_chains.cpp` | small closed integer chains | e.g. \((56;-4,-24,26;66)(66;-12,-38,27;79)(79;-5,-33,37;93)\), written \((M_{r-1};g,\alpha,\beta;M_r)\) |
| `a6_pde.c`, `a6_compare.py` | **direct test of the PDE** against the resonant system | tables below |
| `a7_endtoend.py` | **section 4 with exactly the prescribed parameters** \(N,R,J=400NR^2,\eta=1/(40J)\), \(A=2\): \(\sigma=40,20,15\), \(J=12800,\,28800,\,51200\) (floating point, resonant system) | (1.9), (4.1), (2.4), (4.2) hold; \(\mathcal X/(32\eta^2t^2)\ge3.29\); the sum in (2.4) is 25 times the proved bound. (The point is the base point of Lemma 5, moved by a relative amount \(10^{-6}\); (C1), (C2) are not tested there.) |
| `a8_fourmodes.py` | one resonance of four modes, equal and unequal data | item 28 |

| Quantity in Prop. 6 | computed (all \(J,\nu\)) | proved |
|---|---|---|
| \(\min\mathcal X''/\eta^2\) | 72.000 | \(\ge64\) |
| \(\max\lvert\dot\Gamma_r\rvert/(J\eta^2)\) | 214.80 | \(\le218\) |
| \(\max\|\mathsf Kz\|^2/\eta^2\) | 36.000 | \(\le36.58\) |
| \(\max145J\lvert z_J\rvert^2/\eta^2\) | \(2.7\cdot10^{-6}\) | \(\le0.3\) |
| \(\min\mathcal X/(32\eta^2t^2)\) | 1.125 | \(\ge1\) |
| \(\mathcal X(t_*)/(J^2\eta^2/200)\) | 1.18 to 2.34 | \(\ge1\) |
| \(\sum j\lvert z_j\rvert^2/(J\eta^2/200)\) | 5.5 to 20.7 | \(\ge1\) |

**Direct PDE test, quintic equation** (split step of order 2 and 4 and exponential RK4; times up to \(T=4500\)). "Error" is \(\max_{t,n}\big||u_n|/\varrho-|a_n|\big|\) over the chain modes; \(\eta=0.1\) or \(0.3\) (larger than \(1/(40J)\), so this tests section 3 and (2.3), not the constants of Prop. 6).

| Case | \(\varrho\) | Error | Growth of the norm, PDE (predicted) |
|---|---|---|---|
| \(J=1\) | 0.3 / 0.2 / 0.15 / 0.1 | 0.0259 / 0.0054 / 0.0017 / 0.0003 | \(H^6\): 2.60 (2.60) at \(\varrho=0.1\) |
| \(J=1\), focusing | 0.15 | 0.0016 | |
| \(J=1\), dilation \(k=1,2,3,4\) | 0.2 | 0.0054 / 0.0013 / 0.0006 / 0.0003 | the error is not only bounded in \(k\), it decreases like \(k^{-2}\) |
| \(J=1\), **even** data; **odd** data | 0.2 / 0.15 | 0.0056 / 0.0018 (both) | \(H^6\): 2.38 (2.36) |
| \(J=2\) | 0.15 | 0.0004 | \(H^6\): 5.99 (5.99); \(H^{10}\): 100.7 (100.6) |
| \(J=3\) | 0.2 / 0.15 / 0.1 | 0.0389 / 0.0187 / 0.0042 | \(H^6\): 7.9 / 10.8 / 11.6 (11.7); \(H^{10}\): 105 / 133 / 143 (145) |

So the quintic equation itself moves the small amplitude along a chain of three resonances, with the predicted size and at the predicted time, and the error goes to 0 as \(\varrho\to0\) (order about \(\varrho^4\) relative to \(\varrho\), as expected for the pure quintic equation, where \(\mathcal W=0\)).

**Direct PDE test with a term of degree 7**, \(iu_t+u_{xx}=(|u|^4+|u|^6)u\), \(J=1\) (this tests the part \(\mathcal W\) of Prop. 7, where the claimed error is \(C\varrho^3\), that is \(C\varrho^2\) in the normalisation of the table):

| \(\varrho\) | 0.1 | 0.07 | 0.05 |
|---|---|---|---|
| Error | 0.0720 | 0.0367 | 0.0189 |
| Error\(/\varrho^2\) | 7.2 | 7.5 | 7.6 |

The order is the claimed one, and it is sharp. The constant is large, so for general \(\varphi\) the smallness of \(\varrho\) matters; the proof provides it (\(\varrho_1\) is chosen last).

*Author's scripts.* I ran copies of `growth_closure.py`, `growth_formula.py`, `growth_ode.py`: the output is identical, line by line, with the `.out` files (`audit-growth/author_rerun/`). The numbers in section 7 of the claim (212 points; \(10^{-14}\); 1.12; 5 to 23; 66 at \(t=J/12\)) are correct.

## 5. Literature check

**5.1 Is Theorem 1 contained in an existing theorem? I found none.** Searched on 22 December 2026: arXiv API (four batches of queries, titles and abstracts); Semantic Scholar lists of the papers that cite Haus–Procesi 2015 (58), Haus–Procesi KAM (41), Haus–Thomann (17), Grébert–Thomann (62), Maspero–Murgante (15), Giuliani (2), Guardia–Haus–Procesi (this list is incomplete there, 4 papers; the literature worker read 70 titles in OpenAlex); zbMATH (33 titles on growth of Sobolev norms for Schrödinger equations, 19 on energy cascade and transfer); web searches. The literature worker searched other databases independently (OpenAlex, OpenCitations, Hexagon) with the same result. Not searched: MathSciNet, Google Scholar.

**5.2 Is it trivial? No.**

- *Symmetries give nothing.* A dilation multiplies the homogeneous norm at both times by the same factor.
- *One resonance is not enough for fixed \(\sigma\).* In a relation of degree six the largest frequency on one side is at most \(\sqrt3\) times the largest on the other side (equal sums of three squares), so one resonance raises the \(H^\sigma\) norm at most by the factor \((1+3^{\sigma+1})^{1/2}\) (in the resonant system the action that arrives on one side was lost by each mode of the other side). So for fixed \(\sigma\) and large \(A\) many resonances have to work one after the other.
- *Experts saw the difficulty.* Guardia, Haus, Procesi (Adv. Math. 301 (2016), arXiv:1503.02468, Introduction), on unions of resonances of order \(k>2\): "While clearly this does not in any way constitute a proof, it gives some interesting negative evidence about the possibility of extending these results to the NLS on the circle." Haus, Procesi (KAM for beating solutions, arXiv:1609.01684, Introduction): "Unfortunately the approach proposed in this papers fails for equations on the circle such as (1.1), see Appendix C of [17] for a discussion of the problem. The main point is that even if it is still true that unstable solutions exist one is not able to prove full energy transfer."

The claim quotes only the hopeful remark of Haus and Procesi. It must also quote the negative ones and say why they do not apply (item 28). A referee from this field will ask for it.

**5.3 The precedent that the claim misses: Bourgain 1995.**

J. Bourgain, *Aspects of long time behaviour of solutions of nonlinear Hamiltonian evolution equations*, Geom. Funct. Anal. 5 (1995), 105–140. I read pp. 131–133 in a scan of the journal and Proposition 3 in the preprint IHES/M/94/18.

> COROLLARY 2. There is a Hamiltonian NLS \(-iu_t=-u_{xx}+\Gamma(u)\) with \(\Gamma(u)\) smooth and local, such that for all exponents \(s>0\) and all \(\delta>0\), the set \(\{U(t)\phi\mid\|\phi\|_{H^s}<\delta,\ t>0\}\) is unbounded in \(H^{s_0}\), for some fixed exponent \(s_0\).

The same statement is Proposition 3 (2) of the paper and Proposition 4.5 of his ICM 1994 lecture (Proc. ICM Zürich, p. 40; checked). The data are \(\delta_j\cos x\), \(\delta_j\to0\). The nonlinearity is (42): \(\Gamma(u)=\sum_j\varepsilon_jK_j^{-2}\cos(K_j\,\mathrm{Re}\,u)\,\chi_j(\mathrm{Re}\,u)\), with cut-offs \(\chi_j\) that vanish near 0.

- *What is the same:* the circle, the ordinary Laplacian, no dependence on \(x\) or \(t\), one fixed equation, arbitrarily small smooth data, arbitrarily large \(H^{s_0}\) norm. So the form of the statement of Theorem 1 (i) has been known since 1995.
- *What is different:* \(\Gamma\) is built for the purpose. It is a function of \(\mathrm{Re}\,u\), so it is not gauge invariant; it is smooth but not analytic; \(s_0\) is one fixed number. Theorem 1 treats every analytic \(\varphi(|u|^2)u\) with \(\varphi'(0)=0\ne\varphi''(0)\), in particular \(\pm|u|^4u\), and every \(\sigma>3\).
- Colliander et al. (Invent. Math. 2010, Introduction) mention these constructions and say that they "involve somewhat artificial choices of nonlinearities".

**5.4 Other results that should be cited.**

| Result | Statement | Difference | How read |
|---|---|---|---|
| S. Kuksin, Geom. Funct. Anal. 7 (1997), 338–363 | defocusing equation with small dispersion on the \(n\)-cube, \(n=1,2,3\), Dirichlet conditions: Sobolev norms with \(m>2\) become at least a negative power of the dispersion | for a fixed equation this is **large** data, whose size depends on the growth wanted | abstract |
| P. Gérard, S. Grellier, Anal. PDE 5 (2012), 1139–1155, Corollary 1 | half-wave equation \(iu_t-\lvert D\rvert u=\lvert u\rvert^2u\) on the circle: data \(\to0\) in every \(H^r\), \(\|u^n(t^{(n)})\|_{H^s}\simeq\|u_0^n\|_{H^s}\big(\log\frac1{\|u_0^n\|_{H^s}}\big)^{2s-1}\), \(s>1\) | other equation, not dispersive; it is the analogue of part (ii) | that page |
| J. Bourgain, IMRN 1996, 277–304 | wave equation with a natural cubic nonlinearity and a constructed Laplacian; diverging norms | wave equation | only as described by Colliander et al. |
| F. Giuliani, DCDS 41 (2021), 5057–5085, Theorems 2.1–2.3 (cited in the claim) | \(u_{tt}-\Delta u+V_p*u+u^p=0\) and \(iu_t-\Delta u+V_N*u+\cos(Nx)\lvert u\rvert^2u=0\) on the circle | the **equation** (\(p\) or \(N\), and the potential) is chosen after \(\delta,K\); the claim should say this, and that the first one is a wave equation | arXiv version |
| A. Maspero, F. Murgante, ARMA 250 (2026), no. 1, paper 3 (cited) | quasilinear fractional equation on the circle, from \(\delta\) to \(K\), positive commutator | quasilinear | arXiv version |
| B. Langella, A. Maspero, F. Murgante, S. Terracina, arXiv:2604.08343 (unrefereed) | water waves with constant vorticity, one-dimensional surface, from \(\delta\) to \(K\), positive commutator | quasilinear | arXiv version |
| H. Takaoka, DCDS 40 (2020), 6351–6378 | quintic equation on a long circle, exchange between four groups of frequencies, \(1<s<3/2\) | bounded change | arXiv version |
| B. Grébert, L. Thomann (2012) (cited) | quintic equation on the circle, exchange between four modes | bounded factor, see item 28 | arXiv version |
| V. Sohinger, Differential Integral Equations 24 (2011), 653–718 | upper bounds on the circle for all powers | upper bound | abstract |

From `LIT-GROWTH.md`, not checked by me: Guardia–Hani–Haus–Maspero–Procesi, JEMS 25 (2023) (growth near one-dimensional finite gap tori in \(\mathbb T^2\); a precedent for "small amplitude on a background"), Nguyen 2019, Duca–Nersesyan 2025, and slides of M. Procesi (2015) that list the non-cubic equation on the circle as an open problem with "only negative results". These support my conclusion that Theorem 1 was not known.

A recent paper on \(\mathbb T^2\) (Cacchiò, Giuliani, Iandoli, Scandone, arXiv:2609.37593, Remark 1.2) says that in dimension one, for quasilinear equations, "whether unstable solutions exist remains an open problem". It lists no result for the semilinear non-cubic equation on the circle.

**5.5 Novelty, in words that I would sign.** "We know of no earlier proof of growth by an arbitrary factor from small data for an equation \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle. For a specially constructed local nonlinearity, which is not gauge invariant, unbounded growth from arbitrarily small data on the circle was proved by Bourgain in 1995."

## 6. Verdict

**VALID WITH MINOR FIXES.** The proof of Theorem 1 is complete and correct as written. None of the fixes touches it.

Fixes that must be made before anything is made public:

1. **Novelty (E3).** Correct the sentence in section 5 and cite Bourgain 1995 (Proposition 3, Corollary 2) and ICM 1994 (Proposition 4.5). Say what is different.
2. **(E1)** Delete or reword "So a condition like \(\varphi''(0)\ne0\) is necessary".
3. **(E4)** Correct the description of Haus–Thomann.
4. Quote the negative remarks of Guardia–Haus–Procesi and Haus–Procesi (KAM), and explain in two sentences why the proof is not covered by them.
5. State that in Giuliani's theorems the equation depends on \(\delta,K\), and that they include wave equations. Add Kuksin 1997 (large data, also in dimension one), Gérard–Grellier 2012, Bourgain 1996, Langella et al. 2026, Takaoka 2020.
6. Title, abstract and every public sentence: \(\sigma>3\), finite growth, special data.
7. **(E2)** Mark the remark on \(\varphi'(0)=\varphi''(0)=0\) as not proved.
8. Bibliography: Maspero–Murgante is Arch. Ration. Mech. Anal. 250 (2026), no. 1, paper 3; Colliander–Kwon–Oh is J. Anal. Math. 118 (2012), 55–82.

## 7. Public sentence that I would accept on a problem sheet

> For the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\) on the circle and every \(\sigma>3\): for all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) and a time \(T\) with \(\|u(T)\|_{H^\sigma}\ge K\) (AI-written proof, checked by independent AI audits, not refereed). This is growth by any finite factor for special data in dimension one. It gives no unbounded orbit and no growth rate, and it does not concern the cubic equation on \(\mathbb T^2\); the question of this sheet stays open. For a specially constructed smooth local nonlinearity on the circle, Bourgain proved unbounded growth from arbitrarily small data in 1995 (Geom. Funct. Anal. 5, 105–140, Corollary 2).

"Checked by independent AI audits" may be used only if the second audit also ends without a gap.

## 8. Sentences that must not be used

- "solves / answers Bourgain's problem on the growth of Sobolev norms", also "in dimension one";
- "first growth result for a nonlinear Schrödinger equation on the circle", "first in dimension one" (false: Bourgain 1995; for large data also Kuksin 1997);
- "no result of this kind was known for a translation invariant semilinear Schrödinger equation on the circle" (false, same reason);
- "unbounded orbits on the circle", "the norm tends to infinity", "infinite cascade";
- "power-like growth", "true growth rate", "growth in time \(t^c\)" (the time \(C\varepsilon^{-4}\) belongs to a *fixed* factor \(A\), and \(C\) depends on \(A\));
- "the full analogue of the theorem of Colliander, Keel, Staffilani, Takaoka and Tao" or "for all \(s>1\)" (the range \(1<\sigma\le3\) is open here);
- "typical / generic data", "wave turbulence is proved";
- "verified theorem", "refereed", "confirmed by experts";
- "disproves the negative evidence of Guardia, Haus and Procesi" (their heuristic concerns another regime and is correct there);
- "the condition \(\varphi''(0)\ne0\) is necessary";
- "for every nonlinearity" or "for nonlinearities with a cubic term".
