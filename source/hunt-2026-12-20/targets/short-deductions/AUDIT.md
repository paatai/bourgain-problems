# Batch audit of the short deductions D1 to D6 and D8

> Coordinator's note, 22 December 2026: this audit was stopped by the platform after the sections D1 and D8. D2 to D6 were not
> audited, and nobody continues them. Only the two finished sections below may be used.

Auditor: independent hostile audit, 22 December 2026. AI-generated, not checked by a human.
Input: `CONSTRUCTOR.md` in this folder (version of 07:30 UTC). Only the parts marked OWN DEDUCTION and the item D8 are audited.
Order of work: D1, D8, D2, D3, D4, D5, D6. D7 (P213) was withdrawn by the coordinator and is not evaluated.
Helper scripts: `audit/`. Downloads: `refs/` (not committed). Every source cited below was opened and read at the cited place
unless the text says "not opened". "Refereed" means published in a refereed journal; arXiv-only texts are marked.

---

## D1 (P291): the resolvent bound on {|Im zeta| >= delta} fails on the square T^3 and T^4

### D1.1 Statement in my own words

Notation: T^n = R^n/(2 pi Z)^n, Delta e^{ik.x} = -|k|^2 e^{ik.x}, p = 2n/(n+2), q = p' = 2n/(n-2), r_n(E) = #{k in Z^n : |k|^2 = E},
R(zeta) = (Delta+zeta)^{-1}, P_E = projection onto the span of the e^{ik.x} with |k|^2 = E.

**Theorem D1.** Let n = 3 or 4 and let delta > 0 be arbitrary. Then sup over E = 1, 2, 3, ... of ||R(E + i delta)||_{L^p -> L^q} is infinite. So there is no C with
||u||_q <= C ||(Delta+zeta)u||_p for all smooth u and all zeta with |Im zeta| >= delta. More precisely, for every n >= 3 there is c_n > 0 with
||R(E+i delta)||_{p->q} >= c_n delta^{-1} r_n(E) E^{-(n-2)/2} for all E >= 1 with r_n(E) > 0 and all delta > 0.

The statement in CONSTRUCTOR.md is correct. The hypothesis there is "for all zeta = E + i delta, E = 1, 2, 3, ...", which is weaker than the bound on the whole region, so the conclusion is what is needed.

### D1.2 The question at the source, side by side

- Sheet P291: "Dos Santos Ferreira-Kenig-Salo question: uniform L^{2n/(n+2)} -> L^{2n/(n-2)} resolvent bounds on the region |Im zeta| >= delta".
- Dos Santos Ferreira, Kenig, Salo, Forum Math. 26 (2014), arXiv:1112.3216, remark after the main theorem (operator Delta_g - z, so z = -zeta): "The question of whether the estimates hold for a larger set of values of the spectral parameter z, for instance
  {z in C \ R_- : |Im z| >= delta when Re z < 0 and |z| > delta when Re z >= 0} remains open."
- Bourgain, Shao, Sogge, Yao (BSSY), Comm. Math. Phys. 333 (2015), arXiv:1204.3927, (1.5): R_opt = {|Im zeta| >= delta} together with {|zeta| >= delta, Re zeta <= delta}, n >= 3, any compact (M,g); delta > 0 is fixed and the constant may depend on it.
- Theorem D1 refutes the bound already on the horizontal line Im zeta = delta, which lies in both regions. It answers the question as asked, for (M,g) = square T^3 and T^4, in the negative.

Normalization. BSSY use T^n = R^n/Z^n with eigenvalues 4 pi^2 |k|^2. A dilation x -> 2 pi x changes zeta by the factor 4 pi^2 and both norms by fixed powers of 2 pi. Since the claim is for every delta > 0, nothing changes.

### D1.3 Step-by-step check

