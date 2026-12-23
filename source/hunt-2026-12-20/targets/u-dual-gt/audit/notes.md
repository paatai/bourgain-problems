# Working notes of the auditor (u-dual-gt), 22 December 2026

- Vinogradov 1976 (Dokl. AN SSSR 230:3, 508-511; read in full, mathnet dan40623):
  Theorem II(a): weak type (1,1) for F(z) = sum_n z^n int conj(zeta)^n dmu_n/(1 - conj(zeta) z), i.e. for all functionals on U_A.
  Proof by K = R*, R: H^2 -> L^2(c_0), R phi = (tails of phi), Carleson-Hunt, and the modulation conj(zeta)^n.
  Theorem III: alpha_0 (sum_{k<=n} d_k^2)^{1/2} <= sup_{||f||_{U_A} <= 1} sum_{k<=n} |f^(k)| d_k <= (sum d_k^2)^{1/2}.
  (= Corollary 2 of the claim for the diagonal operators f -> (d_k f^(k)) from U to l^1.)
- Vinogradov 1981 (Trudy MIAN 155, 7-40; mathnet tm2420): (0.1) = Theorem 2.4 weak type; Theorem 0.1 = same as Theorem III above.
- Kislyakov 1981 (Trudy MIAN 155, 77-94; mathnet tm2422): p. 77 "Statement A" (sum |a_n f^(n)| <= K||f||_X implies ||a||_2 <= LK) holds for U by
  Vinogradov; Theorem 2 (p. 83): majorant in U for every l^2 sequence; p. 84-85 Lemma 3: weak-L^1 and L^2 interpolated, applied to functionals
  on U; p. 92 Lemma 6: X subspace of l^infty_k, T: X -> l^1: pi_2(T) <= d (log k)^{1/2} ||T||; p. 93: "Grothendieck-Pietsch theorem for
  operators commuting with a group action (see [18] or [16], p. 123, Theorem 2)": ||Tf|| <= pi_2(T)||f||_2.
  [18] = Pelczynski, Studia Math. 33 (1969) 63-70.
- Kwapien-Pelczynski, Michigan Math. J. 25 (1978) 173-181 (read through the web text): translation invariant operators from the disc algebra;
  Kolmogorov's inequality + Maurey; Theorem 3: H^2 -> A translation invariant has 1-summing adjoint; "It is an open question whether every bounded
  linear operator from H^2 into A has 1-absolutely summing adjoint". Direct precedent for Corollary 2.
- Kislyakov-Xu 1996, p. 94: Remark after Proposition 4: (H^p, U_A^infty)_{theta,s} = H^{q,s}, 1/q = (1-theta)/p. With s = q this gives Theorem A in one line.
- Kislyakov 1985 (Zap. LOMI 141, p. 18): statement of Vinogradov's theorem (weak type for functionals on U_A).
- Bourgain ICM p. 947: ||C_+[mu]||_{1,infty} <= const ||mu||_{U*}, quoted from Vinogradov [27]; p. 946: what the difficulty is (density not a
  Muckenhoupt weight).
- NEW (12:20 UTC): Publ. Math. Orsay 81-08 (1980-81), Groupe de travail sur les espaces de Banach invariants par translation (Dechamps, Piquard, Queffelec); scan in
  audit/refs/orsay1981.pdf, page images in audit/refs/ors/.
  Expose 4 (H. Queffelec): Vinogradov's inequality with full proof (Theorem 1), Theorem 3 (majorant in U_A for every l^2 sequence, after Kislyakov).
  Expose 6 (F. Lust-Piquard), p. VI.7: unconditional envelope E of B = smallest sequence space with 1-unconditional canonical basis that contains B; every
  multiplier of B into such a space F extends to E -> F with the same norm. Theorem IV.2 (p. VI.16) and p. VI.17-18: for B = U(T) and B = U^+(T) the envelope is
  l^2 (Vinogradov + cotype 2 of L^p, 0 < p < 1). So M(U_A, F) = M(l^2, F) for all such F, no cotype of F needed. This is Corollary 2 of the claim for
  T z^k = lambda_k e_k.
- Olevskii, Uspekhi 40:3 (1985) (Modifications of functions and Fourier series), section 1: Vinogradov's inequality with sketch of proof; no operators.
- Wojtaszczyk, Canad. Math. Bull. 33 (1990), 151-161 (audit/refs/wojtaszczyk1990.pdf, images woj-*.png): Theorem 6 (p. 157): multipliers A(D) -> B_p(D), 0 < p <= 2, iff
  (sup_{2^k<=n<2^{k+1}} n^{-1/p}|lambda_n|)_k in l^s, 1/s + 1/2 = 1/p; proof: A* has cotype 2 (Bourgain), Maurey, averaging over rotations, Proposition 4 (multipliers l^2 -> B_p).
  Proposition 8 (p. 158): f in U with f' not in B_1(D), "using a different argument" (U has no complemented l^1). With Corollary 2 of the claim Theorem 6 extends to U for
  1 <= p <= 2. NOTE: B_p contains H^2, so "target space that does not contain H^2" is the wrong criterion for a non-trivial multiplier statement (corrected in AUDIT.md, fix 3).
