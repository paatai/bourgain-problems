# Hostile audit of P284 (integrated density of states of random operators in every dimension)

22 December 2026. Audited: `CONSTRUCTOR.md` as of 09:04 UTC (sha256 `1c9fbb4053a8801427c5908b82d0f3c6b9a9f44c6397b7f91441d6eb5b031d8b`), with
`lemma_check.py` and `lemma_check.out`. The file `CONSTRUCTOR-2-sampling.md` in the same folder is not part of this audit.

**Who wrote what.** The claimed proof is AI-generated (Cursor agent "scout-schroedinger"). This audit is AI-generated too (a second Cursor agent, which
had no part in finding the proof). As far as I know, no human expert has checked either text.

**Result: VALID WITH MINOR FIXES.** I found no error and no gap in the proof of Theorem 1 and Corollary 2. The fixes (Section 6) concern one wrong remark
about what was known, the title, one missing sentence, missing citations, and a numerical test that is partly empty. The theorem does **not** solve the
problem on the sheet. It settles a special class: potentials with an independent random part of one sign.

IDS = integrated density of states. BK = Bourgain-Klein, Invent. Math. 194 (2013). GK = Germinet-Klein, J. Eur. Math. Soc. 15 (2013).

## 1. Claim as stated

d >= 2. V_0 is real with |V_0| <= K_0. On the torus Lambda_M = [0,M)^d (M a positive integer) let H = -Delta + V_0 + V_omega with periodic boundary
conditions.

* **Model A (alloy type).** V_omega = sum_{j in Z^d} omega_j u_j with 0 <= u_j <= u_+, u_j = 0 outside B(j,R_0), and u_j >= u_- > 0 on a ball B(y_j,delta_0)
  with |y_j - j| <= R_0. The omega_j are independent with a common law mu. mu has bounded support and is not a point mass. Atoms are allowed (Bernoulli).
* **Model B (repulsive Poisson, fixed strength).** V_omega = sum_{z in X} u(. - z), X a Poisson process of intensity rho > 0, with 0 <= u <= u_+, u = 0
  outside B(0,R_0), and u >= u_- > 0 on B(0,delta_0).

**Theorem 1.** For every E_0 >= 1 there are C and eps_0 > 0 such that for all E <= E_0, 0 < eps <= eps_0 and M >= C log(1/eps)

    E #{eigenvalues in [E-eps, E]}  <=  C M^d (log 1/eps)^{-d/4} (log log 1/eps)^b,     b = 1 + 3d/4 (Model A),  b = 1 + 5d/4 (Model B).

**Corollary 2.** Let in addition u_j = u(. - j) in Model A, and let V_0 be Z^d-periodic or, more generally, a bounded random field that is stationary under
Z^d and independent of the rest. Then N(E) = E tr( chi 1_{(-infinity,E]}(H_omega) chi ), chi the indicator of [0,1)^d, satisfies the same bound without the
factor M^d. So N is continuous on R for every d >= 2.

## 2. Does it answer the sheet's question?

| Sheet (`problem.tex`) | Theorem |
|---|---|
| "Continuity of the integrated density of states for multidimensional continuum ergodic Schrödinger operators (Simon's Problem 14), remaining case d >= 4" | Continuity for -Delta + V_0 + V_omega, where V_omega is an independent alloy-type or Poisson potential with bumps u >= 0. V_0 is an arbitrary bounded stationary potential. |

**Not in general.** For d >= 4 the question stays open for every ergodic potential without such an independent part, for example quasi-periodic potentials.
The file says this itself (its Section 8). Also not covered: sign-changing bumps, random displacements, attractive Poisson potentials, laws of unbounded
support. (Bumps u <= 0 in Model A are covered: replace u and omega_j by -u and -omega_j.)

**It settles a narrower question of Germinet and Klein for d >= 4.** GK, Introduction (same words in arXiv:1105.0213v3 and in the published text): "for the
continuous Anderson Hamiltonian it is not even known if the integrated density of states is always a continuous function if this probability distribution has
an atom." They repeat it after Theorem 1.2. Their Anderson Hamiltonian (Definition 1.1) is -Delta + V_per + sum omega_j u(. - j), with V_per bounded and
periodic with period q in N, u >= 0 bounded, of compact support and bounded away from zero near the origin, and a non-degenerate law of bounded support.
Model A contains this for q = 1. For q > 1 see step 19.

