# Hostile audit A of P181 (Open Problem 4 of Bourgain-Brezis-Mironescu 2004)

Curated by Paata Ivanisvili

Auditor A, 22 December 2026. Objects: `audit/CONSTRUCTOR-frozen-1751.md` (sha256 930e71ab..., checked) and `audit/ADDENDA-frozen-1800.md` (sha256 6c8f22be..., checked).
FIRST VERDICT, written 18:30 UTC. The report of auditor B was not opened before this verdict was written.
Marks: OK / REMARK (wording, no effect on the proof) / GAP / ERROR.

## 0. Verdict

| Statement | Verdict | Severity of the worst finding |
|---|---|---|
| Theorem B (weighted energy up to the boundary) | **VALID** | remarks on wording only (R1-R3) |
| Theorem C (interior, minimizers), proof by Lemmas 6-8, (7.1), (7.2), Addendum A1 | **VALID** | none |
| [OP4] inequality, int abs(grad abs(u))^2 <= 3 int abs(grad w)^2 + C int V | **VALID** | none |
| Main Theorem (= positive answer to OP 4, with a bound linear in 1 + ‖g‖^2) | **VALID** | regularity of the boundary to be stated (R4) |
| A3 (one octave of the minimal energy) | **VALID** | none |

No gap and no error found. Every inequality was recomputed by hand, twice, the second time from the frozen text and not from my notes; the two numbers on which everything depends (the constant 6/pi^2 + 3/8 < 1 and
the leading term of the averaged competitor) were confirmed by independent computations. Confidence that the Main Theorem is true and proved by this text: about 97 %.

## 1. Claim as stated

G bounded domain in R^3 with smooth boundary, g in H^{1/2}(dG;S^1), w = harmonic extension, ‖g‖^2 = int_G abs(grad w)^2, V_eps(u) = (1-abs(u)^2)^2/(4 eps^2), e_eps = abs(grad u)^2/2 + V_eps.
Main Theorem: int_G abs(grad abs(u_eps))^2 + int_G V_eps(u_eps) <= C_G (1+‖g‖^2) for all g, all 0 < eps < 1, all minimizers u_eps in H^1_g.
Theorem B: int_G e_eps(u_eps)/log(2+d/eps) <= C_G (1+‖g‖^2).
Theorem C: u in H^1(B_R;R^2), abs(u) <= 1, minimizing for its trace, eps <= R/2: int_{B_{R/2}} V_eps(u) <= C E_eps(u;B_R)/log(R/eps), C absolute.

## 2. Does it answer the question?

| Sheet P181 (verbatim from BBM, p. 101) | Main Theorem |
|---|---|
| "OP 4. --- Let u_eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that abs(u_eps) is bounded in H^1(G)?" | For all g in H^{1/2}(dG;S^1), all eps in (0,1), all minimizers: int_G abs(grad abs(u_eps))^2 <= C_G (1+‖g‖^2). With abs(u_eps) <= 1 this is a bound in H^1(G). |

Yes. The functional is the same (BBM (1.10): (1/2) int abs(grad u)^2 + (1/(4 eps^2)) int (abs(u)^2-1)^2), G is the same (smooth bounded domain in R^3; BBM assume in addition that Omega = dG is simply connected, which is not needed),
"bounded" means as eps -> 0 for fixed g. The theorem gives more: uniformity in g, linear dependence on ‖g‖^2, and the bound of the potential. No hypothesis is added.

## 3. Step-by-step check

### Part I (Theorem B)

