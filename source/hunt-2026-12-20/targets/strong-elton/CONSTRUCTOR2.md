# strong-elton: CONSTRUCTOR2 (P371 = Bourgain-Lewko Problem 10.5, general case)

**Status: SOLVED CLAIM (negative answer).** For every gamma < 1 the answer to 10.5 is no, already for unit vectors
in l_infinity^N, for real and for complex scalars. For gamma = 1 the answer is trivially yes. Worker-generated (AI),
unrefereed, written 22 December 2026 (extension window). CONSTRUCTOR.md (first window, under audit) is not changed.

**Credit, before anything else.** The construction used here (a tree indexed by colour histories, with one gated
partial sum per colour) is taken from L. Eriksson's AIRR working paper on BL Problem 10.4 [E] (unrefereed;
AI-generated according to its own AI statement; deposited 15 December 2026). I fetched it and checked every step
(Section 2.1). [E] cites an unpublished manuscript of the same author on Problem 10.5, "The Bourgain-Lewko partition
problem for unit vectors has threshold one", which I could not find (Section 2.1). Its title suggests that it
contains Theorem 1 below, so Theorem 1 should be credited to Eriksson unless that manuscript says otherwise. This
file contributes:
- a complete, self-contained proof of Theorem 1 (every gamma < 1, real and complex scalars). It does not use [E]'s
  exact-probability device, orthonormality, the psi_2 condition, or BL's Theorem 1.5. The Rademacher-Sidon bound is
  proved directly, by evaluating at one point chosen from the Rademacher signs (Proposition 5.1);
- the transfer to every real Banach space without finite cotype and to complex c_0, l_infinity, C(K), and an
  infinite form (Corollaries 2 and 3);
- the growth of the number of classes with n: between c sqrt(log n / log log n) and C log n (Proposition 4);
- a positive theorem for Koethe function spaces with an upper square-function estimate (Theorem 5). The hostile
  audit of CONSTRUCTOR.md (AUDIT.md, Appendix S1, unreviewed) already suggests it. Together with Corollary 2 it
  gives a complete answer for Koethe function spaces: yes if and only if X has finite cotype (Corollary 6).

Scripts: `scripts2/verify_tree.py` with output `scripts2/verify_tree.out` (exact integer and rational checks of small
instances; the proofs do not depend on them).

Write |l|_1 = sum_i |l_i|. eps_i and r_i denote independent uniform signs (Rademacher variables), E the expectation.
RS_gamma is the hypothesis of 10.5:
    (RS_gamma)    gamma |l|_1 <= E || sum_i l_i r_i x_i ||     for all scalars l.
A set A of indices is beta-good if ||sum_{i in A} l_i x_i|| >= beta sum_{i in A} |l_i| for all scalars l.

---------------------------------------------------------------------------------------------------------------------

## 1. The exact statement attacked

Bourgain-Lewko, Ann. Inst. Fourier 67 (2017) 1321-1352, Problem 10.5, pp. 1348-1349 (published version, fetched as
https://aif.centre-mersenne.org/item/10.5802/aif.3111.pdf and read at that place; identical to the sheet's quotation
from arXiv:1504.05290):

> Problem 10.5. - Let x_1, x_2, ..., x_n be a set of unit vectors in a Banach space X. Assume that
> gamma sum_{i=1}^n |lambda_i| <= int || sum_{i=1}^n lambda_i r_i(omega) x_i || d omega
> for all scalar sequences {lambda_i} and gamma > 0. Does there exists a M := M(gamma) and beta := beta(gamma) > 0 such
> that {1, 2, ..., n} may be partitioned into M sets {A_j}_{j=1}^M such that
> beta sum_{i in A_j} |lambda_i| <= || sum_{i in A_j} lambda_i x_i || ?

Reading: M and beta may depend only on gamma (not on n, not on X, not on the vectors), and every A_j must be
beta-good. A negative answer means: for some gamma > 0, for every M and every beta > 0 there are a Banach space and
unit vectors with RS_gamma admitting no partition into M beta-good sets. Theorem 1 gives this for every gamma < 1,
with X = l_infinity^N. The answer stays negative under the weaker reading in which M and beta may also depend on X:
by Corollary 2(ii) it fails in the single space c_0 (real or complex), which contains every l_infinity^N
isometrically. Empty classes may be allowed or not; no partition into at most M sets works.

---------------------------------------------------------------------------------------------------------------------

## 2. Literature found in the openness check, and how it is used

### 2.1 Eriksson's paper on Problem 10.4 [E]

[E] L. Eriksson, "A uniformly bounded subgaussian orthonormal system with no finite Sidon cover (Bourgain-Lewko
Problem 10.4)", AIRR.SCIENCE working paper ARR-2026-2BW50K12FP9PRBJT v1, 15 December 2026,
https://airr.science/papers/ARR-2026-2BW50K12FP9PRBJT/versions/v1/ . The landing page says: "Working paper - not yet
screened for the AIRR collection ... Not peer reviewed", and its AI statement says "Developed with OpenAI GPT-6.3
Astra under Lluis Eriksson". So it is unrefereed and AI-generated. I downloaded paper.pdf (4 pages) to a scratch
folder outside the repository. Its SHA-256 is 1bae849d3156e42b6a8505dcb047c8b33b5e3b2b36dda176b806c18151488b6b, the
canonical checksum printed on the landing page. The author's repository github.com/lluiseriksson/bourgain-problems-lean
has a folder P370 with Lean files (not checked by me).

Quoted from [E], p. 1 (Theorem 1):
> Theorem 1. Fix an integer s >= 1 and put A = sqrt((s+1)/s). There is a real orthonormal martingale difference
> sequence (phi_v), taking values in {-A, 0, A}, such that for every finitely supported complex family a,
> || sum_v a_v phi_v ||_{psi_2} <= A sqrt(8/3) ||a||_2. For all integers r, m >= 1, every r-coloring of the indices
> admits a monochromatic set L of size m with || sum_{v in L} phi_v ||_inf <= A max{1, ceil(sqrt(s r (m-1)))}.
> In particular the sequence has no finite Sidon cover.

My check of [E]. I read all four pages and checked each step: Lemma 2 (energy identity, Markov, the choice of exactly
s 2^d safe histories, the integrality bound), Lemma 3 (the colour-following path), Section 4 (predictability and the
martingale property; the second sign array eta_w = (2 1_{H_w} - 1) eps_w is i.i.d. by sequential conditional
uniformity; the Gaussian trick E exp(3Y^2/8) <= E exp(3G^2/8) = 2; the convexity steps for complex coefficients and
for the midpoint of the two sign sums) and Section 5 (the block (r, m-1, max{1, ceil(sqrt(sr(m-1)))}) satisfies
B^2 >= sD). I found no error. Its Section 3 says:
> The same rule for following a coloring occurs in the author's manuscript The Bourgain-Lewko partition problem for
> unit vectors has threshold one, on Problem 10.5. Here the exact probability in (5) lets us normalize all terms by
> the same factor.

I could not find that manuscript. On 22 December 2026, about 05:40 UTC, the AIRR search for "P371" returned "No
records match", the search for "Bourgain-Lewko" returned only records on Problems 10.1 and 10.4 and on the note on
p. 1349 (P367, P370, P372), and the author's GitHub repository had no P371 folder. A repository-wide grep found no
mention of [E] (record ARR-2026-2BW50K12FP9PRBJT) anywhere in this repository. The P370 sheet says "No progress yet".
A second search at about 06:08 UTC (web search for the manuscript title; read-only search of this repository's pull
requests for "Eriksson") again found nothing on 10.5. The only hits were pull requests #1 and #2 of 15 December
2026, which add Eriksson's claimed solutions of other problems, with his permission, and do not mention 10.5.

What I use from [E]: the tree and the colour-following path (Section 4 below), with credit. What I do not use: the
seed Z, the exact probability P(H_w) = p, orthonormality, the psi_2 estimate. Theorem 1 needs none of them.

### 2.2 Bourgain-Lewko [BL] (published version, fetched and read at the places cited)

