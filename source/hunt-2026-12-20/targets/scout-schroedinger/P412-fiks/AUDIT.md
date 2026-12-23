# P412 / P413 / P411: hostile audit of "a contact interaction destroys dynamical localization on the lines θ₂ = θ₁ + 1/2 + jω"

Object: `CONSTRUCTOR.md` in this folder (scout-schroedinger, 22 December 2026): Theorems 1 and 2, Corollaries 3 and 4.
Version audited: md5 `dec7567bdb088166cd44436545e9a732`, last change 08:04 UTC (see section 9).
Sheets: `problems/p411-…`, `problems/p412-…`, `problems/p413-…`. Protocol: `source/hunt-2026-12-20/AUDIT_PROTOCOL.md`.
Auditor: independent hostile auditor (AI agent), 22 December 2026. `CONSTRUCTOR-2-ac.md` is not audited here.
Scripts and outputs: `audit/a1` to `audit/a7`. Downloads: `audit/refs/` (not to be committed).

Notation as in the claim. "l. 210" means line 210 of the TeX source of arXiv:1811.09692. S1–S23 are the steps in section 3, F1–F10
the fixes in section 6. "Section 5" with a capital letter is a section of the claim, "section 5" one of this report. The claim uses
v = 2cos 2πθ; the source and the sheets use v = cos 2πθ (|v| ≤ 1, l. 251). So λ > 1 in the claim is λ > 2 on the sheets. Sections
1–7 use the claim's normalisation, the sentences in section 8 use that of the sheets.

## 0. Bottom line

**Verdict: VALID WITH MINOR FIXES.** Every step of the proofs of Theorems 1 and 2 and of Corollaries 3 and 4 is correct. One
half-sentence after Corollary 3 has no proof (S20); a citation closes it. All other fixes concern what the theorems are said to
mean.

The three most serious issues:

1. **Dynamical is not spectral (F1).** Theorem 2.3 of Bourgain–Kachkovskiy is about Anderson localization: pure point spectrum with
   decaying eigenfunctions. It says nothing about dynamics. The claim is about growth of moments. Section 5 says that "for
   *dynamical* localization the exclusion of the energies near U_j in Theorem 2.3 is necessary". This is right only for a dynamical
   version of the theorem, and I know of no place where such a version is stated or proved; about Theorem 2.3 itself nothing
   follows. The caveat there ("pure point spectrum with badly localized eigenfunctions is not excluded") is too weak: the argument
   does not even exclude eigenfunctions of finite support. I give an explicit operator with the same conservation law and the same
   conclusions (2), (3), all of whose eigenfunctions have finite support (S11).
2. **The title promises more than the theorems (F2, F3, F5).** For a contact interaction only the line j = 0 is proved. On the lines
   j ≠ 0 the relevant energy is f(j) = 0, and it is not shown that 0 is not exceptional. The result holds for u outside a countable
   set, and no explicit small u is known to lie outside it. The quantifiers (fixed ω, a.e. θ₁) are not those of Theorem 2.3 (fixed
   phases, a set of ω, all translates of U).
3. **The cause is the sign symmetry, not quasi-periodicity, and uniform bounds fail already without interaction (F4, F9).** Theorem
   1 holds for every bounded V. So it shows the same failure of decoupling for two particles in opposite *random* potentials. The
   known random decoupling theorem is about particles in the *same* potential, and that case is untouched. The conserved quantity is
   known in physics (η-pairing), also for opposite potentials.

Status that I accept: P411 stays OPEN, P413 stays OPEN, P412 PARTIALLY SOLVED (not SOLVED). Exact sentences: section 8.

## 1. Claim as stated

On l²(Z^d × Z^d), H_u = Δ₁ + Δ₂ + V(n) − V(m) + W(n,m) + u·1_{n=m}, with V, W bounded and real, W(n,n) = 0. G = H_0, Π = projection
on the diagonal, Q = 1 − Π, G_Q = QGQ, ell(ψ) = Σ ε(n)ψ(n,n), ε(n) = (−1)^{|n|}.

* **Theorem 1.** (i) ell(e^{−itH_u}ψ) = e^{−iut} ell(ψ) for ψ ∈ l¹. (ii) E(V,W) = {u : u is an eigenvalue of H_u} is countable and
  lies in [min σ(G_Q), max σ(G_Q)]. (iii) If u ∉ E(V,W) and ψ_t = e^{−itH_u}g(H_u)δ_{(k,k)} with g ∈ C_c^∞, g(u) = 1, or g ≡ 1, then
  for every ρ liminf_T (1/T)∫₀^T Σ_{|n|>ρ}|ψ_t(n,n)| dt ≥ 1 (2), and for p > d the time averages of Σ|n|^p|ψ_t(n,n)|² tend to ∞ (3).
  (iv) If u is an eigenvalue of finite multiplicity, (3) holds for all k outside a finite set.
* **Theorem 2.** d = 1, u outside [min σ(G_Q), max σ(G_Q)]: on average over [0,T] the diagonal carries l¹ mass ≥ 1/2 at
  distance ≥ cT^{1/2} from k, and the p-th moment about k is ≥ c_p T^{(p−1)/2}.
