# P181 = Open Problem 4 of Bourgain-Brezis-Mironescu: positive answer for all data g in H^{1/2}

Curated by Paata Ivanisvili

Constructor: worker "fresh eyes scout" (scout-dispersive), 22 December 2026, begun 17:14 UTC. CLAIM until audited.

## 0. Statement

G in R^3 is a bounded domain with smooth boundary, |g| = 1 on dG, g in H^{1/2}(dG;S^1). For 0<eps<1
  e_eps(u) = |grad u|^2/2 + V_eps(u),  V_eps(u) = (1-|u|^2)^2/(4 eps^2),  E_eps(u;A) = int_A e_eps(u),
u_eps is ANY minimizer of E_eps(.;G) in H^1_g(G;R^2). w = harmonic extension of g, ||g||^2 := int_G |grad w|^2 (equivalent to the
squared H^{1/2} seminorm of g). d(x) = dist(x,dG).

**MAIN THEOREM.** There is a constant C_G that depends only on G such that for all g in H^{1/2}(dG;S^1), all eps in (0,1), all minimizers u_eps:
      int_G |grad |u_eps||^2 + int_G V_eps(u_eps) <= C_G (1 + ||g||^2).
In particular |u_eps| is bounded in H^1(G) as eps -> 0: OP 4 (Publ. Math. IHES 99 (2004), p. 101) has a positive answer.

It follows from two theorems, which have interest of their own.

**THEOREM B (weighted energy up to the boundary).** int_G e_eps(u_eps) / log(2 + d(x)/eps) dx <= C_G (1 + ||g||^2).

**THEOREM C (interior, minimizers).** There is an absolute constant C: if B_R in R^3, 0 < eps <= R/2, u in H^1(B_R;R^2), |u| <= 1, minimizes
E_eps(.;B_R) among all maps with the same trace on dB_R, then
      int_{B_{R/2}} V_eps(u) <= C E_eps(u;B_R) / log(R/eps).

