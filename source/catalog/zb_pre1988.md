# zbMATH sweep, Bourgain 1975–1987 (worker ZA)

Scope: the 145 zbMATH records in `/agent/work/zb/parts/pre1988.md` (publication years 1976–1987). Every record was read; 73 of them carry review text (the rest are bibliographic only). Free full texts were collected for flagged papers and for every paper with a legitimate open copy:
- numdam: journal, seminar and Astérisque scans; the "Bourgain, Jean" author facet pages were also checked for extra items.
- matwbn: the Studia, Fund. Math. and Acta Arith. scans, mirrored at bibliotekanauki.pl.
- EuDML: Göttingen scans of Invent. Math.
- The journals' own open archives (Pacific J. Math., Ark. Mat.).
- The IMU archive of ICM proceedings.
- OCR of the published article retrieved through its DOI (PAMS 81, Acta Math. 152).
- The IHES preprint archive (`repo-archives.ihes.fr`, folder BOURGAIN 1984–1989).

Each full text was searched with the protocol pattern `probl|question|conjectur|ouvert|on ne sait|nous ne savons|unknown|not known|open|we do not know|it would be interesting`, and every hit was read in context.

Conventions:
- "IHES preprint" means the scanned preprint. Quotes come from its text layer, and formulas were checked on rendered page images where marked "image-checked". Page numbers are the preprint's own typed page numbers (the PDF page is given when different). The published wording was not compared unless stated.
- In quotes, `[sic]` reproduces a printing or typing slip, and `[...]` marks an omission. Symbols garbled by OCR are restored in LaTeX; the restoration is flagged in the entry and was checked on the page image unless the entry says otherwise. Words are never changed.
- French quotes are followed by "Translation (worker's)", which is outside the quotation.
- "Secondary: zbMATH review by X" marks a quote from a review, not Bourgain's wording.
- Statuses are the worker's quick, **unverified** guesses unless a source is named. "From memory" marks a citation I did not re-check.
- Overlaps with other catalog files: PL-001…PL-010 (ICM 1983/1986, `problem_lists.md`); MEM-017, MEM-020, MEM-021, MEM-022, MEM-024 (`memorial_and_attributions.md`); AX3-022 (Chowla, `arxiv_part3.md`); ZB-012/013 (zonotopes, `zb_1988_1999.md`). Entries that duplicate them are kept short and marked DUPLICATE. Where possible they add earlier primary locations.
- EXCLUDED-OWNER: nothing in this file is a variant of the Israel J. Math. 84 (1993) L¹ question.
- zbMATH gaps found: IHES/M/85/38 ("Estimations de certaines fonctions maximales", July 1985), IHES/M/86/17 (survey "Some recent discoveries related to high dimensional convex symmetric bodies", April 1986), IHES/M/85/17 (Bourgain–Milman, Mahler preprint, March 1985) and IHES/M/86/60 ("Approximation of zonoids by zonotopes", Dec. 1986) are not among the 145 records. The problem "Structure of the space of uniformly convergent Fourier series" in the Linear and Complex Analysis Problem Book (LNM 1043, 1984) is also absent (see PL-048).

## Shortlist: plausibly open and attackable in 72 h

