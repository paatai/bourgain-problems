# Hostile audit of P110 (ball-equal-segments)

22 December 2026. Auditor: an AI worker with no part in finding the proof. I did not read BLIND.md, and I did not open the AIRR record on the
same question. Every step below was checked at least twice, once with the constants written out.

**Result.** Main theorem (balls, all n >= 3): **VALID**, no required fix. Remark at the end (general zonoids in R^3): **VALID**, no required fix.
Section 8 lists optional wording points.

## 1. Claim as stated

CONSTRUCTOR.md: "THEOREM. For every n >= 3 there is c(n) such that for 0 < e < 1/2 the Euclidean ball B_n is within Hausdorff distance e of a
zonotope which is the sum of N <= c(n) e^{-2(n-1)/(n+2)} segments of equal length."

Dual form, d = n-1, called (*): for every even M there are N = L(n) M points z_j on S^d (repetitions allowed) with
sup_x |N^{-1} sum_j |<x,z_j>| - beta| <= C N^{-1/2-3/(2d)}, where beta is the mean of |<x,y>| over y in S^d.

Remark, a separate claim: there is a zonotope Z in R^3 such that every sum of N segments of equal length has distance >= c N^{-6/5} from Z. So for
general zonoids equal lengths cannot give the rate N^{-5/4}.

## 2. Does it answer the sheet's question?

| Sheet (problem.tex) | Theorem |
|---|---|
| "Thus up to a possible logarithmic factor (1.2) gives the best result." Question: "Equal-length segments: the logarithmic factor." | N <= c(n) e^{-2(n-1)/(n+2)} with segments of equal length. This is the order of (1.2), with no logarithm. |
| "What remains: equal-length optimal approximation, n^{-1/2-3/(2d)} without log, for B^3 and B^4 (d = 2, 3)." | Error <= C N^{-1/2-3/(2d)} with equal lengths for every d >= 2, so also for d = 2, 3. |

Yes. It has the same form as the theorem of Bourgain and Lindenstrauss, where N is of order (e^{-2}|log e|)^{(n-1)/(n+2)} with equal lengths. (1.2) is
the lower bound N >= c_1(n) e^{-2(n-1)/(n+2)} for sums of N segments of any lengths; they quote it from Bourgain-Lindenstrauss-Milman.

Comparison with the two later papers:
- Matousek (Acta Math. 177 (1996), 55-73), Theorem 1: for d >= 4 and any probability measure on S^d there is an N-point set with uniform weights and
  the optimal error. So the theorem is known for n >= 5. After the proof he notes that his halving claim fails for d = 3 in general and that "one would
  need to assume at least some uniform distribution condition for P". The proof here uses such a condition: in every halving step each variable belongs to
  a fixed cell of measure 1/M, and each cell carries the same number S of variables.
- Siegel (arXiv:2307.15285; Constr. Approx. 2025): optimal order for d = 2, 3 with unequal lengths, and "we do not know whether this approximation can be
  achieved using summands of equal length (even for the ball B^{d+1}) when d < 4". The theorem settles the part in brackets. The Remark shows that the
  general statement is false for d = 2. The general statement for d = 3 is not decided here.

## 3. Step-by-step check

Notation of the constructor: D = M^{-1/d}, m = MS, q = mD, K = K_k = #J_k/m.

### Quoted tools

1. **(T1) quotation. OK.** I read the published article (scan of the journal volume at GDZ Goettingen, reached from the EuDML page on the sheet) and
   compared the statements with text copies of the Springer version and of IHES/M/92/54. Lemmas 1 and 2 are quoted correctly.
2. **(T1) Lemma 1, proof. OK.** N must be even because each hemisphere is cut into N/2 cells. The cells that are not GSPs are the pieces of the small caps
   where the construction stops, on the sphere itself and, by induction, on the lower-dimensional spheres used for the bands. Their number is O(1) for n = 3
   and O(eta^{-(n-3)}) = O(N eta^2) in general.
