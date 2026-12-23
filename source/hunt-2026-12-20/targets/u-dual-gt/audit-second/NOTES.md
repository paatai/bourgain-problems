# Second audit of P032 - working notes (AI referee; no human has checked this)
Start 15:38 UTC, 22 Dec 2026. Frozen: paper-frozen.tex sha256 f6a33508..., paper-frozen.pdf 25e13b98...
Rule: AUDIT*.md, BLIND*.md, NOTE*.md, CONSTRUCTOR*.md (and LOG, SHEET-TEXT, CHANGES) of the parent folder NOT opened before the first verdict.
PDF text = compiled TeX, 10 pages, no warnings.
## First reading (15:40-15:50 UTC): every formula recomputed by hand, no error found in Sections 2-6. Details below.
- Lemma 3 (vectors), (2.1),(2.2),(2.3), Prop 4: right. Lemma 5: 2+2/pi=2.637<3. sigma: C^1, |sigma'|<=1/4. Lemma 6 (i) 2 intervals*3; (ii) needs |lam|>=25/14; (iii) 1+1/pi+19/(2pi)=4.342<5.
- (4.1): right for N=(10^4 n)^B. Lemma 7(iii): 2^B(8nN)^{(B-1)/2}. Lex order: (2R-2)/(W-1)<1. Lemma 8 (ii): 5*2+1=11. (iii) balanced ternary.
- Kernel: chi, int chi H=1/3, P_{<=K}chi <= 1+log(4L) <= 5X_L ok (2.386+log L <= max(5, 2.026 log(L+1))). (4.7) from X_{L+1}-X_L<=4/pi<2 and Y>=4.
- Step 1: 11+5=16. Step 2: (1/3)(1/2)(9/10)=3/20. Step 3: 2+1=3, real+imag 6. Q: 6*20/3=40. All right.
- Cor 2: (i),(ii),(iii) right; in (ii) the Fourier matrix F is not needed (n^{-1/2} times identity does the same). Cor 9: right (S_{r+L}-S_{r-L-1} symmetric sums; f_j(-t) has frequencies <=0).
- Source [Bo83] read (IMU scan, text and page image, pp. 945-951): definition of U (p. 947, same norm), (GP) p. 945, quotation p. 948 verbatim. Prop 6.1 (U* w.s.c.), 6.2 (reflexive subspaces of U* embed in L^p, 1<p<oo),
  Cor 8 (no isomorphism A ~ U). refs/bourgain_icm1983.pdf,.txt
