# STATUS BATCH BG: Banach spaces, functional analysis, convex geometry, complex analysis, Sobolev spaces (63 problems)

Role: STATUS worker (BOURGAIN72), batch `/agent/work/status_lists/BG.md`. Written 2026-12-05.
Sources: arXiv API, OpenAlex, zbMATH Open, web search (read-only). Downloads are in `/agent/work/bg_status/`
(not committed). Full catalog entries are in `CATALOG.md`; the extracted entries for this batch are in
`/agent/work/bg_status/entries.md`.

Conventions.
- "cat." means the cataloger's citation. It was spot-checked here (arXiv abstract or zbMATH review) unless marked "not re-read".
- **WORKER REMARK** marks my own reasoning. It is unaudited.
- "Unrefereed" marks a 2025–2026 preprint that I have not verified line by line.
- Quotes are verbatim from the source named next to them. Typographic math, such as B^{d+1} for "Bd+1" in a text
  layer, was normalized.
- Several 2026 claims (P079, P081, P144, P058, P061, P070, P039) rest on recent unrefereed preprints. They are
  flagged and listed under "Audit candidates" at the end.

Counts: SOLVED 29 · PARTIALLY SOLVED 6 · STILL OPEN 21 · UNCLEAR 7 · EXCLUDED-OWNER 0 (total 63).

## Summary table

| Problem # | short name | verdict | key citation | attackability |
|---|---|---|---|---|
| P002 | Stegall's tree question (RNP vs tree property) | SOLVED (negative) | Bourgain, Studia Math. 68 (1980); Bourgain–Rosenthal, Israel J. Math. 37 (1980) | – |
| P003 | RNP/PCP determined by subspaces with a Schauder basis? | STILL OPEN | López-Pérez–Soler-Arias, Studia Math. 219 (2013), arXiv:1309.3862 | 2 |
| P004 | property (∗) ⇒ dentability? | SOLVED (negative) | Bourgain–Rosenthal (added in proof) | – |
| P005 | separable reflexive space universal for superreflexive spaces | SOLVED | Odell–Schlumprecht, arXiv:math/0507509 (Math. Ann. 2006); Tokarev, arXiv:math/0206010 | – |
| P006 | L∞-space without ℓ1, c0 or reflexive subspace | SOLVED (negative) | Argyros–Motakis, arXiv:1608.01962 | – |
| P007 | L∞-space failing RNP without c0 | SOLVED | Bourgain–Pisier, Bol. Soc. Brasil. Mat. 14 (1983) | – |
| P011 | Walsh chaos (order ≥ 2) in L¹: L¹-space? ≅ L¹? | SOLVED (negative) | Kalton–Pełczyński, Math. Ann. 309 (1997) | – |
| P012 | cotype of L¹/H¹₀ | SOLVED (cotype 2) | Bourgain, Acta Math. 152 (1984) | – |
| P013 | DPP of C(K,X), L¹(X) for X with DPP | SOLVED (negative) | Talagrand, Israel J. Math. 44 (1983) | – |
| P014 | ℓ∞(X_n) with DPP ⇒ ℓ∞(X_n*) with DPP? | STILL OPEN | Castillo–González, Acta Univ. Carolin. 35 (1994), Question 1(a) | 2 |
| P015 | uniqueness of unconditional structure in classes 𝔛_n | SOLVED (negative) | BCLT, Mem. AMS 322 (1985) | – |
| P018 | finite-dim P_λ spaces uniformly close to ℓ∞^d? | STILL OPEN (famous) | Zippin (small λ); Tomczak-Jaegermann 1989, Section 33 (unconditional bases); arXiv:2611.19902 (2026) | 1 |
| P021 | complemented subspaces of H∞: ℓ∞ or H∞? | STILL OPEN | Bourgain, Israel J. Math. 45 (1983) (primarity); arXiv:2605.21711 (2026) | 1 |
| P022 | α(n) → constant in "H∞ is a Grothendieck space", Thm 3 | UNCLEAR | Bourgain, Studia Math. 75 (1983), Zbl 0533.46035 | 2 |
| P026 | does min-norm lifting from L¹/H¹₀ preserve Rademacher means? | UNCLEAR | Bourgain, Acta Math. 152 (1984) | 2 |
| P027 | operators A → B(ℓ²) extend to C(𝕋)? | UNCLEAR | Bourgain, Acta Math. 152 (1984); Pisier, Michigan Math. J. 39 (1992) | 3 |
| P029 | H∞ → (H∞)* operators factor through Hilbert space | SOLVED | Bourgain, Trans. AMS 286 (1984) (cat.) | – |
| P030 | approximation property of H∞ | STILL OPEN (famous) | Brudnyi, Invent. Math. 193 (2013), arXiv:1103.2347 | 1 |
| P031 | local structure of several-variable analytic algebras | PARTIALLY SOLVED (vague programme) | Bourgain, Studia 77 (1984); LNM 1166; Israel J. Math. 48 (1984) | 1 |
| P033 | three-space problem for L¹ | SOLVED (negative) | Talagrand, J. Amer. Math. Soc. 3 (1990) | – |
| P035 | DPP of biduals / weak completeness of duals (ball/polydisc algebras, C¹ spaces) | PARTIALLY SOLVED | González–Kania, arXiv:2102.03838; Saccone, Studia 114 (1995) | 2 |
| P037 | subspaces of ℓ∞^N of dim ≫ log N contain ℓ∞^k uniformly? | STILL OPEN | Schechtman–Tomczak-Jaegermann, arXiv:1812.03678 (LNM 2266, 2020) | 3 |
| P038 | BCLT: unique unconditional basis passes from X to c0(X) | SOLVED (negative) | Casazza–Kalton, arXiv:math/9811145 | – |
| P039 | BCLT spreading-model problem (Memoir Problem 11.6) | SOLVED (negative; unrefereed) | Albiac–Ansorena, arXiv:2603.07324 (2026) | – |
| P040 | BCLT Memoir §11 open problems | PARTIALLY SOLVED | Casazza–Kalton 1998; Albiac–Ansorena arXiv:2603.07324 | 2 |
| P041 | is K(E) needed in log N ≥ βK^{-q}n? | STILL OPEN | Pisier 1981 (Conjecture 5; the case q = 2); Bourgain–Milman, CRAS 300 (1985); Pisier 2014 | 2 |
| P043 | embeddings into low-dimensional normed spaces | SOLVED | Matoušek, Israel J. Math. 93 (1996); Naor, arXiv:1905.01280 | – |
| P044 | Euclidean distortion: log n vs log n/log log n | SOLVED | Linial–London–Rabinovich, Combinatorica 15 (1995) | – |
| P047 | cotype / finite cotype of A(D²)* | STILL OPEN | Bourgain, Israel J. Math. 48 (1984) | 1 |
| P048 | dimension conjecture for polydisc algebras | SOLVED | Bourgain, Israel J. Math. 48 (1984) | – |
| P052 | slicing problem | SOLVED | Klartag–Lehec, arXiv:2412.15044; Guan, arXiv:2412.09075 | – |
| P053 | Bourgain–Figiel–Milman metric Ramsey problem | SOLVED | Bartal–Linial–Mendel–Naor, Ann. of Math. 162 (2005); Mendel–Naor, arXiv:cs/0511084 | – |
| P055 | Halmos similarity problem | SOLVED (negative) | Pisier, J. Amer. Math. Soc. 10 (1997) | – |
| P058 | Erdős similarity beyond three summands | PARTIALLY SOLVED | arXiv:2607.03584 (2026); arXiv:2611.02454 (2026, exposition) | 3 |
| P060 | infinite-dimensional restricted invertibility | UNCLEAR (formulation-dependent) | Casazza–Pfander, J. Funct. Anal. 2012, arXiv:0905.0656 | 2 |
| P061 | Mahler conjecture / reverse Santaló constant | STILL OPEN (n ≥ 4) | Iriyeh–Shibata, Duke 169 (2020); arXiv:2605.09334 (2026, 3D general, unrefereed) | 1 |
| P066 | cn Minkowski symmetrizations suffice? | SOLVED | Klartag, Ann. of Math. 156 (2002); GAFA 14 (2004) | – |
| P068 | stability exponent for projection bodies / zonoids | STILL OPEN | Kiderlen, Indiana Univ. Math. J. 57 (2008) | 3 |
| P069 | isometric fixed points of the projection-body map | STILL OPEN | Weil 1971 (polytopes); Ivaki, Mathematika 64 (2018) | 2 |
| P070 | max Banach–Mazur distance to the cube | STILL OPEN (n^{5/8} vs n^{2/3}) | Friedland–Naor–Youssef, arXiv:2608.21112; Friedland, arXiv:2608.17743 | 3 |
| P071 | nonsymmetric cube-distance problem | SOLVED (order exactly n) | Lassak, Bull. Polish Acad. Sci. Math. 39 (1991), Zbl 0756.52007 | – |
| P074 | exact order of N(B³, ε) | SOLVED | Siegel, arXiv:2307.15285 (Constr. Approx. 62 (2025)) | – |
| P076 | finite-dimensional P_λ problem | STILL OPEN (famous; = P018) | Bourgain, Israel J. Math. 68 (1989); arXiv:2611.19902 | 1 |
| P077 | homogeneous polynomial spaces on S(ℂ^d), d ≥ 3, vs ℓ∞ | STILL OPEN | Defant et al., arXiv:2208.06467 | 2 |
| P079 | Pietsch's entropy-duality conjecture | UNCLEAR (claimed NO, unrefereed Sep 2026) | preprint "Counterexamples to the duality conjecture for metric entropy" (2026-09-24) | audit |
| P080 | similar asymptotics of e_k(u), e_k(u*) in symmetric norms | STILL OPEN | BPST, LNM 1376 (1989); Milman, arXiv:math/0603461 | 1 |
| P081 | combinatorial dual separation in ℓ∞^n / ℓ1^n | UNCLEAR (claimed NO, same preprint) | same preprint, Prop. 3.2 + Sec. 4 | audit |
| P092 | (d,2)-Besicovitch sets, d ≥ 5 | STILL OPEN (literature; FLAG) | R. Oberlin, Math. Z. (2010); Li, arXiv:2610.33734 (2026); `targets/besicovitch-52/STATUS.md` | 4 |
| P096 | Bourgain–Tzafriri conjecture (⇔ Kadison–Singer) | SOLVED | Marcus–Spielman–Srivastava, Ann. of Math. 182 (2015) | – |
| P097 | paving for Hankel/Laurent operators | SOLVED | Marcus–Spielman–Srivastava 2015 | – |
| P098 | covering diameter-1 sets by diameter-1 balls: exponential base | STILL OPEN | Arman–Bondarenko–Prymak–Radchenko, arXiv:2607.22032 (2026) | 3 |
| P099 | Busemann–Petty (local) problem in dims 4, 5, 6 | SOLVED (global; local caveat) | Zhang, Ann. of Math. 149 (1999); Gardner–Koldobsky–Schlumprecht 1999; Papadimitrakis 1992 | – |
| P110 | equal-length segments: the log factor | PARTIALLY SOLVED (dims 3, 4 open) | Siegel, arXiv:2307.15285 | 3 |
| P144 | Bourgain–Zhang 2-dim section inequality (1.2) | UNCLEAR (claimed YES, unrefereed Aug 2026) | Lin–Liu–Xiong, arXiv:2608.05621 | audit |
| P171 | Szemerédi–Trotter ε = 1/6 in F_p² | STILL OPEN (famous) | Stevens–de Zeeuw, Bull. LMS 49 (2017) | 1 |
| P172 | Erdős distinct distances | SOLVED | Guth–Katz, Ann. of Math. 181 (2015) | – |
| P177 | Bourgain's point–line conjecture in ℝ³ | SOLVED | Guth–Katz, arXiv:0812.1043; Elekes–Kaplan–Sharir, arXiv:0905.1583 | – |
| P217 | Long–Lubotzky–Reid conjecture | PARTIALLY SOLVED | Salehi Golsefidy, arXiv:1602.00403 (IMRN 2017); Bourgain–Gamburd, JEMS 11 (2009) | 1 |
| P275 | hidden shift of a dense set with p^{o(1)} queries | STILL OPEN | BGKS, SIAM J. Comput. 41 (2012), Open Question 51 | 4 |
| P353 | BMO-type functionals for SBV and Γ-limit | SOLVED | Fusco–Moscariello–Sbordone, JFA 270 (2016); Arroyo-Rabasa–Bonicatto–Del Nin, arXiv:2112.03832 | – |
| P362 | BBM limit formula (2.5) | SOLVED | Ambrosio–Bourgain–Brezis–Figalli, C. R. Math. 352 (2014); arXiv:1407.2023 | – |
| P369 | E2-Ave: reverse of (radMaj) (BL Problem 10.3) | STILL OPEN (literature; worker claims NO) | Bourgain–Lewko, AIF 67 (2017); `targets/sidon-union/STATUS.md` | 4 |
| P371 | E2-StrongElton partition problem (BL Problem 10.5) | STILL OPEN | Bourgain–Lewko 2017; `targets/sidon-union/STATUS.md` | 3 |

