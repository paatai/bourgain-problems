# AUDIT of P291: the resolvent bound on {|Im zeta| >= delta} fails on tori of dimension 3 and of even dimension

Hostile referee (AI), 22 December 2026. Audited text: `CONSTRUCTOR.md` (Theorems 1 and 2, Remarks R1 and R2). My scripts and
outputs: `audit/`. Downloaded papers: `audit/refs/` (not for the repository).

**Verdict: VALID WITH MINOR FIXES.** The proofs of Theorem 1, Theorem 2 and R1 are complete and correct; none of their steps has a
gap. The fixes concern the text around the proofs: who said what before, which printed conjectures are contradicted, and for which
tori the question stays open. They must be made before anything is said in public. The public sentence that I accept is at the
end.

## 1. Claim as stated

Notation: T^n = R^n/Z^n, p = 2n/(n-2), p' = 2n/(n+2); P_k is the projection of L^2(T^n) onto the span of the e(m.x) with
|m|^2 = k; A(zeta) is the best constant in `||u||_p <= A ||(Delta + zeta)u||_{p'}`.

- **Theorem 1.** "Let n = 3 or let n >= 4 be even. Then (i) `sup_{k >= 1} ||P_k||_{L^2(T^n) -> L^{2n/(n-2)}(T^n)} = infinity`;
  (ii) for every delta > 0, `sup_{k >= 1} A(4 pi^2 k + i delta) = infinity`."
- **Theorem 2.** The same "for every rational flat torus R^n/Gamma, that is, when in some basis of the dual lattice Gamma* the
  quadratic form |xi|^2 is a constant times a form with integer coefficients."
- **R1.** sup_{k <= X} ||P_k||^2 >= c (log log X)^{c_n} for large X, with some c_n > 0.
- **R2.** What (i) means for the discrete restriction conjectures as printed by Bourgain, by Pezzi, and by Germain and Rydin
  Myerson.

## 2. Does it answer the sheet's question?

| Sheet P291 | Claim |
|---|---|
| "Dos Santos Ferreira-Kenig-Salo question: uniform L^{2n/(n+2)} -> L^{2n/(n-2)} resolvent bounds on the region \|Im zeta\| >= delta" | "for every delta > 0, sup_{k >= 1} A(4 pi^2 k + i delta) = infinity" (T^n and rational tori, n = 3 or n >= 4 even) |
| What remains: "tori (and any manifold with sharp spectral counting in windows of width 1/lambda)" | a negative answer for these tori |

**What is asked at the source.**

- Dos Santos Ferreira, Kenig, Salo (DKS), arXiv:1112.3216v1; they write Delta_g - z, so z = -zeta. Theorem 1.1: (M,g) compact,
  n >= 3, "let delta in (0,1) be a positive number. There exists a constant C > 0 such that ...". Remark 1.2: "The question of
  whether the estimates hold for a larger set of values of the spectral parameter z, for instance {z in C \ R_- : |Im z| >= delta
  when Re z < 0 and |z| > delta when Re z >= 0} remains open."
- Bourgain, Shao, Sogge, Yao (BSSY), arXiv:1204.3927v3, before (1.5): DKS "also asked whether (1.1) can hold for larger regions
  than the one in (1.4), and in particular if R is the region" (1.5), R_opt = {|Im zeta| >= delta} together with {|zeta| >= delta,
  Re zeta <= delta}. After Theorem 1.2: "for there to be positive results for the problem posed in [11] for a given (M,g), one
  would need that N(la+1/la)-N(la-1/la) = O(la^{n-2}), as la -> +infinity, which appears to be an almost impossibly strong
  condition".

**For every delta or for some delta?** Both papers fix delta > 0 first, and the constant may depend on it. The claim gives failure
for every delta > 0, already on the half-line {s + i delta : s > 0}, which lies in both regions. So the answer is negative in
every reading.