## Numerical tests (own scripts, folder num/)
- t1_lemmas.py: Lemma 5: true sup 1.342 (claimed 3). Lemma 6: max|h^|sqrt(lam)<=2.03 (6), A-norm/sqrt(lam)<=0.91 (2), partial sums <=1.38 (5) for |lam| 4..8000. Kernel: int chi H=1/3, |chi|<=0.48, sup|P_{<=K}chi|/X_L<=0.34 (5), 1+log4L<=5X_L with wide margin.
- t2_model_norm.py: exact norm (convex optimization, lower and certified upper bound) of sum theta_j Re Phi_j on the finite model (Z/3)^b, n=2..10: always clearly below the L^1 norm; n=2: 0.82 vs L^1 0.99 at X=81; n=10,b=12: 1.63-1.65 vs 1.91. Consistent; NOT decisive (X too small against 2^n).
- t3_instance.py: explicit instance in U (n=2, 2 vectors, N=60, R=64, L=9, M=63, degree 1.55e7): injectivity, int Phi^b=0, |Phi_j|<=1, partial sums 1.2 (11), Lambda_i(f_j) = (1/6) int|Phi|^2 delta_ij to 1e-6, partial-sum formula of Step 1 checked against direct sums at random points (error 1.5e-15). Mixed products: A-norm 5.7 versus 22 for Phi_j.
## Literature
- [Ki91] Theorem 3.2.1, p. 57 (page image read): (i) X is a (GT)*-space iff X* is a GT-space; (GT)*: every operator into L^1(mu) is 2-summing. Exactly as cited.
- [Bo84] text (in ../disc-algebra-extension/refs/bourgain-acta152-ymsc.txt): Cor 2.7 B(A,l^1)=Pi_2(A,l^1), equivalently A* verifies Grothendieck's theorem; Cor 2.8 Y cotype 2 => B(A,Y)=Pi_2(A,Y); Cor 2.11 A* cotype 2. As cited. Prop 2.9 (Figiel-Pisier): GP + isomorphic to its l^1-sum => cotype 2 (consistent with the result).
- [Sa97] = arXiv math/9612210 (text saved refs/saccone_9612210.txt): Thm 4.1 (a)-(e). (e) "U* is isomorphic to a separable distortion of an L^1-space" = L^1(mu) (+)_1 (separable space) (definition in Section 1 and Section 3 there): no restriction on cotype, no conflict. AI "synthesis" text of the search engine claims "U* has cotype 2 because of (e)": wrong inference, not a source.
- LNM 1043, Problem 1.1: text NOT opened by me (archive.org scan is a lending copy, 403; Springer blocks; Google Books quota). lit/X2.md (another AI worker, OCR in search extracts): Problem 1: does U* have some cotype q<oo, or cotype 2? Problem 2: complemented subspaces.
- Quantitative form of Prop. 6.2 of [Bo83]: Cauchy transform K: U* -> weak L^1; on the copies of l^oo_n one has ||Lambda_j||~1 but ||K Lambda_j||_{L^r} ~ 1/X_L -> 0 (r<1): the copies consist of "almost singular" functionals (|H|dt -> delta_0). Bourgain's lifting argument for reflexive X is by contradiction through a weakly null sequence, so gives no uniform constant. For different n the copies are nearly l^1-sums. Compatible.
- [Vi76] Theorem II, p. 510, with p. 509 (representation of every functional on U_A by measures mu_n, Sum ||mu_n||<oo; Carleson-Hunt used there): read (mathnet, page images). As cited. His norm on U_A uses the tails Sum_{k>=n}: equivalent norm.
- [Ki81] Theorem 2, p. 83: for (a_n) in l^2 there is f in U with |f^(n)|>=|a_n| for all n, ||f||_U<=K||a||_2; proof (p. 84) uses Vinogradov's inequality: read. As cited.
- [Ki99] ESI 711, printed p. 20 (= pdf p. 21): "the still mysterious space U of uniformly convergent Fourior series": as quoted. Refers to [GaKi] for U*.
- [LR07]: abstract (Dialnet) and zbMATH review (MaRDI portal) read: U, U^+ fail the Gordon-Lewis property; absolutely summing operators from U to K-convex spaces are compact; U, U^+ not isomorphic; no Daugavet property. Crossref list of 27 references: contains neither [Bo83] nor [Bo84b] (but Bourgain, Sem. Init. Analyse 22 (1982/83), exp. 14). As stated in the paper. Full text not read.
- Gamelin-Kislyakov, Uniform algebras as Banach spaces (ESI 710), Thm 4.5 and after: U_C, U_A tight; U_A** = H^oo(U_A) + L^oo-space. No statement on cotype or GT of U_A*.
- Orsay 81-08, exp. 6 (Lust-Piquard), Thm IV.2(ii): unconditional envelope of B is l^2 if B' maps into a cotype 2 space (via Vinogradov: L^{1/2}). Supports the sheet's sentence on multipliers.
- Kislyakov 1995 p. 64: no counterexample known to "Y GT* => Y* cotype 2". No conflict.
- Lefevre, HDR (13 Dec 2006), full text from the author's page (refs/lefevre_hdr.pdf, 26 pp.): U = two-sided space (symmetric partial sums), U^+ = Taylor series. Thm 2.1: 1-summing operators from U into K-convex spaces are compact; Paley projection on U^+ is 1-summing, not compact. Thm 2.2: gl(U_[0,N]), gl(U_[-N,N]) >= C sqrt(log N), sharpness unknown. Thm 3.2: U, U^+ are rich subspaces of C(T x K_0), so (V) and U* has DPP. p. 8-9: U_Lambda has finite cotype iff Lambda is Sidon (subspaces of U, not duals). NOTHING on GP or cotype of U*. The paper's sentence on the thesis is right. No conflict with the theorem.
  Test with Thm 2.1 and Cor. 9: T_n = (l^1_n -> l^2_n) o Q_n has pi_1 <= K_G ||Q_n||, finite rank. A joint operator T=(T_n) into l^2(l^2_n) that is 1-summing would be compact, so ||T_n|| -> 0, against T_n J_n = id. So the T_n can never be put together to ONE 1-summing operator on the two-sided space. No contradiction: the theorem does not claim this (same for quotient maps C(K) -> l^2_n).