---

## Entries

### P002 Stegall's tree question (ZA-004) -- STATUS: SOLVED
- Evidence (cat., not re-read): J. Bourgain, "A nondentable set without the tree property", Studia Math. 68 (1980) 131–139 answers Problem 2 negatively. "Un espace non Radon-Nikodym sans arbre diadique", Sém. Anal. Fonct. 1978–79, exposé 29, answers the dyadic-tree version. The tree-property version for spaces is in Bourgain–Rosenthal, "Martingales valued in certain subspaces of L¹", Israel J. Math. 37 (1980).
- What remains: nothing.
- Searches done: cataloger sources only (classical, settled).

### P003 RNP determined by subspaces with a Schauder basis? (ZA-002) -- STATUS: STILL OPEN
- Update of 22 December 2026: Work of this project, 22 December 2026 (AI-generated proof; two hostile audits by AI;
  for real scalars also reconstructed independently by other AI agents, for spaces that fail the CPCP with a one-line
  hint; not refereed, not checked by a human): every real or complex Banach space that fails the RNP has a closed
  subspace with a Schauder basis that fails the RNP, so the answer to the question of Diestel and Uhl (1976), repeated
  by Bourgain as Problem 1 (1980), is yes for the RNP. The question for the PCP stays open. See the sheet and
  papers/p003-schauder-bases-radon-nikodym-property.pdf. The literature verdict of this entry is not changed.
- Update of 22 December 2026: partial progress of this project, verified (passed hostile audit and blind
  reconstruction, not checked by a human): the answer to Problem 1 is yes for real Banach spaces without finite
  cotype, that is, a counterexample must have finite cotype. For spaces of finite cotype the question stays open.
- Update of 22 December 2026: the sentence on the 1997 paper of López and Mena and the credit for the FDD version were
  wrong on the sheet and are corrected; Girardi–Johnson (1995) with the theorem of Wessel is added. The question stays
  open.
- Evidence:
  - G. López Pérez, J. A. Soler Arias, "Weak-star point of continuity property and Schauder bases", Studia Math. 219 (2013) 225–236, arXiv:1309.3862: "It is a well known open problem [1] if PCP (resp. RNP) is determined by subspaces with a Schauder basis."
  - Partial results there: Cor. 2.10 shows w*-PCP is determined by subspaces with a basis inside duals of separable spaces. Cor. 2.11: "Let X be a separable Banach space. Then X* has RNP if, and only if, every subspace of X* with a Schauder basis has w*-PCP."
  - G. López, J. F. Mena, Rocky Mountain J. Math. 27 (1997) 1177–1185 (DOI 10.1216/rmjm/1181071867), Corollary 5: if X has a shrinking FDD and every subspace of X with a shrinking Schauder basis has the PCP, then X has the PCP. For spaces not containing ℓ¹ the PCP is determined by subspaces with a basis (Ghoussoub–Maurey, J. Funct. Anal. 78 (1988), Theorem IV.6, as quoted there). P. 1178: "it is unknown if RNP (PCP) is determined by subspaces with a Schauder basis".
  - M. Girardi, W. B. Johnson, Canad. Math. Bull. 38 (1995) 207–214 (arXiv:math/9302204 is a shorter version): a space that fails the complete continuity property (CCP) has a subspace with a basis that fails the RNP (Wessel, as quoted there). Proposition 5: a Banach lattice, or a space containing the ℓ_∞^n uniformly, that fails the PCP has a subspace with a basis that fails the PCP. The general question is called open there (p. 207).
- What remains: the general question, i.e. whether a space failing RNP contains a subspace with a basis failing RNP. It is open even for PCP. It is known with FDDs in place of bases (RNP: Theorem 2 of the paper of the question; PCP: Bourgain 1979, as quoted by Girardi–Johnson) and in the dual settings above. A counterexample must have the CCP.
- Searches done:
  - zbMATH: `ab:"Radon-Nikodym" & ab:basis & ab:subspace` (15 hits).
  - arXiv: RNP + (Schauder basis | basic sequence | FDD) (1 relevant hit).
  - OpenAlex: citers of the 1997 paper (none relevant).
  - Web search.
- Most recent source confirming openness: López-Pérez–Soler-Arias (2013), quote above. Nothing later found.
- Attackability: 2. Precise, but it is a classical structural question. Plausible partial targets are special classes, e.g. spaces with unconditional FDD-type structure or ℓ1-free spaces.

### P004 Property (∗) ⇒ dentability? (ZA-003) -- STATUS: SOLVED
- Evidence (cat., not re-read): answered negatively by Bourgain–Rosenthal; the note is "added in proof" in the source. The likely reference is Bull. Soc. Math. Belg. 32 (1980).
- What remains: nothing.
- Searches done: cataloger source only.

### P005 Separable reflexive space universal for separable superreflexive spaces (MEM-022, LD-023) -- STATUS: SOLVED
- Evidence: E. Odell, Th. Schlumprecht, arXiv:math/0507509 (Math. Ann. 2006). Abstract: "We show that there exists a separable reflexive Banach space into which every separable uniformly convex Banach space isomorphically embeds. This solves a problem of J. Bourgain." Also D. Tokarev, arXiv:math/0206010, "A solution of one J. Bourgain's problem".
- What remains: nothing.
- Searches done: arXiv API check of both ids.

### P006 Bourgain's L∞-space problem (LD-022) -- STATUS: SOLVED
- Evidence: S. A. Argyros, P. Motakis, arXiv:1608.01962. Abstract: the space is "the first known example of a $\mathscr{L}_\infty$-space not containing $c_0$, $\ell_1$, or reflexive subspaces and answers a question posed by J. Bourgain."
- What remains: nothing.
- Searches done: arXiv API check.

### P007 L∞-space failing RNP without c0 (ZA-011) -- STATUS: SOLVED
- Evidence (cat.): J. Bourgain, G. Pisier, "A construction of L∞-spaces and related Banach spaces", Bol. Soc. Brasil. Mat. 14 (1983), Zbl 0586.46011.
- What remains: nothing.
- Searches done: cataloger source, zbMATH id.

### P011 Walsh chaos of order ≥ 2 in L¹ (ZA-008) -- STATUS: SOLVED
- Evidence (cat.): N. J. Kalton, A. Pełczyński, "Kernels of surjections from L1-spaces with an application to Sidon sets", Math. Ann. 309 (1997) 135–158. The answer is negative on both counts, as confirmed by Martinez-Abejon–Odell–Popov (2005), quoted in CATALOG.
- What remains: nothing.
- Searches done: cataloger sources.

### P012 Cotype of L¹/H¹₀ (ZA-012) -- STATUS: SOLVED
- Evidence: J. Bourgain, "New Banach space properties of the disc algebra and H∞", Acta Math. 152 (1984) proves that L¹/H¹₀ has cotype 2. The full text was read for P026/P027.
- What remains: nothing.
- Searches done: Acta 152 full text.

### P013 DPP of C(K,X) and L¹(X) when X has DPP (ZA-009) -- STATUS: SOLVED
- Evidence: M. Talagrand, Israel J. Math. 44 (1983). G. Gierz, Pacific J. Math. 121 (1986): "In 1983, M. Talagrand [18] answered this question in the negative by constructing a Banach space E which had the Dunford-Pettis Property, but C([0,1], E) did not".
- What remains: nothing.
- Searches done: zbMATH and web search for Talagrand's DPP counterexample; Gierz's text.

### P014 ℓ∞-sums of finite-dimensional spaces: does DPP pass to the duals of the summands? (ZA-010) -- STATUS: STILL OPEN
- Update of 22 December 2026: answered in the negative by the project (AI-generated proof, hostile audit and blind
  reconstruction both passed; see the problem sheet). A search in zbMATH, OpenAlex and arXiv on the same day found no
  answer in the literature. Talagrand, Israel J. Math. 44 (1983) 317-321, does not answer it. The quotation was
  corrected against the page image: (X_n), not (X_j).
