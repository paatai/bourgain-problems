"""Hand-written sheets for the nine problems attacked first, and the README
progress line (OUR) of every problem with recorded work.

Labels are taken from the project's audit records (targets/<slug>/AUDIT.md).
Nothing here is marked proved unless that record says so.
"""

from __future__ import annotations

# short strings for the README column. They use the four allowed labels.
OUR = {
    "P185": "partial progress (passed hostile audits, not reconstructed independently), only for special couplings: (1) for frequencies alpha near a fraction p/q (depending on q) and couplings lambda = A sqrt(q abs(alpha-p/q)), 30 <= A <= A_1, the Lyapunov exponent is positive and close to lambda^2/(4(4-E^2)) at every energy in [-2,2] outside of small explicit intervals around the points 2cos(pi m/2q); (2) for almost every frequency there are arbitrarily small couplings for which it is positive at all energies abs(E) >= 2 + omega, where a small non-empty part of the spectrum lies; (3) for almost every frequency there are special intervals of couplings that tend to 0 for which the exponent is positive and close to lambda^2/(4(4-E^2)) at all energies in [-2,2] outside of a finite union of intervals of small total length, and the energies outside of this union carry most of the density of states. No lower bound for the exponent at single energies inside (-2,2) for all small couplings with a fixed frequency, none at small couplings for frequencies all of whose partial quotients are small (such as the golden mean), none at E = 0, no result on localization. Also (verified earlier): at E = 0 no positive lower bound can depend on lambda alone. The question stays open.",
    "P218": "verified (passed hostile audit and blind reconstruction): the answer is yes. For independent V_x with bounded densities and supports, for small abs(eps) and, if d = 1, for every eps != 0, for every nonconstant real analytic f (in particular lambda abs(u)^(2p) u, p >= 1) and almost every V there are arbitrarily small solutions that are almost periodic in time on a full set of frequencies: every eigenfunction of eps Delta + V has a positive action and its own frequency (invariant tori of full dimension, the last item of problem (b) of Bourgain, 2006, for his equation (1.1)). This proof uses a bound for linear combinations of eigenvalues from the same project that was audited twice, but not reconstructed; for small abs(eps) and infinitely many, but not all frequencies there is a second proof without this bound. Also a Diophantine bound for all finite sets of eigenvalues in the localized regime (audited, not reconstructed), and almost-periodic solutions for fixed V with the amplitudes as parameters. Not answered: more general interactions, discrete laws, larger hopping for d >= 2, typical data",
    "P128": "the class S_3 is characterized, the class U is open (AI-generated, passed hostile audit; the result for Cantor sets with eps_j = b/(j+1), b < 1, was reconstructed by an AI agent that saw only the statement, three earlier facts and one sentence of hint that names the main ideas; the result for Cantor sets with sparse large ratios was proved again, in its main case, by four AI agents, two for each direction, that saw only the statements and some earlier facts and in part a hint that names the main ideas; the characterization was audited, but not independently reconstructed; not checked by a human). Let E be a closed set on the circle and, for x in E, let f_x(t) = dist(t,E) / sin^2((x-t)/2). (1) E is in S_3 if and only if it has length zero and the integrals of abs(f_x - f_y) over the circle, x and y different points of E, are bounded below by a positive constant (they may be infinite). Equivalently, E has length zero and of any two points of E at least one sees a fixed amount of gaps of E within a distance comparable to the distance between the two points. So S_3 is invariant under bi-Lipschitz homeomorphisms. The necessity in (1) is a special case of a known criterion. (2) Let E have length zero. If f_x is integrable for only finitely many x in E, then E is in S_3, hence not in U; if it is integrable for uncountably many x, then E is not in S_3. (3) Let the second derived set of E be one point a that E approaches from one side only, and let b_1, b_2, ... be the points x of E with integrable f_x. If the sum of dist(b_k,a)^(1/2) converges, then E is not in U; if b_k tends to a geometrically, then E is in S_3. Both conditions are best possible for the family of all sets with given limit points, but they do not decide each individual set. (4) E has only finitely many two-sided limit points if and only if every image of E under a homeomorphism of the circle is in S_3, and if and only if no such image is in U. (5) A symmetric Cantor set of length zero with ratios eps_j is in S_3 if and only if the sum of eps_j^2 is infinite. There are conditions for such a set to be in U. If eps_j = b/(j+1) for all large j, then it is in U for b < 1; for b > 1 it is not in U by a theorem of Carleson; the case b = 1 is not decided. If the ratios are very small except for d_1, d_2, ... (at most 1/2) in a sparse enough sequence of steps, then a recursion decides whether the set is in U; for d_i = O(1/i) it is in U if and only if the sum over i of (1 - d_1)(1 - d_2)...(1 - d_i) is infinite. No characterization of U is known; the gap that is named in the quotation concerns U and stays open. Also a correction to a proposition and two examples in a paper of Vymenets (1995); the existence theorems of that paper and the theorem of Bourgain remain true",
    "P035": "remark only, no case of the question decided: a betting argument for martingales gives the Dunford-Pettis property for some related spaces and all their duals (the Lipschitz-free spaces of the infinite diamond graph and of the infinite Laakso graph, the quotients of L_1[0,1] by the closed span of any set of Haar functions), and another proof of the theorem of Bourgain for the disc (d = 1); nothing for d >= 2; AI-generated, audited; the theorems on the two families of examples were proved again by another AI agent that was given the statements and the main ideas, not refereed",
    "P306": "verified (passed hostile audit and blind reconstruction): the random wave model can be implemented deterministically on every round sphere S^d, d >= 2 (the literal reading of the question): sums of N zonal harmonics of degree l with separated poles, log N = o(log l), have the Gaussian local limit at a random point if and only if the pairs of poles, weighted by the squared coefficients, become equidistributed; on every closed manifold M a sequence of eigenfunctions with this Gaussian local limit has (vol(M) nu_d + o(1)) lambda^d nodal domains, lambda^2 the eigenvalue (nu_d the Nazarov-Sodin constant; the lower bound for flat tori and domains is due to Ingremeau 2021); an explicit example on S^2. Gaussian at typical points only (high moments diverge). Open: the arithmetic hyperbolic case that Bourgain mentions, Hecke eigenfunctions and other natural bases, manifolds without large multiplicities",
    "P178": "verified (passed hostile audit and blind reconstruction): positive answer for all boundary data: for every bounded domain G in R^3 with smooth boundary, all g in H^{1/2}(dG;S^1), all 0 < eps < 1 and all minimizers, the L^1 norm of the Jacobian of u_eps is at most C_G (1 + abs(g)^2_{H^{1/2}}), up to the boundary; AI-generated proof, not refereed; second paper (audited by AI, not refereed): the bound for minimizers in every dimension N >= 2 (for N = 2 and smooth g due to Comte and Mironescu)",
    "P181": "verified (passed hostile audit and blind reconstruction): positive answer for all boundary data: for every bounded domain G in R^3 with smooth boundary, all g in H^{1/2}(dG;S^1), all 0 < eps < 1 and all minimizers, the Dirichlet integral of abs(u_eps) and the potential energy are at most C_G (1 + abs(g)^2_{H^{1/2}}), up to the boundary; the interior bound was known (Bethuel, Orlandi and Smets 2005); AI-generated proof, not refereed; second paper (audited by AI, not refereed): the same bounds for minimizers in every dimension N >= 2, also for the integrals of (1-abs(u_eps)^2)^alpha abs(grad u_eps)^2, alpha > 0 (for N = 2 and fixed g mostly known)",
    "P003": "answered positively for the RNP (AI-generated proof, audited by AI, not refereed, not checked by a human), the question for the PCP stays open: every real or complex Banach space that fails the Radon-Nikodym property (RNP) has a closed subspace with a Schauder basis (constant at most 58) that fails the RNP. This answers Problem 2 of Diestel and Uhl (1976), which Bourgain repeated as Problem 1 (1980). The same question for the point of continuity property (PCP) is not answered. Addition: if the space is real and fails the convex point of continuity property (CPCP), the subspace can be chosen without the PCP (for real spaces there are formal proofs of the theorem on the RNP and of this addition in Lean 4). Verified for real scalars (passed hostile audit and blind reconstruction); for complex scalars the proof only passed the audits. Known before: the theorem with finite-dimensional decompositions in place of bases (Bourgain 1980), and bases for dual spaces (Bourgain, as reported by Diestel in 1978), for spaces that fail the complete continuity property (Wessel; Ghoussoub, Godefroy and Maurey), for spaces without the PCP that do not contain l^1 (Ghoussoub and Maurey) or satisfy a local condition (Girardi and Johnson), and for Banach lattices. We found no earlier proof of the general case",
    "P151": "No progress on T^2, on unbounded orbits or on rates. A partial result for the one-dimensional case of the PNAS problem, for every power abs(u)^(2q) u with an integer q >= 2: finite growth from small data, sigma > 3; verified (passed hostile audit and blind reconstruction). For i u_t + u_xx = +- abs(u)^(2q) u on the circle and every sigma > 3: for all 0 < delta <= 1 <= K there are a trigonometric polynomial u_0 with H^sigma norm at most delta and a time T such that the solution has H^sigma norm at least K at time T. For data of size eps growth by a fixed factor A needs a time of order eps^(-2q) at least, and C eps^(-2q) is enough for suitable data, with C depending on A. For q = 2 there is also a bound for the time that is polynomial in A and 1/delta. The same holds for odd and for even data, and for phi(abs(u)^2) u with phi real analytic near 0, not constant and with first derivative zero at 0 (then q is the order of the first non-zero derivative). Growth on the circle was known for large data (Kuksin 1997), for other equations, and for the defocusing powers with q >= 3 in norms of small positive order (Carles and Gassot 2025). Not proved: the range 1 < sigma <= 3, equations with a cubic term, typical data. AI-generated, unrefereed, not checked by a human",
    "P191": "verified (passed hostile audit and blind reconstruction; the stronger form below was only audited; its exponent was proposed by the auditor and checked by two other agents), partial: a negative answer to the item \"all (not most) data for equations without parameters\" for the equation i u_t + u_xx = phi(abs(u)^2) u on the circle, phi real analytic with nonzero second derivative at 0, for example the cubic-quintic equation. For every Gevrey or analytic norm, all A > 1, delta > 0 and all small eps there is a trigonometric polynomial of norm at most eps whose solution has norm at least A eps at some time t <= eps^(-4-delta); so the long stability times that Liu and Xiang (2024) proved for most small Gevrey data do not hold for all small data. For the l^1 norms the exponent 4 is optimal. The same holds for Dirichlet and for Neumann conditions. Stronger form: for every given power of 1/eps and every delta > 0 there are, for all small eps, data of norm at most eps such that the norm of the solution exceeds this power at some time t <= eps^(-4-delta), even if the solution is measured in a narrower strip, however narrow. For periodic data the condition on the second derivative can be removed (second note, passed hostile audit and blind reconstruction): if phi is real analytic near 0 and not affine, and q is the least j >= 2 with nonzero j-th derivative at 0, then the stronger form holds with eps^(-2q-delta) in place of eps^(-4-delta), and for the l^1 norms all small data are stable up to the time c eps^(-2q). So for the l^1 norms all small data are stable for longer than every power of 1/eps if and only if phi is affine near 0. Such a failure was expected (Bernier and Camps 2025); for the quintic equation it was known in Sobolev norms (Grebert and Thomann 2012). Not touched: the stability time conjectured by Bourgain, nonlocal equations such as Schrodinger-Poisson, Sobolev norms when the first derivative of phi at 0 is not zero, and much weaker norms, where Bambusi (1999) has a positive result for certain entire data",
    "P257": "verified (passed two hostile audits and a blind reconstruction): on every compact real-analytic surface every real eigenfunction with eigenvalue E >= 1 has total nodal curvature K_phi <= C_M E, for all three definitions of total curvature in the source; this is the stronger form of the question, the order E is attained on the flat torus, and C_M depends only on the surface and is not computed. For smooth metrics K_phi <= C_M (E + sqrt(E) L) with L the length of the nodal set. In one disc of radius about E^(-1/2) with doubling exponent N the bound is C (1+N) log(2+N); in this local bound the logarithm is necessary, already for harmonic functions. The two definitions with polygons, the local bound for equations with a potential, the necessity of the logarithm and the example on the torus passed the two audits only. No human expert has checked the proof. Earlier: explicit bounds on the round sphere (2 pi l(l-1)), flat tori and flat Klein bottles, and order sqrt(E) for separable eigenfunctions. Open: C_M E for all smooth metrics, explicit constants, lower bounds",
    "P032": "Answered negatively (AI-generated proof, audited by AI, not checked by a human; passed two hostile audits and two blind reconstructions, one of them without a hint): the dual of U does not have the Grothendieck property. There is an absolute constant C such that for every n the identity of l^1_n factors through U with norms at most C; so U* contains the spaces l^infinity_n uniformly and has no finite cotype (which answers a further question of Bourgain), some bounded operator from U* to l^2 is not absolutely summing, and some bounded operator from U to L^1 is not 2-summing. The same holds for the space of uniformly convergent Fourier series. The dual of the disc algebra is different: it has the Grothendieck property and cotype 2 (Bourgain). No earlier answer found, but the literature check is incomplete",
    "P089": "partial progress, passed one hostile audit (no complete independent reconstruction): for every real theta > 1, algebraic or not, the averages converge almost everywhere for all f in L^2 with a very weak condition on the Fourier coefficients (a triple logarithm), and for every f in L^2 they are o(log log N) almost everywhere; earlier conditions for real theta had a power of log n (1948) or of log log n (1949, 1951); the question for all f in L^2 and transcendental theta stays open",
    "P192": "passed one hostile audit with independent computations, not reconstructed independently: the expectation that there are no gaps for every lambda different from 0 is false as stated; for almost every frequency there are arbitrarily small couplings with a gap, and for every fixed small coupling a set of frequencies of measure at least c_0 > 0; large coupling, the golden mean and most couplings stay open; addition (audit only): for almost every frequency and every N there are arbitrarily small couplings for which the spectrum has at least N gaps",
    "P311": "partial (AI-generated, not refereed, not checked by a human; passed one hostile audit; audit only, not reconstructed independently): for every small lambda, without arithmetic conditions, the gap inequality (0.12) holds for functions with frequencies between lambda^(-m), m = 16/tau + O(1), and exp(lambda^(-tau/10)); at E = 0 the cut-off must be at least lambda^(2 - 1/(100 tau)). For a fixed lambda the window has finitely many frequencies; the inequality for all high frequencies stays open",
    "P263": "partial (AI-generated, not refereed, not checked by a human; passed one hostile audit; the statement on the density of states also reconstructed independently, with the gap as a hypothesis; the others audit only): for every small lambda and abs(E) <= 2 - delta the averages P_l with l = lambda^(-tau) contract functions with frequencies between lambda^(-m) and exp(lambda^(-tau/12)) by the factor lambda^k; for a fixed lambda these are finitely many frequencies, so the question stays open; with l independent of lambda the cut-off K(lambda) would have to grow faster than every power of 1/lambda; the integrated density of states and the Lyapunov exponent are, up to exp(-lambda^(-1/12)), functions with C^k norm at most lambda^(-C). Smaller scales (even a Lipschitz bound) and higher frequencies stay open",
    "P047": "partial progress (audited, not independently reconstructed; AI-generated proof, not checked by a human). For all finite sequences a_j, b_j in A(D)∗, (Σ‖a_j‖²‖b_j‖²)^{1/2} ≤ C E‖Σ ε_j a_j⊗b_j‖ in A(D²)∗, where E is the mean over all signs ε_j = ±1 and C is an absolute constant; for functionals of tensor rank at most k the cotype 2 inequality holds with the constant C(1+log k). This is partial progress only: the same inequality with a constant that does not depend on k is equivalent to cotype 2 of A(D²)∗, and both questions (cotype 2 and finite cotype) stay open. With the maximum over the signs the first inequality was known for multiples of characters (Kislyakov, 1981) and for the tensors e^{-imx}⊗b_m (Bourgain, 1984 and 1985). With an additional factor C_κ n^κ for n tensors, κ > 0, it follows from an inequality of Bourgain (1984). For the special class of functionals given by functions F_j that all vanish outside the strip abs(x-y) < δ and satisfy abs(F_j) ≤ K‖f_j‖/δ the cotype 2 inequality holds with the constant C(1+log K), which does not depend on δ (added later, audited separately)",
    "P168": "verified (passed hostile audit and blind reconstruction), partial: not a characterization of all X. For the critical Besov and Triebel-Lizorkin spaces with Morrey norms B^s_{p,q}, F^s_{p,q} (1 <= p < infinity, 1 <= q <= infinity) that contain W^{1,d} the question is decided: every F in X is a sum of R_j Y_j with Y_j in L^infinity and in X if and only if s > 1/p; with Y_j in L^infinity only, if and only if s > 1/p, or X = B^{1/p}_{p,1}, or X = F^1_{1,q}. So Q_alpha(R^d) has both properties if and only if alpha > 1/2, and B^{1/p}_{p,1} (1 < p < infinity) is a Riesz-invariant space with the weak property and without the strong one. The strong property also holds for Sobolev spaces over rearrangement-invariant spaces E inside L^{d,infinity} with Boyd indices strictly between 0 and 1. For the classical critical spaces (s = d/p) most of this was known. The F scale, the rearrangement-invariant spaces, the torus, and the missing strong property of B^{1/p}_{p,1} for p > d and for p = 1 passed the audit only. AI-generated, unrefereed, not checked by a human. Open: a condition on a general X, for both properties",
    "P010": "answered positively (AI-generated proof, audited by AI, not refereed, not checked by a human): the answer is yes; for every compact abelian group G each translation invariant subspace of L^1(G) that is isomorphic to L^1(G) is complemented. More generally, for a quasi-Cohen set Lambda either L^1_Lambda is complemented in L^1(G) or the quotient L^1(G)/L^1_Lambda contains a copy of c_0. A main step is close to a criterion of Host and Parreau (1978, 1986). No earlier answer found, but the literature check is incomplete (no access to MathSciNet)",
    "P334": "verified (passed hostile audit and blind reconstruction; AI-generated proof, not checked by a human): positivity of the Lyapunov exponent at every real energy for non-constant real trigonometric polynomials f, in both models of the source. For V(j) = lambda f(K^j x) with any integer K >= 2 it holds for every lambda != 0, uniformly in E and in abs(lambda) >= lambda_1 > 0 (no explicit constant); this covers the cosine over the doubling map at every coupling. For V(j) = lambda f(A^j x) with A in SL_2(Z) hyperbolic it holds for every lambda != 0 except possibly lambda = +-1/abs(c), where c is the coefficient of f at the extreme frequency in the expanding direction, uniformly on closed sets of couplings without 0 and these two values. At these two values a zero occurs for some f over every such A; for given f this can be decided by linear algebra, and for generic coefficients there is none (the last two statements passed the audit only). For general real-analytic f positivity at every energy can fail in both models (Bjerklov). Earlier: explicit constants for the cosine for abs(lambda) >= 0.1125 (computer-assisted), inf_E L >= 0.02066 for abs(lambda) >= 1 and >= 0.00199 for 0.4 <= abs(lambda) <= 1",
    "P318": "a remark, not an answer and not an improvement of Faber-Krahn type: for stationary Gaussian fields in the plane the mean number of closed level lines is given exactly by the mean turning of the level lines over long arcs, the classical bound by the total curvature (Swerling 1962; 0.2251 for random plane waves) is never sharp, and for random plane waves a computer-assisted estimate gives lim N/n < 0.1738, with the device by which L. Eriksson had obtained 0.18856 (working paper, 15 December 2026); the question stays open",
    "P141": "verified (passed hostile audit and blind reconstruction): this realizes a suggestion of Bourgain (1998, p. 20). For his equation iu_t + Au + V*[(dH/d ubar)(u*V)] = 0 on T^d, every d >= 1, with a random Fourier multiplier A_n = a_n + w_n xi_n of the size of n^2, real V^(n) bounded by C exp(-c (log(2+abs(n)))^gamma) for some gamma > 2, and a real polynomial H that is bounded from below and has no terms of degree < 3, for almost every multiplier a compact set of positive Gibbs measure is a disjoint union of infinite-dimensional invariant tori. Its measure is close to 1 for weak coupling or low temperature (low temperature: for H >= 0); without smallness it is positive but extremely small. For d = 1 and H = Q(abs(u)^2) ergodicity fails also on level sets of mass and momentum (without conditioning this is trivial for d = 1, because the momentum is conserved). Nothing is claimed for A = -Laplacian or for the local nonlinearity; slower decay of V^ and full measure stay open; for related lattice systems see Vittot and Bellissard (preprint, 1985)",
    "P027": "verified (passed hostile audit and blind reconstruction): the answer is no; there is a bounded operator from the disc algebra into B(l^2) that has no bounded extension to C(T), and for every d >= 3 there is an operator of norm at most 1 into the d x d matrices all of whose extensions have norm at least c (log d)^(1/2) (log log d)^(-3/2) (not optimised; the known upper bound is C log d). This is different from Pisier's theorem of 1997, whose homomorphism is not completely bounded but has a bounded extension to C(T). No earlier answer found, but the literature check is incomplete. Open: to describe all spaces X for which every operator from the disc algebra into X extends to C(T)",
    "P217": "full proof, passed hostile audits; the blind reconstruction is complete for subgroups of SL(2,C) and conditional for the general case: a proof of the conjecture of Long, Lubotzky and Reid, in the stronger form with a nested family. Every finitely generated subgroup Gamma of GL(n,C) with semisimple Zariski closure, connected or not, has a decreasing sequence of normal subgroups N_j of finite index with trivial intersection such that the Cayley graphs of the quotients Gamma/N_j are a family of expanders (property tau). The N_j are the common kernels of reductions modulo different primes p_1, ..., p_j from a very sparse sequence. The approach of Bourgain and Gamburd through the moduli p^n is not used, and for transcendental entries nothing is proved about it. Known before: entries in a number field (Bourgain-Gamburd, Salehi Golsefidy-Varju, Salehi Golsefidy) and some other classes; for connected and simply connected closures the main step of the general case is due to Avni and Gelander (preprint, arXiv:2510.03492). Property tau for all congruence subgroups stays open",
    "P301": "verified (passed hostile audit and blind reconstruction), partial: on the standard torus of every dimension d the observability inequality from every non-empty open set and in every time T > 0 holds for real bounded time-independent potentials in W^{s,1}(T^d) with some s > 0 (for example bounded functions of bounded variation); as far as we know new for d >= 4. General V in L^infty(T^n), n >= 4, stays open",
    "P046": "verified (passed hostile audit and blind reconstruction): a remark, a short corollary of a published inequality of Bourgain, which does not answer (a) or (b): every l^1-multiplier of A(D^3) is square summable over the set of all n in which two of the three frequencies are positive and comparable, and the inequality for the threefold Riesz projection holds for functions with spectrum in this set; both questions stay open",
    "P284": "verified (passed hostile audit and blind reconstruction), partial: (1) in every dimension d >= 2 the integrated density of states is continuous at every energy, with a modulus of log type, for alloy-type potentials with any non-degenerate single-site law of bounded support (atoms and Bernoulli allowed) and for repulsive Poisson potentials; for d >= 4 this settles a point named as unknown by Germinet and Klein; (2) for every ergodic action of R^d it is continuous for all sampling functions f in C(Omega) outside a meagre and Haar null set. General ergodic potentials stay open for d >= 4",
    "P291": "passed hostile audit (no blind reconstruction), partial: on the flat torus T^n with n = 3 or n >= 4 even, and on every rational flat torus of these dimensions, the uniform resolvent estimate fails on the region abs(Im zeta) >= delta for every delta > 0, because the L^2 -> L^(2n/(n-2)) norms of the projections onto single eigenspaces are unbounded (n = 3, 4 follow from published results; for even n >= 6 we found no earlier proof). Odd n >= 5 and almost every irrational torus stay open",
    "P069": "verified (passed hostile audit and blind reconstruction), partial: (1) the two questions have different answers: for every n >= 3 there is a space X whose ball is a k-fold projection body for every k although no iterate Z^i(B_X) is a linear image of B_X, so Weil's equivalence for polytopes fails for general convex bodies; (2) for unit balls that are linear images of bodies of revolution, n >= 3: X is isometric to the space with ball Z(B_X) if and only if X = l_2^n or X = l_2^(n-1) + R (l_infinity-sum), the iterates of the projection body operator converge to the ball except for cylinders, and the second class is described through the iteration. The general classification stays open",
    "P024": "verified (passed hostile audit and blind reconstruction): d^{1/3}/10 <= S(d) <= pi sqrt(d) + 5 for S(d), the largest value of delta log N_delta(X) over the d-dimensional real normed spaces X, and an equivalent form with the approximate rank of triangular matrices; the lower bound c d^{1/3} for the Hilbert transform constant itself is Bourgain's (1983), and his construction also gives the exponent 1/3 for S(d); the exact exponent, between 1/3 and 1/2, stays open",
    "P412": "verified (passed hostile audit and blind reconstruction): for two particles in almost opposite potentials (theta_2 close to theta_1 + 1/2) a strong contact interaction (|u| > 4 + 2 lambda for v = cos) creates absolutely continuous spectrum and ballistic pairs (announced in 2018-2019 by Bourgain, Jitomirskaya and Kachkovskiy; no published proof is known to us); for exactly opposite potentials dynamical localization is destroyed for every coupling u outside a countable set, so for arbitrarily small u; two particles in the same potential (theta_1 = theta_2) remain open",
    "P049": "partial progress, verified (passed hostile audit and blind reconstruction): the covering estimate holds with the weak type (1,1) constant of the body in place of n log n, hence with n for Euclidean balls; for general convex bodies an improvement is equivalent to an improvement of that constant and stays open",
    "P014": "verified (passed hostile audit and blind reconstruction): the answer is no; for an explicit sequence of spaces X_L of dimension 2^L (a slightly distorted L^1 norm on the leaves of a dyadic tree) the l^infinity-sum of the X_L has the Dunford-Pettis property and the l^infinity-sum of the duals does not",
    "P413": "verified (passed hostile audit and blind reconstruction): for the special phases theta_2 = theta_1 + 1/2 and potentials with v(theta + 1/2) = -v(theta), dynamical localization fails at the excluded energy f(0), also inside the non-interacting spectrum, for all values f(0) outside a countable set; the type of the spectrum there and almost every pair of phases remain open",
    "P411": "verified (passed hostile audit and blind reconstruction): a negative partial result for special phases of measure zero only (with v = cos and theta_2 = theta_1 + 1/2 arbitrarily small contact interactions destroy dynamical localization); the question for almost every pair of phases, for equal phases and for localization in the spectral sense stays open",
    "P371": "verified (passed hostile audit and blind reconstruction): the answer is no for every gamma < 1, for real and for complex scalars, by a construction of L. Eriksson; the variant with constants that depend on the space is open for general spaces of finite cotype",
    "P302": "verified (passed hostile audit and blind reconstruction): on the standard torus T^d the map is Lipschitz on bounded subsets of L^p for all p > d/2 if and only if Bourgain's conjecture on eigenfunctions (P112) holds, and at p = d/2 it is discontinuous for d = 3 and all even d; before: sharp constant on spheres and surfaces of revolution (the sphere case is Kerdelhue 2013)",
    "P026": "verified (passed hostile audit and blind reconstruction): the answer is yes, up to an absolute constant; the analogue with the maximum over signs in place of the average is open",
    "P210": "verified (passed hostile audit and blind reconstruction): the answer is yes for all 0 < s < n; our part is the case of non-integer s with 2 < p <= n - l, the other cases were known, in part only from unrefereed preprints of 2026",
    "P022": "verified (passed hostile audit and blind reconstruction): the answer is no, since alpha(n) >= c delta_1 log n for all large n (short argument); the exact order of growth of alpha(n) is open",
    "P250": "verified (passed hostile audit and blind reconstruction): every odd n >= 3 is a norm-square for K = Q(i) and Q(sqrt -2) only; exact descriptions for D = 1, 2, 3, 7; local-global failures for Q(sqrt -11) and infinite exceptional families for p >= 19",
    "P228": "verified (passed hostile audit and blind reconstruction): Proposition 8 for every q and Theorem 11 for arbitrary D hold for every finite A in C, with no degree dependence; a routine consequence of the weak polynomial Freiman-Ruzsa theorem (the case q = 2 is due to Mudgal); first complete write-up",
    "P238": "verified (passed hostile audit and blind reconstruction): the case n = 2 (two forms, sides at most sqrt p, H_1 H_2 >= p^(1/2+eps)), new when the shorter side is at most p^(1/4); for n = 3, every A and every box with H_(2) H_(3) >= p^(3/4+eps) (no condition on the shortest side), and the full statement when some form depends on one variable or some variable occurs in one form only; the literal statement with sides up to p fails; n = 3 in general and n >= 4 open",
    "P385": "verified (passed hostile audit and blind reconstruction): constants above 2 for products whose coefficient mass is not concentrated at the two ends; the combinatorial conjecture reducing the general case is proved for n <= 6, giving f(n) > 2.0085 sqrt n for 2 <= n <= 6 (f(4) > 2.01256 sqrt 4, f(5) > 2.0244 sqrt 5, f(6) > 2.0215 sqrt 6) (with known computations also n = 7, 9, 10, 11); for every n, Tang's bound f(n) >= 2 sqrt n is strict with an explicit but super-exponentially small margin; a uniform constant above 2 remains open",
    "P063": "verified (passed hostile audit and blind reconstruction): a sufficient condition for C^2 alpha, and a C^infinity alpha that is exceptional on no interval but fails the compactness property; the characterization for smooth alpha is open",
    "P057": "verified (passed hostile audit and blind reconstruction): three differences suffice for 2 <= p < 6, so Bourgain's count is not sharp for any p >= 3; 4 suffice on [6, 48/5), 5 on [48/5, 15), floor(p/3)+1 for every p >= 12",
    "P083": "verified (passed hostile audit and blind reconstruction): the constant is of exact order log K",
    "P127": "verified (passed hostile audit and blind reconstruction): the conjecture is false",
    "P129": "verified (passed hostile audit and blind reconstruction): quasi-invariant, locally in time, for every p >= 6, with an explicit density",
    "P179": "verified (passed hostile audit and blind reconstruction): the minimizers are relatively compact in W^{1,3/2} as eps -> 0, up to the boundary",
    "P212": "verified (passed hostile audit and blind reconstruction): r(n) = max(n#n, n+1), reducing the problem to the classical invariant n#n",
    "P213": "verified (passed hostile audit and blind reconstruction), partial answers only",
    "P252": "verified (passed hostile audit and blind reconstruction): c_0 = 1/2 is the best exponent and it is attained; c_0 <= 1/2 by a lattice example in F_p, and c_0 = 1/2 holds by Lewko's sharp prime-field Szemeredi--Trotter theorem (arXiv:2609.27023v3; unrefereed; its proof checked by our audit, its Lean formalization rebuilt)",
    "P262": "verified (passed hostile audit and blind reconstruction), via Kittle's criterion: absolutely continuous for coupling 1/m at every rational energy, m large; general small coupling open",
    "P275": "verified (passed hostile audit and blind reconstruction): O(log^2 p) queries suffice (the p^{o(1)} form); the O(log p) form is open",
    "P285": "verified (passed hostile audit and blind reconstruction): the authors' expected improvement carried out (nu^2-2nu-2-2/(nu-3)) and exceeded (nu^2-2nu-2-3/(nu-4))",
    "P294": "verified (passed hostile audit and blind reconstruction): the suggested check at q = 384 carried out (constant 72), and the optimal constant is 4 (computer-assisted)",
    "P296": "verified (passed hostile audit and blind reconstruction): for every quadratic sigma and nu = 3 the exponent of h lies between 1 and 5/3 (so 2 is never sharp); exact exponent open",
    "P297": "verified (passed hostile audit and blind reconstruction): partial results for shifted cubics",
    "P299": "verified (passed hostile audit and blind reconstruction): error O(n^(-1/2) (log n)^3), with the optimal exponent 1/2 (Bourgain's Proposition 2 is proved as well); new draft bound, not yet checked by the hostile audit or the blind reconstruction: error O(n^(-1/2)), and the discrepancy over monotone sets is at least (sqrt(2/pi) - o(1))/sqrt(n)",
    "P328": "verified (passed hostile audit and blind reconstruction): the full conjecture E(S_N) << N^{4+eps}",
    "P369": "verified (passed hostile audit and blind reconstruction): negative answer to Problem 10.3 as stated; the intended weaker forms are open",
    "P410": "verified (passed hostile audit and blind reconstruction): r-variational and jump bounds for every p in (1, infinity), using the unrefereed 2026 bound of Mirek, Szarek and Wrobel, whose proof our audit checked",
    "P416": "verified (passed hostile audit and blind reconstruction): count <= C_k(N^{1/k} + omega(q)); the conjecture Q_k(N) <~ N^{1/k} is open",
    "P417": "verified (passed hostile audit and blind reconstruction): the conjecture holds for every n >= 3",
    "P028": "verified (passed hostile audit and blind reconstruction): the converse is equivalent to a finite statement about sign-shattered sets and holds up to a factor log abs(A); it holds for sets of bounded height and for sets with no all-odd relation of even length; the converse itself remains open",
    "P068": "verified (passed hostile audit and blind reconstruction): the exponent can never exceed 1/(n-1), so 2/3 is impossible for n = 3 (a corollary of a 2026 example of Boroczky, Machado and Ramos); 1/(n-1) is attained for nested bodies; the right exponent remains open",
    "P103": "verified (passed hostile audit and blind reconstruction): the loss in Montgomery's conjecture (1.6) must be at least exp(0.03 log N/log log N) (Bourgain: exp((log N)^rho)), by a different example incomparable with (1.11); (1.11) itself holds with every eps < (1-rho)/4",
    "P126": "verified (passed hostile audit and blind reconstruction), elementary partial results: explicit Bose-Chowla B_h sets satisfy (1.11) for eps > alpha/4, beyond the moment method when h >= 3, and no Halasz-Montgomery-type argument goes below alpha/4; squares fail for eps < 1/8, and floor(n^c) (c > 2) and sets with long progressions fail; an explicit set for every eps remains open",
    "P220": "verified (passed hostile audit and blind reconstruction): the constant is the same over Schwartz functions, over bandlimited functions and over L^1, in every dimension and for both signs",
    "P330": "verified (passed hostile audit and blind reconstruction): a qualified yes; for flat vectors and equal-leverage subspaces containing the constant vector, biregular signings reach failure probabilities no SJLT of the class reaches at the same sparsity; only a constant factor in the expectation criterion and, for worst-case T, no gain beyond the gaps between known upper and lower bounds; the paper's main theorem and its subspace theorem hold for uniformly random biregular graphs and for a biregular CountSketch (no loss in the paper's sufficient conditions)",
    "P355": "verified (passed hostile audit and blind reconstruction): on the 2-torus with phase xi_1^2 - theta xi_2^2 and 2 <= p <= 4 the unit-time constant equals N^(o(1)) Lambda_theta(N)^(1/2-1/p), a Diophantine quantity; at p = 4 its exponent is (1/4)(1 - 2/mu(sqrt theta)), so the rational-sharp bound improves by a power unless sqrt theta is a Liouville number (N^(o(1)) for badly approximable, algebraic or almost every theta); a lossless o(N^(1/4)) for every theta that is not a rational square; for every n >= 3 rational independence alone does not suffice; 4 < p < 6 in part and n >= 4 open",
    "P419": "verified (passed hostile audit and blind reconstruction): (eq:49) fails for every q in [1, infinity) at the parity frequency (1/2, ..., 1/2), the third inequality for B^2 included; for q = 2 the failure is implicit in a 2026 remark of Hormozi-Niksinski-Wrobel; whether (eq:49) holds for q = 2 when N >= C d remains open",
    "P239": "verified (passed hostile audit and blind reconstruction): fully explicit, n_0(eps) = exp(exp(max(43, 4/eps))) works in Corollary 2 at the original exponent 463/252; equivalently l_p <= e^4 (log p)^(463/252) for log log p >= 40; also an explicit version with exponent 15/8 and smaller thresholds",
    "P360": "verified (passed hostile audit and blind reconstruction), a routine application of the small-set expansion theorem: for x uniform in X, Pr(T(x) in X) <= mu(X)^((n-k)/(n+k)) = mu(X) exp(2k ln(1/mu)/(n+k)) for all n, k and X, so the guess holds exactly when k ln(1/mu)/n -> 0 (sharp, by subcubes and Hamming balls); the worst-case version has threshold ln(1/mu) = Theta(n/k^2)",
    "P098": "verified (passed hostile audit and blind reconstruction): rigorous lower bound liminf g_n^(1/n) >= 1.1604978313513987 (certified three-point construction of Arman-Bondarenko-Prymak-Radchenko, whose rigorous bound was 1.160235457), with a further certified asymptotic gain of 4.2e-21 by a four-atom construction; the exponential base remains open below sqrt(3/2)",
    "P243": "verified (passed hostile audit and blind reconstruction): no Zariski-dense subgroup of SL(2,Z) containing a parabolic element has a reciprocity obstruction in the sense of Rickards-Stange Definition 2.4 (orbits of primitive vectors, numerators and denominators; one square modulo an explicit integer depending only on the group forces infinitely many squares), and in every Zariski-dense subgroup no Kronecker-symbol certificate excludes squares from an orbit; the finiteness question itself, for groups without parabolic elements as in Bourgain-Kontorovich, is not decided",
    "P317": "verified (passed hostile audit and blind reconstruction): limsup N(phi_n)/n <= (2/j)^2 - eps_1 with eps_1 > 5.332e-5 for Dirichlet eigenfunctions of every bounded open planar set whose complement has finitely many components, about 17000 times the explicit improvement 3.1e-9 of Bourgain, by a sharpened inradius Faber-Krahn stability lemma (reduced exactly to a one-dimensional weighted eigenvalue problem, 485 exact rational certificates) and a linear-program bookkeeping; the method cannot exceed 3.29e-3 with area and inradius alone (claimed, not independently reconstructed); the conjectured sharp constant 2/pi remains open",
    "P037": "verified (passed hostile audit and blind reconstruction): every n-dimensional subspace of l_inf^N with n >= C(log N log log log N)^2 contains a (1+100 eta)-copy of l_inf^m with m >= eta^2 sqrt(n)/(33 log N log log log N) (N >= N_0(eta)), improving the threshold (log N log log N)^2 of Schechtman-Tomczak-Jaegermann; the qualitative threshold n >= log N (log log N)^(omega(1)) is due to Pisier (1981); the range log N << n <= log N (log log N)^(O(1)) remains open",
    "P219": "verified (passed hostile audit and blind reconstruction): certified 0.7545 < A_+(2) <= 0.75529794 and 0.8878 < A_+(3) <= 0.887864 (previous lower bounds 0.5302 and 0.6034; best previously posted upper bound 0.7559639 for d = 2), by computer-assisted certificates checked by three independent programs; lattice lower bounds for A_-(d); in dimensions 4-8 and 3-14 the same method gives certified A_+(d) and A_-(d) within 0.01-1% of the upper values, and the Cohn-Elkies sphere-packing LP bound is not sharp in dimension 7",
    "P145": "verified (passed hostile audit and blind reconstruction): the optimal exponent is at most 7333436741256789074/4016651518191908041 = 1.8257588 over the reals (abelian groups without 2-torsion), improving 1.8263484 (Farnamfar, Nov 2026), and at most 451616340626629890437/247357203904739518438 = 1.8257659 for all abelian groups, improving the all-groups constant 1.8264162 of Farnamfar, by exact entropy certificates each checked by four exact programs including the published checker of Farnamfar; the lower bound is 1.7789888",
    "P312": "verified (passed hostile audit and blind reconstruction): 314 (at least 311) new certified non-free rationals with denominators 23-32 (complete for 23 <= b <= 28 except 19 fractions near 4); an independent proof that numerator 24 is non-free (first in a 2026 preprint of Z. Wang); 51/13, 83/21 and 87/22, three of the six fractions left open by Choi-Jo-Kim-Lee, are non-free by explicit relations, so every rational in (-4,4) with denominator <= 16 is non-free and denominators 21 and 22 are settled; 67/17, 74/19, 75/19 remain open",
    "P327": "verified (passed hostile audit and blind reconstruction): the conjecture is false; for the alphabet {1, 9, ..., 129} (delta = 0.531 > 1/2) every t = 7 mod 8 is admissible, but p^2 - 2 is never a trace for primes p = 1 mod 4, a reciprocity obstruction for traces",
    "P274": "verified (passed hostile audit and blind reconstruction): fully explicit versions of Lemmas ProdSet lin 2 and birat 2, of (Nsmall e) and of Theorems Small_e_s and Medium_e_st; e.g. c_0 <= 32/15 in (Nsmall e) for every delta > 0, and for nu = 2 N(e) <= (e(4 log e + 9))^(1/2) (for e below about p^(2/3)/((4/3) log p + 9)) with no large threshold; the birational thresholds are explicit but doubly exponential",
    "P359": "verified (passed hostile audit and blind reconstruction): Hamming balls are far from extremal; products of minority blocks and of random-lines blocks give omega(log n) <= log(1/t*) <= O(n (log log n)^2/(log n)^2) for the threshold t* of the question (the upper bound side from BKK Theorem 1.3); for fixed density below 1/2 the one-sided exponential form fails at exactly n/2; bounds for the first sub-question; exact values for n <= 8; the order of log(1/t*) remains open",
    "P008": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: the supremum is 2 for real scalars and pi/2 for complex scalars, and it is not attained; an isomorphism T with norm(T) norm(T^-1) <= 1/a < 1/c (c = 1/2 real, c = 2/pi complex) has complemented range with a projection of norm at most (1-c)/(a-c), which is sharp, and at distortion 1/c there is an uncomplemented copy of l^1 in l^1',
    "P009": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: yes; p(lambda, d) <= 32 lambda^2 d^theta with theta = log_4(2 - 1/(9 lambda^2)) < 1/2, so p(lambda, d)/sqrt d -> 0 for every lambda, over real or complex scalars and every measure space (the limit statement is formalized in Lean); the optimal growth order remains open',
    "P077": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: for every d >= 2 the degree-n homogeneous polynomials on the unit sphere of C^d, with the sup norm, are isomorphic to l_inf^dim with a constant depending only on d, uniformly in n (cuts by hypersurfaces, an induction with a fixed isomorphism bound, quantitative transversality and L^2 estimates on the cut varieties)',
    "P088": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: yes; the strong L^2 maximal inequality holds for the Cesaro means A_N f = (1/N) sum_(n<=N) R_n f, so A_N f -> int f almost everywhere for every f in L^2(T) (the Marcinkiewicz-Salem conjecture); L^1 is not addressed',
    "P159": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: no; on the circle, for every smooth Littlewood-Paley cutoff equal to 1 on [0,13/8] and 0 on [7/4, infinity), for every cutoff whose transition has an analytic germ (as in the usual exp(-1/t) construction) and for a residual set of cutoffs, the reverse constant is at least c sqrt(q log log q), so the expected O(sqrt q) bound fails; the true order and cutoffs outside these classes remain open',
    "P206": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found; partial progress: circle maps with different winding numbers and f^(n) = +-g^(n) for all n outside an arbitrarily sparse set of frequencies, on which fixed non-real phases are used; the winding numbers must agree when the signs are periodic outside a finite set; the question with signs at every frequency remains open',
    "P215": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found; partial progress: a power saving for the sums over s consecutive modular roots, uniform in theta, when the order t has a square divisor d^2 with d >= p^eta or 2s-1 factors each at least p^eta; for every t >= p^eps, bounds on average over the generators (short windows) and the sharp mean discrepancy; the uniform case, for example prime order t, remains open',
    "P017": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: no; for every 1 < p < 2 there are n-dimensional spaces E_n with type p constant at most C_p and d(E_n, l^2_n) >= c_p sqrt(n/log(2n)), so no bound K n^(1/2-eps) holds (p = 6/5 already suffices)',
    "P025": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: yes; for an explicit set Lambda of positive integers (the sums L_(2j-1) + sum_(r<=j) +-L_(2r-2), with L_0 = 1 and L_(k+1) = 2^(k+4) L_k), C_Lambda(T) contains a complemented copy of l^2 (embedding of norm at most 1, left inverse of norm at most 2), so it fails the Dunford-Pettis property',
    "P303": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found; partial progress: the doubling is not universal; on the square lattice and on the oriented triangular lattice (the hexagonal walk of the table) explicit real orthogonal coins give a site return operator R whose eigenvalue gaps all exceed 3/100, and so does every coin in an open neighbourhood (computer-assisted, with exact rational certificates checked in Lean); the four tabulated doublings are explained, and the last row has spectrum 2/pi, 2/pi, 8/pi - 2; simplicity of R for generic coins remains open',
    "P367": 'claimed by Lluis Eriksson (2026), checked against this sheet, no fatal gap found: yes; every orthonormal system of n functions bounded by M with the psi_2(C) condition, complex coefficients included, has a subset of size at least (1-eps)n that is Sidon with constant 1/(4r), where r = ((1 + 2 ceil(2M)) ceil(16384 C^2))^ceil(2/eps); the key step is a dimension-free lower bound for the volume of the convex hull of a bounded isotropic subgaussian random vector',
}

