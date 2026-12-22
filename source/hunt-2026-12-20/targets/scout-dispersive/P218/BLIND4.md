<!-- Blind reconstruction for P218, exact almost-periodic solutions, amplitudes as parameters (blind with one-line hint). Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3c9fa28d-0029-5f4a-91a0-e983477493ce) that saw only
the statement, not our proof; sent in parts, last one 14:17 UTC, 22 December 2026, joined here without changes by the coordinator.
No human has checked this text. -->

BLIND PROOF, FINAL REPORT, PART 1 of 6 (verdicts + BLIND.md, sections 0 and 1). Sent from 14:14 UTC, 22 Dec 2026. No interim state will follow; this is the final.

VERDICTS
- Theorem 1 (F): RECONSTRUCTED
- Theorem 1 (I): RECONSTRUCTED
- Theorem 2: RECONSTRUCTED
No statement was found to be false. The verdicts are my own: I reread the proof twice as a hostile referee and found no gap, but nobody else has checked it. The KAM iteration was not simulated; only identities, exponent inequalities, Lemma 3 (case F) and the rank-one formula were tested numerically. If you compare with the other proof, look first at: Lemma 1(b), Prop. 1(ii), (4.5), section 2.5 (α),(β), and the estimate of T^c in 2.6.
Parts: 1 = sections 0-1; 2 = 2.0-2.1 (normal form); 3 = 2.2-2.3 (twist, scales, induction hypothesis); 4 = 2.4-2.5 (KAM step, new modes); 5 = 2.6-2.7 (measure, limit); 6 = 3-5 (Theorem 2, referee report, log). The complete text of BLIND.md follows.

==================== BLIND.md ====================

# BLIND.md

Started: Tue Dec 22 2026, 13:38 UTC (statements copied word for word at that time). Final version assembled at about 14:13 UTC the same day.

## 0. STATEMENTS (word for word)

SETTING. d >= 1, |x| is the sup norm on Z^d. (ψ_n), n in N, is an orthonormal basis of l^2(Z^d) that consists of real functions, E_n are real numbers with sup |E_n| < infinity, and H is the self-adjoint operator with Hψ_n = E_n ψ_n. There are constants μ, A_0, C, c > 0 and, for each integer r >= 1, constants γ_r > 0, τ_r < infinity such that
 (P1) every n has a centre x_n in Z^d with |ψ_n(x_n)|^2 >= c (1+|x_n|)^{-d-1};
 (P2) #{n : |x_n - x| <= j} <= C (1+|x|)^{2d+1} (1+j)^{2d+1} for all x in Z^d, j >= 0;
 (P3) |ψ_n(y)| <= C (1+|x_n|)^{A_0} e^{-μ|y-x_n|} for all y in Z^d and all n;
 (P4) for all r >= 1 and all (n_1,...,n_r), (m_1,...,m_r) in N^r that are different as multisets,
      |E_{n_1}+...+E_{n_r} - E_{m_1}-...-E_{m_r}| >= γ_r (1+max|x|)^{-τ_r}, the maximum over the 2r centres.
(These properties hold almost surely for random Schroedinger operators in the localized regime; here they are assumptions.) The equation is
 (NLS)  i u_t = Hu + λ |u|^{2p} u  on Z^d,   p >= 1 an integer, λ real, λ != 0.
For 0 < θ < 1/2 the mode n is called θ-good if ψ_n(x)^2 >= 1-θ for some site x; for such a mode we take x_n := x.

THEOREM 1. Let p >= 1, λ != 0. There are θ > 0 depending only on p, and a > 0 depending only on p, d, μ, such that the following holds. Let S be a set of θ-good modes such that either
 (F) S is finite and not empty; then put η_s := δ^2 for s in S; or
 (I) S = {s_1, s_2, ...} is infinite, |x_{s_1}| >= R_0 and |x_{s_{i+1}}| >= 2|x_{s_i}| for all i, where R_0 depends on H and p; then put η_s := δ^2 e^{-4a|x_s|}.
For all sufficiently small δ > 0 (depending on everything, also on S) there is a compact set O in Y := Π_{s in S} [η_s, 2η_s] whose complement in Y has normalised product measure tending to 0 as δ -> 0, with the following property. For every y in O there are a continuous injective map U_y : T^S -> l^2(Z^d) and a vector ω(y) in R^S whose components are linearly independent over Q, such that for every φ in T^S the function u(t) := U_y(φ + tω(y)) is a solution of (NLS) for all real t. Moreover, uniformly in φ and y, |<U_y(φ),ψ_s> - y_s^{1/2} e^{-iφ_s}| <= (1/2) y_s^{1/2} for s in S, and |U_y(φ)(x)| <= Cδ e^{-a|x|} for all x in Z^d.
(So in case (F) u is quasi-periodic with |S| frequencies, in case (I) it is almost periodic with infinitely many rationally independent frequencies.)

THEOREM 2. Let V_x, x in Z^d, be independent and identically distributed with a bounded density of compact support, and H = εΔ + V, where Δ is the sum over nearest neighbours. For every θ in (0,1/2) there is ε_0 > 0 such that for 0 < |ε| <= ε_0 the following holds for almost every V (it is known, and may be used, that H has pure point spectrum with simple eigenvalues for small ε): the set of the sites x for which H has a normalised eigenfunction ψ with ψ(x)^2 >= 1-θ has density at least 1/2 in Z^d.

HINT (one line): by (P4) a Birkhoff normal form of a high fixed order exists for all modes at once, and if the amplitudes decay with a small exponential rate, the remainder at distance L is much smaller than the amplitudes there; then a KAM iteration for a lower-dimensional torus with the amplitudes as parameters, treating at step ν only the modes with |x_n| <= L_ν and keeping the quadratic part of the normal modes as a non-diagonal Hermitian matrix; for good modes the twist is diagonally dominant.

## 1. VERDICTS

* Theorem 1 (F): RECONSTRUCTED (all p >= 1; θ = [100(p+1)(p+1)!3^p]^{-1}, a = μ/(128(M²+p)), M = 50p+15).
* Theorem 1 (I): RECONSTRUCTED (same θ, a).
* Theorem 2: RECONSTRUCTED (the density even tends to 1 as ε -> 0).
* No statement was found to be false. Remarks on the statement: (P1) is never needed. In case (F) the constant C in |U_y(φ)(x)| <= Cδe^{-a|x|} must depend on S (at x=x_s the left side is about δ); it does not depend on δ, φ, y. In case (I) C depends only on H, p, λ.

*Reading guide.* The proof of Theorem 1 is written for all p and for both cases at once. The cases differ only in Lemma 3 (twist; done in the order (F) p=1, (F) general p, (I)) and in the bound of |S_ν| in (3.1). For (F), p=1 read: S_ν=S∩{|x|<=L_ν} (=S as soon as L_ν>=max|x_s|), b=8, B=50, B'=25, M=65, J=4226, θ=1/1200, a=μ/540928.

[end of part 1; part 2 continues with section 2]

BLIND PROOF, FINAL REPORT, PART 2 of 6 (BLIND.md, sections 2.0 and 2.1)

## 2. PROOF OF THEOREM 1

### 2.0 Conventions
C>=1 (large), c>0 (small), A>=0 (exponents) are constants that depend only on H (that is on d, μ, A_0, C, γ_r, τ_r, sup|E_n|), p, λ and - in case (F) only - on S. They never depend on δ, on the KAM step ν, on modes or on parameters, and may change from line to line. "δ small" means 0<δ<=δ_0, δ_0 depending on the same data.
<x> := 1+|x|. For a finite family n of modes <n> := 1+max|x_{n_i}|, diam(n) := max|x_{n_i}-x_{n_j}|.

*Centres.* For θ-good modes the theorem moves the centre to the site x with ψ_n(x)²>=1-θ>1/2. (P3) at y=x gives 1/2 <= C²<x_n>^{2A_0}e^{-2μ|x-x_n|}, so |x-x_n| <= C(1+log<x_n>), hence also <x_n><=C<x> and |x-x_n|<=C(1+log<x>). So (P2),(P3),(P4) hold for the new centres too, with other constants and exponents that depend on H only. Only this is used below; (P1) is not used. From (P2), for every κ>0:
 (0.1) Σ_n e^{-κ|x_n-x|} <= C_κ<x>^A for all x;   (0.2) Σ_n <x_n>^A e^{-κ|x_n|} <= C_{κ,A}.

*Exponents (depend on p only):* b=6p+2, B=40p+10, B'=B/2=20p+5, M=50p+15, J=M²+p.
*Rates:* β=μ/4, a=β/(32J)=μ/(128J). So a depends on p and μ only. w_κ(x):=e^{-κ|x|}, used for κ∈{a,2a}; w:=w_{2a}.

*Coordinates.* u(x)=Σq_nψ_n(x). Write (u_n,v_n) for (q_n,\bar q_n), regarded as independent complex variables; "real points" are those with v_n=\bar u_n. ∂_n denotes ∂_{u_n} or ∂_{v_n}; I_n:=u_nv_n.
 {f,g} = -iΣ_n(∂_{u_n}f ∂_{v_n}g - ∂_{v_n}f ∂_{u_n}g),  X_f=(-i∂_vf, i∂_uf);  so d/dt f(q(t))={f,g}(q(t)) if \dot q=X_g(q).
 N_0 := ΣE_nu_nv_n,   G := (λ/(p+1))Σ_x(Σ_nu_nψ_n(x))^{p+1}(Σ_nv_nψ_n(x))^{p+1}.
