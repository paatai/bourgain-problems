# Part C audit (P152): Sections 7, 8 and Appendix B of X. Chen, hexagon:2612.07792v1

*This part of the check was made by an AI agent (Grok Bot using Grok Build). No human has checked it.*

Auditor C, 29 December 2026 (started 16:11 UTC). TeX lines 3713-4797 (Sections 7, 8) and 8807-8980 (Appendix B) of
`refs/P152/NLS-Escape-Xi-Chen.tex`. "l." = line of that file; numbers of statements and equations as in the PDF.
Every step below was redone by hand; I read my part three times completely. Scripts and outputs: `part-C-scripts/`
(exact rational arithmetic or 400-bit ball arithmetic; they are checks, the verdict rests on the hand check of the proofs).

## 0. Verdict

**CHECKED, NO GAP** in lines 3713-4797 and 8807-8980, *conditional on the statements that this part takes from Parts A, B, F*
(list in Section 5(i); the reports of A, B and F, all "CHECKED, NO GAP" at 17:08 UTC, verify each of them in the form needed here). No error found. A few passages are compressed; I carried out the missing lines (Section 4). The remarks in
Section 9 are about wording only.

| Question of the assignment | Answer |
|---|---|
| Does the normal-form iteration converge uniformly over infinitely many scales? | Yes. Step j touches only grades m >= j. With m_j = max(j,n_0): norm of G_j <= C_0 exp(-(j+1)sqrt(m_j)/2), loss of radius beta_j = c_0/(1+j)^2, and sum_j beta_j^{-2} \|\|G_j\|\| < infinity. The constants r_0, C_0, c_0 are fixed before n_0 and do not depend on n_0 or j. |
| Are small divisors bounded below where they are used? | Yes. Kinetic steps divide only terms with \|Delta\| > exp(sqrt m) >= exp(sqrt n_0). The spatial step divides by Delta_w with \|Delta_w\| >= L\|n-m\| >= L (ordinary entries, 0 < \|n-m\| <= L/2) and >= L^2 (anomalous). There is no other division. Terms with small Delta are never removed. |
| Symplectic and real? | Yes. Delta (and Delta_w) changes sign under conjugation, so every generator is real; every step is the time-one flow of a real Hamiltonian; the symplectic pairing passes to the limit because the derivatives converge. |
| Is the leading coefficient of a row nonzero with the claimed size? | Yes. Recomputed by hand and by computer. The coefficient of the pure packet is K_i with K_i as in (6.10), \|K_i\| comparable to P_N^{-13} Q_N^{-(d-1)} with constants depending on B_N; for exact packets the quotient (exact coefficient)/K_i is 1+O(Q_N/P_N). The occupied sites 0 and k_* do not change the constant. |

## 1. Section 7 (one change of variables for all scales), statement by statement

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| C1 ordered norms | 3725-3750 | c_nu(B) = sup of ordered coefficients (four species separately), \|B\|_r = sum c_nu r^{\|nu\|}; bounds absolute sums on l^1 balls, row and column sums after marking two letters; b marks cost d^b | momentum zero | OK. All letters but one determine the last one. Joint against separate symmetrisation: at most 4^d. |
| C2 (7.1), starred norm | 3752-3778 | weight <k_x>^2 on the ordinary diagonal, max(<k_x>,<k'\_x>) otherwise, divided by prod<p_i>; may be raised to the power theta in [0,1]; for small A^theta input the ordinary diagonal at x is <= C\<x>^{-2theta}; an axial derivative at p costs <p>^theta | C1 | OK. min(c,c') <= c^{1-theta}c'^theta for each coefficient, then Hoelder in the degree. |
| C3 submultiplicativity | 3780-3788 | starred norm of a product <= C product of starred norms | C2 | OK, see 4.1. |
| C4 (7.2), Hamiltonian | 3790-3819 | H = h(I)+sum\|k\|^2\|w\|^2+Q+C_3+C_4, Q = int V\|w\|^2+Re int W^2 wbar^2, V = 2(\|W\|^2-M_z), C_3 = 2Re int Wbar\|w\|^2w, C_4 = (1/2)int\|w\|^4-M_w^2; h_{I_a} = a^2+chi_a; H-H_0 has finite ordinary norm | Prop. A.1 (canonical, mass preserving, coefficients <= C^d) | OK. Expanded (1/2)int\|W+w\|^4-(M_z+M_w)^2: the term of transverse degree 1 has zero vertical mean, 2int\|W\|^2\|w\|^2-2M_zM_w = int V\|w\|^2. V has mean zero for every subset of the inputs because the mass identity holds coefficient by coefficient. |
| C5 bracket | 3821-3833 | {B,G} = i sum(d_zbar B d_z G-d_z B d_zbar G) is the derivative of B along i zeta' = d_{zetabar}G; {H_0,G} = i Delta G | - | OK (hand and `c6`). |
| C6 minimum grade | 3835-3844 | m = min 2v_2(k_y) over the transverse letters; a finite minimum is attained at least twice; the minimum grade of a bracket term is the smaller of the two minimum grades | momentum zero in y | OK. If m_A < m_B the contracted letter has grade >= m_B, so all letters of grade m_A stay. If m_A = m_B one letter of that grade stays on each side. So a bracket never produces a purely axial term. Consequence: no term of transverse degree 1 exists. |
| C7 **Prop. 7.1** | 3845-4066 | On a fixed small A-ball there is a real analytic canonical map T, identity on the axis, commuting with phase rotations, translations and height reflection, H o T = h(I)+sum\|k\|^2\|w\|^2+P+R; P,R of degree >= 4 with >= 2 transverse letters, starred norms bounded uniformly in n_0; at minimum grade m: \|Delta\| <= D_m = exp(sqrt m) on P, starred norm of R <= exp(-c m^{3/2}); T^{+-1}-Id of degree >= 3 with bounded ordered norms; transverse derivatives on the axis minus identity have bounded starred norm; any fixed number of marks | C1-C6, Lemma B.1, all finite grades >= n_0 | **OK**, details 4.2. |
| C8 consequences | 4067-4078 | with small A^theta input, the matrix of B = P+R on the axis and dT^{+-1}-Id have row and column sums <= C\<x>^{-theta}, ordinary diagonal C\<x>^{-2theta}; an axial derivative at a prescribed site can be bounded without weight | C2, C7 | OK. |