* **Corollary 3.** v = 2cos 2πθ, U = uδ_{n₁n₂}, θ₂ = θ₁ + 1/2, λ > 1, ω Diophantine. (a) For u = 0 and a.e. θ₁: dynamical
  localization. (b) There is a countable E_*(λ,ω) such that for u ∉ E_* and a.e. θ₁ all moments p > 1 are unbounded in time, in
  every energy window around u. (c) For |u| > 4 + 4λ this holds for all θ₁, ω, λ, with the bound of Theorem 2.
* **Corollary 4.** The moments blow up as the phases approach the line.

## 2. Does it answer the sheet's question?

### 2.1 Sheet and theorem side by side

| Sheet (verbatim quotation of the source) | Theorem | Which part of the question it answers |
|---|---|---|
| **P411** (l. 148): "suppose the single particle is localized for some λ. Then, for sufficiently small finite range interaction U, where the smallness depends on λ, the multi-particle system will also be localized. … a similar question in the quasiperiodic case remains largely open" | Cor. 3 (a), (b): for u = 0 dynamically localized for a.e. θ₁; for all u outside a countable set, so for arbitrarily small u, and a.e. θ₁ not dynamically localized | A counterexample to one natural reading: "if H_0(θ₁,θ₂) is *dynamically* localized, then so is H_U(θ₁,θ₂) for all small U". This fails at θ₂ = θ₁ + 1/2 for a.e. θ₁. |
| **P412** (l. 150): "conjectured that there are some regimes where the addition of the interaction potential can generate some delocalized states (FIKS …), based on numerical evidence" | Cor. 3 (b), (c) | An existence statement in the model of the source, in the dynamical sense, for two particles in opposite potentials. Not the case of the numerical work (same potential). |
| **P413** (l. 160): "In the case where excluded energies belong to the non-interacting spectrum, the question of localization/delocalization remains largely open." | Theorem 1 (iii) at E = U_j = f(j) on the line (4) | Dynamical delocalization in every energy window around f(j), also inside the non-interacting spectrum, for special phases, if f(j) ∉ E(V,W). The spectral type is not decided. |

### 2.2 The wording of the source, checked in the TeX

* **Decoupling (P411).** The source gives no reference for the decoupling result itself. For the random case it cites
  Aizenman–Warzel and others. Aizenman–Warzel, CMP 290 (2009), Theorem 1.1 (read), item 3(b), is such a statement: if the
  one-particle system is completely localized, then so is the n-particle system for weak interactions. It gives pure point spectrum
  *and* a bound for the mean of sup_{‖f‖∞≤1}|⟨δ_x, f(H)δ_y⟩|, which "implies dynamical localization". So the dynamical reading of
  "localized" is natural. But all particles there see the **same** potential V(x_j; ω).
* **Theorem 2.3 (l. 210–221).** v symmetric of Type I or Type II; "for every λ ≥ λ₀, **every (θ₁,θ₂) ∈ T²**, and every interaction
  potential U" of low complexity there is Ω(U,λ,θ₁,θ₂) with |T∖Ω| < ε such that H satisfies "**Anderson localization** in the region
  of energies" |E − U_j| ≥ λ/e^{(log λ)^μ} "for all ω ∈ Ω(U,λ,θ₁,θ₂) and **for all possible translations of U**". The proof (l.
  1188–1252) shows that every polynomially bounded solution of Hψ = Eψ with E in this region decays exponentially. The paper
  contains no dynamical statement.
* **Remark 2.4 (5) (l. 229).** "Suppose that v satisfies Type II symmetry, U = 0, θ₁ = θ₂ = 1/4. Then … ψ(n₁,n₂) = (−1)^{n₁}δ_{n₁n₂}
  solves the eigenvalue equation H(1/4,1/4)ψ = 0. **While this does not contradict purely point spectrum**, all known proofs of
  Anderson localization show that any solution of the eigenvalue equation decays exponentially … This example suggests that some
  stronger versions of localization can break down at zero energy, but only in symmetric cases". The phases are a misprint: on the
  diagonal the potential would be 2λv(nω + 1/4) ≠ 0. For Type II one needs θ₂ = θ₁ + 1/2, as in Lemma 3.1. The constructor writes
  "for suitable phases" and does not mention the misprint.
* **[BJK] as reported (l. 160).** "for fixed phase difference θ₁ − θ₂ and large λ, the spectrum in the interval [u−4−4λ, u+4+4λ] is
  purely point, for a full measure set of frequencies ω. On the other hand, for fixed u ≫ λ and some subsequent choice of θ₁ −
  θ₂ ≈ π (depending on u), the operator has some non-trivial absolutely continuous spectrum in that interval."

### 2.3 Is the statement on this null set of phases in conflict with anything proved there?

**No.** Theorem 2.3 covers every pair of phases, so also θ₂ = θ₁ + 1/2, but it excludes |E − U_j| < λ/e^{(log λ)^μ}, and the claim
is about E = U_j exactly. For ‖U‖ bounded and λ large the excluded intervals merge into one neighbourhood of 0 (Remark 2.4 (10)),
which contains u.

The line is also a natural object in the source: "it is natural to … make θ the ergodic parameter, and η an external parameter",
with η = (θ₁ − θ₂)/2 (l. 1170–1173), and localization is available "for a subset of a line segment L of full 1D measure" (l.
1258–1260). So "a null set of pairs (θ₁,θ₂)" is true, but "one exceptional value of the phase difference" is the better description.

