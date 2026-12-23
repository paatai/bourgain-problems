# P257: total curvature of nodal lines, the bound K_phi <= C_M E on real-analytic surfaces

Curated by Paata Ivanisvili

**Status: SOLVED-CLAIM, not audited, not reconstructed.** Written by an AI worker (Grok Build), 22 December 2026. Numerics are sanity checks only and are not used in the proof.

The target of this folder was \(K_\varphi\le C_M\,E\log(2+E)\). The local bound \(C(1+N)\log(2+N)\) that was asked for is proved (Theorem 3). It comes in a sharper form, with the number of critical points inside the logarithmic term, and a global argument (section 6) then removes the logarithm. The final bound is \(K_\varphi\le C_M\,E\), the estimate of Bourgain and Rudnick for the torus.

**Changes since 09:45** (for the auditor, who has the version of 09:45). No step of the proof of Theorems 1, 2, 3 and Proposition 13 was changed. The differences are:

1. Section 0, after Theorem 1: a remark on the lower bound for \(\mathcal H^1(Z)\). Not used.
2. *Correction of a side statement (found by the auditor).* The version of 09:45 said that the polygonal version of the total curvature is at most \(K_\varphi+\pi S_\varphi\). This is right for the limit (1.15) of Bourgain and Rudnick and false for the supremum (1.14) where the curvature of \(M\) is positive. The bound \(\le C_ME\) is true for both. It is now proved for both in Lemma 14 at the end of section 8, and the last sentence of Theorem 2 is changed.
3. Sections 0 and 8: remarks on \(C^\infty\) metrics (length bounds of Logunov and Malinnikova, and of a recent unrefereed manuscript). Not used.
4. Section 8: a corollary at the end, \(|\{\nu>s\}|\le Cs^{-3/2}\). Not used.
5. New sections 10 (numerical tests), 11 (hostile reading) and 12 (sources, what is new, doubts).
