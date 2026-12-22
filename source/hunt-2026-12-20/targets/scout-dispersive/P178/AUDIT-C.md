# AUDIT-C: hostile audit of P178 (Open Problem 1 of Bourgain-Brezis-Mironescu 2004)

Curated by Paata Ivanisvili

Auditor: worker "p178_audit_C", 22 December 2026, begun 18:05 UTC. STATUS: IN PROGRESS (first pass complete at 18:20 UTC, no error found; second pass, numerics and literature running).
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
| num3d_b | the same, eps=.04 (159^3) | (running) | | | | | | | | | |

(TB, Z, J without the data g=0, tanh, for which |g|=1 fails.) Conclusion: no quotient grows when eps decreases; the largest QD and QC belong to ONE straight line (limits 1.07 and 1/4); rings in equilibrium are never small; plane waves with lam above about 3 log(1/(lam eps)) create rings; F/tF' is about 1/3, far below 2/3; J <= 0.61 Z.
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

## 8. Verdict

| statement | verdict |
|---|---|
| Lemma 6, Lemma 7, Lemma 8 ([B]) | VALID (Lemma 8 at every scale, without hypothesis on trace or energy: confirmed) |
| Proposition 9 and Theorem C by A1 ([A]) | VALID |
| (1.1), (1.2), Lemma 1, (3.1), (4.1)-(4.4), Theorem D ([D]) | VALID |
| (6.1)-(6.3), Main Theorem of P178 (OP 1: yes, for all g, all eps, all minimizers) | VALID, given Theorem B |
| Theorem B ([B], Part I; not my object) | read and recomputed twice, no error found; the formal verdict is that of AUDIT-A, AUDIT-B |

Errors: none. Gaps: none. Minor remarks (no fix needed for validity): collect the smallness conditions on eps and the order of the constants in one line; cite Commun. Contemp. Math. 2004 next to the C. R. note; say in the introduction that the C. R. note solves OP 3, not OP 1; say that Theorem D fails for general solutions (tanh wall).
Most delicate places, in this order: (1) (4e) of Theorem B: 0.98293 < 1 (small margin, but exact: 6/pi^2+3/8); (2) Lemma 1 (b): needs Theta(x,2^i eps) <= C i^2 with an ABSOLUTE C, i.e. Lemma 8 without energy hypothesis; (3) [BOS, Prop 2.3] is used at all scales 2^i eps, i>=i_1, as published.
Confidence: 97 % for the step from [B], [A] to OP 1; 94 % in total.
Novelty: new as far as my search goes (Theorem D, Lemma 1, Main Theorem). Moderate risk only of folklore for special data (finitely many singularities, smooth away from them).
Label: "verified (passed hostile audit)" if AUDIT-A and AUDIT-B are positive too; a blind reconstruction of Lemma 8, A1, Lemma 1 before publication is advisable (all three are short). Not refereed.

Public sentence that I accept:
"Open Problem 1 of Bourgain, Brezis and Mironescu (Publ. Math. IHES 99 (2004), p. 100) has a positive answer: for every bounded domain G in R^3 with smooth boundary there is a constant C_G such that int_G |Ju_eps| <= C_G (1+||g||^2_{H^{1/2}}) for every g in H^{1/2}(dG;S^1), every 0<eps<1 and every minimizer u_eps of the Ginzburg-Landau energy with trace g. The proof passed internal audits; it has not been refereed. As far as we know the result is new."
Sentences that must not be used: "the Jacobians of all solutions (critical points) are bounded in L^1"; "for all maps with energy <= M log(1/eps)" (false); anything for N>=4 or for other target manifolds; "int|Ju_eps| converges to pi L_G(g)" (not proved); "Bethuel, Orlandi and Smets left this problem open / conjectured it" or "solved it" (they treat OP 3);
"all four open problems of the paper are solved" as long as P181 and P179 do not have the same status; "the optimal constant".