# external papers and code for a recorded result, shown after the progress line in the README as (text, url) links.
LINKS: dict[str, list[tuple[str, str]]] = {
    "P008": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-2WP6517F7R8RGTMW/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P008')],
    "P009": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-51FNBF0S5H9Y491S/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P009')],
    "P077": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-7CWDMCEGER8SSBME/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P077')],
    "P088": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-7PV1NQ6QYD82493E/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P088')],
    "P159": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-4W4F0TCQR69W0TVH/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P159')],
    "P206": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-661T1SYYZ48Q8VYP/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P206')],
    "P215": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-42MTAW5X0B9DN8PY/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P215')],
    "P017": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-3YW39GTB319EF8TW/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P017')],
    "P025": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-55MVTF4Q74996RS2/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P025')],
    "P303": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-1SP3Q8Q68P8RQBSG/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P303')],
    "P367": [("Eriksson's paper (AIRR)", 'https://airr.science/papers/ARR-2026-4X97MPCS9P9XCVZQ/'), ('Lean files and proof (GitHub)', 'https://github.com/lluiseriksson/bourgain-problems-lean/tree/main/P367')],
}

SLUGS = {
    "P127": "abghv-interp",
    "P212": "bb-singular",
    "P213": "bb-singular-op4",
    "P252": "bdfkk-c0",
    "P299": "monotone-pnt",
    "P328": "sl2-energy",
    "P369": "sidon-ave",
    "P417": "siegel-caps",
}

