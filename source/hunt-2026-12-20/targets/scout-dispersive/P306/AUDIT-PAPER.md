# P306, paper "Explicit sums of zonal harmonics and the random wave model on round spheres": hostile audit, round 2

This report was written by an AI agent, the same one that wrote `AUDIT.md`. No human has checked it. 22 December 2026, 11:15 UTC.

**Verdict: VALID WITH MINOR FIXES.** I found no gap and no error in the proofs. The eight required fixes concern the text: two sentences of the abstract, credit, one
example that is promised as explicit but is not, one ambiguous sentence in a proof, two entries of the bibliography, and the Provenance section. The fallback to the
weaker audited theorems is not needed.

## 0. What was audited

- `papers/p306-random-wave-model-zonal-sums.tex`, 58560 bytes, 544 lines, file time 10:20:41 UTC, sha256
  `6875cb70fe9a103a3d3d35634b548b8e8264de91abbe16ffefebcefc93f40750`.
- `papers/p306-random-wave-model-zonal-sums.pdf`, 13 pages, sha256 `43943a3aa687916fdbaa3297e736435c45de9559cb64853c2b5a80c2809698fc`.
- A copy of the tex file is in `audit/paper/audited-version.tex`. I compiled it: no LaTeX warnings, and the text of my PDF is identical to the text of the PDF in
  `papers/`.
- "l. 50" means line 50 of this tex file. Numbers of theorems and formulas are those of the PDF.

**Independence.** Section 6 follows the sketch in remark R of `AUDIT.md`, and dropping the assumption max c_j^2 -> 0 follows remark S. Both remarks are mine, so for
these parts I am not an independent referee. Two things reduce the problem. (a) Theorem 2 has a second proof by another route: `BLIND.md`, Section 8 (another AI
agent, from the statement alone) uses N(f) = int dx/|Omega(x)|, where Omega(x) is the nodal domain of x. I have now read that section line by line and found no
error. It is written for spheres, but it uses the sphere only in its Lemma 10(a) (lower bound for the volume of a nodal domain) and in the volume density of normal
coordinates. With (6.3) of the paper in place of Lemma 10(a) the same text proves Theorem 2 on every closed manifold. (b) In Theorem 1, (ii) => (iii), the tail
argument with Z_l is the author's; mine was different (a zero of J_0).

## 1. Required fixes

The script `audit/paper/apply_fixes.py` contains the same texts. It applies them to a copy of the paper and stops if an old text does not occur exactly once. The
result compiles without warnings (14 pages).

**F1. Abstract, l. 50.** (S2) also excludes that a pole is close to the antipode of another pole. Without this the next sentence of the abstract is false: take l
odd, equal coefficients and equidistributed poles that come in antipodal pairs y, -y. Then the weights are equidistributed, but the sum is identically 0.

OLD

```
and the poles are not too close to each other.
```

NEW

```
and no pole is too close to another pole or to the antipode of another pole.
```

**F2. Credit for the lower bound, ll. 50, 120, 159 and 172.** Ingremeau proves Corollary 6 for bounded domains in R^d and for flat tori: on p. 1 he takes "an open
set in R^d, or Omega = T^d", Remark 1 extends Section 2 to T^d, and the proof of Proposition 5.3 works there without change. On manifolds local weak limits depend on
a choice of frames, and he writes "these issues will be pursued elsewhere". The abstract and l. 120 credit him with the lower bound on every closed manifold; ll. 159
and 172 forget the tori (l. 85 has them).

Correction: my first message to the coordinator (11:14 UTC) had F2 without the flat tori and without ll. 159 and 172. The texts below replace it.

OLD (l. 50)

```
; the lower bound is due to Ingremeau. Our examples
```

NEW

```
; for domains in $\R^d$ and flat tori the lower bound is due to Ingremeau. Our examples
```

OLD (l. 120)

```
The lower bound is due to Ingremeau, who also has
```

NEW

```
For domains in $\R^d$ and flat tori the lower bound is due to Ingremeau, who also has
```

OLD (l. 159)

```
domain in $\R^d$, RWM assumed &
```

NEW

```
domain or $\T^d$, RWM assumed &
```

OLD (l. 172)

