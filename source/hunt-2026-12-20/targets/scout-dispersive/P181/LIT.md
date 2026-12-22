# P181 and P178: literature check (Open Problems 4 and 1 of Bourgain-Brezis-Mironescu 2004)

Curated by Paata Ivanisvili

Worker p181_lit, 22 December 2026. Kickoff: coord/kickoffs/p181_lit.txt, extended at 18:03 UTC (Muckenhoupt-Wheeden / Wolff) and 18:15 UTC (Open Problem 1 and statement (D)).
STATE 18:28 UTC: first complete version. Later changes are listed at the end.
Reading marks: [T] = I opened the text and read the place quoted; [A] = abstract, review, first page or table of contents only; [Q: x] = known to me only as quoted in x; [N: x] = read by an earlier worker of the project, taken from the notes x.

Short names. BBM = Bourgain-Brezis-Mironescu 2004. BBH = Bethuel-Brezis-Helein, "Ginzburg-Landau vortices", 1994. BOS = Bethuel-Orlandi-Smets. BBO = Bethuel-Brezis-Orlandi. CFW = Canevari-Fu-Wang. HKL = Hardt-Kinderlehrer-Lin. OP 1-4 = the four open problems of BBM, Section 10. zeta = 1-|u|^2. V = (1-|u|^2)^2/(4 eps^2).
Claims checked: (A4) = OP 4 with the bound C_G(1+|g|^2_{H^{1/2}}), potential included; (B) = weighted energy bound up to the boundary; (C) = interior potential bound for minimizers without the factor log(2+E/|log eps|); (A1) = OP 1 for all g in H^{1/2} with the bound C_G(1+|g|^2_{H^{1/2}}); (D) = interior bound of int zeta^{1/2}|grad u|^2 + int |Ju| by C E/log(R/eps).

## 0. Short answers

1. OP 4 and OP 1: no source found that answers one of them for general g in H^{1/2}, none that says after 2004 that it is known, none that repeats it as open. (The only later statements are in the public repository of this project.) Confidence that no published answer exists: about 93 %. Largest gap of the check: Section 13.6 ("Complements and open problems") of the book Brezis-Mironescu 2021, which I could not open.
2. (B), (C), (D): not found, confidence about 90 %. Nearest: BOS 2005, Theorem 1.1, Proposition 1.3 and Corollary 1.4 (all solutions, all dimensions, with the factor log(2+E/|log eps|)); CFW 2026, Theorem C (potential bounded up to the boundary, but finite fundamental group, strongly convex domain, finitely many boundary singularities).
3. IMPORTANT for the paper on OP 4: the INTERIOR part of OP 4 was known since 2005. BOS 2005, Prop. 1.3 with Thm 1.1, bounds |u_eps| in H^1(K) for every compact K in G, and Cor. 1.4 gives a global bound with the weight |1+log dist(x,dG)|^{-1}. What was open is the layer at the boundary. BOS do not mention OP 4. BBM themselves have int_G |grad|u_eps||^p -> 0 for p < 2 (their (6.11), p. 63).
4. IMPORTANT for the credits (in no earlier note of the project): in dimension 2 with SMOOTH data both statements are theorems from 1994-1996, and the integral of (D) is the one studied there. int |grad|u_eps||^2 <= C: BBH, Section IX.3, p. 103. int (1-|u_eps|)^alpha |grad u_eps|^2 <= C_alpha for all alpha > 0: conjecture of BBH (Chapter XI, Open Problem 7), theorem of Mironescu 1994. int |det grad u_eps| <= C: Brezis 1994, Theorem 7, (25), with the proof in Mironescu and Comte-Mironescu. So OP 1 and OP 4 ask for the three-dimensional version, with H^{1/2} data, of known two-dimensional theorems, and (D) is the three-dimensional form of Open Problem 7 of BBH with alpha = 1/2.
5. In dimension 2 with H^{1/2} data the potential bound for minimizers is known (Laurain-Petrides 2024, (3.2)). A bound of int |Ju_eps| for minimizers with H^{1/2} data in dimension 2 is not stated in any source that I found.
6. No place found where all four problems of Section 10 are discussed later. The only general remark is item 2) of the note added in proof of BBM (p. 114): BOS solved OP 3 and thereby the first part of OP 2.

## 1. Table of sources

### 1.1 Dimension 3 and higher