(NLS) is \dot q=X_{N_0+G}(q) at real points, because there ∂_{v_n}G=λ<|u|^{2p}u,ψ_n>.
f is *gauge invariant* if f(e^{-iα}u,e^{iα}v)=f(u,v) for real α, and *real* if it is real at real points. Both properties are preserved by { , }; the flow of a real f preserves real points, the flow of a gauge invariant f commutes with the gauge action.
 ℓ_κ := {q=(u,v): ||q||_κ:=sup_n max(|u_n|,|v_n|)/w_κ(x_n)<∞},  𝓑_κ(ϱ):={||q||_κ<=ϱ}.
𝓑_{2a}(ϱ)⊂𝓑_a(ϱ). On 𝓑_{2a}(ϱ) coordinatewise convergence, convergence in ℓ_a and convergence in l² are the same (by (0.2)), and 𝓑_{2a}(ϱ) is compact in ℓ_a. Π_Lq: put q_n=0 for |x_n|>L.

### 2.1 Birkhoff normal form for all modes at once
*Class 𝒫_j (j>=1):* polynomials Q=Σ_{n,m∈N^j}Q_{n,m}u_{n_1}..u_{n_j}v_{m_1}..v_{m_j}, Q_{n,m} symmetric in n and in m, with |Q_{n,m}| <= K<n,m>^Ae^{-β'diam(n,m)} for some K, A and some β'>β. (They are gauge invariant.)

**Lemma 1.** (a) G∈𝒫_{p+1}. (b) {𝒫_i,𝒫_j}⊂𝒫_{i+j-1}; {N_0,𝒫_j}⊂𝒫_j. (c) For Y∈𝒫_j let [Y] be its part with n=m as multisets (a polynomial in the I_n). There is F∈𝒫_j with {N_0,F}+Y=[Y]; F is real if Y is.
*Proof.* (a) The coefficient is (λ/(p+1))Σ_xΠ_iψ_{n_i}(x)Π_iψ_{m_i}(x), by (P3) bounded by C<n,m>^AΣ_xe^{-μΣ_i|x-x_i|} (sum over the 2p+2 centres x_i). If |x_1-x_2|=diam, then Σ_i|x-x_i|>=|x-x_1|+|x-x_2|>=diam, so e^{-μΣ_i|x-x_i|}<=e^{-(μ/2)diam}e^{-(μ/2)|x-x_1|}; sum over x∈Z^d. So the rate β'=μ/2>β is possible.
(b) A coefficient of {Q,Q'} is a finite sum of terms Σ_lQ_{(n',l),m}Q'_{n'',(m'',l)} (or with exchanged roles). Let P=(n',m), P'=(n'',m''), both non-empty, ρ=diam(P,l), ρ'=diam(P',l). Then diam(P,P')<=ρ+ρ' and <x_l><=<P>(1+ρ). If β<β''<β' (β' the smaller of the two rates), the sum is
<= C<P,P'>^Ae^{-β''diam(P,P')}Σ_l(1+ρ)^Ae^{-(β'-β'')ρ} <= C<P,P'>^Ae^{-β''diam(P,P')} by (0.1), since ρ>=|x_l-x_k| for a fixed k∈P. (Each bracket costs an arbitrarily small part of the rate; only finitely many brackets, their number depending on p, will be taken.) {N_0,·} multiplies the coefficient Q_{n,m} by i(ΣE_{n_i}-ΣE_{m_i}), which is bounded.
(c) F_{n,m}:=iY_{n,m}/(ΣE_{n_i}-ΣE_{m_i}) for n≠m as multisets, 0 otherwise. By (P4) with r=j: |F_{n,m}|<=γ_j^{-1}<n,m>^{τ_j}|Y_{n,m}|. Reality means \bar{Y_{n,m}}=Y_{m,n}; F inherits it. ∎

**Lemma 2.** Let Q∈𝒫_j, 2<=j<=J, κ∈{a,2a}, 0<ϱ<=1, q∈𝓑_κ(ϱ). Then for all n,m
 (1.1) |∂_nQ(q)| <= C(ϱw_κ(x_n))^{2j-1}<x_n>^A;
 (1.2) |∂_n∂_mQ(q)| <= C(ϱw_κ(x_n))^{2j-2}<x_n>^Ae^{-(β/2)|x_n-x_m|};
 (1.3) |Q(q)| <= Cϱ^{2j}.
If Q depends on the actions only, then for |I_n|<=ϱ²w_κ(x_n)² (all n)
 (1.4) |∂_{I_n}Q| <= C(ϱw_κ(x_n))^{2j-2}<x_n>^A,   |∂_{I_n}∂_{I_m}Q| <= C(ϱw_κ(x_n))^{2j-4}<x_n>^Ae^{-(β/2)|x_n-x_m|}.
*Proof.* A monomial of ∂_nQ contains 2j-1 further modes l_i, |x_{l_i}-x_n|<=diam, so w_κ(x_{l_i})<=w_κ(x_n)e^{2a·diam}, and (2j-1)2a<=4aJ=β/8. Also <n,l>^A<=<x_n>^A(1+diam)^A. So |∂_nQ|<=C(ϱw_κ(x_n))^{2j-1}<x_n>^AΣ_l(1+diam)^Ae^{-(7β/8)diam}; with diam>=(2j-1)^{-1}Σ_i|x_{l_i}-x_n| and (0.1) this gives (1.1).
For (1.2) use in addition diam>=|x_n-x_m| and split off e^{-(β/2)|x_n-x_m|}. (1.3): j|Q|<=Σ_n|u_n||∂_{u_n}Q| (in absolute values of monomials), (1.1) and (0.2). (1.4) is proved in the same way. ∎

**Proposition 1.** There are real F=Σ_{j=p+1}^MF_j, F_j∈𝒫_j, and Z=Σ_{j=p+1}^MZ_j, Z_j∈𝒫_j a real polynomial in the I_n, Z_{p+1}=Λ:=[G], and ϱ_*>0 such that the flow Γ^t, |t|<=1, of X_F is defined and analytic on {||q||_a<2ϱ_*}⊂ℓ_a, and for κ∈{a,2a}, ϱ<=ϱ_*, q∈𝓑_κ(ϱ), Γ:=Γ^1:
 (i) |Γ^t(q)_n-q_n| <= C(ϱw_κ(x_n))³<x_n>^A <= ϱw_κ(x_n);
 (ii) K:=(N_0+G)∘Γ=N_0+Z+R with |R(q)|<=Cϱ^{2M+2}; if κ=2a and L>=0, then |R(q)-R(Π_Lq)| <= Cϱ^{2M+2}e^{-4aML};
 (iii) X_K=(DΓ)^{-1}X_{N_0+G}∘Γ is a continuous map from {||q||_a<ϱ_*} to ℓ_a. If q∈C^1(R;ℓ_a), ||q(t)||_a<ϱ_* and \dot q=X_K(q), then \tilde q=Γ(q(t)) is C^1 in ℓ_a and solves \dot{\tilde q}=X_{N_0+G}(\tilde q).
R is real, gauge invariant and analytic on {||q||_a<ϱ_*}.
*Proof.* Let ad f:={f,F}. ad raises the class index by at least p. In Σ_k(1/k!)ad^k(N_0+G) the component of class j (p+1<=j<=M) is {N_0,F_j}+Y_j with Y_j∈𝒫_j depending only on G and on the F_i, i<j: a product of k factors F_{j_1},..,F_{j_k} with N_0 has the class 1+Σ(j_i-1), with G it has the class p+1+Σ(j_i-1), and each j_i-1>=p>=1; so in ad^kN_0, k>=2, and in ad^kG, k>=1, all j_i<j. Choose F_j by Lemma 1(c) recursively:
{N_0,F_j}+Y_j=[Y_j]=:Z_j; Y_{p+1}=G. For k<=M+1 all classes are <=p+1+(M+1)(M-1)=J.
*Flow and (i).* By (1.1) and w_κ(x)²<x>^A<=C, ||X_F(q)||_κ<=C||q||_κ³ for ||q||_κ<=1. So for small ϱ_* the ODE \dot q=X_F(q) is solvable for |t|<=1 in ℓ_a from {||q||_a<2ϱ_*}, with values in {||q||_a<3ϱ_*}, and from q∈𝓑_κ(ϱ), ϱ<=ϱ_*, inside 𝓑_κ(2ϱ). Integrate (1.1).
*(ii).* Taylor's formula for t↦(N_0+G)∘Γ^t: K=Σ_{k<=M}(1/k!)ad^k(N_0+G)+∫_0^1((1-t)^M/M!)(ad^{M+1}(N_0+G))∘Γ^tdt. The components of class <=M of the sum are N_0+Z; ad^{M+1}(N_0+G) has only classes >=1+(M+1)p>M. So
 R=Q^♭+∫_0^1((1-t)^M/M!)Q^♯∘Γ^tdt with *polynomials* Q^♭,Q^♯∈⊕_{j=M+1}^J𝒫_j, and |R|<=Cϱ^{2M+2} by (1.3). (No infinite series of homogeneous polynomials, hence no growing constants.)
Let κ=2a, θ_L(x):=e^{-(β/4)(L-|x|)_+}, q'=Π_Lq; then |q_n-q'_n|<=ϱw(x_n)θ_L(x_n). Let D(t)=sup_n max(|u_n-u'_n|,|v_n-v'_n|)/(w(x_n)θ_L(x_n)) for the two trajectories Γ^t(q),Γ^t(q')∈𝓑_{2a}(2ϱ); D(t)<∞ as θ_L>=e^{-βL/4}. log(wθ_L) has the Lipschitz constant 2a+β/4<=3β/8, so (1.2) gives
 |X_F(Γ^tq)_n-X_F(Γ^tq')_n| <= C(ϱw(x_n))²<x_n>^AΣ_me^{-(β/2)|x_n-x_m|}D(t)w(x_m)θ_L(x_m) <= C(ϱw(x_n))²<x_n>^AD(t)w(x_n)θ_L(x_n)Σ_me^{-(β/8)|x_n-x_m|} <= Cϱ²D(t)w(x_n)θ_L(x_n);
by Gronwall D(t)<=2D(0)<=2ϱ for small ϱ_*. If now Q∈𝒫_j, M<j<=J, and q,q'∈𝓑_{2a}(2ϱ) satisfy |q_n-q'_n|<=2ϱw(x_n)θ_L(x_n), then by (1.1) |Q(q)-Q(q')|<=Cϱ^{2j}Σ_nw(x_n)^{2j}θ_L(x_n)<x_n>^A. Since β/4=8aJ>=4a(j-1),
 4aj|x|+(β/4)(L-|x|)_+ >= 4a(j-1)max(L,|x|)+4a|x| >= 4aML+4a|x|, so the sum is <=Ce^{-4aML}. Apply this to Q^♭ and to Q^♯∘Γ^t.
*(iii).* σ(ξ,η):=iΣ_n(ξ^u_nη^v_n-ξ^v_nη^u_n) is a bounded bilinear form on ℓ_a by (0.2), and df(η)=σ(X_f,η) whenever X_f∈ℓ_a. X_F and X_{N_0+G} are analytic maps into ℓ_a (sup|E_n|<∞ and (1.1)). σ(DX_Fξ,η)=d²F(ξ,η) is symmetric, so d/dt σ(DΓ^tξ,DΓ^tη)=0 and σ(DΓξ,DΓη)=σ(ξ,η). DΓ(q) is invertible on ℓ_a (linear ODE).
So dK(q)η=σ(X_{N_0+G}(Γq),DΓη)=σ((DΓ)^{-1}X_{N_0+G}(Γq),η); with η=coordinate vectors this is the formula for X_K=(-i∂_vK,i∂_uK). The last claim is the chain rule. ∎

[end of part 2; part 3 continues with section 2.2]

BLIND PROOF, FINAL REPORT, PART 3 of 6 (BLIND.md, sections 2.2 and 2.3)

### 2.2 The twist
Taking in G the terms with equal multisets, with X(x)=(I_nψ_n(x)²)_n:
 (2.1) Λ(I)=(λ/(p+1))Σ_xf_p(X(x)),  f_p(X)=Σ_{|α|=p+1}c_α²X^α,  c_α=(p+1)!/α!   (p=1: Λ=(λ/2)Σ_x[2(Σ_nI_nψ_n(x)²)²-Σ_nI_n²ψ_n(x)^4]).
1<=c_α<=(p+1)!, so the coefficient of X_n^{p+1} is 1 and f_p<=(p+1)!(ΣX_n)^{p+1} coefficientwise. Hence for I>=0
 (2.2) λ^{-1}∂²_{I_n}Λ >= pI_n^{p-1}Σ_xψ_n(x)^{2p+2};   |∂_{I_n}∂_{I_m}Λ| <= |λ|p(p+1)!Σ_xψ_n(x)²ψ_m(x)²(Σ_lI_lψ_l(x)²)^{p-1}  (n≠m).
Notation: y_s=η_sζ_s with 1<=ζ_s<=2; for S_*⊂S let y^{S_*} be the action vector with the components y_s, s∈S_*, and 0 for all other modes (tangential or normal).

**Lemma 3.** Let θ=[100(p+1)(p+1)!3^p]^{-1}. In case (I) let R_0>=1 be large (depending on H and p). Let δ be small. Let s'∈S_*⊂S, and for each mode n≠s' let S^{(n)}⊂S be arbitrary. Then
 λ^{-1}∂²_{I_{s'}}Z(y^{S_*}) >= 0.85pη_{s'}^{p-1},   |λ|^{-1}Σ_{n≠s'}|∂_{I_n}∂_{I_{s'}}Z(y^{S^{(n)}})| <= 0.05pη_{s'}^{p-1}   (sum over ALL modes n≠s', tangential and normal).
*Proof.* *Part Λ=Z_{p+1}.* By (2.2) and ψ_{s'}(x_{s'})²>=1-θ: λ^{-1}∂²_{I_{s'}}Λ(y^{S_*})>=p(1-θ)^{p+1}η_{s'}^{p-1}>=0.99pη_{s'}^{p-1}. The coefficients of Λ have one sign, so in the upper bound we may put S^{(n)}=S. By completeness Σ_{n≠s'}ψ_n(x)²=1-ψ_{s'}(x)². So
 |λ|^{-1}Σ_{n≠s'}|∂_{I_n}∂_{I_{s'}}Λ| <= p(p+1)!·𝒜,   𝒜:=Σ_xψ_{s'}(x)²(1-ψ_{s'}(x)²)f(x)^{p-1},   f(x):=Σ_{m∈S}y_mψ_m(x)².
In Σ_xψ_{s'}(x)²(1-ψ_{s'}(x)²) the term x=x_{s'} is <=θ and the other terms are together <=Σ_{x≠x_{s'}}ψ_{s'}(x)²<=θ.
 - Case (F), p=1: 𝒜<=2θ; the off-diagonal sum is <=4θ|λ| while the diagonal is >=(1-θ)²|λ|.
 - Case (F), general p: f<=2δ²=2η_{s'}, so 𝒜<=2θ(2η_{s'})^{p-1}<=3^pθη_{s'}^{p-1}.
 - Case (I). First let |x-x_{s'}|<=|x_{s'}|/4. If m comes before s' in S, then |x_m|<=|x_{s'}|/2, |x-x_m|>=|x_{s'}|/4 and ψ_m(x)²<=C<x_{s'}>^Ae^{-(μ/2)|x_{s'}|}; there are at most log_2|x_{s'}|+1 such m. If m comes after s', then |x_m|>=2|x_{s'}|, |x|<=(5/8)|x_m|, |x-x_m|>=(3/8)|x_m| and
   ψ_m(x)²<=Ce^{-(μ/2)|x_m|}, with |x_m| growing geometrically. So f(x)<=2η_{s'}+Cδ²<x_{s'}>^Ae^{-(μ/2)|x_{s'}|}<=3η_{s'} if R_0 is large, because η_{s'}=δ²e^{-4a|x_{s'}|} and 4a<=μ/32. Now let |x-x_{s'}|>|x_{s'}|/4. There f<=2δ², and Σ_{such x}ψ_{s'}(x)²<=C<x_{s'}>^Ae^{-(μ/4)|x_{s'}|}, so
   the contribution to 𝒜 is <=(2δ²)^{p-1}C<x_{s'}>^Ae^{-(μ/4)|x_{s'}|}<=θη_{s'}^{p-1} if R_0 is large, because 4a(p-1)<=4aJ=μ/32. Together 𝒜<=(2·3^{p-1}+1)θη_{s'}^{p-1}<=3^pθη_{s'}^{p-1}.
So always |λ|^{-1}Σ_{n≠s'}|∂_{I_n}∂_{I_{s'}}Λ|<=p(p+1)!3^pθη_{s'}^{p-1}<=0.01pη_{s'}^{p-1}.
*Part Z_j, p+2<=j<=M.* y_s<=2C_S²δ²w(x_s)² with C_S:=1 in case (I), C_S:=max_{s∈S}w(x_s)^{-1} in case (F). By (1.4) with base point x_{s'}: Σ_n|∂_{I_{s'}}∂_{I_n}Z_j|<=C(C_Sδw(x_{s'}))^{2j-4}<x_{s'}>^A<=Cδ²η_{s'}^{p-1}, since 2j-4>=2p (case (I): η_{s'}=δ²w(x_{s'})²; case (F): C may depend on S).
For small δ this is <=0.01|λ|pη_{s'}^{p-1}. ∎
Also by (1.4), for all modes n and all |I_m|<=ϱ²w(x_m)², ϱ<=1:  (2.3) Σ_{s'∈S}η_{s'}|∂_{I_n}∂_{I_{s'}}Z(I)| <= CΣ_{s'∈S}δ²w(x_{s'})²<x_{s'}>^A <= Cδ².

### 2.3 Scales, domains, truncated Hamiltonians, induction hypothesis
For ν=0,1,2,..:  X_ν:=δ^{-(1.1)^ν} (X_0=1/δ, X_{ν+1}=X_ν^{1.1});  L_ν:=a^{-1}log X_ν;  L'_ν:=2L_ν (note L_{ν+1}=1.1L_ν<L'_ν);  L'_{-1}:=L'_0.
 S_ν={s∈S:|x_s|<=L_ν}, S'_ν={s∈S:|x_s|<=L'_ν}, 𝒩_ν={n∉S:|x_n|<=L_ν}, d_ν=1+#𝒩_ν. For |x_n|<=L_ν: w(x_n)>=X_ν^{-2}. For s∈S_ν: η_s>=δ²w(x_s)²>=X_ν^{-6}.
 r_ν=X_ν^{-B};  ε_ν=X_ν^{-2B-B'}=r_ν²X_ν^{-B'};  κ_ν=X_ν^{-b};  σ_ν=1/2+2^{-ν-1}, Δ_ν:=σ_ν-σ_{ν+1}=2^{-ν-2};  K_ν=⌈(6B/Δ_ν)log X_ν⌉;  h_ν=κ_ν/(4(K_ν+2)), h_{-1}=1/8.
 𝒦_ν:=10³d_ν²(2K_ν+1)^{|S_ν|}(1+4/Δ_ν)^{|S_ν|+1}(1+|S_ν|)(K_ν+2).
(3.1) *For small δ and all ν>=0: 𝒦_ν<=X_ν^{1/20}, and C<L'_ν>^A<=X_ν^{1/20} for each of the finitely many pairs C,A used below.*
Proof: t:=log X_ν>=log(1/δ)>=1. d_ν<=C(1+t)^A by (P2). (1.1)^ν=t/log(1/δ)<=t, so 2^ν<=t^8 and K_ν<=Ct^9. |S_ν|<=|S| in case (F); in case (I) |x_{s_i}|>=2^{i-1}, so |S_ν|<=1+log_2(1+L_ν)<=C(1+log(1+t)). So log𝒦_ν<=C(1+log(1+t))²<=t/20 for t>=t_0. ∎ (Lacunarity of S is used here: few frequencies per step.)

*Domain D_ν(σ,r):* φ∈(C/2πZ)^{S_ν}, J∈C^{S_ν}, z,\bar z∈C^{𝒩_ν} (\bar z is an independent variable; "real points": φ,J real and \bar z the conjugate of z) with |Im φ_s|<σ, |J_s|<r², ||z||<r, ||\bar z||<r (Euclidean norms). D_ν:=D_ν(σ_ν,r_ν). Coordinates:
 (3.2) u_s=(y_s+J_s)^{1/2}e^{-iφ_s}, v_s=(y_s+J_s)^{1/2}e^{iφ_s} (s∈S_ν);  u_n=z_n, v_n=\bar z_n (n∈𝒩_ν);  y_s=η_sζ_s.
They are canonical: {f,g}=Σ_s(∂_{φ_s}f∂_{J_s}g-∂_{J_s}f∂_{φ_s}g)-iΣ_n(∂_{z_n}f∂_{\bar z_n}g-∂_{\bar z_n}f∂_{z_n}g) (check: {u_s,v_s}=-i). Gauge action: φ_s→φ_s+α, z→e^{-iα}z, \bar z→e^{iα}\bar z.
*Parameters* ζ∈[1,2]^S. For 𝒪⊂[1,2]^S, h>0: 𝒪^h:={complex ζ': there is ζ∈𝒪 with |ζ'_s-ζ_s|<h for all s}. At step ν all functions depend only on the finitely many ζ_s, s∈S'_ν.
If ζ∈([1,2]^S)^{1/8} and |J_s|<r_ν² (<=η_s/8), then |y_s+J_s|<=2.25η_s and Re(y_s+J_s)>0; so (3.2) is analytic and |u_s|,|v_s|<=1.5e^{σ_ν}η_s^{1/2}<=5η_s^{1/2}. η_s^{1/2}<=C_Sδw(x_s). Put ϱ:=10C_Sδ, <=ϱ_*/2 for small δ.
*Truncated Hamiltonian.* Let y^♮_m=y_m for m∈S and y^♮_m=0 for m∉S; y^♮_{<=L} is its truncation to |x_m|<=L. For (u,v) with modes |x_m|<=L_ν only:
 (3.3) H^{(ν)}(u,v)=Σ_{|x_m|<=L_ν}E_mI_m+Z(I^{[ν]})+R(u,v);   I^{[ν]}_m=I_m if |x_m|<=L_ν;  =y^♮_m if L_ν<|x_m|<=L'_ν;  =0 if |x_m|>L'_ν.
(The tangential actions in the zone L_ν<|x|<=L'_ν are *frozen* at y_s. This makes the shift of the old frequencies by the new tangential modes harmless.)  j(m):=min{j>=0:|x_m|<=L_j} is the step at which the mode m enters.

**Induction hypothesis (H_ν).** There are closed sets [1,2]^S=𝒪_{-1}⊃𝒪_0⊃..⊃𝒪_{ν-1} and analytic functions u^ν_m,v^ν_m (|x_m|<=L_ν) on D_ν×𝒪_{ν-1}^{h_{ν-1}} such that
 (a) Φ_ν:=(u^ν_m,v^ν_m)_{|x_m|<=L_ν} is canonical, commutes with the gauge action, and maps real points to real points if ζ is real;
 (b) with π_{m,ν}:=Π_{j(m)<=i<ν}(1+X_i^{-14p-2})<=2: |u^ν_m|,|v^ν_m|<=5π_{m,ν}η_m^{1/2} for m∈S_ν; |u^ν_m|,|v^ν_m|<=π_{m,ν}r_{j(m)} for m∈𝒩_ν; |u^ν_sv^ν_s-y_s|<=π_{s,ν}r_{j(s)}² for s∈S_ν;
 (c) H_ν:=H^{(ν)}∘Φ_ν=N_ν+P_ν with N_ν=e_ν+ω_ν·J+\bar z·Ω_νz (e_ν,ω_ν,Ω_ν functions of ζ) and |P_ν|<=ε_ν; P_ν is gauge invariant and, for real ζ, real; for real ζ ω_ν is real and Ω_ν is a Hermitian matrix (not diagonal in general);
 (d) ω_{ν,s}=E_s+∂_{I_s}Z(y^♮_{<=L'_{j(s)-1}})+Σ_{j(s)<=i<ν}\hat ω^i_s,  Ω_ν=diag_n(E_n+∂_{I_n}Z(y^♮_{<=L'_{j(n)-1}}))+Σ_{i<ν}\hat Ω^i (\hat Ω^i acts on C^{𝒩_i}, extended by 0); \hat ω^i∈C^{S_i} and \hat Ω^i are analytic on 𝒪_{i-1}^{h_{i-1}}, depend only on ζ_s, s∈S'_i, and
  Σ_s|\hat ω^i_s|<=X_i^{-B'}, ||\hat Ω^i||<=X_i^{-B'} (operator norm).
*Consequences of (b):* (3.4) |u^ν_m|,|v^ν_m|<=ϱw(x_m) for |x_m|<=L_ν (tangential: 10η_m^{1/2}<=ϱw(x_m); normal, j=j(m): 2X_j^{-B}<=X_j^{-3}<=δw(x_m)). (3.5) |u^ν_mv^ν_m-y^♮_m|<=4r_{j(m)}². So Φ_ν maps into 𝓑_{2a}(ϱ), where R is analytic; and as |y^♮_m|<=2.25η_m<=ϱ²w(x_m)², (1.4) applies to all action vectors below.

**Start ν=0.** u^0,v^0:=(3.2), H_0=H^{(0)}. Expand Z at y^♮_{<=L'_0}, with δI_m=J_m (m∈S_0), δI_m=z_m\bar z_m (m∈𝒩_0), |δI_m|<r_0². The constant and the linear terms give (d); the rest is <=Σ_{m,m'}sup|∂_{I_m}∂_{I_{m'}}Z||δI_m||δI_{m'}|<=C<L_0>^A𝒦_0²r_0^4<=X_0^{1-4B}<=ε_0/2.
|R|<=C(10C_Sδ)^{2M+2}<=δ^{100p+25}/2=ε_0/2, since 2M+2=100p+32 and 2B+B'=100p+25. So (H_0) holds.

[end of part 3; part 4 continues with section 2.4]

BLIND PROOF, FINAL REPORT, PART 4 of 6 (BLIND.md, sections 2.4 and 2.5)

### 2.4 The KAM step
Assume (H_ν). Fixed in this subsection: D=D_ν, r=r_ν, Δ=Δ_ν, σ=σ_ν, K=K_ν, κ=κ_ν, 𝒦=𝒦_ν, ε=ε_ν, X=X_ν, P=P_ν, ω=ω_ν, Ω=Ω_ν. (The small divisor κ_ν has nothing to do with the weight index κ∈{a,2a} of 2.0-2.1.) For real ζ let ϑ_1(ζ)<=ϑ_2(ζ)<=.. be the eigenvalues of the Hermitian matrix Ω(ζ).

**Good parameters.** 𝒪_ν := set of the ζ∈𝒪_{ν-1} such that for all k∈Z^{S_ν} with 0<|k|_1<=K and all i,j
 (4.1) |k·ω|>=κ,  |k·ω+ϑ_i|>=κ,  |k·ω+ϑ_i+ϑ_j|>=κ,  |k·ω+ϑ_i-ϑ_j|>=κ.
𝒪_ν is closed. (-k in place of k gives the other signs. No condition for k=0.)

**Lipschitz bound.** For ζ∈𝒪_ν^{h_ν} and ζ_0∈𝒪_ν with |ζ-ζ_0|_∞<h_ν:  (4.2) |ω(ζ)-ω(ζ_0)|_∞+||Ω(ζ)-Ω(ζ_0)|| <= |ζ-ζ_0|_∞.
Proof: the terms with Z have by (2.3) the Lipschitz constant Cδ². \hat ω^i,\hat Ω^i (i<ν) are analytic and bounded by X_i^{-B'} on the h_{i-1}-neighbourhood of 𝒪_{i-1}, and the segment [ζ_0,ζ] lies in the (h_{i-1}/2)-neighbourhood, since h_ν<=h_{i-1}/2. By Cauchy the derivatives in the direction ζ-ζ_0 (norm |·|_∞ on the parameters) are there <=2X_i^{-B'}/h_{i-1}<=X_i^{-B'+b+1/10}; the sum over i is small. ∎

**Decomposition of P.** Give J the degree 2 and z,\bar z the degree 1. P(φ,t²J,tz,t\bar z)=Σ_jt^jP_j; Cauchy in |t|<1 gives |P_j|<=ε on D. Let P_j=Σ_kP_{j,k}(J,z,\bar z)e^{ik·φ}; shifting the contour of the φ-integral to Im φ_s=∓σ (sign according to k_s) gives |P_{j,k}|<=εe^{-|k|_1σ} for |J_s|<r², ||z||,||\bar z||<r. By gauge invariance a monomial e^{ik·φ}J^lz^α\bar z^β occurs only if Σ_sk_s=|α|-|β|. So for k=0, j<=2 there are only
 P_{0,0}=\hat e,  P_{1,0}=0,  P_{2,0}=\hat ω·J+\bar z·\hat Ωz;   and   Σ_s|\hat ω_s|<=ε/r²=X^{-B'},  ||\hat Ω||<=ε/r²=X^{-B'}.
For real ζ, \hat ω is real and \hat Ω is Hermitian, since P is real. Put \hat ω^ν:=\hat ω, \hat Ω^ν:=\hat Ω,
 N^+:=N_ν+\hat e+\hat ω·J+\bar z·\hat Ωz,  P^K:=Σ_{j<=2}Σ_{0<|k|_1<=K}P_{j,k}e^{ik·φ},  P^{tail}:=Σ_{j<=2}Σ_{|k|_1>K}P_{j,k}e^{ik·φ},  P^{high}:=Σ_{j>=3}P_j;   P=(N^+-N_ν)+P^K+P^{tail}+P^{high}.

**Homological equation {N_ν,F}+P^K=0.** For F=F_k(J,z,\bar z)e^{ik·φ}: {F,N_ν}=i(T_kF_k)e^{ik·φ} with T_kF_k=(k·ω)F_k-∂_zF_k·Ωz+∂_{\bar z}F_k·Ω^T\bar z. On the coefficients (A_2,A_3 symmetric matrices; they form invariant subspaces):
 const, c·J: T_k=k·ω;    a·z: a→(k·ω-Ω^T)a;    b·\bar z: b→(k·ω+Ω)b;
 \bar z·A_1z: A_1→(k·ω)A_1+ΩA_1-A_1Ω;    z·A_2z: A_2→(k·ω)A_2-A_2Ω-Ω^TA_2;    \bar z·A_3\bar z: A_3→(k·ω)A_3+ΩA_3+A_3Ω^T.
For real ζ these operators are selfadjoint for the Euclidean, resp. the Hilbert-Schmidt (HS), inner product, with the eigenvalues k·ω, k·ω-ϑ_i, k·ω+ϑ_i, k·ω+ϑ_i-ϑ_j, k·ω-ϑ_i-ϑ_j, k·ω+ϑ_i+ϑ_j (Ω^T=\bar Ω has the same eigenvalues as Ω). So for ζ_0∈𝒪_ν, 0<|k|_1<=K: ||T_k(ζ_0)^{-1}||<=1/κ. For ζ∈𝒪_ν^{h_ν}, by (4.2), ||T_k(ζ)-T_k(ζ_0)||<=(|k|_1+2)h_ν<=κ/4, hence ||T_k(ζ)^{-1}||<=2/κ. *(No diagonalisation of Ω and no gap between the ϑ_i is needed.)*
F=F_ν:=Σ_{j<=2}Σ_{0<|k|_1<=K}(-i)(T_k^{-1}P_{j,k})e^{ik·φ} is analytic in ζ∈𝒪_ν^{h_ν}, gauge invariant, and real for real ζ (uniqueness of the solution).
*Bound.* P_{j,k}, j=0,1,2, has at most 7 components of the types above, each with sup norm <=εe^{-|k|_1σ} (put some variables 0, average over rotations z→e^{iα}z, \bar z→e^{-iα}\bar z). Moreover sup|a·z|=r||a||, sup|\bar z·A_1z|=r²||A_1||_{op}, r²||A_2||_{op}/2<=sup|z·A_2z|<=r²||A_2||_{op} (polarisation), and ||·||_{op}<=||·||_{HS}<=d_ν^{1/2}||·||_{op}. So
 (4.3) M_F:=sup_D|F| <= 7(2K+1)^{|S_ν|}·2d_ν^{1/2}(2/κ)ε <= 𝒦ε/κ = 𝒦X^{b-B'}r².   Since B'-b=14p+3, M_F<=Δr²/128 for small δ.

**Flow and brackets.** D^1:=D_ν(σ-Δ/4,r/2), D^2:=D_ν(σ-Δ/2,r/4), D^+:=D_ν(σ_{ν+1},r_{ν+1}); r_{ν+1}=X^{-B/10}r<=r/8. On D^1 by Cauchy |∂_{J_s}F|<=2M_F/r², |∂_{φ_s}F|<=4M_F/Δ, ||∂_zF||,||∂_{\bar z}F||<=2M_F/r. Flow: \dot φ=∂_JF, \dot J=-∂_φF, \dot z=-i∂_{\bar z}F, \dot{\bar z}=i∂_zF. As 2M_F/r²<=Δ/64, 4M_F/Δ<=r²/32<r²/16-r²/64, 2M_F/r<=r/64<r/8, the flow Ψ^t, 0<=t<=1, maps D^+ into D^2.
If f,g are analytic on D, |f|<=M_f, |g|<=M_g, then on D^2 (Cauchy; |Σ_n∂_{z_n}f∂_{\bar z_n}g|<=||∂_zf|| ||∂_{\bar z}g||)
 (4.4) |{f,g}| <= 8(1+|S_ν|)M_fM_g/(Δr²) <= 𝒦M_fM_g/r².
With Ψ_ν:=Ψ^1 and f∘Ψ_ν-f=∫_0^1{f,F}∘Ψ^tdt we get for *every* bounded analytic f on D, on D^+:
 (4.5) |f∘Ψ_ν-f| <= 𝒦r^{-2}M_FM_f <= 𝒦²X^{b-B'}M_f <= X^{-14p-2}M_f.
(So no estimates of DΦ_ν will be needed.)

**New Hamiltonian.** N_ν∘Ψ_ν=N_ν+{N_ν,F}+∫_0^1(1-t){{N_ν,F},F}∘Ψ^tdt, P∘Ψ_ν=P+∫_0^1{P,F}∘Ψ^tdt, {N_ν,F}=-P^K. Hence
 H_ν∘Ψ_ν=N^++P^+,   P^+=P^{tail}+P^{high}+∫_0^1{P-(1-t)P^K,F}∘Ψ^tdt.
On D^+ (factor=power of X times ε):
 |P^{high}| <= Σ_{j>=3}(r_{ν+1}/r)^jε <= 2X^{-3B/10}ε (homogeneity of P_j);
 |P^{tail}| <= 3εΣ_{|k|_1>K}e^{-|k|_1Δ} <= 3εe^{-KΔ/2}(1+4/Δ)^{|S_ν|} <= 3𝒦X^{-3B}ε;
 |P^K|<=𝒦ε on D, so by (4.4),(4.3) |∫..| <= 𝒦r^{-2}(2𝒦ε)(𝒦ε/κ) = 2𝒦³X^{b-B'}ε.
ε_{ν+1}/ε_ν=X^{-(2B+B')/10}=X^{-(10p+2.5)}, while 3B/10=12p+3, 3B>=120p, B'-b-3/20>=14p+2.8. So for small δ
 (4.6) |P^+| <= (1/2)ε_{ν+1} on D^+×𝒪_ν^{h_ν}.

### 2.5 The new modes
Put u^{ν+1}_m:=u^ν_m∘Ψ_ν, v^{ν+1}_m:=v^ν_m∘Ψ_ν for |x_m|<=L_ν (independent of the new variables), and let u^{ν+1}_m,v^{ν+1}_m be the coordinates (3.2) for the *shell* L_ν<|x_m|<=L_{ν+1}. On D_{ν+1} the old variables lie in D^+. (a) holds for ν+1 (Ψ_ν is canonical, gauge equivariant and real). (b) follows from (4.5) with f=u^ν_m, v^ν_m, u^ν_sv^ν_s-y_s, and for the shell from the definition of D_{ν+1}. So (3.4),(3.5) hold for ν+1. Now
 H_{ν+1}=H^{(ν+1)}∘Φ_{ν+1}=(N^++P^+)+Σ_{shell}E_mI_m+[Z(I^{[ν+1]})-Z(I^{[ν]})]∘Φ_{ν+1}+[R(Φ_{ν+1})-R(Π_{L_ν}Φ_{ν+1})].
*R.* By Prop. 1(ii) and (3.4) the last bracket is <=Cϱ^{2M+2}e^{-4aML_ν}<=X_ν^{-4M}<=ε_{ν+1}/16, as 4M=200p+60 and ε_{ν+1}=X_ν^{-1.1(100p+25)}. (The remainder at distance L_ν is compared with the ORIGINAL normal form; no locality has to be followed through the iteration.)
*Z.* Let 𝐈=I^{[ν+1]}∘Φ_{ν+1}, 𝐈'=I^{[ν]}∘Φ_{ν+1}, and let 𝐈'' be 𝐈 with the components L'_ν<|x_s|<=L'_{ν+1} replaced by 0. For old modes (|x_m|<=L_ν) all three have the component u^{ν+1}_mv^{ν+1}_m. For the shell 𝐈_m=𝐈''_m=y^♮_m+δI_m with δI_m=J_m or z_m\bar z_m, |δI_m|<r_{ν+1}², and 𝐈'_m=y^♮_m. For L_{ν+1}<|x_m|<=L'_ν all are y^♮_m.
 (α) Z(𝐈)-Z(𝐈'')=Σ_{s∈S:L'_ν<|x_s|<=L'_{ν+1}}y_s∫_0^1∂_{I_s}Z(𝐈''+τ(𝐈-𝐈''))dτ. Replace here the components |x_m|<=L_{ν+1} by y^♮_m: the result is a function of ζ only (it goes into e_{ν+1}). The error is <=Σ_sΣ_{|x_m|<=L_{ν+1}}|y_s|sup|∂_{I_s}∂_{I_m}Z|4r_{j(m)}²<=C<L'_{ν+1}>^Ae^{-(β/2)(L'_ν-L_{ν+1})}, and (β/2)(L'_ν-L_{ν+1})=0.45βL_ν=14.4J·aL_ν; so it is <=X_ν^{-14J}<=ε_{ν+1}/16.
 (β) Z(𝐈'')-Z(𝐈')=Σ_{m∈shell}δI_m∂_{I_m}Z(y^♮_{<=L'_ν})+Rest,  |Rest|<=Σ_{m∈shell}|δI_m|Σ_{|x_{m'}|<=L_{ν+1}}sup|∂_{I_m}∂_{I_{m'}}Z|δ_{m'}, where δ_{m'}=4r_{j(m')}² for old m' (by (3.5)) and δ_{m'}=r_{ν+1}² for m' in the shell. For old m', j=j(m'):
   |∂_{I_m}∂_{I_{m'}}Z|<=C<L_{ν+1}>^Ae^{-(β/2)(L_ν-L_j)}=C<L_{ν+1}>^A(X_j/X_ν)^{16J}, and X_j^{-2B}(X_j/X_ν)^{16J}<=X_ν^{-2B} because 16J>=2B. So |Rest|<=r_{ν+1}²X_ν^{1-2B}<=ε_{ν+1}/16, because ε_{ν+1}=r_{ν+1}²X_ν^{-1.1B'} and 2B-1=80p+19>1.1(20p+5)+1.
The linear terms in (β) and the E_mI_m of the shell are added to N^+. This gives N_{ν+1} with ω_{ν+1},Ω_{ν+1} as in (d) (old components: +\hat ω^ν, +\hat Ω^ν; new components: the base values with j(m)=ν+1; no coupling between old and new normal modes in the quadratic part). With (4.6): |P_{ν+1}|<=(1/2+3/16)ε_{ν+1}<=ε_{ν+1} on D_{ν+1}×𝒪_ν^{h_ν}. So (H_{ν+1}) holds. The induction is complete; it does not use that 𝒪_ν is large or non-empty. ∎

[end of part 4; part 5 continues with section 2.6]

BLIND PROOF, FINAL REPORT, PART 5 of 6 (BLIND.md, sections 2.6 and 2.7)

### 2.6 Measure of the excluded parameters
meas := product of the Lebesgue measures on [1,2]^S (= normalised product measure on Y under y_s=η_sζ_s). **Claim:** meas(𝒪_{ν-1}\𝒪_ν)<=X_ν^{-1} for small δ and all ν>=0.
Fix k∈Z^{S_ν}, 0<|k|_1<=K_ν, and one of the four selfadjoint operators (ζ real)
 T(ζ)=k·ω_ν(ζ)+𝒜(Ω_ν(ζ)),   𝒜(Ω)=0 on C;  Ω on C^{𝒩_ν};  X→ΩX+XΩ^T;  X→ΩX-XΩ on matrices with the HS product;   ||𝒜(Ω)||<=2||Ω||.
Their eigenvalues are the numbers in (4.1); for given k there are at most 4d_ν² of them with multiplicity. Choose s'∈S_ν with |k_{s'}|=|k|_∞>=1, fix all ζ_s, s≠s', and let t=ζ_{s'} vary. ℓ:={t∈[1,2]:ζ(t)∈𝒪_{ν-1}} is closed. We may assume λk_{s'}>0 (otherwise take -T). Write T=T^b+T^c: T^b from the base values in (d), T^c from the \hat ω^i,\hat Ω^i, i<ν.

*T^b* is defined for all t∈[1,2] and is diagonal in the basis of the matrix units, with the entries k·ω^b+σ_1Ω^b_n+σ_2Ω^b_{n'}, σ_i∈{0,±1}. The base value of a mode m is E_m+∂_{I_m}Z(y^{S^{(m)}}), S^{(m)}=S∩{|x|<=L'_{j(m)-1}}; its t-derivative is η_{s'}∂_{I_m}∂_{I_{s'}}Z(y^{S^{(m)}}) if s'∈S^{(m)}, and 0 otherwise; s'∈S^{(s')} because |x_{s'}|<=L_{j(s')}<=L'_{j(s')-1}. By Lemma 3 the derivative of every entry is
 >= |λ|pη_{s'}^p(0.85|k|_∞-0.05|k|_∞-0.05-0.05) >= c_k:=(1/2)|λ|p|k|_∞η_{s'}^p.
(Here goodness is used: diagonal dominance of the twist, also against the two normal frequencies.)

*T^c.* \hat ω^i,\hat Ω^i depend on t only if s'∈S'_i, that is if i>=i_0:=min{i>=0:|x_{s'}|<=L'_i}. For t,t'∈ℓ and i<ν: Σ_s|\hat ω^i_s(t)-\hat ω^i_s(t')|<=4X_i^{-B'}h_{i-1}^{-1}|t-t'|: if |t-t'|<h_{i-1}/2 by Cauchy's estimate on the segment, which lies in the (h_{i-1}/2)-neighbourhood of 𝒪_{i-1}; otherwise because the difference is <=2X_i^{-B'}. The same holds for ||\hat Ω^i(t)-\hat Ω^i(t')||. As the l^1-norm of \hat ω^i is used, |k·(\hat ω^i(t)-\hat ω^i(t'))|<=|k|_∞Σ_s|..| (no factor |S_ν|). So T^c is Lipschitz on ℓ with the constant
 12|k|_∞Σ_{i_0<=i<ν}X_i^{-B'}h_{i-1}^{-1} <= |k|_∞Σ_{i>=i_0}X_i^{-B'+b+1/10} <= |k|_∞X_{i_0}^{-14p-2}.
On the other hand |x_{s'}|<=2L_{i_0}, so η_{s'}^p>=(δ²e^{-4a|x_{s'}|})^p>=(X_{i_0}^{-2}X_{i_0}^{-8})^p=X_{i_0}^{-10p}. So for small δ the Lipschitz constant is <=c_k/2. Extend T^c from ℓ to [1,2] by linear interpolation in the gaps of ℓ and by constants at the ends; it stays selfadjoint with the same Lipschitz constant. The extended \hat T=T^b+T^c satisfies \hat T(t')-\hat T(t)>=(c_k/2)(t'-t) for t<t'. By the min-max principle each ordered eigenvalue τ_l(t) satisfies τ_l(t')-τ_l(t)>=(c_k/2)(t'-t), so |{t:|τ_l(t)|<κ_ν}|<=4κ_ν/c_k.
By Fubini and η_{s'}^p>=X_ν^{-6p} (s'∈S_ν):
 meas(𝒪_{ν-1}\𝒪_ν) <= (2K_ν+1)^{|S_ν|}·4·4d_ν²·max_k(4κ_ν/c_k) <= C𝒦_νX_ν^{-b+6p} = C𝒦_νX_ν^{-2} <= X_ν^{-1}. ∎
Hence 𝒪:=∩_ν𝒪_ν is closed in the compact product [1,2]^S and meas([1,2]^S\𝒪)<=Σ_νδ^{(1.1)^ν}→0 as δ→0. Put O:={(η_sζ_s)_{s∈S}:ζ∈𝒪}, a compact subset of Y.

### 2.7 The limit
Fix y=(η_sζ_s)∈O, ζ∈𝒪.
**Frequencies.** ω_{ν,s} converges for each s; ω:=limω_ν, Σ_{s∈S_ν}|ω_s-ω_{ν,s}|<=Σ_{i>=ν}X_i^{-B'}<=2X_ν^{-B'}. *Q-independence:* let 0≠k∈Z^S have finite support. For large ν: supp k⊂S_ν and |k|_1<=K_ν, so |k·ω|>=κ_ν-2|k|_∞X_ν^{-B'}>=X_ν^{-b}/2>0.

**The torus.** For φ∈T^S (product topology) let q^ν(φ) have the components (u^ν_m,v^ν_m)(φ|_{S_ν},J=0,z=\bar z=0;ζ) for |x_m|<=L_ν and 0 for |x_m|>L_ν. It is a real point of 𝓑_{2a}(ϱ) by (a),(3.4). By (4.5),(3.4) |u^{ν+1}_m-u^ν_m|<=X_ν^{-14p-2}ϱw(x_m) on the torus if |x_m|<=L_ν. So every component converges uniformly on T^S; the limit q^∞(φ) is a real point of 𝓑_{2a}(ϱ) with components that are continuous on T^S, and therefore q^∞ is continuous as a map to ℓ_a and to l². For s∈S, starting from u^{j(s)}_s=y_s^{1/2}e^{-iφ_s}, (4.5) and (b) give
 (7.1) |u^∞_s(φ)-y_s^{1/2}e^{-iφ_s}| <= Σ_{i>=j(s)}X_i^{-14p-2}·10η_s^{1/2} <= (1/8)y_s^{1/2}.
Define U_y(φ):=Σ_nΓ(q^∞(φ))^u_nψ_n (Γ of Prop. 1; Γ(q^∞) is a real point). U_y:T^S→l²(Z^d) is continuous.

**Estimates.** By Prop. 1(i) |Γ(q^∞)_n-q^∞_n|<=C(ϱw(x_n))³<x_n>^A<=Cδ³w(x_n). As δw(x_s)<=η_s^{1/2}, this is <=(1/8)y_s^{1/2} for n=s∈S. With (7.1): |<U_y(φ),ψ_s>-y_s^{1/2}e^{-iφ_s}|<=(1/4)y_s^{1/2}. Also |Γ(q^∞)_n|<=2ϱw(x_n), so by (P3), a|x|<=a|x_n|+a|x-x_n| and a<=μ:
 |U_y(φ)(x)| <= CδΣ_ne^{-2a|x_n|}<x_n>^Ae^{-μ|x-x_n|} <= Cδe^{-a|x|}Σ_n<x_n>^Ae^{-a|x_n|} <= Cδe^{-a|x|}.

**Equation.** Let φ∈T^S, q(t):=q^∞(φ+tω), q^{(ν)}(t):=q^ν(φ+tω_ν) (the components of φ outside S_ν play no role). Fix a mode m with |x_m|<=L_ν and f=u^ν_m or v^ν_m. On {J=0,z=\bar z=0} {f,N_ν}=ω_ν·∂_φf, because there the derivatives of N_ν with respect to φ,z,\bar z vanish. Hence, by canonicity,
 d/dt f(φ+tω_ν,0)={f,H_ν}-{f,P_ν},   {u^ν_m,H_ν}=-i(∂_{v_m}H^{(ν)})∘Φ_ν,   |{f,P_ν}|<=𝒦_νr_ν^{-2}ϱε_ν<=X_ν^{-B'+1} (by (4.4)),
 (7.2) u^ν_m(φ+tω_ν)=u^ν_m(φ)-i∫_0^t(∂_{v_m}H^{(ν)})(q^{(ν)}(τ))dτ+O(|t|X_ν^{-B'+1}),  similarly for v^ν_m with +i∂_{u_m}.
Let ν→∞ with m,t fixed. q^{(ν)}(τ)→q(τ) coordinatewise (uniform convergence of u^ν_m, continuity of u^∞_m, ω_ν→ω coordinatewise), hence in ℓ_a, inside the compact set 𝓑_{2a}(ϱ)⊂ℓ_a. With K=N_0+Z+R of Prop. 1, ∂_{v_m}K is continuous and bounded there, and
 (∂_{v_m}H^{(ν)}-∂_{v_m}K)(q^{(ν)})=u^ν_m[∂_{I_m}Z(I^{[ν]})-∂_{I_m}Z(I)]; I^{[ν]} and I differ only by the frozen y_s, |x_s|>L_ν, so by (1.4) this is <=C<x_m>^AΣ_{|x_s|>L_ν}y_s→0.
By bounded convergence q_m(t)=q_m(0)+∫_0^tX_K(q(τ))_mdτ for all m. τ↦q(τ)∈ℓ_a and X_K are continuous (Prop. 1(iii)), so q∈C^1(R;ℓ_a) and \dot q=X_K(q). By Prop. 1(iii) \tilde q=Γ(q(t)) solves \dot{\tilde q}=X_{N_0+G}(\tilde q) in ℓ_a⊂l², which at real points is (NLS) for u(t)=Σ_n\tilde q^u_n(t)ψ_n=U_y(φ+tω). So u∈C^1(R;l²) is a solution of (NLS) for all t.

**Injectivity.** The right-hand side of (NLS) is locally Lipschitz in l² (H is bounded, ||u||_∞<=||u||_2), so solutions are unique. Let U_y(φ)=U_y(φ'), χ=φ'-φ. Then U_y(φ+tω)=U_y(φ'+tω) for all t. {tω mod 2π:t∈R} is dense in T^S (otherwise a character e^{ik·φ}, 0≠k∈Z^S of finite support, is trivial on its closure, and k·ω=0). By continuity U_y(ψ)=U_y(ψ+χ) for all ψ∈T^S, so U_y(ψ)=U_y(ψ+nχ) for all n∈Z. The estimate for <U_y,ψ_s> at ψ and at ψ+nχ gives |e^{-inχ_s}-1|<=1/2+1/2=1 for all n∈Z, s∈S. If χ_s≠0 mod 2π, the closed subgroup of the circle generated by χ_s contains a point of [2π/3,4π/3] (N=2: π; N=3: 2π/3; order N>=4: the step 2π/N is <2π/3; infinite order: dense), where |e^{i·}-1|>=√3>1: contradiction. So χ=0. ∎

This proves Theorem 1 in both cases, with θ=θ(p) of Lemma 3 and a=μ/(128J(p)).

[end of part 5; part 6 continues with section 3]

BLIND PROOF, FINAL REPORT, PART 6 of 6 (BLIND.md, sections 3, 4 and 5)

## 3. PROOF OF THEOREM 2
g = density of V_x, D:=||g||_∞, supp g⊂[-R,R], 2d|ε|<=1, so σ(H)⊂I:=[-R-1,R+1]. |x|_1 = l^1-norm on Z^d; w~x means |w-x|_1=1. For Λ⊂Z^d let H_Λ be the restriction of H to l²(Λ), G_Λ(x,y;z)=<δ_x,(H_Λ-z)^{-1}δ_y>, Im z>0.

**Step 0 (reduction to one site).** Let m_x be the spectral measure of δ_x and A_x the event that m_x has an atom of mass >=1-θ. If m_x({E})>=1-θ, then ψ=P_{\{E\}}δ_x/||P_{\{E\}}δ_x|| is a normalised eigenfunction with ψ(x)²=||P_{\{E\}}δ_x||²=m_x({E})>=1-θ. Conversely a normalised eigenfunction with ψ(x)²>=1-θ gives m_x({E})>=ψ(x)²>=1-θ. So the set of the theorem is {x: A_x}. V↦m_x is weakly continuous (the moments are polynomials in V), and sup_Em_x({E})=lim_nmax_jm_x((j/n,(j+2)/n]) by compactness of I, so A_x is measurable. A_x(V)=A_0(V_{x+·}), and i.i.d. fields are ergodic under shifts; by the multidimensional ergodic theorem for a.e. V the set {x:A_x} has the density P(A_0). So it is enough to prove P(A_0^c)→0 as ε→0 for fixed θ.

**Step 1 (fractional moments).** For w∈C: ∫g(v)|v-w|^{-1/2}dv<=1+D∫_{|t|<1}|t|^{-1/2}dt=1+4D=:C_1. For x∈Λ, Λ'=Λ\{x}, the Schur complement gives
 G_Λ(x,x;z)=(V_x-z-ε²Σ_{w,w'~x;w,w'∈Λ'}G_{Λ'}(w,w';z))^{-1},   G_Λ(x,y;z)=-εG_Λ(x,x;z)Σ_{w~x,w∈Λ'}G_{Λ'}(w,y;z)  (y≠x).
G_{Λ'} does not depend on V_x. Take the expectation over V_x first: E|G_Λ(x,x;z)|^{1/2}<=C_1, and for y≠x E|G_Λ(x,y;z)|^{1/2}<=C_1|ε|^{1/2}Σ_{w~x,w∈Λ'}E|G_{Λ'}(w,y;z)|^{1/2}. Let g_n be the sup of E|G_Λ(x,y;z)|^{1/2} over all Λ and x,y∈Λ with |x-y|_1>=n (z fixed); g_0<=|Im z|^{-1/2}<∞. Put q=2dC_1|ε|^{1/2}, ε so small that q<=1/2. Then g_n<=qg_{n-1} (n>=1) and g_0<=max(C_1,qg_0), so g_0<=C_1 and g_n<=C_12^{-n}, uniformly in Im z>0.

**Step 2.** Let H^c=H_{Z^d\{0}}, χ=Σ_{y~0}δ_y∈l²(Z^d\{0}), F_κ(E)=||(H^c-E-iκ)^{-1}χ||², F(E)=lim_{κ↓0}F_κ(E)=∫(t-E)^{-2}dm^c_χ(t)∈[0,∞] (monotone limit; m^c_χ = spectral measure of χ for H^c). As (Σ|a_y|²)^{1/4}<=Σ|a_y|^{1/2},
 E F_κ(E)^{1/4} <= Σ_{y≠0}Σ_{w~0}E|G^c(y,w;E+iκ)|^{1/2} <= 2dC_1Σ_{y∈Z^d}2^{-|y|_1} = 2d·3^dC_1=:C_2,
so E F(E)^{1/4}<=C_2 for every real E. Put B:={E∈I:ε²F(E)>θ}. By Chebyshev and Fubini E|B|<=|I|C_2(ε²/θ)^{1/4}.

**Step 3 (rank one).** Fix V_y, y≠0, so H^c,F,B are fixed; let H(v) be H with V_0=v and m_v the spectral measure of δ_0 for H(v).
(a) ∫_Rm_v(B')dv=|B'| for all Borel B'. Indeed (1/π)Im G(0,0;α+iβ)=∫P_β(t-α)dm_v(t), P_β(t)=β/(π(t²+β²)), and G(0,0;z)=(v-w)^{-1} with w=z+ε²<χ,(H^c-z)^{-1}χ>, Im w>0, so ∫(1/π)Im G(0,0;α+iβ)dv=1. So \hat m:=∫m_vdv satisfies ∫P_β(t-α)d\hat m(t)=1 for all α∈R, β>0; in particular ∫(1+t²)^{-1}d\hat m=π. For f∈C_c(R): ∫f(α)dα=∫(P_β*f)d\hat m→∫fd\hat m as β→0 (dominated convergence, |P_β*f(t)|<=C_f(1+t²)^{-1} for β<=1). So \hat m is the Lebesgue measure.
(b) If F(E)<∞ and m_v({E})>0, then m_v({E})=1/(1+ε²F(E)). Indeed let ψ=P_{\{E\}}δ_0/||P_{\{E\}}δ_0||; ψ(0)=||P_{\{E\}}δ_0||≠0, m_v({E})=ψ(0)², and ψ is orthogonal to all eigenfunctions for E that vanish at 0. As F(E)<∞, φ:=(H^c-E)^{-1}χ∈l² is defined by the spectral theorem: (H^c-E)φ=χ, φ⟂ker(H^c-E), ||φ||²=F(E). The restriction ψ^c of ψ to Z^d\{0} satisfies (H^c-E)ψ^c=-εψ(0)χ, so ψ^c=-εψ(0)φ+ψ_1 with ψ_1∈ker(H^c-E). <χ,ψ_1>=<φ,(H^c-E)ψ_1>=0, so ψ_1, extended by ψ_1(0)=0, is 0 or an eigenfunction of H(v) which vanishes at 0; hence 0=<ψ,ψ_1>=||ψ_1||². So 1=||ψ||²=ψ(0)²(1+ε²F(E)).

**Step 4.** Suppose |v|<=R, H(v) has pure point spectrum and A_0 fails. An atom E∈I\B of m_v would have the mass 1/(1+ε²F(E))>=1/(1+θ)>=1-θ. So m_v has no atom in I\B, and as m_v is pure point and carried by I, m_v(B)=1. Hence |{v∈[-R,R]:H(v) pure point, A_0 fails}|<=∫m_v(B)dv=|B|. For a.e. (V_y)_{y≠0} H(v) is pure point for a.e. v with respect to g(v)dv, so P(A_0^c|V_y,y≠0)<=D|B| and P(A_0^c)<=D|I|C_2(ε²/θ)^{1/4}<=1/2 for |ε|<=ε_0(θ,d,g). (The density even tends to 1 as ε→0. Simplicity of the spectrum is not used.) ∎

## 4. HOSTILE REFEREE REPORT
Two passes: one directly after writing, one line by line (all estimates of sections 2 and 3 re-derived) while this file was assembled. No gap found. Points that a referee should attack, with the answers:

**(1) Small divisors.**
- (P4) is used only in Lemma 1(c), with r<=M=50p+15, so only finitely many γ_r,τ_r enter. In the KAM part no arithmetic property of the E_n is used.
- Only divisors with k≠0 occur in the KAM step. For k=0 gauge invariance leaves, in degree <=2, only a constant, J_s and \bar z_nz_m; these stay in N_ν (that is why Ω_ν is not diagonal). z_nz_m and z_n alone need Σk_s=2, resp. 1, so k≠0.
- Close or equal ϑ_i are harmless: (4.1) is a bound for the inverses of the selfadjoint operators T_k; eigenvectors are never differentiated. For complex ζ, T_k^{-1} is obtained by perturbation from a real ζ_0∈𝒪_ν.

**(2) Measure.**
- The parameter ζ_{s'} with maximal |k_{s'}| is varied. T^b exists on all of [1,2] and is monotone there with rate c_k; T^c exists only over the closed set ℓ and is extended as a Lipschitz function on the line. So no Whitney extension in many variables is needed.
- Dangerous point: the twist at s' is only ~η_{s'}^p, which can be X^{-6p}. Saved because a correction of step i depends on ζ_{s'} only if |x_{s'}|<=2L_i, so η_{s'}^p>=X_i^{-10p}, against the Lipschitz constant X_i^{-14p-2}.
- The base values of different modes are frozen at different radii L'_{j(m)-1}; so the "Hessian" is not symmetric. Lemma 3 is therefore stated with a separate set S^{(n)} for each n.
- The number of eigenvalues, (2K_ν+1)^{|S_ν|}·4d_ν², is inside 𝒦_ν<=X_ν^{1/20}; the gain is X_ν^{-b+6p}=X_ν^{-2}.

**(3) Number of modes and of k.** d_ν<=C(1+log X_ν)^A by (P2). In case (I) |S_ν|<=C log log X_ν because of |x_{s_{i+1}}|>=2|x_{s_i}|, so (2K_ν+1)^{|S_ν|}<=exp(C(log log X_ν)²). This is where lacunarity is needed (and in Lemma 3 (I)); for |S_ν| of order log X_ν this count would fail.

**(4) Constants independent of step and mode.**
- Normal form: finitely many polynomials, finitely many brackets; Taylor formula with integral remainder instead of an infinite series. All losses in the mode are powers <x_n>^A, absorbed by w(x_n)² or, in the KAM part, by X_ν^{1/20}.
- (4.5) holds with the constant 1 for every bounded analytic f; so the bounds (b) deteriorate only by Π(1+X_i^{-14p-2})<=2.
- δ_0 is chosen once: all conditions have the form C X_ν^{-c}(1+log X_ν)^A<=1 or 𝒦_ν<=X_ν^{1/20} with c=c(p)>0; they hold for all X_ν>=1/δ if δ<=δ_0.
- Dependence on S: in case (F) through C_S and |S|; in case (I) no constant depends on S.

**(5) Limit in infinitely many modes.** Each component converges uniformly with the weight ϱw(x_m); 𝓑_{2a}(ϱ) is compact in ℓ_a, so coordinatewise convergence is enough. The limit equation is taken in integral form, component by component; the frozen y_s, |x_s|>L_ν, disappear since Σy_s<∞. X_K is continuous on ℓ_a although K is only known through Γ (Prop. 1(iii)). The return to (NLS) is made for a C^1 curve in ℓ_a⊂l².

**(6) Order of the quantifiers.** θ(p), a(p,μ), then R_0(H,p) (Lemma 3, only the Λ-part, where λ cancels), then δ_0(H,p,λ,S).

**(7) Degenerate cases.** S_ν=∅ for small ν: there is no k≠0, F_ν=0, 𝒪_ν=𝒪_{ν-1}. 𝒩_ν=∅: d_ν=1, only the first condition in (4.1) remains. 𝒪_ν=∅ would make the induction void but not wrong; the measure estimate excludes it for small δ.

**(8) Exponent table** (powers of 1/X_ν; left side must exceed right side):
| use | left | right |
|---|---|---|
| start, R | 2M+2=100p+32 | 2B+B'=100p+25 |
| start, Z | 4B-1=160p+39 | 100p+25 |
| P^{high} | 3B/10=12p+3 | (2B+B')/10=10p+2.5 |
| quadratic term | B'-b-3/20=14p+2.85 | 10p+2.5 |
| P^{tail} | 3B-1/20 | 10p+2.5 |
| fresh R | 4M=200p+60 | 1.1(2B+B')=110p+27.5 |
| fresh Z (α) | 14J | 110p+27.5 |
| fresh Z (β) | 2B-1=80p+19 | 1.1B'=22p+5.5 |
| locality in (β) | 16J | 2B=80p+20 |
| corrections against twist | 14p+2 | 10p |
| measure | b-6p-1/20=1.95 | 1 |
| Q-independence | B'=20p+5 | b=6p+2 |

**(9) Numerical checks** (small scripts, floating point; they test identities and inequalities, they are not part of the proof): twist formula (2.1) for p=1,2,3 by phase averages; the five operators T_k against the bracket, eigenvalues ϑ_i±ϑ_j; {u_s,v_s}=-i; the exponent inequalities for p=1..7; Lemma 3, Λ-part, case (F): 23 random orthonormal bases of R^14 (p=1,2,3) with 3 good modes, the worst of them with 1-ψ_s² between 0.86θ and 0.99θ, and 11 delocalised modes: diagonal >=0.998pη^{p-1}, off-diagonal sum over all modes <=0.0033pη^{p-1} (proved: 0.99 and 0.01); Theorem 2, Step 3(b) on a 9x9 box, for all eigenvalues with ψ(0)²>1e-8: relative error 6e-8. The KAM iteration itself was not simulated.

**(10) Quoted facts:** Cauchy estimates, spectral theorem, min-max principle, Picard-Lindelöf, characters of T^S, multidimensional ergodic theorem, a.s. pure point spectrum (allowed by the statement). No KAM theorem is quoted.

**(11) Dead ends met.** (i) Truncating Z at L_ν by putting the farther tangential actions 0: the later shift of the old frequencies by the new y_s, multiplied by the deviation of Φ_ν from the identity, is too large by a power of X_ν. Cure: actions in L_ν<|x_s|<=2L_ν are frozen at y_s from the beginning. (ii) A Birkhoff normal form by an infinite Lie series with coefficient bounds: the powers <n,m>^{Aj} give factorial growth. Cure: one polynomial generator and a Taylor remainder.

**Where to look first for an error:** Lemma 1(b) (rates under brackets), Prop. 1(ii) (locality of R), (4.5), section 2.5 (α),(β), and the estimate of T^c in 2.6.

## 5. LOG (UTC, 22 Dec 2026; clock times, file timestamps where a file was saved)
- 13:38 start, statements copied. 13:42 first check for falsity, plan. 13:43 Theorem 2 written.
- 13:47 design of the proof of Theorem 1; dead end (i) found and cured. 13:52 exponents fixed.
- 13:53 sections 2.0-2.1; 13:57 sections 2.2-2.3; 13:58 sections 2.4-2.5; 13:59 sections 2.6-2.7 written.
- 14:01-14:04 numerical checks 1 and 2, first referee pass.
- 14:04-14:13 second referee pass, renaming of clashing symbols, numerical check 3, this file assembled. Corrections in the second pass: |v|<=R added in Theorem 2, Step 4 (the spectral measure is carried by I only for such v); the converse inclusion in Step 0 added. No repository, web search or git was used.

==================== END OF BLIND.md ====================
VERDICTS (repeated): Theorem 1 (F) RECONSTRUCTED; Theorem 1 (I) RECONSTRUCTED; Theorem 2 RECONSTRUCTED. No statement found false.
