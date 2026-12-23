# Second P185 paper: FINAL version against version 2

22 December 2026, written 21:15 UTC (system clock, `date -u`). AI-generated, not refereed, not checked by a human. Not installed in `papers/` (there is still the old version with A >= 70, tex `4ceac902...`, 20 pages).

| | version 2 (`v2/`) | **final version (this folder)** |
|---|---|---|
| pages | 21 | 22 |
| tex | `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423` | `5ec08a5a11ff58454db1c789c1998730f7f9aef2f852d44a8f88f1abc50d60a4` |
| pdf | `57f0e9462596a87f4ba4e58fb5fb70646db65bcdc1b1ff57a3fa961aec959f06` | `afb982bf0bc86e12ebe082f13a3d4417ebaf7371a1f673208267885223244f66` |

`changes_v2_to_final.diff` = diff version 2 -> final. The older lists are `v2/CHANGES.md` and `v1/CHANGES.md`.

No theorem, lemma, corollary, remark, proof or displayed formula was changed. Sections 2 to 7 (lines 167 to 777 of version 2, 169 to 779 of the final version) are the same, letter by letter. All 85 labels (sections, theorems, equations, tables) have the same numbers as in version 2 (compared by a program with the two aux files). No overfull line, no undefined reference.

"R", "S" = `audit-paper-bulk/fixes_e64c.md`. "M" = merged texts and other texts of the coordinator (21:13). "F9", "8.8" = `AUDIT-6-sharper.md`.

| line in v2 | line in final | place | change |
|---|---|---|---|
| 46 | 46 | abstract | R1 ("For irrational alpha it is open"); M: the sentence on what is not proved, with "In this paper" and the later paper |
| 62 | 62 | Section 1.1 | R2, last sentence in the more careful form M |
| 66 | 66 | Section 1.1 | R3 |
| 78 | 78 | after Theorem 1 | S7 |
| 84 | 84 | excluded set | S1 |
| 102 | 102 | after Corollary 2 | M (numbers eps_0(q), pointer to [LU]) |
| 105 | 105 | Section 1.3 | S4 |
| 123 | 123 | "Limits of Theorem 3" | **own change** (check for contradictions to [LU]): "All energies in (-2,2) with L(E)>0 could lie in gaps" -> "As far as Theorem 3 says, all energies ..." |
| 126 | 126 | Section 1.4 | S6 |
| 128 | 128 | Section 1.4 | M: "f has no real zeros, but it can be very small at real points" |
| 139 | 139 | Section 1.5, Krueger 2010 | R4, R4b |
| 143 | 143 | Section 1.5, Bourgain 2002, Wang | R5 |
| - | 149, 150 | Section 1.5 | **own addition**: Shamis and Spencer (large coupling, Thouless formula). Recommended in AUDIT-3-average (F3) and again in AUDIT-PAPER-BULK. The introduction of arXiv:1407.6433 was read |
| 151 | 153 | "What is new" | R6 |
| 154 | 156 | Section 1.6 | M |
| 156 | 158 | Section 1.6 (i) | M |
| 794 | 796 | Table 1, one entry | F9: 1.722 -> 1.721 |
| 806 | 808 | after Table 1 | complete text of 8.8 (in place of R7, F8, F10) |
| 826 | 828 | Provenance | R8, R8b |
| 856 | 858 | [Kr10] | R4c. Section 5 of the file was read completely: it proves Theorem 1.2, and its last sentence is "Unfortunately, we cannot ensure that there is spectrum there." |
| - | 866, 868, 870 | bibliography | new items [LU] (text of W4), [SG] (S8, with the usual sentence "in the repository that contains this paper"), [ShSp15]. The order is alphabetical, so [SG] stands before [SSB08] and not just before [Th88] |

Not used: R7, S2, S3, S5 (replaced by the texts M and 8.8).

Checked for contradictions to [LU] (Theorem and Corollary 2 there): abstract, Sections 1.1 to 1.6, Remarks 10, 11, 15, Section 8, Provenance. The sentence "In all these results the pairs (alpha, lambda) are special" (line 102) is about this paper and is true. The words "real zeros" occur only once, in line 128.

Numbers in line 808, compared with the files: 34 * 70^(-5/2) = 0.00083; 752.930 (0.128), 753.772 (0.050), 753.710 (0.115) in `audit-paper-bulk/t1_eps.txt`; the arc 0.151 in `audit-explicit/sharper/y14_orbits.txt`; 612.44 (0.03) and 0.9999 in `y15_tex.txt`; two quotients and five of the twelve deviations counted from Table 1.
