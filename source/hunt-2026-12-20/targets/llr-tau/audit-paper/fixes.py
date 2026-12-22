#!/usr/bin/env python3
"""Replacement texts of AUDIT-PAPER.md, Section 9, for the version of the paper that was audited
(tex sha256 05e0a43a...). The script checks that every old text occurs exactly once.

  python3 fixes.py PAPER.tex OUT.tex            write the paper with all replacements to OUT.tex (for a test run of LaTeX)
  python3 fixes.py --missing NEXT.tex OUT.tex   the same for the working copy next/ of 11:40 UTC, but only with the replacements
                                                that are still missing there (MISSING below)
  python3 fixes.py --markdown                   print the replacement texts in the form used in AUDIT-PAPER.md
"""
import sys

MISSING = ("R1a", "R1b", "R2a", "R2b", "R4b", "O1", "O2", "O4", "O5", "O7")

REQUIRED, OPTIONAL = "required", "optional"

# (name, kind, place, old text, new text)
FIXES = [

("R1a", REQUIRED, "abstract, last two sentences",
r"""\gate{GATE: result of the audits and of the blind reconstruction} It is unrefereed and has not been checked by a human.""",
r"""AI workers who had no part in finding the proof audited it. Another AI worker, who knew only the statement and two theorems on uniform expansion, found the proof for subgroups of $\SL(2,\C)$ independently. The proof is unrefereed and has not been checked by a human."""),

("R1b", REQUIRED, "Provenance",
r"""\gate{GATE: results of the two hostile audits and of the blind reconstruction (December 2026), and what they changed, to be inserted here} The paper is unrefereed, and no human has checked the proof.""",
r"""Four AI workers who had no part in finding the proof examined it in December 2026. The first one audited an earlier version of the proof of Theorem~\ref{thm:main}. This audit led to Proposition~\ref{prop:criterion}, to item (F6) of Lemma~\ref{lem:facts} and to the present proof of Claim~2 in Section~\ref{subsec:step1}; the earlier version used \cite[Corollary~6 and Proposition~8]{SGV12} instead (see Remark~\ref{rem:oldroute}). The second one audited the proof of Theorem~\ref{thm:sl2}, the introduction and the literature, and found no error in the proof. The third one knew only the statement and two theorems on uniform expansion, \cite[Corollary~1.1]{BrG10} and \cite[Theorem~3.1]{BB26}. It found a proof of Theorem~\ref{thm:sl2} with the same idea, and a proof of Theorem~\ref{thm:main} that is conditional on the second of these theorems. The fourth one read the whole paper and found no error in the proofs. The note on the proof of \cite[Proposition~17]{SGV12} in Section~\ref{subsec:sgv}, the restriction in Remark~\ref{rem:example} and several credits are due to these audits. The paper is unrefereed, and no human has checked the proof."""),

("R2a", REQUIRED, "Section 2.2, last sentence",
r"""We use this result in Section~\ref{subsec:step1}, and only for primes $q$.""",
r"""We use this result in Section~\ref{subsec:step1}, and only for primes $q$ and semisimple groups $\mathbb G$.

\emph{A note on the proof.} One step of the proof in \cite{SGV12} needs a small addition. Let $\mathbb G$ be semisimple. In the first case of the proof of \cite[Proposition~17]{SGV12} (p.~19) it is said that the line $\wedge^{\dim\mathfrak h}\mathfrak h$ is not invariant under $\mathbb G$ if the proper subgroup $\mathbb H$ with the Lie algebra $\mathfrak h$ is not normal. This is correct if the identity component $\mathbb H^0$ is not normal, but not in general, for example not if $\mathbb H$ is finite and not central. Suppose that $\mathbb H^0$ is normal. Then some simple factor $\mathbb L_i$ of $\mathbb G$ is not contained in $\mathbb H$. It commutes with $\mathbb H^0$, so the image of $\mathbb H$ under the adjoint representation of $\mathbb L_i$ is finite. This representation is in the list $\rho_1,\rho_2,\dots$ that is constructed in the same proof. All $\rho_i$ are injective on the free group $\Gamma'$ of \cite[Proposition~20]{SGV12}; this follows from the properties 1--4 in \cite[Proposition~21]{SGV12} by the usual ping-pong argument, and it is stated in \cite[p.~12]{SG17}. So $\Gamma'\cap\mathbb H$ is a finite subgroup of a free group, and hence trivial. Since the set $\mathcal L_\delta(H^\sharp)$ in \cite[Section~3.3]{SGV12} is contained in $\mathbb H$, it contains no element of $\Gamma'$ except possibly $1$, and the rest of the proof does not change. (In \cite[p.~12]{SG17} the statement of \cite[Proposition~17]{SGV12} is quoted for infinite subgroups $\mathbb H$ only.)"""),

("R2b", REQUIRED, "Remark 21, last paragraph",
r"""is proved in \cite[Section~3]{SGV12} without the product theorem.""",
r"""is proved in \cite[Section~3]{SGV12} without the product theorem; see also the note in Section~\ref{subsec:sgv}."""),

("R3a", REQUIRED, "Section 1.3, \"The remaining groups\"",
r"""There are groups that belong to none of these classes.""",
r"""There are groups that belong to none of these classes, if the last class is understood for the given matrices."""),

("R3b", REQUIRED, "Remark 20, first paragraph",
r"""This group is Zariski dense in $\SL(2,\C)$. It belongs to none of the classes in Section~\ref{subsec:known} for which nested and co-final families were known.""",
r"""This group is Zariski dense in $\SL(2,\C)$. As a subgroup of $\SL(2,\C)$ it belongs to none of the classes in Section~\ref{subsec:known} for which nested and co-final families were known. Parts (1) and (3) below concern the abstract group $\Gamma$; part (2) concerns the given matrices and their conjugates. We do not know whether $\Gamma$ is isomorphic to another linear group that contains a finitely generated subgroup with algebraic entries as in Remark~\ref{rem:algebraic}. This would follow, for example, if the specialization $b\mapsto4$ were injective on $\Gamma$, because $u(1)$ and $v(4)$ generate a Zariski dense subgroup of $\SL(2,\C)$ with integral entries."""),

("R4a", REQUIRED, "Section 1.3, \"What is new\", end of item (1)",
r"""also when no single specialization to a number field is faithful. (2)""",
r"""also when no single specialization to a number field is faithful. The idea to obtain nested families from products of different primes is older. Long, Lubotzky and Reid use it in the proof of \cite[Proposition~4.1]{LLR08} and mention it as a way to nested families in \cite[pp.~155--156]{LLR08}; over number fields it is carried out in \cite[Corollary~6]{SGV12}. (2)"""),

("R4b", REQUIRED, "Section 1.3, \"Transcendental entries, weaker conclusions\"",
r"""The elements in the kernel of this specialization lie in all the $N_j$.""",
r"""The elements in the kernel of this specialization lie in all the $N_j$. The same holds for an earlier result of Breuillard, the ``Lubotzky super-alternative'' \cite[pp.~3--4 and Theorem~1.4]{Br15}: if a finitely generated subgroup of $\GL(n,\C)$ is not virtually solvable, then a subgroup of finite index has a homomorphism to the rational points of a connected, simply connected, semisimple group over $\Q$ whose reductions modulo $p$ are onto and give expanders, uniformly in $p$, for all large primes $p$. By \cite{SGV12} one can also combine several primes, with a constant that does not depend on their number \cite[p.~4]{Br15}."""),

("R4c", REQUIRED, "Section 9, \"The method\"",
r"""Lemma~\ref{lem:sparse} and Proposition~\ref{prop:criterion} are applications of this method.""",
r"""Lemma~\ref{lem:sparse} and Proposition~\ref{prop:criterion} are applications of this method. For two factors, the argument of Lemma~\ref{lem:sparse} is the first case in the proof of \cite[Proposition~8.4]{BGGT15} (p.~51 there). For two quasi-random factors of comparable size the passage from the factors to the product is much harder; see Salehi Golsefidy and Srinivas \cite{SGS25}."""),

("R4d", REQUIRED, "Section 1.4, \"Products\", first sentence",
r"""where $H_i$ is the image under $\vphi_i$. We choose the primes""",
r"""where $H_i$ is the image under $\vphi_i$. Property~$\tau$ for a family of subgroups need not pass to the intersections of its members. Lubotzky and \.Zuk asked whether it does \cite[Question~1.14]{LZ03}. Ab\'ert and Elek gave a counterexample with subgroups that are not normal \cite[Corollary~9]{AE12}, and a recent note of Ferudun, which is not refereed, gives one with normal subgroups \cite{Fe26}. We choose the primes"""),

("R5", REQUIRED, "Section 1.5, second sentence",
r"""Question~4 in \cite{SGV12}, which is attributed to Lubotzky, and Conjecture~2.25 in \cite{Lu12} ask for property~$\tau$ with respect to all congruence subgroups of $\Gamma\subset\GL(n,A)$.""",
r"""Question~4 in \cite{SGV12}, which is attributed to Lubotzky, asks for property~$\tau$ with respect to all congruence subgroups of a finitely generated group $\Gamma\subset\GL(n,A)$ with semisimple Zariski closure, where $A$ is an integral domain that is generated by the traces of the elements of $\Gamma$. (Conjecture~2.25 in \cite{Lu12} is a similar statement in which the identity component of the closure is only assumed to be perfect. In this generality it is false; see \cite[Example~5]{SGV12} and \cite[p.~4]{LSG22}.)"""),

("R6a", REQUIRED, "Section 1.2, first paragraph after Theorem 2",
r"""that is, a uniform gap modulo all powers of one prime, stays open; see""",
r"""that is, a uniform gap modulo all powers of one prime, stays open in general; see"""),

("R6b", REQUIRED, "Section 1.5, second paragraph, last sentence",
r"""As far as we know, this is open.""",
r"""As far as we know, this is open in general. For some groups the answer is positive by known results. One example are the groups with property~(T). Another one is the group in the example of Remark~\ref{rem:algebraic}, if $t$ is mapped to a unit of $\Z_p$ that is transcendental over $\Q$: its subgroup $\SL(2,\Z)$ maps onto $\SL(2,\Z/p^j\Z)$ for every $j$, and Selberg's theorem applies."""),

("O1", OPTIONAL, "end of Step 2 (Section 7.3)",
r"""A general version, from which \eqref{eq:small} could be quoted, is \cite[Theorem~7.2]{Br15}.""",
r"""For finitely generated subgroups of $\GL_n(\Q)$ with semisimple Zariski closure and for subvarieties that are defined over $\Q$, the same argument is in \cite[Propositions~2.7 and~5.2]{LM12}, where it is attributed to Bourgain, Gamburd and Sarnak. A general version is \cite[Theorem~7.2]{Br15}. The proof printed there specializes the group to a number field and does not say what becomes of a subvariety with transcendental coefficients; the determinants above settle this point. A stronger version, uniform in the generating set, is \cite[Theorem~1.3]{BB25}, a preprint."""),

("O2", OPTIONAL, "Section 9, \"Mass on subvarieties and subgroups\"",
r"""A general form of \eqref{eq:small} is \cite[Theorem~7.2]{Br15}.""",
r"""A general form of \eqref{eq:small} is \cite[Theorem~7.2]{Br15}; see also \cite[Theorem~1.3]{BB25}."""),

("O3", OPTIONAL, "Section 6.1, the sentence after the proof of (6.2)",
r"""We use $\theta_\vphi$ because its kernel is a normal subgroup of the whole group $\Gamma$, while $\psi$ is defined on $G^0$ only.""",
r"""We use $\theta_\vphi$ because its kernel is a normal subgroup of the whole group $\Gamma$, while $\psi$ is defined on $G^0$ only. For subgroups of $\GL_n(\Q)$ a similar device is used in \cite[Proposition~3.7]{LM12}."""),

("O4", OPTIONAL, "Section 9, \"Status of the sources\"",
r"""According to its acknowledgements, version~2 of \cite{AG25} is a revision, assisted by ChatGPT, ``following the referees corrections and advices''; we do not know of a publication.""",
r"""According to its acknowledgements, version~2 of \cite{AG25} is a revision ``following the referees corrections and advices''; we do not know of a publication."""),

("O5", OPTIONAL, "abstract",
r"""The new case is that of groups with transcendental matrix entries.""",
r"""The new case is that of groups with transcendental matrix entries, apart from some classes for which the conjecture follows from known results."""),

("O6", OPTIONAL, "Section 1.3, \"Two further classes\"",
r"""by a theorem of Ershov and Jaikin-Zapirain \cite[Theorem~2.6]{Lu12}.""",
r"""by a theorem of Ershov and Jaikin-Zapirain \cite[Theorem~2.6]{Lu12} (stated there for free rings; property~(T) passes to quotients)."""),

("O7", OPTIONAL, "Section 9, \"The criterion\"",
r"""with the product theorem \cite[Theorem~8.1]{BGGT15}.""",
r"""with the product theorem \cite[Theorem~8.1]{BGGT15}. The product theorem for one factor, on which this theorem rests, is due to Breuillard, Green and Tao \cite{BGT11} and, independently, to Pyber and Szab\'o \cite{PS16}."""),
]

