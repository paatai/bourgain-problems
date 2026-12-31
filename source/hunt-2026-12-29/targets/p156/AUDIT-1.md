*Written by an independent AI agent (Grok Bot using Grok Build) about the text in `RESULT.md` of this folder (the published file has an additional heading with the corrections). This report covers Sections 0 to 6; for the rest see `AUDIT-2.md`. The programs are in `checks/audit-1`. No human has checked the proof or this report.*

# P156, audit A: Sections 0 to 6

Object: `RESULT.md`, version 1, sha256 `fd7660e21275d487e21c434a93f4735c938aa4b4a8af8b5b36c9db1eebc77434` (checked).
Date: 30 December 2026. Referee: AI agent, audit 1.

## 1. Verdict

**Part A (Sections 0-6) as a whole: VALID.**

| Statement | Verdict | Remark |
|---|---|---|
| 0.1 setting, example for F_v; 0.4 conventions | VALID | the example (cos 2 pi x_* = -5/8, omega = -2x_*) checked by hand; the finiteness of F_v is proved in Section 10 (part B) |
| Theorem 1, Theorem 2 (statements in 0.2) | VALID, conditional on Propositions D and E (part B) | they follow from Propositions A-E by 9.1 and 9.2; see section 6 below |
| (1.1), Lemma 1 (all blocks good) | VALID | |
| Lemma 2 (decay) | VALID | also tested numerically; smallest margin 3 in the exponent |
| Lemma 3 (Schur complement) | VALID | (a)-(d), also for non-self-adjoint matrices |
| Lemma 4 (perturbation) | VALID | |
| Lemma 5 (replacement of Cartan's lemma) | VALID | one variable |
| Lemma 6 (finite order of vanishing) | VALID | R1: say that eta_0 <= 1/2 |
| 3.1 parameters, (3.1) | VALID | no circle |
| 3.2 good blocks, Lemma 7 (stability) | VALID | |
| 3.3 the statements C(N), LDT(N), P(q) | VALID | well posed; all quantifiers over e, z_0, y are there |
| Lemma 8 (roots), Lemma 9 (three resonances), Lemma 10 | VALID | |
| Proposition A | VALID | true start of C and LDT |
| Lemma 11, Lemma 12 | VALID | |
| Proposition B | VALID | |
| (6.1), (6.2), (6.3), Proposition C (extension lemma) | VALID | the heart of the note; no loss from step to step |

I found no error and no gap in this part. The remarks in section 5 are editorial; none of them is needed for the correctness.
The verdict on Sections 0-6 does not cover Propositions D and E, which belong to part B (section 6 says what I looked at there).

## 2. Re-derivation, statement by statement

All exponentials to the base lambda >= e. "Large" = larger than a constant depending on v, omega, eps only.

**Lemma 1.** For |Q| = D the central position has distances floor(D/2) and ceil(D/2)-1 to the two ends, and D/2-1 >= D/4 iff D >= 4. If this Q sticks out of Lambda, shifting it to the end removes the boundary pair on that side and increases the distance to the other end; |Lambda| >= D makes this possible. The two boundary terms are at most 2 * 2 lambda^{-gamma D/4} <= 4 lambda^{-D/16} <= 1/2, which is the hypothesis lambda^{D/16} >= 8. So |psi| <= 4 lambda^{D^beta} |f|_inf, and f = 0 gives invertibility. Only the algebraic identity (1.1) is used, so the lemma holds for complex z.

**Lemma 2.** Free step: at most two terms, factor 2 is in hypothesis (i). Crossing: the component U of V^+ contains m because D < l; the neighbour q' of U is not in V^+, so dist(q',V) > l and the next step is free. Between two crossings the walk moves from distance > l to distance < D from V by free steps only, so (nu-1)(l-D) <= g and nu(T+1) <= T+1+tau g. Free steps have length >= 1; as gamma'-tau > 0 a walk that never stops gives u(m) = 0. The hulls of U with its two neighbours have total length <= |V^+|+p, the last segment has length <= D+|V^+|, so g >= |m-n|-2|V^+|-p-D. The exponent is then -(gamma'-tau)g+2T+1 and gamma'-tau <= 1 gives the claim. Correct also for V empty, for U touching the end of Lambda and for two components of V^+ separated by one site.

