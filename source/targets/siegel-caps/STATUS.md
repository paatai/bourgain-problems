# siegel-caps -- DEEP STATUS + STATE OF THE ART

Target: J. Bourgain, C. Demeter, "Three applications of the Siegel mass formula", GAFA Seminar
2017-2019, Lecture Notes in Math. 2256 (2020) 99-111, DOI 10.1007/978-3-030-36020-7_6,
arXiv:1811.12828 (v2, 2019-08-06). Section 4 "Distribution of lattice points on caps", eq. (11)
(TeX label `ababeq1`).

Worker role: DEEP STATUS (BOURGAIN72). Written 2026-12-05, 12:51 PT (task start ~11:31 PT).
No git operations by this worker. Scratch files and test scripts: `/agent/work/siegel-caps/`.

Tags used: [PROVED-lit] published proof; [PROVED-here] argument produced in this run and checked
only by its author (NOT independently verified); [CONDITIONAL]; [CONJECTURE]; [HEURISTIC].

---------------------------------------------------------------------------------------------

## 0. Verdict

* LITERATURE: **STILL OPEN for every n >= 5.** Known cases: n = 3 (Bourgain-Rudnick-Sarnak 2017)
  and n = 4 (Bourgain-Demeter, in the source paper). No paper up to 2026-12-05 proves, claims, or
  even restates the conjecture for n >= 5. The most recent related source is Demeter,
  arXiv:2611.29806 (submitted 2026-11-22), Remark 1.4. For the related 5D restriction problem it
  says the lattice input "requires substantially more involved number theory". It also reports
  obstacles in 6D and "no route" in general dimension.
* THIS RUN (new, not in the literature, UNVERIFIED): a **candidate complete proof of n = 5**
  (Section 6). It is built from:
  - two published Bourgain-Demeter local-density propositions;
  - one new elementary geometry-of-numbers lemma (the "core lemma", Step C);
  - a cofactor identity that lets one switch flags (Step E);
  - elementary geometry for the degenerate tuples.

  The same lemma also gives a one-page alternative proof of n = 4 (Section 7). If Section 6
  survives an independent check, n = 5 becomes SOLVED (by this project). n >= 6 stays open
  (Section 9).

## 1. Statement (verbatim), location, hypotheses

arXiv:1811.12828v2, Section 4, eq. (11):

> "It seems reasonable to conjecture that for n >= 3
> |{(x^1,...,x^{n-1}) in (Z^n)^{n-1} : |x^i|^2 = lambda, |x^i - x^j| < lambda^{1/(2(n-1))} for i != j}|
> <~_eps lambda^{(n-2)/2 + eps}.
> We next prove this conjecture for n=4."

Preceding sentence. It refers to the BRS bound for pairs on F_{3,lambda} with |x-y| < lambda^{1/4},
which is <~ lambda^{1/2+eps}:
> "This is a statement on the average distribution of the lattice points on F_{3,lambda} in caps of
> size lambda^{1/4}. Roughly speaking it states that most such caps contain at most O(lambda^eps)
> lattice points."

Hypotheses and meaning:
- lambda >= 1 is an integer, n >= 3, eps > 0. The implied constant depends only on (n, eps). There
  is no condition on lambda.
- Coincident points are allowed (distance 0). So the left side is at least |F_{n,lambda}|, which
  is about lambda^{(n-2)/2} for n >= 5. The conjecture therefore says that the (n-1)-point cap
  correlation at the critical scale is no larger than the diagonal, up to lambda^eps.
- Critical scale: rho := lambda^{1/(2(n-1))} = R^{1/(n-1)}, where R = sqrt(lambda). A cap of
  radius r holds about r^{n-1}/R points on average, which is 1 at r = rho.

Tool from Section 1 of the paper (Siegel, lecture 2 p. 10 case (i), proved in lecture 6):
> "Let m>=n+1 ... A(gamma,Lambda) <~_{n,m,gamma} (det Lambda)^{(m-n-1)/2} prod_p nu_p(gamma,Lambda).
> In our forthcoming applications m=n+1 and gamma will always be the identity matrix I_{n+1}."

## 2. Protocol entry

### siegel-caps  BD cap-tuple conjecture for n >= 5 (arXiv:1811.12828 eq. (11))  -- STATUS: STILL OPEN
- Evidence:
  - n=3 [PROVED-lit]: Bourgain-Rudnick-Sarnak, Bull. Iranian Math. Soc. 43 (2017) 361-386,
    arXiv:1606.05880.
  - n=4 [PROVED-lit]: Bourgain-Demeter 2020, arXiv:1811.12828, Section 4, giving lambda^{1+eps}.
  - n >= 5: there is no proof, partial result, or claim in any paper citing 1811.12828. The
    citation graph on 2026-12-05 (S2 graph API and OpenAlex agree) has four citers:
    - Demeter, arXiv:2611.29806 (2026);
    - Anderson-Kumchev-Palsson, arXiv:2006.09968, DOI 10.1007/s44007-021-00017-4;
    - Deng-Germain-Guth-Myerson, arXiv:1810.05630, Amer. J. Math. 2022,
      DOI 10.1353/ajm.2022.0014;
    - Kim-Wieser-Yang, arXiv:2604.19437 (2026).
  - Nothing for n >= 5 in the related lines of work either: Bourgain-Rudnick, BRS, Sardari, BKS,
    Humphries-Radziwill, and Zhang-Zhu (Section 3).
