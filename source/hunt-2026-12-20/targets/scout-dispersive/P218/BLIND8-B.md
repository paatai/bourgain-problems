<!-- Second blind reconstruction of the statements on dominant modes (Theorem F) and on d = 1 (Corollary G) for P218. Written by an AI agent
(Claude Opus 5.6, Grok Build cloud agent bc-3c9fa28d-0029-5f4a-91a0-e983477493ce) that saw only the statements, without a hint; sent in four parts, last one 16:01 UTC, 22 December 2026,
joined here without changes by the coordinator. It continues the same agent's first reconstruction (Theorem D), which has the sections 2.0 to 2.7 that are cited.
No human has checked this text. -->

VERDICTS (second task, final)
* Statement F: RECONSTRUCTED.
* Statement G: RECONSTRUCTED (every ε≠0).
Neither statement is false. No hint was needed. F rests on my first proof (BLIND.md 2.0-2.7): a gap there would also be a gap in F. The complete text of BLIND-FG.md follows in 4 parts; this is PART 1 of 4.

# BLIND-FG.md

Output of `date -u` when the statements were saved: Tue Dec 22 03:22:05 PM UTC 2026

## 0. STATEMENTS (word for word)

SETTING FOR STATEMENT F. As before ((P1) to (P4), H, (NLS)), with these two changes: the centre x_n of the mode n is a site at which |ψ_n| is maximal, and (P1) is replaced by the stronger assumption |ψ_n(x_n)|^2 >= c (1+|x_n|)^{-1} for all n.

DEFINITION. Let p >= 1 be an integer. The mode j is called p-dominant if
   4(p+1) Σ_x ψ_j(x)^{2p} ψ_n(x)^2 <= Σ_x ψ_j(x)^{2p+2}   for all modes n ≠ j.

STATEMENT F. Let p >= 1, λ ≠ 0. There is a > 0 depending only on p, d, μ, and there is R_0 >= 1 depending on H and p, such that the following holds. Let S = {s_1, s_2, ...} be an infinite set of p-dominant modes with |x_{s_1}| >= R_0 and |x_{s_{i+1}}| >= 2|x_{s_i}| for all i; put η_s := δ^2 e^{-4a|x_s|} for s in S. For all sufficiently small δ > 0 there is a compact set O in Y := Π_{s in S} [η_s, 2η_s] whose complement in Y has normalised product measure tending to 0 as δ -> 0, with the following property. For every y in O there are a continuous injective map U_y : T^S -> l^2(Z^d) and a vector ω(y) in R^S whose components are linearly independent over Q, such that for every φ in T^S the function u(t) := U_y(φ + tω(y)) is a solution of (NLS) for all real t. Moreover, uniformly in φ and y, |<U_y(φ),ψ_s> - y_s^{1/2} e^{-iφ_s}| <= (1/2) y_s^{1/2} for s in S, and |U_y(φ)(x)| <= Cδ e^{-a|x|} for all x in Z^d.

STATEMENT G (independent of the setting above). Let d = 1, let ε ≠ 0 be an arbitrary real number, let (V_x), x in Z, be independent and identically distributed with a bounded density of compact support, and let H = εΔ + V on l^2(Z), (Δu)(x) = u(x+1) + u(x-1). Almost surely H has pure point spectrum with simple eigenvalues; let ψ_n be its real normalised eigenfunctions and x_n a site at which |ψ_n| is maximal. Then almost surely, for every integer p >= 1, the set of the centres x_n of the p-dominant modes has positive lower density in Z; in particular there are infinitely many p-dominant modes. (Standard facts on one-dimensional random Schroedinger operators may be quoted: positivity of the Lyapunov exponent, localization with exponentially decaying eigenfunctions with a polynomial factor in the centre, spectral averaging, ergodicity.)

TASK. Begin with statement G, then F. For F it is enough to list exactly which places of the first proof use that the modes are good, and to give a complete proof of each of these places under the new assumption; say explicitly that all other places were checked. Reread everything as a hostile referee. Verdict separately for F and G: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample). If no plan for one of them: ask the coordinator for a hint. Interim state about 17:30 UTC, final by 20:30 UTC on 22 December 2026. No repository, no web search for the statements, no git. Save often.

## 1. VERDICTS

* Statement F: RECONSTRUCTED. The first proof (BLIND.md, 2.0-2.7) goes through with the same a=μ/(128J(p)); goodness was used only in the paragraph "Centres", in Lemma 3 and in three lines of 2.6; Lemma 3 is replaced by Lemma 3F below.
* Statement G: RECONSTRUCTED. Complete proof, for every ε≠0.
* None of the two statements is false.

## 2. PROOF OF STATEMENT G

### 2.0 Notation and quoted facts
supp g⊂[-R,R] (g = density of V_0); Ω:=[-R,R]^Z with the product topology and the product measure P; H_V:=εΔ+V; A:={v:g(v)>0}. An eigenfunction is a solution 0≠ψ∈l²(Z) of
 (G1) ε(ψ(x+1)+ψ(x-1))+V_xψ(x)=Eψ(x) for all x, E real.
