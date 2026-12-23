<!-- Blind reconstruction: P181, Theorem C (potential of a minimizer in a ball).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-8c59bc06-e79e-5293-abeb-ba35e8534232) that saw only the statement, six known facts of Bethuel, Orlandi and Smets (no hint), not our proof; last part sent 18:36 UTC, 22 December 2026;
2 part(s), joined here without changes by the coordinator. No human has checked this text. -->

Blind check of Theorem C (minimizers: ∫_{B_{R/2}} V_ε ≤ C E/log(R/ε)).
VERDICT: RECONSTRUCTED. The full statement is true, for all energies, with an absolute constant, given your facts (F1), (F2) with q=5/4, (F3), (F6). I took these facts as stated and did not re-derive them. (F4), (F5) are not used. I found no gap when I reread the proof.
This is part 1 of 2 of the complete BLIND.md: Sections 0-2 and Section 3 up to Step 1. Part 2 has Steps 2-6, the referee check and the remarks.

----- BLIND.md, part 1 of 2 -----

# BLIND.md

Started Tue 22 Dec 2026, 17:58 UTC (date -u). Proof found 18:15; text written and checked line by line until 18:35 UTC.
Rules kept: repository not opened, no web search, no git, no other agents.

## 0. Statement (word for word as received)

SETTING. B_R is a ball of radius R in R^3 and B_{R/2} the concentric ball. For 0 < eps and u in H^1(B_R;R^2)
   V_eps(u) = (1-|u|^2)^2/(4 eps^2),   e_eps(u) = |grad u|^2/2 + V_eps(u),   E_eps(u;A) = int_A e_eps(u) dx.

THEOREM C. There is an absolute constant C such that: if 0 < eps <= R/2, u in H^1(B_R;R^2), |u| <= 1, and u minimizes E_eps(.;B_R) among all maps in H^1(B_R;R^2) with the same trace on dB_R, then
   int_{B_{R/2}} V_eps(u) dx <= C E_eps(u;B_R) / log(R/eps).

FACTS that you may use without proof (Bethuel-Orlandi-Smets, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005) 319-355, in dimension 3). Let u solve -Delta u = eps^{-2} u(1-|u|^2) in B_1, |u| <= 1 (no minimality), k = log(1/eps), E = E_eps(u;B_1), Theta(x,r) = r^{-1} E_eps(u;B_r(x)). There are absolute constants C_0, s_0, eta_0, a_0 > 0 and C_q such that
 (F1) int_{B_{1/2}} V_eps(u) <= C_0 (E/k) log(2 + E/k).
 (F2) for 1 < q < 2: |grad u|_{L^q(B_{1/2})} <= C_q ( E/k + int_{B_1} |grad u| ).
 (F3) monotonicity: d/dr Theta(x,r) >= (2/r^2) int_{B_r(x)} V_eps(u).
 (F4) clearing-out: if B_r(x) is in B_1, r >= eps, and B_{r/2}(x) contains a point with |u| <= 1-s_0, then Theta(x,r) >= eta_0 log(r/eps).
 (F5) if |u| > 1-s_0 in B_r(x), r >= eps, dist(x,dB_1) > sqrt(eps), Theta(x,r) <= (r/eps)^{a_0}, then V_eps(u) <= C_0 (eps^2/r^4)(1+Theta(x,r))^2 in B_{r/2}(x).
 (F6) |grad u| <= C_0/eps in B_{1-eps}.
So Theorem C says that for minimizers the factor log(2+E/k) in (F1) can be removed. (Bethuel, Orlandi and Smets wrote that this is "tempting to believe" for suitable energy ranges.) For solutions that are not minimizers the factor cannot be removed in general.

## 1. Verdict and idea

VERDICT: RECONSTRUCTED. Theorem C is true, for all energies, with an absolute constant. Of the facts I use (F1); (F2) for one fixed exponent q>1 (I take q=5/4); (F3) only in the form "r ↦ Θ(x,r) is nondecreasing"; (F6) only as a crude polynomial bound. (F4) and (F5) are not used. Minimality is used once, for inequality (2.1).

