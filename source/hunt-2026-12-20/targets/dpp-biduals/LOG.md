# LOG, target P035 (DPP of the biduals of A(B_d), A(D^d), C^(k)(T^d))

All times UTC, 22 December 2026. Time box: stop at 19:00 at the latest. Step 1 (openness): at most 60 minutes.

## 06:48 start
- Read EXTENSION.md, ATTACK_PROTOCOL.md, the sheet problems/p035-*/problem.tex, lit/L15.md entry P035.

## 06:50-07:20 openness check, first round
- Bourgain's paper read in full (local text lit/refs/L15/bourgain_sm77/sm77_websearch_text.txt). Prop. 2 needs: for each
  multiplier phi in C(G) and eps, dist(phi x_n**, X**) < eps along a weakly null sequence. In an ultrapower the
  multipliers phi = (phi_i) are not equicontinuous and this fails.
- Reduction noted (standard, to be written with proof): A(B_d)** = H^inf(B_d) (+) C(K)-type space, C^(k)(T^d)** =
  W^{k,inf}(T^d) (+) C(K)-type space. So the question for d >= 2 is: DPP of H^inf(B_d), of W^{k,inf}(T^d) (k=1: Lip(T^d)).
- Saccone, Studia 114 (1995) (text read via publisher page): Theorem 4 gives DPP of A and A*, property (V) of A, w.s.c. of A* for
  strongly tight A; nothing on A**. In "Tight uniform algebras" (MSRI 33, 1998) he writes that it is not known whether
  H^inf(B_n), n > 1, has the DPP or the Pelczynski property (exact quote to be copied below).