- Full text of [LR07]: not on the author's page either.
- Perez-Garcia--Villanueva (Ark. Mat. 42, 2004), OCR text of the article: "All the known examples of GT spaces have cotype 2, and it remains an open question whether this must always happen"; "does not have finite cotype and therefore ([Pisier CBMS, Cor. 6.13], [DJT, Thm 14.5]) cannot be a GT space". The sheet's two statements are supported.
- arXiv searches (22 Dec 2026, 8+7 queries): nothing on the question.
- t4 (own variant of Prop. 4, p=3 fixed, b random vectors with entries +-1, X=3^(b/2)): complete enumeration of all beta: n=12, b=72: E=0.114, ||Q||<=4.46; n=12,b=96: <=4.02; exact mean formula: n=80, b=370 gives E<=1/2, so ||Q||<=6 on (Z/3)^450, while in the sup norm alone ||Q||>=2||sum th_j Re Phi_j||_1 ~ 2 sqrt(n/pi) = 10.1. P(<v,beta>=0 mod 3) = (1+2(-1/2)^m)/3 >= 1/4 for m>=2, so b=O(n) is enough: short independent proof of Prop. 4.
- Third reading of Sections 2-7 (16:20 UTC): no error. All constants checked again by hand.
- Bourbaki exp. 623 (Dechamps-Gondim, Nov. 1983), Thm 1.17 [18 = Sem. Init. Analyse]: U' w.s.c.; reflexive subspaces of U' embed in L^p, 1<p<=2. Nothing on GP or cotype of U'.
- Kislyakov 1995 p. 64: Y* has cotype 2 at least if Y is GT* and contains uniformly complemented copies of (Y+...+Y)_oo. No conflict.
- LNM 1573 p. 2 (preview): editor excluded two problems solved "almost completely"; Problem 1.2 (U) kept.
- [Bo84] Cor. 2.6(ii), Thm 5.1 read: complemented n-dim. subspaces of A are P_lambda with lambda <= C log n ||P||, contain l^oo_m with m >= delta n. FALSE for U by Theorem 1 => candidate answer to Problem 2 of [Bo84b] (wording only from lit/X2.md).
- Average of JQ over rotations: multiplier with coefficients <= (20/3) n X^-3.

## After the first verdict (16:26 UTC)

- `FIRST-VERDICT-frozen.md` = `AUDIT-SECOND.md` as it was at 16:26 UTC.
- Opened after 16:26, for the comparison: `LOG.md`, `AUDIT-3.md`, `AUDIT.md`, `BLIND-3.md`, `BLIND-3B.md`, `CONSTRUCTOR-3-ADDENDUM.md`, `CHANGES-3.md`, `SHEET-TEXT-3.md`, `NOTE.md` (Section 6), `CONSTRUCTOR-2.md` (passages on the source), `CONSTRUCTOR-3.md` (Sections 7 and 8), and the text extracts in `audit/refs/` and `audit3/refs/`.
- `num/t5_reconstructions.py` with output: the constants of both reconstructions, computed again.
- Result: Sections 9 and 10 of `AUDIT-SECOND.md`.
- New version of the paper (version 5): frozen as `paper-frozen-2.tex` and `.pdf`. `check_new_version.py` compares it with `paper-frozen.tex` and with the wordings in `fixes.json`. Compiled in `/tmp`, 11 pages.
- Error of mine, found by the writer: in O1b I took the distance in Theorem 5.1 of [Bo84] from the text layer of the scan ("2"); the page image has lambda = lambda(M). Lesson: check symbols on the page image.
- Page images read: [Bo84], pp. 20, 40, 41 (`../min-norm-lifting/audit/refs/acta-20.png`, `acta-40.png`, `acta-41.png`).
- Result: Section 11 of `AUDIT-SECOND.md`. The audit is finished.
