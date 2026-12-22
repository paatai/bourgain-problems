# LOG — P003, basis-rnp (constructor), 22 December 2026 (all times UTC)

07:09 Start. Read EXTENSION.md, ATTACK_PROTOCOL.md, the P003 sheet, ATTEMPTS.md, the L15 literature entry on P003
(verdict there: NO CHANGE, open; extra partial results: PCP for l_1-free spaces (Lopez-Mena citing "[7, Thm IV.6]"),
CPCP for l_1-free spaces (Soler Arias, thesis 2012)), and the triage note of scout-analysis (mentions Girardi-Johnson
1995 and Wessel: reduction to CPCP spaces failing the RNP; "no idea").

07:12-08:28 Openness check, part 1. Read in full (web text extracts): Bourgain 1980 (Studia 67, 135-148; Problem 1 on
p. 136; the FDD theorem is Theorems 1/2; proof splits in case I (X fails (*) = CPCP) and case II); Lopez-Mena 1997
(Cor. 4: X has PCP if every subspace with a Schauder basis {v_n} has the PCP for the topology of the coefficient
functionals; cites Ghoussoub-Maurey, JFA 78 (1988), Thm IV.6 for l_1-free spaces); Girardi-Johnson, Canad. Math. Bull.
38 (1995) 207-214 = arXiv:math/9302204; Rosenthal, Adv. Math. 70 (1988) (nondentable sets with small combinations of
slices).
Facts to use:
 (F1) Girardi-Johnson p. 5-6: if X contains l_infty^n uniformly, W finite-dimensional, Z finite-codimensional, then
      there is a finite-dimensional Y in Z with W+Y having a basis with constant < 10. Consequence for the PCP: for X
      failing cotype the PCP question has answer YES (only spaces of finite cotype matter for the PCP).
      CORRECTED 09:18 (coordinator): an earlier version of this item claimed the same for the RNP. That is NOT proved:
      G-J write (pp. 213-214) that the technique "seems not to work" for spaces failing the RNP but having the CPCP.
      For the RNP, (F1) may be used only when X fails the CPCP.
 (F2) Wessel (quoted by G-J): a space failing the CCP has a subspace with a basis failing the RNP. So for the RNP only
      spaces with the CCP matter.
 (F3) G-J in 1995: "It is open whether a space has the RNP (respectively, CCP) if every subspace with a basis has...".
 (F4) Ghoussoub-Maurey IV.6 (quoted by Lopez-Mena): PCP is determined by subspaces with a basis in l_1-free spaces.

09:04 NOTE.md written (sub-case A: spaces failing the CPCP; sub-case B: possible counterexample).
Working notes on A (not yet a proof):
 - Averages over many independent copies: good basis from concentration of measure (McDiarmid), nullness from Bessel when
   the sets D^(s) have bounded cardinality. OK.
 - Uniform size of the steps is NOT needed: a diagonal argument on K (complete) shows that it is enough to have, at every
   point x of a closed set K, null movements of some size lambda(x) > 0 with good basis constants. (Potential function
   beta_omega(x) = least total null-error with which displacement omega can be forced; choose omega_j << beta of the
   previous stage; limit point gives a contradiction.)
 - Two-sided case (x +- e_s in K, ||e_s|| >= kappa): quantitative Rosenthal l_1 theorem gives lambda(x) > 0. OK.
 - One-sided case (every convex combination of far differences with small barycentre is small on every subset): open
   sub-case when the finite sets needed for nullness have unbounded cardinality and the averages of m samples stay large
   for m up to m_s -> infinity ("plateau"). Here the l_1-sum of finite-dimensional spaces F_s with DIFFERENT, rapidly
   increasing dimensions is a natural enemy: this suggests a counterexample (sub-case B) even among simple spaces:
   X_max = completion of the direct sum of F_t (t in a tree) whose unit ball is conv{+-x_t, B(F_t)}, x_t = branch sums.

09:50 Two findings (details to be written up).
 (A) REPAIR of the RNP case for spaces failing cotype. In Bourgain's case II (X has the CPCP, fails the RNP) the difference space
     D_{p+1} = span{y_{w,i} - x_w} is known only one step after the spaces that must be killed by the norming functionals; this is
     why the Girardi-Johnson enlargement "seems not to work". Repair: choose the enlargement Y BEFORE D_{p+1} is known.
     Bourgain's Lemma 17 gives a finite set of functionals norming span(E, y_1..y_n) uniformly for ALL y_k in co V(T_k), and
     dim D_{p+1} <= N is known in advance; the spaces of dimension <= N form a compact set, so one finite direct sum
     Y = (C_1 + ... + C_m)_infty of Pelczynski complements serves all of them; the unused complements C_i get their partners
     W_i' in the next block. So: X fails cotype and the RNP ==> X has a subspace with a basis failing the RNP. TO WRITE.
 (B) The finite-dimensional lemma that would settle sub-case A is FALSE. Q1: "every sufficiently null set D of vectors of norm
     >= delta contains in its convex hull a (k,eps)-null set H of vectors of norm >= c(delta) with basis constant <= C(delta)".
     Counterexample: L_1(S^{n-1}) with the norm max(|int theta dnu|_2, c_1 ||nu||_1), D = {probability measures nu,
     |int theta dnu| >= 1/2}. Null sets of size c need >= exp(c^2 n/8)/C elements (caps), and pigeonhole in R^n gives a relation
     with coefficients in {-1,0,1}, support O(c^-2 log 1/c_1): basis constant >= c^3/(C c_1 log 1/c_1).
     But the whole space here has a good basis (coordinate filtration), so D sits in a larger space with a good basis.
     Next: replace l_2^n by a finite-dimensional space without good bases (Gluskin/Szarek) and glue along a tree:
     candidate COUNTEREXAMPLE for RNP and PCP.

