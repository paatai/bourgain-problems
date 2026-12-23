<!-- Blind reconstruction for P257, full bound. Written by an AI agent (Claude Opus 5.6, Grok Build cloud agent bc-2b651b8e-6859-5303-ac90-244c1090497d) that saw only
the statement, not our proof; final message of 12:18 UTC, 22 December 2026, copied here without changes by the coordinator.
No human has checked this text. -->

# BLIND.md -- independent decision of a mathematical statement

Statement copied word for word on: Tue Dec 22 10:44:48 UTC 2026 (`date -u`).

## 0. THE STATEMENT (word for word)

THE STATEMENT (it may be true or false; find out which)

Notation. M is a compact surface without boundary with a C^infinity Riemannian metric, Delta its Laplacian, phi a real, non-constant eigenfunction, Delta phi + E phi = 0, E >= 1. Z = {phi = 0}, Sing = {phi = 0, grad phi = 0} (a finite set), Z_reg = Z minus Sing. H^1 is length, k_g the geodesic curvature of the curve Z_reg. K_phi = integral over Z_reg of |k_g| dH^1. For p in Sing let k_p >= 2 be the order of vanishing of phi at p, and S_phi = sum over p in Sing of (k_p - 1).

Theorem 1 (smooth metrics). There is a constant C_M that depends only on M and its metric such that for every real eigenfunction with E >= 1
   K_phi <= C_M ( E + E^{1/2} H^1(Z) )   and   S_phi <= C_M E.

Theorem 2 (real-analytic metrics). If M and its metric are real-analytic, then K_phi <= C_M E for every real eigenfunction with E >= 1.
(Theorem 2 follows from Theorem 1 and H^1(Z) <= C_M E^{1/2}, Donnelly and Fefferman. For the flat torus Theorem 2 is due to Bourgain and Rudnick.)

Theorem 3 (local bound, model case). There is an absolute constant C with the following property. Let u be a real harmonic function in a neighbourhood of the disc |z| <= 12, not identically 0, with a zero in |z| < 1. Let N = log( max_{|z|<=8} |u| / max_{|z|<=1} |u| ) and let n be the number of critical points of u in |z| <= 2, counted with multiplicity. Then n <= C(1+N), and the integral of the absolute curvature over the regular part of {u = 0} in |z| < 1 is at most C (1 + N + n log(2+n)).

YOUR TASK
1. First copy the statement word for word into /tmp/blind/BLIND.md with date and time (`date -u`).
2. Decide whether Theorems 1, 2 and 3 are true. Prove them completely, or give a counterexample, or prove a corrected version (for example with an additional factor log E, or E^{1+delta}) and say exactly what has to be changed. Theorem 2 has priority; Theorem 3 is meant as a step on the way (the variable coefficient version is needed for the global theorems). Note that N can be as large as E^{1/2} in some discs of radius about E^{-1/2}, and that the simple local bound is C(1+N)^2.
3. A proof must be complete and checkable: every lemma with proof, or a precise citation of a published theorem with its hypotheses verified. No "it is easy to see" at the critical places. If you only get a part (for example only Theorem 3, or only K_phi <= C E log(2+E)), prove that part completely and say precisely where you are stuck.
4. A numerical sanity check of the local bound is welcome.
5. Read your own proof once more as a hostile referee and write down what you checked.

OUTPUT
BLIND.md with: the statement (word for word, dated), the answer, the full proofs, the checks, and one verdict line for each of the Theorems 1, 2 and 3: RECONSTRUCTED | PARTLY RECONSTRUCTED (which part) | FAILED (where) | STATEMENT FALSE. Your FINAL MESSAGE must contain the complete text of BLIND.md, not a summary, because nobody can read your disk. Do not commit, do not push, open no pull request, post nothing anywhere. Due: 21:30 UTC today (22 December 2026); if you are not finished then, send what you have.

## 1. THE ANSWER

**Theorems 1, 2 and 3 are all TRUE as stated.** Complete proofs are in Sections 2-7.

Published results used.
* [DF] H. Donnelly, C. Fefferman, Invent. Math. 93 (1988) 161-183. I opened the paper (scan of the Goettingen library). Exact wording: "Let M^n be a compact connected manifold, with C^infinity Riemannian metric. [...] F is a real eigenfunction of Delta with eigenvalue lambda, Delta F = -lambda F." "Theorem 1.1. The eigenfunction F vanishes at most to order c sqrt(lambda), for any point in M." "Now suppose the M is a real analytic manifold with real analytic metric. [...] Theorem 1.2. c_1 sqrt(lambda) <= H^{n-1}(N) <= c_2 sqrt(lambda)" (N = nodal set). I use 1.1 only for "the order of vanishing is finite", and 1.2 (n=2) only to pass from Theorem 1 to Theorem 2. The hypotheses are those of our statement.
* Textbook facts: isothermal coordinates; gradient, Schauder and Harnack estimates [GT = Gilbarg-Trudinger, Thms 3.9, 4.6, 6.2, 8.20]; L^3-boundedness of the Beurling transform (Calderon-Zygmund); Jensen and Poisson-Jensen formulas; Caratheodory's coefficient inequality; Sard; co-area formula.
* Dong's identity is proved in Section 2; his paper was not needed.

Idea. (i) Locally, after division by a positive solution, u_x-iu_y = e^s g with g holomorphic, s small. With H=g'/g and alpha = direction of grad u, the curvature is -|H|cos(theta) + (small), theta = arg H+alpha. Green's formula for the form eta(theta)d alpha, eta = -sign cos, bounds the total curvature by int |H|^2 |Im(H'/H^2)|. The gain over the trivial bound is that |H|^2|Im(H'/H^2)| <= |H'+H^2/m| for EVERY real m: a cluster of m zeros produces H'=-H^2/m and costs nothing. This gives n log n instead of n^2. (ii) Globally, the growth exponent N is bounded by the number of sign changes on a circle, i.e. by nodal length, and sum of n log(2+n) is bounded by a covering argument for the measure Delta log q + C_3 E, whose gradient is again controlled by nodal length.

Conventions. M is connected (if phi vanished on a component, Sing would be infinite). C, c: absolute constants, C_M: constants depending only on M and its metric; they may change from line to line. D_t={|z|<t}, D(w,r)={|z-w|<r}; a star means closed disc: D_t*, D*(w,r). dA = area. Complex numbers are identified with plane vectors. del=(d_x-i d_y)/2, delbar=(d_x+i d_y)/2.

## 2. S_phi <= C_M E, AND THE MEASURE mu

Put q=|grad phi|^2+E phi^2/2, A=Hess phi+(E/2)phi g (trace-free since Delta phi+E phi=0), K = Gauss curvature. Then |Hess phi|^2=|A|^2+E^2phi^2/2, so by Bochner
Delta q = 2|Hess phi|^2-2E|grad phi|^2+2K|grad phi|^2 + E|grad phi|^2-E^2phi^2 = 2|A|^2-E|grad phi|^2+2K|grad phi|^2.
Moreover grad q=2A grad phi, and A^2=(|A|^2/2)Id, so |grad q|^2=2|A|^2|grad phi|^2. Hence off Sing={q=0}
(2.1) Delta log q = |A|^2 E phi^2/q^2+(2K-E)|grad phi|^2/q >= -C_3E, C_3:=1+2max(K^-) (E>=1).

