*Written by an AI agent (Grok Bot using Grok Build), 30 December 2026. It continues `RESULT.md` in this folder. Three other AI agents, who had no part in writing it, divided the text among themselves and audited it in a hostile way: Theorem B' with Sections 3 to 6 and the quoted facts (V0) to (V3) (`AUDIT-LARGER-P-A.md`); Sections 1 and 2 and Theorems A', C', D' and E' (`AUDIT-LARGER-P-B.md`); Theorems F', H' and I' and Corollary G' with (M1) to (M4) and Lemmas 8 to 10, what Section 0 says about them, and Sections 8 and 9 (`AUDIT-LARGER-P-C.md`). They found every theorem and every proof correct. Their corrections are made in this version. They concern wording, explanations, one step that was left out in a remark (the choice of the exceptional set after Theorem H'), credits and references; no theorem was changed. Some passages were written after the audits, and no auditor has seen them: the reading guide, half a sentence in the remark after Theorem E', additions to the heuristic remarks (c) and (d) in Section 8, and the description of Bourgain's paper of 2000 in Section 9. No proof uses them. The AI agent that prepared the publication checked them line by line; it added to the reading guide that the example 1 < p ≤ 6 in (I3) rests on Theorem F'. It is not refereed, and no human has checked it. sha256 of the version that was audited: 9c41fb13977625038d81feb8b017ad96c8aa211b4b3eb53dfdc5a7cc21269151.*

*Display version of 31 December 2026: simple formulas are written as plain text, because GitHub renders only a limited number of formulas per page. The content is unchanged.*

# P165 - Larger powers: invariant dynamics of the defocusing NLS on the line for 1 < p <= 6

30 December 2026. Partial result: a new range of powers, 21/4 < p <= 6. For 1 < p <= 6 also: the invariant dynamics is unique among all solutions whose law at every time is the Gibbs measure. For all p > 1: a criterion, conditional uniqueness results, and the limit L -> infinity for regularised equations. For every p > 5 a remark on short times, which follows from the proof of BS Prop. 5.4. The proofs are complete. Open: p > 6, in particular p = 7.

Three further theorems for all powers p >= 2, on modified equations (with a weak thermostat, or with a coefficient that decays slowly at infinity), are in the supplement `RESULT-LARGER-P-SUPPLEMENT.md` in the same folder. They are not used here.

*Added on 31 December 2026.* For odd p ≥ 5, in particular for p = 7, the laws of the periodic solutions converge: `NOTE-CONVERGENCE-IN-LAW-CONDITIONAL.md` and `NOTE-NON-DEGENERACY-ODD-POWERS.md` in the same folder. For p > 6 convergence in probability, a flow, and uniqueness among all invariant solutions stay open.

[V3] = `RESULT.md` in the same folder (the text for 1 < p <= 21/4, audited, see `AUDIT.md`).
The statements that are used from [V3] are restated in Section 1. In addition, the proofs of (M2) and (M4) in Section 7 use (Q3) and the Galerkin approximation from the proofs of [V3] Lemmas 0 and 1. Theorem B of [V3] and its proof (Section 3 there, except Lemma 5) are *not* used.
BS = B. Bringmann, G. Staffilani, arXiv:2505.22478v2 (22 Dec 2026).

*Reading guide.* The main result is Theorem A'. Its complete proof consists of Sections 1 to 6 and the first paragraph of Section 7: Theorem C' (convergence) is proved in Section 2, Theorem B' in Sections 3 to 6 (for p < 5 at the end of Section 5). The other theorems are proved in Section 7. D' uses Proposition 1 and Theorem C'; E' uses Proposition 1; F' and G' use Lemmas 8 and 9, (D1) and the proof of (D2), where Lemma 9 is Sections 3 to 6 for a general solution; H' uses Proposition 1, (D2), Lemmas 8 and 10, the proof of G' (b) and the ergodicity of the Gibbs measure; I' uses Lemma 8, the first part of (H2) and the proof of G' (b), but not the chain functional (only the example 1 < p ≤ 6 in (I3) rests on Theorem F').

---

## 0. Statements

The setting is that of BS and [V3]: 𝕋<sub>L</sub> = ℝ/2πLℤ, L ∈ 2<sup>ℕ<sub>0</sub></sup>, μ<sub>L</sub> is the Gibbs measure
$`d\mu_L=Z_L^{-1}\exp(-\frac1{p+1}\int_{𝕋_L}|\varphi|^{p+1})dg_L`$ with the Gaussian measure g<sub>L</sub> of covariance ∼ (1−∂<sub>x</sub><sup>2</sup>)<sup>−1</sup>, μ is the weak limit of μ<sub>L</sub>, the equation is
```math
i\partial_tu+\partial_x^2u=|u|^{p-1}u,\qquad\text{(NLS)}
```
"solution" means: continuous function that solves (NLS) in the sense of distributions, and u<sub>L</sub> is the 2πL-periodic solution with Law(u<sub>L</sub>(0)) = μ<sub>L</sub>.

**Theorem A'.** *Let 1 < p ≤ 6. Let φ<sub>L</sub>, φ (L ∈ 2<sup>ℕ<sub>0</sub></sup>) be random continuous functions on one probability space with
Law(φ<sub>L</sub>) = μ<sub>L</sub>, Law(φ) = μ and, for some C ≥ 1, η > 0 and all L,*
```math
ℙ\big(\|\varphi-\varphi_L\|_{C^0([-L^\eta,L^\eta])}>L^{-\eta}\big)\le CL^{-\eta}.\qquad(0.1)
```
*Let u<sub>L</sub> be the solution with u<sub>L</sub>(0) = φ<sub>L</sub>. Then there is a random continuous function u: ℝ×ℝ → ℂ such that for all T ≥ 1, 0 ≤ α < ½ there are C′, η′ > 0, depending only on
p, α, C, η, T, with*
```math
ℙ\big(\|u-u_L\|_{C^0_tC^\alpha_x([-T,T]\times[-L^{\eta'},L^{\eta'}])}>L^{-\eta'}\big)\le C'L^{-\eta'}\qquad(L\in2^{ℕ_0}).\qquad(0.2)
```
*In particular, almost surely u<sub>L</sub> → u in C<sup>0</sup><sub>t</sub> C<sup>α</sup><sub>x</sub>([−T,T]×I) for all T, α < ½ and all compact intervals I. Almost surely
u is a solution of (NLS) with u(0) = φ, and Law(u(t)) = μ for all t ∈ ℝ.*

For 3 ≤ p ≤ 5 this is BS Theorem 1.1, for 1 < p < 3 and 5 < p ≤ 21/4 it is Theorem A of [V3]. New here: 21/4 < p ≤ 6.

**The chain functional.** Let p > 1, γ = min(1,p−1), κ<sub>0</sub> = γ/100, and let C<sub>♯</sub> ≥ 12p/γ be one fixed number that depends only on p (for example C<sub>♯</sub> = 12p/γ). For dyadic R ≥ 4 let Λ = log R and let
D<sub>1</sub> = D<sub>1</sub>(R) be the largest dyadic number ≤ Λ<sup>C<sub>♯</sub></sup>. For an interval [t<sub>1</sub>,t<sub>2</sub>] and u ∈ C([t<sub>1</sub>,t<sub>2</sub>]×ℝ; ℂ) put
```math
G_R[u](t,y)=\sup\{|u(t,x)|^{p-1}:\ |x-y|\le D_1,\ |x|\le R^2\}\qquad(\sup\emptyset=0).
```
A *path* on [t<sub>1</sub>,t<sub>2</sub>] is a finite sequence t<sub>1</sub> = s<sub>0</sub> ≤ s<sub>1</sub> ≤ … ≤ s<sub>n</sub> = t<sub>2</sub>, y<sub>1</sub>, …, y<sub>n</sub> ∈ ℝ; we write y(t) = y<sub>i</sub> for s<sub>i−1</sub> < t < s<sub>i</sub> and call $`\mathrm{cost}(y)=\kappa_0\sum_{i=1}^{n-1}\log\big(1+\frac{|y_{i+1}-y_i|}{D_1}\big)`$. Let
```math
𝒢_R(u;[t_1,t_2])=\sup_y\Big(4p\int_{t_1}^{t_2}G_R[u](t,y(t))\,dt-\mathrm{cost}(y)\Big),\qquad(0.3)
```
the supremum over all paths on [t<sub>1</sub>,t<sub>2</sub>]. It is ≥ 0. So 𝒢<sub>R</sub> measures how much growth can be collected along a path that is allowed to jump, where a jump over a distance Δ costs κ<sub>0</sub> log(1+Δ/D<sub>1</sub>).

**Theorem C' (criterion: one statement about one solution on one short time interval; all p > 1).** *Let p > 1. Suppose that there are τ ∈ (0,1], c<sub>0</sub> > 0, C<sub>0</sub> ≥ 1 and R<sub>0</sub> ≥ 4 such that for all dyadic R ≥ R<sub>0</sub> and all L ∈ 2<sup>ℕ<sub>0</sub></sup> with L ≥ 4R<sup>2</sup>*
```math
ℙ\big(𝒢_R(u_L;[0,\tau])\le\tfrac\gamma4\log R\big)\ge1-C_0R^{-c_0}.\qquad(0.4)
```
*Then the conclusion of Theorem A' holds for this p (with C′, η′ depending also on τ, c<sub>0</sub>, C<sub>0</sub>, R<sub>0</sub>), and (D2), (D3) below hold for this p.*

Note that τ is an arbitrary fixed number and that γ/4 is a fixed constant. For p ≤ 5 (0.4) is an immediate consequence of the bound of BS for the maximum of |u<sub>L</sub>| ((G1) in Section 1), which gives $`𝒢_R(u_L;[0,\tau])\le C\tau(\log R)^{\frac{2(p-1)}{p+3}}\le C\tau\log R`$ with C = C(p) (use (G1) with T = 1, δ = γ/1000); so (0.4) holds with $`\tau=\min(1,\frac\gamma{4C})`$. For p > 5 the exponent is larger than 1, and the time average has to be used:

**Theorem B'.** *Let 1 < p ≤ 6 and T ≥ 1. There are κ ∈ (0,1), depending only on p, and C, R<sub>0</sub>, depending only on p, T, such that for all dyadic R ≥ R<sub>0</sub> and all L ∈ 2<sup>ℕ<sub>0</sub></sup> with L ≥ 4R<sup>2</sup>*
```math
ℙ\big(𝒢_R(u_L;[0,T])\le(\log R)^{1-\kappa}\big)\ge1-CR^{-10}.\qquad(0.5)
```
*For 5 ≤ p ≤ 6 one can take an absolute constant κ.*

So Theorem A' follows from Theorems B' and C'. The condition of Theorem C' also gives uniqueness and the flow property:

**Theorem D'.** *For p > 1 let δ<sub>p</sub> = γ/1000 and let 𝒴<sub>p</sub> be the set of all u ∈ C(ℝ×ℝ; ℂ) such that for every T ≥ 1 there are A ≥ 1, τ ∈ (0,1] and a dyadic R<sub>1</sub> ≥ 4 with*

* *(X1) for t, t′ ∈ [−T,T], x, y ∈ ℝ, |x−y| ≤ 1, |t−t′| ≤ 1: |u(t,x)| ≤ A log(2+|x|)<sup>1/2</sup>,
  $`|u(t,x)-u(t,y)|\le A\log(2+|x|)^{\frac12}|x-y|^{\frac12-\delta_p}`$ and $`|u(t,x)-u(t',x)|\le A\log(2+|x|)^{\frac12}|t-t'|^{\frac15}`$;*
* *(Y2) $`𝒢_R(u;[t,t+\tau])\le\frac\gamma4\log R`$ for all t ∈ [−T,T−τ] and all dyadic R ≥ R<sub>1</sub>.*

*(D1) Let p > 1. If u<sub>1</sub>, u<sub>2</sub> ∈ 𝒴<sub>p</sub> are solutions of (NLS) and u<sub>1</sub>(t<sub>0</sub>) = u<sub>2</sub>(t<sub>0</sub>) for some t<sub>0</sub> ∈ ℝ, then u<sub>1</sub> = u<sub>2</sub>.*

*(D2) Let p > 1 be such that the hypothesis of Theorem C' holds (for some τ, c<sub>0</sub>, C<sub>0</sub>, R<sub>0</sub>), for example 1 < p ≤ 6. There are a Borel set Σ ⊂ C(ℝ; ℂ) with μ(Σ) = 1 and maps S<sub>t</sub>: Σ → Σ, t ∈ ℝ, such that S<sub>t</sub> φ is Borel in φ and continuous in t, S<sub>0</sub> = id, S<sub>t+s</sub> = S<sub>t</sub>∘S<sub>s</sub>, μ(S<sub>t</sub><sup>−1</sup>(B)) = μ(B) for all Borel B ⊂ Σ, and for each φ ∈ Σ the function (t,x) ↦ (S<sub>t</sub> φ)(x) is a solution of (NLS) in 𝒴<sub>p</sub>, by (D1) the only one with data φ at t = 0.*

*(D3) Let p be as in (D2). For every coupling as in Theorem A' the limit is u(t) = S<sub>t</sub> φ for all t ∈ ℝ, almost surely.*

(Y2) holds for example if $`|u(t,x)|\le A'\log(2+|x|)^{\frac1{p-1}}`$ for |t| ≤ T: then 𝒢<sub>R</sub>(u; [t,t+τ]) ≤ 12pA′<sup>p−1</sup> τ log R. So for 1 < p ≤ 3 (Y2) follows from (X1) and can be omitted.

**Theorem E' (every p > 5, short times; much weaker than Theorem A', and essentially contained in BS, see below).** *Let p > 5 and $`\alpha_p=\frac{p+3}{p-5}`$; for example α<sub>7</sub> = 5.*

*(E1) Let A ≥ 1 and let u<sub>1</sub>, u<sub>2</sub> ∈ C([−1,1]×ℝ; ℂ) be solutions of (NLS) with u<sub>1</sub>(0) = u<sub>2</sub>(0) that satisfy (X1) for T = 1 and $`|u_i(t,x)|\le A\log(2+|x|)^{\frac2{p+3}}`$. There are C, c > 0, depending only on p, A, such that*
```math
|u_1(t,x)-u_2(t,x)|\le C\exp(-c|t|^{-\alpha_p})\qquad\text{for }0<|t|\le1,\ |x|\le\exp(c|t|^{-\alpha_p}).
```

*(E2) Let φ<sub>L</sub>, φ be random continuous functions on one probability space with Law(φ<sub>L</sub>) = μ<sub>L</sub>, Law(φ) = μ and (0.1), and let u<sub>L</sub>(0) = φ<sub>L</sub>. There are C<sub>1</sub>, c > 0, depending only on p and on the constants C, η in (0.1), such that for all t ∈ (0,1] and all L, L′ ∈ 2<sup>ℕ<sub>0</sub></sup> with L, L′ ≥ exp(C<sub>1</sub>t<sup>−α<sub>p</sub></sup>), with M = exp(ct<sup>−α<sub>p</sub></sup>),*
```math
ℙ\big(|u_L(s,x)-u_{L'}(s,x)|>M^{-1}\text{ for some }|s|\le t,\ |x|\le M\big)\le C_1M^{-1}.
```

If, for a coupling as in (E2), (u,ũ) is a limit in law of (u<sub>L<sub>k</sub></sub>,u<sub>L<sub>k</sub>′</sub>) in C([−1,1]×ℝ)<sup>2</sup>, L<sub>k</sub>, L′<sub>k</sub> → ∞, then the bound of (E2) holds for u−ũ, because the event is open. With t = 2<sup>−j</sup> and the Borel-Cantelli lemma it follows that almost surely |u−ũ|(s,x) ≤ exp(−c′|s|<sup>−α<sub>p</sub></sup>) for |x| ≤ exp(c′|s|<sup>−α<sub>p</sub></sup>) and all sufficiently small |s|, where c′ = 2<sup>−α<sub>p</sub></sup> c. So if for some p > 6 the limit of u<sub>L</sub> should not be unique, then the difference of two such limits is flat at t = 0: smaller than every power of t. Theorem E' says nothing about the convergence for L → ∞ at a fixed time. *Attribution:* the estimate behind Theorem E' is not new. BS Prop. 5.4, (5.15), is stated for all p ≥ 3 (for the pair u<sub>L</sub>, u<sub>L/2</sub>), and Theorem E' follows from its proof if R is chosen depending on t; the chain functional is not needed. BS do not formulate such a statement; we include it because, apart from the existence of limits in law of subsequences, it is the only unconditional information for p > 6 that we have about the solutions of (NLS) themselves.

**Theorem F' (the invariant dynamics is unique).** *Let 1 < p ≤ 6. Let u be a random element of C(ℝ×ℝ; ℂ), on any probability space, that is almost surely a solution of (NLS), and suppose that*
```math
\mathrm{Law}(u(t))=\mu\qquad\text{for all }t\inℝ.\qquad(0.6)
```
*Then almost surely u(t) = S<sub>t</sub> u(0) for all t ∈ ℝ. The same holds if (0.6) is replaced by the weaker assumption that for every T ≥ 1 there are q > 1, K < ∞ such that for all t ∈ [−T,T] the law of u(t) has a density with respect to μ whose norm in L<sup>q</sup>(μ) is at most K.*

So for 1 < p ≤ 6 there is exactly one law on C(ℝ×ℝ) that is carried by solutions of (NLS) and has the Gibbs measure as marginal law at every time. Nothing is assumed about the way in which u is constructed, and no bound for u is assumed; it is even enough that u is a random element of C(ℝ; 𝒟′(ℝ)) (see the remark after the proof). Solutions with laws independent of time were constructed before by compactness: F. Cacciafesta, A.-S. de Suzzoni, arXiv:1512.02069v3, Theorem 1, for nonlinearities V′(|u|<sup>2</sup>)u with V of class C<sup>2</sup> (for powers: p ≥ 3). They remark that their solution is "(possibly) not unique" (Remark 1.1), and that for the Schroedinger equation the result can be deduced from Bourgain's paper of 2000 (Remark 1.2); the abstract of that paper speaks of weak solutions for all powers. By Theorem F' for 1 < p ≤ 6 all solutions with (0.6) are given by one and the same flow; in particular, if the laws of approximations at fixed times converge to μ, then every limit in law that solves (NLS) is S<sub>t</sub> φ. This removes the rate in the coupling (0.1) (the convergence is then in probability instead of almost sure), and it applies to other approximations:

**Corollary G' (couplings without rate; regularised Hamiltonian flows).** *Let 𝗁 ∈ C<sub>c</sub><sup>∞</sup>(ℝ) be even, 0 ≤ 𝗁 ≤ 1, 𝗁(0) = 1; let 𝖧<sub>N</sub> be the Fourier multiplier 𝗁(D/N) for 1 ≤ N < ∞, and 𝖧<sub>∞</sub> = 1. For 1 ≤ N ≤ ∞ consider 2πL-periodic solutions of*
```math
i\partial_tu=𝖧_N\big(-\partial_x^2u+|u|^{p-1}u\big)-(1-𝖧_N)u .\qquad(\mathrm{NLS}_N)
```
*(For N = ∞ this is (NLS). For N < ∞, v = e<sup>−it</sup> u solves i∂<sub>t</sub> v = 𝖧<sub>N</sub> ∇𝖥(v), where $`𝖥(v)=\int(\frac12|v|^2+\frac12|v_x|^2+\frac1{p+1}|v|^{p+1})`$ is the exponent of the Gibbs measure.)*

*(a) Let p > 1, L ∈ 2<sup>ℕ<sub>0</sub></sup>, 1 ≤ N ≤ ∞. For μ<sub>L</sub>-almost every φ there is a unique solution u ∈ C(ℝ×𝕋<sub>L</sub>) of (NLS<sub>N</sub>) with u(0) = φ, and if Law(φ) = μ<sub>L</sub>, then Law(u(t)) = μ<sub>L</sub> for all t.*

*(b) Let 1 < p ≤ 6, L<sub>n</sub> ∈ 2<sup>ℕ<sub>0</sub></sup>, L<sub>n</sub> → ∞, N<sub>n</sub> ∈ [1,∞], N<sub>n</sub> → ∞, Law(φ<sub>n</sub>) = μ<sub>L<sub>n</sub></sub>, and let φ<sub>n</sub> → φ in probability, locally uniformly. Let u<sub>n</sub> be the 2πL<sub>n</sub>-periodic solution of (NLS<sub>N<sub>n</sub></sub>) with u<sub>n</sub>(0) = φ<sub>n</sub>. Then u<sub>n</sub>(t,x) → (S<sub>t</sub> φ)(x) in probability, locally uniformly in (t,x) ∈ ℝ×ℝ.*

