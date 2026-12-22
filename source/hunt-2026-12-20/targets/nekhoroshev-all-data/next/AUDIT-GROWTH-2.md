# Hostile audit no. 2 of `GROWTH-frozen-1601.md`

Auditor: independent AI worker (Grok Build), 22 December 2026, started 16:02 UTC. I did not read `AUDIT-GROWTH.md`, `LIT-GROWTH.md`, `BLIND-GROWTH.md` or the folders that belong to them. The author's scripts were read and rerun only after my own checks were finished.
Object: `frozen/GROWTH-frozen-1601.md`, sha256 `36dbf29a68e3f97aa6a9c8daccc6c80b71466445b92b1eea2ff0704a7224d9ee` (checked). Line and formula numbers refer to this file.
My scripts and outputs: `audit-growth-2/`.

**VERDICT: VALID WITH MINOR FIXES.** (First verdict 16:52 UTC; final version 17:25 UTC.)

- *Proof.* The proof of Theorem 1 is complete and correct. I found no gap and no wrong constant. My own derivation, exact computations and a direct test with the partial differential equation agree with it.
- *Most serious point: the sentence on novelty is false as it stands.* Growth by any factor for nonlinear Schrödinger equations on the circle was proved by Bourgain himself in 1995 (from arbitrarily small data, for a specially constructed local nonlinearity) and by Kuksin in 1997 (for this quintic equation, from large data). The claim mentions neither. New, as far as I can find: small data for the quintic equation itself.
- *Second point:* two papers that the claim cites or should cite contain negative remarks about exactly this problem on the circle. They have to be quoted and explained.
- *Third point:* the theorem gives finite growth in dimension one. It does not answer the question of P151, P122 or P152.

The mandatory fixes are in section 6. They concern the text around the proof, not the proof.

## 1. Claim as stated

Equation: \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\mathbb T=\mathbb R/2\pi\mathbb Z\), \(\varphi\) real-valued and real analytic near 0, \(\varphi'(0)=0\), \(\varphi''(0)\ne0\); main example \(\varphi(y)=\pm y^2\) (quintic).

> **Theorem 1.** Let \(\sigma>3\).
> (i) For all \(0<\delta\le1\le K\) there are a trigonometric polynomial \(u_0\) and a time \(T>0\) such that the solution \(u\) of (NLS) with \(u(0)=u_0\) exists on \([0,T]\) and \(\|u_0\|_{H^\sigma}\le\delta\), \(\|u(T)\|_{H^\sigma}\ge K\).
> (ii) For every \(A>1\) there are \(C,\varepsilon_0>0\), depending only on \(\varphi,\sigma,A\), such that for every \(0<\varepsilon<\varepsilon_0\) there are a trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\varepsilon\) and a time \(0<T\le C\varepsilon^{-4}\) such that the solution exists on \([0,T]\) and \(\|u(T)\|_{H^\sigma}\ge A\varepsilon\).
> In (i) and (ii) one can choose \(u_0\) odd, and one can also choose \(u_0\) even.

What it means in words. The data have \(3J\) low modes of size \(\varrho\) and one mode of size \(\varrho\eta\), \(\eta=1/(40J)\), at a higher frequency \(k d\). The small mode moves up along a chain of \(J\) six-wave resonances to frequencies of size at least about \((1+N)^{1/2}kd\). The low modes are so low that they do not matter in \(H^\sigma\), \(\sigma>3\).

What it does not contain: an unbounded orbit; a statement for one datum and all times; a rate; an explicit \(T\) in (i); the cubic equation; dimension two; \(1<\sigma\le3\). The author says all this himself (section 5 of the claim).

## 2. Does it answer the sheet's question?

