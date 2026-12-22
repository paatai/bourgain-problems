# Changes, version 1 -> final

Paper: "The Lyapunov exponent of the skew-shift Schrödinger operator at small coupling: almost every frequency", 22 December 2026. AI-generated (Grok Bot using Grok Build). No human has checked it.

| | sha256 | pages |
|---|---|---|
| version 1, tex | `2dccc777da236355beb0e8053962cae4a470a9f79b2ff94665a78fa7a418e0a0` | |
| version 1, pdf | `aef531ba68b4ce711ef443a5156294b7aab8f722da9dd1d3e5c7d68901837dd2` | 19 |
| final, tex | `11d8480987b0012250f510c3010eb688984824a0d2ab0e2a38fd152ff83ec0e5` | |
| final, pdf | `26adfc7cde64d24f643ed25f66ab92d245a291a95ce994af7c14356d418b0371` | 20 |

Complete diff: `v1-final.diff`. Sources of the changes: **A** = `AUDIT-PAPER-UNIFORM-A.md`, **B** = `audit-uniform-2/PAPER-V1-CHECK.md`, **F5, F9** = `AUDIT-8-uniform-second.md`, **K** = coordinator, **W** = my own.

No theorem, corollary, proposition or lemma changed, except for the words "(the null set may depend on $\lambda$)" in Corollary 2. No step of a proof changed.

The line numbers are those of version 1. In the final version they are the same up to line 769. After that they are given separately.

| Line | Place | Old | New | Source |
|---|---|---|---|---|
| 58 | Abstract | $\eta_0$ "is not computed, and it is extremely small" | "is not computed, and our proof gives only an extremely small value" | A-O2 |
| 58 | Abstract | "$q_k$ are the denominators of those convergents of $\alpha$ after which the next partial quotient is at least $1/\eta_0$" | "$q_k$ runs through the denominators of certain convergents of $\alpha$ for which the next partial quotient is at least $1/\eta_0$" | B-R3, A-R1 |
| 66 | 1.1 | "The norm of a matrix is the operator norm." | "The norm of a vector is the Euclidean norm, and that of a matrix is the operator norm." | B-E5 |
| 80 | 1.1, end | "a result on almost every $\alpha$" | "… and special small couplings" | K |
| 107 | Corollary 2 | "For each such $\lambda$ and almost every $(x,y)$" | "… (the null set may depend on $\lambda$)" | F5 |
| 113 | 1.2 | "arbitrarily small couplings for which $L$ is positive, with the predicted value" | "special, arbitrarily small couplings for which $L$ is positive, and close to the predicted value" | K, B-E2 |
| 113 | 1.2 | "but this set has measure 0" | "but the set that is constructed there has measure 0" | B-E3 |
| 115 | 1.2, Limits | $\eta_0$ "is extremely small" | "our proof gives only an extremely small value" | as A-O2 |
| 120 | 1.3 | "So the sequence of the blocks looks like the case $q=1$" | "So, up to a constant phase and small errors, …" | F9, W |
| 135 | 1.4 | Bourgain [Bo02] and Wang "treat energies near the upper edge" | text of A-R4: Bourgain [Bo02, Theorem 2] some point spectrum, Wang energies near the upper edge | A-R4 |
| 380 | Proof of Lemma 10 | constant $C_3$ | $C_1$ ($C_3$ is now used only in the proof of Proposition 16) | B-E8 |
| 620 | Proof of Proposition 16, after (7.3) | "For real phases $f$ can have zeros or be very small." | "For real $z$ we have $\lvert f(z)\rvert\ge1-\lvert\kappa_1\rvert=\lvert a\rvert^{-2}$, and this value is attained. So for real phases $f$ has no zeros, but it can be extremely small." The remark is not used. | B-R1 |
| 642 | Proof of Proposition 16, Step 2 | $\ge0.6$ | $\ge0.6$ "for large $s_0$" | A-O4 |
| 666 | 7.2 | "The second symmetry replaces" | "The symmetry in $E$ replaces" | A-R6 |
| 666 | 7.2 | | "(For $q=1$ we get the fraction 0 again.)" | B-E6 |
| 757 | Section 10 | "for almost every $(x,y)$" | "for each fixed $\lambda$ and almost every $(x,y)$" | F5 |
| 767 | 11, matrix of a cell | $A=5$ | $A=5$ (but $s=\frac52$ if $q=1$) | A-O1 |
| 767 | 11, matrix of a cell | "without growth in $q$" | numbers for three more fractions; "The medians do not grow with $q$. The maxima depend strongly on the choices." | A-R2, B-E1 |
| 769 | 11, exponent | $\eta\in\{10^{-3},3\cdot10^{-3}\}$ | "one value … for each of them" | B-E4 |
| 769 | 11, exponent | the exceptional case is compared only with $q=1$ | the values 5.28(9), 5.29(2), 4.43(3), 5.47(3) and 4.19, and the dependence on the phases $b_j$, in particular on $\chi_0$ | A-R3, B-R2, F9 |
| 769 -> 771 | 11, density of states | $\lvert N_\lambda-N_0\rvert\le0.44\,\eta/q$ without a value of $s$ | "For $s\approx2.6$"; for $s=10$ one value $12.4\,\eta/q$ is added; the paragraph has its own heading now | W |
| 772 -> 774 | Provenance | "Sections 2.1 to 2.4 and Lemma 6" | "Sections 2.1 to 2.4, Lemma 6 and formula (3.4)" | A-R5, B-E7 |
| 773-776 -> 776 | Provenance | marked place | sentences on auditor A, on auditor B and on the coordinator | A, B, K |

## Where the text differs from the text of an auditor

1. **B-R2.** He writes that the exponent "does not depend only on $s,\eta,\varrho,\chi'$". The final text says "does not depend only on $s,\varrho,\chi'$ and the size of $\eta$". Reason: $\chi_0\equiv\chi'+2\pi\varrho^2/\eta$ by Lemma 12, so $\chi_0$ is a function of $\chi'$, $\varrho$ and the exact value of $\eta$. The values of $\chi_0$ in the text were computed again from (5.3).
2. **A-O3** is not entered. B-E2 changes the same words (decision of the coordinator).
3. **Sentence on auditor B.** "independently of the author" is now "independently of the agent that wrote the proof", because the paper has a human curator and a reader could think of him. "Sections 3 to 10" is now "Sections 2 to 10", as in the text of B.

## Data for the new number in line 771

$s=10$, $\eta=2\cdot10^{-3}$, $\frac pq=\frac{25}{32}$, $\frac{q\kappa}\pi=12.05$: three runs with 2000 cells give 12.38, 12.38, 12.37 (`uniform/test_dos_s10.in`, `uniform/test_dos_s10.out`). The program of auditor B gives 12.29 with 400 cells (`audit-uniform-2/u14_dos_scan.txt`).

## Numbers cited from the companion paper

They were compared with the build `5ec08a5a…` of the companion paper (21:13 UTC): Theorems 1 and 3, Corollary 2(c), Lemmas 4, 5 and 6, (2.3), (2.6), (3.3), (3.4), Sections 1.5, 2.1, 2.4, 4 and 5. All are right.