- Evidence:
  - J. M. F. Castillo, M. González, Acta Univ. Carolin. Math. Phys. 35 (1994) 5–12, Question 1(a): "Let {Xn} be a sequence of finite dimensional spaces. Is it possible to obtain conditions implying that ℓ∞(Xn) has the DPP? This is a difficult question. Bourgain [B1] proved that ℓ∞(ℓ1^n) has the DPP, and asked if ℓ∞(Xn*) has the DPP when ℓ∞(Xn) has it."
  - Their Question 1(b) was answered by González–Gutiérrez (2001, DOI 10.1017/s0305004101005175). Related: Cabello–Pérez-García–Villanueva, J. London Math. Soc. 74 (2006).
  - Neither touches Bourgain's dual question.
- What remains: Bourgain's question as stated.
- Searches done:
  - zbMATH: `ab:"Dunford-Pettis" & ab:"finite dimensional"` and similar.
  - arXiv: Dunford–Pettis + ℓ∞-sums.
  - OpenAlex: citers of Castillo–González.
  - Web search. A web-search synthesis claimed DPP always passes to ℓ∞-sums; it was false and was ignored.
- Most recent source confirming openness: Castillo–González (1994), quote above. No later statement found.
- Attackability: 2. Precise, but the known examples are all ℓ∞(ℓ1^n)-type. A plausible partial target: decide the question for ℓ∞(ℓ_p^n)-type sums, or find a counterexample among Bourgain's ℓ∞(ℓ1^n)-like constructions.

### P015 Uniqueness of unconditional structure in the classes 𝔛_n (ZA-013) -- STATUS: SOLVED
- Evidence (cat.): BCLT, Mem. AMS 54 no. 322 (1985). The spaces (ℓ1⊕ℓ1⊕…)_2 and (c0⊕c0⊕…)_2, both in 𝔛_2, fail to have a unique unconditional basis (zbMATH review, Zbl 0575.46011).
- What remains: nothing.
- Searches done: cataloger source.

### P018 Finite-dimensional P_λ spaces uniformly close to ℓ∞^d? (ZA-014) -- STATUS: STILL OPEN
- Evidence:
  - Famous (the "P_λ problem"). Bourgain (Israel J. Math. 68 (1989), see P076) restates it as open.
  - For all spaces the answer is known only when λ is close to 1: Zippin, Israel J. Math. 39 (1981), with the correction in Israel J. Math. 48 (1984).
  - For every λ it is positive for spaces with a good unconditional basis: d(E, ℓ∞^{dim E}) ≤ K_G² unc{e_i}³ λ(E)² (Lindenstrauss–Pełczyński 1968), and d(E, ℓ∞^{dim E}) ≤ c(1 + log λ(E))^{7/2} λ(E) for real symmetric spaces (Schütt 1982). See N. Tomczak-Jaegermann, Banach–Mazur Distances and Finite-Dimensional Operator Ideals, Longman 1989, Theorems 33.5 and 33.7; the general question is Problem 33.1 there, "still open". (Corrected 22 December 2026.)
  - arXiv:2611.19902 (Nov 2026) proves "a quantitative stability estimate of order ε^{1/3} when the absolute projection constant is at most 1+ε. This improves Zippin's estimate of order ε^{1/8} in each fixed dimension".
  - Infinite-dimensional relative: Avilés et al. (Adv. Math., separably injective spaces): "it is not known if all injective spaces are isomorphic to 1-injective spaces".
- What remains: spaces without a good unconditional basis, for λ bounded away from 1.
- Searches done:
  - arXiv: P_λ / projection constant / injective finite-dimensional (2 irrelevant hits).
  - zbMATH (23 hits, none relevant).
  - Web search, twice.
- Most recent source confirming openness: arXiv:2611.19902 (2026). It improves only the near-1 regime.
- Attackability: 1. Famous.

### P021 Complemented subspaces of H∞: always ℓ∞ or H∞? (ZA-019) -- STATUS: STILL OPEN
- Evidence:
  - J. Bourgain, Israel J. Math. 45 (1983) 329–336 (Zbl 0551.46031) proves H∞ is primary. That is weaker than the question.
  - arXiv:2605.21711 (2026) has a catalogue of primary spaces with the row "| $H^{\infty}$ | 1983 | J. Bourgain [16] | ?/? |", i.e. the stronger properties are unknown for H∞.
- What remains: the full classification. Even whether H∞ has the primary factorization property is listed as unknown.
- Searches done:
  - arXiv: H∞ + complemented/primary (7 irrelevant hits).
  - zbMATH (10 hits).
  - Web search. A web-search synthesis claimed "solved by primarity"; it was false and was ignored.
- Most recent source confirming openness: arXiv:2605.21711 (2026), table row above.
- Attackability: 1.

### P022 Can α(n) be replaced by a constant in Theorem 3 of "H∞ is a Grothendieck space"? (ZA-020) -- STATUS: UNCLEAR
- Update of 22 December 2026: answered in the negative by this project (verified: passed hostile audit and blind
  reconstruction; no human referee). α(n) ≥ c δ₁ log n for all large n, with an absolute constant c > 0; the examples
  are the normalized indicator functions of n equal arcs. The argument is short and uses a localized form of the
  classical L log L theorem of M. Riesz and Zygmund. The order of growth of the best α(n) stays open. See the sheet
  and papers/p022-h-infinity-grothendieck-alpha.pdf.
- Evidence:
  - Source: J. Bourgain, "H∞ is a Grothendieck space", Studia Math. 75 (1983), Zbl 0533.46035.
  - Acta Math. 152 (1984), Thm 4.1, gives a related selection theorem of a different shape. It assumes ‖q(f_m)‖ > (1−δ²)‖f_m‖ plus a disjoint-mass condition and produces g_m with Σ|g_m| ≤ 1, ⟨f_m, g_m⟩ = δ₁‖f_m‖. That does not settle whether α(n) can be a constant.
  - No answer was found in print. P. Wojtaszczyk, "Banach Spaces for Analysts" (Cambridge Univ. Press, 1991), could not be checked.
- What remains: in the literature, the question as asked; no source that addresses it was found. After the result of this project (see the note above): the order of growth of the best α(n).
- Searches done: OpenAlex citers of the Studia 75 paper (58 works, titles screened, none relevant); zbMATH review; Acta 152 full text.
- Attackability: 2. Precise, but it needs the original Theorem 3 context.

### P026 Does the minimum-norm lifting from L¹/H¹₀ preserve Rademacher means? (ZA-028) -- STATUS: UNCLEAR
- Update of 22 December 2026: answered by this project: yes, up to an absolute constant (verified: passed hostile
  audit and blind reconstruction; no human referee). More precisely, up to a constant the minimal lifts have the
  smallest square function among all lifts. The question stands in Remark (2) after Corollary 4.4, at the end of §4
  (p. 40), not at the end of §3. The analogue with the maximum over signs stays open. See the sheet
  and papers/p026-minimum-norm-lifting-rademacher.pdf.
- Evidence:
  - Acta Math. 152 (1984): "Unfortunately this procedure does not provide a pointwise lifting, which we need to prove certain results. We don't know if minimum-norm lifting preserves the Rademacher means."
  - The goal behind the question (cotype 2 of L¹/H¹₀, liftings with Rademacher control) was reached by other routes: Acta 152, and Bourgain–Davis, Trans. Amer. Math. Soc. 294 (1986) 501–515 (shorter proof). Pisier, Michigan Math. J. 39 (1992) 475–484 (math/9201228, Zbl 0787.47021), gives a simple proof of Bourgain's theorem on operators on the disc algebra, which implies cotype 2; the theorem on liftings is not stated there, but it can also be derived from the interpolation inequality (4) of that paper.
  - No later work on the minimum-norm question itself was found.
- What remains: in the literature, the literal question about the (nonlinear) minimum-norm lifting; answered by this project, see the note above.
- Searches done: Acta 152 full text; Pisier math/9201228 full text; zbMATH/OpenAlex search for "minimum norm lifting" (nothing).
- Attackability: 2. Precise, but possibly "no" by an explicit example in L¹/H¹₀. Low motivation since the goal is reached otherwise.

### P027 Do operators from the disc algebra into B(ℓ²) extend to C(𝕋)? (ZA-029) -- STATUS: UNCLEAR
- Update of 22 December 2026: answered in the negative by this project (AI-generated proof; two hostile audits and a
  blind reconstruction by AI, not checked by a human): there is a bounded operator from the disc algebra into B(l^2)
  without a bounded extension to C(T), with a bound of order (log d)^(1/2) (log log d)^(-3/2) for the d x d matrices.
  To describe all target spaces for which every operator extends stays open. See the sheet and
  papers/p027-disc-algebra-operators-into-b-l2.pdf.
- Evidence:
  - Question verified in Acta Math. 152 (1984), §2, Remarks (4). No later paper answers it.
  - Known: every rank-n operator on A extends with norm C log n. Pisier, Michigan Math. J. 39 (1992): "every rank n operator on A extends to the whole of C(T) with norm at most C Log n".
  - Haagerup–Pisier, Canad. J. Math. 41 (1989) do not answer it.
- WORKER REMARK (unaudited):
  - By w*-compactness the question is equivalent to uniform extension constants for operators A → M_n, i.e. to A ⊗_π S_1^n embedding uniformly into C(𝕋) ⊗_π S_1^n. The O(log n) bound above is the trivial bound.
  - A natural test case: does the functional calculus ρ_T: A → B(ℓ²) of Pisier's polynomially bounded, non-similar operator T (JAMS 1997) have a bounded linear extension to C(𝕋)? (Bounded, not completely bounded.) A web-search synthesis conflated the two notions; ignored.
- What remains: the question.
- Searches done: Acta 152 full text; Pisier 1992 text; OpenAlex/zbMATH for "disc algebra" + "extension" + B(H)-valued operators; web search.
- Attackability: 3. Precise, with a concrete finite-dimensional reformulation (uniform-in-n constants for A → M_n). A plausible 30 h output is improving log n, or a lower bound through the test case above.

### P029 H∞ → (H∞)* operators factoring through Hilbert space (PL-001, ZA-023) -- STATUS: SOLVED
- Evidence (cat., not re-read): solved by the author (footnote in ICM 1983 Proceedings). J. Bourgain, "Bilinear forms on H∞ and bounded bianalytic functions", Trans. AMS 286 (1984).
- What remains: nothing.
- Searches done: cataloger sources.

### P030 Approximation property of H∞ (PL-002, ZA-022) -- STATUS: STILL OPEN
- Evidence:
  - A. Brudnyi, Invent. Math. 193 (2013) (arXiv:1103.2347): "it is not known yet even for the space H∞".
  - Brudnyi, J. Funct. Anal. 263 (2012), zbMATH review: "Motivated by the open problem of whether the space H^∞(D) has the approximation property".
  - Partial: Bourgain–Reinov, Math. Nachr. 122 (1985) (AP "up to log n"); Kaijser–Reinov, Adv. Oper. Theory 4 (2019).
