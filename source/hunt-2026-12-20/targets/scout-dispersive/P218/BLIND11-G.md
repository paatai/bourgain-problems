<!-- Blind reconstruction: P218, Theorem G (almost-periodic solutions in which every eigenfunction is excited, every power p >= 1, analytic f); result: reconstructed.
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3c9fa28d-0029-5f4a-91a0-e983477493ce) that saw only the statement, the facts (P2)-(P5), (Loc) and a hint of a few lines (the proof does not follow the hint), not our proof; last part sent 19:20 UTC, 22 December 2026;
5 part(s), joined here without changes by the coordinator. No human has checked this text. -->

THEOREM G, blind task 3: FINISHED. Verdict: the statement is TRUE.
(i): RECONSTRUCTED (p=1 and p>=2). (ii)-(iv): RECONSTRUCTED (p=1 and p>=2). (v): RECONSTRUCTED (p=1 and p>=2). It is proved literally, with A=2 for every β in (0,1) and every p>=1, modulo your black boxes (Loc), (P5), (P2)-(P4). The proof is not the one of the hint: thin rings (radii with ratio 2^{1/q}), one global Birkhoff normal form of fixed order, one KAM step per thin ring, all modes tangential.
The complete text of BLIND-G.md follows in 5 parts (this is part 1 of 5: sections 0,1,2). Part 2: section 3 (ring basis, (i)). Part 3: section 4 (normal form). Part 4: sections 5,6 (KAM, measure). Part 5: sections 7,8,9 (limit, referee report, log).

=================== PART 1 of 5 ===================
# BLIND-G.md

Output of `date -u` when the statement was saved: Tue Dec 22 06:28:28 PM UTC 2026

## 0. STATEMENT (word for word)

SETTING. Z^d, d >= 1, (Δu)_x = Σ_{|y-x|_1=1} u_y; V = (V_x) independent real random variables, V_x has a density bounded by D_0, |V_x| <= V_* (not necessarily identically distributed); ε ≠ 0; H = εΔ + V on l^2(Z^d); f real analytic in a neighbourhood of 0 in R, f(t) = λt^p + O(t^{p+1}), λ ≠ 0, p in {1,2,3,...}; and the equation
 (1)  i du_x/dt = ε(Δu)_x + V_x u_x + f(|u_x|^2) u_x ,  x in Z^d.
|x|_∞ = max|x_i|. T = R/2πZ; for an infinite set S, T^S is the infinite torus with the product topology.

HYPOTHESIS (Loc). There are C, μ > 0 such that for every cube Λ = {|x|_∞ <= R} and every ring Λ = {R < |x|_∞ <= R'} the real normalized eigenfunctions ψ_n of H_Λ (zero boundary condition) satisfy E Σ_n |ψ_n(x)||ψ_n(y)| <= C e^{-μ|x-y|} for all x, y in Λ; C, μ do not depend on R, R'. (It is true for every d if |ε| is small, and for d = 1 and every ε ≠ 0. You need not prove this here.)

FACTS that you may use as black boxes (they are not part of the task).
(P5) For every M >= 2 there are C, b, s, L_0 > 0 (depending on M, d, D_0, V_*, ε) such that for every cube of side >= L_0, every cubic annulus of thickness >= L_0 and every union of two such neighbouring annuli Λ in Z^d, every c in R^j with j <= M and |c| >= 1, and every η > 0: P( |c_1E_{i_1}+...+c_jE_{i_j}| <= η for some j different eigenvalues of H_Λ ) <= C|Λ|^b η^s.
(P2)-(P4) Under (Loc), for almost every V: H on l^2(Z^d) has pure point spectrum with simple eigenvalues e_j and real normalized eigenfunctions φ_j; with x_j = a point where |φ_j| is maximal: #{j : |x_j - x| <= r} <= C_V(1+|x|)^{2d+1}(1+r)^{2d+1}; |φ_j(y)| <= C_V(1+|x_j|)^{A_0}e^{-μ_1|y-x_j|} with μ_1 > 0; |e_i - e_j| >= γ_V(1+max(|x_i|,|x_j|))^{-τ} for i ≠ j, with γ_V > 0.

THEOREM G. Assume (Loc). There is ν > 0 (depending on μ) such that for every β in (0,1) and almost every V the following holds for all sufficiently large L = 2^i. There are a natural number A = A(β,p), finite sets S^(1), S^(2), ... with disjoint union S, an orthonormal basis (ψ_n)_{n in S} of l^2(Z^d) and real numbers E_n such that, with R_m := A^m L, ℓ_m := R_m^{(1+β)/2}:
 (i) for n in S^(m), ψ_n is real, supported in {R_{m-2} < |x|_∞ <= R_m} (in {|x|_∞ <= R_m} for m <= 2), and ||(H-E_n)ψ_n|| <= exp(-νℓ_{m-1}). There is a numbering (φ_n)_{n in S} of ALL eigenfunctions of H in l^2(Z^d) (real, normalized, each one occurs exactly once) with ||ψ_n - φ_n|| <= exp(-νℓ_{m-1}/3) for n in S^(m).
 Let ρ_n^0 := exp(-R_m^β) for n in S^(m).
 (ii) There is a set T_V in [1,2]^S of product Lebesgue measure >= 1 - L^{-1/2} such that for every τ in T_V, with ρ_n := τ_n ρ_n^0 > 0 for ALL n in S, there are ω in R^S and a continuous injective map U : T^S -> l^2(Z^d) with
 (iii) k·ω ≠ 0 for every finitely supported k in Z^S\{0}; |ω_n - E_n| <= exp(-R_{m-1}^β/2) for n in S^(m);
 (iv) for every θ in T^S, u(t) = U(θ + tω) is a solution of (1) in C^1(R; l^2); it is Bohr almost periodic, and the closure of its orbit is U(T^S), homeomorphic to T^S;
 (v) for EVERY n in S the Fourier-Bohr coefficient of <φ_n,u(t)> at e^{-iω_n t} differs from ρ_n^{1/2}e^{-iθ_n} by at most ρ_n^{1/2}/50; |U(θ)_x| <= C exp(-|x|_∞^β/3) for all x, θ; sup_θ||U(θ)|| -> 0 as L -> ∞.
(In words: a torus of full dimension for every power of the nonlinearity; one independent frequency and one positive action for EVERY eigenfunction of H, also for those near the boundaries of the rings.)
Other scales, other constants, another basis (ψ_n) or another law for the ρ_n^0 (stretched exponential or faster) are fine, if you say which; the essential claim is that ALL eigenfunctions are excited with rationally independent frequencies, for every p >= 1.

HINT. (a) Open all modes of the ring m+1 at once, together with the modes near the boundary of the rings m and m+1, after a Birkhoff normal form of a fixed high order around the torus of stage m (in the old angles and in all new modes); choose the ratio A of the radii so large that the new actions beat every fixed power of the old ones which is lost there. (b) For every k ≠ 0 either k·ω moves with speed >= |k|_∞ R^{-C} in one V_x, or, as a function of ONE action ρ_{n_0} (with |k_{n_0}| maximal), it contains the power ρ_{n_0}^p with a coefficient that is not small; so the p-th divided difference in this one action is bounded below, which costs only a power 1/p in the measure. (c) For p >= 2 show that the terms of the degrees 3,...,2p+1 which the old torus produces in the new modes depend on the actions only, up to very small errors.

TASK. (1) Save the statement word for word with the time at the top of BLIND-G.md. (2) First check whether it could be false. (3) Prove it completely; you may do p = 1 first and then general p. If the full statement resists, prove the strongest version you can and say exactly what is missing. (4) Reread as a hostile referee: which quantities depend on which part of V and of τ; the modes near the boundary of two rings; the small divisor conditions and their measure; the boundary terms; constants that must not depend on the step or on the number of modes; the limit; that every eigenfunction of H is reached.
Verdict separately for (i), (ii)-(iv) and (v), and separately for p = 1 and p >= 2: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE (with a counterexample).
Time (check `date -u`): interim state at about 20:45 UTC, finish by 23:15 UTC today. Send the complete text of BLIND-G.md in parts at the end (at most 15000 characters per part). You report to me only.

RULES (from the message): same rules as before: do not open the repository, no web search for the statement, no git, no other agents. Everything from my own texts (BLIND.md, BLIND-FG.md) may be used (lemmas quoted by number, state exactly what is quoted). Work in short steps, save often.

## 1. VERDICTS

| part | p = 1 | p >= 2 |
|---|---|---|
| (i) ring basis, every eigenfunction reached exactly once | RECONSTRUCTED | RECONSTRUCTED |
| (ii)-(iv) set T_V, frequencies, torus, solutions, almost periodicity | RECONSTRUCTED | RECONSTRUCTED |
| (v) Fourier-Bohr coefficients, decay in x, size | RECONSTRUCTED | RECONSTRUCTED |

The statement is TRUE, and it is proved **literally, with A=2 for all β∈(0,1) and all p>=1** (R_m=2^mL, ρ_n^0=exp(-R_m^β) for n∈S^(m)). I found no counterexample and no missing step. p=1 and p>=2 are proved together, with the same proof. The proof is complete modulo the black boxes (Loc), (P5), (P2)-(P4), which are used exactly as given.
**Method (not the one of the hint).** Each ring {R_{m-1}<|x|<=R_m} is divided into q=q(p) thin rings, so that the radii of neighbouring thin rings have a ratio 2^{1/q} close to 1; the basis is built from the thin rings, and S^(m) is the union of the sets of q thin rings. Then *one* Birkhoff normal form of a fixed order M(p) for all modes at once is enough, followed by one KAM step per thin ring. All modes are tangential; there are no normal modes and no second Melnikov conditions. The amplitudes need not vary slowly: only X^{-2}<=ρ_n^0<=X^{-1}, X=exp(R^β), R=radius of the thin ring of n, is used (2.4); so other laws are covered too. Hint (b) is used (section 6), hint (c) is not needed: the resonant part of the normal form contains only actions.
The text is self-contained: the parts which resemble BLIND.md (normal form, limit) are proved again here; nothing is quoted without proof except the black boxes and textbook facts (Cauchy, Schwarz lemma, Hölder, Kronecker, Borel-Cantelli, Fubini).

## 2. CONVENTIONS, SCALES, EXPONENTS

C>=1 (large) and c>0 (small) are constants that depend only on the data d, D_0, V_*, ε, f, β and on the constants in (Loc) and (P5) (the latter with 2M, M as below, in the place of M). They never depend on L, rings, modes, KAM steps, parameters or V and may change from line to line; C_1, C_2, .. are fixed. "L large" means L>=L_1 with L_1 depending on the same data; only in 3.4 and at the end of 6.2 L_1 depends also on V. |x|:=|x|_∞.

*Exponents (depend on p only):* b=4p, a=4p²+4p, M=10a, B=M²+M, q=40MB (a natural number).
*Thin rings.* I work with radii whose ratio is close to 1: R_m=2^{m/q}L (m>=0), ℓ_m=R_m^{(1+β)/2}, X_m=exp(R_m^β). So X_{m+1}=X_m^ς with ς:=2^{β/q}, 1<ς<1+1/(20MB).
 (2.1) X_m^-:=X_{max(1,m-2B-1)} >= X_m^{1-1/(20M)}, since ς^{2B+1}<=2^{(2B+1)/(40MB)}<=1+1/(20M). Also R_{m+2B+1}<=2R_m.
 (2.2) For L large (depending on C'): R_m^{C'}<=X_m^{1/1000}, R_m^{C'}e^{-cℓ_{m-1}}<=X_m^{-C'} (because ℓ_{m-1}/R_m^β>=cL^{(1-β)/2}→∞), and X_m/X_{m+1}<=X_0^{-(ς-1)} is as small as we like, so Σ_{m>=i}X_m^{-s}<=2X_i^{-s} and Σ_{m<=i}(X_m/X_i)^s<=2 for s>=1/10.
*Rings:* 𝓡_1={|x|<=R_1}, 𝓡_m={R_{m-1}<|x|<=R_m} for m>=2, 𝓡_0=∅; [x]:=m if x∈𝓡_m. Their thickness is >=cR_m>4ℓ_{m+1}+4. In section 3 finite sets S^(m) of modes are attached to the thin rings; [n]:=m for n∈S^(m).

*The literal scales; the law of the ρ_n^0.* The theorem is proved with **A=2**. Its radii are R'_m:=2^mL=R_{qm}, ℓ'_m:=(R'_m)^{(1+β)/2}=ℓ_{qm}, and its sets are
 (2.3) S'^(m):=S^(q(m-1)+1)∪..∪S^(qm), **ρ_n^0:=exp(-(R'_m)^β) for n∈S'^(m)**.
