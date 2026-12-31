# Part A: TeX lines 94-1764 (Sections 1, 2 and 3) of X. Chen, hexagon:2612.07792v1

*This part of the check was made by an AI agent (Grok Bot using Grok Build). No human has checked it.*

Auditor A, 29 December 2026. Source: `refs/P152/NLS-Escape-Xi-Chen.tex` ("l." = TeX line of that file); numbers of
statements and equations as in the PDF. I read lines 94-1764 completely (Sections 2 and 3 three times, redoing the arguments each time) and, for the interface,
lines 1765-6586 and 6971-7717. Every step below was redone by hand; the finite and exact tests are in `part-A-scripts/`.

**VERDICT FOR PART A: CHECKED, NO GAP.** No error and no missing step in Sections 2 and 3. There are some harmless
inaccuracies of wording (Section 6); none changes a statement. Section 1 contains only the statement of Theorem 1 and heuristics;
its logical content was checked, the survey of the literature (l.204-365, not used in the proof) was not.

Notation: R_n=2^{n/2}, g_n=e^{-n/F(n)}, T_n=R_n/g_n, L_n=nF(n), delta=delta_n=n^{-10}, tau_n^2=1-5 delta_n^2, h_n=2^{floor(log2 n)},
pi_n=h_{n+1}/h_n in {1,2}, s=t/T_n, Sigma_n=1000 log n, t_n^+=6T_n/5, J = cumulative integral of the last operation (item 7),
J_inv(v,w)=(conj w, conj v) for the involution called script J in the paper.

---------------------------------------------------------------------------------------------------------------------------

## 1. Statement by statement

### Section 1 (l.94-629)

| no. | lines | claim (short) | verdict |
|---|---|---|---|
| A1 | 107-120, (1.2) | lim_L sup_t K_{>=L}(u(t)) exists and vanishes iff the positive orbit is precompact in H^1 | OK. Monotone in L. For \|k\|>=L, 1+\|k\|^2<=(1+L^{-2})\|k\|^2. Conversely the Fourier projections converge uniformly on compact sets. |
| A2 | 146-192, Theorem 1, (1.3), (1.4) | the main theorem. The last display of (iii) follows from the first one | OK as logic: with T_n=R_n e^{n/F(n)} one has log T_n/log R_n=1+2/(F(n) log 2)->1, T_n/R_n->infinity, T_{n+1}/T_n->sqrt2 bounded, so \|\|u\|\|\_{H^s} ~ R_n^{s-1} on [T_n,T_{n+1}) gives log\|\|u\|\|/log t->s-1 and o(t^{s-1}). The proof of the theorem is parts B-F. |
| A3 | 221-223 | kinetic difference of a rectangle = -2(k1-k2).(k3-k2) | OK (expansion). |
| A4 | 394-432 | overview of one step, ratio 1-5n^{-20}, role of odd cycles | OK, proved in Section 3 (A18, A22). |
| A5 | 434-535, 537-616 | overview of the other sections; index of notation | no statement to check here. The notation agrees with the definitions in Sections 2-3. |

