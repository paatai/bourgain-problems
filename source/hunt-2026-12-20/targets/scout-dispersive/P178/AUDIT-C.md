# AUDIT-C: hostile audit of P178 (Open Problem 1 of Bourgain-Brezis-Mironescu 2004)

Curated by Paata Ivanisvili

Auditor: worker "p178_audit_C", 22 December 2026, begun 18:05 UTC. STATUS: FINAL, 19:33 UTC. First verdict 18:51 UTC (all VALID), written before AUDIT-A, AUDIT-B, LIT.md and the blind reconstructions were opened. Three complete passes (18:05-18:20, 18:22-18:31, 18:57 from the frozen texts once more): no error, no gap.
Objects (sha256 recomputed, equal to the kickoff):
 P178/audit/CONSTRUCTOR-frozen-1815.md (b159913a...) = [D]; P181/audit/CONSTRUCTOR-frozen-1751.md (930e71ab...) = [B], here Lemmas 6, 7, 8, (7.1), (7.2); P181/audit/ADDENDA-frozen-1800.md (6c8f22be...) = [A], Section A1.

## 1. The claim, and does it answer the question?

BBM 2004, p. 100 (text read in lit/refs/X2/src/bbm2004): "OP 1. Let u^eps be a minimizer of E_eps in H^1_g with g in H^{1/2}(Omega;S^1). Is it true that int_G |u^eps_{x_i} ^ u^eps_{x_j}| <= C for all i, j as eps -> 0?"
There: G in R^3 smooth bounded domain, Omega = dG simply connected (p. 1); E_eps(u) = (1/2) int |grad u|^2 + (1/(4 eps^2)) int (|u|^2-1)^2 (p. 6) - the same functional as in [D].
Main Theorem of [D]: int_G |Ju_eps| <= int_G zeta^{1/2}|grad u_eps|^2 <= C_G (1+||g||^2) for ALL g, ALL eps in (0,1), ALL minimizers; |Ju| = Euclidean norm of the vector of the three 2x2 minors, so it bounds each of them.
Answer: it is exactly the question, answered YES, and more (explicit dependence on g, no smallness of eps, no topological hypothesis on G). No weaker or different question.

## 2. Step-by-step check (every step recomputed; notation of the three files)