| Source | What is proved | Read |
|---|---|---|
| Bourgain-Brezis-Mironescu, Publ. Math. IHES 99 (2004) 1-115, doi 10.1007/s10240-004-0019-5 | OP 1-4 on pp. 100-101. (6.11), pp. 63-64: int_G abs(grad abs(u_eps))^p -> 0 for 1 <= p < 2. (6.27): measure of {abs(u_eps)^2 <= 1-eps^{1/2}} is <= C eps log(1/eps). Note added in proof, p. 114, 2): "F. Bethuel, G. Orlandi and D. Smets have solved our Open Problem 3 (and thereby also the first part of Open Problem 2)". Nothing on OP 1 and OP 4 there | [T] |
| BOS, C. R. Acad. Sci. Paris 337 (2003) 381-385, doi 10.1016/S1631-073X(03)00367-4 | Theorem 1.2: OP 3 (they assume a bound for the sup norm). p. 382: the Jacobian of a general map with energy <= M_0 log(1/eps) is not bounded in L^1, "However, this is essentially true, up to correction terms which are small". Theorem 2.1, p. 383: a nearby map v_eps with int abs(Jv_eps) <= C M_0 | [T] |
| BOS, Commun. Contemp. Math. 6 (2004) 803-832, doi 10.1142/S0219199704001537 | full version: approximating maps with bounded Jacobian mass | [A]; main result restated in BOS 2005, Prop. 4.2, p. 339 [T] |
| BOS, "Improved estimates for the Ginzburg-Landau equation: the elliptic case", Ann. SNS Pisa Cl. Sci. (5) 4 (2005) 319-355, doi 10.2422/2036-2145.2005.2.05 | For ALL solutions and N >= 2. Thm 1.1: int_{B_{1/2}} V <= C (E/log(1/eps)) log(2+E/log(1/eps)). Prop. 1.3, (1.4): int_{B_{1/2}} abs(grad abs(u))^2 <= C [ int_{B_1} V + eps (int_{B_1} V)^{1/2} ]. Cor. 1.4, (1.5): global version with the weight abs(1+log dist(x,dOmega))^{-1}. (3.12): int_{B_{3/4}} zeta abs(grad u)^2 <= C [ int V + eps (int V)^{1/2} ], that is the integral of (D) with zeta^1 instead of zeta^{1/2}. p. 323 with footnote 10: "it is tempting to believe" that the factor log(2+E/log(1/eps)) can be dropped "for suitable energy ranges", for instance E <= eps^{-gamma}, 0 < gamma < 1; "it would be interesting to extend our estimates to boundary value problems" | [T] |
| Bethuel-Brezis-Orlandi, J. Funct. Anal. 186 (2001) 432-520, erratum 188 (2002) 548-549, doi 10.1006/jfan.2001.3791 | Prop. 1, (10), p. 437: solutions with E <= M_0 log(1/eps), data singular on a smooth (N-3)-dimensional set: eps^{-2} int_{abs(u) <= 1-beta} (1-abs(u)^2)^2 <= C_beta up to the boundary. Prop. 1bis, Cor. V.1, pp. 478-479: interior version with (E/log(1/eps))^2. Thms 2, 2bis: eta-ellipticity inside and at the boundary | [T] |
| Lin-Riviere, J. Eur. Math. Soc. 1 (1999) 237-311, doi 10.1007/s100970050008 | minimizers in any dimension, data smooth outside a smooth (n-3)-dimensional set. Lemma II.6: density bound r^{2-n} E(B_r(x) cap Omega) <= C log(1/eps) up to the boundary. (For general g in H^{1/2} this bound is false; this is one reason why general data are harder.) No bound of int_G V or int_G abs(grad abs(u))^2 stated | [T] in part |
| Sandier, Indiana Univ. Math. J. 50 (2001) 1807-1844 | Thms 0.4/0.5: expansion of the minimal energy with error O(1), data with finitely many singular points; gives OP 4 for these data when the minimal connection is unique | [N: notes for OP 4] |
| Bethuel-Bourgain-Brezis-Orlandi, C. R. Acad. Sci. Paris 333 (2001) 1069-1076, doi 10.1016/S0764-4442(01)02191-7 | W^{1,p} bounds, p < N/(N-1), for solutions with data bounded in H^{1/2} and E <= M_0 log(1/eps) | [A] |
| Chiron, Commun. Contemp. Math. 7 (2005), no. 5, 597-648, doi 10.1142/S0219199705001908 | Dirichlet and Neumann problems for solutions with E <= M_0 log(1/eps): monotonicity up to the boundary (Props 1, 2), clearing-out at the boundary (Thms 2, 3), limit measure with anchoring (Thm 1). No bound for the potential or for grad abs(u) | [T] introduction |
| Bauman-Phillips-Wang, J. Funct. Anal. 276 (2019) 447-495, doi 10.1016/j.jfa.2018.07.001, arXiv:1710.11437 | weak anchoring, C^2 data, n >= 3: potential on {abs(u) <= 1-beta} bounded up to the boundary (Thms 1.3, 4.1), constants depend on M in E <= M log(1/eps) | [T] |
| Fu-Wang-Wang, SIAM J. Math. Anal. 58 (2026) 3306-3324, doi 10.1137/25M179868X, arXiv:2508.01811 | Thm 1.1: local minimizers of Landau-de Gennes in R^3 with E <= M(log(1/eps)+1): interior bound of the potential, constant depending on M. No Jacobian, nothing on H^{1/2} data | [T] |
| Canevari-Fu-Wang, arXiv:2606.27691 (2026) | Thm C: potential and W^{1,q}, q < 2, bounded up to the boundary; finite fundamental group (so not S^1), strongly convex C^{2,1} domain, finitely many singular points with prescribed profile. Remark 1.4(1) names BBM and BOS for S^1. Lemma 7.10: the bad set at scale r > eps^gamma, gamma < 1, has measure <= C r^2; this is the nearest relative of the counting behind (D), but it stops at eps^gamma, the constants depend on M, and there is no statement on Jacobians | [T] introduction and Section 7 |
| arXiv:2605.04442 (2026), minimizers in dimension n >= 3 for finite fundamental group | rectifiable energy measure, quantized density; no bound of the kind (A4)-(D) in the main theorem | [A] and Thm 1.2 |
| Alberti-Baldo-Orlandi, Indiana Univ. Math. J. 54 (2005) 1411-1472, doi 10.1512/iumj.2005.54.2601 | flat convergence of Jacobians. Remark (iv) after Thm 1.1: "the Jacobians *Ju_eps are not necessarily uniformly bounded in mass"; footnote 3: explicit maps u_eps = (1+eps cos(x_1/delta)) v(x_2) with energy of order abs(log eps)^{1/2} and int abs(Ju_eps) of order abs(log eps)^{1/4}. Cor. 5.6 (minimizers): flat convergence only | [T] |
| Jerrard-Soner, Calc. Var. PDE 14 (2002) 151-191, doi 10.1007/s005260100093 | compactness of Jacobians in the dual of C^{0,alpha}_c; no L^1 bound | [A] |
| Sandier-Serfaty, J. Funct. Anal. 211 (2004), "A product-estimate for Ginzburg-Landau and corollaries" (manuscript opened: math.nyu.edu/~serfaty/gl10.pdf) | Theorem 1: limit of Ju_eps/N_eps in the dual of C^{0,gamma}_c is a measure; no L^1 bound for fixed eps | [T] introduction |
| Baldo-Jerrard-Orlandi-Soner, Arch. Ration. Mech. Anal. 205 (2012) 699-752, arXiv:1102.4650 | Gamma-convergence in 3D; Jacobians converge in W^{-1,p}, p < 3/2; mass bounds only for the limit | [T] Theorem 2 |
| Roman, arXiv:1712.07604; Roman-Sandier-Serfaty, arXiv:2110.06858; Contreras-Jerrard, arXiv:1606.00732 | mass bounds only for polyhedral or approximating currents, not for Ju_eps | [N: literature audit of 8 December for OP 1] |