**Is it a natural part of the question?** Yes. As a statement about all compact manifolds the question was answered negatively by
BSSY (Theorem 1.1: Zoll manifolds, for example the round sphere). BSSY then treat it for a given (M,g). The flat torus is their
second example (Theorem 1.4: the region |Im zeta| >= delta (Re zeta)^{1/2-eps_n}), and they add: "It would be interesting whether
for the torus there can be further improvements." The sheet lists tori under "What remains".

**What remains open.**

- Odd n >= 5: the square torus and the other rational tori.
- Almost every irrational torus. On a dense G_delta set of tori the bound fails (fix 4). The positive results that I know at this
  exponent stop at spectral windows much wider than 1/la: la^{-1/2+kappa} for every flat T^3 (arXiv:2508.05573, Theorems 1.1 and
  1.2), and la^{-(n-2)/(2(n-1))+eps} for almost every torus of dimension n (what arXiv:2207.02967, Theorem 1.2, gives at
  p = 2n/(n-2)).
- Other manifolds. In the papers that I read there is no compact manifold for which the bound on R_opt is known to hold.
- The largest region that is possible on T^n.

The claim does not touch the conjectures on the sheets P112 (exponents below 2n/(n-2)) and P113 (with a factor N^eps).

**"Equivalently".** `CONSTRUCTOR.md` proves that (i) implies (ii). The converse, that sup_k ||P_k|| < infinity gives the bound on
R_opt, follows from BSSY Theorem 1.3 with eps(la) = c/la, because a window of width c/la for sqrt(-Delta) contains a bounded
number of values k (details: `targets/short-deductions/AUDIT.md`, D1.4). So the word is right if this reference is given.

## 3. Step-by-step check

1. *Set-up (Section 2).* p and p' are dual; Delta e(m.x) = -4 pi^2 |m|^2 e(m.x); total mass 1. **OK**
2. *Lemma 1, sign.* Im 1/(a + i delta) = -delta/(a^2+delta^2) for every real a, so all terms of Im<u,f> have the same sign, and
   the terms with |m|^2 = k contribute |c_m|^2/delta. **OK**