### 2.1 Lemma 6 ([B]): E(u;B_r) <= C(1+log(r/eps)) A(x,r) + C eps int_{dB_r} e, r >= 4 eps. OK
- W(y)=W_1(ry/r'), r'=r-eps: int_{B_r'}|grad W|^2 = (r'/r) A <= A; |grad W| <= C/d (|W|<=1, interior gradient bound). f = u|_{dB_r} is smooth (u smooth in the open ball), so W is continuous up to dB_r'.
- w_a = min(1,|W-a|/kap) pi_a(W), a in D_{1/4}, kap = min(1/8,eps/d). Outside the core: |grad w_a|^2 <= C|grad W|^2/|W-a|^2, mean over a: C|grad W|^2 (1+log(1/kap)) if |W|<1/2, C|grad W|^2 otherwise; log(1/kap) <= C+log^+(d/eps).
  Core (measure of a <= pi kap^2, forces |W|<3/8): |grad w_a| <= C|grad W|/kap + |grad kap|/kap, |grad kap|/kap = 1/d for d>8eps, 0 for d<8eps; V <= 1/(4eps^2); kap^2/eps^2 = min(1/(64eps^2),1/d^2). Mean density <= C(1+log(r/eps))|grad W|^2 + C 1_{|W|<1/2} min(eps^-2,d^-2). OK
- Claim int_{|W|<1/2} min(eps^-2,d^-2) <= CA + C eps int V(f). Rays with |f|<3/4: at most 2r^2/eps per unit solid angle, V(f) >= (7/16)^2/(4eps^2). OK. Rays with |f|>=3/4, d<=r'/2: first d_0 with |W|=1/2: 1/4 <= d_0^{1/2}(int|d_rW|^2)^{1/2}, contribution <= r^2/d_0. OK.
  Half ball: contribution <= Cr; if A<=c_0 r and |W(y_0)|<1/2: Steklov int_{dB_r}|f-b|^2 <= rA, |W-b|^2 <= CA/r on B_{r'/2}, so |f|<3/4 on at least half of dB_r, eps int V(f) >= c r^2/eps >= 4cr. If A>c_0 r nothing to prove. OK
- Trace of w_a on dB_r' is P(f), P=min(1,8|.-a|)pi_a Lipschitz, P=id on S^1 (|zeta-a|>=3/4). Shell: radial derivative <= C(1-|f|)/eps, squared <= 4C V(f); modulus of the convex combination: 1-|v| <= C(1-|f|), |v|<=1. OK. The competitor equals u on dB_r. Minimality on B_r(x) is used, nothing else.
### 2.2 Lemma 7 ([B]): A(x,r) <= C_p r (r^{p-2} int_{dB_r}|grad u|^p)^{1/p}, 1<p<2. OK
- Scale invariant. f_s = zonal mean in the cap of radius s: |grad f_s|+|d_s f_s| <= C min(1/s, M|grad f|) (the kernel derivatives have mean 0; Poincare in caps). int_0^{1/2} min(1/s,M)^2 ds <= 2M. Inner part: C min(1,int|grad f|)^2 <= C int|grad f|. Maximal theorem in L^p, p>1. OK
- It is the known inequality |f|_{H^{1/2}}^2 <= C|f|_infty |f|_{W^{1,p}} on a compact surface. p>1 is needed (kink of width delta: left side ~ log(1/delta), W^{1,1} norm ~ 1).
### 2.3 Lemma 8 ([B]): E(u;B_{7/8}) <= C k^2 for every minimizer in B_1, eps <= eps_0, no hypothesis on trace or energy. OK
- F(r) <= C k F'(r)^{1/2} + C eps F'(r) for a.e. r in (7/8,15/16) (Hoelder: (int_{dB_r}|grad u|^p)^{1/p} <= C F'(r)^{1/2}). So F' >= F^2/(4C^2k^2) or F' >= F/(2C eps). The interval has length 1/16, so one alternative holds on measure >= 1/32.
  First: 1/F(7/8) >= c/k^2 (F is absolutely continuous and monotone, so the other radii do no harm). Second: F(7/8) <= exp(-c/(32 eps)) F(15/16), F(15/16) <= C eps^-2 because |grad u| <= C/eps at distance >= eps (only |u|<=1 is used). OK
- This is the interior a priori bound of Hardt-Kinderlehrer-Lin type; the square of the logarithm is the price of pi_1(S^1)=Z. Test: u=e^{i lam x_1}: F ~ lam^2 <= C k lam, so lam <= Ck: right order.
### 2.4 (1.1) of [D] (Lemma 8 at every scale): Theta(x,t) <= C log(t/eps)^2, x in B_{3/4}, C_6 eps <= t <= 1/5. OK
- R=8t/7, B_R(x) in B_{0.979}; u(x+R.) minimizes E_{eps/R} for its trace; E(u;B_{7R/8}(x)) = R E_{eps/R}(u(x+R.);B_{7/8}) <= C R log(R/eps)^2; eps/R <= eps_0 for C_6 >= 1/eps_0. The constant is absolute because Lemma 8 has no hypothesis on trace or energy.
### 2.5 (1.2): int_{B_eps(x)} V >= c_4 eps for x in V_1 cap B_{7/8}. OK (|u| <= 1-s1/2 in B_{c eps}(x)).
### 2.6 Lemma 1 ([D]). OK
(a) t in GOOD: |u|>1-s1>=9/10 on dB_t, pi_1(S^2)=0, u=rho e^{i phi} with smooth single-valued phi. Dirichlet energy of the harmonic extension: sum (l/t)|phi_l|^2 against sum l(l+1)/t^2 |phi_l|^2, ratio t/(l+1) <= t/2 (l>=1). So (1/2) int_{B_t'}|grad v|^2 <= (t/4) int|grad_tau phi|^2
   <= (t/4)(100/81) int |grad_tau u|^2 <= (t/2)(100/81) F'(t) = 0.6173 t F'(t). |v|=1 in B_t', so no potential. Shell: |d_r v|^2 <= (1-rho)^2/eps^2 <= 4V(u), |grad_tau v|^2 <= (t/|y|)^2 (100/81)|grad_tau u|^2, |v| >= rho so V(v)<=V(u); volume element |y|^2; cost <= 3 eps F'(t) <= 0.04 t F'(t) for C_5 >= 75.
   v is Lipschitz, continuous across |y|=t', v=u on dB_t. So F <= E(v;B_t) <= 0.658 t F' < (2/3) t F'. Minimality in B_t(x), compactly inside B_1. OK
(b) (log Theta)' >= 1/(2t) on GOOD (open set, F in C^1), >= 0 elsewhere (monotonicity). Theta(r) <= C i^2 by (1.1) (absolute C: here the "every scale" form is essential), Theta(C_5 eps) >= c_4/C_5. So int_GOOD dt/t <= 4 log i + C and int_BAD dt/t >= i log 2 - 4 log i - C >= (i/2) log 2. The part below 2^{i/4}eps has at most (i/4) log 2. |BAD cap (2^{i/4}eps,r)| >= 2^{i/4} eps (i/4) log 2 >= 2^{i/4}eps for i >= 6. OK
(c) maximal disjoint family B_eps(z_l), z_l in V_1 cap B_r(x): each z in V_1 cap B_r(x) has |z-z_l|<2eps for some l, so BAD lies in M intervals of length 4eps, M >= 2^{i/4}/4. z_l in B_{11/16+1/32} in B_{7/8}: (1.2) holds; B_eps(z_l) in B_{2r}(x). OK
   (Remark: the proof gives more, int_{B_2r(x)} V >= c i^{-4} 2^i eps: in (2^{-m}r,r) with m = 4 log_2 i + C the set BAD still has logarithmic measure >= 1.)
### 2.7 (3.1): zeta^{1/2}(y) <= C i 2^{-i} if D(y) >= 2^i eps. OK
- [BOS, Prop 2.3] in the domain B_1, r=2^i eps: the open ball B_r(y) does not meet V_1, hence not {|u|<=1-s0}; dist(y,dB_1) >= 1/2 > sqrt(eps); Theta(y,r) <= C i^2 <= 2^{a0 i} = (r/eps)^{a0} for i >= i_1. V <= C eps^2 r^-4 i^4, zeta = 2 eps V^{1/2} <= C 2^{-2i} i^2. OK
### 2.8 (4.1)-(4.4). OK
(4.1) family in V_1 cap B_{9/16}, disjoint balls of radius 2^{i+1}eps; y in Y_i: z in V_1 with |y-z|<2^{i+1}eps<=1/32, z in B_{17/32}; by maximality |z-x_l|<2^{i+2}eps, so |y-x_l|<6*2^i eps. E(u;B(x_l,6*2^i eps)) <= C 2^i eps i^2 by (1.1) (radius <= 6/64 < 1/5, centre in B_{9/16}).
   Lemma 1 with r=2^i eps <= 1/64: disjoint balls B(x_l,2^{i+1}eps) in B_{19/32} in B_{5/8}, so L c_5 2^{i/4} eps <= int_{B_5/8} V. Result C i^3 2^{-i/4} int V. OK
(4.2) at most C eps^-1 int V balls of radius C eps; density <= C eps^-2. OK.  (4.3) 2^{-I} < 128 eps, I <= Ck: zeta^{1/2} <= C k eps <= C/k. OK.  Y_low, Y_i (i_2<=i<=I), Y_far cover B_{1/2}. sum i^3 2^{-i/4} < infinity. OK
### 2.9 Theorem D from (4.4) and Theorem C. OK
- balls B_{3/16}(x), x in B_{5/8}, B_{3/8}(x) in B_1, log(3/(8eps)) >= ck. For eps in (eps_0,1/2]: zeta^{1/2}|grad u|^2 <= 2e and log(1/eps) <= C. OK
### 2.10 Proposition 9 and Theorem C by [A], A1. OK
(a) A_j(x)=0 for |x|>=11/16; for |x|<11/16, r in (t,2t), t<=1/16: B_r(x) in B_{13/16}, r >= 4eps. Lemma 6+7, mean over r (Jensen for z^{1/p}): E(B_t) <= C k t (t^{p-3} int_{B_2t}|grad u|^p)^{1/p} + C(eps/t)E(B_2t), the last energy <= Ck^2 by Lemma 8. Divided by k t^2: A_j <= C (Max f)^{1/p} + C eps k t^-3,
    eps k (2 eps^{1/8})^-3 = k eps^{5/8}/8. Maximal theorem on L^{4/3} (p=3/2): int A*^2 <= C int_{B_7/8}|grad u|^2 + C eps <= CE (E >= eps^{1/2}k). OK
(b) (b1): intersection of two balls of radius t with centres at distance < t contains a ball of radius t/2: int A_j^2 >= c q_j/t_j. (b2): |B_{t_i}(y) cap B_{t_j}(y')| <= C t_j^3 1_{|y-y'|<t_i+t_j}, t_i+t_j <= t_{i-1}: int A_iA_j <= C t_i^-2 t_j q_{i-1}; sum over j>=i: C q_{i-1}/t_i <= C int A_{i-1}^2 (this is why j starts at -1).
    int(sum_{j>=0}A_j)^2 <= CQ, Q <= int A*^2 + (int A*^2)^{1/2}(CQ)^{1/2}, Q finite. OK (Wolff / Muckenhoupt-Wheeden).
(c) B_{t_j}(y) in B_{5/8} for y in B_{9/16}, t_j<=1/32; N(y,t_j) >= N(y,2rho_b). sum_j int_{B_9/16} N(y,t_j)dmu <= sum_j q_j/t_j <= CQ. J+1 >= k/8 for k >= 110. OK
Theorem C: (7.1): dist(x,V_0) >= rho_a/2 on B_{1/2} minus S: [BOS, Prop 2.3] with r=rho_a/2, Theta <= Ck^2 <= (r/eps)^{a0}; V <= C eps (1+Ck^2)^2 <= eps^{1/2} <= E/k. E < eps^{1/2}k: [BOS, Thm 1.1] has log(2+E/k) <= log 3. (7.2): clearing-out at r=rho_a: Theta >= (3/4)eta_0 k. OK
    x in S: some r in (rho_a,rho_b) with r Theta' <= (8/k) log(N(x,rho_b)/N(x,rho_a)) Theta <= (8/(k eta_1)) N(x,rho_b) Theta (log z <= z); int_{B_r(x)}V <= (r^2/2)Theta' = (r/2)(r Theta') <= (4/(k eta_1)) N(x,rho_b) E(u;B_r(x)); N(x,rho_b) <= 2N(y,2rho_b) for |x-y|<rho_b. Besicovitch, B_r(x) in B_{9/16}. OK
### 2.11 (6.1). OK given Theorem B
- Cover {d>=4eps}: Vitali family B(x_i,d(x_i)/20) gives |x-x_i| <= 0.106 d(x_i) < r_i/2 = d(x_i)/4; B(x_i,r_i), r_i=d(x_i)/2>=2eps, has overlap <= C (d is comparable on it). Theorem D needs eps <= r_i/2: OK. log(2+3r_i/eps) <= C log(r_i/eps) because r_i/eps >= 2. On {d<4eps}: zeta^{1/2}|grad u|^2 <= 2e <= 2 log 6 e/log(2+d/eps). OK
### 2.12 (6.2). OK
- u=rho e^{i phi}: u_i ^ u_j = rho(rho_i phi_j - rho_j phi_i), |Ju| = rho|grad rho x grad phi| <= ab. |grad zeta|^2=4rho^2a^2. (1/2)zeta^{1/2}(a^2+b^2)+(1/2)zeta^{-1/2}(1-zeta)a^2 = (1/2)zeta^{1/2}b^2+(1/2)zeta^{-1/2}a^2 >= ab. At zeros of u: grad u=0 a.e. there. On {zeta=0}: grad|u|=0 a.e. OK
### 2.13 (6.3). OK
- zeta in H^1_0(G): |u|^2 in H^1 (u in H^1 cap L^infty), trace |g|^2=1. Test functions uh, h in H^1_0 cap L^infty, are in H^1_0(G;R^2) and -Lap u = eps^-2 zeta u has right side in L^infty, so testing is legitimate with g only in H^{1/2}; no boundary term.
  int|grad u|^2h - (1/2)int grad zeta.grad h = eps^-2 int|u|^2 zeta h. With h=(zeta+tau)^{1/2}-tau^{1/2}: (1/2)int(zeta+tau)^{-1/2}|grad zeta|^2 = 2int|grad u|^2h - 2eps^-2int|u|^2zeta h <= 2int zeta^{1/2}|grad u|^2; tau->0 monotone. OK
- Sum: int|Ju| <= (1/2+4/8) int zeta^{1/2}|grad u|^2. OK

## 3. Quoted theorems (compared with the text of the sources)

| quoted | exact statement in the source | used where, hypotheses |
|---|---|---|
| [BOS] Thm 1.1 (p. 320) | u solution on B_1: int_{B_1/2}V <= C_0 (E/|log eps|) log(2+E/|log eps|) | only for E<eps^{1/2}k in (7.1). OK |
| [BOS] Thm 2.1, Prop 2.3 (p. 323-324) | B(x,r) in Omega minus {|u|<=1-s0}, r>=eps, r^{-1}E(u;B(x,r)) <= (eps/r)^{-a0}, dist(x,dOmega)>sqrt(eps): sup_{B(x,r/2)}V <= C eps^2 r^-4 (1+Theta)^2 | (7.1), (3.1). Omega=B_1. OK. The proof (their Appendix, Thm A.2, via Chen-Struwe) was read; it is for eps small, which here is r/eps large. OK |
| [BOS] Prop 2.5, (2.8) (p. 325) | Theta' = (1/r)int_{dB_r}|d_n u|^2 + r^-2 int_{B_r}(1-|u|^2)^2/(2eps^2) (N=3) | recomputed from div T=0: r int_{dB_r}(e-|d_n u|^2) = int_{B_r}(e+2V). OK; 2V is the integrand, factor as in [A]. |
| [BOS] Thm 2.7 (p. 326) | r>=eps, {|u|<=1-s0} meets B(x,r/2) => Theta(x,r) >= eta_0|log(r/eps)| | (7.2), r=rho_a=eps^{1/4}. OK |
| maximal theorem L^{4/3}(R^3), Besicovitch, Steklov, Hoelder | standard | OK |
| Theorem B of [B] | int_G e/log(2+d/eps) <= C_G(1+||g||^2), eps in (0,1), all minimizers | (6.1), used exactly in this form. OK |

## 4. Second hostile pass (18:22 - 18:31 UTC): constants, order of choice, places named in the kickoff

- Lemma 8 at every scale: its proof uses only |u|<=1, the interior gradient bound, minimality in balls, eps<=eps_0. No bound of the trace, no bound of the energy. The restriction eps<=eps_0 becomes t>=C_6 eps. Nothing else enters. OK
- "The set where one of two alternatives holds": both alternatives are used on measurable sets of measure >= 1/32 of an interval of length 1/16; F is locally absolutely continuous and nondecreasing, so int F'/F, int F'/F^2 over a subset are bounded by the increments. OK
- Order of the constants: s0, a0, eta_0 ([BOS]) -> s1 -> c_4 -> eps_0 of Lemma 8 -> C_6 -> C_5 (>=75) -> i_0 (dep. on C_5, C_6, c_4, C of (1.1)), i_1 (dep. on a0, C_6) -> i_2 -> final eps_0 (2^{i_2}eps<=1/64, k>=110, [BOS] smallness). No circle. OK
- Open/closed balls, sup over B_{r/2} against the value at y, "infinity if V_1 is empty": no problem.
- In (4.1) int_{B_5/8}V is used once for EACH i with the factor i^3 2^{-i/4}; the family {x_l} changes with i. No hidden multiple counting: for fixed i the balls are disjoint. OK
- Theorem B: read for its statement as asked; in addition I recomputed Part I of [B] completely, twice (stress tensor, Lemma 2.1, (2.2)-(2.5), density rho and I_1, I_2, Lemma 3.2, competitor and layer, (3.2), Hardy with gaps [I<=4P+2a_0], 4 al^2 + al^2 pi^2/4 = 6/pi^2+3/8 = 0.98293, (5.1), X(s_*)<=CK, conclusion). No error found. AUDIT-A and AUDIT-B were not read before this verdict.
- Remarks without influence: (i) all smallness conditions on eps could be collected in one place in the paper; (ii) |u|<=1 is a hypothesis of Theorem D (automatic if the trace has modulus <=1); (iii) (4.3) for V_1 empty is covered.

## 5. Attempts to break the statements by examples

1. One line through the centre: int_{B_{R/2}}zeta^{1/2}|grad u|^2 = 6.73 R, E(B_R) = 2 pi R log(R/eps)+O(R): quotient in Theorem D -> 1.07, in Theorem C -> 1/4. Right order, both sharp up to the constant.
2. N parallel lines in a tube of radius L_c with spacing l (N = (L_c/l)^2): outside of the tube the field is N/s, the integrand eps N^3/s^3, total eps N^3/L_c per length; the energy/k is >= c(N + N^2 log(R/L_c)/k). With N <= Ck (forced by (L8)) no violation; tight bundles have large energy. Lines at distances 2^i eps: the mutual
   influence at distance 2^i eps is what (1.1), (3.1) count: i^3 2^{-i/4} is summable.
3. Small rings of radius a = C eps: energy C a, int zeta^{1/2}|grad u|^2 = C a, so MANY such rings would violate Theorem D by the factor k. They are not possible for minimizers: a ring of radius a in an outer field lam is in equilibrium only if a = c log(a/eps)/lam; at distance s from the vorticity set lam <= C log(s/eps)/s by (1.1),
   so a >= c s log(a/eps)/log(s/eps). This is the mechanism of Lemma 1, and it confirms that a loss 2^{-ci} instead of 2^{-i} is harmless.
4. Plane waves e^{i lam x_1}: eps lam^3 against lam^2/k needs lam <= 1/(eps k); (L8) gives lam <= Ck. Numerics (n=0, lam=6): eps=0.04 rings appear, eps=0.02 they do not; threshold lam = c log(1/(lam eps)): the order k^2 in Lemma 8 is sharp.
5. The wall u = tanh(x_1/(sqrt2 eps)) (a solution): violates Theorem D by the factor k, but also (L8); not a minimizer. So the theorem is false for general solutions with |u|<=1 without an energy hypothesis; the text says so.
6. Near dG: dipoles of size l_j on dG: int|Ju| = pi sum_{l_j>eps} l_j <= C||g||^2. Kink of 2 pi of width delta along a curve of dG: energy per length 2 pi log(1/delta) without, pi log(delta/eps) with a line at distance about delta; for eps^{1/3}<=delta the weighted energy is 2 pi log(k/(k-log(1/delta))) <= 2 pi log(3/2) per length,
   for smaller delta there is a line and int|Ju| = pi per length; ||g||^2 is about 1 per length in both cases. Theorem B and the Main Theorem hold with room, and Theorem B would fail here without minimality (phase kept for delta -> eps).
7. Dense grids of singular points of dG at spacing l >= eps: L(g) = c/l = c||g||^2: the bound C(1+||g||^2) is attained in order. l < eps: everything <= C||g||^2 trivially.
8. G not simply connected or dG not connected (solid torus with g of degree 1 on the meridians: one closed line, int|Ju| = pi length): covered; no step uses topology of G. Lifting is used only on spheres and balls inside G.
9. General maps with E <= M log(1/eps) (Bethuel-Orlandi-Smets 2003: no uniform L^1 bound of Ju): no conflict, minimality is used in Lemma 6, Lemma 1 (a), Theorem B.

## 6. Numerics and computations rerun (P178/audit/C/; 1 core)

What is tested: QD = log(R/eps) int_{B_{R/2}}zeta^{1/2}|grad u|^2 / E(B_R) (Theorem D), QC = the same with V (Theorem C), Q8 = E(B_{7R/8})/(R log(R/eps)^2) (Lemma 8 at scale R), L1 = int_{B_2r(x)}V/((r/eps)^{1/4}eps) for |u(x)|<=0.9 (Lemma 1), S = sup zeta^{1/2}(D/eps)/log(D/eps) ((3.1)),
F/tF' on spheres that do not meet {|u|<=0.9} (Lemma 1 (a)); globally TB = int e/log(2+d/eps), Z = int zeta^{1/2}|grad u|^2, J = int|Ju|, each divided by 1+||g||^2, and J/Z (claimed <= 1). Suprema over all runs, all centres (random centres, centres in the vorticity set, on the axis), all radii R = 4eps, 8eps, ... :

| run | configurations | max QD | max QC | max Q8 | min L1 | max S | max F/tF' | max TB | max Z | max J | max J/Z |
|---|---|---|---|---|---|---|---|---|---|---|---|
| num2d_balls (72 runs) | minimizers in the square times R (true 3D minimizers), 3D balls; eps=.04,.02,.01; degree 1-32, compensated lines, dipoles, plane waves lam=3-48, g=0, tanh, random | 1.002 | .243 | 3.87 | .33 | - | - | - | - | - | - |
| numaxi (67) | axially symmetric u(r,z)e^{in theta}, n=0 (vortex rings), n=1 (axis line and rings); eps=.04,.02,.01; up to 16 rings | 1.000 | .243 | 4.35 | .51 | .75 | .361 | .954 | 1.025 | .507 | .512 |
| numaxi2 (39) | the same, data dangerous for Theorem B: 1-16 kinks of 2 pi of width eps, eps^{2/3}, .3; dipoles at distance 2eps, 8eps, .5; exp(4i cos(z/l)), l = eps ... 16eps | .211 | .067 | 3.05 | .69 | .35 | .360 | .889 | .933 | .509 | .608 |
| num3d_a (10) | no symmetry, cube, eps=.08 (79^3): 2, 6, 16 random lines of alternating sign, twisted bundles of 2, 4 equal lines, oblique plane waves, rough random phases | .486 | .161 | 3.89 | .52 | .60 | .322 | .778 | .873 | .432 | .522 |
| num3d_b (6) | the same, eps=.04 (159^3): 2, 6, 16 lines, bundles of 2, 4, plane wave lam=12; single solves cut at 100 s, the run at 1200 s | .750 | .217 | 4.16 | .44 | .79 | .337 | .876 | .912 | .400 | .501 |

(TB, Z, J without the data g=0, tanh, for which |g|=1 fails.) Conclusion, interior: for each ratio R/eps the largest QD and QC belong to ONE straight line (QD = .40, .68, .86, .95, 1.00 for R/eps = 4, 8, 16, 32, 64, for all three eps; limits 1.07 and 1/4). For the other data the suprema increase when eps decreases, because balls with larger R/eps become available that contain
one line only, and they stay below these values (up to .01). Rings in equilibrium are never small; plane waves with lam above about 3 log(1/(lam eps)) create rings; F/tF' is about 1/3, far below 2/3; J <= 0.61 Z.
Up to the boundary: at fixed lam, TB for plane waves first increases when eps decreases (n=1, lam=24: .79, .89, .95; lam=48: .67, .79, .90) and then decreases (lam=3: .61, .53; lam=6: .90, .73). It depends mainly on q=lam*eps. The limit lam -> infinity with q fixed is a problem in a half-plane, period 2 pi, trace exp(iz), eps replaced by q (halfplane.py, .txt):
  q = 1.92, .96, .48, .24, .12, .06, .03, .015 give TB/||g||^2 = .83, .89, .97, 1.02, 1.01, .94, .87, .79. Z/||g||^2 increases to 1.0715 at q=.03 (one vortex per period would give 6.734/(2 pi) = 1.0718), J/||g||^2 = .500 (expected 1/2), V/||g||^2 = .248 (expected 1/4). One zero per period, at the distance 1.1/lam (q=1.92) to about .55/lam (q<=.24) from the boundary. The run q=.015 is not completely converged (Z 1.078, J .509; energy increment per 2 pi .3514 instead of (log 2)/2 = .3466).
  So in the computed range TB has its maximum, about 1.03, near q=.2 and decreases for smaller q (expected limit 1/2). This agrees with Theorem B, but it is a test at eight values of q in the limit lam -> infinity, not a bound for all lam and eps.
The symmetric minimizers are minimal in the symmetric class only, the 3D ones may be local minimizers: a violation would not have been a proof of an error; there is none.
own_checks.py: radial vortex by an own solver: int zeta^{1/2}|grad u|^2 = 6.7220 up to r=500 (limit 6.734), int|Ju| = 3.14158, int V = 1.57079, identity of (6.3) up to 1e-6; competitor of Lemma 1 (a) on 1500 random traces: max E(v;B_t)/(tF') = 0.623 < 2/3.
rerun_author_checks.txt: P178/code/checks.py and P181/code/checks.py run from copies: all numbers of the .out files reproduced.

## 7. Literature (own short search: 12 arXiv queries, 5 web searches; the full search is in P181/LIT.md, not read by me before the verdict)

- No paper found that states or implies an L^1 bound of Ju_eps for minimizers with H^{1/2} data, nor Theorem D, nor Lemma 1.
- Bethuel-Orlandi-Smets, C. R. Acad. Sci. Paris 337 (2003) 381-385: TITLE "On an open problem for Jacobians raised by Bourgain, Brezis and Mironescu". It answers OP 3 (dual of W^{1,3}), for general maps with E <= M_0 log(1/eps), |u|<=M_1. It says twice that Ju_eps is in general NOT bounded in L^1 and constructs v_eps close to u_eps with |Jv_eps|_{L^1}<=CM_0 (Thm 2.1;
  full proof in Commun. Contemp. Math. 6 (2004) 803-832). Search engines report "the open problem was solved" from the title. The paper must say explicitly that OP 1 is a different question. BBM themselves (added in proof) credit them with OP 3 and the first part of OP 2 only.
- Lin-Riviere, CPAM 54 (2001) 206-228 (eta-compactness for critical points, bounded mass of approximate vortices), Jerrard-Soner, Alberti-Baldo-Orlandi, Sandier-Serfaty, Montero-Sternberg-Ziemer: weak norms or approximate vorticity, not Ju_eps in L^1. [BOS] 2005, p. 323 ("it is tempting to believe") confirms that the endpoint without the logarithm was not known.
- Roman (arXiv:1712.07604), Roman-Sandier-Serfaty (arXiv:2110.06858): vorticity estimates at the eps-level with polyhedral approximation, weak norms. Pigati-Stern: U(1)-Higgs model. Canevari-Fu-Wang: finite fundamental group. None overlaps.
- What is close in spirit: Lemma 6 is the averaged projection of Hardt-Kinderlehrer-Lin with a logarithm; A1 is Wolff/Muckenhoupt-Wheeden; Lemma 1 is a decay argument of the type "small vorticity implies decay". These are tools, not the result.

Additions after the verdict (P181/LIT.md read completely at 19:05 UTC; same conclusions as my own search):
- Dimension two, credits (from LIT.md): Comte-Mironescu, C. R. 320 (1995) 289-293 and Calc. Var. 4 (1996) 323-340 (int|det grad u_eps| bounded for smooth g); Mironescu, C. R. 319 (1994) 941-943 (int(1-|u|)^al|grad u|^2, Open Problem 7 of Bethuel-Brezis-Helein). So Theorem D has a known analogue in dimension two for smooth data; the three-dimensional statement is new as far as both searches go.
- Dimension two, H^{1/2} data (text read by me, arXiv:2008.13512v2): Monteil-Rodiac-Van Schaftingen 2021, Theorem 7.3: (iii) int|grad|u_eps||^2 and int V bounded for fixed g; (vi) minimal energy = E^sg(g) log(1/eps) + W_min + o(1). (iii) follows from their Proposition 6.2, a lower bound for EVERY map with trace g whose remainder controls both integrals, constant depending only on the domain and the potential;
  for S^1 they attribute it to E. Sandier, J. Funct. Anal. 152 (1998) 379-403, Theorem 2 (not in LIT.md; not seen by me). No L^1 bound of the Jacobian there.
- Lemma 1 (Lemma 6.2 of the paper) is less new than I wrote at first: a bound of the same kind, int_{B_r(x)}V >= c i^{-9/2} 2^i eps, follows from Bethuel-Brezis-Orlandi, J. Funct. Anal. 186 (2001), Theorem 3, together with Lemma 8 (found by the writer, recomputed by me). New are: Lemma 8 at every scale in this use, the summation over the scales, Theorem D, the Main Theorem.
- Misprints in [BOS] 2005 are listed by Pigati-Stern 2023, footnotes 2 and 3. They do not touch our use: the printed hypothesis dist(x,dOmega) > sqrt(eps) of Prop 2.3 is the stronger one, and here dist >= 1/4.

## 8. Verdict

| statement | verdict |
|---|---|
| Lemma 6, Lemma 7, Lemma 8 ([B]) | VALID (Lemma 8 at every scale, without hypothesis on trace or energy: confirmed) |
| Proposition 9 and Theorem C by A1 ([A]) | VALID |
| (1.1), (1.2), Lemma 1, (3.1), (4.1)-(4.4), Theorem D ([D]) | VALID |
| (6.1)-(6.3), Main Theorem of P178 (OP 1: yes, for all g, all eps, all minimizers) | VALID, given Theorem B |
| Theorem B ([B], Part I; not my object) | read and recomputed twice, no error found; a second proof (BLIND-B-1.md) recomputed, no gap; the formal verdict is that of AUDIT-A, AUDIT-B |

Errors: none. Gaps: none. Minor remarks (no fix needed for validity): collect the smallness conditions on eps and the order of the constants in one line; cite Commun. Contemp. Math. 2004 next to the C. R. note; say in the introduction that the C. R. note solves OP 3, not OP 1; say that Theorem D fails for general solutions (tanh wall).
Most delicate places, in this order: (1) (4e) of Theorem B: 0.98293 < 1 (small margin, but exact: 6/pi^2+3/8); (2) Lemma 1 (b): needs Theta(x,2^i eps) <= C i^2 with an ABSOLUTE C, i.e. Lemma 8 without energy hypothesis; (3) [BOS, Prop 2.3] is used at all scales 2^i eps, i>=i_1, as published.
Confidence: 97 % for the step from [B], [A] to OP 1 and 94 % in total at the first verdict; 99 % and 98 % after the paper, BLIND-D-1.md and BLIND-B-1.md were read (subjective numbers).
Novelty: new as far as my search goes (Theorem D, Main Theorem; Lemma 1 with the restriction at the end of Section 7). Moderate risk only of folklore for special data (finitely many singularities, smooth away from them).
Label: "verified (passed hostile audit and blind reconstruction)"; not refereed, not checked by a human. Reasons:
- AUDIT-A and AUDIT-B give the same verdicts for Theorems B and C (I opened only their verdict sections, after my first verdict). Theorem D and the Main Theorem were not their objects.
- P178/BLIND-D-1.md (read completely about 19:26 and again 19:31 UTC, every step recomputed): correct and complete, no gap. It proves Lemma 8, Theorem D and, given Theorem B, the Main Theorem, partly in another way: Lemma 8 without Lemma 7 (random projection of the harmonic extension and Cauchy-Schwarz, E(r) <= C(log(1/eps)E'(r)^{1/2}+1));
  Lemma 1 in the form int_{B_r(y)}V >= c r log(r/eps)^{-8}, by integrating V over the spheres that meet {|u|<=1-s_0}; the Jacobian by a weighted Caccioppoli inequality for zeta (weight 1/lambda, zeta <= C lambda^2) instead of (6.2), (6.3). Its Appendix A is a second proof of Theorem C by a different method
  (competitor controlled by the L^1 norm of the tangential gradient; the energy near points with Theta(x,eps^{1/2}) >= A log(1/eps)/2 is <= C 2^{-cA}E).
- P181/BLIND-B-1.md (read completely 19:28-19:32 UTC, every step recomputed): a correct and complete second proof of Theorem B, no gap. One random centre for the whole competitor (heat flow of the slice, homotopy to w(.,s), then w(y,2t)), no equipartition; the decisive constant is 8/(3 pi) = .849 (.941 with all factors, recomputed), the other terms can be made small.
  So the most delicate place (1) above is confirmed with a much larger margin than .983.
Hence every link of the chain Theorem B -> Theorem D -> OP 1 has two proofs. Common inputs: the monotonicity formula, clearing-out, the decay estimate and the gradient bound of [BOS], and the standard bound of the minimal energy. Not read by me: BLIND-B-2, BLIND-C-1, BLIND-C-2. All these texts are by AI agents (this audit and the blind texts by the same model), so common errors are not excluded.

Public sentence that I accept:
"Open Problem 1 of Bourgain, Brezis and Mironescu (Publ. Math. IHES 99 (2004), p. 100) has a positive answer: for every bounded domain G in R^3 with smooth boundary there is a constant C_G such that int_G |Ju_eps| <= C_G (1+||g||^2_{H^{1/2}}) for every g in H^{1/2}(dG;S^1), every 0<eps<1 and every minimizer u_eps of the Ginzburg-Landau energy with trace g. The proof passed internal audits; it has not been refereed. As far as we know the result is new."
Sentences that must not be used: "the Jacobians of all solutions (critical points) are bounded in L^1"; "for all maps with energy <= M log(1/eps)" (false); anything for N>=4 or for other target manifolds; "int|Ju_eps| converges to pi L_G(g)" (not proved); "Bethuel, Orlandi and Smets left this problem open / conjectured it" or "solved it" (they treat OP 3);
"all four open problems of the paper are solved" as long as P181 and P179 do not have the same status; "the optimal constant".

## 9. Paper, Sections 6 and 8.1

Object: common paper on OP 4 and OP 1, frozen state versions/v1857.tex (sha256 064c09a2..., recomputed) and .pdf (62e2a4c7...). Read line by line as a hostile referee, 18:58-19:16 UTC, with the texts of [BBM] (pp. 1-9, 47-49) and of [D] beside it. Numbers as in the PDF.
Own numerical checks of every new formula: P178/audit/C/paper_checks.py, .txt.

| place | verdict |
|---|---|
| Lemma 6.1 (a), (6.1) (the tau version of (6.2) of [D]) | VALID |
| Lemma 6.1 (b), (6.2), (6.3) | VALID |
| Lemma 6.1 (c), (6.4), (6.5) | VALID, all signs and constants |
| use of (6.4) in the proof of Theorem D, p. 26 | VALID |
| the covering (7.1), p. 26 | VALID |
| Section 8.1, (8.1), (8.2), the data g_N, p. 27 | VALID WITH MINOR FIXES (one half sentence is missing before (8.1); one reference) |
| the rest of Section 6 against [D] | VALID, no mathematical deviation |

### 9.1 Lemma 6.1 (pp. 22-23)
- (a) a=|grad rho|, b=rho|grad phi|: right side of (6.1) = (1/2)(zeta+tau)^{1/2}b^2 + (1/2)[(zeta+tau)+(1-zeta)](zeta+tau)^{-1/2}a^2 = (1/2)(zeta+tau)^{1/2}b^2 + (1/2)(1+tau)(zeta+tau)^{-1/2}a^2 >= (1+tau)^{1/2}ab >= |Ju|. On {u=0}: grad u=0 a.e. OK.
  tau -> 0 gives (6.2) of [D]; the case zeta=0 needs no separate treatment. Random test (2*10^6 values, half of them in the equality case of AM-GM): minimum of (right side - (1+tau)^{1/2}ab)/(ab) = -5e-15. OK
- Test function chi h u: h is a Lipschitz function of zeta in H^1 cap L^infty with h=0 for zeta=0, so chi h u in H^1_0(A) (compact support in (c), zeta in H^1_0 in (b)). grad u : grad(chi h u) = chi h|grad u|^2 - (1/2) grad zeta.grad(chi h). OK
- (6.5): (1/2)int grad zeta.grad(chi h) = (1/4)int chi(zeta+tau)^{-1/2}|grad zeta|^2 + (1/2)int grad H.grad chi, and the last term is -(1/2)int H Lap chi. So the sign +(1/2)int H Lap chi on the right side of (6.5) is correct.
- (6.2) = (6.5) with chi=1, tau -> 0 (monotone; int zeta^{1/2}|grad u|^2 is finite). It is an identity; [D] (6.3) stated the inequality only. (6.3) follows: 1/2+1/2=1. OK
- (6.4): 0 <= H <= int_0^zeta s/(2 tau^{1/2}) ds = zeta^2/(4 tau^{1/2}) = eps^2 V/tau^{1/2}. chi times (6.1) and (6.5): (1/8) = (1/2)(1/4), so the cut-off term is (1/2)(1/2)int H|Lap chi| <= (eps^2/(4 tau^{1/2})) sup|Lap chi| int_{supp chi}V. The term with |u|^2 has the good sign.
  (zeta+tau)^{1/2} <= zeta^{1/2}+tau^{1/2} costs (tau^{1/2}/2)int chi|grad u|^2. With tau=eps^2: exactly eps/2 and eps/4. OK
- Numerically: (6.5) for the vortex line with four cut-off functions (centred, off-centre, not containing the core), eps=.2,.05,.02 and tau=eps^2, 1e-6, .1: both sides agree up to 1e-9; for the wall tanh up to 1e-8. (6.4) holds in all cases, left side <= 0.48 times the right side.
- Remark: (6.4) is used only for the second integral in Theorem D. The answer to OP 1 needs only (6.3) with A=G, which has no cut-off function (Remark 7.1 of the paper). So even an error in (6.4) would not touch OP 1.
### 9.2 Use in Theorem D (p. 26)
- eps_0<eps<=1/2: zeta^{1/2}|grad u|^2 <= 2e, |Ju| <= (1/2)|grad u|^2 <= e, k <= log(1/eps_0). OK
- Balls: B_{5/8} covered by n balls B_{3/16}(x_l), x_l in B_{5/8}, closed balls B_{3/8}(x_l) in B_1. The first half of (1.6) for R=3/8: here eps/R = 8eps/3; if this is > eps_0, the trivial case applies. log(3/(8eps)) >= ck. So int_{B_5/8} zeta^{1/2}|grad u|^2 <= CE/k. No circle: only the first half is used. OK
- Cut-off: chi in C_c^infty(B_{5/8}), chi=1 on B_{1/2}, fixed, so sup|Lap chi| is absolute; the last two terms of (6.4) are <= C eps E <= CE/k because eps k <= 1. OK
### 9.3 The covering (7.1) (p. 26)
- No cut-off function and no use of (6.4): Theorem D already contains int|Ju|. Constant absolute (better than C_G in [D]).
- Layer d<4eps: V <= e, zeta^{1/2}|grad u|^2 <= 2e, |Ju| <= e, weight >= 1/log 6. OK
- d>=4eps: r_i=d(x_i)/2>=2eps, disjoint B_{r_i/10}(x_i), maximal. r <= r_i+|x-x_i|/2 gives |x-x_i| <= (2r_i+|x-x_i|/2)/10, so |x-x_i| <= (4/19)r_i < r_i/2. OK. On B_{r_i}(x_i): r_i<d<3r_i. OK. Overlap: balls of radius >= d(y)/30 in a ball of radius (11/10)d(y): at most 33^3. OK
- eps <= r_i/2: hypothesis of Theorems C and D. log(2+3t) <= 3 log t for t>=2 because t^3-3t-2=(t-2)(t+1)^2 (equality at t=2, so 3 is the best factor). OK
- Test with a random cloud (7602 balls): max |x-x_i|/r_i = 0.2098 (4/19 = 0.2105), overlap 306.
### 9.4 Section 8.1 (p. 27)
- Source: [BBM] p. 2: H=2(U_y^U_z,U_z^U_x,U_x^U_y), (1.3) int_G H.grad Phi, U in H^1(G;R^2), Phi in Lip(G), U=g, Phi=phi on Omega=dG; <T(g),phi> := (1.3), depends only on g and phi (Lemma 3, p. 8). p. 3: L(g)=(1/2pi) sup{<T(g),phi> : phi in Lip(Omega), |phi|_Lip<=1} for a given metric on Omega;
  L_G belongs to d_G = geodesic distance in the closure of G ((1.4)). p. 6, Theorem 6, (1.11): e_eps = pi L_G(g) log(1/eps) + o(log(1/eps)) for EVERY g in H^{1/2}(Omega;S^1), the energy (1.10) is the same as in the paper. p. 1: G smooth bounded, Omega simply connected.
  The paper assumes exactly this ("Let dG be simply connected"), uses d_G, and quotes the formula with L_G. OK
- Normalization: |H|=2|JU|, so 2 pi L_G <= 2 int|JU|, i.e. pi L_G <= int|JU|. Test: g_N on the ball, Phi=x_3: int H.e_3 = 2 int U_{x_1}^U_{x_2} = 2 int dx_3 (pi N) = 4 pi N = 2 pi L_G with L_G=2N. A vortex line has int|Ju|=pi per length. OK
- MINOR FIX 1 (gap of one half sentence). In [BBM] the supremum is over functions phi on dG with constant 1 for d_G; for |grad Phi|<=1 one needs an extension to G with the same constant. Replace "By the definition of $L_G(g)$ in \cite[pp.~2--3]{BBM04}, $2\pi L_G(g)$ is the supremum ... in $\overline G$. Hence" by:
  "By definition \cite[pp.~2--3]{BBM04}, $2\pi L_G(g)$ is the supremum of $\int_GH\cdot\nabla\Phi$ over all Lipschitz functions $\Phi$ on $\overline G$ whose restriction to $\partial G$ has the Lipschitz constant at most $1$ for the geodesic distance $d_G$ of $\overline G$, and the integral depends only on $g$ and on $\Phi|_{\partial G}$ \cite[Lemma~3]{BBM04}. So we may replace $\Phi$ by the function $x\mapsto\min_{y\in\partial G}(\Phi(y)+d_G(x,y))$. It has the same values on $\partial G$ and the constant $1$ for $d_G$ in $\overline G$, so that $|\nabla\Phi|\le1$ almost everywhere in $G$. Hence"
- Two-sided inequality: e_{eps'} <= E_{eps'}(u_eps) = e_eps - (1-(eps/eps')^2) int V_eps(u_eps), and (7.3). OK. Derivative: d/dt E_{e^{-t}}(u) = 2 int V. At a point of differentiability the left inequality (eps fixed, eps' -> eps) gives f' >= 2 int V, the right one f' <= 2 int V, for EVERY minimizer. OK. f is Lipschitz, f(0+) finite, int V = f'/2 a.e. (measurable), so the mean value is
  (f(T)-f(0+))/(2T) -> (pi/2)L_G(g). OK. Check: radial minimizer in the disc, eps=.2 ... .01: f'(t)=2 int V up to 1e-5, int V -> pi/2, two-sided inequality satisfied.
- MINOR FIX 2 (reference). Replace "By Theorem~\ref{thm:A} $f$ is a Lipschitz function, and $f'(t)=2\int_GV_\eps(u_\eps)$ at every point $t$ where $f$ is differentiable." by "By Corollary~\ref{cor:increment} $f$ is a Lipschitz function. If $f$ is differentiable at $t$, we use the left inequality with $\eps=e^{-t}$, $\eps'\downarrow\eps$ and the right one with $\eps'=e^{-t}$, $\eps\uparrow\eps'$, and get $f'(t)=2\int_GV_\eps(u_\eps)$ for $\eps=e^{-t}$ and every minimizer $u_\eps$."
- g_N: degrees +-N with respect to the outer normal, L_G=2N, |grad W| <= C/delta (1/delta radial, |cos|/(s sin) from delta, N/(s sin) = 1/(2 delta s), s>=1/2), int|grad W|^2 <= C int sin/delta = CN. OK. Numerically ||g_N||^2/N = 16.2 (N=1) ... 19.4 (N=64), pi L_G/||g_N||^2 between .32 and .39: the order in ||g||^2 is right. OK
- Section 8.5, question 1, uses (8.2) correctly ("could only be").
### 9.5 The rest of Section 6 against [D]
| paper | [D] | comparison |
|---|---|---|
| (6.6) | (1.1) | identical (t_1=8t/7, centre in B_{3/4}, C_6 eps<=t<=1/5) |
| (6.7) | (1.2) | V >= sigma_1^2/(16 eps^2) made explicit: 1-|u|^2 >= 1-|u| >= sigma_1/2. OK |
| Lemma 6.2 | Lemma 1 | identical, same radii (11/16, 1/32), same exponents. (1/2)(100/81)=0.6173<=0.618; 0.618+0.04<2/3. In (c) z_l in B_{23/32} subset B_{7/8}, needed for (6.7), is not said; true |
| (6.8) | (3.1) | identical; [BOS, Prop 2.3] with r=2^i eps, dist(y,dB_1)>=1/2 |
| i_2 | i_2 | 2^{i_2}>=C_6 instead of log_2 C_6+1<=i_2: enough, because (6.6) is used at radii 2^i eps and 6*2^i eps |
| (6.9)-(6.12) | (4.1)-(4.4) | identical: 2^{i+1}eps<=1/32, B_{17/32} subset B_{9/16}, radius 6*2^i eps<=6/64<1/5, B_{19/32} subset B_{5/8}, 2^{-I}<128 eps, k^2 eps<=1 |
| order of the constants | not in [D] | sigma_1,c_4,C_6,C_5,i_0,c_5,i_1,i_2,eps_0: no circle (i_0 contains 2^{i_0}>=C_5,C_6) |
| Theorem D | Theorem D | the paper adds int_{B_{R/2}}|Ju| (by (6.4)): 9.1, 9.2 |
| (6.2), (6.3) | (6.3), (6.2) | identity instead of inequality; tau in the pointwise bound |
| (7.1) | (6.1) | V, zeta^{1/2}|grad u|^2 and |Ju| together, constant absolute |
### 9.6 Read in addition (not requested)
- Section 5 of v1857 (deviations from A1): small energy without [BOS, Thm 1.1] (clearing-out, part (b), test of the equation of zeta with chi^2 zeta: 2 int_{B_1/2}V <= C eps^2 E); Lemma 5.2 with p=3/2 by Jensen instead of the maximal theorem; Lemma 5.3 by Cauchy-Schwarz in harmonics; radii r_j=4^{-j}rho_b (J'>=k/12 for k>=147);
  int_{B_2r}V <= 2r(Theta(4r)-Theta(2r)) from (2.5); Vitali (2.12) instead of Besicovitch; constants pi/6, 32, 64, 66 in Prop. 5.4. All recomputed: VALID.
- Later state (working copy 19:04 UTC, sha 8876cc70...; differences to v1857 read). Remark 4.6 (the number 1 can be omitted in Theorems A, B and Cor. 1.1): VALID; I went through Section 4 once more: every estimate is homogeneous in (X,Y,E,K), the only additive constant comes from the set {d>=h_0} in Lemma 4.1, and Poincare for 1-|w| in H^1_0(G) removes it.
  Remark 6.3 (int V >= c i^{-4} 2^i eps; second derivation from Bethuel-Brezis-Orlandi, J. Funct. Anal. 186 (2001), Thm 3, p. 447): VALID; the theorem was compared with the text ((III.12), delta<1/8 on p. 455); P>=c i^{-9/2} recomputed. This is a second, independent proof of what Lemma 6.2 is used for; say there "a solution with |u|<=1".
  Table 2 (constants of Sections 5, 6) and the list of conditions on eps_0 (k>=150; 8 eps^{1/2}k<=min(1,eta_0); Ck^2<=(eps^{-3/4}/2)^{gamma_0}; C eps^{1/2}k^4<=1): complete and correct (k>=109 for J+1>=k/8, k>=147 for J'>=k/12).
### 9.7 Abstract, Corollary 1.1 and Section 1.3 of v-install-1: fair to earlier work? (read beside Bethuel-Orlandi-Smets 2005 and Monteil-Rodiac-Van Schaftingen, arXiv:2008.13512v2)
Nothing is false. All sentences on [BOS] are correct (Thm 1.1, Prop 1.3, Cor 1.4, (3.12), the tanh example p. 320, the quotations p. 323 and footnote 10; the words "open problem" do not occur in their paper). Four proposals (sent to the coordinator at 19:24 UTC):
1. Section 1.3, "Their theorem is for a fixed map g and does not say how the bound depends on g, while ...": true for Theorem 7.3(iii), but it hides their Proposition 6.2, which is quantitative (see Section 7). Delete the sentence, describe Proposition 6.2 in half a sentence, and name Sandier 1998, Theorem 2, to whom they attribute it for S^1.
2. "Theorem A also controls the minimal energy itself": too strong; size and leading term are in [BBM], (5.4) and Theorem 6. New is the control of the increments. In dimension two the minimal energy is known up to o(1) for fixed g (Monteil-Rodiac-Van Schaftingen, Theorem 7.3(vi)). The statement of Corollary 1.1 is correct.
3. Abstract, "known ... in the interior of G": name Bethuel, Orlandi and Smets at this place.
4. Abstract, "on balls of radius R ... bounded by the energy divided by log(R/eps)": say "over a ball of radius R/2 at most C/log(R/eps) times the energy in the concentric ball of radius R".
### 9.8 The final state of the changed lines
versions/v-install-1.tex, sha256 cf3c200d34bc814fe43e16966a3de6a116576e34f2e0dfc2b251309468ed345a, Sections 6, 7 and 8, 19:22 UTC: changed lines compared: no objection (changed since v1857: two sentences before Lemma 6.2, "z_l in B_{7/8}", Remark 6.3 with |u|<=1, the list for eps_0 with Table 2, FIX 1, FIX 2; Section 7 is unchanged).
