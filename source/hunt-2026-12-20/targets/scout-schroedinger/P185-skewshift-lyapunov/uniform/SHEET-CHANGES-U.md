# P185: changes of SHEET-TEXT.md if the paper "almost every frequency" is published

Written 22 December 2026. Use this file only if `papers/p185-lyapunov-exponent-skew-shift-almost-every-frequency.tex` is published, that is, if the final reports of both auditors are positive, also on the printed text. Otherwise the fifth version stays as it is.

- **Source.** The OLD texts are taken from the fifth version of `SHEET-TEXT.md` (sha256 `18ec5299edee0b45dbc5f61e082b5b57d2842a28fd0025409e78ceb107f839f4`). ATTENTION: this version is not yet in the repository. It is at `/tmp/p185bulk/sheet/SHEET-sharp1.md`; the repository still has the fourth version (`2af9cf38...`), where the lines 9 to 14, 77, 79, 92 and 101 have other texts. So first install the fifth version, then make these changes.
- **Line 101, not 102.** The fifth place is line 101. My first message gave 102 by mistake.
- **Part 1** has the five places that were asked for. **Part 2 is necessary, too:** with Part 1 alone the text still says "two results" and "two papers", and the new theorem itself does not appear.
- **How to apply.** Every OLD text occurs exactly once in the fifth version, and the OLD texts do not overlap. So the changes can be made in any order by "replace OLD by NEW". The line numbers are those of the fifth version before the changes. After all 16 changes the file has the sha256 `38c033b1f77bceda6fe882700ce37bdd63966f08cc13e6a66c44433f194a38e6`.
- **Test.** A script read the OLD and NEW texts from this file and applied them to a copy. The LaTeX part then compiles with the template of the sheet without errors and without overfull lines.
- **Label** of the new result: "partial result, two hostile audits, not independently reconstructed".
- **Wording.** The three sentences that the coordinator accepted are used with four small additions, all of them for precision: "whose union has" (positive lower logarithmic density), "for all \(\lambda\) in these intervals", "up to factors that depend on \(\mu\)", and "in \([-2,2]\)" (energies near \(\pm2\)), because Theorem 2 of the sheet is about energies near \(\pm2\) outside of \([-2,2]\).

## Part 1. The five places

### U1. Line 14: LaTeX text, last lines of the summary (whole line)

OLD
~~~text
We have no lower bound for the exponent at single energies in \((-2,2)\) for a typical fixed frequency and arbitrarily small couplings, none for all small couplings with a fixed frequency, none at the excluded energies such as \(E=0\), and no result on localization. The question stays open.
~~~
NEW
~~~text
All small couplings for a fixed frequency, frequencies all of whose partial quotients are small (such as the golden mean), the excluded energies (such as \(E=0\) and the energies in \([-2,2]\) near \(\pm2\)) and localization stay open. The question stays open.
~~~

### U2. Line 77: LaTeX text, "What stays open" (whole line)

OLD
~~~text
\emph{What stays open.} Positivity at single energies in \((-2,2)\) for a typical fixed frequency and arbitrarily small couplings; for this one needs a version of Theorem~1 that is uniform in \(q\). The excluded energies, in particular \(E=0\) and \(E=\pm2\). All small couplings for a fixed frequency. Frequencies all of whose partial quotients are small, such as the golden mean. Localization at small coupling, also at the energies where \(L>0\) is proved.
~~~
NEW
~~~text
\emph{What stays open.} All small couplings for a fixed frequency: Theorem~3 gives only special intervals of couplings. Frequencies all of whose partial quotients are small, such as the golden mean: for them we have no lower bound for the exponent at single energies in \((-2,2)\) and small couplings. The excluded energies, in particular \(E=0\) and \(E=\pm2\). Localization at small coupling, also at the energies where \(L>0\) is proved.
~~~

### U3. Line 92: status file (whole line; only the part from "(2) ..." to "Also (verified earlier)" changes)