The last two theorems hold for all powers. We call a random element u of C(ℝ×ℝ; ℂ), on any probability space, a *random invariant solution* if it is almost surely a solution of (NLS) and satisfies (0.6) (only the laws at fixed times are invariant; it is not assumed that the process u is stationary). Such solutions exist for every p > 1 (steps "Tightness" and "Limits" in the proof of Corollary G'). We say that *the invariant dynamics is unique for p* if there is a Borel map Ψ: C(ℝ) → C(ℝ×ℝ) such that u = Ψ(u(0)) almost surely for every random invariant solution u. By Theorem F' this is the case for 1 < p ≤ 6, with Ψ(φ)(t) = S<sub>t</sub> φ on Σ.

**Theorem H' (one good solution is enough; all p > 1).** *Let p > 1 and $`\beta_p=\max(0,\frac{p-5}{p+3})`$, so β<sub>p</sub> < 1.*

*(H1) Let u ∈ 𝒴<sub>p</sub> and v ∈ C(ℝ×ℝ; ℂ) be solutions of (NLS). Suppose that v satisfies (X1), and that for every T ≥ 1 there is A with*
```math
|u(t,x)|+|v(t,x)|\le A\log(2+|x|)^{\frac2{p-1}}\qquad(|t|\le T,\ x\inℝ).\qquad(0.7)
```
*If u(t<sub>0</sub>) = v(t<sub>0</sub>) for some t<sub>0</sub> ∈ ℝ, then u = v. In particular, for 1 < p ≤ 6 and μ-almost every φ the function S<sub>t</sub> φ is the only solution v of (NLS) with v(0) = φ that satisfies (X1) and $`|v(t,x)|\le A_T\log(2+|x|)^{\frac2{p-1}}`$ for |t| ≤ T, T ≥ 1. (For p ≤ 5 the second condition follows from (X1).)*

*(H2) If the invariant dynamics is unique for p, then S<sub>t</sub> φ := Ψ(φ)(t) preserves μ, for all s, t ∈ ℝ we have S<sub>t+s</sub> φ = S<sub>t</sub> S<sub>s</sub> φ for μ-almost every φ, and the conclusion of Corollary G' (b) holds for this p. If the invariant dynamics is not unique for p, then for every random invariant solution u, almost surely, for all t<sub>0</sub> ∈ ℝ, τ ∈ (0,1] and M ≥ 1*
```math
\sum_{j\in J}j^{-\beta_p}<\infty,\qquad\text{where}\quad J=\{j\ge2:\ 𝒢_{2^j}(u;[t_0,t_0+\tau])\le M\log2^j\} .\qquad(0.8)
```

*(H3) Let Law(u<sub>L</sub>(0)) = μ<sub>L</sub>. If there are τ ∈ (0,1] and M ≥ 1 such that (with dyadic R)*
```math
\liminf_{R\to\infty}\ \liminf_{L\to\infty}\ ℙ\big(𝒢_R(u_L;[0,\tau])\le M\log R\big)>0,\qquad(0.9)
```
*then the invariant dynamics is unique for p.*

In Theorem C' the bound for the chain functional is needed for both solutions, with the constant γ/4 and with a probability close to 1. By (H1) a bound for one of the two solutions is sufficient, and by (H3) the constant is arbitrary and the probability only has to stay away from 0. (0.8) implies #(J∩[1,n]) ≤ C(u,t<sub>0</sub>,τ,M) n<sup>β<sub>p</sub></sup> for all n. So if uniqueness should fail for some p > 6, then for every invariant solution, almost surely, 𝒢<sub>R</sub>(u; [t<sub>0</sub>,t<sub>0</sub>+τ])/log R → ∞ as R = 2<sup>j</sup> → ∞ outside a set of numbers j of density 0 (let J<sub>M</sub> be the set in (0.8) for M ∈ ℕ; these sets increase with M and have density 0; choose n<sub>1</sub> < n<sub>2</sub> < … with #(J<sub>M</sub>∩[1,n]) ≤ n/M for all n ≥ n<sub>M</sub> and take ⋃<sub>M</sub> (J<sub>M</sub>∩[n<sub>M</sub>,n<sub>M+1</sub>)) as the exceptional set), however small τ is: at almost all dyadic scales R there are chains of peaks in |x| ≤ R<sup>2</sup> along which the time integral of G<sub>R</sub>[u] is much larger than log R.

**Theorem I' (regularised equations on the whole line; all p > 1).** *Let p > 1, 1 ≤ N < ∞. By a solution of (NLS<sub>N</sub>) on ℝ×ℝ we mean a continuous function that is polynomially bounded in x, locally uniformly in t, and solves (NLS<sub>N</sub>), where 𝖧<sub>N</sub> is the convolution with the Schwartz function κ<sub>N</sub> that has the Fourier transform 𝗁(·/N).*

*(I1) For μ-almost every φ there is exactly one solution u of (NLS<sub>N</sub>) on ℝ×ℝ with u(0) = φ such that for every T ≥ 1 there is A with*
```math
|u(t,x)|^2+\int_x^{x+1}|u(t,y)|^{p+1}dy\le A\log(2+|x|)\qquad(|t|\le T,\ x\inℝ).\qquad(0.10)
```
*With S<sup>(N)</sup><sub>t</sub> φ := u(t) we get Borel maps on a Borel set Σ<sub>N</sub>, μ(Σ<sub>N</sub>) = 1, that satisfy S<sup>(N)</sup><sub>t+s</sub> = S<sup>(N)</sup><sub>t</sub> S<sup>(N)</sup><sub>s</sub> and preserve μ. Every random solution u of (NLS<sub>N</sub>) on ℝ×ℝ with (0.6) is given by u(t) = S<sup>(N)</sup><sub>t</sub> u(0), almost surely.*

*(I2) Let φ<sub>L</sub>, φ be as in Theorem A', with (0.1), let u<sub>L,N</sub> be the 2πL-periodic solution of (NLS<sub>N</sub>) with u<sub>L,N</sub>(0) = φ<sub>L</sub>, and let $`0<b<\min(\frac12,\frac2{p-1})`$, T ≥ 1. There are C′, η′ > 0, independent of L and N, such that for all L ∈ 2<sup>ℕ<sub>0</sub></sup> and all N with 1 ≤ N ≤ (log(2+L))<sup>b</sup>*
```math
ℙ\Big(\sup_{|t|\le T,\,|x|\le L^{\eta'}}|u_{L,N}(t,x)-(S^{(N)}_t\varphi)(x)|>L^{-\eta'}\Big)\le C'L^{-\eta'} .
```

*(I3) Let Law(φ) = μ, N<sub>n</sub> < ∞ and N<sub>n</sub> → ∞. The laws of S<sup>(N<sub>n</sub>)</sup> φ on C(ℝ×ℝ) are tight, and every limit in law is the law of a random invariant solution of (NLS). If the invariant dynamics is unique for p (for example if 1 < p ≤ 6), then S<sup>(N<sub>n</sub>)</sup><sub>t</sub> φ → S<sub>t</sub> φ in probability, locally uniformly in (t,x).*

So for every power and every fixed N the limit L → ∞ exists and is unique, with a rate that is uniform for N ≤ (log(2+L))<sup>b</sup>. For p > 6 limits for N → ∞ exist along subsequences and are random invariant solutions, by (I3); for this regularisation only their uniqueness is open. (Convergence of S<sup>(N)</sup> φ for N → ∞ would not by itself imply the convergence of u<sub>L</sub> or the uniqueness of the invariant dynamics.) Theorem I' is much easier than the other theorems: only averages of |u|<sup>p−1</sup> over intervals of length 1/N enter, and these are controlled by the energy.

**Idea.** (1) *Criterion.* The difference w of two solutions satisfies iw<sub>t</sub>+w<sub>xx</sub> = aw+bw̄, a real, |b| ≲ |u<sub>1</sub>|<sup>p−1</sup>+|u<sub>2</sub>|<sup>p−1</sup>; only bw̄ produces growth, and only at frequencies below a power of Λ. We use the weight e<sup>−ϕ</sup>, where ϕ(t,x) is the largest growth that can be collected along a path which ends in x at time t. By construction ∂<sub>t</sub> ϕ ≥ 2|b| and |ϕ(t,x)−ϕ(t,x′)| ≤ κ<sub>0</sub> log(1+|x−x′|/D<sub>1</sub>). The logarithmic modulus is weak enough to be compatible with the frequency localisation at all scales: for the piece of w at frequency N we regularise ϕ at the scale N, which changes it by at most κ<sub>0</sub> log(N/D<sub>1</sub>), while the coupling between the frequencies has a gain N<sup>−γ/2+</sup>. So the only loss is the factor exp(𝒢<sub>R</sub>) ≤ R<sup>γ/4</sup> in a time step of length τ, against the size R<sup>−γ+</sup> of the error terms. After each step we pass from R to about R<sup>1/2</sup>, as in BS; so any fixed number of steps is possible.

(2) *One solution, 5 ≤ p ≤ 6.* A path that is not too expensive visits few cells. We use a localised interaction Morawetz estimate in cells whose length depends on the place: at a place where the density of |u|<sup>2</sup> is small at the smallest scale, a cell of the smallest length is used; otherwise we go to the first scale at which the density is small. There are few cells of the second kind, because a large density costs potential energy and the mass in a cell changes slowly. The truncation frequency is proportional to the length of the cell. The energy of the Gibbs measure below this frequency in all visited cells may be much larger than Λ; but the *excess* over the typical value, summed over any admissible family of visited cells (a family that is not too large and can be visited along a path of moderate cost, see Section 3), is at most CΛ at all times, and the typical part is harmless as long as p ≤ 6.

(3) *Uniqueness.* The proof in (2) uses the equation and the laws of u(t) at fixed times only. So it applies to every solution as in Theorem F', and puts it into the class 𝒴<sub>p</sub>, in which (D1) holds.

(4) *One good solution.* Let w = u−v, w(0) = 0. As long as |w| is very small for |x| ≤ X, the chain functionals of u and v differ by at most a constant, and nothing has to be known about the chain functional of v. At a good scale of u the criterion then improves the bound for w to |w| ≤ X<sup>−c</sup> for |x| ≤ X/2. So w remains small for |x| ≤ X/4 for a further time c(log X)<sup>−β</sup>, by the trivial bound |u|<sup>p−1</sup>+|v|<sup>p−1</sup> ≤ A(log X)<sup>1+β</sup>. The good scales X = 4<sup>j</sup>, used in decreasing order, give together the time c ∑<sub>j</sub> j<sup>−β</sup>, which is infinite if β < 1 and the good scales have positive density. The set of data for which this works is invariant under translations, and μ is ergodic; so positive probability is enough. The constant does not matter either: if 𝒢<sub>R</sub> ≤ M log R on a time interval, then $`𝒢_R\le\frac\gamma4\log R`$ on one of n ≈ 5M/γ parts of it.

**Conventions.** As in [V3]: C, c > 0 depend only on p, T and on the small parameter δ and may change from line to line, Λ = log R, ℒ(x) = log(R+|x|). P<sub>≤N</sub> has the symbol ρ(ξ/N), ρ ∈ C<sub>c</sub><sup>∞</sup> even, 0 ≤ ρ ≤ 1, ρ = 1 on [−1,1], ρ = 0 outside [−9/8,9/8] (we use P<sub>≤N</sub> for all real N > 0); P<sub>>N</sub> = 1−P<sub>≤N</sub>; P<sub>N</sub> = P<sub>≤N</sub>−P<sub>≤N/2</sub>. The kernel k<sub>N</sub> of P<sub>≤N</sub> satisfies $`|\partial_z^jk_N(z)|\le C_{D,j}N^{1+j}(1+N|z|)^{-D}`$ for all D. ℒ(y) ≤ CΛ(1+|x−y|) if |x| ≤ 4R<sup>2</sup>. ‖f‖<sub>ϖ</sub><sup>2</sup> = ∫|f|<sup>2</sup>ϖ dx.

---

## 1. What is used from [V3]

**(V0)** ([V3] Lemma 0) For p > 1 and μ<sub>L</sub>-almost every φ there is a unique solution u ∈ C(ℝ×𝕋<sub>L</sub>) of (NLS) with u(0) = φ, and if Law(φ) = μ<sub>L</sub> then Law(u(t)) = μ<sub>L</sub> for all t ∈ ℝ.

**(V1)** ([V3] Lemma 1) *Let p > 1. There are β<sub>0</sub> ∈ (0,1), C<sub>1</sub>, depending only on p, such that for all dyadic L′ ≥ 1, K ≥ 1 and measurable χ: 𝕋<sub>L′</sub> → [0,1]*
```math
𝔼_{\mu_{L'}}\exp(\beta_0Q)\le\exp(C_1K|\{\chi\ne0\}|),\qquad Q(\varphi)=\int_{𝕋_{L'}}\chi\big(|\partial_xP_{\le K}\varphi|^2+K^2|P_{>K}\varphi|^2+|\varphi|^{p+1}\big)dx .
```

**(V2)** ([V3] Lemma 2) *Let p > 1, T ≥ 1, 0 < δ ≤ γ/1000. There is A<sub>0</sub> = A<sub>0</sub>(p,T,δ) such that for all large dyadic R and every 2πL′-periodic solution u with Law(u(0)) = μ<sub>L′</sub>, L′ ≥ 4R<sup>2</sup>, the following holds with probability at least 1−CR<sup>−10</sup>:*

* (G1) $`|u(t,x)|\le A_0ℒ(x)^{\frac2{p+3}}`$ for all (t,x) ∈ [0,T]×ℝ.
* (G2) For t, t′ ∈ [0,T], x, y ∈ ℝ, |x−y| ≤ 1, |t−t′| ≤ 1: $`|u(t,x)-u(t,y)|\le A_0ℒ(x)^{\frac12}|x-y|^{\frac12-\delta}`$, $`|u(t,x)-u(t',x)|\le A_0ℒ(x)^{\frac12}|t-t'|^{\frac15}`$.

(G1) and (G2) imply $`|P_{>N}u(t,x)|\le CN^{-\frac12+\delta}ℒ(x)^{\frac12}`$ for dyadic N ≥ 1 ([V3] (2.1)); the same proof works for real N ≥ 1.
(G1) rests on BS Prop. 4.1, (G2) on BS Prop. 4.2, (V1) on the Brascamp-Lieb inequality (BS Lemma 3.9).

**(V3)** ([V3] Lemma 5) *Let c be an interval of length ℓ, f ∈ C<sup>1</sup>(c̄), 𝗆 = max<sub>c̄</sub> |f| and $`\ell\ge2𝗆^{-\frac{p-1}2}`$. Then
$`\int_c(|f_x|^2+|f|^{p+1})\ge c_0𝗆^{\frac{p+3}2}`$ and $`\int_c\big((\partial_x|f|^2)^2+|f|^{p+3}\big)\ge c_0𝗆^{\frac{p+7}2}`$ with c<sub>0</sub> = c<sub>0</sub>(p) > 0.*

**(V4)** ([V3] Lemma 7, Schur test) *Let λ > 0, m ≥ 0, ϖ > 0 with ϖ(x) ≤ C<sub>0</sub>(1+λ|x−y|)<sup>m</sup> ϖ(y), and |k(z)| ≤ λ(1+λ|z|)<sup>−m−2</sup>. Then ‖k\*f‖<sub>ϖ</sub> ≤ 4C<sub>0</sub><sup>1/2</sup>‖f‖<sub>ϖ</sub>.*

**(V5)** ([V3] (4.1)-(4.5)) *Two solutions.* Let p > 1, 0 < δ ≤ γ/1000, A<sub>0</sub> ≥ 1, let u<sub>1</sub>, u<sub>2</sub> ∈ C([0,T]×ℝ) be solutions of (NLS) with
```math
|u_i(t,x)|\le A_0ℒ(x)^{\frac12},\quad|u_i(t,x)-u_i(t,y)|\le A_0ℒ(x)^{\frac12}|x-y|^{\frac12-\delta},\quad|u_i(t,x)-u_i(t',x)|\le A_0ℒ(x)^{\frac12}|t-t'|^{\frac15}\qquad(1.1)
```
for |x−y| ≤ 1, |t−t′| ≤ 1, and w = u<sub>1</sub>−u<sub>2</sub>. Then iw<sub>t</sub>+w<sub>xx</sub> = aw+bw̄ with real a and
```math
|w|\le Cℒ,\quad|P_{>N}w|\le CN^{-\frac12+\delta}ℒ^{\frac12},\quad|a|+|b|\le Cℒ^p,\quad|b|\le p(|u_1|^{p-1}+|u_2|^{p-1}),\qquad(1.2)
```
```math
|a(t,x)-a(t,y)|+|b(t,x)-b(t,y)|\le C\log(R+|x|+|y|)^p|x-y|^{\gamma_1},\quad|b(t,x)-b(t',x)|\le Cℒ(x)^p|t-t'|^{\frac\gamma5},\quad|P_{>N}a|+|P_{>N}b|\le CN^{-\gamma_1}ℒ^p,\qquad(1.3)
```
where γ<sub>1</sub> = γ(½−δ) ≥ 0.499 γ and N ≥ 1. Moreover, if f is a solution of (NLS) that grows at most polynomially in x, locally uniformly in t, or f = w, then P<sub>≤N</sub> f and ∂<sub>x</sub> P<sub>≤N</sub> f are smooth in x and C<sup>1</sup> in t, and the equation for P<sub>≤N</sub> f holds pointwise. ([V3], after (4.5), states this for growth like a power of log|x|. In general, let i f<sub>t</sub> + f<sub>xx</sub> = h with f, h continuous and of polynomial growth. Testing with χ(t) ∂<sub>x</sub><sup>j</sup> k<sub>N</sub>(x−y), which is a Schwartz function of y, gives $`\partial_t\partial_x^jP_{\le N}f=i\partial_x^{j+2}P_{\le N}f-i\partial_x^jP_{\le N}h`$ in the sense of distributions in t, and the right side is continuous.)

**(V6)** (weight) σ(x) = (1+x<sup>2</sup>/R<sup>2</sup>)<sup>−5</sup>; |σ′| ≤ CR<sup>−1</sup>σ, |σ″| ≤ CR<sup>−2</sup>σ, σ(x) ≤ C(1+|x−y|/R)<sup>10</sup>σ(y), ∫σℒ<sup>m</sup> ≤ C<sub>m</sub> RΛ<sup>m</sup>, ∫<sub>|x|>R<sup>2</sup></sub> σℒ<sup>m</sup> ≤ C<sub>m</sub> R<sup>−7</sup>.

---

## 2. The chain functional and the criterion

**Elementary properties of 𝒢<sub>R</sub>.**

(i) If [t<sub>1</sub>,t<sub>2</sub>] ⊂ [t<sub>1</sub>′,t<sub>2</sub>′], then 𝒢<sub>R</sub>(u; [t<sub>1</sub>,t<sub>2</sub>]) ≤ 𝒢<sub>R</sub>(u; [t<sub>1</sub>′,t<sub>2</sub>′]) (extend a path by constants). (ii) $`𝒢_R(u;[t_1,t_3])\le𝒢_R(u;[t_1,t_2])+𝒢_R(u;[t_2,t_3])`$ (restrict a path). (iii) If |u|, |u′| ≤ M and |u−u′| ≤ ϵ on [t<sub>1</sub>,t<sub>2</sub>]×[−R<sup>2</sup>,R<sup>2</sup>], then $`|𝒢_R(u;[t_1,t_2])-𝒢_R(u';[t_1,t_2])|\le4p(t_2-t_1)\sup\{||z|^{p-1}-|z'|^{p-1}|:|z|,|z'|\le M,|z-z'|\le\epsilon\}`$. So 𝒢<sub>R</sub>(·; [t<sub>1</sub>,t<sub>2</sub>]) is a continuous function on C([t<sub>1</sub>,t<sub>2</sub>]×ℝ) with the locally uniform topology; in particular it is measurable. (iv) With $`\tilde u(t,x)=\overline{u(-t,x)}`$ we have $`𝒢_R(\tilde u;[-t_2,-t_1])=𝒢_R(u;[t_1,t_2])`$ (reverse the path).

**Remark (the criterion of [V3] is a special case).** Suppose that (0.5) of [V3] holds for u on [0,T\]: $`\int_J\sup_{|x-x_0|\le D_0}|u|^{p-1}\le\Gamma_0`$ for all intervals J ⊂ [0,T], |J| ≤ θ, |x<sub>0</sub>| ≤ 2R<sup>2</sup>, where log D<sub>0</sub>/log Λ → ∞, Γ<sub>0</sub>/log D<sub>0</sub> → 0, (1+Γ<sub>0</sub>)/(θΛ) → 0, D<sub>0</sub> ≤ R. (For |x<sub>0</sub>| > 2R<sup>2</sup> the integral with the additional restriction |x| ≤ R<sup>2</sup> is 0.) Cut [0,T] into at most (T+1)/θ intervals J, and the restriction of a path to J into pieces: a new piece begins as soon as the distance to the first point of the current piece exceeds D<sub>0</sub>/2. Each piece gives at most 4pΓ<sub>0</sub> (note D<sub>1</sub> ≤ D<sub>0</sub>/2 for large R), and each new piece costs at least $`\kappa_0\log(1+\frac{D_0}{2D_1})\ge\frac{\kappa_0}2\log D_0\ge4p\Gamma_0`$ for large R (triangle inequality and log(1+a+b) ≤ log(1+a)+log(1+b)). So 𝒢<sub>R</sub>(u; [0,T]) ≤ 4pΓ<sub>0</sub>(T+1)/θ = o(log R).

**Proposition 1 (difference estimate).** *Let p > 1, and let 𝒢<sub>R</sub> and D<sub>1</sub> be formed with a fixed number C<sub>♯</sub> ≥ 12p/γ that depends only on p. Let 0 < δ ≤ γ/1000, A<sub>0</sub> ≥ 1. There are C<sub>\*</sub>, R<sub>0</sub>, depending only on p, δ, A<sub>0</sub>, such that for all dyadic R ≥ R<sub>0</sub>, all T > 0 and all pairs of solutions u<sub>1</sub>, u<sub>2</sub> on [0,T]×ℝ with (1.1)*
```math
\sup_{0\le t\le T}\|P_{\le R}w(t)\|_\sigma^2\le\Lambda^3\exp\Big(C_*T+\tfrac12𝒢_R(u_1;[0,T])+\tfrac12𝒢_R(u_2;[0,T])\Big)\Big(\|w(0)\|_\sigma^2+R^{-\gamma+7\delta}\Big).
```

*Proof.* Constants C depend on p, δ, A<sub>0</sub>; constants C′ in exponents of Λ depend only on p. Put N<sub>0</sub> = D<sub>1</sub> and 𝒩 = {N<sub>0</sub>,2N<sub>0</sub>,4N<sub>0</sub>,…,R}, #𝒩 ≤ 2Λ. Let Q<sub>N<sub>0</sub></sub> = P<sub>≤N<sub>0</sub></sub>, Q<sub>N</sub> = P<sub>N</sub> for N ∈ 𝒩, N > N<sub>0</sub>, and
```math
w_N=Q_Nw\quad(N\in𝒩),\qquad w_>=P_{>R}w,\qquad w=\sum_{N\in𝒩}w_N+w_> .
```

*(a) The growth function.* Let $`B(t,x)=2\sup\{|b(t,y)|:|y-x|\le D_1,|y|\le R^2\}`$. It is bounded by CΛ<sup>p</sup>, upper semicontinuous in x, and continuous in t uniformly in x. Let
```math
\phi(t,x)=\sup\Big\{\int_0^tB(s,y(s))ds-\mathrm{cost}(y):\ y\text{ a path on }[0,t]\text{ with last value }y_n=x\Big\}.
```
Then for 0 ≤ t ≤ t′ ≤ T, x, x′ ∈ ℝ:

* (ϕ1) ϕ(0,·) = 0, ϕ ≥ 0, and |ϕ(t,x)−ϕ(t,x′)| ≤ κ<sub>0</sub> log(1+|x−x′|/D<sub>1</sub>): add to a path that ends in x′ a degenerate last interval with the value x.
* (ϕ2) $`\phi(t,x)+\int_t^{t'}B(s,x)ds\le\phi(t',x)\le\phi(t,x)+C\Lambda^p(t'-t)`$. The first inequality: continue a path by the constant x. The second: from a path (s<sub>i</sub>,y<sub>i</sub>) on [0,t′] with last value x we get the path (min(s<sub>i</sub>,t),y<sub>i</sub>) on [0,t] with last value x and the same cost.
* (ϕ3) $`\sup_x\phi(t,x)\le\frac12𝒢_R(u_1;[0,T])+\frac12𝒢_R(u_2;[0,T])`$, because B ≤ 2p(G<sub>R</sub>[u<sub>1</sub>]+G<sub>R</sub>[u<sub>2</sub>]) by (1.2), so that $`\int B-\mathrm{cost}\le\sum_{i=1,2}\frac12(\int4pG_R[u_i]-\mathrm{cost})`$.

*(b) Regularisation at scale N.* For N ∈ 𝒩 let $`\phi^{(N)}(t,x)=\sup_{z\inℝ}\big[\phi(t,z)-\kappa_0\log(1+\tfrac{|x-z|}N)\big]`$ and ϕ<sub>N</sub> = ψ<sub>N</sub>\*ϕ<sup>(N)</sup>, where ψ<sub>N</sub> = N<sup>−1</sup>ψ(·/N), ψ ∈ C<sub>c</sub><sup>∞</sup>(−1,1), ψ ≥ 0, ∫ψ = 1. By subadditivity of a ↦ log(1+a), $`|\phi^{(N)}(t,x)-\phi^{(N)}(t,x')|\le\kappa_0\log(1+|x-x'|/N)`$. By (ϕ1), ϕ<sup>(N<sub>0</sub>)</sup> = ϕ. For N ≤ N′ in 𝒩 we have $`\log(1+\frac{a}{N'})\le\log(1+\frac aN)\le\log(1+\frac a{N'})+\log\frac{N'}N`$, hence $`\phi^{(N)}\le\phi^{(N')}\le\phi^{(N)}+\kappa_0\log\frac{N'}N`$. As |ϕ<sub>N</sub>−ϕ<sup>(N)</sup>| ≤ κ<sub>0</sub> log 2 ≤ 1,
```math
\phi_N-2\le\phi_{N'}\le\phi_N+\kappa_0\log\tfrac{N'}N+2\qquad(N\le N'),\qquad\sup_x\phi_N(t,x)\le1+\sup_x\phi(t,x).\qquad(2.1)
```
Since ∫∂<sup>j</sup> ψ<sub>N</sub> = 0, $`|\partial_x^j\phi_N(t,x)|=|\int\partial_x^j\psi_N(x-z)(\phi^{(N)}(t,z)-\phi^{(N)}(t,x))dz|\le C_jN^{-j}`$ for j ≥ 1. By (ϕ2), 0 ≤ ϕ<sup>(N)</sup>(t′,x)−ϕ<sup>(N)</sup>(t,x) ≤ CΛ<sup>p</sup>(t′−t). So ϕ<sub>N</sub> is Lipschitz in t. By Fubini's theorem, for almost every t the derivative ∂<sub>t</sub> ϕ<sup>(N)</sup>(t,z) exists for almost every z; for these t, ∂<sub>t</sub> ϕ<sub>N</sub>(t,x) exists for all x and
```math
0\le\partial_t\phi_N\le C\Lambda^p,\qquad\partial_t\phi_{N_0}(t,x)\ge2|b(t,x)|\ \text{ if }|x|\le R^2.\qquad(2.2)
```
The last inequality: by (ϕ2), $`\phi_{N_0}(t',x)-\phi_{N_0}(t,x)\ge\int\psi_{N_0}(x-z)\int_t^{t'}B(s,z)dsdz`$, and B(s,z) ≥ 2|b(s,x)| if |x−z| ≤ N<sub>0</sub> = D<sub>1</sub> and |x| ≤ R<sup>2</sup>.

*Weights.* ω<sub>N</sub> = σe<sup>−ϕ<sub>N</sub></sup> ≤ σ. For N ∈ 𝒩 (so N ≤ R) we have |∂<sub>x</sub> ω<sub>N</sub>| ≤ CN<sup>−1</sup>ω<sub>N</sub>, |∂<sub>x</sub><sup>2</sup>ω<sub>N</sub>| ≤ CN<sup>−2</sup>ω<sub>N</sub>, $`\omega_N(x)\le C(1+\frac{|x-y|}N)^{11}\omega_N(y)`$. So (V4) holds for ϖ = ω<sub>N</sub> and ϖ = σ and all kernels |k(z)| ≤ Cλ(1+λ|z|)<sup>−20</sup> with λ ≥ 1. By (2.1), for N ≤ N′ in 𝒩,
```math
\|f\|_{\omega_{N'}}\le3\,\|f\|_{\omega_N},\qquad\|f\|_{\omega_N}\le3\,(N'/N)^{\kappa_0/2}\|f\|_{\omega_{N'}}.\qquad(2.3)
```

*(c) Equations and coupling.* Q<sub>N</sub> commutes with complex conjugation, so
```math
i\partial_tw_N+\partial_x^2w_N=aw_N+b\bar w_N+g_N,\qquad g_N=[Q_N,a]w+[Q_N,b]\bar w\qquad(N\in𝒩).\qquad(2.4)
```
Let s<sub>N</sub>(t) = ‖w<sub>N</sub>(t)‖<sub>ω<sub>N</sub></sub>. **Claim:** for all N ∈ 𝒩, with γ<sub>2</sub> = 0.48 γ,
```math
\|g_N\|_{\omega_N}\le C\Lambda^p\sum_{N'\in𝒩}\max(N,N')^{-\gamma_2}s_{N'}+CR^{-\frac\gamma2+3\delta}.\qquad(2.5)
```
We treat the terms with a; those with b, w̄ are the same. The kernel of Q<sub>N</sub> is bounded by C<sub>D</sub> N(1+N|z|)<sup>−D</sup>.

*Case 1: f = w<sub>N′</sub>, N′ ≤ 4N.* By (1.3), $`|[Q_N,a]f(x)|\le C\int N(1+N|x-y|)^{-D}\log(R+|x|+|y|)^p|x-y|^{\gamma_1}|f(y)|dy`$. For |x| ≤ R<sup>2</sup> the logarithm is ≤ CΛ(1+|x−y|), so by (V4) $`\|1_{|x|\le R^2}[Q_N,a]f\|_{\omega_N}\le C\Lambda^pN^{-\gamma_1}\|f\|_{\omega_N}\le C\Lambda^pN^{-\gamma_1}s_{N'}`$, the last step by (2.3). For |x| > R<sup>2</sup> we use |[Q<sub>N</sub>,a]f| ≤ Cℒ<sup>p+1</sup> and ω<sub>N</sub> ≤ σ and get at most CR<sup>−3</sup>.

*Case 2: f = w<sub>N′</sub>, N′ ≥ 8N.* The Fourier support of w<sub>N′</sub> is in $`\{\frac12N'\le|\xi|\le\frac98N'\}`$ and that of (P<sub>≤N′/8</sub> a)w<sub>N′</sub> in $`\{|\xi|\ge\frac{23}{64}N'\}`$ (tempered distributions; P<sub>≤N′/8</sub> a has compact Fourier support), while Q<sub>N</sub> lives in $`|\xi|\le\frac98N\le\frac9{64}N'`$. So Q<sub>N</sub> w<sub>N′</sub> = 0 and [Q<sub>N</sub>,a]w<sub>N′</sub> = Q<sub>N</sub>((P<sub>>N′/8</sub> a)w<sub>N′</sub>). By (1.3) this is for |x| ≤ R<sup>2</sup> at most $`CN'^{-\gamma_1}\Lambda^p\int N(1+N|x-y|)^{-D}(1+|x-y|)^p|w_{N'}(y)|dy`$, so by (V4) and (2.3) its norm in L<sup>2</sup>(ω<sub>N</sub>) over |x| ≤ R<sup>2</sup> is $`\le C\Lambda^pN'^{-\gamma_1}\|w_{N'}\|_{\omega_N}\le C\Lambda^pN'^{-\gamma_1+\kappa_0/2}s_{N'}\le C\Lambda^pN'^{-\gamma_2}s_{N'}`$; |x| > R<sup>2</sup> contributes at most CR<sup>−3</sup>.

*Case 3: f = w<sub>></sub>.* ‖w<sub>></sub>‖<sub>σ</sub> ≤ CR<sup>−1/2+δ</sup>(RΛ)<sup>1/2</sup> by (1.2) and (V6). If N = R, the estimate of Case 1 with ϖ = σ gives $`C\Lambda^pR^{-\gamma_1}\|w_>\|_\sigma+CR^{-3}\le CR^{-\frac\gamma2+3\delta}`$. If N ≤ R/2, then as in Case 2 (the Fourier support of (P<sub>≤R/8</sub> a)w<sub>></sub> is in $`|\xi|\ge\frac{55}{64}R>\frac98N`$) [Q<sub>N</sub>,a]w<sub>></sub> = Q<sub>N</sub>((P<sub>>R/8</sub> a)w<sub>></sub>), which is ≤ CR<sup>−γ<sub>1</sub>−1/2+δ</sup> ℒ(x)<sup>p+1</sup>, with ‖·‖<sub>σ</sub>≤ CR<sup>−γ/2+3δ</sup>. The errors CR<sup>−3</sup>, at most 2Λ of them, are also ≤ R<sup>−γ/2+3δ</sup>. This proves (2.5).

Since $`\sup_N\sum_{N'\in𝒩}\max(N,N')^{-\gamma_2}\le CN_0^{-\gamma_2/2}`$ (there are 1+log<sub>2</sub>(N/N<sub>0</sub>) elements N′ ≤ N), Schur's test for the symmetric matrix max(N,N′)<sup>−γ<sub>2</sub></sup> gives
```math
\sum_{N\in𝒩}s_N\|g_N\|_{\omega_N}\le C\Lambda^pN_0^{-\gamma_2/2}\sum_Ns_N^2+C\Lambda R^{-\frac\gamma2+3\delta}\Big(\sum_Ns_N^2\Big)^{\frac12},\qquad\sum_N\|g_N\|_{\omega_N}^2\le C\Lambda^{2p}N_0^{-\gamma_2}\sum_Ns_N^2+C\Lambda R^{-\gamma+6\delta}.\qquad(2.6)
```

*(d) The lowest piece.* The functions w<sub>N</sub> are smooth in x and C<sup>1</sup> in t ([V3], after (4.5)); s<sub>N</sub><sup>2</sup> is Lipschitz in t. With $`\partial_t|w_N|^2=-2\partial_x\mathrm{Im}(\bar w_N\partial_xw_N)+2\,\mathrm{Im}(\bar w_N(b\bar w_N+g_N))`$, for a.e. t
```math
\frac d{dt}s_N^2=-\int\partial_t\phi_N\,\omega_N|w_N|^2+2\int\partial_x\omega_N\,\mathrm{Im}(\bar w_N\partial_xw_N)+2\,\mathrm{Im}\!\int\omega_Nb\bar w_N^2+2\,\mathrm{Im}\!\int\omega_N\bar w_Ng_N .\qquad(2.7)
```
Since ∂<sub>x</sub> w<sub>N</sub> = ∂<sub>x</sub> P<sub>≤4N</sub> w<sub>N</sub>, (V4) gives ‖∂<sub>x</sub> w<sub>N</sub>‖<sub>ω<sub>N</sub></sub> ≤ CNs<sub>N</sub>, and with |∂<sub>x</sub> ω<sub>N</sub>| ≤ CN<sup>−1</sup>ω<sub>N</sub> the second term is ≤ Cs<sub>N</sub><sup>2</sup>. For N = N<sub>0</sub> the third term is at most $`\int_{|x|\le R^2}\partial_t\phi_{N_0}\omega_{N_0}|w_{N_0}|^2+CR^{-6}`$ by (2.2) and (V6). So
```math
\frac d{dt}s_{N_0}^2\le Cs_{N_0}^2+2s_{N_0}\|g_{N_0}\|_{\omega_{N_0}}+CR^{-6}.\qquad(2.8)
```

*(e) The other pieces.* For N > N<sub>0</sub> we drop the first term in (2.7), which is ≤ 0, and treat the third by a normal form. Extend b by b(t) = b(0) for t < 0, b(t) = b(T) for t > T. Let s<sub>0</sub> = Λ<sup>−10p/γ</sup> and $`b_\sharp(t,x)=\iint\psi_{s_0}(s)\psi_{s_0}(z)b(t-s,x-z)dsdz`$. By (1.2), (1.3), |b−b<sub>♯</sub>| ≤ C for |x| ≤ R<sup>2</sup> and
$`|b_\sharp|+|\partial_tb_\sharp|+|\partial_xb_\sharp|+|\partial_x^2b_\sharp|\le C\Lambda^{C'}(ℒ/\Lambda)^p`$. So $`2\,\mathrm{Im}\int\omega_Nb\bar w_N^2\le2\,\mathrm{Im}\int\omega_Nb_\sharp\bar w_N^2+Cs_N^2+CR^{-6}`$.
On functions with Fourier support in $`\{\frac N2\le|\xi|\le\frac98N\}`$ let 𝒦 be the multiplier −ξ<sup>−2</sup>; it can be written as convolution with a kernel ≤ C<sub>D</sub> N<sup>−2</sup>N(1+N|z|)<sup>−D</sup>, and ∂<sub>x</sub> 𝒦 with a kernel ≤ C<sub>D</sub> N<sup>−1</sup>N(1+N|z|)<sup>−D</sup>, so ‖𝒦f‖<sub>ω<sub>N</sub></sub> ≤ CN<sup>−2</sup>‖f‖<sub>ω<sub>N</sub></sub>, ‖∂<sub>x</sub> 𝒦f‖<sub>ω<sub>N</sub></sub> ≤ CN<sup>−1</sup>‖f‖<sub>ω<sub>N</sub></sub>. Put
```math
W_N=𝒦\bar w_N\ (\text{so }\partial_x^2W_N=\bar w_N),\qquad f_N=aw_N+b\bar w_N+g_N=Q_N(aw+b\bar w),\qquad X_N(t)=\int\omega_Nb_\sharp\bar w_NW_N\,dx .
```
From ∂<sub>t</sub> w̄<sub>N</sub> = −i∂<sub>x</sub><sup>2</sup>w̄<sub>N</sub> + i f̄<sub>N</sub> we get ∂<sub>t</sub> W<sub>N</sub> = −iw̄<sub>N</sub>+i𝒦f̄<sub>N</sub> and, after two integrations by parts in −i ∫ω<sub>N</sub> b<sub>♯</sub> W<sub>N</sub> ∂<sub>x</sub><sup>2</sup>w̄<sub>N</sub>,
```math
\frac{dX_N}{dt}=-2i\int\omega_Nb_\sharp\bar w_N^2+ℛ_N,
```
```math
ℛ_N=\int\partial_t(\omega_Nb_\sharp)\bar w_NW_N-i\int\big(2(\omega_Nb_\sharp)_x\partial_xW_N+(\omega_Nb_\sharp)_{xx}W_N\big)\bar w_N+i\int\omega_Nb_\sharp\bar f_NW_N+i\int\omega_Nb_\sharp\bar w_N𝒦\bar f_N .
```
|∂<sub>t</sub> ω<sub>N</sub>| ≤ CΛ<sup>p</sup> ω<sub>N</sub> by (2.2), and \|∂<sub>x</sub> ω<sub>N</sub>\|+\|∂<sub>x</sub><sup>2</sup>ω<sub>N</sub>\| ≤ Cω<sub>N</sub>. For \|x\| ≤ R<sup>2</sup> we have \|b<sub>♯</sub>\| ≤ CΛ<sup>p</sup>, \|∂<sub>t</sub> b<sub>♯</sub>\|+\|∂<sub>x</sub> b<sub>♯</sub>\| ≤ Cs<sub>0</sub><sup>−1</sup>Λ<sup>p</sup>, \|∂<sub>x</sub><sup>2</sup>b<sub>♯</sub>\| ≤ Cs<sub>0</sub><sup>−2</sup>Λ<sup>p</sup>. As $`\|f_N\|_{\omega_N}\le C\Lambda^ps_N+\|g_N\|_{\omega_N}+CR^{-3}`$, the two terms with f<sub>N</sub> are at most $`C\Lambda^pN^{-2}s_N\|f_N\|_{\omega_N}+CR^{-5}\le C\Lambda^{2p}N^{-2}s_N^2+CN^{-2}\|g_N\|_{\omega_N}^2+CR^{-5}`$. So
```math
|ℛ_N|\le C\big(\Lambda^{\frac{10p}\gamma+p}N^{-1}+\Lambda^{\frac{20p}\gamma+p}N^{-2}\big)s_N^2+CN^{-2}\|g_N\|_{\omega_N}^2+CR^{-5},\qquad|X_N|\le C\Lambda^pN^{-2}s_N^2+CR^{-5},\qquad(2.9)
```
where the region |x| > R<sup>2</sup> is estimated with (V6). Since Re(−2iz) = 2 Im z, $`2\,\mathrm{Im}\int\omega_Nb_\sharp\bar w_N^2=\frac d{dt}\mathrm{Re}X_N-\mathrm{Re}\,ℛ_N`$, and
```math
\frac d{dt}\big(s_N^2-\mathrm{Re}X_N\big)\le Cs_N^2+2s_N\|g_N\|_{\omega_N}+|ℛ_N|+CR^{-6}\qquad(N>N_0).\qquad(2.10)
```

*(f) Gronwall.* Let $`ℰ(t)=\sum_{N\in𝒩}s_N^2-\sum_{N>N_0}\mathrm{Re}X_N+R^{-\gamma+7\delta}`$ and 𝒮<sup>2</sup> = ∑<sub>N</sub> s<sub>N</sub><sup>2</sup> + R<sup>−γ+7δ</sup>. All exponents C′ of Λ above depend only on p. As C<sub>♯</sub> ≥ 12p/γ, all these terms have a factor ≤ ⅛ if R ≥ R<sub>0</sub>(p,δ,A<sub>0</sub>) (recall N<sub>0</sub> = D<sub>1</sub> ≥ ½Λ<sup>C<sub>♯</sub></sup>). In detail, the factors are, up to constants C: Λ<sup>p</sup> N<sub>0</sub><sup>−γ<sub>2</sub>/2</sup> from (2.6); Λ<sup>10p/γ+p</sup> N<sub>0</sub><sup>−1</sup>, Λ<sup>20p/γ+p</sup> N<sub>0</sub><sup>−2</sup> and Λ<sup>p</sup> N<sub>0</sub><sup>−2</sup> from (2.9); and Λ<sup>2p</sup> N<sub>0</sub><sup>−2−γ<sub>2</sub></sup> from the term N<sup>−2</sup>‖g<sub>N</sub>‖<sub>ω<sub>N</sub></sub><sup>2</sup> in (2.9) and (2.6). So C<sub>♯</sub> ≥ 12p/γ is sufficient; δ and A<sub>0</sub> influence only C and R<sub>0</sub>. Then (2.9) gives ½𝒮<sup>2</sup> ≤ ℰ ≤ 2𝒮<sup>2</sup>, and summing (2.8), (2.10) with (2.6) gives $`\frac d{dt}ℰ\le C𝒮^2\le Cℰ`$ for a.e. t. So ℰ(t) ≤ e<sup>Ct</sup> ℰ(0). At t = 0 all ϕ<sub>N</sub> = 0, so ℰ(0) ≤ C(Λ‖w(0)‖<sub>σ</sub><sup>2</sup>+R<sup>−γ+7δ</sup>) by (V4). Finally, by Cauchy-Schwarz, (2.1) and (ϕ3),
```math
\|P_{\le R}w(t)\|_\sigma^2\le\#𝒩\sum_N\|w_N\|_\sigma^2\le2\Lambda\sum_Ne^{\sup_x\phi_N(t,x)}s_N^2\le C\Lambda\exp\big(\tfrac12𝒢_R(u_1;[0,T])+\tfrac12𝒢_R(u_2;[0,T])\big)ℰ(t). \qquad\square
```

**Proof of Theorem C' (convergence).** (The statements (D2), (D3) are proved in Section 7.) Let φ<sub>L</sub>, φ be as in Theorem A' with constants C, η; we may assume η ≤ 1. By property (i) we may decrease τ and assume 1/τ ∈ ℕ. Fix T ∈ ℕ, α ∈ [0,½), and put δ = min(γ/1000,¼(½−α)), n = T/τ, I<sub>k</sub> = [(k−1)τ,kτ] for 1 ≤ k ≤ n. For large L let R<sub>(0)</sub> be the largest dyadic number ≤ L<sup>η/8</sup> and, for 1 ≤ k ≤ n, let R<sub>(k)</sub> be the largest dyadic number ≤ R<sub>(k−1)</sub><sup>1/2</sup>. Then
```math
8R_{(0)}^2\le L,\qquad R_{(0)}^2\le(L/2)^\eta,\qquad R_{(k)}^2\le R_{(k-1)}\le4R_{(k)}^2,\qquad R_{(n)}\ge\tfrac14R_{(0)}^{2^{-n}} .
```
The number n does not depend on L, so all R<sub>(k)</sub> are bounded below by a fixed positive power of L. Let Λ<sub>k</sub> = log R<sub>(k)</sub>, σ<sub>k</sub>(x) = (1+x<sup>2</sup>/R<sub>(k)</sub><sup>2</sup>)<sup>−5</sup>; so σ<sub>k</sub> ≤ σ<sub>k−1</sub> ≤ 1. Let w = u<sub>L</sub>−u<sub>L/2</sub>, and let 𝒜<sub>L</sub> be the event that $`\|\varphi_L-\varphi_{L/2}\|_{C^0([-R_{(0)}^2,R_{(0)}^2])}\le2(L/2)^{-\eta}`$ and that for 1 ≤ k ≤ n and for both u = u<sub>L</sub> and u = u<sub>L/2</sub> (G1), (G2) hold with R = R<sub>(k)</sub> on the whole interval [0,T] and
```math
𝒢_{R_{(k)}}(u;I_k)\le\tfrac\gamma4\Lambda_k .
```
By (V0), u<sub>L</sub>(·+(k−1)τ) is a solution whose law at time 0 is μ<sub>L</sub>; so (0.4) can be applied to it. With (V2) and (0.1), ℙ(𝒜<sub>L</sub>) ≥ 1−CL<sup>−η<sub>2</sub></sup> for some η<sub>2</sub> > 0.

*Claim.* On 𝒜<sub>L</sub>, if L is large enough, we have for k = 1, …, n
```math
\|w((k-1)\tau)\|_{\sigma_k}^2\le R_{(k)}^{-\gamma+8\delta},\qquad\sup_{t\in I_k}\|P_{\le R_{(k)}}w(t)\|_{\sigma_k}^2\le R_{(k)}^{-\frac{3\gamma}4+9\delta}.\qquad(2.11)
```
The second inequality follows from the first one by Proposition 1 on the interval I<sub>k</sub> with R = R<sub>(k)</sub>; (1.1) holds by (G1), (G2), and $`\Lambda_k^3\exp(C_*\tau+\frac\gamma4\Lambda_k)\cdot2R_{(k)}^{-\gamma+8\delta}\le R_{(k)}^{-\frac{3\gamma}4+9\delta}`$. For k = 1 the first inequality holds because by (V6)
```math
\|w(0)\|_{\sigma_1}^2\le CR_{(1)}L^{-2\eta}+C\int_{|x|>R_{(1)}^2}\sigma_1\log(R_{(1)}+|x|)^2dx\le CR_{(1)}^{-6}.
```
If (2.11) holds for some k < n, then by (1.2) with R = R<sub>(k)</sub>, log(R<sub>(k)</sub>+|x|) ≤ 3 log(R<sub>(k+1)</sub>+|x|) and (V6)
```math
\|w(k\tau)\|_{\sigma_{k+1}}^2\le2\|P_{\le R_{(k)}}w(k\tau)\|_{\sigma_k}^2+2\|P_{>R_{(k)}}w(k\tau)\|_{\sigma_{k+1}}^2\le2R_{(k)}^{-\frac{3\gamma}4+9\delta}+CR_{(k)}^{-1+2\delta}R_{(k+1)}\Lambda_{k+1} .
```
As R<sub>(k)</sub> ≥ R<sub>(k+1)</sub><sup>2</sup>, the right side is at most $`2R_{(k+1)}^{-\frac{3\gamma}2+18\delta}+CR_{(k+1)}^{-1+4\delta}\Lambda_{k+1}\le R_{(k+1)}^{-\gamma+8\delta}`$, since γ ≤ 1 and 10δ < γ/2. This proves the claim.

Let M be the largest dyadic number ≤ R<sub>(n)</sub><sup>γ/8</sup> and I<sub>M</sub> = [−M,M]. Let t ∈ I<sub>k</sub>. For |x| ≤ 2M, j ∈ {0,1} we have $`|\partial_x^jP_{\le M}w(t,x)|=|\partial_x^jP_{\le M}P_{\le R_{(k)}}w(t,x)|\le CM^{j+\frac12}\|P_{\le R_{(k)}}w(t)\|_{\sigma_k}`$, by σ<sub>k</sub>(y)<sup>−1</sup> ≤ C(1+|x−y|)<sup>10</sup> and the Cauchy-Schwarz inequality. So (2.11) gives $`\|P_{\le M}w(t)\|_{C^\alpha(I_M)}\le CM^{\alpha+\frac12}R_{(n)}^{-\frac{3\gamma}8+5\delta}\le R_{(n)}^{-\frac\gamma5}`$. For dyadic N′ > M the bound (1.2) with R = R<sub>(n)</sub> and Bernstein's inequality (P<sub>N′</sub> w = P<sub>N′</sub> P<sub>>N′/4</sub> w) give $`|\partial_x^jP_{N'}w(t,x)|\le CN'^{j-\frac12+\delta}\Lambda_n^{\frac12}`$ for |x| ≤ 2M, so $`\sum_{N'>M}\|P_{N'}w(t)\|_{C^\alpha(I_M)}\le CM^{\alpha-\frac12+\delta}\Lambda_n^{\frac12}\le M^{-\delta}`$. Hence there is η′ > 0 such that on 𝒜<sub>L</sub>
```math
\sup_{0\le t\le T}\|u_L(t)-u_{L/2}(t)\|_{C^\alpha([-L^{\eta'},L^{\eta'}])}\le L^{-2\eta'}\qquad(L\ge L_0).\qquad(2.12)
```
The rest is as in [V3], Section 5. For negative times use that $`\overline{u_L(-t,x)}`$ is the solution with data $`\overline{\varphi_L}`$, whose law is again μ<sub>L</sub>, and that (0.1) is invariant under conjugation. So (2.12) holds with sup<sub>|t|≤T</sub> on an event of probability ≥ 1−CL<sup>−η<sub>2</sub></sup>. By the Borel-Cantelli lemma, applied for T ∈ ℕ and α = α<sub>m</sub> ↑ ½, there is one event of probability 1 on which u<sub>L</sub> converges in C<sup>0</sup><sub>t</sub> C<sup>α</sup><sub>x</sub>([−T,T]×I) for all T, all α < ½ and all compact I. Let u be the limit there and u = 0 elsewhere. Summing (2.12) over 2L, 4L, … gives (0.2) for L ≥ L<sub>0</sub> after decreasing η′, and an increase of C′ takes care of L < L<sub>0</sub>. By (0.1) and Borel-Cantelli u(0) = lim φ<sub>L</sub> = φ almost surely; |u<sub>L</sub>|<sup>p−1</sup> u<sub>L</sub> → |u|<sup>p−1</sup> u locally uniformly, so u is a solution of (NLS); and $`𝔼\Phi(u(t))=\lim_L𝔼\Phi(u_L(t))=\lim_L\int\Phi d\mu_L=\int\Phi d\mu`$ for bounded continuous Φ: C(ℝ) → ℝ, by (V0). So Law(u(t)) = μ. □

---

## 3. One solution, 5 ≤ p ≤ 6: scaling and the good event

From here to the end of Section 6, 5 ≤ p ≤ 6, T ≥ 1, and δ ∈ (0,10<sup>−3</sup>] is a small *absolute* constant, which is fixed at the end of Section 6. R is a large dyadic number, L′ ∈ 2<sup>ℕ<sub>0</sub></sup>, L′ ≥ 4R<sup>2</sup>, and u is a 2πL′-periodic solution with Law(u(0)) = μ<sub>L′</sub>.

**Scaled variables.** Let $`e_p=\frac{p-5}{2(p-1)}`$, e = max(e<sub>p</sub>,1/34), λ = 1/e, and
```math
E_p=\Lambda^{e_p}\le E:=\Lambda^e,\qquad\nu=\frac{E_p}\Lambda=\Lambda^{-\frac{p+3}{2(p-1)}}\le E^{1-\lambda},\qquad r_0=\Lambda^{-\frac2{p-1}}=E^{-\omega},\quad\omega=\frac{2\lambda}{p-1},
```
```math
V(t,x)=\Lambda^{-\frac1{p-1}}u(\Lambda^{-1}t,\Lambda^{-\frac12}x),\quad t\in[0,\Lambda T];\qquad X_R=\Lambda^{\frac12}R^2,\qquad𝒟=\Lambda^{\frac12}D_1 .
```
V is a solution of (NLS). Note e ∈ [1/34,⅒], λ ∈ [10,34], ω ≥ 4; $`\lambda=\frac{2(p-1)}{p-5}`$ if p ≥ 21/4 and λ = 34 if p ≤ 21/4. (E<sub>p</sub> is the scaled form of the energy Λ = log R, and E = E<sub>p</sub> if p ≥ 21/4; r<sub>0</sub> and νk are the typical values of |V|<sup>2</sup> and of |∂<sub>x</sub> P<sub>≤k</sub> V|<sup>2</sup>. From here to the end of Section 6 the letter e denotes the exponent just defined, not Euler's number.) We use the abbreviations
```math
a=\frac{p-1}{p+1},\qquad h=\frac2{p+1},\qquad a+h=1 .
```

**Scales and cells.** Let d<sub>0</sub> be the smallest number in Λ<sup>−1/2</sup> 2<sup>ℤ</sup> with d<sub>0</sub> ≥ E<sup>15/8</sup>, let 𝗊 be the largest dyadic number ≤ Λ<sup>δ</sup>, d<sub>i</sub> = 𝗊<sup>i</sup> d<sub>0</sub>, and let I<sub>0</sub> be the smallest integer with $`d_{I_0}\ge E^{\frac{p+3}2}\Lambda^{40\delta}`$. So
```math
E^{\frac{15}8}\le d_0\le2E^{\frac{15}8},\qquad\tfrac12\Lambda^\delta< d_i/d_{i-1}\le\Lambda^\delta,\qquad d_{I_0}\le E^{\frac{p+3}2}\Lambda^{41\delta}\le\Lambda^{\frac12},\qquad I_0\le C .
```
A *cell of size* d<sub>i</sub> is an interval c = [md<sub>i</sub>,(m+1)d<sub>i</sub>), m ∈ ℤ; the grids are nested. For 0 ≤ τ ≤ 3 let c<sup>[τ]</sup> = [(m−τ)d<sub>i</sub>,(m+1+τ)d<sub>i</sub>). A cell is *relevant* if c<sup>[3]</sup> ⊂ [−2X<sub>R</sub>,2X<sub>R</sub>]. (This interval is shorter than a period of V.) The parameters
```math
\varrho=E^{-1}\Lambda^{-10\delta},\qquad S=E^{\frac{3p+5}4}\Lambda^{60\delta},\qquad n_{\max}=\Lambda^{1-2\delta}
```
are the density threshold, the length of the time intervals and the maximal number of cells. For a relevant cell c of size d = d<sub>i</sub> and t ∈ [0,ΛT] let
```math
Y_c=\int_{c^{[2]}}\big(|\partial_xP_{\le d}V|^2+d^2|P_{>d}V|^2+|V|^{p+1}\big)dx,\qquad e_c=\big(Y_c-C_2\nu d^2\big)_++\Big(\int_{c^{[2]}}|V|^{p+1}dx-C_2r_0^{\frac{p+1}2}d\Big)_+,\qquad C_2=\frac{25C_1}{\beta_0},
```
with C<sub>1</sub>, β<sub>0</sub> from (V1). So the truncation frequency is k = d, and e<sub>c</sub> is the excess of the energy over a multiple of its typical value.

A set 𝒞 of relevant cells of the same size d<sub>i</sub> is *admissible* if #𝒞 ≤ n<sub>max</sub> and if its elements can be enumerated, c<sub>1</sub>, …, c<sub>n</sub> with left end points z<sub>1</sub>, …, z<sub>n</sub>, such that $`\sum_{j<n}\log(1+|z_{j+1}-z_j|/𝒟)\le\Lambda^{1-\delta}`$ (no condition if n ≤ 1).

**Good event.** Ω<sub>R</sub>(u) is the event that (G1), (G2) and the following (G3') hold:
```math
\text{(G3')}\qquad\sum_{c\in𝒞}e_c(t)\le A_0E_p\qquad\text{for all }t\in[0,\Lambda T],\ 0\le i\le I_0\text{ and all admissible sets }𝒞\text{ of cells of size }d_i .
```

**Lemma 2.** *If A<sub>0</sub> = A<sub>0</sub>(p,T,δ) is large enough, then ℙ(Ω<sub>R</sub>(u)) ≥ 1−CR<sup>−10</sup> for all R ≥ R<sub>0</sub>(p,T,δ).*

*Proof.* (G1), (G2): (V2). For (G3') fix t, i, put d = d<sub>i</sub>, K = dΛ<sup>1/2</sup> ∈ 2<sup>ℕ</sup>, ℓ = dΛ<sup>−1/2</sup> (the unscaled frequency and length; Kℓ = d<sup>2</sup>), and let A be a finite set of relevant cells of size d. The change of variables gives $`Y_c(t)=\nu\int_{\Lambda^{-1/2}c^{[2]}}(|\partial_xP_{\le K}u|^2+K^2|P_{>K}u|^2+|u|^{p+1})(\Lambda^{-1}t,x)dx`$, because |∂<sub>x</sub>·|<sup>2</sup>dx, d<sup>2</sup>|·|<sup>2</sup>dx and |·|<sup>p+1</sup>dx all scale with $`\Lambda^{-\frac2{p-1}-\frac12}=\nu`$. Every point lies in at most 5 of the sets c<sup>[2]</sup>, c ∈ A. By (V0) and (V1) with the indicator function χ of ⋃<sub>c∈A</sub> Λ<sup>−1/2</sup> c<sup>[2]</sup>, with β<sub>1</sub> = β<sub>0</sub>/5,
```math
𝔼\exp\Big(\beta_1\nu^{-1}\sum_{c\in A}Y_c(t)\Big)\le\exp(5C_1K\ell\,\#A)=\exp(\beta_1C_2d^2\,\#A),\quad\text{i.e.}\quad𝔼\prod_{c\in A}\exp\big(\beta_1\nu^{-1}(Y_c-C_2\nu d^2)\big)\le1 .
```
In the same way (V1) with K = 1 gives $`𝔼\prod_{c\in A}\exp(\beta_1\nu^{-1}(\int_{c^{[2]}}|V|^{p+1}-C_2\nu\ell))\le1`$, and $`\nu\ell=\nu\Lambda^{-\frac12}d=r_0^{\frac{p+1}2}d`$. Let 𝒞 be admissible. Since $`\prod_{c\in𝒞}\max(1,x_c)\le\sum_{A\subset𝒞}\prod_{c\in A}x_c`$ for x<sub>c</sub> > 0, we get $`𝔼\exp(\beta_1\nu^{-1}\sum_{𝒞}(Y_c-C_2\nu d^2)_+)\le2^{\#𝒞}`$ and the same for the potential parts, and by Cauchy-Schwarz
```math
𝔼\exp\Big(\tfrac{\beta_1}2\nu^{-1}\sum_{c\in𝒞}e_c(t)\Big)\le2^{n_{\max}},\qquadℙ\Big(\sum_{c\in𝒞}e_c(t)>\tfrac12A_0E_p\Big)\le2^{n_{\max}}\exp\big(-\tfrac{\beta_1}4A_0\Lambda\big).
```
*Number of admissible sets.* For given n ≤ n<sub>max</sub> and i there are at most R<sup>3</sup> choices of z<sub>1</sub>. Let a<sub>j</sub> = ⌈log<sub>2</sub>(1+|z<sub>j+1</sub>−z<sub>j</sub>|/𝒟)⌉. Given z<sub>j</sub> and a<sub>j</sub> there are at most 2<sup>a<sub>j</sub>+1</sup> 𝒟/d<sub>i</sub> + 1 ≤ 2<sup>a<sub>j</sub>+2</sup> 𝒟 choices of z<sub>j+1</sub>, and ∑<sub>j</sub> a<sub>j</sub> ≤ n+2Λ<sup>1−δ</sup> =: A′. There are at most 2<sup>A′+n</sup> sequences (a<sub>j</sub>) with this property. So the number is at most $`R^32^{A'+n}2^{A'}(4𝒟)^n\le R^3\exp(C\Lambda^{1-\delta}+Cn_{\max}\log\Lambda)\le R^4`$, and at most R<sup>5</sup> for all n, i together.

With a union bound over these sets and over the at most TR<sup>200</sup>+1 times t ∈ [0,ΛT]∩ΛR<sup>−200</sup>ℤ, (G3') with ½A<sub>0</sub> holds at all these times with probability ≥ 1−R<sup>−20</sup> if A<sub>0</sub> is large. If |t−t′| ≤ ΛR<sup>−200</sup>, then by (G2) u changes by at most CR<sup>−40</sup>Λ on |x| ≤ 4R<sup>2</sup>, and ∂<sub>x</sub> P<sub>≤K</sub> u, KP<sub>>K</sub> u by at most CKΛR<sup>−40</sup> on |x| ≤ 3R<sup>2</sup>, while they are at most CKΛ there. So the sum in (G3') changes by at most R<sup>−30</sup> ≤ ½A<sub>0</sub>E<sub>p</sub>. □

**Consequences.** A single relevant cell is an admissible set. As $`\nu d_{I_0}^2\le E^{1-\lambda+p+3}\Lambda^{82\delta}=E\,\Lambda^{(p+3)e-1+82\delta}\le E`$ (because (p+3)e ≤ 9/10 and 82δ < ⅒), on Ω<sub>R</sub>(u)
```math
e_c(t)\le A_0E,\qquad Y_c(t)\le CE\qquad\text{for every relevant cell }c\text{ and all }t\in[0,\Lambda T].\qquad(3.1)
```
On [0,ΛT]×[−2X<sub>R</sub>,2X<sub>R</sub>] we have by (G1), (V2) and ℒ ≤ 3Λ, for 0 ≤ i ≤ I<sub>0</sub>,
```math
|V|\le CE^{\frac2{p+3}},\qquad|P_{>d_i}V|\le CE^{\frac12}d_i^{-\frac12}\Lambda^{\frac32\delta}\le\Lambda^{-2\delta}.\qquad(3.2)
```
Indeed $`\frac2{p+3}-\frac1{p-1}=\frac{2e_p}{p+3}`$, and $`\Lambda^{-\frac1{p-1}}(d\Lambda^{\frac12})^{-\frac12+\delta}\Lambda^{\frac12}=E_p^{\frac12}\Lambda^{\frac\delta2}d^{-\frac12+\delta}`$ with d ≤ Λ; the last inequality in (3.2) holds because $`E^{\frac12}d_i^{-\frac12}\le E^{-\frac7{16}}\le\Lambda^{-0.012}`$. For all x ∈ ℝ, |V(t,x)| ≤ C(Λ+log(2+|x|)).

---

## 4. Estimates in one cell

In this section we are on Ω<sub>R</sub>(u), c is a relevant cell of size d ∈ {d<sub>0</sub>,…,d<sub>I<sub>0</sub></sub>}, v = P<sub>≤d</sub> V, and
```math
M_c=\int_{c^{[2]}}|V|^2dx+r_0d,\qquad\hat Y_c=Y_c+\nu d^2,\qquad𝖰_c^{[\tau]}=\int_{c^{[\tau]}}\big((\partial_x|v|^2)^2+|v|^{p+3}\big)dx,\qquad𝖰_c=𝖰_c^{[5/4]} .
```
A quantity is O(Λ<sup>−∞</sup>) if it is ≤ C<sub>m</sub> Λ<sup>−m</sup> for all m. The kernel k<sub>d</sub> decays at the scale d<sup>−1</sup>, and d ≥ E<sup>15/8</sup> ≥ Λ<sup>1/20</sup>; so if τ′−τ is bounded below by a positive constant, the part |x−y| ≥ (τ′−τ)d of ∫k<sub>d</sub>(x−y)f(y)dy, x ∈ c<sup>[τ]</sup>, is O(Λ<sup>−∞</sup>) for functions f that grow at most like a power of Λ+log(2+|y|); the same holds for the kernels ∂<sub>z</sub> k<sub>d</sub>, |z||k<sub>d</sub>(z)| ("tails"). Note r<sub>0</sub>d ≥ Λ<sup>−1</sup>, νd<sup>2</sup> ≥ Λ<sup>−1</sup>.

**Lemma 3.** *For t ∈ [0,ΛT\]:*

(a) *∫<sub>c<sup>[7/4]</sup></sub> |v|<sup>2</sup> ≤ CM<sub>c</sub> and $`\int_{c^{[7/4]}}(|v_x|^2+|v|^{p+1})\le C\hat Y_c\le CE`$;*
(b) *M<sub>c</sub> ≤ C(d<sup>a</sup> e<sub>c</sub><sup>h</sup> + r<sub>0</sub>d) and Ŷ<sub>c</sub> ≤ C(e<sub>c</sub>+νd<sup>2</sup>);*
(c) *sup<sub>c<sup>[τ]</sup></sub> |v|<sup>p−1</sup> ≤ 1+C𝖰<sub>c</sub><sup>[τ]</sup> for 0 ≤ τ ≤ 7/4;*
(d) *iv<sub>t</sub>+v<sub>xx</sub> = |v|<sup>p−1</sup> v + F, F = P<sub>≤d</sub>(|V|<sup>p−1</sup> V) − |v|<sup>p−1</sup> v, and for 0 ≤ τ < τ′ ≤ 7/4*
```math
\|F\|_{L^2(c^{[\tau]})}\le C_{\tau'-\tau}\,d^{-1}\Big(1+\sup_{c^{[\tau']}}|v|^{p-1}\Big)\hat Y_c^{\frac12} .
```

*Proof.* (a) |v|<sup>2</sup> ≤ C|k<sub>d</sub>|\*|V|<sup>2</sup> and |v|<sup>p+1</sup> ≤ C|k<sub>d</sub>|\*|V|<sup>p+1</sup> by Hoelder's inequality; integrate over c<sup>[7/4]</sup>; the tails are absorbed by r<sub>0</sub>d and νd<sup>2</sup>. Ŷ<sub>c</sub> ≤ CE by (3.1). (b) $`\int_{c^{[2]}}|V|^{p+1}\le e_c+C_2r_0^{\frac{p+1}2}d`$, so $`\int_{c^{[2]}}|V|^2\le(5d)^a(e_c+C_2r_0^{\frac{p+1}2}d)^h\le C(d^ae_c^h+r_0d^{a+h})`$. The second part is clear. (c) (V3) on c<sup>[τ]</sup>, whose length is ≥ d ≥ 2: if 𝗆 = max|v| ≥ 1 then $`𝗆^{p-1}\le𝗆^{\frac{p+7}2}\le C𝖰_c^{[\tau]}`$, since p ≤ 9.
(d) The equation is clear. By (3.2) $`\sup_{c^{[\tau']}}|V|^{p-1}\le C(1+\sup_{c^{[\tau']}}|v|^{p-1})`$. Write $`F=P_{\le d}(|V|^{p-1}V-|v|^{p-1}v)-P_{>d}(|v|^{p-1}v)`$. As $`||V|^{p-1}V-|v|^{p-1}v|\le p(|V|+|v|)^{p-1}|P_{>d}V|`$, the first term is in L<sup>2</sup>(c<sup>[τ]</sup>) at most
$`C(1+\sup_{c^{[\tau']}}|v|^{p-1})\|P_{>d}V\|_{L^2(c^{[2]})}+O(\Lambda^{-\infty})`$, and $`\|P_{>d}V\|_{L^2(c^{[2]})}\le d^{-1}Y_c^{1/2}`$. For f = |v|<sup>p−1</sup> v, P<sub>>d</sub> f(x) = ∫k<sub>d</sub>(z)(f(x)−f(x−z))dz and |f<sub>x</sub>| ≤ p|v|<sup>p−1</sup>|v<sub>x</sub>|; by Minkowski's inequality
$`\|P_{>d}f\|_{L^2(c^{[\tau]})}\le\int|z||k_d(z)|dz\,\|f_x\|_{L^2(c^{[\tau']})}+O(\Lambda^{-\infty})\le Cd^{-1}\sup_{c^{[\tau']}}|v|^{p-1}\hat Y_c^{1/2}+O(\Lambda^{-\infty})`$, and O(Λ<sup>−∞</sup>) ≤ d<sup>−1</sup>(νd<sup>2</sup>)<sup>1/2</sup>. □

**Lemma 4 (localized interaction Morawetz estimate).** *Let 0 ≤ τ < τ′ ≤ 7/4, let I = [t<sub>1</sub>,t<sub>2</sub>] ⊂ [0,ΛT], and let M = ∫<sub>c<sup>[τ′]</sup></sub> |v|<sup>2</sup>, $`𝖤=\int_{c^{[\tau']}}(|v_x|^2+|v|^{p+1})`$, ‖F‖ = ‖F‖<sub>L<sup>2</sup>(c<sup>[τ′]</sup>)</sub>. Then, with a constant that depends only on p and τ′−τ,*
```math
\int_I𝖰_c^{[\tau]}dt\le C\sum_{i=1,2}(M^{\frac32}𝖤^{\frac12})(t_i)+C\int_I\Big(\frac{M𝖤}d+\frac{M^{\frac32}𝖤^{\frac12}}{d^2}+\Big(M𝖤^{\frac12}+\frac{M^{\frac32}}d\Big)\|F\|\Big)dt .
```

*Proof.* This is Lemma 4 of [V3] with the term M<sup>2</sup>/d<sup>3</sup> replaced by M<sup>3/2</sup> 𝖤<sup>1/2</sup>/d<sup>2</sup>. The function v is smooth in x, v and v<sub>x</sub> are C<sup>1</sup> in t, and F is C<sup>1</sup> in x. Let ϱ<sub>v</sub> = |v|<sup>2</sup>, j = Im(v̄v<sub>x</sub>), $`\kappa=\frac{2(p-1)}{p+1}`$. The equation gives
```math
\partial_t\varrho_v=-2j_x+2\,\mathrm{Im}(\bar vF),\quad j_t=-\partial_x𝒯+G,\quad𝒯=2|v_x|^2-\tfrac12\partial_x^2\varrho_v+\tfrac{p-1}{p+1}|v|^{p+1},\quad G=2\,\mathrm{Re}(\bar v_xF)-\partial_x\mathrm{Re}(\bar vF).
```
Let ζ ∈ C<sub>c</sub><sup>∞</sup>(c<sup>[τ′]</sup>), 0 ≤ ζ ≤ 1, ζ = 1 on c<sup>[τ]</sup>, |ζ<sup>(m)</sup>| ≤ Cd<sup>−m</sup> (m ≤ 2), and $`ℳ(t)=\iint\mathrm{sgn}(y-x)\zeta(x)\varrho_v(x)\zeta(y)j(y)dxdy`$. Integration by parts gives
```math
\frac{dℳ}{dt}=\int\zeta^2(2\varrho_v𝒯-4j^2)+2\iint\mathrm{sgn}(y-x)\zeta'(x)j(x)\zeta(y)j(y)+\iint\mathrm{sgn}(y-x)\zeta(x)\varrho_v(x)\zeta'(y)𝒯(y)+𝒩,
```
```math
𝒩=2\iint\mathrm{sgn}(y-x)\zeta(x)\mathrm{Im}(\bar vF)(x)\zeta(y)j(y)+\iint\mathrm{sgn}(y-x)\zeta(x)\varrho_v(x)\zeta(y)G(y).
```
As 4ϱ<sub>v</sub>|v<sub>x</sub>|<sup>2</sup> = (∂<sub>x</sub> ϱ<sub>v</sub>)<sup>2</sup>+4j<sup>2</sup>, we have $`2\varrho_v𝒯-4j^2=(\partial_x\varrho_v)^2-\varrho_v\partial_x^2\varrho_v+\kappa|v|^{p+3}`$, hence
```math
\int\zeta^2(2\varrho_v𝒯-4j^2)=\int\zeta^2\big(2(\partial_x\varrho_v)^2+\kappa|v|^{p+3}\big)+\int(\zeta^2)'\varrho_v\,\partial_x\varrho_v .
```
On c<sup>[τ′]</sup>: ∫|j| ≤ M<sup>1/2</sup> 𝖤<sup>1/2</sup>, ∫|∂<sub>x</sub> ϱ<sub>v</sub>| ≤ 2M<sup>1/2</sup> 𝖤<sup>1/2</sup>, sup ϱ<sub>v</sub> ≤ d<sup>−1</sup>M + 2M<sup>1/2</sup> 𝖤<sup>1/2</sup>. So $`|\int(\zeta^2)'\varrho_v\partial_x\varrho_v|\le Cd^{-1}\sup\varrho_v\int|\partial_x\varrho_v|\le C(d^{-2}M^{\frac32}𝖤^{\frac12}+d^{-1}M𝖤)`$.
The second integral in $`\frac{dℳ}{dt}`$ is ≤ Cd<sup>−1</sup>M𝖤. In the third, the parts 2|v<sub>x</sub>|<sup>2</sup> and $`\frac{p-1}{p+1}|v|^{p+1}`$ of 𝒯 contribute at most Cd<sup>−1</sup>M𝖤, and
$`-\frac12\int\mathrm{sgn}(y-x)\zeta'(y)\partial_y^2\varrho_vdy=\zeta'(x)\partial_x\varrho_v(x)+\frac12\int\mathrm{sgn}(y-x)\zeta''(y)\partial_y\varrho_vdy`$ contributes at most $`Cd^{-1}\sup\varrho_v\int|\partial_x\varrho_v|+Cd^{-2}M\int|\partial_x\varrho_v|\le C(d^{-2}M^{\frac32}𝖤^{\frac12}+d^{-1}M𝖤)`$. The first term of 𝒩 is ≤ 2M<sup>1/2</sup>‖F‖M<sup>1/2</sup> 𝖤<sup>1/2</sup>. In the second,
$`\int\mathrm{sgn}(y-x)\zeta G\,dy=2\int\mathrm{sgn}(y-x)\zeta\,\mathrm{Re}(\bar v_yF)dy+2\zeta(x)\mathrm{Re}(\bar vF)(x)+\int\mathrm{sgn}(y-x)\zeta'\mathrm{Re}(\bar vF)dy`$, which gives at most $`2M𝖤^{\frac12}\|F\|+2\sup\varrho_v\,M^{\frac12}\|F\|+Cd^{-1}M^{\frac32}\|F\|\le C(M𝖤^{\frac12}+d^{-1}M^{\frac32})\|F\|`$. Finally |ℳ| ≤ M·M<sup>1/2</sup> 𝖤<sup>1/2</sup>. Integrate over I. □

**Lemma 5 (one cell).** *Let I ⊂ [0,ΛT] be an interval with M<sub>c</sub>(t) ≤ 2ϱd for all t ∈ I, and $`\Phi_c=\frac{M_c\hat Y_c}d+\frac{M_c^{3/2}\hat Y_c^{1/2}}{d^2}`$. Then for large R*
```math
\int_I𝖰_c\,dt\le C\sum_{t\in\partial I}\big(M_c^{\frac32}\hat Y_c^{\frac12}\big)(t)+C\int_I\Phi_c\,dt+|I|\Lambda^{-10}.
```

*Proof.* On I, by (3.1), $`\Phi_c\le C\varrho E+C(\varrho d)^{\frac32}E^{\frac12}d^{-2}\le C\Lambda^{-10\delta}+CE^{-1}\le C\Lambda^{-10\delta}`$. Let n<sub>1</sub> = ⌈2/δ⌉, $`\tau_j=\frac54+\frac j{4n_1}`$ for 0 ≤ j ≤ 2n<sub>1</sub>, so τ<sub>2n<sub>1</sub></sub> = 7/4, and q<sub>j</sub> = ∫<sub>I</sub> 𝖰<sub>c</sub><sup>[τ<sub>j</sub>]</sup> dt. Apply Lemma 4 with (τ,τ′) = (τ<sub>j</sub>,τ<sub>j+1</sub>), Lemma 3(a), and Lemma 3(d),(c) with (τ<sub>j+1</sub>,τ<sub>j+2</sub>): since
$`(M_c\hat Y_c^{\frac12}+d^{-1}M_c^{\frac32})\cdot d^{-1}\hat Y_c^{\frac12}=\Phi_c`$,
```math
q_j\le C𝖠+C\int_I\Phi_c\,𝖰_c^{[\tau_{j+2}]}dt\le C𝖠+C\Lambda^{-10\delta}q_{j+2},\qquad𝖠=\sum_{\partial I}M_c^{\frac32}\hat Y_c^{\frac12}+\int_I\Phi_cdt .
```
After n<sub>1</sub> steps, $`q_0\le2C𝖠+(C\Lambda^{-10\delta})^{n_1}q_{2n_1}`$, and $`q_{2n_1}\le4|I|\sup|v|^2\sup_t\int_{c^{[7/4]}}(|v_x|^2+|v|^{p+1})\le C|I|E^2`$. As Λ<sup>−10δn<sub>1</sub></sup> ≤ Λ<sup>−20</sup>, the last term is ≤ |I|Λ<sup>−10</sup> for large R. (The constant C depends on δ through n<sub>1</sub>. This is harmless: δ is fixed in Lemma 7 by a condition on exponents in which no such constant occurs.) □

---

## 5. Proof of Theorem B' for 5 ≤ p ≤ 6

We are on Ω<sub>R</sub>(u). Let J ⊂ [0,ΛT] be a closed interval with |J| = S, and let y be a path on J in the scaled variables: a finite sequence of values y<sub>1</sub>, …, y<sub>n</sub> ∈ ℝ on consecutive subintervals of J, y(t) = y<sub>i</sub> on the i-th one. Assume
```math
\sum_{i< n}\log\Big(1+\frac{|y_{i+1}-y_i|}{𝒟}\Big)\le\Lambda^{1-2\delta}\qquad(5.1)
```
and put 𝗆(t) = max{|V(t,x)|: |x−y(t)| ≤ 𝒟,|x| ≤ X<sub>R</sub>} (= 0 if there is no such x).

**Proposition 6.** *There is an absolute constant δ ∈ (0,10<sup>−3</sup>] such that on Ω<sub>R</sub>(u), for R ≥ R<sub>0</sub>(p,T,δ) and all J, y as above, ∫<sub>J</sub> 𝗆(t)<sup>p−1</sup> dt ≤ SΛ<sup>−2δ</sup>.*

*Proof.* Let J′ be the set of all t ∈ J that are not end points of the subintervals and satisfy 𝗆(t) ≥ Λ<sup>−δ</sup>. For each t ∈ J′ we fix a maximum point x(t) in the definition of 𝗆(t), and we let c(t) be the cell of size d<sub>0</sub> that contains x(t). 𝒜 = {c(t): t ∈ J′} is a finite set of relevant cells, because y takes finitely many values. For c ∈ 𝒜 and 0 ≤ i ≤ I<sub>0</sub> let c<sub>i</sub> ⊃ c be the cell of size d<sub>i</sub> that contains c; it is relevant.

**Step 1 (few cells are admissible).** *Let 𝒞 be a set of at most n<sub>max</sub> cells of size d<sub>i</sub>, each of which contains a cell of 𝒜. Then 𝒞 is admissible.* For each element of 𝒞 choose a time t ∈ J′ such that c(t) is contained in it (different elements of 𝒞 are disjoint, so they get different times), and enumerate 𝒞 in the order of these times t<sub>1</sub> ≤ t<sub>2</sub> ≤ …. For the left end points, $`|z_{j+1}-z_j|\le|y(t_{j+1})-y(t_j)|+2𝒟+2d_i\le|y(t_{j+1})-y(t_j)|+4𝒟`$. By log(1+a+b) ≤ log(1+a)+log(1+b) and the triangle inequality along the path, $`\sum_j\log(1+|z_{j+1}-z_j|/𝒟)\le\Lambda^{1-2\delta}+n_{\max}\log5\le\Lambda^{1-\delta}`$ for large R.

**Step 2 (classes).** For c ∈ 𝒜 let i(c) be the smallest i ∈ {0,…,I<sub>0</sub>} such that
```math
\int_{c_i^{[2]}}|V(t,x)|^2dx\le\varrho d_i\qquad\text{for all }t\in J .
```
i = I<sub>0</sub> has this property: by Lemma 3(b) and (3.1) the integral is ≤ Cd<sub>I<sub>0</sub></sub><sup>a</sup> E<sup>h</sup> + Cr<sub>0</sub>d<sub>I<sub>0</sub></sub>; here r<sub>0</sub> ≤ E<sup>−4</sup> ≤ ϱΛ<sup>−δ</sup>, and d<sub>I<sub>0</sub></sub><sup>a</sup> E<sup>h</sup> ≤ ϱΛ<sup>−δ</sup> d<sub>I<sub>0</sub></sub> because $`d_{I_0}^h\ge E^{h+1}\Lambda^{40h\delta}=E^h\varrho^{-1}\Lambda^{(40h-10)\delta}`$ (note $`\frac h2(p+3)=1+h`$) and 40h ≥ 80/7 > 11. Let
```math
𝒜_i=\{c\in𝒜:i(c)=i\},\qquad𝒞_i=\{c_i:c\in𝒜_i\}\quad(1\le i\le I_0).
```
So for all t ∈ J, M<sub>c′</sub>(t) ≤ ϱd<sub>i</sub>+r<sub>0</sub>d<sub>i</sub> ≤ 2ϱd<sub>i</sub> if c′ ∈ 𝒞<sub>i</sub>, and M<sub>c</sub>(t) ≤ 2ϱd<sub>0</sub> if c ∈ 𝒜<sub>0</sub>, and Lemma 5 applies to these cells and all subintervals I of J.

**Step 3 (the number of cells in 𝒞<sub>i</sub>, i ≥ 1).** *Claim:*
```math
\#𝒞_i\le C\,E^{\frac32}S\,\varrho^{-\frac{p+2}2}d_{i-1}^{-\frac52},\qquad(5.2)
```
*provided that the right side is ≤ ½n<sub>max</sub>.*
Write d = d<sub>i</sub>, d′ = d<sub>i−1</sub>. Let c′ ∈ 𝒞<sub>i</sub>, c′ = c<sub>i</sub> with c ∈ 𝒜<sub>i</sub>. By definition of the class there is t<sub>0</sub> ∈ J with $`\int_{c_{i-1}^{[2]}}|V(t_0)|^2>\varrho d'`$. Let v = P<sub>≤d</sub> V and let χ ∈ C<sub>c</sub><sup>∞</sup>(c<sub>i−1</sub><sup>[3]</sup>), 0 ≤ χ ≤ 1, χ = 1 on c<sub>i−1</sub><sup>[2]</sup>, |χ′| ≤ 2/d′. For R ≥ R<sub>0</sub>(δ) we have Λ<sup>δ</sup> ≥ 4, so 𝗊 ≥ 4, 3d′ ≤ d and c<sub>i−1</sub><sup>[3]</sup> ⊂ c′<sup>[1]</sup>. Let 𝗇(t) = (∫χ<sup>2</sup>|v|<sup>2</sup>)<sup>1/2</sup>. By (3.1)
```math
𝗇(t_0)^2\ge\tfrac12\varrho d'-\int_{c'^{[2]}}|P_{>d}V|^2\ge\tfrac12\varrho d'-d^{-2}Y_{c'}\ge\tfrac14\varrho d',
```
since d<sup>−2</sup>E ≪ ϱd′ (recall d ≥ d′ ≥ E<sup>15/8</sup>). The equation for v gives $`|\frac d{dt}𝗇^2|\le4\int\chi|\chi'||v||v_x|+2\int\chi^2|v||F|`$, so by Lemma 3 (with τ = 1, τ′ = 5/4)
```math
\Big|\frac{d𝗇}{dt}\Big|\le\frac4{d'}\|v_x\|_{L^2(c'^{[1]})}+\|F\|_{L^2(c'^{[1]})}\le\frac{CE^{\frac12}}{d'}+\frac{CE^{\frac12}}d(1+𝖰_{c'}).\qquad(5.3)
```
(In integrated form; where 𝗇 vanishes use (𝗇<sup>2</sup>+ϵ)<sup>1/2</sup> and let ϵ → 0. The same applies in Step 4.) Let $`\tau_i=c_1d'^{\frac32}\varrho^{\frac12}E^{-\frac12}`$ with a small constant c<sub>1</sub> ≤ 1 (depending on p, T, δ). By the choice of I<sub>0</sub> we have $`d'<E^{\frac{p+3}2}\Lambda^{40\delta}`$, so $`\tau_i\le E^{\frac{3p+9}4-1}\Lambda^{55\delta}=S\Lambda^{-5\delta}<S`$, and there is an interval I ⊂ J with t<sub>0</sub> ∈ I, |I| = τ<sub>i</sub>. By Lemma 5 on subintervals of I, M<sub>c′</sub> ≤ 2ϱd, (3.1) and Φ<sub>c′</sub> ≤ 1, $`\int_I𝖰_{c'}dt\le C(\varrho d)^{\frac32}E^{\frac12}+C|I|`$. So for t ∈ I
```math
|𝗇(t)-𝗇(t_0)|\le\frac{CE^{\frac12}\tau_i}{d'}+\frac{CE}d(\varrho d)^{\frac32}\le Cc_1(\varrho d')^{\frac12}+C\varrho E\Big(\frac d{d'}\Big)^{\frac12}(\varrho d')^{\frac12}\le\tfrac14(\varrho d')^{\frac12},
```
because ϱE(d/d′)<sup>1/2</sup> ≤ Λ<sup>−9δ</sup>. Hence $`\int\chi^2|v(t)|^2\ge\frac1{16}\varrho d'`$ on I, and by Hoelder's inequality on the support of χ, whose length is ≤ 7d′, $`\int_{c'^{[1]}}|v|^{p+1}\ge c\varrho^{\frac{p+1}2}d'`$. By |v|<sup>p+1</sup> ≤ C|k<sub>d</sub>|\*|V|<sup>p+1</sup>, also $`\int_{c'^{[2]}}|V|^{p+1}\ge c\varrho^{\frac{p+1}2}d'`$. This is much larger than $`C_2r_0^{\frac{p+1}2}d`$, since r<sub>0</sub> ≤ E<sup>−4</sup> and δ ≤ 10<sup>−3</sup>. So $`e_{c'}(t)\ge c\varrho^{\frac{p+1}2}d'`$ for t ∈ I.

Now let 𝒞′ ⊂ 𝒞<sub>i</sub> with #𝒞′ ≤ n<sub>max</sub>. By Step 1, (G3') and E<sub>p</sub> ≤ E, $`\#𝒞'\cdot c\varrho^{\frac{p+1}2}d'\tau_i\le\int_J\sum_{c'\in𝒞'}e_{c'}dt\le A_0ES`$. So #𝒞′ is at most the right side of (5.2) (with a suitable C). If this is ≤ ½n<sub>max</sub>, then #𝒞<sub>i</sub> cannot be larger than the right side (otherwise choose 𝒞′ with one element more than allowed; it has at most ½n<sub>max</sub>+1 ≤ n<sub>max</sub> elements). This proves the claim.

**Step 4 (cells in 𝒜<sub>0</sub>: types and numbers).** Let v = P<sub>≤d<sub>0</sub></sub> V. For t ∈ J′ with c(t) ∈ 𝒜<sub>0</sub> let m ∈ 2<sup>ℤ</sup> with m ≤ 𝗆(t) < 2m; so m ≥ ½Λ<sup>−δ</sup>, $`m\le CE^{\frac2{p+3}}`$ by (3.2), and |v(t,x(t))| ≥ m−Λ<sup>−2δ</sup> ≥ ¾m. Let $`r_m=m^{-\frac{p-1}2}`$; $`r_m\le6\Lambda^{\frac52\delta}`$. Let r(t) be the largest number r ≤ r<sub>m</sub> with |v(t,x)| ≥ m/4 for |x−x(t)| ≤ r, and let j ∈ ℕ<sub>0</sub> with 2<sup>−j−1</sup> r<sub>m</sub> < r(t) ≤ 2<sup>−j</sup> r<sub>m</sub>. We say that t is of type (m,j), and put $`𝒜_0^{m,j}=\{c(t):t\in J',c(t)\in𝒜_0,t\text{ of type }(m,j)\}`$.

(i) *Gain for narrow peaks:* if t is of type (m,j) and c = c(t), then
```math
𝗆(t)^{p-1}\le C2^{-j}m^{-\frac{9-p}2}\,𝖰_c(t).\qquad(5.4)
```
If r(t) = r<sub>m</sub>, then $`𝖰_c\ge\int_{|x-x(t)|\le r_m}|v|^{p+3}\ge2r_m(\frac m4)^{p+3}=c\,m^{\frac{p+7}2}`$. If r(t) < r<sub>m</sub>, then |v| = m/4 at a point with distance r(t) from x(t), so by Cauchy-Schwarz $`𝖰_c\ge\int_{|x-x(t)|\le r(t)}(\partial_x|v|^2)^2\ge\frac{(m^2/2)^2}{r(t)}\ge\frac{2^jm^4}{4r_m}=\frac{2^j}4m^{\frac{p+7}2}`$. (The r<sub>m</sub>-neighbourhood of c is contained in c<sup>[5/4]</sup>.) As $`m^{p-1}=m^{\frac{p+7}2}m^{-\frac{9-p}2}`$, (5.4) follows; in the first case j = 0.

(ii) *Range of j:* if r(t) < r<sub>m</sub>, then $`\frac{(m/2)^2}{r(t)}\le\int_{c^{[1]}}|v_x|^2\le CE`$, so $`2^j\le r_m/r(t)\le CEr_mm^{-2}=CEm^{-\frac{p+3}2}\le CE\Lambda^{5\delta}`$. So there are at most C(log Λ)<sup>2</sup> types.

(iii) *Number of cells:* *Claim:*
```math
\#𝒜_0^{m,j}\le C\,ES\,2^{\frac{3j}2}m^{\frac{p-5}2},\qquad(5.5)
```
*provided that the right side is ≤ ½n<sub>max</sub>.* Let c ∈ 𝒜<sub>0</sub><sup>m,j</sup>, c = c(t<sub>0</sub>) with t<sub>0</sub> of type (m,j), x<sub>0</sub> = x(t<sub>0</sub>), r = r(t<sub>0</sub>). Let χ ∈ C<sub>c</sub><sup>∞</sup>(x<sub>0</sub>−2r,x<sub>0</sub>+2r), 0 ≤ χ ≤ 1, χ = 1 on |x−x<sub>0</sub>| ≤ r, |χ′| ≤ 2/r, and 𝗇(t) = (∫χ<sup>2</sup>|v|<sup>2</sup>)<sup>1/2</sup>. Then $`𝗇(t_0)^2\ge2r(\frac m4)^2=\frac{m^2r}8`$. As in (5.3), $`|\frac{d𝗇}{dt}|\le\frac4r\|v_x\|_{L^2(c^{[1]})}+\|F\|_{L^2(c^{[1]})}`$, where by Lemma 3(d) and (3.2) $`\|F\|_{L^2(c^{[1]})}\le Cd_0^{-1}E^{\frac{2(p-1)}{p+3}}\hat Y_c^{\frac12}\le r^{-1}\hat Y_c^{\frac12}`$, because $`\frac{2(p-1)}{p+3}\le\frac{10}9<\frac{15}8`$ and $`r\le r_m\le6\Lambda^{\frac52\delta}`$. So $`|\frac{d𝗇}{dt}|\le Cr^{-1}\hat Y_c^{\frac12}`$ on J. Let I be the maximal subinterval of J that contains t<sub>0</sub> and on which 𝗇 ≥ ½𝗇(t<sub>0</sub>).

For t ∈ I the mean value of |v|<sup>2</sup> over |x−x<sub>0</sub>| ≤ 2r is at least $`\frac{𝗇(t_0)^2}{16r}\ge\frac{m^2}{128}`$, so max<sub>c<sup>[1]</sup></sub> |v| ≥ m/12, and (V3) for v on c<sup>[1]</sup> and Lemma 3(a) give $`\hat Y_c\ge cm^{\frac{p+3}2}\ge c\Lambda^{-5\delta}`$ (the condition on the length of c<sup>[1]</sup> holds because m ≥ ½Λ<sup>−δ</sup> and d<sub>0</sub> ≥ E<sup>15/8</sup>). As $`\nu d_0^2\le4E^{1-\lambda+\frac{15}4}\le4E^{-5}\leq\Lambda^{-0.1}`$, we get e<sub>c</sub> ≥ Y<sub>c</sub>−C<sub>2</sub>νd<sub>0</sub><sup>2</sup> ≥ ½Ŷ<sub>c</sub> on I. If I = J, then $`\int_Je_c\ge cSm^{\frac{p+3}2}`$. If I ≠ J, then 𝗇 changes by ½𝗇(t<sub>0</sub>) on I, so $`\int_I\hat Y_c^{\frac12}dt\ge c\,r\cdot mr^{\frac12}`$ and
```math
\int_Ie_cdt\ge\frac12\int_I\hat Y_cdt\ge c\max\Big(m^{\frac{p+3}2}|I|,\ \frac{(mr^{3/2})^2}{|I|}\Big)\ge c\,m^{\frac{p+3}4}\cdot mr^{\frac32}=c\,m^{\frac{p+7}4}r^{\frac32}\ge c\,2^{-\frac{3j}2}m^{\frac{p+7}4-\frac{3(p-1)}4}=c\,2^{-\frac{3j}2}m^{-\frac{p-5}2}.
```
Sum over a subset 𝒞′ ⊂ 𝒜<sub>0</sub><sup>m,j</sup> with #𝒞′ ≤ n<sub>max</sub> and use Step 1 and (G3'): $`\#𝒞'\le CES2^{\frac{3j}2}m^{\frac{p-5}2}+CEm^{-\frac{p+3}2}`$. The second term is ≤ CEΛ<sup>5δ</sup> and smaller than the first one, which is ≥ ESΛ<sup>−δ</sup>. The claim follows as in Step 3.

**Step 5 (sums).** Let 𝒞 be an admissible set of n ≥ 1 cells of size d with M<sub>c</sub> ≤ 2ϱd on J. By (G3'), ∑<sub>𝒞</sub> e<sub>c</sub><sup>β</sup> ≤ n<sup>1−β</sup>(A<sub>0</sub>E)<sup>β</sup> for 0 < β ≤ 1. By Lemma 3(b), with $`\frac{3h}2+\frac12=\frac{p+7}{2(p+1)}\le1`$ (here p ≥ 5 is used) and ν ≤ E<sup>1−λ</sup>, we have at every time t ∈ J
```math
\sum_{c\in𝒞}M_c^{\frac32}\hat Y_c^{\frac12}\le C\,𝖡(d,n),\qquad𝖡=𝖡_1+𝖡_2+𝖡_3+𝖡_4,
```
```math
𝖡_1=d^{\frac{3a}2}n^{\frac{p-5}{2(p+1)}}E^{\frac{p+7}{2(p+1)}},\quad𝖡_2=d^{\frac{3a}2}(E^{1-\lambda}d^2)^{\frac12}n^{\frac{p-2}{p+1}}E^{\frac3{p+1}},\quad𝖡_3=(r_0d)^{\frac32}n^{\frac12}E^{\frac12},\quad𝖡_4=n(r_0d)^{\frac32}(E^{1-\lambda}d^2)^{\frac12},
```
```math
\sum_{c\in𝒞}\frac{M_c\hat Y_c}d\le C\varrho\sum_{𝒞}e_c+CE^{1-\lambda}d\sum_{𝒞}M_c\le C\Lambda^{-10\delta}+C\,𝖭(d,n),\qquad𝖭=E^{1-\lambda}d\big(d^an^aE^h+nr_0d\big).
```
So ∑<sub>𝒞</sub> Φ<sub>c</sub> ≤ C(Λ<sup>−10δ</sup>+𝖭+d<sup>−2</sup>𝖡), and Lemma 5 with I = J gives
```math
\sum_{c\in𝒞}\int_J𝖰_cdt\le C\,𝖡(d,n)+CS\big(\Lambda^{-10\delta}+𝖭(d,n)+d^{-2}𝖡(d,n)\big)+S\Lambda^{-9}.\qquad(5.6)
```

**Step 6 (exponents).** By Lemma 7 in Section 6, if the absolute constant δ is small enough and R is large, then the provisos in Steps 3 and 4 hold, and with n<sub>i</sub> = #𝒞<sub>i</sub>, n<sub>m,j</sub> = #𝒜<sub>0</sub><sup>m,j</sup>, for those of these sets that are not empty,
```math
𝖡(d_i,n_i)\le S\Lambda^{-6\delta},\qquad𝖭(d_i,n_i)+d_i^{-2}𝖡(d_i,n_i)\le\Lambda^{-6\delta}\qquad(1\le i\le I_0),\qquad(5.7)
```
```math
𝖡(d_0,n_{m,j})\le2^jm^{\frac{9-p}2}S\Lambda^{-6\delta},\qquad𝖭(d_0,n_{m,j})+d_0^{-2}𝖡(d_0,n_{m,j})\le2^jm^{\frac{9-p}2}\Lambda^{-6\delta}.\qquad(5.8)
```

**Step 7 (conclusion).** Let t ∈ J′. If c(t) ∈ 𝒜<sub>i</sub> with i ≥ 1, let c′ = c(t)<sub>i</sub> ∈ 𝒞<sub>i</sub>, v = P<sub>≤d<sub>i</sub></sub> V. Then $`𝗆'=\max_{\overline{c'}}|v(t)|\ge𝗆(t)-\Lambda^{-2\delta}\ge\frac12𝗆(t)\geq\frac12\Lambda^{-\delta}`$, so by (V3) $`𝗆(t)^{p-1}\le C𝗆'^{\frac{p+7}2}𝗆'^{-\frac{9-p}2}\le C\Lambda^{2\delta}𝖰_{c'}(t)`$. If c(t) ∈ 𝒜<sub>0</sub>, use (5.4). So for all t ∈ J except finitely many
```math
𝗆(t)^{p-1}\le\Lambda^{-(p-1)\delta}+C\Lambda^{2\delta}\sum_{i=1}^{I_0}\sum_{c'\in𝒞_i}𝖰_{c'}(t)+C\sum_{(m,j)}2^{-j}m^{-\frac{9-p}2}\sum_{c\in𝒜_0^{m,j}}𝖰_c(t).
```
(The function 𝗆 is piecewise continuous in t. Measurability of t ↦ c(t) is not needed, because the pointwise bound has a finite sum of continuous functions on the right.) The sets 𝒞<sub>i</sub>, 𝒜<sub>0</sub><sup>m,j</sup> are admissible by Step 1 and the bounds for their cardinality. Integrate over J and use (5.6)-(5.8), $`2^{-j}m^{-\frac{9-p}2}\le4\Lambda^{2\delta}`$ and the number of types:
```math
\int_J𝗆^{p-1}dt\le S\Lambda^{-4\delta}+C\Lambda^{2\delta}S\big(\Lambda^{-6\delta}+\Lambda^{-9}\big)+C(\log\Lambda)^2S\big(\Lambda^{-6\delta}+\Lambda^{2\delta-10\delta}+\Lambda^{2\delta-9}\big)\le S\Lambda^{-2\delta}
```
for large R. □

**Proof of Theorem B'.** *Case 1 < p < 5.* On (G1), which has probability ≥ 1−CR<sup>−10</sup> by (V2), G<sub>R</sub>[u] ≤ CΛ<sup>g</sup> with $`g=\frac{2(p-1)}{p+3}<1`$, so 𝒢<sub>R</sub>(u; [0,T]) ≤ CTΛ<sup>g</sup> ≤ Λ<sup>1−κ</sup> for large R with $`\kappa=\frac{1-g}2=\frac{5-p}{2(p+3)}`$.

*Case 5 ≤ p ≤ 6.* Let δ be the constant of Proposition 6, and assume Ω<sub>R</sub>(u); see Lemma 2. By Lemma 7(d) below, S ≤ ΛT. Cover [0,ΛT] by at most 2ΛT/S closed intervals J ⊂ [0,ΛT] of length S. By the properties (i), (ii) of Section 2, 𝒢<sub>R</sub>(u; [0,T]) ≤ ∑<sub>J</sub> 𝒢<sub>R</sub>(u; Λ<sup>−1</sup>J). Consider a path y on Λ<sup>−1</sup>J. In the scaled variables it is the path Λ<sup>1/2</sup> y on J and, since |u|<sup>p−1</sup> = Λ|V|<sup>p−1</sup>,
```math
4p\int_{\Lambda^{-1}J}G_R[u](t,y(t))dt-\mathrm{cost}(y)=4p\int_J𝗆(t)^{p-1}dt-\kappa_0\sum_i\log\Big(1+\frac{|\Lambda^{\frac12}y_{i+1}-\Lambda^{\frac12}y_i|}{𝒟}\Big).
```
By (3.2) and Lemma 7(d) the first term on the right is at most $`CSE^{\frac{2(p-1)}{p+3}}\le\kappa_0\Lambda^{1-2\delta}`$. So either the whole expression is ≤ 0, or (5.1) holds, and then by Proposition 6 it is ≤ 4pSΛ<sup>−2δ</sup>. Hence $`𝒢_R(u;[0,T])\le\frac{2\Lambda T}S\cdot4pS\Lambda^{-2\delta}=8pT\Lambda^{1-2\delta}\le\Lambda^{1-\delta}`$ for large R. □

---

## 6. The exponents

**Lemma 7.** *There is an absolute constant δ ∈ (0,10<sup>−3</sup>] such that for all p ∈ [5,6] and R ≥ R<sub>0</sub>(p,T,δ):* (a) *the right side of (5.2) is ≤ ½n<sub>max</sub> for 1 ≤ i ≤ I<sub>0</sub>, and the right side of (5.5) is ≤ ½n<sub>max</sub> for all types;* (b) *(5.7) holds;* (c) *(5.8) holds;* (d) *$`CSE^{\frac{2(p-1)}{p+3}}\le\Lambda^{1-3\delta}`$, where C is any given constant that depends only on p, T, δ.*

*Proof.* For real D, n let
```math
b_1=\tfrac{3a}2D+\tfrac{p-5}{2(p+1)}n+\tfrac{p+7}{2(p+1)},\qquad b_2=\tfrac{3a}2D+\tfrac{1-\lambda}2+D+\tfrac{p-2}{p+1}n+\tfrac3{p+1},
```
```math
b_3=\tfrac32(D-\omega)+\tfrac n2+\tfrac12,\qquad b_4=\tfrac32(D-\omega)+\tfrac{1-\lambda}2+D+n,
```
```math
\eta_1=1-\lambda+D+a(D+n)+h,\qquad\eta_2=1-\lambda+2D-\omega+n .
```
So 𝖡<sub>k</sub>(E<sup>D</sup>,E<sup>n</sup>) = E<sup>b<sub>k</sub>(D,n)</sup> and $`𝖭(E^D,E^n)=E^{\eta_1(D,n)}+E^{\eta_2(D,n)}`$. These functions are affine in (D,n); the coefficients of D and n are nonnegative. Consider the three points
```math
P_1=\big(\tfrac{p+3}2,0\big),\qquad P_2=\big(\tfrac{15}8,\tfrac{3p+9}4\big),\qquad P_3=\big(\tfrac{15}8,\tfrac{3p+15}4\big).
```

**Claim.** *$`b_1(P_1)=\frac{3p+5}4`$. For 5 ≤ p ≤ 6 all other numbers in the following table are at most their value at p = 6 (last columns), hence ≤ −9/112.*

| point | numbers | k = 2 | k = 3 | k = 4 | η<sub>1</sub> | η<sub>2</sub> | k = 1 |
|---|---|---|---|---|---|---|---|
| P<sub>1</sub> | $`b_k-\frac{3p+5}4`$, η<sub>1</sub>, η<sub>2</sub> | −½ | −9/2 | −5 | −1 | −4 | (0) |
| P<sub>2</sub> | b<sub>k</sub>−15/4, η<sub>1</sub>, η<sub>2</sub> | −9/112 | −49/16 | −45/16 | −19/28 | −5/2 | −37/112 |
| P<sub>3</sub> | b<sub>k</sub>−15/4−1, η<sub>1</sub>−1, η<sub>2</sub>−1 | −25/112 | −53/16 | −37/16 | −17/28 | −2 | −137/112 |

*Values at p = 6:* here λ = 10, ω = 4, a = 5/7, h = 2/7, P<sub>1</sub> = (9/2,0), P<sub>2</sub> = (15/8,27/4), P<sub>3</sub> = (15/8,33/4). For instance $`b_2(P_2)=\frac{15}{14}\cdot\frac{15}8-\frac92+\frac{15}8+\frac47\cdot\frac{27}4+\frac37=\frac{225-504+210+432+48}{112}=\frac{411}{112}=\frac{15}4-\frac9{112}`$. The other entries are computed in the same way (script `checks/check_exponents.py`, exact rational arithmetic).

*Monotonicity in p.* λ and $`\omega=\frac{2\lambda}{p-1}`$ are nonincreasing in p; the coordinates of the P<sub>i</sub> are nondecreasing, D ≥ 1. With $`a'=\frac2{(p+1)^2}=-h'`$, $`(\frac{p-5}{2(p+1)})'=(\frac{p-2}{p+1})'=\frac3{(p+1)^2}=-(\frac{p+7}{2(p+1)})'=-(\frac3{p+1})'`$ we get along each of the three curves p ↦ P<sub>i</sub>(p)
```math
\tfrac d{dp}b_1,\ \tfrac d{dp}b_2\ \ge\ \tfrac3{(p+1)^2}(D+n-1)\ge0,\qquad\tfrac d{dp}\eta_1\ge\tfrac2{(p+1)^2}(D+n-1)\ge0,\qquad\tfrac d{dp}b_3,\ \tfrac d{dp}b_4,\ \tfrac d{dp}\eta_2\ge0 .
```
At P<sub>1</sub>, where D′ = ½, moreover $`\frac d{dp}(b_2-\frac{3p+5}4)\ge\frac{3a}4+\frac12-\frac34\ge\frac14`$, $`\frac d{dp}(b_3-\frac{3p+5}4)\ge\frac34-\frac34=0`$ and $`\frac d{dp}(b_4-\frac{3p+5}4)\ge\frac34+\frac12-\frac34>0`$ (use a ≥ ⅔). (At p = 21/4, where λ has a corner, take one-sided derivatives.) Finally $`b_1(P_1)=\frac{3(p-1)(p+3)}{4(p+1)}+\frac{p+7}{2(p+1)}=\frac{3p^2+8p+5}{4(p+1)}=\frac{3p+5}4`$. This proves the claim.

In the following C<sub>4</sub> is an absolute constant that may change from line to line. We use Λ = E<sup>λ</sup>, 1/34 ≤ e ≤ ⅒.

*Numbers of cells.* Let $`d_i=E^{\frac{p+3}2-s_i}`$ and s = max(s<sub>i</sub>,0). By the choice of the scales, $`0\le s\le s_*:=\frac{p+3}2-\frac{15}8`$ and
```math
E^{\frac{p+3}2-s}\le d_i\le\Lambda^{41\delta}E^{\frac{p+3}2-s}.\qquad(6.1)
```
In (5.2) the exponent of E is $`\frac32+\frac{3p+5}4+\frac{p+2}2-\frac52(\frac{p+3}2-s_i)=\frac52s_i`$, and that of Λ is (60+5(p+2)+5/2)δ ≤ 103δ. So for i ≥ 1
```math
\#𝒞_i\le C\Lambda^{103\delta}E^{\frac52s}.\qquad(6.2)
```
Write 2<sup>j</sup> = E<sup>x</sup>; by (ii) in Step 4, 0 ≤ x and E<sup>x</sup> ≤ CEΛ<sup>5δ</sup>. By (5.5)
```math
\#𝒜_0^{m,j}\le C\Lambda^{60\delta}E^{\frac{3p+9}4+\frac32x}m^{\frac{p-5}2}.\qquad(6.3)
```

(a), (d): $`\frac52s_*e=\frac{20p-15}{16}e\le\frac{105}{160}<0.66`$. As $`m^{\frac{p-5}2}\le CE^{\frac{p-5}{p+3}}\le CE^{\frac19}`$, the exponent of Λ in (6.3) is at most $`(\frac{27}4+\frac32+\frac19)\frac1{10}+C_4\delta<0.84+C_4\delta`$, and in (d) it is $`(\frac{3p+5}4+\frac{2(p-1)}{p+3})e+60\delta\le(\frac{23}4+\frac{10}9)\frac1{10}+60\delta<0.69+60\delta`$. So (a), (d) hold if δ is small.

(b) *The term 𝖡<sub>1</sub>.* $`b_1(\frac{p+3}2-s,\frac52s)=\frac{3p+5}4-\frac{p+19}{4(p+1)}s\le\frac{3p+5}4`$. In (6.1), (6.2) the powers of Λ contribute at most $`\Lambda^{\left(41\cdot\frac{15}{14}+103\cdot\frac1{14}\right)\delta}\le\Lambda^{52\delta}`$, because 3a/2 ≤ 15/14 and $`\frac{p-5}{2(p+1)}\le\frac1{14}`$. So $`𝖡_1(d_i,n_i)\le C\Lambda^{52\delta}E^{\frac{3p+5}4}=CS\Lambda^{-8\delta}`$.

*The other terms.* By (6.1), (6.2), $`𝖡_k(d_i,n_i)\le C\Lambda^{C_4\delta}E^{b_k(\frac{p+3}2-s,\frac52s)}`$, $`d_i^{-2}𝖡_k(d_i,n_i)\le C\Lambda^{C_4\delta}E^{(b_k-2D)(\frac{p+3}2-s,\frac52s)}`$ and $`𝖭(d_i,n_i)\le C\Lambda^{C_4\delta}\sum_kE^{\eta_k(\frac{p+3}2-s,\frac52s)}`$. The exponents are affine in s ∈ [0,s<sub>\*</sub>], so they are at most the maximum of the values at s = 0, i.e. at P<sub>1</sub>, and at s = s<sub>\*</sub>, i.e. at $`(\frac{15}8,\frac52s_*)`$. The latter are at most the values at P<sub>2</sub>, because $`\frac52s_*=\frac{20p-15}{16}\le\frac{12p+36}{16}=\frac{3p+9}4`$. By the claim, and since $`\frac{15}4<\frac{3p+5}4<p+3`$: $`b_k\le\frac{3p+5}4-\frac9{112}`$ for k = 2, 3, 4, b<sub>k</sub>−2D ≤ −9/112 for k = 1, …, 4 (at P<sub>1</sub>: $`b_k-(p+3)\le-\frac{p+7}4`$), and η<sub>1</sub>, η<sub>2</sub> ≤ −9/112. So these terms are ≤ CΛ<sup>C<sub>4</sub>δ−9e/112</sup> S and ≤ CΛ<sup>C<sub>4</sub>δ−9e/112</sup>, respectively, and (5.7) holds for large R if $`(C_4+7)\delta\le\frac9{112\cdot34}`$.

(c) 𝖡<sub>k</sub> and the two terms of 𝖭 are proportional to n<sup>β</sup> with some β ∈ [0,1]. We have $`m^{\beta\frac{p-5}2}\le4\Lambda^{2\delta}m^{\frac{9-p}2}`$: for m ≥ 1 because $`\beta\frac{p-5}2\le\frac12\le\frac{9-p}2`$, and for ½Λ<sup>−δ</sup> ≤ m < 1 because then the left side is $`\le1\le(2\Lambda^\delta m)^{\frac{9-p}2}`$. Let x<sub>1</sub> = min(x,1); E<sup>x−x<sub>1</sub></sup> ≤ CΛ<sup>5δ</sup>. With (6.3) and E<sup>15/8</sup> ≤ d<sub>0</sub> ≤ 2E<sup>15/8</sup>,
```math
d_0^{-2}𝖡_k(d_0,n_{m,j})\le C\Lambda^{C_4\delta}m^{\frac{9-p}2}E^{b_k(\frac{15}8,\frac{3p+9}4+\frac32x_1)-\frac{15}4},\qquad𝖭(d_0,n_{m,j})\le C\Lambda^{C_4\delta}m^{\frac{9-p}2}\sum_kE^{\eta_k(\frac{15}8,\frac{3p+9}4+\frac32x_1)} .
```
$`b_k(\frac{15}8,\frac{3p+9}4+\frac32x_1)-\frac{15}4-x_1`$ and η<sub>k</sub>(…)−x<sub>1</sub> are affine in x<sub>1</sub> ∈ [0,1], with the values in the rows P<sub>2</sub>, P<sub>3</sub> of the table at x<sub>1</sub> = 0, 1. So they are ≤ −9/112, and E<sup>x<sub>1</sub></sup> ≤ 2<sup>j</sup>. This gives the second part of (5.8) as in (b), and the first part follows because d<sub>0</sub><sup>2</sup> ≤ 4E<sup>15/4</sup> ≤ S. □

*Remark (not used).* All other uses of p ≤ 6 leave room; the first condition that fails for larger p is the entry −9/112 (term 𝖡<sub>2</sub> at P<sub>2</sub>). So by continuity Theorem B' should hold also for 6 < p < 6+ϵ with a small ϵ > 0. We do not pursue this and do not claim it.

---

## 7. Proof of Theorems A', D', E', F', H', I' and of Corollary G'

**Theorem A'.** By Theorem B' with T = 1, (0.4) holds with τ = 1 and c<sub>0</sub> = 10, since $`(\log R)^{1-\kappa}\le\frac\gamma4\log R`$ for large R. So Theorem C' applies. □

**(D1).** The class 𝒴<sub>p</sub> and (NLS) are invariant under time translations and, by property (iv) of Section 2, under $`u\mapsto\overline{u(-t,x)}`$. So it is enough to show: if u<sub>1</sub>, u<sub>2</sub> ∈ 𝒴<sub>p</sub> are solutions, u<sub>1</sub>(0) = u<sub>2</sub>(0) and T ≥ 1, then u<sub>1</sub> = u<sub>2</sub> on [0,T]. By property (i) of Section 2 there are A, τ, R<sub>1</sub> for which (X1), (Y2) hold for both functions on [−T,T]. (If (Y2) holds for u<sub>i</sub> with τ<sub>i</sub>, take τ = min(τ<sub>1</sub>,τ<sub>2</sub>); an interval [t,t+τ] ⊂ [−T,T] with t > T−τ<sub>i</sub> is contained in [T−τ<sub>i</sub>,T].) As log(2+|x|) ≤ ℒ(x), (1.1) holds on [0,T] with A<sub>0</sub> = A, δ = δ<sub>p</sub> for all dyadic R ≥ 4. Let t<sub>1</sub> ∈ [0,T−τ] be a time with w(t<sub>1</sub>) = 0. Proposition 1 on the interval [t<sub>1</sub>,t<sub>1</sub>+τ] and (Y2) give, for all large dyadic R,
```math
\sup_{t_1\le t\le t_1+\tau}\|P_{\le R}w(t)\|_\sigma^2\le\Lambda^3\exp\big(C_*\tau+\tfrac\gamma4\Lambda\big)R^{-\gamma+7\delta_p}\le R^{-\frac{3\gamma}4+8\delta_p}.
```
Let N ≥ 1 be dyadic, R ≥ 2N, |x| ≤ R. As P<sub>≤N</sub> w = P<sub>≤N</sub> P<sub>≤R</sub> w and σ(y)<sup>−1</sup> ≤ C(1+|x−y|)<sup>10</sup>, the Cauchy-Schwarz inequality gives $`|P_{\le N}w(t,x)|\le C_NR^{-\frac{3\gamma}8+4\delta_p}`$. For R → ∞ we get P<sub>≤N</sub> w = 0 on [t<sub>1</sub>,t<sub>1</sub>+τ]×ℝ for every dyadic N, so w = 0 there. We start with t<sub>1</sub> = 0 and reach T after finitely many steps (the last one with t<sub>1</sub> = T−τ). □

**The limit is in 𝒴<sub>p</sub>.** Let p > 1 be such that (0.4) holds, and let u be the limit in the convergence statement of Theorem C'. *Claim: almost surely u ∈ 𝒴<sub>p</sub>.* It suffices to consider one T ∈ ℕ, and by property (i) we may assume 1/τ ∈ ℕ in (0.4). Let t<sub>j</sub> = jτ/2 for the integers j with −T ≤ t<sub>j</sub> ≤ T−τ. Every interval of length τ/2 in [−T,T] is contained in one of the intervals [t<sub>j</sub>,t<sub>j</sub>+τ]. The functions u<sub>L</sub>(·+t<sub>j</sub>) and u<sub>L</sub>(·−T) are solutions whose law at time 0 is μ<sub>L</sub>. So (V2) with δ = δ<sub>p</sub> and 2T in place of T, and (0.4), show that for all large dyadic R and all L ≥ 4R<sup>2</sup> the event ℬ<sub>R,L</sub> that
```math
|u_L(t,x)|\le A_0ℒ(x)^{\frac12},\ \ |u_L(t,x)-u_L(t,y)|\le A_0ℒ(x)^{\frac12}|x-y|^{\frac12-\delta_p},\ \ |u_L(t,x)-u_L(t',x)|\le A_0ℒ(x)^{\frac12}|t-t'|^{\frac15}
```
for all t, t′ ∈ [−T,T], x, y ∈ ℝ, |x−y| ≤ 1, |t−t′| ≤ 1, and $`𝒢_R(u_L;[t_j,t_j+\tau])\le\frac\gamma4\log R`$ for all j, has probability ≥ 1−CR<sup>−c</sup> with c = min(c<sub>0</sub>,10). Let ℬ<sub>R</sub> be the same event for u. These conditions are closed under locally uniform convergence (property (iii) of Section 2), and u<sub>L</sub> → u locally uniformly almost surely. So lim sup<sub>L→∞</sub> ℬ<sub>R,L</sub> ⊂ ℬ<sub>R</sub> up to a null set and ℙ(ℬ<sub>R</sub>) ≥ lim sup<sub>L</sub> ℙ(ℬ<sub>R,L</sub>) ≥ 1−CR<sup>−c</sup>. By the Borel-Cantelli lemma there is almost surely a random R<sub>1</sub> such that ℬ<sub>R</sub> holds for all dyadic R ≥ R<sub>1</sub>. This gives (Y2) with τ/2 in place of τ, and (X1) with $`A=A_0\sup_x(\log(R_1+|x|)/\log(2+|x|))^{1/2}<\infty`$.

**(D2), (D3).** C(ℝ) and C(ℝ×ℝ) (complex valued functions, locally uniform convergence) are Polish spaces. For fixed T, A, τ, R<sub>1</sub> the set of all u with (X1), (Y2) is closed by property (iii). By property (i) it is enough to consider T, A, 1/τ ∈ ℕ, so 𝒴<sub>p</sub> = ⋂<sub>T</sub> ⋃<sub>A,τ,R<sub>1</sub></sub> (…) is a Borel set, and so is 𝒮 := {u ∈ 𝒴<sub>p</sub>: u solves (NLS)}, because the set of solutions is closed under locally uniform convergence. The map r: 𝒮 → C(ℝ), r(u) = u(0), is continuous and by (D1) injective. By the Lusin-Souslin theorem Σ := r(𝒮) is a Borel set and r<sup>−1</sup>: Σ → 𝒮 is a Borel map. Put S<sub>t</sub> φ := (r<sup>−1</sup>φ)(t); this is Borel in φ and continuous in t. If u ∈ 𝒮 and s ∈ ℝ, then u(·+s) ∈ 𝒮; so S<sub>s</sub> φ = u(s) ∈ Σ for u = r<sup>−1</sup>φ and S<sub>t</sub> S<sub>s</sub> φ = u(t+s) = S<sub>t+s</sub> φ. Take a coupling as in Theorem A' (it exists by BS Prop. 3.12) with limit u. Almost surely u ∈ 𝒮 and u(0) = φ, so φ ∈ Σ and u(t) = S<sub>t</sub> φ for all t. This is (D3), and it gives μ(Σ) = ℙ(φ ∈ Σ) = 1 and
$`\mu(S_t^{-1}(B))=ℙ(S_t\varphi\in B)=ℙ(u(t)\in B)=\mu(B)`$ for Borel B ⊂ Σ. □

**Theorem E'.** Let p > 5, so γ = 1, and δ = δ<sub>p</sub> = 1/1000. The exponent of the maximum bound satisfies $`\frac{2(p-1)}{p+3}=1+\frac1{\alpha_p}`$.

*(E1).* The assumptions are invariant under $`u\mapsto\overline{u(-t,x)}`$, so it suffices to consider t > 0. As log(2+|x|) ≤ ℒ(x), (1.1) holds on [0,1] with A<sub>0</sub> = A for all dyadic R ≥ 4. For |x| ≤ R<sup>2</sup> we have log(2+|x|) ≤ 3Λ, so G<sub>R</sub>[u<sub>i</sub>] ≤ A<sup>p−1</sup>(3Λ)<sup>1+1/α<sub>p</sub></sup> and
```math
𝒢_R(u_i;[0,t])\le4pt\,A^{p-1}(3\Lambda)^{1+1/\alpha_p}\le\tfrac14\Lambda\qquad\text{if }\Lambda=\log R\le(c_2/t)^{\alpha_p},\quad c_2=c_2(p,A):=\big(16pA^{p-1}3^{1+1/\alpha_p}\big)^{-1}.\qquad(7.1)
```
Let R = R(t) be the largest dyadic number with log R ≤ (c<sub>2</sub>/t)<sup>α<sub>p</sub></sup>. There is t<sub>1</sub> = t<sub>1</sub>(p,A) ∈ (0,1] such that for 0 < t ≤ t<sub>1</sub> the number R(t) is as large as needed below, in the proof of (E2) also as large as needed for (V2). For t<sub>1</sub> < t ≤ 1 the claim is trivial if C is large enough, because then $`|u_1-u_2|\le2A\log(2+|x|)^{\frac2{p+3}}`$ is bounded for |x| ≤ exp(ct<sub>1</sub><sup>−α<sub>p</sub></sup>). Let t ≤ t<sub>1</sub>. By Proposition 1 on [0,t], (7.1) and w(0) = 0,
```math
\sup_{0\le s\le t}\|P_{\le R}w(s)\|_\sigma^2\le\Lambda^3\exp\big(C_*+\tfrac14\Lambda\big)R^{-1+7\delta}\le R^{-\frac34+8\delta}.\qquad(7.2)
```
Let M<sub>0</sub> be the largest dyadic number ≤ R<sup>1/8</sup>. As after (2.11), for |x| ≤ 2M<sub>0</sub> and 0 ≤ s ≤ t we have $`|P_{\le M_0}w(s,x)|\le CM_0^{\frac12}\|P_{\le R}w(s)\|_\sigma\le CR^{\frac1{16}-\frac38+4\delta}\le R^{-\frac14}`$, and by (1.2) $`|P_{>M_0}w(s,x)|\le CM_0^{-\frac12+\delta}\Lambda^{\frac12}\le M_0^{-\frac25}`$. So |w(s,x)| ≤ M<sub>0</sub><sup>−1/3</sup> for 0 ≤ s ≤ t, |x| ≤ 2M<sub>0</sub>. Since log M<sub>0</sub> ≥ ⅛ log R − log 2 and log R ≥ (c<sub>2</sub>/t)<sup>α<sub>p</sub></sup> − log 2, we have M<sub>0</sub><sup>1/3</sup> ≥ exp(ct<sup>−α<sub>p</sub></sup>) for t ≤ t<sub>1</sub> with some c = c(p,A) > 0. This proves (E1).

*(E2).* Let A<sub>0</sub> be the constant of (V2) for T = 1, δ = 1/1000. Since ℒ(x) ≤ 3Λ for |x| ≤ R<sup>2</sup>, (G1) gives (7.1) for u<sub>L</sub> and u<sub>L′</sub> with A = A<sub>0</sub>. Let R = R(t) and M<sub>0</sub> be as before and t ≤ t<sub>1</sub>; (G1), (G2) and (0.1) are used with this R. If C<sub>1</sub> is large enough, L ≥ exp(C<sub>1</sub>t<sup>−α<sub>p</sub></sup>) implies L ≥ 4R<sup>2</sup> and L<sup>η</sup> ≥ R<sup>2</sup>; the same for L′. So with probability ≥ 1−CR<sup>−2</sup> (G1), (G2) hold for u<sub>L</sub>, u<sub>L′</sub> on [0,1] and $`\|\varphi_L-\varphi_{L'}\|_{C^0([-R^2,R^2])}\le2R^{-2}`$. Then $`\|w(0)\|_\sigma^2\le CR^{-3}+C\int_{|x|>R^2}\sigmaℒ^2dx\le CR^{-3}`$ for w = u<sub>L</sub>−u<sub>L′</sub> by (V6), and (7.2) and its consequence |w(s,x)| ≤ M<sub>0</sub><sup>−1/3</sup> for 0 ≤ s ≤ t, |x| ≤ 2M<sub>0</sub> follow as before. For negative times apply this to $`\overline{u_L(-t,x)}`$, $`\overline{u_{L'}(-t,x)}`$, as in the proof of Theorem C'. With M = exp(ct<sup>−α<sub>p</sub></sup>) ≤ M<sub>0</sub><sup>1/3</sup> this is (E2) for t ≤ t<sub>1</sub>. For t > t<sub>1</sub> the right side in (E2) is ≥ 1 if C<sub>1</sub> ≥ exp(ct<sub>1</sub><sup>−α<sub>p</sub></sup>). □ (Instead of Proposition 1 one can use the Gronwall estimate of BS Prop. 5.4 here.)

**Theorem F' and Corollary G'.** *Three facts about the Gibbs measures.* Put μ<sub>∞</sub> = μ. Let p > 1. The constants C, c in (M1), (M2) depend only on p; L ∈ 2<sup>ℕ<sub>0</sub></sup>∪{∞}, L ≥ 10.

(M1) $`\mu_L\big(\sup_{|x|\le r}|\varphi|>C(\log r+\lambda)^{\frac2{p+3}}\big)\le Ce^{-c\lambda}`$ for r ≥ 10, λ ≥ 1. By translation invariance it follows that ∫|φ(x)|<sup>s</sup> dμ<sub>L</sub>(φ) ≤ (Cs<sup>1/2</sup>)<sup>s</sup> for s ≥ 1, x ∈ ℝ.

(M2) If ζ ∈ C<sub>c</sub><sup>∞</sup>(ℝ), σ > 0 and $`\int\frac{|\hat\zeta(\xi)|^2}{1+\xi^2}d\xi\le\sigma^2`$, $`\frac1L\sum_{n\inℤ/L}\frac{|\hat\zeta(n)|^2}{1+n^2}\le\sigma^2`$ for all L ∈ 2<sup>ℕ<sub>0</sub></sup>, then $`\int\big|\int\zeta\varphi\,dx\big|^sd\mu_L(\varphi)\le(Cs^{\frac12}\sigma)^s`$ for s ≥ 1.

(M3) (V1) holds with μ in place of μ<sub>L′</sub>, for measurable χ: ℝ → [0,1] with bounded support.

*Proof.* For L < ∞, (M1) is BS Theorem 1.3, (1.13). For L < ∞ the real and imaginary parts of ∫ζφ dx are under g<sub>L</sub> centred Gaussian variables with variance ≤ Cσ<sup>2</sup>, and the moments under μ<sub>L</sub> are not larger, by the Brascamp-Lieb inequality ([V3] (Q3), applied to the Galerkin approximations of μ<sub>L</sub> as in the proof of [V3] Lemma 1); this is (M2). The set in (M1) is open in C(ℝ) and φ ↦ |∫ζφ dx|<sup>s</sup> is continuous and ≥ 0; so (M1), (M2) for L = ∞ follow from the weak convergence μ<sub>L</sub> → μ. (M3): take a coupling with (0.1) (BS Prop. 3.12). By (0.1), (M1) and the Borel-Cantelli lemma, almost surely sup<sub>|x|≤L<sup>η</sup></sub> |φ<sub>L</sub>−φ| → 0 and $`\int_{|y|>L^\eta}(1+|y|)^{-4}(|\varphi_L|+|\varphi|)dy\to0`$ as L = 2<sup>j</sup> → ∞. So P<sub>≤K</sub> φ<sub>L</sub> → P<sub>≤K</sub> φ and ∂<sub>x</sub> P<sub>≤K</sub> φ<sub>L</sub> → ∂<sub>x</sub> P<sub>≤K</sub> φ uniformly on the support of χ, hence Q(φ<sub>L</sub>) → Q(φ) almost surely, and (M3) follows from (V1) and Fatou's lemma. □

**Lemma 8.** *Let p > 1, T ≥ 1, 0 < δ ≤ γ/1000, q > 1, K ≥ 1. There is A<sub>0</sub>, depending only on p, T, δ, q, K (in (b) also on 𝗁), such that for all large dyadic R:*

*(a) Let u be a random element of C([0,T]×ℝ) that is almost surely a solution of (NLS) and such that for each t ∈ [0,T] the law of u(t) has a density with respect to μ with norm ≤ K in L<sup>q</sup>(μ). Then (G1), (G2) hold with probability at least 1−CR<sup>−10</sup>.*

*(b) Let L ∈ 2<sup>ℕ<sub>0</sub></sup>, L ≥ 10, 1 ≤ N ≤ ∞, and let u be a random 2πL-periodic solution of (NLS<sub>N</sub>) with Law(u(t)) = μ<sub>L</sub> for all t ∈ [0,T]. Then with probability at least 1−CR<sup>−10</sup>, for all t, t′ ∈ [0,T], x, y ∈ ℝ with |t−t′| ≤ 1, |x−y| ≤ 1,*
```math
|u(t,x)|\le A_0ℒ(x)^{\frac12},\quad|u(t,x)-u(t,y)|\le A_0ℒ(x)^{\frac12}|x-y|^{\frac12-\delta},\quad|u(t,x)-u(t',x)|\le A_0ℒ(x)^p|t-t'|^{\frac15}.\qquad(7.3)
```
*C and the lower bound for R do not depend on L, N.*

*Proof.* Let f<sub>p</sub>(z) = |z|<sup>p−1</sup> z. In both cases u solves ∂<sub>t</sub> u = i𝖧∂<sub>x</sub><sup>2</sup>u−i𝖧f<sub>p</sub>(u)+i(1−𝖧)u with 𝖧 = 1 or 𝖧 = 𝖧<sub>N</sub>. The kernel κ<sub>N</sub> of 𝖧<sub>N</sub>, 1 ≤ N < ∞, satisfies ∫|κ<sub>N</sub>(z)|(1+|z|)<sup>p</sup> dz ≤ C. All laws at fixed times have densities with norm ≤ K in L<sup>q</sup>(μ<sub>L</sub>), L ≤ ∞, so by Hoelder's inequality, with 1/q+1/q′ = 1,
```math
𝔼\,\Phi(u(t))\le K\Big(\int\Phi^{q'}d\mu_L\Big)^{1/q'}\ \ (\Phi\ge0),\qquadℙ(u(t)\in G)\le K\mu_L(G)^{1/q'} .\qquad(7.4)
```

*Step 1 (space).* Let ψ ∈ C<sub>c</sub><sup>∞</sup>(−1,1) be even, ∫ψ = 1, ψ<sub>j</sub> = 2<sup>j</sup> ψ(2<sup>j</sup>·), η<sub>0</sub> = ψ<sub>0</sub>, η<sub>j</sub> = ψ<sub>j</sub>−ψ<sub>j−1</sub> for j ≥ 1, and v<sub>j</sub>(t) = η<sub>j</sub>\*u(t). As u is continuous, u = ∑<sub>j</sub> v<sub>j</sub> locally uniformly. We have |η̂<sub>j</sub>(ξ)| ≤ C min(1,2<sup>−j</sup>|ξ|) for j ≥ 1 and |η̂<sub>j</sub>(ξ)| ≤ C(1+2<sup>−j</sup>|ξ|)<sup>−10</sup>, so (M2) applies to ζ = ∂<sub>x</sub><sup>m</sup> η<sub>j</sub>(x−·) with σ = C2<sup>(m−1/2)j</sup>, 0 ≤ m ≤ 3. With (7.4) and (M1), for r ≥ 1 and all (t,x),
```math
𝔼|\partial_x^mv_j(t,x)|^r\le\big(Cr^{\frac12}2^{(m-\frac12)j}\big)^r\quad(0\le m\le3),\qquad𝔼|f_p(u(t,x))|^r\le(Cr^{\frac p2})^r .
```
By the equation, v<sub>j</sub> is C<sup>1</sup> in t, $`\partial_t\partial_x^mv_j=i𝖧\partial_x^{m+2}v_j-i𝖧(\partial_x^m\eta_j*f_p(u))+i(1-𝖧)\partial_x^mv_j`$, and by Minkowski's inequality $`𝔼|\partial_t\partial_x^mv_j(t,x)|^r\le(Cr^{\frac p2}2^{(m+\frac32)j})^r`$ for m = 0, 1. Let B = [t<sub>0</sub>,t<sub>0</sub>+1]×[x<sub>0</sub>,x<sub>0</sub>+1] ⊂ [0,T]×ℝ. By Morrey's inequality, for r ≥ 3 and f ∈ C<sup>1</sup>(B), with an absolute constant C,
```math
\sup_B|f|\le C\|f\|_{L^r(B)}^{1-\frac2r}\big(\|f\|_{L^r(B)}+\|\nabla f\|_{L^r(B)}\big)^{\frac2r} .
```
(If |f| has its maximum 𝗆 at z<sub>0</sub>, then |f| ≥ 𝗆/2 at the points of B with $`C\|\nabla f\|_{L^r(B)}|z-z_0|^{1-2/r}\le\frac{𝗆}2`$; integrate |f|<sup>r</sup> over this set.) Apply this to f = v<sub>j</sub> and to f = ∂<sub>x</sub> v<sub>j</sub>. In both cases the bound for the r-th moment of the gradient is that of f times $`Cr^{\frac{p-1}2}2^{2j}`$, and $`(r^{\frac{p-1}2}2^{2j})^{\frac2r}\le C2^{\frac{\delta j}2}`$ for r ≥ r<sub>0</sub> := 8/δ. With Hoelder's inequality,
```math
\big(𝔼\sup_B|v_j|^r\big)^{\frac1r}\le Cr^{\frac12}2^{-(1-\delta)\frac j2},\qquad\big(𝔼\sup_B|\partial_xv_j|^r\big)^{\frac1r}\le Cr^{\frac12}2^{(1+\delta)\frac j2}\qquad(r\ge r_0).
```
Since $`|v_j(t,x)-v_j(t,y)|\le2|x-y|^{\frac12-\delta}(\sup_B|v_j|)^{\frac12+\delta}(\sup_B|\partial_xv_j|)^{\frac12-\delta}`$ on B and −(1−δ)(½+δ)+(1+δ)(½−δ) = −δ, we can sum over j: the random variable $`Z_B=\sup_B|u|+\sup\{|x-y|^{-\frac12+\delta}|u(t,x)-u(t,y)|:(t,x),(t,y)\in B,x\ne y\}`$ satisfies (𝔼Z<sub>B</sub><sup>r</sup>)<sup>1/r</sup> ≤ C<sub>5</sub>r<sup>1/2</sup>, hence ℙ(Z<sub>B</sub> > eC<sub>5</sub>r<sup>1/2</sup>) ≤ e<sup>−r</sup> for r ≥ r<sub>0</sub>. Take r = 30 log(R+|x<sub>0</sub>|) and sum over x<sub>0</sub> ∈ ℤ and at most T+1 values of t<sub>0</sub>. So the first two bounds in (7.3) hold with probability ≥ 1−CR<sup>−20</sup>.

*Step 2 (time).* On this event let |t−t′| ≤ 1, h = |t−t′|<sup>1/2</sup>, ψ<sup>(h)</sup> = h<sup>−1</sup>ψ(·/h). The second bound in (7.3) gives $`|u-\psi^{(h)}*u|\le Cℒ^{\frac12}h^{\frac12-\delta}`$ and $`|\partial_x^2\psi^{(h)}*u(t,x)|=|\int(\psi^{(h)})''(z)(u(t,x-z)-u(t,x))dz|\le Cℒ(x)^{\frac12}h^{-\frac32-\delta}`$. We integrate the equation for ψ<sup>(h)</sup>\*u from t to t′ and use ℒ(x−z) ≤ ℒ(x)(1+|z|) for the integrals with κ<sub>N</sub>:
```math
|u(t,x)-u(t',x)|\le Cℒ(x)^{\frac12}|t-t'|^{\frac14-\frac\delta2}+C|t-t'|\,m(t,t',x),\qquad(7.5)
```
where $`m(t,t',x)=\sup\{|u(s,x-z)|^p:s\in[t,t'],|z|\le1\}`$ if 𝖧 = 1, and m = ℒ(x)<sup>p</sup> if 𝖧 = 𝖧<sub>N</sub>. In both cases m ≤ Cℒ(x)<sup>p</sup>. This proves (b).

*Step 3 ((G1) in case (a)).* Let k ≥ 0. By (M1) with r = 2<sup>k</sup> R, λ = C′ log(2<sup>k</sup> R) and (7.4), for fixed t the bound $`|u(t,x)|\le C(\log(2^kR))^{\frac2{p+3}}`$ for all |x| ≤ 2<sup>k</sup> R holds with probability ≥ 1−C(2<sup>k</sup> R)<sup>−12</sup>, if C′ = C′(p,q) is large. So with probability ≥ 1−CR<sup>−11</sup> it holds for all k ≥ 0 and all t ∈ [0,T]∩(2<sup>k</sup> R)<sup>−1</sup>ℤ. By the last bound in (7.3) u changes by at most C log(2<sup>k</sup> R)<sup>p</sup>(2<sup>k</sup> R)<sup>−1/5</sup> ≤ 1 on |x| ≤ 2<sup>k</sup> R if t is replaced by the next smaller point of the grid. This gives (G1), since log(2<sup>k</sup> R) ≤ 2ℒ(x) for |x| ≥ 2<sup>k−1</sup> R and for k = 0.

*Step 4 ((G2) in case (a)).* It remains to improve the third bound in (7.3). By (G1), $`m\le Cℒ(x)^{\frac{2p}{p+3}}`$ in (7.5), and $`|u(t,x)-u(t',x)|\le Cℒ(x)^{\frac2{p+3}}`$. As min(a+b,c) ≤ a + b<sup>1/5</sup> c<sup>4/5</sup> for a, b, c ≥ 0, we get
```math
|u(t,x)-u(t',x)|\le Cℒ(x)^{\frac12}|t-t'|^{\frac14-\frac\delta2}+C|t-t'|^{\frac15}ℒ(x)^{\frac{2p+8}{5(p+3)}},\qquad\frac{2p+8}{5(p+3)}\le\frac12\iff p\ge1 .\qquad\square
```

**Lemma 9.** *Let 1 < p ≤ 6, T ≥ 1, and let u be as in Lemma 8(a). Then (0.5) holds for u in place of u<sub>L</sub>, with the same κ; C and R<sub>0</sub> depend also on q, K.*

*Proof.* For 1 < p < 5 the proof of Theorem B' in Section 5 uses only (G1). Let 5 ≤ p ≤ 6. We follow Sections 3 to 6 with u instead of the periodic solution; V, the cells, the functions Y<sub>c</sub>, e<sub>c</sub>, admissible sets and the event Ω<sub>R</sub>(u) are defined as before. (By (M1) ∫|φ|(1+|x|)<sup>−4</sup>dx < ∞ for μ-almost every φ; so for each fixed t the functions P<sub>≤K</sub> u(t) are defined almost surely, which is enough for Lemma 2, and on the event (G1) they are defined for all t.) The laws of u enter only in Lemma 2. There (G1), (G2) now follow from Lemma 8(a). For fixed t, i and 𝒞 the event ∑<sub>c∈𝒞</sub> e<sub>c</sub>(t) > ½A<sub>0</sub>E<sub>p</sub> has the form u(Λ<sup>−1</sup>t) ∈ G, and the proof of Lemma 2, with (M3) instead of (V1), gives $`\mu(G)\le2^{n_{\max}}\exp(-\frac{\beta_1}4A_0\Lambda)`$; so its probability is ≤ Kμ(G)<sup>1/q′</sup> by (7.4). The numbers of admissible sets and of times are the same as before. So Lemma 2 holds for u if A<sub>0</sub> is large enough, depending also on q and K. Everything else in Sections 3 to 6 is deterministic: it takes place on Ω<sub>R</sub>(u) and uses only (NLS) on [0,T]×ℝ, (G1), (G2), (G3'), (V3) and the last statement in (V5), and not the period. □

**Proof of Theorem F'.** (0.6) is the case q = 2, K = 1 of the second assumption. Let T ∈ ℕ. Lemma 8(a) with δ = δ<sub>p</sub> and Lemma 9 can be applied to u(·−T) on [0,2T]. So for all large dyadic R we have, with probability ≥ 1−CR<sup>−10</sup>, (G1) and (G2) for u on [−T,T] and $`𝒢_R(u;[-T,T])\le(\log R)^{1-\kappa}\le\frac\gamma4\log R`$. By the Borel-Cantelli lemma there is almost surely a random R<sub>1</sub> such that this holds for all dyadic R ≥ R<sub>1</sub>. As in the proof of "the limit is in 𝒴<sub>p</sub>", this gives (X1), and (Y2) with τ = 1 by property (i). So almost surely u ∈ 𝒴<sub>p</sub>, i.e. u ∈ 𝒮 with the set 𝒮 of the proof of (D2). Then u(0) = r(u) ∈ Σ and u = r<sup>−1</sup>(u(0)), i.e. u(t) = S<sub>t</sub> u(0) for all t. □

**Remark (distributional solutions).** *Theorem F' remains true if u is only a random element of C(ℝ; 𝒟′(ℝ)) (all ⟨u(t),ζ⟩, t ∈ ℝ, ζ ∈ C<sub>c</sub><sup>∞</sup>(ℝ), are random variables) that solves (NLS) in the sense of distributions, with the same assumption on the laws of u(t): then almost surely u is a continuous function on ℝ×ℝ.* The meaning of the equation is as follows. For each fixed t almost surely u(t) ∈ C(ℝ) and u(t) = ∑<sub>j</sub> v<sub>j</sub>(t) with v<sub>j</sub>(t,x) = (η<sub>j</sub>\*u(t))(x), which is continuous in (t,x); so by Fubini's theorem u is almost surely given by the measurable function ū = ∑<sub>j</sub> v<sub>j</sub>, defined for almost every (t,x), and by (7.4) and (M1) ū ∈ L<sup>r</sup><sub>loc</sub>(ℝ×ℝ) for all r < ∞; f<sub>p</sub>(u) is f<sub>p</sub>(ū). *Proof:* Step 1 of the proof of Lemma 8 (with 𝖧 = 1) can be repeated: ∂<sub>t</sub> v<sub>j</sub> = i∂<sub>x</sub><sup>2</sup>v<sub>j</sub>−iη<sub>j</sub>\*f<sub>p</sub>(ū) holds in the sense of distributions, the right side is in L<sup>r</sup><sub>loc</sub> for all r < ∞ with the same bounds for the moments, and Morrey's inequality holds for continuous functions with weak derivatives in L<sup>r</sup>(B). So 𝔼 ∑<sub>j</sub> sup<sub>B</sub> |v<sub>j</sub>| < ∞ for every box B, and almost surely ∑<sub>j</sub> v<sub>j</sub> converges locally uniformly to a continuous function. This function is u, because $`\sum_{j\le j_0}v_j(t)=\psi_{j_0}*u(t)\to u(t)`$ in 𝒟′(ℝ) as j<sub>0</sub> → ∞, for every t. □

**Proof of Corollary G'.** *(a)* For N = ∞ this is (V0). Let N < ∞, v = e<sup>−it</sup> u, and let ℱ be the span of the finitely many functions e<sup>inx</sup>, n ∈ ℤ/L, n/N ∈ supp 𝗁. If u is a solution, the other Fourier coefficients of v do not depend on t. So v = v<sub>ℱ</sub>+v<sub>⊥</sub> with v<sub>⊥</sub> = φ − Π<sub>ℱ</sub> φ ∈ C(𝕋<sub>L</sub>), and v<sub>ℱ</sub> solves the ordinary differential equation ∂<sub>t</sub> v<sub>ℱ</sub> = −i𝖧<sub>N</sub> ∇h(v<sub>ℱ</sub>) in ℱ, where
```math
h(v_{ℱ})=\int_{𝕋_L}\Big(\tfrac12|v_{ℱ}|^2+\tfrac12|\partial_xv_{ℱ}|^2+\tfrac1{p+1}|v_{ℱ}+v_\perp|^{p+1}\Big)dx,\qquad\nabla h(v_{ℱ})=v_{ℱ}-\partial_x^2v_{ℱ}+\Pi_{ℱ}f_p(v_{ℱ}+v_\perp)
```
(gradient for the real inner product Re ∫fḡ). The vector field is C<sup>1</sup>. Since 𝖧<sub>N</sub> is symmetric and commutes with i, $`\frac d{dt}h(v_{ℱ})=\mathrm{Re}\big(i\int\nabla h\,\overline{𝖧_N\nabla h}\big)=0`$, and h ≥ ½‖v<sub>ℱ</sub>‖<sub>L<sup>2</sup></sub><sup>2</sup>; so there is exactly one solution, and it is global. The map −i𝖧<sub>N</sub> is antisymmetric and the second derivative of h is symmetric, so the divergence of the vector field, the trace of their product, is 0. By Liouville's theorem the flow in ℱ preserves e<sup>−h(v<sub>ℱ</sub>)</sup> dv<sub>ℱ</sub> for each fixed v<sub>⊥</sub>. This is, up to a constant factor, the conditional law of Π<sub>ℱ</sub> φ under μ<sub>L</sub>, given φ − Π<sub>ℱ</sub> φ = v<sub>⊥</sub>, because Π<sub>ℱ</sub> φ and φ − Π<sub>ℱ</sub> φ are independent under g<sub>L</sub>. So μ<sub>L</sub> is invariant under φ ↦ v(t). It is also invariant under multiplication with the constant e<sup>it</sup>.

*(b) Tightness.* Let T ∈ ℕ. By (a) and Lemma 8(b), applied to u<sub>n</sub>(·−T) on [0,2T], for each ϵ > 0 there is R such that for all n with L<sub>n</sub> ≥ 10 the bounds (7.3) hold for u<sub>n</sub> on [−T,T] with probability ≥ 1−ϵ. By the Arzela-Ascoli theorem the laws of u<sub>n</sub> in C(ℝ×ℝ) are tight.

*Limits.* Let (u,φ<sup>\*</sup>) be a limit in law of a subsequence of (u<sub>n</sub>,φ). Then Law(u(t)) = lim μ<sub>L<sub>n</sub></sub> = μ for all t. Since u<sub>n</sub>(0) = φ<sub>n</sub> → φ in probability, (u<sub>n</sub>(0),φ) → (φ,φ) in law, so u(0) = φ<sup>\*</sup> almost surely. To see that u solves (NLS), we may assume by Skorokhod's theorem that u<sub>n</sub> → u almost surely, locally uniformly, along the subsequence. Let θ ∈ C<sub>c</sub><sup>∞</sup>(ℝ×ℝ) and θ<sub>n</sub> = 𝖧<sub>N<sub>n</sub></sub> θ. As 𝗁 is even, the equation for u<sub>n</sub> gives
```math
-i\iint u_n\partial_t\theta\,dxdt=\iint\big(-u_n\partial_x^2\theta_n+f_p(u_n)\theta_n-u_n(\theta-\theta_n)\big)dxdt .
```
Because 𝗁(0) = 1, ∬(|θ<sub>n</sub>−θ|+|∂<sub>x</sub><sup>2</sup>(θ<sub>n</sub>−θ)|)dxdt → 0, and 𝔼(|u<sub>n</sub>|+|f<sub>p</sub>(u<sub>n</sub>)|)(t,x) ≤ C by (M1). So θ<sub>n</sub> can be replaced by θ with an error that tends to 0 in L<sup>1</sup>(ℙ), and for n → ∞ we obtain (NLS) for u, tested with θ, almost surely. A countable dense set of functions θ is sufficient.

*Convergence.* By Theorem F', u(t) = S<sub>t</sub> φ<sup>\*</sup> for all t, almost surely. In the same way, if (u,ũ,φ<sup>\*</sup>) is a limit in law of (u<sub>n<sub>k</sub></sub>,u<sub>m<sub>k</sub></sub>,φ), n<sub>k</sub>, m<sub>k</sub> → ∞, then almost surely u(t) = S<sub>t</sub> φ<sup>\*</sup> = ũ(t) for all t. Hence (u<sub>n</sub>) is a Cauchy sequence in probability: otherwise there would be ϵ > 0 and n<sub>k</sub>, m<sub>k</sub> → ∞ with ℙ(d(u<sub>n<sub>k</sub></sub>,u<sub>m<sub>k</sub></sub>) > ϵ) > ϵ, where d is a complete metric of C(ℝ×ℝ), while along a subsequence d(u<sub>n<sub>k</sub></sub>,u<sub>m<sub>k</sub></sub>) → 0 in law and so in probability. If u<sub>\*</sub> is the limit in probability, then (u<sub>\*</sub>,φ) is the limit in law of (u<sub>n</sub>,φ), so u<sub>\*</sub>(t) = S<sub>t</sub> φ for all t, almost surely. □

**Remark (the criterion of Theorem C' without rate; all p > 1).** *Let p > 1, τ ∈ (0,1], and suppose that there are dyadic R<sub>j</sub> → ∞ and ϵ<sub>j</sub> → 0 such that $`ℙ(𝒢_{R_j}(u_L;[0,\tau])>\frac\gamma4\log R_j)\le\epsilon_j`$ for all j and all L ≥ 4R<sub>j</sub><sup>2</sup>. If Law(φ<sub>L</sub>) = μ<sub>L</sub>, u<sub>L</sub>(0) = φ<sub>L</sub> and φ<sub>L</sub> → φ in probability, locally uniformly, then u<sub>L</sub> converges in probability, locally uniformly on ℝ×ℝ, to a solution u of (NLS) with u(0) = φ and Law(u(t)) = μ for all t.* Proof: we may assume ∑ϵ<sub>j</sub> < ∞. The laws of u<sub>L</sub> are tight by Lemma 8(b) with N = ∞. Let (u,ũ,φ<sup>\*</sup>) be a limit in law of (u<sub>L<sub>k</sub></sub>,u<sub>L<sub>k</sub>′</sub>,φ), L<sub>k</sub>, L<sub>k</sub>′ → ∞. As in the proof of Corollary G', u and ũ are solutions with u(0) = ũ(0) = φ<sup>\*</sup> and laws μ at every time, and by (V2), as in the proof of "the limit is in 𝒴<sub>p</sub>", they satisfy (X1). For fixed t<sub>0</sub> the set $`\{v:𝒢_{R_j}(v;[t_0,t_0+\tau])>\frac\gamma4\log R_j\}`$ is open, so by stationarity it has probability ≤ ϵ<sub>j</sub> also for the laws of u and ũ. By the Borel-Cantelli lemma almost surely for each t<sub>0</sub> ∈ τℤ we have $`𝒢_{R_j}(u;[t_0,t_0+\tau])\le\frac\gamma4\log R_j`$ for all large j, and the same for ũ. The proof of (D1), with T ∈ τℕ and t<sub>1</sub> ∈ τℕ<sub>0</sub>, needs these bounds only for a sequence R<sub>j</sub> → ∞. So u = ũ almost surely, and the convergence in probability follows as in the proof of Corollary G'. □

**Theorem H'.** *A fourth fact about the Gibbs measure.* As the limit of the translation invariant measures μ<sub>L</sub>, μ is invariant under translations.

(M4) *Let p > 1. The measure μ is ergodic under translations: if h is a bounded Borel function on C(ℝ) with h(φ(ℓ+·)) = h(φ) for all φ and all ℓ ∈ ℕ, then h is constant μ-almost everywhere.*

*Proof.* Let ℱ<sub>M</sub> and μ<sup>(M)</sup> be as in [V3] Lemma 0: ℱ<sub>M</sub> is the space of trigonometric polynomials on 𝕋<sub>L</sub> with frequencies |n| ≤ M, with the real inner product Re ∫vw̄, and dμ<sup>(M)</sup> ∝ e<sup>−𝖵(v)</sup> dv with $`𝖵(v)=\int(\frac12|v|^2+\frac12|v_x|^2+\frac1{p+1}|v|^{p+1})`$. 𝖵 is C<sup>2</sup>, and 𝖵(v) − ½ ∫|v|<sup>2</sup> is convex. *Claim: if F: ℱ<sub>M</sub> → ℝ is bounded and has the Lipschitz constant λ, then Var<sub>μ<sup>(M)</sup></sub>(F) ≤ λ<sup>2</sup>* (this is well known). Let P<sub>t</sub> be the semigroup of the stochastic differential equation dX = −∇𝖵(X)dt + √2 dB in ℱ<sub>M</sub>; it is symmetric in L<sup>2</sup>(μ<sup>(M)</sup>) with the Dirichlet form ∫|∇f|<sup>2</sup>dμ<sup>(M)</sup>. Two solutions with the same B satisfy $`\frac d{dt}|X_t-X_t'|^2\le-2|X_t-X_t'|^2`$, so |X<sub>t</sub>−X<sub>t</sub>′| ≤ e<sup>−t</sup>|X<sub>0</sub>−X<sub>0</sub>′|, and P<sub>t</sub> F has the Lipschitz constant e<sup>−t</sup> λ. Hence $`\mathrm{Var}(F)=2\int_0^\infty\int|\nabla P_tF|^2d\mu^{(M)}dt\le2\int_0^\infty e^{-2t}\lambda^2dt=\lambda^2`$.

Let F(φ) = f(∫φζ<sub>1</sub>,…, ∫φζ<sub>m</sub>) with f ∈ C<sub>c</sub><sup>∞</sup>(ℂ<sup>m</sup>; ℝ) and real ζ<sub>i</sub> ∈ C<sub>c</sub><sup>∞</sup>(−r,r), let ℓ ∈ ℕ, ℓ ≥ 2r, and $`S_nF(\varphi)=\frac1n\sum_{k=1}^nF(\varphi(k\ell+\cdot))`$. If 2πL ≥ (n+1)ℓ, then the functions ζ<sub>i</sub>(·−kℓ) with different k ∈ {1,…,n} have disjoint supports in 𝕋<sub>L</sub>. The gradient of S<sub>n</sub> F on ℱ<sub>M</sub> is the projection to ℱ<sub>M</sub> of $`\frac1n\sum_{k=1}^n\sum_{i=1}^mc_{k,i}\,\zeta_i(\cdot-k\ell)`$ with |c<sub>k,i</sub>| ≤ C<sub>F</sub>. So |∇S<sub>n</sub> F|<sup>2</sup> ≤ C<sub>F</sub>′/n and Var<sub>μ<sup>(M)</sup></sub>(S<sub>n</sub> F) ≤ C<sub>F</sub>′/n. For M → ∞ and then L → ∞ we get Var<sub>μ</sub>(S<sub>n</sub> F) ≤ C<sub>F</sub>′/n. (By the proof of [V3] Lemma 0, μ<sup>(M)</sup> is the law of Π<sub>M</sub> φ under Z<sub>M</sub><sup>−1</sup>ρ<sub>M</sub> dg<sub>L</sub>, where Π<sub>M</sub> φ → φ in L<sup>p+1</sup>(𝕋<sub>L</sub>) and ρ<sub>M</sub> → ρ in probability, ρ<sub>M</sub> ∈ (0,1] and Z<sub>M</sub> → Z > 0.) By the invariance of h and μ, ∫hF dμ = ∫h S<sub>n</sub> F dμ and ∫S<sub>n</sub> F dμ = ∫F dμ; so for n → ∞ we get ∫hF dμ = ∫h dμ ∫F dμ. The functions F (with all m, r, f, ζ<sub>i</sub>) are dense in the real space L<sup>2</sup>(μ), so h = ∫h dμ almost everywhere. □

**Lemma 10 (one good solution is enough).** *Let p > 1, 0 ≤ β ≤ 1, A, K ≥ 1, τ ∈ (0,1]. Let u, v ∈ C([0,τ]×ℝ) be solutions of (NLS) with u(0) = v(0) that satisfy the three bounds in (X1) on [0,τ] with the constant A, and*
```math
|u(t,x)|^{p-1}+|v(t,x)|^{p-1}\le A\log(2+|x|)^{1+\beta}\qquad(0\le t\le\tau,\ x\inℝ).\qquad(7.6)
```
*Let $`J^K(u)=\{j\ge2:𝒢_{2^j}(u;[0,\tau])\le\frac\gamma4\log2^j+K\}`$. If ∑<sub>j∈J<sup>K</sup>(u)</sub> j<sup>−β</sup> = ∞, then u = v.*

Note that nothing is assumed about 𝒢<sub>R</sub>(v; ·).

*Proof.* Constants C, c, and what "large" means, depend only on p, A, K. Let w = u−v. For X ≥ 2 let T<sub>\*</sub>(X) be the largest s ∈ [0,τ] such that |w(t,x)| ≤ (log X)<sup>−p</sup> for all 0 ≤ t ≤ s, |x| ≤ X. It exists because w(0) = 0 and w is continuous, and it is nonincreasing in X. For x<sub>0</sub> ∈ ℝ let u<sup>0</sup> = u(·,x<sub>0</sub>+·), v<sup>0</sup> = v(·,x<sub>0</sub>+·), w<sup>0</sup> = u<sup>0</sup>−v<sup>0</sup>.

*(a) Preparation.* Let m ≥ 1 be a number that depends only on p, R ≥ 4 dyadic, |x<sub>0</sub>| ≤ R<sup>m</sup>. Then log(2+|x<sub>0</sub>+x|) ≤ (m+1) log(R+|x|); so u<sup>0</sup>, v<sup>0</sup> satisfy (1.1) with δ = δ<sub>p</sub>, A<sub>0</sub> = CA, and (1.2) and Proposition 1 can be applied to them. *Claim: if R is large, t ∈ [0,τ] and $`\|P_{\le R}w^0(t)\|_\sigma^2\le R^{-\frac{3\gamma}4+8\delta_p}`$, then |w(t,x<sub>0</sub>)| ≤ R<sup>−γ/6</sup>.* By (1.2) $`|P_{>R}w^0|\le CR^{-\frac12+\delta_p}(\log R)^{\frac12}`$ on [−1,1], and σ ≥ 2<sup>−5</sup> there; so ∫<sub>−1</sub><sup>1</sup> |w<sup>0</sup>(t,x)|<sup>2</sup>dx ≤ R<sup>−0.7γ</sup> for large R (recall γ ≤ 1, δ<sub>p</sub> = γ/1000). Let 𝗆 = |w(t,x<sub>0</sub>)|. By (X1), |w<sup>0</sup>(t,x)| ≥ 𝗆/2 for |x| ≤ ρ, where $`\rho=\min\{1,(c\,𝗆(\log R)^{-\frac12})^{2/(1-2\delta_p)}\}`$. So 𝗆<sup>2</sup>ρ ≤ CR<sup>−0.7γ</sup>. As $`2+\frac2{1-2\delta_p}\le4.01`$ and $`\frac{0.7}{4.01}>\frac16`$, the claim follows.

*(b) Up to the time T<sub>\*</sub>(X) the function v is controlled by u.* Let j ∈ J<sup>K</sup>(u) be large, R = 2<sup>j−1</sup>, X = 4<sup>j</sup> = (2R)<sup>2</sup>. *Claim:*
```math
|w(t,x)|\le X^{-c_1}\quad\text{for }0\le t\le T_*(X),\ |x|\le\tfrac X2,\qquad c_1=\tfrac\gamma{13}.\qquad(7.7)
```
Let I = [0,T<sub>\*</sub>(X)] and |x<sub>0</sub>| ≤ X/2 = 2R<sup>2</sup>. If |x| ≤ R<sup>2</sup>, then |x<sub>0</sub>+x| ≤ 3R<sup>2</sup> ≤ (2R)<sup>2</sup>. As D<sub>1</sub>(R) ≤ D<sub>1</sub>(2R), we have G<sub>R</sub>[u<sup>0</sup>\](t,y) ≤ G<sub>2R</sub>[u\](t,x<sub>0</sub>+y), and the cost of a path in 𝒢<sub>2R</sub> is not larger than in 𝒢<sub>R</sub>. So $`𝒢_R(u^0;I)\le𝒢_{2R}(u;[0,\tau])\le\frac\gamma4\log(2R)+K`$. On I×[−X,X] we have |w| ≤ (log X)<sup>−p</sup>, |u|+|v| ≤ C(log X)<sup>1/2</sup>, hence ||v|<sup>p−1</sup>−|u|<sup>p−1</sup>| ≤ 1 if X is large. So G<sub>R</sub>[v<sup>0</sup>] ≤ G<sub>R</sub>[u<sup>0</sup>]+1 and 𝒢<sub>R</sub>(v<sup>0</sup>; I) ≤ 𝒢<sub>R</sub>(u<sup>0</sup>; I)+4p. Since w(0) = 0, Proposition 1 gives
```math
\sup_{t\in I}\|P_{\le R}w^0(t)\|_\sigma^2\le(\log R)^3\exp\big(C_*+\tfrac\gamma4\log(2R)+K+2p\big)R^{-\gamma+7\delta_p}\le R^{-\frac{3\gamma}4+8\delta_p},
```
and by (a) |w(t,x<sub>0</sub>)| ≤ R<sup>−γ/6</sup> ≤ X<sup>−γ/13</sup> for t ∈ I.

*(c) After T<sub>\*</sub>(X) one can go on for some time.* *Claim: there is c<sub>2</sub> > 0 such that for the same X*
```math
T_*(\tfrac X4)\ge\min\big(\tau,\ T_*(X)+c_2(\log X)^{-\beta}\big).\qquad(7.8)
```
Let t<sub>1</sub> = T<sub>\*</sub>(X) < τ, I′ = [t<sub>1</sub>, min(τ,t<sub>1</sub>+c<sub>2</sub>(log X)<sup>−β</sup>)], let r be the largest dyadic number ≤ X<sup>c<sub>1</sub></sup>, and |x<sub>0</sub>| ≤ X/4. Then |x<sub>0</sub>| ≤ r<sup>m</sup> with m = 2/c<sub>1</sub>, and |x<sub>0</sub>+x| ≤ X/2 for |x| ≤ r<sup>2</sup>. By (7.6), 𝒢<sub>r</sub>(u<sup>0</sup>; I′) and 𝒢<sub>r</sub>(v<sup>0</sup>; I′) are at most $`4p|I'|A(\log(2+X))^{1+\beta}\le16pAc_2\log X\le\frac\gamma4\log r`$, if c<sub>2</sub> = c<sub>2</sub>(p,A) is small. By (7.7) |w<sup>0</sup>(t<sub>1</sub>,x)| ≤ X<sup>−c<sub>1</sub></sup> ≤ r<sup>−1</sup> for |x| ≤ r<sup>2</sup>, so with (V6) (for r instead of R) and |w<sup>0</sup>| ≤ Cℒ we get ‖w<sup>0</sup>(t<sub>1</sub>)‖<sub>σ</sub><sup>2</sup> ≤ Cr<sup>−1</sup>. By Proposition 1 on I′, with r instead of R,
```math
\sup_{t\in I'}\|P_{\le r}w^0(t)\|_\sigma^2\le(\log r)^3\exp\big(C_*+\tfrac\gamma4\log r\big)\big(Cr^{-1}+r^{-\gamma+7\delta_p}\big)\le r^{-\frac{3\gamma}4+8\delta_p},
```
and by (a) $`|w(t,x_0)|\le r^{-\gamma/6}\le(\log\frac X4)^{-p}`$ for t ∈ I′, |x<sub>0</sub>| ≤ X/4. For t ≤ t<sub>1</sub> this holds by the definition of T<sub>\*</sub>(X). This proves (7.8).

*(d) End of the proof.* Let j<sub>1</sub> < j<sub>2</sub> < … be the large elements of J<sup>K</sup>(u) and X<sub>i</sub> = 4<sup>j<sub>i</sub></sup>. As X<sub>i</sub> ≤ ¼X<sub>i+1</sub>, (7.8) gives $`T_*(X_i)\ge\min(\tau,T_*(X_{i+1})+c_2(\log X_{i+1})^{-\beta})`$. So $`T_*(X_i)\ge\min\big(\tau,c_2\sum_{k=i+1}^n(j_k\log4)^{-\beta}\big)`$ for all n > i, and T<sub>\*</sub>(X<sub>i</sub>) = τ for all i. By (7.7) |w| ≤ X<sub>i</sub><sup>−c<sub>1</sub></sup> on [0,τ]×[−½X<sub>i</sub>,½X<sub>i</sub>]; for i → ∞ we get w = 0. □

**Proof of Theorem H'.** *(H1)* By time reflection $`u\mapsto\overline{u(-t,x)}`$, as in the proof of (D1), it suffices to show u = v on [t<sub>0</sub>,T] for T > |t<sub>0</sub>|+1. Let A, τ, R<sub>1</sub> be such that on [−T,T] (X1) and (0.7) hold for both functions and (Y2) holds for u. If u(t<sub>1</sub>) = v(t<sub>1</sub>), t<sub>1</sub> ∈ [t<sub>0</sub>,T−τ], then Lemma 10 with β = 1 can be applied to u(t<sub>1</sub>+·), v(t<sub>1</sub>+·) on [0,τ], because J<sup>1</sup> contains all j with 2<sup>j</sup> ≥ R<sub>1</sub> and $`\sum\frac1j=\infty`$. So u = v on [t<sub>1</sub>,t<sub>1</sub>+τ], and after finitely many steps on [t<sub>0</sub>,T]. Now let 1 < p ≤ 6 and Law(φ) = μ. Then u(t) = S<sub>t</sub> φ is almost surely in 𝒴<sub>p</sub>, and it is a random invariant solution. By (G1) in Lemma 8(a), applied to u(·−T) on [0,2T], and the Borel-Cantelli lemma, almost surely for each T ∈ ℕ there is A with $`|u(t,x)|\le A\log(2+|x|)^{\frac2{p+3}}`$ for |t| ≤ T. As $`\frac2{p+3}\le\frac2{p-1}`$, u satisfies the bound in (0.7), and the last statement of (H1) follows.

*(H2), first part.* Let u be a random invariant solution. If Ψ exists, then u(t) = S<sub>t</sub> u(0), so S<sub>t</sub> preserves μ; and u(s+·) is again a random invariant solution, so $`S_{t+s}u(0)=u(t+s)=\Psi(u(s))(t)=S_tS_su(0)`$ almost surely. The proof of Corollary G' (b) uses the restriction p ≤ 6 only through Theorem F', and there only through the fact that random invariant solutions are determined by their data; so it works for this p.

*(H2), second part.* We show: (\*) *if for some random invariant solution u, some t<sub>0</sub> ∈ ℝ and some τ ∈ (0,1] the event ∑<sub>j∈J</sub> j<sup>−β<sub>p</sub></sup> = ∞, where J is defined as in (0.8) but with γ/4 in place of M, has positive probability, then the invariant dynamics is unique.*

*(\*) implies the statement.* Let M ≥ 1, n ≥ 5M/γ, and let I = [t<sub>0</sub>,t<sub>0</sub>+τ] be divided into adjacent intervals I<sub>1</sub>, …, I<sub>n</sub> of length τ/n. For dyadic R ≥ 4 we have
```math
𝒢_R(u;I)\ge\sum_{i=1}^n𝒢_R(u;I_i)-(n-1)\tfrac{3\gamma}{100}\log R .
```
Indeed, in (0.3) it is enough to consider paths with values in [−R<sup>2</sup>,R<sup>2</sup>], because the projection to this interval does not increase the cost and does not decrease G<sub>R</sub>[u\](t,y(t)); and if such paths on I<sub>1</sub>, …, I<sub>n</sub> are joined, then each of the n−1 new jumps costs at most κ<sub>0</sub> log(1+2R<sup>2</sup>) ≤ 3κ<sub>0</sub> log R. So if 𝒢<sub>R</sub>(u; I) ≤ M log R, then $`𝒢_R(u;I_i)\le\frac\gamma4\log R`$ for at least one i; otherwise 𝒢<sub>R</sub>(u; I) > n(¼−3/100)γ log R > M log R. Hence, if for I and M the sum in (0.8) is infinite with positive probability, then for at least one i the sum for I<sub>i</sub> and γ/4 is infinite with positive probability, and by (\*) the invariant dynamics is unique. So if it is not unique, then almost surely (0.8) holds for all M ∈ ℕ and all intervals with rational end points. Since every interval contains an interval with rational end points, property (i) of Section 2 gives (0.8) for all t<sub>0</sub>, τ, M.

*Proof of (\*).* Since u(t<sub>0</sub>+·) is again a random invariant solution, we may assume t<sub>0</sub> = 0. For v ∈ C([0,τ]×ℝ) we write v ∈ ℬ if v is a solution of (NLS) and there is A ∈ ℕ such that on [0,τ] the bounds in (X1) hold with the constant A and $`|v(t,x)|\le A\log(2+|x|)^{\frac2{p+3}}`$. Then (7.6) holds with β = β<sub>p</sub> and another A, because $`\frac{2(p-1)}{p+3}\le1+\beta_p`$. By Lemma 8(a) with δ = δ<sub>p</sub> and the Borel-Cantelli lemma, for every random invariant solution ũ and each fixed s ∈ ℝ the restriction of ũ(s+·) to [0,τ] belongs to ℬ almost surely.

Let 𝒱 be the set of v ∈ ℬ for which there is K ∈ ℕ with ∑<sub>j∈J<sup>K</sup>(v)</sub> j<sup>−β<sub>p</sub></sup> = ∞. This is a Borel set in C([0,τ]×ℝ), because ℬ is a countable union of closed sets and 𝒢<sub>2<sup>j</sup></sub>(·; [0,τ]) is continuous (property (iii) of Section 2). By Lemma 10, if v ∈ 𝒱, ṽ ∈ ℬ and v(0) = ṽ(0), then v = ṽ. In particular v ↦ v(0) is injective on 𝒱; so by the theorem of Lusin and Souslin its image 𝒜 ⊂ C(ℝ) is a Borel set, and the inverse map Φ: 𝒜 → 𝒱 is Borel.

𝒜 is invariant under translations: let v ∈ 𝒱, x<sub>0</sub> ∈ ℝ, v<sup>0</sup> = v(·,x<sub>0</sub>+·). Clearly v<sup>0</sup> ∈ ℬ. If R ≥ |x<sub>0</sub>|<sup>1/2</sup>, then |x| ≤ R<sup>2</sup> implies |x<sub>0</sub>+x| ≤ (2R)<sup>2</sup>, and as in (b) 𝒢<sub>R</sub>(v<sup>0</sup>; [0,τ]) ≤ 𝒢<sub>2R</sub>(v; [0,τ]). So j+1 ∈ J<sup>K</sup>(v) implies j ∈ J<sup>K+1</sup>(v<sup>0</sup>) for all large j, and v<sup>0</sup> ∈ 𝒱. By (M4) μ(𝒜) ∈ {0,1}. As J ⊂ J<sup>1</sup>(u), the assumption in (\*) gives μ(𝒜) = ℙ(u(0) ∈ 𝒜) > 0, so μ(𝒜) = 1.

Let ũ be any random invariant solution. For each k ∈ ℤ almost surely ũ(kτ) ∈ 𝒜 and ũ(kτ+·)|<sub>[0,τ]</sub>∈ ℬ, so ũ(kτ+·)|<sub>[0,τ]</sub>= Φ(ũ(kτ)). The function $`\overline{\tilde u(-t,x)}`$ is also a random invariant solution, because μ is invariant under complex conjugation; so $`\overline{\tilde u(-\cdot)}|_{[0,\tau]}=\Phi(\overline{\tilde u(0)})`$, and the same for the next intervals. By iteration ũ = Ψ(ũ(0)) almost surely, with a Borel map Ψ that is constructed from Φ and does not depend on ũ. (We put Ψ(φ) = 0 if one of the iterates is not in 𝒜.)

*(H3)* Let 2ϵ<sub>0</sub> > 0 be a number below the left side of (0.9), and let u be a limit in law of any sequence u<sub>L<sub>k</sub></sub>, L<sub>k</sub> → ∞ (the laws are tight, as in the proof of Corollary G'); it is a random invariant solution. For each large dyadic R we have ℙ(𝒢<sub>R</sub>(u<sub>L</sub>; [0,τ]) ≤ M log R) ≥ ϵ<sub>0</sub> for all large L. By property (iii) of Section 2 the set {v: 𝒢<sub>R</sub>(v; [0,τ]) ≤ M log R} is closed, so ℙ(𝒢<sub>R</sub>(u; [0,τ]) ≤ M log R) ≥ ϵ<sub>0</sub> for each large dyadic R. Let J be as in (0.8) with t<sub>0</sub> = 0 and the numbers τ, M of (0.9), and $`Y_n=\frac1n\#(J\cap[1,n])\in[0,1]`$. Then 𝔼Y<sub>n</sub> ≥ ϵ<sub>0</sub>/2 for large n, so ℙ(Y<sub>n</sub> ≥ ϵ<sub>0</sub>/4) ≥ ϵ<sub>0</sub>/4, and by Fatou's lemma (ℙ(lim sup<sub>n</sub> A<sub>n</sub>) ≥ lim sup<sub>n</sub> ℙ(A<sub>n</sub>)) with probability ≥ ϵ<sub>0</sub>/4 we have Y<sub>n</sub> ≥ ϵ<sub>0</sub>/4 for infinitely many n. For these n, $`\sum_{j\in J,j\le n}j^{-\beta_p}\ge\frac{\epsilon_0}4n^{1-\beta_p}`$. As β<sub>p</sub> < 1, the event ∑<sub>j∈J</sub> j<sup>−β<sub>p</sub></sup> = ∞ has positive probability, and the claim follows from (H2). □

**Proof of Theorem I'.** Let $`𝖺=\frac{p-1}{p+1}\in(0,1)`$. For N ≥ 1 the kernel is κ<sub>N</sub>(z) = Nκ<sub>1</sub>(Nz) with a Schwartz function κ<sub>1</sub>. Constants depend on p, T, 𝗁, but not on L, N. Lemma 8(b) holds with the same proof also for L = ∞, N < ∞, i.e. for random solutions u of (NLS<sub>N</sub>) on ℝ×ℝ with Law(u(t)) = μ for all t; the proof uses only (M1), (M2) and the equation.

*Local energy. Let u be as in Lemma 8(b), L ≤ ∞, N < ∞. There is A<sub>1</sub> such that for large dyadic R with probability ≥ 1−CR<sup>−10</sup>, in addition to (7.3),*
```math
\int_x^{x+1}|u(t,y)|^{p+1}dy\le A_1ℒ(x)\qquad(0\le t\le T,\ x\inℝ).\qquad(7.9)
```
By (V1), (M3) with K = 1, χ = 1<sub>[k,k+2]</sub>, for fixed t and k ∈ ℤ: $`ℙ(\int_k^{k+2}|u(t,y)|^{p+1}dy>C'\log(R+|k|))\le C(R+|k|)^{-20}`$ if C′ is large. So with probability ≥ 1−CR<sup>−10</sup> this integral is ≤ C′ log(R+|k|) for all k ∈ ℤ and all t ∈ [0,T]∩(R+|k|)<sup>−1</sup>ℤ. By (7.3) u changes on [k,k+2] by at most C log(R+|k|)<sup>p</sup>(R+|k|)<sup>−1/5</sup> ≤ 1 if t is replaced by the next smaller point of this grid. This gives (7.9).

*Comparison. Let u, ũ ∈ C([0,T]×ℝ) be solutions of (NLS<sub>N</sub>), 1 ≤ N < ∞, that satisfy (7.9) and the first bound in (7.3) for some large dyadic R, and w = u−ũ. Then*
```math
\sup_{0\le t\le T,|x|\le R^{1/2}}|w(t,x)|\le\exp\big(C(N^2+(N\log R)^{𝖺})\big)\Big(\sup_{|x|\le R}|w(0,x)|+R^{-4}\Big),\qquad(7.10)
```
*where C and the lower bound for R depend only on p, T, 𝗁, A<sub>0</sub>, A<sub>1</sub>.* Let θ(x) = (1+R<sup>−1/2</sup>|x|)<sup>−10</sup>, so θ(x) ≤ (1+|x−y|)<sup>10</sup>θ(y), and f(t) = sup<sub>x</sub> θ(x)|w(t,x)| < ∞. The equation is
```math
\partial_tw=i\kappa_N''*w-i\kappa_N*(f_p(u)-f_p(\tilde u))+i(w-\kappa_N*w),\qquad|f_p(u)-f_p(\tilde u)|\le C(|u|^{p-1}+|\tilde u|^{p-1})|w|=:V|w| .
```
As $`\int(N^{-2}|\kappa_N''(z)|+|\kappa_N(z)|)(1+|z|)^{10}dz\le C`$, the linear terms, multiplied by θ(x), are at most CN<sup>2</sup>f(t). For the nonlinear term we cut ℝ into the intervals $`I_k=x+[\frac kN,\frac{k+1}N)`$, k ∈ ℤ, where |κ<sub>N</sub>(x−y)|(1+|x−y|)<sup>10</sup> ≤ CN(1+|k|)<sup>−13</sup>. By Hoelder's inequality and (7.9), $`\int_{I_k}V\le CN^{-(1-𝖺)}ℒ(x+\frac kN)^{𝖺}\le CN^{-(1-𝖺)}(1+|k|)ℒ(x)^{𝖺}`$. So for |x| ≤ R
```math
\theta(x)|\kappa_N*(f_p(u)-f_p(\tilde u))|(t,x)\le f(t)\int|\kappa_N(x-y)|(1+|x-y|)^{10}V(t,y)dy\le C(N\log R)^{𝖺}f(t) .
```
For |x| > R we use (7.3): $`\theta(x)|\partial_tw(t,x)|\le CN^2\theta(x)ℒ(x)^p\le CN^2R^{-4}`$ for large R. So $`f(t)\le f(0)+\int_0^t\big(C(N^2+(N\log R)^{𝖺})f(s)+CN^2R^{-4}\big)ds`$, and f(0) ≤ sup<sub>|x|≤R</sub> |w(0,x)| + R<sup>−4</sup>. Gronwall's inequality gives (7.10), as θ ≥ 2<sup>−10</sup> on [−R<sup>1/2</sup>,R<sup>1/2</sup>].

*(I2), convergence.* We may assume that L is large and η ≤ 1 in (0.1). For i ≥ 0 let L<sub>i</sub> = 2<sup>i</sup> L, and let R<sub>i</sub> be the largest dyadic number ≤ L<sub>i</sub><sup>η</sup>. For N ≤ (log(2+L))<sup>b</sup> we apply (7.10) with R = R<sub>i</sub> to the pair u<sub>L<sub>i</sub>,N</sub>, u<sub>L<sub>i+1</sub>,N</sub> and to the pair $`\overline{u_{L_i,N}(-t)}`$, $`\overline{u_{L_{i+1},N}(-t)}`$, which also solve (NLS<sub>N</sub>) because 𝗁 is real and even. By (0.1), Lemma 8(b) and (7.9) the assumptions hold, and |w(0,x)| ≤ 2L<sub>i</sub><sup>−η</sup> for |x| ≤ L<sub>i</sub><sup>η</sup>, with probability ≥ 1−CL<sub>i</sub><sup>−η</sup>. As 2b < 1 and 𝖺(1+b) < 1, exp(C(N<sup>2</sup>+(N log R<sub>i</sub>)<sup>𝖺</sup>)) ≤ L<sub>i</sub><sup>η/4</sup>. So
```math
ℙ\Big(\sup_{|t|\le T,|x|\le R_i^{1/2}}|u_{L_i,N}-u_{L_{i+1},N}|>L_i^{-\eta/2}\Big)\le CL_i^{-\eta}.
```
Summation over i shows that u<sub>L<sub>i</sub>,N</sub> converges for i → ∞ almost surely, locally uniformly, to a random function u<sup>(N)</sup> ∈ C(ℝ×ℝ) (all T ∈ ℕ), and that the bound in (I2) holds with u<sup>(N)</sup> in place of S<sup>(N)</sup> φ. Clearly u<sup>(N)</sup>(0) = φ and Law(u<sup>(N)</sup>(t)) = lim μ<sub>L<sub>i</sub></sub> = μ. The bound |u| ≤ A<sub>0</sub>ℒ(x)<sup>1/2</sup> on [−T,T] holds for u<sub>L<sub>i</sub>,N</sub> with probability ≥ 1−CR<sup>−10</sup>, it is closed under locally uniform convergence, so it holds for u<sup>(N)</sup> with the same probability, and by the Borel-Cantelli lemma almost surely |u<sup>(N)</sup>(t,x)| ≤ A<sub>T</sub> log(2+|x|)<sup>1/2</sup> for |t| ≤ T. The equation, integrated in time, passes to the limit: for fixed (t,x) the terms with κ<sub>N</sub>″ and κ<sub>N</sub> converge in L<sup>1</sup>(ℙ), because the integrands converge almost surely for each (s,y) and have bounded second moments by (M1). So u<sup>(N)</sup> is a random solution of (NLS<sub>N</sub>) on ℝ×ℝ with Law(u<sup>(N)</sup>(t)) = μ.

*(I1)* Let 𝒵 be the set of all solutions of (NLS<sub>N</sub>) on ℝ×ℝ with (0.10) (for every T ≥ 1, with some A = A(T)). If u, ũ ∈ 𝒵 and u(t<sub>0</sub>) = ũ(t<sub>0</sub>), then (7.9) and the first bound in (7.3) hold on bounded time intervals for all dyadic R ≥ 4 with constants A<sub>0</sub>, A<sub>1</sub> that do not depend on R. So (7.10), applied after a translation (and reflection) in time, gives u = ũ for R → ∞, since 𝖺 < 1 and N is fixed. For fixed T and A the set of u that satisfy (0.10) and the equation on [−T,T] is closed under locally uniform convergence, so 𝒵 is a Borel set in C(ℝ×ℝ). It is invariant under translations in time. So as in the proof of (D2), r(u) = u(0) is injective on 𝒵, Σ<sub>N</sub> = r(𝒵) is a Borel set, S<sub>t</sub><sup>(N)</sup> φ = r<sup>−1</sup>(φ)(t) is a flow on Σ<sub>N</sub>, Borel in φ and continuous in t. By Lemma 8(b) for L = ∞, (7.9) and the Borel-Cantelli lemma every random solution u of (NLS<sub>N</sub>) on ℝ×ℝ with Law(u(t)) = μ for all t is almost surely in 𝒵; so u(t) = S<sup>(N)</sup><sub>t</sub> u(0). As u<sup>(N)</sup> is such a solution, μ(Σ<sub>N</sub>) = 1 and S<sup>(N)</sup><sub>t</sub> preserves μ. Moreover u<sup>(N)</sup> = S<sup>(N)</sup> φ, which completes the proof of (I2).

*(I3)* All statements depend only on the law of φ, so we may assume that φ belongs to a coupling with (0.1). By (I2), for each n there is L<sub>n</sub> ≥ 2<sup>n</sup> such that u<sub>n</sub> = u<sub>L<sub>n</sub>,N<sub>n</sub></sub> satisfies ℙ(d(u<sub>n</sub>,S<sup>(N<sub>n</sub>)</sup> φ) > 1/n) ≤ 1/n, where d is a metric of C(ℝ×ℝ). By the steps "Tightness" and "Limits" in the proof of Corollary G', which work for all p > 1, the laws of u<sub>n</sub> are tight and their limits are laws of random invariant solutions; so the same is true for S<sup>(N<sub>n</sub>)</sup> φ. If the invariant dynamics is unique for p, then u<sub>n</sub> → Sφ in probability by (H2), and so S<sup>(N<sub>n</sub>)</sup> φ → Sφ in probability. □

---

## 8. What this does and does not settle

* Settled for 1 < p ≤ 6: the periodic solutions converge almost surely, locally uniformly, on every fixed time interval, for every coupling with (0.1); the law of the limit at every time is the Gibbs measure; the limit is a measure preserving flow on a set of full measure, and it is the only solution with these data in the class 𝒴<sub>p</sub>. Moreover every solution, constructed in any way, whose law at every time is the Gibbs measure, or absolutely continuous with densities that are bounded in L<sup>q</sup>(μ) for some q > 1, locally uniformly in t, is given by this flow (Theorem F'); so couplings without a rate and regularised Hamiltonian flows lead to the same limit, in the sense of convergence in probability (Corollary G').
* For every p > 1 the whole problem is reduced to one statement about one solution on one short time interval: (0.4), i.e. $`𝒢_R(u_L;[0,\tau])\le\frac\gamma4\log R`$ with probability 1−O(R<sup>−c<sub>0</sub></sup>), for some fixed τ > 0. If one asks only for convergence in probability, it is enough that for some constants τ, M the bound 𝒢<sub>R</sub>(u<sub>L</sub>; [0,τ]) ≤ M log R holds with a probability that stays away from 0 as R → ∞ (Theorem H' (H3)), or that the probability of the event in (0.4) tends to 1 along some sequence R<sub>j</sub> → ∞, uniformly in L ≥ 4R<sub>j</sub><sup>2</sup> (Remark after the proof of Corollary G').
* For every p > 1 the limit L → ∞ exists and is unique, and leaves the Gibbs measure invariant, for the Hamiltonian equations that are regularised at high frequencies (Theorem I').
* Not settled: p > 6, in particular p = 7. No obstruction is proved. For these p we have only the criteria of Theorems C' and H', the uniqueness statements (D1) and (H1), Theorem I' for regularised equations, and Theorem E', which says that two possible limits with the same data are very close for short times, but nothing about convergence. Limits in law of subsequences exist and are solutions with (0.6) (the steps "Tightness" and "Limits" in the proof of Corollary G' work for all p > 1); what is missing is their uniqueness. By Theorem H' it could fail only if for every invariant solution 𝒢<sub>R</sub>/log R → ∞ at almost all dyadic scales (outside a set of density 0, see the remark after Theorem H'), on every time interval. *Added on 31 December 2026:* for odd p ≥ 5 the laws of u<sub>L</sub> converge (`NOTE-NON-DEGENERACY-ODD-POWERS.md`, Theorem 3), so all limits in law of subsequences of (u<sub>L</sub>) are equal. This does not settle the other questions of this item.
* *Where the argument stops (heuristic, not used above).* We use the scaled variables of Section 3; Λ = E<sup>λ</sup>, $`\lambda=\frac{2(p-1)}{p-5}`$ for p ≥ 21/4.
  (a) The number 6 is technical. It comes from the ultraviolet part of the energy: the truncation frequency k must be at least (mass in a cell)×E, and the typical energy νk per unit length must be small compared with (mass in a cell)<sup>−1</sup>. For the longest cells this means p ≤ 2+√17 = 6.12…; the rare cells give p < 6.016… with the choices made here.
  (b) There is a more serious limit at p = 3+⅔√33 = 6.829… All that is used about the evolution is conservation of mass, momentum and energy in localised form. The Morawetz estimate in a cell has the boundary term M<sup>3/2</sup> E<sup>1/2</sup>, where M is the mass in the shortest length for which the energy bound alone forces the density ≤ 1/E; so $`M=E^{\frac{p+1}2}`$, and peaks of size ≈ 1, one per unit of time, may persist for the time $`E^{\frac{3p+5}4}`$ as far as this estimate can tell. This time has to be shorter than Λ = E<sup>λ</sup>, i.e. 3p<sup>2</sup>−18p−17 < 0. For p = 7 one gets E<sup>6.5</sup> against Λ = E<sup>6</sup>. We found no other functional of the densities of mass, momentum and energy that gives more.
  (c) This loss does not seem to be an artefact of the estimate. For p = 7 we cannot exclude the following scenario: a medium of density D/E and length E<sup>5</sup>D<sup>−4</sup> (1 ≤ D ≪ E<sup>1/11</sup>), which stays practically at rest during the time Λ = E<sup>6</sup>, and in it a group of about E waves of frequency ≈ 1, which is kept together on a length ≲ E<sup>2</sup> by an exchange of mass and momentum with the medium and forms about one peak of size ≈ 1 per unit of time. The balance of mass, momentum and energy together with the size of the exchange at one peak does not exclude it, if the group is turned around slowly at the ends of the medium. But the scenario needs an almost perfect recycling of the waves: during the time Λ = E<sup>6</sup> only the energy ≲ E is available, so on average at most the mass ≈ E<sup>−5</sup> may be radiated and lost per peak, although each peak has mass ≈ 1, and each wave has to be focused about E<sup>5</sup> times.
  (d) So the exact point at which the present method fails for p = 7 is: *one needs a bound for the exchange of mass and momentum between the slowly varying medium of density 1/E and the focused waves which is better, in time average, than 1/E per peak; or a lower bound E<sup>−5+c</sup>, c > 0, for the mass that is radiated and lost, on average per peak, by a group of waves that forms one peak per unit of time.* The Gibbs measure does not help directly: the exceptional set at one given place must have probability ≤ e<sup>−cΛ</sup> (also for (0.9), because the supremum in 𝒢<sub>R</sub> runs over about R<sup>2</sup> places), while a bias of relative size E<sup>−1/2</sup> of the phases at Λ peaks, which would be sufficient for the scenario, has the much larger probability e<sup>−CΛ/E</sup>. Behind this there is a simple question about solutions u of (NLS) on ℝ with finite mass and energy, both ≤ m, m ≥ 1. The interaction Morawetz estimate $`\int\!\!\int\big((\partial_x|u|^2)^2+|u|^{p+3}\big)dxdt\le Cm^2`$ gives |{t: ‖u(t)‖<sub>∞</sub> ≥ 1}| ≤ Cm<sup>2</sup>. *Is this measure ≤ Cm<sup>2−c</sup> for some c > 0?* For p = 7 such a bound with c > 1/11, in a localised form that allows a background of small density, would exclude the scenario in (c).
  (e) We do not know whether (0.4) is true for p = 7, and we do not have a clear conjecture about the convergence. (0.4) is more than what is needed, because only chains of peaks that are connected by the propagation of waves produce growth; but the arguments in (c) do not exclude such chains either. On the other hand, let π(G) be the probability that within the time G<sup>−c</sup>, where c > 0 is small and fixed, a small perturbation near one given place is amplified by the factor e<sup>G</sup>. For 5 ≤ p ≤ 6 (0.5) gives π(G) ≤ exp(−G<sup>1+c′</sup>) with some c′ > 0. If for some p one had π(G) = e<sup>−o(G)</sup> as G → ∞, then the convergence itself should fail, because a perturbation of size R<sup>−C</sup> would become of size 1 at places of mutual distance R<sup>o(1)</sup>, spread from there, and after about log log R such steps, whose lengths form a geometric series, so in a short total time, be of size 1 at a positive fraction of all places. The scenario in (c), if it is dynamically possible, is of this kind. Against it speaks the following observation, which is only heuristic: a group of density 1/E with generic phases forms no peaks at all, so its phases would have to be prepared again and again. If this costs at least a fixed number c > 0 in the exponent per peak, then π(G) ≤ e<sup>−cG</sup>; and if the same is true for the chain functional, then (0.9) holds with a large constant M and the invariant dynamics is unique for every p. We have no proof of such a lower bound for the cost.

## 9. New and not new

* From BS and Bourgain (Comm. Math. Phys. 210 (2000), 605-620; this paper is not openly available; for this text we used its abstract and the descriptions in BS and in Section 1.4 of `papers/p165-gibbs-dynamics-nls-line.pdf`): the comparison of u<sub>L</sub> and u<sub>L/2</sub>, the localised frequency-truncated mass of w, the iteration in time with decreasing R, the bounds (G1), (G2), the couplings. From [V3]: the space-time weight and the normal form for the high frequencies, the use of the Brascamp-Lieb inequality for exponential moments of the energy in cells, the localised interaction Morawetz estimate with a forcing term (the identity is due to Colliander-Grillakis-Tzirakis and Planchon-Vega 2009), the scheme of the proof of Theorem D'.
* New in this file: (1) the criterion of Theorem C' with the chain functional 𝒢<sub>R</sub> and frequency dependent weights; it contains the criterion of [V3], has no parameters, and needs only a small multiple of log R on one short time interval. (2) Theorem B' for 21/4 < p ≤ 6: cells whose length is chosen by the local density; truncation frequency proportional to the length; the bound for the sum of the *excess* energies of many cells whose typical energy is much larger than log R; the count of narrow peaks. (3) Theorems A' and D' for 21/4 < p ≤ 6. (4) Theorem F' and Corollary G'. What was known: solutions with laws independent of time were constructed by compactness (Cacciafesta-de Suzzoni, arXiv:1512.02069v3, Theorem 1, for p ≥ 3; they remark that for the Schroedinger equation this can be deduced from Bourgain's paper; see also BS, Section 1.2, and, for the plane, Barashkov and Laarne, arXiv:2211.16111v5, Theorem 1.2, with a weaker result for the Schroedinger equation); part (a) of Corollary G' is the usual argument with Liouville's theorem; for 1 < p ≤ 3 uniqueness and continuous dependence on the data are due to Bourgain. The abstract of his paper of 2000 says "If p ≤ 4, uniqueness and continuous dependence on the initial data may be shown" (his p is our p+1; see also BS, Section 1.1 and footnote 2), and the paper ends with "For p > 4, the uniqueness issue remains open" (p. 620). According to Section 1.4 of `papers/p165-gibbs-dynamics-nls-line.pdf` the class is given by bounds of the type (X1) (second-hand descriptions: Dodson, Soffer and Spencer, arXiv:2003.08849v2, Section 1.1; Cacciafesta and de Suzzoni, arXiv:1512.02069v3, Remark 1.2). So for p ≤ 3 we claim no novelty for (D1) and (H1). In his survey, Proc. Natl. Acad. Sci. USA 99 (2002), 15262-15268, Section 11, Problem (iii), the corresponding sentence is printed as "For p ≥ 4 in Eq. 11.21, existence of a unique invariant dynamics in the limit for L → ∞ may be shown", for the same equation. We read this as a misprint for p ≤ 4, which is the condition in the abstract and in the last sentence of the paper of 2000 and in the description of its proof in BS; so we do not count it as an announcement of uniqueness for powers above the cubic one. BS, Remark 1.2, mention that for couplings without a rate a subsequence of u<sub>L</sub> converges. New, as far as we know: the uniqueness for 21/4 < p ≤ 6 (for 3 < p ≤ 21/4 uniqueness in an explicit class is Theorem D of [V3]); for all 1 < p ≤ 6, that uniqueness needs no condition on the solution except its laws at fixed times; and, as a consequence, the convergence in probability of the whole sequence for couplings without a rate (for p ≤ 3 a statement of this kind may be contained in Bourgain's paper, see BS, Remark 1.2) and for regularised flows. The idea has precedents: Lanford, Proc. ICM Vancouver 1974, 377-381, uses the invariance of Gibbs states to get a priori bounds for almost every initial point of an infinite system of particles; these bounds give uniqueness, and the approximations converge in measure. Ambrosio and Figalli, arXiv:0803.1359v1, Theorem 1.2, prove uniqueness of flows whose laws at fixed times have densities bounded in L<sup>r</sup> of a Gaussian measure; this is the same kind of assumption as in the second part of Theorem F', but the method is different, and (NLS) does not satisfy the hypotheses on the vector field there. (5) Theorem H': one good solution is enough, and the dichotomy for all powers. It uses the difference estimate of Proposition 1 and the ergodicity of μ under translations, which follows from the convexity of the potential in a standard way. Another standard way to ergodicity is the spectral gap of the associated Markov process; for the real-valued measure with quartic potential see Forlano, Killip and Visan, arXiv:2401.04292v1, Lemma 2.10 and Corollary 2.11 (mixing under translations). (6) Theorem I'. Its proof is simple, but we have not seen the statement for p > 5. That the infinite volume limit is easier for regularised flows is known. Forlano, Killip and Visan, arXiv:2401.04292v1, Theorem 5.2 and Propositions 5.5 and 5.6, prove convergence, uniqueness and invariance for the regularised flows H<sub>κ</sub> of the mKdV equation; there the regularisation is removed afterwards by commuting flows (Section 6), which are not available for (NLS<sub>N</sub>). Related: global existence for the cubic equation on ℝ with a regularised nonlinearity and smooth bounded data (Dodson, Soffer and Spencer, arXiv:2003.08849v2, Theorem 2); existence, uniqueness and approximation by finite boxes for the cubic lattice equation, with data that include Gibbs data on ℤ (Vuoksenmaa, arXiv:2303.06325v1, Theorems 2.6 and 7.3). (7) Only the formulation of Theorem E' for p > 5. The estimate behind it is not new: it follows from the proof of BS Prop. 5.4 (stated there for all p ≥ 3) if R is chosen depending on t.
* The literature search of 29 December 2026 (arXiv listings 2025-2026) found no result for p > 5 that is later than BS, apart from [V3]. A further search on 30 December 2026, made in one of the audits (`AUDIT-LARGER-P-C.md`; arXiv API; public API of hexagonmath.org; zbMATH Open, including the works that cite Bourgain's paper of 2000; GitHub), found nothing for p > 5 on the line with Gibbs data and nothing on uniqueness of the invariant dynamics.
* Script: `checks/check_exponents.py` (exact rational arithmetic: the table of Lemma 7 and the algebraic identities of Section 6; the monotonicity in p is proved in the text and only illustrated by the script).
