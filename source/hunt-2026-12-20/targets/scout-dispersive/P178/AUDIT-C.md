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

## 4. to 8. (attempts to break, computations, literature, verdict): in preparation