AREAS = {
    "P127": "Complex analysis",
    "P212": "Partial differential equations and mathematical physics",
    "P213": "Partial differential equations and mathematical physics",
    "P252": "Additive combinatorics",
    "P299": "Number theory",
    "P328": "Number theory",
    "P369": "Harmonic analysis",
    "P417": "Number theory",
}


def _pages() -> dict[str, dict[str, str]]:
    pages: dict[str, dict[str, str]] = {}

    pages["P127"] = {
        "restatement": r"""
Let \(\mathbb{D}\) be the open unit disc and \(\mathbb{T}=\partial\mathbb{D}\). Let \(\mathcal{H}^1\) be the space of real functions harmonic in \(\mathbb{D}\) whose gradient extends continuously to the closure, with the norm
\[
\|u\|_{\mathcal{H}^1}=\max\big(|u(1)|,\ \|\partial_\tau u\|_{C(\mathbb{T})},\ \|\partial_n u\|_{C(\mathbb{T})}\big),
\]
where \(\partial_\tau\) and \(\partial_n\) are the tangential and inward normal derivatives. For a closed set \(E\subset\mathbb{T}\), the trace space of \((u|_E,\partial_n u|_E)\) is compared with \(C^1(E)\times C(E)\). The interpolation constant \(b_0(E)\) is the least constant in the corresponding estimate; the paper proves \(b_0(E)=b_1(E)=b_2(E)\) for porous \(E\).

Porosity is normalized arc length: \(E\) is porous if some \(c>0\) has the property that every arc \(I\subset\mathbb{T}\) contains an \(E\)-free subarc \(J\) with \(m(J)\ge c\,m(I)\). The porosity \(\operatorname{por}(E)\) is the largest such \(c\).

The paper proves \(b_0(E)\ge c_0\log(1/\operatorname{por} E)\) for an absolute \(c_0>0\), and asks whether the matching upper bound holds. The conjecture in \S1.5.1 and \S3.4 is
\[
b_0(E)\asymp\log\frac1{\operatorname{por} E}.
\]
Section~0.3.2 asks for functions \(\psi,\Psi\) with \(\psi(\operatorname{por} E)\le b_0(E)\le\Psi(\operatorname{por} E)\) and \(\psi\asymp\Psi\) as the argument tends to \(0\). Vymenets conjectured, for the analytic class \(A^1\), the bound \(O(1/\operatorname{por} E)\).
""",
        "previous": r"""
The literature verdict recorded on 5~December 2026, before this argument was counted, is still open. No paper after 1995 was found that settles the comparison of \(b_0\) with \(\log(1/\operatorname{por})\).

The order \(b_0(E_n)\asymp\log n\) for the \(n\)th roots of unity \(E_n=\{\exp(2\pi i k/n)\}\) is Vymenets' theorem (Algebra i Analiz~7 (1995)), not a new result. The sharp coefficient \(2/\pi\) is discussed in the progress section; its novelty against the literature was not checked.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

The conjecture \(b_0(E)\asymp\log(1/\operatorname{por} E)\) is false, and so is Vymenets' conjectured bound \(O(1/\operatorname{por} E)\) for the analytic class \(A^1\). Filling the dyadic arcs \(\{2^{-j}\le|\theta|\le2^{1-j}\}\) with \(N+1\) equally spaced points gives a set of porosity exactly \(1/(4N+2)\) with \(b_0\ge4N\log2\). Filling them with middle-\(\delta\) Cantor sets gives porosity exactly \(\delta/6\) and \(b_0\ge(\log2)\,\delta^{-2}\ge\frac{\log2}{36}\operatorname{por}^{-2}\). Adding such blocks to the \(n\)th roots of unity \(E_n\) gives sets of porosity exactly \(1/n\) with \(b_0\ge\frac{\log2}{36}n^2\), whereas \(b_0(E_n)=(\frac2\pi+o(1))\log n\); so no pair \(\psi\asymp\Psi\) as in \S0.3.2 exists. The order \(\log n\) for \(E_n\) is Vymenets' theorem, and the novelty of the coefficient \(2/\pi\) was not checked against the literature.

Using the published hard half of the duality theorem of Aleksandrov, Bourgain, Giesecke, Havin and Vymenets (\S2.5.2 of their paper), the paper also proves upper bounds that are sharp up to constant factors: the grid sets have \(b_0\asymp N\asymp\operatorname{por}^{-1}\), suitable truncations of the Cantor-filled sets have \(b_0\asymp\operatorname{por}^{-2}\), and every rate \(\operatorname{por}^{-K}\), \(0<K\le2\), as well as \(\log(1/\operatorname{por})\), occurs. Without any duality theorem, conjugate pairs with one-signed real part, which give the lower bounds for the first two families, cannot give more than \(O(\operatorname{por}(E)^{-2})\) on any porous set \(E\). Whether \(b_0(E)=O(\operatorname{por}(E)^{-2})\) for every porous \(E\) remains open.

The proof is written up in the paper ``Free interpolation for harmonic functions on porous sets: the interpolation constant is not logarithmic in the porosity'' (26 pages, 2026).
""",
    }

    pages["P212"] = {
        "restatement": r"""
For \(L=(L_{ij})\in\R^{n\times n}\) and a vector field \(u=(u_1,\dots,u_n)\) write \(L(D)u=\sum_{i,j}L_{ij}\partial_j u_i\), and \(\langle L\xi,\eta\rangle=\eta^T L\xi\).

Bourgain and Brezis prove: if \(L^{(1)},\dots,L^{(r)}\) satisfy
\begin{align*}
\max_{1\le s\le r}\lvert\langle L^{(s)}\xi,\eta\rangle\rvert&\neq 0
&&\text{for all }\xi,\eta\in\R^n\setminus\{0\},\\
\det L^{(s)}&=0&&\text{for all }s,
\end{align*}
then \(\|u\|_{L^{n/(n-1)}(\R^n)}\le C\max_s\|L^{(s)}(D)u\|_{L^1}\). Call these conditions \((N)\) and \((S)\). Open Problem~3 asks for the smallest \(r=r(n)\) for which some \(r\)-tuple of matrices satisfies both. The paper gives \(n+1\le r(n)\le 2n-1\).

Condition \((N)\) for a basis of a subspace \(V\subseteq\R^{n\times n}\) means that
\[
(\xi,\eta)\mapsto\big(\langle L^{(s)}\xi,\eta\rangle\big)_{s}
\]
is a nonsingular bilinear map \(\R^n\times\R^n\to\R^{\dim V}\): it vanishes only if \(\xi=0\) or \(\eta=0\). Write \(n\# n\) for the smallest dimension of the target of any nonsingular bilinear map \(\R^n\times\R^n\to\R^k\). Then \(n\# n=n\) if and only if \(n\in\{1,2,4,8\}\), by the theorem of Hopf, Bott--Milnor, Kervaire and Adams. For \(n\ge 3\), Lam's construction gives \(n\# n\le 2n-2\).
""",
        "previous": r"""
Before this argument, the published bounds were \(n+1\le r(n)\le 2n-1\) (Bourgain--Brezis, 2007). Van Schaftingen, J.\ Eur.\ Math.\ Soc.\ 15 (2013), \S6.3.5, restates Open Problem~3 and introduces \(\ell^*(n,m)\), the minimal number of components of an elliptic canceling first-order operator on \(\R^n\) from \(\R^m\) to some \(\R^\ell\). He proves \(\max(n,m+1)\le\ell^*(n,m)\le n+m-1\), notes \(7\le\ell^*(4,6)\le 8\), and that \(r(n)=\ell^*(n,n)\). No other paper was found that determines \(r(n)\).

The values of \(n\# n\) are a classical problem. They are known for small \(n\) from the Hopf--Stiefel condition, nonimmersion theorems, and explicit multiplications, and unknown in general. For example the tables give only \(33\le 20\# 20\le 35\).
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

For every \(n\ge2\), \(r(n)=\max(n\# n,\,n+1)\), where \(n\# n\) is the smallest \(k\) for which there is a nonsingular bilinear map \(\R^n\times\R^n\to\R^k\). Hence \(r(n)=n+1\) for \(n\in\{2,4,8\}\) and \(r(n)=n\# n\) for every other \(n\ge2\), so Open Problem~3 is equivalent to the classical problem of computing \(n\# n\), which is open in general. Consequently \(r(2),\dots,r(10)=3,4,5,8,8,8,9,16,16\), and, by a construction of Lam that is cited and not re-proved, \(r(n)\le2n-2\) for every \(n\ge3\), with equality for \(n=2^k+1\). The same method gives \(\ell^*(n,m)=\max(n\# m,\,m+1)\) for Van Schaftingen's minimal number of components of an elliptic canceling first-order operator on \(\R^n\) acting on \(\R^m\)-valued maps; in particular \(\ell^*(4,6)=8\).

The proof rests on an identity for maximal minors which, for a generic \((n+1)\)-tuple of matrices, produces singular linear combinations spanning the same space. Values of \(n\# n\) for larger \(n\) are taken from the published tables and are cited, not re-proved.

The proof is written up in the paper ``On the minimal number of singular matrices in an estimate of Bourgain and Brezis'' (14 pages, 2026).
""",
    }

    pages["P213"] = {
        "restatement": r"""
Let \(V\subseteq\R^{n\times n}\) be a linear subspace and let \(\Sigma_V=\{L\in V:\det L=0\}\). Open Problem~4 asks when \(V=\operatorname{span}\Sigma_V\).

A subspace \(W\) has trivial spectrum if no matrix in \(W\) has a nonzero real eigenvalue. Equivalently, since \(W\) is a cone, no matrix in \(W\) has a nonzero invariant vector. For a general field the same sentence is the definition used by de Seguins Pazzis, with the eigenvalue required to lie in the field.

The attack does not claim a classification in every dimension. It claims the statements listed below.
""",
        "previous": r"""
No paper was found that answers Open Problem~4 in full. Van Schaftingen, J.\ Eur.\ Math.\ Soc.\ 15 (2013), Proposition~6.2, identifies ``spanned by singular matrices'' with the cancellation condition for the associated first-order operator. The structure of spaces with trivial spectrum is in Quinlan, Linear Algebra Appl.\ 434 (2011), and de Seguins Pazzis, Trans.\ Amer.\ Math.\ Soc.\ 365 (2013). The status note lists a dimension threshold, a classification at the threshold, an odd-dimensional statement, and a complete answer for \(n=2\) as unaudited at the time of that note. The audit of those statements is the progress section.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

Partial answers only. A subspace \(V\subseteq\R^{n\times n}\) fails to be spanned by its singular elements if and only if \(V=\R A_0\oplus H\) with \(A_0\) invertible and every matrix of \(A_0+H\) invertible, if and only if \(A_0^{-1}H\) has trivial spectrum. Over \(\R\), every subspace of dimension at least \(\binom{n}{2}+2\) is spanned by its singular elements, and this is sharp, since \(\R I\oplus\operatorname{Skew}_n\) is not. For odd \(n\ge3\), \(V\) is not spanned by its singular elements if and only if \(\Sigma_V\) is a linear hyperplane of \(V\). For \(n=2\), every subspace of dimension at least \(3\) is spanned by its singular elements, and a \(2\)-dimensional subspace is spanned if and only if \(\det|_V\) is identically zero or indefinite.

Not claimed: the general-field form of the dimension bound and the classification of the subspaces of dimension \(\binom{n}{2}+1\), which are quoted from Quinlan and de Seguins Pazzis. Open Problem~4 remains open in general.

The proofs are written up in the paper on Open Problem~3, ``On the minimal number of singular matrices in an estimate of Bourgain and Brezis'' (14 pages, 2026).
""",
    }

    pages["P252"] = {
        "restatement": r"""
Let \(p\) be a prime and let \(A,B\subseteq\mathbb{F}_p\). The additive energy is
\[
E(X,Y)=\#\{(x_1,y_1,x_2,y_2)\in X\times Y\times X\times Y:x_1+y_1=x_2+y_2\}.
\]
Bourgain's Theorem~C, in the normalization quoted by Bourgain--Dilworth--Ford--Konyagin--Kutzarova as their Proposition~3, says: if \(|A|\ge|B|\), then for some \(c_0>0\),
\[
\sum_{b\in B}E(A,bA)\ll\Big(\min\Big(\frac{p}{|A|},\,|B|\Big)\Big)^{-c_0}|A|^3|B|.
\]
The sum runs over \(b\in B\), and \(bA=\{ba:a\in A\}\). They ask for the best possible \(c_0\). The same paper records an extension of the shape of the inequality to the range \(|A|<|B|\).

The example \(A=B=\{1,\dots,\lfloor\sqrt{p}\rfloor\}\) gives the upper constraint \(c_0<1\). A larger \(c_0\) is a stronger upper bound.
""",
        "previous": r"""
The question is stated in Bourgain--Dilworth--Ford--Konyagin--Kutzarova, Duke Math.\ J.\ 159 (2011), and in Bourgain, Geom.\ Funct.\ Anal.\ 18 (2009). No paper through 5~December 2026 determines the optimal \(c_0\).

The hostile audit of the later argument checked the published exponents and corrected one citation:
\begin{itemize}
\item Murphy--Petridis, arXiv:1701.01635, prove \(\sum_{\xi\in X}E^+(A,\xi A)\ll|A|^3|X|^{2/3}\) for \(|A|\ll p^{2/3}\) and \(|X|\le|A|^3\). That is \(c_0=1/3\) in that range. The audit says the correct pointer is their Lemma~13 (TeX label \texttt{lem:3}), not ``Lemma~3''.
\item Earlier explicit values, all unconditional and in various ranges: \(1/4\) (Rudnev, as reported by Petridis), \(1/308\) and \(1/2240\) (Glibichuk), and \(1/10430\) (Bourgain--Glibichuk), the constant quoted by BDFKK.
\item Ford--Kutzarova--Shakan (2022) and the STOC version of BDFKK both entertain the possibility that every \(c_0<1\) works.
\end{itemize}
The real-variable analogue of the lower-bound example below, at every scale, is already in Guth--Silier, arXiv:2112.00306. The audit requires the novelty claim to be narrowed to the prime-field consequence for Theorem~C.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

Unconditionally, \(c_0\le1/2\). Let \(M\ge2\) and \(N\ge M^2\) be integers, let \(p>NM^2\) be prime, and let \(A=\{1,\dots,N\}\) and \(B=\{uv^{-1}:u,v\in\{1,\dots,M\}\}\). Then \(|B|\le|A|\), \(\min(p/|A|,|B|)=|B|\), and
\[
\sum_{b\in B}E(A,bA)\ge\frac{2/3-1/M}{\sqrt2}\,|A|^3|B|^{1/2}\ge\frac{1}{6\sqrt2}\,|A|^3|B|^{1/2},
\]
so no exponent \(c_0>1/2\) is admissible; this rules out the published suggestions that \(c_0\) could be taken close to \(1\). The underlying integer example is classical (Erd\H{o}s's lattice example; the real analogue is in Guth--Silier); what is new is its transfer to \(\F_p\) and the consequence for Theorem~C.

Conversely, \(c_0=1/2\) is admissible. With the sharp prime-field Szemer\'edi--Trotter bound of Lewko (arXiv:2609.27023v3, Theorem~1, inequality~(4)), \(I(P,\mathcal L)\le3(|P||\mathcal L|)^{2/3}+|P|+|\mathcal L|+|P||\mathcal L|/p\), as input, the argument of Murphy and Petridis gives \(\sum_{b\in B}E(A,bA)\le85\,\min(|A|,|B|,p/|A|)^{-1/2}|A|^3|B|\) for all nonempty \(A\subseteq\F_p\) and \(B\subseteq\F_p^\times\). So \(c_0=1/2\) is the best possible value, and it is attained. Lewko's preprint, and the independent one of Miao and Xie (arXiv:2609.35190; the same bound with unspecified constants), are, as far as we know, unrefereed; our audit checked Lewko's proof, and his Lean formalization of the bound compiles and passes the kernel check, with a formal statement that is exactly the bound used. The best exponent found in the literature is \(1/3\), due to Murphy and Petridis, for \(|A|\ll p^{2/3}\).

The proof is written up in the paper ``On the exponent in a sum-product energy estimate of Bourgain'' (7 pages, 2026).
""",
    }

    pages["P299"] = {
        "restatement": r"""
Identify \(0\le x<2^n\) with its binary digits \((x_0,\dots,x_{n-1})\in\{0,1\}^n\), where \(x=\sum_j x_j 2^j\). A function \(f\) on the cube is monotone if \(x_j\le y_j\) for every \(j\) implies \(f(x)\le f(y)\). Let \(\Lambda\) be the von Mangoldt function, with \(\Lambda(0)=0\), and write
\[
\mu(f)=2^{-n}\lvert f^{-1}(1)\rvert
\]
for the mean of a Boolean \(f\) over the whole cube. All primes but \(2\) are odd, so one extends a monotone function on the odd subcube \(\{x_0=1\}\) by zero; the extension is monotone, and \(\mu\) is the mean of that extension.

Bourgain's theorem in the journal is a lower bound: if \(f\) is monotone, supported on the odds, and \(\mu(f)>c>0\), then
\[
\sum_{0<x<2^n}\Lambda(x)\,f(x)>2\big(1-o(1)\big)\,2^n\,\mu(f).
\]
The mean of \(\Lambda\) on the odds is \(2+o(1)\), so decorrelation would give the two-sided formula \(2^{n+1}\mu\). On p.~298 he writes that (1.1) is only a lower bound, that an asymptotic formula in this generality is not obvious, and that he leaves it as an open problem.

The Walsh functions are \(w_S(x)=\prod_{j\in S}(1-2x_j)\) for \(S\subseteq\{0,\dots,n-1\}\), and \(\hat g(S)=2^{-n}\sum_x g(x)w_S(x)\).
""",
        "previous": r"""
The lower bound above is Bourgain, J.\ Anal.\ Math.\ 124 (2014), Theorem~1; the arXiv version (arXiv:1211.6760) has a weaker constant. Asymptotic formulas were already known for intervals, for subcubes (prescribed binary digits), and for thresholds of the binary digit sum near \(n/2\). The general monotone case was open on 5~December 2026.

The proof of the lower bound uses a smallness statement for the low-degree Walsh mass of \(\Lambda\), Proposition~2 of the paper. In the normalization of the arXiv text: if \(n_0<n^{4/7}(\log n)^{-2}\), then for large \(n\),
\[
\sum_{\substack{|S|\le n_0\\ S\neq\emptyset,\{0\}}}\lvert\hat\Lambda(S)\rvert^2<e^{-n^{3/7}}.
\]
The journal pages that would contain the proof of this proposition were not available for the audit. The proposition is treated as a hypothesis. It is the same hypothesis Bourgain's own theorem depends on.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

The asymptotic formula holds unconditionally, with no density assumption. There are absolute, effectively computable constants \(C\) and \(n_1\) such that for every \(n\ge n_1\) and every monotone \(f:\{0,1\}^n\to[0,1]\) vanishing at the even integers,
\[
\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu(f)\Big|\le C\,2^n\,n^{-1/2}(\log n)^3,\qquad\mu(f)=2^{-n}\sum_{x<2^n}f(x).
\]
The exponent \(1/2\) is optimal: an elementary construction gives, for every \(n\ge250\), an explicit monotone \(f\) supported on the odd integers whose error exceeds \(2^n/(10\sqrt n)\). Statements for arbitrary monotone functions and for the number of primes they capture follow.

Bourgain's Proposition~2 is proved in full, in the larger range \(1\le m\le c_0n/(\log n)^2\): for all large \(n\),
\[
\sum_{1\le|S|\le m,\ S\ne\{0\}}\hat\Lambda(S)^2\le\exp\big(-c_0\min\{\sqrt n,\ n/(m\log n)\}\big),
\]
with an effective \(c_0>0\) and without Siegel's theorem. This completes an estimate whose proof Bourgain only sketched.

The proofs are written up in the papers ``An asymptotic prime number theorem for monotone Boolean functions'' (14 pages, 2026) and ``Walsh--Fourier coefficients of the von Mangoldt function at low levels'' (25 pages, 2026).

\paragraph{A sharper bound (new draft, 13 December 2026).}
\textbf{Label: new draft bound, recorded here; not yet checked by the hostile audit or the blind reconstruction.}

A new draft removes the logarithmic factors and identifies the constant in the lower bound. In the notation above it asserts that, for all large \(n\) and every monotone \(f:\{0,1\}^n\to[0,1]\) vanishing at the even integers,
\[
\Big|\sum_{0<x<2^n}\Lambda(x)f(x)-2^{n+1}\mu(f)\Big|\le C\,2^n\,n^{-1/2}
\]
with an absolute constant \(C\). Let \(X\) be a uniform odd integer and \(P\) a uniform odd prime below \(2^n\), and let \(D_n\) be the largest value of \(\lvert\Pr(P\in A)-\Pr(X\in A)\rvert\) over monotone sets \(A\) of odd integers. Then the draft gives
\[
\frac{\sqrt{2/\pi}-o(1)}{\sqrt n}\le D_n\le\frac{C}{\sqrt n}.
\]
The lower bound uses two monotone sets built from adjacent middle layers that contain exactly the same primes. For the upper bound, \(\Lambda-2\cdot\mathbf 1_{\mathrm{odd}}\) is split into two parts. The first collects the additive frequencies near rationals with odd denominators whose binary expansions are regular; it is bounded and nearly orthogonal to monotone functions. The second has exponentially small Walsh mass below a fixed proportion of the levels. Two more ingredients finish the proof: a sieve bound for the prime weight moved by one binary digit, weighted by squares of low-degree Walsh polynomials, and a comparison of one-sided smoothings at consecutive dyadic scales. The draft also shows that a Walsh gap alone gives only \((\log n)/\sqrt n\) for densities of size \(O(n)\). The analytic inputs, a log-free zero-density estimate and Iwaniec's zero-free region for moduli that are powers of \(2\), are cited and have not been rechecked.

The write-up is the note ``The sharp error term in the prime number theorem for monotone Boolean functions'' (12 pages, 2026), \url{https://github.com/paatai/bourgain-problems/blob/main/papers/p299-sharp-error-monotone-pnt.pdf}. Until the new bound passes the audit, the verified result above remains the recorded result for this problem.


""",
    }

    pages["P328"] = {
        "restatement": r"""
Let \(\|\,\cdot\,\|\) be a norm on \(M_2(\R)\cong\R^4\). The statements are independent of the choice up to the value of the implied constant, because any two norms are comparable and the counting function is monotone. The Frobenius norm is the one used in the proofs. Set
\[
S_N=\{\gamma\in\mathrm{SL}_2(\Z):\ \|\gamma\|<N\}
\]
and write \(E(A)\) for the additive energy
\[
E(A)=\#\{(a,b,c,d)\in A^4:a+b=c+d\}.
\]
The conjecture of Bourgain and Kontorovich (Discrete Analysis 2018:6, arXiv:1310.7190, \S6) is that the energy is as small as a four-term arithmetic progression count allows:
\[
E(S_N)\ll_\varepsilon N^{4+\varepsilon}\qquad\text{for every }\varepsilon>0.
\]
The trivial bound, from \(|S_N|\ll N^{2+\varepsilon}\) and the observation that three elements determine the fourth up to a divisor, is \(E(S_N)\ll_\varepsilon N^{5+\varepsilon}\). Their Theorem~1.32 removes a small exceptional set: for every small \(\kappa>0\) there is \(S_N'\) with \(|S_N\setminus S_N'|<N^{2-\kappa}\) and \(E(S_N')\ll N^{4+2\kappa+\varepsilon}\).
""",
        "previous": r"""
On 5~December 2026 the full-ball bound in print was the trivial \(N^{5+\varepsilon}\). Nothing with an exponent strictly below \(5\), for the whole ball \(S_N\), was found. The excised bound of Bourgain--Kontorovich is the published substitute for the conjecture. The cone decoupling used below is Guo--Oh, Math.\ Proc.\ Cambridge Philos.\ Soc.\ 168 (2020), Theorem~1.2.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

For any norm, \(N^4\ll E(S_N)\ll_\varepsilon N^{4+\varepsilon}\): the conjecture of Bourgain and Kontorovich holds for the whole ball, with nothing removed, and the exponent \(4\) is optimal. More generally \(N^4\ll E(\Gamma\cap B_N)\ll_\varepsilon N^{4+\varepsilon}\) for every subgroup \(\Gamma\) of \(\mathrm{SL}_2(\R)\) commensurable with a conjugate of \(\mathrm{SL}_2(\Z)\), and for cocompact arithmetic Fuchsian groups \(E(X)\ll N^{2+\varepsilon}|X|\) for every set \(X\) of elements of norm less than \(N\). The classes \(M\ne0\) with \(\det M\in\{0,4\}\), the only nonzero classes for which \(\{g:\det g=\det(M-g)=1\}\) can contain a rational line, contribute \(N^{3+o(1)}\) to \(E(S_N)\).

The proof attaches to each matrix a canonical line through it, sorts \(S_N\) into layers, and decouples each layer at two scales. Its deep input is the cone decoupling theorem of Guo and Oh cited above, whose hypotheses the audit verified for the determinant cone with explicit constants. No new application is claimed; in particular, the level-of-distribution application of Bourgain and Kontorovich is not new.

The proof is written up in the paper ``The additive energy of \(\mathrm{SL}_2(\Z)\): a proof of a conjecture of Bourgain and Kontorovich'' (20 pages, 2026).


Claimed, not independently reconstructed: the bound \(E(X)\ll N^{2+\varepsilon}|X|\) for the groups that come from quaternion algebras over totally real fields other than \(\mathbb Q\) (over \(\mathbb Q\), and for the groups commensurable with a conjugate of such a unit group, it passed the full gate).
""",
    }

    pages["P369"] = {
        "restatement": r"""
Let \((\Omega,\mu)\) be a probability space. A system \(\phi_1,\dots,\phi_n\in L^2(\mu)\) is orthonormal and \(\psi_2(C)\) when
\[
\Big\|\sum_j a_j\phi_j\Big\|_{\psi_2}\le C\Big(\sum_j|a_j|^2\Big)^{1/2}
\]
for all scalars \(a_j\), with \(\|F\|_{\psi_2}=\inf\{t>0:\mathbb{E}\exp(F^2/t^2)\le 2\}\) (Orlicz norm; the choice of the constant \(2\) only changes \(C\) by a factor). The system is uniformly bounded by \(M\) when \(\|\phi_j\|_\infty\le M\).

Let \(r_j\) be independent random signs, and let \(x_j\) be vectors in a normed space \(X\). Bourgain and Lewko prove
\[
\int\Big\|\sum_j\phi_j\,x_j\Big\|\,d\mu
\lesssim CM\int\Big\|\sum_j r_j\,x_j\Big\|.
\]
Problem~10.3 asks whether, for an orthonormal \(\psi_2(C)\) system that is uniformly bounded by \(M\), this inequality reverses: whether a finite constant \(K=K(C,M)\), independent of \(n\), of the system, and of the vectors, satisfies
\[
\mathbb{E}\Big\|\sum_j r_j x_j\Big\|
\le K\int\Big\|\sum_j\phi_j x_j\Big\|\,d\mu.
\]
The scalar case \(X=\R\) is not a counterexample. The vectors have to be allowed to lie in an arbitrary normed space. A note added to the paper records that an affirmative answer would imply that a Rademacher--Sidon system has Sidon two-fold and three-fold tensors. That tensor question is not settled by a negative answer to the literal inequality.
""",
        "previous": r"""
Problem~10.3 is stated in Bourgain--Lewko, Ann.\ Inst.\ Fourier 67 (2017), arXiv:1504.05290. The status search on 5~December 2026 found no published answer. Pisier proved that the two-fold tensor of a \(\psi_2\) orthonormal system is Sidon, which is a different statement (their Problem~10.2). The same paper of Bourgain--Lewko contains orthonormal \(\psi_2\) systems that fail to be Sidon, with \(\|\sum a_j\phi_j\|_\infty\lesssim(\log n)^{-1/2}\sum|a_j|\).
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

Problem~10.3 as stated has a negative answer. For every \(n\ge2\) there are a real orthonormal system \(\phi_1,\dots,\phi_n\) with \(\|\phi_j\|_\infty\le\sqrt2\) that satisfies the \(\psi_2\) condition with constant \(4/\sqrt3\), for real and for complex coefficients, and vectors \(x_1,\dots,x_n\) in the unit ball of real \(\ell_\infty^m\), \(m\le n\), such that
\[
\mathbb{E}\Big\|\sum_jr_jx_j\Big\|\ge\max\big\{1,\ 0.08385\sqrt{\log_2n}\big\}\int\Big\|\sum_j\phi_jx_j\Big\|\,d\mu ;
\]
so the best reverse constant is at least \(0.1007\sqrt{\ln n}\), and no constant independent of \(n\) exists. The system consists of independent copies of a stopped random walk, and the failure persists among Sidon systems.

Conversely, the reverse inequality holds with constant \(\sqrt2\,C^2\) for scalars, Hilbert spaces and \(L^p\), \(p\le2\), and with constant \(2C^2\sqrt{\ln2m}\) in real \(\ell_\infty^m\), which is sharp up to a constant factor. Open: whether Rademacher--Sidon systems have Sidon two- or three-fold tensors, and the weaker converses of the inequality related to that question; also whether the reverse constant is \(O(\sqrt{\log n})\) for every system.

The proof is written up in the paper ``Rademacher averages cannot be uniformly dominated by bounded subgaussian orthonormal averages'' (13 pages, 2026).
""",
    }

    pages["P417"] = {
        "restatement": r"""
For an integer \(\lambda\ge 1\) and a dimension \(n\ge 3\), write \(N_n(\lambda)\) for the number of \((n-1)\)-tuples of lattice points on the sphere of radius \(\sqrt{\lambda}\) in \(\Z^n\) that all lie in some common cap of Euclidean radius \(\lambda^{1/(2(n-1))}\):
\begin{align*}
N_n(\lambda)=\#\big\{(x^1,\dots,x^{n-1})\in(\Z^n)^{n-1}:\
&|x^i|^2=\lambda\text{ for all }i,\\
&|x^i-x^j|<\lambda^{1/(2(n-1))}\text{ for all }i\neq j\big\}.
\end{align*}
The conjecture of Bourgain and Demeter, display~(11) of the paper, is that for every \(\varepsilon>0\),
\[
N_n(\lambda)\ll_\varepsilon\lambda^{(n-2)/2+\varepsilon}.
\]
They prove it for \(n=4\). The case \(n=3\) is earlier (Bourgain--Rudnick--Sarnak). For \(n=5\) the conjectured bound is \(\lambda^{3/2+\varepsilon}\), and the trivial bound recorded in the notes is \(\lambda^{7/4+\varepsilon}\).

The exponent \((n-2)/2\) is the size of the full sphere: the representation number \(r_n(\lambda)\) is already of that order on average, and for \(n=5\) the diagonal tuples give \(N_5(\lambda)\ge r_5(\lambda)\gg\lambda^{3/2}\). The \(\varepsilon\) cannot be removed from the conjecture by a power saving.
""",
        "previous": r"""
Proved before this project: \(n=3\) (Bourgain--Rudnick--Sarnak, 2017) and \(n=4\) (Bourgain--Demeter, 2020, the paper cited above). The search through 5~December 2026 found no proof, claim, or restatement of the case \(n\ge 5\).

The \(n=4\) argument uses local densities of \(4\times 4\) Gram matrices represented by the identity form. Those densities are quoted from Bourgain--Demeter, Int.\ Math.\ Res.\ Not.\ (2015), Propositions~4.2 and~4.6. There is a gap at the prime \(2\): the Hensel step in that paper needs a Jacobian that vanishes identically at \(p=2\). The gap is in an input to the published \(n=4\) proof. It is not hidden below.
""",
        "progress": r"""
\textbf{Label: verified (passed hostile audit and blind reconstruction).}

The conjecture holds in every dimension: for every \(n\ge3\) and \(\varepsilon>0\), \(N_n(\lambda)\le C_{n,\varepsilon}\lambda^{(n-2)/2+\varepsilon}\) for every integer \(\lambda\ge1\), and the bound is sharp up to the factor \(\lambda^\varepsilon\). The same bound holds for pairwise distances less than \(c\lambda^{1/(2(n-1))}\), for every fixed \(c>0\); in particular, the \((n-2)\)-nd moment of the number of lattice points in caps of radius \(\lambda^{1/(2(n-1))}\) is \(O_{n,\varepsilon}(\lambda^{(n-2)/2+\varepsilon})\). On average over \(\lambda\) the factor \(\lambda^\varepsilon\) can be dropped: \(c_nX^{n/2}\le\sum_{\lambda\le X}N_n(\lambda)\le C_nX^{n/2}\).

The proof combines Siegel's mass formula with a bound for local densities that holds at every prime, including \(p=2\), an averaging estimate for greatest common divisors of minors, and a treatment of degenerate configurations. The local bound also supplies the case \(p=2\) of the local density estimates of Bourgain and Demeter, whose published proofs treat odd primes. The cases \(n=3\) (Bourgain--Rudnick--Sarnak) and \(n=4\) (Bourgain--Demeter) were known.

The proof is written up in the paper ``Lattice points in small caps on spheres in all dimensions'' (39 pages, 2026).
""",
    }
    return pages


PAGES = _pages()