- What remains: all n >= 5, as far as the literature goes. This run produced a candidate n=5 proof
  (Section 6), which needs independent verification. n >= 6 remains open even assuming Section 6
  (Section 9).
- Searches done:
  - Web queries run this session, verbatim:
    1. `"Three applications of the Siegel mass formula" caps conjecture n=5 lattice points tuples 2026`
    2. `lattice points on the sphere S^4 small caps correlations "local densities" Siegel "Bourgain" "Demeter" five dimensions arXiv 2025 2026`
    3. `arXiv "lattice points" sphere "caps of size" "lambda^{1/8}" OR "R^{1/4}" five-dimensional torus eigenfunction restriction 2026`
    4. `spherical lattice points small caps "k-point correlation" OR "higher correlations" dimension five Siegel mass formula gcd of minors bound 2025 2026 arXiv`
    5. `Demeter 2026 "Bourgain-Rudnick" eigenfunction restriction conjecture dimension five lattice points crowded caps affine hyperplane`
  - Earlier web queries in this run, verbatim from notes:
    6. `lattice points sphere caps "n-1" tuples conjecture Bourgain Demeter dimension five proof 2024 2025 2026`
    7. `[Q&A-site name elided] lattice points on spheres in small caps higher dimensions correlation Siegel mass formula local densities`
    8. `"Browning" "Kumaraswamy" "Steiner" twisted Linnik optimal covering exponent S^3 caps lattice points`
  - Citation crawls:
    - forward citations of arXiv:1811.12828 (S2 graph API, which first returned HTTP 429 and then
      succeeded on retry, plus OpenAlex), giving the 4 citers above;
    - backward and forward checks on arXiv:1310.5244 (BD IMRN) and arXiv:1606.05880 (BRS).
  - arXiv keyword and listing queries. Phrase-AND queries returned nothing and were broadened to
    "lattice points" + caps + sphere, and to "Siegel mass formula" + "local densities". The exact
    strings were not preserved.
  - Full texts read or grepped locally:
    - 1811.12828v2 (TeX), 1310.5244 (TeX, Section 4 in full), 2611.29806 (TeX);
    - 2604.19437 (appendix "An application of the Siegel mass formula"), 2511.22877, 2606.08650;
    - 1105.0018, 1606.05880, 1510.00462, 1609.06097, 1910.01360, 1912.10462, 2006.09968,
      1810.05630;
    - BRS "Local statistics" (Contemp. Math. 661, DOI 10.1090/conm/661/13287);
    - Demeter, "Bourgain's work in Fourier restriction" (Bull. AMS 2021).
- Most recent source confirming openness: Demeter, arXiv:2611.29806 (2026-11-22), Remark 1.4:
  > "The same analytic framework can also be used to prove (BR-upper) in dimension five for P^4, but
  > requires substantially more involved number theory for the lattice set. The new feature is
  > that this input forces the points in every sufficiently crowded cap on RS^4 to lie inside an
  > affine hyperplane. After slicing, their contribution is controlled by a version of our n=4
  > result ... In dimension six, crowded five-dimensional sections and a diffuse contribution at
  > critical cap occupancy create further obstacles. Our attempts have not resolved these
  > difficulties, and we do not currently have a route through this method to the conjecture in
  > general dimension."

  Caveat: no source says in so many words that "(11) is open for n >= 5". Openness is inferred
  from the absence of any result together with this remark. The remark is about the restriction
  conjecture; it relies on the BD Section 4 circle of ideas, and its acknowledgments say the 2020
  starting point was "the four-dimensional cap-energy estimate proved in joint work with Bourgain
  [BD, Section 4]".

## 3. State of the art (10 lines)

1. n=3 [PROVED-lit]: BRS 2017 (arXiv:1606.05880). Pairs in lambda^{1/4}-caps on S^2 number at most
   lambda^{1/2+eps}.
2. n=4 [PROVED-lit]: BD 2020, Section 4. Gram reduction, then Siegel with m=n+1, then BD's
   local-density bound (Cor. 1.4), then CRT and divisor counting. Result: lambda^{1+eps}.
