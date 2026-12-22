# Paper 2: changes from v1 to v2 (written 19:53 UTC, 22 December 2026)

v1: `/home/ubuntu/work/build/p181ext/versions/v1.tex`, sha256 96436e8d18149a3cc51171db9c2a5ea212120cd6a8c0fcc157f27ac4eb82907f (23 pages, 1003 lines).
v2: `/home/ubuntu/work/build/p181ext/versions/v2.tex`, sha256 6a34d45abceb8813ba96755e8462e452f80d38a13155613c7afbeb819dbcfda9 (25 pages, 1055 lines; compiled: `versions/v2.pdf`).
Line numbers belong to `versions/v2.tex`. Everything that is not listed is identical in both files (checked with `diff`).

## 1. Proofs that are new or changed (to be audited)

| Lines of v2 | Place | What changed |
|---|---|---|
| 194 | Section 2.2 (v) | the scaling factor R^(2-N) is stated also for the integral of abs(Ju) |
| 613 | Lemma 6.1, preparation | gradient bound "in B_(3/2), because eps <= 1/2" (was "in B_1"; Step 4 uses B_(3/2)); remark of auditor C |
| 707-729 | **Lemma 6.4, new** | lower bound of the integral of abs(Ju) over a ball of radius K_1 eps with centre in Sigma, all N >= 2; compactness, Liouville, unique continuation, Modica's gradient bound |
| 738-741, 771-776 | (7.3) in Theorem 7.1 | now for mu(u) = abs(grad abs(u))^2 1_(zeta >= sigma_0/2) or mu(u) = abs(Ju); i_2 is chosen with 2^(i_2) >= max(K_0,K_1) |
| 865-870, 883-887 | proof of Theorem 2 (b) | (8.5) has a second inequality, with abs(Ju); (8.4) is unchanged |
| 892-905 | **Lemma 8.3, new** | Lambda(g) <= C int over (abs(U) < 1/2) of abs(grad U)^2 for every admissible U that is smooth in G; from Lemma 2.2 with A = G, delta = 1, t in place of eps |
| 907-924 | **Proposition 8.4** (was 9.1) | now for N >= 2; "y is a regular value of U with abs(y) < 1" (wording of auditor B); N = 2 (lines 923-924) is new |
| 926-930 | after Proposition 8.4 | direct proof of pi L_G(g) <= int abs(JU) for N = 3, simply connected boundary; was (8.6), now for all U in H^1_g |
| 932-944 | **Section 8.5, new** | proof of Theorem 2 (c), (d); lower bounds from (8.8) |
| 957-958 | Section 9.3 | solid torus; Lambda(g) > 0 now follows from Theorem 2 (a) |
| 960-973 | **Section 9.4** | exact identity (9.1) for all eps < eps_0 (new); (9.2) and the mean values follow from it |

## 2. Statements

Theorem 2, lines 86-115. (b): four quantities. (c): c Lambda(g) <= liminf <= limsup <= C Lambda(g) for all N >= 2 and all G, and int abs(Ju_eps) >= Lambda(g); with L_G(g) only for N = 3 and simply connected boundary.
(d): (i)-(v) are equivalent for all N >= 2 and all G, and one sequence is enough. **The labels are exchanged: (v) is now int abs(Ju_eps) -> 0, (vi) is L_G(g) = 0.** Theorem 1 is unchanged.

## 3. Text only

Abstract (46), Provenance (32, printed after 986; one place in brackets is still open), explanation after Theorem 2 (117-119), dimension two (122), novelty and the list of sources that were seen only in part (134), idea of the proof (153), credit in Remark 7.2 (786), Sections 9.5 and 9.6 (976, 980), references [Mod85], [San98], [Str93], [Str94] (1033-1051).

## 4. Numbers v1 -> v2

Proposition 9.1 -> Proposition 8.4; (9.1) -> (8.7); (8.6) -> display without number after Proposition 8.4; (8.7) -> display without number in 9.4; (8.8) -> (9.2); two-sided bounds in 9.3 -> Theorem 2 (c), (d) with Section 8.5; new: Lemma 6.4, (6.4), Lemma 8.3, (8.6), (8.8), (9.1).

## 5. Quoted theorems that are new in v2

- [Mod85]: L. Modica, Comm. Pure Appl. Math. 38 (1985) 679-684: bounded entire solutions of Lap f = F'(f), F >= 0, satisfy abs(grad f)^2 <= 2F(f). Used with F(f) = (1-f^2)^2/4. The statement (Theorem II, p. 680: F in C^2, F >= 0, u bounded and entire) was compared with the first two pages of the paper; the proof there was not read.
- [MRV21, Theorem 7.3, Definition 3.3] for N = 2. The example that is printed there after (3.5) gives pi abs(d)^2 for S^1. This is a misprint; the infimum in Definition 3.3 is pi abs(d). The paper therefore quotes the definition.