1. (Delta+zeta) f = i delta f for zeta = E + i delta and f = sum_{|k|^2=E} e^{ik.x}. **OK** (every frequency has -|k|^2 + E = 0).
2. ||f||_q <= C delta ||f||_p <= 2 pi C delta ||f||_2 = C delta (2 pi)^{1+n/2} r^{1/2}. **OK.** Hoelder on a space of measure (2 pi)^n with 1/p - 1/2 = 1/n gives the factor 2 pi; Parseval gives ||f||_2 = (2 pi)^{n/2} r^{1/2}.
3. For |x| <= E^{-1/2} one has |k.x| <= 1, so f(x) = sum cos(k.x) >= r cos 1 > r/2. **OK.** So c = 1 is allowed; the ball of radius E^{-1/2} <= 1 < pi embeds in the torus.
4. ||f||_q >= (r/2) omega_n^{1/q} E^{-n/(2q)} and n/(2q) = (n-2)/4. **OK.**
5. Together r_n(E) <= C_n (C delta)^2 E^{(n-2)/2} for all E. **OK.** (With the TT* argument of D1.4 one gets the first power of C delta.)
6. n = 4: r_4(E) = 8 sigma(E) for odd E (Jacobi), and sigma(E)/E >= prod_{p | E}(1+1/p) is unbounded along E = 3.5.7...p_k. **OK.** Rechecked by direct counting for all odd E <= 3000.
7. n = 3: Hurwitz's formula r_3(m^2) = 6 prod_{p^a || m, p odd} [sigma(p^a) - (-1)^{(p-1)/2} sigma(p^{a-1})]. For m a product of different primes p = 3 mod 4 each factor is (p+1)+1 = p+2, so r_3(m^2)/m = 6 prod(1+2/p), unbounded because sum_{p = 3 mod 4} 1/p diverges. **OK.**
   The formula is quoted in this form, with the references to Hurwitz (1907) and to the complete proof of Olds (1941), in D. Ye, Integers 14 (2014), #A52, Theorem 1.1, in S. Cooper, H. Y. Lam, J. Number Theory 133 (2013), Theorem 1.1, and in Z.-H. Sun, arXiv:1601.06378, (1.12). (I read these three; I could not open Olds.) Rechecked by direct counting for all m <= 400.
8. "For n >= 5, r_n(E) has the exact order E^{(n-2)/2} and this obstruction disappears." **OK**, with the precise meaning: only the counting obstruction disappears. It is no evidence for a positive answer when n >= 5.

Constant for small delta: it plays no role. The lower bound is c_n delta^{-1} sup_E r_n(E) E^{-(n-2)/2}, which is infinite for every fixed delta. Even a slowly growing threshold is excluded: |Im zeta| >= delta(Re zeta) with delta(E) = o(loglog E) fails on both tori, because r_3(m^2)/m and r_4(E)/E exceed c loglog E for infinitely many E (for n = 3 take m = the product of the primes p <= y; the factors are 1 for p = 1 mod 4 and 1+2/p for p = 3 mod 4, so the product is of the order log y ~ loglog m).

Computations: `audit/d1_check.py`, output `audit/d1_check.out` (written from scratch, exact integers): items 6 and 7, the growth of both ratios, the local densities used in D1.5, and the exact value of ||f_E||_6/||f_E||_2 on T^3 for m <= 21, which is between 0.58 and 0.75 times (r_3(E)/E^{1/2})^{1/2}. So the lower bound in step 4 has the true order in this range.

### D1.4 The general set-up for P291 on the square torus (checked; also for the audit of the stronger result)

(a) *Resolvent bound implies projection bound.* For delta > 0 and E in N put T = (i/2)(R(E+i delta) - R(E-i delta)). On e^{ik.x} with |k|^2 = m it is multiplication by delta/((E-m)^2+delta^2) > 0. So T >= delta^{-1} P_E as positive commuting operators, P_E = delta^{1/2} T^{1/2} P_E, and by TT*
   ||P_E||_{2->q}^2 = ||P_E||_{p->q} <= delta ||T||_{p->q} <= delta max_{+-} ||R(E +- i delta)||_{p->q}. (The two norms are equal, by complex conjugation.) No constant is lost and no property of the torus is used except that E is an eigenvalue.

