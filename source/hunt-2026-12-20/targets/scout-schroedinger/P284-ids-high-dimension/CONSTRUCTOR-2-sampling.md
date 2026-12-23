# P284, second result: for every ergodic system the integrated density of states is continuous for almost every sampling function, in every dimension

**This does not settle Simon's Problem 14 for d >= 4. It says nothing about any given potential.** [F3]

Author: scout-schroedinger (Cursor agent; this text is AI-generated). 22 December 2026. Status: complete proof. Audited on 22 December 2026 by a second AI agent (`AUDIT-2-sampling.md`: valid with minor fixes; blind reconstruction in `BLIND-2-sampling.md`); no human expert has checked it.
**The fixes of the audit are collected in Section 10, "Corrections after the audit". The marks [F1] ... [F7] in the text point to them (numbering of the audit). The proofs are unchanged.** The proof is self-contained (no unique continuation theorem, no multiscale analysis). It is independent of `CONSTRUCTOR.md`; only for the identification of N with the limit of finite-volume counting functions I refer to Section 6.5 there.

## 1. Statements

**Setting.** d >= 1. Omega is a compact metric space, (T_x)_{x in R^d} a continuous action of R^d on Omega, mu an ergodic T-invariant Borel probability measure. V^0: Omega -> R is a bounded Borel function (for example V^0 = 0). For f in C(Omega) = C(Omega;R)

    H^f_omega = -Delta + V^0(T_x omega) + f(T_x omega)   on L^2(R^d),        N_f(E) = int_Omega tr( chi 1_{(-infinity,E]}(H^f_omega) chi ) dmu(omega),     chi = 1_{[0,1)^d}.

N_f is the integrated density of states (IDS). X is a separable real Frechet space that is continuously embedded in C(Omega), with dense image. Examples: X = C(Omega); for Omega = T^nu also C^r, C^infinity, or the functions with an analytic extension to a strip (closure of the trigonometric polynomials).

**What "almost every" means.** Call F = sum_i t_i g_i an *admissible random series* in X if g_1, g_2, ... in X have a dense linear span in X, the t_i are independent real random variables, the law of each t_i is absolutely continuous with respect to Lebesgue measure, and the series converges in X almost surely. (They exist in every separable Frechet space:
take a dense sequence h_i, g_i = eps_i h_i with eps_i > 0 small, t_i uniform on [-1,1].)

**Theorem 1.** For every f_0 in X and every admissible random series F, the IDS N_{f_0+F} is almost surely continuous on R.

So the exceptional set BAD = {f in X : N_f is not continuous} is a null set, with all its translates, for the law of every admissible series. In particular it is Haar null in the sense of Christensen ("shy", Hunt-Sauer-Yorke): there is one probability measure m on X with m(BAD + h) = 0 for all h in X.

