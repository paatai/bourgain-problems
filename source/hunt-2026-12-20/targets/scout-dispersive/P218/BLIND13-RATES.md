<!-- Blind reconstruction: P218, Theorem I (other rates of decay: exp(-(log R)^kappa) with kappa > 2, and exponential decay); result: RECONSTRUCTED for both, and more than asked: every kappa > 1. The text quotes the earlier text of the same worker on Theorem G by number (G(4.3), G-Lemma 2 ...).
Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-3c9fa28d-0029-5f4a-91a0-e983477493ce) that saw only the statement, and no hint for the proof; but the request named three critical places to check (polynomial losses for slow decay, the product over all old angles, the tails of the eigenfunctions for exponential decay), not our proof; last part sent 20:06 UTC, 22 December 2026;
4 part(s), joined here without changes by the coordinator. No human has checked this text. -->

TASK 4 (THEOREM I) IS FINISHED. Complete text of /tmp/blind/BLIND-I.md in 4 parts, word for word. Short result:
(1) slow decay, every kappa > 2: RECONSTRUCTED (literally, all of (i)-(v), every p >= 1, for every natural a >= 2).
(2) exponential decay: RECONSTRUCTED (literally, all of (i)-(v), every p >= 1, for every natural A >= 2; c_0 depends only on p, mu, A).
More than asked: (1) is proved for every kappa > 1, and even for rho^0 = exp(-C_*(log R_m)(log log R_m)) with C_* large (Theorem I⁺ and Addendum, section 6). Polynomial decay: not reached (no proof, no counterexample), see 6.2.
Rules kept: statement only, no repository, no web search, no git, no other agents. Everything is modulo the black boxes (Loc), (P2)-(P5) and uses my own text BLIND-G.md by number.

=================== BLIND-I.md, PART 1 of 4 (sections 0-3) ===================
# BLIND-I.md

Output of `date -u` when the statement was saved: Tue Dec 22 07:29:53 PM UTC 2026

## 0. STATEMENT (word for word)

SETTING. As in your task on Theorem G: Z^d, eq. (1) with f(t) = lambda t^p + O(t^{p+1}), p >= 1, lambda != 0, f real analytic near 0; hypothesis (Loc); black boxes (P5) and (P2)-(P4).

THEOREM I (other rates of decay of the actions). Theorem G stays true if the stretched exponential law rho_n^0 = exp(-R_m^beta) is replaced by one of the following laws.
 (1) SLOW decay. For every kappa > 2 there is a natural number a >= 2 (depending on kappa and p) such that for almost every V and all large L = 2^i: with R_m = L^{a^m} (R_0 = L), blocks S^(m) of modes that belong to {|x|_inf <= R_m}, not to {|x|_inf <= R_{m-2}}, and rho_n^0 = exp(-(log R_m)^kappa) for n in S^(m), there are for most tau in [1,2]^S (measure -> 1 as L -> infinity) tori of full dimension with the actions rho_n = tau_n rho_n^0, and all assertions (i)-(v) hold, with |omega_n-E_n| <= exp(-(log R_{m-1})^kappa/2) and |U(theta)_x| <= C exp(-(log|x|_inf)^kappa/3). So the actions satisfy exp(-C(log|x|)^kappa) <= rho_n^0 <= exp(-(log|x|)^kappa) at the point x where the n-th eigenfunction is centred (|x| large): they decay more slowly than exp(-|x|^beta) for every beta > 0.
 (2) EXPONENTIAL decay. There are a natural number A and c_0 > 0 (depending on p, d, mu and on the constants of (P5)) such that the same holds with R_m = A^m L and rho_n^0 = exp(-c_0 R_m), n in S^(m); then |U(theta)_x| <= C exp(-c_0|x|_inf/3). So there are almost-periodic solutions in which EVERY eigenfunction is excited and which are exponentially localized in space, uniformly in time.
Other scales or constants are fine, if you say which; the essential claims are: every kappa > 2 is possible in (1), and genuinely exponential decay in (2), both for every p >= 1 and with all eigenfunctions excited.

TASK. (a) Save the statement with the time. (b) Go through your proof of Theorem G and list every place where R_m, the widths of the boundary layers, rho_m, the number of modes, the strips and the small divisors are compared with each other. (c) Say which relations between the scales are really needed, and prove them for (1) and (2), or show where a new argument is needed (critical places that I would check: polynomial losses R_{m+2}^C against rho_m for slow decay; the product over all old angles of the small divisor losses, that is, the sup over k of a product of powers of (1+|k_l|) against exp(-sum sigma_l|k_l|), for R_m^d old angles when -log rho_m is only a power of log R_m; tails exp(-mu ell_m) of the eigenfunctions against rho_{m+2} for exponential decay). (d) Say where the limit kappa > 2 comes from in your proof, and whether 1 < kappa <= 2 or polynomial decay is out of reach of the method. (e) Hostile rereading.
Verdict separately for (1) and (2): RECONSTRUCTED | PARTLY RECONSTRUCTED (which kappa, which part) | FAILED (where) | STATEMENT FALSE.
Time (check `date -u`): finish by 22:15 UTC today; interim state at about 21:00 UTC. Send the complete text in parts of at most 15000 characters. You report to me only.

RULES (from the message): same rules as before: statement only, it may be true or false; no repository, no web search for the statement, no git, no other agents. My own texts may be quoted by number; say exactly what is quoted and what changes. ("G" = /tmp/blind/BLIND-G.md; numbers like G(4.3), G-Lemma 2, G-Prop. 1 refer to it.)

## 1. VERDICTS

| statement | verdict |
|---|---|
| (1) slow decay, every κ>2, every p>=1, all of (i)-(v) | RECONSTRUCTED, literally, for every natural a>=2 (so a=2 does it for all κ and p) |
| (2) exponential decay, every p>=1, all of (i)-(v) | RECONSTRUCTED, literally, for every natural A>=2; c_0 depends only on p, μ, A |
| more than asked: (1) for every κ>1, and even for ρ^0=exp(-C_*(log R_m)(log log R_m)), C_* large | proved (Theorem I⁺ and Addendum, section 6), with a finer norm in the KAM steps |

Both statements are TRUE. The proof is my proof of Theorem G with general scales (Theorem G\*, section 2) and with three changes: (A) a law between X^{-D} and X^{-1} with any D instead of D=2 (new exponents (2.1)); (B) other weights in the strips (4.4), which is where κ>2 enters; (C) a new argument for the Fourier-Bohr coefficients and for the injectivity (4.6), because G(7.2) is false when ρ^0 jumps by a large power at the spheres |x|=R'_m. For (2) only the widths ℓ_m=c_1R_m and a small c_0 are new. Black boxes as in G: (Loc), (P5) (with 2M in the place of M), (P2)-(P4).
*Answer to (d) in one sentence:* κ>2 comes only from the number ~log R_m of KAM levels at which the ~R_m^d angles of ring m are active, times the entropy C log R_m per unit of |k|; it is not a limit of the method — if one uses that the modes of one ring interact only locally, κ>1 is enough; polynomial decay is missed by a factor log log R in the exponent.

## 2. THE THEOREM FOR GENERAL SCALES

"G" is my text BLIND-G.md; G(4.3), G-Lemma 2, G-Prop. 1 .. are its formulas and statements. Thin rings, S^(m), [x], [n], S_N, E_n, ψ_n, W, 𝒫_j, 𝓔, 𝓑(r), 𝓑^w, F_{(N)}, Γ_{(N)}, R_{(N)}, Z, K^{(N)}, Φ_N, ω^N, 𝒪_N .. have the same meaning as there.

*Exponents.* Let D>=2 be a natural number (in G: D=2) and
 (2.1) b:=(D+2)p, a:=(D+2)p²+2Dp, M:=10a, B:=M²+M; so b/p-D=2, a-pb=2Dp, a-b=(D+2)p(p-1)+2Dp>=2D>=4. (D=2 gives b=4p, a=4p²+4p as in G.)