(b) *Projection bound implies resolvent bound.* Suppose A = sup_E ||P_E||_{2->q}^2 < infinity. BSSY Theorem 1.3 (refereed; proof read) says: if 0 < eps(la) <= 1 decreases to 0 and eps(2 la) >= eps(la)/2, then ||sum_{|la-la_j|<=eps(la)} E_j||_{p->q} <= C eps(la) la for la >= 1 if and only if ||u||_q <= C ||(Delta+(la+i mu)^2)u||_p for la >= 1, |mu| >= eps(la).
   Take eps(la) = a/la with a = min(delta/2, 1). A window | |k| - la | <= a/la contains at most 4a+1 values of |k|^2, so the projection norm is <= (4a+1)A = C eps(la) la. If zeta = (la+i mu)^2, la >= 1 and |Im zeta| = 2 la|mu| >= delta, then |mu| >= delta/(2 la) >= eps(la). The remaining part of the region (la < 1, so Re zeta < 1) lies in the region of the theorem of Dos Santos Ferreira, Kenig and Salo, BSSY (1.4), with delta' = min(delta, delta^2): if Re zeta >= delta' then (Im zeta)^2 >= delta^2 >= delta' Re zeta; if Re zeta <= delta' then |zeta| >= delta >= delta'.
   A small misprint in BSSY: the sentence before their (1.14) has eps(Re zeta) where eps((Re zeta)^{1/2}) is meant; the displayed inequality (1.14) is the precise statement.

(c) *Consequence.* For the square T^n, for every n >= 3 and for every delta > 0 (so the answer does not depend on delta), the question of Dos Santos Ferreira, Kenig and Salo is **equivalent** to
   sup_E ||P_E||_{L^2 -> L^{2n/(n-2)}} < infinity, the eps-free discrete restriction bound for spheres at the critical exponent. The same holds on every rational torus (values of the form in (1/M)Z). The sheet states this equivalence "per the cataloger" for n >= 5; it is correct and holds for all n >= 3.
   So for a negative answer it is enough to find E_j and functions g_j = sum_{|k|^2=E_j} a_k e^{ik.x} with ||g_j||_q/||g_j||_2 -> infinity; for the kernel f_E alone one needs ||f_E||_q^2/||f_E||_2^2 -> infinity.

(d) *Limits of the counting argument.* Step 4 of D1.3 gives ||P_E||_{2->q}^2 >= c_n r_n(E) E^{-(n-2)/2}. For n >= 5 the right side is bounded above and below on the square torus. For all flat tori of dimension n >= 5 the counting condition N(la+1/la)-N(la-1/la) = O(la^{n-2}) holds, by F. Goetze, Invent. Math. 157 (2004), 195-226, Theorem 1.1 (relative error O(r^{-2}) for every positive definite form in d >= 5 variables; read in the preprint SFB 343, 00-103).
   So BSSY's necessary condition never excludes a flat torus of dimension >= 5. An obstruction there must use the whole L^q norm of f_E (the major arcs), not only the peak at 0.

### D1.5 Does the argument exclude more tori? Yes: all rational tori in dimension 3 and 4 (auditor's remark, full proof)

Let Q be a positive definite quadratic form on Z^n; the flat torus R^n/Gamma has the eigenvalues 4 pi^2 Q(k), Q(k) = |B k|^2 the form of the dual lattice. Call the torus rational if Q is proportional to an integral form; rescaling makes Q integral and changes only delta. Steps 1 to 5 hold word by word with |x| <= c_Q E^{-1/2} and give r_Q(E) <= C' E^{(n-2)/2} for all E, where r_Q(E) = #{k : Q(k) = E}. Write Q(k) = k^T A k with an integral symmetric matrix A (multiply Q by 2 if necessary), d = det A, and let p be a prime not dividing 2d.

- *n = 4.* The number of k mod p with Q(k) = 0 mod p is p^3 + chi(p)(p^2-p), chi(p) = (d/p). Let N be the product of the primes p <= y with chi(p) = 1 (not dividing 2d). For X -> infinity the number of k with Q(k) <= X and N | Q(k) is (v+o(1)) X^2 prod_{p|N} p^{-1}(1+(p-1)/p^2), v = vol{Q <= 1}, and there are at most X/N integers E in [1,X] divisible by N.
  So some such E has r_Q(E) >= (v+o(1)) X prod_{p|N}(1+(p-1)/p^2) >= (v/2) E prod_{p|N}(1+(p-1)/p^2). The product is unbounded as y -> infinity, because sum_{chi(p)=1} 1/p diverges (Dirichlet; chi may be trivial).
