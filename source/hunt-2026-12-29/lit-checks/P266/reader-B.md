# P266, reader B: report on Zenodo 25675017 (Z. Wang)

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of two independent reports on the preprint "The Bourgain–Rudnick cap bound from Vojta's height inequality". The summary is in [P266.md](../P266.md). No human has checked it. sha256 of the original report: 5c7079554cc524db7e35b3bce66f30371ad61f5b1ac6edc1dbdd997960a611e8.*

31 December 2026 (UTC). Paper: Ziming Wang, "The Bourgain-Rudnick cap bound from Vojta's height inequality",
Zenodo 25675017 (27 December 2026), 12 pages. Quotations were read in the sources themselves, except where marked.

**Verdict: CONFIRMED-SOLVED-CONDITIONAL.** Theorem 1.1 of the paper is the conjecture of the sheet, with no restriction on
\(r\), uniform in the centre of the cap. I checked the whole proof line by line and found no error and no gap that stays open.
It rests on one deep input: the rational-point, empty-boundary case of OpenAI's Theorem A (Vojta's height inequality). That
input is a literal special case of a statement that has a Lean proof, replayed through several kernels by an independent
verifier; the manuscript behind it is AI-generated and unrefereed.

## 1. Question as stated

Sheet P266, from J. Bourgain and Z. Rudnick, arXiv:1105.0018, Section 2.2: "It is natural to conjecture that
\(F_3(R,r)\ll R^\epsilon\big(1+\frac{r^2}{R}\big)\) for \(r<R^{1-\delta}\)." Section 1 of the same paper (as quoted on the sheet): for sets \(C_\alpha\)
of size \(\lambda^{1/2}\) "one may expect that \(\#C_\alpha\cap\mathcal E\ll\lambda^\epsilon\)".

