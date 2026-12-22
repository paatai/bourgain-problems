# P218, audit 5C: hostile audit of Section 9, "Theorem C: given modes, almost every V, most small amplitudes"

Status: complete (22 December 2026, 15:23 UTC). Verdict in Section 6: VALID WITH MINOR FIXES.

Audited text: `audit5/CONSTRUCTOR5-section9-frozen-1500.md`,
sha256 617b7f038453c6313f54b1169aaed2416cf67b66eceaf83d178ade4524039009 (checked, correct).
Basis: Sections 1-5 of `audit5/CONSTRUCTOR5-frozen-1410.md`, which I audited in `AUDIT5B.md` (valid with minor fixes).
Independence: I did not open AUDIT5.md or any other audit or paper draft before this verdict.
Written by an AI agent (hostile referee). No human has checked this audit.

## 1. Claim as stated

Same equation, i u_t = eps Delta u + V u + lam |u|^{2p}u on Z^d, 0 < |eps| <= eps_0(d,D_0,V_*), p >= 1, lam real. A site j is *good for V* (j in J(V)) if
V_j = v_j(E) for an E with an exponentially small Green function of K_j = H_{Z^d\{j}} (condition (9.1)).

(i) P(j in J(V)) >= 1-C|eps|^{1/8}; every good j carries a simple eigenvalue E_j of H with a normalized eigenfunction phi_j close to delta_j.
(ii) For almost every V and *every* finite S = {j_1..j_b} in J(V): T_S = set of the actions rho in (0,1)^b for which there is an exact solution
u(t) = U(theta+t omega), U : T^b -> l^2 real analytic, omega rationally independent, with
|U(theta)_x - sum_i rho_i^{1/2}e^{-i theta_i}phi_{j_i}(x)| <= |rho|^{5/6}e^{-dist(x,S)/2} and |omega_i-E_{j_i}| <= |rho|^{1/3}. Then T_S has density 1 at rho = 0.

In short: for a.e. V every finite family of good modes can be excited, for most small amplitudes, with prescribed sites. eps_0 does not depend on b or S.

## 2. Does it answer the sheet's question

No, and the text does not say so. It has finitely many frequencies. It is a strengthening of Theorem B (sites given in advance instead of "first good candidate") and of the
theorem of Bourgain-Wang 2008 in the quantifiers. It is not needed for Theorem A.

## 3. Step-by-step check

### 3.1 Lemma 10 (one good site on the infinite lattice)

1. **(a) OK.** The columns of G_j are in l^2 (the polynomial grows in |x-j|, but for fixed y the exponential wins), K_j is bounded and self-adjoint: g(y) = <(K_j-E)G_j(.,y),g> = 0.
   G_j is *not* claimed to be a bounded operator; it need not be one, since E may lie in the (dense) spectrum of K_j. The proof uses only columns. Good.
