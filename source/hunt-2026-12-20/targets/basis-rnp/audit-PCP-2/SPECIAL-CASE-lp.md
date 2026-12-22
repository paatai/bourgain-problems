# A short proof of the core of Lemma H in the spaces ℓ_p(E)

22 December 2026, by the auditor of `PCP-PARTIAL-2.md` (AI), after the audit of Lemma H. **Not part of the audited text.**
The idea (Haar functions, two weights) is that of the audited text, so this is not an independent discovery. I derived all formulas and constants again. Ramsey's and Dvoretzky's theorems are not needed here.
Use: a second check of the core of Lemma H, and a simpler proof for the space ℓ_2(X) in sentence S3.

**Statement.** Let E be a real or complex normed space, dim E = D ≥ 2, and 1 ≤ p ≤ ∞. There are M ∈ ℕ and a subspace G of ℓ_p^M(E) such that E ⊕_p G has a basis with constant ≤ 100. One can take dim(E ⊕ G) ≤ 2D^5.

## Proof

**1. Norms on E.** Let (e_j) be an Auerbach basis of E. For x = Σ x_j e_j let |x| = D^{-1/p}(Σ|x_j|^p)^{1/p} (p = ∞: max|x_j|). Then
(1) |x| ≤ ‖x‖ ≤ D|x|.
The coordinate projections R_j x = Σ_{l≤j} x_l e_l satisfy |R_j x| ≤ |x|.

**2. The space V.** Let h be the smallest integer with 2^{h/4} ≥ D. Dyadic intervals I ⊂ [0,1) of length 2^{-i} have level i; let 𝒟 be the set of those with 0 ≤ i < h, so #𝒟 = 2^h − 1 =: m. The intervals J of level h are the atoms. V is the space of the functions v : [0,1) → E that are constant on the atoms. With h_I = 1_{left half of I} − 1_{right half of I},
v = v_0 + Σ_{I∈𝒟} d_I h_I, v_0, d_I ∈ E. Let
|||v||| = ‖v_0‖ + N(v) + H(v), N(v) = ‖(2^{-i/2}‖d_I‖)_I‖_{ℓ_p}, H(v) = ‖(2^{-i/4}|d_I|)_I‖_{ℓ_p} (i = level of I).

**3. V is E ⊕_p G up to the factor 3.** Let Φ(v) ∈ ℓ_p^M(E), M = 1+m+mD, have the entries v_0, then 2^{-i/2}d_I (I ∈ 𝒟), then 2^{-i/4}D^{-1/p}(d_I)_j e_1 (I ∈ 𝒟, j ≤ D). Its norm is the ℓ_p-norm of (‖v_0‖, N(v), H(v)), so |||v|||/3 ≤ ‖Φ(v)‖ ≤ |||v|||. Constant functions go to the first entry, and G := Φ({v_0 = 0}) has first entry 0. So Φ(V) = E ⊕_p G.