Idea. (i) For a minimizer the energy in a ball is at most C·k times the L¹-norm of ∇u on the sphere (one unwinds the phase next to the sphere). (ii) So if the density Θ/k is ≥ D near a point x at scale √ε, then the scale-invariant L¹-norm of ∇u on B_r(x) is ≥ cD at every scale r between √ε and 1. By (F2), at most of these scales the points of B_r(x) with |∇u| ≈ D/r fill a fixed fraction of B_r(x). (iii) For different r these sets are different (the value |∇u(y)| determines r), each has energy ≥ c r D², and there are about k dyadic scales. So the points of density ≈ D carry at most the fraction C/D of the total energy. (iv) (F1), used only on balls of radius √ε, loses the factor log(2+D). The sum of (1/D)·log(2+D) over D=2^j converges, so no logarithm is left.

## 2. Could the statement be false? (checks made before the proof)

* E/k ≤ 1: (F1) gives the claim for every solution.
* D parallel vortex lines in a bundle of width between ε and √ε: V is between cD and CD² per unit length, but the far field |∇u| ≈ D/dist costs cD²k. So V·k/E ≤ C.
* E/k a power of 1/ε: the plane waves u = (1−l²)^{1/2} exp(i l x_1/ε) are exact solutions with V/E = l²/(2−l²). For l² ≫ 1/k they would contradict the statement if they were minimizers. They are not: then l/ε ≫ k, and unwinding the phase in a thin layer costs only C k l/ε ≪ (l/ε)². (Quick 2D gradient-flow test, unit square, ε=1/32, boundary values e^{iGx_1}, G=4π: energy 73 when started from the plane wave, 29 when started from other initial values.)
* Solutions that need the logarithm have (heuristically) about r^α N vortices in B_r but a much smaller total degree. Then the L¹-norm of ∇u is much smaller than E/k, (2.1) fails, and they are not minimizers.

## 3. Proof

Notation. C denotes absolute constants that may change from line to line; C_1, C_3, A, L, ε_0 are fixed absolute constants. 𝔻 = open unit disc in R², 𝔻_{1/2} = {|a|<1/2}, S¹ = ∂𝔻. S² = ∂B_1, σ = area on S², ω = points of S²; on spheres ∇ is the tangential gradient. For B_r(x) ⊂ B_1 let
   Θ(x,r) = r^{-1} E_ε(u;B_r(x)),   N(x,r) = r^{-2} ∫_{B_r(x)} |∇u| dy   (so N(x,r) ≤ 4 N(x,2r)).

