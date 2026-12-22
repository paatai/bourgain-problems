# Work log, audit of Theorem E (Section 11). AI agent. Times are taken from `date -u` when the entry is written.

## 16:36 UTC: start
Order read (/home/ubuntu/work/coord/kickoffs/p218_E_audit_B.txt). Text: audit5/CONSTRUCTOR5-section11-frozen-1623.md, sha256 d7c6877c9582bc4380c77e7afa7311e8bfd546bc069e4696c00ac59307aa51b9 (220 lines), read once from beginning to end (reading, not yet checking).
Not read and not to be read before my first verdict: AUDIT5E-KAM.md.

## 16:44 UTC: FIRST PASS by hand of the whole text (11.1 to 11.9), each formula once. No error found so far.
Checked in this pass (short notes):
- (P5): Theorem "finite volume" (iii) of the eigenvalue paper is for L_0-regular sets. B_m (m>=2) has thickness R_m/2 and Bh_m thickness >= R_m/2 (Bh_2 and B_1 are full cubes), so all are l-regular for l <= R_m/2. d = 1: two intervals, also regular, disconnected sets are allowed.
  Theorem "linear forms" (iv) of the same paper (s < 1/4, which I audited in AUDIT-R0.md, part 2) gives the same input, so (P5) does not hang on one proof.
  Finitely many vectors c with |c|_1 <= 2J. P(not good) <= C sum R_m^{-1} = C/L.
- (G1): Lemma 1, 2 hold for every finite set; t = (1+D_0|I|)|B_m|^2 R_m <= R_m^{2d+2}; rate 4 because q e^4 <= 1.
- Lemma 20 (a), (b); Lemma 21 (brackets, (11.2), degrees, induction, count of terms i-1, flows); Lemma 22 (a), (b); Lemma 23 (a), (b), (c); Prop. 24; (11.9); (10.5) with R_q in place of <j>; Lemma 25; induction step; (11.12), (11.13); Prop. 26 (a), (b); Prop. 27; 11.8.
- Density: Lemma 20 (b) gives only # <= 2|Y_+|; the asymptotic count needs the lower bound for the complement (total number is |B_m|). One line is missing in the text, not a gap.
To do: scripts (normal form, twist, blocks, parameters, KAM step with diagonal normal part), second pass on the ten places, Remark 1 with a proof, Remark 2, literature (Cong-Liu-Zhang-Zhao 2026), wording.

## 16:53 UTC: scripts twist.py and blocks.py written and run
- twist.py (three rings, d = 1 and 2; frequencies from (11.11) without KAM changes, exact Z_4): derivative of k.omega + s1 Omega_a + s2 Omega_b in tau_{n0} = lam rho_q [2 sum psi_{n0}^2 D_x - k_{n0}T_{n0n0}] up to 2e-4 (d = 1), 3e-6 (d = 2), derivative in V_x = D_x up to 9e-4 (d = 1), 7e-2 (d = 2, L = 2, ell = 2: tiny shells). 203 functions d.
- dichotomy of Prop. 26(a): 5415 vectors k, also rounded null vectors of (psi_n(x)^2): max(4|B|max|D|/kap, |B||[..]|/(0.48 kap)) >= 3.0 always (smallest case: V = 0, |lam| twist alone does the work, D_x = 3e-8).
- blocks.py (Lemma 23, 5 potentials per line, d = 1, one line d = 2; stopped by my time limit of 420 s before the other d = 2 lines): for eps = 0.05 all errors fall exponentially in ell down to the rounding level of the finite difference; for eps = 0.2 slowly, for eps = 0.5 not in the range tested (hopping not small, outside the hypotheses).

## 16:54 UTC: birkhoff.py written and run
- Exact polynomial normal form in rings of 3, 4, 5 sites, J = 2 and 3: no non-resonant active monomial of degree <= 2J is left (1e-16), Z_4 as stated (1e-16), all coefficients real, bracket bound sharp (ratio 1.00), (11.2) far from sharp (ratio < 0.005).
- Dynamics: the ring equation started at Phi^B(q) against Phi^B(q e^{-i t dZ/dI}), T = 20: errors of order 5 (J = 2) and 7 (J = 3) in the amplitude, as they should be (2J+1). So signs, the convention {F,G} = -i(...), the order of the compositions and dZ/dI = lam((2T-diag T)I)_n + ... are right.

