# P181 (Open Problem 4 of Bourgain-Brezis-Mironescu): idea for ALL data g in H^{1/2}. Begun 17:14 UTC, 22 December 2026. UNCHECKED SKETCH.

Goal: sup_eps int_G V_eps(u_eps) < infinity for every g in H^{1/2}(dG;S^1), u_eps minimizer. (Then |u_eps| is bounded in H^1(G) by the inequality on the sheet.)

1. Flux identity: for S_h = {dist = h}, T(h) = int_{S_h} (|grad_tau u|^2/2 - |d_nu u|^2/2 + V) changes with h only by O(energy), so |T(h)| <= C log(1/eps) for all small h.
   So int_{S_h}|d_nu u|^2 and int_{S_h}|grad_tau u|^2 are both <= int_{S_h} e_eps(u) + C log(1/eps).
2. v_0 = HKL projection of the harmonic extension w of g: int e_eps(v_0)/log(2+dist/eps) <= C|g|^2, because int_{|w|<1/2} dist^{-2} <= C int|grad w|^2.
3. Competitor in G_h = {dist<h}: Pi_a(W) v_0 with W = 1-z/h+(z/h)U_h, U = u conj(v_0), averaged over a with density rho. The average costs
   log(h/eps) * int_{S_h} [F(phi)^2/h + h F(phi)^2|grad_tau phi|^2/(4 sin^2(phi/2))] + (terms without log), where phi = arg U and int_0^{2pi}F^2 = pi.
4. Integrate X(h)/log(h/eps) dh/h (X(h) = energy in G_h), Hardy in z: <= (sup 4F'^2 + sup F^2/(4 sin^2(phi/2))) X(h_1) + data. For the tent F = alpha*min(phi,2pi-phi):
   6/pi^2 + 3/8 = 0.983 < 1. This is the crucial number.
5. So Z(s) = int^s X/s' <= q s Z'(s) + data with q<1, hence int X(s)/s^2 ds <= C, i.e. int_G e_eps(u)/log(2+dist/eps) <= C.
6. Interior estimate (Bethuel-Orlandi-Smets) in Whitney balls: int_B V <= C int_{2B} e/log(r/eps). Sum: int_G V <= C.

## Addition 17:25 UTC: removal of the log(2+M) loss for MINIMIZERS (would give ALL g in H^{1/2}). UNCHECKED SKETCH.

BOS 2005 Thm 1.1: int_{B_{1/2}} V <= C0 (E/k) log(2+E/k), k = log(1/eps). Thm 1.5: |grad u|_{L^p(B_{1/2})} <= C_p (E/k + int_{B_1}|grad u|), 1<p<2. Both for all solutions, no energy hypothesis.
Theta(x,rho) = E(B_rho(x))/rho, N(x,rho) = Theta/k. Loss in BOS = log(Theta(eps^{1/8})/Theta(eps^{1/4})) at points x of the vorticity set.
For minimizers:
 (a) Theta(x,rho) <= C k H, H = scaled H^{1/2} norm^2 of u on spheres; (b) H <= C_p (scaled L^p norm of grad u on spheres), p>1 (maximal function).
 Hence at good scales: scaled |grad u|_{L^p(B_{2rho}(x))} >= c N(x,rho).
 (c) With Thm 1.5 (p'>p) and Hoelder: the part of this L^p norm at distance < delta rho from the set B_m = {N(.,rho_1) ~ 2^m} is small. So the energy at distance between delta rho and 4 rho from B_m is >= c N^2 rho in each ball ("repulsion").
 (d) Sum over ~k scales between rho_1 = eps^{1/8} and 1 (bounded overlap): energy near B_m <= C 2^{-m} E. So the loss sum_m (m+1) 2^{-m} is finite:
 int_{B_{1/2}} V <= C E(B_1)/k for minimizers.
Then with Theorem 1: int_G V <= C_G (1+|g|^2_{H^{1/2}}) for ALL g: full positive answer to OP 4.
