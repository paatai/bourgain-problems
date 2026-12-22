# status_OTHER.md -- STATUS verification, batch OTHER (65 problems)

Checked 2026-12-05 (STATUS role, prompts/STATUS_BATCH.md). Input: /agent/work/status_lists/OTHER.md (combinatorics,
Boolean functions, probability, TCS, linear algebra, miscellaneous); catalog entries were read in full.

Conventions.
- "Unrefereed" means an arXiv preprint with no journal reference as of 5 Dec 2026.
- "Worker's deduction", "worker's check" and "worker's reformulation" mark my own short arguments. They are not in
  the literature and need an audit before anyone relies on them.
- Quotes are verbatim from arXiv TeX sources, arXiv abstracts or the cited papers, with mathematics transcribed to
  ASCII. Local copies of the TeX sources used: /agent/work/status_other/src/ (not committed).
- Deep-status files exist for five problems: P253, P359, P361, P372, P381. For those, the verdicts are copied here
  with a pointer. No other targets/*/STATUS.md file overlaps this batch.

## Summary

Counts: SOLVED 33, PARTIALLY SOLVED 14, STILL OPEN 16, UNCLEAR 2, EXCLUDED-OWNER 0.

| Problem # | short name | verdict | key citation | attackability |
|---|---|---|---|---|
| P001 | Baire class of sections: S_alpha = F_alpha? | SOLVED | Louveau, Trans. AMS 260 (1980), Section 3, Thm 1 | n/a |
| P016 | complete-graph L^1 cutoff for repeated averages | SOLVED | Chatterjee-Diaconis-Sly-Zhang, Ann. Probab. 50 (2022), arXiv:1911.02756 | n/a |
| P042 | Wolff: f^2 in I(f_1,...,f_N) when abs(f) <= C max abs(f_j)? | SOLVED (negative) | Treil, J. Anal. Math. 87 (2002) | n/a |
| P065 | random rotations: dropping the log(1/eps) factor | SOLVED | Schmuckenschlaeger, LNM 1469 (1991) | n/a |
| P067 | Milman's averaged norm: Euclidean up to log n? | PARTIALLY SOLVED | Gluskin-Milman, LNM 1850 (2004) (lower bound); Skarmogiannis arXiv:2208.06365 with 2025-26 isotropic M-bounds (upper bound, worker's combination) | 3 |
| P086 | long APs in A+A': the exponent | PARTIALLY SOLVED | Green, GAFA 12 (2002) (exponent 1/2); Ruzsa, Acta Arith. 60 (1991) (at most 2/3) | 1 |
| P112 | uniform L^p bounds for toral eigenfunctions | PARTIALLY SOLVED | Xie-Zhang arXiv:2610.37423 (T^2, p < 6; unrefereed) | 2 |
| P113 | Bourgain's discrete restriction conjecture on T^n, n >= 3 | PARTIALLY SOLVED | Bourgain-Demeter 2013/2015; Cook-Hughes-Palsson 2023; Pezzi arXiv:2603.10927 | 1 |
| P133 | mass quantization for L^2-critical NLS; stability of Bourgain-Wang solutions | PARTIALLY SOLVED | Krieger-Schlag, JEMS 11 (2009); Merle-Raphael-Szeftel, Amer. J. Math. 135 (2013) | 1 |
| P134 | sum-free subsets beyond abs(B)/3 | SOLVED | Bedert arXiv:2502.08624 (2025 preprint) | n/a |
| P140 | Wick ordering substitute for abs(phi)^p, p not even | UNCLEAR | imprecise; Gubinelli-Koch-Oh arXiv:1703.05461, Oh-Okamoto-Robert arXiv:1905.06278 | 2 |
| P148 | lifting example in W^{s,4}(R^3;S^1), s < 3/4 | SOLVED (no such example) | Brezis-Mironescu factorization (book 2021; Mironescu, CRAS 346 (2008)) plus worker's embedding check | n/a |
| P157 | BBM limit formula for BV in dimension N >= 2 | SOLVED | Davila, Calc. Var. PDE 15 (2002) | n/a |
| P160 | removing eps in Bourgain's Fourier-tail theorem | SOLVED | Kindler-Kirshner-O'Donnell, Israel J. Math. 225 (2018) | n/a |
| P166 | explicit dependence of k on b in Bourgain-Chang | SOLVED | Palvolgyi-Zhelezov, Adv. Math. 392 (2021) | n/a |
| P169 | optimal sum-product exponent in F_p | PARTIALLY SOLVED | BSSZ arXiv:2605.28781 (conjectured form false); Lewko arXiv:2609.27023 (49/38) | 1 |
| P170 | sum-product structure in arbitrary finite fields, delta-free constants | SOLVED | Tao, Contrib. Discrete Math. 4 (2009); Tao-Vu, Thm 2.55 | n/a |
| P174 | Kakeya in R^3 via the discretized sum-product theorem | SOLVED | Katz-Zahl, JAMS 32 (2019); Wang-Zahl arXiv:2502.17655 | n/a |
| P175 | Erdos-Szemeredi over Z, k-fold version | STILL OPEN | BSSZ arXiv:2605.28781 (false over R; open over Z) | 1 |
| P176 | Bourgain-Chang k-fold theorem for real sets | SOLVED | Mudgal arXiv:2308.04191 with Gowers-Green-Manners-Tao, Ann. Math. 201 (2025) | n/a |
| P181 | H^1 bound on abs(u_eps) up to the boundary (IHES OP 4) | PARTIALLY SOLVED | Bethuel-Orlandi-Smets, Ann. SNS Pisa 4 (2005) (interior only) | 3 |
| P193 | optimality of the threshold sqrt(2) in the degree estimate | SOLVED | Nguyen, J. Anal. Math. 101 (2007): sharp threshold sqrt(2+2/(N+1)) | n/a |
| P195 | degree estimate with threshold 1/10 (CPAM Open Problem 2) | SOLVED | Bourgain-Brezis-Nguyen, CRAS 340 (2005), Thm 1.1 | n/a |
| P196 | Kronecker's degree bound as the limit p -> N | SOLVED | Nguyen, CRAS 355 (2017) plus layer cake (N >= 2); Martino-Mazowiecka-Schikorra arXiv:2606.15713 (N = 1) | n/a |
| P197 | Bourgain's 2005 F_p questions: curves, A(A+1), expanders | PARTIALLY SOLVED | Stevens-de Zeeuw arXiv:1609.06284; Le Quang-Ham arXiv:2609.33327; Yao Zhi arXiv:2611.24034 | 2 |
| P200 | multilinear sums S_k(xi, A) with abs(A) > p^{1/k} | SOLVED | Bourgain, GAFA 18 (2009) | n/a |
| P201 | uniform expansion of SL_2(Z/qZ), composite q | SOLVED | Bourgain-Varju, Invent. Math. 188 (2012) | n/a |
| P206 | Pauli partners with hat f = +- hat g and different winding numbers | STILL OPEN | Bourgain-Kozma, JEMS 9 (2007) (no follow-up) | 2 |
| P208 | growth of (1/M) sum 1/abs(e(m alpha) - 1) for typical alpha | SOLVED | Beresnevich-Haynes-Velani, Memoirs AMS (2020); Borda, Acta Arith. 212 (2024); Borda-Fruhwirth-Hauke, Selecta 31 (2025) | n/a |
| P227 | few products, many sums over R and C: (0.4') | SOLVED | Mudgal arXiv:2308.04191 and arXiv:2411.10404 with GGMT | n/a |
| P229 | Bernoulli singularity probability (1/2+o(1))^n | SOLVED | Tikhomirov, Ann. Math. 191 (2020) | n/a |
| P230 | exact singularity rate P(mu) for sparse +-1 matrices | SOLVED | Jain-Sah-Sawhney, GAFA 31 (2021) | n/a |
| P232 | Cilleruelo-Granville: lattice points on short arcs | STILL OPEN | Zhang-Zhu arXiv:2606.08650 (remark) | 1 |
| P233 | Bourgain-Rudnick uniform L^2 restriction in every dimension | PARTIALLY SOLVED | Bourgain-Rudnick, GAFA 22 (2012); Demeter arXiv:2611.29806 (paraboloid in T^4) | 3 |
| P234 | uniform resonance-free strip for congruence covers | SOLVED | Oh-Winter, JAMS 29 (2016) | n/a |
| P236 | BGS Conjecture 1.5: expansion modulo square-free q | SOLVED | Salehi Golsefidy-Varju, GAFA 22 (2012) | n/a |
| P244 | optimal error term in sector counts for thin groups | UNCLEAR | BKS, GAFA 20 (2010); no paper with the Lax-Phillips remainder found | 2 |
| P248 | uniform expansion of SL_n(Z/qZ), arbitrary generators | STILL OPEN | Becker-Breuillard arXiv:2608.00755 | 1 |
| P250 | norm-squares of SL_2(O_K) for other imaginary quadratic K | STILL OPEN | Bourgain-Kontorovich, CRAS 348 (2010) (no follow-up) | 3 |
| P252 | optimal c_0 in Bourgain's Theorem C | STILL OPEN (worker's deduction gives c_0 = 1/2) | BDFKK, Duke 159 (2011); Miao-Xie arXiv:2609.35190 (incidence input) | 5 |
| P253 | BDFKK sharp sumset exponent in {0,...,M-1}^r | SOLVED | Goncalves-Radchenko arXiv:2607.01458 (deep-status pointer) | n/a |
| P270 | monotone expanders by any other method | STILL OPEN | Dvir arXiv:2511.02670 | 2 |
| P291 | DKS uniform resolvent bounds on abs(Im zeta) >= delta | PARTIALLY SOLVED | Bourgain-Shao-Sogge-Yao, CMP 333 (2015) (negative for spheres and Zoll manifolds) | 1 |
| P293 | Kloosterman-type kernel bound Q^{(n-2)/2} | STILL OPEN | Bourgain-Demeter 2013; Pezzi arXiv:2603.10927, Section 4 | 2 |
| P307 | Bogomolny-Schmit value of the nodal-domain constant | STILL OPEN | Beliaev, Probab. Surveys 20 (2023) (numerics: 0.0589, not 0.0624) | 1 |
| P312 | which mu make the parabolic pair generate a free group | STILL OPEN | Buyalos et al. arXiv:2511.10422; Jang-Yi arXiv:2512.20524 | 3 |
| P314 | Euler local well-posedness in borderline Besov spaces | SOLVED | Guo-Li-Yin, JFA 276 (2019) | n/a |
| P324 | additive energy of lattice points on S^3 and of sphere subsets | PARTIALLY SOLVED | Jing-Wu arXiv:2608.14467 (S^2 question answered); Mudgal, JLMS 2022 (S^3) | 3 |
| P329 | quantitative sharpness of sparse JL bounds | PARTIALLY SOLVED | Chenakkod-Derezinski-Dong arXiv:2411.08773, arXiv:2508.14234 | 2 |
| P330 | Sodin's question: biregular random signing as sparse JL | STILL OPEN | Bourgain-Dirksen-Nelson, GAFA 25 (2015) (no follow-up) | 3 |
| P339 | uniform expansion of SL_2(p) Cayley graphs | STILL OPEN | Becker-Breuillard arXiv:2608.00755 | 1 |
| P342 | explicit affine extractors with optimal parameters | PARTIALLY SOLVED | Li arXiv:2303.06802; Li-Zhong arXiv:2610.02407 | 2 |
| P346 | E_3 << abs(Lambda)^{3+eps} on the circle and the parabola | SOLVED | Cushman-Demeter-Wu arXiv:2608.12316 (unrefereed) | n/a |
| P359 | half-size coalitions for sparse Boolean functions | STILL OPEN | BKK, Theory of Computing 20 (2024), Question 2.2 (deep-status pointer) | 3 |
| P361 | Chor, Kalai and Bollobas-Radcliffe conjectures in BKK | SOLVED (all disproved) | BKK Thms 1.1, 1.2; JCTA 72 (1995) (deep-status pointer) | n/a |
| P363 | Bombieri-Bourgain: J_3(P_n), trivial solutions, J_k for k >= 4 | PARTIALLY SOLVED | Cushman-Demeter-Wu arXiv:2608.12316; Xie-Zhang arXiv:2610.37423 | 3 |
| P372 | Rademacher-Sidon implies 2- or 3-fold tensor Sidon? | STILL OPEN | Pisier, JFAA 25 (2019) (deep-status pointer) | 2 |
| P374 | conditional exponent 2811/8951 under H(133/457,0) | STILL OPEN | Bourgain-Watt arXiv:1505.04161; theorems of arXiv:1709.04340 retracted in its v2 | 2 |
| P381 | bounded ONB of holomorphic polynomials on S_d | SOLVED | Bourgain, Amer. J. Math. 138 (2016), Prop 2 (deep-status pointer) | n/a |
| P384 | Bourgain-Demeter isotropic-subspace conjecture | SOLVED | Guo-Zhang, Invent. Math. 218 (2019), Thm 2.1 | n/a |
| P392 | minimal GOE gap of size N^{-1/2} | SOLVED | Feng-Tian-Wei, GAFA 29 (2019) | n/a |
| P397 | power saving for x, x+y, x+y^2, x+y^3 (Question 2) | SOLVED | Peluse, Duke 168 (2019) | n/a |
| P398 | Bourgain-Demeter-Guo transversality conjecture | SOLVED | Guo-Zhang, Invent. Math. 218 (2019), Thm 2.1 | n/a |
| P403 | Bourgain-Spencer conjecture | STILL OPEN | Duerinckx arXiv:2102.06319v2 (2023) | 1 |
| P420 | pure decay estimate (eq:121) for the discrete ball multiplier | SOLVED (goal reached; (eq:121) itself false by worker's check) | Jin-Su arXiv:2609.08433; Hormozi-Niksinski-Wrobel arXiv:2609.10763; Mao arXiv:2609.10083 | n/a |

Verdicts that rest on unrefereed 2026 preprints (worth an audit before the catalog is finalized): P196 (N = 1
case), P253, P346, P420 (goal), and the solved parts of P363 (J_3) and P324 (S^2). P252's answer rests on the
unrefereed 2026 prime-field incidence theorem together with the worker's deduction.

Worker's findings that go beyond the literature (each needs an audit): P252 (c_0 = 1/2 is optimal, given the 2026
incidence theorem); P420 ((eq:121) fails at the parity frequency); P196 (layer-cake deduction); P148 (embedding
check); P067 (polylog upper bound from combining 2022-2026 results); P397 (duality step).

---

## Entries

### P001 Baire class of sections: do S_alpha and F_alpha coincide? (ZA-001) -- STATUS: SOLVED
- Evidence: A. Louveau, "A separation theorem for Sigma^1_1 sets", Trans. Amer. Math. Soc. 260 (1980) 363-378,
  doi:10.1090/S0002-9947-1980-0574785-X (cites Bourgain's paper as [Bo1]). Intro: "In [Bo1], Bourgain states the
  section problem in a more general context, the Polish space X being replaced by an abstract measurable space ...
  and obtains the result for xi = 3 in case X is a complete probability space". Section 3 ("Borel hierarchies in
  product spaces", (X, M) an arbitrary measurable space, Y Polish): "The abstract version of the section problem
  stated in the introduction is answered positively by the following theorem. Theorem 1. For all xi < omega_1,
  S_xi = N_xi and S^xi = N^xi." Here N_0 = biA(M) x U (rectangles with first factor in the Suslin closure biA(M)).
  For a complete probability space biA(M) = M, so this is exactly Bourgain's S_alpha = F_alpha for every alpha (his
  alpha = 1, 2 are Louveau's xi = 2, 3; the indexing shift is harmless). For Polish X: Louveau's section theorem
  (Borel sets with Sigma^0_xi sections are Sigma^0_xi in a finer Polish topology), now textbook.
- Searches done: Semantic Scholar citations of DOI:10.4064/fm-105-1-61-71 (1 citing paper: Louveau 1980); web search
  "Louveau separation theorem Sigma^1_1 sections Baire class Bourgain"; read Louveau's paper (a full-text copy),
  Introduction and Section 3.
- Remark: for a general (incomplete) sigma-algebra M the theorem holds with biA(M) in place of M.

### P016 Bourgain's complete-graph L^1 cutoff for repeated averages (LD-016) -- STATUS: SOLVED
- Evidence: S. Chatterjee, P. Diaconis, A. Sly, L. Zhang, "A phase transition for repeated averages", Ann. Probab.
  50 (2022) 1-17, doi:10.1214/21-AOP1526, arXiv:1911.02756: "We determine the rate of convergence, establishing a sharp
  'cutoff' transition, answering a question of Jean Bourgain." Cutoff at (1/(2 log 2)) n log n + O(n sqrt(log n))
  (as summarized in arXiv:2205.04535, Movassagh-Szegedy-Wang, which also proves a general-graph lower bound).
- Searches done: arXiv id lookups 1911.02756, 2205.04535; Crossref bibliographic query (journal version).
- Note: the general-graph question (2609.25729 calls it outstanding) is not attributed to Bourgain.

### P042 Wolff's question: is f^2 in I(f_1,...,f_N) when |f| <= C max|f_j|? (ZA-036) -- STATUS: SOLVED (negative)
- Evidence: S. Treil, "Estimates in the corona theorem and ideals of H^infty: a problem of T. Wolff", J. Anal. Math.
  87 (2002) 481-495, doi:10.1007/BF02868486. Abstract: "there exist functions f1, f2, f in H^infty satisfying the
  'Corona condition' |f1(z)| + |f2(z)| >= |f(z)| ... and such, that f^2 does not belong to the ideal I generated by
  f1, f2 ... This gives a negative answer to an old question by T. Wolff." Confirmed as the standard reference in
  arXiv:1709.07939 (Ideal membership in H^infty: Toeplitz corona approach): "A theorem of Treil shows that Condition
  (1) does not imply that f^2 belongs to the ideal".
- Searches done: Crossref query (title); web search "Treil 2002 Wolff problem f^2 ideal H^infinity"; read Treil's
  preprint abstract (author page) and arXiv:1709.07939 intro.

### P065 Random rotations: dropping the |log eps| factor (ZB-003) -- STATUS: SOLVED
- Evidence: M. Schmuckenschlaeger, "On the dependence on eps in a theorem of J. Bourgain, J. Lindenstrauss and
  V. D. Milman", GAFA Israel Seminar 1989-90, Lecture Notes in Math. 1469 (1991) 166-173 (Zbl 0780.46019). zbMATH
  review: BLM showed that for any convex compact K in R^n there are orthogonal U_1..U_N with N <= c n eps^{-2}
  log(1/eps) such that (1/N) sum U_j(K) is up to eps a Euclidean ball; "The purpose of this note is to prove the same
  statement without the log(1/eps) factor. We use a variation of the arguments of G. Schechtman [LNM 1376]."
  Modern form (global Dvoretzky): N = C(eps)(b/M)^2 <= C(eps) n random rotations suffice (Milman-Schechtman, Duke 1997;
  restated in Artstein-Avidan-Milman, JFA 235 (2006) 297-329, Thm 1).
- Searches done: web search "Minkowski sum random rotations epsilon close Euclidean ball without log factor global
  Dvoretzky"; zbMATH API query au:Schmuckenschlaeger ti:dependence (review read).

### P067 Milman's question: is |||t|||_K = avg over x_i in K of ||sum t_i x_i||_K Euclidean up to log n? (ZB-069) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: now listed as SOLVED (part claimed) (see the Solution column of README.md). positive
  answer: for every symmetric convex body K in R^n, every number of vectors and every t, Milman's averaged norm of t
  lies between c and C(log n)² times the Euclidean norm of t, by A. Giannopoulos, M. Pafis and N. Tziotziou, Bull.
  Hellenic Math. Soc. 69 (2025), 89–188, Theorem 10.15. Its bound for M(K) is from the unrefereed preprint P. Bizeul,
  B. Klartag, arXiv:2510.20511; the lower bound is due to E. Gluskin and V. Milman (2004). The single factor log n of
  Milman's wording follows by applying Theorem 1.2 of P. Bizeul, Adv. Math. 507 (2026), 111388, twice (short deduction
  of ours, see our check).
- Statement (zbMATH review 0653.46015, H. Koenig): |||t|||_K = int_K...int_K ||sum_{i<=m} t_i x_i|| dx_1..dx_m/|K|^m on
  R^m; "general question by V. Milman whether the norm |||.|||_K is, up to (log n)-factors, close to the standard
  Euclidean norm on R^m." BMMP prove |||(1,..,1)||| >= c sqrt(m) (m >= n) via Steiner symmetrization.
- Evidence:
  - Lower bound SOLVED: E. Gluskin, V. Milman, "Geometric probability and random cotype 2", GAFA Seminar 2002-2003,
    LNM 1850 (2004) 123-138, doi:10.1007/978-3-540-44489-3_12: |||t|||_{A,K} >= c (sum t_j^2 (|A_j|/|K|)^{2/n})^{1/2};
    for A_j = K this is |||t|||_K >= c|t|_2 (as restated in Chasapis-Giannopoulos-Skarmogiannis, Comm. Contemp. Math.
    2020, arXiv:1906.03719, Thm 1.1).
  - Upper bound: CGS (arXiv:1906.03719) state Milman's question and prove partial upper bounds (2-convex, cotype 2,
    unconditional: c log n max(|t|_2, sqrt(log n)|t|_inf)); the cube shows a sqrt(log n) loss is necessary.
    N. Skarmogiannis, arXiv:2208.06365 (2022): |||t|||_{C^s,K} <= c L_C (log n)^5 sqrt(n) M(K) |t|_2 for isotropic C,
    "This reduces a question of V. Milman to the problem of estimating from above the parameter M(K) of an isotropic
    convex body."
  - New (2025-26 preprints): isotropic mean-norm bound M(K) <= C log(n)/sqrt(n) for K with covariance Id: S.
    Brazitikos, C. Pandis, arXiv:2608.07216 (Aug 2026, unrefereed); also P. Bizeul, B. Klartag, arXiv:2510.20511 ("a
    new isotropic M-bound"), made sharp in P. Bizeul, arXiv:2607.29458 (MM* <= C log n). Worker's deduction (not
    stated in any paper found): with C = K isotropic, L_K sqrt(n) M(K) = sqrt(n) M(K/L_K) <= C log n, so Skarmogiannis
    gives c|t|_2 <= |||t|||_K <= C (log n)^6 |t|_2 for every symmetric convex body K (the norm is affine invariant).
    Using instead the gauge comparison E phi(X) <= C sqrt(log n) E phi(G) (Hmadi-Liakopoulos arXiv:2608.10853) in the
    CGS identity |||t||| = |t|_2 L_K E||Y_t||_K gives (log n)^{3/2}.
- What remains: (i) a written, checked proof of the polylog upper bound (the combination above, which depends on
  unrefereed 2025-26 preprints); (ii) the sharp power of log n (>= 1/2 by the cube); (iii) Milman's secondary
  question: log-free equivalence under a cotype-2 assumption (CGS Thm 1.5 still carries L_K C_2(X_K) sqrt(n) M(K_iso)).
- Searches done: zbMATH API (review of 0653.46015); web search "Gluskin Milman Geometric probability random cotype 2";
  Semantic Scholar citations of doi:10.1142/S0219199719500366 and doi:10.1007/978-3-540-44489-3_12; arXiv search
  abs:isotropic AND abs:"convex body" AND (abs:"M(K)" OR abs:"mean norm"); citations of arXiv:2208.06365.
- Most recent source treating the upper bound as open: Skarmogiannis arXiv:2208.06365 (2022) (reduction to M(K)).
- Attackability: 3 (a short note combining the cited results is easy; the optimal log power is a real question).

### P086 Long APs in A+A': the exponent (ZB-071) -- STATUS: PARTIALLY SOLVED
- Evidence: Bourgain's exponent 1/3 was improved to 1/2 by B. Green, "Arithmetic progressions in sumsets", GAFA 12
  (2002) 584-597: A+B contains an AP of length exp(c((alpha beta log N)^{1/2} - log log N)). Later proofs/refinements
  keep the exponent 1/2 and only improve the density dependence: Croot-Laba-Sisask, CPC 22 (2013) 351-365,
  doi:10.1017/S0963548313000060; T. Bloom, arXiv:1405.5800 (JLMS 2016), Thm 1.2: length exp(c (f(alpha) log N)^{1/2})
  with f(alpha) = alpha^{1/2}/log(1/alpha). Upper bound: Ruzsa, Acta Arith. 60 (1991) 191-202: no exponent above
  2/3 + eps (symmetric A mod p, |A| > (1/2 - eps)p, A+A has no AP of length exp((log p)^{2/3+eps})).
- What remains: the true exponent in [1/2, 2/3]; no improvement of 1/2 found.
- Searches done: arXiv abs:"arithmetic progressions" AND abs:sumset(s) AND (long OR length); Semantic Scholar
  citations of doi:10.1017/S0963548313000060 filtered by progression/sumset (47 citing papers; only density-aspect
  and A+A+A improvements, e.g. Bloom-Sisask, Ess. Number Th. 2 (2023), arXiv:2302.07211); web search.
- Most recent source confirming openness: Hamel-Laba (arXiv:math/0703749): Green's bound "is the best known result in
  this direction so far" and Ruzsa shows 1/2 "cannot be improved beyond 2/3"; no later improvement found (2026).
- Attackability: 1.

### P112 Uniform L^p bounds for toral eigenfunctions (MEM-012, LD-004, AX1-049) -- STATUS: PARTIALLY SOLVED
- Evidence: T^2: G. Xie, C. Zhang, arXiv:2610.37423 (v2, Nov 2026; unrefereed), Thm (lp:weak): ||F||_{6,inf} <=
  C||F||_2 and ||F||_p <= C_p||F||_2 for 1 <= p < 6, for every eigenfunction on T^2 (extends Cooke-Zygmund p = 4);
  their text: "Theorem ... confirms (T2uniform) for 1 <= p < 6 and reaches p = 6 in weak form"; for J_k(P_n) <=
  C_k|P_n|^k "For k >= 4, the conjecture remains open." n >= 3: subcritical uniform bounds (0.7) are known only with
  N^eps losses (l^2 decoupling, Bourgain-Demeter, Ann. Math. 2015, for p <= 2(n+1)/(n-1)); see Germain-Myerson-Pezzi
  arXiv:2508.05573 (Ars Inveniendi Analytica 2026), which notes that on T^3 the p = 4 bound "incurs an eps-loss".
- What remains: T^2: strong L^6 and all p > 6 (equivalently J_k(P_n) << |P_n|^k for k >= 4 for p = 2k); n >= 3:
  uniform (loss-free) bounds for p < 2n/(n-2).
- Searches done: arXiv id lookups 2610.37423, 2508.05573, 2603.10927 and reading their TeX introductions; arXiv search
  for eigenfunction / discrete restriction torus 2025-2026.
- Most recent source confirming openness: Xie-Zhang arXiv:2610.37423v2 (2026): "For k >= 4, the conjecture remains
  open ... Proving (eq:higher:conjecture) may require new ideas."
- Attackability: 2 (numerics on lattice circles are easy; a proof of strong L^6 looks hard).

### P113 Bourgain's discrete restriction conjecture on T^n, n >= 3 (ZB-048, LD-005, PL-038, AX1-075, AX2-028) -- STATUS: PARTIALLY SOLVED
- Evidence: Proved with N^eps loss for p >= 2(n-1)/(n-3), n >= 4 (Bourgain-Demeter decoupling 2015 combined with
  Bourgain-Demeter, Illinois J. Math. 57 (2013), arXiv:1205.2414, p >= 2n/(n-3)). Without loss, for large p and n >= 5:
  first Cook-Hughes-Palsson, Proc. Edinburgh Math. Soc. 66 (2023) 923-939 (arXiv:2004.02301; numbers of the journal), Theorem 1, for the sphere
  p > 2 + 192/(n-4); with the better error bound of their Section 1.1 their proof gives p > 2n/(n-4) (our reading). This
  range is also the theorem of D. Pezzi, arXiv:2603.10927v2 (2026), Theorem 1.2, unrefereed (logarithmic loss in a larger
  range; the preprint does not cite the earlier result). Pezzi (2026): "Combining the results
  of these two papers yields the conjecture with loss when p >= 2(d-1)/(d-3)." T^3: only interpolation-type
  improvements (Mudgal) beyond the trivial p = 4 / p = infinity bounds.
- What remains: the critical bound M_{p_c} << N^eps, p_c = 2n/(n-2), for every n >= 3; the range
  2n/(n-2) <= p < 2(n-1)/(n-3) (n >= 4) and all p >= 6 for n = 3.
- Searches done: arXiv id lookups 2603.10927, 2508.05573, 1205.2414; TeX of Pezzi's introduction; arXiv search
  "discrete restriction" sphere 2024-2026.
- Most recent source confirming openness: Pezzi arXiv:2603.10927 (2026), Introduction (quoted above).
- Attackability: 1.

### P133 Mass quantization at blow-up for L^2-critical NLS; stability of Bourgain-Wang solutions (ZB-066, PL-029) -- STATUS: PARTIALLY SOLVED
- Evidence: stability part: J. Krieger, W. Schlag, "Non-generic blow-up solutions for the critical focusing NLS in
  1-d", JEMS 11 (2009), arXiv:math/0508576 (codimension-one stable manifolds, "albeit only in the measurable
  category"); F. Merle, P. Raphael, J. Szeftel, "The instability of Bourgain-Wang solutions for the L^2 critical NLS",
  Amer. J. Math. 135 (2013), arXiv:1010.5168 (BW solutions lie on the boundary between blow-up and scattering).
  Multi-bubble BW-type solutions: Roeckner-Su-Zhang arXiv:2110.04107.
- What remains: the quantization conjecture itself (mass concentrating at blow-up equals k||Q||_2^2) for general
  solutions.
- Searches done: arXiv abs:"mass quantization"; abs:quantization AND abs:"blow-up" AND mass-critical NLS;
  ti:"Bourgain-Wang".
- Most recent source confirming openness: Barbu-Roeckner-Zhang survey arXiv:2210.17010 (2022): BW-type multi-bubbles
  "provide new examples for the mass quantization conjecture"; no 2023-2026 resolution found.
- Attackability: 1.

### P134 Sum-free subsets beyond |B|/3 (ZB-072) -- STATUS: SOLVED
- Evidence: B. Bedert, "Large sum-free subsets of sets of integers via L^1-estimates for trigonometric series",
  arXiv:2502.08624 (2025 preprint, no journal reference yet): every set of n integers has a sum-free subset of size >=
  n/3 + c log log n, "This answers a longstanding problem in additive combinatorics, originally due to Erdos."
  Sharpness of 1/3: Eberhard-Green-Manners (Ann. Math. 2014); for k-sum-free (x_1+...+x_k = y) the constant 1/(k+1) is
  sharp (Eberhard, arXiv:1401.6390).
- Remark: for the s_4 variant quoted in the review, Bourgain's additive gain c log|B|/log log|B| is not known to be
  sharp (not posed as a question).
- Searches done: arXiv au:Bedert AND abs:"sum-free"; arXiv abs:"sum-free" AND (k-sum-free OR (k,l) OR n/4).

### P140 Wick ordering (or a substitute) for non-even powers |phi|^p (PL-017, ZB-065) -- STATUS: UNCLEAR
- Evidence: the question is not precise. Related results: without renormalization, regularized 2D models with general
  nonlinearities become trivial (Albeverio-Haba-Oberguggenberger-Russo; Hairer-Ryser-Weber, EJP 17 (2012);
  Oh-Okamoto-Robert, arXiv:1905.06278); Wick (Hermite) renormalization is used only for polynomial nonlinearities
  (Gubinelli-Koch-Oh arXiv:1703.05461 "we restrict the form of the nonlinearity to a polynomial one"); exponential and
  trigonometric nonlinearities are renormalized separately (Oh-Robert-Wang, CMP 2021; sine-Gordon). No construction of
  a non-trivial renormalized |phi|^p measure for non-even p, and no general triviality theorem for all substitutes, was
  found.
- What remains: a precise formulation (e.g. triviality of every local covariant renormalization of |phi|^p, p not even).
- Searches done: arXiv (non-polynomial OR fractional power) AND (renormalization OR Wick) AND (Gibbs measure OR white
  noise); web search on renormalization of |u|^{p-1}u with non-integer p in 2D.
- Attackability: 2.

### P148 Lifting: example in W^{s,4}(R^3;S^1), all s < 3/4, with no W^{1/4,4} lifting (ZC-017) -- STATUS: SOLVED
- Evidence (negative answer: no such example exists): factorization theorem (Brezis-Mironescu, "Sobolev Maps to the
  Circle", 2021, Ch. 7; announced in P. Mironescu, C. R. Math. 346 (2008) 1039-1044, doi:10.1016/j.crma.2008.08.001):
  for 0 < s < 1, sp >= 1, every u in W^{s,p}(Omega;S^1) factors as u = e^{i phi} v with phi in W^{s,p}, v in
  W^{1,sp}(Omega;S^1). For n = 3, p = 4, s >= 1/2: sp = 4s >= 2, so v = e^{i psi} with psi in W^{1,4s} (Bethuel-Zheng),
  and W^{s,4}, W^{1,4s} both embed in W^{1/4,4} (Sobolev: 1 - 3/(4s) >= 1/4 - 3/4 iff s >= 1/2). Hence every u in
  W^{s,4}, s >= 1/2, lifts in W^{1/4,4}; the topological example (s < 1/2) is sharp. The book's Section 8.2
  ("Lifting revisited") uses the factorization to give these alternative lifting spaces. The final two-line
  deduction for (n,p) = (3,4) is the worker's.
- Searches done: web search on the Mironescu decomposition W^{s,p}+W^{1,sp}; web search on "Sobolev maps to the
  circle" lifting loss of regularity (read the book summary and Mironescu's 2008 and 2010 notes).

### P157 BBM limit formula in dimension N >= 2 for BV (ZC-019) -- STATUS: SOLVED
- Evidence: J. Davila, "On an open question about functions of bounded variation", Calc. Var. PDE 15 (2002) 519-527
  (Zbl 1047.46025). zbMATH review: answers the BBM question whether for f in BV(Omega), Omega in R^n,
  lim int int |f(x)-f(y)|/|x-y| rho_i(x-y) = K_{1,n} int |Df|; "L. Ambrosio has already independently obtained a proof".
- Searches done: Crossref query (no hit), zbMATH API au:Davila ti:"open question" (review read).

### P160 Removing eps in Bourgain's Fourier-tail theorem (ZC-051) -- STATUS: SOLVED
- Evidence: G. Kindler, N. Kirshner, R. O'Donnell, "Gaussian noise sensitivity and Fourier tails", Israel J. Math.
  225 (2018) 71-109, doi:10.1007/s11856-018-1646-8 (conference version CCC 2012): Hermite tail bound
  sum_{|beta|>=k} f^(beta)^2 >= Omega(k^{-1/2}) for f: R^n -> {-1,1} with Var f = Omega(1); with the Invariance
  Principle the same Omega(k^{-1/2}) Boolean tail bound holds when all low-degree noisy influences are <= 2^{-O(k)},
  "This improves on a result of Bourgain ..., which only had 1/k^{1/2+o(1)}"; an invariance-free proof gives
  1/(sqrt(k) log^{1.5} k). Confirmed by O'Donnell-Zhao, CCC 2016 (doi:10.4230/LIPIcs.CCC.2016.24): "the optimal bound of
  Omega(k^{-1/2}) was obtained in [KO12]".
- Searches done: arXiv ti:"Gaussian noise sensitivity and Fourier tails" (not on arXiv); web search on removing eps.

### P166 Explicit dependence of k on b in Bourgain-Chang (ZC-022) -- STATUS: SOLVED
- Evidence: D. Palvolgyi, D. Zhelezov, "Query complexity and the polynomial Freiman-Ruzsa conjecture", Adv. Math. 392
  (2021) 108043, arXiv:2003.04648: "The resulting bounds are explicit and improve on the seminal result of Bourgain
  and Chang." Per Bloom-Sawin-Schildkraut-Zhelezov (arXiv:2605.28781, 2026, unrefereed): growth exponent log k/log log
  k "was achieved for A in Z by Palvolgyi and Zhelezov", i.e. k = exp(O(b log b)) suffices; also Mudgal, Math. Ann.
  (arXiv:2303.15910), eta_s >> log s/log log s. Over R this is sharp up to constants (BSSZ: max(|kA|,|A^(k)|) <=
  |A|^{C log k/log log k}).
- What remains (not Bourgain's question): sharp k(b) over Z, which is tied to Erdos-Szemeredi (P175).
- Searches done: arXiv au:Zhelezov AND (few products OR Bourgain OR sum-product); reading BSSZ introduction (TeX).

### P169 Optimal sum-product exponent in F_p (AX1-002) -- STATUS: PARTIALLY SOLVED
- Evidence: the conjectural form "max(|A+A|,|AA|) >= c(eps) min(|A|^{2-eps}, |F|^{1-eps})" is FALSE:
  Bloom-Sawin-Schildkraut-Zhelezov, arXiv:2605.28781 (May 2026, unrefereed), Thm (finite-field-main): constants c > 0,
  f < 1 such that for each delta in (0,1) and p large there is A in F_p with p^{f delta} < |A| < p^delta and
  max(|A+A|,|AA|) <= |A|^{2-c}. Lower bounds: Mohammadi-Stevens, IMRN 2023: |A|^{5/4-o(1)} for |A| < p^{1/2};
  after the sharp prime-field Szemeredi-Trotter theorems of Sep 2026 (both unrefereed): Miao-Xie arXiv:2609.35190,
  max(|A+A|,|AA|) >> min{(p|A|)^{1/2}, |A|^{5/4}}; A. Lewko arXiv:2609.27023, max(|A+A|,|AA|) >>_eps
  |A|^{52/41-eps} for |A| <= p^{41/71} and |A|^{49/38-eps} for |A| <= p^{1/3} (the real-number exponent of Bloom's
  method, transferred to F_p).
- What remains: "the optimal value of eps": with |A| = p^{delta} small, the exponent of |A| is now known to lie
  between 49/38 (up to eps) and 2 - c.
- Searches done: arXiv id lookup and TeX of 2605.28781; arXiv/web search for F_p sum-product exponents 2023-2026;
  TeX of 2609.27023 (statements in the introduction and Section on sum-product); Semantic Scholar citations of
  arXiv:2609.27023 (11 citing papers).
- Most recent source confirming openness: Lewko (Sep 2026) and BSSZ (2026); the gap between 49/38 and 2 - c is
  explicit in both.
- Attackability: 1.

### P170 Sum-product structure theorem in arbitrary finite fields, constants independent of delta (AX1-003) -- STATUS: SOLVED
- Evidence: T. Tao, "The sum-product phenomenon in arbitrary rings", Contrib. Discrete Math. 4 (2009), arXiv:0806.2497,
  Thm "Sum-product phenomenon in division rings": if |A+A|, |A.A| <= K|A| then A lies in a.S + O(K^{O(1)}) with S a
  finite subring (a subfield when D is a field), |S| << K^{O(1)}|A|, absolute constants and no |F|^delta hypothesis;
  Tao notes that the field case is Tao-Vu, Additive Combinatorics (2006), Thm 2.55, where "the hypothesis |A| >=
  |R|^delta was removed".
- Searches done: arXiv id lookup 0806.2497 and TeX (intro and Section 5).

### P174 Euclidean Kakeya in R^3 via Bourgain's discretized sum-product theorem (AX1-007) -- STATUS: SOLVED
- Evidence: N. Katz, J. Zahl, "An improved bound on the Hausdorff dimension of Besicovitch sets in R^3", JAMS 32
  (2019) 195-259, arXiv:1704.07210: dimension >= 5/2 + eps_0; their text: "Our proof will loosely follow the strategy
  used in [BKT] ... We will then use a variant of Bourgain's discretized sum-product theorem" (with a reduction to
  Bourgain's discretized projection theorem). Superseded: H. Wang, J. Zahl, arXiv:2502.17655 (2025 preprint), Kakeya
  sets in R^3 have Minkowski and Hausdorff dimension 3.
- Searches done: arXiv id lookups; grep of the Katz-Zahl TeX.

### P175 Erdos-Szemeredi conjecture over Z, k-fold version (AX1-008, ZD-026) -- STATUS: STILL OPEN
- Evidence: false over R (Bloom-Sawin-Schildkraut-Zhelezov arXiv:2605.28781, 2026, unrefereed: max(|A+A|,|AA|) <=
  |A|^{2-c}; for k >= 3, max(|kA|,|A^(k)|) <= |A|^{C log k/log log k}), but the constructions use number fields of
  degree ~ log|A|. Best lower bound for A in R (hence Z): |A|^{4/3 + 10/4407 - eps} (A. Cushman, arXiv:2512.13849,
  2025 preprint).
- Most recent source confirming openness: BSSZ (2026): the conjecture "may still be true in number fields of bounded
  degree (and, in particular, the original setting of Z)".
- Searches done: arXiv au:Cushman AND abs:"sum-product"; BSSZ TeX introduction.
- Attackability: 1.

### P176 Bourgain-Chang k-fold theorem for real sets (AX1-009, ZC-021) -- STATUS: SOLVED
- Evidence: per BSSZ arXiv:2605.28781 (2026, unrefereed): "It follows from work of Mudgal [IMRN 2024,
  arXiv:2308.04191] and the recent resolution of the weak polynomial Freiman-Ruzsa conjecture by Gowers, Green,
  Manners, and Tao [Ann. Math. 201 (2025)] that, for any A in R, for all k >= 3, max(|kA|,|A^(k)|) >= |A|^{(log
  k)^c}". BSSZ also show the exponent cannot exceed C log k/log log k over R.
- What remains (not Bourgain's): the sharp exponent over R (expected log k/log log k).
- Searches done: arXiv au:Mudgal (2303.15910, 2308.04191); au:Gowers AND au:Green AND au:Manners AND au:Tao; BSSZ TeX.

### P181 H^1 bound on |u_eps| for GL minimizers with H^{1/2} data (IHES OP 4) (ZC-011) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: Open Problem 4 of Bourgain, Brezis and Mironescu (2004) has a positive answer for all g
  in H^(1/2)(dG;S^1) and all minimizers: int |grad|u_eps||^2 + int V_eps(u_eps) <= C_G (1+||g||^2). Paper:
  papers/p181-ginzburg-landau-minimizers-modulus-jacobian.pdf (AI-generated; two hostile audits and two blind
  reconstructions of each of the two main theorems; not checked by a human). Known before: the interior case (Bethuel,
  Orlandi and Smets, 2005) and dimension two (Monteil, Rodiac and Van Schaftingen, ARMA 242 (2021), Theorem 7.3).
- Evidence: interior bound: Bethuel-Orlandi-Smets, "Improved estimates for the Ginzburg-Landau equation: the elliptic
  case", Ann. SNS Pisa (5) 4 (2005) 319-355, Prop. 1.3 with Thm 1.1 (bound on int_{B_{1/2}} |grad|u_eps||^2 when
  E_eps <= M_0|log eps|, which holds for minimizers with H^{1/2} data). Their global Corollary 1.4 only controls
  int (|grad|u_eps||^2 + V_eps) (1 + |log dist(x, boundary)|)^{-1} <= C Phi(E_eps/|log eps|).
- What remains: the bound up to the boundary, int_G |grad|u_eps||^2 <= C, for general g in H^{1/2}(boundary; S^1).
- Searches done: arXiv ti:"Improved estimates for the Ginzburg-Landau equation" (none); arXiv abs:Ginzburg-Landau AND
  H^{1/2} AND (modulus OR Mironescu); Semantic Scholar citations of doi:10.1007/s10240-004-0019-5 (127, filtered;
  closest: Fu-Wang-Wang SIMA 58 (2026), arXiv:2508.01811, interior compactness for Landau-de Gennes); web search.
- Most recent source confirming openness: none states OP 4 is open explicitly; the BOS weight (2005) is the latest
  global estimate found.
- Attackability: 3 (precise; a boundary estimate for minimizers, e.g. first for smooth or W^{1,2} boundary data with
  constants depending only on ||g||_{H^{1/2}}, is plausible but technical).

### P193 Optimality of the threshold delta < sqrt(2) in the degree estimate (ZC-016) -- STATUS: SOLVED
- Evidence: H.-M. Nguyen, "Optimal constant in a new estimate for the degree", J. Anal. Math. 101 (2007) 367-395,
  doi:10.1007/s11854-007-0014-0: the Bourgain-Brezis-Nguyen estimate |deg g| <= C(delta) * (integral over
  {|g(x)-g(y)| > delta} of |x-y|^{-2N}), g in C(S^N, S^N), holds for every 0 < delta < l_N = sqrt(2 + 2/(N+1)) and
  fails for delta >= l_N. So sqrt(2) is not the optimal threshold; the sharp one is l_N (sqrt(3) for N = 1).
  Restated in H.-M. Nguyen, C. R. Math. 355 (2017) 1046-1049, arXiv:1710.02994, Introduction: "(BBN) holds for
  0 < delta < l_d = sqrt(2 + 2/(d+1)) ... It was also shown there that (BBN) does not hold for delta >= l_d."
- Searches done: Crossref bibliographic query for the 2007 paper (journal metadata); arXiv id lookup and TeX of
  arXiv:1710.02994 (introduction, history paragraph).

### P195 Degree estimate with a threshold for continuous maps S^N -> S^N (CPAM Open Problem 2) (ZC-014) -- STATUS: SOLVED
- Evidence: J. Bourgain, H. Brezis, H.-M. Nguyen, "A new estimate for the topological degree", C. R. Math. 340 (2005)
  787-791, doi:10.1016/j.crma.2005.04.007, Thm 1.1, quoted verbatim in arXiv:1710.02994: "Let d >= 1. For every
  0 < delta < sqrt(2), there exists a positive constant C(delta) such that, for all g in C(S^d, S^d), |deg g| <=
  C(delta) [integral over |g(x)-g(y)| > delta of |x-y|^{-2d}]". With delta = 1/10 this is exactly Open Problem 2 of
  Bourgain-Brezis-Mironescu (CPAM 58 (2005) 529-551), answered positively for every N. Sharp threshold
  l_N = sqrt(2 + 2/(N+1)): Nguyen, J. Anal. Math. 101 (2007) (see P193).
- Note: the follow-up Brezis Open Problem 5.2 (a simpler proof of the sqrt(3) estimate on S^1 and its best constant)
  has a complete answer claimed in C. Ji, K. Sheng, arXiv:2611.35920 (Nov 2026, unrefereed).
- Searches done: TeX of arXiv:1710.02994 (statement of the BBN theorem); arXiv id lookup 2611.35920.

### P196 Kronecker's degree bound as the limit p -> N of the W^{N/p,p} estimate (ZC-015) -- STATUS: SOLVED
- Evidence (N >= 2): H.-M. Nguyen, "A refined estimate for the topological degree", C. R. Math. 355 (2017)
  1046-1049, arXiv:1710.02994, proves Brezis' conjecture C(delta) = C delta^d in the BBN estimate for d >= 2 ("we
  confirm Brezis' conjecture for d >= 2. The conjecture is still open for d = 1"). Worker's two-line deduction (not
  stated by Nguyen): multiply |deg g| <= C delta^N * #{|g(x)-g(y)| > delta}-integral by delta^{p-N-1} and integrate
  over 0 < delta < 1 (layer cake); this gives |deg g| <= C (p-N)/p * double integral of |g(x)-g(y)|^p |x-y|^{-2N}
  for N < p <= N+1, i.e. C_{p,N} = O(p - N) in (0.9). Letting p -> N and using the BBM limit formula recovers (0.9').
- Evidence (N = 1, Brezis's Open Problem 5.1 per the cataloger): D. Martino, K. Mazowiecka, A. Schikorra,
  arXiv:2606.15713 (Jun 2026, unrefereed): "In particular, Brezis' Favorite Open Problem 5.1 is completely settled";
  X. Dou, Z. Jin, arXiv:2605.24626 (May 2026, unrefereed): sharpened constants in two degree inequalities for circle
  maps "as p -> 1+ or delta -> 0+", answering "two open problems posed by Brezis".
- What remains: nothing of the question (sharp constants for N >= 2 are not asked).
- Searches done: TeX of arXiv:1710.02994; arXiv id lookups 2605.24626 and 2606.15713 (abstracts).

### P197 Bourgain's 2005 prime-field questions: incidences for curves, |A(A+1)|, two-variable expanders (LD-014) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Incidences: sharp Szemeredi-Trotter-type bounds over F_p are now claimed for lines (A. Lewko,
    arXiv:2609.27023; Miao-Xie, arXiv:2609.35190; both Sep 2026, unrefereed) and for two-parameter curve families:
    Le Quang-Ham, arXiv:2609.33327 (Sep 2026, unrefereed): K_{k,k}-free incidence graphs on F^2 x F^2 defined by
    bounded-complexity polynomial conditions have O((mn)^{2/3} + m + n + mn/p) edges; "We also prove this bound for
    incidences between points and distinct geometrically irreducible components of a two-parameter polynomial
    family". Earlier, non-sharp: conics (Mohammadi-Pham-Warren, Eur. J. Combin. 107 (2023), arXiv:2111.04072),
    cubics (Warren, arXiv:2211.09465).
  - |A(A+1)|: >> |A|^{6/5} (Stevens-de Zeeuw, arXiv:1609.06284); >~ |A|^{11/9} for |A| < p^{1/4} (Warren, Moscow J.
    Comb. Number Th. 8 (2019) 247-261, arXiv:1812.01981); Yao Zhi, arXiv:2611.24034 (Nov 2026, unrefereed): "bounds
    with exponent 49/38 for shifted products and shifted quotients".
  - Two-variable expander: |f(A,B)| >> N^{5/4} for f = x^2 + xy, improving Bourgain's exponent (Stevens-de Zeeuw).
- What remains: optimal exponents (|A(A+1)| is expected to be |A|^{2-o(1)} for |A| <= p^{1/2}); incidence bounds
  over F_p for curve families with three or more parameters (e.g. arbitrary circles).
- Searches done: Semantic Scholar citations of arXiv:1609.06284 (124 citing papers, keyword-filtered); Semantic
  Scholar citations of arXiv:2609.27023 (11); arXiv id lookups of every preprint cited above.
- Most recent source confirming openness: Yao Zhi (Nov 2026) improves the shifted-product exponent only to 49/38;
  Le Quang-Ham (Sep 2026) covers only two-parameter families.
- Attackability: 2.

### P200 Nontrivial bounds for multilinear sums S_k(xi, A) with |A| > p^{1/k} (ZC-023) -- STATUS: SOLVED
- Evidence: J. Bourgain, "Multilinear exponential sums in prime fields under optimal entropy condition on the
  sources", GAFA 18 (2009) 1477-1502, doi:10.1007/s00039-008-0691-6. zbMATH review (Zbl 1162.11043): |sum over
  x_i in A_i of e_p(x_1...x_r)| < p^{-delta'} |A_1|...|A_r| whenever |A_i| > p^delta (0 < delta < 1/4) and
  prod |A_i| > p^{1+delta}, with delta' > (delta/r)^{C_r}. Taking A_1 = xi*A, A_2 = ... = A_k = A with
  |A| > p^{1/k+eps} gives |S_k(xi, A)| < p^{-delta'(eps,k)} |A|^k for every xi != 0.
- What remains: only the endpoint without eps (|A| = p^{1/k + o(1)}), which the question does not single out.
- Searches done: zbMATH API query an:1162.11043 (review read); arXiv search abs:"multilinear exponential sums"
  (later papers, e.g. Kerr-Macourt arXiv:1901.00975, refine weights; nothing contradicts).

### P201 Uniform expansion of SL_2(Z/qZ) Cayley graphs for composite q (ZC-024, ZD-002) -- STATUS: SOLVED
- Evidence: square-free q: J. Bourgain, A. Gamburd, P. Sarnak, "Affine linear sieve, expanders, and sum-product",
  Invent. Math. 179 (2010) 559-644. Arbitrary q: J. Bourgain, P. P. Varju, "Expansion in SL_d(Z/qZ), q arbitrary",
  Invent. Math. 188 (2012) 151-173, arXiv:1006.3365: for S in SL_d(Z) generating a Zariski-dense subgroup, the
  Cayley graphs of SL_d(Z/qZ) with respect to S mod q form an expander family over all q. This covers both the
  2006 SL_2 expectation and the 2008 SL_d conjecture.
- Searches done: arXiv id lookup 1006.3365 (abstract and journal reference); TeX of arXiv:2608.00755
  (Becker-Breuillard, introduction: history of uniform and non-uniform expansion results).

### P206 Pauli partners with hat f(n) = +-hat g(n) and different winding numbers (AX1-011) -- STATUS: STILL OPEN
- Evidence: no follow-up found. The 13 citing papers of the Bourgain-Kozma paper (JEMS 9 (2007), arXiv:math/0612192)
  include J.-P. Kahane's expository arXiv:1003.5748 (no +- variant discussed), H. Brezis, Rend. Lincei 34 (2023),
  doi:10.4171/rlm/1008 (cites the main theorem only), and Frank-Ivanisvili arXiv:2607.25862 (a different question).
- Searches done: Semantic Scholar citations of arXiv:math/0612192 (13, all abstracts read); TeX of arXiv:1003.5748
  (grep for sign and "winding"); arXiv search abs:"winding number" AND abs:Fourier AND (abs:modulus OR abs:phase
  OR abs:"absolute values") (only the Bourgain-Kozma paper itself is relevant).
- Most recent source confirming openness: Bourgain-Kozma, JEMS 9 (2007): "Another interesting question which we
  cannot address at this is time is whether one can strengthen |hat f(n)| = |hat g(n)| to hat f(n) = +- hat g(n)."
  No later statement found.
- Attackability: 2 (a construction would need a long de Leeuw-Kahane-Katznelson-type iteration; medium-hard).

### P208 Growth of (1/M) sum_{m<=M} 1/|e^{2 pi i m alpha} - 1| for typical alpha (ZC-029) -- STATUS: SOLVED
- Evidence: the remark is not a precise question; it is answered by the literature on Diophantine sums, since
  |e^{2 pi i x} - 1| = 2|sin(pi x)| is comparable to ||x||. V. Beresnevich, A. Haynes, S. Velani, "Sums of
  reciprocals of fractional parts and multiplicative Diophantine approximation", Memoirs AMS 263 (2020),
  arXiv:1511.06862: bounds for sum_{n<=N} ||n alpha||^{-1} in terms of the continued fraction of alpha, "sharp up to
  a constant factor" (as summarized by Borda); B. Borda, Acta Arith. 212 (2024) 373-389, arXiv:2305.07394: "we remove
  the constant factor gap ... and thus find the precise asymptotics for a wide class of irrationals"; R. Fregoli,
  arXiv:2304.02566 (v3 2025): "generalise a result of Kruse (1964) concerning the almost sure order of magnitude of
  sums of reciprocals of fractional parts and solve a conjecture posed by Beresnevich, Haynes, and Velani";
  B. Borda, L. Fruhwirth, M. Hauke, Selecta Math. 31 (2025) no. 53, arXiv:2308.12085: limit laws with rates for
  random alpha (extending Sinai-Ulcigrai and Dolgopyat-Fayad). For typical alpha the average grows like log M up to
  heavy-tailed fluctuations, with almost-sure bounds and limit laws known.
- Searches done: arXiv search abs:"reciprocals of fractional parts" (9 hits read); arXiv id lookups and abstracts of
  1511.06862, 2305.07394, 2304.02566, 2308.12085.

### P227 Few products, many sums for real and complex sets: (0.4') (ZD-010) -- STATUS: SOLVED
- Evidence: A in R: A. Mudgal, IMRN 2024, arXiv:2308.04191, Prop 6.2 (conditional on weak polynomial
  Freiman-Ruzsa over Z), with the weak PFR theorem of Gowers-Green-Manners-Tao, Ann. Math. 201 (2025) 515-549:
  |AA| <= K|A| implies E_+(A) <= K^{O(1)}|A|^2, hence |A+A| >= K^{-O(1)}|A|^2, i.e. (0.4') with eps(delta) = O(delta).
  A in C: Mudgal, arXiv:2411.10404, Prop 1.5 (E_+(A) <= K^{O(1)}|A|^2 when |A.A| <= K|A|), as reported in
  Harrison-Mudgal-Schmidt, arXiv:2603.06483, Section 2.2. The same chain is quoted by Bloom-Sawin-Schildkraut-
  Zhelezov, arXiv:2605.28781 (2026).
- Searches done: arXiv id lookups 2308.04191, 2411.10404, 2603.06483; TeX of 2605.28781 (introduction, where the
  real case is quoted as a consequence of Mudgal and GGMT).

### P229 Singularity probability of Bernoulli +-1 matrices is (1/2+o(1))^n (AX1-017) -- STATUS: SOLVED
- Evidence: K. Tikhomirov, "Singularity of random Bernoulli matrices", Ann. of Math. 191 (2020) 593-634,
  arXiv:1812.09016: P(M_n singular) = (1/2 + o_n(1))^n.
- Searches done: arXiv id lookup and TeX of 1812.09016 (main theorem).

### P230 Exact exponential singularity rate P(mu) for sparse +-1 matrices, 1/2 < mu <= 1 (AX1-018) -- STATUS: SOLVED
- Evidence: V. Jain, A. Sah, M. Sawhney, "Singularity of discrete random matrices", Geom. Funct. Anal. 31 (2021)
  1160-1218, doi:10.1007/s00039-021-00580-6, arXiv:2010.06554. For xi not uniform on its support:
  "P[M_n(xi) is singular] = P[zero row or column] + (1+o_n(1)) P[two equal (up to sign) rows or columns]"; for xi
  uniform on its support (here mu = 2/3): "P[M_n(xi) is singular] = (1+o_n(1))^n P[two rows or columns are equal]".
  With P(xi = 0) = 1 - mu, P(xi = +-1) = mu/2 this gives P(mu) = max(1 - mu, 1 - 2mu + 3mu^2/2), the BVW lower
  bound, for all 1/2 < mu <= 1 (mu = 1 is Tikhomirov's theorem, P229).
- Searches done: arXiv id lookups 2010.06554 and 2010.06553 (the latter is a different paper, "Sharp invertibility
  of random Bernoulli matrices"); Crossref query for the journal version.

### P232 Cilleruelo-Granville: arcs of length lambda^delta on |x| = lambda contain O_delta(1) lattice points (AX1-020, AX1-038, AX2-019) -- STATUS: STILL OPEN
- Evidence: known for delta < 1/2 (Cilleruelo-Cordoba, PAMS 115 (1992) 899-905; delta = 1/3 Jarnik); at
  delta = 1/2 only O(log lambda) (Bourgain-Rudnick, Lemma 2.1 of the 2015 nodal intersections paper,
  arXiv:1308.4247). A claimed disproof for every delta in (1/2, 1), K. Oganesyan arXiv:2107.09991 (2021), was
  withdrawn by its author ("withdrawn because of a mistake in Lemma 2").
- Searches done: arXiv search abs:"lattice points" AND (abs:arc OR abs:arcs) AND abs:circle; TeX of
  arXiv:2606.08650 (Zhang-Zhu, remark on lattice points in caps).
- Most recent source confirming openness: C. Zhang, Z. Zhu, arXiv:2606.08650 (Jun 2026), Remark after the endpoint
  bounds: "For 1 <= L <= lambda^{1/2}, we conjecture that the correct bounds should be T_{d,1}(lambda,L;C) <~ 1
  ... Cilleruelo-Cordoba proved that T_{2,1}(lambda,lambda^delta;C) <~_delta 1, delta < 1/2 ... Bourgain-Rudnick
  proved that T_{2,1}(lambda,lambda^{1/2};C) <~ log lambda."
- Attackability: 1.

### P233 Bourgain-Rudnick: uniform L^2 restriction of toral eigenfunctions to curved hypersurfaces in every dimension (AX1-021, AX1-046, LD-017, MEM-015) -- STATUS: PARTIALLY SOLVED
- Evidence: d = 2, 3 (and partial results in higher d): J. Bourgain, Z. Rudnick, GAFA 22 (2012) 878-937,
  arXiv:1105.0018. New in four dimensions: C. Demeter, "On the Bourgain-Rudnick eigenfunction restriction conjecture
  in four dimensions", arXiv:2611.29806 (Nov 2026, unrefereed): "a uniform upper L^2 bound for eigenfunctions of the
  four-dimensional flat torus on the compact paraboloid P^3", via the Du-Zhang fractal restriction theorem. Related
  restriction bounds: Zhang-Zhu arXiv:2606.08650 (2026).
- What remains: general curved real-analytic hypersurfaces in T^d for d >= 4 (Demeter treats one model surface in
  d = 4 and lists "further possible extensions"); matching lower bounds.
- Searches done: arXiv search abs:restriction AND abs:eigenfunctions AND abs:torus AND (abs:hypersurface OR
  abs:hypersurfaces OR abs:paraboloid) (hits: Demeter 2026, Hezari-Riviere arXiv:1801.07858 on equidistribution
  along hypersurfaces for density-one subsequences, Bourgain-Rudnick 2010); arXiv id lookups 2611.29806, 2606.08650.
- Most recent source confirming openness: Demeter (Nov 2026), whose title and abstract present the four-dimensional
  paraboloid case as progress on the conjecture.
- Attackability: 3 (Demeter's method of slicing plus fractal restriction may extend to other quadrics in T^4).

### P234 Uniform resonance-free strip Re(s) > delta - eps for congruence covers (AX1-023) -- STATUS: SOLVED
- Evidence: H. Oh, D. Winter, "Uniform exponential mixing and resonance free regions for convex cocompact congruence
  subgroups of SL_2(Z)", J. Amer. Math. Soc. 29 (2016) 1069-1115, arXiv:1410.4401: a resonance-free strip
  Re(s) > delta - eps, uniform over square-free q without small prime factors, for every convex cocompact Gamma
  (any delta, so including delta <= 1/2), by combining Dolgopyat's method with BGS expansion as BGS anticipated.
- Later extensions: L. Soares, arXiv:2101.05757 (uniform resonance-free regions for convex cocompact surfaces and
  expanders); P. Sarkar, arXiv:2006.07787 and arXiv:2606.18674 (thin subgroups of SO(n,1)).
- Searches done: arXiv id lookup 1410.4401 (abstract, journal reference); arXiv search abs:"resonance free" AND
  abs:congruence (5 hits, all consistent).

### P236 BGS Conjecture 1.5 (Lubotzky): expansion modulo square-free q (ZD-018) -- STATUS: SOLVED
- Evidence: A. Salehi Golsefidy, P. P. Varju, "Expansion in perfect groups", GAFA 22 (2012) 1832-1891,
  arXiv:1108.4900: for Lambda in GL_n(Z) with perfect Zariski closure, the Cayley graphs of Lambda/Lambda(q),
  q square-free, form an expander family, which is Conjecture 1.5.
- Searches done: arXiv id lookup 1108.4900 (abstract and journal reference); catalog cross-reference (ZD-027, under
  P339, quotes the result as Theorem 3 of Bourgain's survey).

### P244 Optimal error term in sector counts for thin Fuchsian groups (AX1-025) -- STATUS: UNCLEAR
- Evidence: Bourgain-Kontorovich-Sarnak, GAFA 20 (2010), arXiv:1001.4541, prove error O(T^{1/4 + 2delta(3/4)}...)
  and call the Lax-Phillips-type remainder T^{2/3 + 2delta/3} "natural". Later effective counting for thin and
  geometrically finite groups: S. Edwards, H. Oh, Duke Math. J. 170 (2021) 3417-3458, arXiv:2001.03377 (exponential
  mixing with a rate tied to the spectral gap); P. Sarkar, D. Winter, Compositio 157 (2021), arXiv:2004.14551;
  I. Vinogradov, arXiv:1204.5498 (effective bisector counting, delta > 1 in PSL_2(C)); A. Kontorovich, C. Lutsko,
  arXiv:2205.13004 and arXiv:2401.07740 (Lax-Phillips-style orbit counting). None of these states the sector
  estimate with characters (n,k) and the remainder T^{2/3 + 2delta/3}.
- What remains (if open): BKS's sector estimate with the Lax-Phillips remainder, uniformly in (n,k).
- Searches done: Semantic Scholar citations of arXiv:1001.4541 (61 citing papers, keyword-filtered); arXiv search
  (abs:sector OR abs:bisector) AND abs:counting AND (abs:"geometrically finite" OR abs:thin OR abs:"convex
  cocompact"); abstracts of the papers above.
- Most recent source confirming openness: none found; the remark is soft ("can surely be improved with some
  effort"), so a later paper may contain the improvement implicitly.
- Attackability: 2.

### P248 Uniform expansion of SL_n(Z/qZ) with respect to arbitrary generators (AX1-029) -- STATUS: STILL OPEN
- Evidence: partial results only. Breuillard-Gamburd (2010): uniform expansion of SL_2(F_p) for a density-one set of
  primes. O. Becker, E. Breuillard, "Uniform expansion in finite groups of Lie type", arXiv:2608.00755 (Aug 2026,
  unrefereed): bounded-rank G(p) have uniform expansion "except perhaps when p belongs to a small family of
  exceptional primes", and for prime powers q the possible exceptions have "dimension zero". Composite q and the full
  set of primes are not covered.
- Searches done: arXiv search abs:"uniform expansion" AND (abs:"simple groups" OR abs:SL_2 OR abs:Lubotzky); arXiv
  search abs:"uniform expanders" AND abs:generators; TeX of 2608.00755 (introduction); abstract of the companion
  arXiv:2512.15364.
- Most recent source confirming openness: Becker-Breuillard (Aug 2026): "It remains an open problem, even for SL_2,
  to determine whether the exceptional set of bad primes B_eps can be entirely disposed of."
- Attackability: 1.

### P250 Norm-squares of SL_2(O_K) for other imaginary quadratic K (AX1-031) -- STATUS: STILL OPEN
- Evidence: no follow-up found. Bourgain-Kontorovich, "On a theorem of Friedlander and Iwaniec", C. R. Math. 348
  (2010), doi:10.1016/j.crma.2010.08.004, arXiv:1008.0825: every odd n >= 3 is ||gamma||^2 for some gamma in
  SL(2, Z[i]); "it cannot replace the Gaussian integers above by the ring of integers of another number field, even
  an imaginary quadratic extension (as suggested to us by John Friedlander)".
- Worker's reformulation (unverified, for orientation): for O_K = Z[sqrt(-d)], writing the entries as P + sqrt(-d)M'
  etc. with P, M, P', M' in Z^2, the problem becomes |P|^2 + d|M'|^2 = n + 2, |M|^2 + d|P'|^2 = n - 2,
  P.P' = M.M' (plus parity conditions), a simultaneous representation problem by a quaternary quadratic system.
- Searches done: Semantic Scholar citations of arXiv:1008.0825 and of the CRAS DOI (0 citing papers each); arXiv
  search abs:"Friedlander and Iwaniec" AND (abs:SL OR abs:"Gaussian integers" OR abs:norm); arXiv search for
  imaginary quadratic SL_2 norm representations; web search.
- Most recent source confirming openness: Bourgain-Kontorovich (2010) itself; no later mention found.
- Attackability: 3 (computations for K = Q(sqrt(-2)), Q(sqrt(-3)) are easy; a proof for one K via a class-number-one
  genus may be within reach).

### P252 Optimal exponent c_0 in Bourgain's Theorem C (sum over b in B of E(A, bA) in F_p) (AX1-033) -- STATUS: STILL OPEN
- Evidence: no paper determines c_0; BDFKK (Duke 159 (2011), arXiv:1008.4535) only note c_0 < 1 from
  A = B = {1, ..., [sqrt(p)]}. Worker's deduction (needs audit), which settles the question if the Sep 2026 sharp
  prime-field Szemeredi-Trotter theorem is correct (Miao-Xie arXiv:2609.35190: I(P,L) << |P||L|/p + (|P||L|)^{2/3} +
  |P| + |L|; Lewko arXiv:2609.27023 v3, Oct 2026: "at most 3(mn)^{2/3}+m+n+2mn/p incidences", coefficient 1 on mn/p
  over F_p, and "The incidence inequalities with exact constants have been formalized in Lean"; both unrefereed).
  Theorem C as quoted in BDFKK (arXiv version, Proposition 3) assumes |A| >= |B| and reads
  sum_{b in B} E(A, bA) << (min(p/|A|, |B|))^{-c_0} |A|^3 |B|:
  - Upper bound c_0 = 1/2. Put P = A x A. Then sum_{b in B} E(A, bA) = sum of |l cap P|^2 over all lines l whose
    direction is in B. Lines with |l cap P| ~ k number at most min(|B||A|^2/k, |A|^4/k^3) (trivial count, and the
    incidence bound in its (|P||L|)^{2/3} regime). The other regimes contribute O(|A|^4|B|/p + |A|^3 + |A|^2|B|).
    Summing dyadic k gives sum_b E(A, bA) << |A|^3 |B|^{1/2} whenever |B| <= min(|A|, p/|A|). If |B| > p/|A|,
    split B into pieces of size p/|A|. So Theorem C holds with c_0 = 1/2.
  - Lower bound c_0 <= 1/2. Take A = {1, ..., N}, B = {x/y mod p : 1 <= x, y <= sqrt(M), gcd(x,y) = 1},
    M <= N, prime p > max(4N sqrt(M), NM). Then E(A, (x/y)A) >~ N^3/max(x,y), so sum_b E(A, bA) >~ N^3 sqrt(M)
    ~ |A|^3 |B|^{1/2}, while min(p/|A|, |B|) = |B|.
- What remains: an audit of the two-paragraph argument and a check of the cited incidence theorem. The only explicit
  value quoted by BDFKK is c_0 = 1/10430 (from their reference [BGlib]); the same argument run with the older
  prime-field incidence bounds (Stevens-de Zeeuw 2017) would give a smaller exponent, and only in a restricted range.
- Searches done: TeX of arXiv:1008.4535 (statement of Theorem C and the remark on c_0); Semantic Scholar citations of
  arXiv:1008.4535 (257 citing papers, keyword-filtered); Semantic Scholar citations of arXiv:2609.27023 (11,
  abstracts read); TeX of 2609.27023 (applications) and abstracts of 2609.35190 and 2609.27023v3; none states this
  energy sum.
- Most recent source confirming openness: BDFKK (2011): "It would be interesting to find best possible value for
  c_0"; no later statement found.
- Attackability: 5 (the answer c_0 = 1/2 appears to follow in a page from the 2026 incidence theorem; needs audit
  and write-up).

### P253 BDFKK sharp sumset exponent |A+B| >= (|A||B|)^{tau'} in {0,...,M-1}^r (MEM-002, LD-001) -- STATUS: SOLVED
- Deep-status pointer: targets/bdfkk-sumset/STATUS.md (verdict copied). F. Goncalves, D. Radchenko, "Sharp Lower
  Bounds for Sumsets in Hypercubes", arXiv:2607.01458 (v1, 1 Jul 2026, unrefereed): a sharp lower bound
  ||f_1 sup* ... sup* f_n||_1 >= prod_j ||f_j||_{p_{S,m_j}} for sup-convolutions of nonnegative functions supported
  on {0,...,m_j}^d, S = m_1 + ... + m_n, p_{S,m} = S log(m+1)/(m log(S+1)); with n = 2, m_1 = m_2 = M - 1 and
  f = 1_A, g = 1_B it gives |A+B| >=
  (|A||B|)^{tau'_M}, tau'_M = log(2M-1)/(2 log M), for all A, B in {0,...,M-1}^r, exactly BDFKK's "Likely, (5.1)
  holds with tau = tau'". Deep-status confidence: high (main proof chain checked; numerical sanity checks).
- What remains: nothing of the BDFKK question.
- Searches done: see the deep-status file (full TeX read; arXiv listing and citations checked on 5 Dec 2026).

### P270 Constant-degree monotone expanders by any other method (e.g. probabilistic) (AX1-052) -- STATUS: STILL OPEN
- Evidence: the Bourgain-Yehudayoff construction (GAFA 23 (2013) 1-41, arXiv:1108.2555) is still the only one.
  Citing papers use it rather than replace it: Dujmovic-Sidiropoulos-Wood, Chicago J. Theor. Comput. Sci. 2016,
  arXiv:1501.05020 (layouts of expanders built from BY monotone expanders); Boutonnet-Ioana-Salehi Golsefidy,
  arXiv:1503.06473 (local spectral gap in simple Lie groups, same circle of methods).
- Searches done: Semantic Scholar citations of the GAFA version doi:10.1007/s00039-012-0200-9 (21 citing papers,
  abstracts read); arXiv search abs:"monotone expander" OR abs:"monotone expanders" (no new construction);
  arXiv id lookup 2511.02670.
- Most recent source confirming openness: Z. Dvir, "Tensor rank and dimension expanders", arXiv:2511.02670 (Nov
  2025): "The construction in [BY13] is the only known construction (or even existence proof) of constant degree
  monotone expanders".
- Attackability: 2 (a probabilistic proof would be significant by the Dvir-Wigderson connection; BY explain why
  natural random models fail).

### P291 Dos Santos Ferreira-Kenig-Salo question: uniform L^{2n/(n+2)} -> L^{2n/(n-2)} resolvent bounds on |Im zeta| >= delta (AX1-073) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: partial progress of this project (hostile audit passed, no blind reconstruction, not
  checked by a human): a negative answer on the flat torus T^n and on all rational tori for n = 3 and every even n >=
  4. For n = 3, 4 this follows from published results. Odd n >= 5 and almost every irrational torus stay open. See the
  problem sheet.
- Update of 22 December 2026: the best known region for flat tori is now the one on the sheet of P292: abs(mu) >=
  lambda^{-1/2+kappa} for n = 3 (arXiv:2508.05573) and abs(mu) >= lambda^{-(3n-4)/(5n-4)+kappa} for n >= 4
  (arXiv:2104.13274).
- Evidence: negative for the round sphere and Zoll manifolds: Bourgain-Shao-Sogge-Yao, Comm. Math. Phys. 333
  (2015) 1483-1527, arXiv:1204.3927, Thm 1.1; a positive answer for any (M,g) would need N(lambda + 1/lambda) -
  N(lambda - 1/lambda) = O(lambda^{n-2}), "an almost impossibly strong condition". Flat tori, best known: J. Hickman,
  Math. Res. Rep. 1 (2020), arXiv:1907.08131 ("A new range of uniform L^p resolvent estimates is obtained in the
  setting of the flat torus"; per the cataloger, writing zeta = (lambda + i mu)^2, it needs
  |mu| >= lambda^{-1/3+eps}, i.e. |Im zeta| >~ lambda^{2/3+eps}, far from |Im zeta| >= delta); Germain-Myerson,
  Forum Math. Sigma 2022, arXiv:2104.13274, and Math. Ann., arXiv:2207.02967 (spectral projectors on thin shells;
  conjectures partly proved); D. Pezzi, arXiv:2603.10927 (2026, unrefereed): loss-free discrete restriction on T^d
  only for p > 2d/(d-4), d >= 5.
- What remains: tori (and any manifold with sharp spectral counting in windows of width 1/lambda). Per the
  cataloger, on T^n with n >= 5 a positive answer is equivalent to the eps-free critical discrete restriction bound at
  p = 2n/(n-2), which is stronger than Bourgain's conjecture (P113).
- Searches done: arXiv search abs:"resolvent estimates" AND (abs:torus OR abs:tori) AND abs:uniform; Semantic
  Scholar citations of arXiv:1204.3927 (37 citing papers, filtered for torus/tori/optimal region); abstracts of
  1907.08131, 2104.13274, 2207.02967, 2011.07254, 2603.10927.
- Most recent source confirming openness: Pezzi (2026) obtains sharp bounds only for p > 2d/(d-4), short of the
  critical exponent; no paper claims the region |Im zeta| >= delta on any torus.
- Attackability: 1.

### P293 Square-root cancellation for the Kloosterman-type kernel: ||K^Q||_infty <~ Q^{(n-2)/2} (AX1-076) -- STATUS: STILL OPEN
- Evidence: no paper claims the bound. Bourgain-Demeter (Illinois J. Math. 57 (2013), arXiv:1205.2414) prove
  ||K^Q||_infty <~ Q^{(n-1)/2+eps}; the conjectured extra sqrt(Q) needs Linnik-Selberg-type cancellation in sums of
  Kloosterman sums over moduli q ~ Q. The closest recent work, D. Pezzi, arXiv:2603.10927 (Mar/Apr 2026,
  unrefereed), reaches sharp discrete restriction for p > 2d/(d-4) by a refined circle method and explains (Section
  4) why the available Kloosterman and Salie bounds for general q, with their sqrt(gcd(lambda,q)) loss, are
  insufficient.
- Searches done: Semantic Scholar citations of arXiv:1205.2414 (43 citing papers, keyword-filtered); TeX of
  arXiv:2603.10927 (Sections 1 and 4).
- Most recent source confirming openness: Pezzi (2026), Section 4: "There is also an additional summation over m
  that may assist in proving better bounds. We intend to explore this in future work to prove both sharp bounds and
  bounds with an eps-loss."
- Attackability: 2 (the conjecture is hard, but sup_x |K^Q(x)| is cheap to compute for moderate Q and n as a
  plausibility test).

### P307 Bogomolny-Schmit value of the nodal-domain constant (AX2-007) -- STATUS: STILL OPEN
- Evidence: no rigorous determination of the Nazarov-Sodin constant; numerics contradict the predicted value
  (3 sqrt(3) - 5)/pi = 0.0624. Simulations (Nastasescu 2011, Konrad 2012) give about 0.0589 for the random plane
  wave; Beliaev-Kereta, J. Phys. A 46 (2013), arXiv:1310.2747, note that "the mean number of clusters per vertex
  and the mean number of nodal domains per unit area are very close but different" and still give "numerical
  evidence in favour of the percolation model". Nazarov-Sodin,
  "Fluctuations in the number of nodal domains", J. Math. Phys. 61 (2020) 123302, arXiv:2006.07730, describe their
  loop-ensemble argument as "a step towards justification of the Bogomolny-Schmit heuristics".
- Searches done: arXiv id lookups 1310.2747 and 2006.07730 (TeX grep for Bogomolny-Schmit); Crossref lookup of the
  Beliaev survey, doi:10.1214/23-PS24.
- Most recent source confirming openness: D. Beliaev, "Smooth Gaussian fields and percolation", Probability Surveys
  20 (2023) 897-937, doi:10.1214/23-PS24: "the number 0.06243 is not quite right, the real value is approximately
  0.0589".
- Attackability: 1 (believed false; a rigorous certificate would need far better bounds than the known ones).

### P312 Which real mu make [[1,mu],[0,1]], [[1,0],[mu,1]] generate a free group? (AX2-014) -- STATUS: STILL OPEN
- Evidence: complete characterization unknown; even the rational case is open. In the normalization
  G_q = <[[1,1],[0,1]], [[1,0],[q,1]]> (q = mu^2), Kim and Koberda conjecture that every rational q in (-4,4) is
  non-free. Recent partial results: P. Choi, K. Jo, H. Kim, J. Lee, arXiv:2406.11378 (2024): relation numbers are
  exactly the roots of generalized Chebyshev polynomials, giving an algorithm that decides non-freeness at any
  fixed u-degree; C. Buyalos et al., arXiv:2511.10422 (v3 Oct 2026, unrefereed): families of non-free rationals
  accumulating at infinitely many points of (-4,4); W. Jang, D. Yi, arXiv:2512.20524 (v3 Jul 2026, unrefereed):
  limit points of limit points of non-free rationals, and non-free rationals converging to 3. R. Yaari,
  arXiv:2409.08086 (v3 2025): groups with rational parabolic generators in which every relator has arbitrarily many
  syllables, which "suggests that the existing methods for finding non-free groups with rational parabolic
  generators may be inadequate in this case".
- Searches done: arXiv search abs:"non-free" AND abs:rational AND (abs:parabolic OR abs:"two-generator" OR
  abs:"relation number"); arXiv id lookups and abstracts of 2406.11378, 2511.10422, 2512.20524, 2409.08086.
- Most recent source confirming openness: Buyalos et al. (v3, Oct 2026): "Kim and Koberda conjecture that for every
  q in Q cap (-4,4), the group G_q is not freely generated by these two matrices."
- Attackability: 3 (relations are exact certificates; a computer search extending the verified rational ranges is
  concrete, though the full conjecture is out of reach and Yaari's examples show short-relator searches can fail).

### P314 Bourgain-Li problem: Euler local well-posedness in borderline Besov spaces (LD-039) -- STATUS: SOLVED
- Evidence: Z. Guo, J. Li, Z. Yin, "Local well-posedness of the incompressible Euler equations in B^1_{infty,1} and
  the inviscid limit of the Navier-Stokes equations", J. Funct. Anal. 276 (2019) 2821-2830,
  doi:10.1016/j.jfa.2018.07.004, arXiv:1612.01068: the Cauchy problem is locally well-posed in
  B^{d/p+1}_{p,1}(R^d), 1 <= p <= infinity, d >= 2, "in the sense of Hadmard [sic], which is an open problem left
  in recent works by Bourgain and Li ... and by Misiolek and Yoneda".
- Attribution note: Bourgain-Li (arXiv:1307.7090) cite earlier existence and uniqueness results (Chae; Pak-Park)
  in these spaces; continuous dependence on the data is what Guo-Li-Yin add, and the "open problem" wording is
  theirs.
- Searches done: arXiv id lookup 1612.01068 (abstract, versions); Crossref query for the journal version; TeX of
  arXiv:1307.7090 (well-posedness references).

### P324 Bourgain-Demeter: additive energy of lattice points on the 3-sphere in Z^4, and of finite subsets of spheres (AX2-029, LD-008) -- STATUS: PARTIALLY SOLVED
- Evidence: finite subsets of S^2 in R^3 (Bourgain-Demeter's question about the unit sphere): Y. Jing, S. Wu,
  "Near diagonal additive energy bound for points on algebraic surfaces", arXiv:2608.14467 (Aug 2026, unrefereed):
  E(X) <<_{deg F, eps} |X|^{2+eps} for finite X on an irreducible surface Z(F) in R^3 not concentrating on lines;
  "In particular, this answers a question of Bourgain and Demeter concerning finite subsets of the unit sphere."
  Lattice points on S^3 in Z^4: A. Mudgal, "Additive energies on spheres", J. London Math. Soc. 2022,
  arXiv:2105.06925: E(A) << m^eps |A|^{2 + 1/3 - 1/1392}, "progress towards one of their conjectures". X. Hu,
  arXiv:2608.18956 (Aug 2026, unrefereed): general varieties, recovering Jing-Wu.
- What remains: the conjecture E(Lambda) << N^eps |Lambda|^2 for lattice points on the 3-sphere in Z^4 (exponent
  now 7/3 - 1/1392) and the analogous questions in higher dimension.
- Searches done: Semantic Scholar citations of arXiv:2105.06925 (keyword-filtered); arXiv id lookups 2608.14467,
  2608.18956, 2105.06925 (abstracts).
- Most recent source confirming openness: Mudgal (2022) and Hu (Aug 2026), neither of which reaches exponent 2 for
  S^3; Jing-Wu's method is for surfaces in R^3.
- Attackability: 3 (whether the Jing-Wu line-concentration method extends to the 3-sphere in R^4 is a concrete
  question).

### P329 Quantitative sharpness of sparse Johnson-Lindenstrauss bounds (AX2-034) -- STATUS: PARTIALLY SOLVED
- Evidence: subspace embeddings are essentially settled: S. Chenakkod, M. Derezinski, X. Dong, arXiv:2411.08773
  (ICALP 2025): optimal m = Theta(d/eps^2) with O~(1/eps) non-zeros per column, "the first result to nearly match
  the conjecture of Nelson and Nguyen"; the same authors, arXiv:2508.14234 (v2 Nov 2025), "a proof of the
  conjecture of Nelson and Nguyen ... up to sub-polylogarithmic factors" (O~(d/eps^2) rows, O~(log(d)/eps)
  non-zeros per column). Finite point sets: Hogsgaard-Kamma-Larsen-Nelson-Schwiegelshohn, arXiv:2302.06165 (2023),
  sparser embeddings when d = o(n) and a matching lower bound. Earlier: Chenakkod-Derezinski-Dong-Rudelson,
  arXiv:2311.10680 (STOC 2024).
- What remains: BDN's general program, i.e. sparsity linear in 1/eps and no logarithmic losses for an arbitrary
  set T (via the gamma_2 functional instead of dual Sudakov).
- Searches done: arXiv search abs:"sparse Johnson-Lindenstrauss" OR (abs:"subspace embedding" AND abs:sparsity AND
  abs:optimal); arXiv id lookups 2411.08773, 2508.14234, 2311.10680, 2302.06165.
- Most recent source confirming openness: arXiv:2508.14234 (2025) still has sub-polylogarithmic losses and treats
  only subspaces.
- Attackability: 2.

### P330 Sodin's question: random signing of a random biregular graph as a sparse JL map (AX2-036) -- STATUS: STILL OPEN
- Evidence: no follow-up found. None of the 143 papers citing Bourgain-Dirksen-Nelson (GAFA 25 (2015),
  arXiv:1311.2542) mentions biregular graphs, Sodin, or adjacency matrices of random regular bipartite graphs in
  its abstract.
- Searches done: Semantic Scholar citations of arXiv:1311.2542 (143) filtered for biregular, Sodin, regular
  bipartite, random graph, adjacency (no hits); arXiv search abs:biregular AND (abs:"Johnson-Lindenstrauss" OR
  abs:"dimensionality reduction" OR abs:embedding OR abs:sketch) (no relevant hits).
- Most recent source confirming openness: Bourgain-Dirksen-Nelson (2015): "We leave this as an interesting open
  question."
- Attackability: 3 (open-ended, but cheap numerical comparisons and a provable gain for a specific T, e.g.
  k-sparse vectors, are plausible).

### P339 Uniform expansion of SL_2(p) Cayley graphs (Lubotzky-Weiss) (PL-031, ZD-027) -- STATUS: STILL OPEN
- Evidence: as for P248. Breuillard-Gamburd (2010): density-one set of primes; O. Becker, E. Breuillard,
  arXiv:2608.00755 (Aug 2026, unrefereed): uniform expansion of bounded-rank G(p) for all primes outside a small
  exceptional family.
- Searches done: as for P248 (two arXiv searches on uniform expansion; TeX of 2608.00755).
- Most recent source confirming openness: Becker-Breuillard (Aug 2026): "It remains an open problem, even for SL_2,
  to determine whether the exceptional set of bad primes B_eps can be entirely disposed of."
- Attackability: 1.

### P342 Explicit affine extractors with optimal parameters (small k, exponentially small error) (AX2-041) -- STATUS: PARTIALLY SOLVED
- Evidence: X. Li, arXiv:2303.06802 (FOCS 2023): explicit affine extractors (and others) for "asymptotically optimal
  min-entropy of O(log n)", and affine non-malleable extractors for some linear min-entropy with exponentially
  small error; X. Li, Y. Zhong, arXiv:2610.02407 (Oct 2026, unrefereed): non-malleable affine extractors "for every
  constant entropy rate, with linear output length and exponentially small error". Bourgain-Dvir-Leeman's own
  large-field result (Comput. Complexity 25 (2016)) stands.
- What remains: explicit affine extractors matching the random parameters, error q^{-Omega(k)} and output close to
  k log q, for small k (down to O(log n)), especially over small fields.
- Searches done: arXiv search abs:"affine extractor" OR abs:"affine extractors" (11 hits read); arXiv id lookups
  2303.06802, 2610.02407.
- Most recent source confirming openness: Li-Zhong (Oct 2026) obtain exponentially small error only at constant
  entropy rate.
- Attackability: 2.

### P346 Sixth-order energy of arbitrary points on the circle or the parabola: E_3 << |Lambda|^{3+eps} (AX2-045, LD-007 part) -- STATUS: SOLVED
- Evidence: A. Cushman, C. Demeter, S. Wu, "Near optimal three-fold additive energy bound for points on convex
  curves", arXiv:2608.12316 (v3 Aug 2026, unrefereed): for finite X in R and gamma(t) = (t, f(t)) with f strictly
  convex, J_3(gamma(X)) <<_eps |X|^{3+eps}. This is Question 2.13 for P^1; S^1 follows by splitting the circle into
  boundedly many convex or concave graphs. Z. K. Li, P.-L. Yung, arXiv:2609.33949 (Sep 2026, unrefereed) give
  another proof for rational points on the parabola and circle.
- Searches done: arXiv id lookups 2608.12316, 2609.33949, 2008.09247 (Mudgal's earlier diameter-free bound, which
  kept the exponent 7/2).

### P359 Influence of coalitions of half the variables for sparse Boolean functions (AX2-059, E3-prop5) -- STATUS: STILL OPEN
- Deep-status pointer: catalog/status_early.md, entry E3-prop5 (verdict copied). No later work found. Worker notes
  there bound the threshold t*_half between 2^{-0.189n} (Hamming balls) and n^{-omega(1)} (BKK Thm 1.3).
- Most recent source confirming openness: Bourgain-Kahn-Kalai, Theory of Computing 20 (2024), art. 4, Question 2.2:
  "What is the smallest t such that for each f with mu(f) = t there is some S of size n/2 with J+_S(f) >= 1/2?"
- Searches done: see status_early.md (E3-prop4 and E3-prop5).
- Attackability: 3.

### P361 Conjectures appearing in the Bourgain-Kahn-Kalai paper (E3-conj) -- STATUS: SOLVED
- Deep-status pointer: catalog/status_early.md, entry E3-conj (verdict copied): all disproved. Chor's 1989
  conjecture by BKK Thm 1.1; Kalai's late-1980s conjecture by BKK Thm 1.2; the Bollobas-Radcliffe relation (Hamming
  balls optimal for traces) is false (Bollobas-Radcliffe, JCTA 72 (1995)). Not targets.
- Searches done: see status_early.md.

### P363 Bombieri-Bourgain: lattice points on x^2+y^2 = n: J_3(P_n), almost all solutions trivial, J_k for k >= 4 (AX2-046, ZD-036, MEM-013, ZD-037, LD-007, LD-004 part) -- STATUS: PARTIALLY SOLVED
- Evidence: J_3 is done. Cushman-Demeter-Wu, arXiv:2608.12316 (Aug 2026, unrefereed): J_3(P_n) << |P_n|^{3+eps}
  ("we settle a conjecture from Krishnapur-Kurlberg-Wigman and Bombieri-Bourgain"). G. Xie, C. Zhang,
  arXiv:2610.37423 (v2 Nov 2026, unrefereed): J_3(P_n) <= C|P_n|^3 with an absolute constant, plus
  J_k(P_n) <= C|P_n|^{2k-3-delta} for all k >= 4.
- What remains: J_k(P_n) <= C_k |P_n|^k for k >= 4; the statement that almost all solutions of the six-term system
  are trivial, i.e. the asymptotic count, which these papers do not claim.
- Searches done: TeX of arXiv:2610.37423 (introduction); arXiv id lookups 2608.12316, 2609.33949.
- Most recent source confirming openness: Xie-Zhang (Nov 2026): "For k >= 4, the conjecture remains open. ...
  Proving (eq:higher:conjecture) may require new ideas."
- Attackability: 3 (an audit of the Xie-Zhang preprint is worthwhile; the k = 4 bound is a natural next target).

### P372 Rademacher-Sidon implies 2- or 3-fold tensor Sidon? (E2-NoteRS, AX3-006 part) -- STATUS: STILL OPEN
- Update of 22 December 2026: now listed as SOLVED (claimed) (see the Solution column of README.md). Solved (claimed):
  the three-fold tensor of a Rademacher–Sidon system is Sidon, the two-fold tensor need not be. L. Eriksson, AIRR
  working paper ARR-2026-7PS6KN0T34826TC6, version 1, 15 December 2026 (unrefereed). This project found a second proof
  independently on 21 December 2026, with weaker constants; it passed our audit and blind reconstruction (paper).
- Deep-status pointers: targets/sidon-union/STATUS.md and catalog/status_early.md, entry E2-NoteRS (verdict
  copied). Pisier, Math. Res. Lett. 24 (2017), Thm 2.7: randomly Sidon iff 4-fold tensor Sidon iff k-fold for every
  k >= 4; the 1-fold case is false (BL's example); k = 2, 3 unresolved. No later progress found.
- Most recent source confirming openness: Pisier, J. Fourier Anal. Appl. 25 (2019), arXiv:1704.02969: "While we
  cannot decide this for k = 2 or k = 3, the goal of the present note is to settle the question at least for k = 1."
  Also Pisier's survey arXiv:1607.01053, Remark 10.5: "Here, the cases k = 2 and k = 3 remain open."
- Searches done: see the two files.
- Attackability: 2.

### P374 Conditional improvement of the short-interval mean-square exponent under Huxley's H(133/457, 0) (AX3-011) -- STATUS: STILL OPEN
- Evidence: the conditional value 2811/8951 is not worked out anywhere. The unconditional 7159/22824 claimed in
  Bourgain-Watt arXiv:1709.04340 lost its status: v2 (Jul 2023) reports "A problem with the proofs of Propositions 2
  and 3 ... Theorems 1, 2 and 3 lose their status as theorems". Recent papers still use 1273/4053 from Bourgain-Watt
  arXiv:1505.04161: Lee-Pankowski, arXiv:2502.15364 (2025), and Andersson et al., Lithuanian Math. J. 64 (2024)
  125-137, doi:10.1007/s10986-024-09631-5.
- Searches done: arXiv id lookups 1505.04161, 1709.04340 (version comments), 2502.15364; Crossref lookup of the
  2024 paper; arXiv search abs:"mean square" AND abs:zeta AND abs:"short intervals" (nothing on the conditional
  exponent).
- Most recent source confirming openness: Lee-Pankowski (2025) and Andersson et al. (2024), which use 1273/4053 as
  the current exponent.
- Attackability: 2 (conditional, and it needs the full Bourgain-Watt machinery).

### P381 Bounded ONB of holomorphic polynomials on S_d and on smooth strictly pseudoconvex boundaries (E1b) -- STATUS: SOLVED
- Deep-status pointer: catalog/status_early.md, entry E1b (verdict copied): solved by Bourgain in the same paper,
  Amer. J. Math. 138 (2016) 571-584 (arXiv:1506.05694), Proposition 2: "If Omega in C^d is a smooth strictly
  pseudo-convex domain, then the holomorphic polynomials on the boundary admit a uniformly bounded orthonormal
  basis", via the Olevskii / Ovsepian-Pelczynski criterion.
- Searches done: see status_early.md (E1a).

### P384 Bourgain-Demeter isotropic-subspace (transversality) conjecture (AX3-020) -- STATUS: SOLVED
- Evidence: S. Guo, R. Zhang, "On integer solutions of Parsell-Vinogradov systems", Invent. Math. 218 (2019) 1-81,
  doi:10.1007/s00222-019-00881-6, arXiv:1804.02488, Thm 2.1 (the linear-algebra theorem), source text: "The
  statement of Theorem [2.1] was conjectured by Bourgain, Demeter and the first author [BDG-2]. The special cases
  d=2, k >= 2 and l=1 were first conjectured by Bourgain and Demeter [BD2]. ... Here we completely resolve the
  conjecture." This entry is the case d = 2, l = 1.
- Searches done: arXiv id lookup and TeX of 1804.02488 (Sections 1-2); Crossref query for the journal version.

### P392 Minimal gap of GOE is of size N^{-1/2} (in units of the mean spacing) (AX3-029) -- STATUS: SOLVED
- Evidence: R. Feng, G. Tian, D. Wei, "Small gaps of GOE", GAFA 29 (2019) 1794-1827,
  doi:10.1007/s00039-019-00520-5, arXiv:1901.01567: "the smallest gaps, after normalized by n, will tend to a
  Poisson distribution", with limiting density 2x^{2k-1}e^{-x^2}/(k-1)! for the k-th smallest gap. In their scaling
  the bulk spacing is of order n^{-1/2}, so the minimal gap is of order N^{-1/2} times the mean spacing, as BBRR
  expected.
- Searches done: arXiv id lookup 1901.01567 (abstract); Crossref query for the journal version.

### P397 Question 2: power saving for x, x+y, x+y^2, x+y^3 in F_p (AX3-039) -- STATUS: SOLVED
- Evidence: S. Peluse, "On the polynomial Szemeredi theorem in finite fields", Duke Math. J. 168 (2019) 749-774,
  arXiv:1802.02200. Main theorem (Section 2): for P_1, ..., P_m in Z[y] with zero constant term, linearly
  independent over Q, and char F_q >= c: E_{x,y} f_0(x) f_1(x+P_1(y))...f_m(x+P_m(y)) = prod_i E f_i + O(q^{-gamma})
  for all 1-bounded f_i. Worker's two-line deduction of Question 2: take P = (y, y^2, y^3) and f_0 = the conjugate
  phase of F - prod E f_i; then ||F - E f_1 E f_2 E f_3||_1 = E_x f_0(x)(F(x) - prod E f_i) = O(p^{-gamma}).
- Searches done: arXiv id lookup and TeX of 1802.02200 (Theorem 1.1 and the main theorem); Crossref query for the
  journal version.

### P398 Bourgain-Demeter-Guo transversality conjecture (Conjecture 1.3 of BDG-2) (AX3-040) -- STATUS: SOLVED
- Evidence: Guo-Zhang, Invent. Math. 218 (2019) 1-81, arXiv:1804.02488, Thm 2.1; source text: "one major
  difficulty ... is the linear algebra that is involved in checking the validity of the Brascamp-Lieb inequalities,
  see Conjecture 1.3 [BDG-2]. ... Here we completely resolve this conjecture in every dimension d and for every
  degree k".
- Searches done: as for P384.

### P403 Bourgain-Spencer conjecture (higher-order homogenization of ensemble averages) (LD-041) -- STATUS: STILL OPEN
- Evidence: perturbative regime: Bourgain, J. Stat. Phys. 172 (2018), arXiv:1705.06174; Kim-Lemm, arXiv:1804.10260
  (decay rate improved "from -2d+eps to -3d+eps"); Duerinckx-Gloria-Lemm, arXiv:1903.05247 (statement of the
  conjecture). Non-perturbative: M. Duerinckx, arXiv:2102.06319 (v2 May 2023), "establishing half of the conjectured
  optimal accuracy". Continuum and Gaussian setting: Duerinckx-Lemm-Pagano, arXiv:2406.09909 (2024).
- Searches done: arXiv search abs:"Bourgain-Spencer" OR abs:"Bourgain and Spencer" OR (abs:homogenization AND
  abs:Bourgain AND abs:ensemble) (2 hits, both cited); arXiv id lookups of the papers above.
- Most recent source confirming openness: Duerinckx (v2 2023): "The validity of the full conjecture remains an open
  question and might in fact fail in general."
- Attackability: 1.

### P420 Pure decay estimate (eq:121) for the discrete Euclidean-ball multiplier (AX3-066) -- STATUS: SOLVED
- Evidence (goal reached): the purpose of (eq:121) in BMSW (arXiv:1812.00154), dimension-free l^p bounds for all
  p in (1, infinity] at intermediate scales, was achieved by other means in Sep 2026 (all unrefereed): K. Jin, Q. Su,
  arXiv:2609.08433 ("For every 1 < p <= infinity, we prove dimension-free maximal inequalities over all radii", by
  comparing ball multipliers with discrete Gaussians "at the zero and parity frequencies"); M. Hormozi,
  J. Niksinski, B. Wrobel, arXiv:2609.10763 (full maximal operator, every 1 < p < infinity); S.-C. Mao,
  arXiv:2609.10083 (full maximal operator, 1 < p <= infinity).
- Evidence ((eq:121) itself is false; worker's check, needs audit): at the parity frequency xi = (1/2, ..., 1/2),
  ||xi|| = sqrt(d)/2 and kappa(d,N)||xi|| = N/2, so (eq:121) demands |m_N(xi)| <= 2C/N. But m_N(xi) =
  |B_N cap Z^d|^{-1} sum_{|x| <= N} (-1)^{|x|^2}. Exact dynamic-programming counts (script in
  /agent/work/status_other/p420/parity.py) for d = 16, 36, 64 and N = kappa sqrt(d), kappa = 10 and 20, give
  m_N(xi) within 0.7% (d = 16) and within 0.02% (d = 36, 64) of d/(4N^2) = 1/(4 kappa^2); e.g. d = 64, kappa = 20:
  m_N(xi) = 0.00062499 (exact rational evaluated). Heuristic reason: with r_d(n) = #{x in Z^d : |x|^2 = n} and
  R = floor(N^2), the alternating sum sum_{n <= R} (-1)^n r_d(n) is dominated by its boundary term
  (-1)^R r_d(R)/2, and r_d(R)/|B_N cap Z^d| ~ d/(2R). Hence N |m_N(xi)| ~ sqrt(d)/(4 kappa), which is unbounded as
  d -> infinity with kappa fixed, i.e. for N in D_{C1,C2} = {C1 sqrt(d) <= N <= C2 d}. This is consistent with
  the kappa^{-1/7} term BMSW keep in (eq:120) (1/(4 kappa^2) <= kappa^{-1/7}) and with the special role of the
  parity frequency in Jin-Su.
- Searches done: arXiv id lookups 2609.08433, 2609.10763, 2609.10083; TeX of 2609.10083 and of 1812.00154 (eq:118,
  eq:120, eq:121 and the definition of D_{C1,C2}); exact computation above.

---

## Problems with attackability >= 4

- P252 (attackability 5), optimal exponent c_0 in Bourgain's Theorem C (BDFKK, Duke 2011): the 2026 sharp
  prime-field Szemeredi-Trotter theorem (Miao-Xie arXiv:2609.35190, Lewko arXiv:2609.27023; unrefereed) gives
  sum_b E(A, bA) << |A|^3 |B|^{1/2} in a few lines, and the example A = {1..N}, B = {x/y : x, y <= sqrt(M)} shows
  1/2 cannot be beaten. So c_0 = 1/2 is apparently the full answer; what is left is an audit and a write-up (and a
  check of the cited incidence theorem).

Next tier (attackability 3, for reference): P067, P181, P233, P250, P312, P324, P330, P359, P363.
