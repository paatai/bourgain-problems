<!-- Blind reconstruction: P128, class U for symmetric Cantor sets (Theorem and special case).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-28a57655-417c-5b45-afb0-ef01d7903f57) that saw only the statement, three facts proved earlier (F1)-(F3) and one sentence of hint, not our proof; last part sent 18:28 UTC, 22 December 2026;
4 part(s), joined here without changes by the coordinator. No human has checked this text. -->

FINAL REPORT, part 1 of 4 (sent about 18:30 UTC; it replaces the interim state of 19:30).

VERDICTS
- THEOREM: RECONSTRUCTED. Complete proof, sections 2-9 of BLIND.md.
- SPECIAL CASE: RECONSTRUCTED for all 0 < β < 1. Section 10, as a corollary of the THEOREM.

How far this is checked: I went through every line by hand twice and found no gap. By machine I checked only numerical constants, three formulas, and part of the gap geometry in a simplified model. The analytic arguments, including the bootstrap, are checked by hand only (details at the end of section 11).
Where a second reader should look hardest: Lemma 4 (geometry of captured gaps), Lemma 7 (a priori bound), section 8 Case 2 (points near small gaps).
Rules kept: repository not opened, no web search, no git.

The complete text of BLIND.md follows in parts 1-4.

==================== BLIND.md ====================

# BLIND — independent proof attempt

Statement saved on Tue Dec 22 2026, 17:28 UTC (work started 17:28 UTC).

## 0. The statement, word for word

SETTING. T = R/2πZ is the unit circle; points are given by their angles, |x-y| in [0,π] is the distance on T, |A| is the length of a set A. Let ε_j in (0,1) for j >= 1. Let E be the symmetric Cantor set that is obtained from a closed arc E_0 of length L_0 < 2π if in step j = 1, 2, ... one removes from each of the 2^{j-1} remaining arcs the open middle arc of relative length ε_j. Let P_k = Π_{j<=k}(1-ε_j) and suppose that P_k -> 0; so |E| = 0. The gaps of E are the components of T \ E (the arc T \ E_0 and the arcs that were removed). Let J_E be the space of all functions Φ, continuous on the closed unit disc and analytic inside, with Φ(0) = 0 and ∫_ℓ Im Φ dθ = 0 for every gap ℓ of E. We say that E is in the class U if Φ = 0 is the only function in J_E with Re Φ = 0 on E. (Background: this holds if and only if every real function u that is harmonic in the disc, C^1 up to the circle, and satisfies u = 0 and D_n u = 0 on E vanishes identically; Φ = z(u_x - i u_y).)

THEOREM. Let (a_j) be a non-increasing sequence of positive numbers with a_{j+1}/a_j -> 1 and Σ_j a_j² < ∞, and let ε_j <= a_j for all large j. Put h_k = a_k + Σ_{j>k} a_j². If limsup_{k->∞} P_k/h_k = ∞, then E is in U.
SPECIAL CASE. If ε_j = β/(j+1) with 0 < β < 1, then E is in U. (Here a_j = β/j, h_k is comparable to 1/k and P_k to k^{-β}.)

FACTS that you may use without proof (they were proved and checked before; do not spend time on them).
 (F1) Let Φ in J_E, |Φ| <= 1, g = Im Φ on T. Then Φ(z) = (i/2π) ∫_T g(θ) (e^{iθ}+z)/(e^{iθ}-z) dθ in the disc. If x in E, and the gaps are divided into two families with unions G_1, G_2 such that x is not in the closure of G_2, then
   | Re Φ(x) + (1/2π) ∫_{G_2} g(θ) cot((x-θ)/2) dθ | <= (max|g|/4π) ∫_{G_1} dist(θ,E) sin^{-2}((x-θ)/2) dθ.
 (F2) A weaker theorem is known: if Σε_j² < ∞ and limsup P_k log(1/η_k) = ∞ with η_k = Σ_{j>k}ε_j², then E is in U. Its proof: at points b of E that are not close to gaps of generation > k (relative to their size) the gaps of generation > k contribute only O(η_k) up to logarithms to Re Φ(b) = 0; so the part Φ_k of Φ that comes from the gaps of generation <= k is very small on most of E_k (the union of the arcs that remain after k steps), and Jensen's inequality for Φ_k gives Φ_k(α) -> 0 along a sequence of k, while Φ(α) - Φ_k(α) = O(|E_k|). This theorem does not contain the special case above for any β > 0.
 (F3) If Σ_k P_k < ∞, then E is not in U (Carleson). So the special case is false for β > 1; this is a test for your proof.

HINT (one sentence): let Φ^{(j)} be the part of Φ that comes from the gaps of generation <= j; the far field of a small gap ℓ of generation j is a contour integral of Φ^{(j)} over a circle of radius R|ℓ| around ℓ, where Φ^{(j)} is already small by the maximum principle and harmonic measure; feed this estimate into itself with bounds of the form |Φ^{(j)}| <= N exp(-M_j) on T minus the gaps of generation <= j, M_j = c/h_j, and treat small gaps that are too close to a much larger gap together with the larger gap.

TASK. (1) Save the statement word for word with the time at the top of BLIND.md. (2) First check whether the statement could be false (compare with (F3); why does the argument stop at β = 1?). (3) Prove the theorem completely, with all details, or refute it. If the full statement resists, prove the special case for all β < 1; if that resists, prove it for a smaller range of β, for example β < 1/2, and say exactly what is missing. (4) Reread your proof as a hostile referee: order of the constants, independence of the number of generations that you truncate at, points close to large gaps, sums over all gaps of one generation, the maximum principle with exceptional points, the bootstrap (finiteness of the quantity that you absorb).

(End of the statement.)

## 1. Verdict, idea, comparison with (F3)

THEOREM: RECONSTRUCTED (complete proof in sections 2-9).
SPECIAL CASE: RECONSTRUCTED for all 0 < β < 1 (section 10, a corollary of the THEOREM).