Near p in Sing: the order k=k_p is finite [DF, 1.1]. In isothermal coordinates x centred at p, Delta_eucl phi=-E rho phi, so the leading Taylor polynomial of phi is harmonic, Re(c z^k), c≠0, and q=c'|x|^{2k-2}(1+e), e=O(|x|), grad e=O(1). So L:=log q satisfies grad L=(2k-2)x/|x|^2+O(1), and the flux of grad L through |x|=eps is 4pi(k-1)+O(eps) (fluxes and the measure Delta L are conformally invariant). In particular Sing is finite. Integrating (2.1) over M minus small discs and letting eps->0: 4pi S_phi <= C_3E|M|. **This is the second claim of Theorem 1.** The same computation with a test function shows: in the sense of distributions
(2.2) mu := Delta L+C_3E dA is a nonnegative measure on M, mu(M)=C_3E|M| (it has the point masses 4pi(k_p-1)).

## 3. LOCAL SET-UP

**3.1 Charts.** By compactness there are r_0>0 and C_M such that every p in M has an isothermal chart Psi_p on |x|<2r_0, Psi_p(0)=p, with metric rho_p|dx|^2, 1/2<=rho_p<=2, |grad log rho_p|<=C_M. Put h=kappa E^{-1/2}, x=h zeta, kappa=kappa(M)<=1 small, to be fixed (finitely many smallness conditions, all depending only on M). On |zeta|<40, phi satisfies Delta phi+V phi=0, V=kappa^2rho_p(h zeta), 0<=V<=2kappa^2, |grad V|<=C_M kappa^3. Write Psi_p^h(zeta)=Psi_p(h zeta).

**3.2 Division by a positive solution.** Let phi_0 solve Delta phi_0+V phi_0=0 in D_40, phi_0=1 on the boundary. The Dirichlet inverse of -Delta on D_40 has L^infinity-norm 400, so the Neumann series gives |phi_0-1|<=1000kappa^2<=1/2. Interior estimates [GT 3.9, 4.6] give for b:=grad log phi_0: |b|+|grad b|<=eps_0:=C_M kappa^2 on D_39. We take kappa so small that eps_0<=kappa and eps_0<=an absolute constant eps_1. The function u:=phi/phi_0 satisfies
(3.1) Delta u+2b.grad u=0, i.e. div(phi_0^2 grad u)=0.
u and phi have the same zeros, the same singular zeros and the same orders there.

**3.3 Similarity principle.** Let G=u_x-iu_y=|G|e^{-i alpha}; alpha is the direction of grad u. With bb=b_1+ib_2: delbar G=(1/2)Delta u=-b.grad u=-(1/2)(bb G+conj(bb G))=beta G, where beta:=-(1/2)(bb+conj(bb)conj(G)/G), beta:=0 where G=0; |beta|<=eps_0. Put s(z)=(1/pi)int_{D_9}beta(w)/(z-w)dA(w). Then delbar s=beta on D_9, |s|<=18eps_0<=0.1, and g:=e^{-s}G satisfies delbar g=0, so g is holomorphic on D_9 (Weyl). g is not identically 0 if u is not constant on D_9. The critical points of u in D_9 are the zeros of g, and their multiplicity is by definition the order of the zero of g (at a singular zero of order k it is k-1; for harmonic u it is the usual multiplicity).

**3.4 Curvature.** Let H=g'/g. Where G≠0, -2i alpha=log G-conj(log G) and delbar log G=beta, so
(3.2) h_1:=-2i del alpha=H+del s-conj(beta), |grad alpha|=|h_1|, grad alpha=-i conj(h_1).
The regular part of Z has unit tangent tau=ie^{i alpha} and Euclidean curvature
(3.3) k_0=d alpha(tau)=Re(grad alpha conj(tau))=-Re(h_1e^{i alpha}).
If the metric is e^{2w}|d zeta|^2, then k_g ds_g=(k_0+d_nu w)ds_0, so |k_g|ds_g<=(|k_0|+|grad w|)ds_0; in our charts |grad_zeta w|<=C_M h<=1.

## 4. THE LOCAL THEOREM

Setting: b is smooth on D_9 with |b|+|grad b|<=eps_0, u is a real non-constant solution of (3.1) near D_9*, and beta, s, g, H, alpha, h_1, k_0 are as in 3.3-3.4. Z={u=0}, N_g:=log(max_{D_7*}|g|/max_{D_1*}|g|), n:=number of zeros of g in D_2* with multiplicity.

**LOCAL THEOREM.** There are absolute constants eps_1>0 and C such that, if eps_0<=eps_1,
(4.1) n<=2.5N_g;  (4.2) H^1(Z∩D_{5/4})<=C(1+N_g);  (4.3) int_{Z_reg∩D_1}|k_0|ds<=C(1+N_g+n log(2+n)).

**4.1 Factorisation.** Let z_1 be a maximum point of |g| on D_1*. Jensen in D(z_1,6), contained in D_7: the sum of log(6/|a-z_1|) over the zeros a of g in this disc is <=N_g. The zeros in D_3*, K in number, satisfy |a-z_1|<=4; so n<=K<=N_g/log(3/2)<=2.5N_g, which is (4.1). Write g=g_2 prod_{j<=K}(z-a_j). Since |z-a_j|>=4 for |z|=7 and |z_1-a_j|<=4, the function w:=max_{D_7*}log|g_2|-log|g_2|>=0 has w(z_1)<=N_g. It is harmonic on a neighbourhood of D_3*, so by Harnack w(0)<=2N_g, w<=10N_g on D_2*, |g_2'/g_2|=|grad w|<=2w/(3-|z|)<=20N_g on D_2*, and |(g_2'/g_2)'|<=40N_g on D_{3/2} (Cauchy). The at most 2.5N_g zeros with 2<|a_j|<=3 contribute on D_{3/2} at most 5N_g to g'/g and 10N_g to its derivative. With a_1,...,a_n the zeros in D_2* we get on D_{3/2}
(4.4) H=sum_{j<=n}b_j+sigma, b_j(z):=1/(z-a_j), |sigma|<=Sigma, |sigma'|<=Sigma, Sigma:=1+50N_g.

**4.2 The majorant.** For a non-empty S in {1..n} put m=|S|, Lambda_S=sum_{j not in S}|b_j| and
Q_S=(1/2m)sum_{i,j in S}|b_i-b_j|^2+sum_{j not in S}|b_j|^2+Sigma+(2/m)(sum_{i in S}|b_i|)(Lambda_S+Sigma)+(1/m)(Lambda_S+Sigma)^2.
For S empty put 1/m:=0, Q_S:=sum_j|b_j|^2+Sigma. Then for every S and every z in D_{3/2} (not an a_j)
(4.5) |H'+H^2/m|<=Q_S(z).
Proof. H'=-sum b_j^2+sigma'; H=B+R with B=sum_S b_j, |R|<=Lambda_S+Sigma; and sum_S b_j^2-B^2/m=(1/2m)sum_{i,j in S}(b_i-b_j)^2. QED. Also
(4.6) b_i-b_j=(a_i-a_j)b_ib_j; so for fixed S, Q_S is a polynomial of degree <=4 with nonnegative coefficients in the |b_j(z)|.