- F. Mason, arXiv:2609.28842 (Sept 2026, preprint): F(R^d) has the DPP (also follows from Bourgain's theorem on C^(1)(T^d)*).
  Says nothing about Lip_0(R^d) = F(R^d)*.
- S. Hamad, Hexagon 2612.02454 (15 Dec 2026; AI-generated, "none of this contribution has been checked and understood by any
  human"): Lip_0(R^n), n >= 2, is not a Grothendieck space (operator from Lip_0(Z^2) onto c_0). Five pages, read; to be checked
  by me since it bears on the structure of W^{1,inf} = Lip.
- S. Hamad, Hexagon 2612.05193 (21 Dec 2026; AI-generated): DPP for F(X), X Banach. Nothing on Lip_0(R^d).
- Exact quote, Saccone, "Tight uniform algebras", MSRI Publ. 33 (1998), p. 146: "It is not currently known whether H^\infty(B_n) has the
  Dunford-Pettis property or the Pelczynski property when n > 1." (refs/saccone_msri33_text.txt). No later paper found that settles it.
- Second search round (08:10): nothing on DPP of H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d) or of the biduals. The search engine's own
  "synthesis" (Lip_0(R^2) fails DPP / H^inf(B_n) has DPP) has no source behind it and is ignored.
- Read again S. Hamad 2612.02454 completely (proof is short and I found no error): Lip_0(Z^2) maps onto c_0, hence C^(1)(T^2)** is not a
  Grothendieck space and does not have property (V). CONSEQUENCE: the uniform (ultrapower) version of Bourgain's Theorem 1 is false for
  C^(1)(T^2), so DPP of C^(1)(T^2)** cannot be proved by proving that uniform version.

## 08:15 attack, notes on a martingale model (heuristics, not proofs)
- Model Y: bounded martingales F = sum a_n(eps_<n, delta_<n) eps_n on {+-1}^{2N} (non-anticipating). Uniform statement wanted: for F in the
  unit ball of Y(l_2^N) find F^g in Y, |F^g| <= lambda, with F^g close to <g,F> in L^2(dg) on every path (g Gaussian). This is a game.
- In the model there is a pathwise identity: - sum <F_{k-1}, dF_k> = (sum |dF_k|^2 - |F_n|^2 + |F_0|^2)/2. It lets one correct drift errors at
  the speed of the quadratic variation. This suggests that no uniformly complemented l_2^n exists in the model, i.e. a POSITIVE answer.
- For gradients (range R^2) the same trick gives only the symmetric part; the Levy area is not controlled. Under a fixed measure rho the
  heuristic count (clock <= 2 + 4 edges) still favours a positive answer.

## 09:15-09:45 reduction (soft part), to be written with proof if used
- "Purely singular" reduction. X subset of C(K;R^m), y_n* bounded in X*, weakly convergent. Taking a measure m with maximal captured part one can
  split y_n* = q(u_n) + q(v_n), u_n uniformly integrable w.r.t. m, and v_n "purely singular": dist(q(v_n), q{|W| <= C m'}) -> kappa for
  every finite m' and every C. If kappa = 0 the DPP pairing goes to 0. If kappa > 0 (normalise kappa = 1) then for every m' there are
  h_n in Ball(X), int |h_n| dm' -> 0, <h_n, y_n*> -> 1; after passing to subsequences sum_{i != j} int |h_i| d|v_j| <= delta.
  To contradict weak convergence one needs ONE bounded F in X** with <F, y_n*> not -> 0 ("truncate sum h_i").
- For X = W^{1,inf} (and in the same way for H^inf(B_d)) this can be done if each y_n* lives at one scale s_n: both for increasing and for
  decreasing scales smooth cut-offs give a c_0-sequence. OPEN POINT: functionals y_n* spread over infinitely many scales with the same range.
- A truncation property for ALL weights rho (K-closedness of (X, L^inf) in weighted L^1) would imply the DPP of the bidual, but it would also
  give Grothendieck-type theorems (open for A(D^2) since 1984/1995, and it is close to the open cotype question for planar earthmover spaces).
  A C-shaped curve shows that A_1-type majorants of rho are not enough for gradients.

## 09:45-10:10 local version of the problem (entered 10:56)
- X = Lip_0(Z^2) contains (sum Lip(G_k))_inf (G_k = grid of mesh 2^-k) complemented and is complemented in it. So DPP of W^{1,inf} is a uniform statement on
  the finite-dimensional spaces Lip(G_k), plus the "infinite" part of weak convergence.
- Necessary for DPP ("super-DPP"): no J-tuples (f_i), (y_i) in Lip(G_k), Lip(G_k)^* with uniformly small convex combinations on both sides and
  <f_i, y_i> = 1, J -> infinity. In particular C^1(T^2) would have no uniformly complemented l_2^n. I found no source for this last statement. It would follow from
  Grothendieck's theorem for C^1(T^2); I do not know whether that is known. For A(D^2) the Grothendieck theorem is open: Kislyakov, Algebra i Analiz 7 (1995), p. 64 (read).
- Fact (Hahn-Banach, integral operators): for y_1..y_J in X^*, sup { min <x_i,y_i> : sum |x_i| <= 1 } = min over convex lambda of
  inf { |mu| : lambda_i y_i = q(phi_i mu), |phi_i| <= 1 }. When this is >= c, a subset of size c'J is equivalent to the l_1 basis (Rosenthal/paving).

## 11:00-11:40 uniform algebras: a gluing lemma for weights; and a counterexample to (K) in a martingale model
- Lemma (sectorial harmonic mean). A uniform algebra on K, rho_1..rho_N measures, g >= 0. If h_j in A, Re h_j >= g, then h = (sum h_j^{-1/2})^{-1} is in A,
  Re h >= c g^{1/2}/N, |h| <= sqrt2 min_j |h_j|^{1/2}. So "h small on rho_j with Re h >= g" for each j separately gives one h good for sum rho_j.
  Consequence: F = u e^{-h}, g = log^+|u|, gives criterion (K) for a sum of measures when it holds multiplicatively for each one.
- Dual description: inf { int |h| d rho : h in A, Re h >= g } = sup { int g d nu : nu >= 0, nu in phi rho + A^perp, |phi| <= 1 } =: sup over N(rho).
  If N(rho) is relatively weakly compact in M(K) for every rho (disc algebra, finitely connected planar domains) this gives DPP for all biduals.
  For the ball and the polydisc N(sigma) contains all representing measures of 0 (all slices), so it is NOT weakly compact. This is the obstacle for this route.
- Martingale model Y (scalar, increments a_n(past) eps_n): (K) is false for some rho (Brownian path in [-N,N], pushed back to 0 when it reaches +-N, killed at a
  small rate while |u| <= 1): a bounded F has bounded quadratic variation between two resets, u has not. One must enlarge rho (put mass at |u| = N).

## 11:40-12:30 scalar martingale model Y: complemented in Lip(R^2), and a sketch that Y-type spaces DO have the DPP
- Y_K = { F = sum_{k<=K} a_k(e_{<k}, d_{<k}) e_k } with sup norm on {+-1}^{2K}. With lacunary scales n_1 << m_1 << n_2 << ... put e_k = r_{n_k}(x), d_k = k-th digit
  of y in a Cantor set C. E f = E[f_x | e,d] maps Lip([0,1] x C) into Y (up to tiny errors, integrate by parts in x: the d_k- and e_k d_k-coefficients of f_x are
  O(2^-m_k / 2^-n_k)), and J F = int F dx is Lipschitz on [0,1] x C. So (sum Y_K)_inf is complemented in Lip(R^2), hence in C^1(T^2)^**.
  So a failure of DPP for (sum Y_K)_inf would disprove P035 for C^1. But the sketch below says that it has the DPP.
- Sketch for Y (all errors come from quadratic variation; ballistic motion is harmless because the range is scalar):
  (1) f_j weakly null => sum c_j f_j^2 <= eps0 uniformly for some convex combinations J' of far indices, so 2 sum c_j int f_j df_j = -Q^{J'} + O(eps0):
      the averaged clock Q^{J'} of a far block is (nearly) an element of Y. It is "free drift": it can be used to reset F to any adapted target.
  (2) window lemma: if i is chosen at random (weights c) then, for any fixed measure v, except with v-probability 2 delta + max c / alpha, a delta-part of the neighbours
      of i (just before or just after i) is still active after the last activity of f_i. Proof: among the bad i in one window look at the one with the smallest s_i (corrected 12:34; the largest is right only when one uses FIRST-activity times).
  (3) F = H(sum f_i) + error, error reset by neighbours after the last activity of f_i, i != l; the own clock of f_l is corrected by c int f_l df_l with |c| <= eps.
  Result: |F| <= A(eps), F ~ f_l on v_l for all l, so no convex combination of the y_l is small. This contradicts weak convergence to 0.
- To transfer: gradients (range R^2, real multipliers) and H^inf(B_d) (range C, complex multipliers) have first order errors (Levy area).

## 11:40-12:20 what is needed to transfer the martingale argument to Lip(R^d) or H^inf(B_d)
- Lip: a "reset" of F at scale r near x costs nothing when v_l has gaps at that scale. If far f_j have slope a at scale r near x and slope 0 on supp v_l at finer
  scales, then supp v_l has gaps of proportion >= |a| in direction a. So far activity gives free resets, but only in the direction of a.
- Exact identity (heat flow u_s = P_s f): sum_w d_w g_w = |grad f|^2 - 2 int (Lap u_s)^2 ds, g_w = -2 int (d_w u_s) Lap u_s ds. In a fixed direction e (1-D heat flow along e):
  d_e g = (d_e f)^2 - 2 int (d_e^2 u_s)^2 ds. The other components of grad g are of Levy area type (unbounded).
- With multiplier parallel to the error vector E the Levy term is orthogonal to E, so |E| does not grow at first order. But the smoothing error of the multiplier,
  (E^T D^2u E)(Lap u), has the same order as the gain and no sign. This is the main technical obstacle for Lip.
- Sparsity: Mazur for |grad f_j|^2 gives sum c_j a_j(x,t)^2 <= C eps0 for the local activity at every point and scale, so for a random finite set J different labels are
  active at widely separated scales (lacunary interaction). Only the self-interaction of one label at adjacent scales remains.

## 12:33 Lip(R^d): reduction to "directions of curves" (new, soft; WRONG in the ultraproduct setting, see 12:59)
- Free directions. For a positive finitely additive rho on R^d call w in L^inf(rho;R^d) free if w is an L^1(rho)-limit of gradients of functions g with
  |grad g| <= C and g small at the relevant scale (module over multipliers). On free directions the quotient norm is an L^1 norm:
  y = q(phi rho) determines the free part of phi in L^1(rho). So the free parts of weakly null y_l are weakly null in L^1(rho), hence uniformly
  integrable, and they do not contribute to lim <f_l, y_l>. WLOG phi_l has values in the complementary field V (Alberti-Marchese bundle in the classical case).
- Intermediate slopes of a weakly null f_j at rho-points where the final slope is 0 are free (f_j minus its mean at variable scale). So the far f_j do not
  move in V directions.
- V part: if a convex combination of y_l is small, sum lambda_l phi_l rho_l - mu is a divergence free vector measure, i.e. a superposition of closed curves
  (Smirnov). Along the curves the measure is arc length, so the 1-D weak type maximal inequality is available. No contradiction found yet from this alone.
- "First come first served" rule: at the last scale where f_l is flat near x in D_l all other f_i (i in a random sparse finite set J) are flat too. So f_l can be
  followed from that scale on by ONE leader function, with |grad F| <= 2 on each transition. Problem: infinitely many earlier transitions at the same point.

## 12:34 corrections to this log
- Clock: the heading times above run ahead of the real clock in places. The entries were written at (date -u) 09:28 (reduction), 10:56 (local version),
  11:06 and 11:36 (uniform algebras, model Y), 12:14 (transfer), 12:33 (directions of curves).
- Window lemma: see the correction in the text (smallest s_i for LAST-activity times).

## 12:34 openness, second round
- Read in bidisc-cotype/refs: esi710 (Gamelin-Kislyakov, preprint version of the Handbook chapter "Uniform algebras as Banach spaces"), section 5.
  Theorem 5.4 (Bourgain): if S_g^{**} is completely continuous for all g in C(K), then A and A^* have the DPP. Theorem 5.5: three sufficient conditions,
  conclusion again "A and A^* have the DPP". NOTHING on the DPP of A^{**}; the text records A(D)^{**} = H^inf(D) (+) L^inf(B_s) for strictly pseudoconvex D
  (section 4). The Bourgain-algebra route cannot give the bidual even in the disc: the Bourgain algebra of H^inf is H^inf + C, not L^inf.
- esi711 (Kislyakov, preprint version of the Handbook chapter "Banach spaces and classical harmonic analysis"): no occurrence of "Pettis" or of biduals.
- Bourgain, Asterisque 131 (bidisc algebra), section on A(D^3)^*: complemented l^1-sums of copies of A(D^2)^*; nothing on DPP of biduals.
- Li-Russo, J. London Math. Soc. (2) 50 (1994) 392-403 (full text fetched from Russo's page, refs/li_russo_1994_text.txt; abstract, intro, Prop. 2.1,
  Thm 2.3, Thm 5.2 looked at): conclusions are always "A(Omega) and A(Omega)^* have the DPP". H^inf appears only as "Bourgain proved that H^inf of the unit
  disk has the DPP". Nothing on biduals or on H^inf in several variables.
- Two web searches (DPP + H^inf + ball/polydisc; DPP + Lip_0(R^n)/W^{1,inf}/bidual of C^1): no source with a positive or negative answer for a bidual with
  d >= 2. Saccone's 1998 sentence ("not currently known whether H^inf(B_n) has the DPP ... n > 1") is the latest explicit statement found.
- NOT reached: Cima-Timoney 1987 (Michigan Math. J. 34), Cole-Gamelin 1982 in the original, the printed Handbook volumes. Their content is known to me only
  through Saccone, Li-Russo and the ESI preprint; none of these attributes a bidual result to them.
- Conclusion of Step 1: P035 is open for all three families as far as the sources reached go. No LITERATURE verdict.

## 12:59 correction to "directions of curves"
- The reduction "WLOG phi_l has values in V, and the far f_j do not move in V-directions" is NOT justified in the ultraproduct setting. A free field w = a_i(x,t(x))
  (slope of f_i at scale t(x), final slope 0) is a module element only over multipliers that are smooth at scale t(x), not over all of L^inf(rho).
  In the classical (one fixed measure on R^d, scales -> 0) setting the reduction is right; for infinitely many nonstandard scales it is not.
- What survives: for fixed i and a scale function t, the averages over scale t of (a_i(x,t).phi_l) rho_l tend to 0 weakly in L^1 as l -> infinity.

## 13:15 vector-valued lacunary model Y_nu (heuristics, not proofs)
- Model: F = sum_k m_k(w_<k) s_k nu_k(w_<k), values in R^d, nu_k = predictable unit vectors chosen by the "adversary", m_k scalar multipliers. (Lacunary laminates in Lip(R^d).)
  Annihilator: martingales W with increments orthogonal to nu_k. For d = 1 this is the scalar model Y.
- New feature for d >= 2: holonomy. In the form F = c f + b one has db = -f dc, so a change of multiplier while f is on one side and a change back on the other
  side leaves an error. "Thin triangles" (up along (kappa,1), down along (0,-1)) give an error kappa per loop which NO strategy with bounded F avoids.
- One may fix the measure rho first (minimax), so conditional laws are known to the player. Activity of a far label in direction e = (quadratic variation of the
  rho-martingale part) + (variation of the rho-drift part) of e.f_j. Both kinds can be used for resets in direction e.
- Simplified argument (replaces the window lemma): N_t(e) = average remaining e-activity of the far labels. When N_t(e) is small, typical labels are flat in direction e
  from then on. Before that time all e-errors can be reset. So for d = 2 there are two critical times (first direction dies, second direction dies).
  Between them only the special label l can move in the dead direction; rule "protect labels with OLD debts" keeps its error <= 1/8.
  Heuristic conclusion: the lacunary vector model has the DPP as well.
- Non-lacunary scales ("memoryless" activity at every scale, rho-averages of slopes zero): multipliers must lag behind, resets are only mean-zero random walks.
  Random walk in R^2 is recurrent, in R^d (d >= 3) it is not. Candidate for a NEGATIVE answer for C^1(T^d), d >= 3; to be examined.

## 13:25 Lip(R^d): Lipschitz truncation + random subsets (this part looks rigorous, to be written out)
- For u: R^d -> R and x put L_x(u) = sup_y |u(x)-u(y)|/|x-y| (a seminorm in u for fixed x). On {L_x(u) <= lambda} u is lambda-Lipschitz, so McShane gives F with
  Lip(F) <= lambda, F = u there. With u_J = sum_{i in J} f_i, y_l = phi_l rho_l, <f_l,y_l> = delta, small cross terms, and ||(1/n) sum_J y_l|| <= eps_n:
      (*)  P_{l in J, x ~ rho_l}( L_x(u_J) > lambda ) >= delta/(2(lambda+1))   for all lambda <= delta/(4 eps_n).
- For fixed x and i.i.d. random labels, L_x(u_J) is the norm of a sum of independent vectors of norm <= 1 in l_inf. Hoffmann-Jorgensen: once the median is <= t0 the tail is
  exp(-c lambda/t0). This contradicts (*) unless, for a non-negligible set of x, the random sums u_J have UNBOUNDED pointwise Lipschitz constant at x.
  So a counterexample must have, at many points x of supp rho_l, infinitely many scales at which many labels of a random finite set are active simultaneously.
- In that remaining case one has to use the far labels ("resets"). For d = 2 closed currents are rotated gradients of BV functions, so the curves of T_J do not cross.
- Flux picture: v_J(x,r) = normalised flux of T_J through B(x,r) is a martingale-like R^d-valued function of the scale. Where |v_J| >= eta, typical labels satisfy
  a_i.v_J = p_i + O(gap share): they move only in the directions orthogonal to the flux. For d = 2 this is one direction (scalar problem) and the total rotation
  of the flux direction is square-summable. One may start F when |v_J| = eta and stop when |v_J| <= eta^2 (loss A eta^2 << eta).

## 13:38 points found earlier and not yet logged
- "Memoryless activity, d >= 3" as a candidate counterexample is doubtful. Duality: an error E at (x,r) can be reset at cost A unless there is a current T on D in
  B(x,r) with gap share < 1/A and flux in direction E. The flux v_T(x,r) is a bounded martingale-like function of the scale, so it stabilises; isotropic slopes at
  all scales are incompatible with such a T.
- Flux approach for Lip(R^2), details. S_J(x,r) = sum_{i in J, i != l} a_i(x,r).e, e = flux direction. Doob: P(S_J <= -A) <= C/A. Truncation: lower tail ~ c/A.
  Hoffmann-Jorgensen: P(2A) <~ P(A)^2. Together this would be a contradiction. Open points:
  (i) modify u_J transversally to the strands with Lipschitz control at ALL scales (also non-lacunary ones);
  (ii) the flux of T_J depends on J, so independence has to be restored;
  (iii) typical labels must be flat at the starting time;
  (iv) the case where (y_l) has an l_1 spreading model (Schreier type), where ||(1/n) sum_J y_l|| is not small for random J.

## Lip(R^d): start cubes, separation, additive patchwork (entered at the time printed below; not a proof of DPP)
- For x in D_l let r0(x;l) = last (smallest) scale at which f_l is kappa-flat at x. It exists if |grad f_l(x)| >= 2 kappa. It does not depend on J.
  For typical J all other f_i, i in J, are kappa-flat at (x,s) for all s in [r0/C1, C1 r0] (union bound: n log C1 C_d kappa^{-d-1} eps0 << 1).
- SEPARATION: for good x in D_l, x' in D_i, i != l: |x-x'| >= min(r0(x),r0(x'))/C1. (If not, f_l is flat at a scale below r0(x;l) or f_i below r0(x';i).)
  So near a good x in D_l, below the scale r0(x), only points that start later are present. Each start cube has ONE label.
- Patchwork: F = sum_Q G_Q, Q = start cubes, G_Q = f_{i(Q)} - const on Q minus later start cubes, constant on later start cubes, 0 outside Q. Then grad F = grad f_l on D_l
  up to errors e_Q supported in transition layers, |e_Q| <= C kappa. No multiplicative growth of errors in this form; E(x) = sum_{Q containing x} e_Q(x).
  If the number of start cubes over typical points is <= 1/kappa^{1/2} we are done: F is bounded and F = f_l on D_l, contradiction with ||(1/n) sum y_l|| -> 0.
- Remaining regime: starting share st(Q) = rho_i{x: start at Q}/rho_J(Q) << kappa for most start cubes (small "hazard rate"), hence infinitely many start cubes over typical x.
  The cost of a start can be charged to the starting mass: sum_Q int |e_Q| <= C sum_Q st(Q) rho_J(Q) <= C, i.e. P(|E| > A) <= C/A. This is exactly critical (loss A * C/A).
- Short duality proof for the scalar model (to be written): flux v_J(x,r) scalar; once |v_J| >= eta typical labels are inactive, so for typical J no label of J\l moves
  after the flux starts; start F = sum_J f_i there.
Tue Dec 22 02:00:17 PM UTC 2026

## 14:02 Lip(R^d): Carleson (hazard rate) idea to beat the critical tail C/A
- S_Q = points of D_{i(Q)} that start at the start cube Q. Every point starts once, so sum_{Q in Q0} rho_J(S_Q) <= rho_J(Q0) for EVERY cube Q0 (Carleson condition).
  Hence, if for each start cube there is G_Q (0 on dQ) with |grad G_Q| <= C, grad G_Q = grad f_i on S_Q up to a small part of S_Q, and
      (cost)   int_{D_J cap Q \ S_Q} |grad G_Q| d rho_J <= C0 rho_J(S_Q),
  then E = sum_Q |e_Q| satisfies E[ sum over Q in Q0 | Q0 ] <= C0, so P(E > A) <= exp(-cA/C0) (Garsia-Neveu / John-Nirenberg), and stopping F when E > A
  costs only A exp(-cA/C0) << delta. That would give the DPP for Lip(R^d) (at least under (BS)). The bound C/A alone is not enough, the localized one is.
- Is (cost) true? Dual statement: no closed T in Q with |T| <= rho_J on S_Q, |T| <= eps1 rho_J on the rest of D_J, tiny gaps, and int_{S_Q} grad f_i.dT >= c' rho_J(S_Q).
  Counter-configuration ("H"): S_Q is a thin bar (mass density m0) joining two strands of much larger density Theta made of other labels (f_i = c on one, c+g on the other).
  Then the cost is ~ (Theta/m0) rho_J(S_Q). With signs the errors along T_J have mean zero there, so an L^2-Carleson bound would suffice: ok if Theta/m0 <= 1/kappa.
  Open: Theta/m0 -> infinity.

## 14:10 one-sided cost, all-flat cubes, a J-independent current, return maps (heuristics)
- ONE-SIDED COST: for the contradiction it is enough that grad F . phi_l >= delta/2 on most of D_l. The dual obstructions are then POSITIVE currents T = w phi_l rho_l, w >= 0.
  At an all-flat cube Q (all f_l, l in J, kappa1-flat, kappa1 << delta/n) every positive closed T carried by D_J in Q has gap share >= delta/(2n) (test with u_J). Hence
  a start at an all-flat cube can be made with grad G_Q.phi_l >= 0 on ALL D_l and >= delta/2 on S_Q, |grad G_Q| <= C: no loss, but |sum_Q grad G_Q| is still not controlled.
- J-INDEPENDENT CURRENT: Tbar = sum c_l v_l - mubar (Mazur combination of all labels) is closed with gap mass eps -> 0 independent of n. Its flux direction e(x,r) is
  J-independent, and typical labels satisfy a_i(x,r).e(x,r) = O(small) for all r below the flux start. So (ii) of the 13:38 list is solved at typical scales.
- Deterministic version is FALSE: "at every start cube all other labels are flat" for ONE finite J does not prevent small gap share (scalar positive martingale law with
  renewals at the all-zero state). One must use many J sharing the label l.
- Return maps: for x in D_l let y_J(x) be the next point of D_l on the strand of T_J. For i not in J, f_i(y_J(x)) = f_i(x). For i in J\l the change eta_i^J(x) is (raise in
  D_i) - (gaps). For disjoint J\l, J'\l: |y_J-y_J'| >= max(|eta^J|_inf,|eta^J'|_inf). Packing in R^d: at each scale r near x at most C(d,kappa) disjoint J have
  |y_J-x| ~ r and |eta^J|_inf >= kappa r. So every J that uses gaps near x needs its own PRIVATE scale. This is the only place found so far where fixed d enters
  a potential counterexample; it does not exclude infinitely many private scales.

## 14:19 walls, gates, doors: a dichotomy d = 2 / d >= 3 (heuristics; most concrete picture so far)
- Flux phase picture: typical currents T_J'' run along "vertical" strands on which all f_i, i not in J'', are constant. A path of T_J (J = {1..n}) has a state
  w = (f_1,...,f_n) in R^J and changes strands only by
    GATES: a piece of D_i of length s: w -> w + s e_i (free, one direction only; allowed for all J containing i),
    DOORS: gap of T_J of length g: w -> w - g 1_N, N subset of J, |N| >= 1/eps_n (cost g; private to J: at that place and scale only labels of a small set A are active).
  T_J has small gap share iff the walk on strands is recurrent and uses doors with |N| -> infinity.
- d = 2: strands are linearly ordered (they do not cross, since w differs). A recurrent walk on a line crosses each edge equally often in both directions; an R-gate can be
  crossed only rightwards, so every crossing back over it costs a gap of the same length that lowers ONE label only. Hence gap share >= c: contradiction. This suggests
  DPP for Lip(R^2) by planarity, IF typical strands persist (exist at all states, for typical J'').
- d >= 3: strands are not ordered (transversal space R^{d-1}, d-1 >= 2). Example of one cell: strands at p(theta,j) = (theta,j) r in R^2, 0 <= theta,j <= n, with
  f_i = (theta + 1_{i<j}) r; the path runs through all n^2 strands by gates of length r (each label raised n times by r) and returns by ONE door of length ~ n r. Gap share 1/n.
  Cells can be nested at lacunary scales. OPEN: a J'' with J'' cap J = {j} also has to use the gates of label j in this cell (T_J'' contains all of D_j) and must lower f_j by
  its own private doors. Need: on the walls {f_j = theta} doors for every typical J containing j, of private sizes g_J, met by the J-path after a travel of length <= n g_J.
  If such an environment exists for d = 3, the DPP FAILS for Lip(R^3), i.e. for C^1(T^3)^**.

## 14:37 CANDIDATE COUNTEREXAMPLE for Lip(R^3) ("dancing roads"), to be checked line by line
Idea: J-particles move upwards in time tau in R^2 x R. One level: 2^N roads P_S(tau) in R^2, S subset {1..N}, |P_S-P_S'| >= |S Delta S'|^{1/2} at all times
(possible to rearrange in R^2, impossible in R^1), f_i = 1_{i in S} on road S. At certain times road S and S+{i} are at distance ~1: gate for v_i, used with J-independent
flux mu. J-particles have UNIFORM density on all roads; on the cube {0,1}^J the up-moves have excess mu(2|w|-n) at w, which is repaired by moves w -> w' that lower
~ sqrt n labels at once, cost ~ n^{1/4} each: gap share ~ n^{-1/4} -> 0 (or: use ell_2-boundedness of i -> y_i directly).
Levels: K levels with sizes s_1 >> s_2 >> ... (nested roads). Gate mass per unit time at each level W, slopes of roads ~ A W (A = A(N)). Choose W = K^{-3/4}:
total gate mass K W -> infinity (dominates the vertical motion, which is the only other cost), while the total slope of the nested roads is ~ sqrt K A W -> 0.
f_i = sum_k s_k 1_{i in S_k} is uniformly Lipschitz on the union E of nested roads. Then y_i = normalised v_i, y_i(f_i) >= delta, both (f_i), (y_i) with upper 2-estimates (?)
=> DPP fails for Lip(R^3) = complemented in C^1(T^3)^**.  CHECK: norm of sum a_i y_i; role of vertical motion; slopes; meaning for d = 2.

## 14:43 the "dancing roads" do NOT work; they show the critical inequality instead
- Error in the 14:37 entry: gate fluxes must be J-independent, so the density of J-particles must stay comparable with a common one at ALL levels. If one period at level k
  changes the density by eta_k (relative) and the roads have slope theta_k at level k, then gate mass per unit time at level k is eta_k theta_k / A (A = number of
  places visited between two gates of labels of J, A >= (n p)^{-1/d}, p = share of labels active at one place), and both sequences are only square summable:
  sum theta_k^2 <= C (length of roads; martingale of the flux direction), sum eta_k^2 <= C log n (bounded density ratios). Hence
      gate mass / vertical mass <= C (n p)^{1/d} (sum eta^2)^{1/2} (sum theta^2)^{1/2} -> 0.
- So the heuristics now says: DPP of Lip(R^d) is TRUE for every fixed d, by a critical (square function) estimate, with constants that explode as d -> infinity.
- This explains why the patchwork (13:59 entry) with linearly added errors is not enough: errors kappa per start cube, about kappa^{-2} start cubes over a point is critical.
  What is needed: errors that behave like martingale differences for |T_J| (closedness gives mean = - share of the start, much smaller than the size of the error).
NEXT: look for a clean proof (test function F = sum of localized pieces with square function control, then Lipschitz truncation as in Prop. 4.2).

## 14:50 working points for a proof (all heuristic unless marked)
- Particle picture: T_J is a superposition of loops, X^J_t = point moving on them with unit speed, stationary law |T_J|. For typical i not in J, f_i(X^J_t) is nearly constant.
- DYNAMIC PACKING (easy, rigorous): start N1 particles X^{J_a} (J_a independent, all containing i) at the same x in D_i. For fixed t, if for each a some j_a in J_a, j_a != i,
  has |f_{j_a}(X^{J_a}_t) - f_{j_a}(x)| >= kappa t, then the points X^{J_a}_t are kappa t/2 - separated in B(x,t), so N1 <= C_d kappa^{-d}. Hence for each FIXED t, for
  most J containing i, all labels j in J, j != i, change by at most kappa t on [0,t]. (Uses only that R^d is doubling.)
- Wanted: start share st(Q) <= small * eta(Q) theta(Q), theta(Q) = r/L (r = start scale, L = length of the tube in which typical particles stay parallel up to C1 r),
  eta(Q) = change of dT_J/dT_J' between the parts f_j high / f_j low of the tube; sum theta^2 <= C (flux martingale), sum eta^2 <= C log n (density martingale).
- Lattice remark: any Phi(f_1,...,f_M) with Phi Lipschitz for the sup norm of R^M is Lipschitz on R^d; such functions are automatically flat on typical T_J.
  They are not enough (they do not see the time separation of gates and gaps); one needs "clock" functions along the flux as well.

## (see time stamp below) REDUCTION FOR C^(k): PROVED; relation to cotype (remark)
- Theorem A (complete proof goes into NOTE.md, Section 3): for all d, k >= 1,  C^(k)(T^d)^** = W^{k,infty}(T^d) (+) Z  with Z complemented in a C(K)-space.
  Proof idea: R(G)(x) = G(delta_x); S = weak* limit of mollifications; on Z = ker R the lower order terms vanish (Arzela-Ascoli), so Z is a module over C(T^d)
  and, by weak* closedness, over C(T^d)^**; weak* closed L^infty-submodules of L^infty(Omega;R^q) are of the form P L^infty with P(omega) a measurable projection.
  Hence C^(k)(T^d)^** has the DPP  <=>  W^{k,infty}(T^d) has the DPP. This settles what was "unchecked" in 3.2 for the smooth spaces (not for D^d: z_1-bar f_a is not close
  to A(D^d) when f_a -> 0 only inside, because of f_a(0,z_2)).
- Remark on difficulty: the same bookkeeping (eta_k, theta_k, both only square summable) for ALL sign choices at once would show that the Lipschitz-free space of R^d has finite
  cotype; this is a known open question (I remember it as a question of Bourgain, discussed by Naor and Schechtman; NOT fetched, so do not cite as read).
  The DPP needs less (there is a small factor (n p)^{1/d}), but the number of scales is unbounded, so logarithmic losses in the number of scales are not allowed.
Tue Dec 22 03:03:16 PM UTC 2026

## 15:10 attempt at a proof for d = 2, common direction of flow (partly promising, not finished)
- Lagrangian coordinate z~ = stream function of the averaged current Tbar; strands z~ = const; f_i(z~,tau) with g_i = d f_i/d tau small in L^2(dz~ dtau); w = velocity of strands, bounded in L^2.
- F_J = sum_I b_I(tau) <u_J,h_I> h_I (Haar functions in z~, b_I in [0,1] a smooth function of the slopes of f_j, j in J, on I). Then ||d F_J/d tau||_2^2 <= C_n ( sum_J ||g_j||_2^2 +
  sum over (I,tau) with a label of J active of |<w,h_I>|^2 ), and the expectation over J of the last sum is <= n p ||w||_2^2 -> 0. So the critical square function estimate WORKS in the
  flow direction: "sparse part of the square function of the velocity".
- What is missing even here: F_J has to be Lipschitz ACROSS the strands. Haar functions in the mass coordinate jump at dyadic points; the jump of a coarse Haar function is much bigger than the
  length of a fine move across that point. Smooth versions produce slopes V(x) = sum_k (b_k - b_{k-1}) A_k(x) (A_k = slope of u_J at scale r_k) at the places where b changes; they vanish if the
  labels are exactly flat there, but small slopes ~ eps0 on all scales ("junk") sum up to ~ sqrt(K) eps0, and K is not bounded in terms of eps0.
- For d >= 3 one needs in addition nested clusters of strands (new neighbours appear), and without common direction of flow a tree instead of a line (d = 2).

## 15:17 NOTE.md sections 3.2 (Theorem A, full proof), 5, 6, 7 written. New working points for Lip(R^d)
- Cleaner reformulation: minimal lifts. F(R^d)_U = L^1(Omega;R^d)/W; if every weakly null (y_j) had relatively weakly compact lifts, DPP would follow (as for L^1/H^1_0, d=1 disc). Non-equi-integrable
  part of the lifts = the disjoint D_j.
- Only pairs J, J' with J cap J' = {j} matter: test F_J against T_J'. T_J' does not see the gaps of J. F_J = u_J - sum_a H_a, one correction H_a per J-bad place (>= m_0 labels of J active at one scale).
  J-bad scales have density P <= (C n p)^{m_0} among all scales, for typical x. If a typical x sees L of them, the linear sum of the errors is <= (L * sum_{bad} theta_k^2)^{1/2} <= C (L P)^{1/2}.
  So: if L <= P^{-1/2} (at most P^{-1/2} bad scales over a typical point) the errors are SMALL even when added linearly (heuristic, "sparse square function").
  For larger L one has to cut the scales into groups with P^{-1/2} bad scales each and needs orthogonality between groups; each start/stop of a group costs the flatness error kappa, again added in L^2 only.
- Why cut-offs of single gates never work: the 1-capacity of a ball is comparable to its volume/radius, so gain and loss of a localized gate are equal; F_J must keep the gain until the next private gap.

## 15:34 new idea: normalize to "calibrated" (almost isometric) configurations
- (**) Gaussian reformulation of "no uniformly complemented l_2^n in Lip(R^d)": every 1-Lipschitz f: R^d -> R^n should be f(x) = E[g F_g(x)] + const with F_g random functions, Lip(F_g) <= o(sqrt n).
  (Trivial bound sqrt n; F = inf-convolution gives E[g F_g(x)] = E f(y*(g,x)), y* = the minimizer.) Necessary for DPP. Not proved.
- WLOG delta = 1: let |||y||| = distance of a weakly null (y_i) in X_U^* to sequences with equi-integrable lifts. After normalization there are lifts v_i with ||v_i|| -> |||y||| =: 1 and, for every fixed
  measure mu, f_i with Lip <= 1, <f_i,y_i> -> 1 and int |grad f_i| dmu -> 0 (Hahn-Banach). So on v_i the function f_i has full slope 1: v_i runs along straight rays of f_i. To be used.
- Test case (cotype): if F(H), H Hilbert, has no finite cotype, it contains l_infty^n (1+eps)-isometrically (James). Then: optimal lifts pi_sigma of y_sigma = sum sigma_j y_j, F_j norming y_j; F_j has slope
  sigma_j on pi_sigma-typical segments, all j. For |A| = 3, T_A = E[sigma_A pi_sigma] is CLOSED and along T_A the slopes are F_j' = sigma_j sigma_A, with product over j in A equal to +1. So at every junction at least
  one F_j (j in A) keeps slope +-1, hence the path goes STRAIGHT at every junction: exact l_infty^3 is impossible; almost isometric l_infty^3 exists (two parallel strands at distance r, zigzags of size <= r),
  almost isometric l_infty^4 looks impossible (to be checked now: runs of the products sigma_i sigma_j are long compared with the zigzags of sigma_i, then the triple product has no partner).

## 15:39 sharper form of the critical inequality ("T-side"), candidate for a proof of DPP for Lip(R^d)
Take J, J' independent, J contains j. Roads = paths of T_J'. Encounter e = (rho, rho+e_j) at scale r_k with label j(e): rho, rho' stay within C r_k for a time s_e = r_k/theta_e (theta_e = relative velocity
of rho, rho' seen by T_J'). T_J (J containing j) moves the amount phi_e = eta_e * density from rho to rho'. For typical J no other label of J acts near rho during A s_e. So
  (1/n)|v_j|(gates of e) = phi_e r_k = eta_e theta_e T_J'(tube of rho of length s_e).
Sum over e, average over j with weights c_j:   1 = E_J sum_{e: j(e) in J} eta_e theta_e T_J'(tube_e)
  <= ( E sum_{e: j(e) in J} eta_e^2 T'(tube_e) )^{1/2} ( E sum_{e: j(e) in J} theta_e^2 T'(tube_e) )^{1/2} <= (C log n)^{1/2} (n p C)^{1/2} -> 0 as p -> 0.
 first factor: eta_e = martingale differences of the density M = dT_J/dT_J' over nested tubes, J, J' sharing the label of the point (entropy <= log n);
 second: theta_e = martingale differences of the velocity of T_J' over nested tubes (energy <= 1), J independent of T_J', P(j(e) in J) <= np.
This would contradict the existence of (f_i),(y_i). No use of gaps except for "no other label of J is near". Missing: rigorous definition of roads/encounters/tubes for general T_J (nested tubes with variable
length, chains rho, rho+e_j, rho+2e_j,...). By the way, for cotype (n labels, all signs, p ~ 1) the same inequality is borderline and gives NO contradiction: l_infty^n in F(R^d) is not excluded by it.

## 15:43 POSSIBLE PROOF of DPP for Lip(R^d): "raise scale" argument (to be checked very carefully)
Only ONE random J (n i.i.d. labels) and the independence of its labels are used. T_J = (1/n) sum_J v_j - mu_J closed, decompose into loops X_t. Along a loop f_j (j in J) is raised on v_j-times (share >= delta/n of the
time, rate <= 1) and lowered only on gaps; typical gaps lower >= M = c delta/eps_n labels of J at once (M large by choice of n).
Match each v_j-time t with the first later time t' at which f_j(X) is back at the level f_j(X_t): a gap. R_j = max of f_j - level on [t,t'] = "raise scale"; t'-t <= A R_j, A = C n/delta, for most of the mass.
(1) If all labels i in J\{j} are kappa-flat on B(X_t, A R_j) at scale R_j, then whatever the gaps lower f_i in the window [t,t'] is compensated by v_i-times in the window up to kappa R_j, so most labels i that are lowered
    together with j have raise scale R_i << R_j. By symmetry between i and j (both in the set J_z of labels lowered at the same gap z) this cannot be typical. CONTRADICTION in this case.
(2) Remaining case: the scale R_j depends on J: J chooses among many scales one at which another label of J is active near x in D_j. Then f_j is active near x on a whole range of scales (range of R_I(x), I random).
    Persistence argument: every label found near x stays active until new labels of total weight >= 1/(8n) have appeared; so the set of labels active at one scale has weight >= 1/(8n) >> q. CONTRADICTION (sketch).
To do: combine (1) and (2), define everything exactly.

## 15:54 check of the "raise scale" idea: GAP; what survives
- GAP in the 15:43 entry: "t'-t <= A R_j with A = C n/delta for most of the mass" is FALSE in general. The excursions of f_j above a level are nested over the scales, so the time is shared by all scales; in the
  critical scenario (share 1/K of the gates on each of K scales) t'-t is about K R_j. So (1)+(2) exclude only configurations with bounded return time. No proof.
- Same mistake in a linear version (excess flux of T_J - T_J' for J, J' differing in one label): the bound sum_e phi_e s_e <= C |T_J - T_J'| holds for each scale separately, not for the sum over scales.
- SIMPLIFICATION found: discretize (y_i finitely supported, v_i and mu_J finite sums of segments; T_J = weighted closed walks on a finite graph). For closedness ANY function F on the vertices may be tested, no
  Lipschitz condition is needed, as long as F does not change on the gaps of T_J. So use F_J = sum over gates e of F_e, F_e = +-(r_e/2) psi_e on the two tubes rho, rho' (length s_e), only for those e that have no gap of
  T_J crossing the level of e inside supp psi_e. Then   sum_e gain_e = - int (sum_e dF_e along roads) d(T_J - T_J')  <= || sum_e d_tau F_e ||_{L^2(T')} || dT_J/dT' - 1 ||_{L^2(T')} (stopped),
  and || d_tau F_e ||_2^2 = theta_e^2 T'(tube_e). This removes the obstacle "Lipschitz across the strands" of 14:43-15:10.
