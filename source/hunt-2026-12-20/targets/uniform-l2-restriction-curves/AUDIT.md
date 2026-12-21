# uniform-l2-restriction-curves (P231): hostile audit of Theorem A

Object:
- `targets/uniform-l2-restriction-curves/CONSTRUCTOR.md` (literature worker L03, 21 Dec 2026):
  - Theorem A (section 1.3);
  - Corollary 1.4;
  - the reduction form (section 1.5);
  - the proof (section 3);
  - the numerics (section 3.10);
  - the literature check (section 5).
- Problem sheet: `problems/p231-uniform-l-restriction-t-all-curves/problem.tex`, working tree.
- Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`.

Auditor: independent hostile auditor, 21 Dec 2026. No git command was run in the repository, and Lean was not
built. Downloads and scripts are under `refs/` in this folder (not committed):
- Radomskii's TeX: `refs/rad_src/DIVISORS_FINAL.tex`, from arXiv:2612.26799v1.
- The openai/math Lean files that Proposition 1.1 depends on, at commits 0a7d702 and d8a83e9: `refs/lean/`.
- Sutherland's verification page: `refs/sutherland_vojta.txt`.
- The TeX of Bourgain-Rudnick, GAFA 2012 (arXiv:1105.0018): `refs/br1105/retriction3dimrev.tex`.
- Four independent audit scripts with their outputs: `refs/audit_scripts/`.
- A rerun of the constructor's two scripts: `/home/ubuntu/work/ctor_rerun/`.

---------------------------------------------------------------------------------------------------------------------

## 0. Bottom line

**AUDIT PASSED. Verdict: VALID WITH MINOR FIXES.** The fixes concern the literature section and how one numerical
check is reported. No step of the proof has to change.

- **The proof is correct.** Every step of section 3 is correct as written, constants included.
  - The dependence on lambda cancels exactly: delta^{-1/2} lambda^{-1/4} = sqrt(2) Kt^{1/4} and J delta <= L + 1/2.
  - The number #E_n of frequencies never enters the bound, and there is no threshold in lambda.
  - The constant is 138 B max(1,K)^{1/4} (L + 1/2). Radomskii's proof shows that B is absolute, i.e. independent of
    R and of the arc.
- **It answers P231.** Given Radomskii's Corollary 1.2 with eps = 1/4, Theorem A and Corollary 1.4 answer the
  question on the P231 sheet exactly as posed. The sheet asks for a uniform L^2 restriction bound on T^2 for every
  compact smooth curve, with a constant allowed to depend on the curve. Theorem A's constant depends only on length
  and curvature bound, so it gives more.
- **Segments are consistent (K = 0).**
  - For straight segments Theorem A gives a bound uniform over all geodesic segments. This agrees with both halves
    of Huang-Zhang's Theorem 1 and with the Sarnak / Bourgain-Rudnick reduction.
  - Only the direction "arc bound => restriction bound" is used.
- **No counterexample was found.** I tested every link of the proof chain numerically on adversarial configurations,
  and every link held with margin:
  - the densest clusters for n up to 4*10^6;
  - segments through those clusters;
  - inflection points and infinite-order flat points aligned with the clusters;
  - K from 0 to 4 lambda, and L from 0.01 to 20.
- **The bound has a large margin.** The largest observed restriction norm is about 1/230 of the bound in reduction
  form.

The three most serious issues (none breaks Theorem A):
1. **Missed prior art and overstated novelty.**
   - Bourgain-Rudnick, GAFA 22 (2012), section 11 (Theorem 6 and Lemma 11.4) already proves the bound
     ||phi_lambda||_{L^2(Sigma)} <= C_Sigma ||phi_lambda||_2 for every C^2 curve in T^2. It does so for every
     E = lambda^2 whose lattice points are lambda^{1-eps}-separated, which is all E outside a density-zero set.
   - Its proof is the same localization idea: pieces of length lambda^{-rho} with rho in (1/2,1), followed by
     pairwise lattice geometry.
   - CONSTRUCTOR section 5 item 3 says of that paper "No conditional theorem for general curves". That is false.
   - Theorem A's real contribution is narrower: it extends that theorem from almost all eigenvalues to all
     eigenvalues, with an explicit constant depending only on (L, K). It does so by replacing separation with the
     bounded-multiplicity statement at scale lambda^{3/4} that Radomskii now supplies.
   - The mathematics is unaffected, but the novelty claims in sections 0 and 5 must be rewritten (section 5.4 below).
2. **Full conditionality on a 5-day-old unrefereed preprint.**
   - Theorem A needs Radomskii's Corollary 1.2 at eps = 1/4, i.e. arcs of length lambda^{3/4}. The geodesic case
     needs only lambda^{1/2} (eps = 1/2, Sarnak's reduction and Huang-Zhang).
   - So for curved pieces, Theorem A's proof stands or falls with the eps = 1/4 case.
   - Corollary 1.2 rests on OpenAI's Lean formalization of `jointRadicalBound` (openai/math). That proof is
     kernel-checked on standard axioms, but the match between the Lean statement and Radomskii's Proposition 1.1 is
     checked by human reading only (mine, section 5.2, and the second reader's), not by machine.
   - B is ineffective.
   - None of this is an error, but a GREEN disk would be conditional on that preprint.
3. **The numerics reported for Lemma 1 are inconsistent.**
   - The supremum of the ratio (arc length)/(pi sqrt(lambda T)) in Lemma 1 is exactly 1. It is attained at T = lambda,
     s = 0, where the strip contains the whole circle and each of the two arcs is a half circle. Section 3.10 reports
     0.969, a sampling artefact.
   - The constructor's own `check_restriction.py` prints "Lemma 1: max (arc length)/(pi sqrt(lambda T)) = 1.6548".
     That script measures the union of the two arcs once they touch at theta = 0 or pi. This contradicts the
     write-up, although it is not a violation of the lemma.
   - The proof is unaffected, but a blind reconstructor could trip on the mismatch.

---------------------------------------------------------------------------------------------------------------------

## 1. Claim as stated

CONSTRUCTOR section 1.3, verbatim:

> Let B := B_{1/4} >= 1 be the constant of Radomskii's Corollary 1.2 with eps = 1/4 (section 2). For every integer
> n >= 1, every eigenfunction phi = sum_{xi in E_n} a_xi e(xi . x), and every admissible arc gamma with length L and
> Lipschitz constant K of gamma',
>
>     int_0^L |phi(gamma(t))|^2 dt  <=  138 * B * max(1, K)^{1/4} * (L + 1/2) * ||phi||_{L^2(T^2)}^2 .

Definitions used there:
- An admissible arc (section 1.2) is a map gamma : [0,L] -> R^2, projected to T^2, with |gamma'| = 1 and
  |gamma'(s) - gamma'(t)| <= K|s - t|.
- E_n = {xi in Z^2 : |xi|^2 = n}, lambda = sqrt(n), and ||phi||_2^2 = sum |a_xi|^2.

Corollary 1.4 (the answer to P231):

> Let Sigma in T^2 be a finite union of admissible arcs gamma_1, ..., gamma_r with lengths L_i and curvature bounds
> K_i. Then for every eigenfunction phi of the Laplacian on T^2, of any eigenvalue,
> ||phi||_{L^2(Sigma)}^2 <= C_Sigma^2 ||phi||_{L^2(T^2)}^2,   C_Sigma^2 := 138 B sum_i max(1, K_i)^{1/4} (L_i + 1/2).

The only arithmetic input, (R'):

> For every n >= 1, every arc of length at most lambda^{3/4} (lambda = sqrt n) of the circle |x| = lambda contains at
> most B points of Z^2.

The reduction form (section 1.5) is the same bound with B replaced by M_n, the maximal number of points of E_n on an
arc of length at most lambda^{3/4}.

---------------------------------------------------------------------------------------------------------------------

## 2. Does it answer the sheet's question?

The sheet (problem.tex, "Verbatim quotation", from Bourgain-Rudnick, C. R. Math. 347 (2009), arXiv:0907.4824; TeX
markup simplified):

> "In [BGT] it is observed that for the flat torus M = T^2, (BGT all) can be improved to
> ||phi_lambda||_{L^2(Sigma)} << lambda^eps ||phi_lambda||_{L^2(M)}, for all eps > 0 [(torus epsilon)] due to the
> fact that there is a corresponding bound on the supremum of the eigenfunctions. They raise the question whether in
> (torus epsilon) the factor lambda^eps can be replaced by a constant, that is whether there is a uniform L^2
> restriction bound. As pointed out by Sarnak [Sarnak], if we take Sigma to be a geodesic segment on the torus, this
> particular problem is essentially equivalent to the currently open question of whether on the circle |x| = lambda,
> the number of lattice points on an arc of size lambda^{1/2} admits a uniform bound."

Question as restated on the sheet: "Uniform L^2 restriction bound on T^2 for all curves (Burq-Gerard-Tzvetkov
question); geodesic segments vs lattice points on arcs of length lambda^{1/2}". Status: "OPEN"; "Our progress: No
progress yet."

| aspect | sheet (BGT / B-R 2009) | Theorem A / Corollary 1.4 |
|---|---|---|
| manifold | flat torus T^2 | T^2 = R^2/Z^2; other normalizations change only constants (section 1.1) |
| functions | Laplace eigenfunctions phi_lambda | all eigenfunctions, complex allowed, every n >= 0 |
| curves | Sigma a smooth curve (BGT), "for all curves" | finite unions of unit-speed arcs with Lipschitz tangent; this contains every compact C^2 curve, hence every smooth one, closed or not, immersed or embedded |
| norm | L^2(Sigma), arclength | L^2(Sigma) w.r.t. H^1 on the image, dominated by the parametrized integral (area formula) |
| uniformity | "the factor lambda^eps can be replaced by a constant"; in (torus epsilon) the implied constant depends on Sigma | C_Sigma^2 = 138 B sum max(1,K_i)^{1/4}(L_i + 1/2); no lambda-threshold, no exceptional eigenvalues |

Assessment:
- **Curve class.** OK. BGT's Sigma is a compact smooth curve. Each component is a closed loop or an arc with finite
  length and bounded curvature, so it is an admissible arc after cutting loops once. The curves excluded in section
  1.2 (infinite length; C^{1,alpha} with unbounded curvature) are not in the question.
- **Norm.** OK. Arclength measure is the one in BGT and B-R. Any bounded density on Sigma follows at once.
- **Uniformity.** OK.
  - The only meaningful reading of "a uniform L^2 restriction bound" is a constant depending on Sigma but not on
    lambda.
  - A constant independent of Sigma is false, and so is a constant independent of either the length or the
    curvature:
    - long irrational segments give int ~ L ||phi||^2 (Weyl);
    - take phi = sum_xi e(xi.(x - x_0)), a curve of length 1 wound around the circle of radius 1/(10 lambda) about
      x_0, so K = 10 lambda. On that curve |phi| >= 0.8 #E_n, so int >= 0.6 #E_n ||phi||^2, which is unbounded along
      n with #E_n -> infinity. This is consistent with Theorem A, whose bound grows like lambda^{1/4} there.
  - Theorem A's constant depends only on (L, K) and holds for every eigenvalue, which is stronger than required.
- **The second clause of the sheet** (segments vs arcs of size lambda^{1/2}) is context: Sarnak's reduction for the
  geodesic case. Theorem A at K = 0 gives the geodesic case; see S15.
- **Conclusion.** Theorem A answers the sheet's question, not a weaker or different one. It is conditional on (R),
  i.e. on Radomskii's Corollary 1.2 at eps = 1/4.

---------------------------------------------------------------------------------------------------------------------

## 3. Step-by-step check

Notation as in CONSTRUCTOR section 3: Kt = max(1, K), delta = (1/2)(lambda Kt)^{-1/2}, J = ceil(L/delta), and
omega_j = gamma'(t_j).

**S1. Normalization and eigenspace (section 1.1). OK.**
- -Delta e(xi.x) = 4 pi^2 |xi|^2 e(xi.x), so the eigenspace for 4 pi^2 n is span{e(xi.x) : xi in E_n}.
- Parseval gives ||phi||_2^2 = sum |a_xi|^2.
- The case n = 0: phi is constant, and L ||phi||^2 <= 138 B (L + 1/2) ||phi||^2.
- If E_n is empty there is nothing to prove.

**S2. Admissible arcs and the reduction of compact C^2 curves (section 1.2). OK.**
- For a unit-speed C^2 curve, |gamma''| is the curvature, so K = max curvature is the Lipschitz constant of gamma'.
- Every compact regular C^2 curve has finitely many components, each of finite length. After reparametrization by
  arclength and one cut per closed loop, each is an admissible arc.
- Only the Lipschitz property of gamma' is used later (S5), so C^{1,1} is enough.

**S3. Choice of delta. OK.**
- For lambda >= 1 we have delta in (0, 1/2].
- The identities lambda Kt = 1/(4 delta^2), 2 lambda Kt delta = 1/(2 delta) and 2 lambda Kt = 1/(2 delta^2) check
  symbolically (sympy, `a1_constants_lemma1.py`: "lambda*Kt*4*delta^2 = 1").

**S4. Decomposition (3.1) and the kernel (3.2). OK.**
- J = ceil(L/delta) pieces of common length L/J <= delta; the endpoint overlaps have measure zero.
- Expanding gives |phi(gamma(t))|^2 = sum_{xi,eta} a_xi conj(a_eta) e((xi - eta).gamma(t)).
- M_j(eta, xi) = conj(M_j(xi, eta)), so |M_j| is symmetric, as Lemma 4 requires.

**S5. Lemma 3, one integration by parts: |M_j| <= 2 delta/(1 + delta |(xi - eta).omega_j|). OK.** I redid the
constants:
- Lipschitz bound on h'. h'(t) = (xi - eta).gamma'(t) with |xi - eta| <= 2 lambda, so h' is 2 lambda K-Lipschitz.
  Hence |h'(t) - h'(t_j)| <= 2 lambda Kt delta = 1/(2 delta) on I_j, since |t - t_j| <= |I_j| <= delta (t_j is the
  left endpoint).
- Case delta |h'(t_j)| <= 1: |M_j| <= delta <= 2 delta/(1 + delta|h'(t_j)|).
- Case delta |h'(t_j)| > 1: |h'| >= |h'(t_j)| - 1/(2 delta) > |h'(t_j)|/2 = A on I_j. So 1/h' is Lipschitz there,
  e(h) is C^1, and integration by parts is legitimate for absolutely continuous functions.
  - Boundary term: at most 2 * 1/(2 pi A) = 1/(pi A) = 2/(pi |h'(t_j)|).
  - Integral term: at most (1/(2 pi)) * delta * (1/(2 delta^2)) / A^2 = 1/(pi delta |h'(t_j)|^2), which is less
    than 1/(pi |h'(t_j)|).
  - Total: at most 3/(pi |h'(t_j)|). Since delta|h'| >= (1 + delta|h'|)/2, this is at most
    (6/pi) delta/(1 + delta|h'|), and 6/pi = 1.91 < 2.
- Numerically, over all pairs and all pieces of 52 curve/n configurations, the maximum of
  |M_j| / (2 delta/(1 + delta|h'(t_j)|)) is 0.673 for curved arcs and 0.563 for segments (`a3_*.out`, column L3).

**S6. Lemma 1: a strip {|x.omega - s| <= T} meets the circle |x| = lambda in at most two arcs of length
<= pi sqrt(lambda T). OK.** Here T is the half-width.
- Structure. Theta_+ = [arccos v, arccos u] is an interval because cos is a decreasing bijection [0,pi] -> [-1,1],
  and S is lambda(Theta_+ union -Theta_+).
- Endpoint maximization. F'(u) = g(u+h) - g(u) with g(y) = (1-y^2)^{-1/2} even and increasing in |y|. Then
  g(u+h) >= g(u) iff |u+h| >= |u| iff u >= -h/2, so F is maximal at an end of the range, and both ends give
  arccos(1-h).
- The length bound. arccos(1-h) = 2 arcsin(sqrt(h/2)), from cos 2theta = 1 - 2 sin^2 theta, and this is at most
  pi sqrt(h/2) because arcsin y <= (pi/2) y on [0,1] by convexity. Then h <= 2T/lambda gives the bound.
- I checked the closed form |Theta_+| = arccos(max(u,-1)) - arccos(min(v,1)) at 50-digit precision (mpmath).
  - The supremum of the ratio is exactly 1, attained at T = lambda, s = 0: both arcs are half circles of length
    pi lambda = pi sqrt(lambda T).
  - min over h of pi sqrt(h/2) - arccos(1-h) is 0, at h = 2 (`a1.out`).
  - So the lemma is sharp. The 0.969 of section 3.10 is a sampling artefact; see issue 3.

**S7. Lemma 2: N(T) <= 2B(1 + pi T^{1/2} lambda^{-1/4}). OK.**
- N(T) is a supremum over all directions omega and offsets s, which is what S9 needs (s = xi.omega_j).
- Covering an arc of length l by ceil(l/lambda^{3/4}) subarcs of length <= lambda^{3/4} is elementary.
  ceil(x) <= 1 + x, and (R') is applied to each subarc.
- When pi sqrt(lambda T) exceeds pi lambda, the true arcs are still at most half circles, and covering a shorter arc
  by the same number of subarcs remains valid.
- Numerically, in reduction form with B -> M_n, the supremum over directions was tested at n = 71825, 995605,
  3850925 and 3990325. This used 7,184 to 22,736 directions per n: radial at every lattice point, normal to every
  chord xi - eta, and 2000 random. T was swept over 60 values from 0.05 to 4 lambda. The maximum of
  N(T) / [2 M_n ceil(pi sqrt(lambda T)/lambda^{3/4})] is 0.75 (`a4.out`).

**S8. Lemma 4, Schur's test. OK.** Standard, using |a||b| <= (|a|^2 + |b|^2)/2 and the symmetry of |M_j| (S4).
Numerically, the top eigenvalue of each piece Gram matrix is at most 0.97 times the maximal row sum (`a3_*.out`,
column schur).

**S9. The dyadic row sum (3.6) and the exact cancellation of lambda. OK.**
- The sets S_k, k >= 0, partition E. On S_k, 1/(1 + delta D) <= 2^{1-k}: for k >= 1 because 1 + delta D > 2^{k-1}.
- S_k is contained in the strip {|eta.omega_j - xi.omega_j| <= 2^k/delta}, so #S_k <= N(2^k/delta).
- Exact sums: sum_{k>=0} 2^{1-k} = 4 and sum_{k>=0} 2^{1-k/2} = 2/(1 - 2^{-1/2}) = 4 + 2 sqrt(2) = 6.8284...
- delta^{-1/2} lambda^{-1/4} = sqrt(2) (lambda Kt)^{1/4} lambda^{-1/4} = sqrt(2) Kt^{1/4} exactly. Lambda disappears.
- Row sum <= 4 B delta (4 + pi sqrt(2)(4 + 2 sqrt 2) Kt^{1/4}) = B delta (16 + 16 pi (1 + sqrt 2) Kt^{1/4}).
  - Using Kt >= 1, this is at most 16(1 + pi(1 + sqrt 2)) B delta Kt^{1/4} = 137.3516... B delta Kt^{1/4}, which is
    less than 138 B delta Kt^{1/4} (sympy, `a1.out`).
  - The write-up's decimal step "pi sqrt(2) 6.83 < 30.35" is true but tight (30.345). The exact value
    pi sqrt 2 (4 + 2 sqrt 2) = 30.338 is better quoted.
- The series over k is infinite, but the terms vanish once S_k is empty, and the majorant converges. No cutoff in
  k, and hence no log lambda, appears.
- Numerically, every inequality in the chain holds for every (piece, xi) in all 52 configurations, with ratios at
  most 1 (`a3_*.out`; the columns R0R1 ... R5R6 are the ratios of consecutive bounds). The chain is:
  - R0 = the actual row sum;
  - R1 = Lemma 3 summed;
  - R2 = the dyadic split;
  - R3 = the strips;
  - R4 = Lemmas 1 and 2 with M_n;
  - R5 = 4 M_n delta (4 + 30.35 Kt^{1/4});
  - R6 = 138 M_n Kt^{1/4} delta.

**S10. Conclusion (3.7). OK.**
- int_{I_j} |phi o gamma|^2 <= 138 B Kt^{1/4} delta ||phi||^2.
- Summing over j: J delta <= (L/delta + 1) delta = L + delta <= L + 1/2. Using L + delta would be slightly sharper
  (cosmetic).

**S11. Corollary 1.4: finite unions, Hausdorff measure, immersed curves. OK.**
- int_Sigma f dH^1 <= sum_i int_0^{L_i} f(gamma_i(t)) dt for f >= 0 by the area formula: the multiplicity is >= 1
  on the image, and |gamma_i'| = 1.
- phi o gamma is continuous, so there are no measurability issues.

**S12. Hidden n-dependence. OK.** I traced every occurrence of lambda or n through the proof:
- in delta and J: cancelled by J delta <= L + 1/2;
- in Lemma 3: only through 2 lambda K <= 1/(2 delta^2), which is built into delta;
- in the strip widths 2^k/delta and arc lengths pi sqrt(lambda 2^k/delta): the number of lambda^{3/4}-subarcs is
  at most 1 + pi 2^{k/2} delta^{-1/2} lambda^{-1/4} = 1 + pi sqrt 2 2^{k/2} Kt^{1/4}, free of lambda;
- in (R'): through B only, and B is absolute (S13).

Neither #E_n nor the divisor bound #E_n << n^{o(1)} is used anywhere, and no threshold lambda > Lambda_Sigma
appears. The numerics agree: from n = 65 to n = 3,990,325, top(G)/(L + 1/2) stays below 2.4 (section 4). Its
largest value comes from a 3-point cluster, i.e. from cluster multiplicity, not from the size of n.

**S13. The input (R'): Radomskii's Corollary 1.2 with eps = 1/4; quantifiers and uniformity of B in R. OK.**
- Verbatim (DIVISORS_FINAL.tex, label C.CIRCLE): "For any $\varepsilon\in (0,1)$ the number of lattice points on an
  arc of length at most $R^{1-\varepsilon}$ of the circle $u^2+v^2=R^2$ is $O_{\varepsilon}(1)$, uniformly in $R>0$
  and in the choice of the arc."
- With eps = 1/4 and R = lambda = sqrt n, the arcs have length at most lambda^{3/4}. That is exactly (R'), and the
  proof needs no other scale.
- Uniformity of B in R, the prime suspect. Radomskii derives Corollary 1.2 from Corollary 1.1 with Q = u^2 + v^2,
  m = R^2 and eps/2, using that the diameter of an arc is at most its length. Corollary 1.1 comes from Theorem 1.1,
  whose proof ends (lines 486-488):
  > "Thus we have shown that if $m>\exp(C_0)$, then $\#T\le M$, and hence, by \eqref{ellipse.count}, $k\le 2M+1$.
  > [...] It remains to consider the case $m\le \exp(C_0)$. [...] we obtain $k\le 2m+1\le 2\exp(C_0)+1$. Since $M$
  > and $C_0$ depend only on $\varepsilon$, we obtain \eqref{ellipse.uniform}."
- Line 328: "$\eta$, $r$, $C_0$, and $M$ depend only on $\varepsilon$."
- The step from Theorem 1.1 to Corollary 1.1 (lines 492-511) adds only the finitely many m <= m_0(Q, eps). For
  Q = u^2 + v^2 we have c_1 = 1, and the case m = 1 contributes A_Q(1) = 4.
- Hence B = B_{1/4} is a single absolute number, with no dependence on R, n or the arc. It is ineffective, because
  C_0 comes from an existence statement.
- Radomskii's Proposition 1.1 is checked against the Lean statement in section 5.2. I read his proof of Theorem 1.1
  and checked its constant bookkeeping (above). For the core of that proof I rely, as instructed, on the second
  reader's line-by-line audit.

**S14. Lemma 3 also covers K >> lambda (pieces shorter than a wavelength), and the diagonal. OK.** Nothing in S5
assumes K <= lambda. M_j(xi, xi) = |I_j| <= delta is consistent with (3.3). Tested with circles of curvature
K = lambda and K = 4 lambda (`a3_*.out`).

**S15. K = 0: consistency with the known geodesic bound, Huang-Zhang, Sarnak and Bourgain-Rudnick. OK.**
- What Theorem A gives. At K = 0, Theorem A gives int_0^L |phi(x_0 + t omega)|^2 dt <= 138 B (L + 1/2) ||phi||^2,
  uniformly in omega and x_0. For unit segments the constant is 207 B.
  - This is the geodesic case that B-R 2009, B-R 2012 and Sarnak describe as open. B-R 2012, lines 448-452: "even
    for $d=2$ and $\Sigma$ a straight line segment in $\mathbb T^2$, \eqref{eq23} remains open and is roughly
    equivalent with the arithmetic statement that the number of lattice points on an arc of size $\sqrt\lambda$ on
    the circle $|x|=\lambda$ is bounded by an absolute constant."
  - It is also the bound Huang-Zhang's Theorem 1, (T2), reduces to N_{1,lambda} = O(1).
- Consistency with the two-sided Huang-Zhang estimate.
  - A lambda^{1/2}-cap of radius c lambda^{1/2} is an arc of length at most pi c lambda^{1/2}. It is covered by at
    most 1 + pi c arcs of length lambda^{3/4}, so N_{1,lambda} <= (1 + pi c) M_n.
  - Huang-Zhang's lower bound (T2sharp), ~ sqrt(N_{1,lambda}), is therefore at most a constant times
    sqrt(207 M_n), Theorem A's upper bound in reduction form. The two estimates are compatible, and neither
    contradicts the other for any n.
- Numerical confirmation of the Huang-Zhang mechanism.
  - Take the radial segment through the densest arc of length lambda^{1/2} for n = 3,990,325. That arc has 3 points,
    the maximum over all n <= 4*10^6 (`a2.out`).
  - Its Gram matrix has top eigenvalue 5.960, about 3L for L = 2: the three cap frequencies have nearly equal
    projections onto omega.
  - This is the largest top(G)/(L + 1/2) observed (2.384), against a bound of 138 M_n (L + 1/2) = 1380. The axis
    segment gives exactly 4 = 2 * 2, as in section 3.8(a).
- Strength of the input at K = 0.
  - Theorem A's proof uses (R') at scale lambda^{3/4} even for segments. Huang-Zhang's proof (one piece, strips of
    width 2^k/L) needs only lambda^{1/2}, i.e. eps = 1/2, the scale in Sarnak's reduction.
  - So at K = 0 Theorem A is a weaker deduction (more arithmetic input) with the same conclusion. That is
    consistent, not contradictory. Section 3.8(c) and item 7 of section 6 say so correctly.
  - Conversely, this proof does not derive Theorem A for curved pieces from the eps = 1/2 statement alone:
    with pieces of length delta ~ (lambda K)^{-1/2}, the arcs are about lambda^{3/4} long at the first dyadic scale.
    See issue 2.
- B-R 2009 Theorem 1 (nonvanishing curvature, d = 2). Theorem A's upper bound for such curves, with a constant
  depending only on (L, K), is consistent with it.

**S16. The implication "lattice bound => uniform L^2 restriction" is used soundly. OK.**
- The proof uses only that implication. Lemma 2 feeds (R') into the Schur row sums.
- It never uses the converse (restriction => arc bound), so the vague "essentially equivalent" of Sarnak and B-R
  plays no role.
- (R') is needed for every n >= 1 and every arc of length <= lambda^{3/4} of the circle of radius sqrt(n). These
  are exactly the quantifiers of Corollary 1.2 ("uniformly in R > 0 and in the choice of the arc").
- It is applied to arcs of the circle |x| = lambda that contain E_n, which is legitimate.

**S17. Side claims not needed for Theorem A. Not audited in depth.**
- Section 3.9 (other flat tori).
- Section 5, item 5 (B-R's proof covers real-analytic non-geodesic curves). I agree with the sketch: finite-type
  decay of sigma-hat plus Jarnik clusters. It is not used.
- Section 7 (effects on P315, P233, P256).

No step is marked GAP or ERROR.

---------------------------------------------------------------------------------------------------------------------

## 4. Computations rerun

### 4.1 The constructor's scripts
Both scripts were rerun unchanged, with nice and single-threaded BLAS because the machine is saturated, in
`/home/ubuntu/work/ctor_rerun/`.
- `check_lemma1b.py` gives "max lam|Theta_+| / (pi sqrt(lam T)) = 0.9688", as reported.
- `check_restriction.py`:
  - Lemma 3: 0.634 / 0.588 / 0.553 at n = 4225; 0.611 / 0.579 / 0.557 at n = 160225; 0.640 / 0.582 / 0.562 at
    n = 359125. This matches "between 0.55 and 0.64".
  - Gram top eigenvalues (inflections / flat point / segment):
    - n = 65: 4.020 / 3.784 / 4.000;
    - n = 4225: 3.554 / 3.627 / 4.000;
    - n = 71825: 3.115 / 3.991 / 4.000;
    - n = 160225: 3.726 / 3.627 / 4.000.
    All agree with section 3.10 to the digits printed.
  - Its Lemma 1 line prints "= 1.6548", which is not what section 3.10 reports. The script measures one merged arc
    when Theta_+ and -Theta_+ touch at theta = 0 or pi. This is not a counterexample: each of the two arcs obeys the
    bound. It is a reporting inconsistency (issue 3).

### 4.2 Independent checks
The scripts are in `refs/audit_scripts/`. They were written from scratch and take a different route from the
constructor's: exact and closed-form where possible, and testing every link of the chain rather than only the end
result.

| script | what it checks | result |
|---|---|---|
| `a1_constants_lemma1.py` | sympy: identities for delta, exact dyadic sums, exact constant, lambda-cancellation. mpmath (50 digits): Lemma 1 via the closed form of Theta_+, 20,000 random plus adversarial (T = lambda, tangent strips) | 4 delta^2 lambda Kt = 1; delta^{-1/2} lambda^{-1/4} = sqrt 2 Kt^{1/4}; row/(B delta) = 16 + 16 pi (1+sqrt 2) Kt^{1/4}, i.e. 137.3516 < 138 at Kt = 1. Lemma 1: random sup 0.9931, adversarial sup exactly 1.0 (T = lambda, s = 0); min over h of [pi sqrt(h/2) - arccos(1-h)] = 0 at h = 2 |
| `a2_clusters.py` | census of lattice clusters for all n <= 4*10^6 with #E_n >= 8 (451,917 values of n): M12 = max points on an arc of length lambda^{1/2}, M34 = the same for lambda^{3/4} | max M34 = 6 (e.g. n = 3850925 with #E = 144, and n = 3948205); max M12 = 3 (e.g. n = 3990325). By decade, max M34 = 3, 4, 5, 6, 6. This is consistent with boundedness (Radomskii) but cannot test it |
| `a3_chain.py` | every link R0 <= ... <= R6, Lemma 3 for all pairs and pieces, and Schur for every piece, for n = 71825, 995605, 3850925, 3990325. Curves: segments (radial through the densest cap, axis, (3,4)/5, irrational; L = 0.01, 2, 20); circles with K = 1, 10, sqrt(lambda), lambda, 4 lambda; a clothoid with its inflection pointing along the densest cap; an infinite-order flat point pointing along the cap. Gauss-Legendre per piece with at least 4 nodes per radian of phase, closed forms for segments | all 52 configurations OK. Lemma 3 ratio <= 0.673; Schur ratio <= 0.964; top(G)/(L+1/2) <= 2.384 (the radial segment at the 3-point cap, top(G) = 5.96); the ratio of top(G) to the bound 138 M_n Kt^{1/4} (L+1/2) never exceeds 0.0043 |
| `a4_lemma2.py` | Lemma 2 in reduction form, sup over 7,184 to 22,736 adversarial directions per n and 60 widths T | max N(T)/[2 M_n ceil(pi sqrt(lambda T)/lambda^{3/4})] = 0.75 |

### 4.3 What the numerics cannot show
The numerics test the reduction form, i.e. each implication with M_n in place of B, up to n = 4*10^6. They cannot
test (R) itself for large n, where the ineffective constant B matters; that is Radomskii's theorem. For the
deduction itself (S1-S16), every link was checked both by hand and numerically on configurations designed to make
it tight.

---------------------------------------------------------------------------------------------------------------------

## 5. Literature check

### 5.1 Radomskii, arXiv:2612.26799v1 (16 Dec 2026, unrefereed)
- Fetched independently; the TeX is in `refs/rad_src/`.
- Corollary 1.2 is quoted verbatim in S13; its derivation and the uniformity of the constant are also checked there.
- Proposition 1.1, verbatim (label P.VOJTA): "For any positive integer $r$ and any rational number
  $\eta\in (0,1)$ there exist a nonzero polynomial $P\in\mathbb{Q}[t_1,\ldots,t_r]$ and a positive constant $C_0$
  with the following property. Let $z_j=a_j/b_j$, where $a_j,b_j$ are positive integers with $a_j>b_j$ and
  $(a_j,b_j)=1$ for $1\le j\le r$. If $P(z_1,\ldots,z_r)\ne 0$, then
  $(1-\eta)\sum_{j=1}^r\log a_j\le \log\operatorname{rad}\bigl(\prod_{j=1}^r a_jb_j(a_j-b_j)\bigr)+C_0$."

### 5.2 Proposition 1.1 versus Lean `LinearForms.jointRadicalBound` (static check, no build)
I read the files at the commit Radomskii cites (0a7d702) and at the commit Sutherland checked (d8a83e9); they are in
`refs/lean/`.
- `JointRadical.lean:27`:
  `jointRad z v := if ∀ i, v.abv (z i) = 1 ∧ v.abv (1 - z i) = 1 then 0 else ...ArithmeticJacobian.step v`
- `JointRadical.lean:38`: `JointRadicalBound : Prop := ∀ (ι : Type) [Fintype ι] (η : ℝ), 0 < η → ∃ P : MvPolynomial ι ℚ, P ≠ 0 ∧ ∀ u : ℝ, 0 < u → ∃ C : ℝ, ∀ (K : Type) [Field K] [NumberField K] (z : ι → K), MvPolynomial.aeval z P ≠ 0 → (∀ i, z i ≠ 0) → (∀ i, z i ≠ 1) → (1 - η) * (∑ i, height (z i)) ≤ Gauge.mean (jointRad z) + C * cost u K`
- `Bounds.lean:27`: `public theorem jointRadicalBound : JointRadicalBound := JointRadicalBound.of_forms uniformFormsBound`.

The instance ι = Fin r, K = ℚ, u = 1 term by term:

| Prop 1.1 | Lean, specialized |
|---|---|
| r; rational eta in (0,1) | ι = Fin r; real η > 0 |
| nonzero P in Q[t_1..t_r] | P : MvPolynomial (Fin r) ℚ, P ≠ 0 |
| z_j = a_j/b_j, a_j > b_j >= 1, coprime | z : Fin r → ℚ. The conditions z_j ≠ 0 and z_j ≠ 1 hold since a_j > b_j >= 1 |
| P(z) ≠ 0 | `MvPolynomial.aeval z P ≠ 0` |
| (1 - eta) sum log a_j | (1 - η) ∑ height(z_j). `AlgHeight/Basic.lean:94` height_eq gives height = logHeight₁/finrank, and Mathlib `logHeight₁_eq_log_max` gives log max(\|a\|, b) = log a_j |
| log rad(prod a_j b_j (a_j - b_j)) | `Gauge.mean (jointRad z)` = ∑ᶠ_v weight(v) jointRad z v (`Gauge/NF.lean:32`). Over ℚ, finite places have e = f = 1, so weight = deg/finrank = 1 (`Place/Defs.lean:186`). `step` = log p at a prime and 0 at the infinite place (`HeightCriterion.lean:48-50`). jointRad z p ≠ 0 iff some \|z_j\|_p ≠ 1 or \|1 - z_j\|_p ≠ 1, iff p divides a_j b_j (a_j - b_j) |
| + C_0 | + C * cost 1 ℚ, where `cost u F = finrank^u (1 + log\|disc F\|/finrank)` (`FieldTerms.lean:14`) gives cost 1 ℚ = 1. Take C_0 = max(1, C) |

- **The statements match exactly.** Proposition 1.1 is the ℚ, u = 1 instance, and the Lean statement is not vacuous
  over ℚ: height is the Weil height, jointRad is the true log-radical, and cost is 1.
- **The proof cone is checked.** `LinearForms.jointRadicalBound` feeds `relativeJacobianBound`
  (`Unbounded/RelativeJacobian.lean:12`), which is used at `Unbounded/RelativeTruncatedHeight.lean:31` to prove the
  challenge theorem `relative_truncated_height_inequality`. Sutherland's page (`refs/sutherland_vojta.txt`) reports
  for it "7 of 7 theorems depend on exactly propext, Classical.choice, Quot.sound", and "1789 of 1789 modules
  accepted" under both leanchecker and lean4lean, at d8a83e9.
- **The two commits agree on these files.**
  - The `Vojta` tree is identical at 0a7d702 and d8a83e9.
  - In `Transcendence/Arith` the only change is the added file `Place/FixedEmbedding.lean`.
  - `Place/Defs`, `Place/Value`, `Gauge/*` and `AlgHeight/*` are identical.
- **Not machine-checked.** As Sutherland writes, "The statements checked are those in OpenAI's challenge files;
  whether they say what the papers claim is a separate question". The match above is a human check. It agrees with
  the second reader's.

### 5.3 The geodesic case: Sarnak, Bourgain-Rudnick 2009 and 2012, Huang-Zhang 2021
All are consistent with Theorem A; see S15. Theorem A at K = 0 and Huang-Zhang (T2) plus Radomskii give the same
conclusion. Section 5 item 4 of the write-up is accurate: the geodesic case is a direct substitution into a
published theorem.

### 5.4 Closest prior art, missed by the constructor: Bourgain-Rudnick, GAFA 22 (2012), section 11
Source: arXiv:1105.0018, TeX in `refs/br1105/retriction3dimrev.tex`, lines 459-464 and 2806-2908. The introduction
states:

> "\begin{theorem}\label{Theorem6} Let $\Sigma\subset\mathbb T^2$ be a smooth curve. Then for almost all
> $E=\lambda^2$, there is a uniform restriction bound $\Vert\vp_\lambda\Vert_{L^2(\Sigma)} \leq
> C\Vert\vp_\lambda\Vert_2$."

Section 11, "Restriction upper bounds for generic eigenvalues", proves it from

> "\begin{lemma}\label{Lemma11.4} Let $\ve>0$ be small enough and $E=\lambda^2 \in\mathbb Z_+$ satisfy
> \eqref{eq11.2}. Let $\Sigma$ be a $C^2$-smooth curve in $\mathbb T^2$. Then any eigenfunction $\vp_\lambda$ of
> $\mathbb T^2$ satisfies $\Vert\vp_\lambda\Vert_{L^2(\Sigma)} \leq C_\Sigma \Vert\vp_\lambda\Vert_2$."

Here (11.2) requires distinct points of E_n to be more than lambda^{1-eps} apart. Their Lemma 11.1 shows this holds
for all E <= N outside a set of size N^{1-eps/3}.

The proof is the same localization as Theorem A's:
1. Cut gamma into pieces of length lambda^{-rho} with 1/2 < rho < 1.
2. Linearize the phase, with error O(lambda^{-2 rho}).
3. Bound the kernel by min{lambda^{-rho}, 1/|(xi - xi').gamma'(t_s)|}.
4. Use the separation: for each xi, at most one xi' has small projection.
5. Absorb error terms of size |E|^2 lambda^{-c}.

Consequences:
- **Two claims in CONSTRUCTOR section 5 are wrong.** Item 3 says of this paper "No conditional theorem for general
  curves", and the conclusion says Theorem A is "Not found in the literature". B-R 2012 contains a uniform restriction
  theorem for every C^2 curve in T^2, conditional on an arithmetic hypothesis about E_n that holds for almost every
  eigenvalue.
- **Theorem A's genuine content, relative to B-R 2012:**
  - every eigenvalue instead of almost every;
  - the separation hypothesis (11.2), which fails for infinitely many E, replaced by bounded multiplicity on arcs of
    length lambda^{3/4} ((R'), true for every E by Radomskii);
  - integration by parts and dyadic strip counting (Huang-Zhang style) instead of linearization;
  - no use of #E_n << n^{o(1)};
  - an explicit constant depending only on (L, K).
- **The novelty is real but modest.** I believe a short modification of Lemma 11.4 would also give the qualitative
  statement once Radomskii is available:
  - replace "at most one exceptional xi'" by "at most 2B_eps(1 + pi) exceptional xi'", using Lemma 1 at width
    lambda^{1-2eps};
  - keep B-R's |E|^2 lambda^{-c} error terms, which are bounded thanks to the divisor bound.
  The result is a Sigma-dependent constant instead of an (L, K)-only one. This does not affect validity, but it
  should be stated when the result is claimed.

### 5.5 Burq-Germain-Sorella-Zhu, arXiv:2507.16599 (2025)
CONSTRUCTOR section 5 item 6 says "Their open questions concern d >= 3". That is inaccurate. Their remark after the
2D trace/observability theorem lists as open, among others:

> "\textbf{Trace inequality:} Densities in \( L^p(\Sigma) \), where \( \Sigma \subset \T^2 \) is a smooth curve."

That is a d = 2 question about smooth curves. Theorem A settles its bounded-density case (densities in
L^infinity(Sigma)). The L^p(Sigma) case with p < infinity needs more and is not claimed. The characterization
should be corrected.

### 5.6 Other searches
- Web searches for combinations of Cilleruelo-Granville, lattice points on arcs, uniform restriction, toral
  eigenfunctions and curves found only: B-R 2009; Sarnak's 2008 letter; B-R arXiv:1308.4247 (restriction and nodal
  bounds in terms of B_lambda, curved curves only; individually only B_lambda << log lambda was known); density-one
  results (Hezari-Riviere); and Radomskii.
- A grep of the B-R 2012 TeX found nothing beyond section 11 and the segment remark (lines 448-452).
- A grep of Zhang-Zhu arXiv:2606.08650 and Huang-Zhang for "almost all", "generic", "C^2" and "smooth curve" found
  no general-curve statement for all eigenvalues.
- Conclusion: I found no written statement of Theorem A, i.e. all C^2 curves, every eigenvalue, constant depending
  on (L, K) only. The closest written results are B-R 2012 Theorem 6 / Lemma 11.4 (all C^2 curves, almost every
  eigenvalue) and Huang-Zhang Theorem 1 (segments, every eigenvalue, conditional on N_{1,lambda} = O(1)).

---------------------------------------------------------------------------------------------------------------------

## 6. Verdict

**VALID WITH MINOR FIXES. AUDIT PASSED:** there is no gap, and the constant genuinely depends only on (L, K). The
proof of Theorem A (S1-S16) is complete and correct, conditional only on Radomskii's Corollary 1.2 at eps = 1/4.
Following the second reader's report relayed to this audit, that corollary is treated as a solid input. I checked it
at the statement level and checked its constant bookkeeping (S13, 5.1, 5.2).

Fixes required before the result is recorded (none touches the proof):
- **F1 (literature, sections 0 and 5).**
  - Cite Bourgain-Rudnick GAFA 2012, section 11 (Theorem 6, Lemma 11.4) as the closest prior art, and delete "No
    conditional theorem for general curves".
  - Restate the novelty as the extension from almost every to every eigenvalue, by replacing lambda^{1-eps}-separation
    with bounded multiplicity at scale lambda^{3/4} (Radomskii), with an explicit constant depending only on (L, K).
  - Also revise "New here: arbitrary smooth curves" in section 0 accordingly.
- **F2 (literature, section 5 item 6).** Correct the description of Burq-Germain-Sorella-Zhu: one of their open
  questions is a d = 2 smooth-curve trace inequality (L^p(Sigma) densities). Theorem A covers only its bounded-density
  case.
- **F3 (numerics, section 3.10).**
  - The supremum of Lemma 1's ratio is exactly 1 (attained), not 0.969.
  - `check_restriction.py` prints 1.6548 for "Lemma 1" because it measures the merged arc. Either fix the script to
    measure Theta_+ only, as `check_lemma1b.py` does, or cite `check_lemma1b.py` and explain.
- **F4 (cosmetic).**
  - Quote the exact constant 16(1 + pi(1 + sqrt 2)) = 137.35 instead of the tight decimal step
    "pi sqrt(2) 6.83 < 30.35" (30.345).
  - L + 1/2 could be L + delta.
  - In section 1.4, next to "the absolute constant B", repeat that B is ineffective and conditional on an
    unrefereed preprint.

For the GREEN-disk decision:
- Nothing on the deduction side blocks GREEN beyond F1 and the independent blind reconstruction the bar requires.
- The result is conditional on Radomskii (unrefereed). His deep input is OpenAI's Lean `jointRadicalBound`: the proof
  is kernel-checked, and the statement match has been checked by two human readers.
- Theorem A needs the eps = 1/4 case. If that case failed while eps = 1/2 held, only the geodesic case would survive,
  through Huang-Zhang.
