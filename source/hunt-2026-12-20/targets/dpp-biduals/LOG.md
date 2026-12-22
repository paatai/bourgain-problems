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