- eta and theta can be seen by isotropic dyadic cubes: eta_e by the martingale M_r = T^{(j)}(Q_r)/Tbar(Q_r) (bounded after stopping, limit 1-1/n outside D_j), theta_e by the martingale of mean velocities.
- For d = 2 and labels exactly constant on the closed roads: planar graphs have average degree < 6, so a typical road has at most 6 neighbours for ever, and a typical J never acts on it: contradiction without
  any square function. With slow drift of the labels (rate eps_r at scale r, sum eps_r^2 <= C eps_0^2) one is back at the L^2 problem.
- STILL MISSING: definition of the tubes when nearby roads cross with large relative velocity and exchange particles on smaller scales, and the almost orthogonality of the d_tau F_e.

## 16:03 a formalism without roads: smooth densities at scale r_k and relative velocities
Notation: T = T_J, T' = T_J' closed currents, T = V rho, T' = V' rho' (|V| = |V'| = 1), zeta_k mollifier at scale r_k, rho_k = rho*zeta_k, rho'_k = rho'*zeta_k, M_k = rho_k/rho'_k,
a_k(x) = (1/rho'_k(x)) int f_j(y) zeta_k(x-y) drho'(y)  (T'-average of f_j at scale r_k).
Because div(T'*zeta_k) = 0 = div(T*zeta_k), derivatives ALONG THE FLOW contain only relative velocities (exact identities):
  V(x).grad rho'_k(x) = int grad zeta_k(x-z).(V(x)-V'(z)) drho'(z),      V(x).grad rho_k(x) = int grad zeta_k(x-z).(V(x)-V(z)) drho(z),
  V(x).grad a_k(x) = (1/rho'_k) int (f_j(y)-a_k(x)) (V(x)-V'(y)).grad zeta_k(x-y) drho'(y) + (1/rho'_k) int zeta_k(x-y) grad f_j(y).dT'(y)   [last term small: j not in J'].