### Section 2 (l.618-1174)

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| A6 | 631-649 | colors (a_n,b_n); (a_{n+1},b_{n+1})=(a_n+b_n,a_n-b_n); a_n^2+b_n^2=13R_n^2; the four first coordinates p+q run through the colors at n+1 | - | OK for both parities (exact for n<200). |
| A7 | 651-678, (2.1)-(2.3) | if donor vectors are perpendicular with sum the head vector and X_v d_v+X_w d_w=X_u d_u, then k_v+k_w-k_u=(p_e,0) and \|k_v\|^2+\|k_w\|^2-\|k_u\|^2=g_e | - | OK. \|X_v+d_v\|^2+...: the squares of the leading vectors cancel by perpendicularity, the cross terms 2(X_vd_v+X_wd_w-X_ud_u) by (2.2). Also g_e=p_e mod 2. |
| A8 | 679-731 | the families and rows (i)-(v) can all be built with the stated numbers of copies | A6 | OK. Numbers per step: H_n 4h_n, A_n 8h_n, M_n 4h_n, R_n 4h_{n+1}, B_n 8h_{n+1}, P_n 8h_n, Q_n 8h_{n+1}. Rows: (i) 4h_n, (ii) 4h_n, (iii) 4 pi_n h_n=4h_{n+1}, (iv) 4h_{n+1}+4h_{n+1}, (v) 8h_n+8h_{n+1}. Each A_n is a donor in 1+1+2 rows, each B_n in 1+1+2, each M_n is a head once and a donor 2 pi_n times, each R_n is a head twice, each H_n is a head in one row of step n and one row of step n-1, P_n and Q_n are heads once. (iii): (p+q,p-q)+(q-p,p+q)=(2q,2p); the four consecutive sums are exactly the four positions of R_n. |
| A9 | 733-747 | degrees bounded; every row has at least two transverse classes; \|l\| ~ R_n and floor(n/2)<=v_2(l)<=floor(n/2)+3 for all nonzero leading components at index n | A8 | OK. Maximal degree 5 (M_n when pi_n=2). All first coordinates in rows are nonzero. The value +3 is attained (Q_n, n odd: 8*2^{(n-1)/2}). |
| A10 | 749-802, (2.4) | the offset space (real solutions of (2.2) for all rows and of (2.4)) is parametrised freely: the lists on H_n and M_n with sum zero, and one initial value on each interface cycle; forms are local (own and neighbouring index), with bounded denominators and polynomial coefficients; O(n) parameters per index; integral d_v on an integer grid with unit 2^{floor(n/2)} | A8, A9 | OK. On a cycle r_{i+1}=r_i+V_{i+1}-E_i closes iff sum V=sum E; sum over R_n = 2 pi_n sum over M_n = 0. R_n depends on index n, B_n on n and n+1, Q_n likewise. Division by X_v costs a fixed integer after extracting 2^{floor(n/2)}. |
| A11 | 809-1020 | **Lemma 2.1.** For suitable incidences and a slowly growing k_0: (a) at most k_0(m) rows at indices >=m have acyclic incidence graph; (b) the projection of the offset space to at most k_0(m) classes of index >=m is given by the equations (2.2) of a forest of O(k_0(m)^2) rows only | A8, A10 | OK, details below. |
| A12 | 1022-1112 | **Lemma 2.2.** Squares of the offsets are linearly independent; d^2=sum c_i d_i^2 and (X+x_0)d=sum c_i X_i d_i force c=0, or one c_i=1, the others 0 and x_0=0; distinct offsets do not agree identically; an offset outside a row is independent of the two parameters of the row | A11 | OK, details below. |
| A13 | 1114-1132 | in a combination sum l_e[e] on a forest each step with a nonzero multiplier has at least two transverse classes with nonzero coefficient; for integers l_e the total coefficients on A_n and on B_n are even | A9, forest | OK. After deleting horizontal classes, rows with l_e=0 and isolated vertices different steps are disjoint (only H_n is shared). Each remaining row vertex has degree >=2, so the (at least two) leaves of a component are transverse classes and carry +-l_e. Every row containing an A_n (or B_n) class contains exactly two of them, both as donors. If the class counts are integers, the l_e on a forest are automatically integers (peel leaves), as needed at l.4455 and l.5336. |
| A14 | 1134-1174, (2.6) | for D=\|Y_a^2-Y_b^2\| nonzero at step j: D=5\*4^m or 24\*4^m, m=floor(j/2)+O(1); B_D has O(j) sites, class indices j+O(1), v_2(y)=floor(j/2)+O(1), y and Y_v nonzero | distinct xi_v (Prop. 5.2(i)) | OK. Rows (ii): 5\*4^{j/2} (j even), 24\*4^{(j-1)/2} (j odd). Rows (iii) and (iv) into R_j: 24\*4^{j/2} (j even), 5\*4^{(j+1)/2} (j odd). (i), (iv) into H, (v): D=0. The 2-adic argument was redone: for l-i=r large, z=+-c mod 2^{2r-1-v_2(c)} and \|z\|=O(2^r) force z=+-c, that is D=0. For i-l large two different squares near c^2 4^{i-l} differ by more than 24. Neither 5 nor 24 is a square, so y, Y_v are nonzero. Exact enumeration for j<=60: \|index-j\|<=8, \|v_2(y)-floor(j/2)\|<=2. |

**Lemma 2.1 in detail.**

1. *Matching step (l.830-877).* A cycle of length \<g with k>=1 new edges is given by k old paths; an initial vertex for each path gives
 O_g(s^k) choices, k distinct prescribed pairs have probability prod_a (s-k_a)!/s! = O_g(s^{-k}), so the expected number of short new cycles is
 O_g(1) and at least half of the bijections have at most L(g) of them. Switching a matching edge xy on a short cycle with x'y' (same color, farther than 2g, on
 no short cycle): a new short cycle through one of the edges xy', x'y would connect the two remote places; through both it gives either the same or an
 old path from x' to y' of length <g, that is a short cycle through x'y', excluded. So the number of short cycles drops. Forward switches >=s/2,
 reverse switches O_g(s) (x and y are still joined by the rest of the destroyed cycle). Hence N_i<=2C_g sum_{l<i}N_l and N_0>=c(g)\*(all). OK.
