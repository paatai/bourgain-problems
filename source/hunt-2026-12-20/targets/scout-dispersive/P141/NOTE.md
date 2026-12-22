# P141, note (22 December 2026)

Question (Bourgain, On nonlinear Schrodinger equations, Publ. Math. IHES S88 (1998), p. 20, printed page read): "One of the applications of the present work we believe is to produce new examples of NLS in which (inf. dimensional) invariant tori fill a part of phase space of positive Gibbs measure, hence failing ergodicity properties. Roughly, such examples may be produced considering an equation
 iu_t + Au + V * [(dH/d ubar)(u * V)] = 0 (3.9)
with A a typical multiplier as in (3.2) and where V^(n) != 0 decays very rapidly." Here (3.2): "A = Fourier multiplier with A_n ~ |n|^2 for n -> infinity".

Plan. Prove exactly this.
1. Coordinates: y_n = lambda_n |u_n|^2 (normalized actions), theta_n. Under the Gaussian part of the Gibbs measure the y_n are independent exponential variables whatever lambda is; so the multiplier (lambda_n) and the label (y_n) are independent and Fubini applies.
2. One KAM iteration on the space (lambda, y, theta), on open sets, with real canonical maps for every fixed lambda; the number of modes grows with the step; the coupling to the new modes is smaller than the error of the step because V^ decays.
3. The maps preserve prod dy_n dtheta_n exactly and exp(-sum y_n) up to a factor close to 1. The measure of the union of the limit tori is then bounded from below by upper semicontinuity of the measure on compact sets. No regularity of the tori in the parameters is needed.
4. Positive measure without smallness assumption on V, H: take the first modes small.

The two steps that were noted as missing in lit/refs/X2/notes/c5.md (regular dependence on the frequency; Gibbs measure instead of parameter measure) are avoided by 2 and 3.