**Lemma 3.** (a) block elimination. (b) |lambda(v-e)| <= lambda(C_v+e_0), ||Delta|| <= 2 twice. (c) S^{-1} = R_V G R_V. (d) G = 0+G' + (1,-G'B^T)^T S^{-1} (1,-BG'), so ||G|| <= g+(1+2g)^2||S^{-1}|| <= 9g^2(1+||S^{-1}||); ||G|| >= 18g^2 forces ||S^{-1}|| >= 1 and ||S^{-1}|| >= ||G||/(18g^2); the entries of adj S are minors of size |V|-1, at most s_0^{|V|-1}. The cases V = Lambda, |V| = 1, ||G|| = infinity are correct.

**Lemma 4.** |x_k-x_k'| <= |x-x'|+B|y-y'|. Resolvent identity.

**Lemma 5.** Jensen from radius rho/sqrt K to rho: n (log K)/2 <= 2a, so n <= 4a/log K. In the disc rho' = rho/sqrt K divide by the Blaschke product; a-log|g| >= 0 is harmonic, <= 2a at the centre, so <= 2a*(1.1/0.9) < 3a at relative radius 1/sqrt K <= 1/10. Hence |g| >= e^{-2a}, |B| >= prod |w-zeta_i|/(2rho') >= prod |w-zeta_i|/rho (2rho' <= rho). So one factor is <= e^{-(t-2a)/n} and n <= 4a/log K gives the radius. The number of discs is really the number of zeros in the disc of radius rho/sqrt K; for n = 0 the set is empty, which agrees with "at most 4a/log K" when this is < 1. Zeros on |w-w_1| = rho' do no harm.

**Lemma 6.** Greedy choice of r_0+1 points with gaps mu/(r_0+1); divided differences for the real and the imaginary part. c' <= C delta mu^{-r_0} + 2C'eta. Correct; the inequality mu <= 2eta <= 1 needs eta_0 <= 1/2 (R1).

**(3.1) and the parameters.** See 3(e).

**Lemma 7.** The phase at site j+k moves by at most (1+j+k) lambda^{-5N}; with j <= lambda^{N/10} the matrices move by at most lambda C_v (lambda^{N/10}+N+1) lambda^{-5N} <= lambda^{-4N}. Together with ||G||_2 <= lambda^{N^beta} <= lambda^N the Green's functions move by <= 2 lambda^{-2N} < (1/4) lambda^{-N} <= s lambda^{-gamma_N|m-n|}, as gamma_N <= 1/2 and s >= 1/4. So (N,s) becomes (N,2s). For the change of the potential the same with lambda^{1-10N}.

**Lemma 8.** Two compactness arguments with Hurwitz' theorem. The multiplicity m of the zero x_* of v-e_* satisfies m <= M because the m zeros of v-e_n near x_* lie in the strip |Im x| < rho_1 (|Im x_*| <= rho_1/2). Correct for multiple roots (critical energies) and when v-e has no zeros.

**Lemma 9.** 2M+1 sites and at most M roots (mod 1) give three sites at one root. The identities sum alpha_j = sum alpha_j k_j = 0, sum alpha_j k_j^2 = -(k_2-k_1)(k_3-k_2)(k_3-k_1) are correct, the product is even and positive, so ||(P/2)omega|| >= c_omega B^{-3A}, and <= 2B eta. B^{3A+1} <= B^{4A} <= lambda^{c_0/(2M)} against lambda^{c_0/M}: contradiction. The root may be complex (its contribution cancels because sum alpha_j = 0) and may be multiple.

**Lemma 10.** (a) phases move by <= lambda^{-2c_0}. (b) ||K|| <= 2+4\*4lambda^{-1+c_0} <= 3. (c) Lemma 2 with D = 1, l = ceil(b^{1-3eps'}), T = b^beta, gamma' = 1-2c_0 >= 7/8: (i) is 4 <= lambda^{c_0}; (ii) holds since each component of V_0^+ has >= min(b,l+1) >= sqrt b elements; the constant term is <= C(M) b^{1-3eps'}, so the rate for |m-n| >= b/10 is >= 7/8 - C b^{-eps'} > 1/2 >= gamma_b. Second part: ||G||\_2 <= sqrt b ||G||, Lemma 3(d) with g = 1, and 18\*2M*(lambda(C_v+e_0)+6)^{2M}*8 sqrt b <= lambda^{b^beta/2}. The threshold "b large" depends on M and eps' only (not on c_0, lambda, e, z_0); this is needed for the choice of q_D in Section 7 and it is true.

**Proposition A.** C(N): a block of length D(N) without a site with |v(x_k)-e| <= lambda^{-c_0} is good by the Neumann series ((4 lambda^{-1+c_0})^{|m-n|+1}, 4 lambda^{-1+c_0} <= lambda^{-3/4}); Lemma 9 with B = 2N leaves <= 2M sites, hence <= 2M D(N) <= N^{eps'} bad blocks (needs D(N) <= N). LDT(N): 2M^2 discs of radius C_R^{1/M} lambda^{-4c_0} do not cover the disc of radius lambda^{-3c_0}; at x_1 all |v(x_k)-e| >= lambda^{-4Mc_0} = lambda^{-1/4}, so |phi| >= 1 for all Lambda' at the same x_1. Lemma 5 with rho = lambda^{-2c_0}/2, K = lambda^{c_0/2}, a = 3M log lambda: 24M/c_0 discs with exponent c_0(N^beta-12M)/(48M). The sum over N^2 intervals is <= lambda^{-N^sigma} because beta-sigma = 3eps' > 0. This is a true start: nothing is assumed.

**Lemma 11.** K has at most N^{eps'} elements, V is a union of <= 2|K|+1 intervals of length <= D, and every remaining component has >= D elements. (a) Lemma 7 at block length D (N <= lambda^{D/20}), then Lemma 1: 4N lambda^{D^beta} <= lambda^D. (b) Lemma 2 with gamma' = gamma_D-8/D: 4 lambda^{-gamma_D(|m-q'|-1)} <= lambda^{-gamma'|m-q'|} because (8/D)(D/4+1) >= 2 >= 1/2+log 4. |V^+| <= 3N^{eps'}D+2(N^{1-3eps'}+1)3N^{eps'} <= 20N^{1-2eps'}, constant term <= 50N^{1-2eps'} <= 500N^{-2eps'}|m-n|. The rate is gamma_D-8/D-4N^{-eps'}-500N^{-2eps'} >= gamma_N+D^{-1/2}/8 since gamma_D-gamma_N = (D^{-1/2}-N^{-1/2})/4, D is polylogarithmic in N and D >= 6400. So the decreasing sequence gamma_N absorbs the loss of every scale. Second part: ||G|| >= lambda^{N^beta}/(8 sqrt N) > 18 lambda^{2D}, Lemma 3(d), and D|V| <= 3N^{eps'}D^2 << N^beta. (c) Lemma 1 at length D_2, then Lemma 3(c).

**Lemma 12.** For fixed y_0 the orbit map is a real translation in x, so LDT(D_1) applies to every j; rho_{D_1} >= lambda^{-5D-1} because D(D_1(N)) << D(N); N lambda^{-D_1^sigma} <= lambda^{D/20-10D}.

**Proposition B.** x_1 exists since discs with sum of radii lambda^{-9D} do not cover a disc of radius lambda^{-5D-3}. H = 6N^{eps'}DD_1 bounds both 2D|V| and D_1|V|. Lemma 5 with K = lambda gives <= 4H discs with exponent (N^beta/2-2H)/(4H) >= 5N^{beta-2eps'}-1/2 >= 2N^sigma (H <= N^{2eps'}/40, beta-2eps' = sigma+eps'). The disc |x-x_0| <= rho_N lies in |x-x_1| <= lambda^{-5D-1}/2.

**Proposition C.** Let b = b(q), D = D(b), D_1 = D_1(b), q' = 6D_1, b' = b(q').
(6.1): D_1 is about (10D)^{1/sigma} with 1/sigma <= 40/33 and D = O((log q)^6); all three inequalities hold for large q.
Step 1: |z-z_0| <= 2 lambda^{-q^{1/3}} <= lambda^{-5D}; pigeonhole over <= b^2 intervals; the sets are compact because {||G||\_2 >= t} (value infinity on the spectrum) is closed.
Step 2: the bad radii have measure <= 2 lambda^{-9D} < rho'/(8 lambda), so r_x exists. Lemma 7 at length D_1 extends the lower bound from y = y_0 to complex |y-y_0| <= r_y = lambda^{-5D_1}; so phi has no zero for |x-x_0| = r_x and n is constant. Jensen in the disc of radius rho'/2 about a point of the circle: n log(rho'/(4r_x)) <= (2D+D_1)|V| log lambda and rho'/(4r_x) >= lambda, so n <= 2D_1|V| <= 6b^{eps'}DD_1 <= q^{1/4} because b^{eps'} <= (2q^6)^{1/40}. R is a polynomial in y and the elementary symmetric functions of the zeta_i(y), so it is holomorphic, also at double resonances where the single zeta_i are not.
Step 3: phi(.,y)/B has no zeros and modulus >= lambda^{-D_1|V|} on the circle, so prod |x-zeta_i|/(2r_x) <= lambda^{-b^beta/2+D_1|V|}, and b^beta/(4n) >= q^{5.4-0.25}/4 >= q^4. So |R| <= C_1^n(1+C)lambda^{-q^3} on E_1.
Step 4: if |R(y_1)| > lambda^{-q^2/20}, Lemma 5 with rho = r_y/2, K = lambda, a = (q^2/20) log lambda, t = (q^3/2) log lambda covers E_1 by <= q^2/5 discs of radius <= lambda^{-5q/2+1/2}; this contradicts |E_1| >= b^{-2} lambda^{-q}. E_1 lies in the small disc since |y-y_0| <= lambda^{-5D_1-2}.
Second check of Step 4 without Lemma 5: a set E_1 of length m >= b^{-2} lambda^{-q} in |y-y_1| <= rho/lambda has capacity >= m/4, so its harmonic measure at y_1 in the disc of radius rho = r_y/2 is >= log(lambda-1)/log(4 rho/m) >= 1/(2q). The two-constants theorem gives log|R(y_1)| <= -(q^3/2)(1/(2q)) log lambda + n log C_1 <= -(q^2/5) log lambda, which is stronger than the claim.
Step 5: at a zero of phi E is an eigenvalue of H_{Lambda'}; by Lemma 1 at length b' <= sqrt b <= |Lambda'| some block of length b' is (b',2)-bad, hence (b',1/4)-bad, at the same point, where |Q| <= lambda^{-q^2/(20n)} <= lambda^{-q^{3/2}}. Pigeonhole over k < b.
Step 6: X' = X+kY; the substitution changes the maximal coefficient by at most C(1+k)^d; degree unchanged. |E'| >= lambda^{-5D_1-1}/(2b) >= lambda^{-6D_1} = lambda^{-q'}; |y'-y_0'| <= lambda^{-5D_1} and |x'-x_0'| <= r_x+b r_y <= lambda^{-5D}, both <= lambda^{-q'^{1/3}}; |Q'| <= C(1+b)^d lambda^{-q^{3/2}} <= lambda^{-q'^3} as q' is polylogarithmic in q. So (z_0',E',Q') is a q'-datum with exactly the normalisation of the definition.

## 3. The points of special care

(a) *Resolvent identities, decay, end blocks, Schur complement.* Correct. The number of resonant blocks enters Lemma 11 in three places: |V^+|/N ~ N^{eps'} * N^{beta+eps'}/N = N^{-2eps'} must be small against D^{-1/2}; D^2 N^{eps'} must be small against N^beta; and H = N^{eps'} polylog must be small against N^{beta-sigma}. All three hold with N^{eps'} bad blocks. The first one needs only beta < 1-2eps'; the choice beta = 1-4eps' leaves room.

(b) *Analytic lemma.* One complex variable only; it is used in x for fixed real y (Propositions A, B) and in y for the symmetrised function R (Section 6). It is never used in two variables, so no Cartan set in dimension 2 appears. The number of discs is the number of zeros; the exponent of the radius is divided by this number. K equal to a power of lambda removes log lambda. The hypotheses (upper bound on the whole disc, lower bound at the centre) are verified in all three places.

(c) *Structure near a point.* The note does not use a polynomial approximation here: phi_{Lambda'} is exactly holomorphic for |z-z_0| < lambda^{-5D(N)}, and all bounds are exact inequalities. The shift k(y-y_0), k <= N <= lambda^{D/20}, moves the phases by <= lambda^{-4.9D}, and the blocks used have length D and Green's functions <= lambda^{D^beta}. So the long block does no harm. In Step 6 the shift k(y-y_0), k < b, costs b r_y <= lambda^{D/20-5D_1} only.

(d) *Extension lemma.* The scale goes from q to q' = Phi(q) = polylog(q). Smallness lambda^{-q^3} on a set of measure lambda^{-q} becomes smallness lambda^{-q^{3/2}} on an interval of length lambda^{-5D_1-1}/2, and only lambda^{-q'^3} is needed. P(q) is a yes/no statement and every step produces a datum with exactly the same normalisation (degree <= d, norm 1, measure lambda^{-q'}, error lambda^{-q'^3}), so nothing accumulates, whatever the number of steps. The number of steps is finite because the q_i are strictly decreasing integers (about log* N of them). The zeros zeta_i(y) may cross or branch; only symmetric functions are continued. Different y may use different i; this is allowed because the datum only asks for some x.

(e) *Parameters.* Order of choice: v gives C_v, e_0, rho_1, M, C_R; eps gives eps', beta, sigma, kappa, d_1, d; omega gives A, c_omega, A_1; then c_0, a_0, a' (from M, A); then the thresholds N_0 for N and q_D, q_* for q (from v, omega, eps); then lambda_0 >= lambda_D(q_*). No constant is used before it is fixed, and no threshold for N or q depends on lambda, e, z_0. I tested all 41 inequalities of the type "for N (q) large" used in Sections 3-6 in logarithmic variables with lambda = e for two sets of parameters; each of them holds from some point on.

## 4. General points

* *Induction.* Well founded. For N_0 <= N <= lambda^{a'} nothing is assumed (Proposition A). For N > lambda^{a'} the chain in 9.1 uses C(b(q_i)) and LDT(D_1(b(q_i))) with N_0 <= D_1(b(q_i)) <= b(q_i) <= D(N) < N, then LDT(D(N)), then C(N) and LDT(D_1(N)). The chain ends in [q_D,q_\*), where Proposition D applies with lambda_0 >= lambda_D(q_\*). Proposition C is not used below q_\*.
* *Uniformity.* C(N), LDT(N), P(q) are quantified over all z_0, y and |e| <= e_0. In Proposition C the hypotheses are used at the energy of the datum only.
* *Attempts to break the lemmas.* Critical energies: multiple roots are covered by the exponent 1/M in Lemma 8. Potentials with a smaller period (cos 4 pi x): roots are counted mod 1, so Lemma 9 is unaffected. Energies outside the range of v: V_0 may be empty, then everything is good. Reflection-symmetric orbits (y = -m omega gives x_k = x_{2m+1-k}, so exactly double resonances at any distance): they give pairs of zeros of phi at exponentially small distance; Lemma 5 and Step 2 count zeros with multiplicity and are not affected. Single sites, for which the bad set is the algebraic curve x = const: excluded by |Lambda'| >= sqrt N in (G1), as the note says.
* *Attempt to break P(q).* On a smooth piece of the curve of bad points one can choose Q of degree d, norm 1, with a zero of order n-1, n = (d+1)(d+2)/2, along the curve (Hermite-Pade approximation). The error is about lambda^{-(n-1)q^{1/3}}, so P(q) is false not only for q^{8/3} <= d, as the note says, but for all q with q^{8/3} < n-1, which is about d^2/2 (lambda large). This does not contradict Proposition D: Lemma 13 has r_0 >= (d_3+1)^2-1 for the same reason, (7.1) makes c_0 smaller than 1/(64 M^2 r_0), and q_D^2 >= 100 M_R/c_0 then gives q_D >= c d^{3/2}, so q_D^{8/3} >= c d^4. The chain in 9.1 stops above q_D, so Proposition C is never used in the range where P(q) is false.

## 5. Findings (all editorial, no effect on correctness)

* R1. Lemma 6, proof, "(as mu <= 2 eta <= 1)": this uses eta_0 <= 1/2, which is not said. Text: "Let eta_0 = min(1/2, c'/(4C'))."
* R2. 0.1 and Section 1: H_Lambda is defined for intervals, but H_{Lambda\V} is used for arbitrary finite sets. Text in 0.1: "restriction to a finite set Lambda (in most cases an interval)".
* R3. Lemma 10 and 7.3: a_0 depends on c_0, and two different values of c_0 are used (1/(16M) in Proposition A, (7.1) in Section 7). Add to Lemma 10: "The lower bound for b depends on v and eps only, not on c_0 and lambda." This is true. It only helps the reader: in 7.2 c_0 is fixed before q_D, so a dependence on c_0 would also be harmless.
* R4. 3.1: Phi(q) = 6D_1(b(q)) is not defined for q = 1 (D_1(1)). Say "q > 1".
* R5. 3.3, parenthesis after P(q): the range in which P(q) is false is larger than q^{8/3} <= d; for lambda large it contains all q with q^{8/3} < (d^2+3d)/2 (section 4). One sentence would help the reader, because it shows that q_D must grow with d.
* R6. 0.2 and 11.1 refer to "target (A), (B), (B') of the task". This is an internal document; remove before the note is given to others.
* R7. 0.2, Theorem 2 is stated for every eps > 0, but 3.1 fixes eps <= 1/2 and the last line of 9.2 reduces only Theorem 1 to this case. Add "and Theorem 2". This is true at once: eps' = 1/40 for all eps >= 1/4, so the word "good" does not change, and both bounds become weaker when eps grows.

## 6. Remarks outside my part

* I read Sections 7-11 for the logic. The results of Sections 1-6 are used there correctly: Lemma 10 in 7.3, Lemma 7 for the polynomial potential in 8.2, LDT(D) in (8.4), the datum built in Lemma 16 (measure N^{-2A-2} lambda^{-q^{1/3}} >= lambda^{-q}), (G1) and (G2) in Lemma 17. While reading I also recomputed the zero count and the measure of the set X in 7.3-7.4, the dimension count and the powers of lambda in 7.6, the derivative formula in Lemma 14, the exponents kappa e_2(n_1) and kappa(n_2-1)/2, the degree 4d_1^2 = d of B_2, the collection of the factors at the end of 8.5, the induction in 9.1 and Lemma 17. I saw no error. This does not replace the audit of these sections by the other referee.
* Second order formula (7.6): I computed the exact zero X for v = cos, cos 4 pi x, sin 2 pi x + 0.8 sin 4 pi x, for one and two neighbours, lambda = 10^2, 10^3, 10^4. The error is of order lambda^{-2} at regular energies and lambda^{-1} at a critical energy, in agreement with O(lambda^{-1/(2M)}).
* Comparison with the literature. I read W. Liu, arXiv:2007.00578v1, 3.3-3.4. There the exponents 1/24 (attributed to Bourgain, Goldstein and Schlag, whose paper I have not read) and 1/18 (Corollary 3.17) are given for the model (43) with v on T^2. For v on T, which is the model of the note, Theorem 3.19 gives 1/4-eps with lambda_0 = lambda_0(v), and Remark 7 says that 1/3 is possible. The note quotes this correctly in 11.3. The value 1/18 in the instruction for the referees is not the right comparison for this model.

## 7. Numerical tests (not part of the proof; scripts in `checks/audit-1`)

* `test_lemmas_1_4.py`: random and tuned complex symmetric tridiagonal matrices; about 22000 instances satisfying the hypotheses of Lemma 1, 21000 of Lemma 2, 200000 of Lemma 3(d). No violation.
* `lemma2_maxplus.py`: Lemma 2 for the largest function allowed by the recursive inequalities, with random intervals Q(m); 20000 instances, the bound holds with a margin >= 3.
* `test_lemma5_6.py`: 12000 functions with clustered zeros; the ratio (number of zeros)/(4a/log K) comes up to 0.996, the radius is never exceeded.
* `test_lemma8_9.py`: five potentials, critical energies included, start points with two forced resonances; at most 3 resonant sites, 2M is never exceeded.
* `toy_section6.py`: block of length 12 at a double resonance; n constant for |y-y_0| = r_y, mean value property of R and of the power sums up to 10^{-37}, Jensen bound (6.3).
* `toy_symmetric.py`: the same on a reflection-symmetric orbit (y_0 = -5 omega, block of length 12, both sites at the same root): the two zeros differ by 8\*10^{-10}, n = 2 on |y-y_0| = r_y, mean value defect of R 2\*10^{-57}.
* `second_order.py`: formula (7.6), see section 6.
* `parameters.py`: the 41 inequalities of 3(e).

## 8. Comparison with the earlier helper report

After I had written sections 1-7 I read the helper's report on Sections 0-6 of an earlier draft (a report of the author's own reader). It found no false statement in Lemmas 1-12 and Propositions A-C, one wrong exponent in the introduction (E1) and seven places with missing arguments (G1-G7). Version v1 contains the repair of all eight: the exponent beta in 0.2; the strip condition in Lemma 7; the convention for V = Lambda; the comparison of lengths for r_x and x_1; the hypotheses of Lemmas 5, 7 and 11(c) where they are used; the inclusions of discs; the argument for closed sets. I found R1-R7 independently of that report; the content of R1, R3 and R4 is also there.

## 9. What I did not check

Propositions D, E, F, G and the proofs of Theorems 1, 2 beyond the reading described in section 6. No part of the argument was formalised in a proof assistant. The scales N >= N_0 of the proof (log N of order 10^4 and more) are out of reach of any computation, so the numerical tests concern the single lemmas only.