- What remains: AP (even BAP) of H∞.
- Searches done: arXiv `abs:"approximation property" AND abs:H^infty`; zbMATH; OpenAlex.
- Most recent source confirming openness: Brudnyi 2013 (quote above). Kaijser–Reinov (2019) treat it as open.
- Attackability: 1. Famous.

### P031 Local structure of algebras of bounded analytic functions of several variables (PL-003, ZA-026) -- STATUS: PARTIALLY SOLVED
- Evidence (vague programme; pieces settled):
  - Studia Math. 77 (1984): DPP of ball/polydisc algebras.
  - Bull. Soc. Math. Belg. (1983): weak completeness of duals.
  - LNM 1166 (Zbl 0617.46023), Thm 2: for 2<p<∞ there is an operator A(B) → ℓ^p with no extension to C(S).
  - Israel J. Math. 48 (1984): A(D^m) ≇ A(D^n) (P048).
  - Astérisque 131.
  - Later: Saccone, Studia 114 (1995); Li–Russo (1994).
- What remains: P047 (cotype of A(D²)*), P035 (bidual DPP), AP-type questions.
- Searches done: zbMATH `bidisc|polydisc & cotype` (84 hits screened); arXiv (27 irrelevant hits).
- Attackability: 1. Not checkable as stated.

### P033 Three-space / embedding question for L¹ (PL-005, ZA-025) -- STATUS: SOLVED
- Evidence (cat.): M. Talagrand, "The three space problem for L1", J. Amer. Math. Soc. 3 (1990) 9–29.
- What remains: nothing.
- Searches done: cataloger sources.

### P035 DPP of biduals / weak completeness of duals of ball/polydisc algebras and smooth-function spaces (ZA-030) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: Problem 18 of González and Kania is about the bidual E_n^{**} (the stars were lost on
  the sheet) and about the Grothendieck property, which is independent of the Dunford–Pettis property. Its negative
  answer (15 to 21 December 2026, unrefereed) is added. The Dunford–Pettis property of the biduals stays open.
- Evidence:
  - Weak completeness of duals is settled. González–Kania, arXiv:2102.03838 (Japan. J. Math. 2021): "In [18], Bourgain proved that for every n ∈ N the dual space of E_n is weakly sequentially complete." Here E_n = C¹([0,1]^n). Saccone (Studia Math. 114 (1995)) treats the ball/polydisc algebras.
  - DPP of the biduals: no proof and no counterexample was found. S. F. Saccone, MSRI Publ. 33 (1998), p. 146: "It is not currently known whether H^∞(B_n) has the Dunford–Pettis property or the Pełczyński property when n > 1."
  - The Grothendieck property is another question, independent of the DPP. González–Kania pose "Problem 18. Let n ⩾ 2. Is E_n^{**} a Grothendieck space?" The answer is no, in unrefereed sources: E_n^{**} is mapped onto W^{1,∞}([0,1]^n), and Lipschitz spaces over sets that contain a square are mapped onto c_0 (S. Hamad, hexagon:2612.02454, 15 December 2026, AI-generated); a refutation for n = 2 checked by Lean is recorded at https://lefttosolve.com/p/mo-319944 (21 December 2026, review by people pending).
  - Kazaniecki–Tselishchev–Wojciechowski, "Schur property for jump parts of gradient measures", arXiv:2307.08396v2 (2024), work on DPP of W^{1,1}: DPP of SBV ⇔ DPP of W^{1,1}, "establishing Dunford–Pettis property (or its absence), which is our ultimate goal".
- What remains: DPP of the biduals; DPP of W^{1,1}(ℝ^n), n ≥ 2.
- Searches done: arXiv `Dunford-Pettis AND (Sobolev OR C^1 OR ball algebra)`; OpenAlex citers of Bourgain's Studia 77 paper; zbMATH.
- Most recent source confirming openness: KTW arXiv:2307.08396v2 (2024), quote above.
- Attackability: 2.

### P037 Subspaces of ℓ∞^N of dimension ≫ log N contain ℓ∞^k uniformly? (ZA-034) -- STATUS: STILL OPEN
- Evidence:
  - G. Schechtman, N. Tomczak-Jaegermann, arXiv:1812.03678 (LNM 2266, 2020) prove that n > (log N log log N)² suffices; Bourgain's bound was (log N)^4.
  - Their framing: "The dichotomy problem of Pisier asks ... This is equivalent to the question of whether ... n_N/log N → ∞ ... every subspace of ℓ∞^N of dimension n_N contains a subspace of dimension m_N K-isomorphic to ℓ∞^m where m_N → ∞".
  - Also: "Our result was essentially achieved a long time ago, circa 1990 ... with the hope that more modern methods (and younger minds) may be able to improve it farther."
  - OpenAlex shows 0 citing works.
- What remains: closing the gap between (log N log log N)² and ω(log N), i.e. Pisier's dichotomy problem.
- Searches done: zbMATH `ab:"\ell_\infty^k" & ab:"\ell_\infty^N"`; arXiv; OpenAlex citers.
- Most recent source confirming openness: Schechtman–Tomczak-Jaegermann (2020), quotes above.
- Attackability: 3. Precise and quantitative, and the authors explicitly invite improvement. Even removing the log log factor, or reaching (log N)^{2−c}, would be new.

### P038 BCLT conjecture: unique unconditional basis passes from X to c0(X) (LD-025, MEM-024, ZA-041 part) -- STATUS: SOLVED
- Evidence: P. G. Casazza, N. J. Kalton, arXiv:math/9811145. Abstract: "We give counterexamples to a conjecture of Bourgain, Casazza, Lindenstrauss and Tzafriri that if X has a unique unconditional basis (up to permutation) then so does c_0(X)."
- What remains: nothing.
- Searches done: arXiv API check.

### P039 BCLT Memoir problem on spreading models (LD-024, MEM-024 part, ZA-041 part) -- STATUS: SOLVED
- Evidence:
  - F. Albiac, J. L. Ansorena, arXiv:2603.07324 (Mar 2026, unrefereed). Abstract: "This solves in the negative a forty-year-old open problem raised by Bourgain et al. in their 1985 Memoir". Full text: their Question 2.8 is "[10, Problem 11.6]".
  - They show that the p-convexified Gowers space has a unique unconditional basis with block spreading models not equivalent to ℓ1, ℓ2 or c0.
- What remains: refereeing.
- Searches done: arXiv full text read.

### P040 BCLT Memoir, §11 "Open problems" (ZA-041, MEM-024 part) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Casazza–Kalton 1998 (arXiv:math/9610210, math/9811145) settled three Memoir problems: Tsirelson's T has a unique unconditional basis; c0(T) does not; and a space with a unique unconditional basis can have a complemented subspace with non-unique unconditional basis (Problem 11.2).
  - Albiac–Ansorena (arXiv:2603.07324, 2026) settle Problem 11.6 (P039). They also state: "Apart from these three, all the questions that were raised by Bourgain et al. in the Memoir remained open as of today."
- What remains: the other §11 problems. §11 itself was not read, so the individual remaining statements are not listed here.
- Searches done: Albiac–Ansorena full text; arXiv API for the Casazza–Kalton papers.
- Most recent source confirming openness: Albiac–Ansorena (2026), quote above.
- Attackability: 2. To be reassessed once §11 has been read.

### P041 Is the K-convexity constant needed in log N ≥ βK^{-q}n? (ZA-035) -- STATUS: STILL OPEN
- Evidence:
  - Source: Bourgain–Milman, CRAS 300 (1985), Remarque 2.
  - The bound without K(E) is Conjecture 5 of G. Pisier, "Remarques sur un résultat non publié de B. Maurey", Séminaire d'analyse fonctionnelle (École Polytechnique) 1980–81, exposé V, p. V.5. For q = 2 it is true (same page), so K(E) is not needed there; this was known before the question was asked. Maurey's argument gives it under K-convexity. (Added 22 December 2026.)
  - No paper removes K(E) for q > 2. Schechtman–Tomczak-Jaegermann (2020, see P037) treat the general dichotomy as open.
- What remains: whether log N ≥ β(C, q, C_q(E)) n holds without K(E) when q > 2. Since K(E) ≲ log n, the possible loss is (log n)^q.
- Searches done: same as P037; zbMATH `ab:cotype & ab:"\ell_\infty^N"`.
- Most recent source confirming openness: G. Pisier, Israel J. Math. 203 (2014) 223–273, arXiv:1212.2053, Section 6; for the dichotomy framework also Schechtman–Tomczak-Jaegermann (2020).
- Attackability: 2.

### P043 Bourgain's 1985 question on embeddings into low-dimensional normed spaces (LD-028) -- STATUS: SOLVED
- Evidence (cat.): J. Matoušek, Israel J. Math. 93 (1996) (n-point spaces needing dimension n^{c/D} for distortion D). Strengthened by A. Naor, arXiv:1905.01280 ("An average John theorem"; abstract checked).
- What remains: nothing.
- Searches done: arXiv API check.

### P044 Euclidean distortion of n-point metrics (ZA-042) -- STATUS: SOLVED
- Evidence (cat.): Linial–London–Rabinovich, Combinatorica 15 (1995). Expanders need distortion Ω(log n), so Bourgain's O(log n) is sharp.
- What remains: nothing.
- Searches done: cataloger source.

### P047 Cotype, or even finite cotype, of A(D²)* (ZA-039) -- STATUS: STILL OPEN
- Update of 22 December 2026: Partial progress of this project (AI-generated proof, audited by AI, not independently
  reconstructed, not refereed, not checked by a human), 22 December 2026: the cotype 2 inequality in A(D²)* holds with
  an absolute constant for elementary tensors a_j⊗b_j, and with the constant C(1+log k) for functionals of tensor rank
  at most k; cotype 2 and finite cotype stay open (see the sheet and papers/p047-cotype-dual-bidisc-algebra.pdf). A
  later source for the question: Pisier, Adv. Math. 93 (1992), Problem 8.5 (which Banach spaces X make A(X)* a space
  of cotype 2; X = A(D) is the bidisc algebra), so the statement that no later paper addresses the question was not
  correct. Known special cases: Kislyakov, Trudy Mat. Inst. Steklov. 155 (1981), Theorem 4; Bourgain, Trans. AMS 286
  (1984), Corollaries 5.2 and 6.2.
- Update of 22 December 2026: Bourgain asked the same two questions in Trans. Amer. Math. Soc. 286 (1984), Section 6,
  Problem 1; the partial result given there is added. The question stays open.