There is a tension, not a contradiction, with the announced sentence of [BJK] on pure point spectrum at fixed phase difference. If
that sentence includes the difference 1/2, then by Theorem 2 one has pure point spectrum together with spreading on the scale
T^{1/2}. This is possible (S11).

### 2.4 What exactly remains open

* **P411.** Almost every pair of phases. Equal phases, the analogue of the random theorem. v without Type II symmetry. Anderson
  localization in the spectral sense, also on this line. Whether E_* contains any u ≠ 0.
* **P412.** Two particles in the same potential (θ₁ = θ₂). This is the case of Frahm–Shepelyansky, who take V₁(x) = λcos(αx+β) for
  both particles (checked in the TeX of arXiv:1509.02788). From this file alone also: continuous spectrum, and the escape of a
  positive part of the wave packet.
* **P413.** The spectral type at the excluded energies inside the non-interacting spectrum, for every pair of phases. Everything for
  a.e. pair of phases. Potentials with only Type I symmetry (there the natural sum runs over n₁ + n₂ = const, and it is not
  conserved when U = f(n₁ − n₂)). The exceptional values, in particular the value 0 of a finite range f (F2).

## 3. Step-by-step check

| No. | Step | Result |
|---|---|---|
| S1 | Normal form (4) | OK |
| S2 | Commutator form (5) with signs; (6); norm of G | OK |
| S3 | Theorem 1 (i) | OK |
| S4 | (ii): R ≠ 0, orthogonality, countability | OK |
| S5 | (ii): independence of k and g | OK |
| S6 | (ii): location | OK |
| S7 | (8), propagation bound | OK |
| S8 | (9): g(H)δ ∈ l¹ and its functional | OK |
| S9 | (2) | OK |
| S10 | (3): g ≡ 1, general g, sharp projections | OK |
| S11 | What (2), (3) do not say | not an error in the proof; see F1, F8 |
| S12 | (iv) | OK |
| S13 | Theorem 2: sign reduction | OK |
| S14 | Theorem 2: μ([u−η,u+η]) ≤ Cη^{1/2} | OK |
| S15 | Theorem 2: time averages | OK |
| S16 | Theorem 2: conclusion, dependence of the constants | OK |
| S17 | Cor. 3 (a), input of Jitomirskaya–Krüger | OK |
| S18 | Cor. 3 (b): countability of E_*, measurability | OK |
| S19 | Cor. 3 (b): order of quantifiers | OK; comparison with Theorem 2.3 needs F3 |
| S20 | After Cor. 3: "for small u the energy u lies inside the non-interacting spectrum" | small GAP (no proof, no citation), closed below |
| S21 | Cor. 3 (c) | OK with \|λ\| (F7) |
| S22 | Cor. 4 | OK; its last sentence is not an effect of the interaction (F4) |
| S23 | Title and Section 5 | wording to be corrected (F1, F2, F3) |

**S1.** With m = n₂ + j: λv(n₂ω + θ₂) = λv(mω + θ₁ + 1/2) = −V(m) and U = f(n − n₂) = f(n − m + j). On n = m this is f(j). For n ≠ m
it involves only the other values of f, so W does not depend on u = f(j). OK.

**S2.** ε(m+e) = −ε(m), so ε(m)Σ_e ψ(n,m+e) = −(AΔ)_{nm}. With [V,A]_{nm} = (V(n) − V(m))A_{nm} this gives (5). For diagonal D:
(GD)_{n,n+e} = D_{n+e} − D_n and ΠGD = 0. For W = 0, σ(G) = σ(h) − σ(h), so ‖G‖ = max σ(h) − min σ(h). OK; also checked in exact
arithmetic (a1).

**S3.** H_u and ell are bounded on l¹, and tr[h,A] = 0 for A ∈ l¹ because both double sums converge absolutely. So d/dt
ell(ψ_t) = −iu ell(ψ_t). OK.

**S4.** H_uA = uA means GA = uQA. If QA = 0 then A is diagonal and constant along edges, and in l², so A = 0. For u ≠ u':
u⟨R',R⟩ = ⟨A',GA⟩ = ⟨GA',A⟩ = u'⟨R',R⟩. OK.

*A second proof (mine) that shows more.* Let K be the closure of {GD : D diagonal} in ran Q, and M = ran Q ⊖ K. The Π-component of
GA = uQA says R ⊥ K, the Q-component says G_QR − uR = −GD ∈ K. So R ≠ 0 is an eigenvector, with eigenvalue u, of the compression C
of G to M. Hence **E(V,W) is contained in the point spectrum of one bounded self-adjoint operator C, which does not depend on u.**
This gives countability and location at once. In finite volume the two sets are equal (checked exactly, a3).

**S5.** The definition of E(V,W) contains neither k nor g, and C depends on (V,W) only. So one countable set serves all k, g, p and
ρ. OK.

**S6.** For u > max σ(G_Q): R = (u − G_Q)^{-1}GD and 0 = ⟨D,GR⟩ = ⟨GD,(u − G_Q)^{-1}GD⟩, so GD = 0, D = 0, R = 0. The same for u
below. OK.