# New entries of the bibliography: (key of the entry before which it is inserted, text)
BIB = [
("AG25", r"""\bibitem[AE12]{AE12} M.~Ab\'ert and G.~Elek, \emph{Dynamical properties of profinite actions}, Ergodic Theory Dynam. Systems \textbf{32} (2012), no.~6, 1805--1835; arXiv:1005.3188."""),
("BB26", r"""\bibitem[BB25]{BB25} O.~Becker and E.~Breuillard, \emph{Uniform spectral gaps, non-abelian Littlewood--Offord and anti-concentration for random walks}, arXiv:2512.15364v1, 17 December 2025. Preprint, not refereed."""),
("Br15", r"""\bibitem[BGT11]{BGT11} E.~Breuillard, B.~Green and T.~Tao, \emph{Approximate subgroups of linear groups}, Geom. Funct. Anal. \textbf{21} (2011), no.~4, 774--819; arXiv:1005.1881."""),
("HLW06", r"""\bibitem[Fe26]{Fe26} A.~Ferudun, \emph{Property~$(\tau)$ need not survive intersections of normal subgroups}, Zenodo, \url{https://doi.org/10.5281/zenodo.23137155}, 4 October 2026. Not refereed."""),
("LSG22", r"""\bibitem[LM12]{LM12} A.~Lubotzky and C.~Meiri, \emph{Sieve methods in group theory I: Powers in linear groups}, J. Amer. Math. Soc. \textbf{25} (2012), no.~4, 1119--1148; arXiv:1107.3666."""),
("No87", r"""\bibitem[LZ03]{LZ03} A.~Lubotzky and A.~\.Zuk, \emph{On property~$(\tau)$}, preliminary version of a book, 5 September 2003."""),
("SG17", r"""\bibitem[PS16]{PS16} L.~Pyber and E.~Szab\'o, \emph{Growth in finite simple groups of Lie type}, J. Amer. Math. Soc. \textbf{29} (2016), no.~1, 95--146."""),
("SGV12", r"""\bibitem[SGS25]{SGS25} A.~Salehi Golsefidy and S.~Srinivas, \emph{Random walk on group extensions}, Trans. Amer. Math. Soc. \textbf{378} (2025), no.~4, 2363--2428."""),
]