3. *Lemma 1, duality and density.* P_k g is a trigonometric polynomial, and trigonometric polynomials are dense in L^{p'}, so
   testing against them gives the full norm ||P_k g||_p. Result: ||P_k||^2 <= delta A(4 pi^2 k + i delta), no constant lost. This
   is the argument that BSSY describe before their (1.6). **OK**
4. *Lemma 2.* K_k = P_k K_k and ||K_k||_2^2 = r(k); triangle inequality, Cauchy-Schwarz with weights v_k, sum v_k r(k) = K(0).
   Only k >= 1 occurs, because phi is supported in (1,2). **OK**
5. *Lemma 3 (a).* sum_j phi(jM/X) = (X/M)(I + o(1)) for fixed M. **OK**
6. *Lemma 3 (b), Poisson summation.* I recomputed (3.1), including the factor M^{-n}, the phase e(j.b/M) and the sign in Phi.
   **OK**
7. *Lemma 3 (c).* At x = 0 the terms j != 0 are O(X^{-(n+1)/2}). **OK**
8. *Lemma 3 (d), tails.* For x = l/M + y with y in Q_M and j != l one has |j/M - x|_inf >= |j-l|_inf/(2M). So the other terms sum
   to at most C' X^{-(n+1)/2}, where C' depends on n, phi and M, not on l, y or X. Minkowski's inequality is used on the whole
   torus. **OK**
9. *Lemma 3 (d), exponents.* n/(2p) = (n-2)/4 < (n+1)/2, so the main term M^{-n} X^{(n+2)/4} ||Phi||_p (sum_l |S_M(l)|^p)^{1/p}
   dominates. **OK**
10. *Lemma 3 (e), powers of X and order of limits.* The right side is also of order X^{(n+2)/4}; this is where the critical
    exponent enters. For each fixed M, X -> infinity gives Lambda(M) <= C_n B^2 with C_n = I Phi(0)/||Phi||_p^2, which does not
    depend on M. Only afterwards M grows. No limits are interchanged. **OK**
11. *Lemma 4.* 1/M = u_1/M_1 + u_2/M_2, Chinese remainder theorem, and C_{M_i} is invariant under units. The sum of p-th powers
    over l factorises for every real p, and N_M and M^{n-1} are multiplicative. **OK**
12. *Lemma 5, Gauss sums.* g^2 = (-1/s)s, (4.1), (4.2), the formula for N_s, and N_s - 1 isotropic vectors l != 0. **OK**
13. *Lemma 5 (b), n = 4.* chi = 1, N_s/s^3 = 1 + 1/s - 1/s^2, first factor >= 1. **OK**
14. *Lemma 5 (c), even n >= 6, every odd prime s.* |N_s/s^{n-1} - 1| <= s^{1-n/2} <= 1/9; (8/9)s^{n-1} - 1 >= (4/5)s^{n-1} as
    s^{n-1} >= 243; (s-1)/s >= 2/3; (s^{-(n-2)/2})^p = s^{-n}; (3/5)^p >= (3/5)^3 as p <= 3; (4/5)(3/5)^3 = 108/625 > 1/6;
    2/p >= 2/3 and (1+x)^{2/3} >= 1 + x/2 on [0,1]. Both signs of chi are covered, and so are s = 3 and s = 5. Check by hand for
    n = 6, s = 3: chi = -1, N_3 = 225, 224 vectors l with |S|/N = 0.08 and 504 with 0.04, so Lambda(3) = 1.1469^{2/3}
    (225/243) = 1.0145; the lemma claims only 0.9136. **OK**
15. *Lemma 5 (a), n = 3.* N_s = s^2, because sum_a (a/s)^3 = 0. The classes b = 0 mod s give s^3 solutions mod s^2, each of the
    s^2 - 1 other zeros has s^2 lifts, so N_{s^2} = s^4 + s^3 - s^2. **OK**
16. *Section 5, divergence.* 1/s - 1/s^2 >= 1/(12s) for s >= 3, prod(1 - 1/s^2) >= 1/2, prod(1 + 1/(12s)) >= 1 + (1/12) sum 1/s.
    For n = 3 the moduli s^2 are pairwise coprime, as Lemma 4 needs. **OK**
17. *Theorem 2, reduction and measure.* The coordinates omega_i.x map R^n/Gamma onto T^n and normalised measure to normalised
    measure; another normalisation changes the constants by a fixed factor. Lemmas 1 to 4 use only that q is integral and positive
    definite and that q(ub) = u^2 q(b). **OK**
18. *Theorem 2, diagonalisation and character.* For s not dividing 2D, q is diagonalisable over F_s with all a_i != 0, and
    a_1...a_n = 2^{-n} D (det U)^2. So chi = ((-1)^{n/2} D/s) for even n. l -> U^T l is a bijection, and q* has as many zeros as
    q. **OK**
19. *Theorem 2, n = 4, D not a square.* Primes with (D/s) = -1 must be left out (there Lambda(s) < 1, Section 4), and they are.
    The primes s = 1 mod 4D have (D/s) = 1, and by Dirichlet their sum of 1/s diverges. **OK**
20. *Theorem 2, n = 3, lifting.* q(b_0 + st) = q(b_0) + s(Hb_0).t mod s^2, and Hb_0 != 0 mod s for s not dividing D. **OK**
21. *R1.* With X = M^4 the relative errors are O(M/X), O(M^{-(n+1)}) and O(M^{-3}), uniformly in M; log M_y <= Cy; Mertens. **OK**
    (Write "positive increasing function mu".)
22. *R2, quotations from the three papers.* They stand there as quoted (Section 5.1). **OK**
23. *R2, first item: "it shows that for these n the critical exponent had to be excluded".* Incomplete: the same paper of Bourgain
    says later that the bound fails for q >= 2n/(n-2). **GAP in a remark** (fix 1)
24. *R2, last item: "nor the loss-free conjecture for p != 2d/(d-2)".* Misleading: for d = 3 and 4 that conjecture is false for
    every p > 2d/(d-2), by the elementary argument that also gives Theorem 1 for n = 3, 4. **ERROR in a remark** (fix 2)
25. *Section 8, BSSY's counting condition.* It holds on T^n for even n >= 6 and the bound still fails, so it is not sufficient.
    **OK**
26. *Section 8, odd n >= 5: "The method gives nothing there".* Proved in the text for prime moduli only. True for all moduli: for
    M = s^J the vectors l of exact order s^j contribute O(s^{-j}) (j even) or O(s^{-j-2/(n-2)}) (j odd) to the sum of p-th powers,
    and N_M/M^{n-1} = 1 + O(s^{-(n-2)}) (for s = 2 with other constants). So Lambda(M) is bounded over all M. **OK with one more
    line** (fix 6)
27. *Section 8, irrational tori: "we know of no result in either direction".* Theorem 2 itself gives one. **GAP in a remark** (fix
    4)
28. *Section 1: BSSY's torus theorem.* It is Theorem 1.4, not 1.3. **ERROR (number only)** (fix 5)

## 4. Computations rerun

**The constructor's scripts** `check_sums.py`, `local_factor.py`, `check_limit.py`: rerun, output identical to the `.out` files.

**My own checks.** `audit/run_all.sh` recomputes all numbers below (15 minutes of CPU time; `run_all.sh fast`: the exact part, 2
minutes). I ran all of it a second time: the outputs agree with the stored ones up to rounding.

*Exact arithmetic* (`exact_sums.c`, `exact_lambda.py`, `exact_lambda.out`). S_M(l) is an integer obtained by counting the values
l.b mod M over all b in C_M, not from the formulas. Confirmed exactly: N_s and |S_s(l)| for n = 3 to 8; (4.2) with multiplicities
for n = 4, 6, 8; N_{s^2} = s^4+s^3-s^2 for n = 3; Lambda(15) = Lambda(3) Lambda(5) for n = 3, 4, 6. The inequalities of Lemma 5
hold in all cases computed (as inequalities between rational numbers for n = 3, 4, 6). Values "N_M; Lambda(M)":

| n | M = s | M = s^2 |
|---|---|---|
| 3 | 3: 9; 1.00816. 5: 25; 1.00213. 7: 49; 1.00083 | **9: 99; 1.26504. 25: 725; 1.18197. 49: 2695; 1.13479. 121: 15851; 1.08771** |
| 4 | **3: 33; 1.24538. 5: 145; 1.19023. 7: 385; 1.15269. 11: 1441; 1.10882. 13: 2353; 1.09508** | 9: 945; 1.35817. 25: 18625; 1.25383 |
| 6 | **3: 225; 1.01454. 5: 3225; 1.10096. 7: 16513; 1.04432. 11: 159841; 1.03830. 13: 373321; 1.04546** | 9: 55161; 1.04450. 25: 10090625; 1.12197 |
| 5 | 3: 81; 1.06279. 5: 625; 1.03248. 7: 2401; 1.01995. 11: 14641; 1.00999 | 9: 6723; 1.11866. 25: 393125; 1.05361 |

Bold: the moduli that the proof uses. Three exact values: Lambda(9)^3 = 24251/11979 (n = 3), Lambda(3)^2 = 563/363 (n = 4),
Lambda(3)^3 = 321162241/307546875 (n = 6). For n = 5 the excess Lambda(s) - 1 decays like s^{-5/3}, so its sum over the primes
converges, as item 26 says.

*Theorem 2* (`exact_forms.py`, `exact_forms.out`). Twelve integral forms in 3, 4 and 6 variables, some with mixed terms, D square
and not square: N_s, all S_s(l), the character, the isotropic vectors of q* and N_{s^2} are as claimed. For n = 4 and chi = -1,
Lambda(s) = 0.837, 0.897, 0.926, 0.954 for s = 3, 5, 7, 11, so these primes really have to be left out.

*Direct test of Lemma 3* (`avgkernel.c`). Q_M(X) = ||K||_p^2 / (K(0) sum_k v_k) by quadrature on the torus. The proof predicts
Q_M(X)/Q_1(X) -> Lambda(M).

| n | X | M: ratio found (limit Lambda(M)) |
|---|---|---|
| 3 | 4000 | 9: 1.26504 (1.26504). 25: 1.18318 (1.18197). 225: 1.45302 (1.49524) |
| 4 | 1000 | 3: 1.24537 (1.24538). 5: 1.19030 (1.19023). 15: 1.48175 (1.48228). 105: 1.77915 (1.70861) |
| 6 | 200 | 3: 1.01484 (1.01454). 5: 1.10329 (1.10096). 15: 1.15161 (1.11698) |
| 6 | 400 | 3: 1.01455 (1.01454). 5: 1.10124 (1.10096). 15: 1.12569 (1.11698) |

The agreement is good as long as X/M is large; for M = 225, 105 and 15 (n = 6) X is still too small for the limit.

*Trend for single eigenspaces* (`exact_energy.c`: exact integers by counting; `lpnorm.c`: quadrature, for p = 4 and 6 exact up to
rounding; `tables.out`). E(k) is the p-th power of the L^p norm of K_k, and rho(k) = ||K_k||_p^2/||K_k||_2^2 is a lower bound for
||P_k||^2. A star marks values from quadrature only.

| n | k | E(k) | rho(k) |
|---|---|---|---|
| 4 | 1, 3, 15, 105 | 168, 6048, 368064, 36080640 | 1.62, 2.43, 3.16, 3.91 |
| 4 | 1155, 3465, 10395* | 6914239488, 88877786112, 929453188608 | 4.51, 4.98, 5.23 |
| 4 | 17 primes from 89 to 15031 | | 2.65 to 2.83 |
| 3 | 1, 3^2, 21^2, 63^2, 231^2* | 1860, 1271460, 2277055620, 134838608580, 8000369501220 | 2.05, 3.61, 4.87, 5.59, 5.70 |
| 3 | squares of 9 primes from 5 to 229 | | 2.82 to 3.41 |

So for n = 3 and 4 the growth is visible. **For n = 6 it is not visible in single eigenspaces, and cannot be at this size**
(`n6_model.py`, `n6_model.out`): the predicted growth is like (log log k)^{2/3}. What can be seen at k ~ 1000 is the influence of
the small primes: ||K_k||_3^3 k^3/r_6(k)^3 for k = 1155 = 3.5.7.11 is 1.12 times its mean over primes k of the same size and class
mod 8 (the local factors predict 1.15 for k -> infinity), and a regression over 130 odd squarefree k in [100, 420] gives
0.80 +- 0.06 for a coefficient that should be 1. But rho(1155) = 3.82 is below the value 3.93 to 3.94 of those primes, because
r_6(k)/k^2 is smaller for k = 1155. For even n >= 6 the numerical support is therefore the exact values Lambda(s) and the test of
Lemma 3, not a growth experiment.

*Size of the effect* (`growth.py`, `growth.out`). Lambda(M_y) grows like (log y)^c, c = 1 (n = 3), 3/2 (n = 4), (n-2)/n (even
n >= 6). For y = 10^2, 10^4, 10^7 it is 3.9, 10.6, 24.5 for n = 4 and 1.66, 2.61, 3.78 for n = 6. Already y = 100 means
M_y > 10^36.

*Inside the project.* Theorem 3(b) of `targets/scout-dispersive/P302/CONSTRUCTOR.md` is statement (i) for the square torus. The
arithmetic there is the same, the analysis is different (for even n >= 6: one well chosen eigenvalue and an explicit test
function). According to its audit (Section 4) the constants of the two proofs agree. This is a cross-check of (i), not an
independent idea.

## 5. Literature check

### 5.1 The statements quoted in R2, and what Theorem 1 contradicts

**Bourgain, arXiv:1107.1129v1 = Israel J. Math. 193 (2013), 441-458.** (0.7) and (3.8): uniform bounds for q < 2n/(n-2). (0.8):
the bound C_q E^{(1/2)((n-2)/2 - n/q)} for q > 2n/(n-2). Quoted correctly; the endpoint is excluded; *not contradicted*. But
`CONSTRUCTOR.md` does not mention the text after (3.10): "Recall that for n >= 4 and R a large positive integer
|RS^{(n-1)} \cap Z^n| ~ R^{n-2}. (3.10) Thus Corollary 4 provides for any p = 2n/(n-1) an explicit construction of an 'almost'
Lambda_p-set which is not a Lambda_q-set for q >= 2n/(n-2)." This asserts (i), with the endpoint, for all n >= 4, also odd n. No
proof is given, and the reason given (the number of points) proves it only for q > 2n/(n-2).

**Bourgain's conjecture at the endpoint** has the factor N^eps. Bourgain and Demeter, arXiv:1205.2414, print it for p >= 2n/(n-2)
with N^eps and add: "It is conjectured in [3] that for the critical index p_c := 2n/(n-2) one has M_{p_c,2,n}(lambda) <~ N^eps."
*Not contradicted.*

**Pezzi, arXiv:2603.10927, Conjecture 1.1** (v2 of 6 April 2026; e_N is an eigenfunction of sqrt(-Delta) on the square torus with
frequencies |k| = N): for p >= 2 and d >= 2, "||e_N||_p <~_eps N^eps (N^{(d-2)/2 - d/p} + 1) ||e_N||_2. The extra C_eps N^eps
factor can be omitted if d >= 5." (v1: "The extra O_eps(N^eps) factor can be omitted if d >= 5.") Quoted correctly. The displayed
bound is not contradicted. *The last sentence is contradicted, as literally written, at the single exponent p = 2d/(d-2) and for
even d >= 6 only.* Nothing follows for other p or for odd d.

**Germain, Rydin Myerson, arXiv:2207.02967v2.** (1.4), "for an arbitrary torus": `||P_{la,delta}||_{2->p} <~ 1 + (la
delta)^{((d-1)/2)(1/2-1/p)} + la^{(d-1)/2-d/p} delta^{1/2}` if delta > 1/la, where the constant may depend on d. At p = 2d/(d-2)
and delta = C/la the right side is bounded, and P_k = P_{la,delta} P_k for la = k^{1/2}, because the cut-off is 1 near 0. (1.6):
"He conjectured that, if phi is an eigenfunction ..., then ||phi||_p <~ la^{d/2-1-d/p} ||phi||_2 if p >= 2d/(d-2)". Quoted
correctly. *Both are contradicted at p = 2d/(d-2), for d = 3 and every even d >= 4.* But (1.6) is not Bourgain's wording: his
loss-free form excludes the endpoint, and the form with the endpoint has N^eps.

**The same loss-free wording with the endpoint** is in Germain, Rydin Myerson, arXiv:2104.13274, boxed conjecture (1.4), and in
Germain's survey arXiv:2306.16981, (3.4). On T^3, Germain, Rydin Myerson, Pezzi, arXiv:2508.05573v3 (published in Ars Inveniendi
Analytica 2026) say after Conjecture B: "The subpolynomial loss la^eps might be superfluous if p < infinity". This fails at p = 6
by Theorem 1, and for all 6 <= p < infinity by the elementary argument in fix 2.