Definition in Section 2.2 of the source (v2, read again): \(F_d(R,r)=\max_{\zeta\in S^{d-1}}\#\,\mathbb Z^d\cap C(R\zeta,r)\), where
\(C(R\zeta,r)\) is "the intersection of the sphere \(|x|=R\) with the ball of radius \(\approx r\) around \(R\zeta\)".

What counts as an answer: for all \(\varepsilon,\delta>0\) a constant \(C(\varepsilon,\delta)\) such that for all \(R\ge1\), all
\(r<R^{1-\delta}\) and **all** centres, the cap contains at most \(C R^\varepsilon(1+r^2/R)\) integer points. The case
\(r=R^{1/2}\) gives \(\ll R^\varepsilon\). A mean-square or almost-all statement does not count.

## 2. Source and theorem (verbatim)

> **Theorem 1.1.** For every \(\varepsilon>0\), \(R\ge1\) and \(r>0\),
> \(F_3(R,r)\lesssim_\varepsilon R^\varepsilon\left(1+\frac{r^2}{R}\right)\). (1.1)
> In particular \(F_3(R,\sqrt R)\lesssim_\varepsilon R^\varepsilon\).

Here \(F_3(R,r)=\sup_{w\in RS^2}\#\{m\in\mathbb Z^3:|m|=R,\ |m-w|\le r\}\). It is deduced from

> **Theorem 1.2 (i).** [\(A\) a fixed real symmetric positive definite matrix of size three,
> \(N_A(c,w;R,r)=\#\{x\in\mathbb Z^3:(x-c)^TA(x-c)=R^2,\ |x-w|\le r\}\).] If \(A\) is projectively rational and \(c\in\mathbb Q^3\), then
> \(N_A(c,w;R,r)\lesssim_{A,\varepsilon}(1+r)^\varepsilon\left(1+\frac{r^2}{R\,d(c)}\right)\). (1.2)

with \(d(c)\) the least positive denominator of \(c\). The arithmetic input:

> **Theorem 2.1 (OpenAI).** Let \(Y\) be a smooth projective geometrically integral variety over \(\mathbb Q\) and let \(L\) be a big line
> bundle on \(Y\). For every rational \(\eta>0\) there are a proper closed subset \(Z\subsetneq Y\) and a constant \(C\) such that
> \(h_{K_Y}(P)\le\eta h_L(P)+C\), \(P\in Y(\mathbb Q)\setminus Z\). (2.1)

## 3. Match

- Objects: the same (integer points on \(|x|=R\) in \(\mathbb R^3\), caps cut out by balls centred on the sphere).
- Range: all \(R\ge1\) and all \(r>0\); this contains \(r<R^{1-\delta}\), with a constant that does not depend on \(\delta\).
- Uniformity: the supremum over all centres \(w\) is inside \(F_3\); the constant depends on \(\varepsilon\) only.
- The "\(\approx r\)" in the source changes \(r\) by a constant factor, which (1.1) absorbs.
- The second quotation (caps of size \(R^{1/2}\)) is the last line of Theorem 1.1.
- No extra hypothesis on \(R^2\) (no congruence condition, not squarefree). If \(R^2\) is not an integer there are no points.

So the theorem answers the whole question, not a part of it.

## 4. Input and its status

### 4.1 OpenAI's Theorem A
"Vojta's conjecture and strong Bombieri-Lang", OpenAI, 11 December 2026, github.com/openai/math, TeX source read at commit 0a7d702:

> **Theorem A** (Effective truncated Vojta inequality). Let \(X\) be smooth, proper and integral over a number field \(K\). Let \(D\) be a
> reduced divisor with geometric normal crossings, possibly empty, and \(A\) a big line bundle. Given these data, \(S\) and the
> model as above, the height presentations below, an integer \(r\ge1\) and a rational \(\varepsilon>0\), one can compute a proper closed
> \(K\)-subset \(Z\subset X\) containing \(D\) and a positive integer \(C\) such that
> \(h_{K_X+D}(x)\le d(F)+N^{(1)}_S(D,x)+\varepsilon h_A(x)+C\) for every \(x\in(X\setminus Z)(\overline K)\) with \(F=K(x)\) and \([F:K]\le r\).

Take \(K=\mathbb Q\), \(r=1\), \(D=\emptyset\): then \(F=\mathbb Q\), \(d(\mathbb Q)=\log1=0\), \(N^{(1)}=0\), and this is (2.1). Hypotheses match: projective is
proper, geometrically integral is integral, \(L\) is only required to be big in both. **Theorem 2.1 is a special case; nothing is missing.**

### 4.2 The statement checked by the Lean kernel
`OAI.NumberTheory.Vojta.truncated_height_inequality`, proved in the module `OAI.NumberTheory.Vojta.Main`. In words: for a number field
\(K\), a smooth proper integral \(\pi:X\to\operatorname{Spec}K\), an ideal sheaf \(D\) with normal crossings, a line bundle \(A\) that is big, a counting
model, an integer \(r\ge1\) and a **real** \(\varepsilon>0\), there is a closed \(Z\ne X\) containing the support of \(D\) such that for all Weil heights
\(h_{KD}\) of the log canonical bundle and \(h_A\) of \(A\) there is \(C\) with
\(h_{KD}(x)\le\log|\operatorname{disc}F|/[F:\mathbb Q]+\mathrm{count}(D,x)+\varepsilon h_A(x)+C\) for all algebraic points \(x\notin Z\) with field of definition \(F\), \([F:K]\le r\).

I read the definitions in the statement file (about 290 lines) for the case used here:
- \(D\) = unit ideal: the condition "normal crossings" holds with the empty product at every point of a smooth \(X\); the support is empty; the
  counting sum is empty, so it is 0.
- The line bundle attached to the unit ideal is a line bundle with a nowhere vanishing section, so the "log canonical bundle" is the top exterior
  power of the differentials, that is \(K_X\).
- For a rational point the field of definition is \(\mathbb Q\), with discriminant 1.
- "Big" is \(n^{\dim X}\le C\,h^0(X,A^n)\) for infinitely many \(n\), the usual notion. "Weil" is: equal, up to a bounded function, to the Arakelov degree
  of the pulled-back bundle on some proper integral model with a continuous metric, normalized by \([F:\mathbb Q]\). On a projective variety this is the usual
  logarithmic height, and the paper's \(\log|z|_\infty\) for a primitive \(z\) is the case of \(\mathcal O(1)\) on projective space.

So Theorem 2.1 is also a special case of the Lean statement.

### 4.3 Who checked what
- A. Sutherland (public page, last updated 15 December 2026; the passages on this challenge read today): the challenge "TruncatedVojta" passes every check; its three theorems depend
  only on `propext`, `Classical.choice`, `Quot.sound`; 1789 of 1789 modules accepted by Lean's kernel replay and by lean4lean. He adds that whether the
  statements "say what the papers claim is a separate question, not settled by these checks". For the case used here that question is answered in 4.2.
- This project (report on P112, sections 4.3 and 5): the 1,266 OpenAI files that make up the import closure of `OAI.NumberTheory.Vojta.Main` were verified by
  hash and compiled from source, without `sorry` and without extra axioms. By the module counts in that report the module with this theorem is among them, so the kernel accepted it in that build too
  (I rely on that report and did not repeat the build). The replay from an empty environment done there had as targets the theorems of
  the two-torus paper of Zhang and Zhang, which use OpenAI's log-Jacobian estimate and not `truncated_height_inequality` itself. "Theorem V0" in
  that report is the empty-boundary case for bounded degree; Theorem 2.1 is V0 for degree one, except that V0 asks for \(A\) ample and Theorem 2.1 for \(L\) big.
  Both are covered by the Lean statement. (One can also pass from ample to big: \(NL=A'+\text{effective}\) with \(A'\) ample.)
- Today I compared the file `Main.lean` at the commits used by this project and by Sutherland: identical. The statement of the theorem in it is the one in the challenge file.
- Not checked by anybody in public, as far as I found: OpenAI's written proof (AI-generated, unrefereed).

### 4.4 Other cited inputs
- M. Popa, C. Schnell, "On direct images of pluricanonical bundles", Algebra Number Theory 8 (2014), Variant 1.6 (read in arXiv:1405.6125). Refereed. Hypotheses checked in
  item 16 below.
- K. Barreto, L. Price, Hexagon 2612.02325v1 (15 December 2026): AI-generated ("This work is entirely due to GPT-6.3 Astra"), unrefereed, conditional on the
  same inequality (V). It is **not** needed: the paper proves what it uses. See item 23.
- Resolution of singularities, the height machine, generic smoothness, spreading out: standard facts, used as such; I did not open references for them.

## 5. Proof check

Notation of the paper. "Closed by the reader" means that the paper is short at that point and I supply the argument.

**Section 2**

1. *Theorem 2.1 from Theorem A.* **OK** (section 4).
2. *Display (2.2): \(h_D(P)\ge\log p-O(1)\) if \(P\) reduces into \(D\) at \(p\).* **OK.** With \(M\) very ample and \(M-D\) generated by \(t_1,\dots,t_q\), the products \(s_Dt_j\) are integral
   linear forms \(\ell_j(z)\) in primitive coordinates; \(h_{M-D}(P)=\log\max|\ell_j(z)|-\log\gcd_j\ell_j(z)+O(1)\), so \(h_D(P)\ge\log\gcd_j\ell_j(z)-O(1)\). The forms vanish on the
   closure of \(D\) in \(\mathbb P^N_{\mathbb Z}\), hence \(p\) divides all of them. The same line gives \(h_D\ge-O(1)\) off \(D\).
3. *Lemma 2.2, integrality.* **OK.** Every component of the cone \(V_k\subset\mathbb A^{3k}\) has dimension at least \(3k-(k-1)=2k+1\); each fibre of the common value \(t=Q(x_i)\) has
   dimension \(2k\) (products of smooth affine quadrics for \(t\neq0\), of cones for \(t=0\)), so every component dominates the \(t\)-line; the geometric generic fibre is integral, so there is
   one component; it is smooth where \(t\ne0\); a complete intersection has no embedded components. Hence geometrically integral, \(\dim X_k=2k\).
4. *Canonical class.* **OK.** \(-3k+2(k-1)=-(k+2)\).
5. *Singular locus.* **OK.** \(dQ(x_i)=0\) only for \(x_i=0\). A relation between the \(k-1\) gradient rows is supported on zero blocks and has coefficient sum zero if \(x_1\neq0\) (if \(x_1=0\) the sum
   is free). So the rank drops exactly when at least two blocks vanish. With exactly \(s\) zero blocks the common value is 0, the stratum has dimension \(2(k-s)-1\), codimension \(2s+1\ge5\).
   With Cohen-Macaulay this gives normality. The diagonal has no zero block.
6. *Local model.* **OK.** At a point with \(s\) zero blocks fix a coordinate equal to 1 in a nonzero block. By Euler, \(\sum x_a\partial_aQ=2Q=0\) there, so \(Q\) still has a nonzero derivative in the two other
   coordinates. Using \(Q\) of each nonzero block as a parameter and solving for the common value gives an étale map from a neighbourhood to
   \(\mathbb A^{2(k-s)-1}\times V_s\): \(2(k-s-1)+1=2(k-s)-1\) free parameters. It is a base change of an étale map, so it is étale.
7. *Discrepancy and induction.* **OK**, recomputed in two ways. (a) Adjunction on the blow-up of the vertex of \(\mathbb A^{3s}\): \((3s-1)-2(s-1)=s+1\). (b) Cone formula: the exceptional divisor is \(X_s\) with
   normal bundle \(-H\), so \(-(a+1)H=K_{X_s}=-(s+2)H\) and \(a=s+1\). For \(s=2\) this is the value \(5-2=3\) of an ordinary double point of dimension 5. Near a point with zero set \(J\) only the centres \(Z_I\),
   \(I\subset J\), pass; the first is \(Z_J\), the vertex. After it the space is the total space of \(\mathcal O_{X_s}(-1)\) and the other strict transforms are the preimages of \(Z_I\subset X_s\), \(I\subsetneq J\),
   \(|I|\ge2\), in the same order. Since \(s<k\), induction applies; it starts with \(X_1=\mathbb P^2\) and the smooth quadric fourfold \(X_2\). Two centres of the same size meet only in \(Z_{I\cup I'}\), which has
   been blown up before, so the order inside one size does not matter. Every centre is defined over \(\mathbb Q\) and lies in the singular locus. All stages are locally complete intersections, so the relative canonical
   divisors are Cartier, and pullbacks of effective ones are effective: \(G_k\ge0\).

**Section 3**

8. *(3.1).* **OK.** The centre has codimension \(2k-2\) in the smooth locus, coefficient \(2k-3\).
9. *\(H-E\) is generated by the \(x_i-x_1\).* **OK.** The linear space \(x_1=\dots=x_k\) lies in \(X_k\), so the scheme cut out on \(X_k\) by these forms is this plane, reduced. Their pullbacks generate
   \(\mathcal O(H)\otimes\mathcal O(-E)\), which gives a morphism to \(\mathbb P^{3k-4}\), and (3.2) follows by functoriality for every rational point off \(E\).
10. *Lemma 3.1.* **OK.** The point is rational because \(m_i-c\in\mathbb Q^3\); \(S\) may be irrational and does not enter the coordinates. If a prime \(p\) divides \(g\) and \(d\), it divides \(dc\), against the minimality of \(d\).
    From \(g\mid d(m_i-m_1)\) one gets \(g\mid db\), hence \(g\mid b\) and \(\log(b/g)\ge0\). The primitive vector is \(d(m_i-c)/g\); the differences have primitive form \((m_i-m_1)/b\). So a large common factor lowers \(h_H\)
    and never lowers \(h_E\). I tested the exact identity behind the displayed formulas on 200,000 random examples (half of them with \(g>1\)), in integer arithmetic.
11. *\(h_G\ge-O(1)\).* **OK.** No block \(m_i-c\) is zero (\(Q(m_i-c)=S^2\ge1\)), so the lift is over the smooth locus, off the support of \(G\).
12. *(3.5) and the choice of \(k\).* **OK.** \((2k-3)h_E\le(k+3)h_H+O(1)\) with \(h_H\le\log T+O(1)\), \(h_E\ge(\tfrac12+\delta)\log T-O(1)\), and
    \((2k-3)(\tfrac12+\delta)-(k+3)=(2k-3)\delta-\tfrac92\). Both height bounds are used in the right direction. \(k\) depends on \(\delta\) only; \(Y_k\), its exceptional set and all constants depend on \(Q,k,C_0\), not on
    \(c,S,\mathcal M\). The denominator of \(c\) enters only through \(T=S\,d(c)\).
13. *The exceptional set.* **OK.** Its image in \(X_k\) together with the diagonal is a fixed proper closed set that contains \([m_1-c:\dots:m_k-c]\) for all \(k\)-tuples, also with repetitions.
14. *Linear algebra step.* **OK.** A form \(F\) of degree \(D\) vanishes on that set and not on \(X_k\). Every geometric point with \(t\neq0\) can be scaled into \(U^k\), \(U=\{Q=1\}\), so \(F|_{U^k}\ne0\). \(F\) is a sum of products of
    monomials of degree at most \(D\) in each block, so it comes from an element \(\phi\ne0\) of \(V_D^{\otimes k}\). By homogeneity \(F\) vanishes at \(((m_i-c)/S)_i\), so \(\mathrm{ev}^{\otimes k}(\phi)=0\); a tensor power of an injective map of
    vector spaces is injective, so \(\mathrm{ev}\) has a kernel. This gives a polynomial of degree at most \(D\) that vanishes on \(\mathcal M\) and not on the quadric. The quadric is irreducible, so the section is a curve of degree at most \(2D\).

**Section 4 (Proposition 4.1)**

15. *Parameter of the curve.* **OK.** More than \(d^2\) integer points force every degree-\(d\) form through them to vanish on \(C_P\), and the degree-\(d\) forms cut out \(C_P\). So the space of forms is rational, \(C_P\) is defined
    over \(\mathbb Q\), and complex conjugation acts on it. Minors of size at most \(\binom{d+3}3\) with entries at most \(P^d\) give (4.2). A subsequence whose closure \(T\) has minimal dimension, with \(T\) irreducible, meets each
    proper closed subset of \(T\) finitely often. \(T\) is geometrically integral because it has a smooth rational point. The case \(\dim T=0\) (finitely many curves) is included.
    The generic member is geometrically irreducible with at least two points at infinity because both conditions are constructible and hold on a dense set of parameters; at the \(t_P\) the points at infinity come in conjugate pairs.
    This is the only place where "no real point at infinity" is used.
16. *The section on the fibre power.* **OK.** The common factor \([1:x_1:\dots:x_m]\) is the right compactification: \(y_0=0\) exactly when some \(X_{i,0}=0\) (checked from \(y_0X_{i,j}=X_{i,0}y_{i,j}\)). \(U_m\) is open and smooth in the graph
    closure and disjoint from the boundary, so the log resolution can be an isomorphism over it. On the geometric generic fibre, \(h^0(C_0,K+B_0)\ge g-1+\#B_0\ge1\); the exterior product of such forms is a logarithmic form on
    \(C_0^m\), and its pullback has at most simple poles along the preimage of the boundary, which is \(D_m\).
    *Popa-Schnell, Variant 1.6:* \(f:X\to Y\) a morphism of projective varieties, \(X\) normal, \((X,\Delta)\) log canonical, \(B\sim_{\mathbb R}k(K_X+\Delta+f^*H)\) a line bundle, \(H\) ample, \(L\) ample and globally generated; then \(f_*B\otimes L^{l}\) is globally
    generated for \(l\ge k(n+1-t)\), \(t=\sup\{s:H-sL\text{ ample}\}\), \(n=\dim Y\). Here \(X=R_m\) (smooth), \(\Delta=D_m\) (reduced, simple normal crossings), \(k=1\), \(H=L=A\) (the Plücker bundle, very ample), \(t=1\), \(n=s\), \(l=s\).
    All hypotheses hold; the base \(T\) may be singular in their statement. **Closed by the reader:** only \(k=1\) and a log smooth pair occur, so already their Lemma 2.4 (Ambro-Fujino vanishing plus Castelnuovo-Mumford regularity) suffices.
    Global generation descends from \(\mathbb C\) to \(\mathbb Q\) by flat base change. A globally generated sheaf of positive rank has a nonzero section.
17. *(4.4).* **OK.** \(h_{D_m}\le h\circ g+O(1)\le\log P+O(1)\) because \(g^*H_\infty-D_m\) is effective and supported off \(U_m\), and one common denominator 1 serves all entries. With \((s+1)h_A(t_P)\le(s+1)C_d\log P+O(1)\) this is
    \(-(1+(s+1)C_d)\log P-O_m(1)\). The coefficient does not contain \(m\): this is the point of the argument, and it is true. \(T,s,C_d\) are fixed before \(m\).
18. *Blow-up of the small diagonal, (4.5).* **OK.** Codimension \(m-1\), coefficient \(m-2\); the rest of the relative canonical divisor is effective and lies off \(U_m\). \(L_m\) is the pullback of an ample bundle by a map that is
    injective on \(U_m\), so it is big. \(W_m\) is smooth, projective and geometrically integral, so Theorem 2.1 applies. Together: \((m-2)h_{E_m}(z)\le(2+(s+2)C_d)\log P+O_m(1)\).
19. *Order of the choices.* **OK.** \(T\), then \(m\) by (4.6), then \(R_m,W_m\), the exceptional set and \(\Phi\), then \(P\to\infty\), then \(p\). \(\Phi\) is not zero on \(U_m\), and \(U_m\to T^\circ\) is open, so \(\Phi(t_P,\cdot)\ne0\) on the fibre for all late \(P\).
20. *The prime.* **OK.** \(t_P\) and each retained \(x\) have \(O_m(1)\) bad primes in \([P^{\rho/6},2P^{\rho/6}]\), because a nonzero integer of size \(P^{O(1)}\) has \(O(1)\) prime factors of that size, and the number of primes there tends to infinity. Averaging gives a prime
    that is good for half of the points. \(p^3\le8P^{\rho/2}\) classes leave \(\gg P^{\rho/2}\) points in one class.
    **Closed by the reader** (reduction into \(E_m\)): over \(\mathbb Z[1/N]\) the model \(\mathcal U\) is a locally closed subscheme of \(\mathcal T^\circ\times\mathbb A^3\), smooth over \(\mathcal T^\circ\); the blow-up \(\mathcal B\) of \(\mathcal U_m\) along the diagonal is an open subscheme of a projective model of \(W_m\), and its
    exceptional divisor is flat over \(\mathbb Z[1/N]\), hence is the closure of \(E_m\) there. The tuple is a \(\mathbb Z_{(p)}\)-point of \(\mathcal U_m\); since \(\mathcal B\to\mathcal U_m\) is proper, its lift is a \(\mathbb Z_{(p)}\)-point of \(\mathcal B\). Congruent entries over the same reduced
    parameter are equal in \(\mathcal U(\mathbb F_p)\), so the reduction lies on the diagonal and the lift reduces into \(E_m\). Now (2.2) gives \(h_{E_m}(z)\ge\log p-O_m(1)\).
21. *\(\Phi\) does not vanish on \(S_P^m\).* **OK.** On an irreducible curve of degree at most \(d\) a polynomial of degree at most \(e\) has at most \(de\) zeros or vanishes identically; one variable at a time gives the claim as soon as \(\#S_P>de\).
    This is where dimension one is used.
22. *Contradiction.* **OK.** \(((m-2)\rho/6-2-(s+2)C_d)\log P\le O_m(1)\) contradicts (4.6).
23. *The remark that Proposition 4.1 is a special case of Barreto-Price.* **True** (read: Corollary 1.4, Lemma 2.3, the definition (1.2) of \(a^+_{\log}\)). Lemma 2.3: \(a^+_{\log}(Y)=\max(0,(2-2g-h)/\deg Y)\) for a geometrically integral curve with \(h\) geometric
    points of its smooth model over infinity. A curve over \(\mathbb Q\) without real points at infinity has \(h\ge2\), so the value is 0; points have value 0. Corollary 1.4 with \(b=0\) gives \(\ll_{D,\varepsilon}P^\varepsilon\), uniformly for closed sets \(V\) of degree at most \(D\) over \(\mathbb Q\).
    It can even be applied directly to the curve of Proposition 3.2: the polynomials of degree at most \(D\) that vanish on the (integral) translated set form a space with a rational basis, so the auxiliary polynomial can be taken rational.
    Their hypothesis (V) is Theorem 2.1. This is a second route for Section 4 only; it has the same deep input, and I did not check the proof of Barreto and Price.

**Section 5**

24. *Small caps.* **OK.** A ball of radius \(u\le s=T^{1/2-\delta}\) gives diameter at most \(2s\), so \(C_0=1\). After translation by a point of the set the coordinates are integers of size at most \(2u\), and the form at infinity is still \(Q\), which has no
    real zero. The curve has at most \(2D\) components of degree at most \(2D\); Proposition 4.1 with \(P=2+2u\) gives (5.1), uniformly in \(c\). For \(T<T_0\) or \(S<1\) the ellipsoid lies in a ball of bounded radius and has \(O(1)\) integer points.
25. *Covering.* **OK.** A cap of chordal radius \(a\) on a sphere of radius \(S\) has area exactly \(\pi a^2\). A maximal \(\tau\)-separated set has disjoint caps of area \(\pi\tau^2/4\) inside a region of area \(O_Q(\min(S^2,(r+\tau)^2))\). This gives
    \(O_Q(1+r^2/s^2)\) balls of radius \(s\), also when \(\tau=S\).
26. *Exponents.* **OK.** \(r^2/s^2=r^2T^{-1+2\delta}\); for \(r>s\), \(T^{2\delta}\le r^{2\delta/(1/2-\delta)}\le r^{8\delta}\le r^{\varepsilon/2}\) for \(\delta=\min(\varepsilon/16,1/4)\). With \(\rho=\varepsilon/2\) this is (1.2). For \(r\le s\) use (5.1) with \(u=r\).
27. *From Theorem 1.2 to Theorem 1.1.* **OK.** \(A=I\), \(c=0\), \(d(0)=1\): for \(r\le2R\), \((1+r)^\varepsilon\le(3R)^\varepsilon\). For \(r>2R\) the ball of radius \(2R\) around \(w\) already contains the sphere, and the bound for \(2R\) is smaller than the bound for \(r\).
28. *Theorem 1.2 (ii) and Corollaries 1.3, 1.4* (not needed for the question). **OK.** If the space of polynomials of degree at most 2 vanishing on the translated set is spanned by \(F\), then \(F\) is proportional to a rational polynomial, so \(A\) is
    projectively rational and \(c\) is rational. Otherwise a second polynomial gives a curve of degree at most 4. In Corollary 1.4 the centre \(-a/q\) has denominator \(q/g\), which gives \(gr^2/(Rq^2)\).

**Remarks, without effect on the result.** (a) The constants are ineffective, because Section 4 argues by contradiction. (b) The input is used only with \(\eta=1\), for \(Y_k\) (\(k\) depending on \(\varepsilon\)) and for the varieties \(W_m\). (c) The exponent is
consistent with counting: \(X_k\) has about \(B^{k+2}\) points of height at most \(B\), and closeness \(R^{1/2-\delta}\) of \(k\) points costs \(R^{-(2k-2)(1/2+\delta)}\), which leaves \(R^{3-(2k-2)\delta}\), negative for large \(k\). (d) For small \(k\) the balance
\((2k-3)(\tfrac12+\delta)-(k+2)\) is negative and nothing follows; the gain comes from many points in one projective space with one common factor.

**Independent test** (proves nothing). Exact integer count of \(\max_{w\in E(n)}\#\{x\in E(n):|x-w|\le2n^{1/4}\}\), which is at least \(F_3(R,R^{1/2})\) for \(R=\sqrt n\):

| \(n\) | largest \(\#E(n)\) | \(\max F_3(R,R^{1/2})\) lies between |
|---|---|---|
| all \(n\le20000\) | 3024 | 13 and 35 |
| \(10^6<n\le10^6+1000\), all | 23136 | 17 and 40 |
| 15 values of \(n\) near \(10^8\) | 196992 | 16 and 35 |

The rows have different sample sizes (16669, 834 and 15 nonempty shells), so this is a consistency check, not evidence for a growth rate.

## 6. Source status

- Preprint, unrefereed, one human author. Zenodo 25675017, published 27 December 2026; it is the only version there. The same text is Hexagon 2612.08516v1 (26 December 2026; only version, not withdrawn, no change note except "Initial deposit"); the extracted
  texts agree. A public repository of the author has the same files (equal SHA-256 for the PDF on Zenodo and for the TeX source on Hexagon). Not found on arXiv.
- AI use: "Codex assisted in developing, checking and writing the arguments in this research draft. The author takes full responsibility for its contents." On Hexagon: "A mix of human-written and AI-generated"; "Some parts of this contribution, but not all, have
  been checked and understood by a human." So by the rule of the collection the proof needed a check by this project; this report is one.
- No formal proof of Theorem 1.1. No erratum and no dispute found in a quick search (Zenodo, Hexagon, arXiv, 31 December 2026).
- No independent proof found in the same search. A later paper of the same author (Hexagon 2612.09966v1, 28 December 2026, tubes instead of caps) cites this one and is not independent.

## 7. Verdict

**CONFIRMED-SOLVED-CONDITIONAL.** Theorem 1.1 answers the question as stated, in full. Proof checked: 28 items, no ERROR, no open GAP; two short points closed by the reader (items 16 and 20). The result rests on the
rational-point, empty-boundary case of OpenAI's Theorem A. That case is a special case of the Lean theorem `truncated_height_inequality`, whose proof was replayed by an independent verifier with the three standard axioms only.

What a sceptic should keep in mind:
1. Everything deep is in that one input, used on varieties of large dimension (\(2k\) with \(k>3/2+9/(4\delta)\), and \(W_m\)). If the input falls, the whole result falls with it.
2. The assurance for the input is formal, not human: the written proof is AI-generated and unrefereed.
3. The author declares only partial human understanding; the assurance for Sections 2-5 is the check by this project.

## 8. Suggested catalog text

*Solution column.* Solved (claimed): Z. Wang, "The Bourgain-Rudnick cap bound from Vojta's height inequality", Zenodo 25675017 (27 December 2026; also Hexagon 2612.08516v1), Theorem 1.1: \(F_3(R,r)\ll_\varepsilon R^\varepsilon(1+r^2/R)\) for all \(R\ge1\) and \(r>0\), uniformly in the
centre; in particular caps of size \(R^{1/2}\) contain \(\ll R^\varepsilon\) lattice points. Unrefereed, AI-assisted, proof checked by this project; it uses the rational-point case of OpenAI's Theorem A (Vojta's height inequality, with a Lean proof replayed by an independent verifier).

*Previous results (plain LaTeX).*

```latex
Z.~Wang (Zenodo 25675017, 27 December 2026, Theorem 1.1; unrefereed, AI-assisted) proves the conjecture for all $R\ge 1$ and $r>0$, uniformly in the
center: $F_3(R,r)\ll_\varepsilon R^\varepsilon(1+r^2/R)$. The proof encodes $k$ lattice points of a small cap as one rational point on the complete intersection
$Q(x_1)=\dots=Q(x_k)$ in $\mathbb P^{3k-1}$, blown up along its diagonal, and applies Vojta's height inequality for rational points with empty boundary
(OpenAI, ``Vojta's conjecture and strong Bombieri--Lang'', 11 December 2026, Theorem A, which has a Lean proof). This puts the points of a cap of size
$R^{1/2-\delta}$ on a curve of bounded degree without real points at infinity; a second application of the same inequality bounds the integer points on such curves
by $O(R^\varepsilon)$. This project checked the proof; the result is conditional only on the quoted inequality.
```