2. *Cut condition (2.5) (l.880-913).* A set with at most K' transitions on the first cycle is a union of at most K'/2 arcs, so
 \|r_a-r/4\|<=K'/2 for each color. For 20K'<=r<=2h_n and h_n>=10K' this gives 4K'<=r_a<=h_n-4K'. The union bound is
 [2(K'+1)(4h_n)^{K'}]^2 / binom(h_n,4K')^4 = O(h_n^{2K'-16K'}) -> 0. For r>2h_n take complements. So C=20 is possible in (2.5), and (2.5) holds together with
 the girth condition because the latter has probability >=c(g). OK.
3. *All rows at once (l.915-953).* Rows (iii): successive matchings of fresh row vertices with the three lists (split the heads into pi_n lists of h_n).
 Identifications in (iv) and (v): matching edges, contracted at the end; these edges are pairwise disjoint, a simple cycle of the quotient lifts to a simple cycle of at most
 twice the length. A cycle is tested when its last matching edge is added, with the bound required up to index j+2. The uniform positive fraction makes the induction possible. OK.
4. *Relations (l.955-1019).* Let sum c_v b_v=0 on the offset space, support k<=k_0(m).
 (a) replace private values by their two donors (at most k rows; support at most 2k);
 (b) on each interface cycle the coefficients at the incidences annihilate the free initial value, so their alternating sum is zero and they are lambda_v-lambda_e; subtract sum lambda_v(row v)-sum lambda_e(row e);
 (c) what remains on H_n is constant (these variables are free up to one sum, independent of the lists M_n and M_{n-1}), so lambda^1_v+lambda^2_v is constant off the support;
 (d) with k' = support at this interface, lambda^1 changes on at most k' edges of the first and at most 2k' edges of the second cycle (the paper allows 3k'); (2.5) with K'=4k'<=K and 4h_n>12Ck' gives one level set with complement at most 4Ck'; therefore all four multiplier lists are constant off O(k') places;
 (e) subtract these constants: the remainder on H_n is still constant, now with O(k') nonzero places, hence zero; interfaces with k'=0 need no row;
 (f) the remainder lives on O(k) classes of the M and R families; replace each R by its two M donors (O(k) rows of type (iii)); on every M_n the coefficients are constant and have small support, hence zero.
 So one relation costs O(k) rows, a basis of the relations O(k^2) rows, at indices >=m-1 (the paper says m-2); by the girth they form a forest. The reverse inclusion is trivial. OK.

**Lemma 2.2 in detail.** For the last row of a branch d_a=d_h+t, d_b=d_h+st with s=-x/y (h the head) or s=x/y (h a donor); s is not 0 or 1 because x,y,z are nonzero.
t^2 and t in sum c_i d_i^2=0 give c_a+s^2c_b=c_a+sc_b=0, so c_a=c_b=0; induction. Translation by h (allowed since X_v+X_w=X_u): S^2=S, (S-1)d=0; if S=0 then d=0 and c=0; if S=1 then x_0=0.
With A=c_a, B=c_b: A+s^2B=(A+sB)^2; if A+sB=0 then A=B=0; otherwise d\|\_{t=0}=d_h, all other counts vanish and the parent has 1-A-B. The two identities give
(y-z-(x-z)s)\*B\*(s(1-B)-A)=0 with first factor -2x, -2z, 2xz/y in the three cases, all nonzero; so (A,B)=(1,0) or, from s(1-s)(1-B)=0, (0,1). Isolated classes: c_i^2=c_i, c_ic_j=0.
An extra row can be added to the forest without changing the projection: the offset space satisfies it, and the union is a forest by the girth. OK.
Independent test: Groebner bases for 13 one-row and 16 random forests with 2 or 3 rows or isolated classes, unknown real c_i and x_0: only the listed solutions.

### Section 3 (l.1176-1764)

| no. | lines | claim (short) | uses | verdict |
|---|---|---|---|---|
| A15 | 1182-1249, (3.1), (3.2) | units; T_{n+1}/T_n->sqrt2; row equations with f_e=2T_nA_nk_e/sqrt(nu_a nu_b nu_c); a row preserves sum \|x_v\|^2 times squared leading lengths; input energy 104 eps^2 prod tau_j^2 | A6-A8; F=o(log n), nF'=o(1) | OK. (log T_x)'=(log 2)/2+1/F-xF'/F^2. A_{n+1}/A_n=tau_n R_n sqrt(h_n)/(R_{n+1}sqrt(h_{n+1}))=tau_n/sqrt(2 pi_n). f_e checked separately for transverse heads (one triple per site, f=TAk/sqrt2), horizontal heads (two triples at the head, f=TAk) and donors. Energy: A_n^2 h_n\*8(a_n^2+b_n^2)=8\*13\*A_n^2h_nR_n^2. |
| A16 | 1251-1278, (3.3) | D'=-afJD, J'=fD^2 has D=r sech(sigma), J=(r/sqrt a)tanh(sigma), sigma'=sqrt(a) r f | - | OK |
| A17 | 1280-1294 | the cut departure has additive error <=C(1+L_n)e^{-190L_n} in local time | A16 | OK. With D~=chi D, J~=r+chi(J-r) the defects are exactly chi_s D+f chi(1-chi)D(r-J) and chi_s(J-r)+f chi(1-chi)D^2, and chi_s=chi'(sigma/L_n)sigma'/L_n=O(1), f=O(L_n), D=O(e^{-190L_n}), r-J=O(e^{-380L_n}). |
| A18 | 1296-1342 | items 1-7 connect H=1 to H_+=tau_n/sqrt(2 pi_n), P=sqrt(3/2)delta, Q=delta/sqrt(2 pi_n), everything else 0 | A16, A17 | OK, table below. Ratio of outgoing to incoming energy exactly 1-5 delta_n^2=1-5n^{-20}. |
| A19 | 1344-1363 | controls on the plateau; extension with period 8 in s; the repetitions give no new defect | 6T_{n+1}/5<9T_n (1.70<9) | OK. On repetition all transverse reference values, H_n and H_{n+1} are 0; the private rows are stationary because their donors are 0. The control columns also vanish on repetition (each contains a donor value); the paper does not say this but it follows from its sentence on linearised terms, l.1499-1503. |
| A20 | 1364-1376, (3.4) | int max_{nu_c=2}\|f_e x_c^0\| ds<=CL_n | A18 | OK. Exact values: A->M log(sqrt(1-delta^2)/delta), M->R (1/2pi_n)log(sqrt(1-2delta^2)/delta), reversal (log 2)/2, departure of R 200L_n-log 2. So the constant is 200+o(1). It does not depend on C_E, so there is no circularity with the choice of C_E. |
| A21 | 1377-1469, (3.5)-(3.8) | weights, entry times, norms | (log T)' bounded | OK. E'=C_E(F+bF')b', b'=1/(t(log T)'(b)). Grades of transverse classes of step n lie in [n-1,n+6], so W_l=1 on [0,6T_n/5] if B_0>1.2 sqrt2(1+o(1)). The weight of a diagonal list is continuous at T_n (1.4C_E>=1) and at the start of its departure (log = min(L_n,10L_n)). |
| A22 | 1470-1742 | **Proposition 3.1**: right inverse with polynomial norm, controls included | A15-A21, odd cycles | OK, details below. |
| A23 | 1744-1763 | trigonometric polynomials of period 8 and degree <=n^{10} approximate the coefficients and control profiles in C^1 up to e^{-n^3} | Gevrey-2 density | OK. Cauchy on disks of radius c*dist gives \|f^{(k)}\|<=sup_d k!(C/d)^k Ce^{-c/d}<=C^{k+1}(k!)^2; integration by parts with k=c_1 sqrt\|l\| gives Ce^{-c_2 sqrt\|l\|}; tail beyond n^{10}: n^Ce^{-c n^5}<=e^{-n^3}. Each coefficient is a sum of at most three fixed densities times integrals of size O(n^{18}), so nothing else is needed (the function chi is not approximated). |

**The path (A18).** Squares after each item, exact in delta and pi=pi_n (script `t4_path.py`):

| item | row type, a | r^2 | state after the item |
|---|---|---|---|
| 1 | (i), 1 | 1 | A^2=1, H=0 |
| 2 | (v), 2 | 1 | P^2=delta^2/2, A^2=1-delta^2 |
| 3a | (ii), 1 | 1-delta^2 | A^2=delta^2, M^2=1-2delta^2 |
| 3b | (iii), 2pi | 1-2delta^2 | M^2=delta^2, R^2=(1-3delta^2)/(2pi) |
| 3c | (ii) reversed | 2delta^2 | M=0, A^2=2delta^2 (sigma from artanh(1/sqrt2) to 0) |
| 4 | (iv) from R_n, 1 | (1-3delta^2)/(2pi) | R=0, B^2=(1-3delta^2)/(2pi) |
| 5a | (v), 2 | same | Q^2=delta^2/(4pi), B^2=(1-4delta^2)/(2pi) |
| 5b | (iv) into H_{n+1}, 1 | (1-4delta^2)/(2pi) | B^2=delta^2/(2pi), H_+^2=(1-5delta^2)/(2pi) |
| 6 | (v), 2 | 3delta^2 and delta^2/pi | sigma up to Sigma_n (start tanh=1/sqrt3 and 1/sqrt2) |
| 7 | (v), 2 | same | A=B=0, P^2=3delta^2/2, Q^2=delta^2/(2pi) |

Energy left in P_n: 3delta^2, in Q_n: 2delta^2 of the input, in H_{n+1}: 1-5delta^2. In item 7 the defect of the cutoff is at most C n^8 delta^{-1} e^{-Sigma_n-n^8/2}<=e^{-n^8/3}.

**Proposition 3.1 in detail.** (Response y, forcing b, local time; all classes of step n and H_{n+1}.)

1. *Decoupling of steps.* The first intervals (T_n,6T_n/5) are disjoint; on repetition only the private cycles have nonzero linear terms. H_n is zero at T_n and is shared only with step n-1, so
 step n uses only the forcing of steps n-1, n, n+1 (n+1 for the continuation of H_{n+1} after T_{n+1}). No constant is multiplied over many steps. OK.
2. *Waiting intervals.* M_n, R_n, P_n, Q_n, H_{n+1}: zero at T_n, integrated backward to entry; the weight increases, so \|w(t)y(t)\|<=int w\|b\|. The factor e^{-min(L_n,1.4E(a(n)))} at entry is the weight. OK.
3. *Departures.* For sigma>=sigma_0 the donor pair satisfies v'=(-sigma')tanh(sigma) J_inv v. Negative eigenspace of J_inv forward from zero, positive eigenspace backward from zero at sigma_0: kernel e^{-\|sigma-sigma'\|}, with weights e^{-0.9\|sigma-sigma'\|}
 (log weight is 1/10-Lipschitz in sigma). Head-donor coupling after conjugation <=C\|sigma'\|e^{-0.9 sigma}; correction of the donor block and the effect of the cutoff <=C\|sigma'\|e^{-2sigma}. So the perturbation has norm C int_{sigma_0}^infinity e^{-0.9r}dr<1/2 for a fixed sigma_0:
 unique solution, no exponential loss. Below sigma_0 the weight is 1 and int\|sigma'\| is bounded. Variation: factor C(1+L_n). OK for both departures (r^2=1 and about 1/(2pi_n)).
 The value of the diagonal list before its departure follows from this solution and is continued backward to entry with the increasing weight; the B_n list has zero linear part until item 4. OK.
4. *Between departures and plateau.* Row sum <=C\|f\|r and int\|f\|r = total change of sigma/sqrt a = O(log n). Gronwall gives n^C. The factor 1/delta in 3c and 6 is cancelled by r. OK.
5. *M_n, R_n after the plateau.* No linear part; backward from zero at infinity; w(t)/w(u)<=e^{B_0}e^{-(u-t)/T_l}; bounded L^1 and L^2 kernels. OK.
6. *H_{n+1}*: zero at T_{n+1}, backward to the plateau; *H_n* after its departure: forcing only. OK.
7. *Private cycles.* At D=0, J=r/sqrt2: v'=-rho C_m conj v, rho=sqrt2 r f>=0, (C_mv)\_j=(v_{j-1}+v_{j+1})/2, eigenvalues cos(2 pi j/m); \|4j-odd*m\|>=1 for odd m, so \|eigenvalue\|>=sin(pi/2m)>=1/m. Constant real matrix, so stable and unstable spaces do not move, also where rho=0.
 Weighted kernel <=n^2e^{-\|s-s'\|}: while 4J rises the weight costs CC_EL_n psi against a decay (c/n)n^8 psi; elsewhere the weight grows at rate <=C'(1+C_EF(n)); each period has int rho>=n^8, so a full period gives at most e^{-8}; a part of a period costs exp(O(1+C_EF(n)))<=n (needs n_0 large after C_E, see Section 3). Backward integration: the weight only helps. OK.
8. *Actual matrix against limiting matrix* in item 7 of the path: O(rho e^{-sigma}) (donor-horizontal), O(rho e^{-2sigma}) (donor block); with the weight e^{4JE}, 4E<=n^8/2, the integral is <=2Ce^{-Sigma_n}. So the diagonal traces at the end of the plateau are an affine function of the private horizontal traces with linear part <=n^{-900}. OK.
9. *Matching.* Unknown controls: 8h_n+8h_{n+1} (private rows), 4h_n (A->M), 4h_{n+1} (B->R), 4h_{n+1} (B->H_{n+1}), all complex. Conditions: the same number (A, B, M, R, H_{n+1}). M=R=0 on the plateau, so those columns do not move the donors; the column into H_{n+1} moves B, which is kept in the data.
 Private rows: change of the diagonal -h_0d_0(conj z_{j-1}+conj z_j), change of the horizontal d_0^2z_j. For odd m the first map is inverted by the alternating sum, sup-norm of the inverse m/2 (for even m it is singular). Horizontal change per unit diagonal change <=Cm d_0/h_0, d_0/h_0=sqrt2/sinh(Sigma_n); so the matching map is the identity plus an operator of norm <1/2. OK.
10. *Size of the constant.* d_0 ~ delta e^{-Sigma_n} ~ n^{-1010}. Gronwall in item 6 costs a factor of about n^{1000}; a control into M_n, R_n or H_{n+1} costs 1/d_0^2 ~ n^{2020}; the change h_+d_0z of B_n that comes with the control into H_{n+1} is corrected on the private rows at a further cost m/(h_0d_0), in all about n^{2030}. So the exponent C in (3.9) is a little above 2000. It is absolute (independent of n; C_E enters only through n_0). OK.
11. *Limits.* w>=e^{E(t)}W_l->infinity forces the transverse responses to 0; horizontal variation is finite. OK.

---------------------------------------------------------------------------------------------------------------------------

## 2. Interface list

**(i) Taken from other parts.**

| what | where | needed for |
|---|---|---|
| F smooth, nondecreasing, F->infinity, F(n)=o(log n), 0<=nF'(n)=o(1) | set in l.1184-1187, realised by F=O(log log x), l.1835-1840 | (3.5), (3.10), T_{n+1}/T_n |
| distinct first coordinates xi_v (integer choice) | Prop. 5.2(i), l.2540 | only (2.6): O(j) sites with a well defined class |
| offsets of size n^C V_N=R_n^{o(1)} | l.2198-2201, l.2594 | "leading" energies equal true energies up to o(1) (used only later, l.7418) |
| the real coefficients equal f_e(t/T_n) including controls, up to e^{-n^{.65}}+n^C sup\|phi\| | (8.14), l.4757-4796 | the meaning of the finite system; not used in the proofs of Sections 2-3 |

Nothing else: Sections 2 and 3 are self-contained.

**(ii) Supplied to other parts, in the form verified, and how it is quoted.**

| item | exact form verified | quoted at | comparison |
|---|---|---|---|
| Lemma 2.1 | at most k_0(m) classes of index >=m: projection of the offset space = projection of the solutions of (2.2) on a forest of O(k_0(m)^2) rows, rows at indices >=m-1; any k_0(m) rows of index >=m acyclic; k_0 as slow as wanted | 1814, 1836 (U(n)^{100}<=k_0(n)), 2649 (at most U^5 classes), 4456-4460, 5290-5296 | consistent. The forest may use rows just below m; this is harmless at 2500-2508 because the cut has a gap of 100 log n indices on both sides. The later use fixes all parameters below the cut (2602-2613, 2709). This is allowed: by the parametrisation (A10) an offset at index n uses only parameters at n and n+1, so the projection onto classes of index >=m is the image of the parameters of index >=m alone, and fixing lower ones does not change it. |
| Lemma 2.2 | as stated, on the projected space, for real counts, after adding a specified row or an isolated class with free offset | 2657, 2710, 2888, 2914-2948 | consistent. l.2888 needs also "-[h] is not a combination of rows": the sum of signed first coordinates of a row is 0, that of -[h] is -X_h, OK. l.2932-2939 (w=(r+z,r-rho z,r)) recomputed, OK. |
| (2.3), g_e=p_e mod 2 | identity | 1895, 2527, 2936 | consistent |
| donor ratios up to reciprocals 1, +-3/2, +-5 | exact list | 2960 | consistent (enumerated) |
| (2.6) | D=5\*4^m or 24\*4^m, m=floor(j/2)+O(1); O(j) sites; class indices j+O(1); v_2(y)=floor(j/2)+O(1); \|y\| comparable with \|xi_v\|; no site on the axis; D not a square | 2546, 5221, 5314-5329, 6005, 6179-6182, 6197-6200 | consistent; the steps with a given D are two consecutive steps |
| Section 2.5 | at least two transverse classes per step with a nonzero multiplier; parity for A_n and B_n | 4454-4460, 5335-5367 (two and three occurrences), 5663-5666 | consistent. The path argument at 5341-5352 uses that each horizontal class is the head of at most one row per step: true. |
| donor pairs of horizontal heads have equal absolute heights | (i), (iv) into H, (v) | 5365-5367 | consistent |
| integer forms: 2^{floor(n/2)} divides all heights of index n; offsets use parameters at neighbouring indices only | A9, A10 | 2197-2199, 2602-2606 | consistent |
| (3.1), (3.2) | as stated | 3586, 4757, 4786, 4996, 5597, 5717, 6469, 7410 | consistent; f=O(n^{18}), T_nA_ng_n<=C |
| (3.4) | constant 200+o(1), independent of C_E | 6209-6212 (C_2 depends on C_1 and geometry only) | consistent |
| (3.5)-(3.8) | as stated | 4801, 4988, 5047, 5137, 5611-5630, 5747, 6097-6103, 6400-6405 | consistent. L_j>=1.4E(a(j)) because C_*>100C_E. |
| Proposition 3.1 | bound (3.9) with an absolute exponent; the constructed solution is the unique one with: H_n, M_n, R_n, P_n, Q_n, H_{n+1} zero at T_n, H_{n+1} zero at T_{n+1}, negative (positive) J_inv-part of the diagonal pairs zero at the start of the departure (at sigma_0), stable private part zero at the end of the plateau, transverse part ->0 | 5600, 5909-5954, 7224-7252 | consistent. The normalisations are listed correctly at 7228-7236; I re-derived the uniqueness (steps 3-9 above with zero forcing). |
| defects of the path | departures: weighted integral <=C(1+L_j)e^{-189L_j}; last cutoff <=C exp(-j^8/3+O(E(T_j))) | 5926-5931 | consistent |
| energies | 104 eps^2 prod_{i<n} tau_i^2 on all of [T_n,T_{n+1}); after 6T_n/5 the reference is constant | 7403-7418, 7495 | consistent |
| terminal private values | sqrt(3/2)delta_n A_n and delta_n A_n/sqrt(2pi_n) (one site per class, nu=1) | 5012-5016, 6561 | consistent |

Comparison with the reports of the other parts (state of 17:22 UTC, read only): part B (inputs from part A in its Section 3), part C (its table, row "A: Lemma 2.1"), part D (its Section 5, rows "A:") and part E (its items A1-A7)
ask for these statements in the form verified here. Part E also uses W_l=1 for l>=n-O(1) up to T_{n+1}; this only needs a larger absolute B_0.

---------------------------------------------------------------------------------------------------------------------------

## 3. Parameter list

Order of choice. Absolute constants first: sigma_0, B_0, then C_E (large against the constant 200+o(1) in (3.4) times the bound for the degrees), then C_*>100C_E; none of them depends on the random graphs, on F or on eps.
Then eps, then the graphs (girth g and cut size K as slowly growing functions of the index), then k_0, then (Section 4, l.1811-1853) U with U^{100}<=k_0 and F slow, and n_0 last. Sections 2-3 are compatible with this order; I found no circular dependence.

| inequality | where used |
|---|---|
| h_n>=4 (private cycles of length >=3), n_0 even | l.713 |
| girth at index m-2 (enough: m-1) larger than an absolute multiple of k_0(m)^2; K>=4k', k'<=2k_0(m); 4h_n>12Ck', h_n>=10K' | Lemma 2.1 |
| sum_{j>=n_0} j^{-20} small, so prod tau_j>1/2 | l.1210 |
| F=o(log n), nF'=o(1) | (3.5), (3.10) |
| 6T_n/5<T_{n+1} (1.2<1.414) and 6T_{n+1}/5<9T_n (1.70<9) | separate first intervals; clean repetition |
| B_0>=1.2 sqrt2(1+o(1)); part E also wants W_l=1 for l>=n-O(1) up to T_{n+1}, so take B_0 larger, still absolute | l.1395 |
| 1.4C_E>=1 (weight of the diagonal lists continuous at T_n) | l.1423-1431 |
| 100/10>=1 and slope 1/10<1 in the departure weight | l.1430 |
| C C_E L_n<=(c/2)n^7 and 4E(t)<=n^8/2 on step n | l.1631-1634, l.1656 |
| exp(C'(1+C_EF(n)))<=n: the weight grows between the last operation (s=1.2) and the first repetition (s=9.1) by exp(5.9C_EF(n)) | (3.10) |
| C n^{-900}m d_0/h_0<1/2 | matching |
| n^Ce^{-n^{.4}}<=e^{-n^{.2}} with C above 2000 (used in part D) | l.5952 |

The last but one group forces n_0 to be enormous: with C_E>1000(C_2+1) and C_2>=200 one needs log n_0>=1.2*10^6 F(n_0) or so. This is allowed (all constants involved are absolute and n_0 is chosen last), and all statements are for sufficiently large n_0.

---------------------------------------------------------------------------------------------------------------------------

## 4. Attempts to break the argument

1. *Exponential loss at the departures* (kernels of size e^{200L_n}). Not present: the unstable direction is integrated backward from sigma_0, the stable one forward. In the finite model (Section 5, test 6) the norm of the inverse does not grow when the length of the departure is doubled and doubled again. OK.
2. *Overdetermined boundary conditions.* H_{n+1} is zero at T_n and at T_{n+1}; the diagonal lists have conditions at three places. The count is square (step 9), and the finite model gives a square nonsingular system. OK.
3. *Circular choice of C_E.* (3.4), the path, Sigma_n, L_n, n^8 do not depend on C_E; C_E enters only the weights and n_0. OK.
4. *Constants multiplied over infinitely many steps.* None: every H_n is reset at T_n. The energy factors form a convergent product. OK.
5. *Repetitions with period 8 for all time.* I looked for linear terms on repetition: rows (i)-(iv) have all three reference values 0 once H_n and H_{n+1} have been emptied; control columns vanish; the private cycles have a constant matrix times a nonnegative function. The terminal weight grows like e^{E(t)+t/T_l}, the decay per period is n^7. OK.
6. *Even cycles hidden in the construction.* The lengths h-1 and h+1 are odd for h>=4 a power of two. For m divisible by 4 the matrix C_m has the eigenvalue 0 and for all even m the control map is singular; so oddness is really used, and it is available. OK.
7. *Unlisted relations between a few offsets.* Relations could come from the sum conditions (2.4) or from the interplay of the two cycles at an interface; the cut condition (2.5) excludes them for small support. Exact rank computations on random graphs (test 5) found 3 additional relations in 14,000 sets: twice one further row joins the chosen classes (such rows are part of the forest of the lemma), once two rows share two classes, a short cycle that the lemma excludes. OK.
8. *A horizontal class shared by two steps* could connect different steps in the parity argument of 2.5. It is removed first; the argument is per step. OK.
9. *Height interchange blocks that grow without bound* (many classes with \|y^2-Y_v^2\|=D). Excluded by the 2-adic argument and by enumeration up to step 60 against all indices up to 200. OK.
10. *Uniformity of the row constants in n.* All leading data are periodic under n->n+2 up to scaling by 2; the only n-dependent quantities are h_n (cycle length, through 1/m), delta_n, Sigma_n, L_n, n^8 and E. OK.
11. *The approximation by trigonometric polynomials before T_n and between the pulses.* Period 8, support in (1,6/5): for t<T_n the coefficient is zero up to e^{-n^3}. OK.

I found no way to break Sections 2 and 3.

---------------------------------------------------------------------------------------------------------------------------

## 5. Finite tests (not a proof of anything asymptotic)

Scripts and outputs are in `part-A-scripts/` (`graph.py` builds explicit classes, rows, random matchings, private odd cycles and the exact offset forms).
"exact" = integer, rational, symbolic or modular arithmetic; "num" = floating point, evidence only.

1. **Geometry, `t1_geometry` (exact).** Colors for n<200. Steps 4-9 (1520 classes, 1232 rows, 287 parameters), 14-17 (2336, 1888, 447) and 30-33 (4672, 3776, 895):
 counts, incidences, perpendicular leading vectors, offset forms (largest coefficient 5), integer sites with (2.2), (2.3) and g_e=p_e mod 2, energies: all correct.
 Donor ratios that occur (larger over smaller): 1, 3/2, -3/2, 5, -5. Largest v_2(l)-floor(n/2): 3.
2. **Blocks of equal height difference, `t2_blocks` (exact).** Steps 2-60 against all indices up to 200: D=5\*4^e or 24\*4^e with \|e-floor(j/2)\|<=1; \|index-j\|<=8; \|v_2(y)-floor(j/2)\|<=2.
3. **Lemma 2.2, `t3_rigidity` (exact, Groebner bases).** 13 one-row forests with all occurring donor ratios and 16 random forests (up to 3 rows, up to 2 isolated classes): only the solutions stated in the lemma.
4. **Path, `t4_path`.** (exact) The table of A18 for all delta and pi_n; part of the energy that goes to H_{n+1}: 1-5 delta^2.
 (num) The complete system (3.2) on explicit graphs, n=4 (pi=1, 192 classes, 144 rows) and n=7 (pi=2, 288 classes, 224 rows), delta=0.05 and 0.001 (departures started on the exact profile at a finite sigma, no cutoffs): distance to the table <=2.1e-9;
 energy ratio 0.987499999999 (n=4), 0.987500000000 (n=7) against 0.9875, and 0.999994999999, 0.999995000000 against 0.999995.
 (num) (3.4) divided by L_n: 200.45, 200.006, 200.000, 200.000 for n=10^2, 10^4, 10^8, 10^12. Defect of the cut departure divided by (1+L)e^{-190L}: 3.6, 0.042, 5.0e-6, 9.5e-15 for L=1, 3, 10, 40.
5. **Relations between few offsets, `t7_relations` (exact ranks modulo 2^61-1).** 14,000 sets of classes, each spanned by at most 18 rows, on random graphs with h_n=16, 32, 64, 128 (no girth condition imposed).
 In 13,997 sets all relations come from the chosen rows. The 3 exceptions are explained and agree with Lemma 2.1: twice one further row joins the chosen classes (then this row belongs to the forest of the lemma);
 once two rows share two classes, a short cycle that the girth condition of the lemma excludes.
6. **Right inverse, `t6_inverse`, `t6b_inverse_more` (num).** Finite model of one complete step on explicit graphs with exactly the boundary conditions of the proof of Proposition 3.1, all classes, all rows, all controls;
 sizes scaled down (departure of length l with weight up to e^{l/10}, Sigma, last length N8), forcing sampled at several times.
 The number of unknowns equals the number of equations (23,536 to 55,472) and the system is nonsingular in all runs, for the real and for the imaginary part.

| run (n=4, delta=0.1, l=20, Sigma=4 unless stated) | unknowns = equations | real part: A, B, H_{n+1} | real part: largest control*d_0^2 | imaginary part: A, B, H_{n+1} | imaginary part: largest control*d_0^2 |
|---|---|---|---|---|---|
| l=10 | 23,536 | 282, 593, 6.7 | 352 | 98.4, 92.5, 17.3 | 1110 |
| l=20 | 31,216 | 202, 484, 5.6 | 301 | 98.4, 81.0, 13.3 | 874 |
| l=40 | 46,576 | 194, 466, 5.4 | 292 | 98.4, 78.8, 12.8 | 844 |
| Sigma=3 | 30,832 | 89.9, 192, 5.1 | 275 | 37.2, 30.7, 17.6 | 1190 |
| Sigma=6 | 31,984 | 1110, 2850, 6.3 | 339 | 723, 592, 22.0 | 1420 |
| delta=0.3 | 30,640 | 95.9, 152, 6.8 | 93 | 53.2, 33.3, 9.7 | 154 |
| delta=0.03 | 32,368 | 864, 1840, 6.1 | 1080 | 260, 253, 13.1 | 2940 |
| n=7 (pi_n=2, cycles of length 3, 5, 7, 9) | 55,472 | 273, 754, 8.3 | 1250 | 121, 78.8, 12.0 | 1740 |

 Entries: largest weighted response in the family for forcing of weighted L^1 norm one placed at the sampled times (14 times in `t6_inverse`, 6 times in `t6b_inverse_more`, which was used for the imaginary part of delta=0.03 and of n=7).
 Absolute residuals: <=2e-12 for n=4, 3.5e-5 for n=7 (where the controls reach 10^8). The runs with iterative refinement (`t6b_*.out`, also the real part of n=7 again) have relative residual 2e-16 and give responses of the same size.
 Reading: the norm does not grow with the length l of the departure (weights up to e^4), so there is no exponential loss there; A and B grow about like e^{Sigma}, the controls like d_0^{-2}, everything else like a power of 1/delta.
 With the true parameters all this is polynomial in n, as Proposition 3.1 says.
7. **Odd cycles, `t5_oddcycle`.** (num) For odd m<=2001: min\|cos(2 pi j/m)\|>=sin(pi/2m)>=1/m; for m divisible by 4 the value 0 occurs. (exact, for m between 3 and 33) z -> z_{j-1}+z_j: \|det\|=2, inverse of sup-norm m/2 for odd m; det 0 for even m.
 h_n-1 and h_n+1 are odd and >=3 for 4<=n<5000. (num, difference quotients) Linearisation at D=0, J=r/sqrt2 is v -> -sqrt2 r f C_m conj v, zero on the horizontal part. (exact) d_0/h_0=sqrt2/sinh(Sigma_n).
 (num) Growth of the weight between s=1.2 and s=9.1: exp(5.85 to 6.13 times C_E F(n)); with F=log log this is <=n only if log n>=6.5e4 for C_E=10^3 and log n>=1.08e8 for C_E=10^6.
8. **Fourier approximation, `t8_fourier` (num).** For the density exp(-1/(1-x^2)) of the paper: -log\|FT(xi)\|/sqrt(xi)=1.32, 1.22, 1.15, 1.03 at xi=50, 200, 800, 3200; (sup\|f^{(k)}\|)^{1/k}/(k!)^{2/k}=2.11, 2.69, 3.14, 3.42 for k=5, 10, 20, 40.
 With supports of half-length 0.005 the exponent of the tail beyond n^{10} is 6267 at n=10 (needed 1000) and 2.0e5 at n=20 (needed 8000).
9. **Equal offsets, `t9_distinct`, `t9b_distinct_girth` (exact).** On random graphs without any girth condition (steps 4-9, 16-20, 32-36, 64-67; 1520 to 11520 classes) there are 65, 38, 36 and 24 pairs of classes with identical offsets;
 every one comes from two rows with the same two donors (for example a private edge that joins the two donors of an H_n), that is from a cycle through two rows. So Lemma 2.2 really needs a girth condition, and the number of bad places stays bounded
 when the number of classes grows, as in the proof. If the random choices are repeated until no two rows share two classes, no two of the offsets agree (steps 8-12, 16-20, 32-36, 64-67; 24,064 classes), as Lemma 2.2 says.

---------------------------------------------------------------------------------------------------------------------------

## 6. Remarks (no effect on the statements)

1. l.1015: the rows used lie at indices >=m-1; the paper says m-2. Both are enough.
2. l.985: at most 2k' changes on the second cycle; the paper says 3k'. Both are enough.
3. Lemma 2.1 does not say in its statement that the forest may contain rows at indices slightly below m, nor that it also holds when all parameters of index below m are fixed (this is how Section 5 uses it). The first is visible in the proof (l.1015), the second follows from the parametrisation (A10: an offset at index n uses only parameters at n and n+1). The later uses leave a gap of 100 log n indices, so nothing is lost.
4. Proposition 3.1 does not list in its statement the normalisations that Section 12 uses for uniqueness; they are fixed in the proof and are listed correctly at l.7228-7236.
5. l.1358-1363: it should be said that the control columns also vanish on repetition (all their donors are 0).
6. The exponent C in (3.9) is above 2000 and n_0 is larger than exp(10^6 F(n_0)); the paper only says "for large n". This is correct but worth knowing: the theorem is purely qualitative.
7. The literature survey l.204-365 was not checked (not used in the proof).

## 7. Coverage

Lines 94-1764 are covered completely. Nothing was left open.