No theorem of these papers is contradicted, and no conjecture with a factor N^eps or la^eps.

**Integer N.** In Pezzi's text N = |k|, so N^2 is any positive integer that is a sum of d squares, and Theorem 1 applies. He also
writes "every integer N corresponds to a non-empty eigenspace". If N had to be an integer (k a perfect square), Theorem 1 as
stated would not suffice. The failure still follows for d = 3 (r_3(N^2)/N is unbounded) and for 4 | d (a quaternion of norm k maps
{|m|^2 = k} into {|m|^2 = k^2} and preserves the L^p norms), but for d = 6, 10, 14, ... one needs more. So say "N^2 any positive
integer" in public.

### 5.2 Novelty

- **n = 3, 4: known in substance.** The resolvent statement on T^n follows from BSSY Theorem 1.2 with tau^2 = 4 pi^2 k,
  eps(tau) = delta/tau, because r_3(k)/k^{1/2} and r_4(k)/k are unbounded. `CONSTRUCTOR.md` says so in Section 8. The
  eigenfunction statement (i) is, up to one line, in print in dual form: Burq, Germain, Sorella, Zhu, Forum Math. Sigma 14 (2026),
  e47, arXiv:2507.16599, Theorem 3.3 and the proof of Proposition 5.3; apply it to the densities la^2 1_{B(0,1/la)}, which are
  bounded in L^{d/2}. I found no text that states the consequence for the region R_opt.