(For all solutions Bethuel-Orlandi-Smets 2005, Theorem 1.1, have the right side times log(2 + E/(R log(R/eps))). They write on p. 323 that "it is
tempting to believe" that the logarithm can be removed "for suitable energy ranges". Theorem C removes it for minimizers.)

Sources.
[BBM] Bourgain-Brezis-Mironescu, Publ. Math. IHES 99 (2004) 1-115 (refereed).
[BOS] Bethuel-Orlandi-Smets, Ann. Sc. Norm. Super. Pisa Cl. Sci. (5) 4 (2005) 319-355 (refereed; open access, read: Sec. 1, 2, 4.3; copy in refs/).
  Used for N = 3, for any solution of -Delta u = eps^{-2} u(1-|u|^2) on B_1, k = log(1/eps):
  [BOS, Thm 1.1]  int_{B_{1/2}} V <= C_0 (E/k) log(2 + E/k).
  [BOS, Thm 1.5]  for 1<q<2: |grad u|_{L^q(B_{1/2})} <= C_q ( E/k + int_{B_1} |grad u| ). (No energy hypothesis; see (1.7) on p. 322.)
  [BOS, Prop 2.5] Theta(r) = r^{-1}E(u;B_r(x)) satisfies Theta'(r) >= (2/r^2) int_{B_r(x)} V. (Their (2.8), N=3.)
  [BOS, Thm 2.7]  (clearing-out) if B_r(x) in the domain, r >= eps, and {|u| <= 1-s0} meets B_{r/2}(x), then Theta(x,r) >= eta_0 log(r/eps).
  [BOS, Prop 2.3] if {|u| <= 1-s0} does not meet B_r(x), r >= eps, dist(x, boundary) > sqrt(eps), Theta(x,r) <= (r/eps)^{a0}, then
                  sup_{B_{r/2}(x)} V <= C (eps^2/r^4)(1+Theta(x,r))^2.
  Here s0, eta_0, a0 are absolute constants.
[OP4] the earlier paper of this project (paper/bbm_op4, audited): int_G |grad|u||^2 <= 3 int_G |grad w|^2 + C_G int_G V_eps(u) for every solution
  in H^1_g with |u| <= 1. (Proof: test the equation with (1-|u|^2)u, H^2 regularity, Gagliardo-Nirenberg.) It is Claim A of targets/bbm-op4/CONSTRUCTOR.md.

Facts on minimizers used without comment: |u_eps| <= 1 (truncation), u_eps is smooth in G, |grad u_eps| <= C/eps at distance >= eps from dG,
the restriction to a subdomain minimizes for its own trace.

Conventions. C = constants that depend only on G (absolute in Part II). T = log(1/eps). It is enough to treat eps <= eps_G, because
E_eps(u_eps) <= C(1+||g||^2)(1+T) by (2.4) below.
h_0 = h_0(G): d is smooth in {0 <= d <= h_0}, nu = grad d, |nu| = 1. S_h = {d = h}, G_h = {0 < d < h}. Coordinates (y,z), y in dG, z = d(x);
metric and volume at height z agree with those at height z' up to factors 1 + O(|z-z'|) (z,z' <= h_0). grad_tau = tangential gradient on S_z.

---------------------------------------------------------------------------------------------------------------------------
# PART I. The boundary layer (proof of Theorem B)

## Step 1. The two halves of the energy on S_h

u = u_eps, X(h) = E_eps(u;G_h), E = E_eps(u;G). For 0<h<h_0:
 (1.1) int_{S_h} |d_nu u|^2 <= X'(h) + C E,   int_{S_h} |grad_tau u|^2 <= X'(h) + C E.
Proof. T_ij = e_eps(u) delta_ij - d_i u . d_j u is divergence free in G (equation). With T(h) := int_{S_h} T_ij nu_i nu_j
 = int_{S_h} ( |grad_tau u|^2/2 - |d_nu u|^2/2 + V ) and 0<h<h'<h_0: T(h') - T(h) = int_{h<d<h'} T_ij d_i nu_j, and |T_ij d_i nu_j| <= C e_eps(u).
So |T(h) - T(h')| <= CE. Some h' in (h_0/2,h_0) has |T(h')| <= int_{S_h'} e_eps(u) <= 2E/h_0. So |T(h)| <= CE for all h in (0,h_0).
Now X'(h) = int_{S_h} e_eps(u), and  int_{S_h}|d_nu u|^2 = X'(h) - T(h),  int_{S_h}(|grad_tau u|^2 + 2V) = X'(h) + T(h). QED

## Step 2. A comparison map v_0 with the right trace

|w| <= 1, |grad w| <= C/d.
Lemma 2.1.  int_{ {|w|<1/2} } d^{-2} dx <= C (1 + ||g||^2).
Proof. On {d >= h_0} the integrand is bounded. For d < h_0: for a.e. y the function z -> w(y,z) is absolutely continuous with limit g(y) at z=0. Let r(y)
be the infimum of the z < h_0 with |w(y,z)| < 1/2 (if there is one). Then 1/2 <= int_0^{r(y)} |d_z w| dz <= r(y)^{1/2} (int_0^{h_0} |d_z w|^2 dz)^{1/2}, so
int_{|w(y,.)|<1/2} z^{-2} dz <= 1/r(y) <= 4 int_0^{h_0} |d_z w|^2 dz. Integrate in y. QED

For a in D_{1/4} let pi_a(zeta) in S^1 be the point in which the ray from a through zeta leaves the unit disc D; |D pi_a(zeta)| <= C/|zeta-a| for |zeta|<=1.
kap(x) = min(1/8, eps/d(x)). v_a := pi_a(w) where |w-a| >= kap, v_a := (|w-a|/kap) pi_a(w) where |w-a| < kap.
v_a is locally Lipschitz in G, |v_a| <= 1. Near dG (d < 8 eps) kap = 1/8 and v_a = Lip(w) with a Lipschitz map Lip that is the identity on S^1; so
v_a in H^1 has the trace g.
Energy density. Where |w-a| >= kap: e(v_a) <= C|grad w|^2/|w-a|^2. Where |w-a| < kap (then |w| < 3/8): |grad v_a| <= C|grad w|/kap + |grad kap|/kap, with
|grad kap| <= eps/d^2 = kap/d where d > 8 eps, and 0 elsewhere; and V(v_a) <= 1/(4 eps^2). The measure of the a with |w(x)-a| < kap is <= pi kap^2 and
kap^2/eps^2 <= d^{-2}. Averaging over a in D_{1/4}, for each x:
 (2.2) avg_a e_eps(v_a)(x) <= C|grad w|^2 + C 1_{|w|<1/2} ( |grad w|^2 (1+log^+(d/eps)) + d^{-2} ) <= C|grad w|^2 + C 1_{|w|<1/2} d^{-2} log(2+d/eps).
Multiply by 1/log(2+d/eps), integrate, use Lemma 2.1: some a (fixed from now on; v_0 := v_a) satisfies
 (2.3) int_G e_eps(v_0)/log(2+d/eps) dx <= C(1+||g||^2),  hence
 (2.4) E <= E_eps(v_0;G) <= C(1+||g||^2) T        (eps <= eps_G).
Write K := 1+||g||^2, Y(h) := E_eps(v_0;G_h). With s = log(h/eps), Fubini in (2.3) gives, for every s_* >= 1 and s_1 <= T/2,
 (2.5) int_{s_*}^{s_1} Y(eps e^s) s^{-2} ds <= int_G e_eps(v_0) / max(s_*, log(d/eps)) dx <= C K.

## Step 3. A competitor in G_h

### 3.1 The density
Let F be a function on [0,2pi], 0 in neighbourhoods of 0 and 2pi, with int_0^{2pi} F^2 = pi. Write a in D as a = 1 + s(e^{i phi} - 1), 0<s<1, 0<phi<2pi
(e^{i phi} = exit point of the ray from 1 through a). This is a diffeomorphism onto D with da = s(1-cos phi) ds dphi. Let sig be a Lipschitz probability
density on (0,1) with support in (1-2th, 1-th), th>0 small, and define the probability density
   rho(a) = sig(s) F(phi)^2 / (pi s (1-cos phi)).
rho is Lipschitz with compact support in D (F Lipschitz). For zeta in closed D minus {1} write zeta = 1 + s'(e^{i phi'}-1), s' in (0,1]. Then
 I_1(zeta) := int_0^1 rho(1+s(zeta-1)) |zeta-1|^2 ds = s' int_0^{s'} 2 sig(s) F(phi')^2/(pi s) ds       <= (1-2th)^{-1} (2/pi) F(phi')^2,
 I_2(zeta) := int_0^1 rho(1+s(zeta-1)) s^2 ds = s'^{-3} int_0^{s'} sig(s) s F(phi')^2/(pi(1-cos phi')) ds <= (1-2th)^{-3} F(phi')^2/(pi(1-cos phi')),