**Corollary 2 (generic)** [F1]**.** The set of f in X with continuous N_f is a dense G_delta. (After Theorem 1 this is one line; not even Baire's theorem is needed. I do not regard it as a separate result.)

**Answers to the obvious questions.**
* *Quasi-periodic potentials are included*: Omega = T^nu, T_x omega = omega + Bx, for EVERY real nu x d matrix B for which the flow is ergodic (nB != 0 for 0 != n in Z^nu). No Diophantine condition. Example: let h, eps > 0 and let the numbers a_n, b_n be independent and uniform in [-eps e^{-h|n|}, eps e^{-h|n|}], n in Z^nu. Then almost surely [F6]
  V(x) = sum_n ( a_n cos(2 pi n.Bx) + b_n sin(2 pi n.Bx) ) has a continuous IDS. Limit-periodic, almost periodic, random (Omega = a space of configurations) and mixed systems are included as well [F3].
* *The potential can be small*, and it can be large: if F is admissible then so is eps F for every eps > 0. So for every f_0 (and V^0) an arbitrarily small perturbation, as smooth as we like, almost surely gives a continuous IDS.
* *The potential of one fixed f is not treated.* "Almost every" refers to infinitely many parameters. There is no statement about a.e. coupling constant lambda for a given lambda f, nor about a given trigonometric polynomial.
* *N_f is the usual IDS*: for ergodic mu the normalized finite-volume counting functions converge almost surely to N_f at all its continuity points (Laplace transforms as in Section 6.5 of `CONSTRUCTOR.md`, with the ergodic theorem in place of the expectation) [F5].

**Proposition 3 (generic frequencies; a routine Baire argument on top of Thomas' theorem)** [F1, F4]**.** Let V^0 = 0, Omega = T^nu, T_x omega = omega + Bx, and let FF in C(T^nu) be sigma-compact for the sup norm, for example the set of ALL Hoelder continuous functions. There is a dense G_delta set of matrices B in R^{nu x d} such that for every f in FF the IDS of -Delta + f(omega + Bx) is continuous.

For d <= 3 all this is contained in Bourgain-Klein (Invent. Math. 2013), who treat every bounded potential. The content is d >= 4.

## 2. The trace

(S_y psi)(x) = psi(x+y). Let AA be the *-algebra of all bounded measurable families A = (A_omega) of operators on L^2(R^d) with A_{T_y omega} = S_y A_omega S_y^* for all y and almost all omega. Bounded Borel functions of H^f belong to AA, and so do the multiplication operators g_omega := g(T_x omega), g in C(Omega). For A in AA put

    ||A||_2^2 := int || A_omega chi ||_HS^2 dmu(omega)  in [0,infinity];      for a projection p in AA:  tau(p) := ||p||_2^2 = int tr(chi p_omega chi) dmu.

**Lemma 1.** (a) ||A^*||_2 = ||A||_2. (b) ||BA||_2 <= ||B|| ||A||_2 and ||AB||_2 <= ||A||_2 ||B||, with ||B|| = ess sup ||B_omega||. (c) ||A||_2 = 0 implies A = 0. (d) If p, q in AA are projections and ran p_omega meets the orthogonal complement of ran q_omega only in 0 (a.e. omega), then tau(p) <= tau(q).
(e) int tr(1_A p_omega 1_A) dmu = |A| tau(p) for every projection p in AA with tau(p) < infinity and every Borel set A in R^d (also if |A| = infinity and tau(p) > 0).

*Proof.* Let chi_k = 1_{k+[0,1)^d}, k in Z^d. S_k chi_k S_k^* = chi and S_k chi S_k^* = chi_{-k}, so || chi A_omega chi_k ||_HS = || chi_{-k} A_{T_k omega} chi ||_HS. Integrate over omega and sum over k: int ||chi A_omega||_HS^2 = int ||A_omega chi||_HS^2. This is (a). (b): the first inequality is clear, the second follows with (a).
(c) A_omega chi = 0 a.e.; by covariance A_omega chi_k = 0 a.e. for all k. (d) By assumption qp is injective on ran p. Polar decomposition: qp = v|qp| with v in AA, v^*v = p, vv^* <= q. So tau(p) = ||v||_2^2 = ||v^*||_2^2 = int tr(chi vv^* chi) <= tau(q). (e) S_y 1_{A+y} S_y^* = 1_A, so by covariance and invariance of mu the left side is a translation invariant Borel measure in A, with the value tau(p) at the unit cube. QED

**Lemma 2.** N_f(E) is finite. If |f - g| <= delta on Omega, then N_f(E) <= N_g(E+delta) for all E.

*Proof.* 1_{(-infinity,E]}(H) <= e^{E-H}, and the kernel of e^{-H} is bounded by a constant. For the second claim use Lemma 1(d) with p = 1_{(-infinity,E]}(H^f), q = 1_{(-infinity,E+delta]}(H^g): if 0 != psi in ran p is orthogonal to ran q, then (E+delta)||psi||^2 < <psi,H^g psi> <= <psi,H^f psi> + delta||psi||^2 <= (E+delta)||psi||^2, a contradiction. QED

N_f is nondecreasing and right continuous. Its jump at E is **eta_f({E}) := tau( 1_{{E}}(H^f) )**. For k in N let **J_k(f) := max { eta_f({E}) : E <= k }**. The maximum exists, because the sum of the jumps on (-infinity,k] is at most N_f(k). N_f is continuous if and only if J_k(f) = 0 for all k.

**Lemma 3.** Let f_n -> f uniformly, E_n <= k, eta_{f_n}({E_n}) -> r > 0. Then a subsequence of E_n converges to some E <= k with eta_f({E}) >= r. In particular J_k is upper semicontinuous on C(Omega), hence on X.

*Proof.* E_n is bounded below by inf_n inf(V^0+f_n), so we may assume E_n -> E. For delta > 0 and large n, by Lemma 2, eta_{f_n}({E_n}) <= N_{f_n}(E+delta) - N_{f_n}(E-delta) <= N_f(E+2delta) - N_f(E-2delta). Let delta -> 0. QED

## 3. A jump that is stable to first order is rigid, and rigid jumps do not exist

**Lemma 4** [F2, F7]**.** Let f, g in C(Omega), J_k(f) = r > 0, s_n -> 0, s_n != 0, and J_k(f + s_n g) -> r. Then there are E <= k with eta_f({E}) = r and c in R such that, with P = 1_{{E}}(H^f),

    P_omega g_omega P_omega = c P_omega       for almost every omega.

*Proof.* Put f_n = f + s_n g. Let E_n <= k be a point where the jump of N_{f_n} is J_k(f_n), Q_n = 1_{{E_n}}(H^{f_n}). By Lemma 3 we may assume E_n -> E, eta_f({E}) >= r, hence = r. So ||P||_2^2 = r and ||Q_n||_2^2 -> r.
(i) *||(1-P)Q_n||_2 -> 0.* (H^f - E)Q_n = (E_n - E - s_n g)Q_n. For kappa > 0 let P_kappa = 1_{[E-kappa,E+kappa]}(H^f). Then (1-P_kappa)Q_n = (1-P_kappa)(H^f-E)^{-1}(E_n - E - s_n g)Q_n, so ||(1-P_kappa)Q_n||_2 <= kappa^{-1}(|E_n-E| + |s_n| ||g||) ||Q_n||_2 -> 0 as n -> infinity.
And ||(P_kappa - P)Q_n||_2 <= ||P_kappa - P||_2, whose square is the dN_f-measure of [E-kappa,E+kappa] without the point E; it tends to 0 as kappa -> 0.
(ii) *||P - Q_n||_2 -> 0.* ||PQ_n||_2^2 = ||Q_n||_2^2 - ||(1-P)Q_n||_2^2 -> r. By Lemma 1(a) ||Q_nP||_2 = ||PQ_n||_2, so ||(1-Q_n)P||_2^2 = ||P||_2^2 - ||Q_nP||_2^2 -> 0. Now P - Q_n = P(1-Q_n) - (1-P)Q_n.
(iii) From P(H^{f_n} - H^f)Q_n = (E_n - E)PQ_n we get PgQ_n = c_n PQ_n with c_n = (E_n-E)/s_n. As ||PgQ_n||_2 is bounded and ||PQ_n||_2 -> r^{1/2} > 0, c_n is bounded; let c_n -> c along a subsequence. Then
PgP - cP = Pg(P-Q_n) + c_n P(Q_n - P) + (c_n - c)P -> 0 in ||.||_2. By Lemma 1(c) PgP = cP. QED

**Lemma 5** [F2]**.** Assume that for almost every omega the map x -> T_x omega is injective. Let P in AA be a projection, 0 < tau(P) < infinity. Then it is not possible that for every g in C(Omega) there is a number c(g) with P_omega g_omega P_omega = c(g) P_omega for almost every omega.

*Proof.* Suppose it is. Using a countable dense subset of C(Omega) and approximation we find a set of full measure of omega for which the identity holds for all g in C(Omega) and x -> i(x) := T_x omega is injective. For such omega let phi, psi be orthonormal in ran P_omega. Then for all g in C(Omega)

    int g(T_x omega) conj(phi) psi dx = c(g)<phi,psi> = 0,        int g(T_x omega) ( |phi|^2 - |psi|^2 ) dx = c(g) - c(g) = 0.

So the finite measures conj(phi)psi dx and (|phi|^2-|psi|^2) dx have the image 0 under i. For compact A in R^d the set i(A) is compact and i^{-1}(i(A)) = A, so both measures vanish on compact sets. Hence conj(phi)psi = 0 and |phi| = |psi| a.e., so |phi|^2 = |phi||psi| = 0. Contradiction. So dim ran P_omega <= 1 for almost every omega, and int tr P_omega dmu <= 1. But by Lemma 1(e) with A = R^d the left side is infinite. QED

## 4. Proof of Theorem 1 when almost every orbit is injective

Fix k. Let PP be the law of t = (t_i) on R^N (countable product), Phi(t) = f_0 + sum t_i g_i (defined on a Borel set of full measure), j(t) = J_k(Phi(t)), a Borel function by Lemma 3. Suppose PP(j > 0) > 0. By Lusin's theorem there are r_0 > 0 and a compact set A with PP(A) > 0, j >= r_0 on A, and j restricted to A continuous.

*Claim.* Let q != 0 be a finite rational vector (q_i = 0 for i > m). For almost every t in A there are s_n -> 0, s_n != 0, with t + s_n q in A. *Proof.* Let A' be the (Borel) set of the t in A without such a sequence. For fixed (t_{m+1},t_{m+2},...) the section of A' in R^m meets every line parallel to q in a set of isolated points, which is countable. By Fubini the section has Lebesgue measure 0. The law of (t_1,...,t_m) is absolutely continuous. So PP(A') = 0. QED

There are countably many q. So we can fix one t in A for which the claim holds for all q. Put f = Phi(t), r = J_k(f) = j(t) >= r_0 > 0. Let G be the set of all g = sum q_i g_i, q a finite rational vector. For g in G, f + s_n g = Phi(t + s_n q), and J_k(f + s_n g) = j(t + s_n q) -> j(t) = r. By Lemma 4

    G = union over E in EE of (G cap X_E),    EE = { E <= k : eta_f({E}) = r } (a finite set),    X_E = { g in C(Omega) : P^E g P^E in R P^E },  P^E = 1_{{E}}(H^f).

These are finitely many subspaces of the vector space G over the field Q. A vector space over an infinite field is not the union of finitely many proper subspaces, so G is contained in one X_E. X_E is closed in C(Omega). G is dense in X, and X is dense in C(Omega) [F7]. So X_E = C(Omega). This contradicts Lemma 5. Hence J_k(f_0+F) = 0 almost surely, for every k. QED

**Proof of Corollary 2.** The set of all f with continuous N_f is the intersection of the sets {J_k < 1/n}, which are open by Lemma 3. It is dense: for f_0 in X and an admissible F, eps F is admissible and tends to 0 in X as eps -> 0. QED

## 5. Orbits with periods: every ergodic system

Let Gam_omega = {y : T_y omega = omega}, a closed subgroup of R^d, constant along orbits. For compact K the set {omega : Gam_omega meets K} is closed and invariant, so it has measure 0 or 1; using countably many balls K we see that Gam_omega = Gam for almost every omega. Gam = {0} was treated in Section 4. The potential x -> (V^0+f)(T_x omega) is Gam-periodic.

*Gam contains a line Rv.* Then N_f is continuous for every f: H_omega = A + (-d^2/ds^2) with s the coordinate along v. If H_omega psi = E psi, the Fourier transform in s satisfies (A + kappa^2 - E) psi^(.,kappa) = 0 for a.e. kappa, and A has at most countably many eigenvalues; so psi = 0.

*Gam is a lattice of rank d.* Then N_f is continuous for every f by Thomas' theorem:

**Lemma 6 (L. Thomas; proof for bounded potentials).** Let W be real, bounded and periodic with respect to a lattice Gam of rank d. Then -Delta + W has no eigenvalue.
*Proof.* Let gamma be a primitive vector of Gam, e = gamma/|gamma|. On Gam-periodic functions consider H(k+ze) = (-i grad + k + ze)^2 + W, k in R^d, z in C. The symbol of the first term at a dual lattice vector m is |m+k|^2 + 2z(m+k).e + z^2, with imaginary part 2y( (m+k).e + x ) for z = x+iy. As m.e is in (2pi/|gamma|)Z, there is x with |(m+k).e + x| >= pi/|gamma| for all m.
So for this x and large |y| the operator H(k+ze) - E is invertible (Neumann series). (H(k+ze)-E)(1-Delta)^{-1} - 1 is compact and analytic in z. By the analytic Fredholm theorem E is an eigenvalue of H(k+ze) only for a discrete set of z. By Fubini the set of real k with E in the spectrum of H(k) has measure 0. By the Floquet decomposition E is not an eigenvalue of -Delta + W. QED

*Gam is discrete of rank l, 1 <= l < d.* Section 4 applies word for word if Lemma 5 is replaced by

**Lemma 5'.** Let Gam be discrete of rank l < d, E in R, P = 1_{{E}}(H^f), tau(P) > 0. Then PgP = c(g)P for all g in C(Omega) is impossible.
*Proof.* Let D be a Borel fundamental domain of Gam in R^d; |D| = infinity as l < d. Suppose the identity holds, and fix a typical omega. For phi, psi in ran P_omega and g in C(Omega): int_D g(T_x omega) sum_{gamma in Gam} (conj(phi)psi)(x+gamma) dx = c(g)<phi,psi>. On D the map x -> T_x omega is injective. So as in the proof of Lemma 5, with a fixed unit vector psi_0 in ran P_omega and w(x) = sum_gamma |psi_0(x+gamma)|^2,

    sum_gamma (conj(phi)psi)(x+gamma) = <phi,psi> w(x)       for a.e. x in D and all phi, psi in ran P_omega.                                     (5.1)

Floquet transform: for a character theta of Gam let psi^theta(x) = sum_gamma theta(gamma)^{-1} psi(x+gamma), x in D. This is a unitary map from L^2(R^d) onto L^2(Gam^; L^2(D)) (normalized Haar measure dtheta), and (S_gamma psi)^theta = theta(gamma) psi^theta. P_omega commutes with S_gamma, gamma in Gam, so it is decomposable: (P_omega psi)^theta = P^theta psi^theta with projections P^theta in L^2(D).
Apply (5.1) to phi and S_gamma psi and use Parseval in theta: int theta(gamma) [ conj(phi^theta(x)) psi^theta(x) - w(x)<phi^theta,psi^theta> ] dtheta = 0 for all gamma. So conj(phi^theta) psi^theta = w <phi^theta,psi^theta> a.e. on D, for a.e. theta.
Let h_1,h_2,... be an orthonormal basis of L^2(D), extended by 0; then h_j^theta = h_j. Use the last identity for all pairs from P_omega h_1, P_omega h_2, ...; by linearity and continuity conj(u)v = w<u,v> for all u, v in ran P^theta, for a.e. theta. Two orthonormal u, v would give conj(u)v = 0 and |u|^2 = w = |v|^2, which is impossible. So dim ran P^theta <= 1, and
tr(1_D P_omega 1_D) = sum_j <h_j,P_omega h_j> = int tr P^theta dtheta <= 1. By Lemma 1(e) the mean over omega is |D| tau(P) = infinity. Contradiction. QED

So Theorem 1 and Corollary 2 hold for every ergodic system. QED

## 6. Proof of Proposition 3

Write N_{B,f}, J_k(B,f) for the dependence on B; the mean is over omega in T^nu with Lebesgue measure. If B_n -> B and f_n -> f uniformly, the potentials converge locally uniformly for every omega. By the Feynman-Kac formula and dominated convergence the Laplace transforms int e^{-t lambda} dN_{B_n,f_n}(lambda) converge for all t > 0, so the measures dN converge vaguely, and as in Lemma 3 J_k is jointly upper semicontinuous in (B,f).
Hence for a compact set KK in C(T^nu) the set {B : J_k(B,f) < 1/n for all f in KK} is open. It contains all rational matrices B: then x -> f(omega+Bx) is periodic with respect to a lattice qZ^d, and Lemma 6 applies. So it is dense. Take the intersection over k, n and countably many KK (balls in Hoelder spaces are compact in C(T^nu)). QED

## 7. Sanity checks

1. *Zero hopping.* For the lattice operator (H psi)(n) = f(T_n omega) psi(n) the IDS is the distribution function of f under mu. It has atoms for special f (constants) and no atoms for almost every f if mu has no atoms. This is what the method gives (Lemma 5 with Z^d in place of R^d).
2. *The case distinction in Section 5 is needed.* For a periodic lattice operator without hopping the IDS jumps for every f. In Lemma 5' this corresponds to |D| < infinity. For -Delta the full-rank case is saved by Thomas' theorem.
3. *Operators with flat bands.* For almost all orbits injective, Section 4 uses only: H^0 is covariant, bounded below, and N is finite. It also holds for the Laplacian with a constant magnetic field (with magnetic translations; the phases drop out in Lemma 1). There H^0 has jumps (Landau levels), so f = 0 is in the exceptional set, and the theorem says that the jumps disappear for almost every f.
4. *One parameter is not enough.* For a one-parameter family f + sg Lemma 4 gives PgP = cP for one g only. This is not contradictory.

## 8. What this does and does not settle

* New as far as I could find: in d >= 4, for every ergodic system (all quasi-periodic flows included), continuity of the IDS for almost every sampling function of any regularity and any size [F1].
* What is routine: Corollary 2 and Proposition 3. The content of the theorem is Lemma 4 plus Lemma 5 [F2: both have forerunners].
* Not settled: Problem 14 for a given f. I do not know whether there is any bounded ergodic potential in d >= 4 with a jump of the IDS. The theorem says only that such potentials are exceptional.
* There is no modulus of continuity.

## 9. Sources and search

* J. Bourgain, A. Klein, Invent. Math. 194 (2013), 41-72, arXiv:1112.1716: Theorem 1.1 (d <= 3, all bounded potentials), read. Refereed.
* Y. Shi, *Absence of eigenvalues of analytic quasi-periodic Schroedinger operators on R^d*, Comm. Math. Phys. (2021), arXiv:2006.11925: Theorem 1.1, read. For analytic f, weak coupling and a large set of frequencies there are no eigenvalues in a bounded energy interval; this gives continuity of N in that interval, for every d. Refereed. It does not cover all energies.
* Lattice operators (there the IDS is always continuous; quoted only for comparison, abstracts read): M. Boshernitzan, D. Damanik, arXiv:0708.1263; A. Gordon, A. Nemirovski, IMRN 2017, 2948-2963; R. Han, F. Yang, arXiv:1712.01782. They prove absence of eigenvalues for generic functions or generic frequencies.
* Lemma 6 is due to L. Thomas (1973). I did not read the original paper; the proof is given in full.
* Search on 22 December 2026 [F1, F2: incomplete]: arXiv listing (abstracts with "integrated density of states" and generic / discontinuous / jump / limit-periodic / quasi-periodic; "generic continuous spectrum"; "absence of eigenvalues"), four web searches. No result on generic or almost every sampling function for the IDS in R^d was found.

## 10. Corrections after the audit (22 December 2026)

Source of the corrections: `AUDIT-2-sampling.md` in this folder. The proofs of Theorem 1 and Corollary 2 were found correct and are not changed. "Read" means: I opened the source at the place quoted; "auditor" means: quoted from the audit, not opened by me.

**[F1] Priority: Simon's argument gives more than Proposition 3 and a part of Corollary 2.** B. Simon, *Operators with singular continuous spectrum: I. General operators*, Ann. of Math. (2) 141 (1995), 131-145 (Theorem 1.1, the proof of Theorem 4.6 and Remarks 1, 3 at the end of Section 4 read). Theorem 1.1: in a complete metric space of self-adjoint operators whose topology is stronger than strong resolvent convergence, the operators
without eigenvalues in a closed set C form a G_delta. Proof of Theorem 4.6, for -Delta + V on R^nu: "By using periodic v, we see that for Baire typical V has no point spectrum." Remark 1: for rational frequency the potential is periodic and there is no point spectrum, so for "Baire typical" frequency there is no point spectrum either; Remark 3: "The argument in Remark 1 applies to generic potentials, v, in spaces of limit periodic potentials."
Together with Thomas' theorem (Lemma 6) this gives in every dimension: for generic B, all omega and all Hoelder f the operator -Delta + f(omega + Bx) has no eigenvalue at all (the step to R^d is written out in `AUDIT-2-sampling.md`, Section 6.1), and in limit-periodic systems (V^0 = 0 or continuous) the same holds for generic f. R. Han, F. Yang, J. Spectr. Theory 8 (2018), 1635-1645, arXiv:1712.01782 (Introduction read), say this for operators on Z^d:
"by Wonderland Theorem, generic continuous spectrum follows from continuous spectrum for rational frequencies."
So **Proposition 3 is not new**, and **Corollary 2 is not new for limit-periodic systems**. Simon's argument does not give "almost every f" (Theorem 1), and it does not give generic f over a fixed flow without periodic approximation, for example over a Diophantine B. Old wording in Section 8: "for almost every and for generic sampling functions of any regularity and any size; and for every Hoelder function over generic frequencies".

**[F2] The mechanism is classical.** First-order perturbation arguments of this kind, and their predecessors:
* Lemma 4 (a multiplicity that is stable to first order forces PgP = cP): generic simplicity of eigenvalues on compact manifolds, J. H. Albert, Proc. Amer. Math. Soc. 48 (1975), 413-418, and K. Uhlenbeck, Amer. J. Math. 98 (1976), 1059-1078 (both: auditor). In finite volume, with a rate: A. Dietlein, A. Elgart, J. Eur. Math. Soc. 23 (2021), 1257-1293, arXiv:1712.03925 (read): if n eigenvalues of A + sB stay within delta of their mean for |s| < eps,
  then ||P_s(B - d/ds mean)P_s|| <= 9 (delta/eps)^{1/2}. Flat Landau bands are removed by a generic periodic potential with the derivative of the band energy in all directions: F. Klopp, Math. Ann. 347 (2010), 675-687, arXiv:0904.2891, Theorem 1 (read).
* Last step of Lemma 5 (finite rank against infinite volume): L. Pastur; J. Avron, B. Simon, Duke Math. J. 50 (1983), 369-391, Lemma 2.8 (p. 377 read), for d = 1. They add: "We believe this result is true in higher dimension. We regard it as the analog of Thomas' result about absence of eigenvalues in the multidimensional periodic case." The trace of Section 2 is the standard one of Pastur and Shubin.
* "Almost every" for eigenvalue problems (prevalence, codimension): R. Joly, J. Dynam. Differential Equations 19 (2007), 967-983, arXiv:0806.2712; M. Teytel, Comm. Pure Appl. Math. 52 (1999), 917-934. Generic parameter in strongly continuous families: A. Gordon, J. Spectr. Theory 3 (2013), 129-145 (all three: auditor). Almost sure simplicity in Anderson type models: S. Naboko, R. Nichols, G. Stolz, Ark. Mat. 51 (2013), 157-183, arXiv:1001.3440 (Introduction read).
* What I still regard as new: the version for the trace in infinite volume (Lemmas 4, 5, 5'), where dense lying eigenvalues are handled by the compactness steps (i) and (ii), and the measure argument of Section 4. The combination is short.

**[F3] Scope.** f is a typical sampling function; it is not the f of a given model. In particular "random systems are included" means a typical f on a space of configurations, not the Anderson or the Poisson model. For alloy-type models with laws without atoms the continuity was known before, with a modulus: J.-M. Combes, P. Hislop, F. Klopp, Duke Math. J. 140 (2007), 469-498. For laws with atoms see `CONSTRUCTOR.md`.
For orbits without periods no property of -Delta is used. The argument also applies to operators that do have a jump at f = 0 (Landau Hamiltonian, flat bands). So this method cannot decide any given potential.

**[F4] Proposition 3: ergodic B.** The set constructed in Section 6 contains all rational matrices. If nB = 0 for some 0 != n in Z^nu, the flow is not ergodic and the proof controls only the mean of the IDS over omega. Correction: intersect with the dense G_delta set {B : nB != 0 for all 0 != n in Z^nu}. (By [F1] a stronger statement holds for every omega.)

**[F5] Finite volume.** Section 6.5 of `CONSTRUCTOR.md` proves the convergence of the expectations only. Proof of the almost sure statement: for t > 0 let F_t(omega) = e^{-tH_omega}(0,0), a bounded measurable function; e^{-tH_omega}(x,x) = F_t(T_x omega). By the pointwise ergodic theorem for R^d, for almost every omega and all rational t > 0, L^{-d} int_{[0,L)^d} F_t(T_x omega) dx -> int F_t dmu = int e^{-t lambda} dN_f(lambda).
By the Feynman-Kac formula the trace of the heat semigroup on the cube (Dirichlet or periodic boundary conditions) differs from int_{[0,L)^d} e^{-tH_omega}(x,x) dx only by loops that leave the cube, so by at most C_t L^{d-1}. Convergence of the Laplace transforms at all rational t > 0 gives vague convergence of the normalized counting measures (they live on a fixed half line), hence convergence at the continuity points of N_f.

**[F6] The example with fixed phase.** In the example omega = 0 is fixed. For V^0 = 0 the function F_t is continuous on T^nu and the flow is uniquely ergodic, so the convergence in [F5] holds for every omega.

**[F7] Two remarks.** In the proof of Lemma 4, E_n exists for large n only (J_k(f_n) -> r > 0). The density of X in C(Omega) is used once, at the end of Section 4; for operators with flat bands it cannot be dropped (example in the audit, Section 4: Lieb lattice, X = functions that are arbitrary on one sublattice and constant on the other two).

**After these corrections the new part is:** Theorem 1 (for every ergodic R^d-system the exceptional set of sampling functions is Haar null), and Corollary 2 for fixed flows that are not limit-periodic. No modulus of continuity. The status of P284 is unchanged (open).