### 1.2 Dimension 2

| Source | What is proved | Read |
|---|---|---|
| Bethuel-Brezis-Helein, "Ginzburg-Landau vortices", Birkhaeuser 1994, doi 10.1007/978-1-4612-0287-5 | Section IX.3, p. 103: "int_G abs(grad abs(u_eps))^2 remains bounded as eps -> 0" (smooth data, minimizers). Chapter XI: open problems, among them Problem 7: is int (1-abs(u_eps))^alpha abs(grad u_eps)^2 bounded? | [A] table of contents and the line on p. 103; Problem 7 [Q: Brezis 1994, Mironescu 1994] |
| Brezis, "New developments on the Ginzburg-Landau model", Topol. Methods Nonlinear Anal. 4 (1994) 227-236, doi 10.12775/tmna.1994.028 | p. 234, Theorem 7, minimizers: (23) int (1-abs(u_eps))^alpha abs(grad u_eps)^2 <= C_alpha for any alpha > 0; (24) a variant; (25) int abs(det grad u_eps) <= C. "For the proofs we refer to P. Mironescu [16], M. Comte and P. Mironescu [8] [9]" | [T] |
| Mironescu, C. R. Acad. Sci. Paris Ser. I 319 (1994) 941-943, doi 10.3406/cras.1994.59357 | (23) with the bound C/alpha for 0 < alpha < 1, G strictly star-shaped; "motivated by" BBH, Open Problem 7 | [A] first page |
| Comte-Mironescu, C. R. Acad. Sci. Paris Ser. I 320 (1995) 289-293 and 1323-1326; Calc. Var. PDE 4 (1996) 323-340, doi 10.1007/BF01190822 | behaviour near the zeros; estimate (24) | [A] first pages |
| Laurain-Petrides, Ann. Fac. Sci. Toulouse (6) 33 (2024) 1251-1295, arXiv:2111.14717 | (3.2): for minimizers with fixed g in H^{1/2}(Gamma;S^1): int V <= C(Omega,g), by comparison of E_eps and E_{2 eps} after del Pino-Felmer (1998) | [T] |
| Farina-Mironescu, Calc. Var. PDE 46 (2013) 523-554 | minimizers with H^{1/2} data of degree 0 | [A] |
| Serfaty-Tice, arXiv:0705.1094; Kurzke-Spirn, Indiana Univ. Math. J. 59 (2010) 2013-2028, doi 10.1512/iumj.2010.59.4565 | Lorentz space bounds of grad u_eps; Jacobian estimates in dimension 2 near the minimal energy. No statement on int abs(Ju_eps) for minimizers with H^{1/2} data | [T] in part; [A] |