1. Step 1, stress tensor. OK. d_i T_ij = d_j V - Delta u . d_j u = 0 by the equation; T_ij nu_i nu_j = (abs(grad_tau u)^2 - abs(d_nu u)^2)/2 + V; T(h')-T(h) = int T_ij d_i nu_j; a level h' in (h_0/2,h_0) with int_{S_h'} e <= 2E/h_0.
   X' - T = int abs(d_nu u)^2 and X' + T = int abs(grad_tau u)^2 + 2V. Only interior regularity is used, nothing at dG. This equipartition is indispensable: without it the constant in (4e) would be at least 2 x 6/pi^2 > 1.
2. Step 2, Lemma 2.1. OK (1/r(y) <= 4 int abs(d_z w)^2). The map v_a: OK. Near dG it is a fixed Lipschitz function of w that is the identity on S^1, so it is in H^1 with trace g. (2.2): OK, with P(abs(w-a) < kap) <= C kap^2,
   abs(grad kap) <= kap/d for d > 8 eps, kap^2/eps^2 <= d^{-2} in both regimes. (2.3), (2.4): OK. (2.5): OK, log(2+d/eps) <= 2 max(s_*, log(d/eps)) for s_* >= 1.
3. Step 3.1, the density rho. OK. Jacobian s(1-cos phi), mass 1. I_1 = (2 s' F^2/pi) int_0^{s'} sig/s ds, I_2 = F^2/(pi (1-cos phi') s'^3) int_0^{s'} s sig ds. (3.1): OK, see R1.
4. Step 3.2. OK. Pi_a = id on S^1; for a = W - r e^{i beta} the mean over beta of abs(grad theta_a(W))^2 is abs(grad W)^2/(2r^2); so the leading term is (pi/2) rho(W) abs(grad W)^2 log(1/kap). Test a1 below confirms it.
5. Step 3.3, the competitor. OK. It is continuous across z = h - eps and equal to u on S_h, has the trace g, lies in H^1(G_h). A different a for each h is allowed, because each h is a separate comparison.
   Layer: abs(d_z u~)^2, abs(grad_tau u~)^2 and V(u~) recomputed; eps(1+k_h) <= h, so no k_h is left. Core: a core at x forces abs(U_h-1) >= c; measure C kap^2 and kap^2/eps^2 = h^{-2} give C m(h)/h.
   Main terms: (pi/2)(I_1/(h-eps) + (h-eps) I_2 abs(grad_tau U)^2) = F_1^2/h + h F_1^2/(4 sin^2(phi/2)) abs(grad_tau U)^2 up to 1 + small. This is (3.2), with C independent of C_*.
6. Step 4a. OK (Hardy on (0,h_1) for U - 1, and k_h >= log C_*).
7. Step 4b, Hardy's inequality with holes. OK. The gap J has length <= C eps^2 int_J V, so abs(f(be)-f(al)) <= C eps int_J (abs(d_z U)^2+V). f is Lipschitz on [z_0,h_1]; on Kset f' = (F_1 o arg U)' at density points.
   I <= a_0 + 2 (IP)^{1/2} gives I <= 4P + 2a_0. The boundary term: f(z_0)^2 <= C abs(U(y,z_0)-1)^2 in all three cases.
8. Steps 4c, 4d. OK.
9. Step 4e, the constant. OK. al^2 = 3/(2 pi^2), 4 al^2 + al^2 pi^2/4 = 6/pi^2 + 3/8 = 0.982927... With all correction factors written out (test a3): eta = 0.005, th = 10^-5, dl = 10^-3, C_* = 10^4, h_2 = 10^-5 and 10^-4 for the rest give q = 0.98876.
   The order of the choices (eta, th, dl, C_*, h_2) is consistent: every constant multiplying 1/log C_* or 1/C_* depends only on eta, th, dl. q does not depend on eps, g, u.
10. Step 5. OK. (Z s^{-c})' >= -c s^{-c-1} Err with c = 1/q; (5.1); the two Fubini steps; Z(T') <= CKT; (a) with s_1 = s_* e^{2C_1} (C_1 >= 1): X(s_*) <= CK; (b) int X s^{-2} ds <= CK uses c > 1. K enters linearly everywhere.
    For eps in [eps_G,1) Theorem B follows from (2.4).

### Theorem C (Lemmas 6-8, (7.1), (7.2), A1)

11. Lemma 6. OK. The three kinds of rays and the inner ball recomputed. Inner ball: if A <= c_0 r and abs(W) < 1/2 somewhere in B_{r'/2}, then abs(b) < 5/8, so abs(f) < 3/4 on at least half of the sphere and eps int V(f) >= c r^2/eps >= c r. Interpolation layer: C eps int_{dB_r} e.
12. Lemma 7. OK. int_0^infinity min(1/s,M)^2 ds = 2M; maximal theorem for p > 1; scaling checked.
13. Lemma 8. OK. F <= C k F'^{1/2} + C eps F' gives F' >= c F^2/k^2 or F' >= c F/eps; one of them on a set of measure >= 1/32.
14. (7.1), (7.2). OK. For the use of [BOS, Prop 2.3] one needs Theta(x,r) <= C k^2 <= (r/eps)^{a0} with r = eps^{1/4}/2: true for eps <= eps_0.
15. A1(a). OK. t^{-1} t^{(p-3)/p} = t^{-3/p}; the balls stay in B_{13/16}; eps k t^{-3} <= eps^{1/2}; C eps <= C E because E >= eps^{1/2} k. 2/p = 4/3 > 1.
16. A1(b). OK, with explicit constants: int A_j^2 >= (pi/6) q_j/t_j; int (sum_{j>=0} A_j)^2 <= 64 Q; hence Q <= 66 int A^{*2}. Random tests in a3: ratio between 1.07 and 1.8.
17. A1(c). OK. 9/16 + 1/32 = 19/32 < 5/8. J+1 >= k/8 for k >= 109.
18. A1, proof of Theorem C. OK. log t <= t; r Theta' >= (2/r) int_{B_r} V; N(x,rho_b) <= 2 N(y,2 rho_b); Besicovitch; 1/2 + rho_b <= 9/16.
    Minimality enters only through Lemma 6 (also in Lemma 8). This is where bundles of lines with opposite orientation are excluded, for which Theorem C is not expected.

### Part III, [OP4], A3

19. Part III. OK. On B(x_i,r_i): r_i <= d <= 3r_i, r_i/eps >= 2, log(2+3t) <= 3 log t for t >= 2. For d < 4 eps the weight is >= 1/log 6.
20. [OP4] inequality. OK (checked in the text of the earlier paper: test with (1-abs(u)^2)u, u = w + v, H^2 estimate, Gagliardo-Nirenberg). It holds for every solution with abs(u) <= 1 and does not use minimality.
21. A3. OK. E_eps(u_{2eps}) = e_{2eps} + 3 int V_{2eps}(u_{2eps}). It bounds the increment over one octave; it does NOT give e_eps = pi L log(1/eps) + O(1).

## 4. Theorems quoted from the literature, and their use

| Quoted | Used for | Quotation and hypotheses |
|---|---|---|
| [BOS, Thm 1.1] (Ann. SNS Pisa 4 (2005) 319-355) | only E < eps^{1/2} k, where the logarithm is <= log 3 | correct |
| [BOS, Prop 2.3] | V off the vorticity set, r = eps^{1/4}/2 | correct; r >= eps, distance to the boundary > eps^{1/2}, Theta <= (r/eps)^{a0} by Lemma 8 |
| [BOS, Prop 2.5, (2.8)] | monotonicity, r Theta' >= (2/r) int V | correct (their integrand is 2V) |
| [BOS, Thm 2.7] | clearing-out at r = eps^{1/4} | correct |
| [BOS, Thm 1.5] | only in the old proof (Step 8); not needed with A1 | correct |
| Hardy-Littlewood maximal theorem in L^{4/3}(R^3) and L^p(S^2), Besicovitch covering | A1, Lemma 7 | standard |
| Averaging over projections (Hardt-Kinderlehrer-Lin) | Steps 2, 3, Lemma 6 | proved in the text |
| Muckenhoupt-Wheeden / Wolff | A1(b) | proved in the text; only the name is quoted |
| Agmon-Douglis-Nirenberg / Grisvard H^2 estimate | [OP4] | correct for C^2 boundary |
| "it is tempting to believe ... for suitable energy ranges" [BOS, p. 323] | introduction | verbatim correct; their footnote 10: E <= eps^{-gamma}, 0 < gamma < 1 |

## 5. Attempts to break the statements

- Line at height h_0 above a flat wall with trace 1. X(h) = pi (2 log(h/eps) - log(h_0/eps)) per length violates (3.2) as soon as h/h_0 is large; it is not a minimizer (the wall repels). No contradiction.
- Many small dipoles in the data, at all scales. A dipole of size r contributes about r to ‖g‖^2, to the length of the lines and to int V. Sums stay comparable. No contradiction.
- g = e^{iNx} (dense data). Lines at height about 1/N or no lines at all; int V <= C N, ‖g‖^2 about N. No contradiction (tests a2).
- N parallel lines in a ball, up to N of order k. E is about N k + N^2, int V about N. Theorem C holds with room. More than C k lines are impossible inside (Lemma 8).
- Alternating bundles: energy about N k, int V about N; but such configurations are not minimal, so Theorem C says nothing about them.
- Lines of degree m > 1: V/E = 1/(2k) for each m. No contradiction.
- eps comparable to the size of the features of g: Lemma 2.1 and (2.2) are uniform down to d = 0. No contradiction.

## 6. Computations (audit/A/, one core)

- a1_competitor_average.py/.txt. Brute-force average over a of the energy of Pi_a^kap(W), core included, from the definition. The slope in log(1/kap) divided by F^2(phi)(1 + abs(zeta_y)^2/(4 sin^2(phi/2))) is 0.977-1.033 for eta = 0.1, th = 0.02,
  i.e. 1 + O(th); it is 0 for abs(zeta) = 0.90 < 1 - 4th. The remainder is bounded in kap. So the main terms of (3.2) are right, factor 2 and factor pi included.
- a2_minimizer2d.py/.txt. Minimizers in the strip (0,2) x (0,1), periodic in x, eps = 0.03, data g at z = 0 (one winding, dipoles, e^{2 pi i n x}, 4-12 windings with equal or alternating signs, 14 random data), four starting maps each.
  T(h) is constant in h up to discretization, as Step 1 says for a flat wall. With K_0 = int abs(grad w)^2: max int V/K_0 = 0.197, max int e/log(2+d/eps)/K_0 = 0.92; both ratios decrease for dense data. No sign of growth.
- a3_constants.py/.txt. The constant of (4e) with all corrections, and the discrete test of Proposition 9(b).
- a4_rerun_author_scripts.txt. checks.py, optF.py, profile.py rerun: identical output.

## 7. Remarks for the paper (none of them is a gap)

R1. In (3.1) the O(th) depends on eta (quotient of 1 - cos phi' and 1 - cos arg zeta near phi = eta). Harmless, th is chosen after eta; say it.
R2. C_* must satisfy 1/C_* < dist(supp rho, S^1)/2 (needed for kap = eps/h in 3.2). It is implied by the order of choices, but it should be written in 3.3.
R3. In the proof of Lemma 3.2 the integral runs from kap to 2, so log(2/kap); the difference goes into C abs(grad W)^2.
R4. State the regularity of dG that is used: C^3 is enough for Part I (d in C^3 near dG is not even needed; d in C^2, nu in C^1), C^2 for the H^2 estimate in [OP4]. "Smooth", as in BBM, is fine.
R5. C_G is not explicit in a useful way: s_1 = s_* exp(2 C_1) with s_* = log C_* and q = 0.99. Do not advertise the constant.
R6. The proof of Theorem B does not use dimension 3. It holds in every dimension N >= 2 (with the same proof); say so or leave it out, but do not claim the Main Theorem for other N without a check of A1 there.
R7. C_1 >= 1 should be assumed in Step 5(a).

## 8. Literature check (auditor A; short, 22 December 2026)

See Section 9 of this file for the list. Result: no later answer to OP 4, no statement of Theorem B or of Theorem C found. To be credited in the paper as near relatives: two-dimensional bounds of the potential for minimizers
(Bethuel-Brezis-Helein; Struwe; Mironescu; Sandier-Serfaty, book, Ch. 5), Laurain-Petrides (dimension 2, H^{1/2} data), Bethuel-Orlandi-Smets 2005 (interior, all solutions, with a logarithm), Chiron 2005 (boundary), Canevari-Fu-Wang 2026 (finite fundamental group).

## 9. Sources seen

(to be completed in the final version)

## 10. Label and public sentence

(final version: see below; first proposal)
Label: "answered positively (AI-generated proof, audited by AI, not refereed, not checked by a human)"; "verified" only after the blind reconstruction.
Sentence I accept: "For every smooth bounded domain G in R^3 there is a constant C_G such that for all g in H^{1/2}(dG;S^1) and all 0 < eps < 1 every minimizer u_eps of the Ginzburg-Landau energy with trace g satisfies
int_G abs(grad abs(u_eps))^2 + (1/(4 eps^2)) int_G (1-abs(u_eps)^2)^2 <= C_G (1 + abs(g)^2_{H^{1/2}}). This answers Open Problem 4 of Bourgain, Brezis and Mironescu (2004) positively."
Sentences that must not be used: "for all solutions" or "for critical points"; "the minimal energy is pi L log(1/eps) + O(1)" for general data; "the logarithm in the theorem of Bethuel, Orlandi and Smets is removed" without "for minimizers";
"sharp constant"; "the open problems of Bourgain, Brezis and Mironescu are solved"; "OP 4 was open until now" without "as far as we know".