**4.3 PROPOSITION P.** Let n>=0, a_1..a_n in D_2* (repetitions allowed), Sigma>=1. For z in D_{3/2}, z≠a_j, one can choose S(z), empty or equal to a non-empty set S_k(z):={j: |z-a_j|<=2^{-k}}, k>=-2 an integer, such that Q(z):=Q_{S(z)}(z) is measurable and int_{D_{3/2}}Q dA<=C(Sigma+n log(2+n)).

Proof. If n=0, Q=Sigma. Let n>=1, rho(z)=min_j|z-a_j|, t_0=(2+n+Sigma)^{-2}.
*Region I: rho>=t_0.* Take S(z) empty. As |z-a_j|<=3.5, the integral is <=2pi n log(4/t_0)+3pi Sigma<=C(Sigma+n log(2+n)) (treat Sigma<=n^2 and Sigma>n^2 separately).
*Region II: rho<t_0.* Let m_k=|S_k(z)|, Lambda_k=Lambda_{S_k(z)}(z). Let k(z) be the largest k>=-2 with m_k>=1 and 2^{-k}Lambda_k<=m_k. It exists: S_{-2} contains all j, so Lambda_{-2}=0; and m_k=0 for large k. Put S(z)=S_{k(z)}(z), and write k,m,S,Lambda for k(z), etc. Using (Lambda+Sigma)^2<=2Lambda^2+2Sigma^2, the terms with Sigma are <=Sigma+2Sigma/rho+2Sigma^2; region II lies in the union of the D(a_j,t_0), so their integral is <=C Sigma+n(4pi Sigma t_0+2pi Sigma^2t_0^2)<=C Sigma. Let Y:=(Lambda/m)sum_{i in S}|b_i|. Since |b_i|>=2^k on S: Y>=2^k Lambda. Since |b_j|<=2^k off S: sum_{j not in S}|b_j|^2<=2^k Lambda<=Y. By the choice of k: 2Lambda^2/m<=2·2^k Lambda<=2Y. Hence
(4.7) Q<=T+5Y+(terms with Sigma), T:=(1/2m)sum_{i,j in S}|b_i-b_j|^2.

(a) *The term T.* Let near={i in S: |z-a_i|<=2^{-k-2}}, far=S minus near. From |b_i-b_j|^2<=2|b_i|^2+2|b_j|^2 and |b_j|<=|b_i| for i near, j far, we get T<=(1/2m)sum_{i,j far}|b_i-b_j|^2+4sum_{near}|b_i|^2.

*Far part.* By (4.6) it is <=2^{4(k+2)}V(S), where V(F):=sum_{i in F}|a_i-mean_F|^2=(1/2|F|)sum_{i,j in F}|a_i-a_j|^2=min_c sum_F|a_i-c|^2 is monotone in F. For iota in {0,1}^2 consider the half-open squares of side 2^{-l}, l integer, with vertices in 2^{-l}(Z^2+(-1)^l iota/3). For fixed iota these grids are nested, because 2^{-l}(p+e/3)=2^{-l-1}((2p+e)-e/3), e in {0,1,-1}. A closed interval of length <2^{-l}/3 cannot contain points of both 2^{-l}Z and 2^{-l}(Z±1/3). So D*(z,2^{-k}), of diameter 2·2^{-k}<(1/3)·8·2^{-k}, lies in a square R of side l(R)=8·2^{-k} of one of the four systems, and V(S)<=V(R):=V({i: a_i in R}). Hence the integral of the far part is <=C sum_R l(R)^{-4}V(R)l(R)^2=C sum_R V(R)/l(R)^2, over all squares of side <=32 of the four systems.

LEMMA P1. For each of the four systems sum_{l(R)<=32}V(R)/l(R)^2<=4n log n.
Proof. Let R_c be the four children of R, m_R the number of i with a_i in R, R_* a child with most points. Then V(R)=sum_c V(R_c)+D(R), D(R)=sum_c m_{R_c}|mean_{R_c}-mean_R|^2<=sum_c m_{R_c}|mean_{R_c}-mean_{R_*}|^2<=2l(R)^2 sum_{c≠*}m_{R_c}<=(2/log2)l(R)^2 sum_c m_{R_c}log(m_R/m_{R_c}), since m_{R_c}<=m_R/2 for c≠*. Distinct points are separated in small squares, so V(R)=0 at small scales and V(R)=sum_{R' in R}D(R'). So sum_R V(R)/l(R)^2<=(4/3)sum_{R'}D(R')/l(R')^2<=(8/(3log2))sum_i sum_{R' containing a_i}log(m_{R'}/m_{child of R' containing a_i})<=(8/(3log2))n log n, by telescoping. QED.

*Near part.* For l in Z let n_i(l)=#{j: |a_j-a_i|<=2^{-l}}>=1 and W_i(l)=sum over j with |a_j-a_i|>2^{-l} of 2^{-l}/|a_j-a_i|. Let i be near and 2^{-l-1}<|z-a_i|<=2^{-l}. Then l-1>k(z) and m_{l-1}(z)>=1, so by maximality of k(z): 2^{-(l-1)}Lambda_{l-1}(z)>m_{l-1}(z)>=n_i(l) (if |a_j-a_i|<=2^{-l} then |z-a_j|<=2^{1-l}). If |z-a_j|>2^{1-l}, then |a_j-a_i|>2^{-l} and |a_j-a_i|<=(3/2)|z-a_j|; so 2^{-(l-1)}Lambda_{l-1}(z)<=3W_i(l). Therefore 1<=min(1,3W_i(l)/n_i(l)), and the integral of 4sum_{near}|b_i|^2 is <=8pi log2·sum_i sum_l min(1,3W_i(l)/n_i(l)).

LEMMA P2. For every i: sum_{l in Z}min(1,W_i(l)/n_i(l))<=13log n.
Proof. Drop i. n(l) is nonincreasing, =n for l<=-2, and >=1. Sorting by 2^{-l+p-1}<|a_j-a_i|<=2^{-l+p}: W(l)<=sum_{p>=1}2^{1-p}(n(l-p)-n(l-p+1)). Let A={l: n(l-p)<=1.1^p n(l) for all p>=1}. For l in A: W(l)/n(l)<=sum_p 2(0.55)^p(1-n(l-p+1)/n(l-p))<=sum_p 2(0.55)^p log(n(l-p)/n(l-p+1)). For each p the sum over l of the logarithms telescopes to <=log n; so A contributes <=2(0.55/0.45)log n<2.5log n. The complement B of A is finite (n(l) is constant for l<=-2 and for l large, and n(l-p)>1.1^p n(l) forces 1.1^p<n). Let l_1=max B and choose p_1 with n(l_1-p_1)>1.1^{p_1}n(l_1); let l_2=max{l in B: l<=l_1-p_1}, choose p_2, etc. The sets (l_i-p_i,l_i] are disjoint and cover B, and 1.1^{sum p_i}<prod n(l_i-p_i)/n(l_i)<=n. So |B|<=sum p_i<=log n/log1.1<10.5log n. QED.
So the near part contributes <=C n log n.