```
for domains in $\R^d$ \cite[Corollary~6]{In21}.
```

NEW

```
for domains in $\R^d$ and flat tori \cite[Corollary~6]{In21}.
```

**F3. Comment (c) after Corollary 4, l. 141.** The abstract and l. 68 promise explicit examples for every d >= 2. For d >= 3 the only support is comment (c), and it
ends with "if N(l) -> infinity slowly enough" without saying how slowly. The comment is true, but as it stands the sequence is not explicit. The addition makes it
explicit; I checked it (item 23 and Section 7 below).

OLD

```
If $N(l)\to\infty$ slowly enough, then (S1), (S2) and (E) hold for the first $N(l)$ points and equal weights.
```

NEW

```
If $N(l)\to\infty$ slowly enough, then (S1), (S2) and (E) hold for the first $N(l)$ points and equal weights. For example, let $\alpha_i$ be the square root of the $i$-th prime number, and let the first coordinate $u_1(x)$ be the measure of the ball around the north pole that has $x$ on its boundary. This is a Lipschitz function on $S^d$ with $u_1(-x)=1-u_1(x)$, and the distance from $m\sqrt2$ to the nearest integer is at least $c/m$ for all $m\ge1$. So $\rho_l\ge c/N(l)$ as in the proof of Corollary~\ref{cor:explicit}, and every sequence $N(l)\to\infty$ with $\log N(l)=o(\log l)$ is allowed.
```

**F4. Summary of what is new, l. 174.** "The case mentioned above" is not clear, because three cases are mentioned above (d = 2 with bounded nodal length, sums of
plane waves, trigonometric polynomials).

OLD

```
and the upper bound in Theorem~\ref{thm:nodal}, except in the case mentioned above.
```

NEW

```
and the upper bound in Theorem~\ref{thm:nodal}, except for $d=2$ under the assumption on the length of the nodal set and for the special functions mentioned above.
```

**F5. Proof of (ii) => (iii), l. 417.** "The last equation" is int H dmu^s = int H dmu = 0. For odd degree only int H dmu^s = 0 is true in general, and only this is
needed.

OLD

```
For spherical harmonics of odd degree the last equation holds by symmetry.
```

NEW

```
For a spherical harmonic $H$ of odd degree we have $\int H\,d\mu^s=0$ by symmetry.
```

**F6. Bibliography, [ABL22], l. 500.** The paper is accepted: HAL (hal-03918418) has "Journal of Topology and Analysis, In press", and the homepage of E. Le Masson
says the same. I found no volume or page numbers in Crossref.

OLD

```
arXiv:1810.05601v2, 2022. Preprint, not refereed.
```

NEW

```
J. Topol. Anal., to appear; arXiv:1810.05601v2, 2022.
```

**F7. Bibliography, [GR26], l. 518.** Version 2 thanks "the anonymous referee", so "not refereed" may be false.

OLD

```
arXiv:2305.14906v2, 18 October 2026. Preprint, not refereed.
```

NEW

```
arXiv:2305.14906v2, 18 October 2026. Preprint.
```

**F8. Provenance, ll. 482-495.** Delete the comment block that begins with "% TODO (waiting for the coordinator)" and insert the text below. It is true only if F1 to
F7 are applied. Line 496 stays; it is true (`code/checks.py`).

NEW

```
An earlier version, in which Theorem~\ref{thm:main} had the additional assumption $\max_jc_j^2\to0$ and Theorem~\ref{thm:nodal} was proved for round spheres only, was audited by a second AI agent. A third AI agent, which saw only the statements, wrote its own proofs of the two theorems and of Corollary~\ref{cor:explicit} (December 2026). The stronger statements of the present paper go back to remarks of the second agent, and Section~\ref{sec:nodal} follows its sketch. The same agent also audited the present paper (result: valid with minor fixes, which are included here). For the new parts this audit is not independent.
```

## 2. Optional changes

Exact texts are in `audit/paper/apply_fixes.py` (option `--optional`); the result compiles without warnings.

- O1, l. 153 (table): "explicit" -> "deterministic" for [In21, Thm. 1]. His functions are explicit for each energy, but the theorem holds only for "a density 1
  sequence" of energies that is not given.
