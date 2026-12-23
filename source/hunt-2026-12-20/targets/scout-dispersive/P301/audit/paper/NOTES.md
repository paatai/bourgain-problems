# Working notes, line-by-line check of the P301 paper (22 Dec 2026, started 13:50 UTC)
Version: tex sha256 40c59463ef7b1f47..., pdf dc555ac874f90987..., both 13:21:14 UTC, 14 pages.
SHEET-PAPER.md sha256 6fd9fe7320c7cf79...

## First reading (13:50-14:05), result before second pass
- Sections 2 to 6 read once, every formula recomputed in my head: no error found so far.
- To do: numbering from the pdf; quotations against sources; BLIND.md Part I compared; numerical test of (3.3),(3.4), clusters, partition;
  Theorem 3 case (ii); sheet texts.
- printed labels: (2.1) Schur, (2.2) phase, (2.3) squares, (2.4) rate, (2.5) BD, (2.6) functions of H, (2.7) partition, (2.8) shell, (2.9) V->V_M,
  (3.1) Gram, (3.2) inner, (3.3),(3.4) normal form, (4.1) eta, (4.2) one cluster, (5.1),(5.2) gluing, (5.3) Carleman, (6.1), (7.1), (9.1) = (P).
- Main proof = BLIND.md Part I nearly word for word. Text of the writer's sheet proposal is NOT in the repository (only the quoted words known).
- "generated using Grok Bot using Grok Build" is the project's standard formula (other papers have it): leave.
- Burq-Zhu v2 (pdf text in refs/bz/BZ_v2.txt) compared:
  OK: Thm 1.2, 1.8, 1.10, 1.11 (second list: Y_0 contains L^infty(T^d_x) iff normalized eigenfunctions uniformly square integrable), 2.1, Sect. 1.4 (credits), 1.5 (V=0).
  small: (q1) Sect. 1.2 "prove observability for real V in A": A = functions of (t,x), Burq-Zhu need V independent of t -> "real potentials V=V(x)".
  small: (q2) Sect. 8: B-Z need supp chi in (-pi,pi) x T^d (1.6), closed support; paper says Om' subset (-pi,pi) x T^d -> write [-3,3]. Used only for (-3,3).
  Remark after Thm 2: constant 2 recomputed, OK. Section 9: (9.1) <=> V in Y_0 for bounded V(x): OK (average in t, translation invariance).
- Burq-Zhu Sect. 3, 4, App. A read: Lemmas 3.1 (Galilei, p in Lambda^perp), 3.2 (finitely many orbits), 3.3, 3.4 (clusters far from origin have smaller dimension),
  Thm 4.1 (constant depends on d,V,chi; all primitive Lambda, all cosets, averages V_Lambda), App. A (Carleman, Aronszajn): all references in the paper OK.
- [BBZ13] arXiv (refs/bbz/bbz.txt) and [BZ12] (refs/bz12/bz12.txt) read. [BZ12]: abstract V in C^infty, 2-dim torus; intro remark says method extends to C^0(T^2);
  Conjecture for V in L^infty(T^2;C). Paper: "[BZ12] V in C^infty(T^2)" OK (theorems), remark C^0 only as a possible extension.
- [BBZ13] places OK: last sentence of abstract verbatim; Thm 3 = control; Prop 3.1 = d=1, L^p, p>1; Thm 2 = d=2, L^2; Prop 5.1 = C uniform along V_j -> V in L^2 ("compare" OK).
- bibliography checked with Crossref (paper/crossref.out.txt) and arXiv: AM14, BBZ13, BD15, BDL24, BGSZ26, BM19, Bo14, BZ12 OK. Ja90 not in Crossref (data as in the lists of AM14/BBZ13).
  LY26: v1 4 May 2026, v2 7 May (withdrawn, comment "There is a gap in the proofs of the main results"), v3 16 Sep new title "Quantitative observability ...", free equation only. Paper OK.
  BM19 Prop 2.5: length of Gamma-chains <= C2(L,d) Gamma^{C1(d)}: comparison OK; Bourgain is cited there ([Bou98], [Bou99b], [Bou05]).
  AM14 p. 1258: Jaffard V=0; BZ12 V in C(T^2). OK.
- second pass, Introduction and Sections 2.1-2.4 (up to (2.5)): no error. Small wording: (w1) abstract "The class contains ..." only d>=3; (w2) "all locally Riemann integrable functions" -> "bounded";
  (w3) "for real V in A" -> "real potentials V=V(x) in A".
  LY26 v1 (withdrawn) treats V directly, no truncation at a power of the frequency: "New, as far as we know" stands.
- second pass, Lemmas 6-10 with all constants recomputed: no error. (3.3): 2||S||+2tB||S||, ||S||<=M^{-d}(3M)^{d/2}B. (3.4): O'' <= M^{-1}||b^2||_*, S' <= M^{-d}||b^2||_*,
  2+2TB from S', T from O''. Only wording: (w4) (3.4) is proved for f in the domain; add "and by density for all f".