- **Even n >= 6: no proof found.** The only statement that I found is Bourgain's sentence quoted above. The method (add the
  contributions of the neighbourhoods of all rational points) is classical for critical exponents: it shows that the critical
  Strichartz estimates fail on T (Bourgain 1993) and T^2 (Takaoka and Tzvetkov 2001), see arXiv:1203.6375, Theorem 1.1. So
  "neither the statement nor the mechanism" cannot stay.
- **Odd n >= 5.** Bourgain's sentence asserts failure there too; I know of no proof, and this method gives none.
- *Near misses.* Cook, Hughes, Palsson, arXiv:2004.02301: the eps-loss is conjectured to be removable for forms of degree k >= 3;
  the quadratic case is left out without a reason. The expository article arXiv:2504.18533: "It is conjectured that a discrete
  sphere {x in Z^d : |x| = N} is a Lambda(p)-set for 2 <= p <= 2d/(d-2)" (literally false at the endpoint for d = 3 and even d, if
  N^2 is any integer). Demeter's slides of 2013 state the sphere conjecture only above and below the critical exponent.
  arXiv:2606.08650 calls the endpoint with la^eps "still open".
- *Searched.* Titles of about 130 works citing Bourgain (IMRN 1993), Bourgain-Demeter, both papers of Germain and Rydin Myerson,
  the survey, Pezzi, and Mudgal (additive energies of spheres). Text of about 25 papers: those above, and arXiv 2608.08893,
  2608.19531, 2610.37423, 2612.01971, 2608.15650, 1610.03984, 1611.00720, 1905.09189, 1609.04313, 2105.06925, 1804.09845,
  1804.09260, 2605.22712, 2009.06075, 2011.07254, 1611.00462, 1105.0018, 1110.0871 and the survey of Jakobson, Nadirashvili, Toth.
  Web searches for "endpoint", "critical exponent", "log loss", "singular series", also with Magyar-Stein-Wainger and Waring.
