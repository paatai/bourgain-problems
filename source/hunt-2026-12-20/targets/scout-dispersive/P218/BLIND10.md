<!-- Blind reconstruction: P218, Theorem F (almost-periodic solutions in which every eigenfunction is excited, p = 1), second reconstruction.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3d7251b8-ddbb-51e8-9d3f-4ea694daacad) that saw only the statement, the facts (P2)-(P5) and one sentence of hint, not our proof (for the weaker Theorem E, BLIND9.md, the same agent had received one line of hint before); last part sent 18:53 UTC, 22 December 2026;
5 part(s), joined here without changes by the coordinator. No human has checked this text. -->

THEOREM F, final report (written 18:18–18:40 UTC; earlier than the interim date, so there is no separate interim report). VERDICTS: statement TRUE. (i) RECONSTRUCTED; (ii)–(iv) RECONSTRUCTED; (v) RECONSTRUCTED. Scales and law exactly as in the statement, A = any natural number with A^β ≥ 200. The complete text of /tmp/blind/BLIND-F.md follows in 4 parts.

===== BLIND-F.md, PART 1/4 =====
# BLIND-F.md — third independent ("blind") proof attempt: THEOREM F

Statement saved: Tue Dec 22 05:36:37 PM UTC 2026 (`date -u`), before any work was done.

## 0. The statement, word for word
[In the file: your text of 17:45, SETTING … TASK, word for word; not repeated here.]
(End of the statement. Everything below is my own work.)

"BLIND" = my text BLIND.md (Theorem A). Lemmas quoted from it are quoted as "BLIND Lemma n"; what is used is said each time. The Theorem E text is not used (everything needed is proved here).

## 1. First check, constants, plan

**1.1 Could the statement be false?** Places where it could break: (1) modes near ∂Λ_m hybridize with modes of the next ring; (2) modes of two neighbouring families overlap in space, so they interact through |u|²u with strength O(1), although the new amplitudes are far smaller than the old ones; (3) k·ω may be stationary in V (two hybridized sites: ψ_1²=ψ_2²); (4) all ≈R_m^d modes are excited, so there are very many vectors k. Answers: (1) is a linear problem and can be diagonalized first (Section 2); (2) a new mode n feels the old torus only through its normal frequency Ω_n and through terms of order ≥2 in the new amplitude a_m; every loss is a fixed power of a_{m-1}, and a_m=a_{m-1}^{A^β}, A^β≥200, beats it; (3) then k·ω moves with one action, because λ≠0 and the equation is cubic; (4) the width of analyticity in the angles of ring j is ≈R_j^β, so only e^{o(R_m^β)} vectors matter. I found no obstruction: **the statement is true**, and the proof below is complete.

**1.2 Choices.** A:= a natural number with A^β≥200 (so A≥200); R_m=A^mL (m≥0), ℓ_m=R_m^{(1+β)/2} as in the statement; Λ_m={|x|_∞≤R_m}, B_1=Λ_1, B_m=Λ_m∖Λ_{m-1} (m≥2), B_m=∅ (m≤0). |·|=|·|_1 on Z^d, dist belongs to it. ρ_n^0=exp(-R_m^β) for n∈S^(m), as in the statement, and

  a_m:=exp(-R_m^β/2), so ρ_n^0=a_m², a_m=a_{m-1}^{A^β}≤a_{m-1}^{200};   a_n:=a_mτ_n^{1/2} for n∈S^(m) (so ρ_n=a_n²).

J:=6⌈A^β⌉, M:=64(J+6), M_0:=1000, M_1:=M+M_0+10 (order of the non-resonance conditions). C, C_i denote constants ≥1 that depend only on d,D_0,V_*,ε,λ,β (A,J,M depend on β) — never on m, L, V, τ, k or numbers of modes; "R_m^C" may change from line to line.
(★) *For all C,δ>0: if L≥L_*(C,δ), then for all m≥1: R_{m+1}^C≤a_m^{-δ} and exp(-δR_m^{(1+β)/2}/(m+1)²)≤a_{m+1}^C.* [ℓ_m/((m+1)²R_{m+1}^β)=A^{-β}L^{(1-β)/2}A^{m(1-β)/2}(m+1)^{-2}→∞ uniformly in m, as L→∞.] Finitely many conditions of this type are used; they fix L_*.
ε_0: 2dε_0≤1, 2de^{10}C_0ε_0^{1/2}≤1 with C_0=2(2D_0)^{1/2}, and ε_0≤ the ε_0 of (P2)–(P4).

**1.3 Plan.** *Linear part (Section 2):* an orthonormal basis (ψ_n), supported in two neighbouring rings, in which H=diag(E_n)+𝖡, 𝖡 between S^(m) and S^(m+1) of size e^{-2ℓ_m}. *Torus (Sections 3–5):* stage m has a torus U_m with all modes of S_{≤m}:=S^(1)∪…∪S^(m) excited, in reducible form (normal modes S^(m+1), diagonal). In stage m the modes S^(m) are opened at the Floquet solutions of the torus m-1; one contraction for the torus, one for the reducibility; Fourier modes: all relevant ones in the old angles, |k|≤M in the new ones; divisors ≥a_{m-1}^4 (loss a_{m-1}^{-C}, gain a_m); the neglected modes (order >M in the new angles) give the new error a_m^J, and J is so large that a_m^J≤a_{m+1}^5. So one step per stage suffices; there is no second (non-perturbative) phase. Norms contain the weight exp(diameter of the set of sites of all modes that occur in a coefficient): this makes locality automatic. *Measure (Section 6):* every divisor moves with one V_x or one τ_{n_0}. *Conclusion (Section 7), referee (8), verdicts (9).*

## 2. The linear part: the basis ψ_n; proof of (i)

For finite Λ⊂Z^d let H_Λ be the restriction, Q_Λ(x,y)=Σ_{E∈spec H_Λ}|P_E(x,y)|. BLIND Lemmas 1, 2 (fractional moments; eigenfunction correlator), with the rate 1 replaced by 10 in statement and proof (the induction step needs exactly 2de^{10}C_0|ε|^{1/2}≤1), give 𝔼Q_Λ(x,y)≤C_1e^{-10|x-y|}. All H_Λ have simple spectrum almost surely (the discriminant is a non-zero polynomial in V). Put Q_m:=B_{m-2}∪B_{m-1}∪B_m∪B_{m+1}, m≥1 (a cube if m≤3, else a cubic annulus).

**2.1 Good events.** 𝖦_m (a condition on V|_{Q_m}): (G1) Q_Λ(x,y)≤R_m^{C_2}e^{-9|x-y|} for Λ=Q_m and Λ=B_i≠∅, m-2≤i≤m+1; (G2) different eigenvalues of H_{B_i} (same i) have distance ≥s_0:=R_m^{-C_3}; (G3) |c·e|≥s_0 for every vector e of different eigenvalues of H_{Q_m} and every integer vector c, 0<|c|_1≤M_1.
By Markov's inequality and (P5) (M_1 fixed, finitely many c, each |c|≥1), ℙ(𝖦_m^c)≤R_m^{-2} if C_2,C_3 are large. Let Ω_L:=∩_{m≥1}𝖦_m; ℙ(Ω_L^c)≤CL^{-2}.

**2.2 The spaces 𝒦_m.** Let χ_ν, ν∈𝒩_i, be the real normalized eigenfunctions of H_{B_i} and y_ν a site where |χ_ν| is maximal. dep(x):=R_i+1-|x|_∞=dist(x,Λ_i^c) for x∈B_i. 𝒵_i:={ν∈𝒩_i: dep(y_ν)≤ℓ_i} (modes at the OUTER boundary), 𝒜_i:=𝒩_i∖𝒵_i, 𝒵_0:=∅,
  𝒦_m:=span{χ_ν: ν∈𝒵_{m-1}∪𝒜_m}⊂ℓ²(B_{m-1}∪B_m),  P_m:= orthogonal projection onto 𝒦_m,  H^{(m)}:=P_mHP_m|_{𝒦_m}.
Clearly ℓ²(Z^d)=⊕_{m≥1}𝒦_m. S^(m):={(m,ι): 1≤ι≤dim 𝒦_m}; for n=(m,ι) E_n:= the ι-th eigenvalue of H^{(m)}, ψ_n:= real normalized eigenvector. (ψ_n)_{n∈S} is an orthonormal basis of ℓ²(Z^d), real, supported as required in (i).

*Cells.* To have labels that do not jump, divide each R^{B_i} into half-open cubes of side r_i:=R_i^{-C_5}. In each cube that contains a point with (G1),(G2) for B_i (with the weakest constants that occur, m=i+2) fix such a point and define y_ν, 𝒵_i, 𝒜_i by it. In each product of two cubes (rings m-1,m) that contains the restriction of a point of 𝖦_{m-1}∪𝖦_m∪𝖦_{m+1} fix such a point and define x_n, n∈S^(m), as a site where |ψ_n| is maximal at this point.
A *cell* Z is a product of cubes over all rings. So S^(m), y_ν, x_n are constant on cells.

**Lemma 1.** There are C_4,C (then C_5>C_4 large) such that for m≥1, V^0∈𝖦_m and r'_m:=R_m^{-C_4}: E_n, ψ_n (n∈S^(i), i∈{m-1,m,m+1}) extend to holomorphic functions of V|_{B_{i-1}∪B_i} in {V∈C^{Q_m}: |V-V^0|<r'_m}, H^{(i)}ψ_n=E_nψ_n, ψ_n^tψ_{n'}=δ_{nn'}, bounded together with their first derivatives by R_m^C, and there
 (a) ψ_n=0 outside B_{i-1}∪B_i, |ψ_n(x)|≤R_m^Ce^{-5|x-x_n|}, and R_{i-1}-2ℓ_{i-1}≤|x_n|_∞≤R_i-ℓ_i/2 (no lower bound for i=1);
 (b) |c·E|≥R_m^{-C} for all c∈Z^{S^(m-1)∪S^(m)∪S^(m+1)}, 0<|c|_1≤M_1;
 (c) 𝖡_{nn'}:=ψ_n^tHψ_{n'}-E_nδ_{nn'} vanishes for n,n' in the same S^(i), and |𝖡_{nn'}|≤R_m^Ce^{-4|x_n-x_{n'}|-2ℓ_i} for n∈S^(i), n'∈S^(i'), i<i' (and 𝖡_{nn'}=0 if i'>i+2);
 (d) |∂_{V_x}E_n-ψ_n(x)²|≤e^{-ℓ_{i-1}} (i≥2), ≤e^{-ℓ_1} (i=1).
