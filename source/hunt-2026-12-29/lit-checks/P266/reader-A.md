# P266, reader A: report on Zenodo 25675017 (Z. Wang)

*Report of an AI agent (Grok Bot using Grok Build), 31 December 2026: one of two independent reports on the preprint "The Bourgain–Rudnick cap bound from Vojta's height inequality". The summary is in [P266.md](../P266.md). No human has checked it. sha256 of the original report: 40fe1fe6026067b37a9034b67c4e1cbd3bbcd17521b45b9683b35b51b9672275.*

31 December 2026. Paper checked: Ziming Wang, "The Bourgain–Rudnick cap bound from Vojta's height inequality", Zenodo 25675017,
12 pages. I read the proof line by line as a referee. A second reader works independently; I have not seen his report.

**Verdict: CONFIRMED-SOLVED-CONDITIONAL.** Theorem 1.1 answers the question as stated: all \(R\ge1\), all \(r>0\), all centres, all
\(\varepsilon>0\). I found no error and no open gap; the few short steps I had to fill in are marked "closed by the reader". The
proof rests on one named input: Theorem A of OpenAI's preprint "Vojta's conjecture and strong Bombieri–Lang", for rational points and
empty boundary. That input is a special case of a theorem with a Lean proof, which an independent party has replayed through
several proof checkers. No conjecture is assumed.

## 1. Question as stated