- Kislyakov 1988, p. 153: ||M_{Z+} f||_r <= C_r ||f||_{U*} (0 < r < 1) and ||M_{E_0} f||_p <= const ||f||_{U*}^theta ||M_{E_0} f||_2^{1-theta}; y = 1 on Z_+ is allowed in Theorem 1
  (all s_k = t_k = 1), so the Riesz projection is covered by the Proposition on p. 181.
- Pelczynski, Winter School Prague 1979, 48-52 (dml.cz 701147; audit/refs/pelczynski1979_wsaa.pdf, images pel79-*.png): Theorems 3.2, 3.3 = summary of Kwapien-Pelczynski, Math. Nachr. 94 (1980).
- Lefevre-Li 2001, Remark 1.4 (from Pisier CBMS 60, Prop. 6.2): X is GT iff every bounded operator from X* into a cotype 2 space is 2-summing.
- A search engine summary claims that Lefevre-Li-Queffelec-Rodriguez-Piazza (2002) prove "translation invariant operators from U(T) into a cotype 2 space are 2-summing". Checked in the
  full text: not there (Theorem 1.2 is on the cotype of U_Lambda, Theorem 2.1 on Orlicz spaces).
- Sheet P032 was corrected by somebody else at 12:14 UTC (Math. Ann. 338); the reference "Proc. AMS 127 (1999)" is still wrong there (correct: 128 (2000), 1813-1823).

## CONSTRUCTOR-2.md (12:40-13:15 UTC)

- sha256 d5955fb822d1be9d86aa36127f9ec7fd1ca7e8a0319c1836658a9afbe82e8275; frozen copy audit/CONSTRUCTOR-2.audited.md. All steps recomputed by hand, no error. Numerical check: check_lemma1_part2.py/.out.
- Kislyakov, Algebra i Analiz 7:1 (1995), p. 65 (refs/k95/k95-04.png): dual of a GT*-space Y has cotype 2 if Y contains uniformly complemented copies of (Y + ... + Y)_infty. = Theorem 3 with Lemma 1 as hypothesis.
  Same page: Y is GT* and Y* has cotype 2 iff finite rank operators Rad -> Y extend to L^1 -> Y with a uniform bound (from Pisier's book).
- Kislyakov, Algebra i Analiz 3:4 (1991), p. 59 (refs/k91/p-59.png): not known whether every GT space has cotype 2; enough that l^1(X) has the Orlicz property. Same open problem: Bourbaki 623; Perez-Garcia and Villanueva,
  Ark. Mat. 42 (2004) 153-171 (they also quote Pisier, CBMS 60, Cor. 6.13: GT implies finite cotype).
- Bourgain, Acta Math. 152 (1984), Prop. 2.9, 2.10(ii), Cor. 2.11 (disc algebra). Wojtaszczyk, Studia Math. 65 (1979) 147-173 (text of the DOI page): Theorem 1.7 H^infty = l^infty-sum of itself; Problem 5.2 asks the c_0 version for A.
- Bourgain, Trans. AMS 285 (1984) 133-139: ams.org refuses this machine, the Web Archive has the pdf (refs/bourgain_tams285.pdf). Introduction, end and references read, rest searched: Corollary 2 (A and U not isomorphic), Corollary 3
  (Banach-Mazur distance), nothing on direct sums or cotype of U*.
- Handbook chapters as preprints ESI 710 and ESI 711 (in targets/min-norm-lifting/audit/refs): nothing on (GP) or cotype of U*, nothing on direct sums of U.
- Bourgain's Problem 1.1 in LNM 1043 (cotype of U*): only OCR extracts (lit/refs/X2/notes/c3.md, src/c3/ia*.txt).
- Not accessible: Lefevre-Rodriguez-Piazza 2007 (no free copy found, also not in the Web Archive), Wojtaszczyk's Duke paper and book, Bourgain's C. R. note 1982 (Gallica volume not in the Web Archive under the addresses tried).
- Own full-text queries (refs/ia_fts_problem1.1.txt) in the two scans of LNM 1043: "Various analogies between the spaces A and U are known now. It was shown by D. Oberlin [3] that measure-zero ... Rudin-Carleson theorem.
  Using related techniques, I obtained the following PROPOSITION 1: Let K be a compact subset of T and eps > 0. Then there exists ... Here are some corollaries of Prop. 1 for the Banach space theory of U (see [2]). PROPOSITION 2 ...
  2. Reflexive subspaces of U* are isomorphic to subspaces of L^1. In particular, they are of cotype 2. ... the following problems can be posed. PROBLEM 1 ..." No hit for direct sums or complemented copies in this text.