Hence for every k and every function phi:   | int phi(M_k) grad f_j . dT |  <=  C_phi int theta_k 1_{j active at scale k} drho + small,   theta_k(x) = mean of |V(x)-V'(y)| over |x-y| <= r_k.
So "gates minus gaps" inside a region described by the density at ONE scale is controlled by relative velocities at this scale and below: rigorous form of "an encounter lasts r/theta".
Telescoping phi(M_k) over k gives terms (scale-k change of phi) x (relative velocity) x 1_{j active at k}, i.e. eta_k theta_k, as wanted.
PROBLEM: the relative velocities of all smaller scales l >= k enter each k. Their mean over a cube of size r_l w.r.t. T is E_{T'}[Delta_l M Delta_l V'] =: R_l, and R_l is multiplied by a sum over k <= l of
coefficients |C_k| <= 1_{j active at scale k}. If C_k were martingale differences (as for sum_k Delta_k phi . slope_k(f_j)) the sum is small in L^2; the diagonal terms Delta_k phi x Delta_k f_j / r_k are not of this kind.

## 16:10 identity with weights; two real gaps located
Setting: J' = J \ {j} u {j'}, T' = T_J' = V' rho', T^r = (1/n) sum_{i in J\j} v_i = m T' (m = 1 on the common part), T_J = T^r + T^s, T^s = v_j/n - mu_J, sigma = div T^r = - div T^s (point masses at the ends of
gates and gaps). f_j is almost constant along T'. m_k = T'-average of m at scale r_k, a_k = T'-average of f_j, Da_k = a_k - a_{k-1}, w_k = w(N_k^J(x)), N_k^J(x) = number of i in J active at scale k at x
(w = 1 for N < m_0/4, w = 0 for N > m_0/2; gaps of J at scale k sit where w_k = 0).
EXACT:  - sum_k int w_k Da_k dsigma  =  sum_k int w_k (m - m_{k-1}) grad Da_k . dT'  +  sum_k int Da_k (m - m_{k-1}) grad w_k . dT'  -  sum_k int w_k Da_k grad m_{k-1} . dT'.
In an ideal martingale world (T'-averages over cubes, w_k predictable) the last sum is of lower order (E'_{k-1} Da_k = 0), and the first two are bounded by sum_k E' |Delta_k m| theta_k 1_{j active at k},
which is <= C (p)^{1/2} by the square functions of the bounded martingales m and V'. The left side is (gates at places where J is typical) + mid-terms.
GAP 1 (mid-terms): a gate of size r_e contributes to all coarser scales k with (w_k - w_{k_e}) r_e e.grad Da_k. For y in D_j there is NO bound on the number of coarser scales where j is active, and for K >> 1/p_1
scales (p_1 = probability that J is special at one given scale) J is special at some coarser scale for most y. Example "chain": D_j a long line, gates of all lengths; J leaves D_j at a place where J is special.
GAP 2 (selection): then gates and gaps are both at J-special places. There one needs that theta_k is small on J-special places. For J'' independent of J this is true on average (factor p_1), but T_J'' and T_J have
bounded density with respect to each other only down to the scale where the pieces D_i, i in J, separate from the typical roads; for J' = J\j u j' the density is bounded but J' is not independent of "J special".
So the weight w_k = w(N_k^J) must be replaced by a comparison of T_J with T_J'', J'' independent, down to a stopping scale, and one must show that gates occur before that scale. NOT DONE.

