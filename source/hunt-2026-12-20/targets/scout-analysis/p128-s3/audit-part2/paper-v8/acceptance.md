# Acceptance test of the corrections K1–K5 (Section 9.5 of AUDIT-PART2.md)

22 December 2026, 19:45 UTC. Same auditor. AUDIT-PART2.md is unchanged (sha256 74da31d9c8460567a429648396f49fddf22ee390ce2839590900eb35d1b9f40f).

| File of the writer (`/home/ubuntu/work/p128-paper/v8-s3/`) | sha256 | Result |
|---|---|---|
| `safe-noU/….tex` (19:43 UTC) | 6f89fd238bbb77371bd455fd77363609281a160dbd64d13de11f3f0e2dbeacd0 | equal to the output of `apply_corrections.py … none` up to line breaks; no gate |
| `safe-noU/….pdf` (34 pages) | 4bcc6deefd7cc6b70d2b91630875e0399f7d51c608bccdee8a4e0727dfbf16c3 | no warning in the log, no "Open:" |
| `safe-U/….tex` (19:43 UTC) | 2c5d4f5c024f99831d170d34e5dedad86f0b67ff6a5a00deb434d8b9963d162c | the same |
| `safe-U/….pdf` (46 pages) | 663842b0dae4e293ed6a773985ea8f98e33ebfd0d20b7a0813f13390a2da816f | the same |
| `next-noU/….tex` (19:23 UTC) | 3bd91c9e114aa165ef0c8f506cb154dfd73d6eba3227c6cac018be04e647e2c6 | equal except for the open gate of K2 and the macro `\gate` |
| `next-U/….tex` (19:23 UTC) | 68c9d0e1de22e3d8fc25b0cc5800c6055e4dc40a9fa3d67d5a76538e76bb3282 | the same |

* K1, K3, K5 are entered. K2: `safe-*` has the first text ("was not reconstructed by another agent from its statement").
* K4 is answered: `PROOF-SOURCES-v8.md`, Part A, says that the writer read Lemma 38, Lemma 39 and the end of the proof line by line and derived them again at 19:24 UTC. The sentence on the fourth agent stays.
* K1 in the version with U: of the changed or new lines in the abstract and in the introduction only one contains a statement on S_3, in 1.4: symmetric Cantor sets with ∑ε_j² < ∞ "are not in S_3 by Theorem 4(a)". It is right, because Theorem 4(a) says: E ∈ S_3 if and only if ∑ε_j² = ∞. The section on U does not mention S_3. So the sentence K1 is true for this version, too. If later text on U changes a sentence on S_3 in the abstract or in the introduction, I have to read this sentence before K1 is used.
* K2, second text, compared with the kickoff that the agent got (`kickoffs/p128_S3_hint.txt`): its facts (K1)–(K4) are Lemma `lem:positive`; Lemma `lem:reform`(a), (b) with the closed range theorem; Lemma `lem:reform`(c); Proposition `prop:lower` with Corollary `cor:only`. The hint is described correctly. The agent saw the condition for pairs in E_*, which is equivalent.
* The first text of K2 is true as long as no other agent has a complete proof. The second text needs a complete proof of the sufficiency that somebody has read.
