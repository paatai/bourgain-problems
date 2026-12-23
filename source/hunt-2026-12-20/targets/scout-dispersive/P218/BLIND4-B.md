<!-- Blind reconstruction for P218, exact almost-periodic solutions, amplitudes as parameters (blind without hint). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3ce22679-9a0c-5636-a766-c2e001d05bff) that saw only
the statement, not our proof; sent in parts, last one 14:18 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

FINAL REPORT, part 1 of 5 (blind proof, NLS on Z^d with localized eigenbasis). Parts 2-5 follow at once. Together the five parts contain the complete text of BLIND.md.

VERDICTS
(F): RECONSTRUCTED (complete proof, all p >= 1).
(I): RECONSTRUCTED (complete proof, all p >= 1).
I know of no open gap.

What you should know before you compare:
- Order of proof: you asked for (F) with p = 1 first, then general p, then (I). I wrote one KAM scheme that covers all cases at once. §9 says how it reads for (F), p = 1, and lists the places where p > 1 and (I) enter.
- How it was checked: by hand, two complete rereadings as hostile referee. The second one found one wrong constant without consequences (a factor 2 in the norm of X_{h_2} in Lemma 3.2(d)), which is corrected, and three facts that were used without being stated; they are now in the text. The computer checked only the exponent inequalities (for every p >= 1), the bracket/homological algebra and the signs, not the proof. No proof assistant was used.
- Constants: a = μ/(20000p) is explicit; θ(p) and R_0(H,p) are only shown to exist. In case (F) the constant C in the decay bound depends on S.
- Blindness: no hint, no source on this statement, no web search, repository not opened, git not used.
- Where I would attack first: Lemma 3.2(c) with Prop. 3.3(v) (weight e^{ρ_2·reach}), Lemma 4.1 (twist), Lemma 5.5(b) (closing the induction), Lemma 6.1 (measure), 7.3 (limit in infinitely many modes).

Text of BLIND.md, §0-§2:

# BLIND PROOF

Statement saved: Tuesday 22 December 2026, 13:28 UTC.

## 0. The statement, word for word

SETTING. d >= 1, |x| is the sup norm on Z^d. (ψ_n), n in N, is an orthonormal basis of l^2(Z^d) that consists of real functions, E_n are real numbers with sup |E_n| < infinity, and H is the self-adjoint operator with Hψ_n = E_n ψ_n. There are constants μ, A_0, C, c > 0 and, for each integer r >= 1, constants γ_r > 0, τ_r < infinity such that
 (P1) every n has a centre x_n in Z^d with |ψ_n(x_n)|^2 >= c (1+|x_n|)^{-d-1};
 (P2) #{n : |x_n - x| <= j} <= C (1+|x|)^{2d+1} (1+j)^{2d+1} for all x in Z^d, j >= 0;
 (P3) |ψ_n(y)| <= C (1+|x_n|)^{A_0} e^{-μ|y-x_n|} for all y in Z^d and all n;
 (P4) for all r >= 1 and all (n_1,...,n_r), (m_1,...,m_r) in N^r that are different as multisets,
      |E_{n_1}+...+E_{n_r} - E_{m_1}-...-E_{m_r}| >= γ_r (1+max|x|)^{-τ_r}, the maximum over the 2r centres.
(These properties hold almost surely for random Schroedinger operators in the localized regime; here they are assumptions.) The equation is
 (NLS)  i u_t = Hu + λ |u|^{2p} u  on Z^d,   p >= 1 an integer, λ real, λ != 0.
For 0 < θ < 1/2 the mode n is called θ-good if ψ_n(x)^2 >= 1-θ for some site x; for such a mode we take x_n := x.

THEOREM. Let p >= 1, λ != 0. There are θ > 0 depending only on p, and a > 0 depending only on p, d, μ, such that the following holds. Let S be a set of θ-good modes such that either
 (F) S is finite and not empty; then put η_s := δ^2 for s in S; or
 (I) S = {s_1, s_2, ...} is infinite, |x_{s_1}| >= R_0 and |x_{s_{i+1}}| >= 2|x_{s_i}| for all i, where R_0 depends on H and p; then put η_s := δ^2 e^{-4a|x_s|}.
For all sufficiently small δ > 0 (depending on everything, also on S) there is a compact set O in Y := Π_{s in S} [η_s, 2η_s] whose complement in Y has normalised product measure tending to 0 as δ -> 0, with the following property. For every y in O there are a continuous injective map U_y : T^S -> l^2(Z^d) and a vector ω(y) in R^S whose components are linearly independent over Q, such that for every φ in T^S the function u(t) := U_y(φ + tω(y)) is a solution of (NLS) for all real t. Moreover, uniformly in φ and y, |<U_y(φ),ψ_s> - y_s^{1/2} e^{-iφ_s}| <= (1/2) y_s^{1/2} for s in S, and |U_y(φ)(x)| <= Cδ e^{-a|x|} for all x in Z^d.
(So in case (F) u is quasi-periodic with |S| frequencies, in case (I) it is almost periodic with infinitely many rationally independent frequencies.)

Task. (1) Save the statement word for word with the time at the top of BLIND.md. (2) First check whether the statement could be false. (3) Prove it: first case (F) with p = 1 completely, then general p, then case (I). (4) Reread your proof as a hostile referee: small divisor conditions and their measure, number of modes at each step, constants that must not depend on the step or on the mode, the limit in infinitely many modes.
If after a serious attempt of about two hours you have no plan that you believe in, send me a message that asks for a hint; I will give one sentence.
Verdict separately for (F) and (I): RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample).

===========================================================================
# PROOF

The proof is one KAM scheme that treats (F) and (I), and all p >= 1, at the same time. §9 says what it
reduces to for (F) with p = 1, and lists the places where p > 1 and where (I) enter.
Main ideas. (1) (P4) with polynomial losses allows a global Birkhoff normal form of high order M = M(p) in a space with exponential weights; the
integrable part h(J) is kept unchanged for the whole proof. (2) The remainder is measured by a norm with the weight e^{ρ_2·reach}, reach = max|x_n| of the
modes in a monomial, ρ_2 >> ap: a monomial that reaches distance R is <= e^{-ρ_2R}. (3) KAM steps on scales N_ν = (1+κ)^νN_0; at step ν only monomials with reach
<= N_{ν+1} are removed; the perturbation is <= e^{-ρN_ν} on reach <= N_ν, no decay rate is ever lost, and divisors as small as e^{-ρN_ν/16} are allowed. Inside the box no
localisation of the inverse of the linear operator is needed. (4) Terms z_n\bar z_m with k = 0 stay in the normal form (Hermitian matrix), so all conditions have k ≠ 0 and
are controlled by the twist of y (θ-goodness). (5) In case (I) a site s takes part only from the scale N_ν ~ |x_s|/2 on ("activation").

## 1. Could the statement be false? (checks made before the proof)