### 1.3 Searched without result

- All papers that cite BBM 2004, BOS 2003/2004/2005, BBO 2001, Bethuel-Orlandi 2002, Lin-Riviere 1999/2001, Riviere 1996, Chiron 2005, ABO 2005, Sandier 2001 (lists of OpenAlex and Semantic Scholar, 513 different titles, read by title; those with a possible connection opened). List: refs/lit/merged.txt.
- Publication list of P. Mironescu (83 items to 2026); Brezis, "The interplay between analysis and topology in some nonlinear PDE problems", Bull. AMS 40 (2003) 179-201; Brezis, "Some of my favorite open problems", Rend. Lincei Mat. Appl. 34 (2023), doi 10.4171/rlm/1008 (its Ginzburg-Landau problems are two-dimensional); Brezis-Mawhin-Mironescu, doi 10.1142/S021919972330001X; Millot's habilitation (tel-01094870) and Millot-Pisante, Indiana Univ. Math. J. 58 (2009) 49-136, doi 10.1512/iumj.2009.58.3239.
- Collections of AI-assisted solutions: aixiv.online (search for Ginzburg-Landau, Bourgain, Mironescu) and vibemathed.com (whole list): no entry for OP 1 or OP 4 of BBM. (They have entries for Brezis-Mironescu 2021, Open Problems 23/24, and for Brezis 2023, Problems 5.1, 5.6 and 7.1.)

## 2. Answers

### 2A. Open Problem 4, (B), (C)

**Has OP 4 been answered?** Not in any source that I found. Partial results in the literature:
- interior: BOS 2005, Prop. 1.3 + Thm 1.1. With E_eps(u_eps) <= C|g|^2(1+log(1/eps)) (BBM (5.4)) they give int_K |grad|u_eps||^2 <= C(K,g), for every solution with this energy bound. Cor. 1.4 gives int_G (|grad|u_eps||^2+V)|1+log dist(x,dG)|^{-1} <= C(G,g). The authors do not draw this conclusion and do not name OP 4;
- p < 2: BBM (6.11);
- special data: Sandier 2001 (see the table); data smooth outside a finite set: BBO 2001, Prop. 1 (potential on {|u| <= 1-beta});
- dimension 2, smooth data: BBH, Section IX.3; H^{1/2} data: Laurain-Petrides (3.2) for the potential.
**(B)** (int_G e_eps(u_eps)/log(2+dist/eps) <= C(1+|g|^2)): not found, not even for special data or in dimension 2. The nearest statement with a weight is BOS Cor. 1.4, but there the weight stands in front of the potential.
**(C)**: BOS 2005 Thm 1.1 with the additional factor, and their remark on p. 323 with footnote 10 that the factor may be unnecessary in suitable energy ranges. (C) confirms this for minimizers (without restriction of E). For non-minimizing solutions the question of BOS stays open. For bounded E/|log eps| the two statements are equivalent; the gain of (C) is the uniformity for large E/|log eps|, which is what general data in H^{1/2} need.
**Stated as open after 2004?** Not found. **Stated as known?** Not found.