- Theorem 1.5 (p. 1324): "Let phi_1, phi_2, ... denote a set of functions on a probability space (Omega, mu) such that
  ||phi_j||_{L^2} = 1 and satisfying the psi_2(C) condition. Then int sup_{x in Omega} |sum_j r_j(omega) a_j phi_j(x)|
  d omega >= gamma~ sum_j |a_j| with gamma~ := gamma~(C)." The psi_2(C) condition is
  ||sum_j a_j phi_j||_{psi_2} <= C (sum_j |a_j|^2)^{1/2} (p. 1323).
- Theorem 1.8 (Elton-Pajor), p. 1325: "Let x_1, x_2, ..., x_n denote elements in a real or complex Banach space, such
  that ||x_i|| <= 1. Furthermore, for Rademacher functions r_1, r_2, ..., r_n assume that
  gamma n <= int ||sum_{i=1}^n r_i(omega) x_i|| d omega. Then there exists real constants c := c(gamma) > 0 and
  beta := beta(gamma) > 0 and a subset S of [n] with |S| >= cn such that beta sum_{j in S} |a_j| <= ||sum_{j in S}
  a_j x_j|| for all complex coefficients {a_i}_{i in S}." Used in Proposition 4(a).

Remark 2.3 (the route through [E] and [BL]). [E, Theorem 1] with s = 1 and [BL, Theorem 1.5] already give a negative
answer to 10.5, but only for one small gamma. The phi_v are orthonormal and psi_2(C) with C = sqrt(2) sqrt(8/3), so
by [BL, Theorem 1.5] the unit vectors x_v = phi_v / sqrt(2) in L_infinity satisfy RS_{gamma0} with
gamma0 = gamma~(C)/sqrt(2). By [E, (3)], every M-colouring has a monochromatic L of size m with
||sum_L x_v||_inf <= max{1, ceil(sqrt(M(m-1)))} = o(m). The constant gamma0 is not explicit, and [BL, Theorem 1.5]
rests on [BL, Proposition 1.6], whose proof I did not check. Theorem 1 avoids both. (The sheet records the
implication "a positive answer to 10.5 implies a positive answer to 10.4"; this remark is that implication made
concrete.)

### 2.3 Other sources (fetched and read at the places cited)

- [LAT] J. Lopez-Abad, P. Tradacete, "Bases of random unconditional convergence in Banach spaces", arXiv:1408.0478v1.
  Section 5, first paragraph: for any (x_i) in an arbitrary Banach lattice, (1/C)||(sum |x_i|^2)^{1/2}|| <=
  int ||sum r_i(t) x_i|| dt; "Moreover, if X is q-concave for some q < infinity (equivalently, if X has finite cotype)
  then there is a constant C(q) > 0 such that a converse estimate holds: int ||sum r_i(t) x_i|| dt <=
  C(q) ||(sum |x_i|^2)^{1/2}||." Proposition 6.2 (J. Bourgain): a bounded sequence with E||sum eps_i a_i x_i|| >=
  delta sum |a_i| for all scalars "has a subsequence equivalent to the unit basis of l_1".
- [HV] T. Hytonen, M. Veraar, "R-boundedness versus gamma-boundedness", arXiv:1404.7328, Theorem 2.3 (the
  Maurey-Pisier theorem): for a Banach space X the following are equivalent: "(i) X does not have finite cotype.
  (ii) X contains l^infinity_n's lambda-uniformly for some (for all) lambda > 1", where this means that for every n
  there is J_n: l^infinity_n -> X with lambda^{-1}||x|| <= ||J_n x|| <= ||x||. [HV] work with real scalars
  throughout (their functionals and operators take values in R).
- [MP] B. Maurey, G. Pisier, "Series de variables aleatoires vectorielles independantes et proprietes geometriques
  des espaces de Banach", Studia Math. 58 (1976) 45-90, https://doi.org/10.4064/sm-58-1-45-90 (full text fetched).
  p. 47: "nous ne considerons dans la suite que des espaces de Banach sur le corps des reels, mais la plupart des
  resultats s'etendent aisement au cas complexe" (we consider only real Banach spaces, but most results extend easily
  to the complex case); also p. 47: a space has cotype q for some q < infinity if and only if it does not contain
  l_n^infinity uniformly.
- AUDIT.md (the hostile audit of CONSTRUCTOR.md, in this folder), Section 5.1 and Appendix S1. It attributes Lemmas A
  and B of CONSTRUCTOR.md to Dor (1975), the key estimate to Rosenthal (1970), and Lemma C to Bourgain and K. Ball.
  In S1 it sketches the extension to Banach lattices of finite cotype. I have not read Dor's or Rosenthal's papers;
  the attributions in Section 7 are AUDIT.md's.

---------------------------------------------------------------------------------------------------------------------

## 3. Statements

**Theorem 1 (negative answer, real scalars).** For every gamma in (0,1), every integer M >= 1 and every beta > 0
there are a finite set Omega and functions x_1, ..., x_n: Omega -> {-1, 0, 1} with max_Omega |x_i| = 1, so unit vectors
of the real space l_infinity^N with N = |Omega|, such that
  (a) E||sum_i l_i r_i x_i||_inf >= gamma |l|_1 for all real l, and
  (b) for every partition [n] = A_1 u ... u A_M there are j and a set L contained in A_j with
      ||sum_{i in L} x_i||_inf < beta |L|; in particular A_j is not beta-good.
Explicitly one can take s = ceil(1/(1-gamma)), h = ceil(max{2, 4sM/beta^2, 2/beta}), B = ceil(sqrt(sMh)), D = Mh, and
the system of Section 4: n = sum_{d=0}^{D} M^d vectors and N = 2^n points. Hence for no gamma in (0,1) do M(gamma) and
beta(gamma) as in 10.5 exist.

**Theorem 1C (complex scalars).** The same holds for complex scalars: for every gamma in (0,1), M >= 1 and beta > 0
there are unit vectors x_1, ..., x_n of the complex space l_infinity^N (with values in {0} u {K-th roots of unity},
K even) such that E||sum l_i r_i x_i||_inf >= gamma |l|_1 for all complex l and (b) holds.

**Remark 1.1 (gamma = 1).** If unit vectors satisfy RS_1, then [n] is 1-good. So the threshold is exactly 1.