OLD
~~~text
"partial progress (passed hostile audits, not reconstructed independently), only for special couplings: (1) for frequencies alpha near a fraction p/q (depending on q) and couplings lambda = A sqrt(q|alpha-p/q|), 30 <= A <= A_1, the Lyapunov exponent is positive and close to lambda^2/(4(4-E^2)) at every energy in [-2,2] outside of small explicit intervals around the points 2cos(pi m/2q); (2) for almost every frequency there are arbitrarily small couplings for which it is positive at all energies |E| >= 2 + omega, where a small non-empty part of the spectrum lies. No lower bound for the exponent at single energies inside (-2,2) for a typical fixed frequency and arbitrarily small couplings, none for all small couplings with a fixed frequency, none at E = 0, no result on localization. Also (verified earlier): at E = 0 no positive lower bound can depend on lambda alone. The question stays open."
~~~
NEW
~~~text
"partial progress (passed hostile audits, not reconstructed independently), only for special couplings: (1) for frequencies alpha near a fraction p/q (depending on q) and couplings lambda = A sqrt(q|alpha-p/q|), 30 <= A <= A_1, the Lyapunov exponent is positive and close to lambda^2/(4(4-E^2)) at every energy in [-2,2] outside of small explicit intervals around the points 2cos(pi m/2q); (2) for almost every frequency there are arbitrarily small couplings for which it is positive at all energies |E| >= 2 + omega, where a small non-empty part of the spectrum lies; (3) for almost every frequency there are special intervals of couplings that tend to 0 for which the exponent is positive and close to lambda^2/(4(4-E^2)) at all energies in [-2,2] outside of a finite union of intervals of small total length, and the energies outside of this union carry most of the density of states. No lower bound for the exponent at single energies inside (-2,2) for all small couplings with a fixed frequency, none at small couplings for frequencies all of whose partial quotients are small (such as the golden mean), none at E = 0, no result on localization. Also (verified earlier): at E = 0 no positive lower bound can depend on lambda alone. The question stays open."
~~~

### U4. Line 96: README, line for the half disk (whole line)

OLD
~~~text
"P185, skew-shift: positive Lyapunov exponent for special small couplings: at all energies in (-2,2) outside of small explicit intervals if the frequency is close to a fraction, and near the two ends of the spectrum for almost every frequency; a typical frequency inside (-2,2), all small couplings and localization stay open (partial progress, audited, not independently reconstructed)."
~~~
NEW
~~~text
"P185, skew-shift: positive Lyapunov exponent for special small couplings: for almost every frequency there are arbitrarily small couplings for which it is positive at all energies in [-2,2] outside of finitely many intervals of small total length, and others for which it is positive near the two ends of the spectrum; all small couplings for a fixed frequency, frequencies such as the golden mean, the excluded energies and localization stay open (partial progress, audited, not independently reconstructed)."
~~~

### U5. Line 101: sentences that should not be used (whole line)

OLD
~~~text
- "For almost every frequency" or "for typical frequencies" for energies inside \((-2,2)\) at arbitrarily small couplings. The set of frequencies in the third consequence of Theorem 1 is a dense \(G_\delta\) set of measure 0.
~~~
NEW
~~~text
- "For almost every frequency" for energies inside \((-2,2)\) is allowed only for Theorem 3, and only with its two limits: special intervals of couplings that tend to 0 (not all small couplings), and only the energies outside of a finite union of intervals, which changes with the coupling. Not: "for every frequency", "for typical couplings", "with \(A\ge30\)" or another explicit constant for Theorem 3, a value of the bound for \(a_{k+1}\). The set of frequencies in the third consequence of Theorem 1 is a dense \(G_\delta\) set of measure 0.
~~~

## Part 2. Further places that have to change with them

V2 and V3 insert the new result; there NEW is the OLD text with an addition. The paragraph "Idea of the proof" in V3 can be left out without any other change.

### V1. Line 9: LaTeX text, first sentence of the summary

OLD
~~~text
We have two results on positivity, both only for special couplings.
~~~
NEW
~~~text
We have three results on positivity, all of them only for special couplings.
~~~

### V2. Line 12: LaTeX text, new third item of the list (inserted after the second item)