## 16:19 three small exact facts, and what remains of the two gaps
(F1) LEVEL SETS SPLIT THE FLOW. If grad f_j . T' = 0 then psi(f_j) T' is closed for every psi. So for every level c and scale k the typical flow splits into closed currents T'_L (f_j in (c-2r_k, c-r_k)) and T'_H
     (f_j in (c+r_k, c+2r_k)), at mutual distance >= 2 r_k. The differences of the means of m and of V' on L and H near a point are seen by the martingale differences at scales l with factor 2^{-|l-k|}, so
     sum_k E' 1_{j active at k} |m_L - m_H|^2 <= C, the same for V'. (This removes the undamped terms R_l for the types, not for motions inside one type.)
(F2) BALANCE AT EVERY LOOP SIZE. W = T_J - T_J' (J' = J\j u j') is closed, |W| <= 2/n + 2 eps_n, and v_{J\j} cancels. Decompose W into loops: on each loop the raises of f_j (on D_j) equal its falls (on gaps of J).
     Hence for at least half of v_j the loop L through x satisfies |L| <= A |D_j n L|, A = 4(1 + n eps_n), and the falls of f_j on L are >= |L|/A. The gates and gaps in L may be much shorter than |L|.
(F3) PACKING. If D_i and D_i' both contain pieces of length >= eta R in one ball of radius R, f_i rises along the first and is constant along the second, then the pieces are >= eta R/2 apart. So at most C(d,eta) labels
     have such pieces in one ball of radius R. A gap of J lowers m_0 -> infinity labels at once. Hence for most labels lowered by a gap g of size r, D_i has no piece of size about r near g: gaps are not fed locally.
What remains: GAP 1 concerns only x in D_j with very many (>= 1/p_1) coarser scales at which f_j is active; the mid-terms are int grad F_k . dv_j with F_k smooth at scale k, so they vanish if v_j is homogeneous at scale k.
GAP 2 as before. Both are open; no proof.

## 16:27 NEW, complete proof found (to be written out and checked): the polydisc bidual
THEOREM B. N_V = C(T^V)^**, A_V = A(D^V), V subset of [d] = {1..d}. e_V := largest projection e in N_V with e N_V contained in A_V^** (e_empty = 1). Then, isometrically,
   A(D^d)^** = l_inf-sum over V subset [d] of H^inf(D^{[d]\V}; e_V N_V)   (bounded weak* analytic functions with values in the L^inf-space e_V N_V).
   V = empty gives H^inf(D^d), V = [d] gives an L^inf-space.
COROLLARY. A(D^d)^** has the DPP iff H^inf(D^d) has it. (H^inf(D^k; L) is complemented in l_inf(Gamma; H^inf(D^k)); reduction Gamma -> N by an ultrafilter argument; l_inf(N; H^inf(D^k)) is complemented in
   H^inf(D^{k+1}) by an explicit interpolation at the points i L^j of the half plane.)
Key steps: (P2) e_V e_V' <= e_{V u V'}; Q_V = e_V prod_{V' > V} (1-e_V') is a partition of 1 inside A^**; Phi_z (Poisson integral in the variables outside V) is multiplicative on A^** and kills e_V' for V' not in V,
   because e_V' conj(zeta_i) is in A^** and |z_i| < 1; the kernel of R_V : F -> e_V Phi_z(F) on Q_V A^** is a module over C(T^d) by the identity conj(zeta_i) f = conj(zeta_i) f|_{z_i=0} + (f - f|_{z_i=0})/z_i and induction
   on the number of variables; so the kernel is e N with e <= e_{[d]} and e <= 1 - e_{[d]}, i.e. 0.
Same method for the ball (self-contained): conj(z_j) f = Cauchy transform of conj(zeta_j) f minus a compact error; so A(B_d)^** = H^inf(B_d) (+) L^inf-space.
So for all three families the question for the bidual is EQUIVALENT to the DPP of H^inf(B_d), H^inf(D^d), W^{k,inf}(T^d). This settles none of them.

## 16:36 UTC. CONSTRUCTOR.md written and re-read line by line
- File contains the complete proofs of: (A) C^(k)(T^d)^** = W^{k,inf} (+) complemented subspace of L^inf(C^q); (B) A(D^d)^** = l_inf-sum over V in [d] of H^inf(D^{d-|V|}; L_V); (C) A(B_d)^** = H^inf(B_d) (+)_inf L^inf-space; Corollary: DPP of the bidual iff DPP of W^{k,inf}(T^d), H^inf(D^d), H^inf(B_d).
- Hostile re-reading (done once from the file): every step of Sections 2-5 checked. Points that needed care: (5.3) multiplicativity of Phi_z only on A_U^**; 5.3(c) uses the induction hypothesis with the same V and U' = U\{i}; division by z_i in A_U is bounded because |zeta_i| = 1 on T^U and polynomials are dense; Lemma 5.6 uses only sequences.
- This is a reduction, not a case of P035. No space is settled.
- Next: (1) literature check for (B): Cole-Gamelin, Ann. Inst. Fourier 35 (1985) (numdam, free) and Kosiek-Rudol; (2) NOTE.md update; (3) continue the attack on the three exact targets.

## 16:44 UTC. Literature check for the decompositions (request of the coordinator, 16:34)
- (B) IS KNOWN in dual form, up to isomorphism: Bourgain, Asterisque 131 (1985), 279-298, Lemma 24, p. 296 (pages 290, 294-296 read as page images, refs/bourgain_ast131_bidisc.pdf). (A) is announced in dual form in Bourgain, Studia 77 (1984), p. 253, Remark 2.
  (C) = Henkin. Details and quotations: NOTE.md, Section 1. The equivalences for the DPP of the biduals were not found.