- Evidence:
  - J. Bourgain, Israel J. Math. 48 (1984) shows A(D²)* is not finitely representable in A(D)*. The cotype question is left open.
  - J. Bourgain, Trans. Amer. Math. Soc. 286 (1984) 313–337, Section 6, Problem 1 (p. 333), asks the same two questions. Partial result there (Corollary 5.2, p. 330, and the text after Problem 1): the cotype 2 inequality holds for the elements Σ x_α ⊗ y_α with x_α in A(D)* and y_α in a fixed reflexive subspace of A(D)*, with a constant that depends on this subspace.
  - No later paper addresses the cotype of duals of polydisc algebras.
- What remains: the question.
- Searches done: zbMATH `bidisc|polydisc & cotype` (84 hits screened, nothing relevant); arXiv polydisc algebra dual cotype (27 irrelevant hits).
- Most recent source confirming openness: none after 1985 found. The status rests on absence of literature.
- Attackability: 1. Hard: the one-variable proof uses deep H∞ theory with no bidisc analogue.

### P048 Dimension conjecture for polydisc algebras (ZA-040) -- STATUS: SOLVED
- Evidence (cat.): J. Bourgain, "The dimension conjecture for polydisc algebras", Israel J. Math. 48 (1984), Zbl 0572.46047.
- What remains: nothing.
- Searches done: zbMATH id.

### P052 Slicing problem (PL-007, MEM-017, LD-021, ZA-048, ZB-032, AX1-086, AX3-063) -- STATUS: SOLVED
- Evidence: Q. Guan, arXiv:2412.09075 (L_n ≤ C log log n); B. Klartag, J. Lehec, arXiv:2412.15044: "We provide the final step in the resolution of Bourgain's slicing problem in the affirmative." Alternative proof: P. Bizeul, arXiv:2501.06854. All abstracts checked.
- What remains: nothing for the stated problem. The cataloger notes that a sharp "simplex-maximizer" version is claimed in an unrefereed Oct 2026 industry-lab preprint. That is outside this problem and was not checked.
- Searches done: arXiv API check.

### P053 Bourgain–Figiel–Milman metric Ramsey problem (LD-029) -- STATUS: SOLVED
- Evidence (cat.): Bartal–Linial–Mendel–Naor, Ann. of Math. 162 (2005); sharp bounds in Mendel–Naor, arXiv:cs/0511084 (abstract checked).
- What remains: nothing.
- Searches done: arXiv API check.

### P055 Halmos' similarity problem (ZA-046) -- STATUS: SOLVED
- Evidence (cat.): G. Pisier, "A polynomially bounded operator on Hilbert space which is not similar to a contraction", J. Amer. Math. Soc. 10 (1997).
- What remains: nothing.
- Searches done: cataloger source.

### P058 Erdős similarity problem beyond Bourgain's three-summand theorem (MEM-020, ZA-052) -- STATUS: PARTIALLY SOLVED
- Evidence:
  - Bourgain, Israel J. Math. 60 (1987): S1+S2+S3 is never universal.
  - N. Mora Cuellar, A. Iosevich, N. Kulkarni, I. Rojas Aravena, A. Yavicoli, arXiv:2607.03584 (Jul 2026): {ar^n}+A is never measure universal for any infinite A. Abstract: "Bourgain proved non-universality for sums of three arbitrary infinite sets, whereas the two-set regime is one of the principal remaining cases." Also: "even though the non-universality of $\{2^{-n}\}$ itself remains open."
  - The geometric-sequence case {q^n} is claimed by a non-arXiv release dated 2026-10-06. Its exposition is A. Iosevich, A. Yavicoli, arXiv:2611.02454 (Nov 2026), whose title names the releasing organization and is therefore not reproduced here. Unrefereed.
  - Related 2026 work: arXiv:2609.04456 (Rajchman measures); arXiv:2611.14056 (Yip, "in the large").
  - Caution: arXiv:2001.02395, titled "A proof of the Erdős similarity conjecture", was withdrawn by its authors. arXiv comment: "A gap was found in Proposition 3.3 of the paper."
- What remains: the conjecture for general infinite sets. Examples: super-lacunary sequences such as {2^{-2^n}} or {2^{-n²}}, and two-fold sums S1+S2 outside the counting criterion of 2607.03584.
- Searches done: arXiv `Erdős similarity` (18 hits, all screened); arXiv API comment for 2001.02395; abstracts of 2607.03584, 2611.02454, 2412.11062.
- Most recent source confirming openness: Jung–Lai–Mooroogen, arXiv:2412.11062 (2024): "The conjecture remains open for exponentially decaying sequences as well as Cantor sets that have both Newhouse thickness and Hausdorff dimension zero." Plus the 2607.03584 quote above (Jul 2026).
- Attackability: 3. The random-tree / Kolountzakis-type methods are fresh, and a new special case (e.g. a two-fold super-lacunary sum) is plausible. The field is moving very fast, though.

### P060 Bourgain–Tzafriri question: infinite-dimensional restricted invertibility (LD-027) -- STATUS: UNCLEAR
- Update of 22 December 2026: now listed as SOLVED (Casazza–Pfander formulation) (see the Solution column of
  README.md). positive answer to Problem 10.3 of P. G. Casazza and G. E. Pfander, 'Infinite dimensional restricted
  invertibility', arXiv:0905.0656, by a short deduction of ours from refereed theorems (our check): taking one index
  from each block of about C‖L‖² consecutive integers gives, for every bounded L on ℓ₂ with ‖Le_i‖ = 1 for all i, a
  set J of uniform density at least A/‖L‖² with ‖Lx‖² ≥ B‖x‖² for all x supported on J, where A, B > 0 are universal
  (M. Bownik and I. Londner, Israel J. Math. 233 (2019), 113–131, Theorem 3.6 and Lemma 3.7); one can take A = cε² and
  B = 1 − ε for every 0 < ε < 1 (M. Bownik, Proc. London Math. Soc. 133 (2026), e70235, Corollary 4.8). The wording of
  the question in the 1987 paper was not accessible; the match is with Problem 10.3.
- Evidence:
  - P. G. Casazza, G. E. Pfander, arXiv:0905.0656 (J. Funct. Anal. 2012). Abstract: "At the time of their work, the authors raised the question of a possible infinite dimensional version of the theorem." They give a density-based definition and "prove the strongest possible form of the infinite dimensional restricted invertibility theorem for $\ell_1$-localized operators and for Gabor frames with generating function in the Feichtinger Algebra."
  - The Kadison–Singer solution (MSS 2015) gives the Feichtinger conjecture: every bounded frame is a finite union of Riesz sequences.
  - Bownik–van Velthoven, arXiv:2609.21589 (Sep 2026), construct Riesz sequences near the critical density in reproducing-kernel settings.
- What remains: no source states the general question (arbitrary operators, density proportional to n/‖T‖²) as either solved or open. Its status depends on the density notion.
- Searches done: arXiv `restricted invertibility AND (infinite-dimensional OR density)` (2 hits); OpenAlex citers of Casazza–Pfander (7, all screened); web search; Bownik–van Velthoven full text grep.
- Attackability: 2. Not sharply formulated.

### P061 Mahler's conjecture and the optimal reverse Santaló constant (ZA-054) -- STATUS: STILL OPEN
- Evidence:
  - n = 3 symmetric case: Iriyeh–Shibata, Duke Math. J. 169 (2020).
  - General 3D case claimed by Chen–Li–Xi–Xu, arXiv:2605.09334 (May 2026, unrefereed), which "solves the conjecture for general convex bodies in three dimensions". A new symmetric 3D proof is in arXiv:2605.13795.
  - Best general constant: Kuperberg, GAFA 18 (2008). The Fradelizi–Meyer–Zvavitch survey (2023) presents the conjecture as open.
- What remains: n ≥ 4, and the optimal reverse-Santaló constant.
- Searches done: arXiv `Mahler conjecture` 2024–2026 (sorted by date); full text of 2605.09334 downloaded.
- Most recent source confirming openness: arXiv:2605.09334 (2026), which treats only dimension three.
- Attackability: 1. Famous.

### P066 Can cn deterministic Minkowski symmetrizations suffice? (ZB-004) -- STATUS: SOLVED
- Evidence (cat.): B. Klartag, "5n Minkowski symmetrizations suffice to arrive at an approximate Euclidean ball", Ann. of Math. 156 (2002); "Rate of convergence of geometric symmetrizations", GAFA 14 (2004).
- What remains: exact constants only.
- Searches done: cataloger source.

### P068 Stability exponent for zonoids / projection bodies (ZB-001) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain–Lindenstrauss (LNM 1317) conjectured exponent ~1/n and asked whether it is 2/3 for n = 3.
  - Campi (1986) has exponent 1/9 for n = 3.
  - M. Kiderlen, Indiana Univ. Math. J. 57 (2008) (DOI 10.1512/iumj.2008.57.3348; preprint read): "a special case of Theorem 4 states that 2/(n(n + 4)) can be replaced by 2/(n(n + 1)), which yields 1/6 in R^3". He adds "As the exponent in (8) is not known to be optimal"; that remark concerns his Theorem 2.
  - Related: Goodey–Groemer, PAMS 109 (1990); Hug–Schneider (2002; not obtained); Schneider, Monatsh. Math. 150 (2007).
- What remains: closing 2/(n(n+1)) → ~1/n, and the n = 3 value 2/3 (best known 1/6).
- Searches done: arXiv `projection body AND stability`; Kiderlen preprint (full text); zbMATH citers of BL "Projection bodies"; web search.
- Most recent source confirming openness: Kiderlen (2008). Nothing later on the exponent found.
- Attackability: 3. Precise and checkable, especially n = 3 via spherical harmonics. Improving 1/6 in ℝ³ in 30 h is plausible but not easy.

### P069 Isometric characterization of the zonotope/projection map (ZB-002) -- STATUS: STILL OPEN
- Update of 22 December 2026: partial progress of this project (both gates passed, not checked by a human): the two
  questions have different answers in every dimension n >= 3, so Weil's equivalence for polytopes does not extend to
  general convex bodies; for bodies of revolution the first question is answered (only the ellipsoid and the
  cylinder). The general classification stays open. See the problem sheet.
- Evidence:
  - The question asks for which X the space with ball Z(B_X) is isometric to X, i.e. fixed points of the projection-body map modulo GL(n).
  - Polytopes: Weil (1971). Local uniqueness near the ball for Π²K = cK: Ivaki, Mathematika 64 (2018). Related: Ortega-Moreno–Schuster, arXiv:2104.11552; arXiv:2605.25666 (2026, L_p versions).
  - For the intersection-body operator, the analogous question was solved by Milman–Shabelman–Yehudayoff, arXiv:2408.08171. No projection-body analogue was found.