2. **(b) OK.** G_j(E)G_j(E') converges absolutely and has l^2 columns; K_j-E has finite range, so it can be applied under the sum; both sides are mapped to (E-E')G_j(E'); uniqueness by (a). With
   (9.1): |f(E)-f(E')|_x <= C|eps|^{1/2}|E-E'|e^{-6|x-j|}. H psi = E psi at x != j and at j: OK. Simplicity: a second eigenvector could be chosen with g_j = 0 and would be an eigenvector of K_j. OK.
3. **(c) OK.** The bound E|I\G*_{j,n}| <= C|eps|^{1/8} is uniform in n, because the sum over (x,y) in Z^{2d} converges. If E is in G*_{j,n} for infinitely many n, a diagonal subsequence of the Green
   functions converges pointwise, (9.1) passes to the limit (finite range). So I\G*_j is contained in liminf(I\G*_{j,n}), and |liminf A_n| <= liminf|A_n| (Fatou). v_j = id+h with |h|, Lip(h) <= 1/2, extension to I as in Lemma 3(c). V_j is independent of K_j. OK.
4. **Measurability OK.** {(E,V) : E in G*_j(V)} is closed in I x [-V_*,V_*]^{Z^d} (compactness of the kernels, uniqueness), G_j is continuous on it, <chi,G_j chi> is a finite sum, so {V : j good} is the
   projection of a closed set along the compact set I: closed.
5. **(i) OK.** |E_j-V_j| <= C|eps|^{3/2}, |f_j| <= C|eps|^{3/4}e^{-7|x-j|}. (C contains 3^{4d+4}e^7; test c3 shows that the power 3/4 is attained at the edge of (9.1). So eps_0 is very small, but the statement is right.)

### 3.2 Lemma 11 (the parameters)

6. **(a) OK.** Here G*_{j_i} depends on the other V_{j_l}, so the parameters are *not* a coordinatewise change of variables as in Theorem A. The identity
   (xi_i-xi_i')<psi,psi'> = sum_l (V_{j_l}-V'_{j_l})psi_{j_l}psi'_{j_l} is exact; <psi,psi'> = 1+O(|eps|^{3/2}); off-diagonal terms O(|eps|^{3/2}e^{-14|j_l-j_i|}), summable over i with a constant
   independent of b. So V_S -> xi is bi-Lipschitz (constants <= 2) on the arbitrary set 𝒱. No structure of 𝒱 and no differentiability is used. OK.
7. **(b) OK.** K_{j_i}-xi_i for V and V' differ by a multiplication operator D with support {j_l} plus a constant, G-G' = GDG' by uniqueness; 8a+8b >= 6|x-j|+2(a+b) absorbs the polynomial. Orthogonality: different
   eigenvalues, because equal ones would give proportional eigenvectors, impossible as psi^{(i)}_{j_i} = 1 = psi^{(l)}_{j_l} and the other values are <= 1/2. OK.
8. **(c) OK.** A map with Lipschitz constant 2 for *one fixed norm* on R^b enlarges Lebesgue measure at most by 2^b (Hausdorff measure of that norm), also on an arbitrary set. For fixed V off S the set 𝒱 is compact and the
   map is a homeomorphism onto the compact set Xi, so images of Borel sets are Borel. Density of V_S <= D_0^b, independent of V off S. Factor (2D_0)^b correct.
   *Attack that fails:* for two excited neighbours in exact resonance the Jacobian of V_S -> xi vanishes (test c3: det = 0 at V_0 = V_1). But goodness forbids this: (V_1-E)G(1,1)+eps sum_y G(y,1) = 1 and (9.1) give |V_1-E| >= c|eps|^{1/4}, and there |det-1| <= C|eps|^{3/2}.

### 3.3 Lemma 12 (opening of all modes at once)

9. **The norm || ||_e. OK.** Submultiplicative in the three cases that are used (e^{4|x-j_i|} <= e^{4|x-j_k|}e^{4|j_k-j_i|}); (9.3) with sum_i e^{-|x-j_i|} <= C(d), independent of b; operator norm of a difference by Schur's test.
10. **Unitarity. OK.** s^2+F'^TF' = 1, 1-2g+g(1-s^2)g = 0 for g = (1+s)^{-1}, -s+1-(1-s^2)g = 0. Equal dimensions, so isometric = unitary.
11. **Errors of the truncation. OK.** Gr-diag(||psi^{(i)}||^2) = -sum_{x not in B}psi^{(i)}_xpsi^{(k)}_x = O(e^{-9l}) because |x-j_i| >= 3l/4 there; Rr has |x'-j_i| >= 3l/4+1, so O(e^{-9l/2}); M_1, M_2 <= e^{-3l} for l >= l_0(S);
    |Phi-phi| <= e^{-5l}. Lipschitz parts by Lemma 11(b). OK.
12. **Formula for M. OK**, derived again from the block form of H_B and confirmed with 120 digits (c1, deviation 1e-121). Every term has the form F'(...)F'^T, F'(...)X^T, F'(...)(H_{B'}F')^T, so (9.3) applies; H_{B'}F = F diag(xi)-eps XA+Rr. H_{B'} does not
    contain V_S. OK.

### 3.4 The scheme

13. **First map and (4.3) for m = 1. OK.** Boundary sites |x| = L are not in S (S in B(0,L/4)); the coupling of z_x with z_{x'} is split into Gam-type quadratic form and T correctly.
14. **|P_1|_{1,r,w} <= e_1 with all b modes opened at once. OK.** Weights in B and next to it are <= Ce^{(15/16)L}. T: e^{-3L} against at most two weights; the terms conj(z_y)z_{x'} have e^{-9L/4}e^{-3dist(y,S)}, only the weight of x' is
    not compensated. Y: now d|zeta_i|^2/dtheta = 0 does not help, since zeta_i conj(zeta_k) depends on theta; the text does not use it. Exponents of del in the four parts: p, p-1/2, p-1/4, p. So |Y| <= C_*del^{1/2} = C_*e_1^{4/3}. The exact norms
    in test c4 (two modes, also neighbours, ratio 1:0.05, both weights) show these exponents.
15. **(N1), (N2), later stages. OK.** M is Lipschitz in all of xi, not coordinate by coordinate, which is enough for (N1). H_{Lam_m\S} contains no V_{j_i}. b_m = b, e_{m+1} = e_m^2, n_m = 7. No further opening, new terms g(|z_x|^2) only.
16. **(9.4). OK.** Given V off S, the sets Pi_m, Pi_m^+ are functions of xi in Xi (tau fixed), and Lemma 11(c) turns their Lebesgue measure into probability. (2K+1)^b <= R_m because L_0 may depend on b. Sum <= 3L^{-8}. No union bound over sites is needed: S is fixed.

### 3.5 End of the proof

17. **(9.2). OK.** del^{1/2}dd_1 = 2del^{1/2+27/80} = 2del^{67/80}, and 67/80-5/6 = 1/240 > 0 pays for C_* and eta. The other errors are smaller: e_1^{1.8}del^{1/2}, e^{-5L}, r_1 dd_1, and outside Lam_1 e_1^{3.6} = del^{1.35}. |omega-xi| <= 20 del^{3/8}, 3/8 > 1/3.
18. **From the sequence L to all small del. OK.** L runs through *all* integers, so del_{L+1}/del_L = (L/(L+1))^{16 kap b/3} -> 1. (0,del)^b \ T_S is contained in del_L([0,1]^b \ T_L(V)): correct, since del <= del_L and tau in T_L(V) implies del_L tau in T_S. The part of the cube with some
    tau_i < eta has measure <= b eta. Chebyshev: P(S in J, bad measure > 1/L) <= L^{-6}, summable.
19. **"Almost every V, every finite S". OK.** One null set for every pair (S,eta), eta = 1/3,1/4,...: countable.
20. **Remark 1 (Lemma 7 without the cancellation). OK.** r^{-2}rho^{p+1} <= C rho^{p-1/2} <= C r^{2/3} <= Ce_m^{1.2}. This is simpler than the original argument and can replace it.
21. **Remark 2 OK.** 1/L = del_L^{3/(16 kap b)}.

**Result: no GAP, no ERROR.**

## 4. Computations (own scripts in `audit5b/`, one core)

| script | what is tested | result |
|---|---|---|
| `c1_lemma12.py` | Lemmas 10(b), 11(a), 12 with 120 digits: d = 1 (b = 1,2,3) and d = 2 (b = 2,3), neighbouring sites, eps = 1e-4, 1e-6, two different V_S | orthogonality, unitarity, formula for M: 1e-116 or better; the constants in all bounds of Lemma 12, with their Lipschitz parts, <= 5; M_1, M_2, Phi-phi far below e^{-3l}, e^{-5l} |
| `c2_given_sites.py` | (9.2) directly: d = 1, eps = 0.02, S = {0,1}, {0,1,3}, {0}, amplitude ratios 1:1, 1:0.03, 0.03:1; Newton for the Fourier coefficients (independent of the scheme) | residual <= 2e-17; error proportional to abs(rho)^{1.45..1.55} (claimed 5/6), at most 0.14 abs(rho)^{5/6}; omega-E proportional to abs(rho)^{1.00} (claimed 1/3); integration of the equation to T = 1000 agrees to 2e-10 |
| `c3_edge.py` | two excited neighbours at the edge of (9.1), eps = 1e-10 .. 1e-22 | constants independent of eps: the powers 3/4 (f_j) and 3/2 (Jacobian) are right and attained; without goodness the Jacobian degenerates |
| `c4_openall.py` | exact majorant norm of Y with two modes opened at once, p = 1 | exponents of del: 1, 1/2, 3/4, 1 as in step 14 |

## 5. Literature check (for Theorem C)

- Bourgain-Wang 2008 (read): sites fixed, V_S as parameter, amplitudes fixed and small, "X_eps of positive probability", Prob -> 1 as eps+delta -> 0. Remark 3 of the text describes it correctly.
- Liu-Wang, Theorem 1.1 (read): d = 1, any disorder, V in a set of probability >= 1-eps', sites far apart (10L <= |beta_k| <= L^3), amplitudes in a subset of [1,2]^b. Described correctly.
- **Missing in the comparison: J. Geng, Y. Sun, W.-M. Wang, "Quasiperiodic solutions to nonlinear random Schroedinger equations at fixed potential realizations", J. Math. Phys. 64 (2023) 032701** (abstract only; no preprint found). Same equation, Z^d,
  0 < eps, delta << 1: "We fix the random potential V in a good set. Then, we use small amplitudes as parameters to construct quasiperiodic solutions". **This is the nearest known result to Theorem C.** From the abstract, the difference can only be in the quantifiers
  (almost every V, eps_0 independent of b, all finite S at once, density 1). Somebody with access must compare the theorems before Theorem C is called new. Its follow-up (Potential Analysis 2026, doi 10.1007/s11118-026-10279-8) has hopping that decays with n.

## 6. Verdict

**VALID WITH MINOR FIXES.** Theorem C is proved, given Sections 1-5 (which I found valid). No mathematical step has to be changed.

### 6.1 The fixes

1. *Citation (most important).* Add Geng-Sun-Wang 2023 to Remark 3 and make the claim of novelty depend on a comparison with their theorem.
2. *kappa_1.* (4.4) is replaced by R_m^4 in Section 9. Then Q_m = R_m^{kap_1} needs kap_1 > 5d/2+4. If Theorem C is merged with the paper, whose value is kappa_1 = 3d+3, this **fails for d = 1 and d = 2**. Two ways out: kappa_1 = 3d+5, or keep R_m^2: then (9.4) is <= 3L^{-4}, Chebyshev gives
   3L^{-3}, and this is still summable, so R_m^4 is not needed at all.
3. *"b frequencies".* T_S does not guarantee that all b modes are present: if rho_i is below about |rho|^{5/3}, (9.2) cannot see the mode i. One sentence repairs it: <phi_{j_i},U(theta)> = rho_i^{1/2}e^{-i theta_i}+g_i, |g_i| <= 2|rho|^{5/6}, so the Fourier coefficient at omega_i is not 0 if
   rho_i > 4|rho|^{5/3}, and the set of the other rho has density 0.
4. *Null set.* It depends on (eps,lam,p). Say it.
5. *Measurability of T_L(V)* jointly in (V,tau): refer to the same paragraph as for Theorem A; add that xi(V_S) is continuous on the closed set {S in J(V)}.

### 6.2 Not covered

Sites outside J(V) (probability <= C|eps|^{1/8}); large eps; bounds uniform in b, S or V for the size of the admissible amplitudes; infinitely many given sites.

### 6.3 A sentence that I would accept in public

> For small hopping and for almost every potential, every finite family of "good" localized eigenfunctions of the Anderson model can be excited in the nonlinear random Schroedinger equation: for a set of small amplitudes of density one at 0 the linear solution continues to an exact quasi-periodic
> solution with the same number of frequencies. Each fixed site is good with probability at least 1-C|eps|^{1/8}. This refines the quantifiers of Bourgain-Wang (2008) and has to be compared with Geng-Sun-Wang (2023). The proof was written and checked by AI agents; no human expert has checked it yet.

### 6.4 Three most serious issues

1. The nearest earlier result (Geng-Sun-Wang 2023: same equation, fixed V, amplitudes as parameters) is not cited; novelty of Theorem C is open until it has been read.
2. kappa_1 = 3d+3 of the paper is not compatible with R_m^4 in (4.4) for d = 1, 2 (easy to repair, see 6.1.2).
3. The statement does not say that all b modes are really present (easy to repair, see 6.1.3).