09:54 CONSTRUCTOR.md: first complete version of Theorem A (spaces without finite cotype: PCP [Girardi-Johnson] and RNP [new order of choices]).

10:04 PLAN FOR A COUNTEREXAMPLE TO THE PCP VERSION (idea, not yet a proof).
  Tree T with infinite branching: node t has children (n,i), n in N_t (infinite set, different for different t), i <= n.
  F_{t,n} = R^n with norm max(||a||_2, K_t sup_{S in S_n} |<a,y_S>|, c_t ||a||_1), y_S = m^{-1/2} sum_{i in S} theta_S(i) e_i, S_n = m_t-uniform
  hypergraph on [n] (random, high girth), theta_S balanced signs, K_t -> infinity, c_t -> 0 with |t|.
  X = l_1-type gluing: unit ball = conv{+-x_t, B(F_{t,n})}, x_{t^(n,i)} = x_t + e_i^{(t,n)}.
  X fails the PCP (even the CPCP): {e_i^{(t,n)}}_i, n -> infinity, is null.
  E in X with a basis (P_i): c_t||.||_1 forces null movements in E to use a positive proportion of [n]; hence they hit edges S with any prescribed
  finite colouring. (i) if the diagonal entries e_l^*(P_i h_l) are not concentrated, an edge S with half of its points in each colour
  gives ||P_i|| >= c K_t. (ii) if they are concentrated, some i has diagonal ~1/2, and P_i^2 = P_i forces a second copy (u_l) of the
  structure of S_n elsewhere in X; excluded by colouring (smaller n') and by high girth (larger n').
  Constraints learnt: X must have finite cotype (Theorem A), and averages over many nodes must not symmetrize (so different n at different t).
  For the RNP this example does NOT work (bounded generic subsets of [n] give good bases with error eta >> c_t).

10:18 COUNTEREXAMPLE PLAN ABANDONED; it led to a POSITIVE device ("telescoping l_1-noise"), which seems to settle sub-case A.
  Device. Let u^{(tau)}_l (l in I finite, tau = 1..q) be bounded vectors such that the spaces U_tau = span{u^{(tau)}_l : l} form an FDD (const <= 2), and let
  zeta^{(tau)}_l (l in I, tau <= q) be 2-equivalent to the l_1^{|I|q} basis, chosen AFTER the u's in the kernel of functionals norming the span of all u's
  (possible if X contains l_1^n uniformly). Put zeta^{(0)} = 0,
       g_{l,tau} = (1/q)( u^{(tau)}_l + zeta^{(tau)}_l - zeta^{(tau-1)}_l ),   ordered by (tau, l).
  Then (g_{l,tau}) is basic with an ABSOLUTE constant, whatever the u's are, and
       h_l = sum_tau g_{l,tau} = (1/q) sum_tau u^{(tau)}_l + (1/q) zeta^{(q)}_l.
  Reason: ||sum b g|| >= (c/q) sum_l sum_tau |b_{l,tau} - b_{l,tau+1}| >= (c/q) sum_l max_tau |b_{l,tau}|, and a partial sum differs from a partial sum of
  the FDD by terms of size <= (C/q) sum_l max_tau |b_{l,tau}|.
  So: if averages of far-out null movements stay large (l_1^+ case) and are again movements (K convex), one gets null movements inside a space with
  a good basis, with error 1/q. If averages do not stay large, one element from each far-out set gives a null basic sequence.
  ==> CLAIM TO WRITE: X fails the CPCP ==> X has a subspace with a basis failing the PCP (so the RNP). Then P003 (RNP) is reduced to spaces with the CPCP.

10:25 THEOREM B (proof found, to be written and checked): X fails the CPCP ==> some subspace with a basis fails the PCP.
  Local step at x in K (K closed convex bounded, all weak neighbourhoods of diameter > 2 delta). For theta > 0:
   Case 1(theta): for all q, eps, E there are q successive (FDD) finite eps-null sets U_1..U_q in (K-x) n E such that the q-averages of norm >= theta
     are still eps-null. Then the telescoping device gives (eps+1/q)-null families of norm >= theta/2 in a space with basis constant <= 30.
   Case 2(theta) (negation, with q_0, eps_0): choose U_1..U_R successive and much more null, pick v_tau in U_tau killed by all the finitely many functionals
     which witness the failure for all q_0-subsets; then every q_0-average of the v_tau has norm < theta, so {v_tau} is theta-null, norm >= delta/2, basic.
   So lambda(x) > 0 at every x in K.
  Global step: no uniform tree ==> diagonal argument in the complete set K gives x_infty with lambda(x_infty) = 0. Contradiction.
  Hence P003 (RNP version): only spaces with the CPCP (and of finite cotype) remain.
 Remarks for later: for non-convex K (PCP with CPCP) averages are not available; for the RNP at points of continuity x of C, averages of independent
 far moves tend to 0, so only finite-dimensional "common parts" V_* = span{e_i - x} in X** are the obstruction there.
10:33 THEOREM B WRITTEN in CONSTRUCTOR.md, Section 5 (Lemmas 5-9), each step rechecked once while writing. Next: polish Theorem A, then the open cases (CPCP + finite cotype).
