# Paper 2: changes from v2 to v3 (written 20:27 UTC, 22 December 2026)

v2: `/home/ubuntu/work/build/p181ext/versions/v2.tex`, sha256 6a34d45abceb8813ba96755e8462e452f80d38a13155613c7afbeb819dbcfda9 (25 pages, 1055 lines).
v3: `/home/ubuntu/work/build/p181ext/versions/v3.tex`, sha256 f96714eba66bf5887ea7d23875ca803d7da8558561d069b453c146b17ea36873 (26 pages, 1069 lines; compiled: `versions/v3.pdf`; no warnings).
Line numbers belong to `versions/v3.tex`. Everything that is not listed is identical in both files (checked with `diff`).
Names of the fixes: B-W = AUDIT-EXT-B.md, Sections 11.9 and 12.2; C-W = AUDIT-PAPER2-C.md, Part F.

No theorem, proposition or lemma was changed, and no proof except for one reason that was added in Proposition 8.4 (l. 923).

## 1. Mathematics

| Line | Place | Change |
|---|---|---|
| 973-981 | **Section 9.4** (new title "The limit of the potential energy") | N = 2: int V_eps(u_eps) converges to Lambda(g)/2, with proof (B-W1 = C-W3). Written with s = eps, t = lambda eps, so that both bounds are visible: Lambda(g) log(1/lambda)/(lambda^(-2)-1) -> Lambda(g)/2. Credit for smooth g and star-shaped G: Lefter-Radulescu 1996, Theorem 2. New sentence for all N: int V converges if and only if (9.3) holds for all lambda > 0. "only possible limit" is replaced (C-W6). |
| 984 | **Section 9.5** | FALSE sentence of v2 corrected (C-W1): (8.3) needs abs(u) = 1 on dG. |
| 948 | Section 9.1 | for every G there is g with Lambda(g) > 0, with the reason (C-W4). |
| 923 | Proposition 8.4, N = 2 | why int U_x1 ^ U_x2 = pi D holds for data in H^(1/2) (C-W8); a remark on the misprint pi abs(d)^2 in the arXiv version of [MRV21]. |
| 786 | Remark 7.2 | plane waves with M^2 = log(1/eps): the conjectured inequality fails for 2 < p < 4 also for energy O(log(1/eps)) (B-W12), "and even with CE in place of 1" (added by me: left side of the order k^(p/2), right side C_p(eps^(4-p)k^2/4 + CE) = O(k)). |
| 594 | Remark 5.3 | the last two sentences (claims without proof) are deleted (C-W5). |
| 988 | Section 9.6, question 1 | only for N >= 3. |

## 2. Statements that were too general or not literally true

58 (B-W2; "its total degree"), 117 (B-W3 = C-W7: U is smooth in G), 119 and 958 (B-W4 = C-W2: "in general"), 128 (B-W5: weight (1+abs(log d))^(-1); B-W6: data of [BBO01]), 132 (B-W7: example of [BBM04]).

## 3. Credits

- 128: Stern 2021, (A.14), (A.15), for closed manifolds (B-W8), with the two corrections of C: abs(grad abs(u)^2)^2, and "Bethuel, Orlandi and Smets" in place of "they". Compared with a text of the published article.
- 132: Pigati-Stern 2023, Theorem 1.1, (1.4): interior version of Theorem 2 (a) for the potential (C-W9). Compared with the source.
- 153, 728: Modica 1989 for the monotonicity of R^(1-N) E(B_R), in place of [Mod85]. The statement was compared with Villegas, arXiv:2003.04400, Theorem 2.2; the original was not accessible, and l. 134 says so. The proof is in the text (l. 724-728).
- 122: N = 2, limit of the potential (reference to Section 9.4). 84: the limit in (1.6) exists for N = 2, too (B-W10).
- 32 (Provenance): the convergence for N = 2 "is due to the two AI referees of this paper, who found it independently of each other". The place in brackets is still open.
- New references: [LR96] (1035), [Mod89] (1045), [Ste21] (1060).

## 4. Other

46 (abstract): "where C depends only on G and p" for the powers p > 2.

Before v3 was frozen, all proofs in Sections 2-9 were read and recomputed once more by the author. No error was found.