- What remains: the general classification.
- Searches done: arXiv `projection body operator AND fixed point`; arXiv `intersection body` 2024–2026 (54 hits screened).
- Most recent source confirming openness: arXiv:2605.25666 (2026), L_p variant.
- Attackability: 2.

### P070 Asymptotics of the maximal Banach–Mazur distance to the cube (ZB-005) -- STATUS: STILL OPEN
- Evidence:
  - CATALOG CORRECTION: Youssef (Mathematika 60 (2014), arXiv:1206.0654) gives the upper bound (2n)^{5/6}, not n^{5/9}. His abstract: "the distance of every n-dimensional normed space from \ell_{\infty}^n is at most (2n)^(5/6)".
  - Current upper bound: Friedland–Naor–Youssef, arXiv:2608.21112 (Aug 2026, unrefereed): "We prove that any $n$-dimensional normed space is at Banach--Mazur distance $O(n^{2/3})$ from $\ell_\infty^n$."
  - Lower bounds:
    - Szarek: √n log n.
    - Tikhomirov, Adv. Math. 345 (2019), arXiv:1804.08212: n^{5/9} log^{-C} n.
    - Friedland, arXiv:2602.10665: n^{4/7}.
    - Friedland, arXiv:2608.17743v2 (Aug 2026): c n^{5/8}(log n)^{-1/8}.
    - Hmadi, arXiv:2609.27796: n^{5/8}(ln n)^{-5/8}.
- What remains: the exponent between 5/8 and 2/3. Friedland: "Thus the remaining gap between the polynomial exponents in the lower and upper bounds is 1/24."
- Searches done: arXiv `ti:"Banach-Mazur distance" AND (cube OR cross-polytope)` (6 hits); full text of 2608.17743; abstracts of 2608.21112, 2609.27796, 1206.0654.
- Most recent source confirming openness: Friedland, arXiv:2608.17743v2 (2026), quote above.
- Attackability: 3. Precise, but four groups improved it in 2026, so competition is intense.

### P071 Nonsymmetric version of the cube-distance problem (ZB-006) -- STATUS: SOLVED
- Evidence:
  - M. Lassak, Bull. Polish Acad. Sci. Math. 39 (1991) 219–223. zbMATH review (Zbl 0756.52007): "If P is a parallelotope of maximal volume contained in a convex body C in n-dimensional Euclidean space E^n, then a homothetic copy of P of ratio n contains C." Hence d(C, cube) ≤ n.
  - Bourgain–Szarek's own remark gives λ ≥ n for the simplex. So the best λ is exactly n.
  - Consistent with Bizeul–Klartag, arXiv:2510.20511 (2025), on general nonsymmetric distances.
- What remains: nothing, on the natural reading of "asymptotics of the best λ". The cataloger flagged interpretation.
- Searches done: zbMATH `ti:parallelotope & au:Lassak`; arXiv nonsymmetric Banach–Mazur.

### P074 Exact order of N(B³, ε) (ZB-012) -- STATUS: SOLVED
- Evidence: J. W. Siegel, arXiv:2307.15285 (Constr. Approx. 62 (2025) 441–469). Abstract: "The first of these problems has been solved for d≠2,3, but when d=2,3 a logarithmic gap between the best upper and lower bounds remains. We close this gap, which completes the solution in all dimensions." With ε(n) ≍ n^{-1/2-3/(2d)} and d = 2, this gives N(B³, ε) ≍ ε^{-4/5}.
- What remains: nothing for unequal lengths. Equal lengths: see P110.
- Searches done: full text of 2307.15285 downloaded and read (§1).

### P076 Finite-dimensional P_λ problem (ZB-017) -- STATUS: STILL OPEN
- Evidence: the same problem as P018. Restated by Bourgain, Israel J. Math. 68 (1989). Most recent partial result: arXiv:2611.19902 (2026), near-1 regime only.
- What remains: spaces without a good unconditional basis, for λ bounded away from 1 (see P018).
- Searches done: as P018.
- Most recent source confirming openness: arXiv:2611.19902 (2026).
- Attackability: 1.

### P077 Several-variable homogeneous polynomial spaces versus ℓ∞ (ZB-018) -- STATUS: STILL OPEN
- Evidence:
  - Defant, García, Maestre, Mastyło, Sevilla-Peris, arXiv:2208.06467: "Bourgain [29] gave an affirmative solution to a problem considered in [157], showing that sup_m d(X_m, ℓ∞^{dim X_m}) < ∞". This is one variable only.
  - The same source gives the Ryll–Wojtaszczyk-type bound λ(P_m(ℓ2^n)) ≤ 2^{n−1}. So for fixed d these spaces are uniformly P_λ, but uniform isomorphism to ℓ∞^{dim} is not known for d ≥ 3.
- What remains: d ≥ 3 variables. These are a natural test case for P076.
- Searches done: arXiv `projection constant AND homogeneous polynomials`; full text of 2208.06467.
- Most recent source confirming openness: arXiv:2208.06467 (2022). It records only the one-variable result.
- Attackability: 2. A counterexample would also settle P076.

### P079 Duality of entropy numbers, Pietsch's question (ZB-009, AX2-035) -- STATUS: UNCLEAR (claimed negative answer, unrefereed)
- Evidence:
  - The question: BPST, LNM 1376 (1989): "the problem of the equivalence of the metric entropies is still wide open; even in the form requiring one of the constants a or b (but not both) to be equal to 1."
  - Known positive cases: Artstein–Milman–Szarek, Ann. of Math. (2004) (one body an ellipsoid); Artstein–Milman–Szarek–Tomczak-Jaegermann (2004) (convexified packing; bounded K-convexity); E. Milman, arXiv:math/0603461 (log n losses).
  - Claimed NO: the preprint "Counterexamples to the duality conjecture for metric entropy", dated 2026-09-24. It is not on arXiv; it was found by web search by its title, hosted in an organizational preprint repository. Abstract: "We disprove Pietsch’s dimension-free duality conjecture for metric entropy." Its Theorem 1.1 holds "already when the covering body is a cube": for all a, b ≥ 1 there is K with log N(K, L) > b log N(L°, a^{-1}K°), where L = [−1,1]^n.
  - Mechanism of the claimed proof:
    - Lemma 2.1 converts a matrix to a pair of bodies. Its rows are pairwise 1-separated in sup norm, and the absolute convex hull of its columns has an M-element ε-net in sup norm.
    - Prop. 3.2 is a partition-based compression with a logarithmic distance profile.
    - Sec. 4 builds the partitions from symmetric multilinear forms over F_p.
  - WORKER REMARK: I read §§1–3 in a degraded text layer. The structure is coherent and Lemma 2.1 looks correct, but nothing was verified line by line.
