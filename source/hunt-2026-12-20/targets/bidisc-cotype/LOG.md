# LOG - P047, cotype of A(D^2)^* (constructor, 22 December 2026)

Times are UTC. Stop: 19:00 UTC at the latest.

## 07:09 Start
- Read EXTENSION.md, ATTACK_PROTOCOL.md, the sheets P045, P046, P047, P031, and the earlier sweeps (lit/L15.md, lit/X2.md on P047).
- Known before this attack (from the sweeps):
  - Bourgain, Trans. AMS 286 (1984) 313-337, Section 6, Problem 1: the same two questions; remark: cotype-2 inequality for
    elements sum x_a (tensor) y_a with y_a in a fixed reflexive subspace of A(D)^*.
  - Xu, Illinois J. Math. 37 (1993): L^1(T^d)/H^1(D^d) is a GT space of cotype 2 (dual of the LARGER space Q(T^d)); does not
    decide P047, because A(D^2)^* is a quotient of Q(T^2)^*.
  - Kislyakov 1995: Grothendieck's theorem for the bidisc algebra is open.

## 07:10-08:30 Step 1, openness
Read (place in brackets), downloads in refs/ or in ../tridisc-multipliers/refs/:
- Bourgain, Asterisque 131 (1985) 279-298: the quotation of the sheet; weak sequential completeness of A(D^2)^* is known
  (so no infinite-dimensional c_0; the question is local).
- Bourgain, Trans. AMS 286 (1984) 313-337 (text partly garbled): Section 6, Problem 1; Remark after (5.2); Cor. 4.2, 4.3, 4.6, 4.7;
  Thm 5.1; Lemma 6.5.
- Kislyakov, Algebra i Analiz 7:1 (1995) 62-91: p. 64 (Grothendieck's theorem for the bidisc algebra is "one of the main
  questions", unknown); p. 65 criterion (*) and property (**).
- Kislyakov, survey Algebra i Analiz 3:4 (1991), Section 4.3, and ESI preprint 711, Section 11: there are X_1, X_2 in C(T) with
  X_i^* GT of cotype 2 such that the injective tensor product of X_1, X_2 contains a complemented l_1. So the dual (a projective
  type tensor product) contains c_0, and no purely formal argument "GT cotype 2 is stable under projective tensor products"
  can answer the question.
- Xu, Illinois J. Math. 37 (1993) (web text): L^1(T^d)/H^1(D^d) GT of cotype 2; other space than ours.
- Bourgain-Davis, Trans. AMS 294 (1986) 501-515: direct proof that L^1/H^1_0 has cotype 2.
- arXiv:2609.31542 (unrefereed, proofs AI-generated according to the authors): L_1 modulo a subsequence of the Haar system has
  cotype 2. One-parameter martingale model of our problem.
- arXiv:2612.01294 (draft): Hardy quotients of subdiagonal algebras; does not cover H^infty(D^2).
**Outcome: nothing read settles (a) or (b). Both questions stay OPEN as far as I could see.**

## 08:30-09:45 Step 2, notes A (reformulations; not yet audited line by line)
Notation: Q = Z_+^2, K = double Riesz projection onto -Q, Z = A(D^2)^perp in L^1(T^2) = functions with spectrum outside -Q.
The norm of f in L^1/Z depends only on Kf. Z is a module over H^infty(D^2).
- Weighted projection form (this is what Bourgain-Davis and arXiv:2609.31542 use in one parameter): let w>0, let Pi_w be the
  orthogonal projection of L^2(w) onto the closure of the polynomials with spectrum in -Q, and P_w f = w Pi_w(f/w). Then P_w is
  linear, kills Z and P_w f - f is in Z. If F(eps) are almost optimal lifts of sum eps_j f_j and h = E|F(eps)|, one wants
  int (sum |P_w f_j|^2)^{1/2} <= C int h for some majorant w >= h, int w <= C int h.
  If w = |W|^2 with W cyclic in H^2(D^2), then P_w f = W K(f/W).
- "Claim p>1": if 1<p<infty, G in L^p(T^2; L^1(Omega)) and KG = sum eps_j F_j, then
  ||(sum|F_j|^2)^{1/2}||_p <= C_p ||G||_{L^p(T^2;L^1_eps)}. Route: Bourgain-Davis in x (gives R_-^x G in L^p(L^q_eps), q<1), then a
  sharp-function argument in y for functions a(y,eps) in L^p(L^q_eps) whose Riesz projection is a Rademacher sum (outer
  truncation tau with |tau| = min(1,t/|a|), S = R_-(tau a) + R_-((1-tau)S), Khintchine-Kahane, subharmonicity).
  Note: K itself is NOT bounded from L^2(L^1_eps) to L^2(L^q_eps) (it does not map L^1(T^2) to L^0); the Rademacher structure of KG
  is used in an essential way.
- Consequence: cotype-2 inequality for families for which h has a majorant |Phi|, Phi cyclic in H^1(D^2), int|Phi| <= C int h
  (for example product majorants u(x)v(y)).
- Obstacle: a general h in L^1(T^2) has no such majorant.

## 10:00-10:40 Notes B (which weights are bad)
- Test weight: h(x,y) = v(x-y), v = (1/delta) 1_{|t|<delta}. If |Phi| >= h with log|Phi| having spectrum in Q u -Q
  (Phi outer), then averaging log|Phi| over the rotations (x+s,y+s) gives a constant, so int log|Phi| >= log(1/delta) and
  int |Phi| >= 1/delta. So outer majorants fail completely for diagonal strips, although int h = 2.
- For weights v(x-y) the weighted projection Pi_w splits into the projections of L^2(T,v) onto polynomials of degree <= k,
  k >= 0 (orthogonal polynomials on the circle for the weight v), coupled by w^{-k}.
- One band is harmless: C_{[0,N]}(T)^* has cotype 2 uniformly in N (split [-N,0] smoothly into neighbourhoods of the two ends
  with multipliers bounded on L^1 and use L^1/H^1_0 at each end). The same works for boundedly many scales. For the full cone
  the splitting into the two edges is a homogeneous multiplier (isotropic Calderon-Zygmund operator), unbounded on L^1.
