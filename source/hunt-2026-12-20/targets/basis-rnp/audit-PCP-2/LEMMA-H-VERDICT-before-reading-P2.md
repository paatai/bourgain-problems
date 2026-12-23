# Verdict on Lemma H, written before reading audit-PCP/P2-local-basis-property.md, AUDIT-PCP.md, PCP-NOTES.md
(text: PCP-PARTIAL-2.md, sha256 950f9df6..., frozen copy in this folder)

VERDICT: the proof of Lemma H (Sections 2.1-2.4) is correct, with the constants as stated (34*57C = 1938C < 2000C), real and complex scalars.
Checked line by line:
- (ii) for sub-collections (zeros allowed) => ||j_{s_r}x_r|| <= 4 nu_s(x); Ramsey for 2m-tuples with finitely many colours (balls of radius 1/32 in C(K)), m fixed: (2.1) factor 5/4. OK
- (N1) OK; (N3) = (2.1) on (-x_1,x_1,...,0) with further indices added at the end. OK
- (N2): indices lL, lL+1 / lL+q-1, lL+q (q<=P, L=P+2) are increasing in l; telescoping; ||x_l|| <= 4N(x); (5/4)(5/4+8Cm/P) -> 25/16 < 2. OK
- (N4) only for REAL multipliers (all multipliers that occur, theta_I, q_ji, c_j, +-, are real). OK also over C.
- (2.2)-(2.4): exact check for h<=6, all t; the bounds are attained.
- (A): chain I_0 > I_1 > ... > I_s is increasing in the chosen order (levels first). (N3) is a statement on sums over l_1<...<l_p, so "gaps" are not an issue; diag of distance d: (N3) then (N4): 2*4*(2^{-d/2}/2). OK
- H-norm: 2^{d/4} against 2^{-d/2}: summable. OK
- (B): order of choices D -> h (2^{h/4}>=D) -> m=2^h-1 -> subsequence and i_I -> H_1 -> X_1 -> Dvoretzky for l_2^{mD}. Nothing in (A), (B) depends on h except through 2^{h/4}>=D. OK
- (2.5): 17 and 34. OK. F cap G = {0} and dim(F+G) = 2^h D.
Tue Dec 22 03:49:58 PM UTC 2026
