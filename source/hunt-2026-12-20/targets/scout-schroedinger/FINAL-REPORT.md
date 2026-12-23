# Final report, pool "Schroedinger operators" (scout-schroedinger)

22 December 2026, 21:19 UTC. Everything here is AI-generated and unrefereed; no human has checked it. P192 has a negative answer to the question as it is stated; all other results are partial. "Confidence" = my estimate that statement and proof are correct. File names without a path are in this folder (`source/hunt-2026-12-20/targets/scout-schroedinger/`) or in `papers/`.

## Finished results

### 1. P412, P413, P411: two interacting particles in a quasi-periodic potential
Files: `P412-fiks/CONSTRUCTOR.md`, `P412-fiks/CONSTRUCTOR-2-ac.md`; paper `papers/p412-two-interacting-quasiperiodic-particles.tex` (16 pages, f096f3b3).

Operator on l^2(Z^2): Laplacian + lambda cos 2pi(n_1 omega + theta_1) + lambda cos 2pi(n_2 omega + theta_2) + u 1_{n_1 = n_2}, lambda > 0.
- (a) omega Diophantine, |u| > 4 + 2 lambda. There is c = c(lambda, omega, u) > 0: if ||theta_2 - theta_1 - 1/2|| <= c min(1, zeta), then for every theta_1 there is non-trivial absolutely continuous spectrum in (u, u + zeta) for u > 0, in (u - zeta, u) for u < 0, and a pair that starts at one site moves ballistically with a positive part of its mass (in time average).
- (b) theta_2 = theta_1 + 1/2, every omega, every u outside of a countable set. For almost every theta_1 the time-averaged moments of order p > 1 of a pair tend to infinity. For |u| > 4 + 2 lambda they are at least (p-1)/(8p) (c T^{1/2})^{p-1}, for every theta_1. So dynamical localization fails for arbitrarily small contact interactions on this line of phases.

Not covered: theta_1 = theta_2, the case of the numerical work.
Status: hostile audits and blind reconstructions of (a) and (b). Confidence 95 %.

### 2. P284: continuity of the integrated density of states N, continuum
- (a) `P284-ids-high-dimension/CONSTRUCTOR.md`; `papers/p284-ids-continuity-random-schroedinger.tex` (13 pages, 79e08a75). Alloy-type Anderson model with periodic background and any single-site law of bounded support that is not a point mass (Bernoulli included), and repulsive Poisson potentials, every d >= 2, all energies E <= E_0: N(E) - N(E - eps) <= C (log 1/eps)^{-d/4} (loglog 1/eps)^b with b = 1 + 3d/4 (Anderson) or 1 + 5d/4 (Poisson).
- (b) `P284-ids-high-dimension/CONSTRUCTOR-2-sampling.md`; `papers/p284-ids-almost-every-sampling-function.tex` (12 pages, ce4ffad0). Every ergodic R^d-system on a compact metric space, every d: N is continuous for -Delta + V^0 + f_0 + F almost surely, for every admissible random series F of sampling functions. So the exceptional set is Haar null and of first category.