- *n = 3.* For a not divisible by p the number of k mod p with Q(k) = a is p^2 + (-da/p) p. Choose a_p with (-d a_p/p) = 1 for every p <= y not dividing 2d, let N be the product of these p and a the class mod N with a = a_p mod p. The number of k with Q(k) <= X, Q(k) = a mod N is (v+o(1)) X^{3/2} prod_{p|N} p^{-1}(1+1/p), and there are at most X/N+1 integers E <= X in the class. So some E <= X has r_Q(E) >= (v/2) E^{1/2} prod_{p|N}(1+1/p), and the product is unbounded (Mertens).

So **the bound on {|Im zeta| >= delta} fails for every delta > 0 on every rational flat torus of dimension 3 and 4.** (The two residue counts were checked by computer for four sample forms, p <= 13.)

*Residual set.* For fixed C, delta the set of forms Q for which some trigonometric polynomial u and some zeta with |Im zeta| = delta violate ||u||_q <= C||(Delta_Q+zeta)u||_p is open (both sides are continuous in Q for fixed u, zeta) and contains all rational forms, which are dense. By Baire's theorem the bound fails for every delta > 0 on a dense G_delta set of flat tori in dimension 3 and 4. This says nothing about almost every torus.

### D1.6 Verdict: VALID WITH MINOR FIXES

The proof is complete and correct. Fixes (presentation only):
1. Say that the result is a corollary of BSSY Theorem 1.2 (with tau_k = E_k^{1/2}, eps(tau) = delta/tau, their hypothesis is exactly r_n(E_k) E_k^{-(n-2)/2} -> infinity) plus classical number theory. BSSY only write that the necessary condition "appears to be an almost impossibly strong condition"; they do not say that it fails on T^3 and T^4. The direct proof in D1 is shorter than theirs and self-contained.
2. Give the constant in the point-focusing step (|x| <= E^{-1/2}) and the normalization (4 pi^2 against 1).
3. Give a reference for Hurwitz's formula (Ye, Integers 14 (2014), #A52, Theorem 1.1, or Olds, Bull. Amer. Math. Soc. 47 (1941)).
4. State the result for all rational tori (D1.5), not only for the square ones.
5. For n >= 5 write "this obstruction disappears", never "so the bound is likely".

### D1.7 Novelty