- *Not accessible to me, so not excluded:* Bourgain, IMRN 1993 no. 3, 61-66 (I read the zbMATH review: a bound with la^eps for
  n >= 4, p >= 2(n+1)/(n-3)); Bourgain, Contemp. Math. 208 (1997), 85-109; Bourgain, Handbook of the Geometry of Banach Spaces I
  (2001), 195-232; Mockenhaupt, Habilitationsschrift, Siegen 1996. A specialist may call the case of even n >= 6 known in
  principle.

## 6. Verdict: VALID WITH MINOR FIXES

The theorems and their proofs need no change. Fixes, most important first:

1. **Attribution (R2, first item; Section 8, last paragraphs).** Quote Bourgain's sentence after (3.10) and say that it asserts
   (i) for n >= 4 without a proof at the endpoint. Cite Burq, Germain, Sorella, Zhu for n = 3, 4. Replace "neither the statement
   nor the mechanism" by "no proof", and "had to be excluded" by "so the loss-free bound cannot be extended to q = 2n/(n-2)".
2. **R2, last item.** Restrict "nor the loss-free conjecture for p != 2d/(d-2)" to d >= 5. For d = 3 and 4, |K_k| >= r_d(k)/2 on
   the ball |x| <= k^{-1/2}/6 gives ||K_k||_p/||K_k||_2 >= c (r_d(k)/k^{(d-2)/2})^{1/2} k^{(1/2)((d-2)/2 - d/p)}, so the loss-free
   bound is false for every p >= 2d/(d-2). Hence (0.8) of arXiv:1107.1129 needs a loss, for example E^eps, for n = 3, 4.