3. **(T1) Lemma 2, proof. OK, with one harmless slip in the print.** The proof says that the barycentres of the slices theta_n = const form an arc of a
   circle. They are the points (b cos theta_n, sin theta_n) with |b| < 1, an arc of an ellipse. Since (x,y) -> (xb, y) is linear and linear maps preserve
   barycentres, Corollary 5 can be applied to the circular arc (cos theta_n, sin theta_n) with the density proportional to cos^{n-1} theta_n, and the
   conclusion is unchanged. The density ratio on a GSP is bounded in terms of (1+rho_n)^{n-1}, as they need. Lemma 4 and Corollary 5 were checked line by
   line. A few misprints there change only absolute constants or numbers of formulas (for instance, (3.9) needs C theta delta in place of theta delta). All
   arcs that occur are short (less than one radian), which the bound for the Jacobian of (3.11) needs. L does not depend on the arc, the cell or N.
   Second check: `audit/lemma2_second_proof.md` proves a stronger form of Lemma 2 by another method. I wrote it, nobody else has checked it, and the
   verdict does not need it.
4. **(T2) quotation. OK.** Lovett-Meka, arXiv:1203.5747, "Main Partial Coloring Lemma". Thresholds "c_1, ..., c_m >= 0" and starting points in
   [-1,1]^n are in the statement.
5. **(T2) threshold 0. OK.** A row with c_j <= delta is in their set of "nearly hit" constraints from the first step on, so the walk is orthogonal to v_j and
   <x - x_0, v_j> = 0 exactly. The proof counts these rows: the set {c_j <= 10 delta} has at most 1.2 n/16 elements, and E|C^disc| <= 3.2 n/16 < n/4.
6. **(T2) few coordinates. OK.** The proof uses no lower bound on n: E|C^var| >= 0.56 n gives at least n/2 indices with probability >= 0.12 for every
   n >= 1. Their printed bound for the probability of leaving the polytope says nothing for mn = 1, but this probability tends to 0 when the step size
   gamma tends to 0 with delta fixed.
7. **(T2) delta -> 0. OK.** Fix a sequence delta_r -> 0, pass to a subsequence with a constant index set of size >= n/2 and a convergent sequence of
   points. Condition (i) is closed, and |x_i| = 1 on the index set.

### Reduction and Steps 0 to 2

8. **Reduction to (*). OK.** The zonotope sum [-z_j, z_j]/(N beta) has support function (N beta)^{-1} sum |<x,z_j>|, and all its segments have length
   2/(N beta). The exponent is right: 1/(1/2 + 3/(2d)) = 2d/(d+3) = 2(n-1)/(n+2). Rounding N up to a multiple of 2L costs a constant factor.
9. **Step 0. OK.** (a) and (b) are the Lipschitz properties. In (c), equal barycentres give h(x) = 0 when <x,.> has one sign on Q_p. If the sign changes on
   Q_p, then |<x,y_p>| <= c_3 D; no connectedness of the cell is needed.
10. **Step 1. OK.** {f_x} is compact in C(S^d), so finitely many test functions suffice. Convex combinations can be replaced by averages of 2^T clusters, and
    T can be the same for all p.
11. **Step 2. OK.** Keeping s or s' according to chi changes the average by exactly (M 2^t)^{-1} sum chi h. With S = 2^{t-1} the bound is
    C 2^{-t/2} M^{-1/2-3/(2d)}. The sum over t is geometric, and the constant does not depend on T. Also M^{-2} <= M^{-1/2-3/(2d)}, since 1/2 + 3/(2d) <= 5/4.
    At the end there are LM points of weight 1/(LM); for a bad cell this is one point repeated L times, that is, L equal segments.

### Step 3 (Sign Lemma)

12. **Nets and rows. OK.** #N_i <= C 2^{id} M. A row of level i has non-zero entries only at bad cells or where |<x,y_p>| <= (c_3 + 1) D, and each entry is
    at most C 2^{-i} D. Also c_k(x) <= C q, because the density of <x,y> is bounded for d >= 2, and e_k <= m min(K, C M^{-2/d}).