- New for the sheet (not my target): arXiv:2611.29017 (J. Pham, 21 Nov 2026, unrefereed), Section 6: "In dimensions d >= 2, the failure of the DPP for the homogeneous spaces W^{1,1}(Omega) and BV(Omega) was announced by Nazarov, reporting joint work with
  Kazaniecki and Wojciechowski, at an Ohio State University seminar on 24 September 2026". Announcement only; I did not see a proof.
- IDEA (to be worked out): the martingale model Y_K of NOTE 5.1(b) has the DPP by the following argument, which closes the gap of the sketch. Let T_J = (1/n) sum_{l in J} v_l - mu_J be closed. (1) For a point w of D_l and for sets J, J'_1..J'_N containing l,
  independent given (l,w), let k_J(w) be the scale at which the T_J-loop through w starts. By exchangeability k_J(w) >= min k_{J'_i}(w) with probability >= 1 - 1/(N+1). (2) A label l' in J\l is independent of J'_i, and by Doob's inequality along the loops of T_{J'_i} it is
  inactive at w on all scales after k_{J'_i}(w). (3) So on typical points of a T_J-loop all labels of J except one are inactive since the start of the loop; then sum_{l in J} f_l is Lipschitz with constant 2 on the typical part of the loop, and the loop cannot close.
  In R^d step (2) fails as it stands, because f_{l'} can vary transversally to the loops of T_{J'} ("roads"). For d = 2 the roads are level curves of f_{l'}. To be examined.

## (time of writing: see the date printed by the shell, about 17:00 UTC) Lip(R^d): new tools, not yet a proof
Notation as in NOTE 4, 5: T_J = (1/n) sum_{l in J} v_l - mu_J closed, J = n independent labels, for every fixed ball B(w,r) a random label is inactive (osc f_l <= kappa r) with probability >= 1-p, p -> 0 as eps_0 -> 0.
(N1) Transport form. y_l = signed measure of KR-norm <= 1 = superposition of segments (a,b) with total length <= 1; T_J = matching of the ends b of the segments of J with starts a of segments of J with total cost eps_n. If the segments of l are chosen
     independently of the other labels, then the end of a segment of length r of l is with probability >= 1-np NOT within C r of a segment of comparable length of another label of J. So the "runs" of T_J are isolated: near a typical run of length r all other
     runs within distance C r are shorter than r/A (or belong to the same label). No union over scales is needed.
(N2) Intrinsic run length of v_l: R_l(w) = first scale r at which v_l is not eta-closed on B(w,r), i.e. inf{ |v_l - U|(B) : div U = 0 in B } > eta |v_l|(B). It depends only on y_l, not on J. Patching: if v_l is eta-closed on balls B_i of
     radius R_i of a covering with bounded overlap, U = sum chi_i U_i satisfies |U - v_l| <= C eta |v_l| and |div U| <= sum |grad chi_i| |U_i - v_l| <= (C eta/R)|v_l|. So local closedness at scale R can be glued WITHOUT loss in the number of scales.
     (This removes the accumulation of errors over scales for ONE label.)
(N3) For d = 2, T_J = grad^perp psi_J, psi_J = (1/n) sum_{l in J} w_l - zeta_J with w_l independent of J. If all pairs of labels had parallel gradients (rank one), the map (f_l)_{l in J} would factor through a tree on the inside of a loop of T_J and the loop
     could not have gaps of small share. Good for finitely many scales, no gain for infinitely many.
What is still possible after (N1)-(N3): "conveyors": T_J moves over long distances through many short runs and gaps at which about 1/eps labels of J fall simultaneously; S_J stays bounded on them. The places of the gaps are J-special and T_J must be concentrated there, while T_J
is J-independent (= v_l/n) on every D_l. The contradiction, if there is one, must come from this concentration.

## 17:04 UTC. Two remarks (heuristic)
- The potential counterexample with small gate flux j (J-density need only be >= j at a gate) was examined: with p = share of active labels, gates share per scale s_k = m (n p)^m g theta_k, density fluctuation V_k = g^2, so s_k <= m (n p)^m V_k^{1/2} theta_k.
  Together with sum V_k <= C(n), sum theta_k^2 <= C the total share of gates tends to 0. So the earlier conclusion stands: heuristically Lip(R^d) has the DPP for fixed d; no counterexample of this type.
- NEW APPROACH (soft): H^inf(D^d) is complemented in l_inf(N; A(D^d)) (f -> (f(r_k .))_k, inverse map weak* limit), in the same way H^inf(B_d), W^{k,inf}(T^d). So it is enough to prove the DPP for Y = l_inf(N; A), A one of Bourgain's spaces.
  Y is a module over l_inf(N), and Bourgain's Theorem 1 is a sequence argument. Try to make his argument uniform in the coordinate k in N by finite partitions of N (indicator functions of subsets of N are multipliers of Y).

## 17:14 UTC. Files written
- LOCAL-FORM.md: Theorem 2: X^** has the DPP <=> H has it <=> l_inf(N;X) has it <=> property (L) (finite systems in X, X^*, uniform in the length for given "moduli" = admissible families of finite sets). This is a full equivalence;
  the earlier version with uniform Cesaro means is the special case (L0). Lemma 3 for H^inf is Wojtaszczyk, Studia Math. 65 (1979), Theorems 1.7, 3.2, 3.6 (read, refs/wojtaszczyk_sm65_text.txt).
- MODEL.md: Theorem M with complete proof: (L0) holds for the martingale model Y_K uniformly in K.
- AUDIT.md (17:01) read: VALID WITH MINOR FIXES; the fixes concern credits. CONSTRUCTOR-v3.md carries out fix 3 (Gamelin-Kislyakov Theorem 4.3, Davidson-Hartz Theorem 5.1; both read at the place). SHEET-TEXT.md now has the sentence accepted by the auditor.
- NOTE.md updated (status, credits, 3.2, 3.4, 5.1(b), 6.6, 7).

## 17:41 UTC. Thoughts after the files (heuristic)
- Homogeneous polynomials: P_k(B_d) is 1-complemented in A(B_d), and the orthogonal projection L^inf(S) -> P_k has norm dim(P_k) int |z_1|^k dsigma -> 2^{d-1} (k -> inf). So the P_k are uniformly complemented in L^inf: no counterexample to (L) from single degrees.
- Hilbertian test case of (L0): are l_2^N uniformly complemented in X (X = A(B_d), A(D^d), C^(k)(T^d))? If yes, X^** fails the DPP. With f_l, y_l equivalent to l_2 bases: G = sum g_l f_l (Gaussian) has pointwise variance <= C^2 but must have E||G|| >= c sqrt N.
  So a configuration needs >= exp(c C^4/delta^2) scales (union bound over scales), for every such configuration in Lip(R^d). Truncation of G relative to the measure nu = (1/N) sum |v_l| would exclude it.

## 17:48 UTC. Martingale models with linear constraints (tools; the general statement is not proved)
Setting: m-adic tree, W a subspace of {w in R^m : sum w = 0}, M_W = scalar martingales with all increments in W, sup norm. T in M_W^perp iff (T(Q'))_{Q' child of Q} is in W^perp for all Q. (Y_K of MODEL.md is a special case.)
Tools that replace Lemma 1 / Doob of MODEL.md:
 (a) theta_k = T(Q_k)/|T|(Q_k) is a martingale under |T| with values in [-1,1] and final value +-1. So the number of crossings of [c2,c1] is <= C/c1 on average.
 (b) If |theta_Q| >= c, then |X_Q| <= c^{-1} avg_Q |X| d|T| for all X in M_W (because X_Q T(Q) = int_Q X dT). So labels independent of T are quiet on all nodes Q with |theta_Q| >= c.
 (c) Cutting T at Q costs 2|T(Q)| = 2|theta_Q| |T|(Q): T|_Q - T(Q) unif_Q is again in M_W^perp.
 (d) Overshoot: if A is the set of children on which the increment of S is small, there is w in W with w = Delta S on A and |w| <= C_W max_A |Delta S|.
What is missing: nodes with |theta| < c2 after the last cut (initial phase). There labels need not be quiet, and each restart costs c2. For W such that all circuits of W^perp with non-zero sum have one sign (Y_K, "transport type")
the strands have theta = +-1 after their start, so there is no initial phase and the proof of Theorem M works without change. For general W open (relaxation of the excess slope by the drift P_W(m_Q) seems the right tool, but the last window before the leaf is not adapted).

## NEW IDEA 17:53 UTC: relaxation by betting on the OTHER labels (Doob's upcrossing strategy)
Tree model M_W, W arbitrary (scalar case first). Only one operation is used: predictable multipliers, dF = b dS + sum c_i' dX^i', b, c_i' chosen at the node. For x in D_l and random J containing l:
 1. F follows S_J = sum_{i in J} X^i while |S_J| <= 2 (b = 1) and is frozen (b = 0) while |S_J| > 2. After that U = F - S_J may be != 0, but |F| <= C always.
 2. RELAXATION of U: take a label i' NOT in J. Wait until |X^i'| >= kappa, then add +-dX^i' until |X^i'| <= kappa/2. While the bet is open |change| <= 2 because |X^i'| <= 1; when it closes F has moved by >= kappa/2 in the wanted direction.
    There is no losing: a bet that does not close means |X^i'(x)| > kappa/2 at the leaf, which is rare for random i'.
 3. EXCHANGEABILITY: let e_i(x) = last level at which |X^i| >= kappa on the path of x. For random J the number of labels i' outside J with e_i' > max_{i in J\l} e_i is >= M(N) -> infinity (n fixed, N -> infinity), unless no label of J\l is ever active.
    So after the last activity of J\l there are still >= M bets to win, and U -> 0 (|U| <= kappa) before the leaf. Then F(x) = S_J(x) + O(kappa) = X^l(x) + O(n kappa).
 So <F_J, (1/n) sum_J y_l> >= delta - small with ||F_J|| <= C absolute. Hence ||(1/n) sum_J y_l|| >= c delta: contradiction to b_y(n) -> 0. No analysis of T_J is needed!
TO CHECK: overshoot (use (d) of the 17:48 entry), vector-valued case (directions of the bets), then the real space Lip(R^d) (localisation instead of predictable multipliers).

## 18:01 UTC. The betting idea gives a complete proof for ALL scalar tree models M_W
- Checked in detail: three modes. A: |U| <= kappa, F follows S_J. B: F frozen after an exit of S_J from [-2,2]; bets on all labels i' outside J with |X^i'| >= kappa, stake s = kappa/(8M), until |F| <= 1. C: F follows S_J again with an offset U, |U| <= 3, bets until |U| <= kappa.
  |F| <= 8 + 3 C_W always (C_W from the overshoot lemma). For every leaf x and l, a random J containing l gives F_J(x) = x_l(x) + O(n kappa) with probability >= 1 - 2 n r/N, r = r(kappa, n, eta, W). To be written into MODEL-2.md.
- Vector-valued case (needed for Lip(R^d), d >= 2): the bets move U only in the directions of the available displacements. Plan: classes of cells, "fixed time lemma" (at a fixed level sigma of the path of x the state is A with high probability), one leader label. Not proved.
- Lip(R^d): predictable multipliers become F = sum over events of s chi_Q (f_i - l_Q), chi_Q a smooth cut-off at the scale of Q, l_Q the affine approximation. Transition layers only change the stakes, so no points are lost there. Heuristically (L0) is TRUE for Lip(R^d).

## 18:16 UTC. MODEL-2.md written: the FULL property (L) for all scalar tree models
- New point: groups I_1 < I_2 < ... with probabilities pi_j (Mazur for admissible families, Lemma 4), one random label i_j from each group, stakes s_i = S_j pi_j(i). This gives (L), not only (L0), uniformly in depth and tree; l_inf-sums have the DPP; so does Lip_0 of the diamond and Laakso graph limits. Re-read once line by line: no gap found. Only models.
- VECTOR VALUES (x(Q) in R^l, W_Q a space of scalars times a fixed direction n_Q, or gradients). What changes: a bet on a label moves the offset V only in the directions in which this label moves.
  Ideas noted, none complete:
  1. FIXED TIMES. For fixed leaf w and fixed label l, a time that depends on (w,l) only is, with probability >= 1 - sum gamma_j over J, a time at which no other label of J is active. So a bounded number of prescribed times (last visits of x_l to cells, starts of the last excursions) is never disturbed.
  2. OWN-LABEL BETS. Follow x_l with weight 1 + s g, g a function of the position of x_l. The disturbed moves of x_l are a small fraction of all moves of the same type, so a small s is enough on average. Linear feedback g = <x,V>/|V| gives the drift (s/2)(-Q + A)V with Q >= 0 (quadratic variation) and A antisymmetric (area), so d|V|^2 <= 0: the area term does no harm.
  3. CAP. If |V_j| reaches a cap, label j is no longer followed until V_j is relaxed. So only the last moves before the end matter, and these are not disturbed by 1.
  Open: small moves. The loss per disturbed move of size r is r, the gain by linear feedback is s r^2. With cells adapted to r the gain is s r, but the scales r may change along the path without bound.

## (time: see the next heading) Vector-valued tree models: what I tried after MODEL-2.md (heuristic, nothing proved)
Setting: x(Q) in R^h, W_Q closed under real scalars only. Give every label j of J its own function F_j (sum of the F_j = F). F_j follows x_{i_j} while x_{i_j} is in the small ball B(0,kappa) or while j is SERVED; only one label is served at a time.
An excursion of x_{i_j} out of B(0,kappa) that starts while another label is served is LOST: F_j is frozen and the offset V_j = F_j - x_{i_j} changes by a vector of size <= 2 kappa.
- Good: for fixed (w,l) the start of the last excursion of x_l is a fixed time, so with high probability it is not lost. Each single excursion is lost with probability <= gamma (small). So only the ACCUMULATION of many small offsets is a problem (number of excursions unbounded).
- Reset by waiting: freeze F_j at f and start again when x_{i_j} is in B(f,eps). No accumulation if x_{i_j} returns to B(f,eps). Returns to cells of a FIXED finite partition are guaranteed for typical points (last visits = fixed times).
  The bad case is an offset V such that the recurrent positions z of x_l satisfy |<z-z',V>| <= |z-z'|^2/2 for all pairs ("flat in the direction V").
- Own-label bets repair the bad case if the oscillation of x_l in the direction V has one definite scale r (loss gamma r, gain s r per oscillation, gamma << s).
- They do NOT repair it if x_l, seen along v_l, is a random walk with steps r -> 0 and the lost steps are mainly the steps against V: every strategy that uses x_l alone then has the drift gamma r per step, and the number of steps is ~ r^{-2} (optional stopping).
  Then the activity of the other labels i' outside J is a signal for these steps; using it with weight n/n' (n' labels as a control group) makes the drift 0 on average over J. The fluctuations are not controlled: they are the processes D_i(t) = sum of the steps of x_l at times when i is active, vectors without a bound.
- So a proof for vector values needs a new idea, or there is a counterexample of this random-walk type. If the vector-valued model fails, it would be the first structural reason to expect that Lip(R^d)^{**}-type spaces fail the DPP. I have no example.
## 18:18 UTC. End of the step on vector values; next: NOTE.md and the final report


## 18:20 UTC. The betting method gives a NEW PROOF of Bourgain's theorem for the disc (H^inf(D) has the DPP); what is missing for D^2
- Run Brownian motion B in D from 0 to the exit time tau, X_i(t) = x_i(B_t), stop at the times when some X_i has moved by eta. This is a scalar tree model without overshoot. The function F_J of MODEL-2.md is a bounded random variable, F_J = F_0 + sum of (F_{tau_n}-measurable coefficients) times increments of the X_i.
- E[F_J B_tau^k] = 0 for k >= 1, because x_i(z) z^k is holomorphic (optional stopping). So u_J(xi) = E[F_J | B_tau = xi] is in H^inf(D), |u_J| <= C. NO cut-off problem: the conditional expectation repairs it. Then MODEL-2, Lemma 6 path by path gives (L) for A(D).
- D^2: E[F | B^1_tau, B^2_tau] is in H^inf(D^2) if F(.,w_2) and F(w_1,.) are both of this type (two-parameter tree). With one time parameter (first B^1, then B^2) one gets H^inf for the lexicographic order of Z^2 only. So for the polydisc the question becomes a question about PRODUCTS of two scalar trees. No cut-offs, but no stopping times either.
- Ball: with Brownian motion in C^d the functions z_1 conj(z_2) etc. are not orthogonal to F. The projection fails.
To be written into DISC.md.

## Vector-valued trees, second attempt (time: see the next heading; heuristic, NOT a proof, but better than the attempt of 18:16-18:18)
New ingredient: F_J may depend on the measures v_l, l in J (only its existence is needed). So the player may use the DRIFT of x_l under the probability nu_l = |v_l|/||v_l||.
1. Each label j of J has its own function F_j. Hysteresis with two radii: F_j follows x_j while |x_j| <= 2 kappa ("in"); an "out" phase starts when |x_j| = 2 kappa and ends when |x_j| = kappa. In an out phase F_j follows x_j if no other label is in service at its start; otherwise F_j is frozen (LOST).
   Labels that are not in service have |F_j| <= cap <= eps/n. So the labels j != l need no relaxation at all; for the true label l one needs only: at the start of the LAST out phase of x_l (a fixed time) no other label is in service and |V_l| < cap, V_l = F_l - x_l.
2. Lost phases are macroscopic (displacement ~ kappa), so tiny steps are never lost. This removes the random-walk objection of 18:18. For fixed (w,l) each out phase is lost with probability <= gamma = n M(kappa)/N.
3. Control: in served phases follow with weight 1 + g_k, |g_k| <= s, g_k predictable. V changes by (g_k 1_{not lost} - 1_{lost}) dz_k, z_k = macroscopic positions. Loss and control act on the SAME increments. With g_k = -s sign <grad Phi(V), mu_k>, mu_k = E_nu[dz_k | past],
   the first-order terms are (1_{lost} - s 1_{not lost}) |<grad Phi(V), mu_k>|: good on average for every potential Phi if gamma << s, in all directions at once.
4. Second-order terms (noise (s^2 + 1_{lost}) |dz_k|^2) are paid by the drift, because z is bounded: sum E <dz_k,e>^2 <= C kappa (sum E |<mu_k,e>| + kappa) for every unit vector e. For h = 1 (real scalars) this closes. For h >= 2 the potential Phi must be adapted to the directions in which z moves little
   (quadratic form = John ellipsoid of the zonotope sum [-mu_k,mu_k] of a time window), and the window is not known in advance. This is the open point.
5. Dual form of the control problem for a fixed J: min over predictable |g| <= s of E_nu |V_end| = sup over |phi| <= 1 of sum_k E_nu[-1_{lost} m_k(phi) - s 1_{not lost} |m_k(phi)|], m_k(phi) = E_nu[<phi,dz_k> | past].
Even if this works it is only the tree model with vector values; for Lip(R^d) the smooth cut-offs remain.
## 18:31 UTC. (continued below)
- Simplification found after 18:31. Labels not in service only need |F_j| <= eta. So for the true label l nothing has to be relaxed at the end: it is enough that x_l is FOLLOWED in its last out phase. This gives a clean control problem, which would settle vector-valued trees (sketch of the reduction in items 1-3 above; not written out):
  PROBLEM (*). Let 0 < kappa < eta, h >= 1. nu = probability on the branches of a finite tree, z_k = adapted sequence in R^h with |z_k| <= 2 kappa, T(w) = last time. L_J = random predictable set with P_J((k,w) in L_J) <= gamma for all (k,w).
  Are there predictable psi^J with 1_{L_J} <= psi^J <= 1 (small negative values may be allowed), |sum_{k' <= k} psi^J_{k'} (z_{k'+1} - z_{k'})| <= eta for all k and w, and E_J E_nu psi^J_T <= eps(gamma; kappa, eta, h), where eps -> 0 as gamma -> 0?
  h = 1 with steps >= kappa: I expect yes (betting on the oscillations of z itself; not written out). h >= 2: open; difficulty = directions in which z moves much less than in the others (flat directions). A convexity argument with the value function of the control problem gives the gain and the loss with the same derivative, but no comparison of the two at kinks.
## 18:33 UTC. End of the mathematical work; final checks and report

## 18:39 UTC. New task from the coordinator: a short note on the betting argument
- Order (stamp 18:46): mathematical work on P035 ends; write an amsart note "A betting argument for the Dunford-Pettis property", work file /home/ubuntu/work/build/p035/p035-betting-dunford-pettis.tex (outside the repository).
- First complete version 20:45, with the auditor's fixes 22:15, final 23:00 UTC. Literature check for Corollary 3 and for probabilistic proofs of the DPP of H^inf. Sheet text (three sentences) at the end of SHEET-TEXT.md.
- MODEL-2.md, DISC.md and LOCAL-FORM.md (Sections 1-2) are frozen in audit-betting/; I do not change these files any more.
- /tmp/sim (toy simulation of the betting rule, 4 runs: |V| <= eps at the end in all runs, max |F| <= 4.3) deleted; it was a sanity check only.

## 18:43 UTC. Literature check for the note (web search and full texts; what each source says)
- DPP of H^inf(D): Bourgain, Acta Math. 152 (1984), Cor. 5.4: "(i) H^inf and its duals are DP-spaces. (ii) The odd duals of H^inf are weakly complete" (via: every ultrapower of L^1/H^1_0 has the DPP; tools: Theorem 0.4 = local form of the minimum norm lifting, Havin type lemma, outer functions; "we don't know of extensions to ... polydisc- and ball-algebra's").
  No probabilistic proof of the DPP found. Related: P. F. X. Mueller, Pacific J. Math. 169 (1995), no. 1, 161-171: probabilistic proof of Bourgain's analytic partition of unity (holomorphic martingales, stopping times, Doob projection, but with Havin's lemma); book Hardy Martingales (CUP 2022): only the preview could be read, the contents list no section on the DPP of H^inf.
  w*-Dirichlet algebras: Wojtaszczyk, Studia Math. 64 (1979), Theorem 1.4: L_1(mu)/H_inf^perp has the DPP. So for the lexicographic half plane the DPP of the PREDUAL of H^inf is known; for H^inf itself no statement found.
- Lipschitz side: Mason, arXiv:2609.28842 (F(R^n) has the DPP); Hamad, hexagon 2612.05193v1 (F(X), X Banach); Aliaga-Nous-Petitjean-Prochazka, Studia Math. 260 (2021), arXiv:2004.14250, Cor. 2.10 (compact reduction). Nothing found on the DPP of F(M) or Lip_0(M) for diamond or Laakso graphs and their limits.
- Diamond and Laakso graphs: Dilworth-Kutzarova-Ostrovskii, Canad. J. Math. 72 (2020) and Positivity 25 (2021): F(D_n), F(L_n) are not uniformly isomorphic to l_1^N, d_BM >= (3n-5)/8 for L_n. Dilworth-Kutzarova-Ostrovskii-Speckhofer, arXiv:2609.31542 (unrefereed, proofs generated by an AI model, as the authors say): L_1/[h_I : I in A] has cotype 2.
  Dilworth-Johnson-Kutzarova-Ostrovskii-Speckhofer, arXiv:2612.21110 (unrefereed): transportation cost spaces of all graphs with the "equal-path condition" have cotype 2 uniformly; Lemma 3.2: these are the graphs made from edges by series and parallel composition with equal lengths. This is a class for which the method of DISC.md gives (L) without overshoot constants.
- Martingale side: Pham, arXiv:2611.29017 (unrefereed): L^1_W has the DPP iff W is spanned by rank-one matrices; in the scalar case always. This is the L^1 side, not the L^inf side of our tree models.

## 19:11 UTC. First complete version of the note (18 pages)
- BLIND-BETTING.md was not opened. Its result (blind reconstruction of (A) and (B)) and the hint are known to me only from the coordinator's message of 19:06. The by-products (all duals, F(V)) have their own proof in the note: Prop. 6(ii), local reflexivity.
- Numbers in the PDF: Thm 1 L_1/Y_A (Haar quotients), all duals. Thm 2 F(V), Lip_0(V), all duals, V = increasing union of equal-path graphs. Thm 3 (Bourgain) disc. Thm 4 lexicographic half plane. Prop 6 property (L). Lemmas 7, 8. Prop 9 criterion. Lemma 10 + Prop 11 strategy.
  Thm 12 trees with overshoot constant. Cor 13 l_inf-sums. Remark 14 infinite trees. Lemma 15, Cor 16 recursive graphs. Remark 17 an overshoot condition is necessary. Remark 18. Thm 19 continuous martingales. Lemma 20. Thm 21 simple binary trees, no overshoot constant. Prop 22 equal-path graphs. Prop 23 ball. Prop 24 polydisc.
- NEW, not in the frozen files, checked only by me: Thm 21, Thm 1, Prop 22, Thm 2 beyond the recursive graphs, Remark 14, the example in Remark 18, the diamond graph with countable branching. From DISC.md in a simplified setting: Thm 19, Thm 3, Thm 4, Prop 23, Prop 24.
- Page numbers of Bourgain's paper: Studia Math. 77 (1984), no. 3, 245-253 (zbMATH; the first page has no printed number, the second one is 246). The DOI contains 246-253.

## 19:33 UTC. Version 2 of the note: changes after AUDIT-BETTING.md (order of the coordinator, 19:26)
- Work file: 19 pages, sha256 0b3873be... (.tex). Version 1 (601baee3...) is frozen in audit-note/ and is being audited. Complete list of the 18 changed places with old and new text: /home/ubuntu/work/build/p035/changes/CHANGES-v1-v2.md. All numbers of statements and equations are unchanged.
- F1: the false half sentence of MODEL-2, 7.3 was not in the note; a paragraph on the completion of V (topological dimension 1, Hausdorff dimension 2 and log 6/log 4) is added after Cor. 16. F2: X^circ is defined with continuous versions, so no right-continuous filtration is needed; half a sentence added. F3: the note has the complete proof of Thm 4; it is not claimed as new. F4, F5: entered.
- Sources read today at the cited places: Castillo-Gonzalez, Acta Univ. Carolin. Math. Phys. 35 (1994), no. 2, p. 7, Question 1(a); Cheeger-Kleiner, arXiv:1312.5227v1, Cor. 2.16 (its axioms need uniformly bounded degrees, so it covers graphs of Laakso type, not the diamond graphs; the note gives the short argument for all Gamma);
  Dilworth-Kutzarova-Ostrovskii, arXiv:1807.03814, Lemma 6.1 and proof of Thm 6.5 (projection constants of Lip_0(D_n) >= (2n+1)/3), arXiv:2007.07949, Thm 16 (>= (3n-5)/8 for the Laakso graphs); Pham, arXiv:2611.29017v1, Thm 5.2.
- MODEL-2.md, DISC.md, LOCAL-FORM.md stay unchanged (frozen); F1-F5 are entered only in the note.

## 20:23 UTC. Version 3 of the note: fixes of AUDIT-NOTE.md (order of the coordinator, his clock 20:32)
- Work file: 19 pages, sha256 a841ebe5... (.tex), 498c1694... (.pdf). Copies: old/v2.tex, old/v3.tex. Entered: N1, N2, N3 (long version), N5, N8, N9, N11-N18; 16 changed places with old and new text in /home/ubuntu/work/build/p035/changes/CHANGES-v2-v3.md. All numbers of statements and equations are unchanged (62 labels compared).
- N1: Prop. 24 was false as written in version 2 (the definition of "analytic" allowed integrands with int |a|^2 < infinity only almost surely; counterexample of the auditor). With E int |a|^2 ds < infinity the proof is complete. N2: the last conclusion of Remark 17 now cites Prop. 6(iv) and speaks about the finite l_inf-sums.
- N3 checked by me: (a) 1_Q f stays in C_A if int_Q f = 0, so f -> gf + C_A has rank <= 1 for g = 1_Q and is compact for all g; (b) e -> w*-lim E_K e and L_1/Y_A -> C_A^* transfer the DPP of C_A^* to L_1/Y_A; (c) the same for F(V), V as in Cor. 16, with the functions on V for which x_f extends continuously to the boundary of the tree. So the DPP of L_1/Y_A and of F(V) themselves is a consequence of Bourgain 1984; for the duals we see no such way.
- Deviations from the auditor's text (4 places): N3 (two half sentences more; uniform sentence on AI for the four papers with such statements), N5 (Theorem 1 of Bo81 is named), N18 (terms explained, O(r) estimate and mass distribution principle named), entry [Sa98] (editors).
- Sources read at the cited places: Saccone, MSRI Publ. 33, definition of strongly tight subspaces and Theorems 2.7-2.9 (stated for closed subspaces of C(K)); Bourgain, Proc. AMS 81 (1981), Theorem 1, Theorem 5, Section 4 Remark 1 (text of an OCR copy); Dilworth-Kutzarova-Ostrovskii, arXiv:2007.07949, Theorem 24; the statements on AI in Ha26, DKOS26, DJKOS26, Ph26 (none found in Ma26). First page of Studia Math. 77 checked in the scan: 245.
- SHEET-TEXT.md: one sentence added to the second remark because of N3. The abstract of the note has no claim of novelty and is unchanged.
- Open: comparison of the changed lines by the auditor; result of the blind reconstruction of Theorems 1 and 2 (only for the Provenance); audit sentence in the sheet text; final version 23:00 UTC.

## 20:39 UTC. Preparation of the final version (order of the coordinator, his clock 20:41)
- AUDIT-NOTE.md, final verdict of 20:33 UTC: version 3 (a841ebe5...) is VALID; one change of wording recommended (N19, sentence on AI systems in l. 115: it was unfair to the authors of DJKOS26 and Ph26, who write that they checked their texts). N19 is right and is entered in the final version.
- Second reconstruction (Theorems 1 and 2, all duals, real and complex scalars): complete according to the coordinator's message; I have not opened BLIND-NOTE.md. New sentence in the Provenance; the heading "Blind reconstruction" is now "Reconstruction from the statements and a hint"; the list of results that were not reconstructed is shorter; "A second AI agent" in the audit paragraph is now "A further AI agent".
- Changed lines against version 3: 115, 674, 678, 680, nothing else. Script: /home/ubuntu/work/build/p035/changes/apply_v4.py. Ready variants with lists of changes and SHA256SUMS.txt: /home/ubuntu/work/build/p035/final/. The work file is still version 3.
- Open question to the coordinator: the list of cloud agents shows only one agent for a reconstruction in this target; it was created at 17:58 UTC, before the first reconstruction was finished (19:00). If it made both reconstructions, "another AI agent, which saw only ... one paragraph" is not accurate, because it had seen the first hint and its own first proof. Variants: same / other / neutral.
- I read the complete text once more from the first to the last line (statements, proofs, constants in Section 3): no error found.
- SHEET-TEXT.md: the sentence on the audit and on the second proof is entered word for word, without comment line; the sentence before it now says that the two statements are Theorems 1 and 2 of the note, because the remark also mentions theorems of Bourgain and Pham, which were not part of the second proof.

## 20:51 UTC. Final version in place (answer of the coordinator, his clock 21:00)
- Answer: "other". First reconstruction (Corollaries 13 and 16) by bc-ec1c17d9, second one (Theorems 1 and 2) by bc-f57dac88. The auditor found the same two numbers in the first lines of the two files. (My guess of 20:39 came from the titles in the list of agents; the title of bc-ec1c17d9 belongs to another task.)
- AUDIT-NOTE.md, 20:50 UTC: the second proof is VALID, complete and right (Section 12); the first reconstruction, too (12.7); the variant other-read is VALID (12.6). So the condition of the coordinator is fulfilled, and other-read is now the work file:
  tex bf7f38078d503433134202c162386214dd685258c6115469ae517ee88d58f613
  pdf f429f1b604e6331a741160e71ada47aa405b5dd67d435a40385deef6267e23fa (19 pages, no warnings; a fresh compilation gives the same text)
  Version 3 is kept in old/v3.tex and old/v3.pdf.
- OPEN, decision of the coordinator: N20 (auditor, wording of line 678). The task of the second agent also contained a list of points to be checked, so "saw only ... one paragraph" is not quite exact; and the auditor has read both reconstructions. I recommend N20. It is not entered, because the coordinator wants his sentence word for word. Ready: final/other-read-N20/ (tex 5e85d03b..., identical with the auditor's file; pdf aedc205b...). The auditor proposes the corresponding change for the last sentence of the second remark in SHEET-TEXT.md: "... another AI agent that was given the statements and the main ideas, but not the proof, proved the two theorems again."
- I have not opened BLIND-NOTE.md or BLIND-BETTING.md; what I know of them is from the coordinator and from AUDIT-NOTE.md.

## Later (note of the coordinator, 22 December 2026)
- N20 was entered. The paper in `papers/` is the variant other-read-N20 (tex 5e85d03b...). The sheet and SHEET-TEXT.md have the corresponding sentence.