Search: all works citing BSSY (58 in OpenAlex), Dos Santos Ferreira-Kenig-Salo (45) and Hickman (17), union 75 titles read, the TeX of about 25 of them searched for "torus", "lattice", "resolvent"; web and arXiv searches. **No text states that the bound on |Im zeta| >= delta fails on T^3 or T^4.** But the mechanism is known, so the result must be presented as an observation:
- Bourgain, Rudnick, GAFA 22 (2012), arXiv:1105.0018, (8.6) and the last remark of Section 9: there are arbitrarily large E with #{xi in Z^3 : |xi|^2 = E} >> E^{1/2} loglog E, and therefore "one can not hope for uniform L^4-restriction bounds" (on surfaces in T^3). Same obstruction for a different norm.
- D. Pezzi, arXiv:2603.10927 (2026, unrefereed), Section 1.4: the same point-focusing computation; "When d = 2, 3 or 4, we have a factor of C_eps N^eps"; Section 3: "such a factor is necessary in L^p estimates because the lower bound for the number of lattice points on spheres in low dimensions has such a factor".
- J. Hickman, Math. Res. Rep. 1 (2020), arXiv:1907.08131: Conjecture 2 is stated for |mu| >= la^{-1+eps} and he notes that eps = 0 is the question of Dos Santos Ferreira, Kenig and Salo; he does not say that it fails.
- P. Germain, S. L. Rydin Myerson, D. Pezzi, arXiv:2508.05573 (unrefereed), in the statement of Conjecture B on T^3: "The subpolynomial loss la^eps might be superfluous if p < infinity". The point-focusing computation refutes this for every 6 <= p < infinity: ||f_E||_p/||f_E||_2 >= c (r_3(E)/E^{1/2})^{1/2} la^{1/2-3/p} with la = E^{1/2}, so a loss of at least (loglog la)^{1/2} is necessary on the square T^3. (Pezzi's later paper, quoted above, has the correct statement.)

### D1.8 Relevance

**Partial progress** (a negative answer in some of the cases that the sheet lists as remaining). The sheet's "What remains" reads "tori (and any manifold with sharp spectral counting in windows of width 1/lambda)".
- Settled, answer NO for every delta > 0: the square T^3 and T^4 (D1); all rational flat tori of dimension 3 and 4, and a residual set of all flat tori of these dimensions (D1.5).
- Not touched by D1: all flat tori of dimension n >= 5 (for the square ones the question is equivalent to the eps-free critical discrete restriction bound, D1.4 (c)); almost every irrational torus of dimension 3 and 4; all other manifolds with sharp counting in windows of width 1/la.
- The coordinator reports a stronger result of another worker (square tori of dimension 3 and of every even dimension). I did not read it. If it is correct, D1 for T^4 is contained in it, and D1.5 remains as the statement for non-square rational tori.

### D1.9 Text for the sheet ("Our progress")

"On every rational flat torus of dimension 3 or 4, in particular on the square ones, the bound fails on {|Im zeta| >= delta} for every delta > 0: testing it on the sum of all exponentials with |k|^2 = E gives r_Q(E) = O(E^{(n-2)/2}), the counting condition of Bourgain-Shao-Sogge-Yao (Theorem 1.2), and this is false because r_3(m^2)/m and r_4(E)/E are unbounded (Hurwitz, Jacobi). For n >= 5 this obstruction disappears; there the question on the square torus is equivalent to the eps-free discrete restriction bound for spheres at p = 2n/(n-2)."

---

## D8 (P035): the bidual of C^1([0,1]^n), n >= 2, is not a Grothendieck space

### D8.1 Statement in my own words

A Banach space X is a Grothendieck space if every weak*-convergent sequence in X* converges weakly. E_n = C^1([0,1]^n) with the norm max(||f||_inf, ||d_i f||_inf); real or complex scalars.

**Theorem D8.** For every n >= 2 there is a bounded linear operator from E_n^{**} onto c_0. So E_n^{**} is not a Grothendieck space.

The statement in CONSTRUCTOR.md is correct and precise. (For n = 1, E_1 is isomorphic to C[0,1] and E_1^{**} is a Grothendieck space, so n >= 2 is necessary.)

### D8.2 The question at the source, side by side

- M. Gonzalez, T. Kania, "Grothendieck spaces: the landscape and perspectives", Japan. J. Math. 16 (2021), 247-313 (refereed), arXiv:2102.03838v3, TeX read. Section "Spaces of analytic and differentiable functions": "Let E_n = C^1([0,1]^n) denote the space of continuously differentiable functions on the n-dimensional cube. ... Problem. Let n >= 2. Is E_n^{**} a Grothendieck space? Should the solution be affirmative, E_n^{***} (hence also E_n^*) would be weakly sequentially complete, so that Bourgain's result would have been subsumed."
  It is item 18 of their final list of open problems. The same question: T. Kania, MathOverflow 319944 (2 January 2019), no answer on the page as of 18 December 2026.
- Theorem D8 answers exactly this problem: NO for every n >= 2.
- The sheet P035 asks something else: "DPP of the biduals, and weak completeness of the duals". Problem 18 appears there only as an item under "What remains" ("the Grothendieck property of E_n"), with the two stars lost in the quotation. The Grothendieck property and the Dunford-Pettis property are independent (l_2 has the first and not the second, c_0 the second and not the first), so Problem 18 is no evidence for the status of Bourgain's question.

### D8.3 Step-by-step check

**Step 1 (E_n^{**} onto W^{1,inf}(Q), Q = [0,1]^n).**
1. J: L^1(Q)^{n+1} -> E_n^*, J(g)(phi) = int g_0 phi + sum int g_i d_i phi, is bounded; J*: E_n^{**} -> L^inf(Q)^{n+1} is weak*-weak* continuous and J* phi = (phi, grad phi) for phi in E_n. **OK.**
2. Range of J*. V = {(u, grad u) : u in W^{1,inf}(Q)} is weak*-closed: (u,v) is in V iff int u d_i eta = - int v_i eta for all eta in C_c^inf(int Q) and all i, and these are weak*-continuous conditions. By Goldstine every psi in E_n^{**} is the weak* limit of a bounded net in E_n, so J* psi is in V. **OK.** On the convex set Q, W^{1,inf}(Q) = Lip(Q) with equivalent norms. **OK.**
3. J* is onto V. Extend u to a Lipschitz function on R^n and mollify. The mollifications u_e are bounded in E_n and (u_e, grad u_e) -> (u, grad u) boundedly almost everywhere, so weak* in L^inf. A weak* cluster point psi in E_n^{**} of (u_e) has J* psi = (u, grad u). **OK.**

**Step 2 (Lip([0,1]^n) onto Lip_0(Z^2)).**
4. Restriction to a two-dimensional face is onto (extend g(x_1,x_2) constantly in the other variables). **OK.**
5. The squares exist: c_k = (2^{-k}, 1/2), k delta_k = 2^{-k}/20 (checked in exact arithmetic for k, l <= 40; in general dist(S_k,S_l) >= 2^{-k-1} - (k delta_k + l delta_l) and 3(k delta_k + l delta_l) <= 0.225 * 2^{-k}). CONSTRUCTOR.md does not name them; add this line. **OK.**
6. R f(u) = lim_U delta_k^{-1}[f(c_k + delta_k u) - f(c_k)] exists (bounded by L|u| for k >= |u|_inf), is linear in f, vanishes at 0 and has Lipschitz constant <= that of f. **OK.**
7. R is onto: f(c_k + delta_k u) = delta_k g(u) has constant ||g|| on each grid; between two grids |f(x)-f(y)| <= sqrt2 ||g|| (k delta_k + l delta_l) <= ||g|| |x-y|. McShane extension; f(c_k) = delta_k g(0) = 0, so R f = g. **OK.**

**Step 3 (T: Lip_0(Z^2) -> c_0).**
8. m is a translation-invariant mean on l_inf(Z), so m(h) of a periodic h is the average over a period. r_1, r_2, ... are orthonormal for (h,g) -> m(h conj g): for i < j, r_j is constant on the two halves of its period and r_i has mean 0 on each half. **OK.**
9. Bessel: sum_j |a_j(y)|^2 <= m_x |f(x+1,y)-f(x,y)|^2 <= ||f||^2. m is positive with m(1) = 1, so m(h conj g) is a semi-inner product and Bessel's inequality holds; no measurability or countable additivity is used. **OK.**
10. a_j(y+1) - a_j(y) = m_x[(r_j(x-1)-r_j(x)) d(x)] with d(x) = f(x,y+1)-f(x,y), |d| <= ||f||. The difference r_j(x-1)-r_j(x) has absolute value 2 at two points of each period 2^j, so the bound is 2^{2-j}||f||. **OK** (also for j = 1).
11. Extension to bZ; the shift s is a homeomorphism; a minimal non-empty closed set K with s(K) = K exists (Zorn). Both inequalities pass to bZ by continuity and density (the first for finite partial sums). **OK.**
12. a_j -> 0 pointwise on K; the closed sets {|a_j| <= eps for all j >= J} cover K; by Baire (K is compact Hausdorff) one contains a non-empty relatively open V; the union of all s^i V is open, invariant and non-empty, so it is K by minimality; finitely many translates suffice by compactness. So |a_j| <= eps + R 2^{2-j}||f|| on K for j >= J and sup_K |a_j| -> 0. **OK.** R depends on f and eps; this is harmless.
13. p in K is fixed once and for all, independently of f; T f = (a_j(s^{2^{j+1}} p))_j is linear in f, lies in c_0 by 12 and |(T f)_j| <= ||f||. **OK.**

**Step 4 (T is onto).**
14. Exactly one residue class mod W = 2^{J+5} belongs to p. **OK.**
15. H_j is 2^j-periodic because r_j has mean zero; 0 <= H_j <= 2^{j-1}, constant 1. **OK.**
16. Rows: offsets 2^{j+1} (j <= J), and zero rows at offsets 0, 2^{J+2}, 2^{J+3}, 2^{J+4}, all mod W. For i < j <= J the distance is >= 2^{j+1}-2^{i+1} >= 2^j and |f(P)-f(P')| <= 2^{i-1}+2^{j-1} < 2^j. A zero row is at distance >= 2^{j+1} from a row of type j, and |f| <= 2^{j-1} there. Two different rows of the same type are at distance >= W. On one row the constant is |b_j| <= 1. So f is 1-Lipschitz on the union (for the maximum metric, hence for the Euclidean one). **OK**, also checked by brute force for J <= 4 and all b in {-1,0,1}^J.
17. For y = z mod W: a_j(y + 2^{j+1}) = b_j m(r_j^2) = b_j for j <= J; 0 for J < j < J+4 (zero rows) and for j >= J+4 (2^{j+1} = 0 mod W, the row z). Subtracting f(0,0) changes nothing. So T f = b. **OK.**
18. The image of the unit ball contains every finitely supported b in the unit ball of c_0; so its closure contains the unit ball of c_0 and T is onto (the usual open mapping lemma). **OK.**
19. Conclusion: quotients of Grothendieck spaces are Grothendieck; the unit vectors of l_1 = c_0^* converge weak* but not weakly to 0. **OK.**

Complex scalars: the same proof (McShane for real and imaginary parts). Computations: `audit/d8_check.py`, `audit/d8_check.out` (items 5, 8, 10, 15 to 17 in exact arithmetic).

### D8.4 Verdict: VALID

The proof is complete and I found no gap. Presentation fixes: name the squares (item 5); say that K, p, m are fixed before f; credit Steps 2 to 4 to S. Hamad (see D8.5); correct the sheet's "E_n" to "E_n^{**}".

### D8.5 Novelty: **NOT NEW.** The conclusion was public before this project found it

- **Steps 2 to 4 are Hamad's theorem.** S. Hamad (contributor), "The Grothendieck property of Lipschitz spaces over normed spaces", Hexagon preprint 2612.02454v1, 15 December 2026 (AI-GENERATED text, unrefereed, "None of this contribution has been checked and understood by any human"; read in full). Corollary 3.1: "If M contains an isometric copy of the Euclidean unit square, both Lip_0(M) and Lip_b(M) admit a linear operator mapping the closed unit ball onto B_{c_0}."
  With M = [0,1]^n this is Steps 2 to 4 for Lip_b([0,1]^n) = W^{1,inf}. Only Step 1 is added in D8. (It answers questions of Candido, Cuth, Doucha, J. Funct. Anal. 277 (2019), arXiv:1809.09957, last section, "Is Lip_0(Z^d) a Grothendieck space for each d?", and of Bargetz, Kakol, Sobota, Results Math. 80 (2025), arXiv:2405.09930, Problem 6.4 (3). My check above confirms Hamad's proof.)
- **The full statement has an earlier public record.** Left to Solve, problem mo-319944 (https://lefttosolve.com/p/mo-319944), "Refutation accepted, statement being verified, checked by Lean": pull request 321730 of the repository lefttosolve2/open-math-agents by the user xor2k, opened 19 December 2026, merged 21 December 2026. The formal statement is "for all n the bidual of COne n is Grothendieck", with COne n = the graph of the partial derivatives in C([0,1]^n)^{n+1}, complex scalars; I compared it with the question and it is faithful. The refutation is for n = 2 and has the same four steps as D8 (mollification and weak* cluster points; grids in disjoint squares; a recurrent ultrafilter; interpolation on rows).
  It credits Hamad's note for the lattice argument. I read the statement and the outline of the proof; I did not rerun Lean. The site says that human review of the statement and of its novelty is pending. The passage from n = 2 to n > 2 is the trivial Step 2, item 4.
- Nothing older: the 46 works that cite Gonzalez-Kania (titles read), Kania and Kakol, arXiv:2610.36194, and web searches give no other proof. Gonzalez and Kania write that "it is not known whether the spaces E_n are isomorphic to C(K)-spaces for n >= 2"; this is a slip, the non-isomorphism is classical (Grothendieck, Henkin, Kislyakov; not opened here).

So D8 cannot be listed as a result of this project. It can be cited as known (with the marks "AI-generated", "machine-checked, unrefereed").

### D8.6 Extension to all C^k (auditor's remark with proof; not found in the literature, routine)

**For all k >= 1 and n >= 2 the biduals of C^k([0,1]^n) and of C^k(T^n) have the quotient c_0 and are not Grothendieck spaces.** (For n = 1 they are, since C^k is then isomorphic to C[0,1].) This covers the family C^k(T^d) of Bourgain's paper.

Proof. (1) As in Step 1, C^k(Q)^{**} is mapped into {(d^alpha u)_{|alpha|<=k} : u in W^{k,inf}(Q)}, and every u that is the restriction of a function in W^{k,inf}(R^n) is attained. (2) The map u -> d_1^{k-1} u is bounded from W^{k,inf}(Q) to Lip(Q); compose it with the restriction to a face, with R and with T. This gives a bounded operator Phi: C^k(Q)^{**} -> c_0.
(3) Phi is onto. Let b = (b_1,...,b_J,0,...), |b_j| <= 1, and W, z as in Step 4. Let h_j be the 2^j-periodic function on the line with h_j^{(k)}(t) = r_j([t]) and with all h_j^{(i)}, i < k, of mean zero; then |h_j^{(i)}| <= 2^{j(k-i)}. Let phi in C_c^inf(-1/2,1/2), phi = 1 near 0, and v(x,y) = sum_{j<=J} b_j h_j(x) sum_{l in Z} phi((y-z-2^{j+1}-lW)/2^j).
The strips of different types are disjoint and do not meet the zero rows, because the distances in item 16 are >= 2^j and 2^{j+1}. For |alpha| = k, alpha = (k-a,a): |d^alpha v| <= C_phi 2^{ja} 2^{-ja} = C_phi, independent of J and b. On a row of type j, d_1^{k-1}v(x+1,y) - d_1^{k-1}v(x,y) = b_j r_j(x); on the zero rows v = 0.
Put u(c_l + delta_l w) = delta_l^k chi(w/l) v(w) for l >= l_0, chi a cutoff equal to 1 on [-1,1]^2 and supported in [-2,2]^2 (take the doubled squares disjoint), u = 0 elsewhere. For l_0 = l_0(J) large all derivatives of order <= k of u are bounded by 2C_phi + 1, since the terms with derivatives of chi carry a factor 1/l and the lower derivatives a factor delta_l. For large l, delta_l^{-1}[d_1^{k-1}u(c_l+delta_l w) - d_1^{k-1}u(c_l)] = d_1^{k-1}v(w) - d_1^{k-1}v(0).
So Phi maps a preimage of u to b, and item 18 finishes the proof. For the torus put the squares inside a fundamental domain. QED

### D8.7 Relevance

**Beside the question** for Bourgain's own problem (DPP of the biduals of the ball and polydisc algebras and of C^k): a space with quotient c_0 can have the DPP. It settles the third item that the sheet lists under "What remains" (the Grothendieck property), but this item was settled in public on 19 to 21 December 2026.

### D8.8 Text for the sheet (for "Previous results", not for "Our progress")

"The bidual of C^1([0,1]^n), n >= 2, is not a Grothendieck space (negative answer to Problem 18 of Gonzalez and Kania): it is mapped onto W^{1,inf}([0,1]^n), and Lipschitz spaces over sets containing a square are mapped onto c_0 (S. Hamad, Hexagon 2612.02454, 15 December 2026, AI-generated, unrefereed); a machine-checked refutation for n = 2 is recorded at lefttosolve.com, problem mo-319944 (19 to 21 December 2026). We checked the proof; it extends to C^k for all k >= 1. The Dunford-Pettis property of the biduals is not affected and stays open."