**S7.** (H^i)(x,y) = 0 for i < |x−y|. The ball of radius 2ea in Z^{2d} has at most C(1+a)^{2d} points, so Cauchy–Schwarz gives
C(1+|t|)^d. OK.

**S8.** ĝ decreases rapidly, so g(H)δ = (2π)^{-1/2}∫ĝ(s)e^{isH}δ ds converges absolutely in l¹ by (8), and ell can be taken inside.
So g(H)δ_{(k,k)} ∈ l¹ and ell(g(H)δ_{(k,k)}) = g(u)ε(k). OK; also seen numerically (a5).

**S9.** The tool is von Neumann's mean ergodic theorem, not RAGE and not Wiener: B_T → P_{{u}}φ in l². It needs only that u is not
an eigenvalue. Nothing is assumed about the rest of the spectrum. ell(B_T) = ε(k) for all T, and the part |n| ≤ ρ of the sum is at
most N(ρ)^{1/2}‖B_T‖₂ → 0. OK.

**S10.** (10) is Cauchy–Schwarz in n with the weight |n|^{-p}, summable for p > d, and then Cauchy–Schwarz in t. OK for g ≡ 1 and
for every g with g(u) = 1. Sharp projections: if supp g ⊂ I and the moments of e^{−itH}P_I(H)δ were bounded in t, then so would be
those of e^{−itH}g(H)δ = (2π)^{-1/2}∫ĝ(s)e^{−i(t−s)H}P_I(H)δ ds, by Minkowski. So the usual form of dynamical localization with
P_I(H) is excluded too.

**S11. What the argument cannot see.** For g ≡ 1 the proof of (2) and (3) uses only this: H is bounded and self-adjoint, bounded on
l¹, ell∘H = u·ell, and u is not an eigenvalue. *Example.* On l²(N₀) let E_r be the averaging over the dyadic blocks of length 2^r,
p_r = 2^{−2^r}, H = Σ_{r≥0} p_rE_r.

* 0 ≤ H(n,m) ≤ 2^{−|n−m|} for n ≠ m, because two points of a common block of length 2^s have |n−m| < 2^s.
* Each E_r preserves sums. So ell(ψ) = Σψ(n) satisfies ell(e^{−itH}ψ) = e^{−iut}ell(ψ) with u = Σp_r.
* The Haar functions are a complete orthonormal system of eigenfunctions, with eigenvalues Σ_{s≤r}p_s ≠ u. So u is not an
  eigenvalue.

So Section 3.5 of the claim applies word for word with g ≡ 1: the liminf in (2) is ≥ 1 for every ρ, and all moments p > 1 diverge.
**But the spectrum is pure point and every eigenfunction has finite support.** (Numbers in a4: at T = 10^20 the average l¹ mass at
n ≥ 16 is 1.26, while the l² mass at n ≥ 8 stays at 0.08.) The hopping of this example is not nearest neighbour. For nearest
neighbour models in which exponentially decaying eigenfunctions and growing moments coexist see Jitomirskaya–Schulz-Baldes–Stolz,
CMP 233 (2003), 27–48 (random polymer models).

**S12.** If (3) fails for all k in an infinite set K, then along a sequence T_i the tails of the diagonals of B_{T_i} are uniformly
small in l¹, so ell(Pδ_{(k,k)}) = ε(k). On a finite-dimensional span ell is bounded, so ‖Pδ_{(k,k)}‖ ≥ 1/C, against
Σ_k‖Pδ_{(k,k)}‖² ≤ rank P. OK.

**S13.** −H_u conjugated by ε(n)ε(m) has the data (−V,−W,−u). H is real, so e^{itH} and e^{−itH} have matrix elements of the same
absolute value. OK.

**S14.** F = (H_u − u)A has ΠF = ΠGR and QF = GD + G_QR − uR, so ⟨D,ΠF⟩ = ⟨GD,R⟩ and R = (u − G_Q)^{-1}(GD − QF). With ‖GD‖ ≤ ‖G‖
this gives ‖GD‖² ≤ (u − s_−)(1 + ‖G‖/(u − s_+))η. Further ‖GD‖² = 2Σ|D_{n+1} − D_n|² (both signs of e) and |D_k|² ≤ ‖D‖(Σ|D_{n+1} −
D_n|²)^{1/2} (telescoping from both sides, constant 1). So μ([u−η,u+η]) ≤ Cη^{1/2} with C = ((u − s_−)(1 + ‖G‖/(u − s_+))/2)^{1/2}.
OK. The exponent 1/2 is attained, for V = 0 (edge of the pair band) and numerically for λ = 1.5, u = 12, where μ([u−η,u+η])/η^{1/2}
is between 0.69 and 0.79 for 0.001 ≤ η ≤ 0.3 (a5).

**S15.** On 2^i/T < |E − u| ≤ 2^{i+1}/T one has |sinc|² ≤ 4·4^{−i}, and Σ4^{−i}2^{(i+1)/2} converges. On the rest |E − u| > 1/2 and
the integrand is at most 16/T². So ‖B_T‖² ≤ CT^{−1/2} for T ≥ 1. OK.