- O2, l. 157 (table): Meckes fixes an odd degree l (her Section 3.2 and Theorem 10).
- O3, l. 120: on S^2 the assumption of Ingremeau on the nodal length holds, because S^2 is real analytic (Donnelly-Fefferman). So the nodal count in Corollary 3 does
  not need the new upper bound.
- O4, O5: cite Berry 1977 in l. 58 and Donnelly-Fefferman 1988 in l. 172.
- O6, l. 168: cite Sartori, Electron. J. Probab. 29 (2024), arXiv:2208.04208 (mean nodal count of random spherical harmonics on S^2 with non-Gaussian coefficients).
- O7, l. 461: one line of proof for Delta u + lambda^2 u >= 0 (Green's formula on {x in Omega : |f(x)| > eps} for regular values eps -> 0).
- O8, l. 478: say that the proof of Theorem 2 uses (1.2) only for k = 2 and w = 1, that is, in Bourgain's averaged form.
- O9, l. 270: C_0 = 4 pi is possible. O10, l. 87: say why lambda_l may replace the square root of the eigenvalue.
- O11, l. 172: Abert, Bergeron and Le Masson add in the same place that Benjamini-Schramm convergence "can be used to give lower bounds on the number of nodal
  domains", with reference to Ingremeau.

## 3. Step-by-step check

"OK" means that I redid the step. I read all proofs twice, and Sections 2 to 6 a third time while writing this report.

**Section 2**

1. *Frame e_x, l. 191.* OK. D pi(u) recomputed; O_u is an isometry with derivative <= C/(1+|u|); the inverse of D pi has norm (1+|u|^2)/2; this gives C(1+|u|) <=
   C/dist(x,p_0).
2. *Lemma 5 (i), (ii).* OK. The metric in normal coordinates is the same for all x. Tightness comes from (i) with k+1; the limit laws are determined by finitely many
   values.
3. *Lemma 5 (iii), special care.* OK. No L^2 bound is needed: Theta_eps is bounded and continuous on C^{k+1}, so the RWM for k+1 gives the limit of the error, and E
   Theta_eps(F) -> 0 by dominated convergence. The sets U_i and the matrices A_i do not depend on l. Bounded Lipschitz G and bounded w are enough. The argument works
   on every closed manifold, as l. 220 says, and the remark on isometries that depend on l is right.
4. *(2.2), (2.3).* OK. Szego (8.21.18) with alpha = beta = (d-2)/2 gives the phase and K_l; I recomputed K_l -> A_d (d = 2: A_2^2 = 4/pi). For l sin(theta) < 1 the
   bound (2.3) is trivial.
5. *(2.4), (2.5).* OK. sin dist(y_i,y_j) >= 2 rho_l/pi uses the distance to the antipode. The sum of |c_i c_j| is at most N.
6. *Lemma 6.* OK. The poles may depend on l, and mu may have atoms. The set {dist(x,p_0) <= 2 eta} is cut out correctly.

**Section 3**

7. *Remez inequality.* OK. [TY20, Theorem 1.1] gives the factor T_{2D}(sec(s/4)) with s = 2 pi - |E|; with T_n(y) <= (2y)^n and sin t >= 2t/pi this is at most (4
   pi/|E|)^{2D}.
8. *Lemma 7.* OK. Some half circle from x_1 meets E in length >= sigma(E)/c_d.
9. *Lemma 8, special care.* OK. (a) Replacing s_i by -s_i maps S W_eps to -S W_eps', so the product is even in every s_i; the substitution s_i^2 = 1 - <x,y_i>^2
   keeps the degree bound 2^q 2(q+1) = D. (b) R <= |V|^2 |k|^{2^{q+1}}, because |k| >= 1. (c) |tau_1 + u| = 2 sin(t/2) <= t; s_i >= (2/pi)(3 rho/4) >= rho/3; the
   derivative of tau_i in R^{d+1} has norm max(|cot|,1) <= 1/s_i. (d) For each eps the bad set of u is a ball of radius eta/|k_1| <= eta; there are 2^q of them, so
   eta = c 2^{-q} works; t = eta rho/(6|k|) <= rho/4. (e) R_* is right; the exponent is 2^{q+1}/(2D) = 1/(2(q+1)); the factors 24, 3^{q-1} and eta^{-2} are bounded
   by constants that depend only on d after taking this root, |k|^{1/(q+1)} <= |k| and rho^{-q/(2(q+1))} <= 1/rho. For q = 1 there is no a_eps and the argument is
   trivial.

**Section 4: Proposition 9, special care**

10. *Step 1.* OK. It uses only L = N log l -> infinity, which holds also for bounded N; L^C = l^{o(1)} by (S1). The complement of G_l has measure <= C(N+1) L^{-2d}
    -> 0. The phase error is O(L^2(lambda r^2 + r + 1/lambda)) with lambda r^2 = lambda^{-1/3}; the change of omega along the small ball is O(L^2 r). The amplitude
    error and the error in (2.2) are smaller. The sum over j costs N^{1/2}.
11. *Step 2.* OK. The products with k = 0 give E(Y*)^n exactly. The ball average is <= C/(lambda r |V_k|). At most (2N+1)^n vectors k. Lemma 8 is applied to at most
    n poles, D <= D_n and kappa <= 1. For fixed n all losses are l^{o(1)} against a fixed negative power of lambda.
12. *Step 3.* OK. The bound E(Y*)^n <= n!(Q/4)^{n/2}/(n/2)! follows from comparing coefficients, 1/(i!)^2 <= 1/i!. int Q <= 2 max h. The order of the limits is l,
    then n, then T. N -> infinity is not used anywhere.
13. *(4.1).* OK. The kernel of the ball average depends only on the distance, so its integral over x_0 is constant.

**Section 5**

14. *Possible limits, (5.1).* OK. sum b_j^4 <= max b_j^2 sum b_j^2 -> 0 in measure. All functions are bounded by 1.
15. *(iii) => (i) and the last claim.* OK. If max c_j^2 does not tend to 0, a subsequence of poles converges and sigma would have an atom. Convergence in law
    together with convergence of the means gives uniform integrability.
16. *(ii) => (iii), first part (max c_j^2 -> 0), special care.* OK. (4.1) needs no smallness of the coefficients, so the law of Z_l converges to N(0,1). Given x and
    theta_j, the rest is symmetric, so |Z_l| >= g_j |cos theta_j| with probability >= 1/2, independently of the size of the rest; |cos theta_j| >= 1/2 has
    probability 2/3. For T >= A_d the radius (A_d |c_j|/2T)^{2/(d-1)} is <= 1, so the cap has measure >= c radius^d. The set {|Z| >= T} is closed (portmanteau).
    T^{2d/(d-1)} P(|Z| >= T) -> 0 for the normal law.
17. *(ii) => (iii), second part.* OK. Q is finite almost everywhere (int Q = 2), and the Laplace transform of its law is that of the constant 2. kappa_n > 0 for even
    n: the integral is pi a_{n/2}^2. Fubini is allowed, because s^{-(d-1)} is integrable and H is bounded. Odd degrees: see F5.
18. *Corollary 3.* OK. |3m^2 - p^2| >= 1 and m sqrt3 + p <= 5m; i + j <= 2N gives |t_i + t_j| >= 1/(5N). The map to the sphere is continuous on the torus outside a
    null set. Eigenvalue l(l+1) and area 4 pi are right.
19. *Corollary 4.* OK. The diagonal sequence satisfies (S1), (S2) and (E), because N_i -> infinity and l_i is chosen after N_i.
20. *Comment (a), special care.* True. In the ball of radius c/l around y_j the other terms divided by |c_j| M_l^{1/2} are at most C N (l rho_l)^{-(d-1)/2} -> 0.
    Then the p-th power of the L^p norm is >= c N^{-p/2} l^{p(d-1)/2-d}, which tends to infinity exactly under the stated condition p > 2d/(d-1). For d >= 3 this
    number is <= 3.
21. *Comment (b).* No claim.
22. *Comment (c), special care, as it stands.* True. Under the antipodal map the polar coordinates change by u_i -> 1 - u_i. If P_i = P_j or P_i = -P_j, then (i - j)
    alpha_1 or (i + j) alpha_1 would be an integer.
23. *The addition in F3.* 1 and the square roots of the primes are linearly independent over Q. u_1 = c_d int_0^t sin^{d-1} with t = distance from the pole is
    Lipschitz with constant c_d. |2m^2 - p^2| >= 1 gives the bound c/m for m sqrt2. Then dist(P_i,P_j) >= c/|i-j| and dist(P_i,-P_j) >= c/(i+j), so rho_l >= c/N, and
    (S2) follows from (S1).

**Section 6 (completely new)**

24. *Step 1.* OK. U_R is open (compactness). For H close to G the whole segment G_s stays in U_R; the vector field is C^1 in z, because G_s is C^2; its radial part
    vanishes on the sphere; the partition of unity is applied to an equation that is linear in v_s. The flow maps the zero sets and the sphere to themselves, so both
    counts agree. On degenerate G the counts may be infinite; the minimum with K takes care of that. The envelopes agree with Phi on U_R because U_R is open and Phi
    is locally constant there. F lies in U_R almost surely by [NS16, Lemma 6 (i), (ii)]. Upper and lower integrals avoid the question of measurability.
25. *Step 2.* OK. The hypotheses of [NS16, Theorem 1] hold for the uniform measure on a sphere; condition (rho4) is stated there for spheres (Section 1.1.2). E
    beta_R(F) <= C R^{d-1} is Lemma 9 there, for exactly the same number beta_R. The bijection Gamma -> Omega(Gamma): the closure of a counted domain does not meet
    the sphere (transversality); its boundary is a finite union of components of {F = 0}; exactly one of them has the domain inside. I checked both halves (clopen
    set; exchange of inside and outside), also for domains with holes and for d = 2.
26. *Step 3.* OK. The maximum of |f| over the closure is attained inside Omega. The differential inequality holds without any regularity of the nodal set (O7). v = u
    cosh(lambda t) is a subsolution on M x R; the cylinder contains the ball of radius 1/lambda; after rescaling the constant is uniform in the centre. The constant
    does not depend on Omega, so very large nodal domains are included.
27. *Step 4.* OK. N(x) <= C R^d by disjointness. A nodal domain with p(Omega) in the ball is either inside the ball or contains a component of {f != 0} on the
    sphere, and different domains contain different components. This gives (6.4). int N(x) dsigma = sum of sigma(B(p,R/lambda)), and these volumes are uniform.
    Limits: n, then K, then R. The boundary term is O(R^{d-1}/R^d). M need not be connected.

**Cases that I tried in order to break the proofs:** one pole or a bounded number of poles; coefficients that are 0; clusters of poles; limits mu with atoms; base
points near p_0 and near the poles; q = 1; nodal domains much larger than the ball R/lambda; nodal domains with holes; no zero of f on the sphere (then beta_R = 1);
degenerate functions with infinitely many components; f = 0 on a component of M. None of them breaks a step.

## 4. Abstract against the proofs

Two sentences say more than is proved or than is true of the source: F1 and F2. "We give explicit examples on the round sphere S^d for every d >= 2" is supported for
d >= 3 only after F3. All other sentences of the abstract are covered: the criterion by Theorem 1, the nodal count by Theorem 2 (with lambda^2 the exact eigenvalue;
lambda_l gives the same limit), "Gaussian only at typical points" by comment (a), and the list of what is not proved is correct. The introduction says plainly that
the functions are built for this purpose and that the arithmetic hyperbolic case stays open.

## 5. Credit

I read every cited work at the cited place. I used the arXiv versions and did not compare them with the printed versions, with one exception: for [NS16] I also
looked at the printed version, and the numbers of the cited places are the same. All statements about the cited works are correct, apart from F2, F6, F7 and the
small points O1, O2.

- *Bourgain:* the two quotations and Theorem 4 are right. The paper reads the passage as a remark, not as a stated problem; this is fair.
- *Ingremeau, v3:* Corollary 6 (lower bound), Corollary 7 (d = 2, nodal length <= C/h_n) and the remark "This is not easy to show, since by definition, local weak
  limits only allow us to count nodal domains of diameter O(h_n)" are as described. The remark about random spherical harmonics is in v2, Section 5.4. (His formula
  in Corollary 6 has no factor Vol(Omega), which is needed unless the volume is 1. The paper has the factor.)