(W) *Two solutions of (G1) on a half-line which are l² at infinity are proportional*, because ε(u(x+1)u'(x)-u(x)u'(x+1)) is constant and tends to 0.
Facts used:
(A) For every fixed real E almost surely (G1) has on every half-line a solution ≠0 that decays exponentially at infinity. (Furstenberg: the Lyapunov exponent is positive for EVERY E, since the law of V_0 is not a point mass; then Oseledets' theorem.)
(B) H_V has almost surely pure point, simple spectrum (given in the statement).
(C) Spectral averaging: fix (V_x)_{x≠0} and let m_v be the spectral measure of δ_0 for H_V with V_0=v; then ∫_Rm_v(B')dv=|B'| for Borel sets B'. (Proved in BLIND.md, section 3, Step 3(a); that proof is valid for all d and all real ε.)
(D) The ergodic theorem for the shift on (Ω,P).

### 2.1 The model operator: one defect in a constant background
Let v_1≠v_2 be two points of the support of the measure g(v)dv (a measure with a density has more than one point in its support). So P(|V_0-v_i|<=τ)>0 and |A∩[v_1-τ,v_1+τ]|>0 for every τ>0. Put W_0:=v_1, W_x:=v_2 for x≠0, H_0:=H_W. The numbers v_1-v_2 and ε are arbitrary, not small or large.
Let z be the root of 1/z-z=(v_1-v_2)/ε in (-1,1) (z²+((v_1-v_2)/ε)z-1=0 has two real roots with product -1, and ±1 are not roots; so exactly one root lies in (-1,1), and z≠0). Put
 E_0:=v_2+ε(z+1/z),  c:=((1-z²)/(1+z²))^{1/2},  ψ_0(x):=cz^{|x|};   ||ψ_0||=1, |E_0-v_2|>2|ε|.

**Lemma G1.** ψ_0 is an eigenfunction of H_0, and every eigenfunction of H_0 is a multiple of ψ_0.
*Proof.* Let φ be an eigenfunction for E. For x>=1 the coefficients are constant. If |E-v_2|<=2|ε|, no solution ≠0 on a half-line is l² (combinations of e^{±ikx}, or of (±1)^x and x(±1)^x); so φ=0 on x>=0, hence φ=0 by (G1). So |E-v_2|>2|ε| and φ(x)=φ(0)ζ^{|x|} for x>=0 and for x<=0, with 0<|ζ|<1, ε(ζ+1/ζ)=E-v_2, and φ(0)≠0. (G1) at x=0 says 2εζ+v_1=E=v_2+ε(ζ+1/ζ), that is 1/ζ-ζ=(v_1-v_2)/ε. So ζ=z. The same computation shows that ψ_0 is an eigenfunction. ∎

### 2.2 With positive probability H_V has an eigenfunction close to ψ_0
For 0<η<=1/4, L'>=1, τ'>0 let 𝒜(η,L',τ') be the set of the V∈Ω with |V_x-W_x|<=τ' for |x|<=L' for which H_V has an eigenfunction ψ (not necessarily normalised) with ||ψ-ψ_0||<=η.

**Proposition G2.** 𝒜(η,L',τ') is a closed subset of Ω and has positive probability.
(The danger is a resonance: another state far away with almost the same energy would split ψ_0 into two eigenfunctions with half of the mass each.)

*Closed.* Let V^{(k)}→V, V^{(k)}∈𝒜, with eigenfunctions ψ^{(k)}, eigenvalues E^{(k)}, |E^{(k)}|<=2|ε|+R. For a subsequence E^{(k)}→E and ψ^{(k)}→ψ weakly. Then ||ψ-ψ_0||<=η<1=||ψ_0||, so ψ≠0, and (G1) holds in the limit for each x.

*Step 1 (intervals I_0 and J).* For |E-v_2|>2|ε| let z_E∈(-1,1), ε(z_E+1/z_E)=E-v_2; z_E≠0 is continuous in E and z_{E_0}=z. Choose ι>0 such that on I_0:=[E_0-ι,E_0+ι] we have |E-v_2|>2|ε| and ||cz_E^{|·|}-ψ_0||<=η/2. Put τ_1:=min(τ',cι/12), J:=[v_1-τ_1,v_1+τ_1]. Then |A∩J|>0.
 (G2) *If V_0∈J, |V_x-v_2|<=τ_1 for 0<|x|<=L and 3R|z|^L<=τ_1, then m_{V_0}(I_0)>=c²/2.*
Proof: (H_V-E_0)ψ_0=(V-W)ψ_0 has norm <=τ_1+2R(Σ_{|x|>L}ψ_0(x)²)^{1/2}<=τ_1+2√2R|z|^L<=2τ_1<=cι/6. Let P_I be the spectral projection of H_V on I_0. Then ||(1-P_I)ψ_0||<=(cι/6)/ι=c/6, so ||P_Iδ_0||>=<P_Iδ_0,ψ_0>=ψ_0(0)-<δ_0,(1-P_I)ψ_0>>=5c/6, and m_{V_0}(I_0)=||P_Iδ_0||²>=c²/2. ∎

*Step 2 (data of the far region).* For V'∈[-R,R]^N let h be the operator (hf)(j)=ε(f(j+1)+f(j-1))+V'_jf(j) on l²({1,2,..}), f(0):=0, and m' the spectral measure of δ_1, which is a cyclic vector. Put Φ(E,V'):=∫(t-E)^{-2}dm'(t)∈(0,∞]. If Φ<∞, then f:=(h-E)^{-1}δ_1∈l² exists, ||f||²=Φ, and u(0):=1, u(j):=-εf(j) (j>=1) is the l² solution of (G1) (potential V'_j, j>=1) with u(0)=1; put q(E,V'):=u(1)=-εf(1). For M>=1 let
 T_M:={(E,V'):E∈I_0, Φ(E,V')<=M, |q(E,V')-1/z_E|>=1/M}.
T_M is a Borel set: Φ=lim_{κ↓0}||(h-E-iκ)^{-1}δ_1||² (monotone) and, where Φ<∞, q=-εlim_{κ↓0}<δ_1,(h-E-iκ)^{-1}δ_1> are limits of continuous functions of (E,V').
 (G3) *If the V'_j are i.i.d. with density g, then for every fixed E∈I_0 P((E,V')∉T_M)→0 as M→∞.*
Proof: By (A) there is a.s. a decaying solution u≠0 on {0,1,2,..}. Let r_j:=u(j)/u(j-1)∈R∪{∞}, j>=1. By (W) r_j is a function of V'_j,V'_{j+1},..; its law does not depend on j; and by (G1) at j: 1/r_j=(E-V'_j)/ε-r_{j+1} (=∞ if and only if r_{j+1}=∞). V'_j is independent of r_{j+1} and has a density, so P(1/r_j=m)=0 for every real m. For m=0: P(r_j=∞)=0 for all j; hence also P(1/r_j=∞)=P(r_{j+1}=∞)=0. So the law of r_1 has no atom in R∪{∞}, and a.s. u(0)≠0 and r_1≠1/z_E. Normalise u(0)=1. Then f:=-u/ε on {1,2,..} is l² and (h-E)f=δ_1. In the spectral representation L²(m') of h (δ_1↦1) this says (t-E)\hat f(t)=1, so m'({E})=0 and Φ=||f||²<∞, and q=r_1≠1/z_E. So a.s. (E,V')∈T_M for all large M. ∎
By dominated convergence β_M:=∫_{I_0}P((E,V')∉T_M)dE→0 as M→∞.

*Step 3 (a deterministic estimate).* **For every M>=1 there is L_M, and for every L>=L_M there is τ(L,M)>0, such that:** if E∈I_0, |V_x-v_2|<=τ(L,M) for 0<|x|<=L, and (E,V^+),(E,V^-)∈T_M, where V^±_j:=V_{±(L+j)} (j>=1), then there is w=w_E∈l²(Z) with w(0)=1 that solves (G1) at every x≠0, and ||w-z_E^{|·|}||<=η/2.
Proof: We construct w on x>=0; the left half-line is the same. Let u be the l² solution for x>=L+1 (potential V^+) with u(L)=1, u(L+1)=q; Σ_{x>=L}u(x)²=1+ε²Φ<=1+ε²M, so |q|<=(1+ε²M)^{1/2}. Continue u to 0<=x<=L by (G1).
*Constant case V_x=v_2 on [1,L].* Then u(x)=αz_E^{x-L}+βz_E^{L-x} on [0,L+1] with α+β=1, αz_E+β/z_E=q, that is α=(q-1/z_E)/(z_E-1/z_E). So C^{-1}M^{-1}<=|α|<=CM^{1/2} and |β|<=CM^{1/2}, C=C(ε,I_0). Let \bar z:=max_{I_0}|z_E|<1. For L>=L_M we get |u(0)|=|α||z_E|^{-L}|1+(β/α)z_E^{2L}|>=(1/2)|α||z_E|^{-L}. Put w:=u/u(0). For 0<=x<=L
 |w(x)-z_E^x|=|β||z_E^{L-x}-z_E^{L+x}|/|u(0)|<=CM^{3/2}\bar z^{2L-x},  and  (Σ_{x>L}w(x)²)^{1/2}<=(1+ε²M)^{1/2}·CM\bar z^L.
So ||(w-z_E^x)1_{x>=0}||<=CM^{3/2}\bar z^L, which is <=η/8 for L>=L_M, uniformly in E∈I_0 and V^+.
*General case.* For fixed L the numbers u(x), 0<=x<=L, are polynomials in V_1,..,V_L,E,q; so they are uniformly continuous for |V_x|<=R, E∈I_0, |q|<=(1+ε²M)^{1/2}, and |u(0)| has a positive lower bound in the constant case. The tail u(x), x>L, does not depend on V_1,..,V_L. So for small τ(L,M) the norm is <=η/4. Both half-lines together give <=η/2. ∎

*Step 4 (good and bad energies).* For V∈Ω and L let 𝒢:={E∈I_0:(E,V^+)∈T_M and (E,V^-)∈T_M}, B:=I_0\𝒢. These sets depend only on (V_x)_{|x|>L}, and by Fubini the expectation of |B| is <=2β_M, *for every L*. Fix M with 2β_M<=c²|A∩J|/8. By Chebyshev P(|B|<=c²|A∩J|/4)>=1/2. Then fix L>=max(L_M,L') with 3R|z|^L<=τ_1, then τ:=min(τ_1,τ(L,M)). Let 𝒱 be the event {|V_x-v_2|<=τ for 0<|x|<=L}∩{|B|<=c²|A∩J|/4} in the variables (V_x)_{x≠0}. By independence P(𝒱)>=(1/2)P(|V_0-v_2|<=τ)^{2L}>0.

*Step 5 (spectral averaging in V_0).* By (B) and Fubini, for a.e. (V_x)_{x≠0}∈𝒱 the operator H_V has pure point spectrum for a.e. V_0=v∈A. Fix such (V_x)_{x≠0}. Let 𝒵:={v∈A∩J:m_v(𝒢)=0}; this is a Borel set, because v↦m_v is weakly continuous (the moments are polynomials in v). For v∈𝒵 m_v(B)=m_v(I_0)>=c²/2 by (G2). So by (C) |𝒵|<=(2/c²)∫_Rm_v(B)dv=2|B|/c²<=|A∩J|/2. For a.e. v∈(A∩J)\𝒵, a set of measure >=|A∩J|/2, m_v is pure point and m_v(𝒢)>0, so m_v has an atom E∈𝒢. For such v let ψ be the projection of δ_0 on the eigenspace of E; ψ(0)=||ψ||²≠0. By (W) on both half-lines ψ=ψ(0)w_E, with w_E from Step 3. So cw_E is an eigenfunction of H_V and
 ||cw_E-ψ_0||<=c||w_E-z_E^{|·|}||+||cz_E^{|·|}-ψ_0||<=η/2+η/2=η.
Moreover |V_x-W_x|<=τ_1<=τ' for |x|<=L'. So V∈𝒜(η,L',τ'). As g>0 on A, the integral of g over these v is positive, that is, the conditional probability of 𝒜 given (V_x)_{x≠0} is positive for a.e. (V_x)_{x≠0}∈𝒱. Since P(𝒱)>0, P(𝒜)>0. ∎

### 2.3 Such an eigenfunction is p-dominant
**Proposition G3.** For every integer p>=1 there are η,L',τ' such that for every V∈𝒜(η,L',τ') and every eigenfunction ψ as in the definition of 𝒜 the function ψ_j:=ψ/||ψ|| satisfies |ψ_j(0)|>|ψ_j(x)| for all x≠0, and
 4(p+1)Σ_xψ_j(x)^{2p}φ(x)² <= Σ_xψ_j(x)^{2p+2} for every normalised eigenfunction φ of H_V orthogonal to ψ_j.
*Proof.* Otherwise there are V^{(k)}∈𝒜(1/k,k,1/k), k>=4, for which it fails. So V^{(k)}→W pointwise and ψ^{(k)}_j→ψ_0 in l². As |ψ_0(0)|=c and sup_{x≠0}|ψ_0(x)|=c|z|<c, the first property holds for large k. So there are normalised eigenfunctions φ^{(k)}⟂ψ_j^{(k)} which violate the inequality. For a subsequence φ^{(k)}→φ weakly and the eigenvalues converge to some E. Then φ∈l² solves (G1) for W and E, so φ is a multiple of ψ_0 by Lemma G1; and <φ,ψ_0>=lim<φ^{(k)},ψ_j^{(k)}>=0, because ψ_j^{(k)}→ψ_0 strongly. So φ=0, that is φ^{(k)}(x)→0 for every x. Hence for every K
 limsup_kΣ_xψ_j^{(k)}(x)^{2p}φ^{(k)}(x)² <= limsup_k[max_{|x|<=K}φ^{(k)}(x)²·Σ_xψ_j^{(k)}(x)^{2p}+sup_{|x|>K}ψ_j^{(k)}(x)^{2p}] <= (c|z|^{K+1})^{2p}
(Σ_xψ_j^{(k)}(x)^{2p}<=1, Σ_xφ^{(k)}(x)²=1). With K→∞ the left side is 0. But Σ_xψ_j^{(k)}(x)^{2p+2}→Σ_xψ_0(x)^{2p+2}>0. Contradiction. ∎

### 2.4 Conclusion
Fix p and take η,L',τ' from Prop. G3, 𝒜:=𝒜(η,L',τ'). Let (T^xV)_y:=V_{x+y}. H_{T^xV} is H_V translated by -x. So if T^xV∈𝒜 and H_V has simple pure point spectrum, then H_V has a p-dominant mode whose modulus has its *strict* maximum at x, so x is the centre of a p-dominant mode, whatever choice is made for centres in case of ties. By (D) almost surely
 lim_{N→∞}(2N+1)^{-1}#{|x|<=N:T^xV∈𝒜}=P(𝒜)>0  (also for the two half-lines separately).
So a.s. the set of the centres of p-dominant modes has lower density >=P(𝒜)>0. The intersection over the countably many p>=1 is still almost sure. A mode has one centre, so there are infinitely many p-dominant modes. ∎
**Statement G is true.**

## 3. PROOF OF STATEMENT F

Numbers (0.1)-(7.2), Lemma 1-3, Prop. 1 and sections 2.x refer to BLIND.md (first task). The exponents b, B, B', M, J, the rates β=μ/4, a=μ/(128J), w(x)=e^{-2a|x|} and the whole scheme are kept. So a depends on p and μ only. We are in the situation of case (I): η_s=δ²e^{-4a|x_s|}=δ²w(x_s)², C_S=1.

### 3.1 The places of the first proof that use that the modes are good
 (U1) 2.0, paragraph "Centres": the centre of a good mode was moved to the site of its large value.
 (U2) 2.2, Lemma 3, Part Λ: the lower bound of ∂²_{I_{s'}}Λ by (1-θ)^{p+1}, and the bound of the off-diagonal sum through Σ_xψ_{s'}(x)²(1-ψ_{s'}(x)²)<=2θ. Also Lemma 3, Part Z_j: these terms were compared with a diagonal of size η_{s'}^{p-1}, without small factor.
 (U3) 2.6, paragraph T^b: lower bound c_k of the derivative of the entries of T^b, by Lemma 3.
 (U4) 2.6, paragraph T^c: comparison of the Lipschitz constant of T^c with c_k/2.
 (U5) 2.6, last display: the bound of 4κ_ν/c_k.
There is no other place (see 3.4). What changes: the diagonal of the twist is now multiplied by D_{s'}=Σ_xψ_{s'}(x)^{2p+2}, which is not close to 1, only polynomially bounded below; and the sum over all normal modes in Lemma 3 is no longer small. It is not needed: an entry of T^b contains at most TWO normal frequencies, and p-dominance bounds each of them by 1/4 of the diagonal.

(U1) *under the new assumption.* The centres are the maximum sites, and (P2),(P3),(P4) are assumed for these centres. So nothing has to be moved, and (0.1),(0.2) hold as before.

### 3.2 (U2): the new twist lemma
**Lemma 3F.** Let S be as in Statement F and D_s:=Σ_xψ_s(x)^{2p+2}. There is R_0>=1, depending on H and p, such that for small δ the following holds for all ζ∈[1,2]^S (y_s=η_sζ_s), all s'∈S_*⊂S, and all choices of sets S^{(n)}⊂S with s'∈S^{(n)}, one for each mode n≠s':
 (F1) c<x_{s'}>^{-p-1} <= D_{s'} <= 1;
 (F2) λ^{-1}∂²_{I_{s'}}Z(y^{S_*}) >= 0.99·py_{s'}^{p-1}D_{s'};
 (F3) |λ|^{-1}|∂_{I_n}∂_{I_{s'}}Z(y^{S^{(n)}})| <= 0.26·py_{s'}^{p-1}D_{s'} for every single mode n≠s';
 (F4) |λ|^{-1}Σ_{s∈S,s≠s'}|∂_{I_s}∂_{I_{s'}}Z(y^{S^{(s)}})| <= 0.01·py_{s'}^{p-1}D_{s'}.
(Note the same factor y_{s'}^{p-1}, not η_{s'}^{p-1}, on all right sides: a loss of 2^{p-1} would destroy the comparison with 1/4.)
*Proof.* (F1): D_{s'}>=ψ_{s'}(x_{s'})^{2p+2}>=c^{p+1}<x_{s'}>^{-p-1} by the new (P1); D_{s'}<=Σ_xψ_{s'}(x)²=1.
*Geometry.* Put ξ:=|x_{s'}|>=R_0 and 𝒮(x):=Σ_{s∈S,s≠s'}ψ_s(x)²; 𝒮(x)<=Σ_nψ_n(x)²=1.
 (F5) Σ_xψ_{s'}(x)²𝒮(x) <= C<ξ>^Ae^{-(μ/4)ξ}.
Let first |x-x_{s'}|<=ξ/4. If s comes before s', then |x_s|<=ξ/2, |x|>=3ξ/4, |x-x_s|>=ξ/4 and ψ_s(x)²<=C<ξ>^Ae^{-(μ/2)ξ} by (P3); there are at most log_2ξ such s, because |x_{s_i}|>=2^{i-1}. If s is the k-th mode after s', then |x_s|>=2^kξ, |x|<=5ξ/4<=(5/8)|x_s|, |x-x_s|>=(3/8)|x_s| and ψ_s(x)²<=C<x_s>^Ae^{-(3μ/4)|x_s|}<=Ce^{-(μ/2)2^kξ}. So 𝒮(x)<=C<ξ>^Ae^{-(μ/2)ξ} for these x. On the other hand Σ_{|x-x_{s'}|>ξ/4}ψ_{s'}(x)²<=C<ξ>^Ae^{-(μ/4)ξ} by (P3), and there 𝒮<=1. This proves (F5).
*Part Λ=Z_{p+1}.* By (2.1) Λ=(λ/(p+1))Σ_xf_p(X(x)), X_l(x)=I_lψ_l(x)², f_p=Σ_{|α|=p+1}c_α²X^α with coefficients >=0. The monomial X_{s'}^{p+1} (coefficient 1) alone gives λ^{-1}∂²_{I_{s'}}Λ(y^{S_*})>=py_{s'}^{p-1}D_{s'}.
Let n≠s'. In ∂_{X_n}∂_{X_{s'}}f_p=Σ_αc_α²α_nα_{s'}X^{α-e_n-e_{s'}} the term α=pe_{s'}+e_n is (p+1)²pX_{s'}^{p-1} (c_α=p+1). For all other α we use c_α²<=(p+1)!c_α and Σ_αc_αα_nα_{s'}X^{α-e_n-e_{s'}}=∂_{X_n}∂_{X_{s'}}(Σ_lX_l)^{p+1}=(p+1)p(Σ_lX_l)^{p-1}, in which the term α=pe_{s'}+e_n is (p+1)pX_{s'}^{p-1}. So for X>=0
 0 <= ∂_{X_n}∂_{X_{s'}}f_p-(p+1)²pX_{s'}^{p-1} <= (p+1)!(p+1)p[(Σ_lX_l)^{p-1}-X_{s'}^{p-1}],
and [..]=0 for p=1, [..]<=(p-1)(Σ_{l≠s'}X_l)(Σ_lX_l)^{p-2} for p>=2. At I=y^{S^{(n)}} we have Σ_{l≠s'}X_l(x)<=2δ²𝒮(x), Σ_lX_l(x)<=2δ² and I_{s'}=y_{s'} (as s'∈S^{(n)}). Hence
 (F6) |λ|^{-1}|∂_{I_n}∂_{I_{s'}}Λ(y^{S^{(n)}})| <= p(p+1)y_{s'}^{p-1}Σ_xψ_{s'}(x)^{2p}ψ_n(x)² + C_pδ^{2(p-1)}Σ_xψ_n(x)²ψ_{s'}(x)²𝒮(x)   (second term only if p>=2).
*First term of (F6):* it is <=(1/4)py_{s'}^{p-1}D_{s'}, **exactly by p-dominance of s'**. Summed over n=s∈S, s≠s', it is <=p(p+1)y_{s'}^{p-1}Σ_xψ_{s'}(x)²𝒮(x)<=Cy_{s'}^{p-1}<ξ>^Ae^{-(μ/4)ξ} (ψ_{s'}^{2p}<=ψ_{s'}², (F5)).
*Second term of (F6):* even its sum over all modes n≠s' is <=Cδ^{2(p-1)}<ξ>^Ae^{-(μ/4)ξ} by Σ_nψ_n(x)²=1 and (F5). Since δ^{2(p-1)}=η_{s'}^{p-1}e^{4a(p-1)ξ} and 4a(p-1)<=4aJ=μ/32, it is <=Cy_{s'}^{p-1}<ξ>^Ae^{-(μ/8)ξ}.
By (F1) the exponentially small quantities are <=0.002·py_{s'}^{p-1}D_{s'} for ξ>=R_0, R_0 large. C, A, μ, c depend on H and p only (λ has been divided out), so R_0 depends on H and p only.
*Part Z_j, p+2<=j<=M.* y_s<=2δ²w(x_s)², so (1.4) with ϱ=2δ, base point x_{s'} and (0.1) give, for the sum over ALL modes n (n=s' included) and arbitrary sets S^{(n)}: Σ_n|∂_{I_{s'}}∂_{I_n}Z_j|<=C(δw(x_{s'}))^{2j-4}<ξ>^A=Cη_{s'}^{j-2}<ξ>^A<=Cη_{s'}^{p-1}·δ²e^{-4aξ}<ξ>^A, since j-2>=p and η_{s'}<=1. As e^{-4aξ}<ξ>^A<=C<ξ>^{-p-1}<=CD_{s'}, this is <=Cδ²y_{s'}^{p-1}D_{s'}, and the sum over j is <=0.001|λ|py_{s'}^{p-1}D_{s'} for small δ (depending on H,p,λ).
Adding up: (F2) 1-0.001>=0.99; (F3) 0.25+0.002+0.001<=0.26; (F4) 0.002+0.002+0.001<=0.01. ∎

### 3.3 (U3)-(U5): the measure of the excluded parameters
Everything in 2.6 before the paragraph T^b is unchanged: k∈Z^{S_ν}, 0<|k|_1<=K_ν, |k_{s'}|=|k|_∞>=1, t=ζ_{s'}, λk_{s'}>0, T=T^b+T^c.
(U3) *T^b.* The entries are k·ω^b+σ_1Ω^b_n+σ_2Ω^b_{n'}, σ_i∈{0,±1}, n,n'∈𝒩_ν (n=n' allowed). The t-derivative of the base value of a mode m is η_{s'}∂_{I_m}∂_{I_{s'}}Z(y^{S^{(m)}}) if s'∈S^{(m)}=S∩{|x|<=L'_{j(m)-1}}, and 0 otherwise; and s'∈S^{(s')}. At each t∈[1,2] all derivatives are taken at the same y=y(t), so by (F2),(F3),(F4) the t-derivative of every entry is
 >= |λ|pη_{s'}y_{s'}^{p-1}D_{s'}(0.99|k|_∞-0.01|k|_∞-0.26-0.26) >= 0.46|k|_∞|λ|pη_{s'}^pD_{s'} >= c_k:=0.4|λ|p|k|_∞η_{s'}^pD_{s'}   (as |k|_∞>=1, y_{s'}>=η_{s'}).
(For a mode m≠s' with s'∉S^{(m)} the derivative is 0, so the hypothesis s'∈S^{(n)} of Lemma 3F is no restriction.)
(U4) *T^c.* Its Lipschitz constant on the closed set ℓ={t∈[1,2]:ζ(t)∈𝒪_{ν-1}} is <=|k|_∞X_{i_0}^{-14p-2}, by the unchanged argument, i_0=min{i>=0:|x_{s'}|<=L'_i}. By (F1) and (3.1), applied to the additional pair C=1/c, A=p+1: D_{s'}>=c<L'_{i_0}>^{-p-1}>=X_{i_0}^{-1/20}, and η_{s'}^p>=X_{i_0}^{-10p} as before. So c_k/2>=0.2|λ|p|k|_∞X_{i_0}^{-10p-1/20}>=|k|_∞X_{i_0}^{-14p-2} for small δ. The extension of T^c to [1,2], the monotonicity \hat T(t')-\hat T(t)>=(c_k/2)(t'-t) and |{t:|τ_l(t)|<κ_ν}|<=4κ_ν/c_k follow as before.
(U5) For s'∈S_ν: η_{s'}^pD_{s'}>=X_ν^{-6p}·c<L_ν>^{-p-1}>=X_ν^{-6p-1/20}. So
 meas(𝒪_{ν-1}\𝒪_ν) <= (2K_ν+1)^{|S_ν|}·4·4d_ν²·max_k(4κ_ν/c_k) <= C𝒦_νX_ν^{-b+6p+1/20} <= CX_ν^{-2+1/10} <= X_ν^{-1},
and the sum over ν tends to 0 as δ→0. ∎

### 3.4 All other places were checked
I went through BLIND.md, sections 2.0-2.7, line by line and looked for every use of a property of S or of a mode of S. Outside (U1)-(U5) only the following is used, and all of it is contained in the hypotheses of Statement F:
- 2.0, 2.1 (Lemmas 1, 2, Prop. 1): S does not occur; only (P2),(P3),(P4), completeness, sup|E_n|<∞.
- 2.2: (2.1),(2.2) are identities/inequalities for all modes; (2.3) uses (1.4), (0.2) and y_s<=2δ²w(x_s)².
- 2.3: |x_{s_i}|>=2^{i-1} (from R_0>=1 and doubling) for |S_ν|<=C(1+log(1+log X_ν)) in (3.1); η_s=δ²w(x_s)²>=X_ν^{-6} for s∈S_ν; r_ν²<=η_s/8. No lower bound of |ψ_s| at the centre.
- 2.4 (KAM step): only |S_ν| and d_ν through 𝒦_ν, gauge invariance, (4.1), (4.2) (from (2.3)).
- 2.5 (new modes): only (1.4), (3.4), (3.5), Prop. 1(ii).
- 2.6: besides (U3)-(U5) only s'∈S_ν ⇒ η_{s'}>=X_ν^{-6}, s'∈S'_{i_0} ⇒ η_{s'}>=X_{i_0}^{-10}.
- 2.7: η_s^{1/2}=δw(x_s), (7.1), (P3); Q-independence from (4.1); injectivity from |<U_y,ψ_s>-y_s^{1/2}e^{-iφ_s}|<=(1/2)y_s^{1/2}.
So with Lemma 3F and 3.3 in place of Lemma 3 and the corresponding lines of 2.6, sections 2.0-2.7 prove Statement F, with the same a=μ/(128J(p)), with R_0=R_0(H,p) from Lemma 3F, and with a constant C in |U_y(φ)(x)|<=Cδe^{-a|x|} that depends on H, p, λ only. ∎
**Statement F is true.**

*Remarks.* (1) The new (P1) is not an extra assumption: by (P3) half of the mass of ψ_n lies within C(1+log<x_n>) of x_n, so max ψ_n²>=c(1+log<x_n>)^{-d}>=c'<x_n>^{-1}, and x_n is a maximum site. (Any bound D_s>=c<x_s>^{-A} would do in (U2),(U4),(U5).) (2) The constant 4(p+1) can be replaced by any constant >2(p+1): (F2),(F3) leave 1-2(p+1)/const>0 for the twist against two normal frequencies. (3) p-dominance is used at one place only, the first term of (F6). (4) Together with Statement G: in d=1, for every ε≠0, the set of centres of p-dominant modes is almost surely infinite, so it contains sequences with |x_{s_1}|>=R_0, |x_{s_{i+1}}|>=2|x_{s_i}|; F applies to them whenever H satisfies its assumptions (new (P1),(P2)-(P4)).

## 4. HOSTILE REFEREE REPORT
After writing I reread sections 2 and 3 line by line, and BLIND.md 2.0-2.7 once more with the hypotheses of F. One correction was made: in 2.2, Step 5, the exceptional set 𝒵 is now defined by m_v(𝒢)=0, so that it is clearly measurable. No gap found.

**Statement G**
- *Small disorder.* Nothing is perturbative in ε. A single defect v_1≠v_2 in a constant background has exactly one bound state in d=1, however small |v_1-v_2|/|ε| is; then |z| is close to 1, ψ_0 is wide and P(𝒜) is tiny, but positive.
- *Resonances* (the main danger; two states with exponentially close energies share the mass, and neither is p-dominant). They are excluded for most v=V_0: the law of the data (Φ,q) of the far region does not depend on L, so M is fixed BEFORE L, and the set B of bad energies has measure <=c²|A∩J|/4 with probability >=1/2 for every L. Spectral averaging turns |B| small into "few bad v".
- *The second bad event* |q-1/z_E|<1/M (α=0: the l² solution of the far region decays from x=L towards the defect instead of growing) is easily overlooked; for it the no-atom statement in (G3) is needed.
- *Order of the constants:* p → η,L',τ' (Prop. G3) → ι,τ_1,J → M → L → τ. No circle: (G2) needs only τ<=τ_1 and L large.
- *Strange densities.* g may be positive only on a set without interior; only |A∩J|>0 and P(|V_0-v_2|<=τ)>0 are used.
- *Where d=1 is used:* fact (A), the uniqueness (W), Lemma G1.
- *All other modes.* Prop. G3 compares ψ_j with every other eigenfunction at once, by compactness; no eigenvalue spacing is needed, and no rate is claimed.
- *Ties.* The maximum of the constructed modes is strict, so the choice of x_n plays no role.
- "Lower density" is meant for the intervals [-N,N]; it also holds for [0,N] and [-N,0].

**Statement F**
- *Factor y_{s'}^{p-1}.* Lemma 3 compared y_{s'}^{p-1}>=η_{s'}^{p-1} below with (2η_{s'})^{p-1} above; with p-dominance this loss (2^{p-1}) is not affordable. Lemma 3F keeps y_{s'}^{p-1} on both sides; allowed, because all entries of T^b are differentiated at the same y(t).
- *Two normal frequencies:* 0.99-0.01-0.26-0.26=0.46>0. The case n=n' (2ϑ_n) is included.
- *The sum over all normal modes* in Lemma 3 was more than needed: it was used only for s∈S and for single n. The Lipschitz bound (4.2) of Ω_ν uses (2.3), not Lemma 3.
- *The small factor D_{s'}>=c<x_{s'}>^{-p-1}* enters at three places: choice of R_0 (without λ), choice of δ_0 (with λ, Part Z_j), and one factor X^{1/20} each in (U4),(U5). The margins are 4p+1.95 in (U4) and 0.9 in (U5).
- *Different sets S^{(n)}* (frozen at different radii): Lemma 3F is stated for arbitrary S^{(n)}∋s'.
- F depends on the first proof: a gap in BLIND.md 2.0-2.7 would also be a gap here.

**Numerical checks** (floating point, not part of the proofs)
- check4.py, planted defect: ε=1, V uniform on [-1/2,1/2], v_1=-0.45, v_2=0.45, plateau |x|<=L (tolerance 10^{-3}, at the defect 10^{-2}), random outside, box of 1001 sites, 12 samples for each L. Number of samples in which the mode is p-dominant for p=1,2,3: L=10: 0,0,0; L=20: 10,10,7; L=40 and L=80: 12,12,12. Median distance to ψ_0: 0.081, 0.0040, 0.0024, 0.0028.
- check4.py, purely random V uniform on [-w/2,w/2], ε=1, box of 1000 sites, 4 samples, modes within 100 sites of the ends dropped, about 3200 modes for each w. Fraction of p-dominant modes, p=1: 0 (w=1), 0 (w=2), 0.010 (w=4), 0.099 (w=8), 0.32 (w=16); for w=1 none at all for p=1,2,3,6, for w=2 a single one (p=2). So for weak disorder they are too rare to be seen without planting; this is compatible with a positive but tiny density, it does not prove it.
- check5.py, Lemma 3F, Part Λ: exact second derivatives for 6 samples of a localised chain of 260 sites, S = lacunary p-dominant modes, 25 modes s' for each p=1,2,3, all normal modes: diagonal/(py^{p-1}D)>=1, largest single normal mode 0.2500, sum over tangential modes <10^{-9}, (F6) satisfied up to rounding (10^{-16}). Caveat: S was selected by p-dominance, so the value 1/4 of the leading term holds by construction; the test is one of (F6) and of the size of the extra terms.
- check6.py, resonances: same planted defect, box of 401 sites, far region fixed (5 samples), V_0 scanned over 401 equidistant values in [-0.5,-0.4]. L=20 (plateau too short): fraction of V_0 for which the mode is NOT p-dominant between 0 and 0.85 (p=1), 0 and 1 (p=2,3). L=30: 0 in all samples, p=1,2,3. (A resonance has a width of the order |z|^L, about 2·10^{-6} for L=30; the grid spacing is 2.5·10^{-4}, so the scan says that bad V_0 are rare, not that there are none.)
- The KAM iteration was not simulated.

**Quoted facts:** Furstenberg's theorem and Oseledets' theorem (fact (A)), almost sure pure point spectrum in d=1 (given), ergodic theorem, spectral theorem. Spectral averaging is proved in BLIND.md, section 3, Step 3(a).

## 5. LOG (UTC, 22 Dec 2026)
- 15:22 statements saved (compared later with the message by a script: identical). 15:27 plan for G and F saved.
- 15:35 proof of G written. 15:38 numerical check of G. 15:41 proof of F written. 15:42 numerical check of Lemma 3F.
- 15:43-15:59 referee pass over sections 2, 3 and over BLIND.md 2.0-2.7 under the hypotheses of F; correction in 2.2 Step 5, some wording; checks 4 and 5 repeated with the same seeds (same numbers), check 6; this file assembled.
- No repository, web search or git was used; no hint was needed.