OLD
~~~text
and a small non-empty part of the spectrum lies there.
~~~
NEW
~~~text
and a small non-empty part of the spectrum lies there.
\item \emph{Inside \((-2,2)\), for almost every frequency.} For almost every frequency \(\alpha\) there are special intervals of couplings that tend to \(0\) for which the exponent is positive, and close to its value for a random potential, at all energies in \([-2,2]\) outside of a finite union of intervals of small total length. The energies outside of this union carry most of the density of states.
~~~

### V3. Line 51: LaTeX text, Theorem 3 (inserted after the last sentence on Theorem 2)

OLD
~~~text
(of order \(\sqrt q\,\varepsilon\) and not \(\sqrt{q\varepsilon}\)).
~~~
NEW
~~~text
(of order \(\sqrt q\,\varepsilon\) and not \(\sqrt{q\varepsilon}\)).

\emph{Theorem 3 (inside \((-2,2)\), almost every frequency; partial result, two hostile audits, not independently reconstructed).} For almost every \(\alpha\) and every \(\mu\in(0,\frac12)\) there are intervals of couplings \([\lambda_k,\lambda_k/\mu]\) with \(\lambda_k\to0\), whose union has positive lower logarithmic density at \(0\), such that for all \(\lambda\) in these intervals
\[
(1-\mu)L_*(E)\le L(E)\le(1+\mu)L_*(E)
\]
at all energies of \([-2,2]\) outside of a finite union of intervals of total length at most \(\mu\), which depends on \(k\), and the energies outside of this union carry at least the part \(1-\mu\) of the density of states. These couplings are special: they have the size \(q_{k+1}^{-1/2}\), up to factors that depend on \(\mu\), where \(p_k/q_k\) runs through certain convergents of \(\alpha\) for which the next partial quotient \(a_{k+1}\) is larger than a constant that depends on \(\mu\), is not computed and is extremely large.

\emph{Idea of the proof.} One proves a version of Theorem~1 in which the condition is \(q^2|\alpha-\frac pq|\le\eta_0\) and \(\eta_0\) does not depend on \(q\), for fractions \(p/q\) from an explicit class. Its error is larger, \(C_0\frac{\log A}A\) for \(A\ge A_0\), with absolute constants that are not computed. In the proof \(q\) sites are one step. Bounds for incomplete quadratic Weyl sums without a loss of \(\log q\), a discrete sewing lemma and an identity for Gauss sums show that these steps behave as in the case \(q=1\), up to one constant phase and small errors. Almost every \(\alpha\) has infinitely many convergents to which this version applies.
~~~

### V4. Line 53: LaTeX text, "What was known", list of what is new

OLD
~~~text
of the order \(\lambda^2/q\) (Theorem~1); and positivity
~~~
NEW
~~~text
of the order \(\lambda^2/q\) (Theorem~1), and for almost every frequency and arbitrarily small couplings (Theorem~3); and positivity
~~~

### V5. Line 79: LaTeX text, last paragraph, number of papers

OLD
~~~text
The proofs are written up in two papers of 2026
~~~
NEW
~~~text
The proofs are written up in three papers of 2026
~~~

### V6. Line 79: LaTeX text, last paragraph, comma in place of "and"

OLD
~~~text
Theorem~1 and the remark on means) and ``Positive
~~~
NEW
~~~text
Theorem~1 and the remark on means), ``Positive
~~~

### V7. Line 79: LaTeX text, last paragraph, third paper

OLD
~~~text
\texttt{edges.pdf}; Theorem~2).
~~~
NEW
~~~text
\texttt{edges.pdf}; Theorem~2) and ``The Lyapunov exponent of the skew-shift Schr\"odinger operator at small coupling: almost every frequency'' (\texttt{papers/}\allowbreak\texttt{p185-lyapunov-}\allowbreak\texttt{exponent-}\allowbreak\texttt{skew-shift-}\allowbreak\texttt{almost-}\allowbreak\texttt{every-}\allowbreak\texttt{frequency.pdf}; Theorem~3).
~~~

### V8. Line 79: LaTeX text, last paragraph, reconstruction

OLD
~~~text
for Theorem~1 there was no such attempt.
~~~
NEW
~~~text
for Theorems~1 and~3 there was no such attempt.
~~~