### 2B. Open Problem 1, (D)

**Has OP 1 been answered?** Not in any source that I found. No source gives a bound of int |Ju_eps| that is uniform in eps for minimizers (or solutions) in dimension 3 with singular data. What is known:
- BOS 2003/2004/2005: the Jacobian is close to one with bounded mass (Thm 2.1 of the note; Prop. 4.2 of 2005). For general maps with energy O(log(1/eps)) the bound is false (BOS 2003, p. 382; ABO 2005, Remark (iv) and footnote 3), so the equation or minimality must be used;
- trivial bound for all data: int |Ju| <= C(log(1/eps))^{1/2}, by Cauchy-Schwarz from the bound of int zeta|grad u|^2 (BOS (3.12) in the interior);
- dimension 2, smooth data: Brezis 1994, Theorem 7, (25) (Mironescu 1994, Comte-Mironescu 1995/1996);
- for the magnetic (Yang-Mills-Higgs) energy at critical coupling the Jacobian is bounded pointwise by the energy density (Pigati-Stern; see the introduction of arXiv:2503.14142, which contrasts this with "a logarithmic control on the mass of the Jacobians" for Ginzburg-Landau).
**(D)**: not found. The weight zeta (exponent 1) is BOS (3.12), for all solutions. The weight zeta^{1/2} is what the bound of |Ju| needs; from (3.12) it follows only with a loss of (log(1/eps))^{1/2}. In dimension 2 the weights zeta^alpha, alpha > 0, are Open Problem 7 of BBH and Mironescu's theorem.
**A mass bound for Jacobians of minimizers in dimension 2 with H^{1/2} data?** I found no statement. For smooth data: yes, Brezis 1994, (25).

### 2C. Were all four problems discussed later in one place?

No such place found. OP 3 and the first part of OP 2: BOS 2003 (and note added in proof of BBM). The second part of OP 2 (compactness in W^{1,3/2}), OP 1 and OP 4: no later discussion found. The introduction of BOS 2003 names only the problem for Jacobians (OP 3) and its consequence for OP 2.

### 2D. Remark on the proof of (D) (mine, checked by nobody)

In Lemma 1 of P178/CONSTRUCTOR.md the exponent 1/4 can apparently be replaced by any theta < 1. Then the sum over the scales converges for the weight zeta^alpha with every alpha > 0, and Theorem D and the Main Theorem hold with int zeta^alpha |grad u|^2 <= C_alpha(...). This would be the complete three-dimensional analogue of Open Problem 7 of BBH. It is worth a check by the constructor, because it makes the comparison with dimension 2 cleaner.

## 3. Credits

### 3A. Averaged projections onto the circle
- H. Federer, W. H. Fleming, "Normal and integral currents", Ann. of Math. 72 (1960) 458-520: the averaging device [Q: BBM p. 53].
- R. Hardt, D. Kinderlehrer, F.-H. Lin, "Stable defects of minimizers of constrained variational principles", Ann. Inst. H. Poincare Anal. Non Lineaire 5 (1988) 297-322, numdam AIHPC_1988__5_4_297_0 [T]: Lemma A.1, pp. 318-319 (extension lemma for S^2: w_a = (v-a)/|v-a|, average over |a| < 1/2, and composition with the inverse of xi -> (xi-a)/|xi-a| on the sphere, which restores the boundary values), and Lemma 2.1, p. 302. They call Lemma 2.1 a consequence of 2.3 in their paper "Existence and partial regularity of static liquid crystal configurations", Comm. Math. Phys. 105 (1986) 547-570, doi 10.1007/BF01238933 (text of 1986 not opened).
- BBM, p. 53: "an averaging device due to H. Federer and W. H. Fleming [FF] and adapted by R. Hardt, D. Kinderlehrer and F. H. Lin [29] in the context of Sobolev maps with values into spheres" ([29] is the paper of 1988); used in Lemma 23, pp. 51-56, (5.29)-(5.39), for maps on dG.
- T. Riviere, "Dense subsets of H^{1/2}(S^2,S^1)", Ann. Global Anal. Geom. 18 (2000) 517-528, doi 10.1023/A:1006655723537: Proposition II.1 (energy bound for H^{1/2} data) and Lemma 11 [Q: BBM pp. 48 and 57].
Sentence: "Averaging over the projections (v-a)/|v-a| goes back to Federer and Fleming; for maps into spheres it was used by Hardt, Kinderlehrer and Lin [HKL, Lemma A.1]."