## 2. Section 8 (the coefficient of a row), statement by statement

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| C9 admissible lists | 4084-4099 | core, tuning, class (radius <= C A_j) and two fixed sites; core product <= C n^C g_n\|K_i\|^{-1}S_N^{-d}; arbitrary phases, zero entries allowed | (4.1), (4.3), (6.11) | OK. For the chosen amplitudes the product bound is (6.11) with lambda_i <= 1 and polynomial Fourier coefficients. |
| C10 (8.1) | 4101-4119 | sum_x e^{cost(x)}\|Z_x\| <= c_0 and \|\|Z\|\|\_{A^{.98}} <= c_0; dropping terms of cost > M costs O(e^{-M}), also with a fixed number of marks | (4.1), (4.3), (3.1) | OK. Classes: e^{.3j}2^{-j/2} = e^{-.0466j}; strong cores e^{-(1/1000-1/5000)n/F}; weak cores e^{-.01n/F}; tuning 2Q^{-B/2}; k_\*: e^{.02n_0}k_\*^{-1} = e^{-.0147n_0+O(1)}; site 0: e*eps_0. Second bound: R_j^{.98}A_j <= CR_j^{-.02}, k_\*^{-.02}, and Q^{.98-B}, P^{.98}e^{-n/(1000F)}. Numbers of labels are polynomial. |
| C11 (8.2), C_e(Z) | 4121-4139 | the coefficient of U_aU_b conj(U_c) in P, axial part evaluated at Z, also for the reflected triple and for interchanged donor heights | Section 2 | OK. In all five families of rows (l.686-719) the donors are transverse; the head is horizontal only for H_n, H_{n+1}, P_n, Q_n. |
| C12 **Prop. 8.1**, (8.3) | 4140-4151, proof 4426-4745 | C_e(Z) = sum_{i for e}K_i conj(Z^{beta_i})+O(g_n exp(-n^{.7})), as absolute sums of coefficients at the radii; axial letters of total cost > 1.06n/F(n) may be omitted | C7, C9-C17, Props. 5.2(ii), 6.1, (6.6), Lemma 2.1 | **OK**, details 4.5-4.9. |
| C13 (8.4) | 4161-4236 | coefficient of d distinct marked labels Lc_i (once each, signs s_i with sum sigma) in W_sigma, as a series in old labels of size <= K_o-2, L eta > 4K_o: L^{-(d-1)}W_sigma(c)(1-L^{-1}sum(s_i/c_i)D^{-1}(\|W_o\|^2-M_o))+O_d((2K_o/(L eta))^{d+1}) | Prop. A.2, vacant column (A.14) | OK, details 4.3. |
| C14 (8.5) | 4238-4252 | neutral list in \|W\|^2: L^{-(d-2)}J(v)+O_d((2K_o/(L eta))^{d-1}) | C13, (6.5) | OK. A field factor with net new charge q has order \|l\|_1+\|q-sigma\|-1; the two factors together have order >= d-2, with equality only if each factor has its own charge. At that order no old letters occur. |
| C15 **Lemma 8.2**, (8.6)-(8.8) | 4254-4424 | degree D_0 <= (2N)^2, d distinguished positions with net counts +-1, separated from 0 and from all other positions by L^{1-o(1)}, at most A letters above L^eta: ordered coefficient <= C^{D_0}L^{-(1-eta)b+o(1)}, b = d-1 (field), d-2 (density); for a field whose distinguished positions occur once each and with at least one other letter an extra factor L^{o(1)}min(1,max(L^eta,Z_0)/L) | Prop. A.1 (products of inverse differences of total weight C^{D_0}), field equation, C13 | **OK**, details 4.4. |
| C16 (8.9)-(8.12) | 4470-4651 | tuning list forced; core extraction (8.10); tuning error (8.11); radii (8.12) | C13-C15, (6.6), (6.10), (6.11) | OK, details 4.6, 4.7. |
| C17 effect of the transformations | 4653-4745 | the retained coefficients in (7.2) and in P differ by O(R_n^{-.9}) in absolute sum | C7, C8, C10, Lemma B.1; first coordinates of all sites of a row of size R_n | OK, details 4.8 (lowest order also computed exactly, `c8`). |
| C18 (8.13), (8.14) | 4747-4796 | in the rotating frame the normalised coefficient of the row equation (3.2) equals f_e(t/T_n) including the controls, up to O(e^{-n^{.65}}+n^C sup\|phi_x(t)\|) | C12, (6.11), (6.12), (3.1), (3.2), l.1744-1763 | OK, details 4.9. |

## 3. Appendix B

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| C19 **Lemma B.1** | 8818-8979 | on Z x NZ there is a real G, quadratic in w, total degree >= 4, whose flow fixes the axis and commutes with the symmetries; \|{H_0,G}\|_r < infinity, \|\|H o Phi_G^1-H_0\|\|_r < infinity (starred), uniformly in N; the coefficients of G gain 1/L (ordinary) and 1/L^2 (anomalous) without input weights | (7.1)-(7.5), Prop. A.1 | **OK**, details 4.10. |

## 4. Details (the computations that I carried out)

### 4.1 Product of two starred matrices (l.3780-3788)
Entry (k,k') of AB, intermediate l. (a) (k,k') not on the ordinary diagonal, \|k_x\| >= \|k'_x\|: use the weight of A at (k,l); it is at least <k_x>
(it is <k_x>^2 if l = k in the same component). (b) (k,k) ordinary: A at (k,l) and B at (l,k) each give at least one power of <k_x>.
The denominators multiply, prod over all inputs. For given inputs of each factor l is determined up to the component (two values). OK.