3. Local densities [PROVED-lit]: BD IMRN 2015 (DOI 10.1093/imrn/rnu036, arXiv:1310.5244),
   Props 4.1 and 4.2:
   - nu_p <= 1+C/p^2 when p does not divide det;
   - otherwise a flag bound in terms of gcd's of minors of the leading rows.

   They are already applied there to 4x4 Gram matrices represented by I_5 (Thm 4.1(b); Prop.
   `divisorcasefived`).
4. Kim-Wieser-Yang (arXiv:2604.19437, appendix) [PROVED-lit]: elementary-divisor bounds
   m_1(q)m_2'(q)|disc|^eps for rank 3 or 4 into rank 4. In their words, "by no means novel ...
   appears in work of Bourgain and Demeter".
5. Individual caps [PROVED-lit]: Bourgain-Rudnick, GAFA 22 (2012), arXiv:1105.0018, Prop. 1.4:
   F_d(R,r) << R^eps(r^{d-1}/R + r^{d-3}) for d >= 5. A cap of radius R^{1/4} on S^4 therefore
   holds at most R^{1/2+eps} points, against O(1) on average. For r << R^{1/(d+1)} the points are
   coplanar (Jarnik-type).
6. Large caps and equidistribution [PROVED-lit]:
   - Sardari, Duke 168 (2019), arXiv:1510.00462: asymptotics in caps of size >= R^{1/2+delta}
     for d >= 5, which is sharp;
   - Browning-Kumaraswamy-Steiner (arXiv:1609.06097): optimal covering for S^3, conditional on a
     twisted Linnik conjecture;
   - Humphries-Radziwill (arXiv:1910.01360): small-scale equidistribution on S^2.
7. Non-randomness [PROVED-lit]: BRS, "Local statistics" (2016) prove rigidity and big holes for
   higher-point statistics on S^2. This is consistent with (11), which is only an upper bound.
8. Restriction context [PROVED-lit]:
   - Demeter 2026 (arXiv:2611.29806): the 4D Bourgain-Rudnick upper bound for the paraboloid P^3,
     from individual cap counts <~ D^eps r^{7/4} plus Du-Zhang;
   - Zhang-Zhu, arXiv:2606.08650: slab and region bounds.
9. n >= 5: nothing published. The trivial bound for n=5 is lambda^{7/4+eps}: triples
   (<~ lambda^{3/2+eps}) times the maximal cap count (lambda^{1/4+eps}).
10. This run [PROVED-here, unverified]: a candidate full proof of n=5 (lambda^{3/2+eps}) and a short
    new proof of n=4. For n >= 6 the method is blocked by lower-order terms in the local-density
    bound.

## 4. The n = 4 proof (Bourgain-Demeter), reconstructed

### 4.1 Skeleton (8 lines)
1. Gram reduction:
   - Replace the triple by (x^1, y^2 = x^2-x^1, y^3 = x^3-x^1), with Gram matrix
     Lambda' = [[lambda,-a,-b],[-a,2a,c],[-b,c,2b]].
   - Ranges: 0 <= a,b <= rho^2/2 and |c| <= rho^2, with rho = lambda^{1/6}. That gives about
     rho^6 = lambda matrices.
