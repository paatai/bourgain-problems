#!/usr/bin/env python3
"""Final edits of the P217 paper (22 December 2026): from the version of 11:40 UTC to the final version.

  python3 final_edits.py OLD.tex NEW.tex

OLD.tex is the version of 11:40 UTC (sha256 05bc88ef...). The names R1a, R1b, ... are those of AUDIT-PAPER.md, Section 9.
Every old text must occur exactly once.
"""
import sys

EDITS = [

("macro for the open places", r"""\newcommand{\gate}[1]{\textbf{[#1]}}
""", ""),

("comment before the abstract", r"""% GATE 1 of 2: replace the bracket in the last lines of the abstract by the result of the audits and of the blind reconstruction.
""", ""),

("comment before the Provenance", r"""% GATE 2 of 2: replace the bracket in the Provenance section by the results of the audits and of the blind reconstruction.
""", ""),

("O5", r"""The new case is that of groups with transcendental matrix entries.""",
r"""The new case is that of groups with transcendental matrix entries, apart from some classes for which the conjecture follows from known results."""),

("R1a", r"""\gate{GATE: result of the audits and of the blind reconstruction} It is unrefereed and has not been checked by a human.""",
r"""It was audited by AI agents that had no part in finding it; a blind reconstruction by another AI agent is complete for subgroups of $\SL(2,\C)$ and, in general, conditional on an unrefereed theorem. The proof is unrefereed and has not been checked by a human."""),

("R4b", r"""The elements in the kernel of this specialization lie in all the $N_j$.""",
r"""The elements in the kernel of this specialization lie in all the $N_j$. The same holds for an earlier result of Breuillard, the ``Lubotzky super-alternative'' \cite[pp.~3--4 and Theorem~1.4]{Br15}: if a finitely generated subgroup of $\GL(n,\C)$ is not virtually solvable, then a subgroup of finite index has a homomorphism to the rational points of a non-trivial connected, simply connected, semisimple group over~$\Q$ whose reductions modulo $p$ are onto and give expanders, uniformly in $p$, for all large primes~$p$. By \cite{SGV12} one can also combine several primes, with a constant that does not depend on their number \cite[p.~4]{Br15}."""),

("R2a", r"""We use this result in Section~\ref{subsec:step1}, and only for primes $q$.""",
r"""We use this result in Section~\ref{subsec:step1}, and only for primes $q$ and semisimple groups $\mathbb G$.

\emph{A note on the proof.} One step of the proof in \cite{SGV12} needs a small addition. Let $\mathbb G$ be semisimple. In \cite[Proposition~17]{SGV12} a finite list of non-trivial irreducible representations $\rho_1,\rho_2,\dots$ of $\mathbb G$ is constructed, and the claim is that every proper subgroup $\mathbb H$ of $\mathbb G$ leaves a line in one of them invariant. In the first case of the proof (p.~19) it is said that the line $\wedge^{\dim\mathfrak h}\mathfrak h$, where $\mathfrak h$ is the Lie algebra of $\mathbb H$, is not invariant under $\mathbb G$ if $\mathbb H$ is not normal. This is correct if the identity component $\mathbb H^0$ is not normal, but not in general, for example not if $\mathbb H$ is finite and not central. Suppose that $\mathbb H^0$ is normal. Then some simple factor $\mathbb L_i$ of $\mathbb G$ is not contained in $\mathbb H$. It commutes with $\mathbb H^0$, so the image of $\mathbb H$ under the adjoint representation of $\mathbb G$ on the Lie algebra of $\mathbb L_i$ is finite. This representation is in the list. All representations in the list are injective on the free group $\Gamma'$ of \cite[Proposition~20]{SGV12}; this follows from the properties 1--4 in \cite[Proposition~21]{SGV12} by the usual ping-pong argument, and it is stated in \cite[p.~12]{SG17}. So $\Gamma'\cap\mathbb H$ is finite, and hence trivial, because $\Gamma'$ is free. In the proof of \cite[Proposition~7]{SGV12} the group $\mathbb H$ is the one of \cite[Proposition~16]{SGV12}, and it contains the set $\mathcal L_\delta(H^\sharp)$ that is considered in \cite[Section~3.3]{SGV12}. So if $\mathbb H^0$ is normal, this set contains no element of $\Gamma'$ except possibly~$1$, and the rest of the proof does not change. (In \cite[p.~12]{SG17} the statement of \cite[Proposition~17]{SGV12} is quoted for infinite subgroups $\mathbb H$ only.)"""),

("R2b", r"""is proved in \cite[Section~3]{SGV12} without the product theorem.""",
r"""is proved in \cite[Section~3]{SGV12} without the product theorem; see also the note on the proof in Section~\ref{subsec:sgv}."""),

("O1", r"""For $\SL_d$ and groups in $\SL_d(\Z)$ this result is \cite[Corollary~1.1]{BG09}. A general version, from which \eqref{eq:small} could be quoted, is \cite[Theorem~7.2]{Br15}. That such bounds follow from uniform expansion modulo $p$ and the Lang--Weil estimates is also pointed out in \cite[p.~3, Remark~(d)]{BB26}.""",
r"""For $\SL_d$ and groups in $\SL_d(\Z)$ this result is \cite[Corollary~1.1]{BG09}. For finitely generated subgroups of $\GL_n(\Q)$ with semisimple Zariski closure and for subvarieties that are defined over $\Q$, the same argument is in \cite[Propositions~2.7 and~5.2]{LM12}; there Proposition~2.7 is attributed to Bourgain, Gamburd and Sarnak. A general version is \cite[Theorem~7.2]{Br15}. The proof printed there specializes the group to a number field and does not say what becomes of a subvariety with transcendental coefficients; the determinants above settle this point. That such bounds follow from uniform expansion modulo $p$ and the Lang--Weil estimates is also pointed out in \cite[p.~3, Remark~(d)]{BB26}. A stronger version, uniform in the generating set, is \cite[Theorem~1.3]{BB25}, a preprint; with it Steps~1 and~2 could be replaced by a quotation."""),

("O2", r"""A general form of \eqref{eq:small} is \cite[Theorem~7.2]{Br15}.""",
r"""A general form of \eqref{eq:small} is \cite[Theorem~7.2]{Br15}; see also \cite[Theorem~1.3]{BB25}."""),

("O7", r"""with the product theorem \cite[Theorem~8.1]{BGGT15}.""",
r"""with the product theorem \cite[Theorem~8.1]{BGGT15}. The product theorem for one factor, on which this theorem rests, is due to Breuillard, Green and Tao \cite{BGT11} and, independently, to Pyber and Szab\'o \cite{PS16}."""),

("O4 and status of the sources", r"""We know \cite{AG25} and \cite{BB26} only as preprints. According to its acknowledgements, version~2 of \cite{AG25} is a revision, assisted by ChatGPT, ``following the referees corrections and advices''; we do not know of a publication. The preprint \cite{BB26} has not been refereed, as far as we know. We know \cite{Sa26} only as a preprint. The manuscript \cite{LZ03} is a preliminary version and, as far as we know, not published. The note \cite{Fe26} is unrefereed and was, according to its text, developed with AI assistance. We quote these five sources for comparison only; no proof in this paper uses a statement from them. The papers \cite{AE12}, \cite{BrG10}, \cite{SGV12}, \cite{SG17}, \cite{CM06}, \cite{BGGT15}, \cite{Br15}, \cite{CLST22}, \cite{EJZ10}, \cite{KN06}, \cite{LM12}, \cite{LSG22}, \cite{Lu12} and \cite{Va12} were read in the arXiv version,""",
r"""We know \cite{AG25}, \cite{BB25}, \cite{BB26} and \cite{Sa26} only as preprints. According to its acknowledgements, version~2 of \cite{AG25} is a revision ``following the referees corrections and advices''; we do not know of a publication. The preprints \cite{BB25} and \cite{BB26} have not been refereed, as far as we know. The manuscript \cite{LZ03} is a preliminary version and, as far as we know, not published. The note \cite{Fe26} is unrefereed. We quote these six sources for comparison only; no proof in this paper uses a statement from them. The papers \cite{AE12}, \cite{BrG10}, \cite{SGV12}, \cite{SG17}, \cite{CM06}, \cite{BGGT15}, \cite{BGT11}, \cite{Br15}, \cite{CLST22}, \cite{EJZ10}, \cite{KN06}, \cite{LM12}, \cite{LSG22}, \cite{Lu12}, \cite{PS16} and \cite{Va12} were used in the arXiv version,"""),

("R1b", r"""\gate{GATE: results of the two hostile audits and of the blind reconstruction (December 2026), and what they changed, to be inserted here} The paper is unrefereed, and no human has checked the proof.""",
r"""In December 2026 three AI agents that had no part in finding the proof audited it. A fourth agent looked for a proof without seeing this one.

The first audit concerned an earlier version of the proof of Theorem~\ref{thm:main}. It found no gap in the argument itself, but it led to Proposition~\ref{prop:criterion}, to item (F6) of Lemma~\ref{lem:facts} and to the present proof of Claim~2 in Section~\ref{subsec:step1}; the earlier version used \cite[Corollary~6 and Proposition~8]{SGV12} instead (see Remark~\ref{rem:oldroute}). The second audit concerned the proof of Theorem~\ref{thm:sl2}, the introduction and the literature, and it found no error in the proof. The third one concerned the whole paper, and it found no error in the proofs. The note on the proof of \cite[Proposition~17]{SGV12} in Section~\ref{subsec:sgv}, the restriction in Remark~\ref{rem:example} and several credits are due to these audits.

The fourth agent knew only the statements and two theorems on uniform expansion, \cite[Corollary~1.1]{BrG10} and \cite[Theorem~3.1]{BB26}. It found a complete proof of Theorem~\ref{thm:sl2} with the same idea, and a proof of Theorem~\ref{thm:main} that is conditional on the second of these theorems, which has not been refereed. So there is no blind reconstruction of the proof of Proposition~\ref{prop:most}, the main step for general~$n$.

The paper is unrefereed, and no human has checked the proof."""),

("note of Ferudun, after Lemma 4", r"""This note is unrefereed and was developed with AI assistance.""", r"""This note is unrefereed."""),

("note of Ferudun, bibliography", r"""Unrefereed note, developed with AI assistance.""", r"""Unrefereed note."""),

("bibliography BB25", r"""\bibitem[BB26]{BB26}""",
r"""\bibitem[BB25]{BB25} O.~Becker and E.~Breuillard, \emph{Uniform spectral gaps, non-abelian Littlewood--Offord and anti-concentration for random walks}, arXiv:2512.15364v1, 17 December 2025. Preprint, not refereed.

\bibitem[BB26]{BB26}"""),

("bibliography BGT11", r"""\bibitem[Br15]{Br15}""",
r"""\bibitem[BGT11]{BGT11} E.~Breuillard, B.~Green and T.~Tao, \emph{Approximate subgroups of linear groups}, Geom. Funct. Anal. \textbf{21} (2011), no.~4, 774--819; arXiv:1005.1881v1.

\bibitem[Br15]{Br15}"""),

("bibliography PS16", r"""\bibitem[Sa26]{Sa26}""",
r"""\bibitem[PS16]{PS16} L.~Pyber and E.~Szab\'o, \emph{Growth in finite simple groups of Lie type}, J. Amer. Math. Soc. \textbf{29} (2016), no.~1, 95--146; arXiv:1005.1858v2.

\bibitem[Sa26]{Sa26}"""),
]


def main(old, new):
    with open(old, encoding="utf-8") as f:
        text = f.read()
    for name, a, b in EDITS:
        n = text.count(a)
        if n != 1:
            raise SystemExit(f"{name}: old text found {n} times")
        text = text.replace(a, b)
    with open(new, "w", encoding="utf-8") as f:
        f.write(text)
    print("edits made:", len(EDITS))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(*sys.argv[1:])