If n∈S^(i), q(m-1)<i<=qm, then R'_{m-1}<R_i<=R'_m<2R_i and i-1>=q(m-1). Hence
 (2.4) X_{[n]}^{-2} <= ρ_n^0 <= X_{[n]}^{-1} for all n∈S,
and *(2.4) is the only property of the ρ_n^0 that is used below*; so the proof also covers every other law with (2.4), for instance ρ_n^0=exp(-R_{[n]}^β). The upper bound is used everywhere, the lower bound only in 5.1 (|J_n|<<ρ_n), in Case 2 of 6.1 and in (7.2). That ρ_n^0 jumps between S'^(m) and S'^(m+1) plays no role. The estimates of (i),(iii),(v) for thin rings imply the literal ones: supp ψ_n⊂{R_{i-2}<|x|<=R_i}⊂{R'_{m-2}<|x|<=R'_m} (m>=3), exp(-νℓ_{i-1})<=exp(-νℓ'_{m-1}), exp(-R_i^β/2)<=exp(-(R'_{m-1})^β/2).

=================== BLIND-G.md, PART 2 of 5 (section 3) ===================
## 3. THE RING BASIS; PROOF OF (i)

### 3.1 Good potentials
H_Λ:=restriction of H to l²(Λ) (zero boundary condition). For finite Λ the eigenvalues of H_Λ are a.s. simple (the discriminant is a polynomial in V, not identically 0), so "different eigenvalues" in (P5) means different indices. For m>=1 let Λ_m^1:=𝓡_m, Λ_m^2:=𝓡_m∪𝓡_{m+1}, Λ_m^3:=𝓡_{m-1}∪..∪𝓡_{m+B}: cubes or cubic annuli of thickness >=L_0.
𝒱=𝒱(L):=set of the V such that for all m>=1
 (G1) the real normalised eigenfunctions χ_j of H_{𝓡_m} satisfy Σ_j|χ_j(x)||χ_j(y)|<=R_m^{d+20}e^{-(μ/2)|x-y|} for x,y∈𝓡_m;
 (G2) for i=1,2,3 the eigenvalues E_j of H_{Λ_m^i} are simple and |Σ_jc_jE_j|>=R_m^{-C_2} for all integer vectors c≠0 with |c|_1<=2M. (With c=(1,-1): all gaps are >=R_m^{-C_2}.)
By Markov's inequality and (Loc), (G1) fails for m with probability <=Σ_{x,y}R_m^{-d-20}e^{(μ/2)|x-y|}Ce^{-μ|x-y|}<=CR_m^{-20}. By (P5) with η=R_m^{-C_2} (finitely many vectors of nonzero entries) (G2) fails for m with probability <=CR_m^{C-C_2s}<=R_m^{-20}, if C_2 is large. So
 (3.1) Prob(V∉𝒱(L)) <= CΣ_mR_m^{-20} <= CL^{-20}.

### 3.2 Cells; the basis
η_m:=R_m^{-C_3}, C_3 large (chosen in the proof and in 6.1). For every x divide [-V_*,V_*] into at most 2V_*/η_{[x]}²+1 intervals of length <=η_{[x]}². For given V let I_x∋V_x be its interval at x; 𝒬=Π_xI_x is the *cell* of V, V^𝒬 its centre, 𝒬^c:={V'∈C^{Z^d}:|V'_x-V^𝒬_x|<3η_{[x]} for all x}. A cell is *good* if it contains a point of 𝒱. "Analytic on 𝒬^c" means: a function of finitely many of the V'_x, analytic there.