**4. Multiplication by 1_{[0,t)}, t ∈ 2^{-h}ℤ.** Let w = 1_{[0,t)}v, and let I_0 ⊃ I_1 ⊃ … be the intervals of 𝒟 with t in the interior (one for each level i < g, some g ≤ h). A direct computation gives
- for I not in this chain: the coefficient of w is d_I or 0;
- for I = I_i: it is θ d_{I_i} + c v_{I_i} + Σ_{i'>i} q_{i'} d_{I_{i'}} with 0 ≤ θ ≤ 1, 0 ≤ c ≤ ½, |q_{i'}| ≤ ½·2^{-(i'-i)}, where v_{I_i} = v_0 + Σ_{i'<i} ± d_{I_{i'}} is the mean of v on I_i;
- w_0 = t v_0 + Σ_i r_i d_{I_i}, 0 ≤ r_i ≤ ½·2^{-i}.

Sum along the diagonals i' − i = ± δ:
- ‖w_0‖ ≤ ‖v_0‖ + ½Σ_i 2^{-i/2} N(v) ≤ ‖v_0‖ + 1.71 N(v);
- N(w) ≤ N(v) + ½Σ_i 2^{-i/2}‖v_0‖ + ½Σ_{δ≥1}2^{-δ/2}N(v) + ½Σ_{δ≥1}2^{-δ}2^{δ/2}N(v) ≤ 3.42 N(v) + 1.71‖v_0‖;
- H(w) ≤ H(v) + ½Σ_i 2^{-i/4}‖v_0‖ + ½Σ_{δ≥1}2^{-δ/4}H(v) + ½Σ_{δ≥1}2^{-3δ/4}H(v) ≤ 4.39 H(v) + 3.15‖v_0‖.

So |||w||| ≤ 5.86‖v_0‖ + 5.13 N(v) + 4.39 H(v).

**5. One atom.** Let J be an atom, x_J the value of v on J, and u = 1_J R_j x_J. For x ∈ E the function 1_J x has mean 2^{-h}x and coefficients ± 2^{-(h-i)}x at the intervals of level i that contain J, and no others. So its first two parts are ≤ (2^{-h} + 2.42·2^{-h/2})‖x‖ ≤ 3.42·2^{-h/2}‖x‖, and H(1_J x) is a multiple of |x|. Now
|x_J| ≤ ‖v_0‖ + Σ_{i<h} 2^{i/4}H(v) ≤ ‖v_0‖ + 5.29·2^{h/4}H(v), and ‖R_j x_J‖ ≤ D|x_J|.
As D ≤ 2^{h/4}, the first two parts of u are ≤ 3.42‖v_0‖ + 18.1 H(v). For the third part, |R_j x_J| ≤ |x_J|, and 1_J x_J is a difference of two functions as in 4. So H(u) ≤ H(1_J v) ≤ 8.78 H(v) + 6.3‖v_0‖. Together |||u||| ≤ 9.72‖v_0‖ + 26.9 H(v).

**6. The basis.** Take the functions 1_J e_j: atoms from left to right, and for each atom j = 1,…,D. A partial sum of v is 1_{[0,t)}v + u with u as in 5. So the basis constant in |||·||| is ≤ max(15.6, 5.13, 31.3) = 31.3, and in Φ(V) it is ≤ 3·31.3 < 100. Finally dim V = 2^h D < 2D^5. ∎

## Remarks

1. *Where the two weights are used.* With N alone, step 5 loses the factor D. With H alone, V does not contain E uniformly. The condition 2^{h/4} ≥ D pays for the change from one norm to the other.
2. *ℓ_p(Y), 1 < p < ∞, and c_0(Y), Y any Banach space.* Every finite-dimensional F ⊂ ℓ_p(Y) is a small perturbation of a subspace of finitely many coordinates, and the shifted copies are asymptotically in every finite-codimensional subspace Z. So F ⊂ Z has a finite-dimensional superspace in Z with a basis with constant ≤ 101. That is the property (*-K) of Girardi and Johnson for ℓ_p(Y), with K = 101.
3. *What does not follow.* I tried to conclude that ℓ_2(X) has a basis if X has a finite-dimensional decomposition. The argument would need that G is complemented in ℓ_2^M(E) with a constant that does not depend on E. This is not clear: on level i the norm is ‖x‖ + 2^{i/4}|x| (after scaling), and for 1 ≪ 2^{i/4} ≪ D neither term dominates the other. **Do not state this.**

## Checks

`check3_special_case.py`, `.out`: the formulas of step 4 hold exactly for h = 1,…,5, all t and all Haar functions, and all bounds for θ, c, q, r are attained. A search for large norms (D = 2, 3, 4; p = 1, 2, ∞; two norms on E each) gives at most 2.6 for step 4 (bound 5.86) and 2.6 for the partial sums (bound 31.3).