**Corollary 2 (spaces containing l_infinity^m's uniformly).** Let X be a Banach space over K = R or C and
lambda >= 1, and suppose X contains l_infinity^m's lambda-uniformly over K: for every m there is a K-linear
J: l_infinity^m(K) -> X with lambda^{-1}||y|| <= ||Jy|| <= ||y||. Then for every gamma < 1/lambda, every M and every
beta > 0 there are finitely many unit vectors in X with RS_gamma that admit no partition into M beta-good sets.
Consequently:
  (i) every real Banach space without finite cotype fails 10.5 for every gamma in (0,1) (by the Maurey-Pisier
      theorem in the form [HV, Theorem 2.3], which is stated and proved there for real spaces);
  (ii) c_0, l_infinity and C(K) for every infinite compact K, real or complex, fail 10.5 for every gamma in (0,1)
      (lambda = 1).
For a general complex Banach space without finite cotype, (i) would follow from a complex form of the Maurey-Pisier
theorem (complex-linear copies of complex l_infinity^m). [MP, p. 47] work over the reals and say that most of their
results extend easily to the complex case, but I have not seen the complex form stated, so I do not claim it. For
complex Koethe function spaces see Corollary 6(b).

**Corollary 3 (infinite form).** For every gamma in (0,1) there is a sequence (y_k)_{k >= 1} of unit vectors in the
real Banach space Z = (sum_p l_infinity^{N_p})_{l_1} (an l_1-sum of finite-dimensional l_infinity spaces) with
gamma sum_k |l_k| <= E||sum_k l_k r_k y_k|| for all finitely supported real l, such that for every partition of N
into finitely many sets, at least one of the subsequences is not equivalent to the unit vector basis of l_1. The same
holds for complex scalars. (Contrast: by Bourgain's theorem [LAT, Proposition 6.2] every such sequence has a
subsequence equivalent to the l_1 basis.)

**Proposition 4 (how many classes are needed).** For gamma in (0,1), beta > 0 and n >= 1 let M_{gamma,beta}(n) be the
least M such that every n unit vectors (in any Banach space, real or complex) with RS_gamma can be partitioned into M
beta-good sets.
  (a) There are beta_0 = beta_0(gamma) > 0 and C = C(gamma) with M_{gamma,beta_0}(n) <= C log(n+1) + C for all n.
  (b) For every gamma in (0,1) and beta > 0 there is c = c(gamma, beta) > 0 with
      M_{gamma,beta}(n) >= c sqrt(log n / log log n) for all n >= 16.

**Theorem 5 (positive answer in Koethe function spaces with an upper square-function estimate).** Let X be a real or
complex Koethe function space (Section 7) satisfying
    (SF)    E||sum_i eps_i y_i|| <= D ||(sum_i |y_i|^2)^{1/2}||     for all finite families y_1, ..., y_m in X.
If x_1, ..., x_n are unit vectors in X with RS_gamma (gamma in (0,1]), then [n] can be partitioned into at most
ceil(8D^2/gamma^2) sets, each (gamma^2/(4D^2))-good. If X is q-concave for some q < infinity with constant M_q(X),
then (SF) holds with D = M_q(X) sqrt(2k), where 2k is the least even integer >= max(q, 2). The same conclusion holds
for unit vectors of any Banach space Y if span{x_i} admits a linear map T into X with ||y|| <= ||Ty|| <= d||y||: then
at most ceil(8 d^2 D^2/gamma^2) sets, each gamma^2/(4 d^3 D^2)-good.

**Corollary 6 (Koethe function spaces: complete answer).** Let X be a Koethe function space.
  (a) If X has finite cotype, then 10.5 holds in X and in all its subspaces, with M and beta depending only on gamma
      and X.
  (b) If X does not have finite cotype, then 10.5 fails in X: for every gamma in (0,1) if X is real, and for every
      gamma in (0, 2/pi) if X is complex.
So in a Koethe function space, real or complex, 10.5 holds if and only if X has finite cotype. (Part (a) uses the
implication "finite cotype implies q-concave for some q < infinity" for Banach lattices, quoted from [LAT, Section 5];
part (b) uses [HV, Theorem 2.3].)

---------------------------------------------------------------------------------------------------------------------

## 4. The gated colour-history tree

This is the construction of [E, Sections 2-3], without the seed, the exact-probability device and the normalisation.

Fix integers M >= 1 (colours), h >= 1 and B >= 1, and put D = Mh. Let [M] = {1, ..., M}, let W_d = [M]^d be the words
of length d (W_0 = {empty word}), V = W_0 u ... u W_D and V+ = V u W_{D+1}. For a word w and j in [M], wj is w
followed by the letter j. The strict prefixes of w are its ancestors. Put n = |V|; so n = (M^{D+1} - 1)/(M - 1) for
M >= 2 and n = D + 1 for M = 1. The vectors are indexed by V.

**Real version.** Omega = {-1,1}^V with the uniform probability P. For omega = (eps_v)_{v in V} define, by recursion
on the length of w,
    S(empty) = 0 in Z^M;     G_w = 1 if |S(w)|_2 < B, and G_w = 0 otherwise  (w in V);
    X_w = G_w eps_w  (w in V);     S(wj) = S(w) + X_w e_j   (w in V, j in [M]),
where |.|_2 is the Euclidean norm of R^M and e_1, ..., e_M the unit vectors. By induction on |w|, S(w) and G_w depend
only on the signs eps_v at the strict prefixes v of w. The system is x_w = X_w, a function on Omega with values in
{-1, 0, 1}, regarded as an element of l_infinity(Omega) = l_infinity^N, N = 2^n.

**Complex version.** Fix an even integer K >= 2 and let mu_K be the group of K-th roots of unity. Put
Omega_K = (mu_K)^V and use the same recursion with eps_v in mu_K, S(w) in C^M and |.|_2 the Hermitian norm. The
system x_w = X_w lies in the complex space l_infinity(Omega_K).

In words: the state S(w) holds one partial sum per colour; the increment X_w of vertex w is admitted only if the
whole state is inside the ball of radius B (the gate G_w), because the colour that will receive it is not known at
w; and the child wj receives it in coordinate j.

**Lemma 4.1 (pointwise bound).** For all w in V+, i in [M] and all points: |S_i(w)| <= B in the real version and
|S_i(w)| < B + 1 in the complex version.

Proof. Induction on |w|; S(empty) = 0. Let w in V and j in [M]. If G_w = 0 then S(wj) = S(w). If G_w = 1 then
|S_i(w)| <= |S(w)|_2 < B for every i. In the real version S_i(w) is an integer, so |S_i(w)| <= B - 1. Now S(wj)
differs from S(w) only in coordinate j, by X_w with |X_w| <= 1. Hence |S_j(wj)| <= B (real) and |S_j(wj)| < B + 1
(complex), and the other coordinates are unchanged. QED

**Lemma 4.2 (unit vectors).** If B^2 > M, then max |x_w| = 1 for every w in V (both versions).

Proof. Always |x_w| <= 1. Let w = j_1 j_2 ... j_d and let w_t = j_1 ... j_t (w_0 = empty). Choose the signs at the
prefixes recursively: eps_{w_t} = 1 if S_{j_{t+1}}(w_t) = 0 and eps_{w_t} = -1 if S_{j_{t+1}}(w_t) = 1 (in the complex
version -1 is in mu_K because K is even). By induction all coordinates of S(w_t) lie in {0, 1}: then
|S(w_t)|_2^2 <= M < B^2, so G_{w_t} = 1 and X_{w_t} = eps_{w_t}, and S(w_{t+1}) = S(w_t) + eps_{w_t} e_{j_{t+1}} again
has coordinates in {0, 1}. At t = d we get G_w = 1, and eps_w = 1 gives x_w = 1 at that point. QED

**Lemma 4.3 (energy bound).** Let Q be a probability measure on Omega (resp. Omega_K) under which the coordinates
eps_v are independent, with |eps_v| = 1 and E_Q eps_v = 0. Then for every w in V+,
    E_Q |S(w)|_2^2 = sum_{v strict prefix of w} Q(G_v = 1) <= |w|,
and hence Q(G_w = 0) <= |w|/B^2 <= D/B^2 for every w in V.

Proof. Let w in V and j in [M]. Then |S(wj)|_2^2 = |S(w)|_2^2 + 2 Re(conj(S_j(w)) X_w) + |X_w|^2. The factor
conj(S_j(w)) G_w is a bounded function of the eps_v at the strict prefixes v of w, and eps_w is independent of them
with mean 0, so E_Q[conj(S_j(w)) X_w] = E_Q[conj(S_j(w)) G_w] E_Q[eps_w] = 0. Also |X_w|^2 = G_w. Induction on |w|
gives the identity, and Q(G_v = 1) <= 1 gives the bound |w|. Finally G_w = 0 means |S(w)|_2^2 >= B^2, so Markov's
inequality gives Q(G_w = 0) <= E_Q|S(w)|_2^2 / B^2 <= |w|/B^2. QED

**Lemma 4.4 (colour-following path; [E, Lemma 3]).** For every map chi: V -> [M] there are a colour i, a set L of
h + 1 words of V on which chi = i, and a word u in V+ such that sum_{w in L} X_w = S_i(u) at every point. In
particular |sum_{w in L} x_w| <= B everywhere (real version) and < B + 1 (complex version). The set L depends only on
chi.

Proof. Put w_0 = empty and w_{t+1} = w_t chi(w_t) for 0 <= t <= D, so |w_t| = t, w_t is in V for t <= D and w_{D+1}
is in V+. Write c_t = chi(w_t). The recursion gives S(w_{t+1}) = S(w_t) + X_{w_t} e_{c_t}, so for every i and every
t <= D + 1,
    S_i(w_t) = sum_{u < t, c_u = i} X_{w_u}.
Among the D + 1 = Mh + 1 colours c_0, ..., c_D some colour i occurs at least h + 1 times (pigeonhole). Let T be the
index of its (h+1)-th occurrence and L = {w_u : u <= T, c_u = i}. These are h + 1 distinct words (they have distinct
lengths), all of colour i, and sum_{w in L} X_w = S_i(w_{T+1}). Lemma 4.1 gives the bounds, and the path, hence L, is
determined by chi alone. QED

(Example from [E]: with M = 2, h = 2 and colour readings 1, 2, 2, 1, 2, the path selects the words 1, 12, 1221 of
colour 2, and their sum is the second coordinate of S(12212).)

---------------------------------------------------------------------------------------------------------------------

## 5. Proofs of Theorems 1 and 1C and of Remark 1.1

**Proposition 5.1 (the Rademacher-Sidon bound).** In the real version, for all real l = (l_w)_{w in V},
    E_r ||sum_w l_w r_w x_w||_inf >= sum_w |l_w| P(G_w = 1) >= (1 - D/B^2) |l|_1.
In the complex version (K even), for all complex l,
    E_r ||sum_w l_w r_w x_w||_inf >= cos(pi/K) (1 - D/B^2) |l|_1.
Here r = (r_w)_{w in V} is uniform on {-1,1}^V.

Proof (real). Let sigma_w = 1 if l_w >= 0 and sigma_w = -1 otherwise. For r in {-1,1}^V let omega(r) be the point of
Omega with signs eps_w = sigma_w r_w. At this point x_w = G_w(omega(r)) sigma_w r_w, hence
l_w r_w x_w(omega(r)) = |l_w| G_w(omega(r)) (because r_w^2 = 1 and l_w sigma_w = |l_w|). The sup norm is at least the
value at one point, so
    ||sum_w l_w r_w x_w||_inf >= sum_w l_w r_w x_w(omega(r)) = sum_w |l_w| G_w(omega(r)).
The map r -> omega(r) is a bijection of {-1,1}^V onto Omega, so omega(r) is uniformly distributed when r is. Taking
expectations, E_r||sum l_w r_w x_w||_inf >= sum_w |l_w| P(G_w = 1), and Lemma 4.3 (with Q = P) gives
P(G_w = 1) >= 1 - D/B^2 for every w in V.

Proof (complex). For each w choose c_w in mu_K with |arg(l_w c_w)| <= pi/K (possible because consecutive K-th roots
of unity are at angle 2 pi/K; take c_w = 1 if l_w = 0). Let omega(r) be the point of Omega_K with eps_w = r_w c_w
(this lies in mu_K because -1 is in mu_K). At this point l_w r_w x_w(omega(r)) = l_w c_w G_w(omega(r)), whose real
part is at least cos(pi/K) |l_w| G_w(omega(r)). Hence
    ||sum_w l_w r_w x_w||_inf >= Re sum_w l_w r_w x_w(omega(r)) >= cos(pi/K) sum_w |l_w| G_w(omega(r)).
When r is uniform, the coordinates r_w c_w of omega(r) are independent, unimodular and have mean 0. Lemma 4.3, with Q
the law of omega(r), gives Q(G_w = 1) >= 1 - D/B^2; take expectations. QED

**Proof of Theorem 1.** Given gamma in (0,1), M >= 1 and beta > 0, put s = ceil(1/(1-gamma)),
h = ceil(max{2, 4sM/beta^2, 2/beta}), B = ceil(sqrt(sMh)) and D = Mh, and take the real system of Section 4.
- B^2 >= sMh = sD, so 1 - D/B^2 >= 1 - 1/s >= gamma, and Proposition 5.1 gives (a).
- B^2 >= sMh >= 2M > M, so the x_w are unit vectors (Lemma 4.2).
- B < sqrt(sMh) + 1 <= beta h/2 + beta h/2 = beta h < beta (h+1): indeed sMh <= beta^2 h^2/4 because
  h >= 4sM/beta^2, and 1 <= beta h/2 because h >= 2/beta.
Now let V = A_1 u ... u A_M be a partition (empty parts allowed) and define chi(w) = j for w in A_j. Lemma 4.4 gives
j and L contained in A_j with |L| = h + 1 and ||sum_{w in L} x_w||_inf <= B < beta(h+1) = beta |L|. With l = 1_L this
shows that A_j is not beta-good. Since gamma, M and beta were arbitrary, no M(gamma), beta(gamma) exist for any
gamma in (0,1). QED

**Proof of Theorem 1C.** Given gamma in (0,1), M and beta, let K be an even integer with cos(pi/K) >= sqrt(gamma),
s = ceil(1/(1 - sqrt(gamma))), h = ceil(max{2, 4sM/beta^2, 4/beta}) and B = ceil(sqrt(sMh)); take the complex system
of Section 4. Proposition 5.1 gives RS with constant cos(pi/K)(1 - 1/s) >= sqrt(gamma) sqrt(gamma) = gamma. Lemma 4.2
gives unit vectors (B^2 >= 2M > M). For a partition, Lemma 4.4 gives L in one class with |L| = h + 1 and
||sum_L x_w||_inf <= B + 1 < sqrt(sMh) + 2 <= beta h/2 + beta h/2 < beta(h+1), using h >= 4sM/beta^2 and
h >= 4/beta. QED

**Proof of Remark 1.1.** Fix l. Every term of the average E_eps||sum l_i eps_i x_i|| is at most |l|_1, and the
average is at least |l|_1, so every term equals |l|_1; in particular ||sum l_i x_i|| = |l|_1. QED

Remarks.
- The proof of Proposition 5.1 is the whole difference between this file and a direct use of [E] (Remark 2.3). One
  point per sign pattern r suffices: the point omega(r) copies the signs of l_w r_w into the gates' own signs, so
  every open gate contributes |l_w|, and the energy bound says that on average most gates are open.
- The order of the parameters: for fixed gamma and M, the bad sets have ratio ||sum_L x_w||/|L| <= B/(h+1), about
  sqrt(sM/h), while n is about M^{Mh}. So the goodness of the best M-partition can be as small as about
  sqrt(s M^2 log M / log n). Proposition 4 turns this into a lower bound for the number of classes.
- What the construction exploits: each vector has its own gate, and the gate depends on the signs of the vector's
  ancestors in a tree indexed by colour histories. So for any colouring, the path that follows the colouring turns
  "sum of one colour class along the path" into one coordinate of a state that the gates keep bounded. Common
  gates (one gate shared by all vectors) and fixed gates cannot do this (CONSTRUCTOR.md, Propositions 9 and 12).

---------------------------------------------------------------------------------------------------------------------

## 6. Proofs of Corollaries 2 and 3 and of Proposition 4

**Proof of Corollary 2.** Let gamma < 1/lambda, M and beta > 0 be given. Choose gamma' < 1 with gamma'/lambda >= gamma
and take the system (x_w)_{w in V} of Theorem 1 (Theorem 1C for complex X) for the parameters (gamma', M, beta/lambda),
in l_infinity^N. Let J: l_infinity^N -> X be linear with lambda^{-1}||y|| <= ||Jy|| <= ||y||, and put
y_w = J x_w / ||J x_w||, so ||J x_w|| is in [1/lambda, 1].
- RS: E||sum l_w r_w y_w|| = E||J(sum (l_w/||Jx_w||) r_w x_w)|| >= lambda^{-1} E||sum (l_w/||Jx_w||) r_w x_w||_inf
  >= lambda^{-1} gamma' sum |l_w|/||Jx_w|| >= (gamma'/lambda)|l|_1 >= gamma |l|_1.
- No good partition: given a partition of V into M sets, the proof of Theorem 1 (resp. 1C) gives a class A_j and L in
  A_j with ||sum_L x_w||_inf < (beta/lambda)|L|. Take l_w = ||Jx_w|| for w in L: then
  ||sum_L l_w y_w|| = ||J sum_L x_w|| <= ||sum_L x_w||_inf < (beta/lambda)|L| <= beta sum_L |l_w|, because
  sum_L |l_w| >= |L|/lambda. So A_j is not beta-good.
(i) If X is real and does not have finite cotype, [HV, Theorem 2.3] gives lambda-uniform copies for every
lambda > 1, so every gamma < 1 is covered. (ii) For c_0, l_infinity and C(K) with K infinite, l_infinity^m(K)
embeds isometrically: in C(K) take m functions with values in [0,1], disjoint supports and sup 1 (Urysohn); then
||sum z_k f_k||_inf = max_k |z_k| for real or complex z. QED

**Proof of Corollary 3.** Enumerate all pairs (M, m) of positive integers as a sequence. For the p-th pair take the
real system of Theorem 1 with parameters (gamma, M, 1/m), placed in the p-th summand l_infinity^{N_p} of Z, and list
all these finite systems one after another as one sequence (y_k). RS: for finitely supported l, the norm of Z is the
sum of the norms of the blocks, so E||sum l_k r_k y_k||_Z = sum over blocks of E||block sum||_inf >= gamma |l|_1.
Now let N = A_1 u ... u A_M be a partition into finitely many sets. For each m, restrict it to the block of the pair
(M, m): by Theorem 1 some A_{j(m)} contains a set L_m inside that block with ||sum_{L_m} y_k|| < |L_m|/m (the norm in
Z of a vector of one block is its norm in that block). Some j equals j(m) for infinitely many m. For this j,
inf ||sum_{k in L} y_k|| / |L| over finite subsets L of A_j is 0, so (y_k)_{k in A_j} is not equivalent to the l_1
basis. The complex case is the same with Theorem 1C. QED

**Proof of Proposition 4.** (a) Let c = c(gamma) and beta = beta(gamma) be the constants of the Elton-Pajor theorem
[BL, Theorem 1.8], and beta_0 = min(beta, 1). RS_gamma is inherited by every subfamily (take l supported on it), and
for l = (1, ..., 1) on the subfamily it is the hypothesis of [BL, Theorem 1.8]. Remove recursively: from the m
remaining vectors remove a beta-good set of size >= cm given by [BL, Theorem 1.8], or one vector (a single unit vector
is 1-good) if cm < 1. Each round with m >= 1/c leaves at most (1-c)m vectors, so after at most
1 + log(n)/log(1/(1-c)) rounds fewer than 1/c vectors remain, and these take fewer than 1/c further rounds. All the
removed sets are beta_0-good, so M_{gamma,beta_0}(n) <= C log(n+1) + C with C depending only on gamma.
(b) Fix gamma and beta, and let s = ceil(1/(1-gamma)) and h(M) = ceil(max{2, 4sM/beta^2, 2/beta}). There is
C_1 = C_1(gamma, beta) >= 1 with h(M) <= C_1 M for all M >= 1. For M >= 2 let n_M = (M^{Mh(M)+1} - 1)/(M - 1), the number of
vectors in Theorem 1 for (gamma, M, beta). Then log n_M <= (M h(M) + 1) log M <= 2 C_1 M^2 log M. For every n >= n_M
there is an n-vector system with RS_gamma and no partition into M beta-good sets: add n - n_M unit vectors e_1, ... of
l_1^{n - n_M} and work in l_infinity^N (+)_1 l_1^{n-n_M}. RS_gamma holds because the norm is the sum of the two norms
and the e_k satisfy RS_1. Every partition restricts to a partition of the tree vectors, whose norms are unchanged, so
some class still contains a set L as in Theorem 1. Hence M_{gamma,beta}(n) > M whenever 2 C_1 M^2 log M <= log n.
For n >= 16 (so log log n > 0) put x = sqrt(log n / (2 C_1 log log n)), M = floor(x) and c = 1/(2 sqrt(2 C_1)),
so that c sqrt(log n / log log n) = x/2. If M >= 2, then M <= sqrt(log n) <= log n, so
2 C_1 M^2 log M <= (log n / log log n) log M <= log n, hence n >= n_M and M_{gamma,beta}(n) >= M + 1 > x > x/2. If
M <= 1, then x < 2, so x/2 < 1 <= M_{gamma,beta}(n). In both cases M_{gamma,beta}(n) >= c sqrt(log n / log log n).
QED

---------------------------------------------------------------------------------------------------------------------

## 7. Proof of Theorem 5 and Corollary 6

A Koethe function space over a measure space (Omega, mu) is a Banach space X of (classes of) measurable real or
complex functions such that: if f is in X, g is measurable and |g| <= |f| a.e., then g is in X and ||g|| <= ||f||.
In particular || |f| || = ||f||, and finite sums, maxima and expressions like (sum |y_i|^2)^{1/2} of elements of X are
in X. X+ denotes the nonnegative elements. X is q-concave with constant M_q(X) if
(sum_k ||z_k||^q)^{1/q} <= M_q(X) ||(sum_k |z_k|^q)^{1/q}|| for all finite families. Examples: L_1, L_1(l_q) and
l_1(l_q) for q < infinity, Orlicz and Lorentz spaces of finite concavity, L_p. By CONSTRUCTOR.md, Remark 7, 10.5 is
trivial in spaces of nontrivial type (RS systems there have boundedly many vectors), so Theorem 5 is of interest only
when X has no nontrivial type, e.g. L_1(l_q) or l_1(l_q).

Credit: this is the proof of CONSTRUCTOR.md, Theorem 1, carried out in a lattice. AUDIT.md (Appendix S1, unreviewed)
already sketches it; according to AUDIT.md, Lemmas 7.3 and 7.4 below are lattice versions of Dor's lemmas (1975), the
key estimate is Rosenthal's (1970), and Lemma 7.5 is due to Bourgain and K. Ball. I have not read those papers.

**Lemma 7.1 ((SF) from concavity).** If X is q-concave (q < infinity), then (SF) holds with D = M_q(X) sqrt(2k),
where 2k is the least even integer >= max(q, 2).

Proof. Step 1: X is r-concave with M_r(X) <= M_q(X) for r >= q. Let 1/q = 1/r + 1/t. For a in l_t with |a|_t <= 1,
pointwise Hoelder gives (sum |a_k z_k|^q)^{1/q} <= (sum |z_k|^r)^{1/r}, so
(sum |a_k|^q ||z_k||^q)^{1/q} <= M_q ||(sum |a_k z_k|^q)^{1/q}|| <= M_q ||(sum |z_k|^r)^{1/r}||. The supremum of the
left side over such a is (sum ||z_k||^r)^{1/r} (duality between l_{r/q} and l_{t/q}, since q/r + q/t = 1).
Step 2: Khintchine for r = 2k. For real c, E(sum eps_i c_i)^{2k} is the sum over multi-indices 2b with |b| = k of
((2k)!/(2b)!) c^{2b}, and (2b)! >= 2^k b!, so it is at most ((2k)!/(2^k k!)) sum_{|b| = k} (k!/b!) c^{2b} =
(2k-1)!! (sum c_i^2)^k. For complex c = a + ib, |sum eps_i c_i|^{2k} <= 2^{k-1}((sum eps_i a_i)^{2k} +
(sum eps_i b_i)^{2k}), so E|sum eps_i c_i|^{2k} <= 2^{k-1} (2k-1)!! (sum |c_i|^2)^k <= (2k)^k (sum |c_i|^2)^k, using
(2k-1)!! = (k+1)(k+2)...(2k)/2^k <= k^k.
Step 3: apply r-concavity (r = 2k) to the 2^m functions z_eps = 2^{-m/r} sum_i eps_i y_i:
E||sum eps_i y_i|| <= (E||sum eps_i y_i||^r)^{1/r} = (sum_eps ||z_eps||^r)^{1/r} <= M_q ||(E_eps |sum eps_i y_i|^r)^{1/r}||,
and pointwise (E_eps |sum eps_i y_i(t)|^r)^{1/r} <= sqrt(2k) (sum |y_i(t)|^2)^{1/2} by Step 2. The lattice property
of the norm finishes the proof. QED

**Lemma 7.2 (positive norming functionals).** For every h in X+ there is a map phi: X+ -> [0, infinity) that is
additive, positively homogeneous and monotone, with phi(g) <= ||g|| for all g in X+ and phi(h) = ||h||.

Proof. By Hahn-Banach there is a continuous real-linear functional psi on X with |psi(u)| <= ||u|| and
psi(h) = ||h|| (in the complex case take the real part of a complex norming functional). For g in X+ put
phi(g) = sup{psi(u) : u in X real-valued, |u| <= g}. Then 0 <= phi(g) <= ||g|| (u = 0 is allowed and
psi(u) <= ||u|| <= ||g||), phi(h) >= psi(h) = ||h||, and phi is positively homogeneous. Additivity: if |u_k| <= g_k
then |u_1 + u_2| <= g_1 + g_2, so phi(g_1 + g_2) >= phi(g_1) + phi(g_2). Conversely, if |u| <= g_1 + g_2, put
u_k = u g_k/(g_1 + g_2) (and 0 where g_1 + g_2 = 0); then u_k is in X (|u_k| <= g_k), u = u_1 + u_2 and
psi(u) = psi(u_1) + psi(u_2) <= phi(g_1) + phi(g_2). Monotonicity follows from additivity and phi >= 0. QED

**Lemma 7.3 (max-function bound).** If X satisfies (SF) with constant D and x_1, ..., x_n are unit vectors in X with
RS_gamma, then ||max_i w_i |x_i| || >= (gamma/D)^2 sum_i w_i for all w in [0, infinity)^n.

Proof. Let w != 0, put m = max_i w_i |x_i| and p = sum_i w_i |x_i|, and apply RS_gamma with l = w and then (SF) to
y_i = w_i x_i: gamma |w|_1 <= E||sum eps_i w_i x_i|| <= D ||(sum w_i^2 |x_i|^2)^{1/2}||. Pointwise
(sum w_i^2 |x_i|^2)^{1/2} <= (m p)^{1/2} <= (tau m + p/tau)/2 for every tau > 0. So
||(sum w_i^2|x_i|^2)^{1/2}|| <= (tau ||m|| + ||p||/tau)/2. If ||m|| = 0 then all w_i x_i = 0, impossible as w != 0
and ||x_i|| = 1; so take tau = (||p||/||m||)^{1/2} to get ||(...)^{1/2}|| <= (||m|| ||p||)^{1/2}. Since
||p|| <= sum w_i ||x_i|| = |w|_1, we get gamma |w|_1 <= D ||m||^{1/2} |w|_1^{1/2}, i.e. ||m|| >= (gamma/D)^2 |w|_1.
QED

**Lemma 7.4 (splitting).** Let a_1, ..., a_n be in X+ with ||a_i|| <= 1, and alpha > 0 with
||max_i w_i a_i|| >= alpha sum_i w_i for all w >= 0. Then for every eta in (0, alpha) there are additive, positively
homogeneous maps nu_1, ..., nu_n: X+ -> [0, infinity) with sum_i nu_i(g) <= ||g|| for all g in X+ and
nu_i(a_i) >= alpha - eta for every i.

Proof. Call an n-tuple (nu_i) admissible if each nu_i is additive, positively homogeneous and nonnegative on X+ and
sum_i nu_i(g) <= ||g|| on X+. Admissible tuples form a convex set, so V = {(nu_i(a_i))_i : (nu_i) admissible} is a
convex subset of [0,1]^n. Let C be the closure of V - [0, infinity)^n, a closed convex set with C - [0,infinity)^n
contained in C, and p = alpha(1, ..., 1). Suppose p is not in C. Strict separation gives w in R^n with
<w, p> > sup_{u in C} <w, u>. If some w_j < 0, then u - t e_j is in C for all t >= 0 and <w, u - t e_j> -> infinity,
a contradiction; so w >= 0, and w != 0. Let m = max_i w_i a_i and take phi as in Lemma 7.2 with phi(m) = ||m||. Let
E_i be the set of points where i is the least index with w_i a_i = m (measurable, disjoint, covering Omega), and
nu_i(g) = phi(1_{E_i} g). These are additive, positively homogeneous and nonnegative, and
sum_i nu_i(g) = phi(g) <= ||g||, so (nu_i) is admissible. But
sum_i w_i nu_i(a_i) = sum_i phi(1_{E_i} w_i a_i) = sum_i phi(1_{E_i} m) = phi(m) = ||m|| >= alpha sum_i w_i = <w, p>,
contradicting the separation. Hence p is in C, i.e. some v in V satisfies v >= p - eta(1, ..., 1). QED

**Lemma 7.5 (colouring; CONSTRUCTOR.md, Lemma C).** Let w_ij >= 0 (i != j in [n]) with sum_{j != i} w_ij <= 1 for every
i, and let t >= 1 be an integer. There is c: [n] -> [t] with sum_{j != i, c(j) = c(i)} w_ij <= 2/t for every i.

Proof (as in CONSTRUCTOR.md, Section 4, where the source arXiv:1701.03780, Lemmas 3 and 9, was read). For n = 1 there
is nothing to prove. For e in (0,1) put w^e_ij = (1-e) w_ij + (e + (1-e)(1 - sum_{l != i} w_il))/(n-1) for i != j and
w^e_ii = 0. This matrix is stochastic with positive off-diagonal entries and w^e >= (1-e) w. By Perron-Frobenius it
has a left eigenvector u > 0 with sum_i u_i w^e_ij = u_j. Put b_ij = u_i w^e_ij, so sum_j b_ij = u_i and
sum_i b_ij = u_j. Let c minimise sum_{i != j, c(i) = c(j)} b_ij. If c(i) = q, moving i to colour q' does not
decrease the sum, so sum_{j != i, c(j) = q} (b_ij + b_ji) <= sum_{j != i, c(j) = q'} (b_ij + b_ji) for every q'.
Summing over q' in [t] gives t sum_{j != i, c(j) = q} (b_ij + b_ji) <= 2 u_i, so
sum_{j != i, c(j) = c(i)} w^e_ij <= 2/t and sum_{j != i, c(j) = c(i)} w_ij <= 2/(t(1-e)). There are finitely many
colourings, so one of them works for a sequence e -> 0. QED

**Proof of Theorem 5.** Put c = (gamma/D)^2 and a_i = |x_i|. By Lemma 7.3 the hypothesis of Lemma 7.4 holds with
alpha = c. Lemma 7.4 with eta = c/2 gives admissible (nu_j) with d_i := nu_i(|x_i|) >= c/2. For i != j let
w_ij = nu_j(|x_i|). Then sum_{j != i} w_ij <= sum_j nu_j(|x_i|) - d_i <= || |x_i| || = 1.
Key estimate. Let A be a set of indices, l scalars supported on A, and f = sum_{i in A} l_i x_i. For j in A,
pointwise |f| + sum_{i in A, i != j} |l_i x_i| >= |l_j x_j|, so by additivity and monotonicity of nu_j,
nu_j(|f|) >= |l_j| d_j - sum_{i in A, i != j} |l_i| w_ij. Admissibility (sum_j nu_j(g) <= ||g|| on X+) and
nu_j >= 0 give
    ||f|| = || |f| || >= sum_{j in A} nu_j(|f|) >= sum_{i in A} |l_i| (d_i - W_A(i)),
where W_A(i) = sum_{j in A, j != i} w_ij.
Colouring. Let t = ceil(8/c) and c(.) the colouring of Lemma 7.5. For a colour class A and i in A,
W_A(i) <= 2/t <= c/4, so d_i - W_A(i) >= c/4. Hence each of the at most t = ceil(8D^2/gamma^2) classes is
(c/4) = gamma^2/(4D^2)-good.
Concavity: Lemma 7.1. Isomorphic embeddings: as in CONSTRUCTOR.md, Corollary 2. With y_i = Tx_i/||Tx_i|| (so
||Tx_i|| is in [1, d]) one has E||sum l_i r_i y_i|| >= E||sum (l_i/||Tx_i||) r_i x_i|| >= (gamma/d)|l|_1. The
first part with gamma/d gives classes on which ||sum_A l_i y_i|| >= (gamma^2/(4d^2D^2)) sum_A |l_i|. Then
||sum_A l_i x_i|| >= (1/d)||sum_A l_i ||Tx_i|| y_i|| >= (gamma^2/(4d^3D^2)) sum_A |l_i|. QED

**Proof of Corollary 6.** For complex X let X_r be the set of real-valued elements of X. It is a closed real
subspace (||Im f|| <= ||f||) and a real Koethe function space, and for f in X the real and imaginary parts are in
X_r with ||Re f||, ||Im f|| <= ||f|| <= ||Re f|| + ||Im f||.
(a) Real X: by [LAT, Section 5], a Banach lattice of finite cotype is q-concave for some q < infinity. Complex X: X_r
is a real subspace of X, so it has finite cotype, hence is q-concave; applying this to |z_k| (which lie in X_r and
have the same norms as z_k) shows that X is q-concave. In both cases Theorem 5 with Lemma 7.1 applies to X and to
every subspace of X (RS and goodness do not depend on the ambient space).
(b) Real X: [HV, Theorem 2.3] and Corollary 2(i). Complex X: first, X_r has no finite cotype. Indeed, if X_r had
cotype q with constant C, then for x_i in X with real parts a_i and imaginary parts b_i (note
||sum eps_i a_i|| = ||Re sum eps_i x_i|| <= ||sum eps_i x_i||, and the same for b_i),
(sum ||x_i||^q)^{1/q} <= (sum ||a_i||^q)^{1/q} + (sum ||b_i||^q)^{1/q} <= 2C (E||sum eps_i x_i||^q)^{1/q}, so X would
have cotype q. Fix lambda > 1, gamma' < 1, M and beta > 0. By [HV, Theorem 2.3] applied to X_r there is a real-linear
J: l_infinity^N(R) -> X_r with lambda^{-1}||a|| <= ||Ja|| <= ||a||. Put J_C(a + ib) = Ja + iJb, a complex-linear map
l_infinity^N(C) -> X. For every theta, Re(e^{-i theta} J_C(a + ib)) = J(cos(theta) a + sin(theta) b) pointwise, and
|Re g| <= |g|, so ||J_C(a + ib)|| >= lambda^{-1} ||cos(theta) a + sin(theta) b||_inf; the supremum over theta gives
||J_C z|| >= lambda^{-1} ||z||_inf. Take the real system (x_w) of Theorem 1 for (gamma', M, beta/lambda) and
y_w = Jx_w/||Jx_w||, unit vectors in X. For complex l put m_w = l_w/||Jx_w||, so |m_w| >= |l_w|. Then
||sum l_w r_w y_w|| = ||J_C(sum m_w r_w x_w)|| >= lambda^{-1} ||sum m_w r_w x_w||_inf, the sup norm of a complex
function on Omega. For every theta, with ts_w = sign Re(e^{-i theta} m_w) (and +1 where it is 0) and omega_theta(r)
the point with signs ts_w r_w,
    ||sum m_w r_w x_w||_inf >= Re(e^{-i theta} sum m_w r_w x_w(omega_theta(r))) = sum_w |Re(e^{-i theta} m_w)| G_w(omega_theta(r)),
as in the proof of Proposition 5.1. Since omega_theta(r) is uniform, Lemma 4.3 gives
E_r||sum m_w r_w x_w||_inf >= (1 - D/B^2) sum_w |Re(e^{-i theta} m_w)| for every theta. Averaging over theta in
[0, 2 pi) (the mean of |cos(theta - phi)| is 2/pi) gives E_r||sum m_w r_w x_w||_inf >= (2/pi) gamma' |m|_1, so the y_w
satisfy RS with constant 2 gamma'/(pi lambda). The bad sets are as in the proof of Corollary 2, with the real
coefficients l_w = ||Jx_w||. Since gamma' < 1 and lambda > 1 are arbitrary, every gamma < 2/pi is covered. QED

Remarks on Section 7.
- The constants in Theorem 5 are those of CONSTRUCTOR.md, Theorem 1 when D = 1 (L_1). They are not improved here.
- Theorem 5 and Theorem 1 are consistent. In l_infinity^N the best constant in (SF) is of order sqrt(log N): it is
  at most sqrt(2 log(2N)) for real scalars by the subgaussian bound for the maximum of N Rademacher sums, and at least
  sqrt(log_2 N) by the example y_i(omega) = omega_i, i <= log_2 N, on Omega = {-1,1}^{log_2 N}. For the systems of
  Theorem 1, log N = n log 2, so Theorem 5 gives a number of classes of order n/gamma^2 there, which says nothing.
- Corollary 6 does not cover Banach spaces of finite cotype that do not embed, with bounded distortion, into a Koethe
  function space of finite cotype. For them the question is open (Section 9).

---------------------------------------------------------------------------------------------------------------------

## 8. Computations (scripts2/)

`scripts2/verify_tree.py` (Python 3.12, integers and fractions.Fraction only; runtime about 3 seconds), output
`scripts2/verify_tree.out`, last line "ALL CHECKS PASSED". SHA-256 of the script
37964af3ca4b967e4d6ad856712bc1a46f7e315d37f6650dbfa97f40f30b43ce and of the output
85aa48f9ac1d1e737cad311386454d3d19625cfa06e365832a0341a90b83b950 (22 Dec, 05:43 UTC). It checks, exactly:
- Lemma 4.1 (|S_i| <= B) on every word of V+ and every sign pattern along it, for (M, h, B) = (2,1,2), (1,6,3),
  (2,2,3), (3,2,3), (2,3,3); the largest tree has n = 1093 vectors. For the complex version with K = 4 it checks
  |S_i|^2 < (B+1)^2 for (2,1,2) and (2,2,3).
- Lemma 4.2 (unit norms) and Lemma 4.3 (the energy identity E|S(w)|^2 = sum over strict prefixes of P(G_v = 1),
  exactly, and P(G_w = 1) >= 1 - |w|/B^2), both versions.
- Lemma 4.4 for every colouring. The followed path depends only on the colour sequence c_0, ..., c_D, so running over
  all M^{D+1} colour sequences and all sign patterns along the path covers all colourings (3^7 = 2187 sequences for
  (3,2,3)).
- Proposition 5.1: the exact value of E_r||sum l_w r_w x_w||_inf, by enumerating all r and all points, for eight
  integer vectors l on two trees with n = 7. Each value is >= sum |l_w| P(G_w = 1) >= (1 - D/B^2)|l|_1, and for
  l = (1, ..., 1) on the (2,1,2) tree the first inequality is an equality (6 = 6).
- The explicit parameters of Theorem 1 for (gamma, M, beta) = (1/2, 2, 1/4), (9/10, 2, 1/2), (99/100, 5, 1/10), with
  B^2 >= sMh, B^2 > M and B < beta(h+1) checked in exact arithmetic.
Nothing in the proofs depends on these runs.

---------------------------------------------------------------------------------------------------------------------

## 9. What failed, what was not done, what remains open

- **I did not find the construction myself.** In the first window (CONSTRUCTOR.md, Section 8 and Propositions 9, 12,
  13) I studied slab templates, sign-set bodies, common gates f_i(eps) = eps_i g(eps) and Lipschitz selections, and
  showed that sign sets, common gates and Lipschitz selections always admit good partitions. In the extension I had
  planned a computer search over small gate designs (LP computations of the RS constant and of the best partition for
  n <= 10). The openness check found [E] first. The missing idea was the one in [E]: individual gates that are
  predictable in a tree indexed by colour histories. My planned small-n search could not have found it: the
  construction has n of order M^{4sM^2/beta^2}, and by Proposition 4(a) any family that needs more than M classes
  (for beta <= beta_0) has log n >= cM - c' with c depending on gamma, far beyond n <= 10.
- **No independent check of the Lean files** in Eriksson's repository; I relied on my own reading of [E] and on the
  self-contained proofs in Sections 4-5.
- **[BL, Theorem 1.5] was not re-proved.** It is used only in Remark 2.3, which Theorem 1 makes unnecessary.
- **Open: Banach spaces of finite cotype in general.** Does 10.5 hold in every Banach space X of finite cotype, with
  M and beta depending on gamma and the cotype constants of X? Corollary 6 settles this for subspaces of Koethe function
  spaces of finite cotype, and Corollary 2 gives counterexamples only in spaces containing l_infinity^m's. Test
  cases: the trace class S_1 (cotype 2, no lattice structure) and spaces of finite cotype without local
  unconditional structure. I have no result here. What I observed (simple facts, proofs sketched):
  (a) The cube gate G_w = 1 if max_i |S_i(w)| < B works as well as the Euclidean gate: Lemmas 4.1, 4.3, 4.4 and
      Proposition 5.1 hold verbatim (Markov: max_i |S_i| >= B implies |S|_2 >= B), and Lemma 4.2 needs only B >= 2.
  (b) Fix a word w whose letters include each colour at least B times, and put
      y_i = B^{-1} sum_{v strict prefix of w, followed by i} x_v, so that y_i = S_i(w)/B pointwise. With the
      Euclidean gate, span{y_1, ..., y_M} is l_2^M up to a factor 1 + O(sqrt(M)/B) (upper bound: |S|_2 < B + 1
      everywhere; lower bound: for an integer target t with |t|_2^2 + M < B^2, choose the signs along w so that each
      coordinate moves monotonically to t_i and then oscillates between t_i and the neighbour of t_i nearer to 0;
      this keeps |S|_2^2 <= |t|_2^2 + M < B^2, so all gates stay open, and S(w) ends within distance sqrt(M) of t).
      Under the parameters of Theorem 1 with beta <= 1, B >= 2sM/beta >= 2M, so the factor is bounded. With the
      cube gate the same steering (targets +-(B-1), then oscillation between B-1 and B-2 in absolute value) shows
      that the span is l_1^M up to a factor B/(B-2). So neither gate puts l_infinity^M into the span along a single
      path.
  (c) Theorem 5 (isomorphic form) shows that, for fixed gamma, the spans E of the tree vectors do not embed into
      Koethe function spaces satisfying (SF) with constant D, with distortion d bounded as M grows and beta -> 0:
      it forces d >= min{(M gamma^2/(8 D^2))^{1/2}, (gamma^2/(4 beta D^2))^{1/3}} up to rounding.
  (d) If these spans E (with either gate) had cotype q with constants independent of (M, h, B), then their l_q-sum
      would be a single space of finite cotype in which 10.5 fails for every gamma < 1, and Theorem 5 could not be
      extended beyond lattices. I could not decide whether the cotype constants stay bounded; I found no l_infinity^k
      inside E, but I did not prove that there is none.
- **Open: the growth of the number of classes.** Proposition 4 leaves a gap between sqrt(log n / log log n) and
  log n. The lower bound comes from the depth M h of the tree (the pigeonhole needs h+1 repetitions among M h + 1
  colours). The upper bound comes from Elton-Pajor iteration.
- **Not done: complex spaces without finite cotype in general.** Corollary 2(i) is proved only for real spaces, and
  Corollary 6(b) only for gamma < 2/pi in the complex case, because the only statement of Maurey-Pisier I read is
  for real spaces ([HV]; [MP, p. 47] says the complex case extends easily but does not state it). This does not
  affect Theorem 1C, which is a complex counterexample for every gamma < 1.
- **Not done:** explicit values of the constants in Proposition 4 (not needed and not wanted, per EXTENSION.md).

---------------------------------------------------------------------------------------------------------------------

## 10. Reasons to doubt

1. **Credit and novelty, not correctness, is the main issue.** The construction is from an unrefereed, AI-generated
   preprint [E]. Its author cites a manuscript on Problem 10.5 whose title ("... has threshold one") matches
   Theorem 1. So Theorem 1 is probably not new, and should be credited to Eriksson's construction. The direct
   Rademacher-Sidon bound (Proposition 5.1) is my own, but it may be the content of that manuscript too.
2. **Misreading the problem** is the main way the claim could be wrong. I checked the reading against the published
   text (Section 1): unit vectors (Lemma 4.2), the hypothesis for all scalar sequences (Proposition 5.1: real l; for
   complex scalars, Theorem 1C), M and beta depending only on gamma, and a partition into M sets each satisfying the
   lower l_1 estimate for all scalars (violated by l = 1_L in some class).
3. **The proofs are short and elementary** (Sections 4-5, about one page). The steps most worth re-checking are: the
   energy identity under the law of omega(r) (Lemma 4.3 needs only independent, unimodular, mean-zero coordinates;
   in the real case omega(r) is exactly uniform), the integrality step in Lemma 4.1, and the claim that L in
   Lemma 4.4 does not depend on the point (the path is defined from chi alone).
4. **Corollaries 2 and 6 rest on classical theorems I read only as statements** in secondary sources: Maurey-Pisier
   [HV, Theorem 2.3] (real spaces) and "finite cotype implies q-concave" for Banach lattices [LAT, Section 5].
   Theorem 1 and Theorem 1C do not depend on them. For complex spaces without finite cotype I claim less (Corollary
   2, last paragraph; Corollary 6(b) only for gamma < 2/pi), because I have not seen a complex form of
   Maurey-Pisier stated.

---------------------------------------------------------------------------------------------------------------------

## 11. Log (22 December 2026, UTC; times approximate to a few minutes)

- 05:17 Kickoff of the extension task: general case of P371 in CONSTRUCTOR2.md, scripts in scripts2/; CONSTRUCTOR.md
  frozen. Read EXTENSION.md and ATTACK_PROTOCOL.md again; re-read CONSTRUCTOR.md Sections 2-5 (read only).
- 05:20-05:28 Openness check: local arXiv metadata to 21 Dec (no hit); web search found [E] (AIRR record on 10.4).
  Repository grep: no mention of [E]; P370 sheet "No progress yet"; LITERATURE.md knows Eriksson only for other
  problems.
- 05:28-05:36 Fetched the AIRR landing page and paper.pdf (checksum matches), read all four pages, checked every step
  (Section 2.1). Found the direct one-point Rademacher-Sidon bound (Proposition 5.1) while checking whether [E] gives
  10.5 with explicit gamma.
- 05:36 Sent a mid-run alert to the coordinator (scope change for P370 and P371; no git, nothing posted).
- 05:36-05:42 Searched for Eriksson's 10.5 manuscript (web, AIRR search, his GitHub repository): not found. Fetched
  and read the published [BL] (Problem 10.5, Theorems 1.5 and 1.8), [LAT] (Section 5, Proposition 6.2) and [HV]
  (Theorem 2.3). Read AUDIT.md (the audit of CONSTRUCTOR.md) to credit its Appendix S1; no change to any file except
  my own.
- 05:42-05:44 Wrote and ran scripts2/verify_tree.py: all checks passed.
- 05:44-05:50 Wrote this file.
- 05:50-06:05 Hostile self-audit. Rechecked the [BL] page numbers. Cleaned up the proofs of Lemma 7.3, Theorem 5
  (admissibility) and Proposition 4(b) (explicit constant c). Noticed that [HV] works over the reals; fetched and read
  [MP] (p. 47: real spaces only, "most results extend easily to the complex case"). Restricted Corollary 2(i) to
  real spaces, added the proof of Corollary 6(b) for complex Koethe function spaces (gamma < 2/pi), added the
  reading in which M and beta may depend on X (Section 1), and expanded the open question on finite cotype
  (Section 9).
- 06:05-06:12 Reran scripts2/verify_tree.py (output identical, hashes unchanged). Searched again for Eriksson's 10.5
  manuscript (not found; Section 2.1). Checked by file times that only CONSTRUCTOR2.md and scripts2/ were changed by
  me. Stopped here and reported; the remaining open question (finite cotype in general) is recorded in Section 9.
