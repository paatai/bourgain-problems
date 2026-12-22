r"""Fixes of AUDIT-PAPER-EIGENVALUES.md as (label, kind, place, reason, old, new).
Checks that every old wording occurs exactly once in the given version, prints its line number, applies all fixes to COPIES
(never to the originals) and writes the copies to the output folder.
usage: python3 i_fixes.py paper.tex SHEET-TEXT.md outdir            table of the fixes, corrected copies
       python3 i_fixes.py paper.tex SHEET-TEXT.md outdir markdown   the fix section of the report (inserted by build_report.py)
"""
import sys

PAPER = [
 ("F1", "required", "abstract, item (2)",
  "The hypothesis is missing. Item (2) is Theorem 4, which needs (D): bounded densities and bounded supports. In the abstract these words stand only in item (1). Without a bound for the densities item (2) is false: for the density c/(|v| log^2(1/|v|)) near 0 all n values V_x are in [-b,b] with probability log(1/b)^(-n), and then all eigenvalues of H_Lam are within b of those of eps Delta. So for a product B of m short intervals the probability is not bounded by any power of |B| (script `l_abstract2.py`).",
  r"(2) In large finite cubes $\Lam$ and without localization, the probability that some",
  r"(2) For bounded densities with bounded supports, in large finite cubes $\Lam$ and without localization, the probability that some"),
 ("F2", "required", "Section 1.7, \"One eigenvalue, and simplicity\"",
  "Theorem 1 of Naboko-Nichols-Stolz only recalls the result of Simon. The more general operators are in their Theorems 2 and 3.",
  r"For more general operators see Naboko, Nichols and Stolz \cite[Theorem~1]{NNS13}, and for finite tori see \cite{GL26}.",
  r"For more general operators see Naboko, Nichols and Stolz \cite[Theorems~2 and~3]{NNS13}, and for finite tori see \cite{GL26}."),
 ("F3", "required", "Section 1.7, \"Profiles of eigenfunctions\"",
  "The text presents Theorem 4(ii) for products of intervals as progress on a question of Aizenman and Warzel. But for products the usual Wegner estimate is better, as the paper itself says in Section 1.5. This holds also for the power 1/2 for 2x2 matrices.",
  r"Theorem~\ref{thm:finite}(ii) with $B=I_1\times\dots\times I_m$ is a bound of this kind, with a smaller power and with a factor $|\Lam|^{4m+1}$.",
  r"For such products Theorem~\ref{thm:finite}(ii) gives nothing new: the usual Wegner estimate bounds the probability by $\rho|\Lam|\min_j|I_j|\le\rho|\Lam|\prod_j|I_j|^{1/m}$, and $1/m>s$."),
 ("F4", "required", "Section 1.7, \"Small divisors\"",
  "The sentence is right for Theorem 3.5 of Liu and Wang, but their paper contains more, and the reader is not told: their Theorems 2.5 and 2.6 bound combinations with two further eigenvalues. I read both again at the source.",
  r"Combinations with two further eigenvalues enter there only through a counting statement.",
  r"Combinations with two further eigenvalues $E,E'$ enter in this theorem only through a counting statement. In finite volume, for exponentially localized eigenfunctions, $|n\cdot\omega+E-E'|$ is bounded from below in \cite[Theorems~2.5 and~2.6]{LW24} if some $|n_k|\ge2$, or at least three $n_k$ are not zero, or $\sum_kn_k\ne0$; the combinations $\omega_k-\omega_l+E-E'$ are not covered there."),
 ("F5", "required", "Provenance, first paragraph",
  "The last sentence is no longer true after this report. And \"Both kinds of checks were made for earlier versions\" sounds as if everything had been reconstructed.",
  r"Both kinds of checks were made for earlier versions. The present text was written by a further agent, which went through all steps again; an audit of the present text is not finished.",
  r"Both kinds of checks were made for earlier versions, the second one only for a part of the results; this is said below for each theorem. The present text was written by a further agent, which went through all steps again. It was then audited statement by statement and proof by proof, and found valid with minor fixes of wording and credit, which are included here. This last audit was made by the agent whose remarks are listed below under Theorems~\ref{thm:linear}, \ref{thm:finite} and~\ref{thm:infinite}; for these remarks it is not an independent check."),
 ("F6", "required", "Provenance, Theorems 3 to 5",
  "The order of 14:34 UTC: it must be said that no reconstruction is planned.",
  r"Attempts at an independent reconstruction of these parts were stopped by the platform before they gave a result; they were not repeated.",
  r"Attempts at an independent reconstruction of these parts were stopped by the platform before they gave a result; they were not repeated, and none is planned."),
 ("F7", "required", "Provenance, Theorems 3 to 5",
  "`AUDIT-R0.md` checked the remarks as they stand in `AUDIT2.md`, not the text of the paper.",
  r"Another agent checked these remarks and found no gap.",
  r"Another agent checked these remarks, in the form that they had before the present text was written, and found no gap."),
 ("F8", "required", "Provenance, Theorem 5(iii) and details",
  "The list is not complete (range of q, Proposition 6), and it does not say who checked these details.",
  r"The present condition was proposed by the agent that made the check; it follows from the lower bound \eqref{eq:logbound}. Some details of the statements were added in the present text: the bound for the probability in Theorem~\ref{thm:linear}(ii), the dependence on $h$ in Theorem~\ref{thm:linear}(iii), the bound \eqref{eq:profiles} in Theorem~\ref{thm:finite}(i), and the vectors with an entry $\pm2$ at one of the last two places in Theorem~\ref{thm:linear}(i) and Theorem~\ref{thm:infinite}(iv).",
  r"The present condition was proposed by the agent that made the check; it follows from the lower bound \eqref{eq:logbound}. This bound with its consequences, and the following details of the statements, were checked by a second agent only in the audit of the present text: the bound for the probability in Theorem~\ref{thm:linear}(ii), the dependence on $h$ and the range of $q$ in Theorem~\ref{thm:linear}(iii), the bound \eqref{eq:profiles} in Theorem~\ref{thm:finite}(i), the vectors with an entry $\pm2$ at one of the last two places in Theorem~\ref{thm:linear}(i) and Theorem~\ref{thm:infinite}(iv), and the numbers $A_0$ and $\tau_r$ in Proposition~\ref{prop:good}."),
 ("F9", "required", "Provenance, Theorem 7",
  "The check of the arbitrary site y is now finished. The same sentence should name the other two places of Section 8 that were in no earlier check.",
  r"The case of an arbitrary site $y$ was proposed by the auditing agent and added later; its check is not finished.",
  r"The case of an arbitrary site $y$ was proposed by the auditing agent and added later. This case, Lemma~\ref{lem:count} and the remarks in Section~\ref{subsec:remarks} were checked by a second agent only in the audit of the present text."),
 ("F10", "coordinator", "Section 1.1, macro \\Companions",
  "The state of the checks of the companion papers is not known to me. The new wording stays true whatever their result is. If a companion paper fails its check, the sentences about it (Section 1.1 and Section 1.8(4)) must be removed.",
  r"Both papers are generated by AI and not refereed, and their checks are not finished; nothing in the present paper depends on them.",
  r"Both papers are generated by AI and not refereed; what was checked is said in the last section of each of them. Nothing in the present paper depends on them."),
 ("F11", "optional", "proof of Lemma 13",
  "Theorem 2.3 of Combes-Germinet-Klein is for nested intervals; the lemma is stated for arbitrary intervals. The proof as printed covers both.",
  r"This is \cite[Theorem~2.3]{CGK09}, with the same proof.",
  r"For $I_1\subset\dots\subset I_r$, the only case that we use below, this is \cite[Theorem~2.3]{CGK09}. The same proof works for arbitrary intervals, because of the positive parts."),
 ("F12", "optional", "Section 8.9, remark (1)",
  "The number sigma_* is that of part (i) for M_1 = 2p(M+1), as in the proof of (ii). The text does not say it.",
  r"So if $\sum_x(1+|x|)^{\sigma+A_0+1}|u(0,x)|\le R_0$, then the scaling in the last proof shows",
  r"So if $\sigma\ge\sigma_*$ for the number $\sigma_*$ that belongs to $M_1=2p(M+1)$ in (i), and if $\sum_x(1+|x|)^{\sigma+A_0+1}|u(0,x)|\le R_0$, then the scaling in the last proof shows"),
]
SHEET = [
 ("S1", "required", "(a), \"Credit and what was known\", last sentence",
  "The sentence is not right: the paper cites the bound of Chulaevsky and Suhov in Section 1.7. Without interaction it is a bound for E_1+E_2-E_3-E_4. (The journal data agree with Crossref.)",
  r"Apart from the special tuples of Liu and Wang we found no earlier proof of such bounds for linear combinations of three or more eigenvalues with \(\sum_jk_j=0\).",
  r"Apart from the special tuples of Liu and Wang, and from a bound of V.~Chulaevsky and Y.~Suhov (Comm. Math. Phys. 283 (2008) 479--489, Theorem~2) that covers \(E_1+E_2-E_3-E_4\) for eigenvalues of finite boxes that are not all close to each other, we found no earlier proof of such bounds for linear combinations of three or more eigenvalues with \(\sum_jk_j=0\)."),
 ("S2", "required", "(a), last paragraph",
  "The order of 14:34 UTC: it must be said that no reconstruction is planned.",
  r"they were not repeated. The paper is not refereed, and no human has checked it.",
  r"they were not repeated, and none is planned. The paper is not refereed, and no human has checked it."),
 ("S3", "optional", "(a), Theorem 2",
  "The constant depends on more than s.",
  r"is at most \(C_sg^s\) for every \(s<\frac14\).",
  r"is at most \(Cg^s\) for every \(s<\frac14\), where \(C\) depends on \(s,m,\tau,T\) and on the model."),
 ("S4", "optional", "(b), first item",
  "The same point as F4.",
  r"the size of \(|n|\) and of the box is bounded in terms of the coupling.",
  r"the size of \(|n|\) and of the box is bounded in terms of the coupling. For some combinations \(n\cdot\omega+E-E'\) with two further eigenvalues see their Theorems 2.5 and 2.6 (finite volume)."),
]

if __name__ == "__main__":
    paper, sheet, out = sys.argv[1:4]
    md = len(sys.argv) > 4
    for name, fixes, target in ((paper, PAPER, "paper_fixed.tex"), (sheet, SHEET, "SHEET-TEXT_fixed.md")):
        t0 = open(name, encoding="utf-8").read()
        t = t0
        for lab, kind, place, why, old, new in fixes:
            n = t.count(old)
            line = t0[:t0.index(old)].count("\n") + 1 if old in t0 else None
            if md:
                print(f"**{lab} ({kind}; {place}, line {line}).** {why}\n\nOld:\n\n```latex\n{old}\n```\n\nNew:\n\n```latex\n{new}\n```\n")
            else:
                print(f"{lab:4s} {kind:11s} line {line}: old wording occurs {n} time(s)" + ("" if n == 1 else "   <-- CHECK"))
            if n == 1:
                t = t.replace(old, new)
        open(f"{out}/{target}", "w", encoding="utf-8").write(t)