- second pass, Prop. 11, Lemmas 12-14, Section 6.1: no error (all constants, supports, use of (2.2), restriction of the graph, Carleman identities recomputed again; also d=1).
- second pass, Section 6.2, 6.3: no error. W_j in V_B(La') since W_j-hat lives on |k|<ell_j, k in La_j => k in La'. Induction hypothesis used only for: same T,B (Prop 11, Case 1), T'<T (Lemma 14).
  Only lattices in Z^d and cosets, no lower-dimensional tori; observation function b fixed through the whole induction (no projection of omega).
- second pass, Sections 7 and 8: no error (all counts, exponents, (F1), (F2), fibres, remark constants; new case (ii) of Thm 3 OK: |h_n| <= |1_J-c_n| + D_n, X^b -> C_t L^2, Lemma 16 for D_n, | |a|-|b| | <= |a-b|).
  Quote of B-Z Thm 2.1: (-pi,pi) -> [-3,3] (their (1.6) needs closed support in the open interval). b and theta have two meanings (Sect. 2-6 / Sect. 8).
- numerical test: check_paper.py -> check_paper.out.txt (one core, 48 s): (3.3), (3.4), [H0,S]=W-D, ||S|| within the bounds in d=1,2,3 (9 cases); full-rank clusters near 0 (d=2, M=2,3,4);
  (2.7) to 2e-16; exponents exact; Theorem 5 for rank 1 in d=2: smallest eigenvalue positive, tends to T*mean(b^2) for long lattice vectors.
- (Times removed: they were estimates. Real time after the numerical test: 14:05 UTC.)
- PDF = compiled TeX, 14 pages, no undefined references (checked in /tmp). arXiv search (arxiv_search.out.txt): nothing new on the question since May/September 2026; B-Z still v2 (22 Oct 2025), no journal reference.
- 14:20 UTC. Lechaux 2609.19224 (d=2, magnetic) not relevant for d>=4. AM14 journal: Lemma 26, Remark 28, Prop. 29 OK; "detailed proofs will be omitted" (Sect. 4) verbatim.
  Extra point: B-Z assume H_V essentially self-adjoint on C^infty; for d>=2 (then r>2) this is the form sum (Kato-Rellich); only d=1, 3/2<r<2 is different (V not in L^2). Optional sentence.
  Naming: paper Section 9 = "A second proof" = the A-M argument; sheet proposal calls the B-R proof "second proof": use "another proof" on the sheet.
- 14:16 UTC. fixes.py: exact old/new wording of the fixes (1-5 required, 6-11 optional), each old string occurs once, copies compile without warnings, 15 pages.
  Credit point (fix 10): [BZ12], introduction, says already for d=2 that the method extends to continuous V "by first showing that the constant ... is independent of V for V in a bounded subset of L^infty".
- 14:14 UTC. CREDIT POINT FOUND LATE: [BGSZ26], proof of Theorem 8.1 for d>=3 (pp. 22-23): cluster decomposition (separation N = C rho^{2/(n+2)!}), density g split into P_N g (treated by induction on the dimension
  of the affine hull) and (1-P_N)g (treated by the L^p eigenfunction estimate with loss lambda^eps against the gain N^{-eps} from W^{eps,(d+1)/2}). This is the device "truncate at a small power of the frequency"
  that Section 1.3 of the paper calls new. The sentence must be changed (required). Checking the wording now; [BZ25] too.
- Checked for the new credit point: LY26 v1 works "directly" with the equation, no truncation of V; [BZ25, Sect. 3] truncates at a FIXED scale R (trig. polynomial of degree <= R), not at a power of N; so only
  [BGSZ26, proof of Thm 8.1] has the device (N = C_n rho^{2/(n+2)!}, (8.2), Hoelder + decoupling [BD15, Thm 2.2] with loss N^{eps/2}, gain N^{-eps}). [BGSZ26, ref. 9] = Bourgain-Demeter, Annals 2015.
  The sheet (problem.tex) and SHEET-PAPER.md claim no new method: not affected. Fix is needed in Section 1.3 of the paper ("The method") only.
- [BZ12] introduction, verbatim: "The methods of this paper can be extended to the case of V in C^0(T^2) by first showing that the constant in the high frequency estimate (3.1) is independent of V for V in a
  bounded subset of L^infty and then using approximation and a perturbation argument." Conjecture there: V in L^infty(T^2;C), also time dependent.
- 14:20 UTC. check_carleman.py/.out.txt: all identities in the proof of Lemma 13 hold to 1e-15 (d=1,2,3; tau=1,5,20). Third reading of Sections 2-7: no error.
  sheet_new.txt = corrected SHEET-PAPER.md; compiles in the sheet (4 pages, no overfull lines). Next: write Section 11 of AUDIT.md (script write_section.py takes the wording from fixes.json).