and both vanish if s' <= 1-2th. If s' > 1-2th then |zeta - e^{i phi'}| <= 4th, so |zeta| >= 1-4th and |arg zeta - phi'| <= 8th. So with
F_1(phi) := max{F(phi'): |phi'-phi| <= 8th} (F_1 vanishes near 0 and 2pi for small th, and has the same Lipschitz constant as F):
 (3.1) I_1(zeta) <= (1+O(th)) (2/pi) F_1(arg zeta)^2 1_{|zeta| >= 1-4th},   I_2(zeta) <= (1+O(th)) F_1(arg zeta)^2/(pi(1-cos arg zeta)) 1_{|zeta|>=1-4th}.

### 3.2 The projections
For a in supp rho let Pi_a(zeta) = (zeta-a)(1-conj(a)zeta)/|(zeta-a)(1-conj(a)zeta)|. For |zeta|=1, (zeta-a)(1-conj(a)zeta) = zeta|1-conj(a)zeta|^2, so Pi_a = id on
S^1. Pi_a is the product of (zeta-a)/|zeta-a| with a map into S^1 whose derivative is bounded (in terms of supp rho). Pi_a^{kap}(zeta) := min(1,|zeta-a|/kap) Pi_a(zeta), 0<kap< dist(supp rho,S^1)/2. Then |Pi_a^{kap}(zeta)-zeta| <= C(1-|zeta|) for |zeta|<=1
(Lipschitz near S^1, trivial elsewhere).
Lemma 3.2. For W in H^1 with |W| <= 1:  int rho(a) (1/2)|grad(Pi_a(W))|^2 1_{|W-a|>=kap} da <= (pi/2) rho(W) |grad W|^2 log(1/kap) + C|grad W|^2 pointwise.
Proof. |grad(Pi_a(W))|^2 <= |grad theta_a(W)|^2 + C|grad W|^2(1+|W-a|^{-1}), theta_a = arg(.-a). In polar coordinates a = W - r e^{i beta} the mean over beta
of |grad theta_a(W)|^2 is |grad W|^2/(2 r^2). So int rho(a)|grad theta_a(W)|^2 1_{|W-a|>=kap} da <= int_kap^2 (dr/r) ( pi rho(W)|grad W|^2 + C r |grad W|^2 ). QED

### 3.3 The comparison
C_* >= 10 is a large constant, C_* eps <= h <= h_2 (small). k_h := log(h/eps). U := u conj(v_0) in H^1(G), |U|<=1, trace 1. U_h(y) := U(y,h),
 m(h) := int_{S_h}|U-1|^2,  D(h) := int_{S_h}|grad_tau U|^2.
In {0<z<h-eps}: W(y,z) := 1 + (z/(h-eps)) (U_h(y) - 1),  u~ := Pi_a^{kap}(W) v_0, kap := eps/h.
In {h-eps<z<h}, lam = (z-h+eps)/eps:  u~ := [(1-lam) Pi_a^{kap}(U_h(y)) + lam U_h(y)] v_0(y,z) + lam ( u(y,h) - U_h(y) v_0(y,h) ).
u~ is continuous across z = h-eps, equals u on S_h, and has the trace g on dG (W -> 1 uniformly as z -> 0). So E_eps(u;G_h) <= E_eps(u~;G_h).

(i) Layer h-eps<z<h. U_h v_0 = u|v_0|^2 on S_h, so |u - U_h v_0| <= 1-|v_0|^2; |Pi(U_h)-U_h| <= C(1-|U_h|) <= C(1-|u|)+C(1-|v_0|). Hence
|d_z u~|^2 <= C|grad v_0(y,z)|^2 + C(V(u)+V(v_0))(y,h). |grad_tau u~|^2 <= C( |grad_tau Pi_a^kap(U_h)|^2 + |grad_tau U_h|^2 + |grad v_0(y,z)|^2 + (|grad u|^2+|grad v_0|^2)(y,h) ).
| |u~| - 1 | <= C(1-|U_h(y)|) + (1-|v_0(y,z)|) + 2(1-|v_0(y,h)|), so V(u~) <= C (V(u)+V(v_0))(y,h) + C V(v_0)(y,z)   [(1-|b|)^2/eps^2 <= 4V(b) for |b|<=1].
Average over a: int rho |grad_tau Pi_a^kap(U_h)|^2 da <= C(1+k_h)|grad_tau U_h|^2, and eps(1+k_h) <= Ch. Total average cost of the layer:
     <= C eps int_{S_h} (e(u)+e(v_0)) + C Y(h) + C h D(h).
(ii) z<h-eps. |grad u~|^2 <= (1+dl)|grad Pi_a^kap(W)|^2 + C_dl |grad v_0|^2, V(u~) <= 2V(Pi_a^kap(W))+2V(v_0). In the core |W-a|<kap: |grad Pi_a^kap(W)| <= C|grad W|/kap,
V <= 1/(4eps^2), the a-measure is <= C kap^2, and kap^2/eps^2 = h^{-2}. A core at x forces |W-1| >= c, so |U_h(y)-1| >= c; so the core terms cost on average
<= C int |grad W|^2 + C h h^{-2} |{y: |U_h-1|>=c}| <= C int|grad W|^2 + C m(h)/h. Also int_{z<h-eps}|grad W|^2 <= C(m(h)/h + h D(h)). With Lemma 3.2 and (3.1),
since |d_z W|^2 = |U_h-1|^2/(h-eps)^2 and |grad_tau W|^2 <= (1+Ch)(z/(h-eps))^2|grad_tau U_h|^2, and 2(1-cos phi) = 4 sin^2(phi/2):

 (3.2) X(h) <= (1+dl') k_h { (1/h) int_{S_h^*} F_1(phi)^2 + h int_{S_h^*} F_1(phi)^2/(4 sin^2(phi/2)) |grad_tau U|^2 }
             + C (m(h)/h + h D(h)) + C Y(h) + C eps int_{S_h}(e(u)+e(v_0)),
      phi = arg U,  S_h^* = S_h cap {|U| >= 1-4th},  dl' = small if dl, th, 1/C_*, h_2 are small. C depends on dl, th, F, not on C_*.

## Step 4. Hardy's inequality

z_0 := C_* eps, z_0 < h_1 <= h_2. Divide (3.2) by k_h h and integrate over (z_0,h_1).

(4a) The terms without k_h. For a.e. y Hardy's inequality for U(y,.)-1 (zero at z=0) gives int_0^{h_1} |U-1|^2 z^{-2} dz <= 4 int_0^{h_1}|d_z U|^2 dz. As k_h >= log C_*,
   int_{z_0}^{h_1} (m/h + h D)/(k_h h) dh <= (C/log C_*) int_{G_{h_1}} |grad U|^2 <= (C/log C_*) (X(h_1)+Y(h_1)),
   and int_{z_0}^{h_1} eps/(k_h h) int_{S_h}(e(u)+e(v_0)) dh <= (C/C_*)(X(h_1)+Y(h_1)).      (|grad U| <= |grad u| + |grad v_0|.)

(4b) The first main term. Fix y; U(y,.) is locally Lipschitz on [z_0,h_1]. Kset := {z in [z_0,h_1]: |U(y,z)| >= 1-4th} is closed. f := F_1(arg U(y,.)) on Kset, extended to
[z_0,h_1]: linear interpolation on the components of the complement with both ends in Kset, constant on a component that contains z_0 or h_1 (f := 0 if Kset is empty).
On a component J=(al,be): int_J V(U) >= c|J|/eps^2, so  |f(be)-f(al)| <= C int_J|d_z U| <= C|J|^{1/2}(int_J|d_zU|^2)^{1/2} <= C eps int_J (|d_z U|^2+V(U)).
f is absolutely continuous, and a.e. on Kset |f'| <= sup|F_1'| (1-4th)^{-1} |d_z U|. Integration by parts:
 I := int_{z_0}^{h_1} f^2 z^{-2} dz <= f(z_0)^2/z_0 + 2 int |f||f'| z^{-1} dz <= a_0 + 2 I^{1/2} P^{1/2},
 P := int_{Kset} |f'|^2 dz,   a_0 := f(z_0)^2/z_0 + (C eps/z_0) int_{z_0}^{h_1} (|d_z U|^2+V(U)) dz         (on J use |f|<=C, 1/z <= 1/z_0).
So I^{1/2} <= P^{1/2} + (P+a_0)^{1/2} and I <= 4P + 2a_0. Also f(z_0)^2 <= C|U(y,z_0)-1|^2: if z_0 in Kset because F_1 vanishes near 0 and 2pi, otherwise because
|U(y,z_0)| < 1-4th. And |U(y,z_0)-1|^2 <= z_0 int_0^{z_0}|d_zU|^2 dz. With V(U) <= 2V(u)+2V(v_0), integrating in y:
   int_{z_0}^{h_1} h^{-2} int_{S_h^*} F_1(phi)^2 dh <= (1+C h_1)(1-4th)^{-2} 4 sup|F_1'|^2 int_{G_{h_1}} |d_nu U|^2 + C(X(z_0)+Y(z_0)) + (C/C_*)(X(h_1)+Y(h_1)).

(4c) The second main term is <= sup_phi F_1^2/(4 sin^2(phi/2)) int_{G_{h_1}}|grad_tau U|^2.

(4d) By (1.1), integrated over (0,h_1): int_{G_{h_1}}|d_nu U|^2 and int_{G_{h_1}}|grad_tau U|^2 are both <= (1+dl)(X(h_1) + C E h_1) + C_dl Y(h_1).

(4e) The constant. Take F(phi) = al (min(phi,2pi-phi) - eta)_+ with small eta>0 and al fixed by int F^2 = pi. For eta -> 0: al^2 = 3/(2 pi^2), and on (0,pi]
phi^2/(4 sin^2(phi/2)) is increasing with value pi^2/4 at pi. So  4 sup|F'|^2 + sup F^2/(4 sin^2(phi/2)) -> 6/pi^2 + 3/8 = 0.98293... < 1.
(Not needed: F = min(al phi, 2 be sin(phi/2)) on [0,pi], F(2pi-phi)=F(phi), with al = 0.398, be = 0.553 gives 0.940; code/optF.py. For the tent take eta <= 0.005: constant <= 0.9865.)
Fix eta, then th, dl, then C_*, then h_2, so that all together, with Z(h_1) := int_{z_0}^{h_1} X(h)/(k_h h) dh and one q < 1 (say q = 0.99):

 (4.1) Z(h_1) <= q X(h_1) + C X(z_0) + C E h_1 + C ( Y(h_1) + int_{z_0}^{h_1} Y(h)/(k_h h) dh )        for z_0 < h_1 <= h_2.

## Step 5. The differential inequality

s := log(h/eps), s_* := log C_*, T' := T/2 (h = sqrt(eps)). Write X(s), Y(s), Z(s) = int_{s_*}^s X/s' ds'. X is nondecreasing, X = s Z'(s). (4.1) reads
 Z(s) <= q s Z'(s) + Err(s),  Err(s) = C_1 X(s_*) + C E eps e^s + C Yb(s),  Yb(s) = Y(s) + int_{s_*}^s Y/s' ds',   s_* < s <= T'.
c := 1/q > 1. (Z s^{-c})' >= -c s^{-c-1} Err(s), so
 (5.1) Z(s) <= (s/T')^c Z(T') + c s^c int_s^{T'} r^{-c-1} Err(r) dr.
Data: by (2.5) and Fubini int_{s_*}^{T'} Yb(s) s^{-2} ds <= 2 int_{s_*}^{T'} Y s^{-2} ds <= CK; E eps e^s <= CKT sqrt(eps) for s <= T'. By (4.1) at s=T' and X, Y <= CKT,
int_{s_*}^{T'} Y/s ds <= T' int Y s^{-2} ds: Z(T') <= CKT.
(a) X(s_*) <= CK. Take s_1 := s_* exp(2 c' ) with a constant c' >= C_1 to be chosen; X(s_*) log(s_1/s_*) <= Z(s_1). In (5.1) the term C_1X(s_*) contributes <= C_1 X(s_*). So
2c' X(s_*) <= C_1 X(s_*) + C (s_1/T')^c KT + C s_1^c (KT sqrt(eps) + K) <= C_1 X(s_*) + C K (c>1, s_1 a constant), and c' = C_1 gives X(s_*) <= CK.
(b) int_{s_*}^{T'} X s^{-2} ds = int Z'/s ds <= Z(T')/T' + int_{s_*}^{T'} Z s^{-2} ds. By (5.1), int_{s_*}^{T'} s^{c-2} ds <= T'^{c-1}/(c-1) and Fubini,
int_{s_*}^{T'} Z s^{-2} ds <= Z(T')/((c-1)T') + (c/(c-1)) int_{s_*}^{T'} Err(r) r^{-2} dr <= CK.
So int_{s_*}^{T'} X s^{-2} ds <= CK. By Fubini this integral is int_{G_{sqrt(eps)}} e(u) [ 1/max(s_*, log(d/eps)) - 1/T' ] dx. So
 int_{G_sqrt(eps)} e(u)/log(2+d/eps) dx <= C ( int_{s_*}^{T'} X s^{-2} ds + X(T')/T' ) <= CK. For d >= sqrt(eps) the weight is <= 2/T, and E <= CKT. This proves Theorem B. QED

---------------------------------------------------------------------------------------------------------------------------
# PART II. The interior estimate for minimizers (proof of Theorem C)

By scaling (u(Rx), eps/R) take R = 1; k := log(1/eps) >= log 2, E := E_eps(u;B_1), e = e_eps(u), V = V_eps(u). C = absolute constants. For eps >= eps_0 (absolute) the theorem is
trivial, because V <= e. So eps <= eps_0 with eps_0 as small as needed. u is a smooth solution in the open ball, |u| <= 1, |grad u| <= C/eps in B_{1-eps}.
Theta(x,r) := r^{-1} E_eps(u;B_r(x)), nondecreasing in r [BOS, Prop 2.5].  L(x,r) := r^{-2} int_{B_r(x)}|grad u|.  By Cauchy-Schwarz L(x,r) <= C Theta(x,r)^{1/2}.

## Step 6. Upper bound by the trace on a sphere (uses minimality)

A(x,r) := min{ int_{B_r(x)}|grad W|^2 : W = u on dB_r(x) } (harmonic extension).
Lemma 6. If the closed ball B_r(x) is in B_1 and r >= 4 eps, then  E_eps(u;B_r(x)) <= C (1+log(r/eps)) A(x,r) + C eps int_{dB_r(x)} e.
Proof. x = 0, f := u on dB_r, W_1 := harmonic extension of f, r' := r-eps, W(y) := W_1(r y/r') on B_{r'}; |W| <= 1, |grad W| <= C/d with d := r'-|y|, int|grad W|^2 <= A := A(0,r).
For a in D_{1/4}: w_a := min(1,|W-a|/kap) pi_a(W), kap := min(1/8, eps/d). As in Step 2 the average over a of the energy density of w_a is
   <= C(1+log(r/eps)) |grad W|^2 + C 1_{|W|<1/2} min(eps^{-2}, d^{-2}).
Claim: int_{|W|<1/2} min(eps^{-2},d^{-2}) <= C A + C eps int_{dB_r} V(f). Rays y = t th:
 - th with |f(r th)| < 3/4: these rays contribute <= (2/eps) r^2 |{th}|, and V(f) >= c eps^{-2} there: total <= C eps int V(f).
 - th with |f(r th)| >= 3/4, part d <= r'/2: if d_0 is the first d in (0,r'/2] with |W| < 1/2, then 1/4 <= d_0^{1/2}(int_0^{r'/2}|d_r W|^2 dd)^{1/2}, and the contribution is
   <= r^2/d_0 <= 16 r^2 int_0^{r'/2}|d_rW|^2 dd <= C int |d_r W|^2 t^2 dt (t >= r'/2). Total <= CA.
 - |y| < r'/2: contribution <= C r, and 0 if |W| >= 1/2 there. Suppose |W(y_0)| < 1/2 for some |y_0| < r'/2 and A <= c_0 r. There is b with int_{dB_r}|f-b|^2 <= C r A and
   |W-b| <= C(A/r)^{1/2} <= 1/8 on B_{r'/2}; so |b| < 5/8, |f-b| >= 1/8 where |f| >= 3/4, so |{|f|>=3/4}| <= C c_0 r^2 <= |dB_r|/2 and eps int V(f) >= c r^2/eps >= c r.
   If A > c_0 r nothing is to be shown.
Choose a with E(w_a;B_{r'}) <= C(1+log(r/eps))A + C eps int_{dB_r}V(f). The trace of w_a on dB_{r'} is P(f(r.)), P := min(1,8|.-a|)pi_a, a Lipschitz map that is the identity on S^1;
|P(f)-f| <= C(1-|f|). In r' < |y| < r interpolate linearly in |y| between P(f(r th)) and f(r th); this costs <= C eps int_{dB_r}(|grad_tau f|^2 + V(f)). The map is admissible. QED

Lemma 7. For 1<p<2:  A(x,r) <= C_p r ( r^{p-2} int_{dB_r(x)} |grad u|^p )^{1/p}.
Proof. r = 1, f = u on S^2, |f| <= 1. f_s(th), 0<s<=1/2: average of f with a smooth rotation invariant kernel supported in the cap of radius s. With the Hardy-Littlewood maximal function
M of |grad f| on S^2, |d_s f_s|+|grad f_s| <= C min(1/s, M(th)) (Poincare in caps, |f|<=1). W((1-s)th) := f_s(th), and W(t th) := b + 2t(f_{1/2}(th)-b) for t<1/2, b = mean of f_{1/2}. Then
int|grad W|^2 <= C int_{S^2} int_0^{1/2} min(1/s,M)^2 ds dth + C min(1, int|grad f|)^2 <= C int_{S^2} M + C int |grad f| <= C_p |grad f|_{L^p(S^2)}. QED
(p>1 is needed: W^{1,1} cap L^infty is not contained in H^{1/2} in dimension 2.)

Lemma 8. E_eps(u;B_{7/8}) <= C k^2.
Proof. F(r) := E_eps(u;B_r), 7/8<r<15/16. Lemmas 6, 7 and Hoelder: F(r) <= C k F'(r)^{1/2} + C eps F'(r). So for a.e. r: F' >= c F^2/k^2 or F' >= c F/eps. If the second holds on a set of
measure >= 1/32, then F(7/8) <= e^{-c/(32 eps)} F(15/16) <= e^{-c/(32 eps)} C eps^{-2} <= 1. Otherwise the first holds on a set of measure >= 1/32 and 1/F(7/8) >= c/(32 k^2). QED

## Step 7. Strata of the vorticity set

rho_a := eps^{1/4}, rho_b := eps^{1/8}. V_0 := {|u| <= 1-s0}. S := {x in B_{1/2}: dist(x,V_0) < rho_a/2}. N(x,r) := Theta(x,r)/k.

(7.1) int_{B_{1/2} minus S} V <= C E/k. If E < eps^{1/2} k this is [BOS, Thm 1.1] (then Theorem C holds at once). Let E >= eps^{1/2}k. For x in B_{1/2} minus S, [BOS, Prop 2.3] with r = rho_a/2
applies, because Theta(x,r) <= C k^2 <= (r/eps)^{a0} by monotonicity and Lemma 8: V(x) <= C eps^2 rho_a^{-4}(1+Ck^2)^2 = C eps (1+Ck^2)^2 <= eps^{1/2} <= E/k.

(7.2) For x in S and rho_a <= r <= 3/8:  eta_1 <= N(x,r) <= C k, eta_1 := 3 eta_0/4. (Clearing-out at r = rho_a: Theta >= eta_0 log(rho_a/eps) = 3 eta_0 k/4. Monotonicity. Lemma 8.)

S_m := {x in S: 2^m eta_1 <= N(x,rho_b) < 2^{m+1} eta_1}, m = 0,1,2,...;  S = union of the S_m.  nu_m := E_eps(u; {y: dist(y,S_m) < 2 rho_b}).

(7.3) int_{S_m} V <= C (m+1)/k nu_m.   (This is the argument of [BOS, Prop 2.4], on the scales between eps^{1/4} and eps^{1/8}.) For x in S_m, int_{rho_a}^{rho_b} (r Theta'/Theta) dr/r =
log(Theta(x,rho_b)/Theta(x,rho_a)) <= (m+1) log 2, and int dr/r = k/8. So some r = r(x) in (rho_a,rho_b) has r Theta'(r) <= (8(m+1)log 2/k) Theta(r), and with
r Theta' >= (2/r) int_{B_r(x)}V:  int_{B_r(x)} V <= (4(m+1) log 2/k) E_eps(u;B_r(x)). Besicovitch's covering theorem gives (7.3).

So Theorem C follows from

 **(7.4)  nu_m <= C 2^{-m} E  for all m >= 0:**    int_{B_{1/2}}V <= C E/k + sum_m C (m+1) 2^{-m} E/k <= C E/k.

(Meaning: many vortex lines that stay together repel each other. N lines at mutual distance < eps^{1/8} have energy about N k per length in the tube and N^2 k per length outside of it.)

## Step 8. Proof of (7.4)

Scales rho_j := 2^{-j}/200, j = 0,...,J, J := largest j with rho_j >= C_3 k rho_b. For eps small J+1 >= k/8.
Fix exponents 1<p<q<2 (say p=5/4, q=3/2). A_3 >= 1 is an absolute constant with log A_3 >= 20 log 4.
For x in S call j REGULAR for x if
 (R1) N(x,16 rho_j) <= 2 N(x,rho_j), and
 (R2) L(x,4rho_j) <= N(x,rho_j)  or  L(x,8rho_j) <= A_3 L(x,4rho_j).

(8.1) For every x in S at least 0.8(J+1) >= k/10 of the j in {0..J} are regular.
 (R1) fails at most 4 log(Ck/eta_1)/log 2 times, since sum_j log(N(x,16rho_j)/N(x,rho_j)) <= 4 log( N(x,16rho_0)/N(x,rho_J) ) (telescoping, monotone) and (7.2).
 (R2): l_j := log L(x,4rho_j), l_{j-1} = log L(x,8rho_j). Always l_{j-1}-l_j >= -log 4. If (R2) fails, l_{j-1}-l_j > log A_3 and l_j > log N(x,rho_j) >= log eta_1. Let (R2) fail b times,
 the last time at j'. Summing over 0<=j<=j': log(Ck) >= l_{-1} >= l_{j'} + b log A_3 - (J+1) log 4 >= log eta_1 + b log A_3 - (J+1)log 4 (L <= C Theta^{1/2} <= Ck). So b <= (J+1)/20 + log(Ck/eta_1)/log A_3.

LEMMA 9 (energy at distance about rho from the stratum). There are absolute constants c_1>0, c_d in (0,1), C_3 such that: let x in S_m, j regular for x, rho := rho_j, N := N(x,rho), n >= 0 the integer with
2^n 2^m eta_1 <= N < 2^{n+1} 2^m eta_1 (n>=0 by monotonicity), dl_n := c_d 2^{-n}. Then
   E_eps( u; {y in B_{4rho}(x): dist(y,S_m) >= dl_n rho} ) >= c_1 N^2 rho.
Proof. dl := dl_n, Q := {dist(.,S_m) < dl rho}. By (7.2) 2^n <= Ck/eta_1, so dl rho/2 >= rho_b if C_3 is large (dep. on c_d).
 Volume of Q. Let {y_l} be a maximal subset of S_m cap B_{9rho}(x) with mutual distances >= dl rho. The balls B(y_l,dl rho/2) are disjoint, contained in B_{10rho}(x), and by monotonicity each has energy
 (dl rho/2) k N(y_l,dl rho/2) >= (dl rho/2) k 2^m eta_1. The energy in B_{10 rho}(x) is <= 16 rho k N(x,16rho) <= 32 rho k N. So their number is <= 64 N/(dl 2^m eta_1) <= 128 2^n/dl, and
 |Q cap B_{8rho}(x)| <= (128 2^n/dl) (4pi/3)(2 dl rho)^3 <= C 2^n dl^2 rho^3 <= C c_d^2 rho^3.
 (i) Lower bound. For a.e. r in (rho,2rho), Lemmas 6 and 7: rho k N = E_eps(u;B_rho(x)) <= E_eps(u;B_r(x)) <= C k r (r^{p-2} int_{dB_r(x)}|grad u|^p)^{1/p} + C eps int_{dB_r(x)}e. Mean over r (Jensen):
 rho k N <= C k rho (rho^{p-3} int_{B_{2rho}(x)}|grad u|^p)^{1/p} + (C eps/rho) E_eps(u;B_{2rho}(x)); the last term is <= (C eps/rho) 4 rho k N <= rho k N/2. So
     rho^{1-3/p} |grad u|_{L^p(B_{2rho}(x))} >= c_2 N.
 (ii) Upper bound. [BOS, Thm 1.5] scaled (u(x+2r y), eps/(2r)): r^{1-3/q}|grad u|_{L^q(B_r(x))} <= C( Theta(x,2r)/log(2r/eps) + L(x,2r) ). For r = 2rho and r = 4rho, with (R1) and log(4rho/eps) >= k/2:
     rho^{1-3/q}|grad u|_{L^q(B_{2rho}(x))} <= C(N + L(x,4rho)),    rho^{1-3/q}|grad u|_{L^q(B_{4rho}(x))} <= C(N + L(x,8rho)).
 Case A: L(x,4rho) <= N. By Hoelder rho^{1-3/p}|grad u|_{L^p(Q cap B_{2rho}(x))} <= C N (C c_d^2)^{1/p-1/q} <= c_2 N/2 if c_d is small. So rho^{1-3/p}|grad u|_{L^p(B_{2rho}(x) minus Q)} >= c_2N/2, and by Hoelder
 int_{B_{2rho}(x) minus Q}|grad u|^2 >= c N^2 rho.
 Case B: L(x,4rho) > N and L(x,8rho) <= A_3 L(x,4rho). By Hoelder rho^{-2}int_{Q cap B_{4rho}(x)}|grad u| <= C(1+A_3)L(x,4rho)(C c_d^2)^{1-1/q} <= 8 L(x,4rho) if c_d is small, while
 rho^{-2}int_{B_{4rho}(x)}|grad u| = 16 L(x,4rho). So rho^{-2}int_{B_{4rho}(x) minus Q}|grad u| >= 8 L(x,4rho) > 8N, and Cauchy-Schwarz gives int_{B_{4rho}(x) minus Q}|grad u|^2 >= c N^2 rho. QED

Conclusion. Fix m. X_{j,n} := {x in S_m: j regular for x, N(x,rho_j) in [2^n,2^{n+1}) 2^m eta_1}. Take a maximal family of points x_i in X_{j,n} with disjoint balls B(x_i,4rho_j). Then X_{j,n} is covered by the B(x_i,8rho_j),
so {dist(.,X_{j,n}) < 2rho_b} is covered by the B(x_i,9rho_j), and by (R1) and Lemma 9
 E(u;B(x_i,9rho_j)) <= 16 rho_j k N(x_i,16rho_j) <= 32 rho_j k N(x_i,rho_j) <= (32 k/(c_1 N(x_i,rho_j))) E(u; B(x_i,4rho_j) cap {dl_n rho_j <= dist(.,S_m) < 4rho_j}).
Sum over i (disjoint balls), N(x_i,rho_j) >= 2^{n+m}eta_1:
 E(u;{dist(.,X_{j,n}) < 2rho_b}) <= C k 2^{-n-m} E(u; B_{7/8} cap {dl_n rho_j <= dist(.,S_m) < 4rho_j}).
For fixed n a point y lies in at most log_2(4/dl_n)+1 <= C(n+1) of the sets {dl_n rho_j <= dist(.,S_m) < 4rho_j}, j=0..J. So
 sum_{j,n} E(u;{dist(.,X_{j,n}) < 2rho_b}) <= C k 2^{-m} sum_n (n+1)2^{-n} E <= C k 2^{-m} E.
On the other hand each y with dist(y,S_m) < 2rho_b has a point x in S_m with |x-y| < 2rho_b, and by (8.1) x lies in X_{j,n(j)} for at least k/10 values of j. So the left side is >= (k/10) nu_m. This is (7.4). QED

---------------------------------------------------------------------------------------------------------------------------
# PART III. Conclusion

Cover {d >= 4 eps} by balls B(x_i,r_i/2), r_i := d(x_i)/2 >= 2 eps, such that the balls B(x_i,r_i) have bounded overlap (Whitney/Besicovitch). u_eps restricted to B(x_i,r_i) is a minimizer for its trace, |u_eps| <= 1.
On B(x_i,r_i): d <= 3 r_i, so log(2+d/eps) <= C log(r_i/eps). Theorem C: int_{B(x_i,r_i/2)}V <= C int_{B(x_i,r_i)} e_eps(u_eps)/log(2+d/eps). Sum over i; where d < 4 eps use V <= e_eps <= C e_eps/log(2+d/eps). By Theorem B
      int_G V_eps(u_eps) <= C int_G e_eps(u_eps)/log(2+d/eps) <= C_G (1+||g||^2).
With [OP4]: int_G|grad|u_eps||^2 <= 3||g||^2 + C_G int_G V_eps(u_eps). This proves the Main Theorem for eps <= eps_G. For eps in [eps_G,1) the energy itself is <= C(1+||g||^2). QED

---------------------------------------------------------------------------------------------------------------------------
# What was known, what is new, what stays open

Known. OP 4 is stated in [BBM, p. 101]. Interior bound int_K |grad|u_eps||^2 <= C(K): [BOS, Prop 1.3 with Thm 1.1]; global bound with the weight |1+log dist|^{-1}: [BOS, Cor 1.4]. Earlier in this
project ([OP4], audited): the inequality for |grad|u|| by the potential; o(log 1/eps) for all data; O(1) along a sequence; O(1) for data with two singular points on strictly convex domains and for axial data.
Canevari-Fu-Wang (arXiv:2606.27691, preprint 2026) bound the potential up to the boundary for minimizers of Ginzburg-Landau type functionals, but for vacuum manifolds with FINITE fundamental group (so not S^1),
for data with finitely many singular points, on strongly convex domains. Tools that are not new: averaged projections (Hardt-Kinderlehrer-Lin), stress tensor / Pohozaev identities, clearing-out, monotonicity ([BOS] and the papers cited there).
New (as far as the search of 22 December 2026 goes; three web searches today, and the searches recorded in targets/bbm-op4/CONSTRUCTOR.md, Sec. 1): Theorem B, Theorem C, the Main Theorem.
Open: the best constants; whether int_G V_eps(u_eps) -> (pi/2) L_G(g) for general g (true if e_eps = pi L_G(g) log(1/eps) + W + o(1)); solutions that are not minimizers.

# Sanity checks

1. One straight vortex line: V has integral pi/2 per length, E = pi k per length: Theorem C has the right order. N parallel lines at distance N^{-1/2}: N(x,r) = N r^2 for r > N^{-1/2}, energy at distance about r of the lines
   in B_r is about (N r^2)^2 r: Lemma 9 is sharp in order. For N/2 lines up and N/2 lines down, alternating, Lemma 9 would fail; such configurations are not minimal (Lemma 6 excludes them), and minimality is used exactly there.
2. A straight line at height h_0 above a flat wall with trace 1 has X = pi l (2s - s_0), s_0 = log(h_0/eps). For s/s_0 > 300 or so it violates (4.1). So it cannot be a minimizer; this is the repulsion from the wall, and it is right:
   the Dirichlet condition gives an image of the same sign. For s = s_0 (1+O(1)) the two sides of (4.1) have the ratio 0.67 (computed by hand for the profile phi = 2 arccot(x/z)).
3. The averaged competitor is sharp to first order: int_R [F^2/h + h F^2 phi'^2/(4 sin^2(phi/2))] dx >= int F^2/sin(phi/2) dphi >= int F^2 = pi, the energy per length of one vortex line, with equality if F^2 concentrates at phi = pi.
4. code/checks.py: constant 6/pi^2+3/8 = 0.98293; mass of rho = 1; formulas for I_1, I_2; Lemma 3.2 (difference of the average between kap = 1e-3 and 1e-4: 2.288 against log 10 = 2.303); Pi_a = id on S^1.
5. Data g = 1: v_0 = 1, all terms vanish. A small dipole of size r_0: for h >> r_0 both Z and the data term with Y grow like log(log(h/eps)/log(r_0/eps)); (4.1) holds because of the data term, not because of qX.

# Weak points for an auditor

(a) (4e): the sum of the two constants must be < 1, and both halves of the energy may be bounded by X only because of (1.1). (b) Lemma 9, Case A/B, and the counting (8.1). (c) [BOS, Thm 1.5] is used as published. If one prefers
[BOS, (1.6)], which has the factor log(2+E/k), take dl_n := c_d 2^{-n} (log(2+N))^{-C}: then sum_{j,n} gives nu_m <= C (m+1) 2^{-m} E, and the conclusion is the same. (d) [OP4] is used for the last step (|grad|u||), not for the bound of V.

Confidence of the constructor: high (about 90 %) after one complete rereading as a referee.