*Scales.* For every L=2^i let sequences R_m, ℓ_m, Λ_m>0 (m>=0) be given, X_m:=e^{Λ_m}, X_m^-:=X_{max(1,m-2B-1)}, ν:=μ/20. Assume (ς, s_0>0 do not depend on L and m):
 (S1) Λ_m=ς^mΛ_0, ς>1, ς^{40MB}<=2, Λ_0→∞ for L→∞.
 (S2) R_0>=L, R_{m+1}>=(1+s_0)R_m, log R_{m+2B+1}<=2log R_m, 2(m+1)²Λ_m<=R_m² for all m>=0.
 (S3) νℓ_{m-1}>=(M+D)Λ_m for all m>=1.
 (S4) ℓ_m<=ℓ_{m+1} (m>=0) and 8(ℓ_{m+1}+1)<=R_m-R_{m-1} (m>=1).
 (S5) sup_{m>=0}(log R_m)²/Λ_m→0 for L→∞.
*Law.* ρ_n^0=exp(-Λ'_{[n]}) with numbers Λ'_m, Λ_m<=Λ'_m<=DΛ_m, that is
 (2.2) X_{[n]}^{-D}<=ρ_n^0<=X_{[n]}^{-1}.

**Theorem G\*.** Assume (Loc), (S1)-(S5), (2.2). For almost every V and all sufficiently large L=2^i there are S^(m), S=∪S^(m), an orthonormal basis (ψ_n) of l²(Z^d) and E_n∈R with
 (i*) for n∈S^(m): ψ_n is real, supported in {R_{m-2}<|x|<=R_m} ({|x|<=R_m} if m<=2), ||(H-E_n)ψ_n||<=e^{-νℓ_{m-1}}; there is a numbering (φ_n)_{n∈S} of all eigenfunctions of H, each one exactly once, with ||ψ_n-φ_n||<=e^{-νℓ_{m-1}/3};
 (ii*) a set T_V⊂[1,2]^S of measure >=1-L^{-1/2}, and for τ∈T_V, ρ_n=τ_nρ_n^0, ω∈R^S and a continuous injective U:T^S→l²(Z^d) with
 (iii*) k·ω≠0 for all finitely supported k≠0; |ω_n-E_n|<=X_m^{-1/2} for n∈S^(m);
 (iv*) u(t)=U(θ+tω) solves (1) in C^1(R;l²), is Bohr almost periodic, its orbit closure is U(T^S)≅T^S;
 (v*) the Fourier-Bohr coefficient of <φ_n,u(t)> at e^{-iω_nt} differs from ρ_n^{1/2}e^{-iθ_n} by <=ρ_n^{1/2}/500, for every n∈S; |U(θ)_x|<=R_m^CX_m^{-1/2} for [x]=m; sup_θ||U(θ)||→0 for L→∞.

*Constants.* C, c, C_1, C_2, .. as in G, section 2; they may now also depend on D, ς, s_0 and on the speed of convergence in (S1),(S5) (that is: on the family of scales), but not on L, m, N, the number of modes or V. Consequences of (S1)-(S5) that replace G(2.1),(2.2):
 (2.3) X_m^->=X_m^{1-1/(20M)}, ς^{2B+1}<=1+1/(20M), ς-1<=1/(20MB), ς^B-1<=1/(20M).
 (2.4) For every C' and L>=L(C'): R_m^{C'}<=X_m^{1/1000}; R_m^{C'}e^{-νℓ_{m-1}}<=X_m^{-(M+D)+1/1000} (m>=1); C'(log R_m)²<=Λ_m; X_1>=L^{21}.
 (2.5) Σ_{m>=i}X_m^{-s}<=2X_i^{-s}, Σ_{m<=i}(X_m/X_i)^s<=2 for s>=1/10 (and L large).
 (2.6) R_{m'}<=R_m^2 for m<=m'<=m+2B+1. So a power R_{m'}^C with |m'-m|<=2B+1 may be replaced by R_m^{2C}.
*Proof.* (2.3): 2^{(2B+1)/(40MB)}<=1+1/(20M), 2^{1/(40MB)}-1<=1/(20MB), 2^{1/(40M)}-1<=1/(20M), and Λ_{m-2B-1}>=ς^{-2B-1}Λ_m. (2.4): (S5), (S3); log R_m>=log L. (2.5): X_{m+1}/X_m=X_m^{ς-1}>=X_0^{ς-1}→∞. ∎

## 3. TASK (b): ALL PLACES IN G WHERE SCALES ARE COMPARED

| no. | place in G | what is compared | relation that is needed |
|---|---|---|---|
| 1 | (2.1), used in (4.1),(4.4), Step 5, 6.1 | amplitudes of rings at distance <=2B+1 | slow variation of Λ_m: (S1) |
| 2 | (2.2); all sums over m | X_{m+1}/X_m large | (S1) |
| 3 | (3.1); (G1),(G2) | number of sites/pairs R_m^C against probabilities R_m^{-20}; (P5) for Λ_m^3 with <=CR_{m+B}^d sites | (S2) |
| 4 | Lemma 1, Steps 1,2,(e) | cells η_m=R_m^{-C_3} against gaps R_{m'}^{-C_2}, m-1<=m'<=m+B | (S2), C_3>>C_2 |
| 5 | (3.4), Step 2, (c),(d),(e) | tails e^{-(μ/9)ℓ_m} against R_{m+1}^C and gaps | ℓ_m>>log R_{m+1}: (S3) |
| 6 | (3.4), classification | widths ℓ_m, ℓ_{m+1} against thickness R_m-R_{m-1} | (S4) |
| 7 | 3.4, (3.5) | e^{-νℓ_{m-1}/2} against γ_V(1+R_m)^{-τ}, C_V | (S3) |
| 8 | (4.1), Lemma 2, Prop. 1(i) | number of monomials and BNF divisors, R_m^C, against X_m^{-α} | R_m^C<=X_m^{1/1000}: (S5) (even log R_m<<Λ_m) |
| 9 | (4.4) | weights ϖ_m=(X_m/X_N)^M at neighbouring rings | (S1): M(ς^B-1)<=1/20 |
| 10 | (4.3), W-term | e^{-2νℓ_{m-1}} against X_m^{-M-1} | **(S3)** |
| 11 | 5.1 | r_N=X_N^{-2a} against ρ_n^0>=X_N^{-D} | 2a>D |
| 12 | 5.1, strips | σ_m(m)=Λ_m/4-2 against the sum of all later losses Δ_N(m) | **(S5)**, after a change of Δ_N, see 4.4 |
| 13 | (5.1) | number of k in 𝒵_N and tail of the Fourier series against X_N^{1/200}, X_N^{-9/10} | R_m^d modes per recent ring, <=CΛ_N^{1/2} modes in all old rings together; see 4.4 |
| 14 | Steps 1-3 | |k|_1, R_N^C, N² against X_N^{1/100} | (S2),(S5) |
| 15 | Step 4 | gain ε_{N+1}/ε_N=X_N^{-3a(ς-1)} against (r_{N+1}/r_N)²=X_N^{-4a(ς-1)}, loss X_N^b | (S1): 3a(ς-1)<1/10 |
| 16 | Step 5 | r_{[l]} in the last B rings against ε_{N+1}/r_{N+1} | (S1) |
| 17 | 6.1, Case 1 | 𝔱_m=R_m^{-dp-1} against e^{-νℓ_{m-2}}, η_{m-2}, X_m^{-1/2} | (S2),(S3),(S5) |
| 18 | 6.1, Case 2 | (ρ^0)^p𝔡 against X_i^{-a}h_{i-1}^{-p}, κ_N^{1/p} | a-pb>Dp, b/p-D>1 |
| 19 | (6.5) | sites, intervals, #𝒵_N against κ_N | (S5) |
| 20 | (7.1),(7.2) | response of mode n to its neighbours, X_{[n]}^{-1.45}, against ρ_n^{1/2}>=X_{[n]}^{-D/2} | **useless for D>=3, false for D>2p+1**; new argument in 4.6 |
| 21 | (v) | e^{-νℓ_{m-1}/3} against ρ_n^{1/2} | (S3) |

So three places need attention: no. 10/21 for the exponential law (tails of the eigenfunctions), no. 12/13 for the slow law (strips against the number of angles), and no. 20 for the slow law (jump of ρ^0 at the spheres |x|=R'_m of the literal blocks). All others hold for every law with log R_m<<Λ_m and slow variation.
=================== END OF PART 1 of 4 ===================

=================== BLIND-I.md, PART 2 of 4 (sections 4 and 5) ===================

## 4. PROOF OF THEOREM G\*: THE TEXT OF G WITH ITS CHANGES

I go through G line by line. *Quoted from G, with the new exponents (2.1) and scales:* Lemma 1 and (3.1)-(3.5); (4.1)-(4.4), Lemma 2, Prop. 1; the coordinates (5.2), (H_N), (5.3)-(5.5), Prop. 2; Lemmas 4, 5, (6.1)-(6.5); section 7 up to (7.1), the frequencies and the equation (iv). *Replaced:* G(2.1),(2.2),(2.4) by (2.2)-(2.6); the weights and the proof of G(5.1) by 4.4; G(7.2), the injectivity and (v) by 4.6. Everything that is not mentioned is unchanged.

**4.1 G, section 3 (ring basis).** Only (2.6) is new: radii of rings at distance <=2B+1 are not comparable any more, but one is at most the square of the other.
 - (G1),(G2),(3.1): |Λ_m^i|<=CR_m^{2d}; (P5) with η=R_m^{-C_2} gives again a probability <=CR_m^{C-C_2s}<=R_m^{-20}, and Σ_mR_m^{-20}<=CL^{-20} by (S2). The sets Λ_m^i are cubes, annuli, or unions of two neighbouring annuli, as (P5) requires.
 - Lemma 1. A mode of 𝓡_m cannot be inner and outer: (S4). Step 1 compares only powers of R_m. (3.4): one centre has distance >=ℓ_m-1 from the bonds at |x|=R_m, respectively distance >=R_m-R_{m-1}-ℓ_{m-1}-2>=ℓ_{m+1} (i inner) or >=R_{m+1}-R_m-ℓ_{m+1}-2>=ℓ_{m+1} (j outer), by (S4); the factor R_{m+1}^C from (3.3) is absorbed because (μ/8-μ/9)ℓ_m>=C'log R_{m+1} by (S3),(2.4). Step 2, (c), (d): as before. (e): |E_n(V')-E_n(V)|<=R_{[n]}^Cη_{[n]-1}<=R_m^{2C}R_{m-1}^{-C_3}<=R_m^{2C-C_3/2} for m<=[n]<=m+B; C_3 is taken twice as large as in G.
 - 3.4 (all eigenfunctions): needs e^{-νℓ_{m-1}/2}<γ_V(1+2R_m)^{-τ}/2, CR_m^dC_V²e^{-μ_1R_m}-type bounds and Σ_mR_m^de^{-2νℓ_{m-1}/3}<1/C; true for L>=L_1(V), since νℓ_{m-1}>=Λ_m>=(log R_m)². This gives **(i\*)**.

**4.2 G, section 4 (normal form).** (4.1): the number of monomials of 𝒫_j containing a mode of ring m is <=R_{m+B}^C<=R_m^{2C}, and R_m^{2C}(X_m^-)^{-s}<=X_m^{-s+s/(20M)+1/1000} by (2.3),(2.4); this is used with s<=M only (monomials of higher degree are estimated by those of the lowest degree that occurs), so the loss is as small as in G. Lemma 2 and (4.2) are algebra. Prop. 1(i): R_m^C(X_m^-)^{-3α}<=X_m^{-2.9α}. (4.4): M(ς^B-1)<=1/20 is (2.3). (4.3): 0.4M=4a as before; the W-term is <=Σ_{m>=2}R_m^Ce^{-2νℓ_{m-1}}ϖ_m<=Σ_{m>=2}X_m^{-M-1}ϖ_m by (2.4). So Prop. 1 holds word for word.

**4.3 G, 5.1 (coordinates).** 2a>D, so |J_n|<r_N=X_N^{-2a}<<X_N^{-D}<=ρ_n^0 for [n]=N, and (5.2) is analytic on D_N. h_N<=η_{N+2B+1}: h_N<=X_N^{-b}, η_{N+2B+1}>=R_N^{-2C_3}.

**4.4 G, 5.1 (weights) — the essential change.** *Ring m is called old at step N>=m if R_m^{2d}<=Λ_N, otherwise recent.* Put
 (4.4.1) Δ_N(m):=C_6log R_m (recent), Δ_N(m):=N^{-2} (old), C_6:=2000(d+2);  σ_m(m):=Λ_m/4-2, σ_{N+1}(m):=σ_N(m)-Δ_N(m).
(In G the weight of a recent ring was C_6log R_N. For the slow law this would be much too large: ring m is recent as long as (log R_N)^κ<R_m^{2d}, and there log R_N can be a power of R_m.) |k|_N:=Σ_nΔ_N([n])|k_n|, 𝒵_N:={0≠k∈Z^{S_N}:|k|_N<=2Λ_N} as in G.
*(a) The strips stay large.* Ring m is recent only as long as ς^{N-m}Λ_m<R_m^{2d}, that is for at most 1+2d(log R_m)/log ς steps N>=m. So the total loss of ring m is <=C(log R_m)²+2, and by (S5) σ_N(m)>=Λ_m/8 for all N>=m.
*(b) (5.1) holds again:* #𝒵_N<=X_N^{1/200}; |k|_1<=R_N² for k∈𝒵_N; Σ_{0≠k∉𝒵_N}e^{-|k|_N}<=X_N^{-9/10}.
*Proof.* |k|_1<=N²|k|_N<=2N²Λ_N<=R_N² by (S2). Let y∈{1/1000,1/2}. Σ_{k∈Z^{S_N}}e^{-y|k|_N}=Π_{n∈S_N}(1+2/(e^{yΔ_N([n])}-1)). A recent ring m has <=CR_m^d modes with factors <=1+4R_m^{-2(d+2)}; the product over all recent rings is <=exp(CΣ_mR_m^{-4})<=3/2. If m_0 is the largest old ring, all old rings together have <=#S_{m_0}<=CR_{m_0}^d<=CΛ_N^{1/2} modes, with factors <=1+2000N²; since N<=C log Λ_N, their product is <=exp(CΛ_N^{1/2}log(CN))<=X_N^{1/1000}. So the sum is <=2X_N^{1/1000}. Hence #𝒵_N<=e^{2yΛ_N}·2X_N^{1/1000}<=X_N^{1/200} (y=1/1000) and Σ_{k∉𝒵_N}e^{-|k|_N}<=e^{-Λ_N}·2X_N^{1/1000} (y=1/2). ∎
*Comment (the product over the old angles).* All k∈𝒵_N get the same lower bound κ_N=X_N^{-b}, so no product Π(1+|k_l|)^C appears; what has to be paid for the R_m^d angles of ring m is the entropy of the k. Per step it costs C log R_m in the strip as long as the number R_m^d of these angles is large compared with Λ_N^{1/2}, and almost nothing afterwards.

**4.5 G, 5.2 and section 6.** In (5.5) and in the estimate of {f,F} the factor R_N^{2β} (bound of |k|_1) is replaced by R_N². The other estimates use: X_N^{1/100} absorbs R_N^C and N^C; Cauchy's estimates in φ_n on strips of width >=N^{-2}/2; 3a(ς-1)<=3a/(20MB)<1/10, 4a(ς-1)-3a(ς-1)=a(ς-1)>0 with X_0^{a(ς-1)}→∞; a-b>=4; in Step 5 (X_{N+1}^-)^{-2a}r_{N+1}R_{N+1}^C<=X_{N+1}^{-3.9a}. So **Prop. 2 holds word for word.**
 6.1, Case 1: |s_x(V)-s_x(V^𝒬)|<=|k|_∞CR_m^{3d}η_{max(m-2,1)}<=|k|_∞CR_m^{3d-C_3/2}<=𝔱_m|k|_∞/4 (C_3 large); the error e^{-νℓ_{max(m-2,0)}}<=X_{max(m-1,1)}^{-(M+D)} and the corrections (X_m^-)^{-(a-b)+1/100}R_m^C are <<𝔱_m=R_m^{-dp-1}. So (6.1) holds.
 6.1, Case 2: (6.2),(6.3) are algebra. Main term >=(3p/4)p!|λ|(ρ^0)^p|k|_∞𝔡, 𝔡>=(CR_m^d)^{-p}; the terms Z_j, j>=p+2, give (ρ^0)^p|k|_∞R_m^C(X_m^-)^{-1}; the corrections give <=2|k|_∞(X_m^-)^{-(a-pb)+1/100}<=|k|_∞X_m^{-2Dp+1/10}<=(ρ^0)^p|k|_∞X_m^{-1}, since (ρ^0)^p>=X_m^{-Dp} and Dp>=2. So |\tilde g^{(p)}|>=X_N^{-Dp-1/1000}, and Lemma 5 with κ_N=X_N^{-b} gives <=2pX_N^{-b/p+D+1/1000}=2pX_N^{-2+1/1000}: (6.4) holds.
 6.2: (6.5) holds; Σ_NX_N^{-1}<=2X_1^{-1}<=L^{-20} by (2.4). So Leb(T_V)>=1-L^{-1/2} for a.e. V and all large L=2^i. (The law ρ_n^0 is a function of the ring only, so it is fixed before V.)

**4.6 G, section 7: the coefficient of mode n for a law with jumps.** The construction of ω, q^∞, U, the frequencies (iii), the equation (iv) are unchanged; (7.1) becomes
 (4.6.1) |q^∞(θ)_n-ρ_n^{1/2}e^{-iθ_n}|<=X_{[n]}^{-2D+1/2},  |q^∞(θ)_n|<=2X_{[n]}^{-1/2}.
G(7.2) cannot be used if D>=3, and it is false if D>2p+1: the modes just outside the sphere |x|=R'_m of a literal block have neighbours with much larger actions ~X^{-1}, which drive the coordinate <ψ_n,u> with an amplitude ~X^{-(2p+1)/2}>>X^{-D/2}~ρ_n^{1/2} — but with other frequencies. The statement about the coefficient at e^{-iω_nt} survives:
 (4.6.2) c_n:=∫_{T^S}<ψ_n,U(ϑ)>e^{iϑ_n}dϑ satisfies |c_n-ρ_n^{1/2}|<=ρ_n^{1/2}/1000 for all n∈S.
*Proof.* Let m=[n], q^0(θ):=(ρ_l^{1/2}e^{-iθ_l},ρ_l^{1/2}e^{iθ_l})_{l∈S}, and Γ_n the u_n-component of Γ; so <ψ_n,U(θ)>=Γ_n(q^∞(θ)).
 *Step 1.* |Γ_n(q^∞(θ))-Γ_n(q^0(θ))|<=2X_m^{-2D+1/2}. The difference y(t) of the two flow lines Γ^t(q^∞(θ)), Γ^t(q^0(θ)) solves \dot y=A(t)y, A(t)=∫_0^1DX_F(..)ds taken at points with |u_l|,|v_l|<=4X_{[l]}^{-1/2}. By G(4.1) (second derivatives, α=1/2, j>=2) |(A(t)y)_n|<=R_m^C(X_m^-)^{-1}max_{|[l]-m|<B}|y_l|. So A(t) is bounded in the norm sup_lX_{[l]}^{2D-1/2}|y_l|, with bound <=X_1^{-1/2} (neighbouring weights differ at most by the factor X_m^{2D/(20M)+..}<=X_m^{1/50}). By (4.6.1) and Gronwall's lemma this norm of y(t) is <=2 (the solution in this smaller space is the solution in 𝓔, by uniqueness).
 *Step 2.* For w∈C, |w|<=2X_m^{-1/2}, let q^0(θ;w) be q^0(θ) with the component u_n=ρ_n^{1/2}e^{-iθ_n} replaced by u_n=we^{-iθ_n} (v_n is not changed). h(w):=∫_{T^S}[Γ_n(q^0(θ;w))-we^{-iθ_n}]e^{iθ_n}dθ is analytic, and |h(w)|<=X_m^{-1.45} by Prop. 1(i) with α=1/2. h(0)=0: for u_n=0 the function Γ_n is an analytic function of v_n=ρ_n^{1/2}z, |z|<=1, and with z=e^{iθ_n} the integral over θ_n is (2πi)^{-1}∮Γ_n(..,0,ρ_n^{1/2}z,..)dz=0. By Schwarz' lemma |h(ρ_n^{1/2})|<=(ρ_n^{1/2}/(2X_m^{-1/2}))X_m^{-1.45}<=ρ_n^{1/2}X_m^{-0.9}.
 Together |c_n-ρ_n^{1/2}|<=ρ_n^{1/2}X_m^{-0.9}+2X_m^{-2D+1/2}, and ρ_n^{1/2}>=X_m^{-D/2}. ∎
*Injectivity (ii\*).* As in G, U(θ)=U(θ+χ) implies U(ϑ)=U(ϑ+χ) for all ϑ. Then c_n=∫<ψ_n,U(ϑ+χ)>e^{iϑ_n}dϑ=e^{-iχ_n}c_n, c_n≠0, so χ_n=0 for every n.
*(v\*).* By Kronecker-Weyl the Fourier-Bohr coefficient of <φ_n,U(θ+tω)> at e^{-iω_nt} is e^{-iθ_n}∫<φ_n,U(ϑ)>e^{iϑ_n}dϑ, and this integral differs from c_n by <=||φ_n-ψ_n||sup||U||<=e^{-νℓ_{m-1}/3}<=X_m^{-(M+D)/3}<=ρ_n^{1/2}/1000 (M>=2D+3). The decay: |Γ_n(q^∞(θ))|<=3X_m^{-1/2}, so |U(θ)_x|<=Σ_{[n]∈{m,m+1}}6X_{[n]}^{-1/2}<=R_m^CX_m^{-1/2} for [x]=m; ||U(θ)||²<=Σ_mCR_m^d9X_m^{-1}→0. ∎

## 5. THE TWO LAWS OF THEOREM I

**5.1 Slow decay: (1) for every κ>2, literally, and for every natural number a>=2** (a from the statement is written A here, since a is an exponent of 2.1). Put D:=⌈A^κ⌉, take b,a,M,B from (2.1) and a natural number q>=40MBκlog_2A;
 log R_m:=A^{m/q}log L, ℓ_m:=R_m^{1/2}, Λ_m:=(log R_m)^κ=ς^m(log L)^κ, ς:=A^{κ/q}.
 (S1) ς^{40MB}=2^{40MBκ(log_2A)/q}<=2. (S2) R_{m+1}/R_m>=L^{A^{1/q}-1}>=2; log R_{m+2B+1}=A^{(2B+1)/q}log R_m<=2log R_m; m<=C log log R_m. (S3) νR_{m-1}^{1/2}=ν exp((log R_m)/(2A^{1/q}))>=(M+D)(log R_m)^κ. (S4) R_{m+1}^{1/2}<=R_m^{3/4}, R_m-R_{m-1}>=R_m/2. **(S5) (log R_m)²/Λ_m<=(log L)^{2-κ}→0, because κ>2.** All this for L>=L(κ,p,A,μ,d).
 *Literal blocks.* R'_m:=L^{A^m}=R_{qm}, S'^(m):=S^(q(m-1)+1)∪..∪S^(qm), ρ_n^0:=exp(-(log R'_m)^κ) for n∈S'^(m). If n∈S^(i), q(m-1)<i<=qm, then log R_i<=log R'_m<A log R_i, so Λ_i<=(log R'_m)^κ<=DΛ_i: this is (2.2). Theorem G\* gives: supp ψ_n⊂{R_{i-2}<|x|<=R_i}⊂{R'_{m-2}<|x|<=R'_m} (m>=3); ||(H-E_n)ψ_n||<=exp(-ν(R'_{m-1})^{1/2}), ||ψ_n-φ_n||<=exp(-ν(R'_{m-1})^{1/2}/3), as i-1>=q(m-1); |ω_n-E_n|<=exp(-(log R_i)^κ/2)<=exp(-(log R'_{m-1})^κ/2); |U(θ)_x|<=R_i^C exp(-(log R_i)^κ/2)<=C exp(-(log|x|)^κ/3) for [x]=i (|x|>=1), C independent of L; Leb(T_V)>=1-L^{-1/2}. The width in (i) is ℓ'_m=(R'_m)^{1/2} here (Theorem I does not specify it).
 *The actions at the centre x of φ_n.* max|ψ_n|>=cR_i^{-d/2}>>||φ_n-ψ_n||, so x∈supp ψ_n; |x|<=R'_m gives ρ_n^0<=exp(-(log|x|)^κ), and |x|>max(L,R'_{m-2}) gives log R'_m<=A²log|x|, ρ_n^0>=exp(-A^{2κ}(log|x|)^κ).
 So **(1) is true, with a=2 (or any other a>=2) for all κ>2 and p>=1.**

**5.2 Exponential decay: (2) literally, for every natural number A>=2.** Put D:=A, b,a,M,B from (2.1), a natural number q>=40MBlog_2A, ς:=A^{1/q},
 R_m:=ς^mL, ℓ_m:=c_1R_m, c_1:=(1-1/ς)/20, Λ_m:=c_0R_m, **c_0:=μc_1/(20ς(M+D))**.
 (S1) clear (Λ_0=c_0L). (S2) s_0=ς-1, L large. (S3) νℓ_{m-1}=(μ/20)c_1R_m/ς=(M+D)c_0R_m. (S4) 8(c_1ςR_m+1)<=0.4ς(1-1/ς)R_m+8<=(1-1/ς)R_m. (S5) (log R_m)²/(c_0R_m)→0.
 *Literal blocks.* R'_m:=A^mL=R_{qm}, S'^(m) as above, ρ_n^0:=exp(-c_0R'_m) for n∈S'^(m); R_i<=R'_m<AR_i gives (2.2). The result: ||(H-E_n)ψ_n||<=exp(-νc_1R'_{m-1}), |ω_n-E_n|<=exp(-c_0R'_{m-1}/2), |U(θ)_x|<=R_i^Ce^{-c_0R_i/2}<=Ce^{-c_0|x|/3}, C independent of L, and every eigenfunction has an action >0. At the centre x of φ_n, |x|>L: exp(-c_0A²|x|)<=ρ_n^0<=exp(-c_0|x|), as in 5.1.
 So **(2) is true, for every A>=2, for instance A=2.** c_0 depends only on p, μ (and A), not on the constants of (P5); these enter only in the lower bound for L.
 *Why the tails are harmless.* The tails e^{-(μ/9)ℓ_{m-1}} of the eigenfunctions enter only (α) in W, where they must beat X_m^{-M-1} (no. 10 of the list), and (β) in ||φ_n-ψ_n||, against ρ_n^{1/2} (no. 21). They have never to be compared with ρ of a ring far outside, since W_{nl} is bounded by the width of the *outer* of the two rings, ℓ_{max([n],[l])-1}, and the thin rings have ratio ς≈1. So one needs only c_0<<μ(ς-1)/M: the rate c_0 is a small, but fixed, fraction of μ. (A decay of U in x faster than that of the eigenfunctions φ_n near the origin cannot be expected, of course.)

**5.3 G itself:** Λ_m=R_m^β, ℓ_m=R_m^{(1+β)/2}, A arbitrary, D=⌈A^β⌉, ς=A^{β/q}, q>=40MBlog_2A: (S1)-(S5) hold. So Theorem G is true with every natural number A>=2 in the place of 2 (this was left open in G 8.7).
 *Other examples of (S1)-(S5):* Λ=(log R)²·log log R with log R_m as in 5.1 (Λ_m is then not exactly geometric; (S1) is only used through (2.3),(2.5) and "number of recent steps <=C log R_m", so bounds 1+s_1<=Λ_{m+1}/Λ_m<=2^{1/(40MB)} are enough); and Λ=C_*(log R)² with a sufficiently large constant C_*, since in 4.4(a) only C(log R_m)²+2<=Λ_m/8 is needed (C depends on d, D, ς, but not on C_*).
=================== END OF PART 2 of 4 ===================

=================== BLIND-I.md, PART 3 of 4 (section 6) ===================

## 6. TASK (d): THE LIMIT κ>2, AND WHAT IS BEYOND IT

**6.1 Where κ>2 comes from.** Only from (S5), and (S5) is needed only in 4.4(a). Ring m has ~R_m^d angles. If *all* k∈Z^{S^(m)} are admitted, there are at least R_m^{dj/2} (and at most CR_m^{dj}2^j) vectors with |k|_1=j, for 1<=j<=cR_m^{d/2}; a KAM step at the level Λ_N allows X_N^{const} small divisors, so each unit of |k| must pay C log R_m from the strip. The levels Λ_N=ς^{N-m}Λ_m between Λ_m and R_m^{2d} are ~log R_m in number. Total: C(log R_m)², which must be <=Λ_m/8=(log R_m)^κ/8. (A smaller ratio ς does not help: then more steps are needed.) Every other comparison in the list of section 3 needs only log R_m<<Λ_m, that is κ>1. So κ>2 is the price for ignoring that the interaction is local also *inside* a ring. If this is used, the entropy per unit of |k| drops from C log R_m to C log log R_m, and one gets:

**Theorem I⁺.** Statement (1) of Theorem I holds for every κ>1 (same blocks, any natural a>=2, every p>=1).

*Scales:* those of 5.1. (S1)-(S4) hold for κ>1, and (S5) is replaced by
 (6.1) sup_m(log R_m)(log log R_m)/Λ_m→0 for L→∞.
In (2.4) the inequality C'(log R_m)²<=Λ_m is replaced by C'(log R_m)(log log R_m)<=Λ_m; the others remain true (X_1>=L^{21}, since Λ_1/log L→∞). Sections 4.1-4.3, 4.6 do not use (S5) in any other way [in 3.4 of G: νℓ_{m-1}>=C_V log R_m for L>=L_1(V)]. New are (a) centres of the modes, (b) weights of clusters, (c),(d) majorant norms in the place of sup norms, (e) the count.

**(a) Centres.** In 𝒱(L), (G1) is required also for the sets Λ_m^2=𝓡_m∪𝓡_{m+1}; (3.1) is unchanged. For n∈S let x_n be the first maximum point of |ψ_n(·;V^𝒬)|. Then for m=[n], uniformly for V'∈𝒬^c,
 (6.2) |ψ_n(x;V')|<=R_m^Ce^{-ν min(|x-x_n|,ℓ_{m-1})};   (6.3) #{n∈S^(m):|x_n-x|<=t}<=C(t+log R_m)^d for x∈Z^d, t>=0.
*Proof.* Interior modes: G(3.3). Let n∈∂_{m-1}, V∈𝒱∩𝒬. By G, Step 2, ψ_n(V) differs from a multiple of an eigenfunction of H_{Λ_{m-1}^2}(V) by <=R_m^Ce^{-(μ/9)ℓ_{m-1}}; with (G1) this gives (6.2) at V with the rate μ/9 and a point x'_n instead of x_n. For V'∈𝒬^c the weighted contraction of G, Step 1, gives |χ_j(y;V')-χ_j(y;V)|<=η_{m-1}R_m^Ce^{-(μ/8)|y-x_j|}, hence |T(V')_{ij}-T(V)_{ij}|<=η_{m-1}R_m^Ce^{-(μ/9)|x_i-x_j|}. In the eigenbasis of T(V) this perturbation has entries <=η_{m-1}R_m^Ce^{-(μ/10)min(|x'_n-x'_l|,ℓ_{m-1})}. As min(|·|,ℓ_{m-1}) is a metric, the contraction of Step 1 works with the weights e^{(μ/20)min(|x'_n-x'_l|,ℓ_{m-1})}; this is (6.2) with x'_n. At V^𝒬 max|ψ_n|>=cR_m^{-d/2}, so |x_n-x'_n|<=C log R_m. (6.3): at V the ball {|y-x|<=t+C log R_m} carries at least half of ||ψ_n||²=1 for each such n, by (6.2); and Σ_nψ_n(y)²<=1. ∎

**(b) Clusters.** For n≠l, |[n]-[l]|<=1, let d(n,l):=max(1,min(|x_n-x_l|,ℓ_{min([n],[l])-1})). For finite A⊂S let w(A) be the minimal length Σd(edge) of a finite tree with vertices in S, edges {n,l} with |[n]-[l]|<=1, whose vertex set contains A; w(∅)=w({n})=0. (Such trees exist, since S^(m)≠∅ for all m: by the proof of (6.3) the boundary layers of 𝓡_m contain at most CR_m^{d-1}ℓ_m(log R_m)^d<|𝓡_m| centres of modes of 𝓡_m, so there are interior modes.) w depends only on the cell. Clearly
 (6.4) A⊂A' ⇒ w(A)<=w(A');  A∩A'≠∅ ⇒ w(A∪A')<=w(A)+w(A').
 (6.5) *The set 𝒩(n,t) of all l∈S which are joined with n by a walk of length <=t has <=(C(1+t)log R_{[n]})^{C_9} elements.*
*Proof of (6.5).* If no edge of the walk is saturated (d(e)>=distance of the centres), |x_l-x_n|<=t. Otherwise let {j,j'} be the last saturated edge, d=ℓ_{i-1}<=t, i=min([j],[j']); then R_{i-1}<=t², |x_{j'}|<=R_{i+1}<=t^4, |x_l|<=t^4+t. In both cases |x_l|<=R_{[n]}+2(1+t)^4, so [l]<=2 or R_{[l]-2}<|x_l|, and log R_{[l]}<=C(log R_{[n]}+log(1+t)). These are <=C log(log R_{[n]}+log(2+t)) rings, and in each of them l lies in a ball of radius 2(1+t)^4 around x_n or 0; use (6.3). ∎

**(c) Normal form with majorants.** γ_*:=ν/2. For a power series Y=ΣY_{αβ}u^αv^β put [Y](z):=Σ sup_{𝒬^c}|Y_{αβ}|e^{γ_*w(supp(α+β))}z^{α+β}, z∈[0,∞)^S, and [Y]_n(z): the same with w({n}∪supp(α+β)). All estimates of G, section 4, come from adding absolute values of coefficients; they remain true for the majorants:
 1. *Coefficients.* 𝒫_j⁺:={Y∈𝒫_j: |Y_{𝐧𝐦}|<=CR_i^Ce^{-γ_*w(𝐧,𝐦)}}. G_j∈𝒫_j⁺: in Σ_xΠψ_{n_i}(x) let n_0 be the mode with the centre nearest to x; all modes are in the rings [x],[x]+1 and d(n_0,n_i)<=1+2min(|x-x_{n_i}|,ℓ_{[n_i]-1}), so e^{γ_*w}Π|ψ_{n_i}(x)|<=Π(CR^C) by (6.2). This also gives [G_{>M}](z)<=Σ_{j>M}C^jΣ_x(R_{[x]}^CX_{[x]}^{-α})^{2j} for z_l<=4X_{[l]}^{-α}, and the same for its derivatives. Lemma 2 holds for 𝒫_j⁺ by (6.4) (the contracted mode belongs to both monomials). So F_j,Z_j∈𝒫_j⁺, and G(4.1) holds for [Y] in the place of Y.
 2. *W.* w({n,l})<=2ℓ_{max([n],[l])-1} if |[n]-[l]|<=2, so |W_{nl}|e^{γ_*w({n,l})}<=e^{-νℓ_{max([n],[l])-1}}<=X_{max([n],[l])}^{-(M+D)} by (S3).
 3. *Flows.* Let ζ(t) solve \dotζ_n=∂_n[F_{(N)}](ζ), ζ(0)=z, z_n<=2X_{[n]}^{-α}. As in Prop. 1(i) ζ_n(t)<=z_n+X_{[n]}^{-2.9α} for |t|<=1, also for complex t; so ζ_n(t) is the sum of its Taylor series in t, whose coefficients are >=0. If the coefficients of [f]_n are <= those of g, then those of [{f,F_{(N)}}]_n are <= those of Σ_l∂_l[F_{(N)}]∂_lg, by (6.4). By induction over the terms of the Lie series, [(Γ^t_{(N)})_n]_n(z)<=ζ_n(t) for u- and v-components; and [Q∘Γ^t_{(N)}](z)<=[Q](ζ(t)), because w(∪A_i)<=w({n_1,..,n_r})+Σw({n_i}∪A_i).
 4. *Comparison.* y_n(t):=[(Γ^t_{(N')}(q)-Γ^t_{(N)}(Π_Nq))_n]_n satisfies y_n(t)<=y_n(0)+∫_0^tΣ_l∂_l∂_n[F](ζ)y_lds for [n]<=N+B and y_n<=2X_{[n]}^{-1/5} for [n]>N+B; this gives G(4.4) for y_n, and as there
 (6.6) [R_{(N')}-R_{(N)}∘Π_N](z)<=X_{N+1}^{-3.5a} for z_n=X_{[n]}^{-1/5}, 0<=N<N'<=∞.

**(d) The KAM step with majorants.** Put γ_1:=γ_*, γ'_N:=γ_*/(4N²), γ_{N+1}:=γ_N-γ'_N (so γ_N>=γ_*/2),
 (6.7) Δ_N(m):=C_6log log R_m if R_m^{2d}>Λ_N ("recent"), N^{-2} otherwise;  σ_m(m)=Λ_m/4-2, σ_{N+1}(m)=σ_N(m)-Δ_N(m);
 |k|_N:=Σ_nΔ_N([n])|k_n|+γ'_Nw(supp k), 𝒵_N:={0≠k∈Z^{S_N}:|k|_N<=2Λ_N}.
For f=Σ_{l,k}f_{lk}J^le^{ik·φ} (l∈N^{S_N}, k∈Z^{S_N}, f_{lk} analytic in the parameters) let
 ‖f‖_N:=Σ_{l,k}sup|f_{lk}|r_N^{|l|}exp(Σσ_N([n])|k_n|+γ_Nw(supp l∪supp k)), ‖f‖_{N,n}: the same with w({n}∪supp l∪supp k).
‖·‖_N dominates the sup norm on D_N. In (H_N) replace (b) by ‖u^N_n‖_{N,n},‖v^N_n‖_{N,n}<=π_{[n],N}X_{[n]}^{-1/4}/4, ‖u^N_nv^N_n-ρ_n‖_{N,n}<=π_{[n],N}r_{[n]}, and (c) by ‖P_N‖_N<=ε_N. For [n]=N this is clear for (5.2): (ρ_n+J_n)^{1/2} has the majorant |ρ_n|^{1/2}(1+r_N/|ρ_n|).
 *Step 2.* F:=Σ_{|l|<=1,k∈𝒵_N}P_{lk}J^le^{ik·φ}/(ik·ω^N), \hat ω^N_n:=P_{e_n,0}. ‖F‖_N<=2X_N^bε_N, Σ|\hat ω^N_n|<=ε_N/r_N.
 *Step 3.* For s∈[0,1] let ‖·‖^{(s)} be the norm with r_N(1-s/2), σ_N-sΔ_N, γ_N-sγ'_N. {J^le^{ik·φ},J^{l'}e^{ik'·φ}}=iΣ_n(k_nl'_n-l_nk'_n)J^{l+l'-e_n}e^{i(k+k')·φ}; only n in both supports occur, so by (6.4) and Δ_N>=N^{-2}
 ‖{f,F}‖^{(s_2)}<=CN²((s_2-s_1)r_N)^{-1}‖f‖^{(s_1)}‖F‖_N for 1/2<=s_1<s_2<=1.
 With i equal steps, ‖ad_F^if‖^{(1)}/i!<=(CN²‖F‖_N/r_N)^i‖f‖_N<=X_N^{-i(a-b-1/20)}‖f‖_N, so ‖f∘Ψ_N-f‖_{N+1}<=X_N^{-(a-b)+1/10}‖f‖_N, and the same for ‖·‖_{·,n}. No number of modes appears.
 *Step 4.* ‖P^{tail}‖_{N+1}<=sup_{k∉𝒵_N}e^{-|k|_N}ε_N<=X_N^{-2}ε_N; ‖P^{high}‖_{N+1}<=(r_{N+1}/r_N)²ε_N; the brackets give X_N^{-(a-b)+1/5}ε_N. So ‖P^+‖_{N+1}<=ε_{N+1}/2.
 *Step 5.* The Z-terms: Taylor expansion of the polynomial Z at ρ in the quantities J_n ([n]=N+1) and u^{N+1}_lv^{N+1}_l-ρ_l ([l]<=N, rooted norm <=2r_{[l]}), with 1. above; as in G they give <=X_{N+1}^{-3.9a}. The R-terms: composition as in 3. above and (6.6) with z_n=‖u^{N+1}_n‖_{N+1,n}<=X_{[n]}^{-1/5}. So ‖P_{N+1}‖_{N+1}<=ε_{N+1}. Prop. 2 holds.

**(e) The count.** (6.8) *#𝒵_N<=X_N^{1/200}, and |k|_1<=R_N² for k∈𝒵_N.*
*Proof.* |k|_1<=N²|k|_N<=2N²Λ_N<=R_N². Let m_1 be the smallest recent ring at step N. Then Λ_N=ς^{N-m_1}Λ_{m_1}<R_{m_1}^{2d}, and m_1<=C log log R_{m_1}; so N<=C log R_{m_1}<=C log R_{[n]} for every recent mode n. Split k=k°+k' into the parts in old and in recent rings. As in 4.4 there are <=exp(CΛ_N^{1/2}log Λ_N)<=e^{Λ_N/1000} vectors k°. By (6.4) |k'|_N<=|k|_N<=2Λ_N. With y:=1/1000 therefore
 #𝒵_N <= e^{Λ_N/1000}e^{2yΛ_N}Σ_{k'}e^{-y|k'|_N}, the sum over all k' supported in the recent rings <=N.
 *The generating function.* Let k'≠0, j:=|k'|_1. A closed walk around a minimal tree for supp k' has length <=2w(supp k') and visits all points of supp k'. List them in the order of the first visit, each n repeated |k'_n| times: n_1,..,n_j. Then Σ_{h<j}w({n_h,n_{h+1}})<=2w(supp k'), and k' is determined by this list and by <=j signs. So
 Σ_{k'≠0}e^{-y|k'|_N} <= Σ_{j>=1}2^jΣ_{n_1,..,n_j}Π_{h<=j}(log R_{[n_h]})^{-yC_6}Π_{h<j}e^{-yγ'_Nw({n_h,n_{h+1}})/2}.
 For a recent n, (6.5) gives, with c:=yγ'_N/2=yγ_*/(8N²),
 Σ_{n'∈S}e^{-cw({n,n'})} <= Σ_{t=0}^∞e^{-ct}(C(2+t)log R_{[n]})^{C_9} <= (Cc^{-1}log R_{[n]})^{C_9+1} <= (CN²log R_{[n]})^{C_9+1} <= (log R_{[n]})^{4(C_9+1)}.
 Put **C_6:=(4C_9+5)/y=1000(4C_9+5)** (C_9 depends only on d). Summing over n_j, then n_{j-1}, .., n_2, every h<j gives a factor <=2(log R_{[n_h]})^{-1}<=1/2; for n_1 there are <=CR_N^d choices. So Σ_{k'}e^{-y|k'|_N}<=1+Σ_j2·2^{-(j-1)}CR_N^d<=CR_N^d, and #𝒵_N<=e^{3Λ_N/1000}CR_N^d<=X_N^{1/200}. ∎

**(f) End of the proof.** Ring m is recent during <=1+2d(log R_m)/log ς steps, so it loses at most C(log R_m)(log log R_m)+2 of its strip, and σ_N(m)>=Λ_m/8 by (6.1). Section 6 of G uses of 𝒵_N only (6.8) and that 𝒵_N depends on V only through the cell. Section 7: a finitely supported k≠0 belongs to 𝒵_N for large N, since |k|_N=N^{-2}|k|_1+γ'_Nw(supp k)→0. The rest is unchanged. **Theorem I⁺ is proved.** ∎

**6.2 What is still slower.**
**Addendum (the borderline of the method).** *Theorem I⁺ also holds for ρ_n^0:=exp(-Λ(R_m)), n∈S^(m), Λ(R):=C_*(log R)(log log R), if C_* is large (depending on p, d, a, μ and the constants of (Loc),(P5)).* So ρ^0~|x|^{-C_*log log|x|} is possible.
*Proof.* Let D:=2A, log R_m:=A^{m/q}log L, ℓ_m:=R_m^{1/2}, Λ_m:=Λ(R_m), q>=80MBlog_2A. The literal law satisfies (2.2), because log R'_m<A log R_i and log log R'_m<=2log log R_i. (S2)-(S4) are clear. The ratios ς_m:=Λ_{m+1}/Λ_m lie between A^{1/q} and A^{1/q}(1+(log A)/(q log log L))<=2^{1/(40MB)}. (S1) was used only through (2.3), (2.5), X_N^{a(ς_N-1)}→∞, N<=C log Λ_N, and "ring m is recent during <=C log R_m steps"; these bounds of ς_m are enough for all of them. log R_m<<Λ_m holds. The only place where (6.1) was needed is (f): C(log R_m)(log log R_m)+2<=Λ_m/8. Here C is C_6 times the constant in the number of recent steps; it does not depend on C_*, so C_*>=8C+1 is sufficient. ∎
**Polynomial decay** ρ^0=|x|^{-K} is *not* reached, not even for large K. All comparisons R_m^C<=X_m^{1/1000} could be satisfied with a large K, because the constants C do not depend on K. What fails is the strip: Λ_m=K log R_m against C(log R_m)(log log R_m). The factor log log R_m is the logarithm of the number ~(log R_m)^{C} of modes at distance <=C log R_m from a given mode; for polynomial actions these are coupled about as strongly as the size X^{-1/2} of one amplitude. The vectors k with |k|_1=j and such gaps really exist in the number (log R_m)^{cj} for all j between 1 and R_m^{c}, that is at ~log R_m levels N; so every scheme that asks at each level one uniform lower bound for |k·ω| (a union bound over all k of that level) loses this factor. I have no proof and no counterexample for polynomial decay. (Laws with K<=d are excluded for a trivial reason: Σ_nρ_n=∞, so u is not in l².) (The case ρ^0=exp(-C_*(log R)²) is already covered by the simple proof of section 4, see 5.3.)
*Heuristics for polynomial decay (NOT a proof).* The loss comes from using the worst divisor at every level, but the worst divisors are rare. If the ω_n were independent with bounded densities, then for s<1 and any r linearly independent integer vectors k_1,..,k_r EΠ|k_i·ω|^{-s}<=C_s^r (bounded density of (k_i·ω)_i, since an integer minor is >=1). In the perturbation series the momenta of the lines of a tree with j vertices form such a family, if no mode is repeated, and in ring m there are <=R^C(Ct)^{Cj} trees with gaps ~t; so with probability near 1 the product of all divisors of every such tree is <=R^C(Ct)^{Cj}: a loss C log t per unit of |k| *in total*, not per level, and C log t<=νt+(K/4)log R for K large. So I expect that polynomial decay with large K is true. A proof would need a renormalised tree expansion (repeated and dependent divisors) in the place of the KAM iteration.
=================== END OF PART 3 of 4 ===================

=================== BLIND-I.md, PART 4 of 4 (sections 7 and 8) ===================

## 7. TASK (e): HOSTILE REREADING

**7.1 "Polynomial losses R_{m+2}^C against ρ_m."** In G\* two rings interact only at distance <=B (thin rings), and R_{m+2B+1}<=R_m² (2.6). So the losses are R_m^{C} with fixed C, against X_m^{-c}, c>=1/1000: true as soon as log R_m<<Λ_m, that is κ>1. A monomial of the normal form never connects ring m with the literal block m+2 (radius R_m^{a²}); this is the reason for the thin rings. The literal blocks are only unions of thin rings and enter only through (2.2).
**7.2 "The product over all old angles."** There is no product of factors (1+|k_l|)^C, since all k∈𝒵_N have the same bound κ_N=X_N^{-b}. The old angles enter through the number of k (4.4(b), (6.8)) and through the sum of the losses of their strips (4.4(a), 6(f)). Test of extreme cases of 4.4: ring m with R_m^{2d} slightly larger than Λ_N: weight C_6log R_m; slightly smaller: at most CΛ_N^{1/2} modes, each with at most 4N²Λ_N+1 values of k_n, so <=exp(CΛ_N^{1/2}log Λ_N) vectors. The change of the weight from C_6log R_m to N^{-2} happens once for every ring; the weights only have to be summable in N for fixed m.
**7.3 "Tails e^{-μℓ_m} against ρ_{m+2} for exponential decay."** See the end of 5.2. The only tail that has to beat a power of the amplitudes is W: |W_{nl}|<=e^{-2νℓ_{m-1}}, m=max([n],[l]), against X_m^{-M-1}. The order of choice is p,A → D,b,a,M,B → q,ς → c_1 → c_0 → L; no circle, because M, B, q do not depend on c_0 or μ.
**7.4 Which quantities depend on what.** As in G 8.1. New: 𝒵_N and w depend on V only through the cell; so in 6.1, where one V_x moves inside its interval, 𝒵_N is constant. The law ρ_n^0 depends on [n] only. In 6(b) a shortest tree may use modes of rings >N; then 𝒵_N depends on the cell intervals of more sites, which is harmless for the same reason.
**7.5 Modes near the boundary of two literal blocks.** They are ordinary modes. The jump of ρ^0 by the power D enters at exactly four places: r_N<<ρ_n^0 (2a>D); Case 2 (a-pb=2Dp>Dp, b/p-D=2); (v) and the injectivity (4.6); |φ_n-ψ_n| against ρ_n^{1/2} (M+D>=3D+3). The BNF and the KAM steps use only the upper bound ρ_n^0<=X_{[n]}^{-1}.
**7.6 Constants.** For (1): κ,A,p → D → b,a,M,B → q,ς → C_2,..,C_9 → C_6=2000(d+2), in section 6 C_6=1000(4C_9+5) → L. (C_9 and the number of recent steps do not depend on C_6.) None depends on N, on the number of modes or on V. L_1(V) enters in (i\*),(v\*) and by Borel-Cantelli.
**7.7 The limit, completeness.** Unchanged. In 6: (iv) uses sup norms, which are dominated by ‖·‖_N; for N'=∞ (6.6) is the sup-norm statement of G.
**7.8 What I would check first as a second referee.** (α) 4.6, Step 2: h(0)=0 and the use of Prop. 1(i) on the disc |w|<=2X_m^{-1/2}. (β) 6(c)3: the majorant of the flow with the rooted weights. (γ) 6(e): the sum over the lists n_1,..,n_j, and that N<=C log R_{[n]} for every recent mode n. (δ) (S3) with the constant M+D in 5.2.
**7.9 Not claimed.** No optimal c_0 (for A=2, p=1 it is of the order 10^{-12}μ), no realistic L, no polynomial decay, no lower bound for |k·ω|, nothing on stability. (Loc), (P2)-(P5) are not proved here.
**7.10 Numerical checks** (/tmp/blind/check9.py, output check9.out). (1) All inequalities between the exponents used in sections 2-5 hold for p=1..12, D=2..64 with the loss 1/(20M) of (2.3) and room X^{1/100} for powers of R. (2) Example for 4.6: 4 sites, p=1, three modes with amplitudes ≈0.06 and one with ρ_n^{1/2}=5·10^{-6}: on the (first-order) torus max_t|<ψ_n,u(t)>|=6.9·10^{-5}, 14 times ρ_n^{1/2}, but the coefficient at e^{-iω_nt} is 1.03ρ_n^{1/2} (for ρ_n^{1/2}=2·10^{-5}: 4 times, and 0.998ρ_n^{1/2}). So G(7.2) really fails and (4.6.2) is right. (3) /tmp/blind/check10.py (60 digits, everything in logarithms): (2.3) and (S1)-(S4) with the literal formulas of 5.1, 5.2 for m up to 100q and L large in seven examples: law (1) with (p,A,κ)=(1,2,2.1), (1,2,2.5), (2,2,3), (1,3,2.5), law (2) with (p,A)=(1,2), (2,2), (1,3); no failure. These are tests, not parts of the proof.

## 8. LOG (times from `date -u`, 22 Dec 2026)
19:29 statement saved. 19:36 plan. 19:37 sections 2,3 written. 19:38 sections 4,5 written. 19:47 section 6 (Theorem I⁺) written. 19:49 check9.py run; sections 1, 6.2 written. 19:52 sections 7, 8 written. 19:53-20:06 complete rereading against the text of G; corrections: in 4.2 the loss s/(20M) stated correctly; in 4.6 the exact range of D for which G(7.2) fails; 6(b): S^(m)≠∅; 6(e) replaced by a shorter proof (generating function instead of a count with two cases); 6.2: addendum (borderline law) and heuristics added; check10.py run.
=================== END OF PART 4 of 4; BLIND-I.md IS COMPLETE ===================
Verdicts: (1) RECONSTRUCTED (every kappa > 2, every p, every a >= 2; with section 6 even every kappa > 1). (2) RECONSTRUCTED (every p, every A >= 2). No interim state will follow; I will only write again if a comparison of the sent parts with the file shows a difference.
