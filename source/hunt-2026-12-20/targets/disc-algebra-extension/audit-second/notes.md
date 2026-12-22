# Working notes, second audit of P027 (delete or keep; not the report)

- 15:38 UTC frozen copy: paper-frozen.tex sha256 d1d2793fed479ab340395694297c323972574b08b925194f10cf3f478a05673b (463 lines, 11 pages).
- Not opened: AUDIT.md, BLIND.md, NOTE.md, LOG.md, CONSTRUCTOR.md, CHANGES-SINCE-AUDIT.md, SHEET-TEXT.md, audit/, checks/, paper-versions/.
- First pass by hand (tex line numbers):
  - (2.3): degree < nN/2 -> |g|^2 has degree < nN, mean over G_n = integral. OK.
  - Lemma 1 (rows): moments p!N^-p, Markov 2^N e^{-N tau/2} = (2e^-6/n)^N, net 25^N, binom <= (en)^N, product (50e^-5)^N < 1 (0.337). 4 tau = 48+8 log n <= 48(1+log n). Top-N argument OK.
  - Lemma 2 (compl): 48^(1/2) < 7; Hilbert-Schmidt bound with N columns; E J = id because a_s unit. OK.
  - Lemma 3 (Paley): D_j disjoint (4^{j+1}/2 = 2*4^j > 4^j); constant 2 OK.
  - Prop 4: averaged functional, not averaged operator -> no weak* compactness needed. f_s in A; V(f_s)_s = (rho*f)(1). |Phi(z^k)| <= n^{-1/2}K by second norm. F.+M. Riesz: h in H^1_0. n^{1/2} kappa <= K + 2(K+M). OK.
  - Lemma 5 (kernel): Fourier coefficients of mu = ik/(2nu), I_1 = 1/(2nu), I_p = 0 (2<=p<=nu), |I_p|<=1. k(eps) distinct. sigma = -1. 2^{1-|eps|} <= 2^{-nu}. OK.
  - (3.6): nu <= 1 + log n since nu < 1 + (log n)/(2 log 2). OK.
  - Thm (ii): 14 = 7*2, 42 = 3*14, n_0 >= 256, log d < 2n for n > 16. OK. Thm (i): block sum, compression. OK.
  - Remark 6 (1), (2): coefficients checked by hand. OK.
  - Prop 7 (equiv), Cor 8, Prop 9 (targets), Cor 10 (a)-(c), Cor 11 (H^infty), Thm 12 (derivations), Cor 13: OK by hand.
- 16:00 UTC: second full reading of Sections 2-5 line by line: no error. Citations checked at the text: Bo84 (Thm 0.2 p.5, Cor 2.6/2.8 p.20, Remarks (2),(4) p.30, Sec.6 (2) p.45, Added in proof p.46), GK01 (Sec. 3 p.10, Thm 6.1), Ki91 (1.5.7 p.27), Kou90 (2.3, 6.a, 6.2), Pi12 (13.3), Pi97 (0.1, 1.2, Remarks after 2.2, 3.1), Pi92, DP97 (1.2). All agree.
- New literature: Pisier, Rev. Mat. Iberoam. 9 (1993), arXiv math/9212204, Theorem 1 (simultaneous extension H^1,H^infty -> L^1,L^infty): nearest positive theorem; compatible (needs a maximal-function bound on H^1; for the couple L^2,L^infty with operator norms Prop. 5 shows that the analogue fails). Blower, Studia Math. 131 (1998), Theorem 1.2(iii): functional calculus of some Foguel-Hankel operators extends to L^infty; there the operators are similar to contractions.
- Numerics: t2 (Bourgain 2.5 forces sqrt(n) kappa <= C(1+log ||P_+rho||_2): holds), t3 (dual certificate), t4-t6 (K-functional ratio, certified > 1: 1.50 for eps=0.25, 1.54 for eps=0.18, n<=6).
- To do: own numerical tests; dual certificate (independent proof); contradiction with known theorems; citations at the sources; literature; Provenance; size of d.

## State at 17:55 UTC (last entry)
- New version 32c04fff (12 pages) compared with d1d2793f; Section 11 of AUDIT-SECOND.md written; verdict VALID WITH ONE MINOR FIX (Fix 5, credit to Fournier 1979 in Remark 7(3)).
- paper-v2-frozen.* = the new version; t13 = check of Remark 7(3) and of the two numbers; t14 and remark-draft-2.tex = the known test function (Schur's algorithm).
- The timer named below is cancelled. Nothing is left to do for this version.

## State at 16:45 UTC
- Final verdict for version d1d2793f sent to the coordinator at 16:40 UTC (VALID WITH MINOR FIXES). Section 10 written.
- Coordinator (16:32 UTC): Fix 1 (longer version, if the writer confirms the number), Fix 2, Fix 3 accepted; the writer may add proof 5.2 as a short remark.
- Still to do when the new version is there (about 18:30 UTC; timer "p027-new-version"): diff against paper-frozen.tex; check Fixes 1-3, the remark, Provenance,
  references, page number and "Corollary 14" on the sheet; compile once in a scratch copy; Section 11 of AUDIT-SECOND.md with sha256; one message to the coordinator.