3. **R2, second item.** Say: as literally written; only at p = 2d/(d-2); even d >= 6 for Pezzi's sentence (v2), d = 3 and even
   d >= 4 for (1.4) and (1.6) of arXiv:2207.02967; N^2 any positive integer; Bourgain's own endpoint conjecture has N^eps. Add
   arXiv:2104.13274 (1.4), arXiv:2306.16981 (3.4), and the remark in arXiv:2508.05573.
4. **Section 8 and the summary line at the top, irrational tori.** For fixed C and delta the set of quadratic forms for which the
   bound with constant C fails somewhere on |Im zeta| >= delta is open (test functions are trigonometric polynomials) and, by
   Theorem 2, contains all rational forms. By Baire's theorem the bound fails for every delta > 0 on a dense G_delta set of flat
   tori of dimension n, for n = 3 and every even n >= 4. Write "almost every irrational torus stays open" (see also
   `targets/short-deductions/AUDIT.md`, D1.5).
5. **Section 1.** The torus theorem of BSSY is Theorem 1.4. Where "equivalently" is used, cite BSSY Theorem 1.3.
6. **Section 8, odd n >= 5:** add the line on prime powers (item 26). **R1:** mu positive.

**The three most serious issues**

1. *Priority.* For even n >= 6 the statement (i) is not new as a statement (Bourgain asserts it in passing, without proof), and
   for n = 3, 4 the result follows in a few lines from published work. Only a proof for even n >= 6 may be called new, and only as
   "we found none".