### Step 0. Reductions
Replacing u by u(x_0+R·) and ε by ε/R we may assume R=1, 0<ε≤1/2; k=log(1/ε), E=E_ε(u;B_1). Let ε_0>0 be a small absolute constant, fixed by finitely many conditions below. If ε≥ε_0 then ∫_{B_{1/2}}V_ε(u) ≤ E ≤ log(1/ε_0)·E/k. So let ε<ε_0; in particular k≥1000. There is no constraint in the minimization, so −Δu=ε^{-2}u(1−|u|²) weakly; the right side is bounded, hence u∈C^∞(B_1). The facts hold on B_1 and, by scaling, on every ball B_r(x)⊂B_1 with r>ε (ũ(y)=u(x+ry), ε̃=ε/r, E_ε̃(ũ;B_1)=Θ(x,r), ∫_{B_1}|∇ũ|=N(x,r)):
 (F1') ∫_{B_{r/2}(x)} V_ε(u) ≤ C_0 r · [Θ(x,r)/log(r/ε)] · log(2+Θ(x,r)/log(r/ε));
 (F2') r^{1−3/q} ‖∇u‖_{L^q(B_{r/2}(x))} ≤ C_q ( Θ(x,r)/log(r/ε) + N(x,r) );
 (F3') Θ(x,·) is nondecreasing;
 (F6') |∇u| ≤ C_0/ε and e_ε(u) ≤ C ε^{-2} in B_{3/4}.

### Step 1. Extension lemma (no equation, no minimality)
LEMMA 1. There is an absolute constant C_1≥1 such that for 0<ε≤1/2 and g∈C^∞(S²;R²), |g|≤1, there is a Lipschitz map v on the closed ball B_1 with |v|≤1, v=g on S² and
   E_ε(v;B_1) ≤ C_1 { log(1/ε) ∫_{S²}|∇g|dσ + ε ∫_{S²}(½|∇g|²+V_ε(g))dσ }.          (1.1)

Proof. (a) Projection to S¹. For a∈𝔻_{1/2} and y in the closed disc, y≠a, let p_a(y)∈S¹ be the point where the ray from a through y meets S¹. Then
 (i) p_a(y)=y if |y|=1;  (ii) p_a is smooth for y≠a and |∇p_a(y)|≤3/|y−a|;  (iii) |p_a(y)−y|≤8(1−|y|).
For (ii): p_a(y)=a+τ(e)e with e=(y−a)/|y−a| and τ(e)=−a·e+(1−|a|²+(a·e)²)^{1/2}≤3/2; the derivative of τ in the angle of e is ≤1 in absolute value, and |∇e|≤1/|y−a|. For (iii): if |y|≤3/4, the right side is ≥2. If |y|≥3/4 and s=|p_a(y)−y|, then 1=|y+se|²≥|y|²+2s y·e and y·e=(|y|²−a·y)/|y−a|≥(|y|²−|y|/2)/(|y|+1/2)≥3/20, so s≤(20/3)(1−|y|).
By Sard's theorem a.e. a∈𝔻_{1/2} is a regular value of g. For such a the set K=g^{-1}(a) is finite, ĝ=p_a∘g is smooth on S²∖K with values in S¹, and |∇ĝ|≤3|∇g|/|g−a|. For every y, ∫_{𝔻_{1/2}}da/|y−a|≤∫_{|b|<1/2}db/|b|=π, and |𝔻_{1/2}|=π/4. So by Fubini the mean over a of ∫|∇ĝ|dσ is ≤12∫|∇g|dσ, and we can fix a regular value a with
   ∫_{S²}|∇ĝ|dσ ≤ 12∫_{S²}|∇g|dσ.
As ĝ is bounded and smooth off a finite set, ĝ∈W^{1,1}(S²).

(b) Lifting with a random cut. Let 0<δ<1, t∈[0,2π). Put β(θ)=θ on [0,2π−δ] and β(θ)=(2π−δ)(2π−θ)/δ on [2π−δ,2π]. Since β(0)=β(2π)=0, b_t(e^{i(t+θ)})=β(θ) defines a Lipschitz function b_t:S¹→[0,2π]. With the arc I_t={e^{i(t+θ)}: 2π−δ<θ<2π} we have |b_t'|≤1 off I_t, |b_t'|≤2π/δ on I_t, and exp(i(t+b_t(z)))=z for z∈S¹∖I_t. Put ψ=b_t∘ĝ∈W^{1,1}(S²), 0≤ψ≤2π, and Z={ĝ∈I_t}. A given z∈S¹ lies in I_t for a set of t of measure δ. So the mean over t of ∫|∇ψ|dσ is ≤2∫|∇ĝ|dσ and the mean of σ(Z) is 4π·δ/(2π)=2δ. By Chebyshev's inequality we can fix t with
   T:=∫_{S²}|∇ψ|dσ ≤ 6∫|∇ĝ|dσ ≤ 72∫_{S²}|∇g|dσ,   σ(Z)≤6δ;   e^{i(t+ψ)}=ĝ on S²∖(K∪Z).          (1.2)

(c) Mollification. For 0<s≤1/2 let cap(ω,s)={ω'∈S²:|ω'−ω|<s}; its area is exactly πs². Let η≥0 be smooth on [0,∞), supported in [0,1), constant near 0, with 2π∫_0^1η(l)l dl=1, and
   ψ_s(ω)=∫_{S²}s^{-2}η(|ω−ω'|/s)ψ(ω')dσ(ω').
The kernel has total mass 1 for all ω,s (because σ(cap(ω,l))=πl²). Its derivatives in s and in ω are bounded by Cs^{-3}, vanish for ω'∉cap(ω,s) and have integral 0 in ω'. So we may subtract from ψ its mean m over cap(ω,s). With 0≤ψ≤2π, respectively with Poincaré's inequality on cap(ω,s) (constant Cs), we get
   |∂_sψ_s(ω)|+|∇ψ_s(ω)| ≤ Cs^{-3}∫_{cap(ω,s)}|ψ−m|dσ ≤ C min{ 1/s , s^{-2}∫_{cap(ω,s)}|∇ψ|dσ }.          (1.3)
Integrate over ω (Fubini, σ(cap)=πs²); for the square use the product of the two bounds:
   ∫_{S²}(|∂_sψ_s|+|∇ψ_s|)dσ ≤ CT,   ∫_{S²}(|∂_sψ_s|+|∇ψ_s|)²dσ ≤ CT/s.          (1.4)
Since ψ_s→ψ in L¹(S²) as s→0, the first bound gives
   ∫_{S²}|ψ_s−ψ|dσ ≤ CsT.          (1.5)

(d) The map. Let Ψ(rω)=ψ_{1−r}(ω) for 1/2≤r≤1−ε and Ψ(rω)=m_0+2r(ψ_{1/2}(ω)−m_0) for r≤1/2, where m_0=ψ_{1/2}(ω_0), ω_0 fixed. Let h=exp(i(t+ψ_ε)):S²→S¹ and
   v(rω)=exp(i(t+Ψ(rω))) for r≤1−ε;   v(rω)=(1−θ)g(ω)+θh(ω), θ=(1−r)/ε, for 1−ε≤r≤1.
v is Lipschitz, |v|≤1, v=g on S².
- Ball r≤1/2. By (1.3) for s=1/2, |∇Ψ|≤C min{1,T}, so ∫|∇Ψ|²≤C min{1,T}²≤CT.
- Shell 1/2≤r≤1−ε. |∇Ψ|²≤4(|∂_sψ_s|+|∇ψ_s|)² with s=1−r, so by (1.4) ∫|∇Ψ|²≤∫_ε^{1/2}(CT/s)ds≤CT log(1/ε).
  Since |v|=1 for r≤1−ε and log(1/ε)≥log 2, these two parts give E_ε(v;B_{1−ε})≤CT log(1/ε).
- Layer 1−ε<r<1, gradient. |∂_rv|=|g−h|/ε, the tangential part is ≤(|∇g|+|∇h|)/r, and ∫|∇h|²=∫|∇ψ_ε|²≤CT/ε by (1.4). So ∫_{layer}½|∇v|² ≤ (1/2ε)∫|g−h|²dσ+ε∫|∇g|²dσ+CT.
- Layer, potential. Since |h|=1, 1−|v|²=(1−θ)(1−|g|²)+θ(1−θ)|g−h|². With |g−h|≤2 this gives (1−|v|²)²≤2(1−|g|²)²+½|g−h|², so ∫_{layer}V_ε(v) ≤ 2ε∫V_ε(g)dσ+(1/8ε)∫|g−h|²dσ.
- The term |g−h|². By (iii), |g−ĝ|≤8(1−|g|²), so ∫|g−ĝ|²≤256ε²∫V_ε(g)dσ. By (1.2), (1.5), ∫|ĝ−h|²≤2∫|ĝ−h|≤2(2σ(Z)+∫|ψ−ψ_ε|)≤24δ+CεT. So (1/ε)∫|g−h|²dσ ≤ Cε∫V_ε(g)dσ+Cδ/ε+CT.
Sum: E_ε(v;B_1) ≤ C{ T log(1/ε)+ε∫_{S²}(½|∇g|²+V_ε(g))dσ+δ/ε }, C independent of δ. If the integral over S² is 0, then g is a constant of modulus 1 and v=g works. Otherwise take δ≤ε²∫_{S²}(½|∇g|²+V_ε(g))dσ and use T≤72∫|∇g|dσ. ∎

----- end of part 1 of 2; part 2 follows -----

Blind check of Theorem C (minimizers: ∫_{B_{R/2}} V_ε ≤ C E/log(R/ε)).
VERDICT: RECONSTRUCTED. Full statement, all energies, absolute constant, given your facts (F1), (F2) with q=5/4, (F3), (F6), taken as stated.
This is part 2 of 2 of the complete BLIND.md: Steps 2-6 of the proof, the referee check, remarks. Part 1 (sent just before) has the statement, notation, Step 0 and the extension lemma (Lemma 1, inequality (1.1)). If you read only one remark: (R5) says what is left without (F2), namely the bound C(E/k)(log(2+log k))².

----- BLIND.md, part 2 of 2 -----

### Step 2. The only use of minimality
Let r≥2ε and let the closed ball B_{2r}(x) lie in the open ball B_1. For r<r'<2r apply Lemma 1 to g(ω)=u(x+r'ω) with ε/r'≤1/2 in place of ε. Let w(y)=v((y−x)/r') in B_{r'}(x) and w=u elsewhere. Then w∈H^1(B_1;R²) has the same trace as u on ∂B_1, so E_ε(u;B_1)≤E_ε(w;B_1), i.e. E_ε(u;B_{r'}(x))≤r'·E_{ε/r'}(v;B_1). After scaling (tangential derivatives are bounded by full ones), (1.1) gives
   E_ε(u;B_{r'}(x)) ≤ C_1 { log(r'/ε) ∫_{∂B_{r'}(x)}|∇u|dσ + ε ∫_{∂B_{r'}(x)} e_ε(u)dσ }.
The left side is ≥E_ε(u;B_r(x)). Integrate over r'∈(r,2r) and divide by r²:
   Θ(x,r) ≤ 4C_1 { log(2r/ε) N(x,2r) + (ε/r) Θ(x,2r) }.          (2.1)

### Step 3. Good scales
Let ρ=ε^{1/2}, r_m=2^{-m}. Let m_1 be the largest integer with r_{m_1}≥2ρ; so k/(2 log 2)−2 < m_1 ≤ k/(2 log 2)−1. In this step x∈B_{1/2} is a point with
   Θ(x,ρ) ≥ k.          (3.0)
For 2≤m≤m_1 we have B_{r_m}(x)⊂B_{3/4} and r_{m+1}≥ρ≥2ε. So (2.1) with r=r_{m+1} gives Θ(x,r_{m+1}) ≤ 4C_1{ k N(x,r_m)+ε^{1/2}Θ(x,r_m) }.

(3a) The error term. Let F={2≤m≤m_1 : Θ(x,r_{m+1}) ≤ 8C_1ε^{1/2}Θ(x,r_m)}. If m∉F, the error term is at most half of the left side, hence
   Θ(x,r_{m+1}) ≤ 8C_1 k N(x,r_m)   for 2≤m≤m_1, m∉F.          (3.1)
Moreover #F≤4. Otherwise multiply the ratios Θ(x,r_{m+1})/Θ(x,r_m) over m=2,…,m_1; all are ≤1 by (F3') and at least five are ≤8C_1ε^{1/2}<1. With (3.0) and (F6'): k≤Θ(x,ρ)≤Θ(x,r_{m_1+1})≤(8C_1ε^{1/2})^5Θ(x,1/4)≤Cε^{5/2}ε^{-2}=Cε^{1/2}, impossible for ε<ε_0.

(3b) Doubling of N at most scales. Let M=max({2,…,m_1}∖F), so M≥m_1−4. By (3.1) and (3.0), N(x,r_M)≥1/(8C_1). Let a_m=log N(x,r_m), 2≤m≤M. Since N(x,r_m)≥N(x,r_{m+1})/4, all a_m are finite, a_m≥−log(8C_1)−3 log 4 for M−3≤m≤M, and a_{m−4}−a_m≥−4 log 4 for 6≤m≤M. By (F6'), a_m≤k+C. So
   Σ_{m=6}^{M}(a_{m−4}−a_m) = Σ_{m=2}^{5}a_m − Σ_{m=M−3}^{M}a_m ≤ 4k+C_3.
Let A=e^{100} and F'={6≤m≤M : N(x,r_{m−4})>A·N(x,r_m)}. Then 100·#F'−(4 log 4)M≤4k+C_3. As M≤0.73k, #F'≤(8.1k+C_3)/100≤k/10.

(3c) Let G(x)={6≤m≤M : m∉F' and m, m−2, m−3∉F}. Then #G(x)≥(M−5)−k/10−12≥(0.72k−6)−5−0.1k−12≥k/2. For m∈G(x) and r=r_m:
   N(x,2^i r) ≤ 4^{4−i}N(x,16r) ≤ 256A·N(x,r)   (0≤i≤4);          (3.2)
   N(x,r) ≥ Θ(x,r/2)/(8C_1k) ≥ Θ(x,ρ)/(8C_1k);          (3.3)
   Θ(x,2r) ≤ 8C_1kN(x,4r) ≤ CkN(x,r),   Θ(x,4r) ≤ 8C_1kN(x,8r) ≤ CkN(x,r).          (3.4)
((3.3) is (3.1) for the index m; (3.4) is (3.1) for the indices m−2 and m−3, together with (3.2).)

### Step 4. A fixed part of the L¹-norm sits on one level of |∇u|
CLAIM. There is an absolute constant L≥1 such that for x as in (3.0), m∈G(x), r=r_m, N=N(x,r), the set
   A_m(x)={ y∈B_r(x) : N/(20r) ≤ |∇u(y)| ≤ LN/r }   satisfies   ∫_{A_m(x)}½|∇u|²dy ≥ rN²/80.          (4.1)
Proof. Let f=|∇u|, B=B_r(x), q=5/4. By definition ∫_B f=r²N. Apply (F2') on B_{2r}(x). As log(2r/ε)≥log(ρ/ε)=k/2, (3.4) and (3.2) give (2r)^{1−3/q}‖f‖_{L^q(B)} ≤ C(Θ(x,2r)/k+N(x,2r)) ≤ CN, i.e. ∫_B f^q ≤ C r^{3−q}N^q. Hence
   ∫_{B∩{f>LN/r}}f ≤ (LN/r)^{1−q}∫_B f^q ≤ C L^{1−q}r²N ≤ r²N/4 for a suitable absolute L,
   ∫_{B∩{f<N/(20r)}}f ≤ (N/(20r))(4π/3)r³ ≤ r²N/4.
So ∫_{A_m(x)}f≥r²N/2. Since f≥N/(20r) on A_m(x), (4.1) follows. ∎

### Step 5. Points of high density carry little energy
For j=0,1,2,… let H_j={x∈B_{1/2} : 2^jk≤Θ(x,ρ)<2^{j+1}k}. Let X_j be a maximal subset of H_j with mutual distances ≥ρ/2. The balls B_{ρ/2}(z), z∈X_j, cover H_j, and no point lies in more than 5³=125 of the balls B_ρ(z), z∈X_j. Let W_j=Σ_{z∈X_j}E_ε(u;B_ρ(z)).
CLAIM.   W_j ≤ C 2^{-j} E.          (5.1)
Proof. Every z∈X_j satisfies (3.0). Let X_{j,m}={z∈X_j : m∈G(z)} and let Y_m be a maximal subset of X_{j,m} with mutual distances ≥2r_m (j is fixed, Y_m depends on j). Since #G(z)≥k/2 for all z∈X_j,
   (k/2)W_j ≤ Σ_m Σ_{z∈X_{j,m}} E_ε(u;B_ρ(z)).
Every z∈X_{j,m} satisfies |z−x|<2r_m for some x∈Y_m, and then B_ρ(z)⊂B_{3r_m}(x). By the overlap bound, (3.4) and (4.1),
   Σ_{z∈X_{j,m}}E_ε(u;B_ρ(z)) ≤ 125 Σ_{x∈Y_m}4r_mΘ(x,4r_m) ≤ Ck Σ_{x∈Y_m}r_mN(x,r_m) ≤ Ck Σ_{x∈Y_m}N(x,r_m)^{-1}∫_{A_m(x)}½|∇u|²dy.
Summing over m and dividing by k/2,
   W_j ≤ C∫_{B_1}½|∇u(y)|²Q(y)dy,   Q(y)=Σ_m Σ_{x∈Y_m}1_{A_m(x)}(y)/N(x,r_m).
Fix y and let f=|∇u(y)|. If y∈A_m(x) with x∈Y_m, then f>0, 1/N(x,r_m)≤L/(r_mf), and by (3.3) 2^j/(8C_1)≤N(x,r_m)≤20r_mf. So only those m contribute for which r_m≥r_*:=2^j/(160C_1f), and for each m at most one x∈Y_m contributes, because the balls B_{r_m}(x), x∈Y_m, are disjoint. Therefore
   Q(y) ≤ Σ_{m: 2^{-m}≥r_*} L2^m/f ≤ 2L/(r_*f) = 320C_1L·2^{-j}. ∎

### Step 6. Conclusion
Let H_*={x∈B_{1/2} : Θ(x,ρ)<k} and let X_* be a maximal subset of H_* with mutual distances ≥ρ/2. By (F1') on B_ρ(z), with log(ρ/ε)=k/2,
   ∫_{B_{ρ/2}(z)}V_ε(u)dy ≤ (2C_0/k)·E_ε(u;B_ρ(z))·log(2+2Θ(z,ρ)/k).
The logarithm is ≤log 4 for z∈X_*, and ≤log(2+2^{j+2})≤j+3 for z∈X_j. Since B_{1/2} is the union of H_* and the H_j,
   ∫_{B_{1/2}}V_ε(u)dx ≤ (C/k){ Σ_{z∈X_*}E_ε(u;B_ρ(z))+Σ_{j≥0}(j+3)W_j } ≤ (C/k){ 125E+CΣ_{j≥0}(j+3)2^{-j}E } ≤ CE/k. ∎

## 4. Reading the proof as a hostile referee

1. Where is minimality used? Only in (2.1): comparison of u with w on balls B_{r'}(x)⊂B_{3/4}, √ε≤r'≤1/4. All other steps hold for every solution. Without minimality (2.1) is false in general, because the normalized L¹-norm of ∇u can be much smaller than Θ/k.
2. Are the constants absolute? C_1 comes from Lemma 1 (Poincaré on caps, fixed kernel η). A=e^{100}. L depends on C_{5/4}, C_1, A. C_3 depends on C_0, C_1. ε_0 depends on these only. Nothing depends on u, E or ε. The parameter δ of Lemma 1 is chosen after ε and g, but the constants do not depend on it.
3. Scales between ε and 1. Only balls with radii in [√ε,1/4] occur; there log(r/ε) is between k/2 and k. On balls of radius √ε only (F1) is used. The comparison map of Lemma 1 uses all distances s∈[ε,1/2] from the sphere (after scaling); each dyadic s costs at most CT, which gives the factor log(1/ε) in (1.1).
4. Sums over scales. The number of scales (about k) appears once as a gain (left side of the double counting in Step 5) and once as the factor k in (3.4). The sum over m in Q(y) is geometric, because N(x,r_m)≥c r_m|∇u(y)| on A_m(x) and r_m≥r_*. The sum over j is Σ(j+3)2^{-j}.
5. Points where the density changes quickly. No pinching of Θ is assumed; Θ(x,·) may grow by any factor up to Cε^{-2} between √ε and 1/4. N(x,·) is not monotone. The scales at which N grows by more than the factor e^{100} within four dyadic steps are at most k/10, the scales at which the error term of (2.1) matters are at most 4. The good scales depend on the point; this is why Step 5 counts pairs (z,m) and chooses Y_m separately for each m.
6. Large energy. No upper bound for E/k is assumed. (F6') gives Θ(x,1/4)≤Cε^{-2} and N≤C/ε, which costs only a multiple of k in (3b).
7. Small energy. If all Θ(x,ρ)<k, only H_* occurs and (F1) alone gives the result.
8. Regularity. u is smooth inside B_1, so Sard's theorem applies on every sphere used; w is H^1 because v=u on ∂B_{r'}(x) and v is Lipschitz.
9. Consistency test of Lemma 1. For D vortices near one pole and D antivortices near the other the lemma gives CkD also when D≫k, although D lines through the ball would cost about D². This is correct: the phase can be unwound near the sphere, with energy about k per unit length of the D curves {ĝ=e^{it}}. I also checked the construction numerically (flat torus instead of S², random maps with up to several hundred vortices, ε from 1/32 to 1/256): the quotient of the two sides of (1.1) without C_1 was between 1.0 and 2.4.
10. What the proof takes from outside: (F1) and (F2). For (F2) any single exponent q>1 is enough.

## 5. Remarks

(R1) (F1) and (F2) are needed only for energies ≤Ck². By Cauchy–Schwarz N(x,2r)≤CΘ(x,2r)^{1/2}, so (2.1) gives Θ(x,r)≤C{kΘ(x,2r)^{1/2}+(ε/r)Θ(x,2r)}. Iterating from Θ(x,1/4)≤Cε^{-2} one finds Θ(x,r)≤Ck² for x∈B_{1/2} and √ε≤r≤c/k. In Step 3 one can drop the O(log k) scales above c/k.
(R2) Instead of minimality it is enough that u solves the equation, |u|≤1, and E_ε(u;B_{r'}(x))≤K·E_ε(w;B_{r'}(x)) for all w with w=u on ∂B_{r'}(x), for the balls B_{r'}(x)⊂B_{3/4}. Then the theorem holds with C=C(K).
(R3) By-product (minimizers): for ε<ε_0 and λ≥1, the balls B_{√ε/2}(x) with x∈B_{1/2}, Θ(x,√ε)≥λk, together contain at most the energy (C/λ)E.
(R4) On (F2) (sketch, not needed for the proof). By (R1) it is used only with q=5/4 on balls with k≤Θ≤Ck². In this range it also follows from classical facts. For j=u×∇u one has div j=0 and curl j=2J(u). The Jacobian estimate of Jerrard and Soner (Calc. Var. 14 (2002)) bounds ∫J(u)·Φ, Φ∈C_c^{0,β}, by C(E/k)‖Φ‖_∞ plus an error Cε^α(1+E)‖Φ‖_{C^{0,β}}; potential estimates give ‖j‖_{L^q(B_{1/2})}≤C(E/k+∫_{B_1}|∇u|+ε^α(1+E)) for q<3/2. By (F4) the √ε-neighbourhood of {|u|≤1−s_0} has volume ≤CεE/k, so by Hölder it contributes ≤Cε^α(1+E) to ‖∇u‖_{L^q}. Outside it (F5) and the equation for |u|² give ‖∇|u|‖_{L²}≤Cε^{1/2}(1+E). For k≤E≤Ck² all error terms are ≤CE/k.
(R5) What (F2) contributes. Without (F2) the same proof still gives, for minimizers, ∫_{B_{1/2}}V_ε(u) ≤ C(E/k)(log(2+log k))². Indeed (3.4) gives ∫_{B_r(x)}|∇u|²≤CkrN, so (4.1) holds with the upper level LN/r replaced by Ck/r. For fixed y and j this leaves at most C log(2+k) scales in Q(y), each contributing ≤C2^{-j}. So W_j≤C min{1, 2^{-j}log(2+k)}E, and Σ_j(j+3)min{1, 2^{-j}log(2+k)}≤C(log(2+log k))².

## 6. Missing
Nothing, given (F1), (F2) with q=5/4, (F3), (F6). I took these facts as stated and did not re-derive them ((R4) is only a sketch for (F2)).

## 7. Log
17:58 start. 18:15 plan (extension lemma; (2.1); level sets of |∇u|; double counting over scales). 18:20 first full text. 18:26 numerical test of Lemma 1. 18:27-18:35 second text, line-by-line check, numerical check of (ii), (iii) and of the cap area, 2D plane-wave test, remarks (R1)-(R5), statement compared with the received message (identical).

----- end of part 2 of 2; this is my final result -----
