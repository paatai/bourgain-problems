<!-- Blind reconstruction for P218, Theorem A (almost-periodic solutions for small hopping). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3d7251b8-ddbb-51e8-9d3f-4ea694daacad) that saw only
the statement and one line of hint, not our proof; last part sent 16:20 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

BLIND PROOF OF THEOREM A — FINAL REPORT, message 1 of 8 (22 Dec 2026, about 16:20 UTC; finished before the interim deadline, so this replaces the interim state)

VERDICTS
 (a)–(c): RECONSTRUCTED (complete proof, all p≥1 at once, with c_i=1, |h_i|≤1/200, |U(θ)_x|≤5e^{-|x|^{1/2}/64} for |x|>R_0).
 (d): RECONSTRUCTED (Fubini in (V,τ); exceptional probability ≤CR_0^{-2} uniformly in τ).
 The statement is not false: no obstruction found, no counterexample. No KAM theorem is used as a black box; the localization input (Aizenman–Molchanov fractional moments, finite-volume eigenfunction correlator) is proved in the text.
 Not consulted: the repository on this machine, the web, git.
 The text was reread twice line by line by internal referees (subagents of mine, same prohibitions) and once more by me; two errors of FORMULATION were found and repaired (listed in 9.7(xii)); no open gap is known to me. All algebraic identities were checked numerically (9.8); numerics test algebra only, not the estimates.

The complete text of BLIND.md follows in messages 1–8 (≈50 000 characters). A byte-identical copy is in my agent store as /cursor/stores/self/BLIND.md (sha256 ea7b023e9c795118abe608d7175297ab819956fc45a72a3556ba305efee0be85), in case you can open it.

======================= BLIND.md, part 1 =======================

# BLIND.md — independent ("blind") proof attempt

Statement saved: Tuesday, 22 December 2026, 14:11 UTC (`date -u`), before any work was done.

## 0. The statement, word for word

SETTING. |x| = |x_1|+...+|x_d| on Z^d, d >= 1, (Δu)_x = Σ_{|y-x|=1} u_y. The potential V = (V_x), x in Z^d, is a family of independent real random variables; V_x has a density bounded by D_0, and |V_x| <= V_*. Let p in {1,2,...}, λ in R, and
 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + λ |u_x|^{2p} u_x ,  x in Z^d.
T = R/2πZ, and T^N (N = {1,2,...}) is the infinite torus with the product topology.

THEOREM A. There is ε_0 = ε_0(d,D_0,V_*) > 0 such that for 0 < |ε| <= ε_0, every λ in R and every p >= 1 the following holds for almost every V. There are distinct sites j_1, j_2, ... in Z^d, numbers ρ_i > 0, a vector ω in R^N with k·ω ≠ 0 for every finitely supported k in Z^N\{0}, and a continuous injective map U : T^N -> l^2(Z^d) such that
 (a) for every θ in T^N the function u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2). It is Bohr almost periodic, the closure of its orbit is U(T^N), and for every i its Fourier-Bohr coefficient lim_{T->∞} (1/T) ∫_0^T u_{j_i}(t) e^{iω_i t} dt is not zero. (So u is almost periodic with infinitely many rationally independent frequencies and not quasi-periodic.)
 (b) U(θ)_{j_i} = ρ_i^{1/2} (c_i e^{-iθ_i} + h_i(θ)) with 9/10 <= c_i <= 1 and |h_i| <= 1/100; |ω_i - V_{j_i}| <= |ε|; sup_θ Σ_x (1+|x|)^K |U(θ)_x|^2 < ∞ for every K.
 (c) sup_θ ||U(θ)|| can be made arbitrarily small.
 (d) For almost every V and every κ > 0 there are sites j_i, numbers ρ_i^0 > 0 and a set T_V in [1,2]^N of product Lebesgue measure >= 1-κ such that (a), (b) hold with these j_i and with ρ_i = τ_i ρ_i^0 for every τ in T_V.

HINT (one line): use the potentials at the excited sites as parameters (they do not enter the linear operator that governs the other modes) and open one new mode at a time, in growing boxes R_{m+1} = R_m^2.

(End of the statement. Everything below is my own work.)

# OVERVIEW OF THE PROOF (one page)

* Unknowns: a torus with n modes in the box Λ_n={|x|≤R_n}, frequencies ω∈R^n FIXED, the potentials 𝐕=F_n(ω) at the n excited sites are the counterterms. F_n=id+(Lipschitz ¼), so at the end F_n(ω)=V_{J_n} is solved for ω. The linear operator that governs all other modes is H'_n=H restricted to Λ_n∖J_n; it does not contain V_{J_n}, so V_{J_n} is independent of everything that has been constructed (this is the hint).
* All Fourier coefficients are real (time reversal) and U has gauge charge 1. Then Ū(θ)=U(-θ): the equation and its linearization become C-linear and holomorphic in ω, and in the linearization the Fourier mode k=0 occurs only in harmless blocks. Hence small divisors are needed only for k≠0, where k·ω moves with speed ≥1 while the eigenvalues move with speed ≤¼: no Minami estimate, no lower bound for eigenvalue spacings.
* One new mode per stage: box R_n=R_{n-1}², amplitude a_n=e^{-αR_{n-1}/8}, small divisors ≥γ_n=R_n^{-C(n+1)}=exp(-O((log R_{n-1})²)). Since the errors when one passes to the next box are ≤a_nq_n with q_n=e^{-αR_{n-1}/5}, ONE contraction for the torus and ONE contraction for the reducibility of the linearized operator suffice per stage; there is no inner KAM iteration. The induction starts with U=0 in the box Λ_0.
* The reduced operator A_n=H'_n+B_n is never diagonalized with localized eigenfunctions; only its resolvent at non-resonant energies is used, and it is compared with the resolvent of H'_n. So the only input from localization theory is a finite-volume eigenfunction correlator bound for H (proved in one page).
* The new site is chosen among log_2R_n candidates far away such that H'_n has no resonance with it nearby ("good site"); the new mode is then decoupled exactly by an explicit rotation.
* p and λ enter only through constants C_p(1+|λ|) in front of positive powers of a_n; so p=1 and general p are treated together.