(b) *The term Y.* Where k(z)=k, Lambda/m=2^k min(1,2^{-k}Lambda_k/m_k). For i in S write z=a_i+2^{-k}x e^{i th}, 0<x<=1; then dA/|z-a_i|=2^{-k}dx dth. So the integral of Y over region II is
<=sum_i sum_{k>=-2} int_0^{2pi}int_0^1 min(1,2^{-k}Lambda_k(z)/m_k(z))dx dth.
Let 2^{-p-1}<1-x<=2^{-p}, p>=0, N_0=n_i(k), N_1=n_i(k+p+1). D*(a_i,2^{-k-p-1}) lies in D*(z,2^{-k}), so m_k(z)>=N_1. Among the j with |z-a_j|>2^{-k}, at most N_0-N_1 have |a_j-a_i|<=2^{-k}, and each of them contributes <=1 to 2^{-k}Lambda_k(z); the others satisfy |a_j-a_i|<=2|z-a_j|. So 2^{-k}Lambda_k(z)<=N_0-N_1+2W_i(k), and
min(1,2^{-k}Lambda_k/m_k)<=log_2(N_0/N_1)+min(1,4W_i(k)/N_0)
(trivial if N_0>=2N_1; otherwise y-1<=log_2 y on [1,2] and 1/N_1<2/N_0). Summing over k (telescoping, Lemma P2): <=(p+1)log_2 n+52log n. Since x runs over a set of length 2^{-p-1} and sum_p 2^{-p-1}(p+1)=2, the integral of Y is <=C n log n. QED (Proposition P).

**4.4 Scale function and covering.** Let P={a_1,...,a_n} as a set; rho(z)=dist(z,P) (=infinity if n=0). For z in D_{1.4} minus P let r(z) be the supremum of all r<=1/250 with D*(z,20r)∩P empty and r max_{D*(z,20r)}|H|<=1 (all these discs lie in D_{3/2}). The quantity r max_{D*(z,20r)}|H| is continuous and nondecreasing in r, tends to 0 as r->0, and to infinity when D*(z,20r) reaches P. Hence
(4.8) 0<20r(z)<rho(z); |H|<=1/r(z) on D*(z,20r(z)); max_{D*(z,20r(z))}|H|=1/r(z) unless r(z)=1/250.
Since D*(w,20r) lies in D*(z,20r+|w-z|), r is Lipschitz with constant 1/20. Choose a maximal family of points z_i in D_{5/4} minus P such that the discs B_i:=D(z_i,r_i/5), r_i:=r(z_i), are disjoint. If z in D_{5/4} minus P, some B_i meets D(z,r(z)/5), so |z-z_i|<(r(z)+r_i)/5<=(2r_i+|z-z_i|/20)/5 and |z-z_i|<0.405r_i. So **the discs D(z_i,r_i/2) cover D_{5/4} minus P.** On compact subsets of D_{1.4} minus P, r is bounded below; so only finitely many D(z_i,r_i) meet a given compact subset of D_{5/4}* minus P.

Let HH(z):=Sigma+sum_{j<=n}1/|z-a_j|>=|H|. Then 1/r(z)<=250HH(z): clear if r(z)=1/250. Otherwise |H(w)|=1/r(z) for some w in D*(z,20r(z)); if rho(z)>=40r(z), then |w-a_j|>=|z-a_j|/2 and 1/r(z)<=2HH(z); if rho(z)<40r(z), then 1/r(z)<40/rho(z)<=40HH(z). On B_i, r<=1.01r_i. Hence for f>=0
(4.9) sum_i r_i^{-1}int_{B_i}f dA<=300 int_{D_{1.4}}HH f dA; sum_i r_i<=C int HH dA<=C(Sigma+n); ||HH||_{L^{3/2}(D_{3/2})}<=C(Sigma+n).

**4.5 Estimates for del s.** del s(z)=-(1/pi)p.v.int_{D_9}beta(w)(z-w)^{-2}dA(w), so ||del s||_{L^3(D_9)}<=C eps_0.
Claim: there are constants c_i with |del s-c_i|<=C eps_0 on D(z_i,5r_i), |c_i|<=C eps_0(1+log(1/r_i)).
Proof. Let r=r_i, D'=D(z_i,10r). On D': conj(G)/G=(conj(g)/g)e^{conj(s)-s}; |grad arg g|=|H|<=1/r, so conj(g)/g is 1/2-Hoelder with constant C r^{-1/2}; s is 1/2-Hoelder with constant C eps_0 (Cauchy transform of a bounded function); bb is Lipschitz with constant C eps_0. So |beta(w)-beta(z)|<=C eps_0(|w-z|/r)^{1/2} on D'. For z in D(z_i,5r) we have p.v.int_{D'}(z-w)^{-2}dA(w)=0 (the Cauchy transform of the indicator function of a disc is conj(z-z_i) inside), so D' contributes at most C eps_0 r^{-1/2}int_{D'}|z-w|^{-3/2}dA(w)<=C eps_0 to del s(z). The contribution J(z) of D_9 minus D' satisfies |J(z)-J(z_i)|<=C eps_0 int_{|w-z_i|>10r}r|w-z_i|^{-3}dA(w)<=C eps_0 and |J(z_i)|<=C eps_0(1+log(1/r)). Take c_i=J(z_i). QED.
As r log(1/r)<=1:
(4.10) r_i sup_{D(z_i,5r_i)}(|del s|+|beta|)<=C_9 eps_0.
As sup_{D(z_i,5r_i)}|del s|<=|B_i|^{-1}int_{B_i}|del s|dA+C eps_0, (4.9) and Hoelder's inequality with exponents 3/2 and 3 give
(4.11) sum_i r_i sup_{D(z_i,5r_i)}(|del s|+|beta|)<=C sum_i r_i^{-1}int_{B_i}(1+|del s|)dA<=C int HH(1+|del s|)dA<=C(Sigma+n).

**4.6 Lengths.** By (3.2), (4.8), (4.10), for eps_0 small, |grad alpha|<=2/r_i on D(z_i,5r_i). In a disc of radius r_i/40 with centre in D(z_i,r_i) the direction alpha of grad u varies by <=0.1; so u is strictly increasing there in a fixed direction e, and Z is in this disc a graph over the line orthogonal to e with slope <=tan(0.1), hence of length <=r_i/10. Covering D(z_i,r_i) by C such discs we get
(4.12) H^1(Z∩D(z_i,r_i))<=C r_i; int_{Z∩D(z_i,r_i)}|grad alpha|ds<=C; H^1(Z∩D_{5/4})<=C sum r_i<=C(Sigma+n); int_{Z∩D_{5/4}}(|del s|+|beta|)ds<=C(Sigma+n) by (4.11).
With (4.1) the third inequality is (4.2). Also int_{D_{5/4}}|grad alpha|dA<=int(HH+|del s|+|beta|)dA<=C(Sigma+n).