Idea. Around a gap of generation i and (virtual) size s_i ~ a_iλ_i (λ_i = length of the arcs of E_i) take a circle of radius r_i = M_is_i, M_i ~ c/h_i. Because M_ia_i <= c, this is <= cλ_i. Seen from this circle the gap has harmonic measure ~ s_i/r_i = 1/M_i, so a bound Q e^{-M_i} for the part of Φ that comes from the generations <= i, valid on T minus these gaps, costs only a bounded factor on the circle. The far field of the gap is then <= C Qe^{-M_i}(r_i/dist)², and
Σ_{i>j}(r_i/λ_i)²e^{-M_i} ~ Σ_{i>j}c²(a_i²/h_i²)e^{-c/h_i} <= C c²∫_0^{h_j}e^{-c/h}h^{-2}dh = C c e^{-M_j}: a small multiple of e^{-M_j}. This closes the bootstrap. Two things need care: (A) gaps that are too close to a much larger gap; they are put into one group with it; (B) points of T that are close to small gaps; there one uses that E contains, at a suitable scale, a Cantor set of large capacity that avoids all small gaps.

Could the statement be false? Let k be large, n > k, n-k <= 1/h_k. By Cauchy-Schwarz Σ_{k<j<=n}a_j <= ((n-k)Σ_{j>k}a_j²)^{1/2} <= ((n-k)h_k)^{1/2} <= 1, hence P_n/P_k >= exp(-Σ_{k<j<=n}(a_j+a_j²)) >= e^{-2}. There are at least 1/h_k indices n >= k with n-k <= 1/h_k, so

    P_k/h_k <= e² Σ_{n>=k} P_n   (k large).

So limsup P_k/h_k = ∞ implies ΣP_n = ∞: the hypotheses of the THEOREM and of (F3) exclude each other. For ε_j = β/(j+1) the main estimate (8.3) below, |Ψ_k| <= 2exp(-c/h_k) <= 2exp(-c'k) on most of E_k, is true for every β > 0 (a sort of automatic Hölder regularity). It is used through Jensen's inequality, and ∫_{E_k}log|Ψ_k| is about -|E_k|/h_k ~ -k^{1-β}. This tends to -∞ only for β < 1; for β = 1 it is only bounded away from 0, for β > 1 it tends to 0, and there is no contradiction with (F3).

## 2. Notation and elementary facts

Let Φ in J_E, Re Φ = 0 on E; we may assume |Φ| <= 1. g = Im Φ on T; |g| <= 1, ∫_ℓ g = 0 for every gap ℓ.

Coordinates: z = e^{iw}; H = {Im w > 0} corresponds to the disc (w -> i∞ to z = 0). All functions of w are 2π-periodic; I write Φ(w) for Φ(e^{iw}). For w in C, t in R: ‖w-t‖ = min_k|w-t-2πk|; dist(w,A) = inf_{t in A}‖w-t‖. In small discs D(x,r), x in T, I use the local coordinate w.
If |Re ζ| <= π then |sin(ζ/2)| >= |ζ|/π, because |sin(p+iq)|² = sin²p+sinh²q >= (4/π²)(p²+q²) for |p| <= π/2. So

(2.1)  |sin((w-t)/2)| >= ‖w-t‖/π.

For a family A of gaps let ∪A be its union. A limit point of ∪A that is not in ∪A lies in E. Let

    Φ_A(w) = -(1/2π)∫_{∪A} g(t)cot((w-t)/2)dt   (w not in closure(∪A)),   Φ_ℓ = Φ_{{ℓ}}.

As (e^{iθ}+e^{iw})/(e^{iθ}-e^{iw}) = i cot((w-θ)/2), the representation in (F1) and |E| = 0 give

(2.2)  Φ = Φ_A+Φ_{A'} in H, where A' is the family of all gaps that are not in A.

Φ_A is analytic off closure(∪A); Φ_A(conj w) = conj Φ_A(w), so Φ_A is real on T \ closure(∪A); Φ_A(w) -> 0 as Im w -> ±∞, because cot((w-t)/2) -> ∓i and ∫_{∪A}g = 0. In the disc Φ_A is the Herglotz integral of a bounded function, hence in the Hardy space H², and (Jensen)

(2.3)  log|Φ_A(w)| <= ∫_T Po(w,t) log|Φ_A(t+i0)|dt   (w in H),   Po = Poisson kernel.

With v = Im w: Po(w,t) = sinh v/(4π|sin((w-t)/2)|²) <= (π/4)sinh v/‖w-t‖², so

(2.4)  Po(w,t) <= Im w/‖w-t‖²   for 0 < Im w <= 1.

For one gap ℓ with centre x_ℓ we may subtract cot((w-x_ℓ)/2) from the kernel (∫_ℓ g = 0); by (2.1)

(2.5)  |Φ_ℓ(w)| <= (1/2π)|ℓ|·(|ℓ|/2)·(1/2)π²/dist(w,ℓ)² = (π/8)|ℓ|²/dist(w,ℓ)²   (w not in closure(ℓ)).

## 3. Constants and sequences

Order of choice: b = 10, κ = 1/20, then K_2, K, θ_*, τ (all absolute), then j_0 (depends on (a_j)), at the very end s > 0. Possible values:

    K_2 = 10^6,  K = 10^{10},  θ_* = 10^{-60},  τ = 10^{-62}.

What is used: (k1) 33τ <= θ_*; (k2) K^5θ_* <= 10^{-10}; (k3) 28·200·K_2 <= K; (k4) 10K_2θ_* <= 10^{-2}; (k5) 540(1602·40τ+765K_2^{-2}) <= 3·10^{-6}; (k6) 11·2500²τ² <= 1; (k7) τ <= 10^{-2}.

j_0 is so large that for all i >= j_0: ε_{i+1} <= a_{i+1}, a_i <= τ, η_i := Σ_{k>i}a_k² <= τ², h_i <= (1+τ)h_{i+1}, h_i <= 1.
(h_i-h_{i+1} = (a_i-a_{i+1})+a_{i+1}² = o(a_{i+1}) = o(h_{i+1}); here a_{i+1}/a_i -> 1 is used.)

Put c_* = τh_{j_0} <= τ. For s > 0 (fixed until section 9) and i >= j_0 let

    M_i = b+c_*/(h_i+s).

(3.1)  10 <= M_{j_0} <= 11,  M_i <= M_{i+1} <= (1+τ)M_i,  M_i <= b+c_*/s.
(3.2)  θ_i := 3a_iM_i <= 30τ+3c_*a_i/h_i <= 33τ <= θ_*   (i > j_0).
(3.3)  Σ_{i>j}θ_i²e^{-(M_i-M_j)} <= σ := 40τ   for all j >= j_0, uniformly in s.

Proof of (3.3). θ_i² <= 18b²a_i²+18c_*²a_i²/(h_i+s)². The first terms have the sum <= 18b²η_j <= 1800τ² <= 18τ. For the second ones, a_i² <= a_{i-1}-a_i+a_i² = h_{i-1}-h_i (monotonicity).
Let ψ(h) = (h+s)^{-2}exp(-c_*/(h+s)) = c_*^{-1}(d/dh)exp(-c_*/(h+s)). On [h_i,h_{i-1}] we have ψ(h) >= (h_{i-1}+s)^{-2}exp(-c_*/(h_i+s)) >= (1+τ)^{-2}ψ(h_i). Hence
Σ_{i>j}a_i²ψ(h_i) <= (1+τ)²∫_0^{h_j}ψdh <= (1+τ)²c_*^{-1}exp(-c_*/(h_j+s)), and the second terms contribute at most 18c_*²(1+τ)²c_*^{-1} <= 20c_* <= 20τ. ∎

(continued in part 2 of 4)

FINAL REPORT, part 2 of 4: BLIND.md, sections 4 and 5.

## 4. Geometry: captured gaps, roots, the families A_j and B_j

Generations. For i >= j_0, E_i consists of 2^i closed arcs of length λ_i = L_0P_i/2^i ("E_i-arcs"), and for i > j_0

(4.1)  ((1-τ)/2)λ_{i-1} <= λ_i <= λ_{i-1}/2.

The 2^{j_0} components of T \ E_{j_0} are called old gaps; they all get the generation j_0. The gaps that are removed in step i > j_0 are new and have generation i; their length is ε_iλ_{i-1} <= 2a_iλ_i/(1-τ) <= s_i := 3a_iλ_i.
Put r_i := M_is_i = θ_iλ_i for i > j_0 and r_{j_0} := θ_*λ_{j_0}. So r_i <= θ_*λ_i for all i >= j_0, and |ℓ| <= s_i = r_i/M_i <= r_i/10 for new gaps ℓ.
The gaps of generation <= i are the components of T \ E_i, so there is an E_i-arc between any two of them. Therefore:

(4.2)  two different gaps of generations i, i' have distance >= λ_{max(i,i')}; if i = i' > j_0, the distance is >= 2λ_i.
(4.3)  for i >= i' >= j_0, p = i-i':  M_i <= 2^{p/8}M_{i'} and r_i <= 2^{-3p/4}r_{i'};  if i' = j_0, r_i <= 2^{-p}r_{j_0}.