### 3B. Energy bound for H^{1/2} data, and its weighted form
- Bourgain-Brezis-Mironescu, "Lifting in Sobolev spaces", J. Anal. Math. 80 (2000) 37-86, doi 10.1007/BF02791533 [T]: Theorem 5, (5.9): min E_eps <= C log(1/eps) |g|^2_{H^{1/2}}; Remark 8 (on Q = dOmega) names a more elementary proof by Riviere.
- BBM 2004, (5.4), p. 48 [T]: e_{eps,g} <= C(G)|g|^2_{H^{1/2}}(1+log(1/eps)), with references to the two papers.
- The weighted form (2.3) of the constructor, int_G e_eps(v_0)/log(2+dist/eps) <= C(1+|g|^2), was not found anywhere. It may be stated without a reference ("as far as we know").

### 3C. Stress-energy tensor, Pohozaev identity, monotonicity
- T. Riviere, "Lines vortices in the U(1)-Higgs model", ESAIM Control Optim. Calc. Var. 1 (1996) 77-167, doi 10.1051/cocv:1996103 [T]: Section 2.5 (stress-energy tensor and almost monotonicity), Lemma 2.5.
- Lin-Riviere 1999 (above) [T]: Lemma II.4 (interior), Lemma II.5 (boundary), Lemma II.6.
- F.-H. Lin, T. Riviere, "A quantization property for static Ginzburg-Landau vortices", Comm. Pure Appl. Math. 54 (2001) 206-228 [T, preprint]: Lemma II.1.
- BOS 2005, Proposition 2.5 [T]: d/dr of r^{2-N}E(B_r) is r^{2-N} int_{dB_r}|d_n u|^2 + 2 r^{1-N} int_{B_r} V >= 0. For this paper it is the most convenient reference; footnote 11 there names the earlier versions.
- The use of the identity on parallel surfaces dist = h (difference of the tangential and the normal energy controlled by C E): no earlier use found in the Ginzburg-Landau papers that I read. It is a Rellich-Pohozaev identity with the vector field grad dist. Say: "This is a form of the Pohozaev identity".

### 3D. Clearing-out (eta-compactness, eta-ellipticity)
- Minimizers: Riviere 1996, Lemma 3.1 (dimension 3); Lin-Riviere 1999, Lemma II.7, and Lemma II.8 at the boundary. All critical points: Lin-Riviere 2001, Theorem I.1 (dimension 3); BBO 2001, Theorems 2 and 2bis (all dimensions, also at the boundary). BOS 2005, Theorem 2.7 (statement used here). At the boundary for Dirichlet and Neumann data also Chiron 2005, Theorems 2 and 3. All [T].