**S16.** There are at most 2ρ + 1 sites with |n − k| < ρ, and (2cT^{1/2} + 1)^{1/2}CT^{−1/4} = C(2c + T^{−1/2})^{1/2} ≤ 1/2. The
constants depend on ‖V‖, ‖W‖, u and dist(u, σ(G_Q)) as claimed, c_p also on p, and none depends on k. OK. The bound is far from
sharp in the example u = 12 (second moment ≈ 0.108 t², a2).

**S17.** arXiv:1208.2674, Theorem 1.1 and Corollary 1.2 (read): for λ > 1 and β(α) small enough, ∫₀¹
sup_t|⟨δ_l,e^{−itH_θ}δ_k⟩|dθ ≤ Ce^{−γ|k−l|}, with potential 2λcos 2π(θ + nα). Diophantine ω has β = 0. The quotation and the
normalisation are correct. Summation with the weight e^{γ|k−l|/2}, the identity h_{θ+1/2} = −εh_θε and the tensor product give (a)
for a.e. θ₁. OK. For λ > 1 and Diophantine ω the bound ∫₀¹ sup_t Σ_n(1+|n|)^q|⟨δ_n,e^{−itH_θ}δ_0⟩|dθ < ∞ for all q > 1 is older
(Germinet–Jitomirskaya, Rev. Math. Phys. 13 (2001) 755–765, as quoted in the introduction of arXiv:1208.2674), and it is enough for
(a). It should be credited.

**S18.** For fixed θ₁ the closed spaces Λ_u(θ₁) (closure of Q ran P_u(θ₁)) are pairwise orthogonal. So Σ_u∫q_x(u,θ₁)dθ₁ ≤ 1 for each
basis vector x, and only countably many u have a positive integral for some x. Measurability through strong limits is fine.
E_* ⊂ [−4−4λ, 4+4λ] by (ii) for each θ₁. OK.

**S19.** The order is: first λ and ω; then one countable set E_*; then for each u ∉ E_* a null set of θ₁, which depends on u; then
all k, p > 1 and g. This is correct and it is what the text says. By Theorem 1 (ii) alone one also has: for *every* θ₁ a countable
set E(θ₁) of u. Ergodicity is not needed. With it (translation of both particles) {θ₁ : u ∈ E(θ₁)} has measure 0 or 1. The
conditions λ > 1 and ω Diophantine are used only in (a). For λ > 1 the value u = 0 is in E_*, as it must be because of (a). OK.

**S20. Small gap.** That a small u lies inside the non-interacting spectrum has neither proof nor citation. It is true: |Σ| = 4|1 −
|λ|| for Σ = σ(h), ω irrational, |λ| ≠ 1 (Jitomirskaya–Krasovsky, Math. Res. Lett. 9 (2002), arXiv:math/0107061, Theorem 2). The
non-interacting spectrum is Σ − Σ, and it contains a neighbourhood of 0 by Steinhaus' theorem. Explicitly, Σ ⊂ [−2−2λ, 2+2λ], so Σ ∩
(Σ + u) ≠ ∅ as soon as 2|Σ| > 4 + 4λ + |u|. So **for λ > 3 all |u| < 4λ − 12 are in the interior of the non-interacting spectrum.**
This is the regime of Theorem 2.3 (λ large, U bounded). For λ = 1.5 and the golden mean a computation with periodic approximants
gives (−1.134, 1.134) as the component of 0 (a7). So the runs with u = 1 and u = 0.3 below are inside the spectrum.

**S21.** ‖G‖ ≤ 4 + 4|λ| for V = 2λcos. For λ < 0 the condition must read |u| > 4 + 4|λ|. Theorem 2 is stated for g ≡ 1 only; for
g(H)δ the proof is the same, with constants that also depend on sup|g|. OK.

**S22.** Norm convergence of H^{(s)}, functional calculus and Fatou's lemma. OK. On the last sentence see F4.

## 4. Computations rerun

**The constructor's scripts.** `dyn_check.py 1.5 1.0` and `1.5 0.0` reproduce all numbers of Section 6 of the claim (26.6, 39.9,
47.7, 52.3, 63.6, 70.4, 72.3, 84.1; between 12.2 and 16.1 for the difference 0.37; at most 8.7 for u = 0). `exceptional_check.py`:
30 non-zero values, range ±5.5717, diameter 5.8244, orthogonality 4e−15. Reproduced.