| Sheet | Question on the sheet (quoted) | Theorem 1 | Answered? |
| --- | --- | --- | --- |
| P151, "Unbounded H^s orbits / true growth for cubic NLS on T^2" | "Are there solutions in dimension 2 or higher with unbounded growth of \(H^s\)-norm for \(s>1\)?" (Guardia–Kaloshin's wording) | dimension 1, quintic; "\(\lVert u_0\rVert_{H^\sigma}\le\delta\), \(\lVert u(T)\rVert_{H^\sigma}\ge K\)" with \(u_0\) depending on \(K\) | No. Other dimension, other equation, finite growth instead of unbounded growth. |
| P151, second quotation (PNAS 99 (2002), section 9; "defocusing IVP with periodic bc" \(iu_t+\Delta u-u\lvert u\rvert^{p-2}=0\), \(d=1,2,3\), for \(d=1,2\) "\(p\) arbitrary") | "Problem. True growth of Sobolev norms for \(s>1\)? Remark: Possible powerlike growth in IVP for 1D nonlinear wave equations of the form [\(y_{tt}+B^2y+y^3=0\)] [...]. No such examples are known for NLSs." | as above; the defocusing quintic equation on the circle is the case \(d=1\), \(p=6\) | No, but this is the closest contact. For this case and \(\sigma>3\) the theorem shows that \(\sup_t\lVert u(t)\rVert_{H^\sigma}\) cannot be bounded by an increasing function of \(\lVert u_0\rVert_{H^\sigma}\), not even for small data. It gives no growth in time of one solution, so no "powerlike growth" and no "true growth". |
| P122, "Exponential H^s growth bound: true behaviour?" | "A natural problem is whether this is the 'true' behavior or only a crude estimate" (the bound \(\lVert u(t)\rVert_{H^s}<C^{\lvert t\rvert}\)) | as above | No. Nothing about rates. |
| P152, "Subpolynomial growth conjecture" | "\(\lVert u(t)\rVert_{H^s}\ll t^\varepsilon\lVert u(0)\rVert_{H^s}\) for \(t\to\infty\), for all \(\varepsilon>0\)" | as above | No. Finite growth is consistent with the conjecture. |

## 3. Step-by-step check

### 3.0 Own derivation (made before the details of sections 2 and 4 were read)

1. The resonant Hamiltonian is \(H=\frac13\sum a_{n_1}a_{n_2}a_{n_3}\bar a_{n_1'}\bar a_{n_2'}\bar a_{n_3'}\) over all relations. If (C1) and (C2) hold, then with \(I_n=|a_n|^2\), \(p_k=\sum I_n^k\)
\[
H=2p_1^3-3p_1p_2+\tfrac43p_3+12\sum_r\mathrm{Re}(\Gamma_rz_{r-1}\bar z_r),\qquad\Gamma_r=B_rC_r\bar D_r^2 .
\]
Differentiation gives \(\omega=6p_1^2-3p_2-6p_1I_n+4I_n^2\) and the coefficients 6, 6, 6, 12 of (2.3).
2. Each hop \(r-1\to r\) takes one unit from \(B_r\) and \(C_r\) and gives two units to \(D_r\); so \(|B_r|^2=|C_r|^2=1-T_r\), \(|D_r|^2=1+2T_r\) with \(T_r=\sum_{j\ge r}|z_j|^2\le\eta^2\). The background is frozen up to \(O(\eta^2)\).
3. With a frozen background the small amplitudes satisfy \(i\dot z_j=6(z_{j-1}+z_{j+1})\) on the half-line. By images \(z_j(t)=\eta(-i)^j\,\frac{2(j+1)J_{j+1}(12t)}{12t}\) (Bessel functions). So the mean of \(j\) grows like \(\frac{32}\pi t\) and the mean of \(j^2\) like \(108t^2\). Transport over a distance proportional to \(J\) in a time proportional to \(J\) is therefore the expected behaviour, and the bounds of Proposition 6 (\(\langle j^2\rangle\ge32t^2\)) are far from sharp, not suspiciously good.
4. The phases of \(\Gamma_r\) drift with the speed \(36p_1T_r\le108J\eta^2(1+\dots)\). Over the time \(J/80\) this is harmless exactly if \(J^2\eta^2\) is small. This explains \(\eta\le1/(40J)\), and then \(3J(2/R)^{2\sigma}\le\eta^2\) with \(J\sim R^2\) requires \(\sigma>3\).

My derivation leads to the same theorem with the same restriction. The claim then does what is needed with explicit constants.

### 3.1 Section 1 of the claim (chains of resonances)

1. (1.1)–(1.5). **OK.** Checked by hand and with exact fractions. (1.2): \(a_r+b_r=P_r/(\xi_r(\xi_r-1))\), \(a_rb_r=-P_r^2/(\xi_r(\xi_r-1))\). (1.4) uses \(M_0=M_0^2=1\); this is the reason why the same combinations \(s_0,p_r,p_r',p_r''\) occur for \(f_\ell\) and for \(f_\ell^2\), and the third identity of (1.5) is the case \(f\equiv1\).
2. Lemma 1. **OK.** Pole argument in \(\xi_i\) for the largest index; \(P_i\not\equiv0\) and does not depend on \(\xi_i\); then the variable \(g_i\) is isolated.
3. Lemma 2. **OK.** \(\sum|c_\ell|=4\sum|s_r|+\sum_j|s_j-s_{j+1}|\ge4\sum|s_r|+2\max|s_r|\); integrality of \(s_r=-c_{\alpha_r}\) is used and is true.
4. Lemma 3. **OK.** I recomputed the identity after (1.2) is inserted: the coefficients of \(a\) and \(b\) are \(2p(L-p'P-pg)\) and \(2p'(L-pP-p'g)\), as stated. All four cases are complete, including the case that all six numbers vanish for every index (then \(S=s_0(e)M_0\)). The proof needs \(M_{i-1}-2g_i\not\equiv0\), which is true. Step 2 (\(p^2=1\), and \(p=1\) if \(e=c\)) is correct.
5. Lemma 4. **OK.**
   - *Finite list, independent of \(d\).* The relations (1.8) are homogeneous, so \(d\) cancels; \(d\) is chosen after the point. The coefficients \(c_\ell,e_\ell\) are bounded by 6. **OK.**
   - *(C1).* \(\sum c_\ell=3-2=1\) also with signs, because \(c\) counts entries without signs. The sixth entry is \(\pm df_{\ell_*}\), in particular it is not 0. **OK.**
   - *(C2).* Splitting into \(v^+\) and \(v^-\) and using linearity of (1.6) is correct. Entries that occur twice are covered because the vectors count multiplicities. If \(\sum|v^\theta_\ell|=6\), no cancellation has taken place, so the two triples are the positive and the negative part of \(\pm e^{(r)}\). Mixed relations between \(\Lambda\) and \(-\Lambda\) are excluded, because one of \(v^+,v^-\) must vanish. **OK.**
   - *The entry 0* is not in \(\Lambda_*\), because \(2f_\ell\) is on the list. **OK.**
6. Lemma 5. **OK.** At the base point \(g_r=0\), \(\xi_r=1+RM_{r-1}\) all inequalities in (1.9) with index \(\ge1\) are strict, and \(\xi_r>1\); the complement of finitely many zero sets is open and dense. The perturbation is really needed: at the base point all \(g_r\) are 0, so the modes are not even different; and with \(\xi_1=4\) (the base value for \(R=3\)) and any \(g_1\), (C1) fails, because the number \(g_1+2M_0-2\alpha_1=(4M_0-g_1)/3\) completes a relation (found by `rational_points.py`, confirmed by hand). The author does not claim otherwise.

### 3.2 Section 2.1, formula (2.3)

7. Invariance of the support and of the symmetry \(a_{-n}=\epsilon a_n\). **OK** (\(\epsilon^5=\epsilon\)).
8. (2.3), all factors, \(\nu=1,2\). **OK.** By hand from the Hamiltonian in 3.0, by counting as in the claim, and exactly by computer (section 4). For \(\nu=2\) the numbers \(p_1,p_2\) contain both halves of \(\Lambda_*\), and the coupling terms do not get a factor 2, because an output \(n\in\Lambda\) forces \(\theta=1\).

### 3.3 Proposition 6

9. (2.5). **OK.** \(Y_r=12\,\mathrm{Im}(\Gamma_rz_{r-1}\bar z_r)\) with the stated signs; \(\dot T_r=Y_r\); \(p_1=\nu(3J+\eta^2)\) is constant because \(-1-1+2=0\); global existence.
10. (2.6). **OK.** \(h(T)=1+T-2T^2\), \(h'=1-4T\).
11. (2.7). **OK.** I recomputed \(\dot\Gamma_r\) from (2.3); the second bracket is \(12hh'\). With \(p_1\le6J+2\eta^2\) the bound is \((216J+6+72\eta^2)(1+\eta^2)\), which is 1086.03 at \(J=5\) (allowed: 1090) and has the smaller slope 216.
12. (2.8)–(2.10). **OK.** \([\mathsf S,\mathsf X]=\mathsf S\), \(i[\mathsf K,\mathsf X]=\mathsf V\), \(i[\mathsf K,\mathsf V]=72[\mathsf S,\mathsf S^*]\), \(\mathsf K^2+\mathsf V^2=72(\mathsf S\mathsf S^*+\mathsf S^*\mathsf S)\ge72\).
13. (2.11). **OK.** Signs checked by the product rule and numerically: \(\mathcal X''\) computed directly from the equations and from (2.11) agrees to 15 digits.
14. (a). **OK.** \(\|\mathsf Kz(0)\|^2=36\eta^2\); \(2\cdot36.01\cdot144.25+2\cdot12.01\cdot2616=73225\le73300\); \(73300/80=916.25\le917\).
15. (b). **OK.** \(144\cdot2.01=289.44\le290\), \(290J\le58J^2\) for \(J\ge5\); \(144(1+\eta^2)^2\le145\).
16. (c), light cone. **OK.** The conjugation by the diagonal unitary matrix keeps the norm and the nearest-neighbour structure, so the terms with \(n<J\) of the Picard series have no component at \(J\). \(12.01e/80=0.40808\le0.4081\); \((1-0.4081)^{-2}=2.8543\le2.855\); at \(J=5\) the term is \(0.2657\eta^2\).
17. (d). **OK.** \(2\cdot36.01\cdot12.01+2616=3480.96\le3481\).
18. Sum. **OK.** \(8854/1600=5.534\le5.6\); \(72-5.6-0.3=66.1\ge64\); \(\mathcal X(0)=\mathcal X'(0)=0\); \(32/80^2=1/200\); \(j^2\le Jj\).
19. Section 2.3, other values of \(\mu\). **OK.** For \(\mu<0\) complex conjugation reverses the sign, and the initial values are real.

### 3.4 Section 3 (approximation)

20. Gauge \(e^{i\varphi(0)t}\), dilation, local theory in \(\ell^1\). **OK.** Persistence of the weighted norms: the truncated weights satisfy \(w_{m_1+\dots+m_q}\le q^\sigma\sum w_{m_i}\), and the factor \(2^{2j}\) in the choice of \(r_\varphi\) absorbs the powers of \(q=2j+1\).
21. Proposition 7. **OK.**
   - \(V\in C^1\) with values in \(\ell^1\), because the group is strongly continuous on \(\ell^1\) and the nonlinearity is continuous there. The equation for \(V\) has no derivative loss.
   - Integration by parts is done term by term and then summed; all sums converge absolutely in \(\ell^1\), uniformly on compact time intervals. \(\Omega\) is a non-zero integer, so \(|k^2\Omega|\ge1\) for all \(k\ge1\). The support of \(V\) is infinite, but the bound \(2\sup\|V\|_1^5+5t\sup\|V\|_1^4\sup\|V'\|_1\) does not see it.
   - \(\|\mathcal W\|_1\le C\|V\|_1^7\) for the higher terms of \(\varphi\).
   - Bootstrap and continuation up to \(\varrho^{-4}\tau_*\): correct, \(\|V\|_1\le A_0\varrho<2A_0\varrho<r_\varphi/2\).
   - The constants depend only on \(\varphi,\tau_*,\sup\|a\|_1\); not on \(k,d\) or the support. This is what section 4 needs.

### 3.5 Section 4 (choices)

22. Order of the choices. **OK.** \(\sigma,A\to N\to R\to J,\eta\to\) rational point, \(d\to a,\tau_*\to\varrho_1\) (depends on \(\max M_j^\sigma\), \(\eta\), \(C\), not on \(k\)) \(\to k\) or \(\varepsilon\to\varrho\). No circle.
23. (4.1). **OK.** \(3J(2/R)^{2\sigma}/\eta^2=4800J^3(2/R)^{2\sigma}=4800(400N)^34^\sigma R^{6-2\sigma}\to0\) if and only if \(\sigma>3\).
24. (4.2). **OK.** Jensen with weights \(|z_j|^2/\eta^2\) of sum 1; \(\frac1{2R^2}\cdot\frac J{200}=N\).
25. (4.3), low modes in the norm. **OK.** \(1+k^2m^2\le2k^2m^2\) for \(m\ne0\); the low modes contribute at most as much as the mode \(M_0\).
26. (4.4). **OK.** The ratio is \(\frac12(1+N)^\sigma/2^{\sigma+1}=2^{-\sigma-2}(1+N)^\sigma\ge A^2\).
27. (i) from \(k\to\infty\). **OK.** With \(\varepsilon=\delta\) fixed, \(\varrho\) defined by (4.3) tends to 0; \(\varrho_1\) does not depend on \(k\).
28. (ii) with \(k=1\). **OK.** \(T=\tau_*\varrho^{-4}=C\varepsilon^{-4}\) with \(C\) depending on \(\varphi,\sigma,A\) only.
29. Optimality of \(\varepsilon^{-4}\), Dirichlet and Neumann conditions. **OK** (for \(A>1\), as stated).

No item is marked GAP or ERROR.

Remark on size: the constants are finite but enormous if \(\sigma\) is near 3. For \(A=2\), \(\sigma=4\) one gets \(N=3\), \(R\approx4.6\cdot10^7\), \(J\approx2.5\cdot10^{18}\); for \(A=2\), \(\sigma=30\) one gets \(N=2\), \(R=4\), \(J=12800\). The number \(d\) is not controlled at all. The theorem is purely qualitative.

## 4. Computations rerun

### 4.1 Own checks (own code; exact arithmetic for section 1 and for (2.3))

| Object | Method | Result | File |
| --- | --- | --- | --- |
| (1.3), (C1), (C2) at a generic point | random \(\xi_r,g_r\) in the field with \(2^{61}-1\) elements; all combinations of 3 left and 2 right entries; \(J=1,\dots,6,8,10,12\), for \(\Lambda\) and \(\Lambda\cup(-\Lambda)\) | no sixth entry outside the set; exactly \(J\) (resp. \(2J\)) non-trivial relations | `generic_point_modp.cpp/.out` |
| the same and (1.9) at rational points near the base point of Lemma 5 | exact integers, \(J\le5\), \(R=1,2,3,5\) | (1.9) at all 704 points. (C1) and (C2) hold at every point that is obtained from the base point by a perturbation with numerators and denominators up to 1000. Exceptions occur only for small denominators or if some \(\xi_r\) has exactly the base value; such exceptional points must exist | `rational_points.py`, `rational_points_fine.out`, `rational_points_coarse.out` |
| (2.3) | definition (2.1) evaluated with Gaussian integers, \(J=1,2,3\), general, even, odd | exact equality; nothing outside \(\Lambda_*\) | `formula_exact.py/.out` |
| every estimate of Proposition 6 | integration of (2.3), order 8, \(J=5,\dots,80\), \(\nu=1,2\) | all bounds hold; \(\min\mathcal X''/(64\eta^2)=1.125\); \(\sum j\lvert z_j\rvert^2\) is 5.5 to 23 times the bound (2.4) | `prop6_check.py/.out` |
| transport, closed form | Bessel formula of 3.0 for the frozen background | agrees with the full system in six digits for \(J=5,\dots,80\) | `free_hopping.py/.out` |
| section 4 with its own constants | \(M_j\) at the base point of Lemma 5; full system (2.3) for \(\sigma=30\), \(A=2\) (\(N=2\), \(R=4\), \(J=12800\)), \(\sigma=30\), \(A=1000\) (\(J=19200\)) and \(\sigma=44\), \(A=2\); closed form for \(\sigma=7,8,10\), \(A=2\) (\(J\) up to \(1.2\cdot10^7\)) | (4.1), (2.4), (4.2) hold with a very large margin. The mean position is 25.4 times the bound (2.4), and the front reaches \(M_j\approx15\) for \(A=2\), while the proof uses only \((1+N)^{1/2}\). The growth factor of the norm is about \(10^{35}\) for \(\sigma=30\) and \(5\cdot10^{11}\) for \(\sigma=10\), instead of the required 2 | `real_constants.py/.out` |
| sections 1 and 2 end to end | one rational point with \(J=5\), \(R=2\) (\(d\) has 53 digits); list of all resonant 5-tuples from the definition (51861, resp. 429180); integration of (2.2) without use of (2.3) | (C1), (C2), (2.5) hold; \(\sum j\lvert z_j\rvert^2/\eta^2=0.137405\) for general, even and odd data, the same number as from (2.3) and from the Bessel formula; the bound (2.4) is 0.025 | `end_to_end.py/.out` |

### 4.2 Direct test of the partial differential equation

`pde_split.c` integrates \(iu_t+u_{xx}=\pm|u|^4u\) with a split-step Fourier method; it knows nothing about resonances. `pde_compare.py` compares \(|U_n(t)|^2/\varrho^2\) with the resonant system, which it builds from the definition (2.1). In all runs \(\eta=0.1\), and the resonant time \(\varrho^4t\) runs over \([0,0.5]\) or \([0,0.6]\).

| Chain (modes \(M_0\to M_1\to\dots\); \(\alpha,\beta,g\)) | \(\varrho\) | largest error of \(\lvert z_j\rvert^2/\eta^2\) | error \(/\varrho^4\) |
| --- | --- | --- | --- |
| \(J=1\), sign +: 6→7; 3, −2, 0 | 0.2, 0.15, 0.1, 0.07 | 0.0339, 0.0107, 0.0023, 0.0005 | 21 to 23 |
| \(J=1\), sign − | 0.15, 0.1, 0.07 | 0.0118, 0.0023, 0.0006 | 23 |
| \(J=1\), odd and even data: 20→21; 17, 12, 14 | 0.12, 0.09, 0.07 | 0.0116, 0.0045, 0.0015 | 56 to 69 |
| \(J=2\): 20→25→27; 5, −20, −10; 19, 9, 13 | 0.12, 0.09, 0.07 | 0.0046, 0.0015, 0.0006 | 22 to 25 |
| \(J=3\): 2→6→1→7; −10, −30, −22; 46, 21, 36; −17, −47, −35 | 0.10, 0.08 | 0.0007, 0.0003 | 7 |

- For \(J=1\) the small amplitude goes from mode 6 to mode 7 completely (99.5 % at \(\varrho^4t=0.25\)) and comes back. For \(J=3\), 88 % of it is at the last mode at \(\varrho^4t=0.45\).
- The error is proportional to \(\varrho^4\). For the pure quintic equation the term \(\mathcal W\) is absent, and the proof of Proposition 7 gives exactly this order. Halving the time step does not change the numbers.
- Modes outside \(\Lambda_*\) stay below \(7\cdot10^{-5}\) (sum of squares, relative to \(\varrho^2\)).
- *Dilation test for Proposition 7* (`pde_dilation.out`): all modes of the first chain multiplied by \(k=1,2,3,5\), \(\varrho=0.15\): errors 0.0107, 0.0029, 0.0012, 0.0004. So the error does not grow with \(k\); it decreases like \(k^{-2}\), as the factor \(1/(k^2\Omega)\) suggests. This is the uniformity in \(k\) on which part (i) rests.
- *Growth of a norm in the equation itself* (`pde_growth.py/.out`): one resonance, \(32-5-5=23+16-17\), \(\eta=0.1\), \(\varrho\) from 0.10 to 0.14, both signs. From \(t=0\) to \(\varrho^4t=0.25\) the homogeneous norm \((\sum|n|^{2\sigma}|u_n|^2)^{1/2}\), computed from all modes \(|n|\le100\), grows by the factors 1.35, 3.37, 9.71, 23.7 for \(\sigma=4,6,8,10\). The resonant system gives the same factors up to 0.1 %. (This is the limit \(k\to\infty\) of the factor for the \(H^\sigma\) norm.)

Files: `pde_J1.out`, `pde_J1sym_J2.out`, `pde_J2.out`, `pde_J3.out`, `pde_dilation.out`. (`pde_J1sym_J2.out` ends with a traceback, because I stopped one unnecessary run by hand; the complete run for \(J=2\) is in `pde_J2.out`.) The small chains were found with `small_chains.py`, `small_chains_run2.py` and `chains3.cpp`.

These runs confirm the mechanism and Proposition 7. With one resonance the growth factor is bounded for fixed \(\sigma\) (see 5.7). For any factor at fixed \(\sigma\) one needs the very long chains of Lemma 5. They cannot be tested with the differential equation itself, because the integers \(df_\ell\) are far too large.

### 4.3 Author's scripts

`growth_closure.py`, `growth_formula.py`, `growth_ode.py` rerun from a copy: the outputs are identical to the author's files (`author_scripts_rerun.out`). The numbers quoted in section 7 of the claim agree with them (212 points: 107 + 105).

## 5. Literature check

### 5.1 Searches and result

Done on 22 December 2026: about 17 web searches; about 28 queries of the arXiv listing; the lists of citing papers (OpenAlex) of Grébert–Thomann 2012 (58 papers), Haus–Thomann 2013 (16), Haus–Procesi 2015 (65), Guardia–Haus–Procesi 2016 (71), Haus–Procesi 2017 (37), Maspero–Murgante (19), Giuliani 2021 and Bourgain 2004 (68); zbMATH (88 documents with "growth of Sobolev norms", and about 20 further queries); the Hexagon server (keywords quintic, Sobolev, Schrödinger, cascade, resonant, growth, circle). Lists and texts are in `audit-growth-2/refs/`.

**Result.** I found no paper that contains Theorem 1, and no paper with growth by any factor from small data for a power nonlinearity \(|u|^{2p}u\) on the circle. **But the sentence on novelty in section 5 of the claim is false as it stands.** It says that the searches "gave no result of this kind for a translation invariant semilinear Schrödinger equation on the circle". As a report on nine searches this may be true; as information about the literature it is false. There are two older results of this kind, one of them by Bourgain himself (5.2 and 5.3). The claim mentions neither.

### 5.2 Bourgain 1995: growth by any factor from small data, for a constructed equation on the circle

J. Bourgain, "Aspects of long time behaviour of solutions of nonlinear Hamiltonian evolution equations", Geom. Funct. Anal. 5 (1995), 105–140. I read the introduction and section 3 up to Corollary 2 in the published version (open scan of the Göttingen archive, gdz.sub.uni-goettingen.de, volume `PPN359089402_0005`, part `LOG_0012`). Corollary 2 on p. 133 (announced as Proposition 3 (2) on pp. 107–108), for \(x\in\mathbb T\):

> "There is a Hamiltonian NLS \(-iu_t=-u_{xx}+\Gamma(u)\) with \(\Gamma(u)\) smooth and local, such that for all exponents \(s>0\) and all \(\delta>0\), the set \(\{U(t)\phi\mid\|\phi\|_{H^s}<\delta,\ t>0\}\) is unbounded in \(H^{s_0}\), for some fixed exponent \(s_0\)."

This is the statement of Theorem 1 (i) for another equation. The equation is semilinear and invariant under translations, so it is exactly of the kind that the claim says was not found. The data are even simpler: \(u(0)=\delta_j\cos x\) with \(\delta_j\to0\) (formula (36)). Corollary 1 on p. 132 gives one smooth datum with \(\limsup_t\|u(t)\|_{H^{s_0}}=\infty\), for a nonlinearity that contains projections.

Why Theorem 1 is not contained in it: the nonlinearity is built for this purpose. Formula (42) is
\[
\Gamma(u)=\sum_j\varepsilon_jK_j^{-2}\cos(K_j\,\mathrm{Re}\,u)\,\chi_j(\mathrm{Re}\,u),
\]
and every \(\chi_j\) vanishes near 0. So \(\Gamma\) is smooth but not analytic, it is flat at 0, and it is not of the form \(\varphi(|u|^2)u\). The exponent \(s_0\) is some fixed number. The mechanism is different too: one jump from the frequency 1 to a much higher frequency \(n_j\), caused by a rapidly oscillating nonlinearity (stationary phase).

J. Bourgain, Int. Math. Res. Not. 1996, 277–304, has examples for a wave equation. The introduction of Bernier–Faou–Grébert, which the claim lists as read, says: "Bourgain exhibited in [Bou96a] examples of growth of high order Sobolev norms for some solutions of a nonlinear wave equation in 1d with periodic boundary conditions." Guardia–Haus–Procesi 2016 (p. 2) say the same more precisely: "Arbitrarily large finite growth was first proven in [Bou96], for the wave equation with a cubic nonlinearity but with a spectrally defined Laplacian." This fits the equation \(y_{tt}+B^2y+y^3=0\), \(B=\sqrt{-\Delta}+o(1)\), of the remark in the PNAS quotation on sheet P151. The introduction of Colliander et al. (arXiv:0808.1742, p. 5) describes both papers: "Bourgain has constructed [10], [11] Hamiltonian PDEs with solutions with divergent high Sobolev norms", with "linear equations with spectrally defined Laplacian" and "somewhat artificial choices of nonlinearities".

A project on Bourgain's problems cannot omit this. A text search shows that a paper draft in `papers/` already has the 1995 paper in its bibliography; I did not read the draft.

### 5.3 Kuksin 1997: the same equation on the circle, large data

S. B. Kuksin, "Oscillations in space-periodic nonlinear Schrödinger equations", Geom. Funct. Anal. 7 (1997), 338–363; read only through his chapter in the Handbook of Dynamical Systems 1B (section 9). Equation (9.1): \(\dot u=-i\delta\Delta u+i|u|^{2p}u\), \(p\in\mathbb N\), odd periodic data, dimension \(n\le3\). Theorem 9.3: for every smooth solution with \(L^2\) norm at least 1 the time average of \(\|u\|_{H^m}^2\) over \([0,T]\) has a square root \(\ge C_m\delta^{-2m\kappa_m}\), \(\kappa_m>0\), if \(m\ge4\), \(\delta\le\delta_m\), \(T\ge\delta^{-1/3}\).

For \(n=1\), \(p=2\) put \(v(t,x)=\delta^{-1/4}u(t/\delta,x)\). Then \(\bar v\) solves \(iv_t+v_{xx}=|v|^4v\). So for the quintic equation on the circle growth by any factor was known, for data of size \(\delta^{-1/4}\to\infty\). Three introductions say this clearly:

- Haus–Procesi 2015 (listed as read in the claim), section 1.1: "we mention the papers by Kuksin [30] [...] who studied the growth of Sobolev norms for the equation \(-i\partial_tu+\delta\Delta u=|u|^{2p}u\), \(p\in\mathbb N\) and constructed solutions whose Sobolev norms grow by an inverse power of \(\delta\). Note that the solutions that he obtains (for \(p=2\)) correspond to orbits of equation (1.1) with large initial data."
- Colliander et al., p. 4: "growth of solutions emerging from sufficiently large initial data [...]. In contrast, Theorem 1.1 concerns growth from small, or order one, data".
- Guardia (Comm. Math. Phys. 2014, arXiv:1211.1267): "the first result is due to Kuksin."

Theorem 1 does not follow from this by scaling: the only scaling of the circle, \(k^{1/2}u(k^2t,kx)\) with an integer \(k\), makes the norms larger. So "from small data" is the new point, and it has to be in the sentence.

### 5.4 Negative remarks in the literature that must be discussed

An expert will ask about these first. The claim quotes only the positive remark of Haus and Procesi.

- M. Guardia, E. Haus, M. Procesi (Adv. Math. 301 (2016), arXiv:1503.02468), end of the introduction, on unions of resonances of order \(k>2\): "one is left with a small perturbation of an action preserving system, having again two periodic orbits but no heteroclinic connection between them. While clearly this does not in any way constitute a proof, it gives some interesting negative evidence about the possibility of extending these results to the NLS on the circle."
- E. Haus, M. Procesi (Comm. Math. Phys. 354 (2017), arXiv:1609.01684), introduction: "Unfortunately the approach proposed in this papers fails for equations on the circle such as (1.1), see Appendix C of [17] for a discussion of the problem. The main point is that even if it is still true that unstable solutions exist one is not able to prove full energy transfer."
- E. Haus, M. Procesi (2015), Appendix C: "it appears that the sets \(\mathfrak S^{(2)}\), \(\mathfrak S^{(3)}\) never give full energy transfer".

There is no contradiction. These remarks concern the complete transfer of the energy of one family of modes to the next one. In the claim almost all of the mass stays where it is; only a fraction \(\eta^2/(3J)\) moves, on a fixed background, and for such a small amplitude the system is almost linear. One sentence of this kind should be in the text.

### 5.5 Further related work

- *Bourgain 2004* (Ergodic Theory Dynam. Systems 24, 1331–1357): the summary says "Particular emphasis is given on Nekhoroshev stability and growth of higher Sobolev norms. Some new results are also presented." An appendix treats exactly this equation, the quintic equation on the circle, and gives an upper bound (Colliander–Kwon–Oh, section 1). The author of the claim has not read the paper. I could not read it either: there is no open copy, and zbMATH has only the summary. In a project on Bourgain this is the most important open risk for the novelty. It must be read, or the text must say that it was not read. Against the risk: Guardia (2014) and Guardia–Haus–Procesi (2016) list it in their introductions among the papers with upper bounds, not among those that show growth; and Colliander–Kwon–Oh, who continue its appendix, mention no example of growth.
- *Bourgain 2000* (J. Anal. Math. 80, 1–35; not read): typical small data in \(H^s(\mathbb T)\) stay small for times \(\varepsilon^{-B}\). Haus–Procesi 2015 and Bernier–Faou–Grébert say that the equation has a cubic term; the review in zbMATH writes \(P(x)=\nu x^3+\dots\), which would be the quintic equation. In both cases there is no contradiction, because the result is about typical data and Theorem 1 is about special data.
- *Same idea elsewhere* (a small part of the solution moves on a fixed background, or a virial argument gives growth): Guardia–Hani–Haus–Maspero–Procesi (J. Eur. Math. Soc. 25 (2023), 1497–1551, \(\mathbb T^2\), near finite gap tori); Maspero (Adv. Math. 411 (2022), 108800); Maspero–Murgante (quoted in the claim; now Arch. Ration. Mech. Anal. 250 (2026), article 3); Langella–Maspero–Murgante–Terracina (arXiv:2604.08343, unrefereed, water waves with constant vorticity, growth from small data).
- *Quintic equation on the circle, exchange between few modes:* H. Takaoka, arXiv:1603.01947 and arXiv:1905.13680.
- *Upper bounds on the circle:* V. Sohinger, Differential Integral Equations 24 (2011), could be added to the list of the claim.
- *Checked, not the theorem:* Bambusi–Guardia–Langella arXiv:2612.26677 (\(\mathbb T^2\), potential); Bernier–Grébert–Robert arXiv:2305.05236 (quintic, circle, with potential: stability); Duca–Nersesyan arXiv:2101.12103 (random potential); Grébert–Paturel–Thomann, Nonlinearity 26 (2013) (cubic system, beating); Hani, Arch. Ration. Mech. Anal. 211 (2014) (\(\mathbb T^2\)); Chen's papers on \(\mathbb T^2\) and on the half-wave equation.

### 5.6 Quotations in the claim

Correct at the cited places: Haus–Procesi 2015 (section 1.3 and Theorem 1.1); Bernier–Faou–Grébert ("but without arbitrary growth of the high Sobolev norms"); Maspero–Murgante ("works for semilinear NLS on \(\mathbb T^d\), \(d\ge2\), and some related models"); Colliander–Kwon–Oh (Theorem 1.2 and (1.5)); Berti–Planchon–Tzvetkov–Visciglia (Theorem 1.2); Giuliani (Theorem 2.3); Chen arXiv:2609.24930 (abstract).

"Not read: Colliander–Keel–Staffilani–Takaoka–Tao" is not acceptable, because Theorem 1 (i) is the analogue of their Theorem 1.1. The paper is on arXiv (0808.1742), and its introduction contains the information of 5.2 and 5.3.

### 5.7 Known or trivial?

*Known:* not as far as I can find. *Trivial:* no. A single exchange between two triples cannot do it: both triples have the same sum of squares, so for fixed \(\sigma\) the norm changes by a bounded factor. Long chains are needed, and it was not known that they can be closed and passed on the circle; Haus and Procesi wrote "if one were able to prove diffusion [...]". The proof is short and uses standard tools: generic choice of the modes, a virial identity, approximation by the resonant system. The good idea is to give up the full transfer of energy. Then the transport is a linear hopping problem that one can almost solve explicitly (3.0). I regard it as a solid, short, specialised result, not as a breakthrough.

## 6. Verdict

**VALID WITH MINOR FIXES.** Theorem 1 and its proof can stay as they are. The fixes concern the text around the proof. Fixes 1 to 4 are mandatory before anything is published.

1. *Novelty (section 5 of the claim).* Replace the sentence on the "nine searches". Cite Bourgain 1995 and 1996 and Kuksin 1997. Correct is: "For the quintic equation on the circle and small data I found no earlier proof of growth by any factor. For large data this is due to Kuksin (1997), and for a specially constructed local nonlinearity, from small data, to Bourgain (1995)."
2. *Negative remarks.* Quote Guardia–Haus–Procesi 2016 and Haus–Procesi 2017 and say why they do not apply (5.4).
3. *Bourgain 2004.* Read it, or say clearly in the text on novelty that it was not read. The sentence "These papers contain no lower bound" (section 5) also covers this paper, which the author has not read; it must be limited to the papers that were read. Read and cite Colliander et al.
4. *"So a condition like \(\varphi''(0)\ne0\) is necessary"* (section 5). This is misleading. The cubic case excludes only \(\varphi(y)=c_0+c_1y\). The case that \(\varphi\) is not affine and \(\varphi''(0)=0\) is open, as the claim itself says a few lines later. Write "some condition that excludes the cubic equation is necessary".
5. *"In both parts \(\sum_n|u_n(t)|\) can be made as small as we like"* (after Theorem 1 and at the end of section 4). In (i) this is right (\(k\to\infty\) with \(\delta,K\) fixed). In (ii) the sum is only \(O(\varepsilon)\), and because of \(T\le C\varepsilon^{-4}\) it is also at least \(c\varepsilon\). So for (ii) the sentence says nothing beyond "\(\varepsilon\) is small".
6. *Recommended:* say how the growth looks. The data already contain a mode at the frequency \(kd\); it carries only the fraction \(\eta^2/(3J)=1/(4800J^3)\) of the mass; it moves up only by a factor that depends on \(A\) and \(\sigma\). The proof guarantees about \((1+N)^{1/2}\approx2^{1/2+1/\sigma}A^{1/\sigma}\); in the reduced system the front really reaches about \((1+120N)^{1/2}\). The constants are finite but enormous (end of section 3).
7. *Recommended:* add the related work of 5.5.

## 7. Label, public sentence, sentences that must not be used

### 7.1 Which sheet, which label

- **P151: no change of the status. No bare label "partial progress".** The title and the restated question of the sheet are about the cubic equation on \(\mathbb T^2\) and about unbounded orbits. Theorem 1 has another dimension, another equation and finite growth; for \(\mathbb T^2\) the corresponding statement is known since 2010, for the cubic equation and all \(\sigma>1\). A reader who sees "partial progress" on this sheet will think of \(\mathbb T^2\).
  There is one real contact, the PNAS problem (section 2). Bourgain poses it for \(d=1,2,3\) and, if \(d\le2\), for every power. So the defocusing quintic equation on the circle is one of his cases, and Theorem 1 is a first small step there: the norm is not controlled by its initial value. I would accept in "Our progress": "No progress on \(\mathbb T^2\), on unbounded orbits or on rates. A partial result for the one-dimensional quintic case of the PNAS problem: finite growth from small data, \(\sigma>3\)." In the README, in the style of the other sheets: "(a result for the quintic equation in dimension one; the question on \(\mathbb T^2\) stays open)". So the first impression in the task, "partial progress for P151", is acceptable only with this restriction in the same sentence.
- **P122: at most one line in the evidence**, no label. The sheet asks whether an exponential rate is the true behaviour. Theorem 1 has no rate.
- **P152: nothing.** Finite growth is consistent with the conjecture.
- **P191 is a natural place for part (ii).** That sheet has the item "all (not 'most') data for equations without parameters", and says that for \(\varphi'(0)=0\) the instability in Sobolev norms was known (Grébert–Thomann). Part (ii) adds: by any fixed factor, for \(\sigma>3\), at the time \(C\varepsilon^{-4}\). One line as a remark is enough.
- For the evidence of P151 (independent of Theorem 1): Bourgain's own examples of 1995 and 1996 (5.2) are not mentioned there. The formula (9.3) that the sheet marks as "not displayed" is \(y_{tt}+B^2y+y^3=0\), \(B=\sqrt{-\Delta}+o(1)\) (HTML version at pnas.org).

### 7.2 A public sentence that I would accept

> For the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\) on the circle and every \(\sigma>3\) there is a proof (found by AI, audited by other AI agents, not refereed, not checked by a human) of the following: for all \(0<\delta\le1\le K\) some trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) has a solution with \(\|u(T)\|_{H^\sigma}\ge K\) at some time \(T\). This is finite growth from small data in dimension one. It gives no unbounded orbit and no growth rate, and it says nothing about the cubic equation on \(\mathbb T^2\). Growth by any factor on the circle was known for large data (Kuksin 1997) and, from small data, for a nonlinearity constructed for this purpose (Bourgain 1995). For the quintic equation and small data we found no earlier proof.

### 7.3 Sentences that must not be used

1. "This answers (solves, settles) a question of Bourgain", or "partial answer to Bourgain's question on \(\mathbb T^2\)".
2. "There is a solution with unbounded Sobolev norms", "\(\|u(t)\|_{H^\sigma}\to\infty\)", "infinite growth". The datum depends on \(K\).
3. "The first growth by any factor for a nonlinear Schrödinger equation on the circle". False (Bourgain 1995, Kuksin 1997). With "from small data" it is still false, if the quintic (or power type) nonlinearity is not named (Bourgain 1995).
4. "True growth", "growth rate", "powerlike growth", "\(T\) is polynomial (or explicit) in \(K/\delta\)". In (i) nothing is known about \(T\). In (ii) the constant \(C\) depends on \(A\) in an unknown way.
5. "For all \(\sigma>1\)", "as in dimension two".
6. "Typical (generic, most) data".
7. "For every nonlinearity", "also with a cubic term", "\(\varphi''(0)\ne0\) is necessary".
8. "An energy cascade from low to high frequencies". The data already contain a high frequency, and almost all of the mass does not move.
9. "Proved", "established" or "verified" without "AI", "not refereed" and "no human check".

## 8. Limits of this audit

- One AI auditor; this is not peer review. I read sections 1 to 4 of the claim completely three times, the last time after the first complete version of this report. I checked every step by hand and most of them also by computer, but a computer check of finitely many cases proves nothing about all \(J\).
- The runs of the partial differential equation confirm the mechanism and Proposition 7 for at most three resonances. The long chains that the theorem needs were tested only in the reduced system (4.1, 4.2).
- Bourgain 1995 was read in the published version (introduction and section 3 up to Corollary 2; the construction was not checked in detail). Kuksin 1997 was read only through his Handbook chapter. Bourgain 1996, 2000 and 2004 are known to me only through other papers, abstracts and zbMATH. MathSciNet was not available. A search cannot exclude an unknown source.
