# P218: hostile audit of Theorem G (all modes, every power p >= 1, every nonconstant real analytic nonlinearity f(|u|^2)u)

22 December 2026, from 18:24 UTC (end time: last line). Auditor: an AI agent. No person has checked this text or the proof.

Audited version: `audit8/CONSTRUCTOR5-section13-all-powers-frozen-1830.md`, sha256 `b6e47cfe694f9b576061706f602b064f6f790ddfbae33267fc4add6f1255ca95` (159 lines): all of it.
It is written as a list of changes to Sections 11 and 12 of the same author. It also uses Sections 1, 2 and 10. I audited all of these earlier today (`AUDIT5.md`, `AUDIT5D.md`, `AUDIT5E.md`, `AUDIT7.md`) and found no error there. As a help I used the overview of the constants (`CONSTRUCTOR5-section15-constants-overview.md`).
Facts from outside: (P5) for tuples of length <= 2J+2, and (P2)-(P4) for statement (i).

Own scripts, outputs and log: folder `audit8b/`.

I have not read other files `AUDIT8-*`, and not `CONSTRUCTOR4.md`, `CONSTRUCTOR6.md`, `AUDIT4*.md`, `AUDIT5B.md`, `AUDIT5D-KAM.md`, `AUDIT6.md`, `AUDIT7-KAM.md`, `BLIND8.md`, or Sections 14, 16 and 17.

STATUS: FINAL. (New compared with the first version of 18:53 UTC: a third reading of 13.1 to 13.9; the two-stage test 5.8. The verdict, the list of changes and the public sentence are the same.)

## 0. Verdict

**VALID WITH MINOR FIXES**, given the facts from outside.

I followed every formula of 13.1 to 13.9 by hand, read the section a second time with a list of possible errors, and a third time after the first verdict. I also read Section 12 once more, line by line, to see whether p = 1 is used in a place that the list of changes does not mention. I found no error and no gap. The fixes are missing sentences (Section 7). They do not change the proof.

The heart of the result is right: as a function of ONE small action I_{n_0}, the frequency omega_n contains I_{n_0}^p with the coefficient lam (p+1-p delta_{nn_0}) sum_x psi_n(x)^2 psi_{n_0}(x)^{2p}. All terms of lower degree disappear in a difference quotient of order p. I derived the coefficient again and confirmed (13.5) on complete tori for p = 2 and p = 3, also with two shell modes in resonance (5.2 to 5.4). The new main idea for p >= 2, statement (c1), I tested by carrying out two stages of the scheme in polynomial algebra (5.8).

Theorem G contains Theorem F (p = 1, with other constants). For small hopping it answers the question on almost-periodic solutions that Bourgain and Wang left open in 2008, for their own equation, with every p >= 1.

## 1. The claim as stated

f is real analytic near 0, f(t) = lam t^p + O(t^{p+1}), lam != 0, p in {1,2,3,...}. The equation is

(13.1) i du_x/dt = eps (Delta u)_x + V_x u_x + f(|u_x|^2) u_x on Z^d.

**Theorem G.** Theorem F holds for (13.1) with the same text. Only A = A(beta,p) depends now also on p, and L(V) also on f. A constant f(0) != 0 can be put into V. So every nonconstant f that is analytic near 0 is covered, in particular lam |u|^{2p} u for every integer p >= 1.

In short: for 0 < |eps| <= eps_0(d,D_0,V_*), every beta in (0,1), almost every V and all large L = 2^i there is an orthonormal basis (psi_n) of l^2(Z^d), exponentially close to the basis of all eigenfunctions of H = eps Delta + V. For most tau in [1,2]^S (measure >= 1-L^{-1/2}) there is an invariant torus on which EVERY mode n has the action rho_n = tau_n exp(-R_{m(n)}^beta) > 0 and its own frequency omega_n. The frequencies are independent over the integers, the solutions are Bohr almost periodic, and the torus is homeomorphic to T^S.

## 2. What does it answer?