(Proof of (4.3): 1+τ <= 2^{1/8}; r_i/r_{i'} = (M_i/M_{i'})(a_i/a_{i'})(λ_i/λ_{i'}) for i' > j_0; r_i/r_{j_0} = (θ_i/θ_*)(λ_i/λ_{j_0}).)

DEFINITION. Let ℓ, f be gaps of generations i > i'. ℓ is captured by f, in symbols ℓ ≺ f, if dist(ℓ,f) <= K2^{-(i-i')/4}r_{i'}. A chain is a sequence ℓ^0 ≺ ℓ^1 ≺ ... ≺ ℓ^n, n >= 0; the generations decrease along it. A root is a gap that is not captured by any gap; old gaps are roots.

LEMMA 1. (a) If ℓ ≺ f (generations i > i'), then 2^{-(i-i')} <= Kθ_*. (b) If ℓ ≺ f, ℓ ≺ f', f ≠ f', then f ≺ f' or f' ≺ f.
(c) For every gap ℓ there is exactly one root, called root(ℓ), at which chains that start with ℓ can end. If ℓ ≺ f, then root(ℓ) = root(f).

Proof. (a) By (4.1), (4.2): ((1-τ)/2)^pλ_{i'} <= λ_i <= dist(ℓ,f) <= K2^{-p/4}θ_*λ_{i'}, p = i-i', and (1-τ)^p2^{p/4} >= 1.
(b) Let i, i', i'' be the generations of ℓ, f, f' and i' >= i''. dist(f,f') <= dist(f,ℓ)+|ℓ|+dist(ℓ,f') <= Kr_{i'}+s_i+K2^{-(i-i'')/4}r_{i''}, and Kr_{i'}+s_i <= (K+1)θ_*λ_{i'} <= λ_{i'}/4. If i' = i'', the right side is <= λ_{i'}/2, which contradicts (4.2). So i' > i''. As dist(f,f') >= λ_{i'},
we get dist(f,f') <= (4/3)K2^{-(i-i'')/4}r_{i''} <= K2^{-(i'-i'')/4}r_{i''}, because i-i' >= 4 by (a). So f ≺ f'.
(c) Existence is clear, since generations decrease. Uniqueness by induction on the generation of ℓ. If ℓ is a root, there is only the trivial chain. Let two chains ℓ ≺ f ≺ ... ≺ m and ℓ ≺ f' ≺ ... ≺ m' end in roots. If f = f', use the induction hypothesis for f. If f ≠ f', say f ≺ f'; then f ≺ f' ≺ ... ≺ m' is a chain from f to a root, and the induction hypothesis for f gives m = m'. The last statement is clear. ∎

For a gap f let G(f) be the set of all gaps from which a chain leads to f (f itself included). If m is a root, G(m) = {ℓ : root(ℓ) = m}. For j >= j_0 let

    A_j = {ℓ : root(ℓ) has generation <= j},  B_j = the other gaps,  Ψ_j = Φ_{A_j},  X_j = T \ closure(∪A_j).

All gaps of generation <= j are in A_j; ∪B_j is contained in E_j and in X_j; B_j is the disjoint union of the groups G(m), m a root of generation > j; if m is a root of generation i, G(m) is contained in A_i; T \ (∪A_j ∪ X_j) is contained in E, so it is a null set; and

(4.4)  if ℓ ≺ f, then ℓ in A_j if and only if f in A_j.

LEMMA 2. Let ℓ = ℓ^0 ≺ ... ≺ ℓ^{n-1} ≺ ℓ^n = f, n >= 1, f of generation i', ℓ^{n-1} of generation q. For all t in ℓ: dist(t,f) <= r_{i'}/100 and dist(t,f) <= K2^{-(q-i')/4}r_{i'}+r_q.

Proof. Let i_k be the generation of ℓ^k. dist(t,f) <= Σ_{k<n}(dist(ℓ^k,ℓ^{k+1})+|ℓ^k|) <= Σ_{k<n}(K2^{-(i_k-i_{k+1})/4}r_{i_{k+1}}+r_{i_k}/10). Let ρ = Kθ_*. By Lemma 1(a), 2^{-(i_k-i_{k+1})} <= ρ, so by (4.3) r_{i_{n-l}} <= ρ^{3l/4}r_{i'}. The sum is
<= 2Kρ^{1/4}r_{i'}+ρ^{3/4}r_{i'} <= 3Kρ^{1/4}r_{i'} = 3(K^5θ_*)^{1/4}r_{i'} <= r_{i'}/100 by (k2). For the second statement keep dist(ℓ^{n-1},f) <= K2^{-(q-i')/4}r_{i'} and use for the rest |ℓ^{n-1}| <= r_q/10 and dist(t,ℓ^{n-1}) <= r_q/100. ∎

LEMMA 3. Let f have generation i' >= j_0 and let i > i'. Then s_i times the number of gaps ℓ ≺ f of generation i is <= 6a_iK2^{-(i-i')/4}r_{i'}. If f is new (i' > j_0), this is <= 2Kθ_*2^{-(i-i')/4}s_{i'}, and |∪G(f)| <= Σ_{ℓ in G(f)}s_{gen ℓ} <= (4/3)s_{i'}.

Proof. Let R = K2^{-(i-i')/4}r_{i'}. By (4.2) the N-th gap of generation i on one side of f has distance >= (2N-1)λ_i from f. So on each side the number N of captured gaps is 0 or satisfies N <= (R/λ_i+1)/2 <= R/λ_i. This gives (2R/λ_i)·3a_iλ_i = 6a_iR.
If i' > j_0: 6a_iR <= 2K2^{-(i-i')/4}·3a_{i'}M_{i'}·s_{i'} <= 2Kθ_*2^{-(i-i')/4}s_{i'}; the sum over i > i' is <= 11Kθ_*s_{i'} <= s_{i'}/4. By induction, the gaps from which a chain of length exactly n leads to f have total size <= 4^{-n}s_{i'}; Σ_n4^{-n} = 4/3. ∎

LEMMA 4 (main geometric lemma). Let ℓ be a gap of generation i > j_0 and 𝒜 a family of gaps such that
  either (I) 𝒜 = A_j and ℓ in B_j, where j_0 <= j < i,   or (II) ℓ = m is a root and 𝒜 = A_i \ G(m).
Then (a) dist(t,ℓ) >= 0.15λ_i for all t in ∪𝒜;   (b) M_ir_i∫_{∪𝒜}dt/dist(t,ℓ)² <= 200/K.

Proof. Let f in 𝒜, f = f^0 ≺ ... ≺ f^n = root(f). The generation of f^n is <= i. Let f* = f^k be the first element of this chain that has generation i* <= i. Then f* ≠ ℓ, and ℓ is not captured by f*. Indeed, in case (I) f* is in A_j and ℓ in B_j, see (4.4). In case (II) the root m is not captured by any gap, and f* = m would give f in G(m).
CLAIM: dist(ℓ,f*) >= λ_i, and dist(t,ℓ) >= 0.15dist(ℓ,f*) for all t in f.
The first part is (4.2). If k = 0, the second part is trivial. Let k >= 1; then q := gen(f^{k-1}) >= i+1. By Lemma 2, dist(t,f*) <= K2^{-(i+1-i*)/4}r_{i*}+r_q, and r_q <= θ_*λ_i <= θ_*dist(ℓ,f*).
If i* < i: ℓ is not captured by f*, so dist(ℓ,f*) > K2^{-(i-i*)/4}r_{i*} and dist(t,f*) <= (2^{-1/4}+θ_*)dist(ℓ,f*) <= 0.85dist(ℓ,f*). If i* = i: dist(t,f*) <= Kr_i+r_q <= 0.01λ_i. In both cases dist(t,ℓ) >= dist(ℓ,f*)-dist(t,f*) >= 0.15dist(ℓ,f*). This proves the CLAIM and (a).
(b) We collect the f in 𝒜 with the same f*; they lie in G(f*).
 (b1) f* old. All points t of these f satisfy dist(t,ℓ) >= 0.15d_0 with d_0 = K2^{-p/4}r_{j_0}, p = i-j_0 >= 1. So their contribution is at most
 M_ir_i·2/(0.15d_0) <= 14M_i(r_i/r_{j_0})2^{p/4}/K <= 14·11·2^{p/8-p+p/4}/K <= 100/K.
 (b2) f* new, of generation i*, j_0 < i* <= i; p = i-i*. By the CLAIM and Lemma 3 their contribution is at most (0.15)^{-2}(4/3)Σ_{i*}M_ir_is_{i*}Σ_{f*}dist(ℓ,f*)^{-2}. On each side of ℓ the l-th gap f* that occurs here has distance >= 2(l-1)λ_{i*} from ℓ; all have distance >= K2^{-p/4}r_{i*} if p >= 1, and for p = 0 the l-th one has distance >= 2lλ_i. So
 Σ_{f*}dist(ℓ,f*)^{-2} <= 1_{p>=1}·2·2^{p/2}K^{-2}r_{i*}^{-2}+λ_{i*}^{-2}. By (4.3) and s_{i*} = r_{i*}/M_{i*} = θ_{i*}λ_{i*}/M_{i*}
 M_ir_is_{i*}/r_{i*}² = (M_i/M_{i*})(r_i/r_{i*}) <= 2^{-5p/8},   M_ir_is_{i*}/λ_{i*}² = θ_iθ_{i*}(M_i/M_{i*})(λ_i/λ_{i*}) <= θ_*²2^{-7p/8}.
 So the contribution is <= 60(2K^{-2}Σ_{p>=1}2^{-p/8}+θ_*²Σ_{p>=0}2^{-7p/8}) <= 1400K^{-2}+140θ_*² <= 1/K.
(b1) and (b2) give (b). ∎

## 5. Cantor subsets of E that stay away from all small gaps; a two-constants lemma

LEMMA 5. Let n >= j_0 and let I be an E_n-arc. There are a compact set F(I) contained in E ∩ I and a probability measure ν on F(I) such that
(a) for x in F(I): dist(x,ℓ) >= λ_i/10 for all gaps ℓ of generation i > n, and dist(x,T \ I) >= λ_n/10 (so dist(x,ℓ) >= λ_n/10 for all gaps ℓ of generation <= n);
(b) ∫log⁺(λ_n/|p-q|)dν(q) <= 5 for all p in C.

Proof. For i > n every E_{i-1}-arc J has a left and a right child (E_i-arcs). Let LR(J) be the right child of its left child and RL(J) the left child of its right child; these are E_{i+1}-arcs. Let 𝓕_0 = {I}, 𝓕_{k+1} = {LR(J),RL(J) : J in 𝓕_k}, F(I) = ∩_k∪𝓕_k; ν gives mass 2^{-k} to each of the 2^k arcs of 𝓕_k (they are E_{n+2k}-arcs).
(a) CLAIM: if i >= n and J' is an E_i-arc with x in J' ∩ F(I), then dist(x,∂J') >= λ_i/10. If i = n+2k, then J' is in 𝓕_k and x is in LR(J') or RL(J'); these arcs have distance >= λ_{i+1}-λ_{i+2} >= λ_{i+2} >= 0.24λ_i from ∂J'. If i = n+2k+1, J' is a child of some J'' in 𝓕_k and x lies in LR(J'') or RL(J''), that is, in an E_{i+1}-arc J''' in 𝓕_{k+1} that is contained in J'; so dist(x,∂J') >= dist(x,∂J''') >= 0.24λ_{i+1} >= 0.11λ_i. This is the CLAIM; i = n gives the second statement of (a).
Let ℓ have generation i > n. If ℓ is not contained in I, dist(x,ℓ) >= dist(x,T\I) >= λ_n/10. If ℓ is the middle of the E_{i-1}-arc J in I: if x is in J, it is in a child J' of J, and dist(x,ℓ) >= dist(x,∂J') >= λ_i/10; if x is not in J, dist(x,ℓ) >= λ_i.
(b) We may assume that p is real. An interval of length <= λ_{n+2k} meets at most two E_{n+2k}-arcs, so its ν-measure is <= 2^{1-k}; and λ_{n+2k} >= 4.1^{-k}λ_n. So ν{q : |p-q| < λ_ne^{-u}} <= 2^{1-k} for u >= u_k := log2+k log4.1. The integral in (b) equals
∫_0^∞ν{q : |p-q| < λ_ne^{-u}}du <= u_1+Σ_{k>=1}2^{1-k}log4.1 = log2+3log4.1 < 5. ∎

LEMMA 6. Let x_0 in T, 0 < y < 1/100, I an E_n-arc in [x_0-3y,x_0+3y], n >= j_0, λ_n >= 0.49y. Let u be subharmonic in D = D(x_0,10y), u <= A in D and u <= A-Λ on F(I), where Λ >= 0. Then u(x_0) <= A-Λ/8.

Proof. Let gr(w,q) be Green's function of D and W(w) = ∫gr(w,q)dν(q). For q in F(I): gr(w,q) <= log(20y/|w-q|) <= log41+log⁺(λ_n/|w-q|), so 0 <= W <= 3.72+5 < 9; and gr(x_0,q) = log(10y/|q-x_0|) >= log(10/3) > 1.2, so W(x_0) >= 1.2. W is harmonic in D \ F(I) with boundary values 0 on ∂D.
u+ΛW/9 is subharmonic in D \ F(I); its upper limits at ∂D are <= A, its upper limits at F(I) are <= (A-Λ)+Λ, because u is upper semicontinuous. So u+ΛW/9 <= A in D \ F(I) and u(x_0) <= A-(1.2/9)Λ <= A-Λ/8. If x_0 is in F(I), this is trivial. ∎

(continued in part 3 of 4)

FINAL REPORT, part 3 of 4: BLIND.md, sections 6, 7 and 8.

## 6. A priori bound

LEMMA 7. For all j >= j_0: |Ψ_j| <= 2 on C \ closure(∪A_j), and |Ψ_j(t+i0)| <= 2 for almost all t in T.

Proof. Step 0. Let κ_1 = 1/2500. Let w in C satisfy dist(w,ℓ) >= κ_1λ_i for all ℓ in B_j of generation i, for all i > j. Then Σ_{ℓ in B_j}|Φ_ℓ(w)| <= 1. Indeed, for fixed i the gaps of generation i on one side of Re w have distances >= 0, 2λ_i, 4λ_i, ... from Re w. So
Σ_ℓdist(w,ℓ)^{-2} <= 2(κ_1λ_i)^{-2}+2Σ_{l>=1}(2lλ_i)^{-2} <= 3(κ_1λ_i)^{-2}, and by (2.5) the sum is <= Σ_{i>j}(π/8)·9a_i²λ_i²·3(κ_1λ_i)^{-2} <= 11κ_1^{-2}η_j <= 1 by (k6).
Hence |Ψ_j(w)| <= |Φ(w)|+1 <= 2 for such w in H (see (2.2)), by symmetry for such w with Im w < 0, and by continuity for such w in X_j (with w also w+iv, v > 0, satisfies the condition). If t is in ∪A_j, then t and t+iv satisfy the condition by Lemma 4(a), case (I); so |Ψ_j(t+iv)| <= 2 for v > 0, and |Ψ_j(t+i0)| <= 2.
Step 1. Let x in X_j. If dist(x,ℓ) >= λ_i/20 for all ℓ in B_j of generation i, for all i > j, Step 0 gives |Ψ_j(x)| <= 2. Otherwise let i be the smallest generation of an ℓ in B_j with dist(x,ℓ) < λ_i/20. By Lemma 4(a), ‖t-x‖ >= 0.15λ_i-0.05λ_i = 0.1λ_i for t in ∪A_j.
Let n be the smallest integer with λ_n <= 0.01λ_i; n > i and λ_n >= 0.0049λ_i. By (4.2) no gap of generation <= i except ℓ meets (x-0.9λ_i,x+0.9λ_i); ℓ and the gaps of generation in (i,n] have length <= θ_*λ_i. So near x E_n-arcs of length <= 0.01λ_i alternate with very short gaps, and there are E_n-arcs I_- in [x-0.021λ_i,x] and I_+ in [x,x+0.021λ_i]. Take p_± in F(I_±); then p_- < x < p_+. We have dist(p_±,ℓ') >= κ_1λ_{i'} for every ℓ' in B_j of generation i': for i' > n by Lemma 5(a); for i <= i' <= n because dist(p_±,ℓ') >= λ_n/10 >= 0.00049λ_i; for j < i' < i because dist(x,ℓ') >= λ_{i'}/20 and 0.021λ_i <= 0.0105λ_{i'}.
Let D' be the disc with diameter [p_-,p_+]. For w in ∂D' and real q: |w-q| >= min(|p_- -q|,|p_+ -q|). So Step 0 applies to all w in ∂D', and |Ψ_j| <= 2 on ∂D'. The closure of D' is contained in D(x,0.05λ_i), so it does not meet closure(∪A_j), Ψ_j is analytic there, and |Ψ_j(x)| <= 2.
Step 2. So |Ψ_j(t+i0)| <= 2 for almost all t in T. By (2.3) |Ψ_j| <= 2 in H, by symmetry also in the lower half-plane. ∎

## 7. The quantity Q; the far field of a group

Let Q = sup_{j>=j_0}e^{M_j}sup_{X_j}|Ψ_j|. By Lemma 7 and (3.1), Q <= 2e^{b+c_*/s} < ∞.

PROPOSITION 8. Q <= 2.

In sections 7 and 8 we assume Q > 2 and derive a contradiction. As |Ψ_j| <= 2 < Q on ∪A_j and |Ψ_j| <= Qe^{-M_j} on X_j, (2.3) gives

(7.1)  |Ψ_j(w)| <= Q exp(-M_j+M_jω_j(w)),  ω_j(w) = ∫_{∪A_j}Po(w,t)dt,  for w in H, j >= j_0.

LEMMA 9. Let m be a root of generation i > j_0 with centre x_m. (a) |Ψ_i(w)| <= e⁴Qe^{-M_i} on the circle C(m) = {|w-x_m| = r_i}.
(b) |Φ_{G(m)}(x)| <= C_1Qe^{-M_i}(r_i/‖x-x_m‖)² for all x in T with ‖x-x_m‖ >= 2r_i, where C_1 = π²e⁴ < 540.

Proof. By Lemma 2, ∪G(m) lies in {|t-x_m| <= r_i/100+|m|/2 <= 0.1r_i}. By Lemma 4(a), case (II), ‖t-x_m‖ >= 0.15λ_i >= 100r_i for t in ∪(A_i\G(m)). So Ψ_i is analytic in a neighbourhood of C(m), and Φ_{A_i\G(m)} is analytic in |w-x_m| < 100r_i.
(a) By symmetry and continuity we may assume Im w > 0. For t in ∪G(m), ‖w-t‖ >= 0.9r_i; for t in ∪(A_i\G(m)), ‖w-t‖ >= ‖t-x_m‖-r_i >= 0.99dist(t,m). By (2.4), Lemma 3 and Lemma 4(b)
 M_iω_i(w) <= M_ir_i(0.9r_i)^{-2}(4/3)s_i+1.1M_ir_i∫_{∪(A_i\G(m))}dt/dist(t,m)² <= 1.7+220/K <= 4,  because M_is_i = r_i. Now use (7.1).
(b) The function Φ_{G(m)}(w')·(1/2)cot((w'-x)/2) of w' is 2π-periodic, analytic outside C(m) except for a simple pole at x with residue Φ_{G(m)}(x), and it tends to 0 as Im w' -> ±∞. The residue theorem in a period strip gives
 Φ_{G(m)}(x) = -(1/2πi)∮_{C(m)}Φ_{G(m)}(w')(1/2)cot((w'-x)/2)dw'. Moreover ∮_{C(m)}Φ_{G(m)}dw' = -(1/2π)∫_{∪G(m)}g(t)·4πi dt = 0. In both integrals Φ_{G(m)} may be replaced by Ψ_i = Φ_{G(m)}+Φ_{A_i\G(m)}, because Φ_{A_i\G(m)} is analytic in the closed disc and x is outside. Hence
 Φ_{G(m)}(x) = -(1/2πi)∮_{C(m)}Ψ_i(w')·(1/2)[cot((w'-x)/2)-cot((x_m-x)/2)]dw'.