## 16:59 UTC: paramsE.py written and run
- All conditions "for L >= L_0" of 11.1 to 11.7 in double logarithms, with J(beta), v_*, N as in the text and generic constant C >= 1e3 (d+1) J^4: they hold together for log L >= L_0 (194 for beta = 1/2, about 1.6e3 for beta = 0.05, 1.9e3 for beta = 0.95), on the grid of m, and also for the larger L that were tried (factors 1.1, 2, 4 in log L). The last conditions are (d) (smallness in Prop. 24) for small beta and (b) (e_{m+1}^{-C} against exp(ell_{m-1}/10)) for large beta.
- (11.9) holds with the additional kap_4 term. J is of size 7e3 to 9e4: fixed, but enormous.
- Second pass by hand of 11.2 to 11.7 (between 16:55 and 17:00): (11.6) term by term with the definition of the norm in Section 2; Lemma 22(a) (four kinds of terms); (11.12) for all relations between q'' and q'; (11.13); both cases of Prop. 26(a); 26(b); Prop. 27; (P5) at the source (independent, not necessarily identically distributed V_x; W >= 1). No error.

## 17:02 UTC: kamdiag.py written and run; second pass finished
- kamdiag.py: Prop. 24 with exact polynomial algebra (2 angles, 3 normal modes, weights 1, 3, 10): {N0,F}+R = [R] also with the k = 0 terms z_a conj z_b; P_+ of degree <= 2 is quadratic in e; series and integral formula agree (up to 4 brackets, degree <= 6, |k| <= 8). First run used sizes that hit the rounding level (order 1.00 in the last step); repeated with larger sizes: orders 2.00, 2.00.
- (11.6) for 4000 random monomials with weights: never violated (largest log ratio -10.7; the bound is far from sharp in this test, so the test is weak).
- Second pass by hand finished: Lemma 25, (J_m) => (J_{m+1}), 11.8. No error. Points for the report: one line missing in the density proof; Remark 1 needs a proof (I have one); (D) of the paper needs only independence.

## 17:03 UTC: literature
- Opened (see refs/LITERATURE.md for what was read of each): the Springer page of Cong-Liu-Zhang-Zhao 2026 (abstract, references, appendix; body not public), arXiv 2607.10259 (companion paper), 2605.15928, 2612.20670, 2610.26044, 1810.03135, 2603.09243, 2610.22072 (abstract), Wang (Canad. Math. Bull. 2026), Geng-Sun-Wang (Potential Anal. 2026).
- No earlier or parallel proof with infinitely many frequencies at fixed hopping found. New since AUDIT5D.md: 2612.20670 (13 Dec 2026), 2610.26044 (Oct 2026), 2605.15928 (May 2026): full-dimensional tori without external parameters, but the unperturbed system is uncoupled (or NLS on the circle).
- 17:05 to 17:08 UTC: `remark1.py` (three runs: first run; second run with larger boxes for d = 2; third run only to print eps with three digits). Output: `remark1.txt`.
- 17:09 UTC: `blocks.py` started again in the background with small d = 2 examples (first run had been stopped by my time limit).
- 17:11 UTC: draft of `AUDIT5E.md` written from my notes. Next: third reading of the frozen text against each statement of the draft.
- 17:12 to 17:15 UTC: third reading of the frozen text, 11.1 to 11.8, against the draft; norm of Section 2 and Lemma 2 read again at the source. No error found.
- 17:16 to 17:21 UTC: `blocks2.py` (d = 2, L = 5, finite differences). Suspicious: for eps = 0.01 the error of d mu_c/dV_x stays at 0.24 for ell = 2, 3, 4, although Lemma 23(b) says that it falls exponentially.
- 17:22 to 17:26 UTC: `blocks3.py`, `blocks4.py` with the exact perturbation formula instead of finite differences. The error falls exponentially in all cases (d = 2, eps = 0.01: 4e-2, 4e-3, 2e-4, 6e-7; d = 1, eps = 0.5 when the shell is wider than the localization length). So the 0.24 was an artifact: the step 1e-5 was larger than the smallest gap of the block (2e-6). The column "|dmu/dV - psi^2|" of blocks.txt and blocks2.txt must not be used.
- 17:27 UTC: first verdict finished (AUDIT5E.md, sha256 5139042d78fd5d69...; copy AUDIT5E-first-verdict-1726.md) and sent to the coordinator. AUDIT5E-KAM.md not read up to here.
- 17:28 UTC: AUDIT5E-KAM.md read (after my first verdict; it was marked FINAL VERSION with an open time stamp). It also finds no error. New for me: one clause on simple spectrum before (P5) is used, a second proof of Remark 1 that does not need the gaps on Z^d, pages 1-2 of Cong-Liu-Zhang-Zhao, Aubry's description of a conjecture of Froehlich-Spencer-Wayne. I check these at the sources.
- 17:29 to 17:33 UTC: sources of the new points checked (Aubry's sentence, Cong et al. pages 1-2, Stefanov-Kevrekidis Theorem 3), `paramsE2.py` (L_0 with the exponents of "linear forms").  17:34 UTC: new task with priority (Theorem F). Final note (Section 10) added to AUDIT5E.md at 17:35 UTC, sha256 d172ca89c190000f1aadf194b8350d9d8b9d2613f5916c864d38f8f164718a6b. Theorem E closed.