| Text | Theorem G |
|---|---|
| Bourgain and Wang, J. Eur. Math. Soc. 10 (2008), (1.1) and (1.14): i u_t = (eps Delta + V)u + delta \|u\|^{2p} u, p in N^+, 0 < eps, delta << 1, V i.i.d. with a bounded density of bounded support | The same equation, the same p, the same type of potential. delta != 0 is arbitrary, the solutions are small. By the scaling v = rho_1^{-1/2} u one can also take actions in [1,2] in the first ring and delta = lam rho_1^p |
| The same paper, end of Section 1: "the present method, as it stands, does not yet extend to a construction of almost-periodic solutions. [...] In order to construct almost-periodic solutions, we will need more information on the spectrum of the linear operator H = eps Delta + V" | **Answered for small hopping**, for every p >= 1. For sparse tori this was already Theorem A. New is: all modes. The "information on the spectrum" is (P5) |
| Bourgain, Illinois J. Math. 50 (2006), p. 184, problem (b), third item, for (1.1) (cubic, d = 1) | Answered for small hopping by Theorem F, contained here |
| The same problem for (1.2), models with finite range interactions | **Not answered.** (13.3) needs an on-site nonlinearity, the same at all sites |
| The question (1.4) of Bourgain and Wang: does u(t) stay localized for ALL data in l^2? | Only for the data on the constructed tori |

Where it is weak:
1. |eps| <= eps_0 with a very small eps_0, as in Theorem F: eps_0 = e^{-10}(2d(1+4D_0))^{-2}, which is 1.3e-6 for d = 1 and V uniform on [-1,1].
2. The solutions are even smaller than in Theorem F. For d = 1, beta = 1/2 the constants give the largest action 10^(-10^56) for p = 1, 10^(-10^65) for p = 2 and 10^(-10^71) for p = 3 (orders of magnitude, 5.7).
3. Existence only. Nothing follows for typical data, stability or spreading.
4. p is an integer and f is analytic. Powers |u|^{2p} with a non-integer p are not covered.
5. The null set of V depends on eps, beta and f. L(V) depends on f too.

## 3. Step-by-step check (the eight places of the order)

### Place 1: (13.2), (13.3), higher terms of f

1. **(13.2). OK.** In (sum a_nq_n)^{p+1} the monomial prod q_n^{gam_n} has the coefficient ((p+1)!/gam!) prod a_n^{gam_n}. The terms with alpha = beta are the squares. The power I_{n_0}^p in dZ_0/dI_n can only come from gam = p e_{n_0}+e_n. This gives (p+1)^2/(p+1) = p+1 for n != n_0. For n = n_0 it gives 1/(p+1), and the derivative of I_{n_0}^{p+1} gives p+1; so the coefficient is 1 = p+1-p.
2. **(13.3). OK.** Sum over n and exchange the sums over n and x. Hoelder: 1 = sum psi^2 <= (sum psi^{2p+2})^{1/(p+1)} |supp|^{p/(p+1)}, so T_{n_0n_0} >= |supp|^{-p}.
3. **Higher terms g_i t^i, i >= p+2 (question in the order). OK.** They enter in two ways.
   - With at least p+1 of the new small actions. They are <= rho^{p+0.9}.
   - With I_{n_0}^p and additional OLD actions. So they do change the coefficient of I_{n_0}^p, but only by a factor that is an old action, <= rho_{q-1}^{0.7}. This is inside the error rho_q^p rho_{q-1}^{0.55} of (13.5).
   - The much larger actions of the stages before q-1 do not appear in the terms of degree 2p+2 that contain only the waiting modes (a in out_m). This is the last statement of Prop. 38(e): these terms come from the sites of the new ring only.

   Numbers: for f = t^2+3t^3 the deviation of the coefficients is linear in the actions. When all actions are halved twice it is 0.54, 0.27, 0.13 in the column of the old mode and at most 0.032, 0.016, 0.008 in the columns of the new modes. For f = t^p it is of order I_old^p (5.2).

### Place 2: Lemma 36, Lemma 23' and the norm |.|^*

4. **(a). OK.** Leibniz rule for divided differences; the sums over i factorize.
5. **(b). OK.** sig_i <= a + a|F|^* sig_{i-1} gives sig_p <= a sum_{i<=p} (a|F|^*)^i <= a(1+a|F|^*)^p. The part with Lip_V is <= a + a^2 Lip_V(F), which is smaller.
6. **(c), (d). OK.** (c): sum_h binom(i,h) 2^{i-h} = 3^i. (d): 2p+1 parts of equal measure, one point in every second part; two points are at least |E|/(2p+1) apart. E may be any measurable set, also a Cantor set. This is a form of a known lemma of Pyartli (Section 6).
7. **Arbitrary parameter sets. OK.** All divided differences are taken at points of Pi. The proofs of (a) and (b) use only subsets of the same p+1 points. When Pi becomes smaller, the norms do not increase. No extension of the functions is needed.
8. **Every operation is covered. OK.** I went through Sections 2, 11, 12 and 13:

| Operation | Why the dependence on the parameters is controlled |
|---|---|
| Sums, products, brackets, Lie series, substitution of the linear map Rot | (a): the coefficients are polynomials or convergent series in the old coefficients |
| Division by k.omega+j.Omega | (b); the factor (W_k/gam)^{p+1} (3Q(1+\|k\|))^p is paid by the strips |
| Cauchy estimates in theta, y, z | They are estimates of majorants with positive coefficients; the parameters do not take part |
| Eigenvectors and eigenvalues of the shell block | Lemma 23': contour integral and Neumann series, both by (a) |
| Square root P_c(a_c,a_c)^{-1/2} | Power series around a number that does not depend on tau |
| Opening, (rho tau_c+y_c)^{1/2} | Binomial series; \|(rho tau_c)^{1/2-i}\|^* <= C_p(1+i)^p rho^{1/2-i} |

9. **Lemma 23'. OK.** The term of first order, by partial integration, is sum_a D_a eta_c^0(a)^2. The factor R^C is needed: in my test with a smallest gap 0.03 the quotient |eta-eta^0|^*/del is about 10 and stays bounded as del -> 0 (5.6).
10. **One sentence is missing** (measurability, first required change).

### Place 3: the spread norm

11. **Lemma 37. OK, for both kinds of brackets.** In {q_n, conj q_n} the common value is h(n). In {theta_l, y_l} it is 0, because h := 0 for theta_l and for y_l. Two sets with a common value have max-min of the union <= sum of the two max-min. The variables of the result are among those of the two factors. Lemma 5 is proved with majorants, so the factor e^{sp} passes through.
12. **(13.6). OK, with room.** If no shell mode occurs, or if h(x) = 0, then even sp+g <= 2 Sig (needed: 4 Sig). It uses that there are at least 2i-2 >= 2 factors besides the two chosen ones. If h(x) > 0 and a shell mode of the inner boundary occurs, then sp+g <= 3 ell_{m+1}, and its factor e^{-R_{m+1}/2} is much smaller. 200000 random monomials: 5.6.
13. **Class (C). OK.** An inactive variable is new. So by (b') the degree is >= 2p+2, and since j <= 2p+1 the monomial contains some y_l or some opened q_c. There h = 0, and h >= ell_{m+1}/2 for the inactive one. So sp >= ell_{m+1}/2, and e^{-ell_{m+1}/2} beats all powers of 1/rho_{m+1}. This is simpler than the weight w^{3/2} of Section 12 and works for every number of factors.

### Place 4: Prop. 38, the normal form around the torus

14. **Which degrees feel which generator. OK.** A bracket with chi_D changes the degree D'' into D''+D-2. For the degrees <= 2p+2 one needs D'' <= 2p+4-D <= 2p+1, and there K^(D) contains only old variables. For D >= 2p+2 the degree is >= 2p+3. This proves (b') and the last statement of (e). In the test 5.8 not one monomial of degree <= 2p+1 contains a pure ring mode.
15. **Why the lower degrees are harmless. OK.** By (c1) the terms of degree 3,...,2p+1 with |l| <= 1 are functions of the actions, up to rho_m^{M/2}. The rotation keeps this up to e^{-ell_m}, because an active z_a is +-q_{c(a)} up to e^{-ell_m} and c is injective. So in these degrees only the tiny rest is removed. The recursion for kap_D is right (one step costs at most rho_m^{-P_0-1}), and |chi_D| <= rho_m^{M/4} r follows from M/2-2p(P_0+1)-2pb_0 >= M/4 (266 >= 150 for p = 1, 2284 >= 1200 for p = 2).
16. **Losses of the main induction. OK.** Division costs rho_m^{-P_0-0.1}, P_0 = (p+1)(p+2) = (p+1) times the exponent of the threshold. The smaller radius gives rho_m^{b_0(D-2)}. The exponent that remains is 3.85, and 3.5 is needed.
17. **(e). OK.** The removed parts K'_D contain no terms with k = 0, alpha = beta. The coefficients of X_{2p+2} are <= rho_m^{246} for p = 1 (more for larger p). The monomials that were already removed at stage m (𝒜_1, 𝒜_2) consist of active variables with alpha != beta, and after the rotation they still have alpha' != beta' up to e^{-ell_m}. Test for p = 1, 2, 3 at eps = 0.1: their contribution to C_{nn_0} is at most 7e-5 (ell = 4), 2e-7 (ell = 6), 9e-9 (ell = 8). If one removed the monomials with inactive variables too, the error would be 7e-3 to 8e-3 with a resonant pair and about 2e-3 without one, for every ell (5.5). So the distinction active/inactive is needed, and it is made in the right way.
18. **Monomials with |l| >= 2. OK.** They are never removed and nothing is claimed about them, also in the degrees 4,...,2p+1. They have degree >= 4 and go to class (A). Their brackets with chi_D are inside kap_D.

### Place 5: Lemma 39

19. **Classes. OK.** They are disjoint and complete. In class (E) the degree is >= 2J+3, |l| <= 1, j <= 2p+1, so nu >= 2J-2p, and 0.38(2J-2p) >= 3.7M.
20. **(c). OK. This is the central point.** d_n is a sum of terms const (rho tau)^gam, and the constants do not depend on the new tau. If |gam| <= p and gam != p e_{n_0}, the degree in tau_{n_0} is < p, so the p-th difference quotient is zero. The term gam = p e_{n_0} gives rho^p C_{nn_0}. The terms with |gam| >= p+1 are <= (3rho/r_f^2)^{p+1} R^C <= rho^{p+0.9}. For n in out_{m+1} there are no terms with |gam| < p by (b'); this gives |d_n|^* <= rho^{p-0.04}, which is needed at the next stage (item 23).
21. **(b), the induction closes. OK.** I derived the three statements again.
   - (c1): low degrees come only from (D), and these are functions of the actions, because the normal form was made BEFORE the opening. In the test 5.8 every step of this normal form lowers the forbidden monomials by the factor rho^p. The rest is <= rho^{2M}, the KAM steps change it by <= rho^{0.84M}, and rho^{M/2} is needed.
   - (c2), l in S^(m+1): the coefficient of I_l in (lam/(p+1))|psi_lq_l+v|^{2p+2} is lam(p+1)psi_l^2|v|^{2p}. For old l it is 0 on both sides.
   - (c3): only monomials without opened variables count, up to rho^{0.76}, since two opened factors are needed if theta_c is absent.

### Place 6: Prop. 40 and 41

22. **Dichotomy. OK.** If all |D_x| <= kap/(3.9|Bh_q|^p), then the bracket in (13.9) is >= kap|Bh_q|^{-p}(p-(p+1)/3.9). This number is 0.487 for p = 1 and grows with p. The normal modes in j enter only through D_x. Test on chains with a resonant pair: 186 vectors k with small speeds; the measured difference quotient is >= 2.4 (p = 1), 12 (p = 2), 46 (p = 3) times kap/5^p, and the claim is 1/3 (5.4).
23. **(13.5) for shell modes. OK.** The error of second order is R^C del^2 <= rho_m^{2p-0.1-0.05}, and rho_m^{p+0.8} is needed. For p = 1 this is 1.85 >= 1.8. It works because |delta_m(a)|^* <= rho_m^{p-0.05} for a in out_m.
24. **Later stages. OK.** |Delta^p delta_{q''}(n)| <= rho_{q''}^{0.9} <= rho_q^{p+1} rho_{q''}^{1/2} for q'' > q, because A^beta is huge.
25. **Measure. OK.** delta/c <= R^C rho_m^{p+2}/(rho_m^pW_k), so |E| <= R^C rho_m^{2/p} W_k^{-1/p}. The power 1/p is the reason for W_k = (...)^p, and sum_k W_k^{-1/p} <= 2. The sum over j and over the steps costs R_{m+1}^C, and rho_m^{2/p} beats this for L >= L_0(p). The thresholds of the KAM steps are <= 2rho_m^{2p^2(p+2)}.
26. rho_{q-1} in (13.5) is needed only for q >= 1, since S^(0) is empty. OK.

### Place 7: constants

27. **No circle. OK.** p -> P_0, b_0, M, J -> A -> N -> (P5) for tuples up to 2J+2 -> kap_2 -> kap_3 -> kap_1 -> kap_0 -> L_0 (depends also on f and eps) -> L(V).
28. **All exponents recomputed** with exact fractions for p = 1,...,12: 48 conditions for each p, no failure (5.1). The tightest ones for p = 1, 2:

| Quantity | p = 1 | p = 2 | Needed |
|---|---|---|---|
| 2J+2 (length of the tuples in (P5)) | 6002 | 48002 | |
| r_f = rho_m^{2Jb_0+2} | rho_m^{60002} | rho_m^{768002} | >= rho_{m+1}^{1/(10^4p)}: equality up to rounding |
| (13.8) | 3.85 | 3.85 | >= 3.5 |
| second order in (13.5), exponent of rho_m | 1.85 | 3.85 | >= p+0.8 |
| class (E): 0.38(2J-2p) | 2279 | 18238 | >= 3.7M = 2220, 17760 |
| alternative (tau): p-(p+1)/3.9 | 0.487 | 1.23 | >= 0.48 |
| eh_N | rho_{m+2}^{5990} | rho_{m+2}^{47990} | <= rho_{m+2}^{9M}, 9M = 5400, 43200 |

### Place 8: 13.9

29. **chi_* and dd_m. OK.** For D <= 2p+1 one has rho_m^{M/4} r_*, for D >= 2p+2 at least (r_*/r_f)^{2p}. Both are <= rho_m^{M/5} rho_{m+1}^{1/2}/2. In 12.7 only rho_{q-1}^{100} is used, and M/5 >= 120, 0.89M >= 534.
30. **Independence and injectivity. OK.** rho_m^{p+2}/W_k beats |k| rho_{m+1}^{0.9} for m large (k fixed). f(|u|^2)u is locally Lipschitz on the set of small u in l^2.

### Is the list of changes complete?

31. **OK.** The places where Section 12 uses p = 1 are: the quartic form in K, (E_m)(c), (12.2), (12.4), the class j >= 4, the threshold rho_m^3, the numbers 200, 250, 300, 310, 2000, Lemma 28(c), Prop. 30(c)(e), Lemma 31, Prop. 33, Prop. 34. All are replaced in Section 13. Prop. 29, Lemma 32, 12.7 and 12.8 (linear) stay as they are.

## 4. Attempts to break it

| Attempt | What happens |
|---|---|
| The derivative of k.omega in tau_{n_0} vanishes somewhere (possible for p >= 2) | True, and allowed. Only the difference quotient of order p is used. The price is the power 1/p in the measure |
| Lower terms of the old torus, such as rho_mI_cI_{c'} for p = 2, are much larger than I^p | They are linear in the new action (p = 2), so the second difference quotient does not see them. Test: I_old = 6e-2, I_new = 1e-3, p = 3: omega_1 moves by 15 I_new^3 when I_2 is doubled, and the third difference quotient is right up to 3e-6 (5.3) |
| Lower terms that are NOT functions of the actions, of size rho_m^{p-1} | They would be fatal (divisors rho_m^{p+2}). (c1) excludes them, and (c1) is reproduced (items 15, 21; test 5.8) |
| The exceptional set of tau is a wild set | Lemma 36(d) holds for every measurable set |
| Two shell modes in resonance (V_2-V_3 much smaller than eps) | Complete tori exist for p = 2, 3, with the predicted coefficients 0.254, 0.744 (p = 2) and 0.129, 0.499 (p = 3) (5.2) |
| f with f(0) != 0 | f(0) is added to V. The bound D_0 stays, V_* becomes V_*+\|f(0)\| (change 6) |
| f flat or not analytic (exp(-1/t), \|u\|^{2p} with p not an integer) | No finite p, respectively no expansion in q, conj q. The proof stops at 13.1 |
| Coefficients lam_x that depend on x | Not claimed. If they change sign, T_{n_0n_0} can vanish |
| p -> infinity | A, L_0 and 1/(largest action) grow. The statement is for fixed p |
| Finite range interactions | (13.3) uses the product form sum_x psi_n^2 psi_{n_0}^{2p}. The proof stops there |
| lam = 0 | The equation is linear; L_0 -> infinity as lam -> 0. No contradiction |

The proof does not prove too much.

## 5. Computations (one core, scripts and outputs in `audit8b/`)

1. `paramsG.py`. 48 conditions on the exponents of 13.2 to 13.9 with exact fractions, p = 1 to 12. No failure.
2. `torusG.py`. Complete tori with five frequencies on a chain of 5 sites, ring 1 = {1,2}, ring 2 = {3,4,5}, for f = t^2, t^3, t^2+3t^3, t^3+3t^4, with prescribed actions. p-th difference quotients of all omega_n in all I_{n_0} (p+1 points of [1,2]) minus lam(p+1-p delta)T^(p), maximum over n, n_0:

| Case | p = 2, I_old = .04, .02, .01 | p = 3, I_old = .12, .06, .03 |
|---|---|---|
| f = t^p, shell resonance (V_2-V_3 = 0.004, eps = 0.02) | 2.3e-4, 5.7e-5, 1.4e-5 | 8.0e-4, 1.0e-4, 1.3e-5 |
| f = t^p, no resonance (eps = 0.03) | 4.8e-5, 1.2e-5, 3.0e-6 | 3.5e-4, 4.5e-5, 5.6e-6 |
| f = t^p+3t^{p+1}, columns of the new modes, both cases | 3.2e-2, 1.6e-2, 8.1e-3 | 1.3e-1, 6.5e-2, 3.2e-2 |
| f = t^p+3t^{p+1}, column of the old mode, both cases | 0.54, 0.27, 0.13 | 2.2, 1.1, 0.54 |

   (T^(p) formed with the eigenfunctions of H; with psi_n the difference levels off at 2e-5 to 9e-5, the size of psi_n^2-phi_n^2.)
3. `torusG2.py`. (1) Strong hierarchy: I_old = 2e-2, I_new = 2e-5 (p = 2) and I_old = 6e-2, I_new = 1e-3 (p = 3): errors <= 4e-6. (2) For p = 2 all second differences in all pairs (I_a,I_b), 75 numbers, against the coefficients of Z_0: error 3.3e-4, 8.2e-5, 2.0e-5 when the actions are halved. (3) New actions between 2e-12 and 9e-12 next to an old one of size 0.04 (p = 2) or 0.12 (p = 3): the coefficient of <psi_n,U> at e^{-i theta_n} is I_n^{1/2} up to 3e-7, although the forced part of the shell modes is up to 100 I_n^{1/2}. (4) Direct integration of the equation up to t = 2000: 2e-10 (p = 2), 6e-7 (p = 3), 4e-9 (f = t^2+3t^3). (5) 60 random potentials for p = 2 and for p = 3: a torus in all cases; error of the coefficients: median 7e-5 and 9e-5, maximum 2.0e-2 and 1.4e-2 (near resonances; the actions 0.01 and 0.03 are far above the sizes of the theorem).
4. `torusG3.py`. 40 chains with |V_2-V_3| <= 1e-3, eps = 0.02: the alternative (tau) of Prop. 40 on complete tori (item 22). In 9 cases for p = 1 and in one case for p = 2 my iteration for the torus did not converge (the actions there are not small against the gap); they are not counted.
5. `rotG.py`. Prop. 38(e) after the rotation, with the monomials of 𝒜_1 and 𝒜_2 removed before (item 17).
6. `lemmasG.py`. Lemma 36 on random finite sets with smooth and rough functions, p = 1 to 4: the quotients (left side)/(right side) are at most 0.89 (a), 0.82 (b), 1.00 (c), 0.33 (d). Lemma 23' for p = 2, 3: the remainder divided by del^2 stays between 1.9 and 3.6 for del from 0.4 to 0.01. (13.6) and Lemma 37 on 200000 random monomials each.
7. `sizesG.py`. Orders of magnitude of L_0 and of the largest action (Section 2). For d = 1, beta = 1/2: L_0 = 10^95 to 10^101 (p = 1), 10^110 to 10^116 (p = 2), 10^120 to 10^126 (p = 3).
8. `schemeG.py`, `schemeG2.py`, `schemeG_floor.py`. Two stages of the scheme for one fixed tau, in polynomial algebra with my own code: normal form in the active modes, opening of mode 1, KAM steps, rotation of the shell block, normal form around the torus. Chains of 6 sites, eps = 0.02, resonant and non-resonant shell.
   - **(c1).** p = 2, two active waiting modes. The largest coefficient with k = 0, alpha != beta in degree 4, if the first normal form has 0, 1, 2 steps:

     | | 0 steps | 1 step | 2 steps |
     |---|---|---|---|
     | rho = 1e-2 | 8.2e-7 | 3.4e-10 | 7.6e-14 |
     | rho = 1e-3 | 8.2e-8 | 3.4e-13 | 7.6e-19 |
     | rho = 1e-2, the two modes in resonance | 3.8e-5 | 2.3e-8 | 8.5e-12 |
     | rho = 1e-3, the two modes in resonance | 3.8e-6 | 2.3e-11 | 8.5e-17 |

     These are the powers rho, rho^3, rho^5: each step gains rho^p, as the proof says. The allowed terms (rho I_cI_{c'}) have the size rho.
   - **(c2), (c3)** (with at least one step). Errors <= 4.7e-4 rho for f = t^p and 2.7e-3 rho for f = t^2+3t^3 (allowed: rho^{0.75}).
   - **(b').** No bad monomial for p = 2 and p = 3.
   - **(e)** (with at least one step). Errors <= 1.2e-4 rho for f = t^p (with one active waiting mode 3.0e-3 rho^2 for p = 2 and 5.3e-3 rho^3 for p = 3), 8.0e-3 rho for f = t^2+3t^3 (allowed: rho^{0.6}).
   - **Class (C).** The inactive mode is not normalized. It puts a floor under (c1). The floor contains the coupling of the opened mode to the inactive mode (eps^2 here, e^{-ell/2} in the proof): it falls by the factors 32, 16, 8 in the degrees 3, 4, 5 when eps is halved.

These tests cannot reach the scales of the proof. They test identities, coefficients and exponents. In 5.8 the divisors are not small in comparison with rho.

## 6. Literature

- **Bourgain and Wang 2008**, pages 1 to 6 read again today: see Section 2. The theorem there has p in N^+.
- **The lemma on level sets.** Lemma 36(d) is a form of the lemma of A. S. Pyartli, Funct. Anal. Appl. 3 (1969), 303-306. In KAM theory it is used under a condition of Ruessmann type, for example J. Xu, J. You, Q. Qiu, Math. Z. 226 (1997), 375-387, Lemma 2.1: |g^(m)| >= d on an interval implies |{|g| <= h}| <= c h^{1/m}. Both should be quoted. New here is only the form with difference quotients on an arbitrary set.
- **J. Geng, Y. Sun, W.-M. Wang**, KAM theorem for discrete nonlinear random equations at fixed potential realizations, Potential Analysis 65 (2026) (abstract read): i u_t+(eps_n Delta+V)u+delta|u|^{2p}u = 0, p in N^+, a fixed V, the amplitudes as parameters, |eps_n| <= eps e^{-rho|n|}: the hopping decays in space, and the tori are finite dimensional. It should be quoted, because the amplitudes play the same role there for every p.
- **Full dimension with fixed hopping.** One more web search today (18:49 UTC) and the arXiv queries of this afternoon gave no earlier or parallel result. The reservation about Froehlich, Spencer and Wayne 1986 (`AUDIT7.md`, Section 6) stays: a person must read their Section 4.2 before the word "first" is used.
- **Numerical and heuristic forerunner:** Johansson, Kopidakis, Aubry, EPL 91 (2010) 50001 (cubic case).

## 7. Changes

**Required before publication (the proof does not change)**

1. **Measurability.** The new norm controls a function in ONE V_x or in ONE tau_n at a time. So the functions are no longer Lipschitz on Pi, and the argument "closed conditions on Lipschitz functions" of Section 12 is gone. Lemma 36(d) and Fubini need measurable sets. Add: the eigenvalues and eigenvectors of the finite blocks, the square roots and the inverses of the divisors are continuous on the parameter sets, and all series converge uniformly. So all coefficients and frequencies are continuous, Pi_+ is relatively closed in Pi, and all sets are Borel.
2. **(P5) and quantifiers.** (P5) is used for tuples of length up to 6002, 48002, 180002 for p = 1, 2, 3. Say that kap_2 and L_0 depend on p, and that the null set of V depends on eps, beta and f.
3. **One complete text.** Section 13 is a list of changes to Section 12, and Section 12 refers to Sections 2, 10 and 11. It took me three readings and all my notes of the day to check this, and a new reader cannot do it. The paper should prove Theorem G directly, with p general from the beginning. Then Theorem F is the case p = 1, and its separate proof can be dropped.
4. **The required changes of Theorem F stay** (`AUDIT7.md`, Section 7): simple spectrum before (P5); exact statements for (P5) and (P2)-(P4); the range next to the theorem; "first" only "to our knowledge" and after the check of Froehlich, Spencer and Wayne.

**Small corrections in the text**

5. Proof of Prop. 38: "By Lemma 28(b) (13.3)" means Section 13.3, not formula (13.3).
6. f(0) != 0: say "apply the theorem to V+f(0)". The density bound D_0 does not change, V_* becomes V_*+|f(0)|. By Section 15 one can take eps_0 = e^{-10}(2d(1+4D_0))^{-2}. This does not contain V_*, so eps_0 does not depend on f. The theorem writes eps_0(d,D_0,V_*); write eps_0(d,D_0). (The gauge transformation e^{-if(0)t} is not a good substitute: it changes k.omega by f(0) sum k_n, and (iii) could fail.)
7. 13.4: put sp := 0 for a monomial without variables. In (13.6) replace g by max(g,0), since for w = 1 the weight factor is 1.
8. (c1) and Prop. 38(b): say that monomials with |l| >= 2 are not restricted, also in the degrees 4,...,2p+1, and that they go to class (A) (item 18).
9. Double use of letters: M (constant and monomial), A (ratio, 𝒜_i, class (A)), gam (threshold and multi-index), C_{nn_0} and C.

**Recommended**

10. Quote Pyartli and Xu, You, Qiu for Lemma 36(d), and Geng, Sun, Wang for the amplitudes as parameters for every p.
11. Put remark 1 of 13.10 (why (c1) is needed) before the proof. It is the main new idea compared with p = 1.
12. Give the sizes of 5.7.

## 8. Public sentence that I accept

> For the random Schroedinger equation i u_t = (eps Delta + V)u + f(|u|^2)u on Z^d with small fixed hopping and any nonconstant real analytic f, in particular |u|^{2p}u for every integer p >= 1 (the equation of Bourgain and Wang), almost every potential admits arbitrarily small almost-periodic solutions on a full set of frequencies: every eigenfunction of the linear operator is excited and has its own frequency. The actions decay like a stretched exponential. For small hopping this answers the question on almost-periodic solutions that Bourgain and Wang left open in 2008, and the last item of problem (b) in Bourgain's survey of 2006 for his equation (1.1). His more general finite range models (1.2) stay open.

It must be accompanied by: "The proof, and the theorem on the eigenvalues of the linear operator that it uses, were written and checked by AI agents; no person has checked them. The hopping and the solutions must be extremely small, and nothing is said about typical initial data."

I do not accept:
- "solves Bourgain's problem (b)" or "solves the problem of Bourgain and Wang" without "small hopping" and "almost every potential";
- "for every hopping", "for every nonlinearity", "for general short range interactions";
- "the first ..." (Section 7, item 4);
- "answers the question (1.4) of Bourgain and Wang", "solutions stay localized", "no spreading", "stability", "nonlinear Anderson localization";
- "most initial data", "typical initial data", "positive measure" without saying: in the parameters tau in [1,2]^S;
- "the conjecture of Froehlich, Spencer and Wayne is proved".

## 9. Limits of this audit

- One AI auditor, who has also audited the earlier sections of the same author. A common blind spot is possible. A blind reconstruction of Prop. 38 and Lemma 39 by somebody who has not seen the text is worthwhile. If there is an error, I would look for it there.
- Theorem G depends on (P5), a theorem of another text of this project that no person has checked.
- Constants were followed as powers.
- The sizes in 5.7 use guesses for some constants. They are orders of magnitude.
- Literature: abstracts and search results only for the papers that are new in Section 6; pages 1 to 6 of Bourgain and Wang.

First verdict: 18:53 UTC, 22 December 2026. Final version: 19:07 UTC, 22 December 2026.