**4.7 Good and bad discs.** Take Q, S(z) from Proposition P. Choose zeta_i in B_i with Q(zeta_i)<=|B_i|^{-1}int_{B_i}Q dA; put S_i=S(zeta_i), m_i=|S_i| (1/m_i:=0 if S_i is empty), om_i=r_i^2Q(zeta_i). As the B_i are disjoint,
(4.13) sum_i om_i<=(25/pi)int_{D_{3/2}}Q dA<=C(Sigma+n log(2+n)).
For z in D(z_i,10r_i): |zeta_i-a_j|>=19.8r_i, |z-zeta_i|<=10.2r_i, so |b_j(z)|<=2.1|b_j(zeta_i)|. By (4.5) and (4.6), for the FIXED set S_i,
(4.14) |H'+H^2/m_i|<=Q_{S_i}<=20om_i/r_i^2 on D(z_i,10r_i).
Call i good if r_i<1/250 and om_i<=10^{-9}; otherwise bad. At most C of the disjoint B_i have r_i=1/250, so
(4.15) #{bad i}<=C(Sigma+n log(2+n)).

LEMMA G. If i is good, then 1/(1000r_i)<=|H|<=1/r_i on D(z_i,5r_i).
Proof. Let r=r_i. The upper bound is (4.8). *Case rho(z_i)>=50r.* For z in D*(z_i,20r): |zeta_i-a_j|>=49.8r, |z-zeta_i|<=20.2r, so as in (4.14) |H'+H^2/m_i|<=9om_i/r^2. By (4.8), |H(w)|=1/r for some w in D*(z_i,20r). Go from w along a segment to a point of D(z_i,5r); its length is <=25r. As long as |H|>=1/(30r), |(1/H)'|=|H'/H^2|<=1/m_i+8100om_i<=1.0001, so |1/H|<=r+25.01r<30r. So |H| never drops to 1/(30r).
*Case 20r<rho(z_i)<50r.* Then rho(zeta_i)<50.2r. S_i is not empty, since otherwise om_i>=r^2/rho(zeta_i)^2>10^{-4}. So S_i=S_k(zeta_i) for some k, and it contains an index j_1 for which a_{j_1} is nearest to zeta_i. Let z in D(z_i,5r) and suppose |H(z)|<1/(1000r). We have |z-a_{j_1}|<56r, |b_{j_1}|>1/(56r). Let B=(1/m_i)sum_{S_i}b_j(z). If |B|<=|b_{j_1}|/2, the first term of Q_{S_i}(z), which equals sum_{S_i}|b_j-B|^2, is >=|b_{j_1}|^2/4>1/(12544r^2). If |B|>|b_{j_1}|/2>1/(112r), then Lambda_{S_i}+Sigma>=|H-m_iB|>=m_i|B|-1/(1000r)>=1/(130r), and the fourth term of Q_{S_i}(z) is >=2|B|(Lambda_{S_i}+Sigma)>=1/(7300r^2). Both contradict Q_{S_i}(z)<=20om_i/r^2<=2·10^{-8}/r^2. QED.

Hence for good i, on D(z_i,5r_i): H'/H^2=-1/m_i+e with |H|^2|e|<=20om_i/r_i^2, |e|<=2·10^7om_i<=0.02, so
(4.16) |H'/H|<=1.1/r_i, |H|^2|Im(H'/H^2)|=|H|^2|Im e|<=20om_i/r_i^2.

**4.8 Flux through a good disc.** Let i be good and th:=arg H+alpha on D(z_i,5r_i). From 2del(arg H)=-iH'/H and 2del alpha=ih_1:
2del th=iH(1+1/m_i+e'), |e'|<=|e|+(|del s|+|beta|)/|H|<=0.02+1000C_9eps_0<=0.1.
So 0.8/(1000r_i)<=|grad th|<=2.2/r_i, and the direction of grad th, which is -arg(2del th), varies in a disc of radius r_i/40 by <=0.055+2arcsin(0.1)<0.3. As in 4.6 every level set of th in D(z_i,r_i) has length <=C r_i. The oscillation of th on D(z_i,r_i) is <=4.4<2pi.
For 0<delta<1 let eta_delta be smooth, 2pi-periodic, |eta_delta|<=1, eta_delta(t)=-sign(cos t) where |cos t|>=delta, monotone on the two remaining intervals of a period; so int_0^{2pi}|eta_delta'|dt=4. By the co-area formula int_{D(z_i,r_i)}|eta_delta'(th)|dA=int|eta_delta'(t)|int_{th=t}|grad th|^{-1}dH^1dt<=C r_i^2.
Since d alpha∧d alpha=0, d(eta_delta(th))∧d alpha=eta_delta'(th)d(arg H)∧d alpha, and since dp∧dq=Im(conj(grad p)grad q)dA, grad(arg H)=i conj(H'/H), grad alpha=-i conj(h_1), we have d(arg H)∧d alpha=-Im((H'/H)conj(h_1))dA. With h_1=H+(del s-conj(beta)) and (H'/H)conj(H)=|H|^2H'/H^2, its density is at most |H|^2|Im(H'/H^2)|+|H'/H|(|del s|+|beta|). By (4.16), for good i, uniformly in delta,
(4.17) int_{D(z_i,r_i)}|d(eta_delta(th))∧d alpha|<=C(om_i+r_i sup_{D(z_i,5r_i)}(|del s|+|beta|)).