### 4.2 Proof of Prop. 7.1
1. *(7.4).* One bracket with a gap s for B and delta/2 for G costs C/(s delta) (d x^{d-1} <= r^d/(r-x)). With s = delta/(2a), a times, divided by a!: (4C/delta^2)^a a^a/a! <= (C'/delta^2)^a. In starred norm only two brackets have
 transverse degree 2: {B_2,G_2} contracted in w (4.1) and {h-h_0,G_2}, which multiplies a monomial of G_2 by i sum(+-chi_a), so all its letters stay and action pairs are added. An axial contraction of two terms with >= 2 transverse letters each has degree >= 4.
2. *(7.5).* On smooth inputs \<k>^rho <= d^rho sum<k_i>^rho puts the moment on one letter; so the flow preserves A^rho and H^rho, and H_0 may be differentiated once. H_0 is expanded only after the bounded bracket {H_0,G}.
3. *First spatial change:* Lemma B.1 (4.10), uniform on Z x NZ, so also on the lattice with N = 2^{n_0/2}.
4. *(7.6).* T H_0 = {H_0,G_j} = i Delta(i P_>/Delta) = -P_>. e^T(H_0+B) = H_0+B+sum_{a>=1}T^aB/a!-sum_{a>=1}T^{a-1}P_>/a!; the term a = 1 of the last sum is -P_>, the others are -sum_{a>=1}T^aP_>/(a+1)!. OK (also symbolically through three brackets, `c6`).
5. *(7.7).* p_j(m): norm at r_{j-1} of the violating part of grade >= m, m >= max(j,n_0). Claim p_j(m) <= C_0e^{-(j-1)sqrt m/2}. Every bracket term of minimum grade >= m has only arguments of grade >= m or purely axial ones (C6), so on this projection the generator has norm
 <= e^{-sqrt m}p_j(m). With \|\|B\|\| <= 2C_0 the two sums are <= C beta_j^{-2}e^{-sqrt m}p_j(m)C_0 = C'(1+j)^4e^{-sqrt m}p_j(m). Since B-P_> has no violating part of grade >= j, p_{j+1}(m) <= C'(1+j)^4e^{-sqrt m}p_j(m) <= e^{-sqrt m/2}p_j(m).
 The last inequality needs C'(1+j)^4 <= e^{sqrt m/2} for all m >= max(j,n_0): for j <= n_0 it is C'(1+n_0)^4 <= e^{sqrt n_0/2}; for j > n_0 it is C'(1+j)^4 <= e^{sqrt j/2}. **Both hold for all j once n_0 is large depending on C' only** (`c7`: for C' = 10^24 the value n_0 = 37,980 suffices).
6. *Total bound.* The change of the full norm in step j is <= C_0e^{-j sqrt(m_j)/2}; the sum over j is < C_0. Projections do not increase the norm. So \|\|B\|\| <= 2C_0 at all steps. (The projection removed at step 1 can have size C_0; this is harmless.)
7. *Remainder.* After step j = m the violating part of grade exactly m is <= C_0e^{-m^{3/2}/2}. Steps j > m do not project grade m, but their generators (grades >= j > m) change it through brackets with terms of grade m, by at most C_0 sum_{j>m}e^{-j^{3/2}/2} <= Ce^{-cm^{3/2}}. OK. So m successive divisions give e^{-cm^{3/2}}.
8. *Limit of the maps.* Each pullback e^{T_j} is Id plus an operator of norm <= C beta_j^{-2}\|\|G_j\|\| between consecutive radii, a summable sequence. The products converge on a common ball in both orders, so T and T^{-1} exist, are analytic, and are inverse to each other. The moment inequality is applied once to the final series, not at each step, so no constant is multiplied infinitely often.
9. *Axis.* Each generator has >= 2 transverse letters, so the axis is fixed pointwise and mixed derivatives vanish there. The transverse derivative on the axis is a product of exponentials of matrices with summable starred norms. For the spatial generator: L\|G\| <= C and L^2\|G\| <= C imply that it is starred.
10. *Reality, symplecticity, symmetries.* B real means coeff(conjugate monomial) = conj(coeff). Delta is odd under conjugation, \|Delta\| > D_m and the grade are even, so iP_>/Delta is real. The conditions are invariant under phase rotation, translation, y -> -y. Each flow preserves the pairing of two variations (symmetry of the Hessian); uniform convergence of the derivatives passes it to the limit.

### 4.3 The expansion (8.4) by induction on d
Rescaled by t^2 (t = 1/L) the field equation for a sublist l with net charge q and old momentum p has the multiplier d_sigma(l)-2t sigma(l.c)p+O(t^2). The cubic term has order 2+sum b_{sigma_r}(l^{(r)}) with
b_sigma(l) = \|l\|\_1+\|q-sigma\|-1; the difference to b_sigma(l) is even and >= 0. So for the first correction only partitions with equality count, where every factor has charge equal to its sign. For such factors the induction hypothesis gives the correction factor
1-t sum_{list r}(s_i/c_i)D^{-1}(\|W_o\|^2-M_o); the three sums add up to the full sum, independently of the partition. The term with p acts on the constant leading term and vanishes. Division by d_sigma(l) reproduces the recursion of the leading coefficient. Start: d = 1, vacant column.
Exact resonances d_sigma(l) = 0: the coefficient is a rational function of the ratios with poles only at c_i = 0, c_i = c_j, so the identity extends. This matters, because the core has s.c = s.c^2 = o(1).
Conjugate field: conj(D^{-1}f) = -D^{-1}conj(f), and the signs s_i are reversed; the two changes cancel. OK. Exact check `c2` (d = 1,3,5; both signs; old letters; also at the exactly resonant core): (exact-predicted)L^{d+1} is bounded for L = 10^3,...,10^6; for (8.5), d = 2,4,6, (exact-predicted)L^{d-1} is bounded.

### 4.4 Lemma 8.2
* A gap > 2L^eta has an endpoint of modulus > L^eta: at most 2A large gaps. Groups are separated by ratios >= H = 20(D_0+1); inside a group the ratio is <= H^{2A}; so 2L^eta <= M_{k+1} <= 2H^{2A}L^eta.
* rho_j = m_j/(HM_{j+1}) >= 1. For a difference whose first group is j: rho_j...rho_{i-1}M_i <= m_jH^{j-i}, so the later terms add up to <= (D_0+1)m_j/(H-1) < m_j/18, and the numerator is <= rho_j...rho_k <= m_j/(HM_{k+1}). Hence each inverse difference is <= 1 on the polydisc, and the coefficient is <= C^{D_0} there.
* Order of vanishing at tau_j = 0: leading multiplier sum l_aL_a^2-sigma(sum l_aL_a)^2; it vanishes identically only if all nonzero clusters have count 0, or exactly one has count sigma and the others 0 (the mixed terms exclude two nonzero counts; the square term is l_a-sigma l_a^2). In these two cases the claimed order is 0.
 Otherwise induction on degree and Taylor order with 2+sum_r(sum_a\|l_a^{(r)}\|-1) >= sum_a\|l_a\|-1. Shifts and mass carry tau_j^2 and keep the counts. Extension from generic integers by rationality.
* Cuts with M_{j+1} < M/(2(D_0+1)), M = L^{1-o(1)}: every distinguished label is alone in its cluster and not in the cluster of 0. Hence order >= d-1 (field), >= d-2 (density). Product of the radii from the first such cut: (M_{j_\*}/M_{k+1})H^{-(k-j_\*+1)}prod(m_j/M_j) >= L^{1-eta-o(1)}, because log H = O(log N) = o(log L).
* Extra factor: on the cuts with m_j > 2Z_0 all other letters lie in the cluster of 0; the leading term of (8.4) has no old letters, so one more power. The product of these radii is >= L^{1-o(1)}/max(L^eta,Z_0): if the next group is large its maximum is <= 2Z_0H^{2A}, otherwise use M_{k+1}. If there is no such cut, then Z_0 >= L^{1-o(1)} and the factor is L^{o(1)}.
* The Schwarz lemma in each variable (maximum principle) gives the bound at tau = 1. OK.
* Tests `c4`: 1498 exact orders of vanishing (never below the claimed bound, equality occurs), 5994 sizes for random lists with labels up to 10^9 and L = 10^6 (always within the bound).

### 4.5 Which lists are retained (l.4428-4467)
List = three letters of the triple and axial letters of cost <= 1.06n/F(n). Discarded: O(e^{-1.06n/F}) = o(g_ne^{-2n^{.7}}) since F = o(log n). x = 0, G = Delta+g_0 = 0 with g_0 = -Delta, \|g_0\| <= D_m = e^{O(sqrt n)} <= e^{n/F^{80}}, y = 0. Prop. 5.2(ii) with D = 0, r = F^{-80}, cut j_0 in [n/4,n/3]:
* first alternative: x = xi_v, impossible because xi_v is not 0;
* second alternative with an extra core site: x = that site, not 0, impossible;
* so all upper cores are whole and all upper class counts vanish after the substitution. No upper class can be an axial input: it costs >= .3n/4 = .075n > 1.06n/F. Hence sum_i l_i[e_i]+[e] = 0. In a forest a nontrivial combination of rows leaves a leaf with nonzero count, so the total multiplier is -1 on e and 0 on every other row.
 Each whole upper core with nonzero count contains its weak letter, cost >= .97(n/4)/F(n) = .2425n/F. One weak letter of step n costs .97n/F and leaves .09n/F. So exactly one core is present, with count -1: a single copy i of e.
* Interchanged donor heights: same height sum, same sum of squares, same grades, so the same list of possibilities and the same Delta.

### 4.6 The tuning list (l.4470-4502)
After extracting the 13 core letters, terms of remaining cost > 100log P are O(P^{-100}). A fixed nonzero label of index >= N/4 costs >= cN/F(N), more than 100log P = O(N/F^3); so none is left (k_* has assigned index <= n_0/10 < N/4). Residual list (signs reversed) minus the designated tuning list has momentum p'_i-p'_i = 0 and cost
<= 100log P+dB log Q <= N'F(N')^{10}. By (6.6) no tuning block N' >= N has a net count: the tuning counts are exactly the designated ones, up to matched pairs. The pure packet has Delta = 0, core cost (.97+12/5000)n/F = .9724n/F and tuning cost dB(log Q)/2, so it is retained.

### 4.7 The coefficient K_i, by hand
1. *Order 3.* For W = sum z_ae^{iax}+W_3+..., i W_t = -W_xx+(\|W\|^2-2M)W, i z_a' = a^2z_a+...: the coefficient of z_{p1}z_{p2}conj(z_v), p1 different from p2, satisfies [p1^2+p2^2-v^2-(p1+p2-v)^2]c = 2, and the bracket is -2(p1-v)(p2-v). So c = -1/((p1-v)(p2-v)) = (5.1) with h = 1 (two orders, factor -1/2).
2. *Five letters* (-1,3,4\|1,5), factor (-1/2)^2 = 1/4, sum over the middle positive entry and the 4 orders of the others:
 middle -1: (1/12)(-1/2-1/6-1/6-1/2) = -1/9; middle 3: (-1/4)(1/2-1/18-1/18+1/2) = -2/9; middle 4: (-1/3)(1/4-1/12-1/12+1/4) = -1/9. Times 1/4: -1/36, -1/18, -1/36. **W(c) = -1/9.** Moments -1+3+4-1-5 = 0, 1+9+16-1-25 = 0. **sum s_a/c_a = -1+1/3+1/4-1-1/5 = -97/60.** As in the text.
 The insertion of a pair (x+u,x) has residue W(c)sum s_a/(x-c_a) at u = 0; J(1\|-1) = 1, first moment 2, inverse-square sum 0; residue of J under insertion J sum t_i/(x-v_i). All verified (hand and `c1`). So both constants stay nonzero for 13 entries and for all tuning lengths.
3. *Core extraction.* By (8.4) with L = P the coefficient of the core in W is P^{-12}W(c)(1-P^{-1}(sum s_a/c_a)D^{-1}(\|W_o\|^2-M_o))+...; the constant has momentum 0, but the residual list has momentum p'\_i, not 0. So the coefficient is
 P^{-13}(p'\_i)^{-1}(-W(c)sum s_a/c_a)[\|W_o\|^2]\_{p'\_i}. By (8.5) with L = Q the tuning list in \|W_o\|^2 has the coefficient Q^{-(d-2)}J(v).
4. *Factor 2.* Transverse head: C_3 = int Wbar w w wbar+c.c., the two orders of the donors give 2conj(W). Horizontal head: (1/2)int Wbar^2w^2; donors give 2, the derivative of Wbar^2 in conj(z_{xi_c}) gives 2 conj(f_{xi_c})e^{-i xi_c x}Wbar, total 2conj(f)Wbar with f = 1+O(R_n^{-1+o(1)}).
5. Hence **K_i = 2P^{-13}Q^{-(d-1)}(-W(c)sum s_a/c_a)J(v)/(p'\_i/Q)**, which is (6.10); p'\_i/Q is close to sum t_iv_i, not 0. The monomial is conj(Z^{beta_i}).
6. *Computer check of the complete packet (`c3`).* For distinct labels without matched pairs the coefficient of W is *exactly* W(list) (`c1`: equality with the direct recursion from the equation for h = 1,2,3). So the packet coefficient can be evaluated without any expansion. With prescribed moments p_e = 7, g_e = -31, cores of 5 and of 13 entries
 (the 13 entries built by four insertions as in Section 5: W(c) = -0.0465955..., sum s/c = -1.3131340...) and tuning lists of 2, 4, 6 entries, P up to 10^14, Q up to 10^4: exact/K_i = 1+kappa Q/P with kappa between -21.2 and 3.5; for example 0.99999999788 for 13 core and 4 tuning letters, P = 10^14, Q = 10^4.
7. *Other letters (`c5`).* Packet times \|z_0\|^2 or \|z_3\|^2: relative size O(Q^{-2}); packet times z_2conj(z_{-1}): O(Q^{-1}). So the fixed amplitude eps_0 at 0 gives no factor 1+O(eps_0^2). This is important, since (6.11) divides by K_i. Horizontal head: factor 1+const*P/xi_c.

*Errors (l.4527-4651).* All exponents recomputed:
| step | bound | conditions |
|---|---|---|
| a letter > P^alpha besides the core, at most A letters > P^eta | P^{-12(1-eta)+o(1)}sup_{Z_0>P^alpha}min(1,Z_0/P)Z_0^{-1.96} <= P^{-13-.96alpha+12eta+o(1)} <= P^{-13-alpha/2} | alpha = 1/100, eta < alpha/(10(d_0+1)); two large letters exist because the residual sum is O_B(Q) |
| more than A letters > P^eta | P^{-.98eta(A-d_0)} <= P^{-101} | choice of A |
| remainder of (8.4) | P^{-14(1-alpha)}, i.e. P^{-.86} after the factor P^{13} | - |
| a letter > Q^{alpha'} besides the tuning list, at most A' letters > Q^{eta'} | Q^{-(d-2)+(d-2)eta'-.98alpha'+o(1)} <= Q^{-(d-2)-alpha'/2} | alpha' = 1/(100(d+1)), eta' = alpha'/(20(d+1)) |
| more than A' such letters | Q^{-(d+1)} | .98eta'(A'-d) > d+1 |
| remainder of (8.5) | Q^{-(d-1)(1-alpha')} <= Q^{-(d-2)-alpha'/2} | (d-1)(1-alpha') >= d-2+alpha'/2 since d alpha' < 1/100 |
| radii | \|b_i\|r_n^{12} <= C_Bg_nn^CP^{13}Q^{(B+1)d-1}; tuning radii Q^{-Bd}; 1/p'_i = O_B(Q^{-1}); total power of Q: (B+1)d-1-Bd-1-(d-2)-alpha'/2 = -alpha'/2 | (6.10), (6.11) |

So the errors are g_nP^{-alpha/2+o(1)} and C_Bg_nn^CQ^{-alpha'/2}, both <= g_ne^{-2n^{.7}} because log P_N and alpha'log Q_N are N^{1-o(1)}. Lower core blocks (positions up to P_N^{1/4+o(1)} > P^alpha) are covered by the first line of the table, not by (8.4).

### 4.8 The two transformations do not change the retained coefficient (l.4653-4745), written out
"Retained": momentum 0, \|Delta\| <= D_m, axial letters other than a horizontal head of cost <= 1.06n/F (hence of size R_n^{o(1)}), degree <= (2N)^2. Delta depends on the monomial only, so projections act on collected coefficients.

*Transverse degrees.* A contraction in w of degrees p, q gives p+q-2, an axial contraction p+q; degree 1 does not occur. So a term of degree 3 (transverse head) contains exactly one trilinear factor and otherwise matrices on its legs; a term of degree 2 (horizontal head) is a product of matrices; in both cases a first bracket with H_0 or with h-h_0 is possible.
*Frequencies.* Every matrix changes the horizontal frequency by the sum of its axial inputs. Only the matrix that contains the horizontal head has a large shift. Going inward from both ends, every intermediate frequency is within R_n^{o(1)} of xi_a or xi_b (or xi_c for a transverse head), hence comparable to R_n.
*Spatial step.*
 (i) {H_0,G} on a retained monomial = -(Delta/Delta_w)Q_c: factor <= D_mR_n^{-1}. (ii) {h-h_0,G}: G times bounded shifts, O(R_n^{-1}). (iii) All other terms of degree 2 are products of >= 2 matrices in which at least one end factor is G, or products of G only; the end has a frequency comparable to R_n, gain R_n^{-1}. Brackets that begin with {H_0,G} use its bounded ordinary norm as one factor.
 (iv) Degree 3: C_3 with at least one leg multiplied by a G with a large endpoint. Total O(R_n^{-1+o(1)}).
*Kinetic step j.* {H_0,G_j} = -P_> and {h-h_0,G_j} consist of monomials with \|Delta\| > D_m (h-h_0 only adds action pairs, which change neither Delta nor the grade): not retained, for transverse degree 2 and 3. All other terms of degree 2 contain >= 2 matrices, one of them without the horizontal head;
 all other terms of degree 3 contain >= 1 matrix (no head among the axial letters). This matrix has both endpoints comparable to R_n and light letters, so (7.1) with theta = .98 and \|\|Z\|\|\_{A^{.98}} <= c_0 give R_n^{-.98}. The other factors are bounded in ordinary norm. Choice of the factor: (a+1)^2, absorbed by the geometric series.
*Number of steps.* A matrix keeps \|y\|, so all transverse letters of the factors have the absolute heights of the triple; G_j has only grades >= j; hence j <= n+6. Total C n R_n^{-.98} <= R_n^{-.9} = 2^{-.45n} = o(g_ne^{-n^{.7}}). OK.
*Why this is needed:* the transformation is only O(1) close to the identity in norm, and g_n is exponentially small in n/F(n); only the gain in the horizontal frequency makes the comparison possible.
*Exact check at the lowest order (`c8`).* For the monomials conj(z_{p1})conj(z_{p2})z_v w_aw_b conj(z_R) (horizontal head) and conj(z_{p1})conj(z_{p2})z_v w_aw_b conj(w_c) (transverse head) with full kinetic difference 0, I summed all contractions of the spatial step and of one kinetic step (cutoffs 10^2, 10^4) for R = 10^3,...,10^10.
 The leading coefficient 2conj(W)\_3 is unchanged; the spatial step changes it by (const+o(1))/R, the kinetic step by O(R^{-2}). (Heights in the samples are chosen as real numbers with rational squares and products; the bracket identities do not use integrality.) Both are within the bound O(R_n^{-.9}).

### 4.9 The moving frame (l.4747-4796)
i(d/dt)U_c = C_eU_aU_b+...; with (8.13) the factor of copy i is -iK_iconj(b^{beta_i})exp(it[\|k_c\|^2-\|k_a\|^2-\|k_b\|^2+sum s_ak_{i,a}^2+sum t_aq_{i,a}^2+sum s_achi+sum t_achi+1_{nu_c=1}chi_{xi_c}]); the kinetic part is -g_e+g_e = 0; the rest is zeta_{n,l}t by (6.12).
By (6.11), conj(b_i)r_n^{12}S_N^d = i lambda_ik_{e,l}/K_i, so -iK_iconj(b^{beta_i}) = lambda_ik_{e,l}(1+O(dQ_N^{-1/2})). Sum over the copies (sum lambda_i = 1), then over l; normalisation f_e = 2T_nA_nk_e/sqrt(nu_anu_bnu_c). Error of (8.3) times T_nA_n <= C/g_n: n^Ce^{-n^{.7}} <= e^{-n^{.65}}. Phases: \|e^{i theta}-1\| <= (d_0+d+1)sup\|phi\|.
Donor equations: the Hamiltonian contains C_eU_aU_bconj(U_c)+conj(C_e)conj(U_aU_b)U_c. So if u_c' = k u_au_b with k = -iC_e (times the phase), then u_a' = -i conj(C_e)u_cconj(u_b) = -conj(k)u_cconj(u_b), as in (3.2). OK.

### 4.10 Lemma B.1
* *Divisors.* 0 < \|n-m\| <= L/2 forces the same sign and \|n+m\| >= L; so \|Delta_w\| = \|n^2-m^2\| >= L\|n-m\| (y cancels). Anomalous: \|k\|^2+\|k'\|^2 >= L^2. G has no ordinary diagonal.
* *Q-Q_c.* A removed input \|p\| > L gives <p> >= 1+L; \|n-m\| > L/2 gives L <= 2d prod<p_a>; n = m gives V_0 = 0. OK.
* *{h,G}.* The truncated list rotates with its own shifts and solves the circle equation; d_t\|W\|^2 = -2d_xIm(Wbar W_x) (checked symbolically). One factor \|n-m\| cancels against the divisor, the other derivative costs sum\|p_a\| <= min(dL, d prod<p_a>): bounds d and d prod<p_a>/L. Anomalous: (sum\|p_a\|)^2/L^2 <= min(d^2, d^2prod<p_a>/L).
 Difference of the full and the truncated shifts: a bounded multiplier that keeps all letters of G. OK.
* *Commutators off the ordinary diagonal.* Larger endpoint in G: divisor. Otherwise intermediate frequency >= half of the larger one: divisor of G there. Otherwise the other factor has a displacement >= half: weights. OK.
* *Ordinary diagonal.* Two anomalous factors: L^{-2}. Two ordinary factors: direct computation gives -2 sum_lV_lV_{-l}/((n+l)^2-n^2); for \|l\| <= \|n\|/4 and inputs <= \|n\|/2 the window and the cutoff admit both l and -l, and 1/(l^2+2nl)+1/(l^2-2nl) = 2/(l^2-4n^2). Otherwise one power from the weights and one from G. OK.
 `c6`: n^2 times the quartic part of the ordinary diagonal converges (to 4 in the samples), while a single unpaired term is of size 1/n.
* *All terms of transverse degree 2.* First order: Q+{H_w,G}+{h,G} = (Q-Q_c)+{h,G}. Second order: {Q,G}-(1/2){Q_c,G}+(1/2){{h,G},G}. Higher: products of starred matrices. All starred. Ordinary norm of {H_0,G} = -Q_c+{h,G}-{h-h_0,G}: finite. OK.

## 5. Interfaces

### (i) Taken from other parts (exact form needed)

| From | Needed | Used at |
|---|---|---|
| F: Prop. A.1 (l.7741) | Psi canonical, mass preserving, real analytic on a fixed l^1 ball; ordered coefficients of Psi^{+-1} and chi <= C^d; every ordered coefficient is a sum of products of inverse differences of *distinct labels of the monomial*, total numerical weight C^d, the same expression for all labels with the same coincidences (labels may be complexified) | 3790-3819, 4284-4329, 4360-4363, 8915-8917 |
| F: Prop. A.2 (l.8501), (A.13) l.8519, (A.14) l.8544 | vanishing order b_sigma(l); leading coefficient W_sigma(c) without old letters; remainder C(K_o\|t\|/eta)^j for \|t\| <= eta/(4K_o); vacant column f_n = 1-(2n)^{-1}D^{-1}V+O((K_o/n)^2) | 4161-4252, 4512-4522 |
| B: patches l.2009-2050, 3170-3205 | W(c), sum s_a/c_a, J(v), sum t_iv_i not 0; entries distinct, nonzero, fixed relative distance from class and k_* ratios | 4538-4543, 4623-4648 |
| B: moments l.1878, 1887, 2184 | core moments p_e-p'_i, g_e-g'_i; \|p'_i\| comparable to Q_N (constants depending on B_N) | 4485, 4573, 4643 |
| B: Prop. 5.2(ii) l.2543-2567 | with x = y = D = 0, p_0 = 0, g_0 = -Delta, budget nF^{20}, r = F^{-80}, cut in [n/4,n/3] | 4443-4454 |
| A: Lemma 2.1 l.809 | at most k_0 rows of index >= m have acyclic incidence graph | 4455-4461 |
| B: (6.6) l.3240 | no zero horizontal sum of cost <= N'F(N')^{10} with highest uncancelled tuning block N' and all fixed nonzero labels of index < N'/4 | 4488-4492 |
| B: l.3319-3325 | copies in a block are Q_N omega_N^{1/3}/2 apart, c_BQ_N within a copy; omega_N^{1/3} = Q_N^{-o(1)} | 4588-4592 |
| B: Prop. 6.1, (6.11), (6.12) | weak amplitude, frequency fit, tuning radii S_N(1+O(Q_N^{-1/2})) | 4626-4634, 4776-4780 |
| B: Section 4 | (4.1), (4.3), (4.5), order of the choices l.1811-1855 | 4084 ff., 4438-4442 |
| A: l.662, l.742-747, (3.1), (3.2), l.1744-1763 | the first coordinates of the three sites of every row are nonzero and of size R_n (used for the gain R_n^{-.98}); T_nA_ng_n <= C; grades of the classes of step n in [n-1,n+6]; Fourier degree n^{10}, error e^{-n^3} | 4431, 4736-4741, 4782-4792 |

*Comparison with the reports (read 17:08 UTC).* Part F (CHECKED, NO GAP) states Props. A.1, A.2 as verified in the form needed here, including the dependence on coincidences only. Part A (CHECKED, NO GAP) confirms its items. Part B (CHECKED, NO GAP) confirms the seven rows marked B above and quotes
the same uses (l.4103-4119, 4176, 4243-4252, 4441-4445, 4486-4495, 4588, 4625, 4632, 4777-4785); its radii S_N(1+O(Q_N^{-1})) are better than needed. Its remark that the surviving class in Prop. 5.2(ii) can be k_\* for low cuts does not matter here: the cut is above the index of k_\*, and x = 0 excludes k_\* anyway.
So no input of this part is open. I did not check the proofs in Parts A, B, F myself, except the constants that determine K_i (4.7). Part E needs from Part C exactly the statements in (ii). Part D's report was still in progress; its uses of this part were compared with the text itself.

### (ii) Supplied to other parts, compared with the quotations

| Supplied (form verified) | Quoted at | Agrees? |
|---|---|---|
| T, T^{-1}: canonical, real, identity on the axis, no mixed derivative on the axis, ordered bounds, any fixed number of marks | 5206, 6729-6757, 7318-7343, 7452-7465 | yes |
| P: \|Delta\| <= e^{sqrt m}; R <= e^{-cm^{3/2}}; m = minimum grade over all transverse letters *including the output*; at least two transverse letters | 5231-5238, 5255-5262, 5549-5552, 6350-6357, 6429-6442, 6915-6933 | yes |
| (7.1) with theta = .98: row and column sums \<x>^{-.98}, ordinary diagonal \<x>^{-1.96}, derivative at p costs <p>^{.98}; entries with a large displacement gain through the weights | 5474-5481, 5558-5559, 5979-5987, 6735-6738, 6926-6933, 7547-7562 | yes |
| (8.1) and the rule "cost > M costs e^{-M}", any fixed number of marks | 5148, 5551, 6350, 6380, 6431 | yes |
| Prop. 8.1 for the actual, reflected and interchanged triples, uniformly on the lists of l.4084-4099 (also with entries set to zero) | 5569, 5706-5717, 5774-5779, 6464 | yes |
| (8.14), error e^{-n^{.65}}+n^Csup\|phi\|, phi real, the same carrier phase for interchanged heights; donor coefficients by reality | 5570-5583, 5708, 5777, 6466-6474; Part A l.4757 | yes |

Two uses that I checked separately. (a) Lemma 10.2 (l.5529) applies Prop. 8.1 with the horizontal amplitudes of the trial; this is an admissible list. (b) L.6464 (interchanged heights): allowed, see 4.5; coefficients of the head amplitude come from differentiating in the head, which is how C_e is defined.
Part E lists as needed from Part C exactly: Prop. 7.1, the consequence with theta = .98, Prop. 8.1 with interchanged heights, (8.14), (8.1). All are covered.

## 6. Parameter list of this part

Order: r_0, C_0, c_0, c of Prop. 7.1 (absolute) -> eps_0, eps_*, eps small (inside the ball of Prop. 7.1) -> patches, d(B), all constants for fixed B -> starting thresholds of B_N -> C_N -> F -> n_0. No circular dependence found: Prop. 7.1 needs only "n_0 large depending on absolute constants".

| inequality | where |
|---|---|
| sum beta_j < r_0/4; C'(1+j)^4 <= e^{sqrt m/2} for m >= max(j,n_0) | 3976-3996 |
| .3 < (log 2)/2 = .3466; 1/5000 < 1/1000; .97 < .98; tuning cost B(log Q)/2 against radius Q^{-B}; .02 < (log 2)/20 = .0347 | 4108-4112 |
| .97+12/5000 = .9724 < 1.06; 1.06-.97 = .09 < .97/4 = .2425; .3/4 = .075 > 1.06/F (F > 14.2) | 4450-4467, 4501 |
| .06n/F(n) >= 2n^{.7}+C log n; n/F^{80} >= C sqrt n; both from F = o(log n) | 4436, 4447 |
| log P_N = N(log 2)/F(N)^3+O(1); 100log P_N < cN/F(N), i.e. F(N)^2 larger than about 1.4*10^6 (strong core letters cost j/(5000F(j))) | 4479-4482 |
| (B_N+1)d(B_N)log Q_N = o(log P_N) (from C_N >= (1+B_N+d)^{100}, B_N >= U(2N)^{10000}); 100log P_N+dB log Q_N <= N'F(N')^{10} for N' >= N | 4490, 4634 |
| alpha = 1/100, eta < alpha/(10(d_0+1)), .98eta(A-d_0) > 101 | 4530-4548 |
| alpha' = 1/(100(d+1)), eta' = alpha'/(20(d+1)), .98eta'(A'-d) > d+1; 0 < eta, eta' < 1/4 | 4593-4614 |
| P eta_c > 4(P^alpha+2) and Q eta_v > 4(Q^{alpha'}+2) with the separation constants eta_c, eta_v of the patches (eta_v depends on B) | (8.4), (8.5) |
| **uniformity in d = d(B_N):** log C(B_N)+2A'(B_N)log(20((2N)^2+1))+C log N+2n^{.7} <= (alpha'(B_N)/10)log Q_N, where A'(B) <= C(d+1)^3 | 4258-4260, 4602-4651 |
| D_m <= e^{sqrt(n+6)}; R_n^{-.9} = 2^{-.45n} << e^{-n/F-n^{.7}} | 4688, 4742 |
| dQ_N^{-1/2} <= e^{-n^{.65}}; n^Ce^{-n^{.7}} <= e^{-n^{.65}}; T_nA_ng_n <= C | 4761-4790 |

The line in bold is the only place where an exponent that tends to 0 (alpha' ~ 1/(100d(B_N))) must beat constants that depend on B_N. The text covers it by the convention of l.1815-1821. It holds with much room: C(B_N), d(B_N), C_N are N^{o(1)}, hence the left side is N^{o(1)}+2n^{.7}, while log Q_N = N^{1-o(1)}.

## 7. Computations (`part-C-scripts/`)

| Script | Content | Result |
|---|---|---|
| `axial.py` | library: exact Taylor coefficients of W = Psi(z) from the equation itself, independent of the formulas of the paper (valid up to one matched pair) | - |
| `c1_leading.py` | (5.1) against the recursion, five-entry core, residues, J, identity (A.16) | all equal |
| `c2_expansions.py` | (8.4) for d = 1,3,5, both signs, with old letters, action pair, exactly resonant core; (8.5) for d = 2,4,6 | errors of the claimed order |
| `c3_packet.py` | complete packets with prescribed moments, cores of 5 and 13, tuning 2, 4, 6 (ball arithmetic) | exact/K_i = 1+O(Q/P) |
| `c4_gaps.py` | Lemma 8.2: orders of vanishing (1498 exact tests), sizes (5994 lists) | no violation |
| `c5_extra.py` | packet with further letters; horizontal head | O(1/Q), O(1/Q^2); factor 1+O(P/xi_c) |
| `c6_transform.py` | bracket signs, (7.6) through three brackets, continuity equation, diagonal cancellation | all true |
| `c7_iteration.py` | scalar inequalities of the iteration | hold for all j once n_0 is large |
| `c8_comparison.py` | change of the coefficient of a triple with three light letters in the spatial step and in one kinetic step, both kinds of heads | leading coefficient unchanged; change O(1/R) and O(1/R^2) |

These are exact or rigorous for the listed samples; they prove nothing for general lists.

## 8. Attempts to break the argument

1. *Constants multiplied over infinitely many steps.* Not present: radii lose a summable amount, generators are summable even after the factor (1+j)^4, moments are distributed once at the end. OK.
2. *Generators of high grade act on terms of low grade.* They do; this is accounted for (4.2, item 7) and is of size e^{-j^{3/2}/2}. OK.
3. *Low-grade generators act on high grades.* The bracket then has low grade, so it does not enter (7.7) at grade m. OK.
4. *Loss of the pure packet.* Delta = 0 for the pure packet, so no step removes it. OK.
5. *An O(1) factor 1+O(eps_0^2) in K_i from the fixed sites, lower cores, or class amplitudes.* It would destroy the fit (6.11), because K_i is a fixed real number there. Excluded by the structure of (8.4), (8.5): the leading terms contain no old letters. Confirmed exactly (`c2`, `c5`). OK.
6. *Leading resonance.* s.c = s.c^2 = o(1) makes the leading divisor of the core small. No division by it occurs in the final formulas (rationality); tested at the exactly resonant core. OK.
7. *Large extra letters* (larger than P or Q, up to e^{O(n/F)}), several of them, matched pairs at distinguished sites, repeated letters. Covered by Lemma 8.2 with net counts and by the .98 moments; tested. OK.
8. *Second copy of the same row, other harmonics, other rows, reflected rows.* Excluded by the cost of the second weak letter, .2425 > .09. OK.
9. *Horizontal head inside a matrix product.* The factor with the head has no decay, but then another factor is free of it; the only one-factor terms are first brackets, which are not retained (kinetic) or carry Delta/Delta_w (spatial). OK.
10. *Unbounded H_0.* Appears only inside the first bracket, which is bounded (-P_>, or l.8963-8967). OK.
11. *Order of quantifiers.* The constants in Prop. 8.1 do not depend on n; the o(1) for d = d(B_N) are uniform through the thresholds (Section 6). F(n_0) must be large numerically (above 1.2*10^3, Section 6); this is allowed since n_0 is chosen last. OK.

I found no way to break these sections.

## 9. Remarks on wording (no change of a statement)

1. L.4528-4537: "the other variables of size at most P^alpha" - letters of lower cores can have size up to P^{1/4+o(1)}; they are treated in l.4530-4568, not by (8.4). One sentence would help.
2. L.4490: the subtracted tuning list costs dB(log Q)/2; the text uses the larger dB log Q. Harmless.
3. L.4258-4260 and 4614-4616: the uniformity for d = d(B_N) should be written as an inequality (bold line in Section 6).
4. L.4653-4745: the argument is correct but very short for its importance; 4.8 lists all terms (for both transverse degrees and both kinds of heads).
5. L.4005: "The projections removed are summable": the first one can have norm C_0, only the later ones are small.
6. The letter T denotes the bracket operator (l.3872), the time unit T_n and the map script T.

## 10. Coverage

Lines 3713-4797 and 8807-8980 are covered completely; nothing is left open in this part. Not checked by me: the proofs of the statements in Section 5(i), except the constants that enter K_i.