13. **Two-band estimate. OK, also for d = 2.** In orthonormal coordinates of span(y,y') the set lies in {|u| <= w, |v| <= 2w/|y^y'|}. For d >= 3 the density
    c(1-r^2)^{(d-3)/2} is bounded. For d = 2 integration in v gives 2 arcsin min(1, V/(1-u^2)^{1/2}) <= C min(1, V) for |u| <= w <= 1/2. For w > 1/2 the
    claimed bound is trivial.
14. **Second-moment claim. OK.** For fixed j, at most C S (1 + (r/D)^d) of the j' have |y_p ^ y_p'| <= r. The dyadic sum has ratio 2^{d-1} >= 2, so its
    largest term dominates; this is where d >= 2 is used. With r_0 = K^{1/d} both parts equal C m D K^{1-1/d}, which gives int c_k^2 <= C q^2 K^{2-1/d}. In
    the case Km < S one has K^{1/d} < D, and the crude bound is smaller than the claimed one. The exponent 2 - 1/d cannot be improved: a cap of measure K
    has this order.
15. **From measure to nets. OK.** Replacing C_1 by C_1 + 1 on disjoint balls of radius 2^{-i} D/2 gives #{x in N_i : c_k(x) >= tau q} <= C 2^{id} M K^{2-1/d} tau^{-2}.
16. **Thresholds. OK for every non-empty J_k.** The number of rows with threshold 0 is at most (C/C_2) K M sum_i 2^{-i} <= KM/32 <= #J_k/32. The other rows
    contribute at most (C/C_3) K M sum_i 2^{-i} <= #J_k/32. If #J_k < 32, no row has threshold 0. The constants are chosen in the order C_1, constant of the
    Claim, C_2, C_3, so there is no circle.
17. **Cost of a stage. OK.** A row with threshold 0 has inner product exactly 0 with the change in this stage. For the other rows c_k(x) <= min(C, tau_i) q,
    and min(C, tau)^{1/2} <= C tau^{1/(d+1)} because 1/(d+1) <= 1/2. Then tau_i^{1/(d+1)} = C K^a 2^{i/2} with a = (d-1)/(2d(d+1)) > 0, and the sum over i
    converges like sum i^{1/2} 2^{-i/2}.
18. **Sum over the stages, good cells. OK.** K^a (1 + log(1/K))^{1/2} <= C K^{a/2}, and K_k <= 2^{-k}.
19. **Bad cells. OK.** At most C(1 + log M) stages have K_k >= M^{-2/d}. In the later ones the terms decrease geometrically, because K(1 + log(1/K)) is
    increasing on (0,1]. The total is C D m^{1/2} M^{-1/d} (1 + log M)^{3/2} <= C D m^{1/2} M^{-1/(2d)} = C D q^{1/2}. For d = 2 there are O(1) bad cells with
    S variables each, and the bound still holds.
20. **From the finest net to all x. OK.** |x - x_I| <= D/m changes the sum by at most 2D <= 2 D q^{1/2}, since q >= 1.
21. **Small M, small K. OK.** M = 2 is allowed. For #J_k = 1 the lemma still fixes this coordinate. No constant depends on T, S or M.

No step is marked GAP or ERROR.

**Not checked:** the proof of the lower bound (1.2) (Bourgain-Lindenstrauss-Milman, quoted in the 1993 paper), which is needed only for the word "optimal";
and Matousek's proof for n >= 5. The proof audited here covers all n >= 3 and does not use either of them.

## 4. The Remark (general zonoids in R^3), separate check

Notation of the constructor: Z = sum_{i<=6} a_i [-y_i, y_i]; A = sum of the N segments [-l z_j, l z_j]; E = sup |h_Z - h_A| on S^2; m_i = number of z_j near
+-y_i; nu_Z, nu_A the generating measures.

1. **Cosine transform. OK.** On smooth even functions on S^2 it acts on spherical harmonics of even degree by non-zero multipliers of polynomial decay, so it
   is a bijection. By Fubini, |int g d(nu_Z - nu_A)| <= C_g E for each fixed smooth even g.
