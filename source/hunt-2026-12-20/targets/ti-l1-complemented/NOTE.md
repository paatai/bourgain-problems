# NOTE: P010 (Bourgain 1981, Problem 5), target ti-l1-complemented

## The question (verbatim, refs/bourgain1981.txt, p. 142, section 3, item 4)

"Let G be an uncountable compact abelian group and E a translation invariant subspace of L^1(G), such that E is
isomorphic to L^1(G). Must E be complemented?"

"Uncountable" is about G (an infinite compact group has no isolated points, so it is uncountable; the condition just
means "infinite"). The dual group Gamma is not mentioned. Scalars are complex (standard reading).

## Standard reformulation (checked)

Notation: Gamma = dual group, dx = Haar probability, for Lambda in Gamma
L^1_Lambda = {f in L^1(G): f^(gamma) = 0 for gamma not in Lambda}, M_Lambda the same for measures.

1. A closed translation invariant (TI) subspace E of L^1(G) equals L^1_Lambda with Lambda = {gamma : gamma in E}.
   Proof: E is a closed ideal of L^1(G) (if f in E and k in L^1 then k*f is a Bochner integral of translates of f).
   If gamma is not in E, then f^(gamma) = 0 for all f in E: otherwise gamma*f = f^(gamma) gamma lies in E.
   So E is contained in L^1_Lambda. Conversely, if g in L^1_Lambda, pick f_gamma in E with f_gamma^(gamma) = 1
   for each gamma in Lambda; for a trigonometric polynomial k with spectrum in a finite set A, k*g is a finite sum
   of g^(gamma) k^(gamma) gamma, and each gamma in A cap Lambda equals gamma*f_gamma which lies in E. Taking k
   along an approximate identity of trigonometric polynomials (Fejer-type kernels exist on every compact abelian
   group) gives g in E.
2. E = L^1_Lambda is complemented iff it is complemented by a TI projection: if P is any bounded projection onto E,
   P' f = int_G tau_{-x} P tau_x f dx (a Bochner integral of a norm-continuous function of x) is a TI bounded
   projection onto E (Rosenthal's averaging).
3. A bounded TI operator on L^1(G) is convolution with a measure (Wendel: T(e_a * f) = T(e_a) * f for an approximate
   identity e_a, take a weak* limit of T(e_a) in M(G)). So E is complemented iff 1_Lambda = mu^ for some measure mu,
   and then f -> mu*f is the projection.
4. By Cohen's idempotent theorem (classical; used here only for this reformulation, not in any proof below) this
   holds iff Lambda lies in the coset ring R(Gamma).

So Problem 5 reads: if L^1_Lambda(G) is isomorphic to L^1(G), must 1_Lambda be a Fourier-Stieltjes transform
(equivalently, must Lambda be in R(Gamma))?

## What I attack

The full question. Realistic target: a positive answer for natural classes of Lambda, by finding a Banach-space
invariant of L^1 that fails for L^1_Lambda whenever Lambda is not in R(Gamma). Named sub-cases:

(a) Lambda not quasi-Cohen (no measure mu in M_Lambda with |mu^| >= 1 on Lambda).
(b) Radial (permutation-invariant) Lambda in the Cantor group {-1,1}^N: Lambda_D = {w_S : |S| in D}, D in N_0.
    This class contains Pisier's set (D = N_0 \ {1}), Bourgain's Problem 6 set (D = {k >= 2}), and sets such as
    D = 3N_0 or D = union of [4^m, 2*4^m] that none of the known arguments reach.
(c) Restricted products A^(N) inside the direct sum of copies of a finite abelian group (the "independent pieces in a
    product group" candidates suggested in the kickoff).
(d) Random Lambda (Cantor group and circle).

## Why this is not constant-chasing

Problem 5 is a qualitative isomorphism question. Every result aimed at here is qualitative: a new class of Lambda for
which the answer is yes, or a counterexample.

## Plan

- Invariant: Grothendieck's theorem. L^1 is a GT space; so is every space isomorphic to L^1 and every complemented
  subspace of a GT space. Show that L^1_Lambda fails GT for the classes above.
- Use translation invariance to average Pietsch measures (as in Pisier 1978, Lemma 3.2), turning "GT" into a
  harmonic-analysis condition on Lambda.
- For radial sets: exchangeable measures are mixtures of Riesz products, so conditions on Lambda_D become moment
  problems on [-1,1]; decide them with the Muntz-Szasz theorem.
- Where Lambda is "large" (its complement is small), use Kalton-Pelczynski: if L^1/L^1_Lambda contains l^n_infty
  uniformly then L^1_Lambda is not GT (their Thm 3.1 + Cor 4.4).

## Known obstacles (at the start)

- Kalton-Pelczynski's examples (complements of infinite Sidon sets) are quasi-Cohen, so any argument through (a)
  alone cannot reach them; they need the quotient argument.
- A counterexample would need: L^1_Lambda GT (hence Lambda quasi-Cohen), L^1/L^1_Lambda not an L1-space
  (Lindenstrauss lifting, KP Prop. 2.1), L^1/L^1_Lambda without l^n_infty uniformly (KP), Lambda not Riesz
  (Lust-Piquard), and Lambda not in R(Gamma).
- Torsion-free dual groups (G = T) have no finite subgroups; local arguments must use de la Vallee Poussin kernels.