2. Siegel with m = n+1 = 4: the determinant factor is 1, so A(I_4,Lambda') <~ prod_p nu_p. The
   product over p not dividing det is <~ 1 (BD Prop 4.1).
3. For p | det, use Prop 4.2 with the rows reordered separately at each prime ("and its symmetric
   versions"). This gives nu_p <~ o_p(det)^2 p^{o_p(g_2)}, hence (Cor. 1.4)
   A <~ lambda^eps gcd(2x2 minors) <= lambda^eps gcd(a(2lambda-a), b(2lambda-b), 4ab-c^2).
4. Bound the gcd by the sum of d over common divisors d of these three numbers. Here
   d <= 4ab-c^2 <= rho^4 in the nondegenerate case, and there are <~ rho^{2+eps} pairs (a,d).
5. CRT: write d = d_1 d_2 with d_1 supported on the primes of lambda.
   - a and b each lie in <= 2 (more generally <~ d^eps) classes modulo d_1^* d_2 >= sqrt(d_1) d_2.
   - c lies in <~ d^eps classes modulo d^* >= sqrt(d).
6. Count: rho^{2+eps} Sum_d d^{1/2}(rho^4/(d_1 d_2^2) + rho^2/(d_1^{1/2} d_2) + 1) <~ rho^{6+eps}.
   The "+1" term uses d <= rho^4 and lands exactly at the threshold.
7. Since rho^6 = lambda, the nondegenerate part is <~ lambda^{1+eps}.
8. Degenerate tuples (x^1 ^ x^2 ^ x^3 = 0, "left to the reader"):
   - coincident points reduce to pairs, which number <~ lambda^{1+eps} (Siegel, 2x2 into I_4);
   - rank 2 puts the points on a great circle, which carries <~ lambda^eps points per pair.

### 4.2 The ingredients asked about
- Gram reduction [PROVED-lit]: exact. The change of basis is unimodular, so A(I_n, Lambda') counts
  the tuples with that Gram matrix, and Lambda' is positive definite exactly when the tuple has
  rank n-1.
- Siegel hypotheses, genus versus class [PROVED-lit]:
  - Siegel's formula computes the mass-weighted average over the genus of gamma.
  - For gamma = I_m with m <= 8 the genus has a single class, so A(I_m, Lambda) equals the main
    term exactly.
  - BD only need the upper bound, which holds for any gamma.
  - m = n+1 is the critical case, with no power of det. For m = n+2 there is a factor det^{1/2},
    and the product over good primes behaves like L(1,chi) << log det.
- Local densities [PROVED-lit]:
  - (i) If p does not divide det, then nu_p <= 1 + C/p^2 (count mod p, then Hensel).
  - (ii) If p | det: nu_p <~ Sum over l with Sum l_i <= o_p(det) of p^{beta_2+...+beta_n}, where
    beta_i = min over 0 <= k <= i-1 of [(i-1-k) l_i + m_k - (l_1+...+l_k)], and m_k is the
    p-adic order of the gcd of the k x k minors of the first k rows.
  - Proof of (ii): stage-by-stage reduction x^i = Sum_j t_ij x^j + p^{l_i} x~^i. The admissible
    t's are counted by congruences mod p^{l_i} (Smith normal form). The remaining nondegenerate
    solutions are counted with Wooley's nonsingular-Jacobian lemma. The source only sketches the
    later stages: "It is now clear how to complete the remaining stages".
  - nu_p is invariant under GL_n(Z_p), so the rows may be reordered separately at each prime.
  - Corollaries: Cor. 1.3 (n=2) gives A(I_3,Lambda) <~ det^eps gcd(entries); Cor. 1.4 (n=3)
    gives A(I_4,Lambda) <~ det^eps gcd(2x2 minors).
- Divisor sums: lines 4-6 of Section 4.1.
- Degenerate tuples: line 8 of Section 4.1.
- p = 2 [HEURISTIC]:
  - Wooley's lemma needs J != 0 mod p, which fails identically at p = 2, since d(x.x)/dx = 2x.
  - A 2-adic Hensel variant should cost only a factor 2^{O(n^2)}.
  - BD state Prop 4.2 for every p | det, so any gap here is shared by the published n=4 proof
    and by BD's 2015 5D theorem.
  - The brute-force checks at p = 2 (Section 11) show nothing abnormal.

## 5. What changes for n = 5, and the obstacle for BD's method as written

- Setup:
  - The tuples are 4-tuples in Z^5, and rho = lambda^{1/8} = R^{1/4}.
  - The Gram matrix is Lambda' = [[lambda, -a^T],[-a, G]], with G = Gram(y^2,y^3,y^4),
    G_ii = 2a_i <= rho^2 and |G_ij| <= rho^2. There are about rho^12 such matrices.
  - Target: Sum A(I_5, Lambda') <~ rho^{12+eps} = lambda^{3/2+eps}. Siegel still has m = n+1
    (critical).
- The local bound now has two layers. BD IMRN Prop. `divisorcasefived` reads
  nu_p <~ o_p(det)^3 p^{min over i in A, j, |A|=|B|=3 of (o_p(Lambda'_ij) + o_p(mu_{A,B}))}:
  a 1x1 term times a 3x3-minor term, rather than one gcd.
- Arithmetic obstacle:
  - The 3x3 minors are cubic in (a, G) and can be as large as lambda rho^4.
  - Their common divisors have no sparse structure: there is no univariate factor like
    a(2lambda-a).
  - Copying the CRT count (moduli up to about rho^6 against a box of side rho^2) overshoots, by
    my estimate to about rho^16 against rho^12.
  - At n=4 the "+1" term already sits exactly at the threshold, so there is no slack.
- Geometric obstacle:
  - Any fixed flag (ordering of the rows) loses badly on a codimension-one family.
  - On that family the projection of y^4 onto span(x^1,y^2,y^3) lies in span(y^2,y^3), and the
    3x3-minor gcd there is of size about lambda (seen numerically, Section 11).
- The candidate proof in Section 6 resolves both obstacles: the CRT count is replaced by a
  geometry-of-numbers lemma, and the bad family is handled by switching flags.

## 6. Candidate proof of n = 5  [PROVED-here, UNVERIFIED]

**Claim.** For every eps > 0,
N_5(lambda) := |{(x^1,..,x^4) in (Z^5)^4 : |x^i|^2 = lambda, |x^i - x^j| < lambda^{1/8}}| <~_eps lambda^{3/2+eps}.

Notation:
- rho = lambda^{1/8}.
- y^i = x^i - x^1 for i = 2,3,4, and a_i = lambda - x^1.x^i = |y^i|^2/2, so 0 <= a_i < rho^2/2.
- G_ij = y^i.y^j with |G_ij| < rho^2, and Lambda' = Gram(x^1,y^2,y^3,y^4).
- For a 3-set A = {1,i,j}, let k be the remaining index:
  - M_A = Lambda'[A,A] (3x3);
  - u_A = Lambda'[A,k] in Z^3;
  - g^(A) = gcd of the 3x3 minors of the 3x4 block Lambda'[A, :].
- g_k(M) = gcd of the k x k minors of M, and D_M = Z^3/MZ^3, which is isomorphic to
  Z/s_1 + Z/s_2 + Z/s_3 with s_1 = g_1, s_1 s_2 = g_2 and s_1 s_2 s_3 = det M.

**Step A, local bound** [PROVED-lit: BD IMRN Prop. `divisorcasefived`, with Props 4.1 and 4.2 and
Siegel]:
- Statement: for nonsingular Lambda' and every 3-set A containing 1,
  A(I_5,Lambda') <~ lambda^eps g_1(M_A) g^(A)(Lambda').
- Why: the proposition gives nu_p <~ o_p(det)^3 p^{min over i in A, j of o_p(Lambda'_ij) + o_p(g^(A))}.
- The first exponent is at most o_p(g_1(M_A)).
- The proposition's proof ("use beta_2 <= l_2, beta_3 <= l_3+m_1-l_1, beta_4 <= m_3-l_1-l_2-l_3 in
  Prop 4.2 and permute indices") uses nothing specific to the matrices Lambda_{a,b,c,d} it was
  stated for.

**Step B, algebra** [PROVED-here, elementary]:
- g^(A) = gcd(det M, adj(M)u) = [Z^3 : MZ^3 + Zu] = det M / ord(u mod MZ^3).
- The "special plane" of flag A is defined by any of the following equivalent conditions:
  - (adj(M_A) u_A)_1 = 0;
  - mu_{A,{2,3,4}} = 0;
  - (M^{-1}u)_1 = 0;
  - the projection of y^k onto span(x^1,y^i,y^j) lies in span(y^i,y^j).

**Step C, core lemma** [PROVED-here, checked numerically]:
- Setting: M has the cap shape, so rows 2 and 3 have Euclidean norm <= 1.5 rho^2, and u ranges
  over the box B, where |u| <= 1.5 rho^2.
- Statement: Sum over u in B with (M^{-1}u)_1 != 0 of det M/ord(u) <= C rho^6 g_2(M) d(det M).
- Proof:
  - Counting characters of D_M (M is symmetric) gives det M/ord(u) = #{xi in M^{-1}Z^3/Z^3 :
    xi.u in Z}.
  - Swap the two sums. Let Gamma_xi = {u : xi.u in Z}; it has index ord(xi) and dual lattice
    Z^3 + Z xi, which lies inside M^{-1}Z^3. Put tau = 1/(2 rho^2).
  - (i) If eta in M^{-1}Z^3 has |eta| < tau, then |(M eta)_{2,3}| < 1, so (M eta)_2 =
    (M eta)_3 = 0, and eta lies on the line R M^{-1} e_1.
  - (ii) If lambda_1(Gamma_xi^*) >= tau, Banaszczyk's transference gives
    lambda_3(Gamma_xi) <= 3/tau = 6 rho^2. Hence #(Gamma_xi in B) <~ rho^6/ord(xi).
  - (iii) If lambda_1(Gamma_xi^*) < tau, the short dual vector eta lies on R M^{-1} e_1. For u in
    Gamma_xi and B, eta.u is an integer with |eta.u| < 3/4, so eta.u = 0, i.e. (M^{-1}u)_1 = 0.
    Then u is on the special plane, and this xi contributes 0 to the off-plane sum.
  - (iv) Sum over xi of 1/ord(xi) <= Sum over k | s_3 of #{xi : k xi = 0}/k <= s_1 s_2 d(s_3).
    This finishes the proof.
- On the special plane the sum really is huge (numerically 10^3 to 10^10 times the box size), so
  the plane must be excluded.

**Step D, weighted divisor sum** [PROVED-here, reusing BD's n=4 computation]:
- Statement: Sum over nonsingular M = [[lambda,-a_2,-a_3],[-a_2,2a_2,G_23],[-a_3,G_23,2a_3]] in the
  box of g_1(M) g_2(M) <~ lambda^eps rho^6.
- Unweighted sum: g_2(M) <= gcd(a_2(2lambda-a_2), a_3(2lambda-a_3), 4a_2a_3 - G_23^2). BD's
  Section 4 count works verbatim for any box side L, since it only uses d <= L^2, #a <= L and the
  divisor bound. So Sum g_2 <~ lambda^eps L^3.
- Inserting the weight g_1:
  - Write g_1 = Sum over t | g_1 of phi(t).
  - If t | g_1(M), then t | lambda and M = t M_0, where M_0 has the same shape with lambda/t and
    box side rho^2/t, and g_2(M) = t^2 g_2(M_0).
  - Hence Sum over M with t | g_1(M) of g_2(M) <~ lambda^eps rho^6/t.
  - The total is <~ lambda^eps rho^6 Sum over t | lambda of phi(t)/t <= lambda^{2eps} rho^6.
- With A = {1,2,3}, Steps A to D give: Sum over nondegenerate G with mu_{123,234} != 0 of
  A(I_5,Lambda') <~ lambda^eps Sum_M g_1 C rho^6 g_2 d <~ lambda^{3/2+O(eps)}.

**Step E, flag switching** [PROVED-here]:
- (mu_{134,234}, mu_{124,234}, mu_{123,234}) = +/-(entries 2..4 of adj(Lambda') e_1)
  = +/- det(Lambda') (Lambda'^{-1} e_1)_{2..4}.
- All three vanish exactly when Lambda' e_1 is parallel to e_1, i.e. when a_2 = a_3 = a_4 = 0.
  That is impossible: nondegenerate tuples have distinct points, so every a_i >= 1.
- So every nondegenerate G avoids the special plane of at least one of the flags {1,2,3},
  {1,2,4}, {1,3,4}.
- The box and Steps A to D are symmetric under permutations of {2,3,4}. Hence the nondegenerate
  part is at most 3 lambda^{3/2+O(eps)}.

**Step F, degenerate tuples** [PROVED-here; one routine extension flagged]:
- F1, coincident points (x^i = x^j) reduce to triples. Claim: the number of triples T_3 is
  <~ lambda^{3/2+eps}.
  - Rank-3 triples, local bound: use Siegel with m=5, n=3. Then
    A(I_5,M) <~ det(M)^{1/2} times (product over good primes, << log lambda) times
    (product over p | det of nu_p).
  - The density bound used there, nu_p(I_5,M) <~ o_p(det)^2 p^{o_p(g^(12))}, is an extension of
    BD Prop 4.2 to m = n+2: each stage gains an extra factor p^{-(m-n-1) l_i}. This is routine
    but still has to be written out.
  - We have det M <~ lambda rho^4.
  - 2D core lemma: for M_2 = [[lambda,-a_2],[-a_2,2a_2]],
    Sum over u = (-a_3,G_23) off the special line of g^(12) <~ rho^4 gcd(lambda,a_2) d.
  - Special lines: G_23 = 2a_3 for flag {1,2} (a right angle at x^3) and G_23 = 2a_2 for flag
    {1,3}. Both together force 4a_2a_3 = G_23^2, which is degenerate.
  - Total: <~ lambda^{1/2} rho^2 rho^4 Sum over a_2 <= rho^2 of gcd(lambda,a_2) lambda^eps
    <~ lambda^{3/2+2eps}.
  - Rank-2 triples: the third point lies on a great circle (<~ lambda^eps points), so they cost
    pairs times lambda^eps.
  - Pairs <~ lambda^{3/2+eps}, by Siegel with m=5, n=2:
    Sum over a <= rho^2 of a lambda gcd(lambda,a) <~ lambda rho^4 d(lambda).
- F2, rank 3 with distinct points:
  - Three of the points are linearly independent, and the fourth lies in their span V. All four
    lie on the 2-sphere formed by V and |x|^2 = lambda, inside a cap of radius rho = R^{1/4}.
  - A lattice tetrahedron has volume >= 1/6.
  - Four points in a cap of radius r on a sphere of radius R span volume <= pi r^4/(2R), which
    is < 1/6 when r <= 0.5 R^{1/4}.
  - So in each of O(1) sub-caps of radius 0.5 R^{1/4}, all lattice points are coplanar, hence
    lie on one circle, hence number <~ lambda^eps.
  - The total is <= 4 T_3 lambda^eps.
- F3, rank 2: all four points lie on a great circle, giving <~ pairs times lambda^{2eps}.
- Conclusion: N_5(lambda) <~ lambda^{3/2+O(eps)}, subject to verification.

**What a verifier must check, highest risk first:**
1. Step C, which is elementary but new. The numerics in Section 11 agree.
2. That Prop. `divisorcasefived` holds for an arbitrary nonsingular 4x4 Gram matrix. As far as I
   can see its proof is generic.
3. BD Prop 4.2 itself, whose later stages are only sketched in the source, including the prime
   p = 2.
4. The extension to m = n+2 and the good-prime product with m-n = 2, both used for triples in F1.
5. Step D's reuse of BD's divisor count at box side rho^2/t, including its claim that a residue
   is determined "within at most 2 values" by CRT.

## 7. Byproduct: short proof of n = 4  [PROVED-here]

- Fix the flag {1,2}. Prop 4.2 with beta_2 <= l_2 and beta_3 <= m_2 - l_1 - l_2 gives
  A(I_4,Lambda') <~ lambda^eps g^(12).
- Here g^(12) = gcd(det M_2, adj(M_2)u), with M_2 = [[lambda,-a],[-a,2a]] and u = (-b,c).
- The 2D core lemma (same proof, Banaszczyk in dimension 2) gives
  Sum over u off the line c = 2b of g^(12) <~ rho^4 gcd(lambda,a) d.
- Flag {1,3} has special line c = 2a. Both lines together force 4ab = c^2, which is degenerate.
- Hence N_4^nondeg <~ lambda^eps rho^4 Sum over a of gcd(lambda,a) <~ lambda^{2eps} rho^6
  = lambda^{1+2eps}.
- No CRT and no case analysis on d_1, d_2 are needed. The same scheme for n = 3 is one line:
  Sum over a <= rho^2 of gcd(lambda,a) <~ lambda^{1/2+eps}.

## 8. Why the conjecture matters, and what n = 5 would imply

- Meaning:
  - (11) bounds the (n-1)-point correlation of spherical lattice points at the critical scale.
    On average, the lattice points behave like the idealized R^{1/(n-1)}-separated model.
  - For n = 5 it gives Sum over x in F_{5,lambda} of N_rho(x)^3 <~ lambda^{3/2+eps}. Hence
    #{x : N_rho(x) >= K} <~ lambda^{3/2+eps}/K^3: crowded caps of radius R^{1/4} carry very few
    points. [CONDITIONAL on Section 6]
- Origin:
  - The n=3 statement feeds the Bourgain-Rudnick theory of restricting toral eigenfunctions to
    hypersurfaces (BR GAFA 2012, Lemma 5.6 / eq. (19), used for the uniform 3D bound).
  - BR's higher-dimensional "idealized model" uses R^{1/(d-1)}-separated points, exactly the
    scale in (11), and BR show that this model fails for d >= 8.
- Demeter 2026:
  - The 4D proof began in 2020 from the BD n=4 cap-energy estimate. Per the acknowledgments,
    that approach "did not yield the desired restriction bound".
  - The author then developed the argument through an extended interaction with an AI chatbot,
    and the final proof uses individual cap counts.
  - In 5D, Demeter says the lattice input needed is a structure theorem (crowded caps lie in
    affine hyperplanes), plus slicing and "a version of our n=4 result".
  - The n=5 case of (11) is the natural averaged 5D statement: it is exactly the claim that the
    lattice matches the idealized R^{1/4} model on average, which Demeter notes "already has
    sufficiently small cap counts". It is probably not enough on its own for 5D restriction.
    [HEURISTIC]
- No paper derives anything conditionally on (11) for n >= 5.

## 9. n >= 6: where the method stops

- What carries over to all n:
  - Step B and Step C. In dimension n-2 the bound is
    Sum over u off the special hyperplane of g <~ rho^{2(n-2)} g_{n-3}(M) d. [PROVED-here,
    same proof]
  - Step E, by the same cofactor identity. [PROVED-here]
  - The degenerate cases look like straightforward recursion plus Jarnik-type coplanarity.
    [HEURISTIC]
- The blocker is Step A. For a Gram matrix of size N = n-1 >= 5, BD's Prop 4.2 leaves
  lower-order factors. For N = 5 the best choice of the beta_i gives
  nu_p <~ p^{min(m_1+m_2, m_3) + m_4}, not p^{m_1 + m_4}.
- With rows reordered at each prime, the extra factor is roughly g_2(M). One would then need
  Sum over 4x4 cap-shaped M of g_2(M) g_3(M) <~ lambda^eps rho^12. The scaling trick of Step D
  only handles g_1 weights.
- Possible fixes:
  - (a) A sharp, basis-invariant local bound A(I_{N+1},Lambda) <~ det^eps sqrt(g_{N-1}(Lambda)).
    [CONJECTURE] It is consistent with p^{2j} I_4 (A about p^{3j}) and with diag(1,1,1,p^k).
    With it, Cauchy-Schwarz plus the core lemma reduce the problem to averaged sqrt(g)-sums of
    the same shape, which suggests an induction on n. [HEURISTIC]
  - (b) A second-moment (weighted) core lemma.

## 10. Feasibility (about 40 h) and the top 3 new-result ideas

- What a new partial result can look like, from strongest to weakest:
  - the full n=5 case;
  - n=5 restricted to nondegenerate tuples, or to special lambda (odd or squarefree);
  - any power saving over the trivial lambda^{7/4} for n=5;
  - versions averaged over lambda;
  - n >= 6 with exponent (n-2)/2 + delta_n.
- Plausibility in 40 h:
  - HIGH for verifying and writing up n=5. All ingredients are in hand. The work is a careful
    write-up of Step C, the p = 2 and m = n+2 checks, and the degenerate cases.
  - MEDIUM-LOW for n >= 6.
- Top 3 ideas:
  1. Verify and write up "(11) holds for n = 5". Use the short n=4 proof as the warm-up and as
     a consistency check. Deliverable: a 6-8 page note. The list of checks is at the end of
     Section 6.
  2. Extensions:
     - A version averaged over lambda for all n: Sum over lambda ~ X of N_n(lambda)
       <~ X^{n/2+eps}. The main term comes from fibering over rank-2 affine lattices and
       Schmidt's count of sublattices, and the n=5 main terms already balance at X^{5/2}. Ranks
       3 <= r <= n-3 need average sphere counts. [HEURISTIC]
     - Or n = 6 via a weighted core lemma.
  3. The sharp invariant local-density bound A(I_{N+1},Lambda) <~ det^eps sqrt(g_{N-1}(Lambda)).
     It is purely p-adic and can be tested numerically, and would likely give all n by induction.
     Add numerics on N_5(lambda)/r_5(lambda) as evidence.

## 11. Numerical checks run (`/agent/work/siegel-caps/`)

- `core_lemma_test.py`:
  - Setup: rho^2 = 20 and 36; random lambda up to about 10^12, including smooth, square and
    factorial lambda, and the right-angle family.
  - Result: the worst value of S_off/(box * g_2(M) * d(det M)) was 0.50.
  - On the special plane, the mean value of g over the box was about 10^3 to 10^10, which
    confirms that the plane must be excluded.
- `core_lemma_test2.py`:
  - Setup: adversarial M with t dividing lambda, a_2, a_3 and G_23, for t in {2,3,4,6,12}, plus
    G_23 = 2a_2.
  - Result: worst ratio 0.17.
- `local_bound_test.py` and `local_bound_test2.py`:
  - Setup: exact counts A(I_5,Lambda) by enumeration, for random 4x4 Lambda and for structured
    families Lambda = U^T Lambda_0 U with entries of U powers of 2 or 3 (det Lambda up to 2^9 * 9).
  - Result: the worst A/(3840 * flagbound * d(det Lambda)) was 0.25 and 0.5, where
    3840 = |Aut Z^5|. This agrees with Step A, including at p = 2.
  - These are small cases only, so they say nothing about the size of lambda^eps.

## 12. Sources

- Bourgain-Demeter, Three applications of the Siegel mass formula, LNM 2256 (2020) 99-111,
  arXiv:1811.12828.
- Bourgain-Demeter, New bounds for the discrete Fourier restriction to the sphere in 4D and 5D,
  IMRN 2015(11) 3150-3184, DOI 10.1093/imrn/rnu036, arXiv:1310.5244.
- Bourgain-Rudnick-Sarnak, Spatial statistics for lattice points on the sphere I, Bull. Iranian
  Math. Soc. 43 (2017), arXiv:1606.05880.
- Bourgain-Sarnak-Rudnick, Local statistics of lattice points on the sphere, Contemp. Math. 661
  (2016), DOI 10.1090/conm/661/13287.
- Bourgain-Rudnick, Restriction of toral eigenfunctions to hypersurfaces and nodal sets, GAFA 22
  (2012), arXiv:1105.0018.
- Sardari, Optimal strong approximation for quadratic forms, Duke Math. J. 168 (2019),
  DOI 10.1215/00127094-2019-0007, arXiv:1510.00462.
- Browning-Kumaraswamy-Steiner, Twisted Linnik implies optimal covering exponent for S^3,
  DOI 10.1093/imrn/rnx116, arXiv:1609.06097.
- Humphries-Radziwill, Optimal small scale equidistribution of lattice points on the sphere,
  Heegner points, and closed geodesics, arXiv:1910.01360.
- Demeter, On the Bourgain-Rudnick eigenfunction restriction conjecture in four dimensions,
  arXiv:2611.29806 (2026).
- Kim-Wieser-Yang, Representations of binary quadratic forms by quaternary quadratic forms,
  arXiv:2604.19437 (appendix); see also arXiv:2511.22877.
- Zhang-Zhu, Restriction estimates for toral eigenfunctions and lattice points in spherical
  regions, arXiv:2606.08650.
- Ortiz Ramirez, Lattice points in d-dimensional spherical segments, arXiv:1912.10462.
- Anderson-Kumchev-Palsson, arXiv:2006.09968.
- Deng-Germain-Guth-Myerson, arXiv:1810.05630.
- Demeter, Bourgain's work in Fourier restriction, Bull. AMS (2021).