### 3E. W^{1,p} and L^infinity into H^{1/2}
- BBM 2004, (5.36), p. 53 [T]: |v|_{H^{1/2}} <= C |v|_{L^{p'}}^{1/2} |v|_{W^{1,p}}^{1/2} for 1 < p < infinity on a surface. This is the inequality of Lemma 7 (after subtraction of the mean value). BBM refer to Brezis-Mironescu 2001.
- H. Brezis, P. Mironescu, "Gagliardo-Nirenberg, composition and products in fractional Sobolev spaces", J. Evol. Equ. 1 (2001) 387-404 [Q: BBM].
- H. Brezis, P. Mironescu, "Gagliardo-Nirenberg inequalities and non-inequalities: the full story", Ann. Inst. H. Poincare Anal. Non Lineaire 35 (2018) 1355-1376, doi 10.1016/j.anihpc.2017.11.007 [T]: Theorem 1. With s_1 = 0, p_1 = p', s_2 = 1, p_2 = p > 1 part A gives (5.36). Part B shows that p = 1 is excluded: W^{1,1} cap L^infinity is not contained in H^{1/2}. So the restriction p > 1 in Lemma 7 is necessary.
- A. Cohen, W. Dahmen, I. Daubechies, R. DeVore, "Harmonic analysis of the space BV", Rev. Mat. Iberoam. 19 (2003) 235-263, doi 10.4171/RMI/345: Theorem 1.5 [Q: BBM, Lemma 31]. It concerns the end point p = 1 (W^{1,1} in dimension 2 into W^{1/3,3/2}). It is not needed for P181 and P178.

### 3F. Fractional maximal function against fractional integral (addition of 18:03)
- B. Muckenhoupt, R. L. Wheeden, "Weighted norm inequalities for fractional integrals", Trans. Amer. Math. Soc. 192 (1974) 261-274, doi 10.1090/S0002-9947-1974-0340523-6 [T]: Theorem 1, p. 262: for W in A_infinity, 0 < q < infinity, 0 < gamma < n: int |T_gamma f|^q W <= C int [f*_gamma]^q W, where T_gamma is the fractional integral and f*_gamma the fractional maximal function. With n = 3, gamma = 1, q = 2, W = 1 this is |I_1 mu|_2 <= C |M_1 mu|_2, and int (sum_j t_j^{-2} mu(B_{t_j}(x)))^2 dx <= C int sup_j(...)^2 dx is its dyadic form.
- L. I. Hedberg, T. H. Wolff, "Thin sets in nonlinear potential theory", Ann. Inst. Fourier 33 (1983) 161-187, doi 10.5802/aif.944 [T]: Theorem 1: int (G_alpha * mu)^p dx <= A int W_{alpha,q}^mu dmu (Wolff's inequality). For p = 2, n = 3, alpha = 1 the right side is int int_0 mu(B_t(y))/t dt/t dmu(y), the quantity sum_j int mu(B_{t_j}(y))/t_j dmu(y) of Proposition 9 (step c).
- D. R. Adams, L. I. Hedberg, "Function spaces and potential theory", Grundlehren 314, Springer 1996, doi 10.1007/978-3-662-03282-4: Theorem 3.6.1 (Section 3.6, p. 72 ff.; Muckenhoupt-Wheeden) and Theorem 4.5.2, p. 109 (Wolff) [Q: two papers that cite these numbers; book not opened].
- For p = 2 everything is elementary, and the constructor's proof is complete without these references. Sentence: "This is a special case of an inequality of Muckenhoupt and Wheeden [MW, Theorem 1], see also [HW, Theorem 1] and [AH, Theorems 3.6.1 and 4.5.2]; for p = 2 the proof is short and we give it."
- Has it been used for Ginzburg-Landau vortices? In this form (L^2, energy measure tested against itself, "repulsion in the mean") not found. In L^infinity form: BOS 2005, Section 4, pp. 335-336 and 342-343, bound the potential of an auxiliary equation by the fractional maximal function (with Ziemer's book, Theorem 4.7.4; footnote 16 names D. Adams, Hedberg-Wolff and Muckenhoupt-Wheeden) [T].

### 3G. Two-dimensional results that should be cited in the paper on OP 1, and in one sentence in the paper on OP 4
BBH 1994 (Section IX.3; Chapter XI, Open Problem 7); Brezis 1994, Theorem 7; Mironescu 1994; Comte-Mironescu 1995, 1996; Laurain-Petrides 2024, (3.2). Full data in table 1.2.

### 3H. Earlier results on the four problems
- OP 3 and first part of OP 2: BOS 2003 (proof in BOS 2003, Theorem 1.2; approximation theorem with full proof in BOS 2004). OP 2, compactness: no result found. OP 1 and OP 4: Sections 2A, 2B.

## 4. Open Problems 1 and 4: text of BBM and comparison with the claims

Text (BBM pp. 100-101, checked on the rendered pages):
- OP 1. "Let u_eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that int_G |u_{eps x_i} ^ u_{eps x_j}| <= C for all i, j as eps -> 0?"
- OP 4. "Let u_eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that |u_eps| is bounded in H^1(G)?"
- Setting (p. 1): "Let G in R^3 be a smooth bounded domain with Omega = dG simply connected." (1.10): e_eps = min over H^1_g(G;R^2) of E_eps(u) = (1/2) int_G |grad u|^2 + (1/(4 eps^2)) int_G (|u|^2-1)^2. Domain, boundary condition and functional are those of the claims, with the same constants.
- Both questions ask for a bound as eps -> 0 with g fixed (OP 1 says so; in OP 4 it is the only possible meaning, since for one eps the statement is trivial). No comment of the authors on OP 1 or OP 4.
Comparison:
- (A4) is exactly an affirmative answer to OP 4. It is stronger in four points: explicit dependence C_G(1+|g|^2), all eps in (0,1), the potential is included, and dG need not be simply connected. |u_eps| <= 1 gives the L^2 part of the norm.
- (A1) is exactly an affirmative answer to OP 1 (|Ju| bounds each of the three minors), with the same additional points and with the stronger integrand zeta^{1/2}|grad u|^2.
- The statements are for ALL minimizers. OP 1 and OP 4 say "a minimizer"; for a fixed eps minimizers need not be unique, and the bound holds for each of them.
- Not contained in the claims: solutions that are not minimizers; N >= 4; the second part of OP 2.

## 5. Sentences that I would accept, and what has not been read

### 5A. Paper on OP 4
- "Bourgain, Brezis and Mironescu asked whether |u_eps| is bounded in H^1(G) [BBM, Section 10, OP 4]. They proved that int_G |grad|u_eps||^p tends to 0 for every p < 2 [BBM, (6.11)]."
- "In the interior the answer follows from the work of Bethuel, Orlandi and Smets [BOS, Theorem 1.1 and Proposition 1.3]; up to the boundary they obtain a bound with the weight |1+log dist(x,dG)|^{-1} [BOS, Corollary 1.4]. As far as we know, the question up to the boundary was open."
- "In dimension two, for smooth boundary data, the bound is due to Bethuel, Brezis and Helein [BBH, Section IX.3]. For boundary data in H^{1/2} the bound of the potential in dimension two is in [LP, (3.2)]."
- "For all solutions, and with an additional factor log(2+E/log(1/eps)), Theorem C is [BOS, Theorem 1.1]. Bethuel, Orlandi and Smets already suggested that this factor may be superfluous in suitable energy ranges [BOS, p. 323]. Theorem C shows this for minimizers."
- "For functionals with finite fundamental group of the vacuum manifold, bounds of the potential up to the boundary were obtained recently by Canevari, Fu and Wang [CFW, Theorem C], for strongly convex domains and boundary data with finitely many singular points."

### 5B. Paper on OP 1
- "Bourgain, Brezis and Mironescu asked whether the Jacobians of minimizers are bounded in L^1 [BBM, Section 10, OP 1]. As far as we know, this question was open."
- "For general maps with energy of order log(1/eps) such a bound is false [ABO, Remark (iv) after Theorem 1.1 and footnote 3]; Bethuel, Orlandi and Smets showed that Ju_eps is close, in a weak norm, to a Jacobian with bounded mass [BOS03, Theorem 2.1]."
- "In dimension two and for smooth boundary data the integrals int (1-|u_eps|)^alpha |grad u_eps|^2, alpha > 0, are bounded. This was Open Problem 7 in [BBH] and was proved by Mironescu [M94]; the bound of int |det grad u_eps| is stated in [B94, Theorem 7]."
- "With the weight 1-|u|^2 instead of (1-|u|^2)^{1/2}, and with the additional factor of [BOS, Theorem 1.1], the interior estimate is contained in [BOS, (3.12)]."

### 5C. Problem sheets
- P181: "Status in the literature (search of 22 December 2026): the interior bound follows from Bethuel-Orlandi-Smets (2005); no paper was found that answers the question up to the boundary for general g in H^{1/2}."
- P178: "Status in the literature (search of 22 December 2026): no paper was found that answers the question. In dimension 2 with smooth data the bound is known since 1994 (Mironescu; Brezis, Theorem 7)."

### 5D. Not read
- Brezis-Mironescu, "Sobolev maps to the circle", PNLDE 96, Birkhaeuser 2021, doi 10.1007/978-1-0716-1512-6: only front matter, overview and abstracts of the chapters. Section 13.6 ("Complements and open problems") may contain a remark on OP 1 or OP 4. This should be looked up by somebody with access before the claim "open" is made without "as far as we know".
- D. Smets, lecture notes in "Topics on concentration phenomena and problems with multiple scales", Lect. Notes UMI 2, Springer 2006, 293-314, doi 10.1007/978-3-540-36546-4_8.
- Full texts of BOS 2004, Jerrard-Soner 2002, Comte-Mironescu 1995/1996, Mironescu 1994 (after the first page), BBH Chapter XI, Riviere 2000, HKL 1986, Adams-Hedberg.
- No specialist was asked.

## 6. Log of changes
- 18:12 UTC working version. 18:28 UTC first complete version (Sections 2-5, BOS 2005 interior result, credits).