| Rank | ID | One-line statement | Why it is a candidate |
|---|---|---|---|
| 1 | ZA-017 | Worst growth in dimension d of $\sup_\delta \delta\log N_\delta$, which bounds the $L^\infty_X\to L^1_X$ norm of the Hilbert transform from below | Finite-dimensional and checkable. A worker's sketch (unverified) gives $c\,d^{1/3}\le S(d)\le C\,d^{1/2}$ through the approximate rank of the half-graph matrix; numerically testable |
| 2 | ZA-006 | Is $\gamma(n,\lambda)=o(\sqrt n)$, where $\gamma(n,\lambda)$ is the worst projection constant in L¹ of n-dimensional λ-isomorphs of $\ell^1_n$? | Precise asymptotic statement; Kadec–Snobar gives $\sqrt n$, and Prop. 10 of the paper gives proportional well-complemented pieces. Explorable inside $\ell_1^N$ by LP |
| 3 | ZA-044 | Is $J>q$ necessary in the translation-invariant-forms theorem when $q>3$? | Concrete integer threshold; candidate extremal polynomials can be tested numerically |
| 4 | ZA-033 | Is every Sidon set in the dual of $\prod\mathbb Z(4)$ a finite union of dissociated (quasi-independent) sets? | First unsettled case of a classical problem; combinatorial (a Rado–Horn-type lemma over $\mathbb Z/4$) |
| 5 | ZA-035 | Is the K-convexity factor needed in $\log N\ge\beta K(E)^{-q}\dim E$ for cotype-q spaces $E\subset\ell^\infty_N$? | Quantitative. The case q = 2 seems to follow from the cotype-2 Euclidean-sections theorem (worker's remark), so the target is q > 2 |
| 6 | ZA-010 | If $\ell_\infty(X_n)$ has the DPP ($\dim X_n<\infty$), must $\ell_\infty(X_n^*)$ have it? | Concrete; still listed as open in 1994 |
| 7 | ZA-038 | ℓ¹-multipliers of $A(D^3)$ (is the answer ℓ²?) and the 3-fold Riesz projection | Concrete; the $A(D^2)$ proof is there to adapt (analytic de Leeuw–Kahane–Katznelson in three variables) |
| 8 | ZA-027 | Is there $\Lambda\subset\mathbb Z$ with $C_\Lambda$ failing the Dunford–Pettis property? | Still open in 1994; one construction settles it |

## Papers whose full text was read

| # | zbMATH | Paper (year) | Full-text source | Entries |
|---|---|---|---|---|
| 1 | 0378.46017 | A geometric characterization of the RNP, Compositio 36 (1978) | numdam CM_1978__36_1_3_0 | none |
| 2 | 0416.04001 | A stabilization property and its applications in the theory of sections, Sém. Choquet 1977/78, exp. 5 (1978) | numdam SC_1977__17_1_A3_0 | none |
| 3 | 0423.46011 | Un espace $\mathcal L^\infty$ jouissant de la propriété de Schur et de la propriété de Radon-Nikodym, SAF 1978–79, exp. 4 (1979) | numdam SAF_1978-1979____A4_0 | none (it refutes conjectures of others) |
| 4 | 0423.46010 | Un espace non Radon-Nikodym sans arbre diadique, SAF 1978–79, exp. 29 (1979) | numdam SAF_1978-1979____A25_0 | ZA-004 |
| 5 | 0419.28001 | Decompositions in the product of a measure space and a Polish space, Fund. Math. 105 (1979) | matwbn fm10515 (EuDML 211081) | ZA-001 |
| 6 | 0462.54027 | $F_{\sigma\delta}$-sections of Borel sets, Fund. Math. 107 (1980) | matwbn fm107111 | none |
| 7 | 0462.54028 | Borel sets with $F_{\sigma\delta}$-sections, Fund. Math. 107 (1980) | matwbn fm107114 | none |
| 8 | 0361.46016 | Sets with the Radon-Nikodym property in conjugate Banach spaces, Studia 66 (1980) | matwbn sm6638 | none |
| 9 | 0434.46017 | Dentability and finite-dimensional decompositions, Studia 67 (1980) | matwbn sm6719 (EuDML 218310) | ZA-002, ZA-003 |
| 10 | 0463.46013 | A nondentable set without the tree property, Studia 68 (1980) | matwbn sm68111 (EuDML 218312) | ZA-004 |
| 11 | 0454.46020 | Walsh subspaces of $L^p$-product spaces, SAF 1979–80, exp. 4 (1980) | numdam SAF_1979-1980____A3_0 | none (it answers a question) |
| 12 | 0451.46010 | Complémentation de sous-espaces $L^1$ dans les espaces $L^1$, SAF 1979–80, exp. 27 (1980) | numdam SAF_1979-1980____A24_0 | ZA-005, ZA-006 |
| 13 | 0437.46016 | A counterexample to a complementation problem, Compositio 43 (1981) | numdam CM_1981__43_1_133_0 | ZA-005–ZA-008 |
| 14 | 0513.03025 | A stabilization property and its applications in the theory of sections, Fund. Math. 112 (1981) | matwbn fm11213 | none (the "not known" sentences on its first page belong to the preceding paper by another author) |
| 15 | 0463.46027 | On the Dunford-Pettis property, PAMS 81 (1981), 265–272 | journal text (OCR via DOI 10.2307/2044207) | ZA-009, ZA-010 |
| 16 | 0476.46048 | Nouvelles propriétés des espaces $L^1/H^1_0$ et $H^\infty$, SAF 1980–81, exp. 3 (1981) | numdam SAF_1980-1981____A3_0 | ZA-012 |
| 17 | 0476.46019 | Unicité de certaines bases inconditionnelles, SAF 1980–81, exp. 4 (1981) | numdam SAF_1980-1981____A4_0 | ZA-013 |
| 18 | 0498.46014 | A Hausdorff-Young inequality for B-convex Banach spaces, Pacific J. Math. 101 (1982) | journal open archive (DOI 10.2140/pjm.1982.101.255) | ZA-015 |
| 19 | 0498.46013 | A remark on finite-dimensional $P_\lambda$-spaces, Studia 72 (1982) | matwbn sm72120 (EuDML 218427) | ZA-014 |
| 20 | 0495.43001 | Translation invariant complemented subspaces of $L^p$, Studia 75 (1982) | matwbn sm7518 (EuDML 218498) | ZA-016 |
| 21 | 0533.46035 | $H^\infty$ is a Grothendieck space, Studia 75 (1983) | matwbn sm75115 (EuDML 218480) | ZA-019, ZA-020 |
| 22 | 0546.43006 | Propriétés de décomposition pour les ensembles de Sidon, Bull. SMF 111 (1983) | numdam BSMF_1983__111__421_0 | ZA-018, ZA-033 |
| 23 | 0533.46008 | Some remarks on Banach spaces in which martingale difference sequences are unconditional, Ark. Mat. 21 (1983) | journal pdf, open archive (DOI 10.1007/BF02384306) | ZA-017 |
| 24 | 0592.46048 | New Banach space properties of certain spaces of analytic functions, ICM Warszawa 1983 (1984) | IMU ICM archive | ZA-022–ZA-026 (= PL-001…PL-005) |
| 25 | 0574.46039 | New Banach space properties of the disc algebra and $H^\infty$, Acta Math. 152 (1984) | journal text (OCR via DOI 10.1007/BF02392189) | ZA-022, ZA-026–ZA-029 |
| 26 | 0568.46011 | A result on the isomorphic embeddability of $\ell^1(\Gamma)$, Studia 78 (1984) | matwbn sm7816 | none |
| 27 | 0576.46040 | The Dunford-Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces, Studia 77 (1984) | matwbn sm77123 (EuDML 218532) | ZA-030 |
| 28 | 0578.43008 | Sidon sets and Riesz products, Ann. Inst. Fourier 35:1 (1985) | numdam AIF_1985__35_1_137_0 | none |
| 29 | 0564.46044 | On finitely generated closed ideals in $H^\infty(D)$, Ann. Inst. Fourier 35:4 (1985) | numdam AIF_1985__35_4_163_0 | ZA-036 |
| 30 | 0602.46060 | Some results on the bidisc algebra, Astérisque 131 (1985) | numdam AST_1985__131__279_0 | ZA-037–ZA-040 |
| 31 | 0615.42001 | Sur le minimum d'une somme de cosinus, Acta Arith. 45 (1985/86) | matwbn aa45410 | ZA-043 |
| 32 | 0576.43003 | Translation invariant forms on $L^p(G)$ $(1<p<\infty)$, Ann. Inst. Fourier 36:1 (1986) | numdam AIF_1986__36_1_97_0 | ZA-044 |
| 33 | 0614.42004 | A direct proof of van der Vaart's theorem, Studia 84 (1986) | matwbn sm84110 | none |
| 34 | 0609.30035 | A problem of Douglas and Rudin on factorization, Pacific J. Math. 121 (1986) | journal open archive (DOI 10.2140/pjm.1986.121.47) | none (it solves the problem) |
| 35 | 0628.43003 | A remark on entropy of abelian groups and the invariant uniform approximation property, Studia 86 (1987) | matwbn sm8615 | none (the "questions" hit belongs to the preceding paper by another author) |
| 36 | 0681.46019 | Geometry of Banach spaces and harmonic analysis, ICM Berkeley 1986 (1987) | IMU ICM archive | ZA-047–ZA-051 (= PL-006…PL-010) |
| 37 | 0616.31004 | On the Hausdorff dimension of harmonic measure in higher dimension, Invent. Math. 87 (1987) | EuDML 143431 (Göttingen scan); preprint IHES/M/86/11 also read | ZA-053 |
| 38 | 0617.52006 | Bourgain–Milman, New volume ratio properties for convex symmetric bodies in $\mathbb R^n$, Invent. Math. 88 (1987) | EuDML 143456 (Göttingen scan); preprint IHES/M/86/16 also read | ZA-054 |
| 39 | 0588.46011 | Bourgain–Milman, Distances between normed spaces, their subspaces and quotient spaces, Integral Equations Operator Theory 9 (1986) | IHES/M/84/57 | ZA-045 |
| 40 | 0621.42015, 0609.42016 | On high dimensional maximal functions associated to convex bodies, Amer. J. Math. 108 (1986); same title in Paris VI 1984/85, exp. 18 | IHES/M/84/58 | ZA-048 |
| 41 | 0584.43005 | Bourgain–Milman, Dichotomie du cotype pour les espaces invariants, C. R. Acad. Sci. Paris 300 (1985) | IHES/M/84/59 | ZA-035, ZA-051 |
| 42 | 0576.52002 | Bourgain–Milman, Sections euclidiennes et volume des corps symétriques convexes dans $\mathbb R^n$, C. R. Acad. Sci. Paris 300 (1985) | IHES/M/85/07 | none (it solves a volume-ratio question) |
| 43 | 0631.47008 | On the similarity problem for polynomially bounded operators on Hilbert space, Israel J. Math. 54 (1986) | IHES/M/85/09 | ZA-046 |
| 44 | 0583.43008 | Subspaces of $\ell^\infty_N$, arithmetical diameter and Sidon sets, LNM 1153 (1985) | IHES/M/85/11 | ZA-032, ZA-033, ZA-034 |
| 45 | 0608.42014 | On the spherical maximal function in the plane, Paris VI 1984/85, exp. 7 | IHES/M/85/33 | none |
| 46 | 0609.10043 | A Szemerédi type theorem for sets of positive density in $\mathbb R^k$, Israel J. Math. 54 (1986) | IHES/M/85/46 | ZA-050 |
| 47 | 0616.42013 | On the $L^p$-bounds for maximal functions associated to convex bodies in $\mathbb R^n$, Israel J. Math. 54 (1986) | IHES/M/85/50 | ZA-047 |
| 48 | 0626.42012 | Averages in the plane over convex curves and maximal operators, J. Anal. Math. 47 (1986) | IHES/M/85/56 | none |
| 49 | 0605.46016 | Bourgain–Lindenstrauss–Milman, Sur l'approximation de zonoïdes par des zonotopes, C. R. Acad. Sci. Paris 303 (1986) | IHES/M/86/52 | none |
| 50 | 0643.10045 | Ruzsa's problem on sets of recurrence, Israel J. Math. 59 (1987) | IHES/M/86/55 | none (it solves the problem) |
| 51 | 0634.28008 | Théorèmes ergodiques ponctuels pour certains ensembles arithmétiques, C. R. Acad. Sci. Paris 305 (1987) | IHES/M/87/21 | none |
| 52 | (not in list) | Bourgain–Milman, On Mahler's conjecture on the volume of a convex symmetric body and its polar (March 1985) | IHES/M/85/17 | ZA-054 (superseded by Invent. Math. 88) |
| 53 | (not in list) | Estimations de certaines fonctions maximales (July 1985; probably the note C. R. Acad. Sci. Paris 301 (1985), from memory) | IHES/M/85/38 | ZA-047 |
| 54 | (not in list) | Some recent discoveries related to high dimensional convex symmetric bodies (April 1986, survey) | IHES/M/86/17 | ZA-048, ZA-049, ZA-054 |
| 55 | (not in list) | Approximation of zonoids by zonotopes (Dec. 1986; precursor of Bourgain–Lindenstrauss–Milman, Acta Math. 162 (1989)) | IHES/M/86/60 | none. It recalls the Betke–McMullen conjecture $\zeta(N,n)=O(N^{-2})$ for fixed n, which is "not known to be untrue". The lower bound $N(B_3,\varepsilon)\ge c_3\varepsilon^{-4/5}$ of Acta 162 (quoted in ZB-012) refutes it for n = 3 |

The table lists 51 zbMATH records read in full and 4 related preprints. Secondary sources read and quoted:
- J. M. F. Castillo, M. González, "On the Dunford-Pettis property in Banach spaces", Acta Univ. Carolin. Math. Phys. 35 (1994), no. 2, 5–12 (http://dml.cz/dmlcz/702008).
- J. L. Martinez-Abejon, E. Odell, M. Popov, "Some open problems on the classical function space L1", Mat. Stud. 24 (2005).
- P. G. Casazza, N. J. Kalton, arXiv:math/9610210.
- E. Lorist, J. van Neerven, arXiv:2609.10444.
- The publisher abstract of Israel J. Math. 52 (1985).
- zbMATH reviews, named in each entry.

---

### ZA-001  Do the classes $\mathscr S_\alpha$ and $\mathscr F_\alpha$ coincide for all $\alpha<\omega_1$? (Baire class of sections)
- Paper: J. Bourgain, "Decompositions in the product of a measure space and a Polish space", Fund. Math. 105, 1979, 61–71. Link: https://doi.org/10.4064/fm-105-1-61-71 (scan: http://matwbn.icm.edu.pl/ksiazki/fm/fm105/fm10515.pdf; EuDML 211081)
- Location: p. 61, introduction
- Quote: "Hence $\mathscr M\otimes\mathscr B_Y$ is the union of the classes $\mathscr S_\alpha$ $(\alpha<\omega_1)$, consisting of the sets $A\in\mathscr M\otimes\mathscr B_Y$, such that $A(x)$ is of Baire class at most $\alpha$, for each $x\in X$, where the Baire class is defined with respect to the closed sets. Let $\mathscr F_0=\mathscr S_0$, which is stable under countable intersections. Starting from $\mathscr F_0$, we obtain a Baire system $(\mathscr F_\alpha)_{\alpha<\omega_1}$. It is a natural question if $\mathscr S_\alpha$ and $\mathscr F_\alpha$ coincide for all $\alpha<\omega_1$. We will answer if [sic] affirmatively for $\alpha = 1$ and $\alpha = 2$."
- Type: question
- Area: descriptive set theory / measure theory
- Source of text: journal pdf (matwbn; landscape scan, sentence image-checked)
- First impression: niche but precise. The two Fund. Math. 107 papers (1980) continue the programme for $F_{\sigma\delta}$ sections. In the Borel setting this looks settled by the "sections of a given Baire class" theorems of Saint Raymond and Louveau (Louveau, Trans. AMS 260 (1980), from memory). The version with a general σ-algebra $\mathscr M$ on a measure space should be checked. Status guess: probably SOLVED (unverified). 72 h: no, unless the measurable version turns out to be open.

### ZA-002  Is the RNP determined by the subspaces with a Schauder basis?
- Paper: J. Bourgain, "Dentability and finite-dimensional decompositions", Studia Math. 67, 1980, 135–148. Link: http://matwbn.icm.edu.pl/ksiazki/sm/sm67/sm6719.pdf (EuDML 218310)
- Location: p. 136, Problem 1
- Quote: "PROBLEM 1. If every subspace of X possessing a Schauder basis possesses the RNP, then need X also possess it? To the best of my knowledge, this problem is still open."
- Type: problem
- Area: Banach spaces (Radon–Nikodým property)
- Source of text: journal pdf (matwbn; image-checked)
- First impression: classical-flavoured structural question; precise. The paper works with finite-dimensional decompositions. Status guess: unknown. It may have been settled by the semi-embedding and $G_\delta$-embedding techniques (Bourgain–Rosenthal, J. Funct. Anal. 52 (1983); Ghoussoub–Maurey, 1983–85); check these first. 72 h: low.

### ZA-003  Does property (∗) imply dentability? (SOLVED)
- Paper: as ZA-002. Link: as ZA-002
- Location: p. 139, after Proposition 2; "Added in proof" at the end of the paper
- Quote: "PROPOSITION 2. If X has RNP, then X has property (∗). The converse is open. Thus PROBLEM 2. Does property (∗) imply dentability ?" Added in proof: "It follows from recent work of H. Rosenthal and the author [22] that Problem 2 stated above has negative solution."
- Type: problem
- Area: Banach spaces
- Source of text: journal pdf (matwbn)
- First impression: SOLVED negatively by the author with Rosenthal; [22] is probably "Geometrical implications of certain finite dimensional decompositions", Bull. Soc. Math. Belg. 32 (1980). Not a target.

### ZA-004  Stegall's tree question: does every space failing the RNP have the tree property? (SOLVED)
- Paper: (a) J. Bourgain, "A nondentable set without the tree property", Studia Math. 68, 1980, 131–139. Link: http://matwbn.icm.edu.pl/ksiazki/sm/sm68/sm68111.pdf (EuDML 218312). (b) J. Bourgain, "Un espace non Radon-Nikodym sans arbre diadique", Sém. Anal. Fonct. 1978–79 (Palaiseau), exposé 29, 1979. Link: http://www.numdam.org/item?id=SAF_1978-1979____A25_0
- Location: (a) p. 132, introduction; (b) first page
- Quote: (a) "PROBLEM 1. Is it true that every Banach space failing RNP has the tree-property ? PROBLEM 2. If a bounded, closed and convex set in a Banach space is not dentable, does it necessarily contain a tree? Clearly an affirmative answer to Problem 2 would solve Problem 1 affirmatively. Unfortunately the answer to the second question is negative as will be shown in this paper and hence Problem 1 remains open." (b) "Stegall (cf. [5]) a montré que tout espace dual non RNP contient un arbre diadique et il pose le problème en général." and "Théorème : Il existe des sous-espaces de L¹ non RNP et sans arbre diadique." Translation (worker's): "Stegall (cf. [5]) showed that every dual space failing RNP contains a dyadic tree, and he poses the problem in general." / "Theorem: there exist subspaces of L¹ failing RNP and without a dyadic tree."
- Type: problem
- Area: Banach spaces
- Source of text: journal pdf (matwbn) and seminar pdf (numdam)
- First impression: Problem 2 is answered negatively in (a). Problem 1 for dyadic trees is answered negatively in (b). The tree-property version is settled by Bourgain–Rosenthal, "Martingales valued in certain subspaces of L¹", Israel J. Math. 37 (1980) (from memory). Status: SOLVED (negative). Not a target.

### ZA-005  Best distortion constant in Dor's complementation theorem for L¹-isomorphs
- Paper: (a) J. Bourgain, "A counterexample to a complementation problem", Compositio Math. 43, 1981, 133–144. Link: http://www.numdam.org/item?id=CM_1981__43_1_133_0. (b) J. Bourgain, "Complémentation de sous-espaces L¹ dans les espaces L¹", Sém. Anal. Fonct. 1979–80, exposé 27, 1980. Link: http://www.numdam.org/item?id=SAF_1979-1980____A24_0
- Location: (a) p. 133 (Problem 1 and Dor's theorem) and p. 141 (§3, Problem 3); (b) p. XXVII.6, Remarques 3), question 1
- Quote: (a) "PROBLEM 1: Let μ and ν be measures and T : L¹(μ)→L¹(ν) an isomorphic embedding. Does there always exist a projection of L¹(ν) onto the range of T?" and "In [4], L. Dor obtained a positive solution to problem 1 provided ‖T‖‖T⁻¹‖ < √2." and "3. Our example leaves the following questions unanswered PROBLEM 3: What is the biggest λ such that problem 1 has a positive solution provided ‖T‖‖T⁻¹‖ > λ?" [sic: the sense requires "<"]. (b) "3) Le contre-exemple décrit ci-dessus laisse les deux questions suivantes ouvertes : 1. Quel est le supremum des λ < ∞ tels que pour tout isomorphisme T : L¹(μ) → L¹(ν) à image R, la condition ‖T‖ ‖T⁻¹‖ ≤ λ entraîne la complémentation de R ?" Translation (worker's): "3) The counterexample described above leaves the following two questions open: 1. What is the supremum of the λ < ∞ such that, for every isomorphism T: L¹(μ) → L¹(ν) with range R, the condition ‖T‖‖T⁻¹‖ ≤ λ implies that R is complemented?"
- Type: problem
- Area: Banach spaces (complementation in L¹)
- Source of text: journal pdf and seminar pdf (numdam; both image-checked)
- First impression: precise and quantitative. The paper's uncomplemented copy of ℓ¹ in L¹ answers Problem 1 negatively. The threshold lies between Dor's √2 and the distortion of that copy. Status guess: OPEN; I know of no improvement on √2 (unverified). 72 h: low–medium. One could try to push Dor's argument past √2, or to optimize the distortion of the counterexample.

### ZA-006  Projection constants of near-$\ell^1_n$ subspaces of L¹: is $\gamma(n,\lambda)=o(\sqrt n)$?
- Paper: as ZA-005 (a) and (b). Links: as ZA-005
- Location: (a) p. 142, Problem 4, followed by Proposition 10; (b) pp. XXVII.6–7, Remarques 3), question 2
- Quote: (a) "π(E) = inf{‖P‖; P : L¹→E is a projection}. Take further for fixed n = 1, 2, … and λ < ∞ γ(n, λ) = sup{π(E); dim E = n and d(E, ℓ¹(n)) ≤ λ}. PROBLEM 4: Find estimations on the numbers γ(n, λ). At this point, it does not seem even clear that for fixed λ < ∞ the following holds $\lim_{n\to\infty}\gamma(n,\lambda)/\sqrt n=0$." (b) "2. Pour λ < ∞ et d fixés, posons p(λ,d) = sup{p(E) ; E ↪ L¹ , dim E = d et Δ(E, ℓ¹(d)) ≤ λ} où p(E) = inf{‖P‖ ; P : L¹ → E projection} . On ne semble pas avoir de bonnes estimations pour p(λ,d). Est-il vrai que $\lim_{d\to\infty} p(\lambda,d)/\sqrt d = 0$ pour tout λ < ∞ ?" Translation (worker's): "2. For fixed λ < ∞ and d, put p(λ,d) = sup{p(E) : E ⊂ L¹, dim E = d and Δ(E, ℓ¹(d)) ≤ λ}, where p(E) = inf{‖P‖ : P: L¹ → E projection}. There do not seem to be good estimates for p(λ,d). Is it true that lim_{d→∞} p(λ,d)/√d = 0 for every λ < ∞?"
- Type: problem / question
- Area: local Banach space theory (projection constants)
- Source of text: journal pdf and seminar pdf (numdam; both image-checked)
- First impression: niche but natural; precise.
  - Known bounds: $\gamma(n,\lambda)\le\sqrt n$ (Kadec–Snobar). Proposition 10 on the same page reads: "Given λ < ∞, one can find constants c > 0 and C < ∞ such that if E is a finite dimensional subspace of L¹ satisfying d(E, ℓ¹(dim E)) ≤ λ, then E has a subspace F for which the following holds: 1. d(F, ℓ¹(dim F)) ≤ λ 2. dim F ≥ c dim E 3. There exists a projection P : L¹ → F with ‖P‖ ≤ C."
  - A positive answer by iterating Proposition 10 runs into the problem of uniform complementation inside $\ell_1^n$. A negative answer would need a random or Gluskin-type subspace with π(E) ≥ c√n.
  - Status guess: OPEN; no later reference found (unverified).
  - 72 h: medium. Relative projection constants of subspaces of $\ell_1^N$ are computable by LP, so small cases can be explored numerically.

### ZA-007  Translation-invariant subspaces of L¹(G) isomorphic to L¹(G): must they be complemented?
- Paper: as ZA-005 (a). Link: as ZA-005 (a)
- Location: p. 142, Problem 5
- Quote: "PROBLEM 5: Let G be an uncountable compact abelian group and E a translation invariant subspace of L¹(G), such that E is isomorphic to L¹(G). Must E be complemented?"
- Type: problem
- Area: harmonic analysis / Banach spaces
- Source of text: journal pdf (numdam; image-checked)
- First impression: niche; precise. The test case of ZA-008 turned out not to be isomorphic to L¹, so it gives no counterexample. Status guess: unknown; no later reference found. Check the literature on translation-invariant subspaces of L¹(G) (Lust-Piquard, Godefroy, Kalton–Pełczyński). 72 h: low.

### ZA-008  Walsh chaos of order ≥ 2 in L¹: an $\mathscr L^1$-space? isomorphic to L¹? (Pisier; SOLVED)
- Paper: as ZA-005 (a). Link: as ZA-005 (a)
- Location: pp. 142–143, Problem 6
- Quote: "Related to this question is the following one, due to G. Pisier [19]. PROBLEM 6: Let G be the Cantor group and define E as the subspace of L¹(G) generated by the Walsh-functions $w_S$ where $|S|\ge 2$. Obviously, E is uncomplemented. What about the following a. Is E an $\mathscr L^1$-space? b. Is E isomorphic to L¹(G)? It can be shown that E satisfies the Dunford-Pettis property (see [13] for definition and related facts)."
- Type: problem (attributed to Pisier)
- Area: Banach spaces
- Source of text: journal pdf (numdam). The page image was checked: "|S| ≥ 2" and the script $\mathscr L$; the text layer reads "ISI-2".
- First impression: SOLVED, negatively on both counts: N. J. Kalton, A. Pełczyński, "Kernels of surjections from $\mathscr L_1$-spaces with an application to Sidon sets", Math. Ann. 309 (1997) 135–158. Martinez-Abejon–Odell–Popov (2005) confirm it: "J. Bourgain asked whether the subspace spanned by the complement to the Rademacher functions in the Walsh system is isomorphic to L1 or, at least is an L 1-space. The answer to both questions is negative, as shown by N. J. Kalton and A. Pe lczynski ([66])." (In their text layer the script L appears as plain "L".) Not a target.

### ZA-009  DPP of $C(K,X)$ and $L^1(X)$ when X has the DPP (SOLVED)
- Paper: J. Bourgain, "On the Dunford-Pettis property", Proc. Amer. Math. Soc. 81, 1981, 265–272. Link: https://doi.org/10.2307/2044207
- Location: §4 (final remarks), remark 3
- Quote: "3. It is unknown if in general the D-P property of X implies the D-P property of $C_X$ and $L_X$. Corollary 9 gives us a positive solution to this question in case X is a C or L¹-space." (The text layer has "Cx", "Lx", "L'"; restored.)
- Type: question
- Area: Banach spaces
- Source of text: journal text (OCR of the published article, via the DOI)
- First impression: SOLVED negatively by M. Talagrand, Israel J. Math. 44 (1983) (from memory). Castillo–González (1994) confirm it, §2 after Question 3: "A strongly negative answer was given by Talagrand." Not a target.

### ZA-010  $\ell_\infty$-sums of finite-dimensional spaces: does the DPP pass to the duals of the summands?
- Paper: as ZA-009. Link: as ZA-009
- Location: §4, remark 4
- Quote: "4. So far, we do not know the answer to the following question: Suppose $(X_n)$ a sequence of finite dimensional Banach spaces such that $\oplus_\infty X_n$ is D-P. Does $\oplus_\infty X_n^*$ then have the D-P property?" (The text layer has "©„" for $\oplus_\infty$; restored. The index is $n$ throughout, checked on the page image on 22 December 2026.)
- Type: question
- Area: Banach spaces (Dunford–Pettis property, local theory)
- Source of text: journal text (OCR via the DOI). Castillo–González 1994 (http://dml.cz/dmlcz/702008), p. 7, Question 1(a), confirms the question was still open: "Let {X_n} be a sequence of finite dimensional spaces. Is it possible to obtain conditions implying that ℓ_∞(X_n) has the DPP? This is a difficult question. Bourgain [B1] proved that ℓ_∞(ℓ_1^n) has the DPP, and asked if ℓ_∞(X_n^*) has the DPP when ℓ_∞(X_n) has it." (image-checked)
- First impression: niche; precise and concrete. The same survey notes that $\ell_\infty(\ell_2^n)$ "is essentially the only known example of a Banach space X with the DPP such that X* fails to have DPP". Status guess: OPEN in 1994; later status unknown. Check later papers on the DPP of $\ell_\infty$-sums, e.g. by Castillo–González, González–Gutiérrez and Leung. 72 h: medium. A counterexample needs finite-dimensional $X_n$ with $\ell_\infty(X_n)$ DPP and $\ell_\infty(X_n^*)$ not; a uniform finite-dimensional reformulation of the DPP of $\ell_\infty$-sums would make it testable (check whether one exists).

### ZA-011  Question in "New classes of $\mathcal L^p$-spaces", p. 46: an $\mathcal L_\infty$-space failing the RNP without $c_0$ (SOLVED)
- Paper: J. Bourgain, New Classes of $\mathcal L^p$-Spaces, Lecture Notes in Math. 889, 1981. Link: https://doi.org/10.1007/BFb0096358
- Location: p. 46, per the review quoted below
- Quote: "Corollary 1. For each λ>1, there is a ${\mathcal L}^{\lambda}_{\infty}$-space which fails the RNP but still does not contain any isomorphic copy of $c_0$. This corollary answers a question raised in [J. Bourgain, New Classes of $L^p$-spaces, Lecture Notes Math. 889, p. 46 (1981; Zbl 0476.46020)]." (secondary: zbMATH review by Vazha Tarieladze of Bourgain–Pisier, Bol. Soc. Bras. Mat. 14 (1983), Zbl 0586.46011)
- Type: question
- Area: Banach spaces
- Source of text: secondary: zbMATH review by Vazha Tarieladze. The LNM volume was not accessible, and its own zbMATH record has no review.
- First impression: SOLVED by Bourgain–Pisier (1983). Not a target.

### ZA-012  Cotype of $L^1/H^1_0$ (SOLVED)
- Paper: J. Bourgain, "Nouvelles propriétés des espaces $L^1/H^1_0$ et $H^\infty$", Sém. Anal. Fonct. 1980–81, exposé 3, 1981. Link: http://www.numdam.org/item?id=SAF_1980-1981____A3_0
- Location: §III.2, remark after Proposition 1
- Quote: "En fait, on n'utilise la Prop. 1 que pour une valeur de τ quelconque. L'énoncé plus précis a pourtant son intérêt dans l'étude de questions plus quantitatives, comme le problème du cotype de L¹/H¹₀." Translation (worker's): "In fact, Prop. 1 is used only for some value of τ. The more precise statement is nevertheless of interest for more quantitative questions, such as the problem of the cotype of L¹/H¹₀."
- Type: implicit (problem named, not stated)
- Area: Banach spaces / Hardy spaces
- Source of text: seminar pdf (numdam; image-checked)
- First impression: SOLVED by the author. Acta Math. 152 (1984) proves that $L^1/H^1_0$ has cotype 2, and Astérisque 131 (1985), p. 285, restates it: "The previous observation implies formally that the spaces A(D)* and hence L¹/H¹₀ have the cotype-2 property." Not a target.

### ZA-013  Uniqueness of unconditional structure in the classes $\mathfrak X_n$ (SOLVED, negative already in $\mathfrak X_2$)
- Paper: J. Bourgain, "Unicité de certaines bases inconditionnelles", Sém. Anal. Fonct. 1980–81, exposé 4, 1981. Link: http://www.numdam.org/item?id=SAF_1980-1981____A4_0
- Location: §IV.1
- Quote: "Il est vraisemblable que si on ontroduit [sic] les classes $\mathfrak X_n$ en posant $\mathfrak X_1 = \{c_0, \ell^1, \ell^2\}$ et $\mathfrak X_{n+1}$ les espaces obtenus par sommes directes au sens $c_0$, $\ell^1$, $\ell^2$ des membres de $\mathfrak X_n$, on a l'unicité de la structure inconditionnelle pour tous ces espaces. Pourtant, même au niveau $\mathfrak X_2$, la question n'est pas encore complètement résolue." Translation (worker's): "It is likely that if one introduces the classes 𝔛_n by putting 𝔛₁ = {c₀, ℓ¹, ℓ²} and letting 𝔛_{n+1} be the spaces obtained as c₀-, ℓ¹- or ℓ²-direct sums of members of 𝔛_n, all these spaces have a unique unconditional structure. However, even at level 𝔛₂, the question is not yet completely resolved."
- Type: conjecture ("il est vraisemblable") and question
- Area: Banach spaces (unconditional bases)
- Source of text: seminar pdf (numdam; image-checked)
- First impression: SOLVED negatively in the Bourgain–Casazza–Lindenstrauss–Tzafriri Memoir (1985): "...while the spaces (ℓ_1⊕ℓ_1⊕...⊕ℓ_1⊕...)_2 and (c_0⊕c_0⊕...⊕c_0⊕...)_2 fail to have a unique u.b. up to equivalence and permutation." (secondary: zbMATH review by T. Precupanu, Zbl 0575.46011). Both spaces belong to $\mathfrak X_2$. See ZA-041. Not a target.

### ZA-014  Finite-dimensional $P_\lambda$-spaces: uniformly close to $\ell^\infty(d)$?
- Paper: J. Bourgain, "A remark on finite-dimensional $P_\lambda$-spaces", Studia Math. 72, 1982, 285–289. Link: http://matwbn.icm.edu.pl/ksiazki/sm/sm72/sm72120.pdf (EuDML 218427)
- Location: p. 285, introduction
- Quote: "The characterization of $P_\lambda$-spaces is a rather old and still unsolved problem. One may hope for an affirmative sulution [sic] to the following question, dealing with the finite-dimensional version of the problem: Does there exist for all λ < ∞ some constant $c_\lambda$ < ∞ such that $\Delta(E,\ell^\infty(d))\le c_\lambda$ holds, for any $P_\lambda$-space E of dimension d?"
- Type: question
- Area: local Banach space theory
- Source of text: journal pdf (matwbn; image-checked)
- First impression: famous and hard: this is the finite-dimensional $P_\lambda$ problem. Theorem 1 of the paper gives a subspace F with $\dim F>c^{-1}\dim E$ and $\Delta(F,\ell^\infty(\dim F))\le c$. Status guess: OPEN (believed open; unverified). 72 h: low.

### ZA-015  Does type p > 1 give $d(E,\ell^2(\dim E))\le K(\dim E)^{1/2-\varepsilon}$?
- Paper: J. Bourgain, "A Hausdorff-Young inequality for B-convex Banach spaces", Pacific J. Math. 101, 1982, 255–262. Link: https://doi.org/10.2140/pjm.1982.101.255
- Location: p. 262, "Remarks and questions", remark 3
- Quote: "3. One may ask the question whether or not Th. 1 remains valid for arbitrary ortonormal [sic] systems. Using results of [11], a positive solution should solve the following conjecture affirmatively. Question. Does there exist for all p > 1 and C < ∞ some ε > 0 and K < ∞ such that $d(E,\ell^2(\dim E))\le K(\dim E)^{1/2-\varepsilon}$ holds if E is a finite dimensional normed space of type p with type constant C? (d is the Banach-Mazur distance). The fact that the characters is heavily used in our argument [sic]. Using Prop. 3 and Prop. 4, one can show estimates for general ortonormal [sic] systems, but these are only of logarithmic order."
- Type: question (called a conjecture)
- Area: local Banach space theory / harmonic analysis
- Source of text: journal pdf (open archive; text layer)
- First impression: famous in local theory, hard, precise. Theorem 1 of the paper: a B-convex X satisfies an X-valued Hausdorff–Young inequality for characters, with some p > 1 and q < ∞. Known: spaces without uniform $\ell_1^k$'s have $d(E,\ell_2^n)=o(\sqrt n)$ (Milman–Wolfson). Status guess: the polynomial gain is OPEN as far as I know (unverified). 72 h: low.

### ZA-016  Complemented translation-invariant subspaces of $L^p(G)$ beyond groups of bounded order (implicit)
- Paper: J. Bourgain, "Translation invariant complemented subspaces of $L^p$", Studia Math. 75, 1982, 95–101. Link: http://matwbn.icm.edu.pl/ksiazki/sm/sm75/sm7518.pdf (EuDML 218498)
- Location: p. 95, introduction
- Quote: "From the descriptive point of view, our approach is satisfactory if the elements of G are of bounded order."
- Type: implicit
- Area: harmonic analysis (idempotent $L^p$ multipliers)
- Source of text: journal pdf (matwbn)
- First impression: niche and vague. A description for groups not of bounded order, such as $\mathbb T$, is left open; for p ≠ 2, classifying the idempotent $L^p$ multipliers on $\mathbb T$ is classical and hard. Status guess: OPEN in general (unverified). 72 h: no.

### ZA-017  Worst Hilbert-transform bound in dimension d: what is $\sup_{\dim X=d}\sup_{\delta>0}\delta\log N_\delta$?
- Paper: J. Bourgain, "Some remarks on Banach spaces in which martingale difference sequences are unconditional", Ark. Mat. 21, 1983, 163–168. Link: https://doi.org/10.1007/BF02384306
- Location: §3 "Some further remarks", p. 167
- Quote: "Assuming X a UMD-space and denoting $\|\mathscr H\|_{\infty,1}$ the $L^\infty_X\to L^1_X$ norm of the Hilbert-transform, one obtains in terms of the Hilbert-matrix $\big|\sum_{i,j=1,\,i\neq j}^{n}\frac{\langle x_i,x_j^*\rangle}{i-j}\big|\le n\|\mathscr H\|_{\infty,1}\max\|x_i\|\max\|x_j^*\|$ for each n and all sequences $(x_i)_{1\le i\le n}$, $(x_j^*)_{1\le j\le n}$ in X and X* (resp.). Fixing δ>0, define $N_\delta$ as the largest positive integer for which there exists a sequence $(x_i)_{1\le i\le n=N_\delta}$ in the unit ball of X such that $\mathrm{dist}(\mathrm{conv}(x_1,\dots,x_j),\mathrm{conv}(x_{j+1},\dots,x_n))\ge\delta$ for each j = 1, …, n. From the preceding, we get $\delta\log N_\delta\le\|\mathscr H\|_{\infty,1}$. (∗) Since in particular $N_\delta<\infty$ for each δ>0, X must be superreflexive (cfr. [5]). In [7], interpolation is used to construct a superreflexive space for which left hand side of (∗) is unbounded for δ→0. It might be interesting to determine the worse bound on the Hilbert transform for dim X=d<∞. In particular, what is $\sup_{\dim X=d}\sup_{\delta>0}(\delta\log N_\delta)$?"
- Type: "it would be interesting" + question
- Area: Banach spaces / harmonic analysis (UMD, vector-valued Hilbert transform)
- Source of text: journal pdf (open archive; formulas image-checked)
- First impression: niche but precise and finite-dimensional; the best 72 h candidate in this file. Write S(d) for the supremum.
  - Upper bound: $S(d)\le\|\mathscr H\|_{\infty,1}\le C\,d(X,\ell_2)\le C\sqrt d$ (John).
  - Lower bound, worker's sketch (unverified, but it uses only standard facts). Let M be an n×n matrix of rank r with $|M_{ij}|\le 3/2$, $M_{ij}\ge 1/2$ for i ≤ j and $M_{ij}\le-1/2$ for i > j. Write $M_{ij}=\langle u_i,v_j\rangle$ in $\mathbb R^r$ and give $\mathbb R^r$ the norm whose unit ball is $\mathrm{absconv}\{u_i\}$. The functionals $v_j/(3/2)$ have dual norm ≤ 1 and separate $\{u_i:i\le j\}$ from $\{u_i:i>j\}$ with gap 2/3, so $N_{2/3}(X)\ge n$ in dimension r.
  - The ±1 "greater-than" (half-graph) matrix has $\gamma_2$-norm O(log n) (triangular truncation). Johnson–Lindenstrauss projection of the factorization then gives such an M with $r=O(\log^3 n)$. Hence $S(d)\ge c\,d^{1/3}$.
  - The same route would give $d^{1/2}$ if the 1/2-approximate rank of the half-graph matrix were $O(\log^2 n)$; my recollection is that $\Omega(\log^2 n)$ is the known lower bound.
  - Consistency check: the constructed X is a quotient of $\ell_1^n$, whose Hilbert-transform constant is of order log n, which matches.
  - Status guess: Bourgain's question appears OPEN. I found no polynomial lower bound in what I read: Lorist–van Neerven (arXiv:2609.10444) build $2^n$-dimensional spaces with Hilbert-transform constant of order n, which is logarithmic in the dimension.
  - 72 h plan: (1) check the vector-valued harmonic analysis monographs (Hytönen–van Neerven–Veraar–Weis) for known growth in d; (2) verify the sketch, including the constant in (∗); (3) aim for $d^{1/2}$ via sharper approximate-rank bounds for half-graphs or a non-Euclidean margin construction. Small cases are numerically testable as LP/SDP computations of the margin rank.

### ZA-018  Is every Sidon set a finite union of quasi-independent sets?
- Paper: J. Bourgain, "Propriétés de décomposition pour les ensembles de Sidon", Bull. Soc. Math. France 111, 1983, 421–428. Link: http://www.numdam.org/item?id=BSMF_1983__111__421_0
- Location: §1, p. 422
- Quote: "Le problème de savoir si tout ensemble de Sidon est une réunion finie d'ensembles quasi-indépendants est ouvert. Énonçons deux résultats dans cette direction." Translation (worker's): "The problem of whether every Sidon set is a finite union of quasi-independent sets is open. Let us state two results in this direction."
- Type: problem
- Area: harmonic analysis (Sidon sets)
- Source of text: journal pdf (numdam)
- First impression: famous and hard; a classical problem of thin-set theory. Pisier's arithmetic characterization: Λ is Sidon iff every finite A ⊂ Λ contains a quasi-independent subset of size ≥ δ|A|. The paper settles $\prod\mathbb Z(n)$ for squarefree n, and splits any Sidon set into finitely many sets without nontrivial relations of a fixed length. Status guess: OPEN in general (unverified). 72 h: no for the general case; ZA-033 is the first open special case.

### ZA-019  Complemented subspaces of $H^\infty$: always $\ell^\infty$ or $H^\infty$?
- Paper: J. Bourgain, "$H^\infty$ is a Grothendieck space", Studia Math. 75, 1983, 193–216. Link: http://matwbn.icm.edu.pl/ksiazki/sm/sm75/sm75115.pdf (EuDML 218480)
- Location: p. 194, after Corollary 2
- Quote: "COROLLARY 2. $\ell^\infty$ embeds in any infinite-dimensional complemented subspace of $H^\infty$. It looks reasonable to conjecture that a complemented subspace of $H^\infty$ is either an $\ell^\infty$ or an $H^\infty$-isomorph."
- Type: conjecture
- Area: Banach spaces / spaces of analytic functions
- Source of text: journal pdf (matwbn; image-checked)
- First impression: famous-ish and hard. The author proved that $H^\infty$ is primary (Israel J. Math. 45 (1983)). Status guess: OPEN (unverified). 72 h: no.

### ZA-020  Can α(n) be replaced by a constant in Theorem 3 of "$H^\infty$ is a Grothendieck space"?
- Paper: as ZA-019. Link: as ZA-019
- Location: Theorem 3 (p. 194); §V "Remarks", remark 3 (p. 215)
- Quote: "3. Our methods provides [sic] estimates of the form $\alpha(n)/n<(\log n)^{-1/2+\delta}$. Is it possible to replace α(n) by a constant?"
- Context (not a quote): Theorem 3 takes disjointly supported $f_1,\dots,f_n$ in $L^1(\Pi)$ with $1\ge\|f_m\|_1\ge\|q(f_m)\|\ge\delta$, where q is the quotient map onto $L^1/H^1_0$. It produces $H^\infty$ functions $\varphi_m,\psi_m$ with (ii) $|\varphi_m|+|\psi_m|\le1$ for each m, (iii) $\sum_m|1-\psi_m|\le\alpha(n)$, where $\alpha(n)/n\to0$, and (iv) $\langle f_m,\varphi_m\rangle=\delta_1$ for each m. (Corrected 22 December 2026 from the scan: this note had $\varphi_m$ in place of $\psi_m$ in (iii) and called (iv) hard to read.)
- Type: question
- Area: $H^\infty$ / Banach spaces
- Source of text: journal pdf (matwbn; remark 3 image-checked)
- First impression: niche; precise. Related to Acta Math. 152 (1984), Theorem 4.1, which gives functions $g_m$ with $\sum|g_m|\le1$ and $\langle f_m,g_m\rangle=\delta_1\|f_m\|_1$. That theorem does not answer the question, because it gives no companion functions $\psi_m$ close to 1 (checked 22 December 2026). Status guess: unknown. 72 h: low–medium.

### ZA-021  Sine sums, Bohr's problem and a conjecture of Virot (lead; contents unknown)
- Paper: J. Bourgain, "Sur les sommes de sinus", Publ. Math. Orsay 83-01, exposé 3, 1983. Link: none found
- Location: per review
- Quote: "The paper deals with the estimation of the $L_\infty$-norm of a sine polynomial $\sum_{k\in \Lambda}\sin k\theta$ for certain sets Λ, in connection with a problem of H. Bohr on exponential polynomials [...] and with a recent conjecture of B. Virot on vector- valued Hilbert transforms in $L_p$." (secondary: zbMATH review by Miklós Mikolás)
- Type: implicit (problems of others; whether the paper leaves them open is unknown)
- Area: harmonic analysis
- Source of text: secondary: zbMATH review by Miklós Mikolás
- First impression: unknown, and neither problem is Bourgain's. Related to ZA-043 (cosine sums) and ZA-017 (vector-valued Hilbert transform). Not read; low priority.

### ZA-022  Approximation property of $H^\infty$ (DUPLICATE of PL-002)
- Paper:
  - (a) J. Bourgain, "New Banach space properties of certain spaces of analytic functions", Proc. ICM Warszawa 1983, Vol. 2, 945–951, 1984. Link: https://www.mathunion.org/fileadmin/ICM/Proceedings/ICM1983.2/ICM1983.2.ocr.pdf
  - (b) J. Bourgain, "New Banach space properties of the disc algebra and $H^\infty$", Acta Math. 152, 1984, 1–48. Link: https://doi.org/10.1007/BF02392189
  - (c) J. Bourgain, O. Reinov, "On the approximation properties for the space $H^\infty$", Report Dept. Math. Univ. Stockholm 11, 1983; also Math. Nachr. 122 (1985).
- Location: (a) p. 947; (b) §2, after Corollary 2.11, and "Added in proof"; (c) per review
- Quote: (a) "The approximation problem for $H^\infty$ is still unsolved." (b) "Since it is not known if $H^\infty$ has the bounded approximation property, extension of Corollary 2.8 to $H^\infty$ is not clear." Added in proof: "More recently, it was shown by the author that bounded linear operators from $H^\infty$ into a Banach space with cotype property factor through $L^\infty$, also without approximation hypothesis. This fact solves the problem related to Corollary 2.8, in section 2 of the paper." (c) "It is not known whether the space $H^{\infty}$ of bounded analytic functions on the open disc has the approximation property, i.e. whether the identity on $H^{\infty}$ can be uniformly approximated by finite rank operators on every compact." (secondary: zbMATH review by D. Amir)
- Type: problem
- Area: Banach spaces
- Source of text: (a) ICM pdf (OCR); (b) journal text (OCR via the DOI); (c) secondary: zbMATH review by D. Amir
- First impression: famous and hard; OPEN (unverified). The author solved the Corollary 2.8 sub-problem himself (added in proof). DUPLICATE of PL-002. Not a 72 h target.

### ZA-023  Operators $H^\infty\to(H^\infty)^*$ through Hilbert space (DUPLICATE of PL-001; SOLVED)
- Paper: as ZA-022 (a). Link: as ZA-022 (a)
- Location: p. 947, with footnote 1
- Quote: "However, it is not known if each bounded operator from $H^\infty$ to $(H^\infty)^*$ factors through a Hilbert space." (The text layer has "iach", "S°°"; restored.) The footnote says the fact was later proved; see PL-001 for its wording.
- Type: question
- Area: Banach spaces
- Source of text: ICM pdf (OCR)
- First impression: SOLVED by the author: "Bilinear forms on $H^\infty$ and bounded bianalytic functions", Trans. AMS 286 (1984) (from memory). DUPLICATE of PL-001. Not a target.

### ZA-024  Grothendieck property of $U^*$ (DUPLICATE of PL-004)
- Paper: as ZA-022 (a). Link: as ZA-022 (a)
- Location: p. 948, after Corollary 8
- Quote: "It is not known whether or not $U^*$ has the Grothendieck property. The results stated above indicate a restriction in extending the methods of disc algebra to the space U." (The text layer has "Ï7*", "tc", "Z7"; restored. PL-004 checked the first sentence on the page image.)
- Type: question
- Area: Banach spaces / harmonic analysis
- Source of text: ICM pdf (OCR)
- First impression: niche; precise. Status UNKNOWN; see PL-004 and PL-048. The CRAS 295 (1982) note and the Paris VI 1982/83 exposé on U were not accessible. DUPLICATE of PL-004.

### ZA-025  Three-space problem for L¹ (DUPLICATE of PL-005; SOLVED)
- Paper: as ZA-022 (a). Link: as ZA-022 (a)
- Location: p. 948
- Quote: "The three-space problem for the Banach space $L^1$ is one of the still open questions in classical Banach space theory: Assume that Z is a subspace of $L^1$. It is not known if $L^1$ embeds in either Z or $L^1/Z$." (The text layer has "stil]", "LX\Z"; restored.)
- Type: question
- Area: Banach spaces
- Source of text: ICM pdf (OCR)
- First impression: SOLVED negatively by M. Talagrand, "The three space problem for L1", J. Amer. Math. Soc. 3 (1990) 9–29. Martinez-Abejon–Odell–Popov (2005) confirm it: "M. Talagrand in [118] constructed a subspace X ⊂ L1 such that both X and L1/X contain no subspace isomorphic to L1." DUPLICATE of PL-005.

### ZA-026  Extending the disc-algebra theory to several variables (DUPLICATE of PL-003; a programme)
- Paper: (a) as ZA-022 (a); (b) as ZA-022 (b)
- Location: (a) p. 947; (b) Introduction, and "Further remarks" (4)
- Quote: (a) "Nothing is known about the local structure of algebras of bounded analytic functions in more variables." (b) "At this time, we don't know of extensions to other natural spaces, such as the polydisc-and ball-algebra's or spaces defined by singular integrals." and "(4) Besides the spaces $C_\Lambda$ considered at the end of section 2 and remark 1, we don't know of other extensions of our results. Natural candidates are the polydisc algebra's, the ball-algebra's and the spaces of continuously differentiable functions, on the Banach-space structure of which not much seems to be known."
- Type: implicit (programme)
- Area: Banach spaces / several complex variables
- Source of text: ICM pdf (OCR); journal text (OCR via the DOI)
- First impression: vague as stated. The author later addressed parts of it: Studia 77 (1984), see ZA-030; Astérisque 131, see ZA-037–ZA-040; Israel J. Math. 48 (1984). For the ball algebra the extension theorem fails: "Theorem 2: For $2<p<\infty$, there exists a bounded linear operator u of A(B) into $\ell^p$ with no linear extension to C(S)." (secondary: zbMATH review by V. Zizler of LNM 1166, Zbl 0617.46023). The precise surviving pieces are ZA-038 and ZA-039. DUPLICATE of PL-003; not a target.

### ZA-027  Is there $\Lambda\subset\mathbb Z$ with $C_\Lambda$ failing the Dunford–Pettis property?
- Paper: as ZA-022 (b). Link: as ZA-022 (b)
- Location: end of the paper, just before "Added in proof"
- Quote: "Finally, let us notice that apparently no example is known of a subset Λ of ℤ for which $C_\Lambda$ fails Dunford-Pettis property."
- Type: implicit (open existence question)
- Area: harmonic analysis / Banach spaces
- Source of text: journal text (OCR via the DOI). Castillo–González 1994 (http://dml.cz/dmlcz/702008) repeat it as an open question: "QUESTION 3 [B4, p. 29] Is it possible to find Λ ⊂ ℤ so that C_Λ(𝕋) fails the DPP?" ([B4] is this Acta paper.)
- First impression: niche; precise; a single construction would settle it. The DPP holds for the disc algebra (Λ = ℕ) and trivially for Sidon Λ (then $C_\Lambda\simeq\ell^1$). Status guess: open in 1994; later status unknown. Check D. Li, H. Queffélec, L. Rodríguez-Piazza and F. Lust-Piquard on translation-invariant subspaces of C(𝕋); Λ(2)-type and Rosenthal sets are natural candidates. 72 h: medium.

### ZA-028  Does the minimum-norm lifting from $L^1/H^1_0$ preserve Rademacher means?
- Paper: as ZA-022 (b). Link: as ZA-022 (b)
- Location: Remark (2) after Corollary 4.4, end of §4 (p. 40)
- Quote: "Unfortunately this procedure does not provide a pointwise lifting, which we need to prove certain results. We don't know if minimum-norm lifting preserves the Rademacher means."
- Type: question (implicit wording)
- Area: Banach spaces / Hardy spaces
- Source of text: journal text (OCR via the DOI)
- First impression: niche; moderately precise. A likely reading: is $\mathbb E\|\sum\varepsilon_i\sigma(x_i)\|_{L^1}\le C\,\mathbb E\|\sum\varepsilon_i x_i\|_{L^1/H^1_0}$ for the minimum-norm lifting σ? §4 of the paper proves a related transfer statement for Rademacher ℓ¹-sequences; the paper says "Previously, only a weaker subsequence version was known to be true." Status guess: unknown. 72 h: low–medium, after fixing a precise formulation.

### ZA-029  Do operators from the disc algebra into $B(\ell^2)$ extend to $C(\Pi)$?
- Paper: as ZA-022 (b). Link: as ZA-022 (b)
- Location: §2, Remarks (4)
- Quote: "(4) It should be mostly interesting to determine for what spaces X it is true that any operator from A into X can be extended to $C(\Pi)$. This property is obviously true for $X=\ell^\infty$ and, by our results, if X has a finite cotype (the extreme case in the other sense). The case $X=B(\ell^2,\ell^2)$ is unsettled and a positive solution will have applications in operator theory." (The text layer has "C(II)", "l |", "B (I 2,12)"; restored.)
- Type: "it would be interesting" + question
- Area: Banach spaces / operator theory
- Source of text: journal text (OCR via the DOI)
- First impression: precise; probably connected with the similarity problem (ZA-046). Status guess: unknown to me. Check Haagerup–Pisier, Canad. J. Math. 41 (1989) (factorization of analytic functions with values in noncommutative L¹-spaces; from memory) and Pisier's monograph on similarity problems. 72 h: low until the literature is checked.

### ZA-030  DPP of the biduals, and weak completeness of the duals, of ball/polydisc algebras and smooth-function spaces
- Paper: J. Bourgain, "The Dunford-Pettis property for the ball-algebras, the polydisc-algebras and the Sobolev spaces", Studia Math. 77, 1984, 245–253. Link: http://matwbn.icm.edu.pl/ksiazki/sm/sm77/sm77123.pdf (EuDML 218532)
- Location: p. 245, introduction; §5, remark 2
- Quote: "The proof of Th. 1, which is rather soft, is based on sequence arguments and at this point it is not clear how they can be localized in order to show DPP of the bidual spaces." and "2. Closely related to the results presented here is the problem whether or not the duals of these spaces are weakly complete."
- Type: implicit + problem
- Area: Banach spaces
- Source of text: journal pdf (matwbn)
- First impression: niche. The weak-completeness problem was probably answered by the author in "On weak completeness of the dual of spaces of analytic and smooth functions", Bull. Soc. Math. Belg. Sér. B 35 (1983) (not read; no review). For comparison, $H^\infty$ and all its duals have the DPP (Acta 152). Status of the bidual DPP for the ball and polydisc algebras: unknown. 72 h: low.

### ZA-031  Converse direction: does the ℓ¹-behaviour of $\mathrm{sign}\,\Im\gamma_n$ imply that Λ is Sidon?
- Paper: J. Bourgain, "$\ell^1$ sequences generated by Sidon sets", J. London Math. Soc. (2) 29, 1984, 283–288. Link: https://doi.org/10.1112/jlms/s2-29.2.283
- Location: per review
- Quote: "The main result of this paper shows that if $G$ is torsionfree and if $\Lambda$ is a Sidon set, then the sequence $\{\text{sign }\Im \gamma_n(t) \mid n\in\mathbb{N}\}$ (formed by the signs of the imaginary parts of the characters $\gamma_n)$ is equivalent to the basis of $\ell^1$." [...] "No result seems to be known in the converse direction (2) $\Rightarrow$ (1)." (secondary: zbMATH review by G. Pisier; (1) is the Sidon inequality and (2) is $\sum|a_n|\le C'\sup_t|\sum a_n\,\mathrm{sign}(\Im\gamma_n(t))|$)
- Type: implicit (reviewer's remark; whether the paper itself asks it is unknown)
- Area: harmonic analysis
- Source of text: secondary: zbMATH review by G. Pisier
- First impression: niche; precise. Status: unknown. 72 h: low–medium. A counterexample would be a non-Sidon set whose sign sequence is still equivalent to the ℓ¹ basis.

### ZA-032  Pigno–Saeki problem: does $A(\Lambda)=B_0(\Lambda)$ force Λ to be a Sidon set?
- Paper: (a) J. Bourgain, "Some properties of sets satisfying $A(E)=B_0(E)$", Bull. Soc. Math. Belg. Sér. B 36, 1984, 171–191 (not read). (b) J. Bourgain, "Subspaces of $\ell^\infty_N$, arithmetical diameter and Sidon sets", Probability in Banach Spaces V (Medford 1984), Lecture Notes in Math. 1153, 1985, 96–127; preprint IHES/M/85/11. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_11/M_85_11_web.pdf (published version: https://doi.org/10.1007/bfb0074947)
- Location: (b) §6 "On sets satisfying the condition A(Λ) = B₀(Λ)", preprint p. 28 (PDF p. 29)
- Quote: (b) "We consider subsets Λ of Γ = Ĝ with the property that for each μ ∈ M(G) with Fourier transform μ̂ ∈ c₀(Γ) ( = tending to o at infinity), there exists f ∈ L¹(G) such that μ̂|_Λ = f̂|_Λ (i.e. A(Λ) = B₀(Λ) ). Let us denote this property by (S) . L. Pigno and S. Sacki [sic] considered the problem whether or not such sets, which they call Ricsz [sic] sets of type o , must be Sidon sets (see [13], p. 165, [11], p. 409 and [19]) . A positive solution to this question would solve the tilde problem affirmatively ( A(Λ) = Ã(Λ) => Λ is a Sidon set ; see [11] for definitions)." Secondary for (a): "In the abstract the author announces a partial solution of the following problem, standing open over 10 years: [...] Must then E be a Sidon set?" (zbMATH review by Stanisław Hartman). Secondary for (b): "Finally, in section 6 the author studies the following open problem considered by Pigno and Saeki: [...] Is Λ a Sidon set? The author proves this in some particular cases and gives some estimates of the so- called ''arithmetical diameter'' of the sets Λ satisfying this property." (zbMATH review by G. Pisier)
- Type: problem (posed by Pigno and Saeki)
- Area: harmonic analysis (thin sets)
- Source of text: IHES preprint (image-checked); secondary reviews as named
- First impression: famous within thin-set theory; hard. Partial results, per Hartman's review of (a): (S) and D dissociated imply that $E\cap D^k$ is Sidon; in groups of bounded order, $d(F)\ge\exp\exp c(\log|F|)^{1/2}$. Status guess: OPEN (unverified). 72 h: no.

### ZA-033  Sidon sets in the dual of $\prod\mathbb Z(4)$: finite unions of dissociated sets?
- Paper: (a) as ZA-032 (b), the LNM 1153 survey (IHES/M/85/11). (b) as ZA-018, Bull. SMF 111 (1983). Links: as ZA-032 (b) and ZA-018
- Location: (a) preprint p. 10 (PDF p. 11), after Lemma 1; (b) §2, p. 424, before Proposition 2.4
- Quote: (a) "The main question arising from Theorem 4 is whether or not any Sidon set is a finite union of dissociated stes [sic]. For some cases, the problem was settled (in the affirmative). A significant result in this direction was obtained by Malliavin - Malliavin [28] as a corollary to the ingeneous [sic] combinatorial lemma of Rado and Horn [15] PROPOSITION 2: Let p be a prime number and consider the product group $G=\Pi\mathbb Z(p)$ where $\mathbb Z(p)=\mathbb Z/p\mathbb Z$. Any Sidon subset of $\Gamma=\hat G$ is a finite union of sets which are independent in Γ as vector space over the field $\mathbb Z(p)$, hence of dissociated sets. Already for the group $\Pi\mathbb Z(4)$, previous question is unsettled at the time of this writing." (b) "Il est bien connu que si G est un groupe Abélien dont les éléments sont d'ordre borné, G s'obtient comme produit direct fini de ces p-groupes G(p), chaque G(p) étant produit direct fini de groupes de la forme $\Pi\mathbb Z(p^r)$. Dans ce cas aussi, la structure des ensembles de Sidon de $\hat G$ n'est pas comprise." Translation (worker's) of (b): "It is well known that if G is an abelian group whose elements have bounded order, G is a finite direct product of its p-groups G(p), each G(p) being a finite direct product of groups of the form Πℤ(p^r). In this case too, the structure of the Sidon sets of Ĝ is not understood." (In (b) the symbols $\Pi\mathbb Z(p^r)$ and $\hat G$ are restored; the text layer is garbled there.)
- Type: question
- Area: harmonic analysis (Sidon sets)
- Source of text: (a) IHES preprint (page image checked; published wording not compared); (b) journal pdf (numdam)
- First impression: niche but concrete; this is the first open case of ZA-018. Bull. SMF (Prop. 2.3–2.4) reduces groups of bounded order to the groups $\prod\mathbb Z(p^r)$ and settles squarefree orders with the Rado–Horn lemma, so $\prod\mathbb Z(4)$ is the smallest unsettled case. Status guess: unknown. The general problem is believed open, but I do not know whether the case $\mathbb Z(p^r)$, r ≥ 2, has been settled since; check K. Hare's work and the Graham–Hare monograph on Sidon sets. 72 h: plausible as a combinatorial attack: a Rado–Horn-type partition lemma for $\mathbb Z/4$-modules, combined with Pisier's proportional quasi-independent subsets.

### ZA-034  Subspaces of $\ell^\infty_N$ of dimension much larger than log N: do they contain $\ell^\infty_k$'s uniformly?
- Paper: as ZA-032 (b) (IHES/M/85/11). Link: as ZA-032 (b)
- Location: preprint p. 20 (PDF p. 21), Remarks after the proof of Proposition 8, remark 2
- Quote: "2. It is a conjecture that if E is a subspace of $\ell^\infty_N$ and $\frac{\dim E}{\log N}\to\infty$, then E has to contain uniformly $\ell^\infty_k$-spaces of increasing dimension k . In this context, proposition 8 gives information as long as $\dim E>(\log N)^4$ . For "small" dimensions, the technique explained below provides better estimations and will eventually permit to prove Theorem 2." (formulas image-checked)
- Type: conjecture
- Area: local Banach space theory
- Source of text: IHES preprint (image-checked; published wording not compared)
- First impression: precise asymptotic statement, well known in local theory. Remark 1 on the same page: Figiel–Johnson treated dim E ~ N and showed that √N-dimensional $\ell^\infty$-isomorphs in proportional subspaces are the best possible. Removing the K-convexity factor in ZA-035 for all q would, via Maurey–Pisier-type arguments, plausibly imply this conjecture (worker's reading, unverified). Status guess: unknown. It may have been addressed by work on $\ell_\infty^k$-subspaces (Alon–Milman 1983; Talagrand, "Embedding of $\ell_\infty^k$ and a theorem of Alon and Milman", 1995, from memory); check before attacking. 72 h: medium-low.

### ZA-035  Is the K-convexity constant needed in the lower bound for $\ell^\infty_N$-embeddings of cotype-q spaces?
- Paper: J. Bourgain, V. D. Milman, "Dichotomie du cotype pour les espaces invariants", C. R. Acad. Sci. Paris Sér. I 300, 1985, 263–266; preprint IHES/M/84/59. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_84_59/M_84_59_web.pdf
- Location: Proposition 3 (preprint p. 5) and Remarques, remark 2 (preprint p. 7)
- Quote: "PROPOSITION 3 : Soit E un espace fini-dimensional [sic], dim E = n , C-isomorphe à un sous-espace de $\ell^\infty_N$ . Soit 2 ≤ q < ∞ . On a la minoration $\log N\ge\beta K^{-q}n$ (5) où K = K(E) et β = β(C,q,C_q(E)) > 0 une fonction ne dépendant que de ces trois paramètres." and "2 Actuellement, on ne sait pas si la présence de la constante de K-convexité K(E) dans l'inégalité (5) est nécessaire." Translation (worker's): "Proposition 3: let E be a finite-dimensional space, dim E = n, C-isomorphic to a subspace of ℓ^∞_N, and let 2 ≤ q < ∞. Then log N ≥ βK^{-q}n (5), where K = K(E) and β = β(C, q, C_q(E)) > 0 depends only on these three parameters." / "2. At present it is not known whether the presence of the K-convexity constant K(E) in inequality (5) is necessary."
- Type: question
- Area: local Banach space theory (cotype, K-convexity, embeddings into $\ell_\infty^N$)
- Source of text: IHES preprint (formulas image-checked; published note not compared)
- First impression: precise and quantitative.
  - Since $K(E)\le C\log n$, the possible loss is a factor $(\log n)^q$.
  - Worker's remark (unverified): for q = 2 the factor can be dropped. Remark 1 of the same note recalls that every n-dimensional space has a subspace of dimension ≥ θn at distance $\le C(\theta)C_2(E)[\log C_2(E)+1]$ from Euclidean. By Figiel–Lindenstrauss–Milman, a C-Euclidean m-dimensional subspace of $\ell_\infty^N$ forces $m\le C'\log N$. So the real question is q > 2.
  - Status guess: unknown. It may have been answered in the late 1980s; check Tomczak-Jaegermann's monograph on Banach–Mazur distances (1989) and Talagrand's 1995 note.
  - 72 h: medium. A counterexample needs a cotype-q space with large K(E) that embeds into $\ell_\infty^N$ with $N=e^{o(n)}$; a proof needs an entropy argument that avoids K-convexity.

### ZA-036  Is $f^2$ in the ideal generated by $f_1,\dots,f_N$ when $|f|\le C\max|f_j|$? (Wolff; SOLVED)
- Paper: J. Bourgain, "On finitely generated closed ideals in $H^\infty(D)$", Ann. Inst. Fourier 35:4, 1985, 163–174. Link: http://www.numdam.org/item?id=AIF_1985__35_4_163_0
- Location: pp. 163–164, introduction
- Quote: "For instance, if $\{f_j\}_{1\le j\le N}$ and f in $H^\infty$ satisfy (1) $|f(z)|\le C\max_{1\le j\le N}|f_j(z)|$ for all z ∈ D and a constant C, then f³ belongs to $I(f_1,\dots,f_N)$. An example of Rao, which we improve here, shows that (1) does not necessarily implies [sic] $f\in I(f_1,\dots,f_N)$ while for f² the question seems unsolved at the time of this writing (see again [4] for details)." (symbols restored from the text layer)
- Type: question (T. Wolff's problem)
- Area: complex analysis (corona problem, ideals of $H^\infty$)
- Source of text: journal pdf (numdam)
- First impression: famous. SOLVED negatively by S. Treil, "Estimates in the corona theorem and ideals of $H^\infty$: a problem of T. Wolff", J. Anal. Math. 87 (2002) (from memory). Not a target.

### ZA-037  For which weights $\Delta_1$ does the projection of Theorem 1 (bidisc paper) exist?
- Paper: J. Bourgain, "Some results on the bidisc algebra", Colloque en l'honneur de L. Schwartz (1983), Vol. 1, Astérisque 131, 1985, 279–298. Link: http://www.numdam.org/item?id=AST_1985__131__279_0
- Location: p. 279, introduction; p. 281, after Theorem 1
- Quote: "In this context, several questions remain unsettled which seem natural." and "It may be an interesting question to decide for what functions $\Delta_1$ (if there is any restriction) a projection P verifying these conditions can be found. The proof of Th. 1 does not clarify this point."
- Context (not a quote): Theorem 1 gives, for a weight Δ, a larger weight $\Delta_1\ge\Delta$ with $\int\Delta_1\,dm<\text{const}$, and a projection $P:L^2(\Delta_1)\to H^2(\Delta_1)$ that is bounded on $L^p(\Delta_1)$ for 1 < p < ∞ and from $L^1(\Delta_1)$ to $L^{1,\infty}(\Delta_1)$.
- Type: "it would be interesting"
- Area: harmonic analysis (weighted analytic projections)
- Source of text: journal pdf (numdam; image-checked)
- First impression: niche; moderately precise. Status: unknown. 72 h: low.

### ZA-038  ℓ¹-multipliers of $A(D^3)$, and the 3-fold Riesz projection
- Paper: as ZA-037. Link: as ZA-037
- Location: p. 283, after Corollaries 4–5
- Quote: "Curiously, the characterization of ℓ¹-multipliers given in Cor. 4 seems unknown for the algebra A(D³). The validity of Prop. 3 for the 3-fold Riesz-projection is not settled."
- Context (not a quote): Cor. 4 says λ is an ℓ¹-multiplier of $A(D^2)$ iff λ is square summable. Cor. 5 says that for square-summable positive $(a_{mn})$ there is $f\in A(D^2)$ with $a_{mn}\le|\hat f(m,n)|$, an analytic two-variable de Leeuw–Kahane–Katznelson theorem.
- Type: implicit (two open statements)
- Area: harmonic analysis / function algebras
- Source of text: journal pdf (numdam; image-checked)
- First impression: niche but concrete. Sufficiency of ℓ² is trivial by Cauchy–Schwarz, so the content is the three-variable analytic de Leeuw–Kahane–Katznelson statement. Status guess: unknown. The open cotype problem for $A(D^2)^*$ (ZA-039) suggests that more variables are genuinely harder. 72 h: medium-low. Either extend the bidisc construction to $D^3$, or find an obstruction.

### ZA-039  Cotype, or even finite cotype, of $A(D^2)^*$
- Paper: as ZA-037. Link: as ZA-037
- Location: p. 285
- Quote: "The previous observation implies formally that the spaces A(D)* and hence L¹/H¹₀ have the cotype-2 property. This problem is open for A(D²)*. In fact, it seems even unknown whether or not A(D²)* has a finite cotype, which means equivalently that the space c₀ is not finitely representable in A(D²)*."
- Type: problem
- Area: Banach spaces / function algebras
- Source of text: journal pdf (numdam; image-checked)
- First impression: well known in the area, and hard. Israel J. Math. 48 (1984) shows that $A(D^2)^*$ is not finitely representable in $A(D)^*$ (Tonev's review, Zbl 0572.46047), so the one-variable method cannot be transferred directly. Status guess: OPEN (unverified). 72 h: no.

### ZA-040  "Dimension conjecture" for polydisc algebras (SOLVED)
- Paper: as ZA-037. Link: as ZA-037
- Location: p. 290
- Quote: "The problem whether or not the spaces $A(D^d)$ are mutually non-isomorphic (sometimes called "dimension conjecture") is unsolved in general."
- Type: problem
- Area: Banach spaces
- Source of text: journal pdf (numdam)
- First impression: SOLVED by the author in "The dimension conjecture for polydisc algebras", Israel J. Math. 48 (1984): "As an immediate corollary he gets that there is no linear isomorphism between $A(D^ m)$ and $A(D^ n)$ whenever $m\neq n$." (secondary: zbMATH review by Thomas V. Tonev). The Astérisque text dates from the 1983 colloquium. Not a target.

### ZA-041  Bourgain–Casazza–Lindenstrauss–Tzafriri Memoir, §11 "Open problems" (partly solved)
- Paper: J. Bourgain, P. G. Casazza, J. Lindenstrauss, L. Tzafriri, "Banach spaces with a unique unconditional basis, up to permutation", Mem. Amer. Math. Soc. 54, no. 322, 1985. Link: https://doi.org/10.1090/memo/0322
- Location: §11 "Open problems" (not read)
- Quote: "11. Open problems." (secondary: zbMATH review by T. Precupanu, which lists the section titles). On solutions, Casazza–Kalton (arXiv:math/9610210): "We also show that Tsirelson space T has a unique unconditional basis (a question raised in [3] p. 62)." and "...we are able to resolve Problem 11.2 (p.104) of [3] by showing that there is a space with unique unconditional basis with a complemented subspace (spanned by a subsequence of the basis) failing to have unique unconditional basis." Here [3] is the Memoir.
- Type: problem (several)
- Area: Banach spaces
- Source of text: secondary: zbMATH review by T. Precupanu; Casazza–Kalton arXiv text
- First impression: partly SOLVED. Casazza–Kalton settled Problem 11.2 and the Tsirelson question. Further solutions are recorded in MEM-024: the $c_0(X)$ conjecture was refuted by Casazza–Kalton (1998), and a Memoir problem was solved negatively by Albiac–Ansorena in 2026. The other §11 problems were not read. Overlaps MEM-024. Not a target until §11 has been read.

### ZA-042  Euclidean distortion of n-point metrics: log n versus log n / log log n (SOLVED)
- Paper: J. Bourgain, "On Lipschitz embedding of finite metric spaces in Hilbert space", Israel J. Math. 52, 1985, 46–52. Link: https://doi.org/10.1007/BF02776078
- Location: abstract
- Quote: "It is shown that any n point metric space is up to log n lipeomorphic to a subset of Hilbert space. We also exhibit an example of an n point metric space which cannot be embedded in Hilbert space with distortion less than (log n)/(log log n), showing that the positive result is essentially best possible." (publisher abstract)
- Type: implicit (the log log n gap)
- Area: metric geometry
- Source of text: secondary: publisher abstract (full text not accessible)
- First impression: famous. SOLVED by Linial–London–Rabinovich, Combinatorica 15 (1995): constant-degree expanders need distortion Ω(log n), so log n is sharp. Not a target.

### ZA-043  Chowla's cosine problem (overlaps AX3-022)
- Paper: (a) J. Bourgain, "Sur le minimum d'une somme de cosinus", Acta Arith. 45, 1986 [printed 1985], 381–389. Link: http://matwbn.icm.edu.pl/ksiazki/aa/aa45/aa45410.pdf. (b) J. Bourgain, "On the minimum of certain cosine sums", Publ. Math. Orsay 84-01, exposé 2, 1984 (not read).
- Location: (a) p. 381, §0 "Notations"
- Quote: (a) "0. Notations. f est un polynôme trigonométrique fixé t.q. $\hat f$ est à valeurs 0,1, $\hat f(0)=0$ et $\hat f(k)=\hat f(-k)$ (donc ½f est une somme de cosinus). Soit $f^+=f\vee0$, $f^-=(-f)\vee0$. Le problème consiste à démontrer une minoration $\|f^-\|_\infty\ge2^{(\log N)^\varepsilon}$ où N = |Spec f| et ε > 0 une constante numérique." Translation (worker's): "0. Notation. f is a fixed trigonometric polynomial such that f̂ takes the values 0, 1, f̂(0) = 0 and f̂(k) = f̂(−k) (so ½f is a sum of cosines). Let f⁺ = f ∨ 0 and f⁻ = (−f) ∨ 0. The problem is to prove a lower bound ‖f⁻‖_∞ ≥ 2^{(log N)^ε}, where N = |Spec f| and ε > 0 is a numerical constant." (b) "This paper concerns the problem of obtaining an upper estimate on quantities of the form $M(k_ 1,...,k_ n):=\min_{0\leq \theta \leq 2\pi}\sum^{n}_{j=1}\cos (k_ j\theta)$ where $1\leq k_ 1<...<k_ n$ are positive integers." (secondary: zbMATH review by H. N. Mhaskar)
- Type: implicit. The paper proves the stated bound; the underlying problem is Chowla's.
- Area: harmonic analysis / additive combinatorics
- Source of text: journal pdf (matwbn; image-checked); secondary review for (b)
- First impression: famous. Ruzsa later improved the bound to $\exp(c\sqrt{\log N})$. Polynomial lower bounds appeared in 2025 (Bedert, $n^{1/5-o(1)}$; Jin–Milojević–Tomon–Zhang, $n^{1/10-o(1)}$); √N is still OPEN (citations in AX3-022). Duplicates AX3-022 in substance. 72 h: low; the area is very competitive.

### ZA-044  Translation-invariant forms: is $J>q$ necessary when $q>3$?
- Paper: J. Bourgain, "Translation invariant forms on $L^p(G)$ $(1<p<\infty)$", Ann. Inst. Fourier 36:1, 1986, 97–104. Link: http://www.numdam.org/item?id=AIF_1986__36_1_97_0
- Location: pp. 97–98, introduction; pp. 102–103, after Corollary 4
- Quote: "Moreover, one may fix J = max([p], [p']) +1, [ ] standing for the integer part and p' = p/(p−1). This result solves a problem raised by A. Connes [1]. For 1 < p < 3, the value for J can not be lowered. It seems more difficult to decide the sharpness of our theorem in case 3 <p." and "It is reasonable to ask whether the condition J > max([q], [q']) stated in Corollary 4 is best possible. We show that this is the case for 1 < q ⩽ 2. As will be clear from what follows, an application of this argument to for instance a Rudin-Shapiro type polynomial shows that always J has to be at least 3. However, for q > 3, our method does not seem to determine whether the condition J > q is necessary."
- Type: question
- Area: harmonic analysis (translation-invariant linear forms; Connes's problem)
- Source of text: journal pdf (numdam; image-checked)
- First impression: niche, precise, with a finite flavour: J is an integer threshold, and lower bounds come from explicit polynomials. Worker's summary of the main theorem, to be checked: zero-mean functions in $L^p(G)$ are sums of J differences $g_j-\tau_{x_j}g_j$, so translation-invariant linear forms on $L^p(G)$ are multiples of the Haar integral. Status guess: unknown; check R. Nillsen's monograph on difference spaces and invariant linear forms (LNM 1586 (1994), from memory). 72 h: medium. Test random and Rudin–Shapiro-type constructions for q > 3, or prove that J = [q] + 1 is sharp.

### ZA-045  "Random" subspaces versus "random" quotients (self-described as an imprecise question)
- Paper: J. Bourgain, V. D. Milman, "Distances between normed spaces, their subspaces and quotient spaces", Integral Equations Operator Theory 9, 1986, 31–46; preprint IHES/M/84/57. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_84_57/M_84_57_web.pdf
- Location: end of the paper, after the "Observation", preprint p. 15 (PDF p. 16)
- Quote: "PROBLEM. Previous observation suggests the following somewhat unprecise question : whether the classes of "random" subspaces and "random" quotient spaces for a pair of normed spaces coincide (isomorphically up to a factor), those spaces are in fact Hilbertian."
- Type: problem (imprecise as stated)
- Area: local Banach space theory (random subspaces and quotients, Gluskin spaces)
- Source of text: IHES preprint (image-checked; published wording not compared)
- First impression: niche and imprecise; it needs a formalization before it can be attacked. Later work on random quotients of subspaces (Gluskin, Szarek, Mankiewicz–Tomczak-Jaegermann) may cover formal versions. Status: unknown. Not a 72 h target.

### ZA-046  Halmos' similarity problem (SOLVED)
- Paper: J. Bourgain, "On the similarity problem for polynomially bounded operators on Hilbert space", Israel J. Math. 54, 1986, 227–241; preprint IHES/M/85/09. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_09/M_85_09_web.pdf (published version: https://doi.org/10.1007/BF02764943)
- Location: summary, and the introduction (preprint)
- Quote: "Partial solutions are obtained to Halmos' problem [5] whether or not any polynomially bounded operators on a Hilbert space H is similar to a contraction." and "A problem of P. Halmos [5] is the question whether the converse property holds, i.e. if (2) is valid ( T is then said to be polynomially bounded), T is similar to a contraction."
- Type: problem (Halmos')
- Area: operator theory
- Source of text: IHES preprint (text layer)
- First impression: famous. SOLVED negatively by G. Pisier, J. Amer. Math. Soc. 10 (1997). The paper's quantitative result: "The main result shows that, in a space of dimension n, a polynomially bounded operator is similar to a contraction and $\| S\| \| S^{-1}\| \leq M^ 4 \log n$." (secondary: zbMATH review by Jeffrey L. R. Webb). Not a target.

### ZA-047  Dimension-free maximal inequality for general symmetric convex bodies when p ≤ 3/2 (DUPLICATE of PL-006)
- Paper:
  - (a) J. Bourgain, "On the $L^p$-bounds for maximal functions associated to convex bodies in $\mathbb R^n$", Israel J. Math. 54, 1986, 257–265; preprint IHES/M/85/50. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_50/M_85_50_web.pdf (published version: https://doi.org/10.1007/BF02764955)
  - (b) J. Bourgain, "Estimations de certaines fonctions maximales", preprint IHES/M/85/38, July 1985 (probably the note in C. R. Acad. Sci. Paris 301 (1985), from memory; not among the 145 records). Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_38/M_85_38_web.pdf
  - (c) ICM 1986, p. 872 (quoted in PL-006).
- Location: (a) Remark 1 (PDF p. 3) and Remark 4 (PDF p. 9); (b) preprint pp. 4–5
- Quote: (a) "The method applied above in itself does not allow one to remove the restriction p > 3/2 appearing in the statement of Th.2. Indeed, only properties on the kernel K [...] were exploited. If K now stands for the normalized surface measure of the 2-sphere S(2) in ℝ³ previous conditions are fulfilled while the maximal operator [...] is unbounded on the space L^{3/2}(ℝ³) (see [5])." Also: "In several cases, the restriction p > [...] in Lemma 1 can be relaxed, improving on the condition p >3/2 in Th.2." (b) "En ce moment, l'extension de (6), donc pour B un corps symétrique général, ne semble pas connue pour p < 2 ." and "THEOREME 5 (voir [3]). Pour p > 3/2 , il existe une constante $C_p$ indépendant de k telle que si $B=[-\frac12,\frac12]^k$ , on a $\|M_Bf\|_p\le C_p\|f\|_p$ . Il est vraisemblable que la restriction p > 3/2 est seulement de nature technique. Par contre, il semble plus difficile d'adapter l'argument à des convexes généraux, car la géométrie du cube est fortement utilisée." Translation (worker's) of (b): "At the moment, the extension of (6), i.e. to a general symmetric body B, does not seem to be known for p < 2." / "Theorem 5 (see [3]). For p > 3/2 there is a constant C_p independent of k such that if B = [−½, ½]^k, then ‖M_B f‖_p ≤ C_p‖f‖_p. It is likely that the restriction p > 3/2 is only of a technical nature. On the other hand, it seems more difficult to adapt the argument to general convex bodies, since the geometry of the cube is used heavily."
- Type: implicit / "vraisemblable"
- Area: harmonic analysis / convex geometry
- Source of text: IHES preprints (image-checked; published wording not compared); ICM text via PL-006
- First impression: famous and hard. The cube case is SOLVED for all p > 1 (Bourgain, Israel J. Math. 203 (2014)). General symmetric convex bodies with 1 < p ≤ 3/2 remain OPEN (see PL-006). DUPLICATE of PL-006, adding two earlier primary locations. 72 h: low.

### ZA-048  Slicing problem (DUPLICATE of PL-007 / MEM-017; SOLVED)
- Paper:
  - (a) J. Bourgain, "On high dimensional maximal functions associated to convex bodies", Amer. J. Math. 108, 1986, 1467–1476; preprint IHES/M/84/58. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_84_58/M_84_58_web.pdf (published version: https://doi.org/10.2307/2374532)
  - (b) J. Bourgain, "Some recent discoveries related to high dimensional convex symmetric bodies", preprint IHES/M/86/17, April 1986 (survey; not among the 145 records). Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_86_17/M_86_17_web.pdf
  - (c) ICM 1986, pp. 873–874 (quoted in PL-007).
- Location: (a) remark after the proof of Lemma 2, preprint p. 5; (b) §9, p. 19
- Quote: (a) "Hence, the (n-1)-volume of sections of B₁ through the origin of dimension n-1 is bounded by a numerical constant. At the time of this writing, I don't know about reverse inequality in general." (b) "We end this section by a remark and a problem on the value of L . [...] Combining (9.12), (9.13) we get the upper estimate L ≤ C√n . In many special situations, we can show L ~ 1 but do not know if this is a general fact." (image-checked)
- Type: question
- Area: convex geometry
- Source of text: IHES preprints (image-checked; published wording not compared)
- First impression: famous. SOLVED affirmatively by Klartag–Lehec (arXiv:2412.15044), after Guan (arXiv:2412.09075). (a) appears to be the earliest written statement (1984 preprint). DUPLICATE of PL-007 / MEM-017. Not a target.

### ZA-049  Improving the n log n covering estimate behind the weak (1,1) bound (DUPLICATE of PL-008)
- Paper: as ZA-048 (b), the survey IHES/M/86/17; also ICM 1986, p. 874 (quoted in PL-008). Link: as ZA-048 (b)
- Location: §8, after Proposition 8.3, p. 16
- Quote: "(2) $\sum_{j=1}^N\frac{m(I_j)}{m(B_j^*)}\chi_{B_j^*}\le C\,n\log n$ (C = constant) and $I_j=B_j\setminus(B_1\cup\cdots\cup B_{j-1})$ . One could hope to improve the second inequality." (image-checked; $B_j^*$ is the ball with the same centre and n-fold radius)
- Type: "it would be interesting" (a hope)
- Area: harmonic analysis / covering lemmas
- Source of text: IHES preprint (image-checked)
- First impression: as in PL-008: niche but concrete. Stein–Strömberg's O(n log n) is still the best upper bound for general bodies; Aldaz showed that cube constants are unbounded. DUPLICATE of PL-008, at an earlier location. 72 h: medium-low (a sharpness example for the selection scheme).

### ZA-050  Large dilates of a triangle in planar sets of positive density (DUPLICATE of PL-009 / MEM-021)
- Paper: (a) J. Bourgain, "A Szemerédi type theorem for sets of positive density in $\mathbb R^k$", Israel J. Math. 54, 1986, 307–316; preprint IHES/M/85/46. Link: https://repo-archives.ihes.fr/FONDS_IHES/I_Prepublications/BOURGAIN/1984-1989/M_85_46/M_85_46_web.pdf. (b) ICM 1986, p. 875.
- Location: (a) Remark (a), preprint p. 2 (PDF p. 3); (b) after Theorem 7
- Quote: (a) "Although the method presented here requires an increasing dimension, the exact role of the dimension k does not seem well understood yet." (b) "Some problems arising in this context are open. For instance, does the statement in Theorem 7 hold when k = 2 and V is a nondegenerate triangle?"
- Type: question
- Area: geometric Ramsey theory / harmonic analysis
- Source of text: IHES preprint (text layer); ICM pdf
- First impression: famous. For triangles in $\mathbb R^2$ it is CLAIMED SOLVED (P. Durcik, Nov. 2026, unrefereed, with a Lean formalization; see PL-009 and MEM-021). For n-simplices in $\mathbb R^n$ with n ≥ 3 it is open (MEM-021). DUPLICATE. Not a target here.

### ZA-051  Dichotomy conjecture for restriction algebras (DUPLICATE of PL-010)
- Paper: (a) as ZA-035 (CRAS 300, IHES/M/84/59). (b) J. Bourgain, "A density condition for analyticity of the restriction algebra", Geometrical Aspects of Functional Analysis (Israel Seminar 1985/86), Lecture Notes in Math. 1267, 1987, 151–156 (review only). (c) ICM 1986, pp. 875–876 (quoted in PL-010).
- Location: (a) preprint p. 4
- Quote: (a) "Cette dichotomie est voisine du problème de dichotomie concernant l'analyticité des algèbres de restriction A(Λ) et B(Λ) exposé dans [3] (cette question semble actuellement non-résolue)." Translation (worker's): "This dichotomy is close to the dichotomy problem for the analyticity of the restriction algebras A(Λ) and B(Λ) discussed in [3] (this question seems at present unresolved)." (b) "The dichotomy conjecture of Katznelson (1959) is that either Λ is a Sidon set or A(Λ) is analytic. I believe that the truth or falsity of this conjecture is not known for any infinite group." (secondary: zbMATH review by F. Forelli)
- Type: conjecture
- Area: harmonic analysis
- Source of text: IHES preprint; secondary review as named
- First impression: famous and hard; OPEN (unverified). Partial results: tensor algebras (Trans. AMS 293 (1986)); a density dichotomy for groups of bounded order (LNM 1267, per Forelli's review). DUPLICATE of PL-010. Not a target.

### ZA-052  Erdős similarity problem (DUPLICATE of MEM-020)
- Paper: J. Bourgain, "Construction of sets of positive measure not containing an affine image of a given infinite structure", Israel J. Math. 60, 1987, 333–344. Link: https://doi.org/10.1007/BF02780397
- Location: per review
- Quote: "Erdős asked the question whether there exists an infinite set in $\mathbb{R}$ with property (E). In this paper the author shows that if S is an infinite subset of $\mathbb{R}$, then the set $S\times S\times S$ in $\mathbb{R}^ 3$ fails to have property (E). By similar arguments, the author says that he can prove that $S_ 1+S_ 2+S_ 3$ fails (E) for arbitrary infinite subsets $S_ 1$, $S_ 2$, $S_ 3$ of $\mathbb{R}$." (secondary: zbMATH review by Viktor Losert)
- Type: question (Erdős's)
- Area: real analysis / geometric measure theory
- Source of text: secondary: zbMATH review by Viktor Losert
- First impression: famous; partial progress, with fast-moving special cases (see MEM-020). DUPLICATE of MEM-020.

### ZA-053  Optimal dimension drop τ(d) for harmonic measure in $\mathbb R^d$, d ≥ 3
- Paper: J. Bourgain, "On the Hausdorff dimension of harmonic measure in higher dimension", Invent. Math. 87, 1987, 477–483. Link: https://eudml.org/doc/143431
- Location: p. 478, the Theorem and the remark after it
- Quote: "Theorem. If $\Lambda=\mathbb R^d\setminus E$ is a domain in $\mathbb R^d$, then $S(\omega_E)$ has dimension at most d − τ(d), where τ(d) > 0 is some positive number only dependent on d. There seems to be some evidence that for d > 2, one cannot take τ(d) = 1 as in the 2-dimensional case [W]." (image-checked; the text layer garbles Λ and τ. [W] is a private communication from T. Wolff.)
- Type: implicit (the optimal τ(d))
- Area: potential theory / geometric measure theory
- Source of text: journal scan (EuDML, Göttingen digitization; image-checked)
- First impression: famous and hard. τ(d) = 1 is impossible for d = 3 (T. Wolff, 1995, counterexamples with harmonic gradients) and for d ≥ 4 (Lewis–Verchota–Vogel, 2005, from memory). The optimal value of τ(d), "Bourgain's constant", is open; recent explicit bounds are arXiv:2205.15101, arXiv:2610.28037 and arXiv:2611.16945 (listed in `attributions_from_abstracts.md`, Appendix A). Status: OPEN (quantitative). 72 h: low.

### ZA-054  Mahler's conjecture (cited) and the optimal constant in the reverse Santaló inequality
- Paper: (a) J. Bourgain, V. D. Milman, "New volume ratio properties for convex symmetric bodies in $\mathbb R^n$", Invent. Math. 88, 1987, 319–340. Link: https://eudml.org/doc/143456. (b) the survey IHES/M/86/17 (as ZA-048 (b)). (c) the Bourgain–Milman preprint "On Mahler's conjecture on the volume of a convex symmetric body and its polar", IHES/M/85/17 (March 1985), superseded by (a).
- Location: (a) §1, pp. 319–320; (b) §2, p. 6
- Quote: (a) "Mahler also conjectured that $\mathrm{Vol}\,K\cdot\mathrm{Vol}\,K^\circ\ge4^n(n!)^{-1}$ (1.3) which means that the minimum is attained for $K=\{x\in\mathbb R^n;\sum|x_i|\le1\}$ (then K is the unit ball of the normed space $\ell^1_n$ and $K^\circ=\{x\in\mathbb R^n;\max|x_i|\le1\}$ is the symmetric unit cube). He proved this fact for n = 2." and "The proof of Theorem 1 permits to make the following remark on Mahler's conjecture about the optimal value of the constant c in (1.4)." (b) "Although the validity of (2.3) in general remains unsettled, we have shown in [B-M] the following converse to Sentalo's inequality" [sic: Santalo; image-checked]
- Type: conjecture (Mahler's, cited)
- Area: convex geometry
- Source of text: journal scan (EuDML; formulas image-checked); IHES preprint
- First impression: famous and hard. n = 3 is SOLVED (Iriyeh–Shibata, Duke Math. J. 169 (2020)); n ≥ 4 is OPEN. The non-symmetric (simplex) version would follow from the strong slicing claim recorded in MEM-017 (unverified). Not a 72 h target.

---

## Not accessible, and leads not catalogued

No legitimate open copy was found for the following; at most an abstract or a review exists.
- Israel J. Math.: vols 28 (1977), 32 (1979), 37 (1980, three papers), 39 (1981), 45 (1983), 48 (1984), 52 (1985; abstract only), 55 (1986), 56 (1986), 57 (1987) and 60 (1987). The three 1986 papers in vol. 54 and the 1987 paper in vol. 59 were read through IHES preprints.
- AMS journals: Proc. AMS 58 (1976), 78, 79 and 80 (1980), 81 (1981, pp. 93–96), 93 (1985), 96 (1986); Trans. AMS 278, 285, 286, 293 and 294 (two papers); Mem. AMS 322. The publisher's site refused automated access.
- Other journals: J. Funct. Anal. 46 (1982) and 52 (1983); Acta Math. 145 (1980) and Ark. Mat. 22 (1984), whose open archive is behind a browser check; Ann. of Math. 114 (1981); Amer. J. Math. 100 (1978) (vol. 108 was read via its preprint); Math. Nachr. 119 (two papers) and 122; J. London Math. Soc. 24 and 29; J. Operator Theory 3; Colloq. Math. 44; Bol. Soc. Bras. Mat. 14; Simon Stevin 57.
- Lecture Notes in Math.: vols 889, 995 (UConn special year), 1166 and 1267 (five papers). Vol. 1153 was read via its preprint.
- Bull. Soc. Math. Belg. Sér. B, 1977–1985 (about fifteen papers).
- C. R. Acad. Sci. Paris notes of 1980–1983 (291: four notes; 292; 293: two; 294; 295; 296). The notes in vols 300, 303 and 305 were read via preprints.
- Publ. Math. Orsay 83-01 and 84-01 (four exposés). The Paris VI and Paris VII seminar volumes 1979–1987, except exposés 7 and 18 of 1984/85, which were read via preprints.
- The GAFA seminar volume 1983–84 (Tel Aviv); Stockholm report 11 (1983); the Leipzig 1983 conference proceedings; the Cleveland 1983 mini-conference proceedings.

Leads, i.e. inaccessible papers that probably state problems (not counted as entries):
- Bourgain–Milman–Wolfson, "On type of metric spaces", Trans. AMS 294 (1986). Probably asks whether metric (Enflo-type) type and Rademacher type coincide. Solved: Ivanisvili–van Handel–Volberg, Ann. of Math. 192 (2020) (from memory).
- Bourgain–Tzafriri, "Invertibility of 'large' submatrices…", Israel J. Math. 57 (1987). Paving and restricted-invertibility questions; Kadison–Singer was solved by Marcus–Spielman–Srivastava (2015). See ZB-025.
- Bourgain–Figiel–Milman, "On Hilbertian subsets of finite metric spaces", Israel J. Math. 55 (1986). Metric Ramsey/Dvoretzky questions, later developed by Bartal–Linial–Mendel–Naor and Mendel–Naor.
- "The metrical interpretation of superreflexivity in Banach spaces", Israel J. Math. 56 (1986). Tree distortion; quantitative questions possible.
- LNM 1267 papers. "Remarks on the extension of Lipschitz maps defined on discrete sets and uniform homeomorphisms" probably contains the discretization-modulus problem. "On lattice packing of convex symmetric sets in ℝⁿ", "Complements of subspaces of $\ell^n_p$, p ≥ 1, which are uniquely determined", and "On dimension free maximal inequalities for convex symmetric bodies in ℝⁿ" (likely overlaps ZA-047–ZA-049).
- Bourgain–Delbaen, Acta Math. 145 (1980), and Bourgain–Rosenthal–Schechtman, Ann. of Math. 114 (1981): not read.
- "On separable Banach spaces, universal for all separable reflexive spaces", Proc. AMS 79 (1980): the question about a space universal for superreflexive spaces is covered by MEM-022 (secondary; solved).
- "Remarques sur les zonoïdes (projection bodies, etc.)", Paris VII seminar 1985–87: not read. The zonoid material of 1986 that was read has no open problem beyond the Betke–McMullen remark (row 55 of the table).
- Bourgain's problem on U in the Linear and Complex Analysis Problem Book (LNM 1043, 1984; LNM 1573, 1994): see PL-048. It is probably related to ZA-024.