**Lemma 1.** Let L be large and 𝒬 a good cell. There are disjoint finite sets S^(1),S^(2),.. with union S and functions E_n(V'), ψ_n(x;V') (n∈S, x∈Z^d), analytic on 𝒬^c and real for real V', with the following properties; [n]:=m if n∈S^(m).
 (a) For [n]=m: E_n, ψ_n depend only on V'_y with [y]∈{m-1,m}; ψ_n(x)=0 if [x]∉{m-1,m}; |ψ_n(x)|<=2, |E_n|<=C. S_N:=S^(1)∪..∪S^(N) has at most CR_N^d elements.
 (b) Σ_xψ_n(x)ψ_l(x)=δ_{nl}, Σ_nψ_n(x)ψ_n(y)=δ_{xy}. For real V' (ψ_n)_{n∈S} is an orthonormal basis of l²(Z^d).
 (c) W_{nl}:=Σ_{x,y}ψ_n(x)H(V')_{xy}ψ_l(y)-E_nδ_{nl} is 0 if n=l or |[n]-[l]|>=3, and |W_{nl}|<=exp(-2νℓ_{max([n],[l])-1}), ν:=μ/20.
 (d) For real V'∈𝒬: ||(H-E_n)ψ_n||<=exp(-νℓ_{[n]-1}), and |∂E_n/∂V_x-ψ_n(x)²|<=exp(-νℓ_{[n]-1}) for all x.
 (e) |Σ_nk_nE_n(V')|>=R_m^{-C_4} for all m>=1 and all k∈Z^S with 0<|k|_1<=2M and support in S^(m)∪..∪S^(m+B).

### 3.3 Proof of Lemma 1
Fix V∈𝒱∩𝒬.
*Step 1 (one ring).* Let χ_j, E_j be the eigenfunctions and eigenvalues of H_{𝓡_m}(V), x_j a maximum point of |χ_j|. χ_j(x_j)²>=|𝓡_m|^{-1}, so by (G1)
 (3.2) |χ_j(y)| <= R_m^Ce^{-(μ/2)|y-x_j|}.
Let V'∈𝒬^c, so |V'_y-V_y|<=4η_m on 𝓡_m. In the basis (χ_j) the matrix of H_{𝓡_m}(V') is diag(E_j)+Θ, Θ_{ij}=Σ_yχ_i(y)(V'_y-V_y)χ_j(y), |Θ_{ij}|<=η_mR_m^Ce^{-(μ/4)|x_i-x_j|}. We look for an eigenvector e_j+c, c_j=0, with eigenvalue E_j+e:
 e=Θ_{jj}+Σ_lΘ_{jl}c_l,   c_i=-(E_i-E_j-e)^{-1}(Θ_{ij}+Σ_lΘ_{il}c_l)  (i≠j).
|E_i-E_j|>=R_m^{-C_2} by (G2). In the norm sup_i|c_i|e^{(μ/8)|x_i-x_j|} the right side is a contraction of {|e|<=R_m^{-C_2}/2, ||c||<=1} (C_3 large compared with C_2,d,μ); so there is a unique solution, it is analytic in V', and |e|+||c||<=η_mR_m^C. Put E_j(V'):=E_j+e, χ_j(V'):=(1+Σc_i²)^{-1/2}(χ_j+Σ_ic_iχ_i). Then
 (3.3) |χ_j(y;V')|<=R_m^Ce^{-(μ/8)|y-x_j|},   |χ_j(y;V')-χ_j(y;V)|+|E_j(V')-E_j(V)|<=η_mR_m^C.
Eigenvectors of a complex symmetric matrix for different eigenvalues are orthogonal for the *bilinear* form, so Σ_yχ_i(y;V')χ_j(y;V')=δ_{ij}; the matrix (χ_j(y)) is square, so also Σ_jχ_j(y)χ_j(y')=δ_{yy'}.
*Classification.* Let x_j^𝒬 be the first maximum point (in a fixed order of Z^d) of |χ_j(·;V^𝒬)|. By (3.3) |χ_j(x_j^𝒬;V)|>=cR_m^{-d/2}-η_mR_m^C, so (3.2) gives |x_j^𝒬-x_j|<=C log R_m, and (3.3) holds with x_j^𝒬 instead of x_j. A mode j of 𝓡_m is *outer* if |x_j^𝒬|>R_m-ℓ_m, *inner* if m>=2 and |x_j^𝒬|<=R_{m-1}+ℓ_{m-1}, *interior* otherwise. This depends only on the cell. 𝒜_m:={outer modes of 𝓡_m}∪{inner modes of 𝓡_{m+1}}.
For modes i,j write (i|H|j):=Σ_{x,y}χ_i(x)H(V')_{xy}χ_j(y). It is E_iδ_{ij} for modes of the same ring and 0 for modes of rings m,m' with |m-m'|>=2.
 (3.4) *Let i be a mode of 𝓡_m, j a mode of 𝓡_{m+1}. If not both are in 𝒜_m, then |(i|H|j)|<=e^{-(μ/9)ℓ_m}; if i is inner or j is outer, then |(i|H|j)|<=e^{-(μ/9)ℓ_{m+1}}.*
Indeed the sum runs over the <=CR_m^d bonds between |x|<=R_m and |y|>R_m; there |x|>R_m-1, |y|<=R_m+1, and in the first case one centre has distance >=ℓ_m-1 from the bond, in the second case distance >=cR_m>=ℓ_{m+1}. Use (3.3).
*Step 2 (re-diagonalisation at the sphere |x|=R_m).* T(V'):=((i|H|j))_{i,j∈𝒜_m} is complex symmetric, analytic on 𝒬^c, and its entries differ from those of T(V) by <=η_mR_m^C. *The eigenvalues of the real matrix T(V) have gaps >=R_m^{-C_2}/2:* let c,c' be orthonormal eigenvectors with eigenvalues E,E', ψ=Σc_iχ_i, ψ'=Σc'_iχ_i. By (3.4) (for the pairs 𝓡_m,𝓡_{m+1}; 𝓡_{m-1},𝓡_m; 𝓡_{m+1},𝓡_{m+2}) ||(H-E)ψ||<=R_m^Ce^{-(μ/9)ℓ_m}, and the same for ψ',E'; so it holds for H_{Λ_m^2} too. If |E-E'|<g/2, g:=R_m^{-C_2}, then all eigenvalues of H_{Λ_m^2}(V) except at most one have distance >=g/5 from E and from E' (their gaps are >=g). So ψ and ψ' differ from multiples of one and the same eigenfunction by <=5g^{-1}R_m^Ce^{-(μ/9)ℓ_m}<=1/10, which contradicts <ψ,ψ'>=0.
So the contraction of Step 1 (in the eigenbasis of T(V), without weights) gives eigenvalues E_n(V') and eigenvectors c_n(V'), n∈∂_m (an index set with |𝒜_m| elements), analytic on 𝒬^c, Σ_ic_{ni}c_{li}=δ_{nl}, |E_n(V')-E_n(V)|+|c_n(V')-c_n(V)|<=η_mR_m^C. Put ψ_n:=Σ_{i∈𝒜_m}c_{ni}χ_i for n∈∂_m, and ψ_n:=χ_n for interior modes n. Finally
 **S^(m):={interior modes of 𝓡_m}∪∂_{m-1}   (∂_0:=∅).**
(a),(b) are clear ((3.3) and |ψ_n(x;V)|<=1 give |ψ_n|<=2; S_N is linearly independent in l²({|x|<=R_N})).
(c) Let [l]<=[n]=m, l≠n. If n∈∂_{m-1}: for l∈∂_{m-1} W_{nl}=0 by diagonalisation; otherwise ψ_l is a combination of modes outside 𝒜_{m-1}, and by (3.4) the couplings of 𝒜_{m-1} to them are <=e^{-(μ/9)ℓ_{m-1}}. If n is an interior mode of 𝓡_m, then ψ_l is a combination of other modes of 𝓡_m (coupling 0), of modes of 𝓡_{m-1} (coupling <=e^{-(μ/9)ℓ_{m-1}}, since n is not inner) and of modes of lower rings (0). So |W_{nl}|<=R_m^Ce^{-(μ/9)ℓ_{m-1}}<=e^{-2νℓ_{m-1}}.
(d) For real V' ||(H-E_n)ψ_n||²=Σ_lW_{nl}²<=CR_m^de^{-4νℓ_{[n]-1}}. By (b) Σ_y∂ψ_n(y)ψ_n(y)=0, so ∂E_n/∂V_x=ψ_n(x)²+2Σ_lW_{nl}Σ_y(∂ψ_n(y)/∂V_x)ψ_l(y), and |∂ψ_n/∂V_x|<=2/η_{[x]}<=R_{[n]}^C by Cauchy's estimate ([x]<=[n]).
(e) First at V. Let [n]=i, m<=i<=m+B. supp ψ_n⊂Λ_m^3, so ||(H_{Λ_m^3}-E_n)ψ_n||<=e^{-νℓ_{m-1}} by (d). The gaps of H_{Λ_m^3} are >=R_m^{-C_2}, so there is exactly one eigenvalue \hat E_{j(n)} of H_{Λ_m^3} with distance <=e^{-νℓ_{m-1}} from E_n, and ψ_n differs from a multiple of its eigenfunction by <=1/10; by orthogonality n↦j(n) is injective. So |Σk_nE_n|>=|Σk_n\hat E_{j(n)}|-2Me^{-νℓ_{m-1}}>=R_m^{-C_2}/2 by (G2). For V'∈𝒬^c the sum changes by <=2Mη_{m-1}R_m^C<=R_m^{-C_2}/4 (C_3 large; η_0:=η_1). ∎

### 3.4 Every eigenfunction of H is reached exactly once; statement (i)
By (3.1) and Borel-Cantelli a.e. V is in 𝒱(L) for all large L=2^i. Let V be such a potential which also satisfies (P2)-(P4), and let (ψ_n) be the basis of its cell at V'=V. Let [n]=m, ϵ:=e^{-νℓ_{m-1}}. Σ_j|e_j-E_n|²<φ_j,ψ_n>²=||(H-E_n)ψ_n||²<=ϵ², so the j with |e_j-E_n|>ϵ^{1/2} contribute <=ϵ to 1=Σ_j<φ_j,ψ_n>². The j with |x_j|>2R_m contribute <=Σ_{|x_j|>2R_m}Σ_{|y|<=R_m}φ_j(y)²<=CR_m^dΣ_{|x_j|>2R_m}C_V²(1+|x_j|)^{2A_0}e^{-μ_1|x_j|}<=e^{-μ_1R_m} for L>=L_1(V), by the counting estimate at x=0. Two different j with |x_j|<=2R_m and |e_j-E_n|<=ϵ^{1/2} are impossible for L>=L_1(V), because γ_V(1+2R_m)^{-τ}>2e^{-νℓ_{m-1}/2} for all m>=1. So there is exactly one j=j(n) with <φ_j,ψ_n>²>=1-2ϵ; with the right sign of φ_n:=±φ_{j(n)}
 (3.5) ||ψ_n-φ_n||²=2-2<φ_n,ψ_n><=4ϵ, so ||ψ_n-φ_n||<=e^{-νℓ_{m-1}/3}.
*Injective:* j(n)=j(l), n≠l, would give |<ψ_n,ψ_l>|>1/2. *Surjective:* if φ_j is different from all ±φ_n, then |<φ_j,ψ_n>|=|<φ_j,ψ_n-φ_n>|<=||ψ_n-φ_n|| for all n, and 1=||φ_j||²=Σ_n<φ_j,ψ_n>²<=Σ_mCR_m^de^{-2νℓ_{m-1}/3}<1. Contradiction. With Lemma 1 this proves (i). ∎

=================== BLIND-G.md, PART 3 of 5 (section 4) ===================
## 4. BIRKHOFF NORMAL FORM FOR ALL MODES AT ONCE

Fix a good cell 𝒬. V∈𝒬^c is a parameter (complex allowed), all bounds are uniform in it, and everything is real for real V.
*Coordinates.* u(x)=Σ_nq_nψ_n(x); (u_n,v_n)=(q_n,\bar q_n) are regarded as independent complex variables, "real points": v_n=\bar u_n; I_n:=u_nv_n;
 {f,g}=-iΣ_n(∂_{u_n}f∂_{v_n}g-∂_{v_n}f∂_{u_n}g),  X_f=(-i∂_vf,i∂_uf);  so d/dt f(q(t))={f,g}(q(t)) if \dot q=X_g(q).
Let g(t):=∫_0^tf=Σ_{j>=p+1}g_jt^j, g_{p+1}=λ/(p+1), |g_j|<=C^j;  ũ_x:=Σ_nu_nψ_n(x), ṽ_x:=Σ_nv_nψ_n(x);
 𝓗:=N_0+W+G,  N_0:=Σ_nE_nu_nv_n,  W:=Σ_{n,l}W_{nl}u_nv_l,  G:=Σ_xg(ũ_xṽ_x).
For real V equation (1) is \dot q=X_𝓗(q) at real points, since there ∂_{v_n}𝓗=<ψ_n,Hu+f(|u|²)u>.
 𝓔:={q:||q||:=sup_nX_{[n]}^{1/5}max(|u_n|,|v_n|)<∞}⊂l²;  𝓑(r):={||q||<=r};  𝓑^w:={q:|u_n|,|v_n|<=X_{[n]}^{-1/4} for all n}.
𝓑^w is compact in 𝓔, and for sequences in 𝓑^w coordinatewise convergence is convergence in 𝓔. Π_Nq: put q_n=0 for [n]>N.
*Classes.* 𝒫_j (1<=j<=B): Y=Σ_{𝐧,𝐦∈S^j}Y_{𝐧𝐦}u_{n_1}..u_{n_j}v_{m_1}..v_{m_j} with Y_{𝐧𝐦} symmetric in 𝐧 and in 𝐦, analytic on 𝒬^c, Y_{𝐧𝐦}=0 unless all rings [n_i],[m_i] lie in an interval of j consecutive integers, and |Y_{𝐧𝐦}|<=CR_i^C, i=smallest ring of the monomial; moreover Y_{𝐧𝐦} depends only on the V_y with i'-j<=[y]<=i+j-1, i'=largest ring of the monomial. (The finite range comes from the supports of the ψ_n. No decay in |x| is used from here on.) N_0∈𝒫_1; G_j:=g_jΣ_x(ũ_xṽ_x)^j∈𝒫_j for p+1<=j<=B, because ψ_n(x)≠0 only for [n]∈{[x],[x]+1}.
 (4.1) *Let 1/5<=α<=1/2, |u_l|,|v_l|<=4X_{[l]}^{-α} for all l, Y∈𝒫_j, [n]=m. Then |∂_nY|<=R_m^C(X_m^-)^{-(2j-1)α};  |∂_n∂_lY|<=R_m^C(X_m^-)^{-(2j-2)α}, and it is 0 if |[n]-[l]|>=j;  the part of Y with all modes in rings >=i is <=X_i^{-2jα+1/100}. If Y depends on the I_n only and |I_l|<=4X_{[l]}^{-1} for all l, then |∂_{I_n}Y|<=R_m^C(X_m^-)^{-(j-1)}, |∂_{I_n}∂_{I_l}Y|<=R_m^C(X_m^-)^{-(j-2)}.* (∂_n = ∂_{u_n} or ∂_{v_n}.)
Proof: the other 2j-1 modes of a monomial that contains n are in rings between max(1,m-j+1) and m+j-1; so there are <=R_m^C such monomials, and each further factor is <=4(X_m^-)^{-α}.

**Lemma 2.** (a) {𝒫_i,𝒫_j}⊂𝒫_{i+j-1} if i+j-1<=B. (b) Let Y∈𝒫_j, 2<=j<=M, and let [Y] be its part with 𝐧=𝐦 as multisets (a polynomial in the I_n). There is F∈𝒫_j with {N_0,F}+Y=[Y]; F is real if Y is.
*Proof.* (a) Both intervals contain the ring of the contracted mode, so their union has at most i+j-1 elements; the contraction is a sum over <=CR^d modes; the largest ring i'_1 of the first monomial and the largest ring i' of the result satisfy i'<=i'_1+j-1, and similarly for the smallest rings; this gives the dependence on V. (b) {N_0,·} multiplies the coefficient by i(ΣE_{n_i}-ΣE_{m_i}). Put F_{𝐧𝐦}:=iY_{𝐧𝐦}/(ΣE_{n_i}-ΣE_{m_i}) for 𝐧≠𝐦. The denominator is k·E with k=Σe_{n_i}-Σe_{m_i}, 0<|k|_1<=2M, so it is >=R_i^{-C_4} by Lemma 1(e); it depends on V_y only for i-1<=[y]<=i'<=i+j-1, and i-1>=i'-j. ∎
*Truncation.* (Needed because the KAM step N must depend on finitely many V_x only.) For 1<=N<=∞ let Y_{(N)} be the restriction of Y to the modes of S_{N+B} (other variables =0); brackets of truncated functions are computed with the modes of S_{N+B} only. N=∞: no truncation.
 (4.2) *Let Y be an iterated bracket of elements of the classes 𝒫_i, of total class j<=B, and Y_{[N]} the same iterated bracket of the truncated elements. Then Y_{[N]}-Y_{(N)} contains only monomials all of whose modes are in rings >=N+2.* Indeed a term of Y is a product of coefficients connected by contractions; the union of the intervals of its factors is an interval of <=j<=B rings; the term is missing in Y_{[N]} only if a contracted mode has a ring >N+B.

**Proposition 1.** Let L be large. There are real F=Σ_{j=p+1}^MF_j, Z=Σ_{j=p+1}^MZ_j, F_j,Z_j∈𝒫_j, the Z_j polynomials in the I_n, Z_{p+1}=𝓛:=[G_{p+1}], such that for the flows Γ^t_{(N)} of X_{F_{(N)}}, 1<=N<=∞, and Γ_{(N)}:=Γ^1_{(N)}:
 (i) Γ^t_{(N)}, |t|<=1, is analytic from {||q||<2} into {||q||<3}. If 1/5<=α<=1/2 and |u_l|,|v_l|<=2X_{[l]}^{-α} for all l, then |Γ^t_{(N)}(q)_n-q_n|<=X_{[n]}^{-2.9α} for all n.
 (ii) For q=Π_Nq, ||q||<2: 𝓗_{(N)}∘Γ_{(N)}(q)=N_0(q)+Z(q)+R_{(N)}(q) with R_{(N)} analytic, real, depending only on V_x with [x]<=N+2B. Put R_{(0)}:=0. For 0<=N<N'<=∞ and q=Π_{N'}q∈𝓑(1)
  (4.3) |R_{(N')}(q)-R_{(N)}(Π_Nq)| <= X_{N+1}^{-3.5a}.
 (iii) Let Γ:=Γ_{(∞)}, K:=𝓗∘Γ=N_0+Z+R_{(∞)}. X_K is continuous from {||q||<2} to 𝓔. If q∈C^1(R;𝓔), ||q(t)||<2 and \dot q=X_K(q), then \tilde q(t):=Γ(q(t)) is C^1 in 𝓔 and \dot{\tilde q}=X_𝓗(\tilde q).
*Proof.* ad f:={f,F}; G_{<=M}:=Σ_{j=p+1}^MG_j, G_{>M}:=G-G_{<=M}. *Choice of F.* A product of k factors F_{j_1},..,F_{j_k} with N_0 has the class 1+Σ(j_i-1), with G_{j_0} the class j_0+Σ(j_i-1), and j_i-1>=p. So the component of class j, p+1<=j<=M, of Σ_k(1/k!)ad^k(N_0+G_{<=M}) is {N_0,F_j}+Y_j, where Y_j depends only on G and on the F_i with i<j; Y_{p+1}=G_{p+1}. Choose F_j by Lemma 2(b): {N_0,F_j}+Y_j=[Y_j]=:Z_j. For k<=M+1 all classes are <=M+(M+1)(M-1)<=B. Q^♯:=ad^{M+1}(N_0+G_{<=M}) has only classes >M.
(i) By (4.1), |∂_nF|<=R_m^C(X_m^-)^{-3α}<=X_m^{-2.9α} if |u_l|,|v_l|<=4X_{[l]}^{-α} for all l; the same for F_{(N)}. So the flow exists in 𝓔 for |t|<=1 and stays in the stated sets.
(ii) By Taylor's formula in t for q=Π_Nq: (N_0+G_{<=M})_{(N)}∘Γ_{(N)}=Σ_{k<=M}(1/k!)ad^k(..)+∫_0^1((1-t)^M/M!)(ad^{M+1}(..))∘Γ^t_{(N)}dt with truncated brackets. By (4.2) the polynomials in the first sum have at q=Π_Nq their untruncated values, N_0+Z+Q^♭ with Q^♭∈⊕_{j=M+1}^B𝒫_j. So
 R_{(N)}(q)=Q^♭(q)+∫_0^1((1-t)^M/M!)Q^♯_{[N]}(Γ^t_{(N)}q)dt+(G_{>M}+W)(Γ_{(N)}q).
*Comparison of two flows.* Let 0<=N<N', q=Π_{N'}q∈𝓑(1), z(t):=Γ^t_{(N')}(q), z'(t):=Γ^t_{(N)}(Π_Nq) (z':=0 if N=0), extended by 0; both are in 𝓑(2). Let ϖ_m:=(X_m/X_N)^M for m<=N and ϖ_m:=1 for m>N (N=0: ϖ_m=1 for all m). Then
 (4.4) |z_n(t)-z'_n(t)| <= 2X_m^{-1/5}ϖ_m,  m=[n], 0<=t<=1.
Let δ(t) be the smallest number with |z_n-z'_n|<=δ(t)X_m^{-1/5}ϖ_m for all n; it is finite, and δ(0)<=1. If m>N+B, or N=0, then z'_n=0, ϖ_m=1, |\dot z_n|<=X_m^{-2/5}. If m<=N+B, then \dot z_n-\dot z'_n=(X_F)_n(z)-(X_F)_n(z') is estimated by (4.1), α=1/5, by R_m^C(X_m^-)^{-2/5}max_{|[l]-m|<B}|z_l-z'_l|. For such l: X_{[l]}^{-1/5}ϖ_{[l]}<=X_m^{6/100}X_m^{-1/5}ϖ_m (if [l]>m: ϖ_{[l]}/ϖ_m<=(X_{[l]}/X_m)^M<=X_m^{M(ς^B-1)}<=X_m^{1/20}; if [l]<m: ϖ_{[l]}<=ϖ_m and X_{[l]}^{-1/5}<=(X_m^-)^{-1/5}<=X_m^{-1/5+1/(100M)}). So δ(t)<=1+∫_0^tX_1^{-1/5}(δ+1), hence δ<=2.
*Proof of (4.3).* Let Q∈𝒫_j, M+1<=j<=B, or Q=G_{>M}. On 𝓑(3) |∂_nQ|<=R_m^C(X_m^-)^{-(2M+1)/5} (for G_{>M} because |ũ_x|,|ṽ_x|<=R_{[x]}^CX_{[x]}^{-1/5} and |g_{>M}'(t)|<=C|t|^M). So by (4.4)
 |Q(z)-Q(z')| <= Σ_mR_m^C(X_m^-)^{-(2M+1)/5}X_m^{-1/5}ϖ_m <= Σ_mX_m^{-0.4M-0.3}ϖ_m <= 2X_N^{-0.4M-0.3}1_{N>=1}+2X_{N+1}^{-0.4M-0.3} <= X_{N+1}^{-3.8a},
as 0.4M=4a and X_N=X_{N+1}^{1/ς}. Next |W(z)-W(z')|<=Σ_{m>=2}R_m^Ce^{-2νℓ_{m-1}}ϖ_m<=Σ_{m>=2}X_m^{-M-1}ϖ_m<=X_{N+1}^{-3.8a} (m = larger ring of the pair; ϖ_m is nondecreasing). Finally Q^♯_{[N]}-Q^♯_{(N)} and Q^♯_{[N']}-Q^♯_{(N')} live in rings >=N+2, so they are <=X_{N+2}^{-0.4M} on 𝓑(3) by (4.1). Adding up gives (4.3).
(iii) (The argument of BLIND.md, Prop. 1(iii), repeated.) σ(ξ,η):=iΣ_n(ξ^u_nη^v_n-ξ^v_nη^u_n) is bounded on 𝓔×𝓔, and df(η)=σ(X_f,η) if X_f∈𝓔. X_F and X_𝓗 are analytic from {||q||<4} to 𝓔 (by (4.1); |E_n|<=C; |Σ_lW_{nl}u_l|<=X_m^{-1/5} by Lemma 1(c); |∂_{v_n}G|=|Σ_xψ_n(x)ũ_xf(ũ_xṽ_x)|<=R_m^C(X_m^-)^{-3/5}). σ(DX_Fξ,η)=d²F(ξ,η) is symmetric, so d/dt σ(DΓ^tξ,DΓ^tη)=0 and σ(DΓξ,DΓη)=σ(ξ,η); DΓ(q) is invertible on 𝓔 (linear ODE with a bounded operator). So dK(q)η=σ(X_𝓗(Γq),DΓη)=σ((DΓ)^{-1}X_𝓗(Γq),η), that is X_K=(DΓ)^{-1}X_𝓗∘Γ. The last claim is the chain rule. ∎

=================== BLIND-G.md, PART 4 of 5 (sections 5, 6) ===================
## 5. KAM: ONE STEP PER RING

### 5.1 Parameters, quantities, weights
A good cell 𝒬 stays fixed. Parameters: ζ=(V,τ)∈𝒬×[1,2]^S; ρ_n:=τ_nρ_n^0, with (2.4). For 𝒪⊂𝒬×[1,2]^S and h>0 let 𝒪^h be the set of the complex (V',τ') with |V'_x-V_x|<min(h,η_{[x]}), |τ'_n-τ_n|<h for all x,n, for some (V,τ)∈𝒪. So V'∈𝒬^c always. For N>=0
 r_N:=X_N^{-2a},  ε_N:=X_N^{-3a},  κ_N:=X_N^{-b},  h_N:=κ_NR_N^{-C_5}   (C_5 large).
For L large h_N<=η_{N+2B+1}, h_{N+1}<=h_N/2, r_{N+1}<=r_N/4.
*Weights.* For m<=N let Δ_N(m):=C_6log R_N if R_N<=R_m^{2d/β} ("ring m is recent at step N"), Δ_N(m):=N^{-2} otherwise ("old"); C_6:=2000(d+2). *Strips:* σ_m(m):=(1/4)log X_m-2, σ_{N+1}(m):=σ_N(m)-Δ_N(m) for N>=m. At most C log R_m of the N>=m are recent for ring m, and for them log R_N<=(2d/β)log R_m; so the total loss is <=C(log R_m)²+2 and σ_N(m)>=(1/8)log X_m for all N>=m. For k∈Z^{S_N} let
 |k|_N:=Σ_nΔ_N([n])|k_n|,   𝒵_N:={0≠k∈Z^{S_N}: |k|_N<=2log X_N}.
 (5.1) #𝒵_N<=X_N^{1/200};  |k|_1<=R_N^{2β} for k∈𝒵_N;  Σ_{0≠k∉𝒵_N}e^{-|k|_N}<=X_N^{-9/10}.
*Proof.* N<=q log_2R_N. |k|_1<=N²|k|_N<=2N²R_N^β<=R_N^{2β}. For y∈{1/1000,1/2}: Σ_{k∈Z^{S_N}}e^{-y|k|_N}=Π_{n∈S_N}(1+2/(e^{yΔ_N([n])}-1)). Recent modes: <=CR_N^d factors, each <=1+4R_N^{-2(d+2)}; their product is <=3/2. Old modes: they lie in {R_{[n]}<R_N^{β/(2d)}}, so there are <=CR_N^{β/2} of them, each factor is <=1+2000N², and their product is <=exp(CR_N^{β/2}log(CN))<=X_N^{1/1000}. So the sum is <=2X_N^{1/1000}. Count: #𝒵_N<=e^{2y log X_N}Σe^{-y|k|_N} with y=1/1000. Tail: <=e^{-log X_N}Σe^{-|k|_N/2}. ∎
*Coordinates.* (J_n,φ_n)∈C×(C/2πZ), {f,g}:=Σ_n(∂_{φ_n}f∂_{J_n}g-∂_{J_n}f∂_{φ_n}g), D_N:={|J_n|<r_N, |Im φ_n|<σ_N([n]) for n∈S_N}. The functions
 (5.2) u_n=(ρ_n+J_n)^{1/2}e^{-iφ_n}, v_n=(ρ_n+J_n)^{1/2}e^{iφ_n}
satisfy {u_n,v_n}=-i, as in section 4; if [n]=N, they are analytic on D_N (dist(τ_n,[1,2])<1/100; |J_n|<r_N=X_N^{-2a}<<X_N^{-2}<=ρ_n^0) and |u_n|,|v_n|<=(2.1/X_N)^{1/2}X_N^{1/4}e^{-2}<=X_N^{-1/4}/4.

### 5.2 The inductive statement
*Truncated Hamiltonian* (modes of S_N only, the actions of the outer modes frozen at ρ):
 K^{(N)}(q):=Σ_{n∈S_N}E_nI_n+Z^{(N)}(I)+R_{(N)}(q),  Z^{(N)}(I):=Z(I_{S_N},ρ_{S∖S_N})-Z(0,ρ_{S∖S_N}),
q=(u_n,v_n)_{n∈S_N}. A monomial that contains a mode of a ring <=N has all its modes in rings <N+B; so the difference is a finite sum. K^{(N)} depends only on V_x with [x]<=N+2B and on τ_l with [l]<=N+B.

**(H_N)** *There is an analytic map Φ_N=(u^N_n,v^N_n)_{n∈S_N} on D_N×𝒪_{N-1}^{h_{N-1}} such that*
 *(a) Φ_N is canonical ({u^N_n,v^N_l}=-iδ_{nl}, the other brackets vanish) and real (v=\bar u for real J,φ,ζ);*
 *(b) |u^N_n|,|v^N_n|<=π_{[n],N}X_{[n]}^{-1/4}/4, |u^N_nv^N_n-ρ_n|<=π_{[n],N}r_{[n]}, where π_{m,N}:=Π_{m<=i<N}(1+X_i^{-(a-b)+1/10})<=2;*
 *(c) H_N:=K^{(N)}∘Φ_N=e_N(ζ)+Σ_{n∈S_N}ω^N_n(ζ)J_n+P_N(J,φ;ζ), |P_N|<=ε_N;*
 *(d) ω^N_n=E_n+(∂_{I_n}Z)(ρ)+Σ_{[n]<=i<N}\hat ω^i_n, where \hat ω^i=(\hat ω^i_n)_{n∈S_i} is analytic on 𝒪_{i-1}^{h_{i-1}}, Σ_n|\hat ω^i_n|<=X_i^{-a}, and \hat ω^i depends only on V_x with [x]<=i+2B and τ_l with [l]<=i+B.*
The sets 𝒪_N⊂𝒬×[1,2]^S are 𝒪_{-1}:=𝒪_0:=𝒬×[1,2]^S and for N>=1
 (5.3) 𝒪_N:={ζ∈𝒪_{N-1}: |k·ω^N(ζ)|>=κ_N for all k∈𝒵_N}.
They depend only on V_x, [x]<=N+2B, and τ_l, [l]<=N+B. (They may be empty; then the next steps claim nothing.)

**Proposition 2.** For L large and every good cell, (H_N) holds for all N>=1. Moreover Φ_{N+1}|_{S_N}=Φ_N∘Ψ_N, where |f∘Ψ_N-f|<=X_N^{-(a-b)+1/10}sup_{D_N}|f| on D_{N+1} for every bounded analytic f on D_N.
*Proof.* Induction. (H_0) is the trivial statement with S_0=∅, K^{(0)}=0, P_0=0, 𝒵_0=∅ (for N=0 only Step 5 below has a content; h_{-1} is not used). Let (H_N) be true, N>=0.
*Step 1: small divisors on 𝒪_N^{h_N} (N>=1).* On 𝒪_{N-1}^{h_{N-1}/2} the partial derivatives of E_n+(∂_{I_n}Z)(ρ), n∈S_N, in the V_x and τ_l are <=R_N^C (Cauchy's estimate with the radii η_{[x]}>=R_N^{-C} and 1/2; only [x]<=N+2B, [l]<=N+B occur), those of \hat ω^i are <=CX_i^{-a}h_{i-1}^{-1}<=X_i^{-a+b+1/10}<=1. So for ζ'∈𝒪_N^{h_N}, near ζ∈𝒪_N, and k∈𝒵_N: |k·ω^N(ζ')-k·ω^N(ζ)|<=|k|_1R_N^Ch_N<=κ_N/2, if C_5 is large, and
 (5.4) |k·ω^N|>=κ_N/2 on 𝒪_N^{h_N} for all k∈𝒵_N.
*Step 2: the generating function.* Write P=P_N, ω=ω^N and expand P in J: P=P^{(0)}(φ)+P^{(1)}(J,φ)+P^{high}, P^{(1)} linear in J. Schwarz' lemma for s↦P(sJ,φ), |s|<r_N/|J|_∞, gives |P^{(j)}(J,φ)|<=ε_N(|J|_∞/r_N)^j for the part of degree j, so |P^{(0)}|,|P^{(1)}|<=ε_N on D_N and |P^{high}|<=2ε_N(|J|_∞/r_N)² for |J|_∞<=r_N/2 — for any number of modes. Let P_{j,k}(J) be the Fourier coefficients of P^{(j)}, j=0,1; |P_{j,k}(J)|<=ε_Ne^{-Σσ_N([n])|k_n|}. Put
 P^K:=Σ_{j=0,1}Σ_{k∈𝒵_N}P_{j,k}(J)e^{ik·φ},  F:=Σ_{j=0,1}Σ_{k∈𝒵_N}P_{j,k}(J)e^{ik·φ}/(ik·ω),  \hat ω^N·J:=P_{1,0}(J).
Then {ω·J,F}=-ω·∂_φF=-P^K, F is real, and on D_N×𝒪_N^{h_N} by (5.1),(5.4)
 (5.5) |P^K|<=X_N^{1/100}ε_N,  |F|<=X_N^{b+1/100}ε_N,  |∂_{φ_n}F|<=R_N^{2β}X_N^{b+1/100}ε_N.
|\hat ω^N·J|<=ε_N for all |J|_∞<r_N means Σ_n|\hat ω^N_n|<=ε_N/r_N=X_N^{-a}; \hat ω^N is analytic on all of 𝒪_{N-1}^{h_{N-1}} (no small divisors), and it depends on the same parameters as K^{(N)}, 𝒪_{N-1}. This is (d) for i=N.
*Step 3: the flow.* Let D':={|J_n|<r_N/2, |Im φ_n|<σ_N([n])-Δ_N([n])/2}, D'':={|J_n|<r_N/4, |Im φ_n|<σ_N([n])-Δ_N([n])}. On D' |∂_{J_n}F|<=2X_N^{b+1/100}ε_N/r_N=2X_N^{-(a-b)+1/100} by Cauchy. As X_N^{-(a-b)+1/50}<<N^{-2} and X_N^{b-3a+1/50}<<r_N, the flow Ψ^t of \dot φ=∂_JF, \dot J=-∂_φF maps D'' into D' for |t|<=1. For f analytic and bounded on D_N, on D': |∂_{φ_n}f|<=2N²sup|f|, |∂_{J_n}f|<=2sup|f|/r_N, so
 |{f,F}| <= CR_N^d(N²+R_N^{2β})X_N^{b+1/100}(ε_N/r_N)sup|f| <= X_N^{-(a-b)+1/10}sup|f|.
Since d/dt f∘Ψ^t={f,F}∘Ψ^t, this proves |f∘Ψ_N-f|<=X_N^{-(a-b)+1/10}sup|f| on D'' for Ψ_N:=Ψ^1.
*Step 4: the new perturbation of the old modes.* With {ω·J,F}=-P^K and Taylor's formula
 H_N∘Ψ_N=e_N+P_{0,0}+(ω+\hat ω^N)·J+P^+,  P^+:=P^{tail}+P^{high}+∫_0^1{P-(1-t)P^K,F}∘Ψ^tdt,
 P^{tail}:=Σ_{j=0,1}Σ_{0≠k∉𝒵_N}P_{j,k}e^{ik·φ}. For |J|_∞<r_{N+1}, |Im φ_n|<σ_{N+1}([n]) (a subset of D''):
 |P^{tail}|<=2ε_NΣ_{0≠k∉𝒵_N}e^{-|k|_N}<=2X_N^{-9/10}ε_N;  |P^{high}|<=2(r_{N+1}/r_N)²ε_N=2X_N^{-4a(ς-1)}ε_N;  |∫..|<=X_N^{-(a-b)+1/5}ε_N.
On the other hand ε_{N+1}=X_N^{-3a(ς-1)}ε_N and 3a(ς-1)<=3a/(20MB)<1/10. As a-b=4p²>=4, |P^+|<=ε_{N+1}/2 for L large.
*Step 5: opening ring N+1.* Φ_{N+1}:=Φ_N∘Ψ_N in the variables of S_N, and (5.2) for n∈S^(N+1). (a) is clear. (b): Step 3 with f=u^N_n, v^N_n, u^N_nv^N_n-ρ_n; for [n]=N+1 by (5.2). Now
 K^{(N+1)}(q)=K^{(N)}(Π_Nq)+Σ_{n∈S^(N+1)}E_nI_n+[Z^{(N+1)}(I)-Z^{(N)}(I_{S_N})]+[R_{(N+1)}(q)-R_{(N)}(Π_Nq)].
With I_n=ρ_n+J_n for n∈S^(N+1) the third term is const(ζ)+Σ_{n∈S^(N+1)}J_n∫_0^1(∂_{I_n}Z)(I_{S_N},ρ_n+sJ_n,ρ_{>N+1})ds. Replace the integrand by (∂_{I_n}Z)(ρ). By (4.1) and (b) the error is
 <=CR_{N+1}^Cr_{N+1}max{|I_l-ρ_l|:N+1-B<[l]<=N+1}<=r_{N+1}R_{N+1}^C(X_{N+1}^-)^{-2a}<=X_{N+1}^{-3.9a}<=ε_{N+1}/8
(only rings >N+1-B occur together with n; on the segment |I_l|<=4X_{[l]}^{-1}). The last term is <=X_{N+1}^{-3.5a}<=ε_{N+1}/8 by (4.3), because q=Φ_{N+1}(J,φ)∈𝓑(1) by (b). So (c),(d) hold for N+1 with ω^{N+1}_n=ω^N_n+\hat ω^N_n for n∈S_N, ω^{N+1}_n=E_n+(∂_{I_n}Z)(ρ) for n∈S^(N+1), and |P_{N+1}|<=ε_{N+1}/2+2ε_{N+1}/8<ε_{N+1}. ∎
*Remark.* All modes are tangential; there are no normal modes and no second Melnikov conditions. The scale ratio is so close to 1 that the loss X_N^b of the small divisors at step N is smaller than the gain of the fixed order M of the normal form in the *next* ring.

## 6. THE EXCLUDED PARAMETERS

**Lemma 4 (extension in one variable).** Let ℓ⊂R, h>0, f analytic and |f|<=A on {z∈C:dist(z,ℓ)<h}, f real on the real points. There is a real \tilde f∈C^∞(R) with \tilde f=f on ℓ and |\tilde f^{(r)}|<=C_rAh^{-r}, r=0,1,2,..
*Proof.* \tilde f:=χf with χ∈C^∞(R), χ=1 where dist(t,ℓ)<h/4, χ=0 where dist(t,ℓ)>h/2, |χ^{(r)}|<=C_rh^{-r} (convolution); use Cauchy's estimates. ∎
**Lemma 5.** Let I be an interval, g∈C^p(I) real, |g^{(p)}|>=c_0>0 on I. Then |{t∈I:|g(t)|<=κ}|<=2p(κ/c_0)^{1/p}.
*Proof.* Let e>0 be the measure of this set E. Choose t_0<..<t_p in E with |t_i-t_j|>=|i-j|e'/p, e'<e arbitrary. The divided difference g[t_0,..,t_p]=Σ_ig(t_i)Π_{j≠i}(t_i-t_j)^{-1} equals g^{(p)}(ξ)/p! and is <=κ(p/e')^pΣ_i1/(i!(p-i)!)=κ(2p/e')^p/p! in absolute value. ∎

### 6.1 The dichotomy
Let 𝒬 be a good cell, N>=1, k∈𝒵_N. Let n_0=n_0(k) be the first index (in a fixed order) with |k_{n_0}|=|k|_∞, m:=[n_0]<=N, and
 s_x(V):=Σ_nk_nψ_n(x;V)²  ([n]∈{[x],[x]+1} only),  𝔱_m:=R_m^{-dp-1},  𝔡:=Σ_xψ_{n_0}(x)^{2p+2}>=(#supp ψ_{n_0})^{-p}>=(CR_m^d)^{-p}
(Hölder, Σψ_{n_0}²=1). For V∈𝒬 and [x]∈{m-1,m}: |s_x(V)-s_x(V^𝒬)|<=|k|_∞CR_m^{2d}max_y|∂ψ||V_y-V^𝒬_y|<=|k|_∞CR_m^{3d}η_{max(m-2,1)}<=𝔱_m|k|_∞/4, if C_3>3d+dp+1 (|∂ψ_n/∂V_y|<=2/η_{[y]}, |V_y-V^𝒬_y|<=η_{[y]}²). Let g_0:=k·E+k·(∂_IZ)(ρ), so k·ω^N=g_0+Σ_{i<N}k·\hat ω^i (\hat ω^i_n:=0 for [n]>i).
**Case 1:** |s_x(V^𝒬)|>=𝔱_m|k|_∞ for some x with [x]∈{m-1,m}. Let x=x(𝒬,k) be the first such x. Vary t=V_x∈I_x and keep all other parameters fixed (also the cell is fixed).
 - ∂_t(k·E)=s_x+O(|k|_∞R_m^Ce^{-νℓ_{max(m-2,0)}}) by Lemma 1(d),(a).
 - ∂_t(k·(∂_IZ)(ρ)): by the last property in the definition of 𝒫_j only monomials occur whose modes have rings in [[x]-B,[x]+B]; so by (4.1) and Cauchy's estimate with the radius η_{[x]} it is <=|k|_∞R_m^C(X_m^-)^{-p}.
 - \hat ω^i depends on V_x only if i>=[x]-2B>=m-1-2B. On ℓ:={t∈I_x:ζ(t)∈𝒪_{N-1}} we have ζ(t)∈𝒪_{i-1}, and k·\hat ω^i is analytic with |k·\hat ω^i|<=|k|_∞X_i^{-a} on the complex h_{i-1}-neighbourhood of ℓ (h_{i-1}<=η_{i+2B}<=η_{[x]}). By Lemma 4 it has an extension from ℓ to R with derivative <=C|k|_∞X_i^{-a}h_{i-1}^{-1}<=|k|_∞X_i^{-(a-b)+1/100}; X_i>=X_m^-.
Hence there is \tilde g∈C^1(I_x), \tilde g=k·ω^N on ℓ, |\tilde g'|>=(3/4)𝔱_m|k|_∞-|k|_∞X_m^{-1/2}>=𝔱_m|k|_∞/2, and by Lemma 5 (p=1)
 (6.1) |{t∈I_x: ζ(t)∈𝒪_{N-1}, |k·ω^N|<κ_N}| <= 4κ_NR_m^{dp+1}.
**Case 2:** |s_x(V^𝒬)|<𝔱_m|k|_∞ for all x with [x]∈{m-1,m}. Then |s_x(V)|<=2𝔱_m|k|_∞ for these x and all V∈𝒬. Vary t=τ_{n_0}∈[1,2], keep V and the other τ_l fixed; ρ_{n_0}=tρ^0, ρ^0:=ρ^0_{n_0}∈[X_m^{-2},X_m^{-1}].
 - k·E does not depend on t.
 - *The coefficient formula.* The multinomial theorem gives, with I^α=ΠI_n^{α_n},
 (6.2) 𝓛(I)=[G_{p+1}]=(λ/(p+1))Σ_xΣ_{|α|=p+1}((p+1)!/α!)²Π_nψ_n(x)^{2α_n}I^α.
 For ∂_{I_{n_0}}^p∂_{I_n}𝓛 only α=pe_{n_0}+e_n counts; for n=n_0 it is (λ/(p+1))(p+1)!𝔡, for n≠n_0 it is (λ/(p+1))(p+1)²p!Σ_xψ_{n_0}(x)^{2p}ψ_n(x)². So
 (6.3) ∂_t^p(k·∂_I𝓛(ρ))=p!(ρ^0)^pλ[(p+1)Σ_xψ_{n_0}(x)^{2p}s_x-p k_{n_0}𝔡].
 As Σ_xψ_{n_0}^{2p}<=1 and supp ψ_{n_0}⊂{[x]∈{m-1,m}}, the first term in [..] is <=2(p+1)𝔱_m|k|_∞<=(p/4)|k|_∞𝔡 for L large (𝔱_m=R_m^{-1}R_m^{-dp}). So |(6.3)|>=(3p/4)p!|λ|(ρ^0)^p|k|_∞𝔡.
 - Z_j with j>=p+2: after p derivatives in I_{n_0} and one in some I_n at least one further action of a ring >=m-B is left, so |∂_t^p(k·∂_IZ_j(ρ))|<=(ρ^0)^p|k|_∞R_m^C(X_m^-)^{-1}.
 - \hat ω^i depends on τ_{n_0} only if i>=m-B. By Lemma 4 (r=p) k·\hat ω^i has an extension from {t:ζ(t)∈𝒪_{N-1}} to R with p-th derivative <=C|k|_∞X_i^{-a}h_{i-1}^{-p}<=|k|_∞X_i^{-(a-pb)+1/100}, and a-pb=4p. The sum over i>=m-B is <=|k|_∞X_m^{-4p+1/10}<=(ρ^0)^p|k|_∞X_m^{-1}.
 So there is \tilde g∈C^p([1,2]), \tilde g=k·ω^N where ζ(t)∈𝒪_{N-1}, with |\tilde g^{(p)}|>=(p/2)p!|λ|(ρ^0)^p|k|_∞𝔡>=X_N^{-2p-1/1000}. By Lemma 5, with κ_N=X_N^{-4p},
 (6.4) |{t∈[1,2]: ζ(t)∈𝒪_{N-1}, |k·ω^N|<κ_N}| <= 2pX_N^{-4+2+1/1000} <= X_N^{-2+1/200}.
*Why Case 2 is needed:* k·ω may be (nearly) independent of all V_x, for instance if two of the ψ_n have nearly the same ψ_n(x)² for all x. *Why p≥2 is not harder:* in (6.3) only the p-th derivative in one action is used; the lower Taylor coefficients in t, which contain all other actions, play no role.

### 6.2 Measure
The set S depends on the cell of V. Therefore the modes of S^(m) are labelled (m,1),(m,2),..,(m,|S^(m)|), and τ=(τ_{m,i})_{m>=1,1<=i<=CR_m^d} is taken from the fixed space [1,2]^∞ with the product Lebesgue measure Leb; the superfluous τ_{m,i} are never used. All objects of step N are determined by V_y, [y]<=N+2B, by the finitely many cell intervals I_y, [y]<=N+2B (they fix the eigenvalues at V^𝒬 and their continuation) and by finitely many τ; so there is no problem of measurability.
 (6.5) (Prob⊗Leb){(V,τ): V∈𝒱(L), (V,τ)∈𝒪_{N-1}∖𝒪_N} <= X_N^{-1}, N>=1.
*Proof.* If V∈𝒱, its cell is good. *Case 1:* fix a site x, |x|<=R_N, fix all V_y, y≠x, and τ. V_x runs through <=CR_N^C intervals I. For each I the cell 𝒬=I×Π_{y≠x}I_y is fixed; if it is good, the vectors k∈𝒵_N with x(𝒬,k)=x are determined, there are <=X_N^{1/200} of them, and by (6.1) the bad V_x∈I form a set of length <=X_N^{1/200}4κ_NR_N^{dp+1}. Multiply by the density bound D_0, the number of intervals and the number of sites: <=X_N^{-b+1/100}. *Case 2:* fix V; then S, 𝒵_N and n_0(k) are fixed. For each k∈𝒵_N use Fubini in τ_{n_0} and (6.4): <=X_N^{1/200}X_N^{-2+1/200}. The sum is <=X_N^{-1}. ∎
Let 𝒪_∞:=∩_N𝒪_N and T_V:={τ:(V,τ)∈𝒪_∞} for V∈𝒱(L). By (6.5) E[1_{V∈𝒱(L)}Leb(T_V^c)]<=2X_1^{-1}<=L^{-20}, so by (3.1) Prob(V∉𝒱(L) or Leb(T_V)<1-L^{-1/2})<=CL^{-19}. By Borel-Cantelli, for a.e. V and all sufficiently large L=2^i: V∈𝒱(L) and **Leb(T_V)>=1-L^{-1/2}**.

=================== BLIND-G.md, PART 5 of 5 (sections 7, 8, 9) ===================
## 7. THE LIMIT; PROOF OF (ii)-(v)

Let L be large, V∈𝒱(L), τ∈T_V, so ζ=(V,τ)∈𝒪_N for all N. (For (i) and (v) V also satisfies (P2)-(P4) and L>=L_1(V), see 3.4.) Put
 ω_n:=lim_Nω^N_n=E_n+(∂_{I_n}Z)(ρ)+Σ_{i>=[n]}\hat ω^i_n,  |ω_n-ω^N_n|<=2X_N^{-a} for N>=[n].
*Frequencies (iii).* Let k∈Z^S∖{0} have finite support. For large N all rings of supp k are old at step N, so |k|_N=N^{-2}|k|_1<=2log X_N, that is k∈𝒵_N. Then |k·ω|>=|k·ω^N|-2|k|_1X_N^{-a}>=X_N^{-b}-2|k|_1X_N^{-a}>0. For [n]=m by (4.1) |ω_n-E_n|<=R_m^C(X_m^-)^{-p}+2X_m^{-a}<=X_m^{-1/2}=exp(-R_m^β/2).
*The torus.* For θ∈T^S let q^N(θ):=Φ_N(J=0,φ=(θ_n)_{n∈S_N}), extended by 0 to S; this is a real point. By Prop. 2 and (H_N)(b) |q^{N+1}(θ)_n-q^N(θ)_n|<=X_N^{-(a-b)+1/10} for [n]<=N, and |q^N(θ)_n|<=X_{[n]}^{-1/4}/2. So q^N(θ)∈𝓑^w converges coordinatewise and uniformly in θ, hence uniformly in 𝓔 (the tails [n]>m are <=X_{m+1}^{-1/20} in 𝓔), to a continuous map q^∞:T^S→𝓑^w⊂𝓔, and by (5.2)
 (7.1) |q^∞(θ)_n-ρ_n^{1/2}e^{-iθ_n}| <= X_{[n]}^{-3}   (a-b>=4).
**U(θ):=Σ_{n∈S}Γ(q^∞(θ))_nψ_n**, Γ from Prop. 1(iii) (u-components). U:T^S→l² is continuous. |q^∞(θ)_n|<=2X_{[n]}^{-1/2}, so by Prop. 1(i) with α=1/2 and ρ_n^{1/2}>=X_{[n]}^{-1}
 (7.2) |<ψ_n,U(θ)>-ρ_n^{1/2}e^{-iθ_n}| <= X_{[n]}^{-1.45}+X_{[n]}^{-3} <= ρ_n^{1/2}/1000.
*The equation (iv).* Fix n and let N>=[n]+B, q^N(t):=q^N(θ+tω^N). Since Φ_N is canonical and H_N=e_N+ω^N·J+P_N,
 d/dt u^N_n(t)=(ω^N·∂_φ)u^N_n={u^N_n,ω^N·J}={u^N_n,H_N}-{u^N_n,P_N}=-i(∂_{v_n}K^{(N)})(q^N(t))-{u^N_n,P_N}.
At J=0 and real φ |{u^N_n,P_N}|<=CR_N^dε_N/r_N<=X_N^{-a+1/10} (Cauchy; the strips are >=1). The part N_0+Z of K gives the same derivative ∂_{v_n} as the corresponding part of K^{(N)}, because a monomial with the mode n has all modes in rings <[n]+B<=N. The difference of ∂_{v_n}R_{(N)}(Π_Nq) and ∂_{v_n}R_{(∞)}(q) at points of 𝓑^w is <=2X_{[n]}^{1/5}X_{N+1}^{-3.5a} by (4.3) and Cauchy's estimate in v_n. So with K=𝓗∘Γ
 q^N_n(t)-q^N_n(0)=∫_0^t(X_K)_n(q^N(s))ds+O(|t|X_N^{-1}).
For N→∞ q^N(s)=q^N(θ+sω^N)→q(s):=q^∞(θ+sω) in 𝓔, and X_K is continuous and bounded on 𝓑^w. So q_n(t)-q_n(0)=∫_0^t(X_K)_n(q(s))ds; s↦X_K(q(s)) is continuous into 𝓔, so q∈C^1(R;𝓔), \dot q=X_K(q), and by Prop. 1(iii) \tilde q=Γ(q) satisfies \dot{\tilde q}=X_𝓗(\tilde q) at real points. Hence u(t)=Σ_n\tilde q_n(t)ψ_n=U(θ+tω) is a solution of (1) in C^1(R;l²) (𝓔→l² is continuous and linear; W contains exactly the matrix elements of H which are not in N_0).
*Injectivity (ii).* Let U(θ)=U(θ+χ). In a small ball of l² (1) is an ordinary differential equation with a Lipschitz right side; so U(θ+tω)=U(θ+χ+tω) for all t. By (iii) and Kronecker's theorem {θ+tω} is dense in T^S; so U(ϑ)=U(ϑ+χ) for all ϑ, and U(ϑ)=U(ϑ+jχ) for all j∈Z. (7.2) gives |1-e^{-ijχ_n}|<=1/500 for all j∈Z and n∈S, so χ=0. T^S is compact, so U is a homeomorphism onto U(T^S). The closure of the orbit {U(θ+tω)} is U(T^S) (density), and t↦U(θ+tω) is Bohr almost periodic, because U is continuous on the compact group T^S (uniform approximation by trigonometric polynomials). This proves (ii),(iii),(iv).
*(v).* Let [n]=m, φ_n from (3.5). <φ_n,u(t)>=<ψ_n,u(t)>+<φ_n-ψ_n,u(t)>, and the last term is <=e^{-νℓ_{m-1}/3}<=X_m^{-2}<=ρ_n^{1/2}/1000 (||u||<=1; (2.2)). By (7.2) the mean value of <φ_n,u(t)>e^{iω_nt} differs from ρ_n^{1/2}e^{-iθ_n} by <=ρ_n^{1/2}/500. For [x]=m: |U(θ)_x|<=Σ_{[n]∈{m,m+1}}2·3X_{[n]}^{-1/2}<=CR_m^dexp(-R_m^β/2)<=Cexp(-|x|^β/3), C independent of L. ||U(θ)||²<=Σ_mCR_m^d·9X_m^{-1}→0 for L→∞, uniformly in θ. ∎
*The literal form.* With R'_m=2^mL, S'^(m) and ρ_n^0 of (2.3) these are the statements (i)-(v) of Theorem G with A=2; see the end of section 2.

## 8. HOSTILE REFEREE REPORT

**8.1 Which quantity depends on what?**

| object | depends on V_y with | on τ_l with |
|---|---|---|
| E_n, ψ_n, [n]=m | [y]∈{m-1,m} | - |
| classification, S^(m), case 1/2, x(𝒬,k) | only on the cell intervals I_y | - |
| coefficient of a monomial of 𝒫_j with rings in [i,i'] | i'-j<=[y]<=i+j-1 | - |
| F_{(N)}, Γ_{(N)}, R_{(N)} | [y]<=N+2B | - |
| Z^{(N)}, K^{(N)}, Φ_N, P_N, ω^N, \hat ω^N, 𝒪_N | [y]<=N+2B | [l]<=N+B |
| Γ, K, U, ω | all | all |

 The full flow Γ=Γ_{(∞)} depends on V in all rings, and so would its restriction to S_N. A derivative of k·ω^N in V_x could then contain contributions of all earlier steps i, also with i much smaller than [x], and with h_i^{-1} these would not be under control. Therefore step N uses the truncated flow Γ_{(N)}. The price is the comparison (4.3), and this is the only point where infinitely many modes and different truncations meet. The weights ϖ_m in (4.4) are necessary: without them the error of the truncation in the low rings (where the modes are large) would not be small compared with X_{N+1}^{-3a}.
 In Case 1 a correction \hat ω^i with i<[x]-2B does not depend on V_x at all; for i>=[x]-2B its size X_i^{-a} beats the loss h_{i-1}^{-1}~X_{i-1}^b of Cauchy's estimate on the complex neighbourhood of the Cantor set 𝒪_{i-1}. In Case 2 the loss is h_{i-1}^{-p}~X_{i-1}^{pb}, and one compares with the main term (ρ^0_{n_0})^p>=X_m^{-2p}; this forces a-pb>2p, that is a>4p²+2p, and it is the reason for a=4p²+4p.
**8.2 Modes near the boundary of two rings.** Outer modes of 𝓡_m and inner modes of 𝓡_{m+1} can be coupled with strength ~ε. They are re-diagonalised (Step 2 in 3.3) and belong to S^(m+1); they are treated like all other modes, with one action and one frequency each. The width ℓ_m of the boundary zones satisfies R_m^β<<ℓ_m<<R_m; the first relation makes W harmless, the second keeps the zones of one ring apart. The classification uses the centres at V^𝒬 and is constant on 𝒬^c; so nothing jumps while V_x or complex parameters vary. The gaps of T(V) come from (P5) for 𝓡_m∪𝓡_{m+1}; this and (e) are the only places where unions of rings are needed.
**8.3 Small divisors.** (a) *Normal form:* only |k|_1<=2M and k supported in M consecutive rings; polynomial lower bound R^{-C_4} on the whole complex cell, from (P5). (b) *KAM step N:* all k∈𝒵_N, one uniform bound κ_N=X_N^{-b}, no factor |k|^{-τ}. This is possible because of the large strips (1/4)log X_m: a cut-off |k|_N<=2log X_N leaves only X_N^{1/200} vectors k although S_N has ~R_N^d elements; recent rings lose C log R_N in the strip, and old rings, of which there are at most CR_N^{β/2} modes, lose N^{-2}. No limit on |supp k| is used. (c) *Measure:* for each k one parameter is enough, V_x (Case 1) or τ_{n_0} (Case 2). The decision depends only on the cell and on k, not on the parameter that is varied. In Case 2 n_0 may lie in a very low ring m; then the p-th derivative ~(ρ^0_{n_0})^p is only larger. The coefficients of lower order in τ_{n_0} may be anything, since Lemma 5 uses only the p-th derivative. The measure is X_N^{-b/p+2}=X_N^{-2} per k. The normal form Z contains all terms up to degree M in the actions; terms with j>=p+2 are smaller by a factor X^{-1+} because at least one more action is left after p+1 derivatives.
**8.4 Boundary terms.** W is not in N_0. It is a part of R_{(N)}. Its new part at step N+1 is <=exp(-2νℓ_N)R^C<<ε_{N+1}=exp(-3aR_{N+1}^β) as ℓ_N/R_{N+1}^β→∞; its low part changes only through (4.4) and is damped by ϖ_m. W_{nn}=0 because E_n=<ψ_n,Hψ_n>. In the limit X_𝓗 contains the complete W, so u solves (1) with the original H, not with a truncated or block-diagonal operator.
**8.5 Constants.** Order of choice: p → b,a,M,B,q; then (from the data, (Loc) and (P5) with 2M) C_2 → C_3 (>>C_2) → C_4, and C_5 (>>C_3), C_6=2000(d+2); then L. All inequalities "for L large" are of the type R_m^C<=X_m^{1/1000} or X_1^{-(ς-1)a}<=1/16 and hold for all rings at the same time; no constant depends on N, on |S_N| or on V. L_1 depends on V only through Borel-Cantelli (3.1),(6.5) and through C_V, γ_V in 3.4. Sums over modes cost factors R_N^d, never powers of X_N; the splitting of P in degrees of J is done by Schwarz' lemma in one complex variable, so it costs no factor |S_N|.

| exponents of X | p=1 | p=2 | needed for |
|---|---|---|---|
| b=4p | 4 | 8 | b/p-2=2>1: measure (6.4); the 2 is the 2 of (2.4) |
| a=4p²+4p | 8 | 24 | a-pb=4p>2p; a-b=4p²>1 |
| r_N: 2a, ε_N: 3a | 16, 24 | 48, 72 | ε/r=X^{-a}; ε/(κr)=X^{-(a-b)} |
| M=10a | 80 | 240 | 2M/5=4a>3.5a: order of the normal form |
| B=M²+M, q=40MB | 6480, 20736000 | 57840, 555264000 | ς^{2B+1}<=1+1/(20M) |

 The numbers are not optimised; L is astronomically large.
**8.6 The limit; completeness.** Only J=0 and real angles are used in the limit; r_N→0 causes no loss since the estimate ε_N/r_N=X_N^{-a}→0 controls the vector field at J=0. Convergence takes place in 𝓔 because all q^N lie in the compact set 𝓑^w. k·ω≠0 is proved for each fixed k separately (k∈𝒵_N for N large), so no uniform lower bound for all k is claimed. Every eigenfunction of H is reached: 3.4 uses completeness of (ψ_n) in l² and the counting and separation estimates (P2)-(P4); no eigenfunction is lost at the spheres, because the modes of 𝒜_m are only rotated among themselves.
**8.7 Why thin rings; what is not claimed.** If one set of modes is attached to each ring of ratio 2 directly, a monomial of order 2j can reach down j rings, where the amplitudes are X^{-1/2} with X=X_{N+1}^{2^{-βj}}; then this estimate gives for no fixed order M a remainder <=X_{N+1}^{-3.5a}, and one would have to use a normal form around the torus of the previous stage, as in hint (a). With thin rings a monomial of order <=2B stays in a range of B thin rings, where the bounds X_m^{-1/2} of the amplitudes vary only by the factor 1-1/(20M) in the exponent (2.1). This separates the *range* of the coupling (thin rings) from the *law* of the actions (thick rings). A natural number A>2 would need the exponent A^β in the place of 2 in (2.4) and larger b,a,M,B; I did not write this down, since A=2 suffices. No statement is made on the measure or the stability of the set of the tori, and no lower bound for |k·ω|. (Loc) and (P2)-(P5) are not proved here.
**8.8 Numerical checks** (/tmp/blind/check7.py, output check7.out). (1) (6.2) agrees with the angular average and (6.3) with the p-th divided difference for p=1,2,3 with random orthonormal vectors (all printed digits). (2) The inequalities between the exponents which are used in sections 2-6 hold for p=1..40, with ς-1 replaced by its upper bound 1/(20MB) and with room X^{1/100} for the powers of R. (3) For d=1, ε=1, V uniform in [-4,4], rings with ratio 2 and β=1/2 the construction of 3.3 (boxes of 3 and of 4 rings) gives an orthonormal basis up to 7e-15; max|W| between a ring and the lower ones decays like exp(-cℓ_{m-1}) with c between 0.32 and 0.40; all tested modes belong to different eigenfunctions with overlap >0.99. (4) (/tmp/blind/check8.py) In a model with one mode per ring, p=1 and random coefficients, G_2, F_2 and the brackets ad^kG_2, k<=3 (up to class 5, 36176 monomials) satisfy the rules of the classes 𝒫_j (interval of rings, dependence on V, Lemma 2) without exception, and Y_{[N]}-Y_{(N)} contains only monomials with all rings >=N+2, as claimed in (4.2) (N=1,2,4). These are tests of formulas, not parts of the proof.

## 9. LOG (times from `date -u`, 22 Dec 2026)
18:28 statement saved. 18:42 plan saved. 18:51 sections 2,3 written. 18:53 section 4 written. 19:00 section 5 written; correction in section 4: the truncated objects depend on V_y with [y]<=N+2B (not N+B), because a coefficient of 𝒫_j can contain contracted modes up to j-1 rings above its smallest ring; the property was added to the definition of 𝒫_j. 19:02 sections 6,7 written. 19:03 check7.py run. 19:05 sections 1,8 written, text assembled; then sections 1-8 reread line by line as a referee. 19:10 improvement: first version had ρ_n^0=exp(-R_{[n]}^β) with the thin rings; the proof was changed so that only (2.4) is used (b=4p instead of 3p), which gives the literal law with A=2. 19:11 check7.py run again with the new exponents. 19:12 check8.py (classes, truncation) run; last reading and sending of the text.

=================== END OF BLIND-G.md (5 parts) ===================
CLOSING REMARK (not part of the file). The text is complete: 5 parts, together the file /tmp/blind/BLIND-G.md (50583 characters). After sending parts 1-4 I compared them by program with the file; they agree word for word. While sending I reread sections 0-7 once more against the exponents of the final version and found nothing to correct.
VERDICT: the statement is TRUE. (i) RECONSTRUCTED; (ii)-(iv) RECONSTRUCTED; (v) RECONSTRUCTED; each for p=1 and for p>=2, literally with A=2 for every β in (0,1). This is modulo the black boxes (Loc), (P5) (used with 2M in the place of M) and (P2)-(P4), which I did not prove. The rereading was done by me alone, so the proof has had no independent check; the points I would give to another referee first are the comparison of the truncated flows (4.3)-(4.4), the count (5.1), and Case 2 in 6.1.