- What remains: verification of the preprint. If it is correct, the conjecture is false. The one-sided "weak duality" forms with dimension-dependent losses (Milman's log n) remain, as does the K-convex case.
- Searches done:
  - arXiv: entropy duality / Pietsch / duality conjecture + covering (37 hits screened).
  - arXiv: `ti:"duality conjecture" AND (entropy OR covering)` (0 hits).
  - Web search (found the preprint and Hu–Peale–Reingold, PMLR 167 (2022)).
- Most recent source confirming openness before the claim: Hu–Peale–Reingold (2022): "While the conjecture remains open, many weaker versions of it have been proved".
- Attackability: audit candidate rather than attack. Checking the preprint is a precise ~30 h task with high value; it decides P079 and P081 together.

### P080 Similar asymptotics of (e_k(u)) and (e_k(u*)) in symmetric norms (ZB-010) -- STATUS: STILL OPEN
- Evidence: BPST (1989) conjecture, a weaker form of P079. Positive cases as in P079.
- WORKER REMARK (unaudited): the September 2026 counterexample to P079 makes e_k(u) ≥ 1 up to k = log|R| while e_k(u*) ≤ 6ε+2η beyond k = log M. Its dimension is much larger than log|R|, so the tails of (e_k(u*)) may dominate ℓ_p-type symmetric norms. I do not see that it decides P080. The exact symmetric-norm formulation is garbled in the scan, per the cataloger.
- What remains: the conjecture, which needs its precise BPST wording first.
- Searches done: as P079.
- Most recent source confirming openness: E. Milman, arXiv:math/0603461 (2006): "Although the general problem is still not completely settled, there has been substantial progress in recent years". No later statement on the symmetric-norm form found.
- Attackability: 1.

### P081 Combinatorial dual-separation question for points of ℓ∞^n (ZB-011) -- STATUS: UNCLEAR (claimed negative answer, unrefereed)
- Evidence:
  - The question: BPST (1989): given 1/4-separated x_1,…,x_N in B(ℓ∞^n), do there exist f_1,…,f_M ∈ B(ℓ1^n), M ≥ N^α, with max_k |⟨f_i − f_j, x_k⟩| ≥ β for i ≠ j?
  - WORKER REMARK (unaudited): this is exactly the matrix statement the P079 preprint proves to fail, if that preprint is correct.
    - Take x_r = rows of its matrix. They have entries in [0,1] and are pairwise 1-separated in sup norm. For f ∈ B(ℓ1), (⟨f, x_r⟩)_r is a member of its class ℱ.
    - Any M+1 such f contain two whose images are within 2ε of the same list function, so max_r |⟨f_i − f_j, x_r⟩| ≤ 2ε < β.
    - The construction gives log N > b log M for every b, so M < N^α fails for every α > 0 once b > 1/α.
- What remains: verification of the preprint (see P079).
- Searches done: as P079.
- Attackability: audit (shared with P079).

### P092 Nonexistence of (d,2)-Besicovitch sets for d ≥ 5 (ZB-028) -- STATUS: STILL OPEN (literature)
- Copied from the deep status `targets/besicovitch-52/STATUS.md`, §0.
- Evidence:
  - Literature verdict STILL OPEN. The best positive-measure range is R. Oberlin's (1+√2)^{k−1}+k > n (Math. Z. 2010, arXiv:math/0610942). It excludes (5,2).
  - Li, arXiv:2610.33734v2 (2026-12-01): "...improved it to $(1+\sqrt{2})^{k-1}+k>n$, which is the best result so far."
  - Full Hausdorff dimension for (5,2) is known (R. Oberlin, MRL 2007).
  - FLAG (deep status): the case d = 5 appears to follow from post-Wolff ℝ⁴ Kakeya maximal bounds (Katz–Zahl; Guth–Zahl/Zahl/Katz–Rogers at 3.025; Moreira, arXiv:2610.06181, unrefereed) via Bourgain's lift (Oberlin/Li recursive proposition). This is unaudited.
  - Conditional full answer via the unrefereed local-smoothing manuscript dated 2026-10-25.
- What remains: positive measure for (5,2) and beyond. Audit the FLAG.
- Searches done: see the deep status.
- Most recent source confirming openness: Li, arXiv:2610.33734v2 (2026), quote above.
- Attackability: 4, per the deep-status FLAG. The d = 5 case looks derivable by a short argument that needs auditing.

### P096 Bourgain–Tzafriri conjecture, equivalent to Kadison–Singer (LD-026) -- STATUS: SOLVED
- Evidence: A. Marcus, D. Spielman, N. Srivastava, arXiv:1306.3969, Ann. of Math. 182 (2015) (abstract checked). The equivalence is due to Casazza et al.
- What remains: nothing (only quantitative improvements).
- Searches done: arXiv API check.

### P097 Paving for Hankel/Laurent-type operators (ZB-025) -- STATUS: SOLVED
- Evidence: every bounded operator paves, by the Kadison–Singer solution: Marcus–Spielman–Srivastava 2015 (arXiv:1306.3969).
- What remains: nothing.
- Searches done: as P096.

### P098 Covering sets of diameter 1 by balls of diameter 1 (ZB-037) -- STATUS: STILL OPEN
- Evidence:
  - Bourgain–Lindenstrauss (LNM 1469, 1991): (√(9/8)−ε)^n ≤ g_n ≤ (√(3/2)+ε)^n.
  - Lower bound later raised to (2/√3−o(1))^n.
  - Arman–Bondarenko–Prymak–Radchenko, arXiv:2607.22032 (Jul 2026). Abstract: g_n ≥ (1.160235457…−o(1))^n, "improving the previous best bound $(2/\sqrt3-o(1))^n$". A numerical three-point construction exceeds 1.160497831.
  - Their introduction (2026) still cites the Bourgain–Lindenstrauss upper bound (√(3/2)+o(1))^n as the known upper bound.
- What remains: the exponential base, between 1.1605 and √(3/2) ≈ 1.2247.
- Searches done: arXiv `(same diameter | diameter one | radius 1/2) AND cover AND ball` (10 hits); full text of 2607.22032 (introduction).
- Most recent source confirming openness: arXiv:2607.22032 (2026). Its "Open problem 1" concerns the symmetric rate-distortion constant α₀.
- Attackability: 3. Precise and numerical. A better lower construction is plausible, but this group is very active (several 2026 papers). Beating √(3/2) above is harder.

### P099 Busemann–Petty local problem in dimensions 4, 5, 6 (ZB-026) -- STATUS: SOLVED
- Evidence:
  - The global Busemann–Petty problem is resolved: positive for n ≤ 4 (Gardner, Ann. of Math. 140 (1994) for n = 3; Zhang, Ann. of Math. 149 (1999) for n = 4; Gardner–Koldobsky–Schlumprecht, Ann. of Math. 149 (1999)); negative for n ≥ 5.
  - In dimensions 5 and 6, the counterexample of Papadimitrakis, Mathematika 39 (1992), uses "a solid B of type A_0 and a small perturbation A of B" (zbMATH review, Zbl 0770.52004). That is a perturbation of a cylinder-type body, not of the ball.
  - In dimension 4 the local version follows from the global positive answer.
- What remains: Bourgain's local formulation (1.11), with perturbations of the ball, in dimensions 5 and 6 was not separately confirmed. WORKER REMARK: Koldobsky's non-intersection ℓ_q^n balls (q slightly > 2, n ≥ 5) are Hausdorff-close to the ball, which suggests a negative local answer. Not checked against (1.11).
- Searches done: zbMATH `au:Papadimitrakis & ti:Busemann`; arXiv `Busemann-Petty AND (local OR perturbation)` (0 hits).

### P110 Equal-length segments: the logarithmic factor (ZB-013) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: now listed as SOLVED (claimed) (see the Solution column of README.md). Solved (claimed):
  for every n ≥ 3 the ball in R^n is within Hausdorff distance ε of a sum of at most c(n)ε^{−2(n−1)/(n+2)} segments of
  equal length, so the logarithm is not needed. For n ≥ 5: J. Matoušek, Acta Math. 177 (1996), 55–73. For n = 3 and 4:
  L. Eriksson, AIRR working paper ARR-2026-6KNZRVKT3Z8TM96W, version 1, 17 December 2026 (unrefereed, not evaluated by
  this project), and, independently, a proof found by this project on 22 December 2026 without knowledge of that
  paper, which passed our audit and blind reconstruction (paper). For general zonoids in R^3 equal lengths cannot give
  Siegel's rate N^{−5/4} (same paper, our check).
- Evidence:
  - Bourgain–Lindenstrauss (DCG 9 (1993)) have equal-length summands for the ball, with log factors.
  - Matoušek removed the log with equal lengths in ambient dimension ≥ 5 (d ≥ 4). Siegel, arXiv:2307.15285: "Moreover, it was shown that the upper bound when d ≥ 4 can be achieved using summands of equal length for all zonoids Z."
  - Siegel removes the log in d = 2, 3 only with unequal lengths: "We remark that our method produces summands of unequal length (i.e. a non-uniform distribution τ′) and we do not know whether this approximation can be achieved using summands of equal length (even for the ball $B^{d+1}$) when d < 4."
- What remains: equal-length optimal approximation, n^{-1/2-3/(2d)} without log, for B³ and B⁴ (d = 2, 3).
- Searches done: full text of Siegel 2307.15285; arXiv `zonotope AND (equal length | ball approximation)`.
- Most recent source confirming openness: Siegel (Constr. Approx. 2025, arXiv v. Mar 2025), quote above.
- Attackability: 3. Precise, recent and explicitly open. WORKER REMARK: jittered equal-weight sampling gives the right rate for each fixed x, so the obstacle is a classical "remove √log" discrepancy step in low dimension. That is usually hard.

### P144 Maximal 2-dimensional section inequality (1.2) for all centered convex bodies (ZB-067) -- STATUS: UNCLEAR (claimed positive answer, unrefereed)
- Evidence:
  - The question: Bourgain–Zhang (MSRI Publ. 34, 1999): "Inequality (1.2) is proved for any centered convex bodies in R³ in [G3]. It might be still true for any centered convex bodies in all dimensions as well."
  - (1.2) is the generalized Busemann–Petty problem for 2-dimensional sections with L = ball. Scale the ball until its central disc area equals max_ξ vol₂(K∩ξ). "Centered" means origin-symmetric (Gardner's usage).
  - Claimed YES: C. Lin, Y.-D. Liu, G. Xiong, arXiv:2608.05621 (v1 2026-08-06, v2 2026-08-20; 12 pages; unrefereed). Theorem 1.1: for origin-symmetric K, L in ℝ^n, n ≥ 4, m = 2, 3, smaller m-sections imply smaller volume. Text: "Until now, the GBP problem for m = 2, 3 remained open." and "In this article, the long-standing GBP problem is definitively resolved."
  - Their method:
    - Reduce m = 2 to m = 3 using BP in ℝ³.
    - Prove every origin-symmetric convex body is a 3-intersection body (Zhang's sense) via the weight w_f(E) = det(−D²P_{f,E}(0)) of the parallel-section function.
  - No response or citing work found yet.
- What remains: verification of arXiv:2608.05621.
- Searches done: arXiv `lower dimensional Busemann | generalized Busemann-Petty | (Busemann-Petty AND dimensional sections)` (11 hits); arXiv `intersection body` 2024–2026 (screened for responses); full text of 2608.05621 (§1, outline).
- Most recent source confirming openness before the claim: Dann, arXiv:1307.7420 (2013): "The problem is still open for k=2,3." Also E. Milman, arXiv:math/0512208.
- Attackability: audit candidate (12 pages, checkable in ~30 h). If the proof fails, the problem returns to STILL OPEN with attackability 2–3.

### P171 Szemerédi–Trotter exponent 4/3 (ε = 1/6) in F_p² (AX1-004) -- STATUS: STILL OPEN
- Evidence:
  - Famous. The question is in Bourgain–Katz–Tao (GAFA 2004), §6 Remark: "It may be that one could similarly take $\eps = 1/6$ in the finite field case when $\alpha$ is sufficiently small, but we do not know how to do so".
  - Best known: ε = 1/30, from I ≪ m^{11/15}n^{11/15} (Stevens–de Zeeuw, Bull. LMS 49 (2017)).
  - No improvement found in 2024–2026 arXiv incidence papers. Examples: Lund–Pham–Vinh, arXiv:2311.05148; Tartarotti, arXiv:2610.37532 (other fields).
- What remains: ε = 1/6.
- Searches done: arXiv `(incidence | Szemerédi-Trotter) AND (finite field | prime field) AND point AND line` (3 hits); arXiv `(point-line incidence | incidence bound) AND (F_p | prime | finite fields | positive characteristic)` (54 hits screened).
- Most recent source confirming openness: no 2026 statement found. Stevens–de Zeeuw's 11/15 remains the record in all papers seen.
- Attackability: 1.

### P172 Erdős distinct distances in ℝ² (AX1-005) -- STATUS: SOLVED
- Evidence (cat.): L. Guth, N. H. Katz, Ann. of Math. 181 (2015): at least cN/log N distinct distances.
- What remains: the log factor (not Bourgain's question).
- Searches done: cataloger source.

### P177 Bourgain's point–line incidence conjecture in ℝ³ (MEM-023, LD-013) -- STATUS: SOLVED
- Evidence: Guth–Katz, arXiv:0812.1043. Abstract: "We also prove a conjecture of Bourgain showing that given $N^2$ lines in ${\Bbb R}^3$ so that no $N$ lines lie in the same plane and so that each line intersects a set $P$ of points in at least $N$ points then the cardinality of the set of points is $Ω(N^3)$." Also Elekes–Kaplan–Sharir, arXiv:0905.1583. Both checked.
- What remains: nothing.
- Searches done: arXiv API check.

### P217 Long–Lubotzky–Reid conjecture via moduli p^n (ZD-003) -- STATUS: PARTIALLY SOLVED
- Update of 22 December 2026: partial progress of this project (AI-generated proof; hostile audits by AI, the blind
  reconstruction is complete for subgroups of SL(2,C) and conditional in general, not checked by a human): every
  finitely generated subgroup of GL(n,C) with semisimple Zariski closure has property tau with respect to a nested
  family of normal subgroups of finite index with trivial intersection. For connected and simply connected closures
  the main step is due to Avni and Gelander (arXiv:2510.03492). The moduli p^n suggested by Bourgain and Gamburd are
  not used, and that route stays open. See the sheet.
- Evidence:
  - The conjecture: Long–Lubotzky–Reid, J. Topol. 1 (2008), §4. They proved a cofinal (not nested) τ-family for Kleinian groups: "Although Theorem 1.2 provides a co-final family, it does not provide a family which is co-final and nested."
  - Bourgain–Gamburd (CRAS 2008; JEMS 11 (2009)) suggested the p^n route.
  - Salehi Golsefidy, arXiv:1602.00403 (IMRN 2017), "Super-approximation, I: p-adic semisimple case": for Γ ⊂ GL_{n0}(k), k a number field, "Assuming that the Zariski-closure of $Γ$ is semisimple, we prove that the family of left translation actions $\{Γ\curvearrowright Γ_{\mathfrak{p}}\}_{\mathfrak{p}\in C(Γ)}$ has {\em uniform spectral gap}."
  - WORKER REMARK: this gives property τ along the nested cofinal p-adic congruence family, i.e. the conjecture for Γ with algebraic entries.
  - See also Salehi Golsefidy, arXiv:1602.00409; Lubotzky–Meiri, Prop. 3.7 (Γ ≤ GL_n(ℚ)).
- What remains: Γ ≤ GL_n(ℂ) with transcendental entries. WORKER REMARK: this seems to reduce to p-adic spectral gap for non-algebraic dense subgroups, which is open. No source found that states the general case either way.
- Searches done: web search (LLR conjecture status); arXiv `au:Golsefidy AND super-approximation` (6 hits); LLR and Lubotzky–Meiri full texts (grep).
- Most recent source confirming openness: none explicit found. LLR (2008) §4 states the conjecture.
- Attackability: 1.

### P275 Hidden shift of an arbitrary dense set (AX1-057) -- STATUS: STILL OPEN
- Evidence:
  - BGKS, SIAM J. Comput. 41 (2012), arXiv:1110.0812, Open Question 51 (numbered 51 in the journal version): "Is it true that for any fixed $\delta\in(0,1/2)$ and for any set $\cA\subseteq\F_p$ with $\delta p\le \# A\le(1-\delta)p$ there is a deterministic algorithm that finds $s$ after $p^{o(1)}$ calls (or even $O(\log p)$ calls) to the oracle $\OAs$ as $p\to\infty$?"
  - None of the 53 works citing BGKS (OpenAlex) addresses arbitrary sets. They concern character sums, identity testing and power residues; e.g. Kopparty, arXiv:2601.07137, and Ivanyos–Karpinski–Santha–Saxena 2017.
- What remains: the question.
- WORKER REMARK (unaudited):
  - With unlimited computation, determinism is free and only query complexity matters, so the question becomes combinatorial: the depth of an adaptive decision tree identifying s.
  - Suppose no query splits the current candidate set S η-evenly. Then g(x) = |S ∩ (A−x)|/|S| is {0,1}-valued up to η, and the Fourier mass of 1_A concentrates on Spec_{1−ε}(S). So S lies mostly in a translate of the η-almost-period set of A.
  - Intervals, Bohr sets and periodic-mod-m sets all admit balanced splits through "boundary/wrap-around" queries, using that p is prime. The crux is small, Sidon-like S.
- Searches done:
  - OpenAlex: citers of BGKS (53, all titles screened).
  - arXiv: `(hidden shift | hidden translation | shifted set) AND (classical | deterministic | queries | oracle)` (49 hits screened).
  - Web search for Open Question 51.
- Most recent source confirming openness: BGKS (2012) itself. No later mention found. A web-search synthesis also reports it unanswered, which is not independent evidence.
- Attackability: 4. Self-contained and precise, with clean structure (Fourier almost-periods; primality). Plausible 30 h outputs: p^{o(1)} or (log p)^{O(1)} for broad classes (Bohr-structured or Fourier-sparse A), or a reduction to a sharp additive-combinatorics statement, or a counterexample construction.

### P353 Limit of BMO-type functionals for SBV functions and their Γ-limit (AX2-053, LD-047) -- STATUS: SOLVED
- Evidence (cat.):
  - Fusco–Moscariello–Sbordone, J. Funct. Anal. 270 (2016). In full generality: De Philippis–Fusco–Pratelli.
  - Γ-limit (1/4)|Df|: Arroyo-Rabasa–Bonicatto–Del Nin, arXiv:2112.03832 (abstract checked): "We address a question raised by Ambrosio, Bourgain, Brezis, and Figalli".
- What remains: nothing.
- Searches done: arXiv API check.

### P362 BBM: the limit formula (2.5) (ZD-035) -- STATUS: SOLVED
- Evidence: Ambrosio–Bourgain–Brezis–Figalli, C. R. Math. 352 (2014) 697–698; full paper arXiv:1407.2023 (CPAM 69 (2016)), abstract checked.
- What remains: nothing.
- Searches done: arXiv API check.

### P369 Are all orthonormal ψ2 averages equivalent? (reverse of (radMaj)) (AX3-007, E2-Ave) -- STATUS: STILL OPEN (literature)
- Copied from the deep status `targets/sidon-union/STATUS.md` (row E2-Ave and §3) and `catalog/status_early.md`.
- Evidence:
  - Bourgain–Lewko, Ann. Inst. Fourier 67 (2017), Problem 10.3. No published answer found.
  - [WORKER-CLAIM in the deep status, unaudited] The literal statement is false by an elementary independent-copies argument: the reverse constant must be ≥ c√(log n) (deep status §6.1). An ℓ1-level variant (V1) survives and is open.
  - The problem is under attack as target sidon-ave (`targets/sidon-ave/NOTE.md`).
- What remains: audit of the worker claim, and the V1 variant.
- Searches done: see the deep status.
- Most recent source confirming openness: Bourgain–Lewko (2017). D. Li, H. Queffélec, Introduction to Banach Spaces, Vol. 2 (2018), App. C (Pisier), on the related decomposition question: "Among the many interesting open questions raised by Bourgain and Lewko in [2], we should mention this one: is any sub-Gaussian uniformly bounded orthonormal system the union of finitely many Sidon systems?"
- Attackability: 4. A negative answer is claimed and needs auditing; the variant is precise.

### P371 "Strong Elton" partition problem (AX3-009, E2-StrongElton) -- STATUS: STILL OPEN
- Update of 22 December 2026: answered in the negative by this project for every γ < 1, for real and for complex
  scalars (verified: passed hostile audit and blind reconstruction; the statement is also checked in Lean 4; no human
  referee). The construction is due to L. Eriksson, who introduced it for Problem 10.4. For real scalars his published
  systems already give the negative answer by a short argument, so this answer should be credited to him. For γ = 1
  the answer is trivially yes. See the sheet and papers/p371-bourgain-lewko-unit-vectors-partition.pdf.
- Copied from the deep status `targets/sidon-union/STATUS.md` (row E2-StrongElton and §3).
- Evidence:
  - Bourgain–Lewko (2017), Problem 10.5. No literature beyond BL.
  - [WORKER-CLAIM, elementary] A positive answer to 10.5 implies a positive answer to 10.4, so any counterexample to 10.4 refutes 10.5. The deep status calls 10.5 "the 'easier to refute' of the two".
  - G. Pisier, J. Fourier Anal. Appl. 25 (2019) 995–1007 (arXiv:1704.02969), problem after Remark 6, proposes a type of construction against 10.4. L. Eriksson, AIRR working paper ARR-2026-2BW50K12FP9PRBJT (15 December 2026, AI-assisted, unrefereed), gives such a construction and mentions a manuscript on 10.5; no public version of that manuscript was found.
- What remains: in the literature, a public proof of the answer; see the note above for the result of this project. Open: constants that depend on the space, for general spaces of finite cotype.
- Searches done: see the deep status.
- Most recent source confirming openness: Bourgain–Lewko (2017). No later mention found (deep status).
- Attackability: 3. The deep status estimates a counterexample via Pisier's route at ≤ 10% within 40 h (for 10.4).

---

## Problems with attackability ≥ 4

- **P275** (hidden shift of a dense set, BGKS Open Question 51). Self-contained, purely combinatorial (adaptive query depth), and untouched since 2012. Fourier/almost-period arguments give real traction, and either a broad-class upper bound or a counterexample would be new.
- **P092** ((5,2)-Besicovitch sets). Per the deep-status FLAG, the d = 5 case appears derivable from published post-Wolff ℝ⁴ Kakeya maximal bounds via Bourgain's lift. It is a short, checkable argument that needs an audit.
- **P369** (E2-Ave, BL Problem 10.3). The deep status has an unaudited elementary negative answer (reverse constant ≥ c√log n). Auditing and writing it up is a concrete 30 h task; the ℓ1-level variant V1 stays open.

## Audit candidates: claimed solutions in unrefereed 2026 preprints

These are outside the attackability ≥ 4 list because the verdict depends on checking someone else's proof.

- P079 + P081: "Counterexamples to the duality conjecture for metric entropy" (2026-09-24, not on arXiv). It claims Pietsch's conjecture fails with a cube as covering body, and as a corollary it answers BPST's ℓ∞/ℓ1 question (P081) negatively.
- P144: Lin–Liu–Xiong, arXiv:2608.05621. It claims the generalized Busemann–Petty problem for m = 2, 3, which gives Bourgain–Zhang (1.2).
- P070: Friedland–Naor–Youssef, arXiv:2608.21112 (upper bound O(n^{2/3})); Friedland, arXiv:2608.17743v2 (lower bound n^{5/8}).
- P058: the geometric-sequence case of Erdős similarity (Oct 2026 release; exposition arXiv:2611.02454).
- P061: general 3D Mahler, arXiv:2605.09334.
- P039: Albiac–Ansorena, arXiv:2603.07324 (BCLT Problem 11.6).

## Corrections to CATALOG.md found in this pass

- P070 (ZB-005): "Upper bound n^{5/9} log^C n (Youssef, 2014)" is wrong. Youssef's bound is (2n)^{5/6}. The current bounds are n^{5/8}(log n)^{-1/8} ≲ R(n) ≲ n^{2/3} (2026 preprints).
- P074 (ZB-012): now SOLVED (Siegel, Constr. Approx. 2025).
- P099 (ZB-026): Papadimitrakis's 1992 dimension 5–6 counterexample perturbs a cylinder-type body, not the ball. The local formulation (1.11) is therefore not literally covered by it.
- P058 (MEM-020): arXiv:2001.02395 ("A proof of the Erdős similarity conjecture") was withdrawn by its authors and must not be cited as a solution.
