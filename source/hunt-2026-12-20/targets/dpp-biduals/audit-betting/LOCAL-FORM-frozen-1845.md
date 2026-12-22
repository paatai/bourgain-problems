# LOCAL-FORM, target P035: a finite statement that is equivalent to the Dunford-Pettis property (DPP) of the biduals

Written by the constructor (AI), 22 Dec 2026, 17:11 UTC. Not refereed. Checked by the author only; not covered by the audit (`AUDIT.md`).
This file uses `CONSTRUCTOR.md` only through its Corollary: X^** has the DPP if and only if H has it (X, H as below).

NO CASE d >= 2 OF THE QUESTION IS DECIDED HERE. The result is a reformulation: the DPP of the bidual is the same as a quantitative form of Bourgain's theorem of 1984,
and this form speaks about finitely many functions in X and finitely many functionals in X^*.

Notation. d >= 1, k >= 1. The pairs (X, H) are

    (A(B_d), H^inf(B_d)),     (A(D^d), H^inf(D^d)),     (C^(k)(T^d), W^{k,inf}(T^d)).

X is an isometric subspace of H (norm in the third case: max over |a| <= k of the sup norms of the derivatives). B_E is the closed unit ball of E.
l_inf(N;E) is the space of bounded sequences in E. DPP of E: <x_i,y_i> -> 0 whenever x_i -> 0 weakly in E and y_i -> 0 weakly in E^*.

## 1. Moduli and the finite statement

A family F of finite subsets of N is called ADMISSIBLE if
 (1) A in F and B a subset of A imply B in F;
 (2) there is no infinite set M in N such that all finite subsets of M are in F.
A MODULUS is a sequence F = (F_m)_{m >= 1} of admissible families. Example: F_m = {A : |A| <= M(m)} with a function M : N -> N.

Let I be a subset of N and (z_i)_{i in I} a family in B_E. It is called F-NULL if for all m and all u in B_{E^*} every finite subset of {i in I : |<z_i,u>| > 1/m} belongs to F_m.

LEMMA 1. Let (z_i)_{i in N} be a sequence in B_E.
 (a) It is weakly null if and only if it is F-null for some modulus F.
 (b) Let D be a subset of B_{E^*} with ||z|| = sup_{u in D} |<z,u>| for all z in E, and let F be a modulus. If for all m and all u in D every finite subset of {i : |<z_i,u>| > 1/m} is in F_m, then (z_i) is weakly null.

Proof. (a) Let (z_i) be F-null and u in B_{E^*}. All finite subsets of {i : |<z_i,u>| > 1/m} are in F_m, so this set is finite by (2). Hence <z_i,u> -> 0.
Conversely let (z_i) be weakly null. Let F_m be the family of all finite A for which there is u in B_{E^*} with |<z_i,u>| >= 1/m for all i in A. (1) is clear. If all finite subsets of an infinite set M were in F_m,
take u_n for M cap {1,...,n}. A weak* cluster point u of (u_n) satisfies |<z_i,u>| >= 1/m for all i in M, a contradiction. By definition (z_i) is F-null.
(b) Let K be the weak* closure of D, a weak* compact set. Let u in K and S = {i : |<z_i,u>| > 1/m}. For a finite subset A of S there is u' in D with |<z_i,u'>| > 1/m for all i in A, so A is in F_m. By (2), S is finite.
So z_i -> 0 pointwise on K, and |z_i| <= 1 on K. By dominated convergence z_i -> 0 weakly in C(K). E is isometric to a subspace of C(K), so z_i -> 0 weakly in E. QED

DEFINITION. An (F,G,delta)-SYSTEM OF LENGTH N in E consists of x_1,...,x_N in B_E and y_1,...,y_N in B_{E^*} such that (x_i) is F-null in E, (y_i) is G-null in E^*, and |<x_i,y_i>| >= delta for i = 1,...,N.
Explicitly: {i <= N : |<x_i,u>| > 1/m} is in F_m for all u in B_{E^*}, and {i <= N : |<f,y_i>| > 1/m} is in G_m for all f in B_E. (Because N is finite and B_E is weak* dense in B_{E^**}, it is enough to test the y_i with f in B_E.)

PROPERTY (L)_E: for all moduli F, G and every delta > 0 there is a number N such that E contains no (F,G,delta)-system of length N.

THEOREM 2. For each of the pairs (X,H) above the following statements are equivalent.
  (i)   X^** has the DPP.
  (ii)  H has the DPP.
  (iii) l_inf(N;X) has the DPP.
  (iv)  l_inf(N;H) has the DPP.
  (v)   (L)_X.
  (vi)  (L)_H.

