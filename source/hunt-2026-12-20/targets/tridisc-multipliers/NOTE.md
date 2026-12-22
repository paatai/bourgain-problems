# NOTE, P046: l^1-multipliers of A(D^3) and the 3-fold Riesz projection

Source: J. Bourgain, "Some results on the bidisc algebra", Colloque en l'honneur de Laurent Schwartz, vol. 1,
Asterisque 131 (1985), 279-298. Read on the page images of the Numdam scan (`refs/bourgain-ast131.pdf`, `refs/img/`).

## 1. Definitions

- T = R/2piZ with normalized Haar measure m; Bourgain writes Pi for the circle. d >= 1 is an integer. Z_+ = {0,1,2,...}.
  For f in L^1(T^d) (or a finite measure on T^d) and n in Z^d, hat f(n) = int f(x) e^{-i n.x} dm(x).
- A(D^d) = polydisc algebra = the closed subspace of C(T^d) of the functions f with hat f(n) = 0 for n outside Z_+^d.
  H^p(T^d) = the subspace of L^p(T^d) defined by the same condition.
- R = Riesz projection on T: R[sum a_n e^{inx}] = sum_{n>=0} a_n e^{inx}. On T^d, R_k is R acting in the k-th variable,
  and the d-fold Riesz projection is K_d = R_1 R_2 ... R_d, i.e. the restriction of the Fourier series to Z_+^d.
  Bourgain's K is K_2 = R tensor R. For 1 < q < infinity, K_d is bounded on L^q(T^d) (M. Riesz, one variable at a time).
- L^{1,inf} quasi-norm: ||f||_{1,inf} = sup_{s>0} s m(|f| > s).
- l^1-multiplier of A(D^d) (p. 282-283 for d = 2): a system lambda = (lambda_n), n in Z_+^d, lambda_n >= 0, such that
  sum lambda_n |hat f(n)| < infinity for every f in A(D^d). Notation M(A(D^d), l^1). By the closed graph theorem
  ||lambda||_M := sup { sum lambda_n |hat f(n)| : f in A(D^d), ||f||_inf <= 1 } is finite.
  Fournier (Studia Math. 64 (1979)) calls these systems Paley multipliers.

## 2. The two results of the paper

**Proposition 3 (p. 282).** If 1 < p < q and 1/p = theta + (1-theta)/q, then
    ||K[alpha]||_p <= C ||alpha||_1^theta ||K[alpha]||_q^{1-theta}   for alpha in L^q(T x T), C = C(p,q).

**Corollary 4 (p. 282-283).** lambda = (lambda_{mn}) (positive) belongs to M(A(D^2), l^1) if and only if lambda is square summable.

(Corollary 5: for every positive square summable (a_{mn}) there is f in A(D^2) with a_{mn} <= |hat f(m,n)| for all m, n >= 0.)

The "if" part of Corollary 4 is trivial in every dimension (Cauchy-Schwarz and Parseval).

## 3. The two questions (p. 283)

"Curiously, the characterization of l^1-multipliers given in Cor. 4 seems unknown for the algebra A(D^3). The validity of
Prop. 3 for the 3-fold Riesz-projection is not settled. The extension of the result is not obvious, since again the argument
depends on the log-modular property of the one-variable space."

- **(a)** Is every l^1-multiplier of A(D^3) square summable? (Same question for A(D^d), d >= 3.)
  Quantitative form (equivalent, by the uniform boundedness principle): is there C with ||lambda||_{l^2} <= C ||lambda||_M ?
- **(b)** Given 1 < p < q, 1/p = theta + (1-theta)/q, is there C = C(p,q) with
      ||K_3[alpha]||_p <= C ||alpha||_1^theta ||K_3[alpha]||_q^{1-theta}   for all alpha in L^q(T^3) ?

(b) implies (a): this is Bourgain's own argument for d = 2 (he says so in Trans. AMS 286 (1984), Section 6, Problem 2;
the proof is reproduced in CONSTRUCTOR.md, Section 5, because the partial result needs it).

## 4. Openness (checked 22 December 2026)

Everything below was fetched and read at the place cited (copies in `refs/`).

| Source | What it says |
|---|---|
| J. J. F. Fournier, Studia Math. 64 (1979), 33-63 | abstract: "it remains unknown, when 1 < N < infinity, whether every Paley multiplier belong to l^2". Partial results: square summability on totally ordered sets (Cor. 2, p. 37) and on proper cones, i.e. sets where ALL coordinates are comparable (Thm 5, p. 40) |
| S. V. Kislyakov, Ann. Inst. Fourier 38:2 (1988), p. 157 | "the most natural questions on interpolation inequalities for multipliers in the case of multidimensional tori T^n are open"; the inequality for M = 1_{(Z_+)^n}, n >= 3, is unknown |
| Q. Xu, Illinois J. Math. 37 (1993), 437-454 | treats L^1(T^d)/H^1: this is the easy side (functions with no spectrum in one orthant); nothing about A(D^3) |
| S. V. Kislyakov, I. K. Zlotnikov, arXiv:1903.09959, introduction | K-closedness of (H^p(T^n), H^inf(T^n)) for n > 2 "is an open problem" |
| O. Bakas, arXiv:2001.09368 | the interpolation result "is not yet available for d >= 3" |
| A. Borovitskiy, S. V. Kislyakov, J. Math. Sci. (2022), introduction | "It is unknown whether a similar statement is true for d > 2" |
| D. V. Rutsky, Zap. Nauchn. Sem. POMI 527 (2023), 155-182, p. 158 | massive sets (this is (a)) and K-closedness (this is (b)): the case of the polydisc n >= 3 "remains an open problem" (in Russian). Section 6: obstacles to Bourgain's method for H^inf(T^3) |
| A. Kulikov, M. Saucedo, S. Tikhonov, arXiv:2605.06025 (preprint, May 2026) | massive sets on the circle; nothing on the polydisc |

Conclusion: both questions are open in everything I could find.

## 5. What is attacked here

1. The full questions (a) and (b), in both directions (LOG.md).
2. A clearly named sub-case. For 0 < c <= 1 let
      Lambda_c = { n in Z_+^3 : there are i != j with n_i, n_j >= 1 and c <= n_i/n_j <= 1/c }
   (two of the three coordinates are comparable, the third one is arbitrary). Prove Proposition 3 for alpha with
   K_3[alpha] spectrally supported in Lambda_c, and sum_{Lambda_c} lambda_n^2 <= C_c ||lambda||_M^2 for l^1-multipliers.
   This is a new class of sets (not proper cones, not totally ordered), so it is not constant-chasing.

## 6. Known obstacles

- For d = 2 the proof is: weak type (1,1) in one variable, then an outer function in the other variable. For d = 3 two variables
  are left after the weak-type step, and the outer-function step fails for two variables: Bourgain remarks on p. 289 that his
  Prop. 12 (the inequality with ||alpha||_{1,inf} in place of ||alpha||_1) fails for R tensor R.
- log-modularity fails in the bidisc: a small neighbourhood of the diagonal {x_1 = x_2} supports (almost) a representing measure
  of the origin, so an analytic function that is small there is small at 0.
- K_2 has no weak-type inequality on L^1(T^2) at all, so K_2[alpha] need not be a function.
- Averaging over all orders of the variables, or Calderon-Zygmund arguments on homogeneous cones, only see the part of the
  spectrum where two coordinates are comparable. The part n_1 >> n_2 >> n_3 (and permutations) is where the problem lives.