def apply(text, names=None):
    for name, kind, place, old, new in FIXES:
        if names is not None and name not in names:
            continue
        n = text.count(old)
        if n != 1:
            raise SystemExit(f"{name}: old text found {n} times")
        text = text.replace(old, new)
    for key, entry in BIB:
        if entry[:entry.index("}") + 1] in text or (names is not None and not cited(entry, text)):
            continue
        mark = "\\bibitem[" + key + "]"
        if text.count(mark) != 1:
            raise SystemExit(f"bibliography: {mark} found {text.count(mark)} times")
        text = text.replace(mark, entry + "\n\n" + mark)
    return text


def cited(entry, text):
    key = entry[entry.index("]{") + 2:entry.index("}")]
    return "{" + key + "}" in text


def markdown():
    out = []
    for kind in (REQUIRED, OPTIONAL):
        out.append("### " + ("9.1 Required" if kind == REQUIRED else "9.2 Optional") + "\n")
        for name, k, place, old, new in FIXES:
            if k != kind:
                continue
            out.append(f"**{name}** ({place}). Old text:\n")
            out.append("```latex\n" + old + "\n```\n")
            out.append("New text:\n")
            out.append("```latex\n" + new + "\n```\n")
    out.append("### 9.3 New entries of the bibliography\n")
    out.append("```latex\n" + "\n\n".join(e for _, e in BIB) + "\n```\n")
    return "\n".join(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args == ["--markdown"]:
        print(markdown())
    elif len(args) == 2 or (len(args) == 3 and args[0] == "--missing"):
        names = MISSING if len(args) == 3 else None
        with open(args[-2], encoding="utf-8") as f:
            text = f.read()
        with open(args[-1], "w", encoding="utf-8") as f:
            f.write(apply(text, names))
        print("replacements made:", len(names or FIXES))
    else:
        raise SystemExit(__doc__)