As cot α-cot β = sin(β-α)/(sin α sin β) and |sin((w'-x_m)/2)| <= sinh(r_i/2) <= r_i, (2.1) gives (1/2)|[...]| <= (1/2)r_iπ²/((‖x-x_m‖-r_i)‖x-x_m‖) <= π²r_i/‖x-x_m‖². With (a), |Φ_{G(m)}(x)| <= r_i·e⁴Qe^{-M_i}·π²r_i/‖x-x_m‖². ∎

## 8. The improvement: |Ψ_j| <= (Q/2)e^{-M_j} on X_j for all j >= j_0

Fix j >= j_0. In this section m runs through the roots of generation > j; i = gen(m).

(8.1) Let x in E ∩ X_j, Σ_{ℓ in B_j}|ℓ|²dist(x,ℓ)^{-2} < ∞ and ‖x-x_m‖ >= 2r_i for all m. Then |Ψ_j(x)| <= C_1Qe^{-M_j}S(x), where S(x) = Σ_me^{-(M_i-M_j)}(r_i/‖x-x_m‖)².
Proof: in H, Φ = Ψ_j+Σ_{ℓ in B_j}Φ_ℓ. Let w = x+iv, v -> 0+. Then Φ(w) -> Φ(x), Ψ_j(w) -> Ψ_j(x), and the sum tends to Σ_{ℓ in B_j}Φ_ℓ(x) by (2.5) and dominated convergence. The last two limits are real and Re Φ(x) = 0. So Ψ_j(x) = -Σ_{ℓ in B_j}Φ_ℓ(x) = -Σ_mΦ_{G(m)}(x) (absolute convergence). Now use Lemma 9(b).

(8.2) Fix i, and let d be the smallest of the numbers ‖x-x_m‖, m of generation i. Then Σ_{m of generation i}(r_i/‖x-x_m‖)² <= (r_i/d)²+2θ_i².
Proof: the centres of the gaps of generation i have mutual distances >= 2λ_i. On the side of the nearest centre the other ones have distances >= 2λ_i, 4λ_i, ... from x, on the other side >= λ_i, 3λ_i, ...; Σ_{l>=1}l^{-2} = π²/6 < 2.

Let x_0 in X_j.

CASE 1: x_0 in E and ‖x_0-x_m‖ >= κλ_i for all m. For ℓ in G(m), dist(x_0,ℓ) >= κλ_i-0.1r_i >= (κ/2)λ_i >= (κ/2)λ_{gen ℓ}, so the sum in (8.1) converges (count as in Step 0 of Lemma 7); and κλ_i >= 2r_i. By (8.2) and (3.3), S(x_0) <= (κ^{-2}+2)σ = 402σ, and by (k5) |Ψ_j(x_0)| <= 540·402·40τ·Qe^{-M_j} <= (Q/2)e^{-M_j}.

CASE 2: Case 1 does not hold. Then there is an m with ‖x_0-x_m‖ < κλ_i. This is clear if x_0 is in E. If x_0 is not in E, it lies in a gap ℓ, which is in B_j because x_0 is in X_j, and m = root(ℓ) satisfies ‖x_0-x_m‖ <= 0.1r_i < κλ_i.
Let i_1 > j be the smallest generation of such an m, and let m_1 be a root of generation i_1 with ‖x_0-x_{m_1}‖ < κλ_{i_1}. Put

    y = K_2r_{i_1},   D = D(x_0,10y);   by (k4) 10y <= 10K_2θ_*λ_{i_1} <= 0.01λ_{i_1}.

(i) Bound in D. m_1 is in B_j. By Lemma 4(a), case (I) with ℓ = m_1, dist(t,m_1) >= 0.15λ_{i_1} for t in ∪A_j. So for w in D and t in ∪A_j
 ‖w-t‖ >= dist(t,m_1)-κλ_{i_1}-0.01λ_{i_1} >= (1-0.06/0.15)dist(t,m_1) = 0.6dist(t,m_1).
Hence D does not meet closure(∪A_j), and Ψ_j is analytic in D. For w in D, Im w > 0, by (2.4), M_j <= M_{i_1}, Lemma 4(b) and (k3)
 M_jω_j(w) <= M_{i_1}·10y·(0.6)^{-2}∫_{∪A_j}dt/dist(t,m_1)² <= 28K_2·M_{i_1}r_{i_1}∫_{∪A_j}dt/dist(t,m_1)² <= 28K_2·200/K <= 1.
By (7.1), by symmetry, and for real w by the definition of Q:  log|Ψ_j| <= A := logQ-M_j+1 in D.

(ii) Good points in D. Let n be the smallest integer with λ_n <= y. As y <= 0.001λ_{i_1}, n > i_1; and λ_n >= 0.49y. A gap of generation <= i_1 other than m_1 has distance >= λ_{i_1} from m_1, so it does not meet (x_0-4y,x_0+4y). m_1 and the gaps of generation in (i_1,n] have length <= r_{i_1}/10 <= 0.1y.
So near x_0 E_n-arcs of length λ_n <= y alternate with gaps of length <= 0.1y, and there is an E_n-arc I in [x_0,x_0+3y]. Let F(I) be the set of Lemma 5; it is contained in E ∩ D, hence in E ∩ X_j. Let x in F(I). By Lemma 5(a) (all but finitely many gaps have generation > n) the sum in (8.1) converges. To estimate S(x) let d be as in (8.2).
 - Generations i > n: d >= λ_i/10 >= 2r_i by Lemma 5(a). By (8.2) the contribution to S(x) is <= 102θ_i²e^{-(M_i-M_j)}.
 - Generations j < i < i_1: by the choice of i_1, ‖x_0-x_m‖ >= κλ_i for all m of generation i. So d >= κλ_i-3y >= (κ/2)λ_i >= 2r_i, and the contribution is <= 1602θ_i²e^{-(M_i-M_j)}.
 - Generations i_1 <= i <= n: m does not meet I, so d >= λ_n/10 >= 0.049y = 0.049K_2r_{i_1} >= 2r_i. By (4.3) the contribution is <= 420K_2^{-2}2^{-3(i-i_1)/2}+2θ_i²e^{-(M_i-M_j)}.
Adding up and using (3.3): S(x) <= 1602σ+765K_2^{-2}. By (8.1) and (k5), |Ψ_j(x)| <= δQe^{-M_j} with δ = 3·10^{-6}, for all x in F(I).

(iii) Lemma 6 with u = log|Ψ_j|, A from (i) and Λ = 1+log(1/δ) > 13.7 gives log|Ψ_j(x_0)| <= logQ-M_j+1-Λ/8 <= logQ-M_j-0.71 < log(Q/2)-M_j.

So |Ψ_j(x_0)| <= (Q/2)e^{-M_j} for all j >= j_0 and all x_0 in X_j, that is Q <= Q/2. As 2 < Q < ∞, this is a contradiction. Proposition 8 is proved. So for every s > 0

(8.3)  |Ψ_j| <= 2exp(-b-c_*/(h_j+s)) on X_j for all j >= j_0;  |Ψ_j| <= 2 in the disc.

(The families A_j depend on s; c_*, j_0 and the constants in (8.3) do not.)

(continued in part 4 of 4)

FINAL REPORT, part 4 of 4: BLIND.md, sections 9, 10 and 11 (end of the file).

## 9. End of the proof of the THEOREM

First, |X_k| >= |E_k|/2 for k >= j_0 and all s. Up to a null set, E_k \ X_k is the union of the gaps of generation > k that belong to A_k. For such a gap ℓ let f be the first element of generation <= k in the chain from ℓ to root(ℓ), and ℓ' the element before f. Then ℓ in G(ℓ'), ℓ' ≺ f, ℓ' has generation > k. By Lemma 3 the total length of these ℓ is at most
Σ_fΣ_{i>k}(4/3)·6a_iK2^{-(i-gen f)/4}r_{gen f}. There are 2^{i'-1} gaps f of generation i' in (j_0,k], and 2^{i'-1}s_{i'} = (3/2)a_{i'}|E_{i'}| <= (3/2)τ2^{(k-i')/8}|E_k|. So they contribute at most Σ_{i'}(4/3)·2Kθ_*·6·2^{-(k-i')/4}·(3/2)τ2^{(k-i')/8}|E_k| <= 320Kθ_*τ|E_k|.
The 2^{j_0} old gaps contribute at most (4/3)·6τKθ_*·6·2^{-(k-j_0)/4}|E_{j_0}| <= 50Kθ_*τ|E_k|. The sum is < |E_k|/2.

Let k run through a sequence with P_k/h_k -> ∞, and for each such k use (8.3) with s = h_k, j = k. Let |z_0| <= 1/2; there the Poisson kernel is >= 1/(6π). By (2.3)

    log|Ψ_k(z_0)| <= log2-(1/6π)·(c_*/(2h_k))·|X_k| <= log2-(c_*L_0/(24π))·P_k/h_k -> -∞.

On the other hand ∪B_k is contained in E_k, so |Φ(z_0)-Ψ_k(z_0)| = |Φ_{B_k}(z_0)| <= (1/2π)·3·|E_k| -> 0. Hence Φ(z_0) = 0 for all |z_0| <= 1/2, so Φ = 0. So E is in U. ∎

## 10. The SPECIAL CASE

a_j = β/j is non-increasing, a_{j+1}/a_j -> 1, Σa_j² < ∞, ε_j = β/(j+1) <= a_j. h_k = β/k+β²Σ_{j>k}j^{-2} <= (β+β²)/k. logP_k = Σ_{j<=k}log(1-β/(j+1)) = -β logk+O(1), so P_k -> 0 and P_k/h_k >= c k^{1-β} -> ∞ because β < 1. By the THEOREM E is in U. ∎

## 11. Hostile-referee check

1. Order of the constants. b, κ, K_2, K, θ_*, τ are absolute, chosen in this order; each condition (k1)-(k7) restricts the last constant that occurs in it (K_2: (k5) up to the τ-term; K: (k3); θ_*: (k2),(k4); τ: (k1),(k5),(k6),(k7)). The loss e⁴ in Lemma 9 and the 1/8 of Lemma 6 do not depend on K_2, K, θ_*, τ. j_0 depends on (a_j) and τ, c_* on j_0.
2. Truncation. No number of generations is cut off. Instead M_i is regularised by s > 0. All constants and j_0 are independent of s; the only s-dependent bound, Q <= 2e^{b+c_*/s}, is used only to know Q < ∞. (3.3) covers all i > j at once and is uniform in s, because ∫_0^{h_j}(h+s)^{-2}exp(-c_*/(h+s))dh <= c_*^{-1}exp(-c_*/(h_j+s)) for every s > 0.
3. The absorbed quantity. Q is a supremum over all j >= j_0 (Lemma 9 for generation i > j uses the bound for Ψ_i, not for Ψ_j), it is finite by Lemma 7, and Lemma 7 does not use Q.
4. Points close to large gaps. x_0 may be arbitrarily close to a gap of A_j. If it is not at distance >= κλ_i from all roots of generation i > j, the first bad root m_1 is in B_j, and Lemma 4(a) says that all gaps of A_j, also the small ones that were captured, stay at distance >= 0.15λ_{i_1} from m_1; so x_0 is then not close to A_j on the scale λ_{i_1} >> y.
   If it is in Case 1, no analyticity near x_0 is used at all, only Re Φ(x_0) = 0.
5. Small gaps near a much larger gap. For a root m of generation i the harmonic measure of the larger gaps at C(m) is O(1/(KM_i)) by Lemma 4(b); without grouping this fails for gaps at distance ~ λ_i from a gap of size >> λ_i, since then M_ir_i/λ_i = M_i²·3a_i may be large. Captured gaps are never estimated separately; they are in the same Φ_{G(m)}, whose circle C(m) contains them (Lemma 2), and their total size is comparable to that of m (Lemma 3), so the harmonic measure of the group is still O(1/M_i).
6. Sums over all gaps of one generation: (8.2), Lemma 4(b2), Step 0 of Lemma 7: always 1/(nearest distance)² + O(λ_i^{-2}), because of (4.2) and the zero mean of g (kernel dist^{-2}).
7. Maximum principle with exceptional points. Ψ_j is bounded by 2 in the disc, so (2.3) holds and null sets (T \ (∪A_j ∪ X_j) in E) do not matter. In Lemma 6 the exceptional set is F(I), where u is upper semicontinuous and W is bounded.
8. |E| = 0. The identity Ψ_j = -ΣΦ_{G(m)} is used only at points of E; they are a null set, but F(I) has capacity >= const·y, and Lemma 6 needs only that.
9. Test β > 1: (8.3) remains true, the conclusion of section 9 fails because P_k/h_k -> 0. Consistent with (F3).
10. Where the hypotheses are used. a_{j+1}/a_j -> 1: only for h_i <= (1+τ)h_{i+1}, that is for the slow growth of M_i in (3.1), (3.3), (4.3). Monotonicity of a_j: a_i² <= h_{i-1}-h_i in (3.3), and a_i <= a_{i'} in (4.3) and Lemma 3. Σa_j² < ∞: h_k and η_k are finite and tend to 0. limsup P_k/h_k = ∞: only in the last step of section 9.
11. From the FACTS only the representation formula in (F1) was used; (F2) was not used. Other standard facts that are used: Herglotz integrals of bounded functions are in H², log|f| <= Poisson integral of log|f| for f in H², the maximum principle for subharmonic functions, Green's function of a disc.
12. What comes from the HINT: the contour integral, the bootstrap with M_j = c/h_j, the idea of grouping. What I had to find: the capture rule with the factor 2^{-(i-i')/4} and Lemma 4, the regularisation by s, the a priori bound (Lemma 7), and the capacity argument (Lemmas 5, 6) for points near small gaps.

Numerical checks (Python). They support the proof but are not part of it.
- Constants: (k1)-(k6) and the main numerical inequalities of (3.3), Lemmas 2-7, 9(a) and sections 8, 9 were evaluated with the values of section 3; all hold. (k2) holds with equality, 10^{50}·10^{-60} = 10^{-10}. The remaining ones are immediate and were checked by hand only.
- Geometry: uniqueness of the root, the bound 3(K^5θ_*)^{1/4}r of Lemma 2, and Lemma 4(a), in the simplified model ε_i = a_i = const, M_i = b, j_0 = 0, for random gaps.
  With the constants of the proof (K = 10^{10}, θ_* = 10^{-60}; the bound of Lemma 2 is then r/100): 1200 gaps of generation up to 781, 576 of them captured, 65 with chains of length 2, none with a longer chain; 6775 pairs (ℓ,f) with dist(f,ℓ) < 0.15λ_i for Lemma 4(a).
  With larger constants (K = 2, 3, 5, θ_* = 3·10^{-4}, 3·10^{-5}, 3·10^{-6}), which violate (k2): 15000 gaps of generation up to 161, 5198 with chains of length >= 2, 1738 with length >= 3; 81873 pairs. No violation in any run.
- Formulas: the contour formula of Lemma 9(b) for a random g on 7 gaps, a group of 3 and 4 others, at 5 points x (relative differences below 10^{-12}); (2.5) at 5 points; (2.4) at 200000 random points.
- NOT checked by machine, only by hand: the arguments of Lemma 1(a),(b), Lemma 3, Lemma 4(b), Lemmas 5-7, Proposition 8 (the bootstrap) and section 9; there only numerical constants were evaluated.

==================== end of BLIND.md ====================

VERDICTS once more: THEOREM: RECONSTRUCTED. SPECIAL CASE: RECONSTRUCTED for all 0 < β < 1. My work is finished; I can answer questions about single steps if you send them.