J. Bourgain, Z. Rudnick, arXiv:1105.0018, Section 2.2 (read again in the arXiv version, p. 8). For \(R\gg1\) and \(r=o(R)\) the cap
\(C(R\zeta,r)\) is the intersection of the sphere \(|x|=R\) with the ball of radius \(\approx r\) around \(R\zeta\), and
\(F_3(R,r)=\max_{\zeta\in S^2}\#\,\mathbb Z^3\cap C(R\zeta,r)\). After (2.5):

> "It is natural to conjecture that \(F_3(R,r)\ll R^\epsilon\big(1+\frac{r^2}{R}\big)\) for \(r<R^{1-\delta}\)."

In the introduction: "Partition the sphere \(\lambda S^2\) into sets \(C_\alpha\) of size \(\lambda^{1/2}\) ... one may expect that
\(\#C_\alpha\cap\mathcal E\ll\lambda^\epsilon\)."

An answer is: for all \(\varepsilon,\delta>0\) a constant \(C\) such that every cap of size \(r<R^{1-\delta}\), with any centre on the
sphere, has at most \(CR^\varepsilon(1+r^2/R)\) integer points. The second quotation is the case \(r=R^{1/2}\).

## 2. Source and theorem (verbatim)

With \(F_3(R,r)=\sup_{w\in RS^2}\#\{m\in\mathbb Z^3:|m|=R,\ |m-w|\le r\}\):

> **Theorem 1.1.** For every \(\varepsilon>0\), \(R\ge1\) and \(r>0\),
> \[F_3(R,r)\lesssim_\varepsilon R^\varepsilon\Big(1+\frac{r^2}{R}\Big).\tag{1.1}\]
> In particular \(F_3(R,\sqrt R)\lesssim_\varepsilon R^\varepsilon\).

It is deduced from Theorem 1.2(i): for a projectively rational positive definite \(A\) and \(c\in\mathbb Q^3\) with least denominator
\(d(c)\), "\(N_A(c,w;R,r)\lesssim_{A,\varepsilon}(1+r)^\varepsilon\big(1+\frac{r^2}{R\,d(c)}\big)\)", where \(N_A(c,w;R,r)\) counts
\(x\in\mathbb Z^3\) with \((x-c)^TA(x-c)=R^2\), \(|x-w|\le r\).

## 3. Match

The same function \(F_3\), every centre \(w\) on the sphere, every \(\varepsilon\). The range is larger than asked (all \(r>0\), no
\(\delta\)). The constant depends on \(\varepsilon\) only. The case \(r=R^{1/2}\) is included and stated. Both quotations on the sheet are
answered in full; so is the box version of Bourgain, Rudnick and Sarnak (boxes of size \(n^{1/4}=R^{1/2}\)), since a box lies in
a ball of radius \(O(R^{1/2})\).

## 4. Input and its status

**What is used.**

> **Theorem 2.1 (OpenAI).** Let \(Y\) be a smooth projective geometrically integral variety over \(\mathbb Q\) and let \(L\) be a big
> line bundle on \(Y\). For every rational \(\eta>0\) there are a proper closed subset \(Z\subsetneq Y\) and a constant \(C\) such that
> \(h_{K_Y}(P)\le\eta h_L(P)+C\), \(P\in Y(\mathbb Q)\setminus Z\).

It is used with \(\eta=1\) only, for the varieties \(Y_k\) (Section 3) and \(W_m\) (Section 4).

**The written source.** Theorem A of the OpenAI preprint (11 December 2026; I read it in the PDF at the revision the paper links):
"Let \(X\) be smooth, proper and integral over a number field \(K\). Let \(D\) be a reduced divisor with geometric normal crossings,
possibly empty, and \(A\) a big line bundle. Given ... an integer \(r\ge1\) and a rational \(\varepsilon>0\), one can compute a proper
closed \(K\)-subset \(Z\subset X\) containing \(D\) and a positive integer \(C\) such that
\(h_{K_X+D}(x)\le d(F)+N^{(1)}_S(D,x)+\varepsilon h_A(x)+C\) for every \(x\in(X\setminus Z)(\overline K)\) with \(F=K(x)\) and
\([F:K]\le r\)", where \(d(F)=\log|\mathrm{Disc}\,F|/[F:\mathbb Q]\).

**The statement checked by the Lean kernel.** It is `OAI.NumberTheory.Vojta.truncated_height_inequality`: for every number field
\(K\), every smooth, proper, integral \(X/K\), every \(D\) with normal crossings étale locally, every big line bundle \(A\), every model used
for counting, every integer \(r\ge1\) and every real \(\varepsilon>0\) there is a proper closed \(Z\supseteq\operatorname{Supp}D\) such that
for all Weil heights \(h_{K_X+D}\), \(h_A\) there is \(C\) with the inequality above for all algebraic points \(x\notin Z\) with
\([K(x):K]\le r\). (Not the effectivity: that is a separate Lean theorem, and it is not needed here.)

**Is Theorem 2.1 a special case? Yes, and nothing is missing.** Take \(K=\mathbb Q\), \(X=Y\), \(r=1\), \(\varepsilon=\eta\), \(A=L\), and
for \(D\) the unit ideal sheaf. In the formal text:
- the normal crossings condition allows an empty product of parameters, so \(D=\emptyset\) is allowed (\(Y\) is regular);
- the "log canonical bundle" is then isomorphic to \(K_Y\) (top exterior power of the Kähler differentials);
- the counting term is a sum over places where the point meets the closure of the empty set, so it is \(0\);
- a rational point has field of definition \(\mathbb Q\), and \(\log|\mathrm{disc}\,\mathbb Q|=0\);
- "big" is the usual growth of sections, and the height is the normalized Arakelov degree, which is the absolute logarithmic Weil
  height up to \(O(1)\).

I read these definitions in the challenge file. They are the standard ones. The translation to the classical height machine is
routine but not itself formalized.

Relation to "Theorem V0" in the project's P112 record (empty boundary, bounded degree, ample \(A\)): Theorem 2.1 is V0 for
\(K=\mathbb Q\), degree one, except that \(L\) is big, not ample. It follows directly from Theorem A. It also follows from V0: if
\(nL-A\) is effective, then \(h_A\le nh_L+O(1)\) off a proper closed set; use V0 with \(\varepsilon=\eta/n\).

**Who checked it.** A. V. Sutherland's page (last updated 15 December 2026, unchanged today) reports for this theorem: every check
passes; axioms `propext`, `Classical.choice`, `Quot.sound` only; replay of all 1,789 modules by Lean's kernel and by lean4lean;
comparator with several external checkers. This project compiled the same 1,266 modules from source on 21 December for P112. Its own
kernel replays then covered the declarations used by the Zhang–Zhang theorem, not this theorem as such; the replay of the theorem
itself is Sutherland's. Today the preprint, the solution module and the challenge file are unchanged on the main branch of the
OpenAI repository (last commit 27 December). The preprint is AI-generated and unrefereed. I did not check its written proof.

## 5. Proof check

Labels: OK; closed by the reader (true, argument supplied here); GAP; ERROR. No GAP and no ERROR remain.

### Section 2: the equal-norm varieties
\(X_k\subset\mathbb P^{3k-1}\) is given by \(Q(x_i)=Q(x_1)\), \(2\le i\le k\); \(V_k\) is its affine cone.

1. **Integral, dimension \(2k\). OK.** \(V_k\to\mathbb A^1\) (common value \(t\)) has fibres of dimension \(2k\), products of \(k\) integral
   surfaces. Every component of \(V_k\) has dimension at least \(2k+1\), so none lies over one value of \(t\). \(V_k\) is a complete
   intersection, generically reduced, with integral geometric generic fibre; so it is geometrically integral.
2. **Canonical class. OK.** \(-3k+2(k-1)=-(k+2)\).
3. **Singular locus. OK.** \(\nabla Q(x)=0\) only at \(x=0\). A relation between the rows of the Jacobian is supported on zero blocks with
   coefficient sum \(0\), so the rank drops exactly when at least two blocks vanish. With exactly \(s\) zero blocks the locus has
   dimension \(2(k-s)-1\), codimension \(2s+1\ge5\). Normality follows from Serre's criterion. On the diagonal no block is zero.
   (I also checked "rank drop = two zero blocks" by enumeration over \(\mathbb F_3,\mathbb F_5\) for \(k=3\).)
4. **Local model \(\mathbb A^{2(k-s)-1}\times V_s\). OK.** In a chart of a nonzero block, Euler's identity shows that \(t\) is a local
   parameter there; the other nonzero blocks are smooth over the \(t\)-line of relative dimension 2. So the nonzero blocks form a
   smooth family over the \(t\)-line of relative dimension \(1+2(k-s-1)=2(k-s)-1\).
5. **Discrepancy \(s+1\). OK, recomputed twice.** By adjunction in the blow-up of \(\mathbb A^{3s}\): \(3s-1-2(s-1)=s+1\). On the total
   space of \(\mathcal O_{X_s}(-1)\): \(K=p^*(K_{X_s}+H)=-(s+1)p^*H=(s+1)E\), because \(\mathcal O(E)=p^*\mathcal O(-1)\). For \(s=2\) this is
   the quadric cone in \(\mathbb A^6\), discrepancy \(6-1-2=3\).
6. **Induction. OK.** Through a point with zero set \(I_0\), \(|I_0|=s\), pass only the centres \(Z_J\), \(J\subseteq I_0\). The first is the
   vertex of \(V_s\); the later ones are the preimages of the centres on \(X_s\) with proper \(J\), in the same order. \(X_1=\mathbb P^2\)
   and \(X_2\) (a smooth quadric) start the induction. Pullbacks of effective Cartier divisors are effective. The centres are
   defined over \(\mathbb Q\) and lie in the singular locus.
7. **Second proof of effectivity (by the reader).** The divisor \(S=\{t=0\}\) in \(V_k\) is a product of \(k\) quadric cones \(\{Q=0\}\). Each
   cone has a crepant resolution (discrepancy \(3-1-2=0\)), so \(S\) is canonical. By a theorem of Stevens (J. Kollár, "Singularities of
   pairs", arXiv:alg-geom/9601026, Theorem 7.9: if \(\omega_X\) is locally free and \(S\subset X\) is a Cartier divisor, then \(S\) is
   canonical if and only if \((X,S)\) is canonical near \(S\)), \(V_k\) is canonical near \(S\); elsewhere it is smooth. Locally
   \(V_k\setminus0\) is \(X_k\times\mathbb G_m\), so \(X_k\) is canonical. Hence *every* resolution over \(\mathbb Q\) that is an isomorphism over
   the smooth locus has \(K=\sigma^*K_{X_k}+(\text{effective})\). Lemma 2.2 does not depend on the explicit blow-up.
8. **(2.2), \(h_D(P)\ge\log p-O(1)\). OK.** With \(M\) and \(M-D\) as in the text, the linear forms \(s_D\cdot H^0(M-D)\) vanish on the closure of
   \(D\) in the integral model, so their values at primitive coordinates are divisible by \(p\); compare \(h_M\) and \(h_{M-D}\).

### Section 3: repulsion
9. **\(K_{Y_k}=-(k+2)H+(2k-3)E+G\). OK.** The diagonal is a plane in the smooth locus, of codimension \(2k-2\).
10. **\(H-E\) is globally generated. OK.** The \(3(k-1)\) forms \(x_i-x_1\) cut out the diagonal scheme-theoretically on \(X_k\) (the
    equations of \(X_k\) become trivial on that plane), so they generate its ideal sheaf times \(\mathcal O(1)\). This gives (3.2).
11. **Lemma 3.1. OK.** \(\gcd(g,d)=1\) by minimality of \(d\); \(g\mid d(m_i-m_1)\), so \(g\mid b\). The factor \(1/g\) cancels between the two
    heights and \(b/g\ge1\) has the good sign. \(S\) enters only through \(\max|m_i-c|_\infty\sim_QS\); the point \([m_1-c:\dots:m_k-c]\) is
    rational even if \(S\) is irrational. (Tested exactly on 79,613 random triples with random rational centres: no failure.)
12. **\(h_G\ge-O(1)\). OK.** All blocks are nonzero because \(S\ge1\), so the point is over the smooth locus, off \(\operatorname{Supp}G\).
13. **(3.5). OK.** \((2k-3)(\tfrac12+\delta)-(k+3)=(2k-3)\delta-\tfrac92\). So \(k\) depends on \(\delta\) only; then \(Y_k\), \(Z\), \(D\), \(T_0\) are fixed. They do
    not depend on \(c\), \(S\) or the set \(\mathcal M\).
14. **From tuples to one curve. OK.** The form of degree \(D\) is not zero on \(U^k\), \(U=\{Q=1\}\), since every point of \(X_k\) with \(t\ne0\) has a
    representative in \(U^k\) (scale by \(t^{-1/2}\)). Its restriction lies in \(V_D^{\otimes k}\) and vanishes on all of \(\mathcal T^k\) (constant tuples
    are covered by adding the diagonal). If \(V_D\to\mathbb C^{\mathcal T}\) were injective, its \(k\)-th tensor power would be too. So some
    polynomial of degree at most \(D\) vanishes on \(\mathcal M\) and not on the quadric, and \(\mathcal M\) lies on a curve of degree at most \(2D\).
    The curve may have complex coefficients; Proposition 4.1 allows that.

### Section 4: integer points on curves without real points at infinity
15. **Start. Closed by the reader.** If the bound fails, the counterexamples have \(P\to\infty\), since the count is at most \((2P+1)^3\).
16. **The curve is defined over \(\mathbb Q\), and (4.2). OK.** With more than \(d^2\) points, the forms of degree \(d\) through the points are
    the forms through the curve, and they cut it out (cones from general vertices). Minors of a matrix with entries at most \(P^d\)
    give \(h(t_P)\le C_d\log P+O(1)\), \(C_d=d\binom{d+3}3\).
17. **Minimal closure \(T\). OK.** \(T\) has a smooth rational point, so it is geometrically integral. Each proper closed subset contains
    only finitely many of the \(t_P\). \(T\) may be a point; the argument covers this.
18. **The family. OK.** Constructibility and density give a geometrically integral generic curve. **Closed by the reader:** for late
    \(P\) the fibre of the reduced family over \(t_P\) is \(C_P\) itself, being a curve inside the irreducible curve \(C_P\).
19. **Two points at infinity. OK.** \(C_P\) is defined over \(\mathbb Q\), it meets the plane at infinity, and complex conjugation has no fixed
    point there. The condition is constructible, so the geometric generic curve has at least two points at infinity.
20. **Fibre powers and boundary. OK.** One common homogenizing coordinate serves all \(m\) entries. The relations \(y_0X_{i,j}=X_{i,0}y_{i,j}\)
    show that \(\operatorname{Supp}D_m\) is where some entry is at infinity. This is why the boundary costs \(\log P\) once and not \(m\) times.
21. **Logarithmic form. OK.** \(h^0(C_0,K+B_0)=g-1+\#B_0\ge1\) for \(\#B_0\ge2\). Its exterior product pulls back to a nonzero section of \(K+D_m\) on
    the geometric generic fibre, because the preimage of \(B_0\) under each coordinate map lies in \(D_m\).
22. **Popa–Schnell, Variant 1.6. OK, read in arXiv:1405.6125.** It needs a morphism of complex projective varieties \(f:X\to Y\) with \(X\)
    normal, a log canonical pair \((X,\Delta)\), \(B\sim k(K_X+\Delta+f^*H)\) with \(H\) ample, and \(L\) ample and globally generated; then
    \(f_*B\otimes L^{\otimes l}\) is globally generated for \(l\ge k(\dim Y+1-t)\), \(t=\sup\{s:H-sL\text{ ample}\}\). Here \(k=1\), \(H=L=A\) (the Plücker
    bundle, very ample), \(t=1\), \(l=s=\dim T\). \(R_m\) is smooth and \(D_m\) is reduced with simple normal crossings. The base may be
    singular. So \(K_{R_m}+D_m+(s+1)f^*A\) has a nonzero section, also over \(\mathbb Q\).
23. **(4.4). OK.** \(h_{D_m}(y)\le h([1:x_1:\dots:x_m])+O(1)\le\log P+O(1)\), so the coefficient \(1+(s+1)C_d\) does not depend on \(m\).
24. **(4.5), (4.6). OK.** The relative small diagonal has codimension \(m-1\), so \(E_m\) has coefficient \(m-2\). \(L_m\) is the pullback of an
    ample class under a generically injective map, so it is big. \((1+C_d)+(1+(s+1)C_d)=2+(s+2)C_d\). \(T\), \(s\), \(C_d\) are fixed before \(m\).
25. **Prime and residue class. OK.** A fixed entry is bad for \(O_m(1)\) primes in \([P^{\rho/6},2P^{\rho/6}]\), since the numbers involved have
    height \(O(\log P)\). So one prime is good for half of the entries, and some class modulo \(p\) keeps \(\gtrsim P^\rho/p^3\gtrsim P^{\rho/2}\) of them.
    \(\Phi\), \(m\) and the exceptional sets are fixed before \(p\) and \(P\).
26. **Choice of the tuple. OK.** A polynomial of block degree \(e\) that vanishes on \(\mathcal S_P^m\), \(\#\mathcal S_P>de\), vanishes on \(C_P^m\) (one block
    at a time). This contradicts \(\Phi\ne0\) on the fibre. The chosen point is off the diagonal, reduces into it modulo \(p\), and its lift
    reduces into \(E_m\) by properness of the blow-up. So \(h_{E_m}\ge\log p-O_m(1)\), and (4.6) is contradicted.
27. **The remark that Proposition 4.1 is a case of Barreto–Price. True.** Lemma 2.3 of Hexagon 2612.02325v1 gives
    \(a^+_{\log}(Y)=\max(0,(2-2g-h)/\deg Y)\) for a curve with \(h\) geometric points over infinity on its smooth model. Here \(h\ge2\), so the
    threshold is \(0\). Corollary 1.4 with \(b=0\) gives \(\ll_{s,D,\varepsilon}P^\varepsilon\), uniformly in curves over \(\mathbb Q\) of degree at most
    \(D\). A complex curve that is not defined over \(\mathbb Q\) has at most \(d^2\) integer points by step 16. I read their proof in the case
    of curves and found no error. It is a second route to Section 4, but with the same input (their hypothesis (V) is Theorem 2.1),
    and the text is AI-generated ("Human understanding: some parts", "not been formally verified").

### Section 5: the cap estimate
28. **Small balls, (5.1). OK.** Translation by one integer point of the set keeps integrality, degree and the points at infinity, and
    makes all coordinates at most \(2u\). There are at most \(2D\) components, each covered by Proposition 4.1 with degree at most \(2D\).
29. **Small \(T\) and \(S<1\). OK.** The ellipsoid then lies in a ball of bounded radius.
30. **Covering. OK.** Caps of chordal radius \(\tau/2\) have area exactly \(\pi\tau^2/4\), so \(O_Q(1+r^2/s^2)\) balls of radius \(s=T^{1/2-\delta}\) suffice.
31. **Exponents. OK.** \(1+r^2/s^2\le T^{2\delta}(1+r^2/T)\) and \(T<r^{1/(1/2-\delta)}\) for \(r>s\). With \(\delta=\min(\varepsilon/16,1/4)\) the loss is at most
    \(r^{8\delta}\le r^{\varepsilon/2}\).
32. **Theorem 1.2 to Theorem 1.1. OK.** \(A=I\), \(c=0\), \(d=1\). For \(r\le2R\), \((1+r)^\varepsilon\le(3R)^\varepsilon\). For \(r>2R\) use \(r=2R\):
    \(1+4R\le1+r^2/R\).
33. **Not needed for P266, also checked: Theorem 1.2(ii), Corollaries 1.3 and 1.4. OK.**

### Tests that prove nothing but could have failed
- *The method in other dimensions.* For spheres in \(\mathbb R^n\) the same computation gives \(K=-((n-2)k+2)H+((n-1)(k-1)-1)E+G\), so the
  critical radius is \(R^{1/(n-1)}\), where the expected number \(r^{n-1}/R\) is 1. For \(n=2\) it gives arcs of length \(R^{1-\delta}\), as expected.
- *Polynomial families.* Take \(x_i(t)=t^3a+tb_i+c_i\) of equal norm for all \(t\) (differences \(\approx R^{1/3}\)). The conditions force
  \((b_i,c_i)\) onto a curve, as Proposition 3.2 predicts. For \(x_i(t)=t^2a+tb_i+c_i\) (differences \(\approx R^{1/2}\)) they leave a
  surface. So the exponent \(1/2\) in Proposition 3.2 is natural.
- *Exact counts.* The table gives the maximum, over lattice centres \(w\) on the sphere \(|x|^2=n\), of the number of lattice points of
  the sphere within \(2\lfloor R\rfloor^{1/2}\) of \(w\) (integer arithmetic). It bounds the number in every cap of radius
  \(\lfloor R\rfloor^{1/2}\), with any centre.

| \(n=R^2\) | 10001 | 100001 | 1000001 | 100000001 | 999999998 |
|---|---|---|---|---|---|
| lattice points on the sphere | 1920 | 5520 | 12384 | 196992 | 291024 |
| maximum within \(2\lfloor R\rfloor^{1/2}\) | 25 | 28 | 24 | 35 | 24 |

## 6. Source status

- Zenodo 25675017 (DOI 10.5281/zenodo.25675017), registered 27 December 2026, one version. The same text is Hexagon 2612.08516v1
  (26 December 2026), with TeX source; I compared the two texts and found no difference in content. The author's public repository
  has one commit (27 December) with the same files. Not on arXiv as far as I could find. Unrefereed.
- Author: one human author (Beijing University of Posts and Telecommunications). AI use, verbatim: "Codex assisted in developing,
  checking and writing the arguments in this research draft. The author takes full responsibility for its contents." The Hexagon
  record says "A mix of human-written and AI-generated text" and "Human understanding: some parts". By the rule of the collection
  the claim therefore needs a check by this project; section 5 is such a check. The paper has no formal proof of its own.
- No erratum, withdrawal, dispute or independent proof found (Hexagon, Palomar and arXiv metadata, arXiv search by date, the author's
  repository; 31 December 2026). The Zenodo page itself was rate-limited today; the version data come from DataCite.
- Second source used: K. Barreto, L. Price, Hexagon 2612.02325v1 (15 December 2026), see step 27.

**Limits of this check.** I did not check the proof of OpenAI's Theorem A, and I did not rerun its Lean proof today. Hironaka's theorem,
the standard facts on heights and constructible sets, and the proof of the Popa–Schnell theorem are used as cited.

## 7. Verdict

**CONFIRMED-SOLVED-CONDITIONAL.** The theorem answers the question as stated, in a larger range, and its proof is complete given
Theorem 2.1. The word "conditional" refers to that one named input, not to a conjecture: Theorem 2.1 is an exact special case
(\(K=\mathbb Q\), empty boundary, degree one) of `OAI.NumberTheory.Vojta.truncated_height_inequality`, which has a Lean proof replayed by
an independent party. If the collection accepts such a formal proof for the input, as its rule does for a claimed solution
itself, the problem can be recorded as solved, with the label "claimed" because the paper is unrefereed.

The most serious points:
1. Everything rests on OpenAI's Theorem A, twice (for \(Y_k\) and for \(W_m\)). The source is AI-generated and unrefereed. What supports it
   is the Lean proof, not a human reading of the written proof.
2. The paper is unrefereed and AI-assisted, and its Hexagon record says that only some parts were checked and understood by a
   human. Its correctness rests on checks like this one.
3. The most compressed parts are the resolution in Lemma 2.2 and the family argument in Sections 4.2–4.4. I checked both in detail;
   Lemma 2.2 has a second proof (step 7), and Proposition 4.1 has a second route (step 27) with the same input.

## 8. Suggested catalog text

*Solution column.* Solved (claimed): Z. Wang, "The Bourgain–Rudnick cap bound from Vojta's height inequality", Zenodo 25675017
(27 December 2026; also Hexagon 2612.08516v1), Theorem 1.1, proves \(F_3(R,r)\ll_\varepsilon R^\varepsilon(1+r^2/R)\) for all \(R\ge1\), all \(r>0\) and
all centres, so caps of size \(R^{1/2}\) contain \(\ll_\varepsilon R^\varepsilon\) lattice points (unrefereed, AI-assisted; proof checked by this
project; it uses the rational-point, empty-boundary case of Theorem A of OpenAI's AI-generated preprint "Vojta's conjecture and
strong Bombieri–Lang", which has a Lean proof replayed by an independent party).

*Previous results (LaTeX).*

```latex
Z.~Wang (Zenodo 25675017, 27~December 2026; also Hexagon 2612.08516v1; unrefereed, AI-assisted) proves the conjecture:
$F_3(R,r)\ll_\varepsilon R^\varepsilon(1+r^2/R)$ for all $R\ge1$ and $r>0$, uniformly in the centre of the cap (Theorem~1.1).
The proof encodes $k$ lattice points of equal norm as one rational point on a complete intersection of quadrics, blows up the
diagonal, and applies the height inequality $h_{K_Y}\le h_L+O(1)$ outside a proper closed set; caps of radius $R^{1/2-\delta}$
then lie on curves of bounded degree, which carry $O(R^\varepsilon)$ integer points. The height inequality is the rational-point case, with
empty boundary, of Theorem~A of OpenAI's preprint ``Vojta's conjecture and strong Bombieri--Lang'' (11~December 2026), which has
a Lean proof checked by an independent party. This project checked Wang's proof and found no gap.
```