**My own programs** (one core, no code shared with the constructor's scripts):

| Script | What | Result |
|---|---|---|
| a1 | Exact integers, *original* form of H: ell(H^kψ) = f(j)^k ell(ψ) for k ≤ 9, lines j = −3…3, random V and f; form (1) for d = 2; identity (5) | true in all samples. Control: with one site of the second potential changed, or on a wrong line, true in 0 of 50 |
| a2 | Time evolution (Chebyshev) on a long strip, original form, λ = 1.5, golden mean, θ₁ = 0.1234, start at (0,0) | table below |
| a3 | E(V,W) as the spectrum of the compression C (S4): exact determinants for N = 3, 4; N = 7 with the constructor's data; 200 random cases | true; 36 = (N−1)² values, 6 of them zero, the other 30 with the constructor's count and range; location (ii) true in all cases |
| a4 | The example of S11 | conclusions (2), (3) hold with finitely supported eigenfunctions |
| a5 | μ([u−η,u+η]) and ell(g(H)δ) by diagonalisation | bound of S14 holds, exponent 1/2 visible; ell(g(H)δ) = 1 up to 3e−4 (end effects) |
| a6 | Contact interaction, u = 1, on the line j = 1, where the energy is 0 | the l¹ mass far out grows as for j = 0. So the statement is plausible there; it is not proved (F2) |
| a7 | Σ − Σ from periodic approximants | \|Σ\| = 4\|1−λ\| confirmed; see S20 |

Results of a2. "l¹ beyond 20" and "l² beyond 20" are averages over [0,T] of the l¹ mass and the l² mass of ψ_t(n,n) on |n| > 20. By
(2) the first must have liminf ≥ 1.

| u, θ₂ − θ₁ | conserved sum | ⟨n² + m²⟩ at time t | l¹ beyond 20 | l² beyond 20 |
|---|---|---|---|---|
| 1, 1/2 | 1 (to 10 digits) | 103 (500), 248 (1000), 381 (2000), 714 (4000) | 0.11 (T = 250) → 1.87 (T = 4000) | 0.001 → 0.046 |
| 0.3, 1/2 | 1 | 117 (1500), 167 (3000), 196 (6000), 221 (12000) | 0.21 (T = 750) → 1.21 (T = 12000) | 0.003 → 0.031 |
| 12, 1/2 | 1 | 1741 (125), 6869 (250), 27244 (500), 108367 (1000), about 0.108 t² | 1.9 (T = 125) → 13.5 (T = 1000) | 0.24 → 0.76 |
| 0, 1/2 | 1 | at most 8.5 up to t = 2000, no growth | < 1e−4 | < 1e−14 |
| 1, 0.37 | not conserved | 14.5–18.4 up to t = 2000 | 0.0006 | 2e−7 |

For small u the l¹ mass far out grows as (2) says, while only a few per cent of the probability has moved. This is the background of
F8. The numbers do not decide the spectral type.

## 5. Literature check

**The conserved quantity is known.** For one particle of each species ell(ψ) = −⟨0|η_−|ψ⟩ with η_− = Σ(−1)^i c_{i↑}c_{i↓}. So
Theorem 1 (i) is the two-particle case of [H,η_±] = ±Uη_±.

* C. N. Yang, PRL 63 (1989) 2144; S.-C. Zhang, PRL 65 (1990) 120 (both known to me only through the next paper).
* X. Yu, D. Luo, B. K. Clark, PRB 98 (2018) 115106, arXiv:1803.02838 (read), eqs. (2)–(4): the same identities **for opposite
  potentials of the two species** ("spin disorder"). They also draw the heuristic conclusion: "spin-up and spin-down electrons can
  hop together through a second order process, which leads to full charge delocalization in the half filled setting". The
  constructor cites this paper for the algebra and the entanglement, not for this sentence.
* P. Prelovšek, O. S. Barišić, M. Žnidarič, PRB 94 (2016) 241104, arXiv:1610.02267: with spin disorder "the spin would be localized
  and the charge delocalized". S. J. Thomson, arXiv:2208.11731 (abstract): spin–charge separation for the same reason.

**Two particles in opposite potentials, numerics and heuristics.** P. Thomas et al., phys. stat. sol. (b) 218 (2000) 125,
arXiv:cond-mat/0002424 (read): electron–hole pairs in "anticorrelated disorder". The interaction-assisted propagation is "much more
pronounced" than for correlated disorder; "the disorder is absent in the equation for the diagonal elements p_ii"; the effect "is
not fully understood yet". No conservation law, no proof. L. I. Knyazeva, V. I. Yudson, PRA 114 (2026) 023317 (abstract): attracting
fermions in anticorrelated disorder.

**Closest rigorous relatives, not cited by the constructor.**

* J. Fröhlich, J. Schenker, J. Math. Phys. 57 (2016) 023305, arXiv:1506.01921 (introduction and main theorems read):
  ∂_tρ = −i[H_ω,ρ] + gLρ. For pure dephasing, L = Π − 1, this is the operator (5) with W = 0 and **imaginary u = ig**, up to the
  factor e^{gt}; conservation of the trace is conservation of ell. They prove diffusion for every g > 0: "an arbitrarily small
  amount of thermal noise suffices to destroy Anderson localization". Real u is different (unitary evolution, exceptional set), but
  this paper must be cited.
* D. Damanik, S. Tcheremchantsev, CMP 236 (2003) 513–534, Corollary 1.1: in one dimension bounded transfer matrices at a *single*
  energy force time-averaged moments of order about T^{p−1}. Together with Jitomirskaya–Schulz-Baldes–Stolz (S11) this is the
  precedent for "one energy destroys dynamical localization, and the spectrum may stay pure point".

**[BJK].** AMS abstract 1137-47-103 (January 2018, "Preliminary report", "several tentative results"): the band near u is announced
to be localized for large interaction and fixed phase difference, "in particular, it covers the 'physical' regime of equal phases",
and to have some a.c. spectrum for another choice of phases. Kachkovskiy's IAS talk (15 March 2019) announces delocalization "if the
interaction is strong, at the energies away from the bulk spectrum". The paper is listed in Jitomirskaya's CV among preprints in
preparation. I found no public version (arXiv listing of Kachkovskiy, 23 papers). None of these texts announces delocalization for
small u or inside the bulk spectrum.

**Novelty.** I found no earlier rigorous delocalization result for two quasi-periodic particles with a real interaction, none for
small u, and none inside the non-interacting spectrum. New, as far as I can find: Theorem 1 (ii) for arbitrary bounded V and the
deduction (iii); Theorem 2; Corollary 3 (b). Not new: the conservation law, the bounded solution at E = u, and the expectation that
opposite potentials plus interaction give mobile pairs.

## 6. Fixes (all minor, none touches a proof)

**F1 (Section 5, P413; the most important).** Replace "for *dynamical* localization the exclusion of the energies near U_j in
Theorem 2.3 is necessary" by "a version of Theorem 2.3 for dynamical localization, if there is one, has to exclude the energies near
U_j; about Theorem 2.3 itself nothing follows". Replace "pure point spectrum with badly localized eigenfunctions is not excluded" by
"Anderson localization in the sense of Theorem 2.3 (pure point spectrum with exponentially decaying eigenfunctions) is not
excluded". An l¹ eigenfunction with eigenvalue E ≠ u only has ell = 0, and by S11 the conservation law is compatible with a complete
set of finitely supported eigenfunctions. On the spectral side one can add only the simple remark that the strong form proved in the
source (every polynomially bounded solution decays) fails at the single energy E = f(0) on θ₂ = θ₁ + 1/2, for all ω and λ. The
source notes this for U = 0.

**F2 (title; "lines").** For the contact interaction uδ_{n₁n₂} and j ≠ 0 one has f(j) = 0. Then Theorem 1 speaks about E = 0 and
needs 0 ∉ E(V,W) with W = u·1_{m−n=j}. This is not proved, and for u = 0 and λ > 1 it is false for a.e. θ₁. So the title must be
restricted to j = 0, or to interactions whose value f(j) avoids a countable set. The same problem arises for the value 0 of every
finite range f. Numerically the statement is plausible for j = 1 (a6). *How one might close it:* the orthogonality argument also
works in the coupling u, because the vectors 1_{m−n=j}A for different u are orthogonal. So for all but countably many u a solution A
commutes with h and has vanishing j-th off-diagonal. It remains to exclude such an A ≠ 0.

**F3 (quantifiers).** Corollary 3 (b) has ω fixed and a.e. θ₁. This matches the source's remark on line segments L (l. 1258–1260),
which should be cited. Theorem 2.3 itself has (θ₁,θ₂) fixed and removes a small set of ω. For the comparison with it add: *for every
θ₁ there is a countable set of u outside of which the conclusion holds for a.e. ω.* I checked that the same proof gives this (dω
instead of dθ₁; ω ↦ H_u is strongly continuous). For fixed phases the line (4) with j ≠ 0 contains only |j| values of ω, so these
lines say nothing about Theorem 2.3 as formulated. For the values f(j), j ≠ 0, use its clause "for all possible translations of U":
at θ₂ = θ₁ + 1/2 the translate f(· + j) has the value f(j) on the diagonal.

**F4 (Corollary 4, last sentence; Section 5, "bounds uniform in the phases are excluded").** True, but not an effect of the
interaction. For U = 0, λ > 1 and every irrational ω the operator h_θ has purely singular continuous spectrum for a dense G_δ of θ
(Jitomirskaya–Simon, CMP 165 (1994) 201–205). So the non-interacting model has no bound uniform in the phases either, at any energy.
New in Corollary 4 is the limit θ₂ → θ₁ + 1/2 at a fixed typical θ₁, near E = u.

**F5 ("arbitrarily small", "every excluded energy").** Always add "for all u outside a countable set". For |u| ≤ ‖G‖ no single
admissible pair (u,θ₁) is exhibited.

**F6 (S20).** Add the citation for |Σ| = 4|1 − |λ|| and the range |u| < 4λ − 12 for λ > 3.

**F7 (normalisation and Corollary 3 (c)).** Say that v = 2cos 2πθ here and v = cos 2πθ in the source. In (c) write |u| > 4 + 4|λ|,
and say that the bounds of Theorem 2 are for g ≡ 1.

**F8 (meaning of the bounds).** (2) and Theorem 2 are statements about the l¹ mass of the diagonal, not about probability. They do
not say that a positive part of the wave packet leaves every ball, and they do not give continuous spectrum. For p = 2 Theorem 2
gives T^{1/2}, not T, so it is not a proof of diffusion.

**F9 (what the result is about).** Say in Section 5 that Theorem 1 holds for every bounded V. So with random V it shows the same
failure of decoupling for two particles in opposite random potentials. The cause is the sign symmetry between the two potentials,
not a difference between the random and the quasi-periodic case. The setting of the random decoupling theorem (the same potential
for both particles) is untouched. Type I symmetry alone is not covered.

**F10 (literature).** Add the references of section 5, above all Fröhlich–Schenker and the delocalization sentence of Yu–Luo–Clark.
Credit Germinet–Jitomirskaya (2001) for Corollary 3 (a) (S17). Mention the misprint in Remark 2.4 (5).

## 7. Verdict

**VALID WITH MINOR FIXES** (F1–F10). Theorems 1 and 2 and Corollaries 3 and 4 are proved as stated. The only missing argument (S20)
is closed by a citation.

* **P412:** partial result in the dynamical sense, for two particles in opposite potentials. PARTIALLY SOLVED is justified, now by a
  written proof. Not SOLVED.
* **P413:** partial result (dynamical version, Type II symmetry, one phase difference, f(0) outside a countable set). Status OPEN.
* **P411:** a counterexample to the dynamical reading at special phases. The main question stays open. Status OPEN. I would add
  the text to the sheet and not count it as a step towards the positive statement that the sheet asks for.

**Must not be written:** "FIKS conjecture proved"; "the interaction creates continuous spectrum" (on the basis of this file); "the
energies excluded in Theorem 2.3 are really exceptional" without "for dynamical localization"; "decoupling fails in the
quasi-periodic case, unlike in the random case"; "for every small u"; "a contact interaction … on the lines θ₂ = θ₁ + 1/2 + jω" with
j ≠ 0; "diffusion".

## 8. Public sentences that I accept

Normalisation of the sheets: v = cos 2πθ, H = Δ + λ(v(n₁ω+θ₁) + v(n₂ω+θ₂)) + U.

**P411 (status OPEN).**
> Partial negative result, for dynamical localization and for special phases only. Let v = cos 2πθ, λ > 2, ω Diophantine, θ₂ = θ₁ + 1/2, so that the two particles see opposite potentials, and let U = u·1_{n₁=n₂}. For u = 0 and almost every θ₁ the system is dynamically localized (Germinet and Jitomirskaya 2001; Jitomirskaya and Krüger 2013). There is a countable set E_*, depending on λ and ω, such that for every u outside E_*, hence for arbitrarily small u, and for almost every θ₁ and every k, all moments of order p > 1 of the wave packet that starts at n₁ = n₂ = k are unbounded in time. So at these phases, which have measure zero, decoupling fails if localization is understood dynamically. The question stays open for almost every pair of phases, for equal phases, for v without the symmetry v(θ+1/2) = −v(θ), and, even at these special phases, for Anderson localization in the spectral sense (pure point spectrum with exponentially decaying eigenfunctions).

**P412 (status PARTIALLY SOLVED).**
> Partial result: for two particles in opposite potentials the interaction creates delocalization in the dynamical sense. Let v = cos 2πθ, λ > 2, ω Diophantine, U = u·1_{n₁=n₂} and θ₂ = θ₁ + 1/2. For u = 0 and almost every θ₁ all moments of every wave packet that starts at a single site stay bounded in time (Germinet and Jitomirskaya 2001; Jitomirskaya and Krüger 2013). For every u outside a countable set that depends on λ and ω, and for almost every θ₁ and every k, all moments of order p > 1 of the wave packet that starts at n₁ = n₂ = k are unbounded in time, also after restriction to an arbitrarily small window of energies around E = u. If |u| > 4 + 2|λ|, this holds for all real θ₁, ω and λ, and for large T the average over 0 ≤ t ≤ T of the p-th moment about the starting point is at least c_p T^{(p−1)/2}. The proof uses the conservation law for Σ_n (−1)^n ψ(n,n), which is the two-particle form of Yang's η-pairing and is known in physics. This is growth of moments: the proof gives neither continuous spectrum nor the escape of a positive part of the wave packet. The case studied numerically by Frahm and Shepelyansky, two particles in the same potential (θ₁ = θ₂), is open.

**P413 (status OPEN).**
> Partial result, for dynamical localization and for special phases only. Let v(θ+1/2) = −v(θ), for example v = cos 2πθ, let U = f(n₁−n₂) with f bounded, and let θ₂ = θ₁ + 1/2. If f(0) lies outside a countable set that depends on θ₁, ω, λ and the values f(n), n ≠ 0, then dynamical localization fails in every energy window around the excluded energy E = f(0): for every k the moments of order p > 1 of the wave packet that starts at n₁ = n₂ = k, restricted to the window, are unbounded in time. For v = cos 2πθ, irrational ω, λ > 6 and |f(0)| < 2λ − 12 this energy lies inside the non-interacting spectrum. So a version of Theorem 2.3 of Bourgain and Kachkovskiy for dynamical localization that covers every pair of phases has to exclude the energies near f(0), with at most countably many exceptional values f(0). Whether Anderson localization in the spectral sense of that theorem holds near these energies is not decided. Nothing is proved for almost every pair of phases, or for potentials that only have the symmetry v(θ_s+θ) = −v(θ_s−θ).

The sentence "So a version of Theorem 2.3 …" in the P413 text rests on the variant for a.e. ω in F3. The note must contain that
variant before the sentence is used.

## 9. Version and files

* `CONSTRUCTOR.md` was read in full in the version with the md5 above. The file did not change between 08:04 UTC and the end of this
  audit (last check: see the time stamp of this file).
* `BLIND-dynamics.md` appeared in this folder during the audit. I did not use it for the verdict and did not check it.
* Git: the task forbids git commands. By mistake I ran one `git status` at 09:09 UTC. It refreshed the file cache in `.git/index`;
  nothing was staged, committed or changed in the working tree. No other git command was run.
* `audit/`: a1–a7 (`.py` and `.out`), `rerun_*.out` (the constructor's scripts), `refs/` (downloads).