### V9. Line 108: sentences that should not be used, "reconstructed independently"

OLD
~~~text
for Theorem 1, Theorem 2 or the remark on means.
~~~
NEW
~~~text
for Theorems 1, 2, 3 or the remark on means.
~~~

### V10. Line 3: head of the file, version

OLD
~~~text
22 December 2026, fifth version.
~~~
NEW
~~~text
22 December 2026, sixth version.
~~~

### V11. Line 3: head of the file, audits

OLD
~~~text
Theorem 3 of the paper: one hostile audit (`AUDIT-3-average.md`).
~~~
NEW
~~~text
Theorem 3 of that paper (here the remark on means): one hostile audit (`AUDIT-3-average.md`). Theorem 3 of the text below is Corollary 2 of `papers/p185-lyapunov-exponent-skew-shift-almost-every-frequency.tex`: two hostile audits of a longer version of the proof (`AUDIT-7-uniform.md`, `AUDIT-8-uniform-second.md`); label: "partial result, two hostile audits, not independently reconstructed".
~~~

## Part 3. The companion paper (not asked for; a proposal for its author)

`papers/p185-lyapunov-exponent-skew-shift-bulk.tex` says in two places that the statement for almost every frequency is open. This is no longer right if the new paper is published. The OLD texts below are from version 2 (`/home/ubuntu/work/build/p185b/`, sha256 `e64cec7e24744b0e027c592de6e7ae163a64aaa87ef1240bf70219c320b98423`). Each occurs exactly once there. No number of a theorem, lemma or equation changes.

### W1. Line 102: Section 1.2, after Corollary 2

OLD
~~~text
For almost every $\alpha$ one would need Theorem~\ref{thm:main} with a lower bound for $\eps_0$ in terms of $q$, which we do not have in this paper.
~~~
NEW
~~~text
For almost every $\alpha$ one needs a version of Theorem~\ref{thm:main} with a lower bound for $\eps_0$ in terms of $q$. We do not have it in this paper; see the later paper \cite{LU}.
~~~

### W2. Line 154: "What stays open", second sentence

OLD
~~~text
In the cases (i) to (iii) we have no lower bound for $L$ at single energies, and we have no result on (iv).
~~~
NEW
~~~text
In the cases (i) to (iii) this paper gives no lower bound for $L$ at single energies, and it has no result on (iv).
~~~

### W3. Line 156: "What stays open", item (i) (whole line)

OLD
~~~text
\emph{(i)} Energies in $(-2,2)$ for a fixed typical $\alpha$ and arbitrarily small $\lambda$. For this one needs a version of Theorem~\ref{thm:main} that is uniform in $q$, for $q^2\eps$ small and $\lambda=A\sqrt{q\eps}$. In Lemma~\ref{lem:cell} we sum absolute values over $8q$ terms, and so our $\eps_0$ is much smaller than $q^{-2}$.
~~~
NEW
~~~text
\emph{(i)} Energies in $(-2,2)$ for a fixed typical $\alpha$ and arbitrarily small $\lambda$. For this one needs a version of Theorem~\ref{thm:main} that is uniform in $q$, for $q^2\eps$ small and $\lambda=A\sqrt{q\eps}$. In Lemma~\ref{lem:cell} we sum absolute values over $8q$ terms, and so our $\eps_0$ is much smaller than $q^{-2}$. In the later paper \cite{LU} such a version is proved, with a larger error and for fractions $\frac pq$ from an explicit class. For almost every $\alpha$ it applies to special intervals of couplings that tend to $0$. For the other small couplings the question stays open.
~~~

### W4. References: new item before [SSB08]

OLD
~~~text
\bibitem[SSB08]{SSB}
~~~
NEW
~~~text
\bibitem[LU]{LU} \emph{The Lyapunov exponent of the skew-shift Schr\"odinger operator at small coupling: almost every frequency}, curated by Paata Ivanisvili, 22 December 2026. Unrefereed and generated with an AI system; file \texttt{papers/p185-lyapunov-exponent-skew-shift-almost-every-frequency.pdf} in the repository that contains this paper. It uses the present paper and is not used here.

\bibitem[SSB08]{SSB}
~~~