- *Rozenshein:* Proposition 4.6 bounds the number of domains and the sum of their diameters for trigonometric polynomials by sections with hyperplanes and Bezout's
  theorem. Right.
- *Abert, Bergeron, Le Masson:* Problem 2 ("Is the monochromatic Gaussian eigenwave a Wigner wave for M?") is paraphrased correctly. The quotation from Section 9 is
  exact; see O11 for its second half.
- *Romaniega-Sartori* (Theorems 1.1, 1.7, Proposition 1.5), *Nazarov-Sodin 2009 and 2016, Buckley-Wigman, Enciso et al., Garcia-Ruiz, Bourguin et al., Meckes,
  Campese et al., Gass, Han, Bocherer et al., Buttcane-Khan, Humphries-Khan, Ingremeau-Rivera, Tikhonov-Yuditskii, Szego:* right.
- *Bibliographic data:* all other entries agree with Crossref or OpenAlex. Enciso et al. (arXiv:2502.01291) is still a preprint.

## 6. Is Theorem 2 new?

I found no source for the upper bound on general closed manifolds, for d >= 3, or for d = 2 without a bound for the nodal length. The wording "we did not find" in l.
174 is the right strength. It should not become "new" without a check in MathSciNet and by an expert.

*What was searched:* twelve web searches; about eleven queries on arXiv (nodal domains, nodal count, nodal components, together with random wave, Berry,
Benjamini-Schramm, local weak limit); the titles of the works that cite Bourgain (37), Ingremeau (18), Buckley-Wigman (31) and Romaniega-Sartori (4) in OpenAlex.