* Twist, p = 1: the frequency map is y -> E_s + λ Σ_{s'} (2-δ_{ss'}) (Σ_x ψ_s²ψ_{s'}²) y_{s'} + ...; diagonal >= (1-θ)², row sum of
  the off-diagonal part <= 4θ. For general p see §4. Fine for θ small (only p enters).
* k = 0 (differences Ω_n - Ω_m, one mode near S, the other one very far): no parameter helps and (P4) is too weak
  compared with the shift δ^{2p}. This is the only dangerous place. Way out: the terms z_n \bar z_m with k = 0 are NOT
  removed; they are kept in the normal form as a Hermitian matrix. No condition with k = 0 is needed at all.
  (Terms z_n, z_n z_m with k = 0 do not exist because of gauge invariance.)
* k ≠ 0: |∂_{y_s}(k·ω)| >= c|k_s| y_s^{p-1} for s with |k_s| maximal, while |∂_{y_s} Ω_n| <= C_pθ y_s^{p-1} for n ∉ S. So twist works
  for all k ≠ 0, also for small k.
* (I): twist and range of the parameter y_s are only ~ e^{-4ap|x_s|}. The divisors are therefore exponentially small in |x_s|, but the
  perturbation "at distance R" can be made <= e^{-ρR} with ρ/a as large as we want (many Birkhoff steps, a << μ/p). The number of
  k's is only e^{C log² N} because S is lacunary.
* Injectivity follows from the other properties (§8). Compactness of O is automatic (closed conditions).
No obstruction found; the statement is true, proof below.

## 2. Conventions

2.1 Constants. ⟨t⟩ = 1+|t|. C >= 1 denotes constants which depend only on H (that is on μ, A_0, C, γ_r, τ_r, sup|E_n|), d, p, λ, and in
case (F) also on S. They NEVER depend on δ, on the step ν, on y, φ or on a mode; C may change from line to line. C_p depends on p only.
"δ small" = δ <= δ_0 with δ_0 depending on such constants. For integer vectors k (indices in S) |k| := Σ_s|k_s|, for multi-indices |α| := Σα_n; for sites |x| is the sup norm. R_0 >= 1.

2.2 Centres. The statement replaces the centre x_n of a θ-good mode by the site x with ψ_n(x)² >= 1-θ. This is harmless: if x_n is the old
and x_n' the new centre, then (1-θ)^{1/2} <= C⟨x_n⟩^{A_0} e^{-μ|x_n'-x_n|}, so e^{μ|x_n-x_n'|} <= C⟨x_n⟩^{A_0}, |x_n-x_n'| <= C(1+log⟨x_n⟩),
⟨x_n⟩ and ⟨x_n'⟩ are comparable. Hence for the new centres (with A_1 := 2A_0, D := 2d+2)
 (2.1) #{n : |x_n-x| <= j} <= C ⟨x⟩^D ⟨j⟩^D,      (2.2) |ψ_n(y)| <= C ⟨x_n⟩^{A_1} e^{-μ|y-x_n|},
and (P4) holds with other γ_r. Only (2.1), (2.2), (P4) and sup|E_n| < ∞ are used below; (P1) is not needed.
Two different θ-good modes have different centres, because Σ_n ψ_n(x)² = 1 and 2(1-θ) > 1.

2.3 Parameters.
   a := μ/(20000p), M := 1250p, ρ := 400ap = μ/50, ρ_1 := 4ρ, ρ_2 := 6ρ, κ := 1/40, B := 100p/ρ, μ' := μ/2.
We use: ρ_2 = 2400ap < 2a(M+1);  ρ_2 + 4aM = 7400ap = 0.37μ < μ';  ρ_2 = 0.12μ < μ'/2;  (μ'-ρ_2)(1-κ)/2 >= 0.18μ > ρ_1 = 0.08μ;
   1/B = ρ/(100p) <= ρ/100;  a = ρ/(400p) <= ρ/400.
Case (F): R_S := max_{s∈S}|x_s|. Case (I): R_S := 0. For every mode n put
   w_n := δ e^{-2a(|x_n|-R_S)_+}.   So η_s = w_s² for s ∈ S in both cases, and
 (2.3)  δ e^{-2a|x_n|} <= w_n <= min(δ, C δ e^{-2a|x_n|}).
Scales (ν = 0,1,2,...):
   N_0 := B log(1/δ)  (so δ = e^{-N_0/B}),  N_ν := (1+κ)^ν N_0,  r_ν := e^{-ρ_1N_ν/2},  K_ν := N_ν²,  γ_ν := e^{-ρN_ν/16},  h_ν := e^{-ρN_ν/8},
   σ_ν := (1/8)(1+N_0/N_ν) ∈ (1/8, 1/4],   S_ν := {s ∈ S : |x_s| <= 2N_ν}.
Then Δσ_ν := σ_ν-σ_{ν+1} = N_0/(8·41·N_ν) >= 1/N_ν if N_0 >= 328. In case (F) S_ν = S for all ν if δ is small. In case (I)
|x_{s_i}| >= 2^{i-1}, so #S_ν <= 3+log_2 N_ν. A quantity C N_ν^C e^{-ερN_ν} with a fixed numerical ε > 0 is <= any fixed positive number for all ν if
δ is small; this will be used without comment. By (2.3), if |x_n| <= N_{ν+1}, then
 (2.4)  w_n^{-2} <= δ^{-2} e^{4aN_{ν+1}} <= e^{(2/B+4.1a)N_ν} <= e^{0.031ρN_ν}.

2.4 Hamiltonian form. q_n = <u,ψ_n>. (NLS) is  q_n' = -i ∂H/∂\bar q_n  with H(q) = h_2 + G,
   h_2 = Σ E_n|q_n|²,   G = λ/(p+1) Σ_x |Σ_n q_nψ_n(x)|^{2p+2}
(ψ_n is real). q and \bar q are treated as independent variables; "real" means real if \bar q is the conjugate of q. X_K = (-i∂_{\bar q_n}K, i∂_{q_n}K)_n,
   {K,L} = -i Σ_n (∂_{q_n}K ∂_{\bar q_n}L - ∂_{\bar q_n}K ∂_{q_n}L),  so K' = {K,L} along X_L, [X_F,X_K] = X_{{K,F}} (Jacobi), and
   ad_F K := {K,F},  K∘X_F^1 = Σ_j ad_F^j K / j!  (formally),  X_F^t = flow of X_F.

(End of part 1.)

FINAL REPORT, part 2 of 5. Text of BLIND.md, §3-§4 (Birkhoff normal form, twist):

## 3. Birkhoff normal form (the only place where (P4) is used)

3.1 Kernels. For g >= 1 and a tuple n = (n_1..n_g; m_1..m_g) ∈ N^{2g} let |n| := max of |x_·| over the 2g entries ("reach") and diam n := the
largest distance between two of the 2g centres. A kernel A = (A_n) defines the polynomial A(q) = Σ_n A_n q_{n_1}..q_{n_g} \bar q_{m_1}..\bar q_{m_g}.
𝒞_g := set of the kernels (polynomials) for which there are μ'' > μ' and C with |A_n| <= C⟨|n|⟩^C e^{-μ'' diam n}.
 (3.1) By (2.1) the number of tuples of length 2g that contain a given mode n and have diam <= t is <= C_g (⟨x_n⟩⟨t⟩)^{C_g}; for them |n| <= |x_n|+t.

LEMMA 3.1. (a) G ∈ 𝒞_{p+1}. (b) If F ∈ 𝒞_r, A ∈ 𝒞_g, then {A,F} ∈ 𝒞_{r+g-1}. (c) Let A ∈ 𝒞_r, and [A] := the part of A of the tuples with
{n_1..n_r} = {m_1..m_r} as multisets. There is F ∈ 𝒞_r with {F,h_2} = A-[A]; if A is real, F and [A] are real.
Proof. (a) G_n = λ/(p+1) Σ_x Π_jψ_{n_j}(x)ψ_{m_j}(x), 2p+2 >= 4 factors. Two factors whose centres have distance diam n give, by (2.2),
<= C⟨|n|⟩^{2A_1} e^{-μ diam n}; a third factor is <= C⟨|n|⟩^{A_1} e^{-μ|x-x_·|} and is summable in x; the others are <= 1. So the rate is μ > μ'.
(b) A coefficient of {A,F} is a sum of <= 2rg terms of the form ±i Σ_l A_{n'}F_{n''}, where the tuples n', n'' both contain l and the other entries of n'
and n'' together form n. So diam n <= diam n' + diam n'', and t_l := dist(x_l, centres of n) <= diam n' + diam n''. If μ_1 > μ' is a common rate and
μ' < μ'' < μ_1, the sum is <= C e^{-μ'' diam n} Σ_l ⟨|n|+t_l⟩^C e^{-(μ_1-μ'')t_l} <= C⟨|n|⟩^C e^{-μ'' diam n} by (2.1).
(c) {q^α\bar q^β, h_2} = -i(Σα_nE_n-Σβ_nE_n) q^α\bar q^β. So F_n := iA_n/(E_{n_1}+..+E_{n_r}-E_{m_1}-..-E_{m_r}) for the non-resonant tuples, F_n := 0 for the others.
By (P4) |F_n| <= C⟨|n|⟩^{τ_r}|A_n|. If A is real, the conjugate of F solves the same equation, so F is real (uniqueness). ∎

[A] is a polynomial in the actions J_n := q_n\bar q_n.

3.2 Norms. Write a power series as A = Σ A_{αβ} q^α\bar q^β, |α| = |β|, with reach R(α,β) = max{|x_n| : α_n+β_n >= 1}. For 0 < b <= a let v_{b,n} := e^{-2b|x_n|}, v := v_a, and
   𝖭(A) := Σ |A_{αβ}| v^{α+β} e^{ρ_2R(α,β)},     𝖵_b(X_A) := sup_n v_{b,n}^{-2} Σ (α_n+β_n)|A_{αβ}| v_b^{α+β}.
ℓ^∞_b := {q : ||q||_b := sup_n |q_n| e^{2b|x_n|} < ∞}. If A is homogeneous of bidegree (g,g), then ||X_A(q)||_b <= 𝖵_b(X_A) ||q||_b^{2g-1}.

LEMMA 3.2. Let 0 < b <= a. (a) A ∈ 𝒞_g, g >= M+1 => 𝖭(A) < ∞. (b) A ∈ 𝒞_g, 2 <= g <= M => 𝖵_b(X_A) < ∞.
(c) Let F ∈ 𝒞_r, 2 <= r <= M. There is K_F with 𝖭({A,F}) <= g K_F 𝖭(A) for all A homogeneous of bidegree (g,g).
(d) A, F homogeneous of bidegrees (g,g), (r,r) => 𝖵_b(X_{{A,F}}) <= 2(g+r-1) 𝖵_b(X_A)𝖵_b(X_F). (Also 𝖵_b(X_{h_2}) = 2 sup|E_n| < ∞.)
Proof. (a) Let n have reach R. If all its centres satisfy |x| >= R/2, then v^n <= e^{-2a·2g·R/2} <= e^{-2a(M+1)R}. Otherwise diam n >= R/2 and |A_n| <= C⟨R⟩^C e^{-μ'R/2}.
The number of tuples with reach R is <= C⟨R⟩^C and ρ_2 < min(2a(M+1), μ'/2).
(b),(c) Let a tuple n of length 2g contain the mode n. The 2g-1 other centres satisfy |x| >= |x_n|-diam n; hence for 0 < b <= a
 (3.2)  v_{b,n}^{-2} v_b^n <= e^{2b|x_n|-2b(2g-1)(|x_n|-diam n)_+} <= e^{-4b(g-1)|x_n| + 2b(2g-1) diam n}.
Now (b): the sum in 𝖵_b is by (3.1), (3.2) <= C Σ_{t>=0} (⟨x_n⟩⟨t⟩)^C e^{-4b(g-1)|x_n|} e^{-(μ'-2b(2g-1))t} <= C, since g >= 2 and 2b(2g-1) < 4aM < μ'.
(c) Consider a monomial m_2 = q^α\bar q^β of A, a mode n in it, and the contraction of a q_n (or \bar q_n) of m_2 with a \bar q_n (q_n) of a monomial m_1 of F. The reach of the product
is <= max(R(m_2),R(m_1)) <= R(m_2)+diam(m_1), because m_1 contains n and |x_n| <= R(m_2). So the contributions of m_2, n to 𝖭({A,F}) are at most
(α_n+β_n)|A_{αβ}| v^{α+β} e^{ρ_2R(m_2)} · B_n, B_n := v_n^{-2} Σ_{m_1∋n} (mult.)|F_{m_1}| v^{m_1} e^{ρ_2 diam m_1}, and B_n <= C as in (b), because μ' > ρ_2+4aM. Finally Σ_n(α_n+β_n) = 2g.
(d) X_{{A,F}} = DX_A·X_F - DX_F·X_A. For a homogeneous series with non-negative coefficients of degree 2g-1, Euler's identity gives
D(..)(v_b)[c v_b] = (2g-1) c (..)(v_b). So 𝖵_b <= ((2g-1)+(2r-1)) 𝖵_b(X_A)𝖵_b(X_F). ∎

PROPOSITION 3.3. There are t_0 > 0 and a map Ψ, real analytic from {||q||_b < t_0} ⊂ ℓ^∞_b to ℓ^∞_b for b = a and for b = a/2, with:
 (i) ||Ψ(q)-q||_b <= C||q||_b^{2p+1};
 (ii) if q(t) is a C^1 curve in {||q||_b < t_0} ⊂ ℓ^∞_b with q' = X_{H'}(q), then Ψ(q(t)) is C^1 and solves q' = X_H(q). Here H' = h(J)+ℛ(q);
 (iii) h(J) = Σ_nE_nJ_n + Z(J), Z = Z_{p+1}+...+Z_M, Z_r(J) = Σ_{n∈N^r} Z_{r;n} J_{n_1}...J_{n_r} real, |Z_{r;n}| <= C⟨|n|⟩^C e^{-μ' diam n};
 (iv) Z_{p+1}(J) = λ/(p+1) Σ_x Σ_{|α|=p+1} ((p+1)!/α!)² Π_n (ψ_n(x)²J_n)^{α_n};
 (v) ℛ = Σ_{|α|=|β|>=M+1} ℛ_{αβ}q^α\bar q^β is real, Σ |ℛ_{αβ}| (tv)^{α+β} e^{ρ_2R(α,β)} <= C t^{2M+2} for 0 <= t <= t_0. X_{H'} is real analytic and bounded on {||q||_b < t_0}, b ∈ {a/2,a}.
Proof. We construct for r = p,...,M real series H^{(r)} = h_2 + Σ_{g>=p+1} G^{(r)}_g, G_g^{(r)} homogeneous of bidegree (g,g), such that
 (α) G_g^{(r)} ∈ 𝒞_g for g <= M, and G^{(r)}_g = [G^{(r)}_g] for g <= r;
 (β) 𝖭(G^{(r)}_g) <= C^g for g >= M+1 and 𝖵_b(X_{G_g^{(r)}}) <= C^g for all g, b ∈ {a/2,a}.
H^{(p)} := h_2+G: Lemma 3.1(a), 3.2(b). Step r-1 -> r (p+1 <= r <= M): let F = F_r ∈ 𝒞_r, {F,h_2} = G_r-[G_r] with G_r := G_r^{(r-1)}, and H^{(r)} := Σ_j ad_F^jH^{(r-1)}/j!. As ad_Fh_2 = -(G_r-[G_r]),
   G_g^{(r)} = Σ_{j>=0, g'+j(r-1)=g} ad_F^jG_{g'}^{(r-1)}/j!  -  Σ_{j>=0, r+j(r-1)=g} ad_F^j(G_r-[G_r])/(j+1)!.
For g < r nothing changes, for g = r we get G_r-(G_r-[G_r]) = [G_r]. For g <= M (α) follows from Lemma 3.1(b),(c). (β): for A of bidegree (g',g'), Lemma 3.2(d) gives
𝖵_b(X_{ad_F^jA})/j! <= 𝖵_b(X_F)^j𝖵_b(X_A) Π_{i=0}^{j-1} 2(g'+(i+1)(r-1))/(i+1) <= C^j binom(g'+j,j) 𝖵_b(X_A) <= C^g; similarly by Lemma 3.2(c) 𝖭(ad_F^jA)/j! <= C^j binom(g'+j-1,j) 𝖭(A) if g' >= M+1.
If g' <= M, let j_0 be the first j with g'+j(r-1) >= M+1; then A_0 := ad_F^{j_0}A ∈ 𝒞_{g''}, g'' >= M+1, so 𝖭(A_0) < ∞ by Lemma 3.2(a), and 𝖭(ad_F^jA)/j! <= 𝖭(ad_F^{j-j_0}A_0)/(j-j_0)! <= C^g𝖭(A_0); there are only finitely
many such (g',A_0). For given g there are <= g pairs (g',j). This proves (β).
H' := H^{(M)}; (iii), (v) follow (Z_r := [G_r^{(r-1)}]), and (iv) because Z_{p+1} = [G] and |u|^{2p+2} = Σ_{α,β} ((p+1)!/α!)((p+1)!/β!) Πψ_n^{α_n+β_n} q^α\bar q^β.
Maps: X_{F_r} is a bounded homogeneous polynomial vector field of degree 2r-1 on ℓ^∞_b. So on a small ball its flow φ_r^t exists for |t| <= 2 and ||φ_r^t(q)-q||_b <= C||q||_b^{2r-1}. Let φ_r := φ_r^1. Put
Y_t := (Dφ_r^t)^{-1} X_{H^{(r-1)}}∘φ_r^t. Then d^jY_t/dt^j = (Dφ_r^t)^{-1} X_{ad_F^jH^{(r-1)}}∘φ_r^t. By (β) (bounds of the last paragraph) the sup of ||X_{ad_F^jH^{(r-1)}}||_b/j! over a small ball tends to 0
geometrically as j -> ∞. By Taylor's formula Y_1 = Σ_jX_{ad_F^jH^{(r-1)}}/j! = X_{H^{(r)}}, that is Dφ_r·X_{H^{(r)}} = X_{H^{(r-1)}}∘φ_r. So Ψ := φ_{p+1}∘φ_{p+2}∘...∘φ_M satisfies
DΨ·X_{H'} = X_H∘Ψ on a small ball, which gives (ii); (i) holds because the smallest degree is 2(p+1)-1. All maps are real because the F_r are. The constructions for b = a and b = a/2 give the same map on ℓ^∞_a ⊂ ℓ^∞_{a/2}. ∎

3.3 Derivatives of Z. For u ∈ N, complex J with |J_n| <= 16w_n²: by (iii), (3.1) and w_n² <= Cδ²e^{-4a|x_n|},
 (3.3)  Σ_n |∂_u∂_nZ(J)| w_n² <= Cδ^{2p} <= C    (all the centres of a tuple containing u have |x| >= |x_u|-diam; the factor e^{-4a|x_u|} absorbs ⟨x_u⟩^C, and 4a < μ').

## 4. The twist (here θ-goodness, the lacunarity and R_0 are used)

For a finite set T ⊂ S and y ∈ Y let y_T be the action vector J with J_s = y_s for s ∈ T and J_n = 0 otherwise.

LEMMA 4.1. There is θ = θ(p) ∈ (0,1/4) such that the following holds if all s ∈ S are θ-good, δ is small and, in case (I), R_0 >= R_0(H,p). For all finite T ⊂ S, y ∈ Y, s ∈ T: λ^{-1}∂_s²Z(y_T) > 0 and
   |∂_s²Z(y_T)| - Σ_{u∈T, u≠s} |∂_s∂_uZ(y_T)| - 2 sup_{n∉S} |∂_s∂_nZ(y_T)|  >=  (p/2)|λ| η_s^{p-1}.
Proof. Leading part Z_{p+1}. Put Y(x) := Σ_{u∈T} y_uψ_u(x)² <= 2δ², f(v) := Σ_{|α|=p+1}((p+1)!/α!)²v^α. The coefficients of f lie between 0 and (p+1)! times those of (Σv_n)^{p+1}. Hence for all modes u, n
   0 <= λ^{-1}∂_u∂_nZ_{p+1}(y_T) <= C_p Σ_x ψ_u(x)²ψ_n(x)² Y(x)^{p-1}.
Let S_1 := Σ_{x≠x_s} ψ_s(x)²Y(x)^{p-1}, S_2 := θY(x_s)^{p-1}. As Σ_nψ_n(x)² = 1 and Σ_{n≠s}ψ_n(x_s)² = 1-ψ_s(x_s)² <= θ:
   Σ_{u∈T,u≠s}|∂_s∂_uZ_{p+1}| <= C_p|λ|(S_1+S_2),   sup_{n∉S}|∂_s∂_nZ_{p+1}| <= C_p|λ|(S_1+S_2).
In λ^{-1}∂_s²Z_{p+1} the site x_s and α = (p+1)e_s give p y_s^{p-1}ψ_s(x_s)^{2p+2} >= pη_s^{p-1}(1-θ)^{p+1}; the sites x ≠ x_s give a number in [0, C_pS_1]; the site x_s with α ≠ (p+1)e_s gives a number in [0, C_pS_3], where S_3 := 0 for p = 1
and S_3 := Y(x_s)^{p-2} Σ_{u∈T,u≠s} y_uψ_u(x_s)² for p >= 2. We show S_1+S_2+S_3 <= C_pθη_s^{p-1}.
 Case (F): Y(x) <= 2δ² = 2η_s, Σ_{x≠x_s}ψ_s(x)² <= θ, Σ_{u≠s}y_uψ_u(x_s)² <= 2η_sθ. Done.
 Case (I): for u ≠ s in S lacunarity gives |x_u-x_s| >= ½max(|x_u|,|x_s|). So for |x-x_s| <= |x_s|/4 we have |x-x_u| >= ¼max(|x_u|,|x_s|) and by (2.2)
   Σ_{u∈S,u≠s} y_uψ_u(x)² <= Cδ² Σ_u ⟨x_u⟩^{2A_1} e^{-(μ/2)max(|x_u|,|x_s|)} <= Cδ² e^{-(μ/4)|x_s|} <= θδ²e^{-4a|x_s|} = θη_s     if R_0 is large (4a < μ/4, |x_s| >= R_0),
 so Y(x) <= 3η_s there. Moreover Σ_{|x-x_s|>|x_s|/4} ψ_s(x)² <= C⟨x_s⟩^{2A_1}e^{-(μ/4)|x_s|} <= θe^{-4a(p-1)|x_s|} if R_0 is large (4ap < μ/4). Therefore
   S_1 <= (3η_s)^{p-1}θ + (2δ²)^{p-1}θe^{-4a(p-1)|x_s|} <= C_pθη_s^{p-1},  S_2 <= θ(3η_s)^{p-1},  S_3 <= (3η_s)^{p-2}θη_s.
Higher part Z_r, p+2 <= r <= M. By 3.3(iii), (3.1) and w_n² <= Cδ²e^{-4a|x_s|+4a diam} for all n in a tuple containing s,
   Σ_{n∈N} |∂_s∂_nZ_r(y_T)| <= Cδ^{2(r-2)} e^{-4a(r-2)|x_s|} ⟨x_s⟩^C Σ_t ⟨t⟩^C e^{-(μ'-4aM)t} <= Cδ² · δ^{2(p-1)} e^{-4a(p-1)|x_s|} <= Cδ²η_s^{p-1},
since r-2 >= p and ⟨x_s⟩^Ce^{-4a|x_s|} <= C (4aM < μ'). For δ small this is <= θ|λ|η_s^{p-1}.
Altogether the left side of the Lemma is >= |λ|η_s^{p-1}(p(1-θ)^{p+1} - C_pθ) >= (p/2)|λ|η_s^{p-1} if θ = θ(p) is small. ∎

(End of part 2.)

FINAL REPORT, part 3 of 5. Text of BLIND.md, §5 (KAM scheme):

## 5. The KAM scheme

5.1 Variables at stage ν. For s ∈ S_ν ("activated") we use (φ_s,I_s), J_s := y_s+I_s; for n ∉ S_ν we use (z_n,\bar z_n), J_n := z_n\bar z_n (z, \bar z independent complex variables). The link is
 (5.1)  q_s = (y_s+I_s)^{1/2} e^{-iφ_s},  \bar q_s = (y_s+I_s)^{1/2} e^{iφ_s}  (activated),   q_n = z_n otherwise.
This is symplectic: along the flow of K: φ_s' = ∂_{I_s}K, I_s' = -∂_{φ_s}K, z_n' = -i∂_{\bar z_n}K, and
   {K,L} = Σ_{s∈S_ν}(∂_{φ_s}K ∂_{I_s}L - ∂_{I_s}K ∂_{φ_s}L) - iΣ_{n∉S_ν}(∂_{z_n}K ∂_{\bar z_n}L - ∂_{\bar z_n}K ∂_{z_n}L).
Monomials: m = e^{ik·φ}I^l z^α\bar z^β, k ∈ Z^{S_ν}. All series below are gauge invariant: they contain only m with Σk_s = Σ(α_n-β_n) (H' has this property since |α| = |β| there; brackets preserve it).
 deg m := 2|l| + Σ_{n∉S}(α_n+β_n)   (the z_s with s ∈ S∖S_ν are not counted!),     R(m) := largest |x_j| of an index j that occurs in m (k_j ≠ 0, l_j ≠ 0 or α_j+β_j ≠ 0), R := 0 if none.
 Size: ⟦m⟧_{σ,r} := e^{σ|k|} r^{deg m} Π_{s∈S_ν}η_s^{l_s} Π_{n∉S}w_n^{α_n+β_n} Π_{s∈S∖S_ν}(2w_s)^{α_s+β_s}. It is the supremum of |m| over
 𝒟_ν(σ,r) := { |Im φ_s| < σ, |I_s| < r²η_s (s ∈ S_ν); |z_n|,|\bar z_n| < rw_n (n ∉ S); |z_s|,|\bar z_s| < 2w_s (s ∈ S∖S_ν) }.
 Norm of P = Σ_m P_m(y)m, P_m analytic and bounded on 𝒰 ⊂ C^{S_ν}:
   |P|_{ν;σ,r,𝒰} := r_ν^{-2} e^{ρN_ν} Σ_m sup_𝒰|P_m| ⟦m⟧_{σ,r} e^{ρ_2(R(m)-N_ν)_+}.

LEMMA 5.1 (activation). Let 0 < r, σ <= 1/4, i, j >= 0 integers, 𝒴_s := {y_s ∈ C : |y_s-y*| <= η_s/100 for some y* ∈ [η_s,2η_s]}. Then q_s^i\bar q_s^j from (5.1) equals Σ_l b_l(y_s)I_s^l e^{-i(i-j)φ_s}, b_l analytic on 𝒴_s, and Σ_l sup_{𝒴_s}|b_l| r^{2l}η_s^le^{σ|i-j|} <= (2w_s)^{i+j}.
Proof. Let e := (i+j)/2; b_l = binom(e,l)y_s^{e-l}. |binom(e,l)| is at most the coefficient of x^l in (1-x)^{-e}, and |y_s|^{e-l} <= (2.01η_s)^e(0.99η_s)^{-l} on 𝒴_s. So Σ_l sup|b_l|(r²η_s)^l <= (2.01η_s/(1-r²/0.99))^e <= (2.15η_s)^e, and (2.15)^{1/2}e^{1/4} < 1.9. ∎

5.2 Induction hypotheses at stage ν.
 (A) O_ν ⊂ Y_ν := Π_{s∈S_ν}[η_s,2η_s] is compact, its projection to Y_j lies in O_j for j < ν; D_ν := {y ∈ C^{S_ν} : there is y* ∈ O_ν with |y_s-y_s*| < h_νη_s for all s ∈ S_ν}.
 (B) H_ν = h(J)+L_ν+P_ν, L_ν = Σ_{s∈S_ν}c^ν_s(y)I_s + Σ_{n,m∉S}Q^ν_{nm}(y)z_n\bar z_m, c^ν = Σ_{j<ν}c^{(j)}, Q^ν = Σ_{j<ν}Q^{(j)}. Here c^{(j)}, Q^{(j)} are analytic functions of (y_s)_{s∈S_j} on D_j, c^{(j)} real and Q^{(j)} Hermitian for real y,
     c_s^{(j)} = 0 if |x_s| > N_{j+1}, Q^{(j)}_{nm} = 0 if max(|x_n|,|x_m|) > N_{j+1}, and on D_j: |c_s^{(j)}| <= η_s^{-1}e^{-ρN_j}, |Q_{nm}^{(j)}| <= (w_nw_m)^{-1}e^{-ρN_j}.
 (C) P_ν is real, gauge invariant and |P_ν|_ν := |P_ν|_{ν;σ_ν,r_ν,D_ν} <= 1.
h is the function of Prop. 3.3 and is the same at all stages.

Start. O_0 := Y_0, L_0 := 0, P_0 := ℛ with (5.1) inserted. By Lemma 5.1 a monomial q^α\bar q^β of ℛ becomes a sum of monomials m with R(m) <= R(α,β) and total size <= (2w)^{α+β}. As r_0^{deg m} <= 1 and 2w_n <= C'δv_n, Prop. 3.3(v) gives
 |P_0|_0 <= r_0^{-2}e^{ρN_0} C(C'δ)^{2M+2} <= C e^{5ρN_0}δ^{2M+2} = Cδ^{2M+2-500p} <= 1.

5.3 The linear problem. For y ∈ D_ν and s ∈ S_ν, n, m ∉ S let (∂_uh(y_{S_ν}) = value of ∂h/∂J_u at J_s = y_s for s ∈ S_ν, J_n = 0 otherwise)
   ω_s^ν(y) := ∂_sh(y_{S_ν})+c^ν_s(y),   𝒜^ν_{nm}(y) := δ_{nm}∂_nh(y_{S_ν})+Q^ν_{nm}(y),   N^ν := Σ_{s∈S_ν}ω^ν_sI_s + Σ_{n,m∉S}𝒜^ν_{nm}z_n\bar z_m,   B_ν := {n ∉ S : |x_n| <= N_{ν+1}}.
By (B) 𝒜^ν leaves C^{B_ν} invariant; for real y its restriction to B_ν is a Hermitian matrix with eigenvalues Λ_i(y), i <= #B_ν <= CN_ν^D. Let
   𝒦_ν := {k ∈ Z^{S_ν} : 0 < |k| <= K_ν, k_s = 0 if |x_s| > N_{ν+1}},
 (5.2)  O_ν^♭ := {y ∈ O_ν : |k·ω^ν(y)+e| >= γ_ν for all k ∈ 𝒦_ν and all e ∈ {0} ∪ {±Λ_i(y)} ∪ {±Λ_i(y)±Λ_j(y)}} (all signs, all i, j; i = j allowed),   compact,
   D_ν^♭ := {y ∈ C^{S_ν} : |y_s-y_s*| < h_{ν+1}η_s for all s and some y* ∈ O_ν^♭} ⊂ D_ν.
Let P^♭ be the sum of the terms P_{ν,m}m with deg m <= 2, R(m) <= N_{ν+1}, |k| <= K_ν, and [P^♭] the part of P^♭ with k = 0. The monomials of P^♭ contain no z_s, s ∈ S∖S_ν, because then |x_s| > 2N_ν > N_{ν+1}. By gauge invariance the monomials of [P^♭] are 1, I_s, z_n\bar z_m only.

LEMMA 5.2. There is a real, gauge invariant F, a finite sum of monomials with k ∈ 𝒦_ν, deg <= 2, R <= N_{ν+1}, not containing z_s, s ∈ S∖S_ν, with coefficients analytic on D_ν^♭, such that {F,N^ν} = P^♭-[P^♭] and
   |F|^♯ := r_ν^{-2}e^{ρN_ν} Σ_m sup_{D_ν^♭}|F_m| ⟦m⟧_{σ_ν,r_ν} <= CN_ν^{2D}e^{4aN_{ν+1}}γ_ν^{-1}.
Proof. {e^{ik·φ},I_s} = ik_se^{ik·φ}, {z_n,N^ν} = -iΣ_j𝒜_{jn}z_j, {\bar z_n,N^ν} = iΣ_j𝒜_{nj}\bar z_j. So for fixed k ∈ 𝒦_ν the equation splits into (ϖ := k·ω^ν(y), f = vector or matrix of coefficients of F, g the one of P^♭)
   1, I_s: iϖf = g;   z_n: i(ϖ-𝒜)f = g;   \bar z_n: i(ϖ+𝒜^T)f = g;   z_n\bar z_m: i(ϖf-𝒜f+f𝒜) = g;   z_nz_m: i(ϖf-𝒜f-f𝒜^T) = g;   \bar z_n\bar z_m: i(ϖf+𝒜^Tf+f𝒜) = g,
all on C^{B_ν} or C^{B_ν×B_ν} with the Euclidean (Hilbert-Schmidt) norm; for z_nz_m and \bar z_n\bar z_m the matrices f, g are symmetric, which the equation respects. For y* ∈ O_ν^♭ the operators T(y*) on the left are i times Hermitian operators with eigenvalues ϖ, ϖ∓Λ_i, ϖ-Λ_i+Λ_j, ϖ∓(Λ_i+Λ_j), so ||T(y*)^{-1}|| <= γ_ν^{-1}.
Let y ∈ D_ν^♭, y* the corresponding point. By (3.3) |∂_uh(y_{S_ν})-∂_uh(y*_{S_ν})| <= Ch_{ν+1} for all u. For j < ν the function t -> c_s^{(j)}(y*+t(y-y*)) is analytic for |t| < h_j/h_{ν+1}; by the Schwarz lemma, (B) and (2.4) (with j instead of ν)
   |c_s^{(j)}(y)-c_s^{(j)}(y*)| <= 2(h_{ν+1}/h_j) η_s^{-1}e^{-ρN_j} <= 2h_{ν+1}e^{(ρ/8+0.031ρ-ρ)N_j} <= h_{ν+1}e^{-ρN_j/2},
and in the same way for the entries of Q^{(j)}; ||Q^{(j)}(y)-Q^{(j)}(y*)|| <= #B_j·max|entries| <= CN_j^Dh_{ν+1}e^{-ρN_j/2}. Summing over j: ||T(y)-T(y*)|| <= C(K_ν+2)h_{ν+1} <= γ_ν/2, as h_{ν+1} <= e^{-ρN_ν/8} and γ_ν = e^{-ρN_ν/16}. So ||T(y)^{-1}|| <= 2γ_ν^{-1} on D_ν^♭, and f = T(y)^{-1}g is analytic.
Norm: for 1, I_s the bound is trivial. For the other types |f_m| <= ||f||_2 <= 2γ_ν^{-1}Σ_{m'}|g_{m'}|, there are <= (#B_ν)² entries, and for fixed k and type the sizes ⟦m⟧ differ at most by the factor (max_{B_ν}w/min_{B_ν}w)² <= e^{4aN_{ν+1}}. So
Σ_m sup|f_m|⟦m⟧ <= CN_ν^{2D}e^{4aN_{ν+1}}γ_ν^{-1}Σ_m sup|g_m|⟦m⟧; now sum over k and use |P_ν|_ν <= 1. For real y the conjugate of F solves the same equation, hence F is real. T respects the types, hence gauge invariance. ∎

5.4 Brackets with F. Let |·|_{(0)} := |·|_{ν;σ_ν,r_ν,D_ν^♭} and |·|_{(1)} := |·|_{ν;σ_{ν+1},r_ν/2,D_ν^♭}.

LEMMA 5.3. |ad_F^jG|_{(1)}/j! <= g_ν^j|G|_{(0)} for j >= 1, with g_ν := e^{-ρN_ν/2}.
Proof. For τ ∈ [0,1] let σ(τ) := σ_ν-τΔσ_ν, r(τ) := (1-τ/2)r_ν and |·|_{(τ)} the norm with these parameters. Let τ < τ', m_1 a monomial of F (k¹,l¹,α¹,β¹), m_2 one of G. {m_2,m_1} is a sum of the terms
   i(k_s²l_s¹-l_s²k_s¹) m_1m_2/I_s,    -i(α_n²β_n¹-β_n²α_n¹) m_1m_2/(z_n\bar z_n),    |x_s|,|x_n| <= N_{ν+1}, n ∉ S.
The sizes satisfy ⟦m_1m_2/I_s⟧, ⟦m_1m_2/(z_n\bar z_n)⟧ <= 4r_ν^{-2}·max(η_s^{-1},w_n^{-2})·⟦m_1⟧⟦m_2⟧ (parameters σ(τ'),r(τ') >= r_ν/2), and η_s^{-1}, w_n^{-2} <= e^{0.031ρN_ν} by (2.4). The sum of the moduli of the numerical coefficients is <= |k²|+(K_ν+2)deg m_2.
Further ⟦m_2⟧_{(τ')} <= ⟦m_2⟧_{(τ)}e^{-(τ'-τ)Δσ_ν|k²|}(1-(τ'-τ)/2)^{deg m_2}, so the numerical factor costs <= ((Δσ_ν)^{-1}+2K_ν+4)/(τ'-τ) <= CN_ν²/(τ'-τ). The reach of the products is <= max(R(m_1),R(m_2)), R(m_1) <= N_{ν+1}, so
e^{ρ_2(R-N_ν)_+} <= e^{ρ_2κN_ν}e^{ρ_2(R(m_2)-N_ν)_+}. Together
   |{G,F}|_{(τ')} <= (τ'-τ)^{-1} · CN_ν² e^{(0.031ρ+ρ_2κ-ρ)N_ν}|F|^♯ |G|_{(τ)} <= (g'/(τ'-τ)) |G|_{(τ)},
   g' = CN_ν^{2+2D} exp{(0.031+0.15+0.011+0.0625-1)ρN_ν} <= e^{-0.7ρN_ν}         (4a(1+κ) = 4.1a <= 0.011ρ).
With j steps of length 1/j: |ad_F^jG|_{(1)} <= (jg')^j|G|_{(0)} <= j!(eg')^j|G|_{(0)}, and eg' <= g_ν. ∎

LEMMA 5.4. E_ν := {h+L_ν-N^ν,F} satisfies |E_ν|_{(0)} <= e^{-3ρN_ν}.
Proof. h+L_ν-N^ν = h(J)-Σ_{s∈S_ν}∂_sh(y_{S_ν})I_s-Σ_{n∉S}∂_nh(y_{S_ν})z_n\bar z_n is a function of the actions. For such a function f(J) one has {f(J),m_1} = i m_1Σ_ub_u∂_{J_u}f, b_u = -k_u for u ∈ S_ν, b_u = α_u-β_u otherwise. So for m_1 in F we get i m_1Σ_ub_ug_u, Σ|b_u| <= K_ν+2, where only u with
|x_u| <= N_{ν+1}, u ∈ S_ν ∪ (N∖S), occur, and g_u := ∂_uZ(J)-∂_uZ(y_{S_ν}).
 Claim: 𝔤_u := Σ_m sup_{D_ν^♭}|g_{u,m}|⟦m⟧_{σ_ν,r_ν}e^{ρ_2(R(m)-N_{ν+1})_+} <= CN_ν^Ce^{-ρ_1N_ν}. Expand ∂_uZ_r into products of r-1 factors J_n with the coefficients Z_{r;n}, n ∋ u, and insert J_s = y_s+I_s, J_n = z_n\bar z_n. Each factor y_s, I_s, z_n\bar z_n has size <= 4w_n² <= 4δ². After subtraction of ∂_uZ(y_{S_ν})
 every product contains (1) a factor I_s or z_n\bar z_n (n ∉ S), whose size is even <= r_ν²w_n², or (2) a factor z_s\bar z_s with s ∈ S∖S_ν, |x_s| > 2N_ν. In both cases R(m) <= |n| <= N_{ν+1}+diam n. By (3.1) the products of kind (1) contribute <= Cr_ν²N_ν^CΣ_t⟨t⟩^Ce^{-(μ'-ρ_2)t} <= CN_ν^Ce^{-ρ_1N_ν}.
 For kind (2) diam n >= |x_s|-|x_u| >= (1-κ)N_ν, so they contribute <= CN_ν^Ce^{-(μ'-ρ_2)(1-κ)N_ν/2} <= CN_ν^Ce^{-ρ_1N_ν} by 2.3.
As ⟦m_1m⟧ = ⟦m_1⟧⟦m⟧ and (max(R(m_1),R(m))-N_ν)_+ <= κN_ν+(R(m)-N_{ν+1})_+, we obtain |E_ν|_{(0)} <= (K_ν+2)e^{ρ_2κN_ν}|F|^♯ sup_u𝔤_u <= CN_ν^C exp{(0.15+0.011+0.0625-4)ρN_ν} <= e^{-3ρN_ν}. ∎

5.5 The step. Let Φ_ν be the time-1 map of X_F (existence: §7). Since {h+L_ν,F} = {N^ν,F}+E_ν = -(P^♭-[P^♭])+E_ν =: W_ν,
   H_ν∘Φ_ν = Σ_j ad_F^jH_ν/j! = h+L_ν+[P^♭]+P_ν^+,
   P_ν^+ := (P_ν-P^♭) + E_ν + Σ_{j>=1}ad_F^jP_ν/j! + Σ_{j>=1}ad_F^jW_ν/(j+1)!.
Write [P^♭] = const(y)+Σ_sc_s^{(ν)}I_s+ΣQ_{nm}^{(ν)}z_n\bar z_m, drop the constant, L_{ν+1} := L_ν+[P^♭]. |P_ν|_ν <= 1 gives the bounds in (B) for j = ν; reality of P_ν gives c^{(ν)} real, Q^{(ν)} Hermitian for real y. Put
   O_{ν+1} := O_ν^♭ × Π_{s∈S_{ν+1}∖S_ν}[η_s,2η_s],    P_{ν+1} := P_ν^+ with (5.1) inserted for s ∈ S_{ν+1}∖S_ν.
If y ∈ D_{ν+1}, then (y_s)_{s∈S_ν} ∈ D_ν^♭, so everything is analytic on D_{ν+1}. The projection of O_{ν+1} to Y_ν is O_ν^♭ ⊂ O_ν. (A), (B) hold for ν+1, and P_{ν+1} is real and gauge invariant. h(J) and L_{ν+1} are not changed by the activation (L_{ν+1} contains no index s ∈ S∖S_ν).

LEMMA 5.5. (a) If G is a series in the variables of stage ν and G' is G after activation, |G'|_{ν+1} <= e^{5ρκN_ν}|G|_{(1)}. (b) |(P_ν-P^♭)'|_{ν+1} <= e^{-ρκN_ν}|P_ν|_ν. (c) |P_{ν+1}|_{ν+1} <= 1.
Proof. By Lemma 5.1 activation turns m into monomials m' with R(m') <= R(m) and total size (stage ν+1, parameters σ_{ν+1},r_{ν+1}) <= ⟦m⟧_{σ_{ν+1},r_{ν+1}} (stage ν). So |G'|_{ν+1} <= r_{ν+1}^{-2}e^{ρN_{ν+1}}Σ_m sup|G_m|⟦m⟧_{σ_{ν+1},r_{ν+1}}e^{ρ_2(R(m)-N_{ν+1})_+}.
(a) r_{ν+1} <= r_ν/2 and (r_ν/r_{ν+1})²e^{ρκN_ν} = e^{(ρ_1+ρ)κN_ν}.
(b) Compared with |·|_ν the monomial m gets the factor  e^{(ρ_1+ρ)κN_ν}(r_{ν+1}/r_ν)^{deg m}e^{-Δσ_ν|k|}e^{ρ_2[(R(m)-N_{ν+1})_+-(R(m)-N_ν)_+]}. A monomial of P_ν-P^♭ satisfies one of:
   R(m) > N_{ν+1}: factor <= e^{(ρ_1+ρ-ρ_2)κN_ν} = e^{-ρκN_ν};
   R(m) <= N_{ν+1}, deg m >= 3: factor <= e^{ρκN_ν}(r_{ν+1}/r_ν) = e^{(ρ-ρ_1/2)κN_ν} = e^{-ρκN_ν};
   R(m) <= N_{ν+1}, deg m <= 2, |k| > K_ν: factor <= e^{5ρκN_ν-Δσ_νK_ν} <= e^{-ρκN_ν}, since Δσ_νK_ν = N_0N_ν/328 >= 6ρκN_ν.
(c) |W_ν|_{(0)} <= |P_ν|_ν+|E_ν|_{(0)} <= 2. By (a), (b), Lemmas 5.3, 5.4: |P_{ν+1}|_{ν+1} <= e^{-ρN_ν/40}+e^{ρN_ν/8}(e^{-3ρN_ν}+2g_ν(1+2)) <= 1, since g_ν = e^{-ρN_ν/2}. ∎
So the induction runs through all ν >= 0, and all constants are independent of ν.

(End of part 3.)

FINAL REPORT, part 4 of 5. Text of BLIND.md, §6-§8 (measure, limit, conclusion):

## 6. Measure of the removed parameters

LEMMA 6.1. The normalised product measure of O_ν∖O_ν^♭ in Y_ν is <= e^{-0.02ρN_ν}.
Proof. Extension. We may assume O_ν ≠ ∅. For j < ν and y ∈ Y_j let dist_j(y) := min_{y*∈O_j}max_{s∈S_j}|y_s-y_s*|/η_s, χ_j := max(0,1-2dist_j/h_j), \tilde c^{(j)} := χ_jc^{(j)}, \tilde Q^{(j)} := χ_jQ^{(j)} where dist_j < h_j/2 and := 0 elsewhere. On O_j
nothing has changed. If dist_j(y) < h_j/2, the polydisc |y_s'-y_s| < h_jη_s/2 lies in D_j, so |∂_{y_s}c^{(j)}| <= 2(h_jη_s)^{-1}sup_{D_j}|c^{(j)}|; and χ_j is Lipschitz in y_s with constant 2/(h_jη_s). So \tilde c_u^{(j)} and the entries of \tilde Q^{(j)} are Lipschitz in y_s (s ∈ S_j, |x_s| <= 2N_j)
with constant
   <= 4h_j^{-1}η_s^{-1}·δ^{-2}e^{4aN_{j+1}}e^{-ρN_j} <= 4exp{(1/8+0.04+0.0303-1)ρN_j} <= 4e^{-0.8ρN_j}      (4/B <= 0.04ρ, 8a+4.1a <= 0.0303ρ);
for s ∉ S_j they do not depend on y_s. Replace c^ν, Q^ν in ω^ν, 𝒜^ν by \tilde c = Σ_{j<ν}\tilde c^{(j)}, \tilde Q = Σ_{j<ν}\tilde Q^{(j)}; this gives \tilde ω, \tilde 𝒜 (Hermitian on C^{B_ν}) with ordered eigenvalues \tilde Λ_1 <= \tilde Λ_2 <= ..., defined and continuous on all of Y_ν and equal to the old ones on O_ν.
 Slope. Let k ∈ 𝒦_ν, e one of 0, ±\tilde Λ_i, ±\tilde Λ_i±\tilde Λ_j, f := k·\tilde ω+e. Choose s with |k_s| = max_u|k_u| >= 1. Let y, y' ∈ Y_ν differ only in the coordinate s. By Weyl's inequality |\tilde Λ_i(y)-\tilde Λ_i(y')| <= ||\tilde 𝒜(y)-\tilde 𝒜(y')||. As ∂_s²Z has a constant sign, Lemma 4.1 (T = S_ν) and |k_u| <= |k_s| give
   |f(y)-f(y')| >= |k_s||y_s-y_s'| { (p/2)|λ|η_s^{p-1} - Σ_{j<ν, s∈S_j} CN_j^D e^{-0.8ρN_j} };
here \tilde c_u^{(j)} ≠ 0 only for the <= CN_j^D indices with |x_u| <= N_{j+1}, and ||\tilde Q^{(j)}(y)-\tilde Q^{(j)}(y')|| <= #B_j·max|entries|. s ∈ S_j means N_j >= |x_s|/2, so the last sum is <= Ce^{-0.7ρmax(N_0,|x_s|/2)} <= Ce^{-0.35ρN_0-0.175ρ|x_s|} = Cδ^{35p}e^{-70ap|x_s|} <= (p/4)|λ|η_s^{p-1} (δ small; η_s >= δ²e^{-4a|x_s|}).
 Hence |f(y)-f(y')| >= (p/4)|λ|η_s^{p-1}|y_s-y_s'|, and for fixed other coordinates {y_s : |f| < γ_ν} lies in an interval of length <= 8γ_ν/(p|λ|η_s^{p-1}). Divided by the length η_s of [η_s,2η_s] and with Fubini: the set {|f| < γ_ν} has normalised measure
   <= Cγ_νη_s^{-p} <= Cγ_νδ^{-2p}e^{4apN_{ν+1}} <= C exp{(0.02+0.0103-0.0625)ρN_ν}     (|x_s| <= N_{ν+1} since k_s ≠ 0; 2p/B = 0.02ρ, 4.1ap <= 0.0103ρ).
 Number of conditions: #𝒦_ν <= (2K_ν+1)^{#{s∈S : |x_s|<=N_{ν+1}}} <= e^{C log²N_ν}, because in case (I) at most 3+log_2N_ν sites occur (in case (F) at most #S); the number of e is <= CN_ν^{2D}. The total is <= e^{C log²N_ν-0.032ρN_ν} <= e^{-0.02ρN_ν}. ∎

DEFINITION. O := {y ∈ Y : (y_s)_{s∈S_ν} ∈ O_ν for all ν >= 0}. All O_ν are compact, so O is closed in the compact space Y. If y ∉ O, then for some ν (y_s)_{s∈S_ν} ∈ O_ν∖O_ν^♭. So the measure of Y∖O is <= Σ_νe^{-0.02ρN_ν} <= Ce^{-0.02ρN_0} = Cδ^{2p} -> 0.
From now on y ∈ O is fixed; all functions are evaluated at (the components of) this real y. Then (y_s)_{s∈S_ν} ∈ O_ν^♭ for all ν.

## 7. The transformations and the limit

7.1 Domains and maps. 𝒟_ν := 𝒟_ν(σ_ν,r_ν). For vectors at stage ν let ||(δφ,δI,δz)||_ν := sup of |δφ_s|, |δI_s|/(r_ν²η_s) (s ∈ S_ν), |δz_n|/(r_νw_n), |δ\bar z_n|/(r_νw_n) (n ∉ S), |δz_s|/w_s, |δ\bar z_s|/w_s (s ∈ S∖S_ν).
 Let F = F_ν. On 𝒟_ν: |∂_{I_s}F| <= (r_ν²η_s)^{-1}Σ|F_m|⟦m⟧, |∂_{φ_s}F| <= K_νΣ|F_m|⟦m⟧, |∂_{z_n}F|,|∂_{\bar z_n}F| <= 2(r_νw_n)^{-1}Σ|F_m|⟦m⟧ and Σ|F_m|⟦m⟧ = r_ν²e^{-ρN_ν}|F|^♯, sizes at σ_ν, r_ν. So ||X_F||_ν <= 2K_νe^{0.031ρN_ν}e^{-ρN_ν}|F|^♯ <= g_ν (as in Lemma 5.3).
 X_F involves only finitely many variables (|x_·| <= N_{ν+1}) and leaves the others unchanged. As 2g_ν < min(Δσ_ν,1/4), the flow X_F^t starting in 𝒟_ν(σ_{ν+1},r_ν/2) exists for complex |t| <= 2 and stays in 𝒟_ν. So Φ_ν = X_F^1 : 𝒟_ν(σ_{ν+1},r_ν/2) -> 𝒟_ν, ||Φ_ν(ξ)-ξ||_ν <= g_ν, real for real ξ. For ξ in the smaller domain
 t -> H_ν(X_F^t(ξ)) is analytic for |t| < 2 with derivatives (ad_F^jH_ν)(X_F^t(ξ)); so the Lie series in 5.5 converges to H_ν∘Φ_ν pointwise. Φ_ν is symplectic in the finitely many variables that it moves, so DΦ_ν·X_{H_ν∘Φ_ν} = X_{H_ν}∘Φ_ν (for the unmoved variables this is trivial).
 Let T_ν : 𝒟_{ν+1} -> 𝒟_ν(σ_{ν+1},r_{ν+1}) be the activation (5.1) for s ∈ S_{ν+1}∖S_ν (it maps into this domain, since |y_s+I_s|^{1/2}e^{1/4} < 2w_s), T_* the map (5.1) from the variables of stage 0 to (q,\bar q). These maps are symplectic. Put
   Θ_0 := T_*,  Θ_{ν+1} := Θ_ν∘Φ_ν∘T_ν : 𝒟_{ν+1} -> {|q_n|,|\bar q_n| < 2w_n for all n}.
 Every component of Θ_ν is a holomorphic function of finitely many variables, and
 (7.1)  H'∘Θ_ν = H_ν + const(y),     DΘ_ν·X_{H_ν} = X_{H'}∘Θ_ν on 𝒟_ν.
7.2 Convergence. For φ ∈ T^S let p_ν(φ) be the point of 𝒟_ν with angles (φ_s)_{s∈S_ν}, I = 0, z_n = \bar z_n = 0 for n ∉ S, z_s = y_s^{1/2}e^{-iφ_s}, \bar z_s = y_s^{1/2}e^{iφ_s} for s ∈ S∖S_ν. Then T_νp_{ν+1}(φ) = p_ν(φ). Let q^ν(φ) := Θ_ν(p_ν(φ)), so q^{ν+1}(φ) = Θ_ν(Φ_ν(p_ν(φ))).
 The points ξ_t := p_ν(φ)+t(Φ_ν(p_ν(φ))-p_ν(φ)) are in 𝒟_ν for complex |t| < 1/(8g_ν) (σ_ν > 1/8; I = 0, z_n = 0 at p_ν; the z_s, s ∈ S∖S_ν, are not moved). The components of Θ_ν are bounded by 2w_n, so by the Schwarz lemma
 (7.2)  |q_n^{ν+1}(φ)-q_n^ν(φ)| <= 32g_νw_n  for all n, φ.
 Hence q^∞ := lim q^ν exists uniformly, |q_n^∞| <= 2w_n, and |q_n^∞-q_n^0| <= 32w_nΣ_νe^{-ρN_ν/2} <= Cδ^{50p}w_n <= δw_n, where q_s^0 = y_s^{1/2}e^{-iφ_s} (s ∈ S), q_n^0 = 0 (n ∉ S). For φ ∈ T^S the point p_ν(φ) is real, and F_ν and (5.1) are real, so \bar q_n^ν is the conjugate of q_n^ν; the same holds for q^∞. Each q_n^ν depends continuously on finitely many φ_s, so each q_n^∞ is continuous on T^S (product topology).
 As |q_n^∞| <= 2w_n <= Cδe^{-2a|x_n|}, the map q^∞ : T^S -> ℓ^∞_{a/2} is continuous, and ||q^∞(φ)||_b <= Cδ < t_0 for b = a/2, a.
7.3 Equation of motion. Let ω_s^{ν,*} := ∂_sh(y)+c_s^ν(y) for all s ∈ S (∂_sh(y) at J_s = y_s for all s ∈ S, J_n = 0 for n ∉ S; c_s^ν := 0 for s ∉ S_ν). As |c_s^{(j)}| <= η_s^{-1}e^{-ρN_j}, the limit ω_s := ∂_sh(y)+Σ_{j>=0}c_s^{(j)}(y) exists for each s.
 At p_ν(φ) we have J_s = y_s (s ∈ S), J_n = 0 (n ∉ S), so X_{H_ν}(p_ν(φ)) = d/dt|_{t=0} p_ν(φ+tω^{ν,*}) + e_ν(φ), e_ν(φ) := X_{P_ν}(p_ν(φ)). (Indeed φ_s' = ∂_sh+c_s^ν+∂_{I_s}P_ν; I_s' = -∂_{φ_s}P_ν; z_n' = -i∂_{\bar z_n}P_ν for n ∉ S as z = 0; z_s' = -i∂_sh·z_s-i∂_{\bar z_s}P_ν for s ∈ S∖S_ν.)
 Claim: ||e_ν(φ)||_ν <= e^{-ρN_ν/2}. A monomial that contains the index j has reach >= |x_j|, so the sum of |P_{ν,m}|⟦m⟧_{σ_ν,r_ν} over these m is <= r_ν²e^{-ρN_ν-ρ_2(|x_j|-N_ν)_+}. A derivative divides the size by r_ν²η_s (I_s), by r_νw_n (\bar z_n), by w_s up to a factor C (\bar z_s, s ∈ S∖S_ν, because |z_s| = y_s^{1/2} <= 2^{1/2}w_s < 2w_s), and |k_s|e^{-σ_ν|k|} <= 8 for φ_s. So
 ||e_ν||_ν <= C sup_j w_j^{-2}e^{-ρN_ν-ρ_2(|x_j|-N_ν)_+} <= Cδ^{-2}e^{(4a-ρ)N_ν} (as 4a < ρ_2) <= e^{-ρN_ν/2}.
 t -> Θ_ν(p_ν(φ)+te_ν(φ))_n is holomorphic for |t| < e^{ρN_ν/2}/8 and bounded by 2w_n, hence |(DΘ_ν(p_ν)e_ν)_n| <= 16w_ne^{-ρN_ν/2}. With (7.1), x(t) := φ+tω^{ν,*}:
   |q_n^ν(x(t))-q_n^ν(φ)-∫_0^tX_{H'}(q^ν(x(τ)))_ndτ| <= 16|t|w_ne^{-ρN_ν/2}.
 Let ν -> ∞. ω^{ν,*} -> ω componentwise, q^ν -> q^∞ uniformly with bounds 2w_n, q^∞ is continuous: so q^ν(φ+τω^{ν,*}) -> q^∞(φ+τω) in ℓ^∞_{a/2}, boundedly in τ. X_{H'} is continuous and bounded on {||q||_{a/2} < t_0}. We get
   q^∞(φ+tω) = q^∞(φ)+∫_0^tX_{H'}(q^∞(φ+τω))dτ,
 so t -> q^∞(φ+tω) is a C^1 curve in ℓ^∞_{a/2} that solves q' = X_{H'}(q) for all real t.

## 8. Conclusion

Let U_y(φ) := Σ_nΨ(q^∞(φ))_nψ_n, ω(y) := (ω_s)_{s∈S}.
 (1) Continuity. q^∞ : T^S -> ℓ^∞_{a/2} and Ψ on the small ball are continuous, and ℓ^∞_{a/2} ⊂ ℓ²(N) continuously (Σ_ne^{-2a|x_n|} < ∞ by (2.1)).
 (2) Solutions. By Prop. 3.3(ii) with b = a/2, q(t) = Ψ(q^∞(φ+tω)) solves q' = X_H(q); that is, u(t) = U_y(φ+tω(y)) solves (NLS) for all t.
 (3) Size. By 3.3(i) with b = a: |Ψ(q^∞)_n-q_n^∞| <= C(Cδ)^{2p+1}e^{-2a|x_n|} <= Cδ^{2p}w_n. Together with 7.2, |<U_y(φ),ψ_s>-y_s^{1/2}e^{-iφ_s}| <= (δ+Cδ^{2p})w_s <= ½η_s^{1/2} <= ½y_s^{1/2}. Also |Ψ(q^∞)_n| <= Cδe^{-2a|x_n|}, so with (2.2) and a <= μ
   |U_y(φ)(x)| <= CδΣ_ne^{-2a|x_n|}⟨x_n⟩^{A_1}e^{-μ|x-x_n|} <= Cδe^{-a|x|}Σ_n⟨x_n⟩^{A_1}e^{-a|x_n|} <= Cδe^{-a|x|}.
 (4) Rational independence. Let 0 ≠ k ∈ Z^S have finite support. For large ν: |k| <= K_ν and |x_s| <= N_ν on supp k, so k ∈ 𝒦_ν and |k·ω^ν(y)| >= γ_ν by (5.2) with e = 0. Further |ω_s-ω_s^ν| <= |∂_sZ(y)-∂_sZ(y_{S_ν})|+Σ_{j>=ν}|c_s^{(j)}| <= CN_ν^Ce^{-ρ_1N_ν}+Cδ^{-2}e^{4aN_ν-ρN_ν} (first term as kind (2) in Lemma 5.4)
 <= e^{-ρN_ν/2}. So |k·ω| >= e^{-ρN_ν/16}-K_νe^{-ρN_ν/2} > 0.
 (5) Injectivity. Let U_y(φ) = U_y(φ'), σ := φ'-φ. (NLS) has unique solutions in ℓ²(Z^d) (H is bounded, u -> |u|^{2p}u is locally Lipschitz on ℓ²). So U_y(φ+tω) = U_y(φ'+tω) for all t. By (4) {tω} is dense in T^S (Kronecker: otherwise a character k ≠ 0 would be trivial on its closure, i.e. k·ω = 0). By continuity U_y(χ+σ) = U_y(χ) for all χ, hence
 U_y(χ+jσ) = U_y(χ) for j ∈ Z. By (3) |e^{-iχ_s}-e^{-i(χ_s+jσ_s)}| <= 1 for all j ∈ Z. If σ_s ≠ 0 mod 2π, the group generated by e^{iσ_s} contains an element at distance >= 3^{1/2} from 1, a contradiction. So σ = 0.
With the Definition in §6 (O compact, measure of the complement <= Cδ^{2p}) the Theorem is proved, for (F) and (I) and all p >= 1. ∎

(End of part 4.)

FINAL REPORT, part 5 of 5 (last part). Text of BLIND.md, §9-§11 (the three cases, hostile rereading, verdict):

## 9. How the proof reads in the three cases

(F), p = 1. S_ν = S for all ν, there is no activation (T_ν = id, no variables z_s with s ∈ S, no products of kind (2) in Lemma 5.4), #𝒦_ν <= (2N_ν²+1)^{#S}. Z = Z_2+Z_3+..., Z_2(J) = (λ/2)Σ_x[Σ_nψ_n⁴J_n²+4Σ_{n<m}ψ_n²ψ_m²J_nJ_m].
 The twist matrix is ∂_s∂_uZ_2 = λ(2-δ_{su})Σ_xψ_s²ψ_u²: diagonal >= |λ|(1-θ)², off-diagonal row sum <= 4θ|λ|, and |∂_s∂_nZ_2| <= 4θ|λ| for n ∉ S (S_3 = 0, no Y). The rest is Z_3+... = O(δ²) in the second derivatives. The divisors are >= γ_ν = e^{-ρN_ν/16}, γ_0 = δ^{6.25p} << δ^{2p}.
General p in (F). Only two changes: the factor Y(x)^{p-1} (and S_3) in Lemma 4.1, and η_s^{-p} instead of η_s^{-1} in the measure estimate. All parameters in 2.3 contain p.
(I). New are: (1) Lemma 4.1 needs lacunarity and |x_s| >= R_0, because y_s is exponentially small and must dominate the tails of the other ψ_u at x_s; (2) sites are activated only when N_ν reaches |x_s|/2; before that they are spectators inside P_ν, whose terms have reach >= |x_s| and
 are therefore smaller than r_ν²e^{-ρN_ν}e^{-ρ_2(|x_s|-N_ν)}; (3) products of kind (2) in Lemma 5.4; (4) #S_ν <= 3+log_2N_ν gives e^{Clog²N} conditions; (5) η_s^{-p} <= δ^{-2p}e^{4ap|x_s|} is beaten by γ_ν because a << ρ/p. That P is so small at distance R (rate ρ_2 = 2400ap >> a) comes from the M = 1250p Birkhoff steps:
 a monomial of degree >= 2M+2 which lives near x_s is <= w_s^{2M+2}, and one that connects x_s with a far place is <= e^{-μ'|x_s|/2}; a << μ/p makes both <= e^{-ρ_2|x_s|}.

## 10. Hostile rereading

 1. Conditions with k = 0? None is used. k = 0, deg 1 and k = 0, z_nz_m are excluded by gauge invariance; k = 0, z_n\bar z_m stays in 𝒜^ν. (P4) enters only in §3 (for r <= M).
 2. Number of conditions at step ν: finite, since |k| <= K_ν, supp k ⊂ {|x_s| <= N_{ν+1}}, and n, m ∈ B_ν. Everything with larger reach or |k| is left in P_ν and becomes admissible by the change of the weights only (Lemma 5.5(b)); it is not treated by a divisor.
 3. Normal frequencies are eigenvalues of a Hermitian matrix: only Lipschitz in y (Weyl), which is all that is used; no differentiability of eigenvalues, no eigenvectors, no simple spectrum.
 4. Parameter sets are Cantor-like: slopes are computed for the Lipschitz extensions \tilde c, \tilde Q on the full product of intervals; they agree with the true functions on O_ν.
 5. Constants independent of ν and of the mode: ρ, ρ_1, ρ_2 are never decreased. The loss e^{ρ_2κN_ν} (no decay of F inside the box |x| <= N_{ν+1}) and w^{-2} <= e^{0.031ρN_ν} are paid by e^{-ρN_ν}. The only rate that shrinks is σ_ν, with limit 1/8 (r_ν, h_ν, γ_ν shrink by design).
 6. The quadratic part of h in the actions is not small. It is not in P_ν; its bracket with F has a factor r_ν² = e^{-4ρN_ν} (Lemma 5.4). This is why deg-0 terms are required to be <= r_ν²e^{-ρN_ν} and not only <= e^{-ρN_ν}.
 7. Activation: a term z_s\bar z_s·m may lose its reach (y_s·m). As N_{ν+1} < 2N_ν < |x_s|, its weight e^{ρ_2(|x_s|-N_{ν+1})_+} was at least the new one. Fine.
 8. Domain of y: 𝒰 shrinks from D_ν to D_ν^♭ only; F is analytic there because the divisors change by <= CK_νh_{ν+1} << γ_ν. No derivative in y is taken in the KAM step.
 9. Infinitely many modes: every Φ_ν moves finitely many variables; the limit is uniform in the norm sup_n|q_n|/w_n; continuity in φ ∈ T^S (product topology) is claimed only in the weaker space ℓ^∞_{a/2} (in ℓ^∞_a it could fail). Therefore Ψ was constructed for b = a/2, too.
10. In case (I) the frequencies ω^ν of old sites also change by the activation of new sites, by <= CN^Ce^{-ρ_1N_ν}; used in 7.3 and 8(4). The conditions (5.2) are only used at their own step, and in 8(4) with the above comparison.
11. θ depends on p only (Lemma 4.1: all constants in the leading part are C_p; the other terms are small by δ or R_0). a = μ/(20000p). R_0 depends on H, p. In case (F) C (also in the final decay estimate) depends on S; this cannot be avoided if x_s is far from 0.
12. Checks by computer. Exact arithmetic: all exponent inequalities of 2.3, 5.2-5.5, 6, 7.3, 8(4), for every p >= 1 (each one is linear in 1/p). Computer algebra: the bracket conventions, the homological equations for the types I_s, z, \bar z, z\bar z, zz, \bar z\bar z, the formula for {f(J),m_1}, the symplecticity of (5.1), and formula (iv) for p = 1,2,3. Numerics: one integration of (NLS) on 9 sites for p = 1 and one for p = 2, two excited modes each: the measured shifts ω_s-E_s agree with ∂Z_{p+1}/∂J_s within 0.5 %, and the sign in e^{-iφ_s} is right; this tests only (iv) and the signs, not the Theorem. The proof itself was checked by hand only (no proof assistant).

## 11. Verdict

 (F): RECONSTRUCTED (complete proof, all p >= 1).
 (I): RECONSTRUCTED (complete proof, all p >= 1).
 No hint was used; no source on this statement was consulted; the repository was not opened, git was not used.
 Time log (UTC, 22 Dec 2026): 13:28 statement saved; 13:44 plan; 13:57-14:00 §1-§8 written; 14:04 §9-§11 written; until 14:14 two complete rereadings with small corrections.

(End of part 5 and of BLIND.md.)
