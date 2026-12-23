<!-- Notes of an unfinished blind reconstruction: P128, characterization of the class S_3 (third attempt).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-28a57655-417c-5b45-afb0-ef01d7903f57) that saw only the statement, four known facts and one sentence of hint, not our proof.
The platform stopped the agent under its usage policy at 20:20 UTC, 22 December 2026, before it could write a proof. Joined from its working file by the coordinator without changes.
STATE: direction "only if": short complete argument (Note 1). Direction "if": a plan and several proved steps (Notes 3, 4); the sum over the scales of small porosity is open (Note 5).
This is NOT a reconstruction of the theorem. No human has checked this text. -->

# P128, class S_3: working notes of the third attempt at an independent proof

### Note 1 (time below)
- "Only if": for x in E_* and Φ in J_E, |Φ|<=1, V = primitive of g = Im Φ vanishing on E, |V| <= dist(.,E):
  Re Φ(x) = (1/2π)∫ V(θ)/(2 sin²((x-θ)/2)) dθ. Hence |∫ReΦ d(δ_x-δ_y)| <= D_E(x,y)/2π, and (K2) with λ = δ_x-δ_y gives D_E >= 4π/C.
- Heuristics for "if": p(x,I) = |I|²/|x-I|² (I Whitney arc). Pair condition <=> |x-y| >= c min(r_x,r_y), r_x := scale up to which Σ_I p(x,I) reaches ε.
- Attempted counterexample: x with K gaps I_k at scales 2^-k, p_k = δ/K, compensated by J masses at distance A|I_k| from I_k: cost C_J A² δ, gain A^-J.
  For fixed δ the gain is bounded (uniqueness for one Whitney arc: ∫dσ(z)/|z-θ|² = const on I is impossible for a finite measure), so no counterexample this way.
- Alternative to duality: construct Φ scale by scale (prescribe signs s_x, x in E_*).

### Note 2
Plan (L/S decomposition). p(Q) = porosity of the dyadic arc Q = Σ_I |I|²|Q|/D(I,Q)³. a << ε = c δ_0.
 L-arcs: p(Q) >= a. One Whitney arc I ~ Q with |I| >= c a |Q|; compactness: |σ(Q)| <= C(η,a) N_I(σ) + η Σ_Q' dec(Q,Q')|σ(Q')|, N_I(σ) = norm of ν|_I + μ|_I.
   Sum over ALL L-arcs: S_L = Σ_{Q in L}|σ(Q)| <= C(η,a)||M|| + η(S_L + ||σ||).
 S-points: x in E_* with p(x,2^k) < a for all 2^k <= r_x. Then >= ε/a scales are needed. Bad gaps I (cancellation in F_σ(θ_I)) are charged to masses in
   annuli around x; at most C scales per point z because of the pair condition => bad mass <= C a/ε ||σ||.
 L-points: |λ_x| = |σ(Q'_x minus union of smaller Q'_y)| up to S-points and μ, constant 1.
 To do: treat μ (lives on all of T), finiteness for absorption, exact definitions.

### Note 3 (KEY IDEAS, 19:55)
Step 1 (martingale version of the construction): for a dyadic grid, w(Q) ~ porosity. Choose signs/coefficients |g_Q| <= w(Q) from large to small scales so that
  G = Σ g_Q 1_Q satisfies |G| <= c + small everywhere, G(x) = c sign(λ_x) on E_*: always follow the "most urgent" point of Q (largest r_x); works because of the pair
  condition (Σ_{Q∋x,|Q|<=c r_x} w(Q) >= ε, only one unstopped point in each Q). Hence c(||λ|| - ||μ||) <= Σ_Q w(Q)|σ(Q)|.
Step 2: cancellation at a gap I needs two clusters with charges of OPPOSITE sign and comparable size. Potential function: Σ_{children}|σ(Q')| - |σ(Q)| = 2 min(|σ(Q')|,|σ(Q'')|)
  if signs are opposite, and Σ_Q [Σ_{Q' child of Q}|σ(Q')| - |σ(Q)|] <= ||σ||  (telescoping). So Σ_{bad I} T_I <= C a ||σ|| on scales of porosity <= a.
Step 3: scales with porosity >= a: compactness for one Whitney arc, error η||σ|| for every η.
=> c(||λ||-||μ||) <= C(a,η)||M|| + C(a+η)||σ||, choose a,η << c(δ_0).  THIS LOOKS LIKE A COMPLETE PLAN.

### Note 4 (details that are settled)
(a) Move to the line by X = tan(x/2) (cut point in a gap): kernel becomes exactly 1/(X-Θ)², dσ~ = (1+X²)dσ. E compact in R.
(b) Pair condition => (P): for x≠y in E_*: max(Σ_{|x-I|<=C1|x-y|} p(x,I), Σ_{|y-I|<=C1|x-y|} p(y,I)) >= ε0. r_x := sup{r: Σ_{|x-I|<=r}p(x,I) < ε0}; |x-y| >= min(r_x,r_y)/C1.
    c = 1/(2C1): every arc Q contains at most one x with |Q| <= c r_x ("active point x_Q").
(c) STEP 1 is rigorous for every grid and finitely supported λ: weights w(Q)>=0 with Σ_{Q∋x,|Q|<=c r_x}w(Q) >= ε2 for x in E_g => 
    λ(E_g)-λ(rest)-||μ|| <= (4/ε2) Σ_{Q active} w(Q)|σ(Q)|. (G moves towards sign(λ_{x_Q}) without overshooting, |G|<=1.)
(d) H_I(x) := ∫_{A|I|}^∞ 6(|I|/l)²(1-|x-θ_I|/l)_+ dl/l = (|I|/|x-θ_I|)² for |x-θ_I|>=A|I|, <= 3A^-2 always. H_I = 6 log2 · E_grid Σ_{Q∋θ_I,|Q|>=A|I|}(|I|/|Q|)²1_Q
    (random translation and dilation). H_I is a uniform limit (norm sup (1+x²)|.|) of ∫V(θ)/(x-θ)²dθ, V in C_c^∞(I) (Hahn-Banach + uniqueness for one Whitney arc).
(e) Loss lemma: for h>=0 on Q in the grid: σ(Q)>=0 => ∫_Q h dσ >= inf h σ(Q) - Σ_{P⊂Q} osc_P(h)L(P)/2, L(P) = Σ_{children}|σ|-|σ(P)|; ΣL(P) <= ||σ||.
OPEN: sum over S-scales: Σ_I min(Z_I^+,Z_I^-) <= C a ||σ||+..., Z_I^± = Σ_{Q∋θ_I}(|I|/|Q|)²σ(Q)^±. Multiplicity problem (same gap I used by many scales Q).

### Note 5 (multiplicity problem)
For S-scales: T'_I = Σ_{Q∋I}(|I|/|Q|)²|σ(Q)| versus X_I = max of the terms. T'_I >> X_I only if |σ(Q_j)| grows like |Q_j|² along the chain. LP/matching version seems true
(points of E_* wanting the same I have distances k_{i+1} >= k_i + 2^{k_i/2} in log scale), but direct combinatorics is messy. Look for a slicker device:
 (i) other weights w(Q), (ii) assign I to one owner Q_I depending on σ and show that most x (in |σ|-mass) own enough good I, (iii) compactness.