Not covered: a given potential in d >= 4 (Simon's Problem 14 stays open). New only for d >= 4.
Status: hostile audits and blind reconstructions of (a) and (b). Confidence 95 %.

### 3. P192: is the spectrum of the skew-shift operator an interval for all lambda != 0? No (full negative answer to the question as it is stated)
Potential lambda cos 2pi(y + nx + n(n-1) alpha/2), eps = |alpha - p/q|, p/q reduced.
- (a) `P192-skewshift-interval/CONSTRUCTOR.md`; `papers/p192-skew-shift-spectral-gaps.tex` (16 pages, 8f99dddb). There is an absolute eta_0 > 0: if 0 < eps <= eta_0/q^2 and lambda = (9 pi/2) sqrt(q) eps, then the spectrum has a gap near -2 of length at least eps/100. So for almost every alpha there are arbitrarily small lambda with a gap.
- (b) `P192-skewshift-interval/CONSTRUCTOR-2-many-gaps.md`; `papers/p192-many-gaps-skew-shift.tex` (16 pages, d1036e60). If eta = q^2 eps < 1 and lambda = pi mu sqrt(q) eps with mu close to 2, 3, 4 or 9/2, then there are at least c log(1/eta) - C gaps near -2. So for almost every alpha the number of gaps is unbounded for lambda -> 0.

Both proofs contain a computation in ball arithmetic. Not covered: couplings that are not small; frequencies with small partial quotients (golden mean).
Status: one hostile audit each, no reconstruction. Confidence 95 %.

### 4. P311 and P263: Anderson-Bernoulli model at small coupling
Files: `P311-P263-gap-window/CONSTRUCTOR.md`, `CONSTRUCTOR-2-density-of-states.md`, `CONSTRUCTOR-3-furstenberg-measure.md`; `papers/p311-gap-window-anderson-bernoulli.tex` (18 pages, 52a521a1).
- (a) 0 < tau < 1, m = ceil(8/tau) + 3, 0 < lambda < lambda_0(tau), all real E, all N >= lambda^{-m}, all f with frequencies in lambda^{-m} <= |n| <= N: ||f - rho_{g_+} f|| + ||f - rho_{g_-} f|| >= lambda^tau (log N)^{-5} ||f||. No arithmetic condition on lambda.
- (b) On [-2+delta, 2-delta], for every k and all small lambda: the integrated density of states and the Lyapunov exponent differ by at most exp(-lambda^{-1/12}) from functions with C^k norm at most lambda^{-C}. A similar statement holds for the Furstenberg measure.
- (c) Lower bound for the cut-off: at E = 0 it cannot be a power of 1/lambda that does not depend on tau.

Not covered: frequencies to infinity for fixed lambda, so smoothness itself (and even a Lipschitz bound) stays open.
Status: hostile audit; the statement on the density of states was also reconstructed blind. Confidence 93 %.

### 5. P185: Lyapunov exponent L(E) of the skew-shift operator at small coupling
Same potential and notation as in 3; L_*(E) = lambda^2/(4(4 - E^2)), the value predicted by Griniasty and Fishman in 1988.
- (a) `P185-skewshift-lyapunov/CONSTRUCTOR.md` (on the sheet, no paper). At E = 0 there is no positive lower bound for L that depends on lambda alone: for every function F > 0 there is a dense G_delta set of irrational frequencies with liminf L/F = 0 for lambda -> 0. Status: audited and reconstructed. Confidence 97 %.
- (b) `CONSTRUCTOR-2-edges.md`; `papers/p185-lyapunov-exponent-skew-shift-edges.tex` (15 pages, 1f37ae45). eps <= eta_0/q^2, lambda = pi mu sqrt(q) eps, |E| = 2 + pi eps k^2, k_0 <= k <= k_1: (k - delta) sqrt(pi eps) <= L(E) <= (k + delta) sqrt(pi eps), with eta_0 depending only on delta, k_0, k_1 and the bound for mu. So for almost every alpha there are arbitrarily small couplings with L > 0 at all energies |E| >= 2 + omega, and there is spectrum in this region. Status: one hostile audit; the attempt of a reconstruction was stopped by the platform. Confidence 95 %.
- (c) `CONSTRUCTOR-4-bulk.md`; `papers/p185-lyapunov-exponent-skew-shift-bulk.tex`, final version in `/home/ubuntu/work/build/p185b/` (22 pages, tex 5ec08a5a, pdf afb982bf), Theorem 1 and Corollary 2. For q, 0 < rho <= 1/4 and A_1 >= 30 there is eps_0 > 0: if 0 < eps <= eps_0, lambda = A sqrt(q eps) with 30 <= A <= A_1, E = 2 cos kappa, and 2 q kappa/pi has distance at least rho to the integers, then |L(E)/L_*(E) - 1| <= 34 A^{-5/2}. The number eps_0 is not computed. For a dense G_delta set of frequencies (of measure 0) this gives arbitrarily small couplings. Status: four hostile audits of the proof in its versions and one of the whole paper; no reconstruction. Confidence 95 %.
- (d) `CONSTRUCTOR-3-average.md`; Theorem 3 and Corollary 16 of the same paper. For almost every alpha and all small lambda, with Lambda = log(1/lambda): the mean of L over every interval in [-2+delta, 2-delta] of length at least lambda^2 Lambda^15 is (1 + O(Lambda^{-1/2})) times the mean of L_*; L <= C lambda^2 Lambda^4 at every energy there; all gaps there have length at most C lambda^2 Lambda^4. This gives no positivity at any point of the spectrum. Status: one hostile audit, and read again in the audit of the paper. Confidence 95 %.

The version of (c) that is uniform in q, and so holds for almost every alpha on special intervals of couplings, is the result of another agent (`P185-skewshift-lyapunov/uniform/`). It is not part of this list.

## Three best remaining ideas (plans, nothing is proved)

1. **P185, localization at small coupling inside (-2,2)** (second half of the question; high value, moderate chance). L > 0 is now known there for special couplings. The cells of length 1/(q eps) form again a skew shift (for q = 1 with the frequency -1/alpha), and the exponent per cell is large, about A^2/(16 sin^2 kappa). So the scheme that Bourgain, Goldstein and Schlag use for large coupling could start at the scale of one cell although lambda is small. First step: a large deviation estimate for a chain of cells, uniform in x. Weak points: the elimination of double resonances with only two phases, and constants that must be polynomial in A. The plan is in `LOG.md`, entry of 19:51.
2. **P185, positivity on a part of the spectrum, for almost every alpha and all small lambda** (high value, small chance). By 5(d) every interval I of length lambda^2 Lambda^15 contains a set of measure at least |I|/(C Lambda^4) on which L >= L_*/2. If the gaps in I have a smaller total length, then L >= L_*/2 on a part of the spectrum in I of positive measure (not at every energy of the spectrum). First step: an upper bound for the density of states at scales far below lambda^2, with almost the constant of the free operator. Weak point: for alpha = 0 the means over fixed intervals are the same and L = 0 on the whole spectrum, so the arithmetic of alpha must enter beyond the pair correlations.
3. **P284, unbounded random potentials in d >= 4** (moderate value, good chance): attractive Poisson potentials, and Anderson models whose single-site law has atoms and unbounded support with light tails. The proof of 2(a) needs a bound for the potential only on balls whose radius grows like a power of log(1/eps), and there it holds with high probability. First step: truncation, with a moment bound for the number of eigenvalues below E_0 in a box. Weak point: the deep wells of an attractive potential, where the deterministic bound C M^d for this number fails.

I do not recommend P311 beyond the window. Bourgain's way to smoothness needs a gap that does not get smaller for N -> infinity. The method of 4(a) approximates group elements by words, and there are only e^{Cl} words of length l, so it always loses at least a factor log N.
