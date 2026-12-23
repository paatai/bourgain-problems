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

CORRECTIONS TO CONSTRUCTOR.md (frozen for the audit and the blind; SHA-256 e7ecb187...). Written 12:10 UTC, 22 December 2026, after AUDIT.md (VALID WITH MINOR FIXES). Line numbers of the frozen file. The replacement texts are ready to be inserted when the coordinator releases the file.
 1. Line 3: "The answer to the printed question is YES, in the class of equations that Bourgain names." -> "This realizes a suggestion printed by Bourgain, in the class of equations that he names." Line 227: "Settled: the question as printed" -> "Settled: the suggestion as printed". (The source contains no question: "we believe", "roughly".)
 2. After Theorem 1 add: "Part (a) is perturbative: the set found in the proof lies in the region where finitely many modes are very small (y_n between delta and 2 delta for |n| <= R_0, up to a factor close to 1, delta about e^{-(2/3)L_0}), and the bound for its measure is positive but extremely small. Only (b) speaks about typical data."
 3. After Theorem 1 (c) add: "Non-ergodicity alone is easy in low dimension: for d = 1 and every H the sum sum_n n(|u_n|^2-1/lambda_n) converges almost surely, is conserved and not constant; for d <= 3 and H = h(|z|^2) the same holds for sum_n(|u_n|^2-1/lambda_n). Non-ergodicity has content for d >= 4, and for d = 2, 3 if H is not a function of |z|^2. In the
    other cases the content is the tori themselves and the statement on the level sets of mass and momentum."
 4. Line 217 (arXiv:2412.02648): replace by "Biasco, Corsi, Gentile, Procesi, arXiv:2412.02648 (preprint), Theorem 2.3: the set of initial data of almost periodic solutions has positive, asymptotically full, product measure in a ball of a Gevrey space. The end of their proof also uses Fubini's theorem in (potential, initial datum). In Remark 2.16 they explain
    why they state the result for the initial data and not for the actions. The difference to Theorem 1 is the set of data: Gevrey data have Gibbs measure 0." Line 183 (comparison with their Remark 2.16): say "the set of actions" where the quotation drops the name of the set.
 5. Sources to add in Section 11 (found and read by the auditor, not yet read by me; places in AUDIT.md, Section 6): M. Vittot, J. Bellissard, preprint CPT-85/P.1796 (1985), p. 6, which reports from Vittot's thesis (1985, not accessible) tori of positive measure for a product measure, Gaussian in the actions, for lattice rotators with couplings <= alpha exp(-B(ln z)^a),
    a > 2; J. Poeschel, Ergodic Theory Dynam. Systems 22 (2002) 1537-1549; J. Bourgain, J. Funct. Anal. 229 (2005) 62-94 and Illinois J. Math. 50 (2006) 183-188; H. Cong, Math. Ann. 390 (2024) 671-719; Z. Tong, Y. Li, arXiv:2610.22072 (preprint; statements read by me); H. P. McKean, K. L. Vaninsky, CPAM 50 (1997) 593-622 (integrable case).
    Froehlich-Spencer-Wayne 1986 (pages 247-274): the probability is on the frequencies. Poeschel 1990, Theorems A and B: tori near one fixed typical sequence of actions for most frequencies; the new step is the measure of the union.
 6. Line 221: "for a non-integrable equation of this type" -> "for an equation of this type that is not known to be integrable". Line 223: "New, as far as I know: Theorem 1 as a statement on equations of the type (3.9). For lattice systems with decaying couplings the priority is unresolved because of Vittot's thesis."
 7. Notation: rename the loss of analyticity sigma_nu (clash with the random variables sigma_n) and one of the two eps_0 (threshold in (b); e^{-L_0}); in the norm |.|_* the term |theta_n| is the distance in C/2 pi Z.
 8. Files: the outputs are also stored as code/*.out.txt, because *.out is ignored by .gitignore.
The 2004 survey of Bourgain (Russian Math. Surveys 59, Section 3) was read by the auditor (p. 244: independent multipliers); it contains no result on Gibbs measure and tori. My own open literature item is closed with this.