*Proof.* Step 1 (rings). At the chosen point of the cube, |z-e_ν|=s_0/2: |(z-H_{B_i})^{-1}(x,y)|≤2s_0^{-1}Q_{B_i}(x,y)≤R_m^Ce^{-9|x-y|}. If V has distance ≤2r'_m from this point, a Neumann series in the (submultiplicative) norm sup_xΣ_y|G(x,y)|e^{8|x-y|}+transposed shows that the Riesz projections P_ν(V) are holomorphic, of rank one, P_ν^t=P_ν, |P_ν(x,y)|≤R_m^Ce^{-8|x-y|}; put χ_ν(V)=P_ν(V)χ_ν^0/((χ_ν^0)^tP_ν(V)χ_ν^0)^{1/2}. Since |χ_ν^0(y_ν)|≥|B_i|^{-1/2}, |χ_ν(V;x)|≤R_m^Ce^{-8|x-y_ν|}. So P_i(V)=Σχ_νχ_ν^t is holomorphic with kernel ≤R_m^Ce^{-8|x-y|}.
Step 2 (decoupling). In ℓ²(Q_m) consider the blocks span𝒜_{m-2}, 𝒦_{m-1}, 𝒦_m, 𝒦_{m+1}, span𝒵_{m+1}; let H^{bl} be the block-diagonal part of H_{Q_m}, K:=H_{Q_m}-H^{bl}. The χ_ν of the same ring are not coupled by H. So K consists of the terms χ_ν(χ_ν^tHχ_{ν'})χ_{ν'}^t (+transposed), ν∈𝒩_i, ν'∈𝒩_{i+1} in different blocks, i.e. (ν,ν')∉𝒵_i×𝒜_{i+1}; χ_ν^tHχ_{ν'}=εΣχ_ν(z)χ_{ν'}(z') over neighbours |z|_∞=R_i, |z'|_∞=R_i+1. If ν∈𝒜_i, |y_ν-z|≥ℓ_i-1. If ν'∈𝒵_{i+1}, |y_{ν'}-z'|≥R_{i+1}-R_i-ℓ_{i+1}≥ℓ_{i+1}. So the path x→y_ν→z→z'→y_{ν'}→y has length ≥max(|x-y|,ℓ_i-1), and
 (2.1) each such term is ≤R_m^Ce^{-6|x-y|-2ℓ_i} (in the case ν∈𝒵_i, ν'∈𝒵_{i+1} even with ℓ_{i+1}). In particular ‖K‖≤R_m^Ce^{-2ℓ_{i_0}}, i_0=max(m-2,1), which is ≤R_m^{-C'} for any C' (★).
Step 3 (blocks). By Weyl's inequality the ordered eigenvalues of H^{bl} and H_{Q_m} at V^0 differ by ≤‖K‖; (G3) gives (b) at V^0 with ½s_0, in particular spacing ≥½s_0 for H^{bl}. For |z-E_n|=s_0/8: |(z-H_{Q_m})^{-1}(x,y)|≤R_m^Ce^{-9|x-y|}, hence (Neumann series, (2.1)) |(z-H^{bl})^{-1}(x,y)|≤R_m^Ce^{-5.5|x-y|}, and for |V-V^0|<r'_m, C_4 large, ≤R_m^Ce^{-5|x-y|}. The Riesz projections of H^{bl}(V) commute with the block projections; as in Step 1 we get E_n(V), ψ_n(V)=P_iψ_n(V), the decay in (a) (|ψ_n(x_n)|≥R_m^{-C} at the chosen point), (b), and bounds for derivatives (Cauchy). H^{(i)}, i.e. E_n,ψ_n, depends on V|_{B_{i-1}∪B_i} only.
*Position of x_n:* ψ_n=Σc_νχ_ν, ν∈𝒵_{i-1}∪𝒜_i, |c_ν|≤1. For ν∈𝒵_{i-1} R_{i-1}+1-ℓ_{i-1}≤|y_ν|_∞≤R_{i-1}, for ν∈𝒜_i R_{i-1}<|y_ν|_∞<R_i+1-ℓ_i. So |ψ_n(x)|≤R_m^Ce^{-8(ℓ_{i-1}-1)} resp. R_m^Ce^{-4ℓ_i+8} if |x|_∞<R_{i-1}-2ℓ_{i-1} resp. |x|_∞>R_i-ℓ_i/2, too small for a maximum.
(c) 𝖡_{nn'}=ψ_n^tKψ_{n'}: by (2.1) and (a); if i'=i+1 the terms are 𝒵_{i-1}–𝒵_i (ℓ_i in (2.1)) and 𝒜_i–𝒜_{i+1}; if i'=i+2: 𝒜_i–𝒵_{i+1}. (d) ∂_{V_x}E_n=ψ_n^t∂_x(P_iHP_i)ψ_n=ψ_n(x)²+2ψ_n^t(∂_xP_i)Hψ_n. P_i(∂_xP_i)P_i=0, so the last term is 2ψ_n^t(∂_xP_i)(1-P_i)Hψ_n. (1-P_i)Hψ_n consists of the coupling to 𝒜_{i-1} and 𝒵_i, which is ≤R_m^Ce^{-2ℓ_{i-1}} by (2.1) (absent resp. e^{-2ℓ_1} for i=1), and of the hopping of ψ_n out of B_{i-1}∪B_i, which is ≤R_m^Ce^{-2ℓ_i} because 𝒵_{i-1} is far from Λ_{i-2} and 𝒜_i has outer depth >ℓ_i. ∎

By (a), for A≥200: **(2.2)** sites of S^(i) and S^(j), j≥i+2, have distance ≥R_{j-1}/2; ψ_n and ψ_{n'} have disjoint supports if n∈S^(i), n'∈S^(j), |i-j|≥2.
===== END OF PART 1/4 =====

===== BLIND-F.md, PART 2/4 =====
**2.3 Proof of (i).** Let V∈Ω_L satisfy (P2)–(P4), and let L be large, depending on V. By Lemma 1(c) (for n∈S^(m), n'∈S^(m-2) use |x_n-x_{n'}|≥R_{m-1}/2), ‖(H-E_n)ψ_n‖=‖Σ_{n'}𝖡_{n'n}ψ_{n'}‖≤R_m^Ce^{-2ℓ_{m-1}}=:δ_m≤e^{-ℓ_{m-1}} for n∈S^(m) (ℓ_0=L^{(1+β)/2}; for m=1 even e^{-2ℓ_1}). First claim.
*Map n↦j(n).* Let n∈S^(m), c_j=⟨φ_j,ψ_n⟩. (1) |x_j|≥2dR_m: for |y|_∞≤R_m |y-x_j|≥|x_j|/2, so |c_j|≤CR_m^dC_V(1+|x_j|)^{A_0}e^{-μ|x_j|/2}; with the counting bound of (P2), Σc_j² over these j is ≤e^{-4ℓ_{m-1}} for L≥L_V. (2) The e_j with |x_j|<2dR_m have mutual distance ≥σ_m:=γ_V(1+2dR_m)^{-τ}. So at most one of them, j_0, has |e_j-E_n|<σ_m/2; the others satisfy Σc_j²≤4σ_m^{-2}Σ(e_j-E_n)²c_j²≤4δ_m²/σ_m². As Σc_j²=1, j_0 exists, and with the right sign of φ_{j_0} ‖ψ_n-φ_{j_0}‖²=2(1-c_{j_0})≤2(1-c_{j_0}²)≤e^{-2ℓ_{m-1}} for L≥L_V. Put j(n):=j_0, φ_n:=φ_{j(n)} with this sign: ‖ψ_n-φ_n‖≤e^{-ℓ_{m-1}}.
*Injective:* j(n)=j(n'), n≠n', would give ‖ψ_n∓ψ_{n'}‖≤2e^{-ℓ_0}<√2, contradicting orthonormality. *Surjective:* if φ_j is not reached, it is orthogonal to all φ_n, and as (ψ_n) is an orthonormal basis, 1=Σ_n⟨φ_j,ψ_n⟩²=Σ_n⟨φ_j,ψ_n-φ_n⟩²≤Σ_n‖ψ_n-φ_n‖²≤Σ_mR_m^Ce^{-2ℓ_{m-1}}<1 for large L, a contradiction.
So every eigenfunction of H is reached exactly once. **(i) is proved.** ∎

## 3. The frame

**3.1 Functions, vectors, operators.** Fix m≥1. S_{≤m}:=S^(1)∪…∪S^(m); 𝒥:=S_{≤m} (excited modes), ℒ:=S^(m+1) (normal modes), 𝒮:=𝒥∪ℒ. f(θ)=Σ_{k∈Z^𝒥}f(k)e^{-ik·θ}, θ∈T^𝒥; ζ_l:=e^{-iθ_l}; k·ω also denotes the multiplier f(k)↦(k·ω)f(k); f^#(k):=f(-k). For real parameters all f(k) are real, then f^#=f̄. Nothing is ever complex-conjugated.
Vectors y=(y_n)_{n∈𝒮}. Operators T=T^1+T^2#, (Ty)=T^1y+T^2y^#. I use the algebra of BLIND 3.3, which holds for arbitrary index sets: (T^⊤)^1(k)=T^1(-k)^t, (T^⊤)^2(k)=T^2(k)^t, T~=T^1-T^2#, (∂T)^σ(k)=(k·ω)T^σ(k), 𝔊={W: W^⊤W~=1}, and
  (3.1) (TS)^⊤=S^⊤T^⊤; ~ is an automorphism commuting with ⊤,∂;   (3.2) (k·ω)∘T=∂T+T~∘(k·ω), ∂(TS)=(∂T)S+T~∂S, (∂T)^⊤=-∂(T~^⊤);
  (3.3) for W∈𝔊: W^{-1}=W~^⊤, (W^⊤)^{-1}=W~, W^⊤∘(k·ω-𝖪)∘W=k·ω+W^⊤∂W-W^⊤𝖪W, and W^⊤𝖪W-W^⊤∂W is symmetric (=its ⊤) if 𝖪 is; e^Y∈𝔊 if Y^⊤=-Y~ (Y∈𝔤).
*Here no rotation is used:* admissible vectors have charge ⟨k⟩=Σk_l=1 in all components, admissible operators have ⟨k⟩=0 in T^1 and ⟨k⟩=2 in T^2. All vectors and operators below are admissible.

**3.2 The equation.** For u=Σq_nψ_n put A_{n_1n_2n_3n_4}:=Σ_xψ_{n_1}ψ_{n_2}ψ_{n_3}ψ_{n_4}(x), A_{nl}:=A_{nnll}, 𝒞(q,q',q'')_n:=ΣA_{nn_1n_2n_3}q_{n_1}q'_{n_2}q''_{n_3}, 𝖡^{[m]}:=(𝖡_{nn'})_{n,n'∈S_{≤m}} (0 for other indices), and
  𝓕_m(U,ω):=(k·ω)U-(E+𝖡^{[m]})U-λ𝒞(U,U,U^#)   (U on 𝒮, functions of θ∈T^𝒥, E=diag(E_n)).
If all is real and 𝓕_m(U,ω)=e, then u(t)=Σ_nU_n(θ+tω)ψ_n solves (1) up to the error e(θ+tω) and up to the terms with modes ∉𝒮 or 𝖡-couplings to S^(m+1), see 7.1. With 𝖪(U):=E+𝖡^{[m]}+𝖲(U), 𝖲(U)^1_{nn'}=2λΣA_{nn'n_1n_2}U_{n_1}U^#_{n_2}, 𝖲(U)^2_{nn'}=λΣA_{nn'n_1n_2}U_{n_1}U_{n_2},
  (3.4) 𝓕_m(U+v,ω+ν)=𝓕_m(U,ω)+(k·ω-𝖪(U))v+(k·ν)(U+v)-𝒩l_U(v),  𝒩l_U(v)=λ[2𝒞(U,v,v^#)+𝒞(v,v,U^#)+𝒞(v,v,v^#)].
𝖪(U) is symmetric. Since ∂_{θ_i}(U^#)=-(∂_{θ_i}U)^#:  (3.5) (k·ω-𝖪(U)~)∂_{θ_i}U=∂_{θ_i}𝓕_m(U,ω).

**3.3 Norms.** For finite F⊂𝒮: D(F):=max_{p,q∈F}|x_p-x_q|, D_*(F):=max(D(F),max_{p∈F}dist(x_p,{x_l: l∈𝒥})). If F∩F'≠∅: D(F∪F')≤D(F)+D(F'), the same for D_*. For widths s=(s_l)_{l∈𝒥}, s_l≥0 (constant on each S^(j): then written s_j), ⟨s,|k|⟩:=Σs_l|k_l|, and 0≤μ≤2:
  ‖y‖_{s,μ}:=sup_nΣ_k|y_n(k)|exp(⟨s,|k|⟩+μD({n}∪supp k)),
  ‖T‖_{s,μ}:=max(sup_nΣ_{n'},sup_{n'}Σ_n)Σ_{σ,k}|T^σ_{nn'}(k)|exp(⟨s,|k|⟩+μD_*({n,n'}∪supp k)).
  (3.6) ‖TS‖≤‖T‖‖S‖, ‖Ty‖≤‖T‖‖y‖, ⊤,~,# are isometric, ‖e^Y-1‖≤e^{‖Y‖}-1. (The identity has a large norm because of D_*; only W-1 is measured: W=1+(W-1).) A row or column of an operator product is bounded by the row of its first or the column of its last factor times the norms of the others.
  (3.7) With C_m:=R_{m+1}^C: ‖𝒞(q,q',q'')‖≤C_m‖q‖‖q'‖‖q''‖, ‖𝖲(U)‖≤C_m‖U‖², ‖𝖲(U+v)-𝖲(U)‖≤C_m(‖U‖+‖v‖)‖v‖, ‖𝖡^{[m]}-𝖡^{[m-1]}‖_{s,μ}≤e^{-ℓ_{m-1}} (m≥2).
[Lemma 1(a): |A_{nn_1n_2n_3}|≤C_mΣ_xexp(-5|x-x_n|-5Σ|x-x_{n_i}|), and all sets {n_i}∪supp k_i are connected through x. For 𝖲(U) and D_*: by charge 1, supp k_1 contains some l∈𝒥, so dist(x_n,{x_l})≤|x_n-x|+|x-x_{n_1}|+D({n_1}∪supp k_1). 𝖡: Lemma 1(c).]
  (3.8) ∂_νf:=(k·ν)f: ‖∂_νf‖_{s-σ,μ}≤max_l(|ν_l|/σ_l)‖f‖_{s,μ}.
  (3.9) If all non-zero coefficients of f have D≥r (vectors) or D_*≥r (operators), then ‖f‖_{s,μ'}≤e^{-(μ-μ')r}‖f‖_{s,μ} for μ'≤μ.
*Amplitude seminorm.* Let a_l, l∈𝒥, be the amplitudes, ζa:=Σ_{l∈𝒥}a_lζ_le_l, P_0ν':=Σ_{l∈𝒥}ν'_lζ_le_l; so ‖P_0ν'‖_{s,μ}=max_l|ν'_l|e^{s_l}. For vectors f put
  ⟨⟨f⟩⟩_{s,μ}:=max(sup_nΣ_l,sup_lΣ_n)Σ_k|k_l||f_n(k)||a_l|^{-1}exp(⟨s,|k|⟩-s_l+μD({n}∪supp k)).
It does not increase if s,μ decrease (only |k_l|≥1 counts), and
  (3.10) for ν'_l=a_lν_l: ‖(k·ν)f‖_{s,μ}≤⟨⟨f⟩⟩_{s,μ}‖P_0ν'‖_{s,μ}, (k·ν)ζa=P_0ν';   ⟨⟨f⟩⟩_{s-σ,μ}≤C_m max_l(|a_l|σ_l)^{-1}‖f‖_{s,μ}.

**3.4 Normal form.** For a symmetric matrix T on 𝒥: 𝖳(T):=ζ∘½T(1+#)∘ζ^#, i.e. 𝖳^1_{nn'}=½T_{nn'}ζ_nζ^#_{n'}, 𝖳^2_{nn'}=½T_{nn'}ζ_nζ_{n'} (n,n'∈𝒥). It is symmetric. *Rotated index* of a coefficient: for y_n(k): h:=k-[e_n]; for T^1_{nn'}(k): h:=k-[e_n]+[e_{n'}]; for T^2_{nn'}(k): h:=k-[e_n]-[e_{n'}]; [e_n]:=e_n for n∈𝒥, :=0 for n∈ℒ.
So 𝖳(T) has h=0. By the charges, h=0 occurs only for y_n, n∈𝒥; for T^1_{nn'},T^2_{nn'} with n,n'∈𝒥; for T^1_{nn'} with n,n'∈ℒ. (*The mode h=0 occurs only in harmless blocks.*) {n}∪supp k={n}∪supp h, and |k|_1,|h|_1 differ by at most 2.

## 4. Constants and the inductive statement

**4.1 Constants of stage m≥1.** Amplitudes a_l=a_mτ_l^{1/2}, l∈S^(m), Re τ_l≥1/2, |τ_l|≤5/2, so 0.7a_m≤|a_l|≤1.6a_m; a_0:=a_1.
*Widths:* s_j^0:=(1/16)log(1/a_j)=R_j^β/32; s^{(m)}_j:=½s_j^0(1+1/(m-j+1)) (j≤m), so s_m^{(m)}=s_m^0. μ_m:=1+1/(m+1), m≥0. ‖·‖_m:=‖·‖_{s^{(m)},μ_m} (𝒥=S_{≤m}), ⟨⟨·⟩⟩_m similarly; |||·|||:=‖·‖_{0,1/2} (all widths zero, rate ½).
Within stage m we start with s⁰:=(s_j^{(m-1)} for j<m; s_*:=(1/8)log(1/a_m) for j=m), and lose σ=(σ_j) four times: σ_j:=s_j^0/(8(m-j)(m-j+1)) (j<m), σ_m:=(1/64)log(1/a_m); s^i:=s⁰-iσ; s⁴=s^{(m)}. For large L 1/σ_j≤R_m.
*Divisors:* γ_1:=R_1^{-C_6}; γ_m:=a_{m-1}^4 (m≥2); Γ_m:=2^9γ_m^{-3}. By (★) and a_m≤a_{m-1}^{200}:  **(4.1)** R_{m+1}^CΓ_m≤a_m^{-1/10} for every C (L large).
*Cut-off:* Q'_m:=(J+6)log(1/a_m), 𝔗_m:={h∈Z^{S≤m}: Σ_{j<m}σ_j|h^{(j)}|_1≤Q'_m, |h^{(m)}|_1≤M}; h^{(j)}:=h|_{S^(j)}. 𝔗_m=-𝔗_m, |h|_1≤R_m^C on 𝔗_m. 𝖯=𝖯_m:= projection of vectors/operators on the coefficients with rotated index h∈𝔗_m. If h∉𝔗_m, then the true index k satisfies |k^{(m)}|_1≥M-1 or Σ_{j<m}σ_j|k^{(j)}|_1≥Q'_m-2max_jσ_j; hence
  (4.2) ‖(1-𝖯)f‖_{s-σ,μ}≤a_m^{J+5}‖f‖_{s,μ}   (e^{-(M-1)σ_m}≤a_m^{J+5}; e^{2σ_j}≤a_{m-1}^{-1}≤a_m^{-1/2}).

**4.2 Non-resonance conditions.** For m≥2, with Ω^+_{m-1}:=(Ω_{m-1} on S^(m), E on S^(m+1)):
  (M)_m: |h·ω_{m-1}+c·Ω^+_{m-1}|≥γ_m for all h∈Z^{S≤m-1}∖{0} with Σ_{j<m}σ_j|h^{(j)}|_1≤Q'_m and all c∈Z^{S^(m)∪S^(m+1)} with |c|_1≤M+2.
(h≠0! For h=0 Lemma 1(b) is used. For m=1 there is no condition besides V∈𝖦_1.)

**4.3 Parameters.** Fix a cell Z. p=(V|_{Λ_{m+1}},τ|_{S≤m}). Π_m:= set of all real p with V∈Z∩𝖦_1∩…∩𝖦_m, τ∈[1,2]^{S≤m}, and (M)_i for 2≤i≤m (at the restricted parameters). h_1:=R_1^{-C_7}, h_m:=a_{m-1}^6 (m≥2);
  𝒪_m:= set of complex p for which there is p^r∈Π_m with |V_x-V^r_x|<h_m, |τ_l-τ_l^r|<h_m for l∈S_{≤m-1}, but |τ_l-τ_l^r|<1/2 for l∈S^(m).
(The conditions of stages ≤m do not involve τ_l, l∈S^(m).) If p∈𝒪_m, its restriction lies in 𝒪_{m-1}; Lemma 1 applies on 𝒪_m to all n∈S_{≤m+1} (★).

**4.4 S(m).** *On 𝒪_m there are holomorphic functions, real for real p: ω_m∈C^{S≤m}, Ω_m∈C^{S^(m+1)}, a vector U_m, W_m∈𝔊, T_m=T_m^t (on S_{≤m}), such that with Λ_m:=diag(ω_m,Ω_m), 𝖪_m:=𝖪(U_m), e_m:=𝓕_m(U_m,ω_m):*
 (a) ‖e_m‖_m≤a_m^J;
 (b) W_m^⊤∘(k·ω_m-𝖪_m)∘W_m=k·ω_m-Λ_m-𝖳(T_m)-ℛ_m, ‖ℛ_m‖_m≤a_m^J;
 (c) ‖U_m‖_m, ‖W_m-1‖_m, ‖𝖳(T_m)‖_m≤Σ_{i≤m}a_i^{1/4}; ⟨⟨U_m-ζa⟩⟩_m≤Σ_{i<m}a_i^{1/8}+½a_m^{1/8}; all these sums are ≤1/400; ‖U_m-U_{m-1}‖_m≤a_m^{3/4};
 (d) let Out_m:={n∈S^(m)∪S^(m+1): dist(x_n,{x_l: l∈S_{≤m-1}})≥R_m/16} (everything if m=1; S^(m+1)⊂Out_m by Lemma 1(a)). For n∈Out_m: |||(U_m)_n|||≤3a_m, and the rows and columns n of W_m-1 have ‖·‖_m-norm ≤a_m^{1/4};
 (e) |ω_{m,n}-ω_{m-1,n}|≤R_m^Ca_m² for n∈S_{≤m-1};
   |ω_{m,n}-Ω_{m-1,n}-λ(2Σ_{l∈S^(m)}A_{nl}a_l²-A_{nn}a_n²)|≤a_m²a_{m-1}^{1/6} for n∈S^(m);
   |Ω_{m,n}-E_n-2λΣ_{l∈S^(m)}A_{nl}a_l²|≤a_m³ for n∈S^(m+1).
(The constants C in (e) are the same for all m, see 8.6.) S(0) (no angles, no conditions): U_0=0, W_0=1, Ω_{0,n}=E_n for n∈S^(1), everything else is empty.

By (e) and A_{nl}=0 for n∈S^(i), l∈S^(j), |i-j|≥2 (2.2):  **(4.3)** on 𝒪_m |ω_{m,n}-E_n|≤|Ω_{i-1,n}-E_n|+|ω_{i,n}-Ω_{i-1,n}|+Σ_{q=i+1}^m|ω_{q,n}-ω_{q-1,n}|≤R_i^Ca_{i-1}²≤a_{i-1}^{3/2} for n∈S^(i), i≤m, and |Ω_{m,n}-E_n|≤a_m^{3/2} (n∈S^(m+1)); here a_0=a_1.

## 5. The step S(m-1) ⇒ S(m), m≥1

Fix m≥1, p∈𝒪_m; a:=a_m, b:=a_{m-1} (b:=a if m=1); 𝒥=S_{≤m}, 𝒥':=S_{≤m-1}, ℒ=S^(m+1). Functions of stage m-1 are read as functions on T^𝒥 with k^{(m)}=0; their norms do not increase (μ_m<μ_{m-1}, 𝒥'⊂𝒥). "tiny" means: ≤a^{2J} in the norm with (s⁰,μ_m). All constants C are independent of m.

**5.1 Start.** W:=W_{m-1}⊕1_{S^(m+1)}, y_0:=Σ_{l∈S^(m)}a_lζ_le_l, U^{(0)}:=U_{m-1}+Wy_0, ω^{(0)}:=(ω_{m-1},Ω_{m-1}), Λ^{(0)}:=diag(ω^{(0)},E|_ℒ), 𝖳:=𝖳(T_{m-1}⊕0). Then ‖y_0‖_{s⁰}≤1.6a^{7/8}, ‖W-1‖,‖𝖳‖≤1/400.
*Rows and columns of W-1 with index in S^(m)* have norm ≤b^{1/4} for m≥2 (S(m-1)(d); S^(m)⊂Out_{m-1}), 0 for m=1; those with index in S^(m+1) vanish.
*Far terms.* A coefficient of an operator of stage m-1 (index set enlarged to S_{≤m+1}) with an index n such that dist(x_n,{x_l:l∈𝒥'})≥R_m/16 has D_*≥R_m/16 with respect to 𝒥'; a coefficient of a vector (charge 1!) likewise. By (3.9), as μ_{m-1}-μ_m=1/(m(m+1)), and by (★), passing from μ_{m-1} to μ_m makes all of them tiny. (5.0)
(i) Let ℛ^{(0)} be defined by W^⊤∘(k·ω^{(0)}-𝖪(U^{(0)}))∘W=k·ω^{(0)}-Λ^{(0)}-𝖳-ℛ^{(0)}. Then ℛ^{(0)}=ℛ_{m-1}+W^⊤(𝖪(U^{(0)})-𝖪_{m-1}⊕E|_ℒ)W and 𝖪(U^{(0)})-𝖪_{m-1}⊕E|_ℒ=(𝖡^{[m]}-𝖡^{[m-1]})+[rows and columns of 𝖲(U_{m-1}) with index in S^(m+1): tiny, by (5.0) and (2.2)]+(𝖲(U_{m-1}+Wy_0)-𝖲(U_{m-1})).
By (3.7), ‖ℛ_{m-1}‖≤b^J≤a^6 (J≥6A^β) and (★): ‖ℛ^{(0)}‖_{s⁰}≤a^{3/4}.
(ii) e^{(0)}:=𝓕_m(U^{(0)},ω^{(0)}). By (3.4) at U_{m-1}, since (k·ω^{(0)}-Λ^{(0)})y_0=0 (Ω_{m-1,l} is the frequency of the new mode l) and 𝖳y_0=0:
  (5.1) W^⊤e^{(0)}=W^⊤e_{m-1}-ℛ_{m-1}y_0-W^⊤𝒩l_{U_{m-1}}(Wy_0)+tiny.  So ‖W^⊤e^{(0)}‖_{s⁰}≤2a^6+R_m^Ca^{7/4}≤q_e:=a^{3/2}.
(iii) ⟨⟨U^{(0)}-ζa⟩⟩_{s¹}≤Σ_{i<m-1}a_i^{1/8}+¾a_{m-1}^{1/8} (m≥2), =0 (m=1). [U^{(0)}-ζa=(U_{m-1}-Σ_{l∈𝒥'}a_lζ_le_l)+(W-1)y_0; S(m-1)(c) for the first term. In (W-1)y_0 the new angles occur only as k^{(m)}=±e_l, coming from the column l of W-1 times a_l; so for new l the seminorm is ≤R_m^Cb^{1/4}. For old l by (3.10): ≤R_m^Cb^{-1}‖(W-1)y_0‖_{s⁰}≤a^{1/2}.]

**5.2 Divisors and inverses.** *Divisors.* On Π_m we have (M)_m. ω_{m-1},Ω_{m-1} are holomorphic and bounded on 𝒪_{m-1}, and E_n has derivatives ≤R_m^C, so by the Schwarz lemma on the complex line through p^r and p they change by ≤C h_m/h_{m-1}+R_m^Ch_m≤b^{5.9} between p^r and p (m≥2; b^6h_{m-1}^{-1}≤b^{5.95}), and |h|_1+|c|_1≤R_m^C. Hence, with (4.3) and Lemma 1(b): for every ω̂ with |ω̂-ω^{(0)}|≤a^{2/5}, all h∈𝔗_m and c∈Z^{ℒ}, |c|_1≤2:
  (5.2) |h·ω̂+c·E|≥¼γ_m if (h,c)≠0;  ≥R_m^{-C} if (h,c)≠0 and h is *good*, i.e. h^{(j)}=0 for j≤m-2 and |h^{(m-1)}|_1≤M_0.
[h|_{𝒥'}≠0: (M)_m with c-part (h^{(m)},c), |·|_1≤M+2. h|_{𝒥'}=0 or h good: the frequencies of S^(m-1), S^(m) differ from E_n by ≤a_{m-2}^{3/2} resp. a_{m-1}^{3/2} (4.3) (a_0=a_1), which is ≪R_m^{-C}, and M_0+M+2≤M_1. a^{2/5}R_m^C≪γ_m. For m=1 all h are good; γ_1:=R_1^{-C_6} with this C.]
Let Λ̂:=diag(ω̂,E|_ℒ). In terms of the rotated index h (3.4) the multiplier k·ω̂-Λ̂_n on vectors is h·ω̂ (n∈𝒥), h·ω̂-E_n (n∈ℒ). For operators let 𝔻_ΛY:=∂Y-Λ̂Y+Y~Λ̂; on Y^1_{nn'},Y^2_{nn'} it is multiplication by h·ω̂-E_n1_{n∈ℒ}±E_{n'}1_{n'∈ℒ} (+ for Y^1). So all multipliers are of the form (5.2), except h=0 in the vectors on 𝒥, h=0 in the block 𝒥𝒥, and h=k=0, n=n' in the ℒℒ-block of Y^1. 𝖯*:=𝖯 without these last two kinds of coefficients.
**Lemma 2.** (a) For r=𝖯r there is exactly one pair y=𝖯y with y_n(e_n)=0 (n∈𝒥), ν', such that (k·ω̂-Λ̂-𝖳)y+P_0ν'=r; ν'_n=r_n(e_n), and y=∂̂^{-1}r'+∂̂^{-1}𝖳∂̂^{-1}r', where r':= r without its h=0 part on 𝒥, ∂̂:=k·ω̂-Λ̂. ‖y‖_{s,μ_m}≤Γ_m‖r‖_{s,μ_m} for all s≤s⁰.
(b) For Z=𝖯*Z there is exactly one Y=𝖯*Y with 𝔻Y:=∂Y-(Λ̂+𝖳)Y+Y~(Λ̂+𝖳)=Z; ‖Y‖_{s,μ_m}≤Γ_m‖Z‖_{s,μ_m}. If Z^⊤=Z, then Y∈𝔤. The same bounds hold for a single row or column with index in ℒ.
*Proof.* Write y_n=ζ_ng_n, Ŷ:=ζ^#∘Y∘ζ on the 𝒥-indices (i.e. use the index h). 𝖳 becomes ½T(1+#), it preserves {h,-h}, and on 𝒥 the multiplier h·ω̂ is odd in h. (a) (1+#)g is even, its quotient by h·ω̂ is odd, and 1+# annihilates odd functions; so 𝖳∂̂^{-1}𝖳=0 and the formula follows.
(b) Let 𝔞Y:=𝔻_Λ^{-1}(𝖳Y), 𝔟Y:=𝔻_Λ^{-1}(Y~𝖳); the equation is Y=X+(𝔞-𝔟)Y, X:=𝔻_Λ^{-1}Z. In the index h: Y~𝖳=F(1+#), F=½(Ŷ^1-Ŷ^2)T: both parts are equal, the multipliers of both parts are equal for n'∈𝒥, so (𝔟Y)^1=(𝔟Y)^2 and 𝔟²=0. 𝖳Y has the parts P, P^# with P=½T(Ŷ^1+Ŷ^{2#}); the multiplier of part 2 at h is minus that of part 1 at -h (n∈𝒥); so (𝔞Y)^2=-((𝔞Y)^1)^# and 𝔞²=0.
Block ℒℒ: 𝔞=𝔟=0. Block ℒ𝒥: 𝔞=0. Block 𝒥ℒ: 𝔟=0. Block 𝒥𝒥: 𝔞𝔟𝔞=0, since 𝔟𝔞Y has the equal parts F/(h·ω̂) with F=½((𝔞Y)^1+((𝔞Y)^1)^#)T even, so they are odd; 𝔟𝔞𝔟=0, since for equal parts H,H of 𝔟Y the operator 𝔞 has P=½T(H+H^#) even, so again equal parts. Hence (𝔞-𝔟)³=𝔟𝔞𝔟-𝔞𝔟𝔞=0, Y=Σ_{i≤2}(𝔞-𝔟)^iX, and ‖Y‖≤(4/γ_m)(1+8/γ_m)²‖Z‖≤Γ_m‖Z‖.
If Z=Z^⊤, then -Y~^⊤ is also a solution ((3.1),(3.2)); by uniqueness Y^⊤=-Y~. Rows n∈ℒ: only 𝔟 acts, on the same row. ∎
===== END OF PART 2/4 =====

===== BLIND-F.md, PART 3/4 =====
**5.3 The torus.** We look for y=𝖯y, y_n(e_n)=0 (n∈𝒥), and ν=(ν'_n/a_n)_{n∈𝒥} with 𝖯[W^⊤𝓕_m(U^{(0)}+Wy,ω^{(0)}+ν)]=0. By (3.4) and (3.3) (W^⊤(k·ν)W=k·ν+W^⊤∂_νW) this is
  (5.3) (k·ω^{(0)}-Λ^{(0)}-𝖳)y+P_0ν'=𝖯𝒢(y,ν'),
  𝒢:=-W^⊤e^{(0)}+ℛ^{(0)}y-{(W^⊤-1)(k·ν)U^{(0)}+(k·ν)(U^{(0)}-ζa)}-(k·ν)y-W^⊤(∂_νW)y+W^⊤𝒩l_{U^{(0)}}(Wy).
By Lemma 2(a) (ω̂=ω^{(0)}) (5.3) is a fixed point equation X=𝓛𝖯𝒢(X), X=(y,ν'), |X|:=max(Γ_m^{-1}‖y‖_{s¹,μ_m},‖P_0ν'‖_{s¹,μ_m}), |𝓛𝖯r|≤‖r‖_{s¹}. On the ball |X|≤4q_e:
 – |ν_l|≤|a_l|^{-1}e^{-s¹_l}‖P_0ν'‖, so |ν_l|≤6a^{1/2} for new l (e^{-s¹_l}=a^{7/64}) and |ν_l|≤6a^{3/2}/b for old l;
 – ‖W^⊤e^{(0)}‖≤q_e; ‖ℛ^{(0)}y‖≤a^{3/4}Γ_m4q_e;
 – {…}: by (3.10) ≤[‖W^⊤-1‖(1+⟨⟨U^{(0)}-ζa⟩⟩)+⟨⟨U^{(0)}-ζa⟩⟩]‖P_0ν'‖≤(1/50)·4q_e (this is where the smallness of W-1 and of the seminorm is needed: *relative* to the amplitudes);
 – ‖(k·ν)y‖≤R_m^Cmax|ν_l|Γ_m4q_e (|k|_1≤R_m^C on 𝔗_m); ‖∂_νW‖_{s¹}≤R_mmax_{l∈𝒥'}|ν_l| (W does not depend on the new angles; (3.8)); ‖W^⊤𝒩l(Wy)‖≤R_m^C(4Γ_mq_e)².
By (4.1) the sum is ≤2q_e, and the Lipschitz constant is ≤1/2. So there is a unique solution; it is holomorphic on 𝒪_m (uniform limit of the Picard iterates from X=0), real for real p, and
  (5.4) ‖y‖_{s¹}≤4Γ_mq_e≤a^{1.39}, |ν_l|≤6a^{1/2} (l∈S^(m)), |ν_l|≤6a^{3/2}/b (l∈𝒥').
*Definition:* U_m:=U^{(0)}+Wy, ω_m:=ω^{(0)}+ν, e_m:=𝓕_m(U_m,ω_m). W^⊤e_m=-(1-𝖯)𝒢(y,ν'), so by (4.2) and (W^⊤)^{-1}=W~: ‖e_m‖_{s²}≤a^{J+4}. (a) of S(m) holds.
*Seminorm:* by (3.10) ⟨⟨Wy⟩⟩_{s²}≤R_m^Ca^{-1}‖Wy‖_{s¹}≤a^{0.3}; with 5.1(iii): ⟨⟨U_m-ζa⟩⟩_{s²}≤Σ_{i<m}a_i^{1/8}+½a_m^{1/8}. Also ‖U_m-U_{m-1}‖_{s¹}≤2‖y_0‖+2‖y‖≤a^{3/4}. This gives (c) for U_m.

**5.4 Reducibility.** Let Λ̂:=diag(ω_m,E|_ℒ). From 5.1(i): W^⊤∘(k·ω_m-𝖪_m)∘W=k·ω_m-Λ̂-𝖳-ℛ'',
  (5.5) ℛ'':=ℛ^{(0)}-diag(ν)_𝒥-W^⊤∂_νW+W^⊤(𝖲(U_m)-𝖲(U^{(0)}))W,  ‖ℛ''‖_{s¹}≤7a^{1/2}, ℛ'' symmetric
(diag(ν) has D_*=0,k=0; the last term is ≤R_m^Ca^{1.39}). For Y∈𝔤 put 𝖪'':=Λ̂+𝖳+ℛ'' and define 𝒬(Y) by
  (5.6) (e^Y)^⊤∘(k·ω_m-𝖪'')∘e^Y=k·ω_m-Λ̂-𝖳+𝔻Y-ℛ''-𝒬(Y), i.e. 𝒬(Y)=-[e^{-Y~}∂e^Y-∂Y]+[e^{-Y~}𝖪''e^Y-𝖪''-(Λ̂+𝖳)Y+Y~(Λ̂+𝖳)].
Every term of the series of 𝒬(Y) has at least two factors from {Y,∂Y,ℛ''}, at least one of them Y; Λ̂ is a bounded diagonal multiplier, ‖∂Y‖≤R_m^C‖Y‖ if Y=𝖯Y. So ‖𝒬(Y)‖≤R_m^C‖Y‖(‖Y‖+‖ℛ''‖), similarly for differences. By Lemma 2(b) (ω̂=ω_m) and (4.1) Y=𝔻^{-1}𝖯*(ℛ''+𝒬(Y)) has a unique solution with ‖Y‖_{s¹}≤a^{1/3}
(contraction constant ≤R_m^CΓ_m²a^{1/2}≤a^{1/4}; the iteration stays in 𝔤, because for Y∈𝔤 (5.6) and (3.3) show that 𝒬(Y) is symmetric). It is holomorphic and real for real p. Put G:=ℛ''+𝒬(Y), ‖G‖_{s¹}≤8a^{1/2}, and
  W_m:=We^Y∈𝔊, Ω_{m,n}:=E_n+G^1_{nn}(0) (n∈ℒ), M^1_{nn'}:=G^1_{nn'}(e_n-e_{n'}), M^2_{nn'}:=G^2_{nn'}(e_n+e_{n'}) (n,n'∈𝒥; real symmetric matrices), T_m:=T_{m-1}⊕0+M^1+M^2.
Then W_m^⊤∘(k·ω_m-𝖪_m)∘W_m=k·ω_m-Λ̂-𝖳-(1-𝖯*)G. (1-𝖯*)G consists of (1-𝖯)G, of the diagonal (Ω_{m,n}-E_n)_{n∈ℒ} and of ζ∘(M^1+M^2#)∘ζ^#=𝖳(M^1+M^2)+½ζ∘M^-(1-#)∘ζ^#, M^-:=M^1-M^2. So (b) holds with
  (5.7) ℛ_m=(1-𝖯)G+½ζ∘M^-(1-#)∘ζ^#,  ‖(1-𝖯)G‖_{s²}≤a^{J+5} by (4.2).
It remains to bound M^-. (M^- must vanish up to the error, because the torus has the 𝒥 zero modes ∂_{θ_i}U; this replaces a counterterm. Lowest order: M^1_{nn'}=2λA_{nn'}a_na_{n'}=M^2_{nn'} for n≠n', M^1_{nn}=2λΣ_lA_{nl}a_l²-ν_n=λA_{nn}a_n²=M^2_{nn}.)

**5.5 M^- is negligible.** Let η^i:=W_m^⊤∂_{θ_i}U_m, i∈𝒥; since W_m^⊤W_m~=1, ∂_{θ_i}U_m=W_m~η^i. Applying ~ to (b) and using (3.2),(3.5): (k·ω_m-Λ_m-𝖬~-((1-𝖯)G)~)η^i=W_m~^⊤∂_{θ_i}e_m with 𝖬:=𝖳+ζ∘(M^1+M^2#)∘ζ^#. Take the coefficient (n,e_n), n∈𝒥 (h=0): k·ω_m-Λ_m vanishes, 𝖳~ becomes ½T_{m-1}(1-#), which vanishes at h=0, and there remains
  (5.8) -M^-𝖤=𝖧, 𝖤_{ni}:=η^i_n(e_n), 𝖧_{ni}:=[W_m~^⊤∂_{θ_i}e_m+((1-𝖯)G)~η^i]_n(e_n).
For matrices over 𝒥 use |X|_w:=sup_iΣ_n|X_{ni}|w_{ni}, w_{ni}:=exp(s_n-s_i+μ_m|x_n-x_i|), s:=s³; w_{ni}w_{ij}≥w_{nj}, so |XX'|_w≤|X|_w|X'|_w. With f:=U_m-ζa: ∂_{θ_i}U_m=-ia_iζ_ie_i+∂_{θ_i}f, and all coefficients of ∂_{θ_i}U_m have i∈supp k. Hence 𝖤=(1+𝖷)diag(-ia_i) with
 |𝖷|_w≤‖W_m-1‖_{s³}+(1+‖W_m-1‖_{s³})⟨⟨f⟩⟩_{s³}≤1/100   (the column version of the seminorm; it contains exactly the factor |k_i||a_i|^{-1}e^{-s_i}),
so M^-=-𝖧diag(-ia_i)^{-1}(1+𝖷)^{-1}. With ‖∂_{θ_i}e_m‖_{s³}≤R_m‖e_m‖_{s²} and Σ_nΣ_k|η^i_n(k)|e^{⟨s,|k|⟩+μD({n,i}∪supp k)}≤4|a_i|e^{s_i}: |𝖧diag(a)^{-1}|_w≤R_m^Ca^{-1}a^{J+4}+4a^{J+5}≤a^{J+2.9}. So |M^-|_w≤a^{J+2.8}.
As M^- is symmetric and e^{2s_i}≤a^{-1/4}, the norm of ½ζ∘M^-(1-#)∘ζ^# is ≤2e^{2max s}|M^-|_w≤a^{J+2}. Therefore ‖ℛ_m‖_m≤a^J: (b) is proved.
Moreover ‖𝖳(M^1+M^2)‖≤3‖G‖+a^{J+2}≤a^{1/4} (for n=n' use |M^1_{nn}|≤|M^2_{nn}|+|M^-_{nn}|, because 𝖳(M)^2_{nn} carries the weight e^{2s_n}), and ‖W_m-1‖≤‖W-1‖+3‖Y‖≤Σ_{i≤m}a_i^{1/4}. With 5.3: (c) is proved.

**5.6 Frequencies and distant modes: zero widths.** The bounds above lose powers of b (Γ_m) and of a (widths). For (d),(e) sharper bounds are needed; they come from the same fixed point. Recall |||y|||=sup_nΣ_k|y_n(k)|exp(½D({n}∪supp k)); let D_m(n,k):=max_{p∈{n}∪supp k}dist(x_p,{x_l: l∈S^(m)}), D_1:=120log(1/b), and
  ‖y‖_c:=sup_nΣ_k|y_n(k)|exp(Σ_{j<m}s¹_j|k^{(j)}|_1+½D({n}∪supp k)+½min(D_m(n,k),D_1))   (new width 0).
Since min(D_m,D_1) increases by at most D(F) if a connected set F is added: ‖Ty‖_c≤‖T‖_{s¹,μ_m}‖y‖_c, and 𝒞 obeys (3.7) with one factor in ‖·‖_c, the others in ‖·‖_{s̃,μ_m}, s̃:=(s¹_j (j<m),0). In the same way ‖(k·ν)f‖_c≤⟨⟨f⟩⟩_{s¹,μ_m}‖P_0ν'‖_c. For |||·||| the same holds (with 0 instead of s̃). Note ‖y_0‖_c, ‖y_0‖_{s̃},|||y_0|||≤1.6a.
*Step 1.* By (5.1), ‖W^⊤e^{(0)}‖_c≤R_m^Ca²+b^{-60}·4a^6≤q_c:=R_m^{C_8}a² (every term of W^⊤𝒩l_{U_{m-1}}(Wy_0) contains at least two factors y_0; no smallness of U_{m-1} is used). The estimates of 5.3 can be repeated for the Picard iterates (which start at 0) with ‖·‖_c for one factor and the bounds of 5.3 for the others: ‖ℛ^{(0)}y‖_c≤a^{3/4}‖y‖_c, ‖{…}‖_c≤(1/50)‖P_0ν'‖_c, ‖(k·ν)y+W^⊤(∂_νW)y‖_c≤R_m^Ca^{1/2}‖y‖_c, ‖W^⊤𝒩l_{U^{(0)}}(Wy)‖_c≤R_m^Ca^{1.39}‖y‖_c, and Lemma 2 holds in ‖·‖_c and in |||·||| with the same proof. Hence ‖P_0ν'‖_c≤4q_c, ‖y‖_c≤4Γ_mq_c. *For m=1* (b=a, W=1, U_0=0) W^⊤e^{(0)} is cubic in y_0, so all this holds with q_c:=R_1^{C_8}a³; as Γ_1 is a power of R_1, (5.9) follows at once.
*Step 2 (m≥2; without the loss Γ_m).* First, |||W^⊤𝒩l_{U_{m-1}}(Wy_0)|||≤R_m^Cba²: the cubic term is ≤R_m^Ca³. In the quadratic terms a component (U_{m-1})_n occurs, connected with a site of S^(m) by the other factors. If n∈Out_{m-1}, then |||(U_{m-1})_n|||≤3b by S(m-1)(d). If n∉Out_{m-1}, then dist(x_n,{x_l:l∈S^(m)})≥R_{m-1}/2, and the decay of A, W (rate ≥1, only ½ is used by |||·|||) makes the term tiny. So |||W^⊤e^{(0)}|||≤R_m^Cba².
 Next decompose y=∂̂^{-1}(1+𝖳∂̂^{-1})(𝖯𝒢)' (Lemma 2(a)) into good and bad h (𝖳 preserves this). *Bad h:* either {n}∪supp k contains a mode of S_{≤m-2}, then D_m≥R_{m-1}/2≥D_1, and the weight gives a gain e^{-D_1/2}=b^{60}; or |k^{(m-1)}|_1≥M_0, gain e^{-s¹_{m-1}M_0}≤b^{58} (s¹_{m-1}=(15/256)log(1/b)). So |||y_{bad}|||≤b^{58}4Γ_mq_c≤b^{40}a².
 *Good h:* divisors ≥R_m^{-C}, so |||y_{good}|||≤R_m^C|||𝒢|||. And |||𝒢|||≤R_m^Cba²+a^{3/4}·4Γ_mq_c+(1/50)|||P_0ν'|||+R_m^Ca^{1/2}Γ_mq_c+R_m^Ca^{1.39}Γ_mq_c, while |||P_0ν'|||=max|ν'_l|≤|||𝒢|||. Hence
  (5.9) |||y|||≤R_m^Cba², |ν'_l|≤R_m^Cba² for all l∈𝒥; |ν_l|=|ν'_l|/|a_l|≤R_m^Ca² for l∈𝒥' (|a_l|≥0.7b).   This is (e), first line.
*Step 3 (new frequencies).* Put z:=y_0+y, so U_m=U_{m-1}+Wz, |||z|||≤2a. Expand W^⊤e_m by (3.4) at U_{m-1} instead of U^{(0)} and take the coefficient (n,e_n), n∈S^(m). There W^⊤e_m vanishes (it is (1-𝖯)(…)); terms without new angles (W^⊤𝓕_m(U_{m-1},ω^{(0)}), W^⊤(k·ν)U_{m-1}) vanish; k·ω^{(0)}-Λ^{(0)} and 𝖳 vanish; W^⊤(k·ν)Wz=(k·ν)z+W^⊤(∂_νW)z, and z_n(e_n)=a_n. So
  (5.10) ν_na_n=[W^⊤𝒩l_{U_{m-1}}(Wz)]_n(e_n)-[W^⊤(∂_νW)z]_n(e_n)+O(a^6)   (O(a^6): ℛ_{m-1}z and tiny terms).
 The row n of W^⊤∂_νW is ≤R_m^Cb^{1/4}max_{l∈𝒥'}|ν_l|≤R_m^Cb^{1/4}a² (5.1: rows of W-1 with index in S^(m)); so the second term is ≤R_m^Cb^{1/4}a³. In the first: quadratic terms with y are ≤R_m^Cb·a·ba² (|||(U_{m-1})_{n'}|||≤3b near x_n, as in Step 2), cubic terms with y ≤R_m^Ca²·ba²;
 the quadratic terms in y_0,y_0 have Σ_{l∈S^(m)}|k_l| even and do not contribute at k=e_n; in the cubic term in y_0 replacing W^⊤ and W by 1 costs R_m^Cb^{1/4}a³ (rows/columns of W-1 with index in S^(m)); finally λ𝒞(y_0,y_0,y_0^#)_n(e_n)=λΣ_{e_{l_1}+e_{l_2}-e_{l_3}=e_n}A_{nl_1l_2l_3}a_{l_1}a_{l_2}a_{l_3}=λa_n(2Σ_{l∈S^(m)}A_{nl}a_l²-A_{nn}a_n²).
 As ω_{m,n}=Ω_{m-1,n}+ν_n: (e), second line (error R_m^Cb^{1/4}a²≤b^{1/6}a²; for m=1: ≤R_1^Ca³).
*Step 4 (normal frequencies).* Let n∈ℒ. The rows and columns n of W-1, ℛ_{m-1}, ∂_νW, diag(ν)_𝒥 vanish, so the row n of ℛ'' is that of 𝖲(U_m)W, and ℛ''^1_{nn}(0)=𝖲(U_m)^1_{nn}(0)=2λΣ_{n_1,n_2}A_{nnn_1n_2}Σ_kU_{m,n_1}(k)U_{m,n_2}(k). By (2.2) and the decay of A only n_1,n_2∈S^(m)∪S^(m+1) with |x_{n_i}-x_n|≤R_m/4 count up to tiny terms; for these |x_{n_i}|_∞≥R_m/2, by (5.0) the components n_i of U_{m-1} and (W-1)z are tiny,
 so (U_m)_{n_i}=a_{n_i}ζ_{n_i}1_{n_i∈S^(m)}+y_{n_i}+tiny. By (5.9) ℛ''^1_{nn}(0)=2λΣ_{l∈S^(m)}A_{nl}a_l²+O(R_m^Cba³), and (same argument) the row n and the column n of ℛ'' have |||·|||-norm ≤R_m^Ca² [at zero width; n fixed]. Every term of 𝒬(Y) has ≥2 factors, the row n of 𝒬(Y) is ≤R_m^C(|||Y_{n·}|||+|||ℛ''_{n·}|||)·a^{1/3}, and |||Y_{n·}|||≤Γ_m|||G_{n·}||| (Lemma 2, rows); so |||G_{n·}|||,|||G_{·n}|||≤R_m^Ca².
 In 𝒬(Y)_{nn} the first factor has row n, the last column n: |𝒬(Y)^1_{nn}(0)|≤R_m^CΓ_m²a^4≤a^{3.5}. This gives (e), third line.
*Step 5 ((d)).* Let n∈Out_m. If n∈S^(m), then by (5.0) (U_{m-1})_n and the row and column n of W-1 are tiny; if n∈S^(m+1), they vanish. So |||(U_m)_n|||≤|||y_0|||+2|||y|||+tiny≤3a, and the rows and columns n of W_m-1=(W-1)e^Y+(e^Y-1) are ≤tiny+2‖Y‖≤a^{1/4}. So (d) holds, and **S(m) is proved** (widths: s⁴=s^{(m)}). ∎

**5.7 Remark (what is used of τ and V).** S(m) uses: V|_{Λ_{m+1}} (through E_n,ψ_n, n∈S_{≤m+1}, and 𝖡^{[m]}), τ|_{S≤m}, the conditions 𝖦_1,…,𝖦_m and (M)_2,…,(M)_m. No condition on τ|_{S^(m)} is made in stage m; (M)_{m+1} restricts it in the next stage.

## 6. The measure of the parameters

ℙ⊗μ, μ:= product Lebesgue measure on [1,2]^{ℕ×ℕ} (index n=(i,ι); only ι≤|S^(i)| matters; so the vectors h,c are fixed integer vectors, independent of the cell).

**6.1 Counting.** For m≥2 the number of pairs (h,c) in (M)_m is ≤a_{m-1}^{-1/3}. *Proof.* Σ_{j<m}σ_j|h^{(j)}|_1≤Q'_m gives |h^{(j)}|_1≤K_j:=128(J+6)A^{β(m-j)}(m-j)(m-j+1). With N_j:=|B_{j-1}∪B_j|≥|S^(j)|, h^{(j)} has at most min((2N_j+1)^{K_j},(2K_j+1)^{N_j}) values. If (m-j+1)²≤R_j^{β/2}, the logarithm of the first is ≤C(R_m/R_j)^βR_j^{β/2}log R_j≤CR_m^βR_j^{-β/4}; the sum over these j is ≤CL^{-β/4}R_m^β. Otherwise R_j<(m+1)^{4/β}, and the logarithm of the second is ≤CR_j^d(m+1)≤C(m+1)^{1+4d/β}; the sum over these j is ≤L^{-β/4}R_m^β for large L. Since R_m^β=2A^βlog(1/a_{m-1}), #h≤a_{m-1}^{-1/4}; #c≤R_m^C. ∎

[6.2–6.4 follow at the top of part 4; the split is only for length.]
===== END OF PART 3/4 =====

===== BLIND-F.md, PART 4/4 (6.2 to the end) =====
**6.2 Lipschitz constants.** (L) Let f be holomorphic on 𝒪_q, |f|≤B, and let p,p'∈Π_q (same cell) differ in one coordinate only, by δ. Then |f(p)-f(p')|≤(4B/h)|δ| with h=h_q for V_x and for τ_l, l∈S_{≤q-1}, and h=½ for τ_l, l∈S^(q). [|δ|<h/2: Cauchy's estimate in the disc of radius h about p; |δ|≥h/2: trivial. The segment between p and p' need not belong to 𝒪_q.]
Let m≥2; ω̂_n:=ω_{m-1,n} (n∈S_{≤m-1}), Ω_{m-1,n} (n∈S^(m)), E_n (n∈S^(m+1)); r_n:=ω̂_n-E_n. For n∈S^(i), i≤m:
  r_n=(Ω_{i-1,n}-E_n)+(ω_{i,n}-Ω_{i-1,n})+Σ_{q=i+1}^{m-1}(ω_{q,n}-ω_{q-1,n})   (only the first term if i=m),
where by (e) the terms are holomorphic on 𝒪_{i-1},𝒪_i,𝒪_q and bounded by R_i^Ca_{i-1}², R_i^Ca_i², R_q^Ca_q². As h_1=R_1^{-C}, h_q=a_{q-1}^6≥a_q^{0.03}, (L) gives for two points of Π_{m-1} (and V∈𝖦_m):
 (6.1) the Lipschitz constant of r_n with respect to V_x is ≤a_{i-1}^{3/2} (a_0=a_1), n∈S^(i).
 (6.2) Let l∈S^(j), j≤m-1, and μ_n:=λ(2Σ_{l'∈S^(j)}A_{nl'}a_{l'}²-A_{nn}a_n²) for n∈S^(j), μ_n:=2λΣ_{l'∈S^(j)}A_{nl'}a_{l'}² for n∈S^(j+1), μ_n:=0 otherwise. The Lipschitz constant of r_n-μ_n with respect to τ_l is ≤9a_j²a_{j-1}^{1/6} (i=j), ≤9a_j³ (i=j+1), ≤R_j^Ca_j² (i<j), ≤a_{i-1}^{3/2} (i≥j+2), n∈S^(i).
[Stages <j do not depend on τ_l. In stage j τ_l is a new action: h=½ and (e). In stages q>j: ≤4R_q^Ca_q²/h_q≤a_q^{3/2}≤a_j^{300}.]

**6.3 One condition.** Fix m≥2 and (h,c), ĥ:=(h,c)∈Z^{S≤m+1}, g:=Σĥ_nω̂_n. w_1:=1, w_{i+1}:=w_ia_i^{1/16}; let j≤m-1 maximize |h^{(i)}|_1w_i, i≤m-1. κ:=|h^{(j)}|_∞≥1, N:=N_j≤R_j^C. Then
  (6.3) |h^{(i)}|_1≤Nκa_{j-1}^{1/16} (i<j), |h^{(j)}|_1≤Nκ, |h^{(i)}|_1≤Nκa_{i-1}^{-1/15} (j<i≤m-1), |c|_1≤M+2.
𝔅:= set of (V,τ) with V∈𝖦_1∩…∩𝖦_m, restriction to stage m-1 in Π_{m-1}, and |g|<γ_m. For x∈B_{j-1}∪B_j let D_x:=Σ_nĥ_nψ_n(x)² (only n∈S^(j-1)∪S^(j)∪S^(j+1) contribute; D_x depends only on V).
*Case A: 𝔅_x:=𝔅∩{|D_x|≥κ/(4N)}.* Fix the cell and all variables except V_x; V_x runs in an interval I. By Lemma 1 (at a point of 𝖦_j in the cell; the cubes are smaller than r'_j) E_n,ψ_n, n∈S^(j-1..j+1), are holomorphic along I with derivatives ≤R_j^C; other E_n do not depend on V_x. On an interval I'⊂I of length a_j^{1/4} D_x varies by ≤R_j^Cκa_j^{1/4-1/15}≤κ/(100N). So for two points p,p' of 𝔅_x with V_x,V'_x∈I', by Lemma 1(d), (6.1), (6.3) and (★)
 |g(p)-g(p')|≥|V_x-V'_x|·[κ/(5N)-Σ_{|i-j|≤1}|ĥ^{(i)}|_1e^{-ℓ_{i-1}}-Σ_{i≤m}|ĥ^{(i)}|_1a_{i-1}^{3/2}]≥|V_x-V'_x|κ/(8N)   (for j=1 read e^{-ℓ_1},a_1 for the index i-1=0),
while |g(p)-g(p')|<2γ_m. So V_x lies in a set of length ≤16Nγ_m in each I'; there are ≤R_m^Ca_j^{-1/4} intervals I' in all cells together, and V_x has a density ≤D_0: (ℙ⊗μ)(𝔅_x)≤R_m^Cγ_ma_{m-1}^{-1/4}.
*Case B: 𝔅':=𝔅∖∪_x𝔅_x.* Let n_0∈S^(j), |h_{n_0}|=κ. Fix V and all τ_l, l≠n_0. For two points of 𝔅' with τ_{n_0}-τ'_{n_0}=δ:
 g(p)-g(p')=λa_j²δ[2Σ_xψ_{n_0}(x)²D'_x-h_{n_0}Σ_xψ_{n_0}(x)^4]+Σ_nĥ_n[(r_n-μ_n)(p)-(r_n-μ_n)(p')],  D'_x:=D_x-Σ_{n∈S^(j-1)}h_nψ_n(x)²
(A_{nn_0}=Σ_xψ_n²ψ_{n_0}², a_{n_0}²=a_j²τ_{n_0}). ψ_{n_0} is supported in B_{j-1}∪B_j, so Σ_xψ_{n_0}^4≥1/N (Cauchy–Schwarz), and |D'_x|≤κ/(4N)+Nκa_{j-1}^{1/16}; so |[…]|≥κ/N-κ/(2N)-2Nκa_{j-1}^{1/16}≥κ/(3N). By (6.2),(6.3) the last sum is
≤|δ|{Nκ(9a_j²a_{j-1}^{1/6}+9a_j³a_j^{-1/15}+R_j^Ca_j²a_{j-1}^{1/16}+Σ_{i≥j+2}a_{i-1}^{3/2-1/15})+(M+2)(9a_j³+a_{j+1}^{3/2})}≤|λ||δ|a_j²κ/(12N) by (★). So 2γ_m>|λ||δ|a_j²κ/(4N): (ℙ⊗μ)(𝔅')≤R_m^Cγ_ma_{m-1}^{-2}.
Here λ≠0 is used, and the cubic (self-)interaction: -h_{n_0}Σψ_{n_0}^4 is what remains if the V-derivatives vanish. Altogether (ℙ⊗μ)(𝔅)≤R_m^Cγ_ma_{m-1}^{-2}=R_m^Ca_{m-1}^2.

**6.4 Result.** Let T_V:= set of τ∈[1,2]^S for which (M)_m holds for all m≥2. By 6.1 and 6.3 (first violated condition) (ℙ⊗μ){V∈Ω_L, τ∉T_V}≤Σ_{m≥2}R_m^Ca_{m-1}^{2-1/3}≤Σ_{m≥2}a_{m-1}≤2a_1. By Fubini and Chebyshev ℙ{V∈Ω_L: μ(T_V^c)>L^{-1/2}}≤2a_1L^{1/2}; with ℙ(Ω_L^c)≤CL^{-2} (2.1) and Borel–Cantelli over L=2^i:
*for almost every V and all sufficiently large L=2^i: V∈Ω_L=∩𝖦_m and T_V has measure ≥1-L^{-1/2}.*

## 7. The limit; proof of (ii)–(v)

Fix V in the set of full measure of 6.4 and of (P2)–(P4), L=2^i large, τ∈T_V, ρ_n=τ_nρ_n^0=a_n². S(m) holds for all m at the parameters (V|_{Λ_{m+1}},τ|_{S≤m}). A function on T^{S≤m} is read as a function on T^S.

**7.1 Limit and equation.** By (e) ω_n:=lim_mω_{m,n} exists, and with (4.3)
  (7.1) |ω_{m,n}-ω_n|≤R_{m+1}^Ca_{m+1}² (n∈S_{≤m}), |ω_n-E_n|≤a_{i-1}^{3/2} for n∈S^(i) (a_0=a_1); so |ω_n-E_n|≤exp(-R_{i-1}^β/2) for n∈S^(i), i≥1.
By (c) U(θ):=lim_mΣ_{n∈S_{≤m+1}}(U_m)_n(θ)ψ_n converges in ℓ²(Z^d) uniformly on T^S (‖U_m-U_{m-1}‖_m≤a_m^{3/4}, number of components ≤R_m^C). So U:T^S→ℓ²(Z^d) is continuous. Let U_n(θ)=⟨ψ_n,U(θ)⟩=Σ_kU_n(k)e^{-ik·θ}, sum over finitely supported k, absolutely convergent.
*Equation.* u_m(t):=Σ_n(U_m)_n(θ+tω_m)ψ_n. By 3.2, S(m)(a) and Lemma 1(c), i∂_tu_m=Hu_m+λ|u_m|²u_m+E_m(t), where E_m consists of: e_m (≤R_m^Ca_m^J); 𝖡-couplings of S^(m+1) to the other modes and of S_{≤m} to S^(m+2): (≤R_{m+1}^Ce^{-2ℓ_{m-1}}, using |x_n-x_{n'}|≥R_m/2 for S^(m+1)–S^(m-1)); components of |u_m|²u_m in S^(m+2): they need one factor from S^(m+1), |(U_m)_n|≤3a_m by (d): ≤R_{m+2}^Ca_m.
[ψ_{n'}, n'∈S^(m+2), overlaps only with n∈S^(m+1) among n∈S_{≤m+1}.] So sup_t‖E_m(t)‖→0. By (7.1), and since ‖∂_{θ_l}U_m‖_∞≤R_m^C, u_m(t)→u(t):=U(θ+tω) in ℓ², uniformly for |t|≤t_0. Passing to the limit in u_m(t)=u_m(0)-i∫_0^t(Hu_m+λ|u_m|²u_m+E_m)ds we get (1) in integrated form; H is bounded and u is continuous, so u∈C^1(R;ℓ²) solves (1) for every θ.

**7.2 Independence.** Let 0≠k∈Z^S finitely supported. For large m supp k⊂S_{≤m-1} and Σ_{j<m}σ_j|k^{(j)}|_1≤|k|_1max{s_j^0: k^{(j)}≠0}≤Q'_m (σ_j≤s_j^0 for every m, Q'_m→∞). (M)_m with h=k, c=0 and (7.1): |k·ω|≥a_{m-1}^4-|k|_1R_m^Ca_m^2≥½a_{m-1}^4>0. With (7.1), (iii) is proved.

**7.3 U is injective, homeomorphism.** f:=U-Σ_{n∈S}a_ne^{-iθ_n}ψ_n, f_n its components. By (c) and Fatou (coefficientwise convergence)
  (7.2) sup_nΣ_{l∈S}Σ_k|k_l||f_n(k)||a_l|^{-1}≤1/400 and sup_lΣ_nΣ_k|k_l||f_n(k)||a_l|^{-1}≤1/400.
Let U(θ)=U(θ̃), X_n:=a_n|e^{-iθ_n}-e^{-iθ̃_n}|≤2a_n≤4a_1. From |e^{-ik·θ}-e^{-ik·θ̃}|≤Σ_l|k_l||e^{-iθ_l}-e^{-iθ̃_l}|: X_n=|f_n(θ)-f_n(θ̃)|≤Σ_kΣ_l|f_n(k)||k_l||a_l|^{-1}X_l≤(1/400)sup_lX_l for all n, so X=0, θ=θ̃. T^S is compact, so U is a homeomorphism onto U(T^S). With 6.4 this proves (ii).
For given θ, t↦θ+tω is dense in T^S (7.2 and Kronecker's theorem for the finite-dimensional projections, which determine the product topology), so the closure of the orbit is U(T^S), and u is Bohr almost periodic (continuous function on the compact group T^S along a one-parameter subgroup). (iv) is proved.

**7.4 Fourier–Bohr coefficients.** ⟨ψ_n,u(t)⟩=Σ_kU_n(k)e^{-ik·θ}e^{-i(k·ω)t}, absolutely convergent; by 7.2 k·ω=ω_n only for k=e_n. So c_n=U_n(e_n)e^{-iθ_n}, and by (7.2) with l=n, k=e_n: |U_n(e_n)-a_n|=|f_n(e_n)|≤a_n/400. For φ_n, n∈S^(m): the coefficient of ⟨φ_n,u(t)⟩=⟨ψ_n,u⟩+⟨φ_n-ψ_n,u⟩ at ω_n is e^{-iθ_n}[U_n(e_n)+⟨φ_n-ψ_n,Σ_{n'}U_{n'}(e_n)ψ_{n'}⟩], and by the second part of (7.2) (l=n) Σ_{n'≠n}|U_{n'}(e_n)|≤a_n/400. With ‖φ_n-ψ_n‖≤e^{-ℓ_{m-1}} (2.3) the coefficient differs from a_ne^{-iθ_n} by ≤a_n/400+2a_ne^{-ℓ_0}≤a_n/50; a_n=ρ_n^{1/2}.

**7.5 Decay.** For n∈S^(i), i≥2: |(U_{i-1})_n(θ)|≤3a_{i-1}exp(-½(|x_n|_∞-R_{i-1})_+) [(d) in stage i-1, n∈Out_{i-1}; by charge 1 every coefficient has D({n}∪supp k)≥dist(x_n,{x_l:l∈S_{≤i-1}})≥|x_n|_∞-R_{i-1}, and |||·||| contains the weight e^{D/2}]. In stage i: |||U_i-U_{i-1}|||=|||W(y_0+y)|||≤3a_i ((5.9)), later stages: ≤a_{i+1}^{1/2}. So
  (7.3) |U_n(θ)|≤3a_{i-1}exp(-½(|x_n|_∞-R_{i-1})_+)+4a_i for n∈S^(i), i≥2;  ≤4a_1 for i=1.
Let x∈B_m, m≥2. Only n∈S^(m)∪S^(m+1) contribute to U(θ)_x=Σ_nU_n(θ)ψ_n(x), |ψ_n(x)|≤R_{m+1}^Ce^{-5|x-x_n|}; so |U(θ)_x|≤R_{m+1}^C(a_{m-1}e^{-r/2}+a_m), r:=|x|_∞-R_{m-1}>0. Now |x|_∞^β≤R_{m-1}^β+r^β≤R_{m-1}^β+r+1 and |x|_∞≤R_m, hence |U(θ)_x|≤C exp(-|x|_∞^β/3) (the factor R_{m+1}^C is absorbed by e^{-R_{m-1}^β/6}). For x∈B_1: |U(θ)_x|≤R_2^C a_1≤exp(-R_1^β/3).
Since R_{m+1}^Ca_{m-1}≤a_{m-1}^{9/10} (a_0:=a_1), sup_θ‖U(θ)‖≤Σ_{m≥1}a_{m-1}^{1/2}→0 as L→∞. (v) is proved. ∎

## 8. Rereading as a hostile referee

[To stay below 15000 characters I send Section 8 (8.1–8.12) and the log of Section 9 in a separate last message.]
===== END OF PART 4/4 (Section 8 and 9 follow) =====

===== BLIND-F.md, LAST PART (Sections 8 and 9) =====
FINAL VERDICTS: statement TRUE. (i) RECONSTRUCTED; (ii)–(iv) RECONSTRUCTED; (v) RECONSTRUCTED. I know of no open gap.
Note on corrections: while copying I reread everything a second time and corrected one slip. In 5.6 Step 2 the case m=1 (where b=a) was not covered by the general estimate; for m=1 the source term is cubic in y_0, so (5.9) already follows from Step 1. Part 3 as sent contains the correction; Lemmas and constants elsewhere are unchanged.
Not checked by anyone but me; the numerical checks cover only Lemma 2(b) (random matrices) and the first-order formulas (e) (3 sites, 2 excited modes), not the induction itself.
Complete file (53213 characters): /tmp/blind/BLIND-F.md on this machine, and BLIND-F.md in my agent store.

## 8. Rereading as a hostile referee

**8.1 What depends on what.** 𝒵_i,𝒜_i,y_ν: V|_{B_i} (constant on cells). E_n,ψ_n,x_n (n∈S^(i)): V|_{B_{i-1}∪B_i}. 𝖦_m: V|_{Q_m}. All objects of S(m): V|_{Λ_{m+1}}, τ|_{S≤m}. Condition (M)_m: V|_{Λ_{m+1}}, τ|_{S≤m-1}; so in stage m the new actions τ|_{S^(m)} are completely free (analyticity radius ½ in them: this gives the clean twist (e)). The ring j and the mode n_0 in 6.3 depend on h only; D_x and the alternative A/B on V only. S, (ψ_n), T_V depend on V and L. No independence of events is used, only: V_x has a density ≤D_0 given the other V_y, and Fubini.
**8.2 Modes near ∂Λ_m.** They are not modes of H_{Λ_m} and not of H_{B_{m+1}} alone. 𝒵_m (outer boundary of ring m) is diagonalized together with 𝒜_{m+1}; the two remaining couplings (𝒜_m–𝒜_{m+1} across ∂Λ_m; 𝒵_m–𝒵_{m+1} across the whole ring m+1) are ≤e^{-2ℓ_m}. In stage m the modes S^(m) are in *contact* with the excited modes of S^(m-1) (overlapping supports in B_{m-1}); they are normal modes of the torus m-1, their interaction with it is removed by W_{m-1}. So the seminorm ⟨⟨·⟩⟩ is not small of order a_m^{1/8} in the column of a new mode, but of order a_{m-1}^{1/8}; the sum over all stages is still ≤1/400. This is why the rows and columns of W_{m-1}-1 at S^(m) had to be recorded in (d).
**8.3 Small divisors.** Loss: Γ_m=2^9a_{m-1}^{-12} once in the torus, squared in the reducibility; h_m^{-1}=a_{m-1}^{-6} in Lipschitz constants. Gain: powers of a_m=a_{m-1}^{A^β}, A^β≥200. Vectors k: |k^{(m)}|_1≤M=O(A^β) fixed; k^{(j)}, j<m, as far as the width of ring j requires. h=0 on the old torus never needs (M)_m, only Lemma 1(b) (P5). The number of vectors is a_{m-1}^{-1/4}, because Q'_m/σ_j~(R_m/R_j)^β(m-j)², and because for small j the dimension R_j^d (not the norm of h^{(j)}) controls the number. Measure of one condition: R_m^Ca_{m-1}^{4-2}. Resonance h=k-e_n+e_{n'} etc. with h=0, k≠0 in the block 𝒥𝒥 is the normal form 𝖳(T): it is not diagonal in Fourier space, but (𝔞-𝔟)³=0 makes it harmless (Lemma 2; I also checked Lemma 2(b) numerically with random matrices: (𝔞-𝔟)³X=0 and the equation hold to 10^{-15}).
**8.4 Is V-monotonicity needed?** No. If all D_x are small (e.g. h=e_1-e_2 for two sites that hybridize completely), then k·E is stationary in V; then the diagonal part -λh_{n_0}Σψ_{n_0}^4 of the twist moves k·ω with τ_{n_0}. This is the only place where λ≠0 and the cubic form are used for the measure; the slope is ≥c|λ|a_j²/N_j, j≤m-1, and a_{m-1}^4/a_{m-1}^2 is small enough.
**8.5 Smooth dependence on Cantor sets.** Π_m is not an interval in any variable. All Lipschitz bounds between two points of Π_m come from (L) (polydiscs around both points and a trivial bound if they are far apart); for E_n(V) the whole cube of the cell is available (Lemma 1). No Whitney extension is needed.
**8.6 Constants.** Order of choice: ε_0(d,D_0,V_*) [BLIND Lemma 1 with rate 10, and (P2)–(P4)]; A(β); J,M,M_0,M_1; the constants of (P5) for M_1 (they depend on ε,β); C_2,…,C_8 and all C; L_*; finally L≥L(V) for 2.3 (C_V,γ_V,A_0,μ,τ of (P2)–(P4)) and for 6.4. The constants C in (e) are produced in each stage anew from (3.7) and Lemma 1; the hypotheses of the previous stage enter only with a margin R_m^C≤a_{m-1}^{-δ}; so nothing accumulates. Numbers of modes are ≤R_{m+1}^C. The sums Σa_i^{1/8} converge superexponentially.
**8.7 Neglected terms.** In stage m: 𝖡-couplings of S^(m+1), the cubic interaction with S^(m+2). They are not in 𝓕_m, but they appear in 𝓕_{m+1} (terms 𝖡^{[m+1]}-𝖡^{[m]} and 𝒞 on S^(m+2) in 5.1) and tend to 0 in ℓ² (7.1). So the limit solves the full equation on Z^d.
**8.8 All eigenfunctions.** 2.3: (ψ_n) is an orthonormal *basis* of ℓ²(Z^d) (all χ_ν of all rings are used exactly once), and Σ‖ψ_n-φ_n‖²<1 excludes a missing φ_j. Every n∈S has an own angle, action a_n²>0 and frequency; (7.2) shows that the coefficient of the mode n at e^{-iω_nt} is a_n(1+O(1/400)).
**8.9 Black boxes.** (P5): only in (G2),(G3), for cubes and annuli. (P2)–(P4): only in 2.3 (so (ii)–(v) with ψ_n instead of φ_n do not need them). BLIND Lemmas 1, 2 (proved there), BLIND 3.1–3.3 (algebra of #,~,⊤; elementary, rechecked). Numerical check of (e) for 3 sites, 2 excited modes: ω_n-E_n, Ω_3-E_3 agree with the formulas up to O(ρ²).
**8.10 Where a referee may complain (presentation, not gaps, in my opinion).** (α) A is large (A^β≥200), allowed by the statement ("a natural number A=A(β)"). (β) Repeated use of (★) without listing each condition; all are of the two forms stated there. (γ) "Tiny" terms: always D or D_*≥R_{m-1}/4 or a factor e^{-ℓ_{m-1}}, against fixed powers of a_m=exp(-R_m^β/2).
**8.11 List of the conditions on L (uniform in m; b=a_{m-1}, a=a_m=b^{A^β}, b=a for m=1).** (1) R_{m+1}^C≤b^{-δ}≤a^{-δ/200} for finitely many C,δ: (4.1), (5.4), (5.9), (e), 5.4, 6.2, 6.3, 7.5; true because R_{m+1}=A²R_{m-1} and log(1/b)=R_{m-1}^β/2. (2) e^{-ℓ_{m-1}}, exp(-R_m/(16m(m+1))), e^{-R_{m-1}/4}≤b^{60}a^{4J}: tiny terms, 5.6 Steps 2 and 4; true because ℓ_{m-1}/R_m^β=A^{-β}R_{m-1}^{(1-β)/2}→∞. (3) R_{m-1}/2≥D_1=60R_{m-1}^β (5.6). (4) Σ_ia_i^{1/8}≤1/400, R_m^Cb^{1/4}+a^{1/2}≤¼b^{1/8}, a^{0.3}≤½a^{1/8} ((c), 5.1(iii), 5.3). (5) 256(m+1)²≤L^βR_m (1/σ_j≤R_m), (m+1)^{2+4d/β}C≤L^{3β/4}A^{βm} and CA^βL^{-β/4}≤1/16 (6.1). (6) R_m^C≤e^{ℓ_{i_0}}, i_0=max(m-2,1) (Lemma 1). (7) a_1≤L^{-5} (6.4).
**8.12 Numbers in the contraction 5.3 (check).** With q_e=a^{3/2}, Γ_m≤a^{-1/10}: ℛ^{(0)}y: 4a^{0.65}q_e; (k·ν)y: ≤24R_m^Ca^{0.4}q_e; 𝒩l: ≤16R_m^Ca^{1.3}q_e; {…}: 0.08q_e; source: q_e; sum ≤2q_e<4q_e. Reducibility: Γ_m·8a^{1/2}≤a^{1/3}; 𝒬: ≤R_m^Ca^{2/3}, Γ_mR_m^Ca^{2/3}≪a^{1/3}. Widths of ring j<m: s_j^{(m-1)}-4σ_j=½s_j^0(1+1/(m-j)-1/((m-j)(m-j+1)))=s_j^{(m)}; new ring: (8-4)/64=1/16.

## 9. Verdicts and log

**(i): RECONSTRUCTED** (Section 2; even with e^{-ℓ_{m-1}} instead of e^{-ℓ_{m-1}/3}). **(ii)–(iv): RECONSTRUCTED** (Sections 3–7). **(v): RECONSTRUCTED** (7.4, 7.5; with 1/400 resp. 1/50 and the decay exp(-|x|_∞^β/3)).
Scales as in the statement: R_m=A^mL, ℓ_m=R_m^{(1+β)/2}, ρ_n^0=exp(-R_m^β) for n∈S^(m), with A:= any natural number with A^β≥200. Basis: eigenvectors of the compressions of H to 𝒦_m=span(𝒵_{m-1}∪𝒜_m). Nothing is missing, to my knowledge; the statement is true.
Quoted: BLIND Lemma 1 and 2 with the rate 10 instead of 1; BLIND 3.1–3.3 (algebra). Black boxes (P2)–(P5) as in the statement. No web search, no repository, no git, no other agents.
Log (UTC): 17:36 statement saved; design until 18:17 (discarded: norms in the rotated index, which fail because S^(m-1) and S^(m) are in contact; a second KAM phase per stage, which is unnecessary since J≥6A^β); 18:18–18:37 text; 18:35 numerical checks of Lemma 2(b) and of the frequency formulas (e); until 18:39 first rereading; until 18:50 second rereading while copying: one slip corrected (the case m=1 of (5.9): there b=a, and Step 2 of 5.6 would lose a^{1/2}; Step 1 suffices).
===== END OF BLIND-F.md =====
