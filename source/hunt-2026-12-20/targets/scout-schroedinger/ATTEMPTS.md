# Failed and unfinished attempts, pool "Schroedinger operators"

22 December 2026. AI-generated notes. Nothing here is a claim; the finished results are in the CONSTRUCTOR files of the subfolders.
"Heuristic" means that there is no proof.

## P192, skew-shift, spectrum an interval?

- Rational frequencies with small denominators give no counterexample at fixed coupling. The union over the phases of the spectra is an
  interval for alpha = 0, 1/2, 1/3, 2/3, 1/4, 3/4 and every continuous sampling function of the second coordinate. The spectrum is
  continuous in alpha for the Hausdorff distance, so for fixed lambda there is no gap that survives alpha -> 0.
- Search for other sampling functions at alpha = 1/9 ... 1/13 (optimisation of a soft minimum): no common gap. The first "gaps" found
  this way were artefacts of a coarse grid in y.
- Combs of delta functions instead of the cosine: resonances fill the gaps.
- The proof gives nothing for the golden mean: there q^2 |alpha - p/q| >= 0.38 for all p/q, and the numerical gap needs a number
  below about 1/170.

## P311 and P263 beyond the window (fixed small lambda, frequencies to infinity)

- Wrong claim, found by myself: "for every lambda all words of length <= c/lambda satisfy a Diophantine bound". It fails for special lambda.
- For almost every lambda only a separation e^{-C l^2} of words of length l is available (as in Kaloshin and Rodnianski for SO(3)). This is
  too weak for the method of Bourgain and Gamburd. A gap without a loss at all frequencies stays out of reach.
- The exponent 1/12 in the scale exp(-lambda^{-1/12}) comes from the crude comparison of the average with a unitary average (loss O(lambda) in
  each step). With a loss O(lambda^2) the window could be enlarged to exp(lambda^{-a}), a < 1/5. Not pursued.
- The strong form of (5.6), l independent of lambda: the regular representation of the free group gives no obstruction (heuristic), and the
  cut-off must grow faster than every power of 1/lambda (proved, Theorem D(a)). No proof and no counterexample.
- First idea (08:45 UTC): an L^2 gap from almost invariant measures |f|^2 d theta. It gives only D(f) >= c lambda ||f||, which is (0.13) of
  arXiv:1307.6867.

## P284, continuity of the integrated density of states for d >= 4, general potentials

- For fixed K all ergodic potentials with |V| <= K have a continuous integrated density of states if and only if the periodic potentials with
  |V| <= K have a common modulus of continuity. So a counterexample is a sequence of periodic potentials with bands that become flat. No
  construction found.
- A Sperner argument on the whole box (all couplings at the same time) is wrong: the eigenvalue multiplicities do not form an antichain.
- Attractive Poisson potentials (unbounded below): probably the proof of CONSTRUCTOR.md works after a truncation; not written.

## P308, strip Lyapunov exponents, Bernoulli potentials

- Two couplings per block and an anticoncentration step give only a lower bound of the type C N W p^{-W} (log 1/eps)^{-1/2} loglog(1/eps), so
  nothing polynomial in the width W. A quantitative form of the theorem of Goldsheid and Margulis is needed.

## P183, Lipschitz integrated density of states, Bernoulli

- For a biased law (p, 1-p) the threshold lambda_0 must depend on p: Halperin's argument gives a Hoelder exponent at most
  2 log(1/max(p,1-p)) / arccosh(1+lambda) (order of magnitude), which is < 1 for p near 1. So the conjecture can hold only for a fixed law. Trivial, not
  written up. The finite-scale result is Theorem E in P311-P263-gap-window/CONSTRUCTOR-2-density-of-states.md.

## P147, P258, P156, P319, P322

- P147: a potential on T^d may depend on one angle only, so the one-frequency counterexample of Ye and You (arXiv:2611.15014, preprint)
  transfers. The sheet has this source already.
- P258 (Moebius potential): for almost every boundary condition the half-line operator has singular spectrum, and generic boundary
  conditions give singular continuous spectrum. This is already in the literature notes. Localization is out of reach.
- P156, P322: no idea that is better than the known results. P319: only the differentiability of the integrated density of states is left.
- P296, P334, P262 were background only.

## P192, frequencies with small partial quotients (floating point only)

- Golden mean, coupling lambda between 5e-4 and 1e-3, boxes of 4e6 sites (Sturm count for the integrated density of states, energies E + 2 between
  -0.7 lambda^{4/3} and lambda^{4/3}): no plateau wider than 0.0033 lambda^{4/3}. The density of states has dips there, but I see no gap. So the
  numbers give no hint that the gaps of the paper exist for bounded partial quotients, and they do not exclude very short gaps. The proof needs
  one very good rational approximation (eta = q^2 |alpha - p/q| small), so it says nothing for the golden mean.

## P185, energies inside (-2,2) (22 December 2026, 15:50 to 16:55 UTC)

Finished result of this attempt: Theorem C in P185-skewshift-lyapunov/CONSTRUCTOR-3-average.md (average over energy windows). Not reached:

- Positivity at a point of the spectrum. Theorem C controls L only through Poisson averages at the height t = lambda^2 polylog. This does not
  separate two cases: L > 0 on the spectrum, or L = 0 on a very thin spectrum with L close to L_* in the gaps between its small pieces. One would
  need regularity of the density of states at the scale t with a sharp constant (a kind of Wegner estimate). For the skew-shift nothing of this
  kind is known to me. A bound for the total length of the gaps in one interior window I by |I|/(C log^4(1/lambda)) would also be enough (part 3 of Theorem C).
- The pointwise upper bound L(E) <= (1+delta) L_*(E) for special small couplings near p/q (this would give L >= (1-delta) L_* outside a small set
  of energies, with Theorem C). Picture: in each cell of length 1/(q eps) one harmonic of the potential crosses the resonance 2 theta, and the
  exponent adds up over the crossings. The non-resonant harmonics cost a factor log q in norm bounds, already in first order (sum over k of 1/|k|).
  To pay for it one needs a_{k+1} much larger than (log q_k)^2, and for almost every alpha this happens only finitely often (Borel-Bernstein,
  log q_k is of order k). Bounds without the logarithm
  (Fiedler, Jurkat, Koerner for incomplete Gauss sums) would help in first order, but the second order (double sums) loses the logarithm again.
- Pointwise asymptotics for every small lambda: probably false. At the scale lambda^{-2} the noise is not close to Brownian motion. Its fourth moment is
  N^2 + sum_{0<|a|<N} (sin(pi(N-|a|)a alpha)/sin(pi a alpha))^2, for a.e. alpha this is not (2+o(1)) N^2 (see the remark in Section 5 of
  CONSTRUCTOR-3-average.md). Numerically L/L_* varies between 0.27 and 1.85 for lambda = 0.1 (golden mean).


### Correction, 22 December 2026, 19:20 UTC

The second item above (pointwise bounds for special couplings near p/q) was too pessimistic. For fixed q and eps -> 0 the pointwise asymptotics hold:
CONSTRUCTOR-4-bulk.md (Theorem D). My estimate of the non-resonant harmonics used the wrong order of the windows and wrong phase indices. With the
right order the non-resonant terms are removed by a change of variables, and a symmetry of Gauss sums makes the gain function the same in all cells.
What stays open is uniformity in q (needed for almost every alpha). There the sum over the 8q non-resonant terms is estimated with absolute values, and
eps_0 is much smaller than q^(-2).