2. **Consequences. OK.** With g = 1: l N is bounded above and below once E is small. If E < c/N, no z_j lies away from the points +-y_i. Bumps at +-y_i give
   |a_i - l m_i| <= C E, and since l m_6 is bounded below, |a_i/a_6 - m_i/m_6| <= C E for i <= 5.
3. **Diophantine input. OK.** Badly approximable vectors in R^5 exist (for example from a basis of a real number field of degree 6), and adding integers makes
   the entries positive. They give C m_6 E >= c m_6^{-1/5}, so E >= c N^{-6/5}. If E >= c/N, this holds as well.
4. **Conclusion. OK.** 6/5 < 5/4, so for this one fixed Z equal lengths never reach N^{-5/4}. Segments that are not centred are covered by averaging over x
   and -x. Six segments are the smallest number for which this argument works: five would give the exponent 5/4 itself. For n = 4 the optimal rate is N^{-1}
   and the argument decides nothing, as the constructor says. There is no conflict with Matousek's theorem: for d >= 4 the rate N^{-1/2-3/(2d)} is slower
   than N^{-1}.

## 5. Computations rerun

The proof has no computer part. The following are sanity checks for n = 3 (and one for n = 4) in `audit/`; the verdict does not rest on them.

`second_moment.py`: ratio int c^2 / (q^2 K^{2-1/d}) for caps, double caps, bands, pieces of bands and random sets, K from 1 down to 1/M. It stays <= 1.07 for
d = 2 (M up to 16384, real cells) and <= 1.63 for d = 3 (M up to 32768, random points). For caps it stays between 0.56 and 1.07 (d = 2) over all K, in line
with a sharp exponent.

`lemma2_check.py`: is the uniform measure of a cell a convex combination of clusters of 8 points with the exact barycentre? A linear program over random
clusters gives the best error on 328 test functions, in units of the cell size:

| random clusters | cell at the equator | middle latitude | last ring before the polar cap |
|---|---|---|---|
| 200 | 5.4e-4 | 4.2e-4 | 4.4e-4 |
| 600 | 3.5e-5 | 3.6e-5 | 6.2e-5 |
| 1500 | below 2e-9 | below 2e-9 | below 2e-9 |
| 2500 | below 2e-9 | below 2e-9 | below 2e-9 |

From 1500 clusters on the error is zero up to the tolerance of the solver, as Lemma 2 predicts.

`sign_search.py`: signs for the functions h_p of real cells with exact clusters, found by local search; the few polar cells are left out. Mean over two
samples of sup_x |sum chi h| / (D q^{1/2}) on a fine grid:

| M | S = 1, search | S = 1, random signs | S = 4, search | S = 4, random signs |
|---|---|---|---|---|
| 64 | 0.50 | 0.70 | 0.42 | 0.73 |
| 128 | 0.52 | 0.77 | 0.39 | 0.78 |
| 256 | 0.55 | 0.85 | 0.49 | 0.84 |
| 512 | 0.56 | 0.92 | not run | not run |
| 1024 | 0.55 | 0.96 | not run | not run |
| 2048 | 0.64 | 0.99 | not run | not run |

The columns for random signs, divided by (log M)^{1/2}, stay between 0.34 and 0.37. A version of the stages of Step 3 with linear programs
(`sign_lemma.py`, M <= 512) was not better than random signs, because its solutions use up the full thresholds. This says nothing against the proof, whose
constants are large.

`points_check.py`: complete equal-weight point sets with N = 8M points, one cluster per cell chosen from 12 random candidates, polar cells included. For
M = 64, 128, 256, 512, 1024 the error times M^{5/4} is 0.71, 0.93, 0.74, 0.77, 0.66 (a random choice gives 2.2, 2.7, 2.2, 1.2, 1.3). In terms of N, the error
times N^{5/4} is between 8.9 and 12.5.