Bourgain's theorem (Studia Math. 77 (1984), Theorem 1) says that X and X^* have the DPP. Statement (iii) is the same for X with an additional parameter n in N, with no uniformity assumed in n. Statement (v) speaks only about finite sets in X and X^*.

## 2. Two steps that hold for every Banach space E

STEP 1. (L)_E implies that E^** has the DPP.
Proof. Suppose that E^** does not have the DPP. After normalization and passing to a subsequence there are weakly null sequences (x_i) in B_{E^**}, (y_i) in B_{E^***} and delta > 0 with |<x_i,y_i>| >= 4 delta for all i. By Lemma 1(a), (x_i) is F-null and (y_i) is G-null for some moduli F, G. Fix N.
The principle of local reflexivity for E^* gives a linear map T : span(y_1,...,y_N) -> E^* with ||T|| <= 2 and <x_i,Ty_j> = <x_i,y_j> for i, j <= N. The same principle for E gives a linear map S : span(x_1,...,x_N) -> E with ||S|| <= 2 and <Sx_i,Ty_j> = <x_i,Ty_j>.
Put x_i' = Sx_i/2 and y_i' = Ty_i/2. Then |<x_i',y_i'>| = |<x_i,y_i>|/4 >= delta. Let u be in B_{E^*}. The functional x -> <Sx,u>/2 on span(x_i) has norm <= 1. Let v in B_{E^***} be a Hahn-Banach extension. Then <x_i',u> = <x_i,v> for i <= N, so {i <= N : |<x_i',u>| > 1/m} is in F_m.
In the same way (y_i') is G-null. So for every N there is an (F,G,delta)-system of length N in E, and (L)_E fails. QED

STEP 2. If l_inf(N;E) has the DPP, then (L)_E holds.
Proof. Suppose that (L)_E fails. Then there are F, G, delta and for every N an (F,G,delta)-system (x_i^N, y_i^N)_{i <= N} in E. Let U be a free ultrafilter on N. For i in N put

    x_i in l_inf(N;E),   x_i(N) = x_i^N for N >= i,   x_i(N) = 0 for N < i;
    y_i in l_inf(N;E)^*,   <f,y_i> = lim_{N -> U} <f(N), y_i^N>.

All norms are <= 1, and |<x_i,y_i>| = lim_U |<x_i^N,y_i^N>| >= delta.
(x_i) is weakly null: use Lemma 1(b) with D = {f -> <f(N),u> : N in N, u in B_{E^*}}. For such a functional the set {i : |<x_i(N),u>| > 1/m} is contained in {1,...,N} and is in F_m.
(y_i) is weakly null: use Lemma 1(b) in the space l_inf(N;E)^* with D = unit ball of l_inf(N;E). Let ||f|| <= 1 and let A be a finite subset of {i : |<f,y_i>| > 1/m}. For U-almost all N we have N >= max A and |<f(N),y_i^N>| > 1/m for all i in A. Since ||f(N)|| <= 1, A is in G_m.
So l_inf(N;E) does not have the DPP. QED

## 3. The special spaces

LEMMA 3. l_inf(N;H) is isomorphic to a complemented subspace of H.
For H^inf(D^d) and H^inf(B_d) this is known, even with "isomorphic to H": P. Wojtaszczyk, On projections in spaces of bounded analytic functions with applications, Studia Math. 65 (1979), 147-173, Theorems 1.7 (disc), 3.2 (polydisc), 3.6 (ball) (read there; text in `refs/wojtaszczyk_sm65_text.txt`).
A short proof for these two cases is in Section 5. The proof for W^{k,inf}(T^d) is in Section 4.

LEMMA 4. There is a bounded linear map y -> y~ from l_inf(N;X)^* to l_inf(N;H)^* such that y~ is an extension of y.
Proof. For f in H and 0 < r < 1 let f_r(z) = f(rz) (ball, polydisc) or f_r = f * chi_{1-r} with a smooth approximate identity (chi_s) of positive functions with integral 1 (torus). Then f_r is in X, ||f_r|| <= ||f||, f -> f_r is linear, and ||f_r - f|| -> 0 as r -> 1 if f is in X.
Let R be the set of all functions r : N -> (0,1), directed by the pointwise order, and let V be an ultrafilter on R that contains all sets {r : r >= r_0}. Put <f,y~> = lim_{r -> V} <(f(n)_{r(n)})_n, y>.
This is linear in f and y and bounded by ||f|| ||y||. If all f(n) are in X and epsilon > 0, there is r_0 in R with ||f(n)_{s} - f(n)|| <= epsilon for all n and all s >= r_0(n). Hence <f,y~> = <f,y>. QED

PROOF OF THEOREM 2.
 (i) <=> (ii): Corollary in `CONSTRUCTOR.md`.
 (ii) => (iv): Lemma 3; the DPP passes to complemented subspaces and to isomorphic spaces.
 (iv) => (iii): let (x_i) be weakly null in l_inf(N;X) and (y_i) weakly null in l_inf(N;X)^*. Then (x_i) is weakly null in l_inf(N;H), (y_i~) is weakly null in l_inf(N;H)^* by Lemma 4, and <x_i,y_i> = <x_i,y_i~> -> 0.
 (iii) => (v): Step 2 for E = X.   (v) => (i): Step 1 for E = X.
 (iv) => (vi): Step 2 for E = H.   (vi) => (ii): by Step 1, H^** has the DPP, and then H has it (y in H^* acts on H^**, and this map H^* -> H^*** is weakly continuous). QED

## 4. Proof of Lemma 3 for W = W^{k,inf}(T^d)

Q = (0,1)^d, Q' = [1/4,3/4]^d. For a set S in R^d let W_0(S) be the space of all f in W^{k,inf}(R^d) with f = 0 outside S.
(a) There are m and bounded linear maps U : W -> W_0(Q')^m and R : W_0(Q)^m -> W with RUf = f. Indeed cover T^d by the interiors of cubes c_nu + Q', nu = 1,...,m, take a smooth partition of unity (chi_nu) with supp chi_nu in c_nu + Q', and put (Uf)_nu(u) = (chi_nu f)(c_nu + u) for u in Q, and R(h_nu) = sum_nu h_nu(. - c_nu).
(b) Take disjoint cubes Q_j = x_j + s_j Q in T^d, 0 < s_j <= 1, j in N. Define T_1 : l_inf(N; W_0(Q')) -> W by T_1 h = sum_j s_j^k h_j((. - x_j)/s_j). The summands have disjoint supports, and their derivatives of order a, |a| <= k, are s_j^{k-|a|} (d^a h_j)((. - x_j)/s_j). So the partial sums are bounded in W.
They converge pointwise to T_1 h, and the ball of W is closed under bounded pointwise convergence. So T_1 is bounded.
(c) Fix a ball b in Q \ Q'. For g in W^{k,inf}(Q) let Pg be the averaged Taylor polynomial of degree < k over b (Bramble-Hilbert, Dupont-Scott). It depends only on g restricted to b, and ||g - Pg||_{W^{k,inf}(Q)} <= C max_{|a| = k} ||d^a g||_{L^inf(Q)}. Let chi be in C_c^inf(Q) with chi = 1 on Q'. For f in W put
    f_j(u) = s_j^{-k} f(x_j + s_j u) (u in Q),     (S_1 f)_j = chi (f_j - P f_j).
The derivatives of order k of f_j are bounded by ||f||. So S_1 : W -> l_inf(N; W_0(Q)) is bounded.
(d) If f = T_1 h, then f_j = h_j on Q, P h_j = 0 because h_j = 0 on b, and chi h_j = h_j. So S_1 T_1 h = h.
Together: with U and R applied in each coordinate, and l_inf(N; W_0(Q')^m) identified with l_inf(N; W_0(Q')), we get maps l_inf(N;W) -> W -> l_inf(N;W) whose composition is R S_1 T_1 U = RU = id. QED

## 5. A short proof of Lemma 3 for H = H^inf(D^d), H^inf(B_d)

w = i(1-z_1)/(1+z_1) maps the disc onto the upper half plane, z_1 = (i-w)/(i+w). For t > 0 let delta_t be the automorphism w -> tw; on the polydisc z_2,...,z_d are fixed; on the ball use z'' = (z_2,...,z_d)/(1+z_1), the domain is {Im w > |z''|^2}, and delta_t : (w,z'') -> (tw, t^{1/2} z'').
e = 1 - z_1^2 = 4iw/(i+w)^2. Since |i+w|^2 >= 1+|w|^2, |e| <= 4 min(|w|,1/|w|) and |e| <= 2. So |e o delta_s| |e o delta_t| <= 16 min(s/t,t/s).
M = 100, t_j = M^j. T_0 h = sum_j (e h_j) o delta_{t_j} for h in l_inf(N;H); (S_0 f)_j = e (f o delta_{t_j}^{-1}). Then ||T_0|| <= 5, ||S_0|| <= 2, and (S_0 T_0 h)_j = e^2 h_j + E_j with ||E_j|| <= 2 * 16/(M-1) ||h|| = (32/99) ||h||.
Let rho be the rotation z_1 -> i z_1, e' = e o rho = 1 + z_1^2, so e + e' = 2. Put a = (e+3e')/8, a' = (e'+3e)/8. Then |a|, |a'| <= 1 and a e^2 + a' e'^2 = ((e+e')/2)^3 = 1.
For g in l_inf(N;H) let Tg = T_0 h with h_{2j-1} = g_j, h_{2j} = g_j o rho^{-1}, and (Sf)_j = a (S_0 f)_{2j-1} + a' ((S_0 f)_{2j} o rho). Then ||ST - id|| <= 64/99 < 1, and T (ST)^{-1} S is a projection of H onto the range of T, which is isomorphic to l_inf(N;H). QED

## 6. Special cases and remarks

6.1 Bounded cardinality. Let F_m = {A : |A| <= M(m)}. A sequence in B_E is F-null for some such modulus if and only if its Cesaro means tend to 0 uniformly over all subsets, that is, b(n) = sup_{|A| = n} ||(1/n) sum_{i in A} z_i|| -> 0.
(If n elements of A satisfy |<z_i,u>| > 1/m, then for at least n/4 of them one of the four numbers +-Re, +-Im of <z_i,u> is > 1/(2m); so b(ceil(n/4)) > 1/(2m), which bounds n. Conversely b(n) <= 1/m + M(m)/n.)
So Theorem 2 has the following necessary condition, which seems to be the natural first test. If X^** has the DPP, then

 (L0)  for every delta > 0 and every M : N -> N there is N such that there are no x_1,...,x_N in B_X, y_1,...,y_N in B_{X^*} with
       #{i : |<x_i,u>| > 1/m} <= M(m) for all u in B_{X^*},   #{i : |<f,y_i>| > 1/m} <= M(m) for all f in B_X,   |<x_i,y_i>| >= delta for all i.

By the proofs of Steps 1, 2 and Lemmas 3, 4, (L0) is equivalent to: <x_i,y_i> -> 0 for all sequences in X^**, X^*** whose Cesaro means tend to 0 uniformly over subsets. We do not know whether (L0) implies the DPP of X^**: a weakly null sequence may have only l_1-spreading models.

6.2 Finite grids. For X = C^(1)(T^d) the statement can be made completely finite. Let G_n = {0,1,...,n}^d and let Lip_0(G_n) be the space of functions on G_n that vanish at 0, with the Lipschitz norm for the Euclidean distance.
Then the statements of Theorem 2 for k = 1 are equivalent to: for all F, G, delta there is N such that for no n the space Lip_0(G_n) contains an (F,G,delta)-system of length N.
Sketch. (1) W^{1,inf}(T^d) and Lip_0([0,1]^d) are isomorphic to complemented subspaces of each other up to the constants (extension by reflection, partition of unity). (2) Multilinear interpolation I_n : Lip_0(G_n) -> Lip_0([0,n]^d) has norm <= C_d and restriction is a left inverse. So systems in Lip_0(G_n) give systems in Lip_0([0,1]^d), with delta and the moduli changed by constants.
(3) Conversely take a system x_i in C^1([0,1]^d), y_i in the dual, and extend the y_i to Lip_0([0,1]^d) as in Lemma 4. Let x_i^n be the restriction of x_i to the grid of mesh 1/n and y_i^n = y_i o I_n. Since x_i is in C^1, the gradients of its interpolations converge uniformly, so <x_i^n,y_i^n> -> <x_i,y_i> as n -> infinity.
If |<f,y_i^n>| > 1/m for some f in the unit ball of Lip_0(G_n) and all i in A, then |<g,y_i>| > 1/(C_d m) for g = I_n f/C_d in the unit ball of Lip_0([0,1]^d), so A belongs to the old family with index C_d m. (Not needed elsewhere.)

6.3 What is not claimed. No case d >= 2 of the DPP of X^**, no case of (L0). For d = 1 all statements of Theorem 2 are true: H^inf(D) by Bourgain (Acta Math. 152 (1984)), W^{k,inf}(T) is isomorphic to L^inf.

6.4 Credit. The method is standard (local reflexivity, ultraproducts). Lemma 3 for H^inf is due to Wojtaszczyk. We did not find Theorem 2 in the literature; the search was short.