**4.9 Green's formula.** Choose R_0 in (1,5/4) different from all |a_j|, r_i' in (r_i/2,r_i) for bad i, then a small t>0 and t_a in (t/2,t) for a in P∩D_{R_0}. Let Om be D_{R_0} minus the closed discs D*(z_i,r_i') (i bad) and D*(a,t_a). There are finitely many bad i, and 20r_i<rho(z_i), so for small t the discs D*(a,t) are disjoint from the others and from each other. By Sard, for almost all radii all circles are transversal to Z and to each other, and Om∩{u>0} has a piecewise smooth boundary. The closure of Om lies in D_{5/4} minus P and does not meet D(z_i,r_i/2) for bad i; so it is covered by finitely many D(z_i,r_i/2) with i GOOD. There H≠0, G≠0, so psi_delta:=eta_delta(th) is a well-defined smooth function (e^{i th}=(H/|H|)e^{i alpha}) and d alpha is a smooth closed form. On Z the positive orientation of the boundary of {u>0} is -tau, so d alpha=-k_0ds there. Green's formula on Om∩{u>0} gives
|int_{Z∩Om}psi_delta k_0ds|<=int_{Om}|d psi_delta∧d alpha|+int_{boundary of Om}|grad alpha|ds.
Now H e^{i alpha}=|H|e^{i th}, so by (3.2), (3.3): k_0=-|H|cos(th)+k_1, |k_1|<=|del s|+|beta|. Where cos(th)≠0, psi_delta->-sign cos(th) for delta->0, and if k_0 does not have the sign of -cos(th), then |k_0|<=|k_1|. So limsup(|k_0|-psi_delta k_0)<=2(|del s|+|beta|) at every point of Z∩Om (also where cos(th)=0, since there k_0=k_1). By Fatou (k_0 is bounded on Z∩Om, which has finite length)
(4.18) int_{Z∩Om}|k_0|ds<=sup_delta int_{Om}|d psi_delta∧d alpha|+int_{boundary of Om}|grad alpha|ds+2int_{Z∩D_{5/4}}(|del s|+|beta|)ds.
First term: <=C(Sigma+n log(2+n)) by (4.17), (4.13), (4.11). Third term: <=C(Sigma+n) by (4.12). Second term: for a set of R_0 of positive measure the circle |z|=R_0 contributes <=8int_{D_{5/4}}|grad alpha|dA<=C(Sigma+n); a bad disc contributes <=2pi r_i·2/r_i=4pi; near a in P with multiplicity m_a, |grad alpha|<=m_a/|z-a|+|del s|+O(1), and (2/t)int_{D(a,t)}|del s|dA<=C t^{1/3} by Hoelder, so for suitable t_a the circle |z-a|=t_a contributes <=2pi m_a+o(1), t->0. With (4.15), int_{Z∩Om}|k_0|ds<=C(Sigma+n log(2+n))+o(1). The rest of Z_reg∩D_1 outside the D*(a,t) lies in the bad discs and contributes <=C#{bad i} by (4.12). Let t->0: int_{Z_reg∩D_1}|k_0|ds<=C(Sigma+n log(2+n)), which is (4.3). QED (Local Theorem).

**4.10 PROOF OF THEOREM 3.** Take b=0, phi_0=1; then beta=0, s=0, g=u_x-iu_y is holomorphic near |z|<=12, and its zeros are the critical points of u with multiplicity. u is not constant, since it has a zero z_0, |z_0|<1, and is not identically 0. For |z|<=1: |u(z)|=|u(z)-u(z_0)|<=2max_{D_1*}|grad u|. For |z|<=7: |grad u(z)|<=2max_{D(z,1)*}|u|. So N_g<=log(4max_{D_8*}|u|/max_{D_1*}|u|)=N+log4. The Local Theorem gives n<=2.5(N+log4)<=C(1+N), and int_{Z_reg∩D_1}|k|ds<=C(1+N+n log(2+n)). QED.

## 5. GROWTH, NODAL LENGTH AND mu (chart centred at a zero)

Let p in Z; we work on D_39 in the chart Psi_p^h with the notation of Section 3, so u(0)=0. By [DF, 1.1] phi is not 0 on any open set, so u is not constant on any disc around 0. Let len:=H^1(Z∩D_32) (Euclidean length in the coordinate zeta).

**5.1 LEMMA D.** Let w be holomorphic in |z|<1 and continuous on |z|<=1. Suppose that 2nu>=0 points of |z|=1 divide the circle into arcs on which alternately Re w>=0 and Re w<=0 (nu=0: one of them on the whole circle). Then for 0<r<1/2: max_{|z|<=1/2}|w|<=6(9/r)^nu max_{|z|<=r}|w|.
Proof. Let e^{i t_j} be the points and T(t)=prod_{j<=2nu}sin((t-t_j)/2). T is real, 2pi-periodic and changes sign exactly at the t_j, so for one choice of the sign ±T Re w>=0 on the circle. For z=e^{it}, T=z^{-nu}p(z), p(z)=c prod(z-e^{i t_j}), |c|=4^{-nu}. Let F(z)=±z^{-nu}p(z)w(z)=sum_{k>=-nu}c_kz^k (0<|z|<1). Then Re F>=0 on |z|=1. The function F_1=sum_{k>=0}c_kz^k+sum_{k=1}^{nu}conj(c_{-k})z^k is holomorphic in |z|<1, continuous on |z|<=1, and has the same real part as F on |z|=1. So Re F_1>=0 and Caratheodory's inequality gives |c_k+conj(c_{-k})|<=2|c_0| for 1<=k<=nu, |c_k|<=2|c_0| for k>nu. Hence |c_k|<=3A for all k>=-nu, A:=max_{-nu<=j<=0}|c_j|. By Cauchy on |z|=r and r<1, A<=max_{|z|=r}|F|<=r^{-nu}4^{-nu}(1+r)^{2nu}max_{|z|<=r}|w|. On |z|=1/2: |p|>=4^{-2nu} and |pw|=|z^nu F|<=sum_{k>=-nu}|c_k|2^{-k-nu}<=6A. So |w|<=6·4^{2nu}A<=6(4(1+r)^2/r)^nu max_{|z|<=r}|w|, and 4(1+r)^2<9. QED.

**5.2 Growth <= nodal length.** By (3.1) there is a real v on D_40 with v_y=phi_0^2u_x, v_x=-phi_0^2u_y, v(0)=0. Let W:=phi+iv/phi_0. Then 2delbar W=((phi_0)_x+i(phi_0)_y)(u-iv/phi_0^2), i.e.
(5.1) delbar W=gam conj(W), gam:=delbar log phi_0, |gam|<=eps_0.
By the co-area formula there is R in (16,32) with #(Z∩{|zeta|=R})<=len/16. So Re W=phi has on this circle 2nu<=len/16 sign changes in the sense of Lemma D. Let om(xi)=R gam(R xi)conj(W(R xi))/W(R xi) (0 where W=0), so |om|<=32eps_0, and
F(xi)=(1/pi)int_{|y|<1}om(y)/(xi-y)dA(y), tau(xi)=F(xi)+conj(F(1/conj(xi))), |xi|<=1.
F is continuous, delbar F=om in |xi|<1, F is holomorphic in |xi|>1 with F(infinity)=0, |F|<=64eps_0. So delbar tau=om, tau is real on |xi|=1, |tau|<=128eps_0<=0.1. Therefore w(xi):=e^{-tau(xi)}W(R xi) is holomorphic in |xi|<1, continuous on |xi|<=1, and Re w has the sign of phi on |xi|=1. Lemma D with r=1/R (R/2>=8, log(9R)<6) gives
(5.2) log(max_{D_8*}|W|/max_{D_1*}|W|)<=0.2+log6+6nu<=C(1+len).
Since u(0)=v(0)=0, on D_1*: |phi|<=2max_{D_1*}|grad u|, |v/phi_0|<=8max_{D_1*}|grad u|, so
(5.3) max_{D_1*}|W|<=10max_{D_1*}|grad u|.
Interior estimates for (3.1) [GT 6.2]: max_{D_7*}|grad u|<=C max_{D_8*}|u|<=C max_{D_8*}|W|. As |g|=e^{-Re s}|grad u|, |s|<=0.1, we get
(5.4) N_g<=C(1+len).

**5.3 Critical points <= mu.** Let qq:=h^2q=rho_p^{-1}|grad_zeta phi|^2+(kappa^2/2)phi^2, LL:=log qq=L+2log h. From phi_0 grad u=grad phi-phi b, |b|<=eps_0<=kappa and 1/2<=phi_0,rho_p<=2: phi_0^2|grad u|^2<=2|grad phi|^2+2kappa^2phi^2<=4qq. So
(5.5) |grad u|^2<=16qq on D_39; qq<=8|grad u|^2 on Z.
By conformal invariance Delta_zeta LL=mu-C_3kappa^2rho_p dA<=mu as measures (mu transported to the chart).
For every t in [1,2] the circle |zeta|=t meets Z: otherwise u has a strict sign on it and, by the maximum principle for (3.1), also at 0. Since int_1^2 log^+(6/|x-t|)dt<=3.5 for all x>=0, there is t in [1,2] such that |zeta|=t contains no point of Sing and int_{D_8}log^+(6/||zeta|-t|)dmu(zeta)<=4mu(D_8). Let y in Z, |y|=t. Then D(y,6) lies in D_8 and |zeta-y|>=||zeta|-t|. Let M(f) be the mean of f over |zeta-y|=6. Jensen's formula gives
M(LL)-LL(y)<=(1/2pi)int_{D(y,6)}log(6/|zeta-y|)dmu<=(2/pi)mu(D_8),
M(log|g|^2)-log|g(y)|^2=2sum log(6/|a-y|) (zeros a of g in D(y,6)) >=2n log(3/2),
because zeros in D_2* have |a-y|<=4. By (5.5) and |s|<=0.1: log|g|^2<=LL+log16+0.2 and log|g(y)|^2>=LL(y)-log8-0.2. So 2n log(3/2)<=(2/pi)mu(D_8)+log128+0.4 and
(5.6) n<=7+mu(D_8).

**5.4 The gradient of L <= nodal length: int_{D_1}|grad_zeta LL|dA<=C(1+len).**
Proof. (kappa so small that C_3kappa^2<=1.) f:=LL+(C_3kappa^2/2)|zeta|^2 is subharmonic, since rho_p<=2; it is continuous with values in [-infinity,infinity). Let X:=max_{D_6*}f-max_{D_1*}f>=0. Interior estimates for Delta phi=-V phi [GT 3.9] give max_{D_6*}qq<=C max_{D_8*}|phi|^2<=C max_{D_8*}|W|^2; (5.5), (5.3) give max_{D_1*}qq>=c max_{D_1*}|W|^2. So X<=C(1+len) by (5.2).
Let y be a maximum point of f on D_1*, lam=Delta f. Jensen in D(y,5), contained in D_6: int_{D(y,5)}log(5/|zeta-y|)dlam<=2pi X, so lam(D_3*)<=2pi X/log(5/4)<=30X. Riesz decomposition in D_3: f=p-(1/2pi)int_{D_3}g_3(zeta,w)dlam(w), g_3=log|(9-zeta conj(w))/(3(zeta-w))|>=0, p the harmonic majorant. We have f<=p<=max_{D_6*}f. So p_1:=max_{D_6*}f-p>=0 is harmonic in D_3, p_1(y)<=X, and by Harnack p_1<=4X on D_1, |grad p|<=2p_1/(3-|zeta|)<=4X on D_1. For |zeta|<1, |grad_zeta g_3|<=1/|zeta-w|+1/2, so int_{D_1}|grad_zeta g_3(zeta,w)|dA(zeta)<=3pi. Hence int_{D_1}|grad f|dA<=CX, and |grad LL|<=|grad f|+1 on D_1. QED.

## 6. PROOF OF THEOREMS 1 AND 2

Z is not empty, as int_M phi=0. Let {y_j}, j in J, be a maximal h/2-separated subset of Z, Psi_j:=Psi_{y_j}^h. In the charts the metric lies between h^2|dzeta|^2/2 and 2h^2|dzeta|^2. Hence:
(i) {x: d(x,Z)<h/8} is covered by the Psi_j(D_1): such x has d(x,y_j)<5h/8<h/sqrt2 for some j.
(ii) The balls B(y_j,h/4) are disjoint, so |J|<=C_M h^{-2}<=C_M E, and every point of M lies in at most C_M of the sets Psi_j(D_39).
Let N_j, n_j, len_j be the quantities N_g, n, len for the chart Psi_j. By (ii), sum_j len_j<=C_M h^{-1}H^1(Z)<=C_M E^{1/2}H^1(Z). By (i), 3.4, the Local Theorem and (5.4),
(6.1) K_phi<=sum_j int_{Z_reg∩D_1}(|k_0|+1)ds<=C sum_j(1+N_j+n_j log(2+n_j))<=C_M(E+E^{1/2}H^1(Z))+C sum_j n_j log(2+n_j).

**Step 1.** (6.2) E^{1/2}int_M|grad L|dA<=C_M(E+E^{1/2}H^1(Z)).
Let d(x,Z)>=h/8. In the chart centred at x, phi has no zero in D_{1/12}, say phi>0 there. The Harnack inequality [GT 8.20] and interior estimates [GT 3.9, 4.6] for Delta phi+V phi=0 give |grad phi|+|Hess phi|<=C phi at 0. So |grad qq|<=C phi^2, qq>=(kappa^2/2)phi^2 at 0, i.e. |grad L|(x)<=C_M/h. These x contribute <=C_M E^{1/2}|M|/h<=C_M E. The other x are covered by (i), and by 5.4 int_{Psi_j(D_1)}|grad L|dA<=2h int_{D_1}|grad_zeta LL|dA_zeta<=C h(1+len_j). Multiply by E^{1/2} and sum over j.

**Step 2.** (6.3) sum_j n_j log(2+n_j)<=C_M(E+E^{1/2}int_M|grad L|dA).
Let DD_j:=Psi_j(D_8), contained in B*(y_j,12h). By (5.6), n_j log(2+n_j)<=C(1+mu(DD_j)^{3/2}). Let r_1=r_1(M)<=1 be such that for all y and r<=r_1 geodesic circles of radius r are smooth and |B(y,r)|<=4r^2. Put A_2:=max(32C_3,400C_3|M|/r_1^2); kappa is so small that 12h<=r_1.
If mu(B*(y_j,12h))<A_2E(12h)^2=144A_2kappa^2, then n_j log(2+n_j)<=C_M; all these j contribute <=C_M|J|<=C_M E.
For the other j ("heavy") let R_j:=sup{r in [12h,r_1]: mu(B*(y_j,r))>=A_2Er^2}. As mu(M)=C_3E|M|, R_j<=r_1/20. The function r->mu(B*(y_j,r)) is nondecreasing and right-continuous; so mu(B*(y_j,R_j))=A_2ER_j^2, and mu(B*(y_j,r))<A_2Er^2 for R_j<r<=r_1. For almost all r in (R_j,2R_j) the divergence theorem gives
int_{boundary of B(y_j,r)}|grad L|ds>=mu(B(y_j,r))-C_3E|B(y_j,r)|>=A_2ER_j^2-16C_3ER_j^2>=(A_2/2)ER_j^2, hence
(6.4) int_{B(y_j,2R_j)}|grad L|dA>=(A_2/2)ER_j^3.
Choose greedily, in the order of decreasing R_j, a disjoint subfamily B(y_{j'},2R_{j'}), j' in J', such that every heavy j has a j' in J' with R_{j'}>=R_j and B(y_j,2R_j)∩B(y_{j'},2R_{j'}) non-empty. Then DD_j is contained in B*(y_j,R_j), which is contained in B*(y_{j'},5R_{j'}), and R_{j'}<5R_{j'}<=r_1, so mu(B*(y_{j'},5R_{j'}))<=25A_2ER_{j'}^2. By the bounded overlap (ii), for the heavy j assigned to one j':
sum_j mu(DD_j)^{3/2}<=max_j mu(DD_j)^{1/2} sum_j mu(DD_j)<=C_M(25A_2ER_{j'}^2)^{3/2}<=C_M E^{1/2}(ER_{j'}^3)<=C_M E^{1/2}int_{B(y_{j'},2R_{j'})}|grad L|dA.
The balls B(y_{j'},2R_{j'}) are disjoint; summing over j' gives (6.3).

**THEOREM 1.** (6.1), (6.2), (6.3) give K_phi<=C_M(E+E^{1/2}H^1(Z)); S_phi<=C_M E is in Section 2. QED.

**THEOREM 2.** If M and its metric are real-analytic, [DF, Theorem 1.2] with n=2, N=Z, lambda=E gives H^1(Z)<=c_2E^{1/2}, c_2=c_2(M). By Theorem 1, K_phi<=C_M(1+c_2)E. QED.

## 7. CHECKS

**7.1 Numerical and computer-algebra checks** (not used in the proofs).

(a) *Theorem 3.* u=Re F-c, F'=prod(z-a_j)e^{P(z)}; K=integral of |Re(He^{i alpha})| along the contour lines in |z|<1; ratio:=K/(1+N+n log(2+n)). F was computed with 60-90 digits where not stated otherwise.
* random zeros, u(0)=0, n=10,20,40,80: K=30.9, 64.9, 145.4, 323.9; ratio 0.67, 0.63, 0.63, 0.63.
* lattice of zeros, n=9,25,49: ratio 0.72, 0.64, 0.65; the same with F' multiplied by e^{nz}: 0.29, 0.29, 0.30.
* nested zeros 2^{-j/2}e^{ij}, n=6,12,24: ratio 0.69, 0.69, 0.62; two clusters, n=10,20,40: 0.69, 0.66, 0.62.
* no zeros, F'=exp(Bz^2), B=10,20,40,80, u(0)=0: N=628, 1258, 2518, 5038 and K=24.2, 48.8, 98.7, 203.0. So K grows like N, not like N^2.
* F'=exp(random polynomial of degree 3, 5, 8): ratio <=0.015. One zero in the field e^{Bz}, B=20, 40, 80, 160 (double precision): K stays <=9.2.
* random search, 3000 polynomials with n<=9 (double precision): largest ratio 0.843 among the 2188 levels not through a critical point; the 12 largest values were recomputed on grids up to 4001^2 and did not change by more than 0.001. n/(2.5(N+log4))<=0.26 in all 3000 cases.
(b) *Global.* Flat torus, E=4pi^2m, m=5, 25, 65, 325, 1105, 5525, 27625, five types of coefficients (random, positive, all equal, one arc of frequencies, concentrated at a point): 0.06<=K_phi/E<=0.14, 0.33<=H^1(Z)/E^{1/2}<=0.39, no growth.
(c) *Lemmas.* (4.5): 20000 random configurations with arbitrary S, largest quotient 1.000000. Proposition P (Sigma=1, n<=256; random, clustered, Cantor-like, geometric): int Q/(1+n log(2+n)) between 12 and 26. Lemma P1: left side <=0.04 of the bound. Lemma P2: at most 2.9 log n (bound 13 log n). Lemma D: 9000 cases, no violation.
(d) *Identities.* (2.1) on the round sphere for harmonics of degree 2 and 3, (3.2) and (3.3) for a non-harmonic u: error <10^{-13}. (5.1): exact.
(e) *Artefacts I met and explained.* In double precision some ratios came out between 6 and 24 (clusters, nested zeros): there |F'| is far below the rounding error of F; with 90 digits the same kinds of configuration (for the nested zeros exactly the same one) give 0.62-0.69; the nested case was unchanged on a finer grid. A first test of (4.5) gave quotients >1, because sample points outside D_{3/2} violated |sigma'|<=Sigma; inside the hypotheses the maximum is 1. When the level passes exactly through a critical point the contour polygon has false corners at the crossing (even for n=1, where Z is two straight lines and K=0); outside 10 grid cells around the crossing the ratio was <=0.77 for all these levels on grid 501, and it settled at values <=0.80 in the extreme cases that I refined up to grid 4001.

**7.2 Re-reading as a hostile referee: what I checked.**
1. (4.5) is used for a FIXED set S_i on each disc; S(z) is never varied inside a disc.
2. Zeros of H, where arg H is undefined, are never in good discs (Lemma G). They lie in bad discs, which are cut out at a cost O(1) each, and the number of bad discs is paid by int Q.
3. (4.17) is uniform in delta: this needs the lower bound of |grad th|, the length of the level sets and the oscillation <2pi. All three are proved.
4. Zeros of g on or off Z are cut out; the cost is 2pi n in total.
5. beta is only bounded (it jumps at zeros of G), so del s is not bounded. Only its L^3 norm and its oscillation on zero-free discs are used.
6. In (4.9)-(4.13) only the disjointness of the B_i is used, no overlap bound for larger discs.
7. Proposition P with repeated points, clusters at many scales, S empty, n=0, n=1: all counts are over indices, the logarithmic sums telescope over all scales, no factor "number of scales" is lost.
8. Lemma D: nu=0, weak signs, the pole of F at 0 (only |z|=r and |z|=1/2 are used).
9. N may be of size E^{1/2} in some discs. The global proof never bounds N_j by E^{1/2}; it sums N_j against nodal length.
10. Step 2 needs only n log(2+n)<=C(1+mu^{3/2}). With the simple bound (1+N)^2, i.e. exponent 2 instead of 3/2, this step would fail; this is where the local theorem is essential.
11. Order of the constants: r_0, C_M, C_3, r_1, A_2 first; then kappa (40h<=2r_0, eps_0<=min(kappa,eps_1), C_3kappa^2<=1, 12h<=r_1); constants chosen later may depend on kappa=kappa(M). No circularity.
12. mu has atoms at Sing: R_j is defined with closed balls (right-continuity), the divergence theorem is used for almost every r, grad L is integrable.
13. n_j counts critical points of phi/phi_0, not of phi. This is harmless: only zeros of g enter, and at Sing the orders agree. Orientability of M is not needed (everything is local, mu and L are global).
14. [DF]: M compact, connected, without boundary, real-analytic metric: exactly the hypotheses of Theorem 2.
15. Examples: u=Re z^k has K=0; phi=sin(ax)sin(by) on a torus has K_phi=0 and S_phi of order E, so S_phi<=C_M E has the right order; a zero of order about E^{1/2} (spherical harmonics) gives n log n about E^{1/2}log E, far below E.
I found no gap. Not claimed: numerical values of the constants, and sharpness of the term n log(2+n).

## 8. VERDICTS

* **Theorem 1: RECONSTRUCTED** (true as stated; complete proof in Sections 2-6).
* **Theorem 2: RECONSTRUCTED** (true as stated; Theorem 1 plus the published upper bound H^1(Z)<=c_2E^{1/2}, Donnelly-Fefferman, Theorem 1.2).
* **Theorem 3: RECONSTRUCTED** (true as stated; complete proof in Section 4, end of proof in 4.10).