2. *R2 is too broad.* The printed conjectures are contradicted only in their loss-free wording and only at the one exponent
   p = 2d/(d-2); for d = 3, 4 the remark leaves the wrong impression that the loss-free form could hold for larger p.
3. *Scope.* Odd n >= 5 and almost every irrational torus stay open, so the question is not "solved for tori"; and the text
   overlooks that Theorem 2 gives failure on a dense G_delta set of tori.

**The public sentence that I accept**

> On the flat torus T^n with n = 3 or n >= 4 even, and on every rational flat torus of these dimensions, the uniform
> L^{2n/(n+2)} -> L^{2n/(n-2)} resolvent estimate that Dos Santos Ferreira, Kenig and Salo asked about (arXiv:1112.3216) fails on
> the region {|Im zeta| >= delta} for every delta > 0, because the L^2 -> L^{2n/(n-2)} norms of the projections onto single
> eigenspaces of the Laplacian are unbounded; for T^3 and T^4 this already follows from Theorem 1.2 of Bourgain, Shao, Sogge and
> Yao (arXiv:1204.3927) and classical facts on sums of three and four squares, and for odd n >= 5 and for almost every irrational
> torus the question remains open, as far as we know.

It must be followed by:

> For even n >= 6 we found no proof in the literature; Bourgain (arXiv:1107.1129, after (3.10)) asserts in passing that lattice
> points on spheres are not Lambda_q-sets for q >= 2n/(n-2), but the reason given there, their number, covers only q > 2n/(n-2).
> The proof is AI-generated and was checked by an AI audit; it is not refereed.

If discrete restriction is mentioned, only in this form:

> Consequently, for even d >= 6 the factor N^eps in the discrete restriction conjecture for the spheres |m|^2 = N^2 (N^2 any
> positive integer) cannot be dropped at the exponent p = 2d/(d-2) (nothing is claimed for other exponents), although Conjecture
> 1.1 of arXiv:2603.10927v2, as literally written, says that it can be omitted for d >= 5; the conjecture with the factor N^eps
> and the theorems of that paper are not affected.

Not acceptable: "the question is solved", "solved on tori", "fails on T^n" without the dimensions, "disproves the discrete
restriction conjecture", "disproves a conjecture of Bourgain", or "new" for n = 3, 4.