(End of message 1. Message 2: Sections 1, 2.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 2 of 8 (BLIND.md, Sections 1 and 2)

# THE PROOF

## 1. Conventions, scales, sites

**1.1 Notation.** Throughout 0<|ε|≤ε_0 with 2dε_0≤1; H=εΔ+V; for a finite set L⊂Z^d, H_L is the restriction of H to ℓ²(L) (zero boundary condition). E_*:=V_*+1, so spec H_L⊂[-E_*,E_*]. α:=1/8. On R^n, C^n: |ω|=max|ω_i|. For k∈Z^n: |k|=Σ|k_i|, ⟨k⟩=Σk_i ("charge"). M^t is the transpose of a matrix; no complex conjugates are used in the construction. C denotes constants that depend only on d,D_0,V_*; C_p may depend also on p. η_0:=1/2000. ε_0=ε_0(d,D_0,V_*) is fixed at the end of Section 2.

**1.2 Scales.** R_0 is an integer, R_0≥R_*(d,D_0,V_*,ε,λ,p); C_2:=d+4, C_3:=20d+30. For n≥0

  R_n:=R_0^{2^n} (so R_n=R_{n-1}²),  Λ_n={|x|≤R_n},  N_n=|Λ_n|≤R_n^{2d},  K_n=R_n²,  γ_n:=R_n^{-C_3(n+1)},  Γ_n:=γ_n^{-6},  h_n:=γ_n^{20},

and for n≥1  ℓ_n=⌊R_{n-1}^{1/2}⌋,  a_n:=ρ_n^{1/2}, ρ_n:=τ_n e^{-αR_{n-1}/4}  (τ_n∈[1,2] arbitrary but fixed; e.g. τ_n=1),
  q_n:=e^{-αR_{n-1}/5},  κ_n:=e^{-αℓ_n/3},
  s_n:=1+2^{-n},  s'_n:=(s_{n-1}+s_n)/2,  so s_{n-1}-s'_n=s'_n-s_n=2^{-n-1}, 1<s_n≤s_0=2.

(★) *For all C,c>0 there is R_*(C,c) such that for R_0≥R_*(C,c) and all n≥1: γ_n^{-C}≤exp(cR_{n-1}^{1/2}).*
Indeed n+1≤2^n≤2 log R_{n-1}, so γ_n^{-1}=exp(2C_3(n+1)log R_{n-1})≤exp(4C_3(log R_{n-1})²).
Consequently every inequality "C·C_p·(1+|λ|)·|ε|^{-1}·γ_n^{-C'}·e^{-cR_{n-1}^{1/2}}≤1" (C,C_p,C',c>0 independent of n) holds for ALL n≥1 as soon as R_0 is large; prefactors like n, 2^n, N_n^C, K_n are ≤γ_n^{-1} and are covered. All other largeness conditions on R_0 compare n, 2^n, C^n or powers of R_n with a higher power or an exponential of R_n=R_0^{2^n} (e.g. 3M_nℓ_n≤R_{n-1}, ∏M_i≤R_n, C^n≤R_n/200, 8R_{n-2}≤R_{n-1}, 2^{n+3}≤R_n); they too hold for all n once R_0 is large. Finitely many types of such conditions are used, so R_* exists. I write "(★)" when this is used. Facts used all the time:

  (1.1) R_n^{C_3}≤γ_n^{-1/2} (n≥1);  γ_n≤γ_{n-1}², hence h_n≤h_{n-1}/100;  h_{n-1}≥γ_n^{10};
  (1.2) a_n≤a_i for i≤n;  a_n²≤2q_n e^{-αR_{n-1}/20};  Γ_n^{4} q_n^{1/8}, Γ_n^4 a_n^{1/8}, κ_n/h_n, Σ_{m≥1}q_m^{1/8} are as small as we like;
  (1.3) e^{-(s_{n-1}-s'_n)K_n}≤e^{-4R_n};  4q_n+e^{-αℓ_n/2}≤κ_n/2;  κ_{n+1}≤h_n/100 .

(γ_{n-1}=R_n^{-C_3n/2}≥γ_n^{1/2} gives h_{n-1}≥γ_n^{10}; 2^{-n-1}R_n²≥4R_n.)

**1.3 Sites.** M_n:=⌈log_2R_n⌉; the n-th set of candidates is 𝒞_n={(2R_{n-1}+3iℓ_n)e_1: 1≤i≤M_n}. For R_0 large 3M_nℓ_n≤R_{n-1}, so 2R_{n-1}<|c|≤3R_{n-1} for c∈𝒞_n; the balls {|x-c|≤ℓ_n}, c∈𝒞_n, are pairwise disjoint and lie in Λ_n∖Λ_{n-1}. A *selection* is J_n=(j_1,…,j_n), j_i∈𝒞_i; there are at most ∏_{i≤n}M_i≤R_n of them. J_n is also used for the set {j_1,…,j_n}; J_{n-1}=J_n∩Λ_{n-1}. Put

  L_n:=Λ_n∖J_n,   H'_n:=H_{L_n},   𝟙_n:=Σ_{|x-j_n|=1}δ_x∈ℓ²(L_n).

*H'_n does not contain the potentials V_{j_1},…,V_{j_n}*; L_{n-1}⊂L_n. Sites of J_n are not adjacent to each other.

**1.4 Weights.** 𝔴_0:=1 and for n≥1 𝔴_n(x):=exp(α(|x|-4R_{n-1})_+). Then 𝔴_n=1 on Λ_{n-1}, on J_n and on the neighbours of J_n, and 𝔴_n(x)≤𝔴_n(y)e^{α|x-y|}.

## 2. The linear operator: localization and good sites

**Lemma 1.** Let C_0:=2(2D_0)^{1/2} and 2deC_0ε_0^{1/2}≤1. For every finite L⊂Z^d, x,y∈L and E∈R: 𝔼|G_L(x,y;E)|^{1/2}≤C_0e^{-|x-y|}, where G_L(E)=(E-H_L)^{-1} (defined for a.e. V).

*Proof.* det(E-H_L) is a polynomial in (V_x)_{x∈L} that is not identically 0, so E∉spec H_L a.s. A density bounded by D_0 gives sup_{r∈R}𝔼|V_x-r|^{-1/2}≤∫_{|v|≤1/(2D_0)}D_0|v|^{-1/2}dv=C_0. Let L'=L∖{x}. The Schur complement formula gives
 (E-V_x-ε²Σ_{u,u'~x}G_{L'}(u,u';E)) G_L(x,y;E) = δ_{xy}+(1-δ_{xy}) ε Σ_{u~x}G_{L'}(u,y;E)  (u,u'∈L').
G_{L'} does not depend on V_x. For x=y this gives the bound C_0. For x≠y we integrate first over V_x, use |Σ_u·|^{1/2}≤Σ_u|·|^{1/2} and induction on |L|: 𝔼|G_L(x,y)|^{1/2}≤C_0|ε|^{1/2}·2d·C_0e^{-|x-y|+1}≤C_0e^{-|x-y|}. ∎

**Lemma 2.** Let Q_L(x,y):=Σ_{E∈spec H_L}|P_E(x,y)|, P_E = spectral projection. Then 𝔼Q_L(x,y)≤C_1e^{-|x-y|} with C_1=C_1(D_0,V_*).

*Proof.* The discriminant of the characteristic polynomial is a non-zero polynomial in V, so the spectrum is a.s. simple and Q_L(x,y)=Σ_a|ψ_a(x)ψ_a(y)| with real normalized eigenfunctions. If x=y, Q_L=1. Let x≠y and Q_½(x,y):=Σ_a|ψ_a(x)|^{3/2}|ψ_a(y)|^{1/2}. By Cauchy–Schwarz Q_L(x,y)≤Q_½(x,y)^{1/2}Q_½(y,x)^{1/2}, so it suffices to bound 𝔼Q_½(x,y).
Fix all potentials except v=V_x and write H_v=H_0+v|δ_x⟩⟨δ_x|. Let 𝒦 be the cyclic subspace of δ_x (the same for all v), m=dim 𝒦. The eigenvectors in 𝒦^⊥ vanish at x. On 𝒦 the operator H_v has m simple eigenvalues E_a(v), analytic in v, with ψ_a(x)≠0 and dE_a/dv=|ψ_a(x)|²>0. With f(E)=⟨δ_x,(E-H_0|_𝒦)^{-1}δ_x⟩, E is an eigenvalue of H_v|_𝒦 iff v=v(E):=1/f(E) (v(E)=0 at the poles of f); hence (a,v)↦E_a(v) is a bijection of {1..m}×R onto R minus the finitely many zeros of f. Let ψ^E∈𝒦 be the eigenvector of H_{v(E)} for E. If ϱ_x is the density of V_x, the substitution E=E_a(v) gives
  𝔼_{V_x}Q_½(x,y)=∫ϱ_x(v)Σ_a|ψ_a(x)|²|ψ_a(y)/ψ_a(x)|^{1/2}dv=∫ϱ_x(v(E))|ψ^E(y)/ψ^E(x)|^{1/2}dE .
Only |E|≤E_* and |v(E)|≤V_* contribute. For v'≠v(E) (and E outside a finite set) (E-H_{v'})ψ^E=(v(E)-v')ψ^E(x)δ_x, so ψ^E(y)/ψ^E(x)=(v(E)-v')G_{v'}(y,x;E). Averaging over v' with the density ϱ_x(v') we get |ψ^E(y)/ψ^E(x)|^{1/2}≤(2V_*)^{1/2}𝔼_{V_x}|G_L(y,x;E)|^{1/2}.
Hence 𝔼Q_½(x,y)≤D_0(2V_*)^{1/2}∫_{|E|≤E_*}𝔼|G_L(y,x;E)|^{1/2}dE≤D_0(2V_*)^{1/2}·2E_*C_0e^{-|x-y|}. ∎

**Event 𝖫_n(J_n)** (depends only on V_{L_n}): Q_{L_n}(x,y)≤R_n^{C_2}e^{-|x-y|/2} for all x,y∈L_n. By Markov and N_n≤(3R_n)^d
  (2.1) ℙ(𝖫_n(J_n) fails)≤N_nR_n^{-C_2}C_1Σ_ze^{-|z|/2}≤CR_n^{-4} .
On 𝖫_n(J_n), since (z-H'_n)^{-1}=Σ_E(z-E)^{-1}P_E and 1/2=4α:
  (2.2) |(z-H'_n)^{-1}(x,y)|≤R_n^{C_2}e^{-4α|x-y|}/dist(z,spec H'_n)  for all z∈C.

**Lemma 3 (good sites).** Let c∈Z^d, ℓ≥1, D_c={0<|x-c|≤ℓ}, 𝟙_c=Σ_{|x-c|=1}δ_x, g^{loc}(E)=ε(E-H_{D_c})^{-1}𝟙_c, p^{loc}(E)=(E-H_{D_c})^{-1}g^{loc}(E),
 𝒢_c={E∈[-E_*,E_*]∖spec H_{D_c}: Σ_xe^{2α|x-c|}|g^{loc}(x)|≤η_0/2, Σ_xe^{2α|x-c|}|p^{loc}(x)|≤η_0/2},
 v_c(E):=E-ε𝟙_c^tg^{loc}(E)  (E∈𝒢_c).
(a) |v_c(E)-E|≤|ε|η_0/2, and v_c-id has Lipschitz constant ≤(η_0/2)² on 𝒢_c. (b) Call c *good* if V_c∈v_c(𝒢_c). There is ε_0(d,D_0,V_*)>0 such that for |ε|≤ε_0 and every ℓ: ℙ(c is good)≥1/2.

*Proof.* (a) The first claim is clear. v_c(E)-v_c(E')-(E-E')=ε²(E-E')𝟙^t(E-H_D)^{-1}(E'-H_D)^{-1}𝟙=(E-E')g^{loc}(E)^tg^{loc}(E'). (b) By Lemma 1, for each fixed E, 𝔼|g^{loc}(x)|^{1/2}≤C|ε|^{1/2}e^{-|x-c|}, and by Cauchy–Schwarz 𝔼|p^{loc}(x)|^{1/4}≤|ε|^{1/4}Σ_{x',u~c}(𝔼|G(x,x')|^{1/2})^{1/2}(𝔼|G(x',u)|^{1/2})^{1/2}≤C|ε|^{1/4}(1+|x-c|)^de^{-|x-c|/2}.
Markov's inequality for the moments 1/2 and 1/4 of the two sums (with α=1/8: Σ_xe^{α|x-c|-|x-c|}<∞, Σ_x e^{α|x-c|/2-|x-c|/2}(1+|x-c|)^d<∞) gives ℙ(E∉𝒢_c)≤C(|ε|/η_0)^{1/4} for |E|≤E_*, uniformly in ℓ; by Fubini 𝔼|[-E_*,E_*]∖𝒢_c|≤C(|ε|/η_0)^{1/4}. By (a), v_c extends (McShane, truncated) to v:R→R with |v-id|≤1/2 and v-id of Lipschitz constant ≤1/2. v is a homeomorphism, v([-E_*,E_*])⊃[-V_*,V_*], and [-V_*,V_*]∖v_c(𝒢_c)⊂v([-E_*,E_*]∖𝒢_c) has measure ≤(3/2)|[-E_*,E_*]∖𝒢_c|. V_c has density ≤D_0 and is independent of 𝒢_c,v_c. So ℙ(c not good)≤C|ε|^{1/4}≤1/2 for |ε|≤ε_0. ∎

Goodness of c∈𝒞_n (always with ℓ=ℓ_n) depends only on V in {|x-c|≤ℓ_n}. These balls are disjoint, hence
  (2.3) ℙ(no good candidate in 𝒞_n)≤2^{-M_n}≤1/R_n .
This fixes ε_0: 2dε_0≤1, 2deC_0ε_0^{1/2}≤1 and Lemma 3(b). ε_0 does not depend on λ,p.

(End of message 2. Message 3: Sections 3, 4.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 3 of 8 (BLIND.md, Sections 3 and 4)

## 3. The algebraic frame: everything is C-linear and holomorphic in ω

**3.1 Functions.** f(θ)=Σ_{k∈Z^n}f(k)e^{-ik·θ}, θ∈T^n, |f|_s:=Σ_k|f(k)|e^{s|k|} (a Banach algebra). f^#(θ):=f(-θ), i.e. f^#(k)=f(-k). *If all f(k) are real, f^#= f̄ on T^n.* All functions below have real Fourier coefficients when ω is real, but are used also for complex ω; # is C-linear and isometric. "k·ω" denotes also the multiplier (k·ωf)(k)=(k·ω)f(k), i.e. k·ω f=iΣω_l∂_{θ_l}f. It is a derivation and (k·ω)(f^#)=-((k·ω)f)^#. f has charge m if f(k)=0 for ⟨k⟩≠m; f^# has then charge -m.

**3.2 The equation in a box.** For U:T^n→C^{Λ_n} and a vector 𝐕=(𝐕_1..𝐕_n) of potentials at the sites j_1..j_n put
  𝓕_n(U,𝐕):=(k·ω)U-(εΔ_{Λ_n}+V_{L_n}⊕𝐕)U-λU^{p+1}(U^#)^p   (products sitewise).
If ω,𝐕 and the coefficients of U are real, 𝓕_n(U,𝐕)=e and 𝐕=V_{J_n}, then u(t)=U(θ+tω) satisfies i du/dt=(εΔ_{Λ_n}+V)u+λ|u|^{2p}u+e(θ+tω).
*Rotated coordinates*: for y:T^n→C^{Λ_n} put ŷ=rot(y), ŷ_x=y_x (x∈L_n), ŷ_{j_i}=e^{iθ_i}y_{j_i}; 𝓕̂_n:=rot 𝓕_n. A rotated vector is written (z,w), z on L_n, w on J_n. Only U with U_x of charge 1 for every x occur; so rotated vectors have charge 1 on L_n and charge 0 on J_n ("admissible vectors").

**3.3 Operators.** T=T^1+T^2# acts by (Ty)(θ)=T^1(θ)y(θ)+T^2(θ)y^#(θ), T^σ matrix functions; such T are treated as pairs of symbols with the product (T^1+T^2#)(S^1+S^2#)=(T^1S^1+T^2S^{2#})+(T^1S^2+T^2S^{1#})#. Define
  transpose: (T^⊤)^1(k)=T^1(-k)^t, (T^⊤)^2(k)=T^2(k)^t;  tilde: T~:=T^1-T^2#;  (∂T)^σ(k):=(k·ω)T^σ(k).
Direct verification on symbols gives (I also checked all these rules numerically):
  (3.1) (TS)^⊤=S^⊤T^⊤; ~ is an automorphism of the algebra which commutes with ⊤ and ∂;
  (3.2) (k·ω)∘T=∂T+T~∘(k·ω); hence ∂(TS)=(∂T)S+T~∂S;  (∂T)^⊤=-∂(T~^⊤).
*Admissible operators* map admissible vectors to admissible vectors: the charges of the entries are LL^1:0, LL^2:2, LJ^1,LJ^2:1, JL^1:-1, JL^2:1, JJ^1,JJ^2:0. They form an algebra which is invariant under ⊤,~,∂. **Therefore the Fourier mode k=0 occurs only in the blocks LL^1, JJ^1, JJ^2.** All operators below are admissible.
Group 𝔊:={W: W^⊤W~=1}. (Writing T as the matrix ((T^1,T^2),(T^{2#},T^{1#})) one sees that a left inverse is a right inverse.) For W∈𝔊: W^{-1}=W~^⊤, (W^⊤)^{-1}=W~, W~∈𝔊, and for every operator 𝖪 with symbols
  (3.3) W^⊤∘(k·ω-𝖪)∘W=k·ω+W^⊤∂W-W^⊤𝖪W;  if 𝖪^⊤=𝖪 then the operator W^⊤𝖪W-W^⊤∂W is symmetric (=its ⊤).
(Second claim: 0=∂(W~^⊤W)=∂(W~^⊤)W+W^⊤∂W, so (W^⊤∂W)^⊤=(∂W)^⊤W=-∂(W~^⊤)W=W^⊤∂W.) If Y^⊤=-Y~ (Lie algebra 𝔤), then e^Y∈𝔊, because (e^Y)^⊤=e^{-Y~}. Symbols that do not depend on an additional angle may be used in (3.3) with additional angles: only modes k with zero component in the new direction occur in them.

**3.4 Norms.** Let 𝔴=𝔴_n, 𝔴*(x,x')=max(𝔴(x),𝔴(x')). For vectors ‖y‖_s:=max_x𝔴(x)|y_x|_s. For operators, with t(x,x')=|T^1(x,x')|_s+|T^2(x,x')|_s,
 ‖T‖_s:=max( max_xΣ_{x'}𝔴*(x,x')t(x,x'), max_{x'}Σ_x𝔴*(x,x')t(x,x') ). Since 𝔴≥1, 𝔴*(x,x'')≤𝔴*(x,x')𝔴*(x',x''), so
  (3.4) ‖TS‖_s≤‖T‖_s‖S‖_s, ‖Ty‖_s≤‖T‖_s‖y‖_s, ⊤ and ~ are isometric; a rank-one matrix uv^t has ‖uv^t‖≤Σ𝔴|u|·Σ𝔴|v|; the operator norm on ℓ² of a constant matrix is ≤‖·‖; a diagonal operator has ‖diag(f)‖=max𝔴|f|.
(The identity has a LARGE norm, max𝔴. For W,𝖴,e^Y only ‖W-1‖ etc. is used: ‖(1+X)T(1+X')‖≤(1+‖X‖)‖T‖(1+‖X'‖), ‖(1+X)y‖≤(1+‖X‖)‖y‖, ‖e^Y-1‖≤e^{‖Y‖}-1.)
If the stage matters I write ‖·‖_{s;n}. Objects on Λ_{n-1} are extended to Λ_n by 0 (operators W∈𝔊 by the identity, i.e. W-1 by 0); since 𝔴_n=1 on Λ_{n-1}, ‖·‖_{s;n}≤‖·‖_{s;n-1} for them (for W-1 in the second case). 𝖯_K:= projection on the Fourier modes |k|≤K, 𝖯^*_K:= on 0<|k|≤K; both commute with ⊤,~.
  (3.5) ‖(1-𝖯_{K_n})T‖_{s'_n}≤e^{-4R_n}‖T‖_{s_{n-1}},  ‖∂_{θ_i}y‖_{s-δ}≤δ^{-1}‖y‖_s.

**3.5 Linearization.** In rotated coordinates
  𝓕̂_n(Û+v̂,𝐕+ν)=𝓕̂_n(Û,𝐕)+(k·ω-𝖧_n(𝐕)-𝖲(U))v̂-ν(Û_J+v̂_J)-𝒩l(v̂),
where νX_J has the components ν_iX_{j_i} on J_n and 0 on L_n; 𝒩l(v̂)_x is a polynomial of degree 2p+1 in (Û_x,Û_x^#,v̂_x,v̂_x^#), each term of degree ≥2 in v̂, so |𝒩l(v̂)_x|_s≤C_p|λ|(|Û_x|_s+|v̂_x|_s)^{2p-1}|v̂_x|_s²; 𝖲(U) is sitewise diagonal,
  𝖲^1=λ(p+1)(ÛÛ^#)^p, 𝖲^2=λpÛ^{p+1}(Û^#)^{p-1};
  𝖧_n(𝐕)(z,w)=( H'_nz+εΣ_i𝟙_ie^{-iθ_i}w_i ,  ((𝐕_i-ω_i)w_i+εe^{iθ_i}𝟙_i^tz)_i ).
(At j_i: e^{iθ_i}(k·ω)(e^{-iθ_i}w_i)=(k·ω+ω_i)w_i, and e^{iθ_i}U_{j_i}^{p+1}U_{j_i}^{#(p-1)}(e^{-iθ_i}w_i)^#=Û^{p+1}Û^{#(p-1)}w_i^#.) 𝖧_n and 𝖲(U) are admissible and symmetric.

## 4. The inductive statement

Fix a (deterministic) sequence of sites j_i∈𝒞_i and τ. Consider V for which 𝖫_m(J_m) holds for 1≤m≤n.

**S(n).** *The construction of Section 5 can be carried out for the stages 1,…,n and gives the following objects, which are definite functions of V_{L_n}, τ_1,…,τ_n and ω only (**not** of V_{j_1},…,V_{j_n}):* finite sets Π_m⊂(h_m/4)Z^m∩[-E_*-1,E_*+1]^m, 1≤m≤n, defined in 5.4 (Π_n may be empty; then nothing is claimed for stage n), with them
 𝒪_n:={ω∈C^n: dist(ω,Π_n)<h_n}, N̄_n:={ω∈R^n: dist(ω,Π_n)≤h_n/4}, N*_n:={ω∈R^n: dist(ω|_m,Π_m)≤h_m/2, 1≤m≤n};
holomorphic functions of ω∈𝒪_n, real for real ω: F_n∈C^n, an admissible Û_n, an admissible W_n∈𝔊, a symmetric L_n×L_n matrix B_n and a symmetric n×n matrix T_n, such that with A_n:=H'_n+B_n and the norms ‖·‖_{s_n;n}
 (i) e_n:=𝓕_n(U_n,F_n) satisfies ‖ê_n‖≤e^{-R_n};
 (ii) W_n^⊤∘(k·ω-𝖧_n(F_n)-𝖲(U_n))∘W_n = k·ω - A_n⊕½T_n(1+#) - ℛ_n,  ‖ℛ_n‖≤e^{-R_n};
 (iii) ‖Û_n‖≤Σ_{m≤n}2a_m≤1, ‖W_n-1‖≤1/200+Σ_{m≤n}q_m^{1/4}≤1/100, ‖B_n‖≤2n, ‖T_n‖≤14Σ_{m≤n}q_m≤1; Û_{n,j_i}=a_i(1+ĥ_i^{(n)}), |ĥ_i^{(n)}|_{s_n}≤Σ_{m=i}^nq_m^{1/2}≤1/200;
 (iv) N̄_n⊂N*_n, and for ω,ω̂∈N*_n: |(F_n(ω)-ω)-(F_n(ω̂)-ω̂)|≤¼|ω-ω̂|; if ω,ω̂ differ in one coordinate only, |B_n(ω)-B_n(ω̂)|_{op}≤⅛|ω-ω̂|;
 (v) (recursion) for 1≤m≤n, everything taken at ω|_m resp. ω|_{m-1}:
   F_m=(F_{m-1}, ω_m-ε𝟙_m^tg_m(ω_m))+ν^{(m)},  B_m=B_{m-1}+B_m^{new}(ω_m)+ΔB_m,  U_m=U_{m-1}+ϕ_m+v_m,
   where g_m, B_m^{new}, ϕ_m are the explicit functions of ω_m given in 5.1–5.3, and ν^{(m)}, ΔB_m, v̂_m are holomorphic on 𝒪_m with |ν^{(m)}|≤4q_m, ‖ΔB_m‖≤7q_m, ‖v̂_m‖_{s_{m-1};m}≤a_mq_m^{1/2}/100.

S(0) holds trivially: T^0, Π_0=𝒪_0=N̄_0 a point, Û_0=0, W_0=1, B_0=0, ê_0=0, ℛ_0=0.

**Lemma 4.** Let f be holomorphic on 𝒪_m with values in a Banach space, |f|≤M. If ω,ω̂ are real points at distance ≤h_m/2 from Π_m, then |f(ω)-f(ω̂)|≤(8M/h_m)|ω-ω̂|. If ω∈N̄_m, ω̂∈C^m, |ω-ω̂|≤h_m/4, then also |f(ω)-f(ω̂)|≤(8M/h_m)|ω-ω̂|.
*Proof.* If ω,ω̂ are real and |ω-ω̂|≥h_m/4 the bound 2M suffices. Otherwise ζ↦f(ω+ζ(ω̂-ω)/|ω̂-ω|)-f(ω) is holomorphic for |ζ|<h_m/2, bounded by 2M and 0 at 0; Schwarz' lemma gives 4M|ω-ω̂|/h_m. ∎

(End of message 3. Message 4: Sections 5.1–5.3.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 4 of 8 (BLIND.md, Sections 5.1–5.3)

## 5. The step S(n-1)⇒S(n), n≥1

V satisfies 𝖫_m(J_m), m≤n; so (2.2) is available. Write ω=(ω',ω_n), j=j_n, a=a_n, q=q_n, Γ=Γ_n, K=K_n, 𝔴=𝔴_n, and ‖·‖=‖·‖_{s_{n-1};n} unless another index is given. (★) is used freely.

**5.1 The decoupling vector.** For z∉spec H'_n let g(z)=g_n(z):=ε(z-H'_n)^{-1}𝟙_n, p(z):=(z-H'_n)^{-1}g(z). Consider for real E
  (M1') dist(E,spec H'_n)≥γ_n;   (M1'') Σ_xe^{α|x-j|}|g(E;x)|≤0.8η_0, |p(E)|_{ℓ²}≤0.8η_0.

**Lemma 5.** (a) Let E^r∈R satisfy (M1') and (M1''), and z∈C, |z-E^r|≤h_n. (*Such z are called admissible energies.*) Then dist(z,spec H'_n)≥γ_n/2, Σ_xe^{α|x-j|}|g(z;x)|≤0.9η_0, |p(z)|_{ℓ²}≤0.9η_0, Σ_{x∈Λ_{n-1}}|g(z;x)|≤e^{-αR_{n-1}}, and Σ_x𝔴(x)|g(z;x)|≤0.9η_0. For any two REAL admissible energies E,E' (at arbitrary distance!) |g(E)-g(E')|_{ℓ²}≤η_0|E-E'|.
(b) Let E_0∈𝒢_j (Lemma 3 with c=j, ℓ=ℓ_n) and dist(E_0,spec H'_n)≥2γ_n. Then |ε𝟙_n^t(g(E_0)-g^{loc}(E_0))|≤e^{-αℓ_n/2}, and every real E with |E-E_0|≤h_n (in particular E_0) satisfies (M1') and (M1'').

*Proof.* (a) By (2.2), for dist(z,spec H'_n)≥γ_n/2 and any f: Σ_xe^{α|x-j|}|((z-H'_n)^{-1}f)(x)|≤γ_n^{-2}Σ_ye^{α|y-j|}|f(y)|. Since g(z)-g(E^r)=-(z-E^r)(z-H'_n)^{-1}g(E^r) and p(z)-p(E^r)=(z-H'_n)^{-1}(g(z)-g(E^r))-(z-E^r)(z-H'_n)^{-1}p(E^r), the changes are ≤h_nγ_n^{-4}≤0.1η_0. If x∈Λ_{n-1}, |x-j|>R_{n-1}. 𝔴(x)≤e^{α|x-j|} because 𝔴(j)=1.
With the commuting selfadjoint operators R=(E-H'_n)^{-1},R'=(E'-H'_n)^{-1}: |g(E)-g(E')|²=(E-E')²ε²⟨R²𝟙_n,R'²𝟙_n⟩≤(E-E')²|εR²𝟙_n||εR'²𝟙_n|=(E-E')²|p(E)||p(E')|≤η_0²(E-E')².
(b) D_j⊂L_n, and j∉L_n. Extend g^{loc}=g^{loc}(E_0), p^{loc} by 0. Then (E_0-H'_n)g^{loc}=ε𝟙_n-εf_1, (E_0-H'_n)p^{loc}=g^{loc}-εf_2, where f_1(x)=Σ_{y~x}g^{loc}(y), f_2(x)=Σ_{y~x}p^{loc}(y) for x∈L_n∖D_j (and 0 on D_j); both are supported in |x-j|=ℓ_n+1 and Σ|f_i|≤2d·(η_0/2)e^{-2αℓ_n}. Hence g-g^{loc}=ε(E_0-H'_n)^{-1}f_1 and p=p^{loc}+ε(E_0-H'_n)^{-1}f_2+ε(E_0-H'_n)^{-2}f_1. By (2.2) Σ_xe^{α|x-j|}|g-g^{loc}|≤γ_n^{-2}e^{α(ℓ_n+1)}·dη_0e^{-2αℓ_n}≤η_0e^{-αℓ_n/2} (★), |p-p^{loc}|_{ℓ²}≤γ_n^{-3}e^{-2αℓ_n}≤0.1η_0. So the two quantities in (M1'') are ≤0.6η_0 at E_0, and ≤0.7η_0 at E, as in (a). ∎

**5.2 The decoupling rotation.** Let ω_n be an admissible energy, g=g(ω_n), t:=g^tg (|t|≤η_0²), c:=(1+t)^{-1/2}, ς:=c/(1+c), β:=cς, P:=1-βgg^t, 𝐕_n^{(0)}:=ω_n-ε𝟙_n^tg. Then βt=1-c. With respect to L_n⊕{j_n} (identity on J_{n-1}) put
  𝖴=𝖴_n:=( P , ce^{-iθ_n}g ; -ce^{iθ_n}g^t , c ).
(5.1) 𝖴∈𝔊, 𝖴~=𝖴 and  𝖴^⊤∘( k·ω - ( H'_n , εe^{-iθ_n}𝟙_n ; εe^{iθ_n}𝟙_n^t , 𝐕_n^{(0)}-ω_n ) )∘𝖴 = k·ω-(H'_n+B_n^{new})⊕0,
  B_n^{new}:=-ς ε(𝟙_ng^t+g𝟙_n^t) - ς²(ε𝟙_n^tg) gg^t.
*Proof.* Conjugation with the multiplication of the j_n-component by e^{iθ_n} (e^{-iθ_n}∘(k·ω)∘e^{iθ_n}=k·ω-ω_n) turns this into the static identity 𝖴_{st}^t(k·ω-M)𝖴_{st}=k·ω-(H'_n+B_n^{new})⊕ω_n for 𝖴_{st}=(P,cg;-cg^t,c), M=(H'_n,ε𝟙_n;ε𝟙_n^t,𝐕_n^{(0)}). Pg=cg and P²=1-(2β-β²t)gg^t=1-c²gg^t give 𝖴_{st}^t𝖴_{st}=1. (g,1)^t is an eigenvector of M with eigenvalue ω_n (definitions of g and 𝐕_n^{(0)}); so the symmetric matrix 𝖴_{st}^tM𝖴_{st} is block diagonal with second entry ω_n and first block PH'_nP-cε(P𝟙_ng^t+g𝟙_n^tP)+c²𝐕_n^{(0)}gg^t. Insert H'_ng=ω_ng-ε𝟙_n: the coefficient of ω_ngg^t is -2β+β²t+c²=0, that of -ε(𝟙_ng^t+g𝟙_n^t) is c-β=ς, that of -(ε𝟙_n^tg)gg^t is (c-β)²=ς². ∎ (Checked numerically.)
(5.2) For s≤2: ‖𝖴-1‖_s≤1/200, ‖1_{Λ_{n-1}}(𝖴-1)‖_s+‖(𝖴-1)1_{Λ_{n-1}}‖_s≤20e^{-αR_{n-1}}; ‖B_n^{new}‖≤2η_0; and for two real admissible energies E,E': |B_n^{new}(E)-B_n^{new}(E')|_{op}≤2η_0|E-E'|≤(1/16)|E-E'|, |ε𝟙_n^tg(E)-ε𝟙_n^tg(E')|≤η_0²|E-E'|.
*Proof.* The off-diagonal entries of 𝖴-1 are bounded by 1.01e²·Σ𝔴|g|≤7η_0, the others by η_0²; 8η_0≤1/200. If one index is in Λ_{n-1} there is a factor from Σ_{Λ_{n-1}}|g|≤e^{-αR_{n-1}}. |ς|≤0.51, and (3.4) with 𝔴=1 on supp 𝟙_n and 2d|ε|≤1 gives ‖B_n^{new}‖≤2·0.51·η_0+η_0³. For real energies put δ=|E-E'|: |g-g'|_{ℓ²}≤η_0δ, |t-t'|≤2η_0²δ, |ς-ς'|≤η_0²δ, |ε𝟙_n|_{ℓ²}≤1, and ε𝟙_n^t(g(E)-g(E'))=-(E-E')g(E)^tg(E'). So the difference of the B_n^{new} is ≤2(½η_0+η_0³)δ+η_0³δ≤2η_0δ. ∎

**5.3 Starting point.** For ω with ω'∈𝒪_{n-1} and an admissible energy ω_n put (stage n-1 objects are taken at ω')
  𝐕^{(0)}:=(F_{n-1},𝐕_n^{(0)}),  U^{(0)}:=U_{n-1}+ϕ_n, ϕ_n:=a e^{-iθ_n}(g+δ_{j_n}),  W^{(0)}:=(W_{n-1}⊕1)𝖴_n,
  A^{(0)}:=H'_n+B_{n-1}+B_n^{new},  𝒩^{(0)}:=A^{(0)}⊕½T_{n-1}(1+#)⊕0  (on L_n⊕J_{n-1}⊕{j_n}).

**Lemma 6.** For such ω: (a) ê^{(0)}:=𝓕̂_n(Û^{(0)},𝐕^{(0)}) satisfies ‖ê^{(0)}‖≤aq.
(b) W^{(0)⊤}∘(k·ω-𝖧_n(𝐕^{(0)})-𝖲(U^{(0)}))∘W^{(0)}=k·ω-𝒩^{(0)}-ℛ^{(0)} with ℛ^{(0)} symmetric, ‖ℛ^{(0)}‖≤q.
(c) ‖W^{(0)}-1‖≤1/200+Σ_{m<n}q_m^{1/4}+½q^{1/4}≤1/100, ‖Û^{(0)}‖≤‖Û_{n-1}‖+a.

*Proof.* If n=1 all terms coming from U_0, W_0-1, B_0, ê_0, ℛ_0 are absent. Let n≥2. (S(n-1)(iii) gives, for |y|=R_{n-1}, |U_{n-1,y}|_s≤1/𝔴_{n-1}(y)=e^{-α(R_{n-1}-4R_{n-2})}≤e^{-αR_{n-1}/2}, and in the same way the parts of W_{n-1}-1 and of W_{n-1}^⊤-1 with one index y on |y|=R_{n-1} have norm ≤e^{-αR_{n-1}/2}. Recall 𝔴=𝔴_n=1 for |x|≤4R_{n-1}.)
(a) (ω_n-H_{Λ_n})(g+δ_j) — with 𝐕_n^{(0)} as potential at j — vanishes on L_n and at j (definition of g and 𝐕_n^{(0)}), and equals -ε Σ_{x~j_i}g(x) at j_i, i<n. Hence
 ê^{(0)} = ê_{n-1} - ε1_{Λ_n∖Λ_{n-1}}ΔU_{n-1} + [coupling of ϕ_n to J_{n-1}] - λ rot[ U^{p+1}U^{#p} ]_{U_{n-1}}^{U_{n-1}+ϕ_n} .
The norms are: ≤e^{-R_{n-1}}; ≤e^{-αR_{n-1}/2}; ≤e^4a e^{-αR_{n-1}}; and for the last term: at x∈Λ_{n-1} |ϕ_{n,x}|_s≤e²a|g(x)|, so ≤C_p|λ|a e^{-αR_{n-1}}, outside Λ_{n-1} U_{n-1}=0 and 𝔴(x)(|ϕ_{n,x}|_s)^{2p+1}≤C_pa^{2p+1} because 𝔴(x)|(g+δ_j)(x)|≤1; so ≤C_p|λ|a³. Since aq≥e^{-(1/8+1/5)αR_{n-1}}, 1/8+1/5<1/2 and a²≤2qe^{-αR_{n-1}/20}, the sum is ≤aq (★).
(b) Write W̄=W_{n-1}⊕1 and let T_∂ be ε times the hopping between Λ_{n-1} and Λ_n∖Λ_{n-1}; it joins only sites |y|=R_{n-1} and |x|=R_{n-1}+1, none of which is in J_n. 𝖧_n(𝐕^{(0)}) is the sum of 𝖧_{n-1}(F_{n-1}), of H on Λ_n∖Λ_{n-1}∖{j_n}, of T_∂ and of the row and column of j_n. By S(n-1)(ii), (3.3) and W̄=1 outside Λ_{n-1}
 W̄^⊤∘(k·ω-𝖧_n(𝐕^{(0)})-𝖲(U_{n-1}))∘W̄ = k·ω - ( H'_n+B_{n-1} , εe^{-iθ_n}𝟙_n ; εe^{iθ_n}𝟙_n^t , 𝐕_n^{(0)}-ω_n )⊕½T_{n-1}(1+#) - ℛ_{n-1} - ℛ_∂,
 ℛ_∂=(W̄^⊤-1)T_∂+T_∂(W̄-1)   (the double term (W̄^⊤-1)T_∂(W̄-1) vanishes since T_∂ changes the side). With (5.1) we get (b) with
 ℛ^{(0)}=𝖴^⊤(ℛ_{n-1}+ℛ_∂)𝖴+[(𝖴^⊤-1)B_{n-1}𝖴+B_{n-1}(𝖴-1)]+W^{(0)⊤}(𝖲(U^{(0)})-𝖲(U_{n-1}))W^{(0)}.
Norms: ≤2e^{-R_{n-1}}+4e^{-αR_{n-1}/2}; B_{n-1} lives on Λ_{n-1}, so ≤100n e^{-αR_{n-1}} by (5.2); and ≤C_p|λ|(a e^{-αR_{n-1}}+a^{2p}), as in (a), since 𝖲 has degree 2p. a²≤2qe^{-αR_{n-1}/20} gives ‖ℛ^{(0)}‖≤q (★). Symmetry: (3.3).
(c) W^{(0)}-1=(W̄-1)+(𝖴-1)+(W̄-1)(𝖴-1), W̄-1 is supported in Λ_{n-1}×Λ_{n-1}. In rows and columns with index in Λ_{n-1} we have the bound ‖W_{n-1}-1‖+40e^{-αR_{n-1}}, in the others 1/200+e^{-αR_{n-1}} by (5.2). ∎

(End of message 4. Message 5: Sections 5.4, 5.5.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 5 of 8 (BLIND.md, Sections 5.4 and 5.5)

**5.4 The parameter set Π_n and the inverses.** For real ω with ω'∈N*_{n-1} and ω_n admissible let σ'=spec H'_n, σ=spec A^{(0)}(ω) (A^{(0)} is real symmetric). For γ>0 let (M)_n(ω;γ) be the conditions: dist(ω_n,σ')≥γ and for all k∈Z^n, 0<|k|≤K_n:
 (M0) |k·ω|≥γ;   (M1) if ⟨k⟩=1: dist(k·ω,σ∪σ')≥γ;
 (M2) if ⟨k⟩=0: |k·ω+E-E'|≥γ for all E∈σ, E'∈σ∪σ';   (M3) if ⟨k⟩=2: |k·ω-E-E'|≥γ for all E∈σ, E'∈σ∪σ'.
*Definition:* Π_n:= set of all ω∈(h_n/4)Z^n∩[-E_*-1,E_*+1]^n with ω'∈N̄_{n-1}, (M1'') for E=ω_n, and (M)_n(ω;γ_n).
If ω∈N̄_n then ω|_m has distance ≤h_m/4+h_{m+1}/4+…+h_n/4≤h_m/2 from Π_m: N̄_n⊂N*_n. If ω∈𝒪_n, then ω'∈𝒪_{n-1} (distance <h_n+h_{n-1}/4) and ω_n is admissible, so 5.1–5.3 apply on 𝒪_n. All objects in 5.1–5.3 depend only on V_{L_n}, and so does Π_n.

Let 𝔻Y=𝔻_ωY:=∂Y-𝒩^{(0)}Y+Y~𝒩^{(0)}.

**Lemma 7.** Let ω∈𝒪_n, 0≤s≤2. (a) For every admissible Z with modes in 0<|k|≤K_n there is a unique admissible Y with such modes and 𝔻Y=Z; ‖Y‖_s≤Γ_n‖Z‖_s; and 𝔻(-Y~^⊤)=(𝔻Y)^⊤.
(b) For every admissible vector r with modes |k|≤K_n there are a unique admissible y with such modes and y^w(0)=0 and a unique ν'∈C^n with (k·ω-𝒩^{(0)})y-P_0ν'=r, where P_0ν'=(0,ν'); ‖y‖_s≤Γ_n‖r‖_s, |ν'|≤‖r‖_s.

*Proof.* The last claim of (a) follows from (3.2) and 𝒩^{(0)⊤}=𝒩^{(0)}: (𝔻Y)^⊤=-∂(Y~^⊤)-Y^⊤𝒩^{(0)}+𝒩^{(0)}Y~^⊤=𝔻(-Y~^⊤).
*Step 1: ω∈Π_n (real).* Let A=A^{(0)}, G_A(E)=(E-A)^{-1}, 𝖡=B_{n-1}+B_n^{new}, ‖𝖡‖≤2n. Let E be real with dist(E,σ∪σ')≥γ_n. From G_A=(E-H'_n)^{-1}(1+𝖡G_A), (2.2), 𝔴(x)≤𝔴(u)e^{α|x-u|}, 𝔴≥1 and |G_A(v,y)|≤1/γ_n:
 𝔴(x)|G_A(E)(x,y)|𝔴(y)^{-1} ≤ R_n^{C_2}γ_n^{-1}(1 + Σ_ue^{-3α|x-u|}·Σ_v𝔴(u)|𝖡(u,v)|·γ_n^{-1}) ≤ CnR_n^{C_2}γ_n^{-2}=:g_* .
(No localization of the eigenfunctions of A is used or claimed.) Let ψ_b be a real orthonormal eigenbasis of A, eigenvalues E_b. In the blocks 𝔻Y=Z reads, for each k:
 LL^1: (k·ω-A)Y^1+Y^1A=Z^1 ⇒ Y^1(k)ψ_b=G_A(k·ω+E_b)Z^1(k)ψ_b and ψ_b^tY^1(k)=-ψ_b^tZ^1(k)G_A(E_b-k·ω);
 LL^2: (k·ω-A)Y^2-Y^2A=Z^2 ⇒ Y^2(k)ψ_b=G_A(k·ω-E_b)Z^2(k)ψ_b and ψ_b^tY^2(k)=ψ_b^tZ^2(k)G_A(k·ω-E_b);
 LJ: (k·ω-A)Y^σ+½(Y^1-Y^2)𝖳=Z^σ, 𝖳:=T_{n-1}⊕0 ⇒ Y^1-Y^2=G_A(k·ω)(Z^1-Z^2)=:X, Y^σ=G_A(k·ω)(Z^σ-½X𝖳);
 JL: transposition of LJ, by the last claim of (a);
 JJ: 𝔻Y=∂(Y-𝔞Y+𝔟Y), 𝔞Y:=∂^{-1}(½𝖳(1+#)Y), 𝔟Y:=∂^{-1}(½(Y^1-Y^2)𝖳(1+#))   (∂^{-1}=division of both symbols by k·ω).
The energies which occur are, by (M1)–(M3), at distance ≥γ_n from σ∪σ'. In LL^1, LL^2 use the first formula for the weight 𝔴(x), the second for 𝔴(x'), expand in the ψ_b, |ψ_b(x)|≤1, and sum over k with e^{s|k|}: every entry of Y satisfies 𝔴*(x,x')|Y^σ(x,x')|_s≤2N_n³g_*‖Z‖_s, hence ‖Y_{LL}‖_s≤4N_n⁴g_*‖Z‖_s. Similarly ‖Y_{LJ}‖_s≤CN_n³g_*²‖Z‖_s (‖𝖳‖≤1). In JJ: 𝔞²=0: the operator u=(1+#)Y satisfies #∘u=u, and #∘∂^{-1}u=-∂^{-1}(#∘u), so (1+#)∘∂^{-1}u=0 (the constant matrix 𝖳 commutes with # and ∂^{-1}); 𝔟²=0, since both symbols of 𝔟Y are equal; 𝔞𝔟Y=𝔟𝔞Y, both have the two equal symbols ¼(k·ω)^{-2}𝖳(Y^1-Y^2-Y^{1#}+Y^{2#})𝖳. So (𝔞-𝔟)³=0 and 𝔻^{-1}=(1+(𝔞-𝔟)+(𝔞-𝔟)²)∂^{-1}; by (M0) ‖𝔞‖,‖𝔟‖≤γ_n^{-1}, so its norm is ≤7γ_n^{-3}. Since N_n⁴·CnR_n^{C_2}, CN_n³(nR_n^{C_2})²≤γ_n^{-1/2}·(1/10) by (1.1), in total ‖Y‖_s≤½Γ_n‖Z‖_s (Γ_n=γ_n^{-6}).
(b) y^z(k)=G_A(k·ω)r^z(k) (⟨k⟩=1). For k≠0 put e(k)=(r^w(k)-r^w(-k))/(k·ω); then y^w(k)=(r^w(k)+½𝖳e(k))/(k·ω) is the unique solution of (k·ω)y^w(k)-½𝖳(y^w(k)+y^w(-k))=r^w(k) (and e(k)=y^w(k)+y^w(-k)). For k=0: ν'=-r^w(0). Norm ≤½Γ_n‖r‖_s as before.
*Step 2: ω∈𝒪_n.* Let ω^r∈Π_n, |ω-ω^r|<h_n. By Lemma 4 on 𝒪_{n-1} (ω^r|_{n-1}∈N̄_{n-1}) and Lemma 5(a), ‖𝒩^{(0)}_ω-𝒩^{(0)}_{ω^r}‖≤C(nh_n/h_{n-1}+h_nγ_n^{-4}), so on modes |k|≤K_n ‖𝔻_ω-𝔻_{ω^r}‖≤K_nh_n+2C(nh_n/h_{n-1}+h_nγ_n^{-4})≤γ_n^{9}≤1/(4Γ_n), as h_n/h_{n-1}≤γ_n^{10}. A Neumann series proves (a), and in the same way (b); ν'=-r^w(0) for all ω. Inverses of holomorphic operators are holomorphic. ∎

**5.5 The torus with n modes.** Let ω∈𝒪_n, W=W^{(0)}. We look for U_n, F_n in the form Û_n=Û^{(0)}+v̂, v̂=Wy, F_n=𝐕^{(0)}+ν, and put ν'_i:=a_iν_i. By 3.5, Lemma 6(b),
  (5.3) W^⊤𝓕̂_n(Û^{(0)}+Wy,𝐕^{(0)}+ν)=(k·ω-𝒩^{(0)})y-P_0ν'-ℰ(y,ν'),
  ℰ(y,ν'):=-W^⊤ê^{(0)}+ℛ^{(0)}y+[W^⊤(νÛ^{(0)}_J)-P_0ν']+W^⊤(ν(Wy)_J)+W^⊤𝒩l(Wy).
We solve (k·ω-𝒩^{(0)})y-P_0ν'=𝖯_Kℰ(y,ν'), y=𝖯_Ky, y^w(0)=0, i.e. (y,ν')=Φ(y,ν'), Φ:=(solution operator of Lemma 7(b))∘𝖯_K∘ℰ.

**Lemma 8.** In {‖y‖≤4Γaq, |ν'|≤4aq} the map Φ has a unique fixed point; it is holomorphic in ω∈𝒪_n and real for real ω. With it
 (a) |ν_i|≤4q, ‖v̂‖≤4.1Γaq≤aq^{1/2}/100; Û_{n,j_i}=a_i(1+ĥ_i^{(n)}), ‖Û_n‖_{s_{n-1};n}≤Σ_{m≤n}2a_m, |ĥ_i^{(n)}|_{s_{n-1}}≤Σ_{m=i}^nq_m^{1/2};
 (b) ‖ê_n‖_{s'_n}≤e^{-4R_n}, where e_n=𝓕_n(U_n,F_n).
*Proof.* Use the norm N(y,ν')=max(Γ^{-1}‖y‖,|ν'|); then N(Φ(y,ν'))≤‖ℰ(y,ν')‖. On the set in question the five terms of ℰ are bounded by
 1.02aq;  q·4Γaq;  |ν'|/50≤0.08aq;  1.1·max_i(|ν'_i|/a_i)·4Γaq≤20Γq·aq;  C_p|λ|(Γaq)².
(Third term: Û^{(0)}_{j_i}=a_i(1+ĥ_i^{(n-1)}) for i<n and =a_n for i=n, so νÛ^{(0)}_J=P_0ν'+(ν'_iĥ_i)_i, and ‖W^⊤-1‖≤1/100, |ĥ_i|≤1/200. Fourth: a_i≥a_n.) By (★) the sum is ≤2aq<4aq. The differences are estimated in the same way: N(Φ(1)-Φ(2))≤(qΓ+1/50+CqΓ+C_p|λ|Γ²aq)N(1-2)≤½N(1-2). So there is a unique fixed point; it is the limit of the iterates of 0, hence holomorphic in ω, and real for real ω. |ν_i|=|ν'_i|/a_i≤4q·a_n/a_i≤4q. v̂_{j_i}/a_i is the increment ĥ_i^{(n)}-ĥ_i^{(n-1)} (with ĥ_n^{(n-1)}:=0), and a_n≤a_i. ‖Û_n‖≤‖Û_{n-1}‖+a+‖v̂‖≤Σ_{m≤n}2a_m.
By (5.3) W^⊤ê_n=-(1-𝖯_K)ℰ(y,ν'), (W^⊤)^{-1}=W~, and (3.5) gives (b). ∎

So F_n(ω)=(F_{n-1}(ω'),ω_n-ε𝟙_n^tg_n(ω_n))+ν^{(n)}(ω), |ν^{(n)}|≤4q_n on 𝒪_n.

(End of message 5. Message 6: Sections 5.6–5.8.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 6 of 8 (BLIND.md, Sections 5.6–5.8)

**5.6 Reducibility.** 𝖧_n(F_n)=𝖧_n(𝐕^{(0)})+diag(ν)_J. Hence by Lemma 6(b)
  W^{(0)⊤}∘(k·ω-𝖧_n(F_n)-𝖲(U_n))∘W^{(0)}=k·ω-𝒩^{(0)}-ℛ, ℛ:=ℛ^{(0)}+W^{(0)⊤}[diag(ν)_J+𝖲(U_n)-𝖲(U^{(0)})]W^{(0)},
ℛ=ℛ^⊤, ‖ℛ‖≤q+1.03(4q+C_p|λ|Γaq)≤6q. For Y∈𝔤 consider φ(t)=e^{-tY~}(k·ω-𝒩^{(0)}-ℛ)e^{tY}. By (3.2) φ'(t)=e^{-tY~}[∂Y-𝒩^{(0)}Y+Y~𝒩^{(0)}-ℛY+Y~ℛ]e^{tY}; so with Z=𝔻Y
  (5.4) e^{Y^⊤}∘(k·ω-𝒩^{(0)}-ℛ)∘e^Y=φ(1)=k·ω-𝒩^{(0)}-ℛ-𝒬(Z)+Z,
  𝒬(Z):=-∫_0^1(e^{-tY~}Ze^{tY}-Z)dt+∫_0^1e^{-tY~}(ℛY-Y~ℛ)e^{tY}dt, Y=𝔻^{-1}Z.

**Lemma 9.** The equation Z=𝖯^*_K(ℛ+𝒬(Z)) has a unique solution with ‖Z‖≤12q; it is holomorphic in ω∈𝒪_n, real for real ω; Y=𝔻^{-1}Z∈𝔤, ‖Y‖≤12Γq, and ‖ℛ+𝒬(Z)‖≤7q.
*Proof.* ‖Y‖≤Γ‖Z‖≤12Γq≤1/100 (★), so ‖𝒬(Z)‖≤3‖Y‖(‖Z‖+‖ℛ‖)≤3·12Γq·18q≤q, and similarly ‖𝒬(Z)-𝒬(Z̃)‖≤CΓq‖Z-Z̃‖≤½‖Z-Z̃‖: contraction. Put Y_*:=-Y~^⊤, so Y_*~=-Y^⊤. By Lemma 7(a) 𝔻Y_*=Z^⊤, and by (3.1), ℛ^⊤=ℛ: (e^{-tY~}Ze^{tY})^⊤=e^{-tY_*~}Z^⊤e^{tY_*}, (ℛY-Y~ℛ)^⊤=ℛY_*-Y_*~ℛ; so 𝒬(Z)^⊤=𝒬(Z^⊤) and Z^⊤ is a solution too. By uniqueness Z^⊤=Z, Y_*=Y, i.e. Y^⊤=-Y~. ∎

Put W_n:=W^{(0)}e^Y∈𝔊. The mode k=0 of an admissible operator lives in LL^1,JJ^1,JJ^2 only. So with ΔB_n:=[ℛ+𝒬(Z)]^1_{LL}(k=0), B_n:=B_{n-1}+B_n^{new}+ΔB_n, A_n=H'_n+B_n, M^σ:=½T_{n-1}⊕0+[ℛ+𝒬(Z)]^σ_{JJ}(k=0), (5.4) becomes
  (5.5) W_n^⊤∘(k·ω-𝖧_n(F_n)-𝖲(U_n))∘W_n=k·ω-A_n⊕(M^1+M^2#)-ℛ^{tail}, ℛ^{tail}=(1-𝖯_K)(ℛ+𝒬(Z)), ‖ℛ^{tail}‖_{s'_n}≤7q e^{-4R_n}.
B_n, M^1, M^2 are symmetric, ‖ΔB_n‖≤7q, ‖B_n‖≤2(n-1)+1+7q≤2n, ‖W_n-1‖≤‖W^{(0)}-1‖+1.02·(e^{‖Y‖}-1)≤1/200+Σ_{m≤n}q_m^{1/4} (since 13Γq≤½q^{1/4}).

**5.7 The tangential block: M^1-M^2 is negligible.** Put M^±:=M^1±M^2; ‖M^-‖≤14q, ‖M^+‖≤‖T_{n-1}‖+14q≤14Σ_{m≤n}q_m.

**Lemma 10.** ‖M^-‖≤e^{-3R_n} on 𝒪_n.
*Proof.* Apply ∂_i=∂_{θ_i} to 𝓕_n(U_n,F_n)=e_n. Since ∂_i(U^#)=-(∂_iU)^#, the rotated function û^i of ∂_iU_n satisfies (the sign of the 𝖲²-term changes!) (k·ω-𝖧_n(F_n)-𝖲(U_n)~)û^i=rot(∂_ie_n). By (3.3), (5.5) says W_n^⊤∂W_n-W_n^⊤𝖪W_n=-𝖪' with 𝖪=𝖧_n(F_n)+𝖲(U_n), 𝖪'=A_n⊕(M^1+M^2#)+ℛ^{tail}. Apply ~ to this identity (3.1) and use (3.3) for W_n~∈𝔊: W_n~^⊤∘(k·ω-𝖧_n(F_n)-𝖲(U_n)~)∘W_n~=k·ω-A_n⊕(M^1-M^2#)-(ℛ^{tail})~. Hence η^i:=(W_n~)^{-1}û^i=W_n^⊤û^i satisfies
  (5.6) (k·ω-A_n⊕(M^1-M^2#))η^i=ζ^i:=W_n~^⊤rot(∂_ie_n)+(ℛ^{tail})~η^i .
By (3.5) and rot(∂_ie)_{j_l}=∂_iê_{j_l}-iδ_{il}ê_{j_l} (same for U): ‖û^i‖_{s_n}, ‖η^i‖_{s_n}≤2^{n+2}, and ‖ζ^i‖_{s_n}≤2^{n+3}e^{-4R_n}(1+q)≤e^{-3.5R_n}.
*(1) The w-part at k=0* reads  -M^-η^{i,w}(0)=ζ^{i,w}(0), so |M^-η^{i,w}(0)|≤e^{-3.5R_n} for i=1..n.
*(2) All other parts of η^i are small:* η^i=P_0η^{i,w}(0)+η̃^i, max_x|η̃^i_x|_0≤e^{-3R_n}. Modes |k|>K_n: ≤2^{n+2}e^{-K_n}. For |k|≤K_n: on 𝒪_n |k·ω|≥γ_n/2 (k≠0) and dist(k·ω,spec A_n)≥γ_n/2 in the sense |(k·ω-A_n)^{-1}|_{op}≤2/γ_n (⟨k⟩=1), because this holds with γ_n for A^{(0)} at a point ω^r∈Π_n and K_nh_n+‖A_n(ω)-A^{(0)}(ω^r)‖≤γ_n^9+7q≪γ_n. So Σ_k|η^{i,z}_x(k)|≤(2/γ_n)Σ_kΣ_y|ζ^i_y(k)|≤2N_nγ_n^{-1}e^{-3.5R_n}. For the w-part and k≠0 let e(k),o(k)=η^{i,w}(k)±η^{i,w}(-k), ζ_±=ζ^{i,w}(k)±ζ^{i,w}(-k); then (k·ω)o-M^-e=ζ_+, (k·ω)e-M^+o=ζ_-, hence ((k·ω)²-M^+M^-)e=(k·ω)ζ_-+M^+ζ_+ with ‖M^+M^-‖≤28q≤|k·ω|²/2, so |e|+|o|≤Cγ_n^{-3}(|ζ_+|+|ζ_-|). All this is ≤e^{-3R_n} after summation.
*(3) Lower bound.* For c∈C^n let û^c=Σc_iû^i, η^c=Σc_iη^i. The mode k=0 of û^c at j_l is -ic_lÛ_{n,j_l}(0)=-ic_la_l(1+ĥ_l^{(n)}(0)), so max_l|û^c_{j_l}(0)|≥0.99a_n|c|. On the other hand û^c=W_n~η^c, so max_l|û^c_{j_l}(0)|≤1.01(|η^{c,w}(0)|+n|c|e^{-3R_n}). Therefore the n×n matrix 𝖤 with columns η^{i,w}(0) satisfies |𝖤c|≥(a_n/2)|c|, |𝖤^{-1}|≤2/a_n (sup norms). By (1) every row of M^-=(M^-𝖤)𝖤^{-1} has ℓ¹-norm ≤n·e^{-3.5R_n}·2/a_n≤e^{-3R_n}; M^- is symmetric. ∎

Put T_n:=M^+. M^1+M^2#=½M^+(1+#)+½M^-(1-#); so (5.5) is S(n)(ii) with ℛ_n:=ℛ^{tail}+½M^-(1-#), ‖ℛ_n‖_{s_n}≤e^{-R_n}, ‖T_n‖≤14Σ_{m≤n}q_m≤1.

**5.8 End of the step.** (i): Lemma 8(b). (iii): 5.5, 5.6. (v): 5.3, Lemma 8, 5.6. (iv): N̄_n⊂N*_n was shown in 5.4. By (v), for i≤n
  F_{n,i}(ω)-ω_i=-ε𝟙_i^tg_i(ω_i)+Σ_{m=i}^nν_i^{(m)}(ω|_m),   B_n(ω)=Σ_{m=1}^n(B_m^{new}(ω_m)+ΔB_m(ω|_m)).
On N*_n the energies ω_i are admissible at stage i, and the functions of ω_i alone have Lipschitz constants η_0² and 1/16 by (5.2) — these are the bounds that hold at arbitrary distance — and by Lemma 4 ν^{(m)} and ΔB_m have Lipschitz constants ≤8·7q_m/h_m≤q_m^{1/2}. The sums are ≤η_0²+Σq_m^{1/2}≤1/4 and ≤1/16+Σq_m^{1/2}≤1/8. All objects depend only on V_{L_n} and τ_1..τ_n. **S(n) is proved.** ∎

(End of message 6. Message 7: Sections 6–8.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 7 of 8 (BLIND.md, Sections 6, 7, 8)

## 6. Choice of the parameter ω for a given potential; probability

**6.1 The good set.** For given R_0,τ let Ω(R_0,τ) be the set of V such that
 (Ω1) for every n≥1 there is a good candidate in 𝒞_n (Lemma 3 with ℓ=ℓ_n); then j_n=j_n(V):= the first one in the list, J_n=(j_1..j_n);
 (Ω2) 𝖫_n(J_n) holds for every n≥1;  (Ω3) V∉𝓔_n(J_n) for every n≥1.
Here for a *deterministic* selection J_n, 𝓔_n(J_n) is the set of all V satisfying 𝖫_m(J_m), m≤n, for which there is a point (ω',E)∈N̄_{n-1}×𝒢_{j_n} with F_{n-1}(ω')=V_{J_{n-1}}, v_{j_n}(E)=V_{j_n}, such that (M)_n((ω',E);2γ_n) is violated. (If dist(E,spec H'_n)<2γ_n it is violated by definition. Otherwise E is an admissible energy by Lemma 5(b) (with E_0=E), and A^{(0)}(ω',E) is defined.)

**Lemma 11.** ℙ(𝓔_n(J_n))≤R_n^{-4} for every selection, and ℙ(Ω(R_0,τ)^c)≤CR_0^{-2}, uniformly in τ∈[1,2]^N.
*Proof.* Fix V_{L_n} such that 𝖫_m(J_m), m≤n, hold. Then Π_{n-1}, F_{n-1}, B_{n-1}, H'_n, 𝒢_{j_n}, v_{j_n}, B_n^{new} and hence A^{(0)} are fixed: *none of them depends on V_{J_n}* (L_{n-1}, L_n, D_{j_n} do not meet J_n). The section of 𝓔_n(J_n) in the variable V_{J_n}∈R^n is Ψ(𝓑_n) with Ψ(ω',E)=(F_{n-1}(ω'),v_{j_n}(E)) and 𝓑_n={(ω',E)∈N̄_{n-1}×𝒢_{j_n}: (M)_n((ω',E);2γ_n) violated}. By S(n-1)(iv) and Lemma 3(a), Ψ has Lipschitz constant ≤5/4 in the sup norm, so |Ψ(𝓑_n)|≤(5/4)^n|𝓑_n| (cover by cubes). V_{J_n} is independent of V_{L_n} and has a density ≤D_0^n; so ℙ(𝓔_n(J_n)|V_{L_n})≤(5D_0/4)^n|𝓑_n|.
*Measure of 𝓑_n.* dist(E,spec H'_n)<2γ_n: measure ≤4N_nγ_n(2E_*+3)^{n-1}. On the rest let E_1≤E_2≤… be the ordered eigenvalues of A^{(0)}(ω',E). Consider one of the inequalities in (M0)–(M3), i.e. a vector k≠0 and at most two eigenvalues, choose l with k_l≠0, and fix all coordinates but ω_l (ω_n:=E). By Weyl's inequality and S(n-1)(iv) (l<n; N̄_{n-1}⊂N*_{n-1}), (5.2) (l=n; all energies E in question are admissible), every E_a is Lipschitz in ω_l with constant ≤1/8 on the whole admissible subset of the line. The function f=k·ω±E_a±E_b (or with eigenvalues of H'_n, which are constant) satisfies |f(t)-f(t')|≥¾|t-t'|; so {|f|<2γ_n} has diameter, hence measure, ≤6γ_n. There are ≤8N_n²(2K_n+1)^n inequalities. Together
 (5D_0/4)^n|𝓑_n| ≤ C^n·50·N_n²(3R_n²)^nγ_n ≤ R_n^{4d+2n+2}·R_n^{-C_3(n+1)} ≤ R_n^{-4}   (C^n≤R_0^{2^n}/200=R_n/200 for large R_0).
There are at most R_n selections J_n. So by (2.1), (2.3): ℙ(Ω^c)≤Σ_{n≥1}[R_n^{-1}+R_n(CR_n^{-4}+R_n^{-4})]≤CR_1^{-1}=CR_0^{-2}. ∎

**Lemma 12.** Let V∈Ω(R_0,τ), J=J(V). There are ω^{(n)}∈R^n, n≥0, with
 dist(ω^{(n)},Π_n)≤h_n/6, F_n(ω^{(n)})=V_{J_n}, |ω^{(n)}|_{n-1}-ω^{(n-1)}|≤2κ_n.
Consequently ω:=lim ω^{(n)}∈R^N exists (coordinatewise), |ω|_n-ω^{(n)}|≤3κ_{n+1}, ω|_n∈N̄_n, |F_n(ω|_n)-V_{J_n}|≤4κ_{n+1} for all n, and k·ω≠0 for all finitely supported k∈Z^N∖{0}.
*Proof.* n=0 is trivial. Let ω^{(n-1)} be given. On N*_{n-1} |F_{n-1}-id|≤|ε|η_0+4Σq_m≤½, so |ω^{(n-1)}_l|≤V_*+½. j_n is good: V_{j_n}=v_{j_n}(E_n), E_n∈𝒢_{j_n}. Let ω^0:=(ω^{(n-1)},E_n). As V∉𝓔_n(J_n), (M)_n(ω^0;2γ_n) holds.
Choose ω^r∈(h_n/4)Z^n with |ω^r-ω^0|≤h_n/8. *Then ω^r∈Π_n:* the distance of ω^r|_{n-1} from Π_{n-1} is ≤h_{n-1}/6+h_n/8≤h_{n-1}/4; |ω^r_l|≤E_*+1; (M1'') and dist(ω^r_n,spec H'_n)≥γ_n hold by Lemma 5(b); between ω^0 and ω^r k·ω changes by ≤K_nh_n and each ordered eigenvalue of A^{(0)} by ≤nh_n (change the coordinates one after the other: the first n-1 coordinates of every intermediate point are in N̄_{n-1}, by the distance just computed, and its last coordinate is E_n or ω^r_n, both admissible; so S(n-1)(iv), (5.2) and Weyl's inequality apply). As 2(K_n+2n)h_n≤γ_n, (M)_n(ω^r;γ_n) holds.
Let b be the closed ball (real) of radius 2κ_n about ω^0. Its points have distance ≤h_n/8+2κ_n≤h_n/6 from ω^r, so b⊂N̄_n. By 5.5 (F_n=(F_{n-1},ω_n-ε𝟙^tg_n)+ν^{(n)}), v_{j_n}(E_n)=E_n-ε𝟙^tg^{loc}(E_n)=V_{j_n} and Lemma 5(b): |F_n(ω^0)-V_{J_n}|≤4q_n+e^{-αℓ_n/2}≤κ_n/2. The map G(ω)=ω-(F_n(ω)-V_{J_n}) has Lipschitz constant ≤¼ on b and |G(ω)-ω^0|≤¼·2κ_n+½κ_n, so it has a fixed point ω^{(n)}∈b. This proves the first part.
Σ_{m>n}2κ_m≤3κ_{n+1}≤h_n/12 gives the next three claims (F_n has Lipschitz constant ≤5/4 on N̄_n). Given k≠0 choose n with supp k⊂{1..n}, |k|≤K_n and ω^r∈Π_n with |ω|_n-ω^r|≤h_n/4. By (M0) |k·ω|≥γ_n-K_nh_n>0. ∎

**6.2 Measurability.** For fixed J everything in Sections 4, 5 is explicit: for a fixed grid point ω, "ω∈Π_n" is a finite set of inequalities between Borel functions of (V_{L_n},τ_1..τ_n); Π_n takes only finitely many values; on each piece where Π_n is constant the stage-n objects are, for fixed ω, Borel in (V_{L_n},τ) (limits of explicit iterations started at 0) and continuous in ω, hence jointly Borel. The event "c is good" is the image of the Borel set {(V_{D_c},E): E∈𝒢_c} under the injective Borel map (V_{D_c},E)↦(V_{D_c},v_c(E)), and 𝓔_n(J_n), as a subset of the (V,τ)-space, is (up to the other coordinates) the image of the Borel set {(V_{L_n},τ,ω',E): (ω',E)∈𝓑_n} under the injective Borel map (V_{L_n},τ,ω',E)↦(V_{L_n},τ,Ψ(ω',E)) (injective, because v_c-id and F_{n-1}-id have Lipschitz constants <1; the set {…} is taken inside ∩_{m≤n}𝖫_m(J_m) and is Borel, since N̄_{n-1} is constant on finitely many Borel pieces and ordered eigenvalues are continuous functions of the matrix). By the Lusin–Souslin theorem both are Borel. So {(V,τ): V∈Ω(R_0,τ)} is a Borel set.

## 7. Proof of (a), (b), (c)

Let V∈Ω(R_0,τ), J=J(V), ω as in Lemma 12. All stage-n objects are taken at ω|_n∈N̄_n (real, so all Fourier coefficients are real). Let v_n be the un-rotated v̂ of Lemma 8 at stage n. Then U_n=Σ_{m≤n}(ϕ_m+v_m), and for θ∈T^N
  U(θ):=Σ_{n≥1}(ϕ_n(θ_n)+v_n(θ_1..θ_n)),   |ϕ_n|_{ℓ²}≤2a_n, |v_n|_{ℓ²}≤N_n^{1/2}a_nq_n^{1/2}≤a_n (★).
The series converges absolutely and uniformly, so U:T^N→ℓ² is continuous and
  (7.1) sup_θ|U(θ)|_{ℓ²}≤3Σ_na_n≤Ce^{-αR_0/8}.

**7.1 Equation.** By 3.2, u_n(t):=U_n(θ+tω) satisfies i u_n'=(εΔ+V)u_n+λ|u_n|^{2p}u_n+r_n(t) on Z^d with r_n=e_n+Σ_{i≤n}(F_{n,i}(ω|_n)-V_{j_i})U_{n,j_i}δ_{j_i}-ε1_{Λ_n^c}ΔU_n, all at θ+tω. Uniformly in t |r_n|_{ℓ²}≤N_n^{1/2}e^{-R_n}+4n^{1/2}κ_{n+1}+CN_n^{1/2}e^{-αR_n/2}→0: S(n)(i), Lemma 12, and |U_{n,y}|≤1/𝔴_n(y)≤e^{-αR_n/2} for |y|=R_n. Also u_n(t)→u(t)=U(θ+tω) in ℓ² uniformly in t, and u↦|u|^{2p}u is locally Lipschitz in ℓ². Passing to the limit in the integrated equation: u(t)=u(0)-i∫_0^t((εΔ+V)u+λ|u|^{2p}u)ds. The integrand is continuous in ℓ², so u∈C^1(R;ℓ²) solves (1).

**7.2 The components at the excited sites.** U(θ)_{j_i}=a_ie^{-iθ_i}(1+ĥ_i(θ)), ĥ_i=lim ĥ_i^{(n)}, and by Lemma 8 (norms with s≥1)
  (7.2) Σ_k|ĥ_i(k)|e^{|k|}≤Σ_{m≥i}q_m^{1/2}≤1/200.
*Almost periodicity.* u is a uniform limit of the quasi-periodic ℓ²-valued functions u_n, so it is Bohr almost periodic. As k·ω≠0 for k≠0, mean values can be taken termwise: lim_T(1/T)∫_0^Tu_{j_i}(t)e^{iω_it}dt=a_ie^{-iθ_i}(1+ĥ_i(0))≠0. So all ω_i, which are rationally independent, belong to the spectrum of u; u is not quasi-periodic.
*Closure of the orbit.* By Kronecker's theorem {(tω_1..tω_n)} is dense in T^n for every n, so {θ+tω} is dense in T^N; T^N is compact and U continuous, so the closure of {u(t)} is U(T^N).
*Injectivity.* Let U(θ)=U(θ̃), δ:=sup_l dist(θ_l,θ̃_l)≤π. From e^{-iθ_i}(1+ĥ_i(θ))=e^{-iθ̃_i}(1+ĥ_i(θ̃)): (1-1/200)|e^{-iθ_i}-e^{-iθ̃_i}|≤|ĥ_i(θ)-ĥ_i(θ̃)|≤δΣ_k|k||ĥ_i(k)|≤δ/200. As |e^{-iθ_i}-e^{-iθ̃_i}|≥(2/π)dist(θ_i,θ̃_i), dist(θ_i,θ̃_i)≤δ/100 for every i, hence δ≤δ/100, δ=0. **(a) is proved.**

**7.3 (b).** ρ_i^{1/2}=a_i, c_i=1, h_i=e^{-iθ_i}ĥ_i, |h_i|≤1/200. Letting n→∞ in F_{n,i}(ω|_n)=ω_i-ε𝟙_i^tg_i(ω_i)+Σ_{m=i}^nν_i^{(m)} we get |ω_i-V_{j_i}|≤|ε|·0.9η_0+4Σ_mq_m≤|ε| for R_0≥R_*(…,ε). If R_{n-1}<|x|≤R_n, n≥1, only the terms m≥n of the series contribute, so |U(θ)_x|≤Σ_{m≥n}2a_m≤3a_n≤5e^{-αR_{n-1}/8}≤5e^{-α|x|^{1/2}/8}, uniformly in θ. This gives all moments (the finitely many x with |x|≤R_0 contribute a finite amount, since |U(θ)_x|≤Σ_m2a_m). **(b) is proved.**

**7.4 (c) and the set of V.** By (7.1) sup_θ‖U(θ)‖ is as small as we like if V∈Ω(R_0,τ) for a large R_0. By Lemma 11 (say τ_n=1) ℙ(V∈Ω(R_0,1) for infinitely many integers R_0)=1. For each such V, (a), (b) hold and (c) holds. **(a)–(c) are proved, for every p≥1.**

## 8. Proof of (d)

ε_0, R_* and the bound in Lemma 11 do not depend on τ∈[1,2]^N; the sites j_i(V)=j_i(V;R_0) (first good candidates) and ρ_i^0:=e^{-αR_{i-1}/4} do not depend on τ either, and ρ_i=τ_iρ_i^0. Let μ be the product Lebesgue measure on [1,2]^N and b_{R_0}(V):=μ{τ: V∉Ω(R_0,τ)}.
By Fubini (6.2) and Lemma 11 𝔼b_{R_0}=∫ℙ(V∉Ω(R_0,τ))dμ(τ)≤CR_0^{-2}. Hence for every κ>0 ℙ(b_{R_0}>κ)≤CR_0^{-2}/κ→0 (R_0→∞), so ℙ(b_{R_0}>κ for all R_0≥R_*)=0. Take κ=1/m, m=1,2,…: for a.e. V and every m there is R_0=R_0(V,m) such that T_V:={τ: V∈Ω(R_0,τ)} has measure ≥1-1/m. For τ∈T_V Section 7 gives (a), (b) with the sites j_i(V;R_0) and ρ_i=τ_iρ_i^0 (ω and U depend on τ). **(d) is proved.** ∎

(End of message 7. Message 8: Sections 9, 10, work log, closing remarks.)

BLIND PROOF OF THEOREM A — FINAL REPORT, message 8 of 8 (BLIND.md, Sections 9, 10, work log; closing remarks)

## 9. Rereading as a hostile referee

**9.1 What depends on which part of V?**
 𝖫_m(J_m), H'_m, g_m, p_m, B_m^{new}, 𝖴_m, conditions (M1'),(M1''): V on L_m=Λ_m∖J_m.  | 𝒢_c, v_c (c∈𝒞_m): V on D_c={0<|x-c|≤ℓ_m}, not V_c.  | goodness of c: V on D_c∪{c}.
 Π_m, F_m, U_m, W_m, B_m, T_m (as functions of ω): V on L_m and τ_1..τ_m.  | j_n(V): V on the balls around the candidates (all of 𝒞_n), R_0.  | ω: everything.
 Independence is used in exactly three places: Lemmas 1, 2 (inside H_L), Lemma 3 (V_c against V_{D_c}; disjoint balls), Lemma 11 (V_{J_n} against V_{L_n}, for a *deterministic* J_n). The randomness of J_n is paid for by a union bound over ≤R_n selections, against probabilities ≤CR_n^{-4}. ω is never treated as random; it is computed from V at the end, and the exceptional set of ω is transported to V_{J_n} by the Lipschitz map Ψ.

**9.2 Small divisors when the number of frequencies tends to infinity.** At stage n only k∈Z^n, |k|≤K_n=R_n² occur (the tail costs e^{-4R_n} because the analyticity width decreases by 2^{-n-1} only). There are ≤R_n^{4d+2n+1} conditions, each excludes a set of measure ≤6γ_n in one coordinate; γ_n=R_n^{-C_3(n+1)} wins, and the sum over n converges. The price Γ_n=γ_n^{-6}=e^{O((log R_{n-1})²)} is always compared with e^{-cR_{n-1}} or e^{-cR_{n-1}^{1/2}} (★). The Lipschitz bounds have to hold between points in different components of the parameter set; for the parts of size O(1) this is the resolvent identity in Lemma 5(a) (no smallness of |E-E'|), for the tiny parts it is Lemma 4. No condition is imposed for k=0: LL^1 (k=0) is kept in A_n, JJ (k=0) is kept in T_n, and the mode k=0 of the w-equation is solved by the counterterm ν'. No twist (no lower bound for T_n) is needed; so λ=0 and small amplitudes are no problem.

**9.3 Boundary of the box.** The error is the hopping across |x|=R_{n-1} applied to U_{n-1} and to W_{n-1}-1. Both have the weight 𝔴_{n-1}=e^{α(R_{n-1}-4R_{n-2})} there, so the error is ≤e^{-αR_{n-1}/2}≪a_nq_n≈e^{-0.33αR_{n-1}}. The rate α is the same at all stages: the weight 𝔴_n is flat up to 4R_{n-1} and its slope α comes from the resolvent of H'_n in the new box, which has rate 4α (2.2); nothing is inherited from the previous rate except inside Λ_{n-1}, where 𝔴_n=1. The new vector g_n is ≤e^{-αR_{n-1}} in Λ_{n-1} because |j_n|>2R_{n-1}.

**9.4 Constants that must not depend on the step.** η_0=1/2000, α=1/8, C_2, C_3, ε_0, R_*, the Lipschitz constants ¼, ⅛, ‖Û_n‖≤1, ‖T_n‖≤1, ‖W_n-1‖≤1/100, s_n≥1. The dangerous one is ‖W_n-1‖, since each stage multiplies by a rotation 𝖴_n with ‖𝖴_n-1‖ up to 1/200: Lemma 6(c) shows that the bound is a maximum, not a sum, because 𝖴_n-1 is ≤20e^{-αR_{n-1}} as soon as one index lies in Λ_{n-1} (this is why row/column sums and not Hilbert–Schmidt norms are used). ‖B_n‖≤2n, N_n^C, K_n grow, but enter only in Γ_n. The Lipschitz constant of B_n in one coordinate does not add up, because B_m^{new} depends on ω_m only.

**9.5 The limit n→∞.** ω^{(n)} depends on n, but |ω|_n-ω^{(n)}|≤3κ_{n+1}≪h_n, so all stage-n statements hold at ω|_n; U_n is evaluated at ω|_n for all n, hence U_n-U_{n-1}=ϕ_n+v_n exactly. The factor N_n^{1/2} from sup norm to ℓ² is harmless. The equation is passed to the limit in integrated form; the residuals r_n (Fourier tail, F_n(ω|_n)-V_{J_n}, boundary of Λ_n) tend to 0 in ℓ² uniformly in t and θ. The conditions k·ω≠0 for the full vector follow from (M0) at a stage n with K_n≥|k|. Injectivity uses the sum over all l of the derivatives ∂_{θ_l}, which is controlled by (7.2).

**9.6 Order of the constants.** α=1/8, η_0=1/2000 (absolute) → ε_0(d,D_0,V_*) → (given ε,λ,p) R_* → R_0≥R_* → τ. In particular ε_0 does not depend on λ,p; and R_* does not depend on τ or V. The exceptional null set of V may depend on ε,λ,p (as the statement allows).

**9.7 Points which I attacked separately and which hold.**
 (i) Lemma 7 needs the distance to spec H'_n AND to spec A^{(0)}; both are in (M1)–(M3). (ii) The weight 𝔴(x') on the right in LL^1, LL^2 needs the second representation of Y. (iii) The block JJ: the operators 𝔞,𝔟 are not small (γ_n^{-1}) but (𝔞-𝔟)³=0. (iv) Y∈𝔤 comes from uniqueness, not from an ansatz. (v) M^1-M^2 cannot be removed by the contraction (k=0!); it is shown to be ≤e^{-3R_n} a posteriori, from the approximate kernel ∂_{θ_i}U_n. For this the residual e_n must be small compared with a_n, which it is. (vi) At stage n+1 the grid point and ω^{(n)} differ: the definition of Π_{n+1} asks only ω|_n∈N̄_n. (vii) In Lemma 11 the maps F_{n-1}, v_{j_n} are used on sets that are not connected or convex; only Lipschitz bounds are used. (viii) Lemma 12 needs V_{j_n}∈v_{j_n}(𝒢_{j_n}) exactly, not up to a small measure: this is the definition of "good". (ix) Measurability: 6.2; this is where grid points are convenient. (x) For complex ω, Ū≠U^#; but only the algebraic identities are used there; the equation (1) is used at real ω only.
 (xi) Could the statement be false? For λ=0 U=Σa_ie^{-iθ_i}×(eigenfunctions) shows that it is of the right type; T_V and the sites are chosen after V, and the amplitudes are extremely small, so I see no obstruction; the proof above confirms this.
 (xii) The rereading found two errors of formulation, now repaired: the identity does not have norm 1 in the weighted norm (3.4) (it is never used), and S(n) did not close until the sums over m≤n in (iii) and the recursion (v) were made part of it. No other gap was found.

**9.8 Numerical checks** (small systems, double precision; they test algebra, not estimates): rules (3.1)–(3.3), (5.4); the rotation (5.1) with the formula for B^{new} (error 1e-17); the formula for ℛ^{(0)} in Lemma 6(b) with random data (1e-15); the solution of the full equation 𝔻Y=Z including the nilpotent block JJ (4e-11); a toy run (9 sites, 2 modes, p=1): Newton for the torus with counterterms, then the reducibility scheme: ‖R‖: 1.6e-1, 6.9e-4, 6.1e-8, 7e-17 and |M^1-M^2|: 2.9e-3, 3.1e-9, 5e-16 although it is never imposed; direct integration of (1) (11 sites, 2 modes, p=1 and p=2) up to t=200 agrees with U(θ+tω) to 3e-12.

## 10. Verdicts

* **(a)–(c): RECONSTRUCTED** (complete proof for all p≥1 at once, with c_i=1, |h_i|≤1/200, |U(θ)_x|≤5e^{-|x|^{1/2}/64} for |x|>R_0).
* **(d): RECONSTRUCTED** (Fubini in (V,τ), bound CR_0^{-2} for the exceptional probability, uniform in τ).
* No counterexample. No KAM theorem is used as a black box. External facts used: Schwarz' lemma, Weyl's inequality, McShane extension, Kronecker's theorem, Lusin–Souslin theorem, Banach's fixed point theorem.

## Work log

* 14:11 UTC statement saved. First check "could it be false?": no obstruction seen; working hypothesis TRUE.
* 15:4x UTC the scheme was complete (holomorphic #-calculus, only H'_n localized, flat weights, one contraction per stage, nilpotency of the tangential block, measure in V_J); then written down in this file.
* 16:0x UTC two internal referee passes over the whole text (no fatal error; two errors of formulation, see 9.7(xii), and several places where a sentence was missing); 16:2x UTC corrections inserted, text reread.
* Not consulted: the repository on this machine, the web, git.

======================= END OF BLIND.md =======================

CLOSING REMARKS TO THE COORDINATOR (not part of BLIND.md)
1. The text in messages 1–8 differs from the file only in line breaks and blank lines.
2. What the verdict "RECONSTRUCTED" rests on: hand verification (written once, reread by two subagents of mine and by me), not a formal verification. The numerics confirm the algebra (including the signs in the #-calculus, the rotation, the JJ block) at moderate amplitudes; they do not test the estimates or the measure bounds.
3. If you want to compare with another proof or attack this one, the places that carry the weight are: (i) the real-Fourier-coefficient/charge argument that removes all k=0 divisors except in LL^1 and JJ (3.3); (ii) the Lipschitz bound of g_n between distant energies, |g(E)-g(E')|≤η_0|E-E'| (Lemma 5(a)), which is what makes F_n-id and B_n Lipschitz on disconnected sets; (iii) Lemma 6(c) (the rotations do not accumulate); (iv) Lemma 7, JJ block (nilpotency) and Lemma 10 (M^1-M^2 negligible); (v) Lemma 11 (Fubini in V_{J_n} for a deterministic selection, then a union bound over ≤R_n selections); (vi) Lemma 12 (exact solution of F_n(ω)=V_{J_n} at a good site).
4. The proof is purely qualitative in R_0 (astronomically large), and the sites j_n lie on one ray, |j_n|∈(2R_{n-1},3R_{n-1}]; the amplitudes are ρ_n=τ_ne^{-R_{n-1}/32}. The statement asks for no more than this.
5. No open gap is known to me. I am finished; I can answer questions about any step or expand any proof on request.