`remark_check.py`: for alpha = (2^{1/6}, ..., 2^{5/6}) one finds q^{1/5} max ||q alpha_i|| >= 0.39 for all q <= 2*10^7.

The values of M used here are too small to distinguish a bounded quantity from one that grows like the square root of a logarithm. The computations only show
that nothing goes wrong at small M.

## 6. Literature check

- Read at the place: Bourgain-Lindenstrauss 1993; Matousek 1996; Siegel 2307.15285; Lovett-Meka 1203.5747; Wagner, Discrete Comput. Geom. 9 (1993), 111-129
  (Theorem C: equal lengths for 3 <= n <= 6 with the logarithm).
- Searches on 22 December 2026: works citing these papers and Bourgain-Lindenstrauss 1988, Bourgain-Lindenstrauss-Milman 1989 and Betke-McMullen (OpenAlex,
  233 works since 2015); 24 arXiv queries; the local arXiv metadata for November and December 2026 (30,675 records); title searches in Crossref, DataCite,
  Zenodo and OpenAlex; five web searches.
- **No published or posted source with the theorem for n = 3 or n = 4 was found**, apart from the AIRR record named in the last line of this section, and none
  with the Remark. The latest source that calls the case open is Siegel.
- Closest recent work, all unrefereed preprints. Y. Li, 2607.11747: optimal order for |t|^p, but with unequal weights. F. Dai, E. Kosov, 2612.13781, main
  theorem (p_0 = 1): equal weights, but for fixed dimension the number of points is of order e^{-2} log^3(2/e), which is worse than the optimal order here.
  V. Reis, T. Rothvoss, 2606.28147 (abstract read): weighted sparsification with O(n/e^2) terms.
- AIRR record of 17 December 2026 with the same claim: not evaluated.

## 7. Verdict

- **Main theorem: VALID.** Required fixes: none.
- **Remark on general zonoids in R^3: VALID.** Required fixes: none.

Three most serious points tested:
1. *Second-moment claim* (items 13 to 16), in particular d = 2, where the projected density is unbounded, and very small remaining sets. A remaining set of
   relative size K can fill the neighbourhood of x^perp only for about K^{2-1/d} M directions x of the net, far fewer than K M when K is small. This is the
   point where the logarithm disappears, and it holds.
2. *Partial colouring with threshold 0, delta -> 0 and few variables* (items 5 to 7). The printed proof of Lovett and Meka covers it.
3. *Equal weights with exact barycentres, and the cells where this fails* (items 3, 9, 19). The slip in the printed proof of Lemma 2 is harmless, and the bad
   cells cost only a term with M^{-1/d}(1 + log M)^{3/2}, which is absorbed.

Sentence for the sheet:

> Solved: for every n >= 3 the ball B_n is within Hausdorff distance e of a sum of at most c(n) e^{-2(n-1)/(n+2)} segments of equal length, so no logarithm is
> needed for equal lengths (n >= 5: Matousek 1996; n = 3, 4: proof found by AI workers of this project and checked by an independent AI auditor, not
> refereed). For general zonoids in R^3 the same statement is false (same source, also not refereed).

The note on priority in the header of CONSTRUCTOR.md (AIRR record of 17 December 2026 with the same claim, not evaluated) should stand next to it.

## 8. Optional wording points (not required for correctness)

- Say that the slices in the proof of Lemma 2 of Bourgain-Lindenstrauss have barycentres on an ellipse, and that this does not matter (item 3).
- Say that zero-threshold rows exist only when #J_k >= 32 (item 16), and that T2 is used for the existence of the point, for each delta.
- In the Remark, name the trivial case E >= c/N and say why the a_i can be positive.
- n = 2 is trivial (regular 2N-gon). The theorem gives N of the form L(n) M with M even; it does not claim every N.
- If somebody checks `audit/lemma2_second_proof.md`, the GSPs and the term with the bad cells can be dropped from the paper: that page gives clusters with the
  exact barycentre in every cell of measure 1/M and diameter <= c_3 D, for M large (small M go into the constant).