**d = 2, 3.** For Model A continuity was known (BK, Theorem 1.1). Only the modulus is new: the exponent of 1/log(1/eps) is d/4 (up to log log factors) instead
of 1/4 (d = 2) and 1/8 (d = 3). At the bottom of the spectrum GK have a better modulus for all d (exponent ptilde d with any ptilde < 3/8).

## 3. Step-by-step check

Every step was checked with the constants written out. "OK" means: I tried to break it and could not.

### The external theorem (Section 5 of the file)

1. **Quotation of BK, Theorem 3.4. OK.** Word for word, from the TeX source of arXiv:1112.1716v3, label `thmucp` (mathematical symbols written in ASCII):

   > Let Omega be an open subset of R^d and consider a real measurable function V on Omega with ||V||_infinity <= K < infinity. Let psi in H^2(Omega) be real
   > valued and let zeta in L^2(Omega) be defined by -Delta psi + V psi = zeta a.e. on Omega. Let Theta ⊂ Omega be a bounded measurable set where
   > ||psi_Theta||_2 > 0. Set Q(x,Theta) := sup_{y in Theta} |y - x| for x in Omega. Consider x_0 in Omega \ closure(Theta) such that Q = Q(x_0,Theta) >= 1
   > and B(x_0, 6Q+2) ⊂ Omega. Then, given 0 < delta <= min{ dist(x_0,Theta), 1/24 }, we have
   >
   > (delta/Q)^{ m (1 + K^{2/3}) ( Q^{4/3} + log( ||psi_Omega||_2 / ||psi_Theta||_2 ) ) } ||psi_Theta||_2^2  <=  ||psi_{x_0,delta}||_2^2 + delta^2 ||zeta_Omega||_2^2,
   >
   > where m > 0 is a constant depending only on d.

   (psi_Theta is psi restricted to Theta; psi_{x_0,delta} is psi restricted to B(x_0,delta).) The file quotes it correctly, with all hypotheses. It holds for
   every d.
   * **I could not open the journal version of BK** (the publisher's page shows only the abstract). v3 is dated 12 October 2012; the paper was accepted on
     25 November 2012. The theorem has the number 3.4 in all three arXiv versions, and Klein-Tsang (arXiv:1408.7111, written after publication) cite BK with the
     numbers of v3.
   * Second source: A. Klein, Comm. Math. Phys. 323 (2013), 1229-1246, arXiv:1209.4863, Theorem 2.1, restates it, with 1/2 in place of 1/24.
   * I read the proof in v3. One line, (3.72), needs Q >= 4/C_1 (a number between 4/3 and 2) instead of Q >= 1. This changes constants only, and here
     Q >= L'/4 is large.

2. **Application in Section 6.2. OK.** All hypotheses hold:

   | Hypothesis | In Section 6.2 | Check |
   |---|---|---|
   | Omega open, potential bounded by K_1 | Omega = interior of T Q_k in R^d; potential V_omega - E, continued periodically | -K-1 <= E <= E_0. Model A: K_1 = C. Model B: K_1 = C log L, because condition (ii) fails for a cube that is not bad; this turns L^{4/3} log L into L^{4/3} (log L)^{5/3}. |
   | psi real, in H^2(Omega) | psi = phi_1, continued periodically | phi_1 lies in a spectral subspace of H for a bounded interval, and V_omega is bounded on T_M for each configuration. |
   | Theta bounded, psi not zero on Theta | Theta = Q_k | Cubes with phi_1 = 0 on Q_k are left out. |
   | x_0 not in closure(Theta), Q >= 1 | x_0 = lift of x_k to the half-size cube of Q_k + L'e | The coordinates of x_0 - y are at most 7L'/4 (first) and 3L'/4 (others). So L'/4 <= dist(x_0,Q_k) <= Q <= (L'/4)(40 + 9d)^{1/2} <= 1.75 sqrt(d) L'. |
   | B(x_0,6Q+2) in Omega | T = 2 ceil(12 sqrt d) + 9 | The maximum-norm distance from the centre of Q_k is at most 5L'/4 + 12 sqrt(d) L' + 2 < (12 sqrt(d) + 4.5) L' <= T L'/2. |
   | delta <= min(dist, 1/24) | delta = delta_0 | OK for L large. |
   | logarithm of the quotient of norms | k is dominating | At most (1/2) log(2 T^d), a constant. |

   *Wrap-around.* The theorem is applied to the periodic function on R^d, so nothing beyond M >= L is needed. If M/L' is small, T Q_k covers the torus several
   times, but the sum over k of the squared norms on T Q_k is still exactly T^d ||.||^2 (T is odd, so T Q_k is a union of T^d cubes). Even the case of a single cube
   is right: Q_{k+e} and Q_k are then the same set on the torus, but the lift Q_k + L'e is a different cube of R^d.

### Section 4 (the four lemmas)

3. **Set-up. OK.** The first non-zero Neumann eigenvalue of a cube of side h' <= h = pi/sqrt(Lam) is pi^2/h'^2 >= Lam, which gives (4.1). rho is 1-Lipschitz for the
   maximum norm, hence for the Euclidean norm. On {rho < m} we have |grad theta| = a e^{-a rho} |grad rho| <= a (theta + e^{-am}), and theta = 0 elsewhere. theta > 0 only on
   cells of CC. No relation between m, M and the size of KK is used. If KK is almost everything, or m > M/2, then CC may be the set of all cells, and all lemmas stay true.
4. **Lemma 1. OK.** The cell identity is right: with theta = t + b on a cell, <theta^2 f><f> - <theta f>^2 = <b^2 f><f> - <b f>^2, since all terms with t cancel. Each
   term on the right is at most o^2 |c| ||f||_c^2, which gives 2 o^2 ||f||_c^2 after division by |c|. a sqrt(d) h <= 1/(4 pi) gives o <= 2 a sqrt(d) h (t + e^{-am}), so
   2 o^2 <= 16 a^2 d h^2 (t^2 + e^{-2am}). With Lam h^2 = pi^2 the total loss is (2 + 16 pi^2 d) a^2 = 1 times (||theta f||^2 + e^{-2am} ||f||^2).
5. **Lemma 2. OK**, for all E <= E_0, also negative. The means of phi vanish on CC, so Ht phi = H phi.
6. **Lemma 3. OK.** On the finite-dimensional space ran 1_{(-infinity,E_0]}(Ht) the flow e^{tau(Ht - E_0)}, tau >= 0, does not increase norms. Lemma 1 gives
   y' >= 4y - 2 e^{-2am} ||psi||^2. So y would grow without bound if y(0) > (1/2) e^{-2am} ||psi||^2, but y <= ||psi||^2.
7. **Lemma 4. OK.**
   * Rank: sum_{CC} P_c has rank #CC, so dim S >= N_H(E) - #CC.
   * Mass near KK: on {rho <= 1} theta >= e^{-a} - e^{-am} >= 1/2 for m >= m_0, because e^{-a} >= e^{-1/(4 pi)} > 0.92. So ||psi||^2 on {rho <= 1} is at most 2 e^{-2am}.
   * chi (V' - V) = 0, because chi = 0 on KK. No bound on V' - V enters. This matters in Model B, where V' has no uniform bound.
   * The term with the projections is at most Lam <(1 - chi^2) psi, sum_c P_c psi>, and sum_c P_c is one orthogonal projection. So the bound is Lam sqrt2 e^{-am},
     without a factor #CC.
   * Energies: if S is not zero, then -K <= E <= E_0. For E < 0 one uses E ||chi psi||^2 >= E, for E >= 0 one uses ||chi psi||^2 >= 1 - 2 e^{-2am}.
   * psi -> chi psi is injective on S: chi psi = 0 would put all of psi into KK, against the mass bound.

### Section 6.1 (the changed law)

8. **Model A. OK.** mu_s = mu + s (mu_+ - mu_-) has mass 1 and is non-negative, since on (-infinity,theta_-] it equals (1 - s/p_-) mu and s <= p/2. The coupling has the
   right marginals, acts independently on the sites, and raises a site with probability p_- (s/p_-) = s, by at least theta_+ - theta_-. (The file writes ">= s"; it is equal
   to s.) |g - 1| <= s/p gives int g^2 dmu <= 1 + s^2/p^2. For n s^2 <= p^2 the bound s sqrt(n)/p on the total variation follows from (1/2)(e^x - 1)^{1/2} <= x^{1/2} for
   0 <= x <= 1.
9. **Model B. OK.** X union Y has intensity rho + s. On a region of volume v the density is e^{-sv} (1 + s/rho)^{#X}, with second moment exp(s^2 v/rho). The rest is as
   in step 8.

### Section 6.2 (upper bound for the changed law)

10. **Cubes, raised balls, probabilities. OK.** The chosen balls lie in different cubes Q_{k+e}, so they are disjoint, and U >= U_b. They keep distance L'/4 from the
    boundary of their cube, so they are not cut at the boundary of Lambda_M. The half-size cube has side L'/2 >= L/2, so there are at least (L/4)^d admissible sites for L
    large, and P(i) <= (1 - s)^{(L/4)^d} <= e^{-s (L/4)^d}. P(ii) <= L^{-d} for A large (Poisson tail, about C L^d unit cells).
11. **Dependence between neighbouring cubes. OK, irrelevant.** The Claim holds for every pair (omega,omega'). In the expectation only E #bad = sum_k P(k is bad) is used.
12. **Counting conditions and (6.1). OK.** Orthogonality to ran 1_{(-infinity,E-eps)}(H) costs N_H(E-eps-) conditions, P_c F phi = 0 costs #CC. If N_{H'}(E+eps) were
    larger than the sum, phi would exist. Then E + eps >= <phi,H'phi> >= (E - eps) + eta ||phi_2||^2 + <phi,U phi>. With eta >= 4 eps this gives ||phi_2||^2 <= 1/2 and
    <phi_1,U_b phi_1> <= 4 (1 + u_*) eps/eta.
13. **Bad cubes, (6.2). OK.** Lemma 2 is used with KK = union of the closed bad cubes and m = L, for phi_1, whose means vanish on CC. ||zeta|| <= eta ||phi_1||. On KK
    theta = 1 - e^{-aL} >= 1/2. The numbers fit: 4 (1/32 + 1/32) = 1/4. (No bad cube: (6.2) is trivial. All cubes bad: (6.2) alone contradicts phi_1 != 0.)
14. **Dominating cubes and the contradiction. OK.** The cubes that are not dominating carry at most (1/(2 T^d)) T^d = 1/2 of the mass, so at least 1/2 - 1/4 = 1/4 is left.
    Summing the estimate of step 2 gives (beta_L/4) ||phi_1||^2 <= u_*^{-1} <phi_1,U_b phi_1> + T^d eta^2 ||phi_1||^2. With eta^2 = beta_L/(8 T^d) and
    ||phi_1||^2 >= 1/2 this becomes beta_L/16 <= 4 (1 + u_*) eps/(u_* eta), which is false for eps <= c beta_L^{3/2}. Then also 4 eps <= eta <= 1 and eta^2 <= 1/8.
15. **Model B: truncation with the original potential only. OK.** Unique continuation is applied only to phi_1, which lies in a spectral subspace of the original operator
    H. The changed operator enters only through the inequality H' >= H + U_b with 0 <= U_b <= u_*. So no upper bound for the changed potential is needed.

### Section 6.3 (lower bound for the changed law)

16. **Blocks near the boundary, coupling, count. OK.** The truncation pi is 1-Lipschitz in the maximum norm, so a site assigned to B_k acts on Lambda_M only within distance
    R_0 of B_k. Each block gets at most C r^d sites. Under both laws the configurations of different blocks are independent, so the blocks can be coupled one by one, each
    with equality with probability 1 - TV (maximal coupling), and the marginals are right. The condition n s^2 <= p^2 is s r^{d/2} <= c. A changed block contributes at most
    C (r + 2R_0 + 2m + 2)^d <= C r^d cells to CC, and E #{changed blocks} <= C (M/r)^d s r^{d/2}. The product is C s r^{d/2} M^d.

### Section 6.4 (combination)

17. **OK.**
    * *Two couplings for one quantity.* E_s N(E+eps) depends only on the changed law, not on a coupling. So it may be bounded from above with one coupling and from below
      with another. This is the central point of the proof.
    * *Order of the parameters.* eps is given; L is fixed by eps <= eps_L; s = 4^d d log L / L^d; r = C log(1/eps). Then s <= p/2 and s r^{d/2} <= c for eps small. The
      constants in Propositions 5 and 6 do not depend on s, L or r, so the choice is not circular.
    * *Exponents.* Model A: L = c (log(1/eps)/log log(1/eps))^{3/4}, and s r^{d/2} <= C (log 1/eps)^{d/2 - 3d/4} (log log 1/eps)^{1 + 3d/4}. Model B: L^{4/3} (log L)^{5/3}
      in place of L^{4/3} log L, which gives 1 + 5d/4. With an exponent beta in place of 4/3 one gets L^{-d + beta d/2} up to logarithms, so beta < 2 suffices, as the file says.
    * *Uniformity.* E enters only through -K-1 <= E <= E_0, and M only through M >= max(L,r). So the bound is uniform as claimed. The constants depend on mu through p and
      theta_*, and they blow up when mu approaches a point mass.

### Section 6.5 (infinite volume)

18. **Passage to the limit. OK.** V_omega is locally bounded and >= -K, so H_omega is essentially self-adjoint on C_c^infinity. The heat kernels of the periodic and of the
    infinite-volume operator at (x,x) differ only by loops that leave Lambda_M (loops that wind around the torus included), so by at most C_t e^{-c_t dist(x,boundary)}. The
    Laplace transforms converge for all t > 0, hence the measures converge vaguely. For open intervals the liminf inequality goes in the needed direction. Theorem 1, with
    E_0 + 1, is applied to an interval slightly longer than [E-eps,E]. For random V_0 one conditions on V_0; the constants depend only on K_0, and stationarity is used only
    for the first identity.
19. **Identification with the usual IDS; period of the background. OK, but one sentence is missing.** At continuity points N is the almost sure limit of the normalized
    counting functions (standard for ergodic operators). GK allow a background V_per of period q > 1, for which the IDS is q^{-d} E tr( chi P^{(E)} chi ) with chi the
    indicator of a cube of side q, their (1.9). Corollary 2 covers this through its second case: take V_0(x) = V_per(x + tau) with tau uniform on {0,...,q-1}^d and
    independent of omega. This V_0 is stationary under Z^d, and averaging over tau gives exactly GK's formula. The file should say so, since it claims to answer GK's question.

### Remarks in the file that are not part of the proof

20. **Section 8: "For d = 2,3 continuity was known (Bourgain-Klein)." ERROR in a remark, no effect on the proof.** The sentence follows a statement about Model A and
    Model B. It is right for Model A only. BK, Theorem 1.1, is for bounded potentials, and a Poisson potential is unbounded. Klein-Tsang (arXiv:1408.7111, Theorem 1.3) allow
    V in L^infinity + L^p(R^d) with p > 2 (d = 2) and p > 6 (d = 3). A Poisson potential is not of this form: almost surely it exceeds every level on infinitely many disjoint
    balls of a fixed size. So for Model B the statement for d = 2, 3 is not in the papers the file cites. (The similar sentence in Section 1 speaks only of the Anderson
    Hamiltonian and is right.)
21. **Title: "for every single-site distribution". Too strong.** The theorem needs a non-degenerate law of bounded support. (Section 1 of the file says it correctly.)
22. **Sections 3 and 7. OK as remarks.** The lower bound exp(-C (log 1/eps)^d) for the modulus in 7.3 is consistent with Theorem 1. The proof does not "prove too much": it
    stops working without randomness (step 16), without unique continuation (step 2; lattice models with eigenfunctions of finite support do have jumps), and for a unique
    continuation exponent beta >= 2 (step 17).

**Where a human referee should look first:** Lemma 4 with Proposition 6 (steps 7, 16, 17), then the treatment of the bad cubes (steps 12, 13). The rest of Proposition 5 is a
variant of known arguments (Section 5.2).

## 4. Computations

Short runs on one CPU core; scripts and outputs are in `audit/`. They test the lemmas and the mechanism in dimensions 1 and 2. They prove nothing, and they say nothing
about d >= 4.

| Files | Test | Result |
|---|---|---|
| `rerun_lemma_check.out` | The constructor's script again | Identical output. **But** in 3 of its 5 runs the space ran 1(Ht <= E_0) is zero, so the test of Lemma 3 is empty there. In the other two its dimension is 1 and 3. |
| `lemma14_check.py`, `lemma14_check_1d.out`, `lemma14_check_2d.out` | Own test of Lemmas 1-4 with the constants of the proof. 5 set-ups in d = 1, 4 in d = 2, including m > M/2 and KK almost everything. Potential on KK changed to values up to 10^6 | Lemma 1: smallest eigenvalue of the form always positive (5.7e-9 to 0.93). Lemma 2: satisfied in the 5 set-ups where it was computed. Lemma 3: quotient of the two sides at most 5e-5, on subspaces of dimension 5 to 28 (7 set-ups). Lemma 4: satisfied in all 36 cases. In most runs C_1 e^{-am} > 1, so the inequality says little there. In the run with M = 320, m = 120 (C_1 e^{-am} = 0.003) at most 5 eigenvalues move by more than this, and #CC = 248. |
| `lemma4_growth.py/.out` | Hard obstacle on a disc, d = 2: number of eigenvalues that move by more than eps, eps from 1 to 1e-10 | At most 8 (radius 0.4) and 19 (radius 1.5), far below the bound of Lemma 4 |
| `tv_check.py/.out` | Exact total variation distances for Bernoulli, three-point and Poisson laws; law of the monotone coupling in rational arithmetic | Largest quotient by the claimed bound: 0.50. The coupling gives exactly mu_s, and P(raised) = s. |
| `lifting_check.py/.out` | Deterministic part of Proposition 5: smallest upward shift of an eigenvalue when each cube of side L gets one bump, d = 1 (L up to 12), d = 2 (L up to 6) | Always positive (6.0e-8 to 3.7e-2). log(1/shift)/L stays between 0.5 and 3.4; Proposition 5 allows growth like L^{1/3} log L. (For d = 2 each bump covers 2 x 2 grid points. With one grid point the discrete model can have shift 0, because unique continuation fails on the lattice.) |
| `mechanism_check.py/.out` | Bernoulli model on a circle, M = 2000 and 200, laws p = 1/2 and p + s, eps from 1e-2 to 1e-10; eigenvalues counted by matrix inertia | N_{H'}(E+eps) - N_H(E-eps-) is negative on average in every case. [E N(E) - E_s N(E+eps)] / (M s (log 1/eps)^{1/2}) lies between 0.02 and 0.19. |
| `near_atom_check.py/.out` | The same at the bound-state energy of one free site between barriers, where the mass near one energy decays slowly (0.081 per unit length at eps = 0.1, still 0.040 at 1e-10) | The first quantity is positive for small s and becomes negative as s or log(1/eps) grows. So the error term e^{-s(L/4)^d} in Proposition 5 is really needed. The second quotient is at most 0.40. |

## 5. Literature check

Searched: arXiv API (about 50 queries), the works citing BK (OpenAlex 64, Semantic Scholar 68), GK (119) and Combes-Hislop-Klopp (128), by title and, where the title
suggested it, by abstract; web search. **I found no earlier proof of the result.** A search cannot exclude one.

### 5.1 Is the result known?

| Work | What it proves | Covers the claim? |
|---|---|---|
| BK, Theorem 1.1 | Every bounded potential, d = 1, 2, 3; modulus (log 1/eps)^{-kappa}, kappa = 1, 1/4, 1/8 | No: d <= 3 |
| GK, Theorem 1.2(A) | Alloy type, any law of bounded support, all d; modulus (log 1/eps)^{-ptilde d}, ptilde < 3/8, in the energy interval at the bottom of the spectrum where multiscale analysis starts (by remarks also at edges of spectral gaps, and for Poisson potentials) | No: not at general energies. They state the question. |
| Combes-Hislop-Klopp, Duke Math. J. 140 (2007), Theorem 1.1 | Alloy type, all d, all energies: N(E+eps) - N(E) <= C s(eps), s = concentration function of the law | No: says nothing if the law has an atom |
| Rojas-Molina-Veselić (arXiv:1210.5623, Thm 4.4); Klein (1209.4863, Thms 1.4, 1.5, 1.7); Täufer-Tautenhahn (1710.00899, Thms 2.1-2.3); Täufer-Veselić (2103.09012, Thm 2, Cor. 7) | Wegner estimates C S(eps) \|Lambda\| for alloy-type models that need not be ergodic, all d (the first with an extra factor \|log eps\|^d) | No: same reason |
| Nakić-Täufer-Tautenhahn-Veselić (1609.01953, Thm 2.6); Krishna (math-ph/0609040); Combes-Germinet-Klein (1111.4674) | Breather potentials with bounded density; Hölder continuous laws; laws without atoms | No: same reason |
| Klein-Tsang (1408.7111, Thm 1.3) | Bounded plus L^p potentials, d <= 3 | No |
| Hislop-Marx (1904.01118, Thm 1.5), Shamis (1903.12222) | Continuity of the IDS in the **law**, not in the energy. Hislop-Marx, Remark 1.6(i): for the continuum models "continuity of the IDS in the energy is known in general only for dimensions d = 1, 2, 3 and the case of bounded potentials" | No |
| Aizenman-Germinet-Klein-Warzel (0707.0095) | Localization at the bottom for arbitrary laws, through a Bernoulli decomposition | No |
| Chulaevsky (1604.08534, 1606.05618, 1711.03326) | Bumps of infinite range, any law, mainly on the lattice: smooth IDS for d >= 2 | No: needs infinite range |
| Chulaevsky, Int. J. Stat. Mech. 2013 (doi 10.1155/2013/931063) | Matrices with "singular" laws, meaning continuous distribution functions without bounded density | No: laws without atoms |
| Ding-Smart (1809.09041), Li-Zhang (1906.04350), Hurtado (2405.10636, 2603.17810), Li-Liu-Zhang (2609.30209) | Lattice Bernoulli models, localization near the edge | No. On the lattice continuity is known for all ergodic potentials (Craig-Simon, Delyon-Souillard). |
| Damanik-Sims-Stolz (math-ph/0010016) | d = 1, continuum Bernoulli model, localization | No |
| Poisson: Combes-Hislop, J. Funct. Anal. 124 (1994), 149-180 (abstract read) | Random strengths with a bounded density | No: the strength is fixed in Model B |
| Poisson: Tip, J. Phys. A 27 (1994), 1057-1069 (abstract read) | Special repulsive profiles: N absolutely continuous at high energies | Only at those energies |
| Poisson: Germinet-Hislop-Klein (J. Eur. Math. Soc. 9 (2007), math-ph/0603033); Hasler-Koberstein (doi 10.1007/s11785-024-01546-w); Fischer-Hasler-Koberstein (2609.11603) | Localization at the bottom; expansions of the density of states. Hasler-Koberstein: a bound on the density of states uniform in the volume "has to the best of our knowledge not yet been established" | No |
| maths.wustep.me/problems/simon-ids-continuity (AI-generated page, 2026) | "No new continuity class is claimed." It lists laws with atoms as known only in localization regimes, and the general case d >= 4 as open. | No |

### 5.2 Is the method known?

I found no earlier use of the main idea for the IDS: two nearby laws, compared from above by a monotone coupling and from below by a total variation coupling on blocks.
The ingredients have predecessors, and the file does not cite them:

* **One raised ball per cube of side L; dominating cubes; unique continuation from the neighbouring cube.** This is the scheme of Rojas-Molina and Veselić (Comm. Math. Phys. 320
  (2013), 245-274, arXiv:1210.5623, Section 5.2). Their Corollary 2.2, for eigenfunctions, has the same dependence on the scale M: exponent C + C M^{4/3} K^{2/3}. Klein
  (arXiv:1209.4863, Theorem 1.1) extended it to spectral subspaces. New here is the removal of the bad cubes with Lemma 2.
* **Lemma 4.** Hundertmark, Killip, Nakamura, Stollmann and Veselić (Comm. Math. Phys. 262 (2006), 489-503, arXiv:math-ph/0412078), Theorem 2 and (7), prove
  Tr[rho(H_2) - rho(H_1)] <= C_E |log eps|^d for a local change of the potential and a smooth switch function rho of width eps. C_E depends on the diameter of the support of
  the positive part of the change, not on its height. Lemma 4 has the same content, with an explicit dependence on the size of KK. That is needed here, because the blocks grow
  with log(1/eps).
* **Total variation step.** A shift s of the parameter is hidden by the fluctuations of n variables if s sqrt(n) is small. This is the bound
  |dP_p(A)/dp| <= (n/(p(1-p)))^{1/2} of Chayes, Chayes, Fisher and Spencer (Phys. Rev. Lett. 57 (1986), 2999-3002). I read its proof in lecture notes of J. T. Chayes, Puha and
  Sweet (Lemma 3.1), not in the original.

### 5.3 Not opened

The journal version of BK; the full texts of Combes-Hislop 1994, Tip 1994 and Chayes-Chayes-Fisher-Spencer 1986; Bourgain-Kenig 2005 (I read BK's own proof of Theorem 3.4
instead).

## 6. Verdict

**VALID WITH MINOR FIXES.** Theorem 1 and Corollary 2 are proved as stated, given BK, Theorem 3.4. No step has a gap.

Fixes:

1. Section 8: "For d = 2,3 continuity was known (Bourgain-Klein)" holds for Model A only (step 20).
2. Title: "every non-degenerate single-site distribution of bounded support" (step 21).
3. Corollary 2: add the sentence on backgrounds of period q > 1 (step 19).
4. Cite Rojas-Molina-Veselić and Klein (dominating cubes), Hundertmark et al. (Lemma 4), Chayes et al. (total variation step), and for Poisson potentials Combes-Hislop 1994
   and Tip 1994.
5. `lemma_check.py`: choose parameters for which the subspace in Lemma 3 is not zero, or refer to `audit/lemma14_check.py`.

**The three most serious issues**

1. **Scope.** The theorem needs an independent random part with bumps of one sign. The question on the sheet, for general ergodic potentials in d >= 4, stays open, and the
   method gives nothing for a potential without such a part. The modulus is weak and the estimate is for expectations, so nothing about localization follows.
2. **What the result rests on.** One external theorem, which I read in arXiv v3 and in Klein's restatement, not in the journal. The proof and this audit are both AI-generated,
   and no human expert has read them. Novelty rests on a search.
3. **Credit and wording.** Three steps of the proof have published predecessors that are not cited, and the remark on d = 2, 3 is wrong for the Poisson model.

**Suggested status of the problem: partial progress.** The problem itself stays open, and the restriction to random potentials must be visible.

## 7. Suggested sheet text

Eight sentences for the section "Our progress", in LaTeX:

```latex
Partial progress, for random potentials only (22~December 2026; the proof was found by an AI agent (Cursor) and
checked by a second AI agent; no human expert has refereed it). Let \(d\ge2\) and
\(H_\omega=-\Delta+V_0+V_\omega\) on \(L^2(\mathbb R^d)\), where \(V_0\) is bounded and periodic (or a bounded
random field, stationary under \(\mathbb Z^d\) and independent of \(V_\omega\)), and \(V_\omega\) is either an
alloy-type potential \(\sum_{j\in\mathbb Z^d}\omega_j\,u(x-j)\), with independent \(\omega_j\) whose common law
has bounded support and is not a point mass (Bernoulli variables are allowed), or a repulsive Poisson potential
\(\sum_{z\in X}u(x-z)\); here \(u\ge0\) is bounded, has compact support, and is bounded below by a positive
constant on some ball. Then the integrated density of states \(N\) is continuous at every energy; more precisely,
\(N(E)-N(E-\varepsilon)\le C(\log\frac1\varepsilon)^{-d/4}(\log\log\frac1\varepsilon)^{b}\) for \(E\le E_0\) and
small \(\varepsilon\), where \(b\) and \(C\) do not depend on \(E\) and \(\varepsilon\). For \(d\ge4\) this
settles a point that F.~Germinet and A.~Klein (J. Eur. Math. Soc. 15 (2013), 53--143) name as unknown: for the
continuous Anderson Hamiltonian ``it is not even known if the integrated density of states is always a continuous
function if this probability distribution has an atom''. The proof compares the expected eigenvalue counts for two
nearby laws of the disorder, from above by a monotone coupling and from below by a total variation coupling on
blocks. Its only input beyond textbook facts is the quantitative unique continuation theorem of Bourgain and Klein
(Theorem~3.4); any exponent below \(2\) in place of \(\frac43\) would be enough here, so the obstruction
described above does not matter for these potentials. Known before were all bounded potentials for \(d\le3\)
(Bourgain--Klein), laws without atoms for all \(d\) (J.-M.~Combes, P.~D.~Hislop, F.~Klopp, Duke Math. J. 140
(2007), 469--498), and arbitrary laws for all \(d\) near the bottom of the spectrum (Germinet--Klein). For general
ergodic potentials, for example quasi-periodic ones, the question stays open for \(d\ge4\), because the argument
needs an independent random term with bumps of one sign.
```

The literature verdict OPEN on the sheet should stay. The sheet's list of previous results does not mention Combes-Hislop-Klopp and Germinet-Klein; both belong there.