*Nearest results:* the lower bound (Ingremeau; remark in Abert et al., Section 9); d = 2 with bounded nodal length, hence real analytic surfaces (Ingremeau's
argument and Donnelly-Fefferman); sums of plane waves (Romaniega-Sartori, Proposition 1.5); trigonometric polynomials (Rozenshein); random functions on manifolds
(Nazarov-Sodin 2016, Theorem 3); random spherical harmonics with general coefficients (Sartori 2024). Garcia-Ruiz (2026) has consequences of the random wave model
for nodal sets on closed manifolds, but only the existence of prescribed local configurations, not a count.

*What a referee will say:* the proof is one page and uses standard tools (mean value inequality, the sandwich estimate of Nazarov and Sodin). It is the analogue of a
known fact for graphs: under Benjamini-Schramm convergence the number of components per vertex converges. The paper does not oversell it.

## 7. Computation

`audit/h_section6_check.py` (output in the `.txt` file; one core, 70 seconds) tests Section 6 for the functions of Corollary 3 on S^2 with l = 40, N = 13 and l =
100, N = 21. There are 105 and 583 nodal domains. The smallest value of lambda^2 |Omega cap B(p,1/lambda)| is 3.09 and 3.06 (the full ball has area about pi). (6.4)
holds for all 300 random points x at each of the radii R = 5, 10, 20, 30. This tests the inequalities; it proves nothing, and it says nothing about the limit.

`audit/i_comment_c_check.py` (0.5 seconds) tests the points of F3 for d = 2, 3, 4 at six values of N between 10 and 3000: N sep(y_1,...,y_N) is at least 1.6, and the
second and fourth moments of the coordinates tend to those of sigma.

Lemma 8, the moments and the local laws were tested in round 1 (`AUDIT.md`, Section 4).

## 8. Limits of this audit

One AI agent; no human referee. I had no access to MathSciNet or Google Scholar. Accepted as standard without a page reference: interior elliptic estimates, the mean
value inequality for subsolutions, Jordan-Brouwer, Funk-Hecke, the portmanteau theorem, Weyl's theorem, linear independence of 1 and the square roots of the primes.
Theorem 1 of Nazarov and Sodin is used as a black box; I checked its hypotheses, not its proof. A human reader who has little time should look at three places: Lemma
8 with Step 2 of Proposition 9 (everything in Theorem 1 rests on them), the first part of (ii) => (iii), and Steps 1, 3 and 4 of Section 6.
