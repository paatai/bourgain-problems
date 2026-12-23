"""Curated data for scripts/merge_status.py (OPEN_STATUS.md).

Everything here was decided by reading the batch entries (catalog/status_*.md); nothing is computed.
Rule for the tags (applied against each batch's own evidence):
  claimed        the verdict category rests only on unrefereed preprints or manuscripts (2025-2026 in practice;
                 no refereed version was found by the status check). Without them the verdict would be lower
                 (SOLVED -> PARTIALLY SOLVED / STILL OPEN, PARTIALLY SOLVED -> STILL OPEN).
  part claimed   the verdict stands on refereed work; a named component of it is claimed.
  claimed answer an UNCLEAR verdict where an unrefereed preprint claims an answer.
  worker         the verdict rests partly on a status worker's own unaudited deduction.
"""

DATE = "5 December 2026"

# Problems attacked by this project: slug and the literature status as found before the attack.
TARGETS = {
    "P092": ("besicovitch-52", "STILL OPEN (literature)"),
    "P127": ("abghv-interp", "STILL OPEN (literature); the roots-of-unity case E_n was settled by Vymenets (1995)"),
    "P212": ("bb-singular", "STILL OPEN (literature)"),
    "P213": ("bb-singular", "STILL OPEN (literature; open-ended)"),
    "P252": ("bdfkk-c0", "STILL OPEN (literature)"),
    "P299": ("monotone-pnt", "STILL OPEN (literature); the sharp lower bound is already in the journal version (2014)"),
    "P328": ("sl2-energy", "STILL OPEN (literature)"),
    "P369": ("sidon-ave", "STILL OPEN (literature)"),
    "P417": ("siegel-caps", "STILL OPEN (literature; n = 3 and n = 4 known)"),
}

# Deep status checks (cross-reference only). (file, problems, verdict line of the deep-status file)
DEEP_STATUS = [
    ("targets/abghv-interp/STATUS.md", ["P127"],
     "STILL OPEN (literature); special case E_n SOLVED (Vymenets 1995, Thm 2)"),
    ("targets/bb-singular/STATUS.md", ["P212", "P213"],
     "Open Problem 3: STILL OPEN (literature); Open Problem 4: STILL OPEN (open-ended)"),
    ("targets/bck-sign/STATUS.md", ["P219"],
     "PARTIALLY SOLVED (exact value known only for d = 12)"),
    ("targets/bdfkk-sumset/STATUS.md", ["P253"],
     "SOLVED (unrefereed 2026 preprint)"),
    ("targets/besicovitch-52/STATUS.md", ["P092"],
     "STILL OPEN (literature), with a FLAG that d = 5 may follow from published results"),
    ("targets/kenyon-hall/STATUS.md", ["P295"],
     "STILL OPEN"),
    ("targets/kth-powers-ap/STATUS.md", ["P416"],
     "PARTIALLY SOLVED"),
    ("targets/monotone-pnt/STATUS.md", ["P299"],
     "STILL OPEN (lower half solved)"),
    ("targets/sidon-union/STATUS.md", ["P367", "P368", "P369", "P370", "P371", "P372"],
     "E2-proportion, E2-Decomp, E2-StrongElton, E2-NoteRS: STILL OPEN; E2-Ave: STILL OPEN (literature); "
     "E2-2f: SOLVED"),
    ("targets/siegel-caps/STATUS.md", ["P417"],
     "STILL OPEN for every n >= 5"),
    ("targets/sl2-energy/STATUS.md", ["P328"],
     "STILL OPEN"),
    ("targets/candidates/qw_doubling/SCOUT.md", ["P303"],
     "STILL OPEN (literature)"),
]

# catalog/status_early.md identifiers -> problems (from the catalog's ID column).
EARLY = [
    ("E1a", "P380", "SOLVED"),
    ("E1b", "P381", "SOLVED"),
    ("E2-proportion", "P367", "STILL OPEN"),
    ("E2-2f", "P368", "SOLVED"),
    ("E2-Ave", "P369", "STILL OPEN"),
    ("E2-Decomp", "P370", "STILL OPEN"),
    ("E2-StrongElton", "P371", "STILL OPEN"),
    ("E2-NoteRS", "P372", "STILL OPEN"),
    ("E3-prop4", "P358", "STILL OPEN"),
    ("E3-q01", "P358", "STILL OPEN"),
    ("E3-prop5", "P359", "STILL OPEN"),
    ("E3-conj", "P361", "SOLVED (all disproved)"),
]

CLAIMED = {
    # SOLVED
    "P036": "Lewko, arXiv:2606.06669",
    "P039": "Albiac-Ansorena, arXiv:2603.07324",
    "P078": "Lewko, arXiv:2609.18491",
    "P084": "Qin-Zhan, arXiv:2608.01683",
    "P085": "Guo-Xiao-Zhang, arXiv:2610.26388",
    "P091": "October 2026 manuscript on local smoothing, Cor. 9.1 (the R^3 set case is Wang-Zahl, arXiv:2502.17655)",
    "P093": "October 2026 manuscript on local smoothing, (9.7)",
    "P094": "Temur, arXiv:2611.07085, conditional on the October 2026 manuscripts",
    "P100": "October 2026 manuscript on local smoothing, Cor. 9.3",
    "P134": "Bedert, arXiv:2502.08624 (no journal version found)",
    "P154": "Kwak-Kwon, arXiv:2602.21968",
    "P165": "Bringmann-Staffilani, arXiv:2505.22478 (quintic on the line)",
    "P167": "C. Zhang, arXiv:2610.35882",
    "P184": "Li-Liu-Zhang, arXiv:2609.30209",
    "P196": "Martino-Mazowiecka-Schikorra, arXiv:2606.15713, and Dou-Jin, arXiv:2605.24626 (N = 1)",
    "P211": "Goodman-Hernández-Spector, arXiv:2606.12891 (the torus; the Euclidean analogue is Hernandez-Spector, "
            "arXiv:2008.05639)",
    "P247": "Z. Deng, arXiv:2609.22336",
    "P253": "Gonçalves-Radchenko, arXiv:2607.01458",
    "P254": "October 2026 manuscript on local smoothing, Thm 10.1",
    "P283": "Frank-Ivanisvili, arXiv:2608.00802, plus the worker's deduction",
    "P309": "Drogin, arXiv:2508.05802, with Yau-Yin, arXiv:2501.01718, and Erdős-Riabov, arXiv:2506.06441",
    "P313": "F. Zheng, arXiv:2610.02509 (exposition of a September 2026 manuscript)",
    "P343": "Temur, arXiv:2611.07085, conditional on the October 2026 manuscripts",
    "P346": "Cushman-Demeter-Wu, arXiv:2608.12316",
    "P366": "Anshu-Balasubramanian-Haferkamp-Harrow-Tan, arXiv:2609.01605; Baer-Haah, arXiv:2607.20919",
    "P380": "Gonçalves-Ferreira-Radziwiłł, arXiv:2610.14160; Wang-Zhang-Zhu, arXiv:2610.29946",
    "P409": "Mirek-Szarek-Wróbel, arXiv:2609.24030",
    "P420": "Jin-Su, arXiv:2609.08433; Hormozi-Niksiński-Wróbel, arXiv:2609.10763; Mao, arXiv:2609.10083",
    "P421": "Jin-Su, arXiv:2609.08433; Hormozi-Niksiński-Wróbel, arXiv:2609.10763; Mao, arXiv:2609.10083",
    "P427": "Hejna-Łyżwa-Kim-Langowski-Mirek-Song-Wright, arXiv:2607.18160",
    # PARTIALLY SOLVED
    "P020": "X. Hu, arXiv:2612.02554 (the power improvement N^{4/7})",
    "P023": "Lewko, arXiv:2606.06669 (bounded torsion)",
    "P050": "note on triangles in planar sets of positive upper density (Nov 2026, not on arXiv)",
    "P056": "Bedert, arXiv:2509.05260, and Jin-Milojević-Tomon-Zhang, arXiv:2509.03490 (two independent 2025 "
            "preprints)",
    "P064": "Fornal-Fragkos-Krause-Lacey-Mousavi-Sun, arXiv:2601.10459 (primes)",
    "P169": "Bloom-Sawin-Schildkraut-Zhelezov, arXiv:2605.28781; Miao-Xie, arXiv:2609.35190; Lewko, arXiv:2609.27023",
    "P251": "Kümmerle-Mixon, arXiv:2611.14475",
    "P324": "Jing-Wu, arXiv:2608.14467 (S^2)",
    "P345": "Jing-Wu, arXiv:2608.14467 (S^2)",
    "P355": "Başakoğlu-Wang, arXiv:2510.03211; Liu-Zheng, arXiv:2604.00403",
    "P363": "Cushman-Demeter-Wu, arXiv:2608.12316 (J_3)",
    "P419": "Mao, arXiv:2609.10083; Jin-Su, arXiv:2609.08433; Hormozi-Niksiński-Wróbel, arXiv:2609.10763",
}

CLAIMED_ANSWER = {
    "P079": "preprint 'Counterexamples to the duality conjecture for metric entropy' (24 Sep 2026, not on arXiv): NO",
    "P081": "same preprint as P079: NO",
    "P144": "Lin-Liu-Xiong, arXiv:2608.05621: YES",
}

PART_CLAIMED = {
    "P040": "Problem 11.6 (Albiac-Ansorena, arXiv:2603.07324; see P039)",
    "P058": "the {ar^n}+A case (arXiv:2607.03584) and the geometric case (release of 2026-10-06; exposition "
            "arXiv:2611.02454)",
    "P087": "explicit non-Garsia parameters (Kittle-Kogler, arXiv:2611.17277)",
    "P105": "the T^1 parabola without loss (Deng-Fan-Guo-Guo-Luo, arXiv:2609.18670)",
    "P106": "the T^1 case (Deng-Fan-Guo-Guo-Luo, arXiv:2609.18670)",
    "P112": "T^2 for p < 6 (Xie-Zhang, arXiv:2610.37423)",
    "P113": "loss removal for p > 2d/(d-4) (Pezzi, arXiv:2603.10927)",
    "P122": "unbounded orbits on the square torus (X. Chen, arXiv:2611.24906)",
    "P129": "odd powers >= 5, defocusing (Knezevitch, arXiv:2506.12582)",
    "P130": "the nonpersistence result (Tong-Li, arXiv:2610.22072)",
    "P151": "unbounded growth (X. Chen, arXiv:2611.24906)",
    "P153": "d = 3, 4 for NLS (Buck-Carballeira-Gómez-Serrano-Shi, arXiv:2609.23685) and real-valued NLW "
            "(Shao-Wei-Zhang, arXiv:2610.19757; Cadiot-Ionescu-Palasek, arXiv:2610.06678)",
    "P156": "Z^d with any non-constant analytic potential (Cao-Shi-Zhang, arXiv:2603.07180)",
    "P197": "sharp prime-field incidence bounds and exponent 49/38 (Sept-Nov 2026 preprints)",
    "P210": "the Besov / Triebel-Lizorkin ranges with p <= 2 (Arsénio, arXiv:2609.33876)",
    "P233": "P^3 in T^4 (Demeter, arXiv:2611.29806)",
    "P246": "Wu-Xiao, arXiv:2610.23836",
    "P264": "absolute-A results (Shkredov, arXiv:2603.14116; X. Zhang, arXiv:2605.02518)",
    "P329": "the Nelson-Nguyen conjecture up to sub-polylogarithmic factors (arXiv:2508.14234)",
    "P342": "non-malleable affine extractors (Li-Zhong, arXiv:2610.02407)",
    "P405": "the positive answers for cubes and balls (Sept 2026 preprints)",
    "P408": "q = 2 (three Sept 2026 preprints) and q = 1 (Kosz-Niksiński-Wróbel, arXiv:2604.15844)",
    "P423": "non-uniqueness for vorticity in all L^p, p < infinity (Choi, arXiv:2610.37653; Hou-Qin-Song-Zhang, "
            "arXiv:2610.40553)",
}

WORKER = {
    "P148": "the final two-line embedding deduction for (n, p) = (3, 4)",
    "P196": "the case N >= 2 (layer-cake argument from Nguyen, CRAS 355 (2017))",
    "P245": "the whole answer (elementary two-term counterexample)",
    "P283": "the deduction from the Landis counterexample to Bourgain-Klein's Q^{1+} question",
    "P397": "the two-line deduction from Peluse's theorem",
}

# Unrefereed sources. role: verdict / part / unclear / progress.
UNREFEREED = [
    # (source, date, claim, problems, role, dependence)
    ("M. Lewko, arXiv:2606.06669", "Jun 2026",
     "Sidon sets in groups of bounded torsion are finite unions of quasi-independent sets; answers Bourgain's "
     "(Z/4Z)^I question", ["P036", "P023"], "verdict",
     "P036 SOLVED and P023 PARTIALLY SOLVED rest on it"),
    ("F. Albiac, J. L. Ansorena, arXiv:2603.07324", "Mar 2026",
     "unconditional structure of Banach spaces with few operators (BCLT Problem 11.6)", ["P039", "P040"], "verdict",
     "P039 SOLVED rests on it; P040 in part"),
    ("M. Lewko, arXiv:2609.18491", "Sep 2026",
     "negative answers to Kolmogorov's rearrangement problem and Garsia's conjecture", ["P078"], "verdict",
     "SOLVED (negative) rests on it"),
    ("G. Qin, W. Zhan, arXiv:2608.01683", "Aug 2026",
     "smooth failure of boundary unique continuation for harmonic functions", ["P084"], "verdict",
     "SOLVED rests on it"),
    ("Z. Guo, R. Xiao, S. Zhang, arXiv:2610.26388", "Oct 2026",
     "pointwise convergence of bilinear ergodic averages for commuting transformations", ["P085"], "verdict",
     "SOLVED rests on it"),
    ("Manuscript \"Local smoothing for the Euclidean wave equation\" (dated 25 Oct 2026; not on arXiv; issued "
     "without individual authors)", "Oct 2026",
     "Sogge's local smoothing conjecture in all dimensions, with the Kakeya and Nikodym maximal conjectures, "
     "global Fourier extension and Bochner-Riesz as consequences", ["P091", "P093", "P100", "P254", "P094", "P343"],
     "verdict",
     "P091 (Cor. 9.1; the R^3 set case is Wang-Zahl), P093 ((9.7)), P100 (Cor. 9.3), P254 (Thm 10.1) rest on it; "
     "P094 and P343 rest on it through Temur"),
    ("F. Temur, arXiv:2611.07085", "Nov 2026",
     "square function estimates for cones in all dimensions and for elliptic quadrics, conditional on the "
     "October 2026 manuscripts", ["P094", "P343"], "verdict", "SOLVED rests on it"),
    ("B. Bedert, arXiv:2502.08624", "Feb 2025",
     "every set of n integers has a sum-free subset of size n/3 + c log log n (no journal version found)",
     ["P134"], "verdict", "SOLVED rests on it"),
    ("B. Kwak, S. Kwon, arXiv:2602.21968", "Feb 2026",
     "universal bound on the blow-up rate for focusing mass-critical NLS", ["P154"], "verdict",
     "SOLVED rests on it"),
    ("C. Zhang, arXiv:2610.35882", "Sep 2026",
     "counterexample to a Bourgain-Brezis sum-space estimate", ["P167"], "verdict",
     "SOLVED (negative) rests on it"),
    ("L. Li, S. Liu, L. Zhang, arXiv:2609.30209", "Sep 2026",
     "localization near the edge for the lattice Anderson-Bernoulli model in general dimension", ["P184"],
     "verdict", "SOLVED rests on it"),
    ("D. Martino, K. Mazowiecka, A. Schikorra, arXiv:2606.15713; X. Dou, Z. Jin, arXiv:2605.24626",
     "May-Jun 2026", "minimizing W^{s,1/s} maps between circles; degenerate constants in degree inequalities",
     ["P196"], "verdict", "SOLVED rests on them for N = 1 (N >= 2 by the worker's argument)"),
    ("Z. Deng, arXiv:2609.22336", "Sep 2026",
     "irreducibility conjecture for Legendre polynomials", ["P247"], "verdict", "SOLVED rests on it"),
    ("F. Gonçalves, D. Radchenko, arXiv:2607.01458", "Jul 2026",
     "sharp lower bounds for sumsets in hypercubes", ["P253"], "verdict", "SOLVED rests on it"),
    ("R. L. Frank, P. Ivanisvili, arXiv:2608.00802", "Aug 2026",
     "counterexamples to the Landis conjecture in dimensions three and higher (one author is the project owner)",
     ["P283"], "verdict", "SOLVED (negative, d >= 3) rests on it plus the worker's deduction"),
    ("R. Drogin, arXiv:2508.05802, with H.-T. Yau, J. Yin, arXiv:2501.01718 and L. Erdős, V. Riabov, "
     "arXiv:2506.06441", "2025",
     "localization at the sharp scale W^2 and delocalization for 1D random band matrices", ["P309"], "verdict",
     "SOLVED rests on them"),
    ("F. Zheng, arXiv:2610.02509 (exposition of a September 2026 manuscript, not on arXiv)", "Oct 2026",
     "finite-time blowup of smooth, compactly supported 3D Euler data", ["P313"], "verdict",
     "SOLVED (negative) rests on it"),
    ("A. Cushman, C. Demeter, S. Wu, arXiv:2608.12316", "Aug 2026",
     "near-optimal three-fold additive energy for points on convex curves (J_3)", ["P346", "P363"], "verdict",
     "P346 SOLVED and P363 PARTIALLY SOLVED rest on it"),
    ("A. Anshu, S. Balasubramanian, J. Haferkamp, A. W. Harrow, X. Tan, arXiv:2609.01605; T. Baer, J. Haah, "
     "arXiv:2607.20919", "Jul-Sep 2026",
     "explicit expanders on SU(d) with a spectral gap uniform in d", ["P366"], "verdict", "SOLVED rests on them"),
    ("F. Gonçalves, J. P. Ferreira, M. Radziwiłł, arXiv:2610.14160; P. Wang, F. Zhang, Z. Zhu, arXiv:2610.29946",
     "Oct 2026", "Rudin's problem (two independent proofs)", ["P380"], "verdict", "SOLVED rests on them"),
    ("M. Mirek, T. Z. Szarek, B. Wróbel, arXiv:2609.24030", "Sep 2026",
     "dimension-free bounds for discrete maximal functions over cubes", ["P409", "P405"], "verdict",
     "P409 SOLVED rests on it; P405 cube part"),
    ("K. Jin, Q. Su, arXiv:2609.08433; M. Hormozi, J. Niksiński, B. Wróbel, arXiv:2609.10763; S.-C. Mao, "
     "arXiv:2609.10083", "Sep 2026",
     "dimension-free l^p bounds for the full discrete Euclidean-ball maximal function",
     ["P420", "P421", "P419", "P408", "P405"], "verdict",
     "P420, P421 SOLVED and P419 PARTIALLY SOLVED rest on them; P408 (q = 2) and P405 (balls) in part"),
    ("A. Hejna-Łyżwa, J. Kim, B. Langowski, M. Mirek, H. Song, J. Wright, arXiv:2607.18160", "Jul 2026",
     "multi-parameter discrete Radon averages", ["P427"], "verdict", "SOLVED rests on it"),
    ("J. Fornal, A. Fragkos, B. Krause, M. Lacey, H. Mousavi, Y.-C. Sun, arXiv:2601.10459; L. Becker, "
     "A. Jamneshan, C. Thiele, arXiv:2601.03999", "Jan 2026",
     "Wiener-Wintner theorem along the primes; quantitative polynomial Wiener-Wintner", ["P064"], "verdict",
     "PARTIALLY SOLVED (primes) rests on them"),
    ("E. Başakoğlu, Y. Wang, arXiv:2510.03211; B. Liu, X. Zheng, arXiv:2604.00403", "Oct 2025 / Apr 2026",
     "epsilon-removal for hyperbolic Schrödinger Strichartz estimates; full-range estimates on general tori",
     ["P355"], "verdict", "PARTIALLY SOLVED rests on them"),
    ("G. Xie, C. Zhang, arXiv:2610.37423", "Oct 2026",
     "toral eigenfunction bounds on T^2 for p < 6; J_k bounds for k >= 4", ["P363", "P112"], "verdict",
     "contributes to P363 (with Cushman-Demeter-Wu); P112 in part"),
    ("Note \"Triangles in sets of positive upper density in the plane\" (attributed to P. Durcik, dated "
     "10 Nov 2026; not on arXiv; declares machine generation; has a machine-checked formal proof)", "Nov 2026",
     "every planar set of positive upper density contains all large dilates of any triangle", ["P050"],
     "verdict", "PARTIALLY SOLVED rests on it"),
    ("X. Hu, arXiv:2612.02554", "Dec 2026",
     "sine-sum lower bound N^{4/7-o(1)}", ["P020"], "verdict", "PARTIALLY SOLVED rests on it"),
    ("T. F. Bloom, W. Sawin, C. Schildkraut, D. Zhelezov, arXiv:2605.28781", "May 2026",
     "the sum-product conjecture is false over R; the conjectured F_p form is false", ["P169", "P175"], "verdict",
     "P169 PARTIALLY SOLVED rests on it; P175 stays STILL OPEN (over Z)"),
    ("C. Miao, R. Xie, arXiv:2609.35190; M. Lewko, arXiv:2609.27023", "Sep 2026",
     "sharp Szemerédi-Trotter theorems over prime fields", ["P169", "P197", "P252"], "verdict",
     "P169 bounds; P197 in part; P252 only through a worker's deduction (literature STILL OPEN)"),
    ("C. Kümmerle, D. G. Mixon, arXiv:2611.14475", "Nov 2026",
     "explicit RIP matrices with k = m^{2/3-o(1)}", ["P251"], "verdict", "PARTIALLY SOLVED rests on it"),
    ("Y. Jing, S. Wu, arXiv:2608.14467", "Aug 2026",
     "additive energy of points on algebraic surfaces; answers Bourgain-Demeter's S^2 question",
     ["P324", "P345"], "verdict", "PARTIALLY SOLVED rests on it (both)"),
    ("B. Bedert, arXiv:2509.05260; Z. Jin, A. Milojević, I. Tomon, S. Zhang, arXiv:2509.03490", "Sep 2025",
     "polynomial lower bounds for Chowla's cosine problem (two independent proofs)", ["P056"], "verdict",
     "PARTIALLY SOLVED rests on them"),
    ("B. Bringmann, G. Staffilani, arXiv:2505.22478", "May 2025",
     "invariance of the Gibbs measure for the defocusing quintic NLS on the line", ["P165"], "verdict",
     "PARTIALLY SOLVED rests on it"),
    ("J. Goodman, F. Hernández, D. Spector, arXiv:2606.12891", "Jun 2026",
     "optimal Lorentz estimates for div-curl on compact manifolds, including the 3-torus", ["P211"], "verdict",
     "SOLVED rests on it (the Euclidean analogue is Hernandez-Spector, arXiv:2008.05639)"),
    ("Preprint \"Counterexamples to the duality conjecture for metric entropy\" (dated 24 Sep 2026; not on arXiv)",
     "Sep 2026", "disproves Pietsch's duality conjecture for metric entropy", ["P079", "P081"], "unclear",
     "verdict UNCLEAR until the preprint is verified"),
    ("C. Lin, Y.-D. Liu, G. Xiong, arXiv:2608.05621", "Aug 2026",
     "generalized Busemann-Petty problem for subspace dimensions 2 and 3", ["P144"], "unclear",
     "verdict UNCLEAR until the preprint is verified"),
    # claimed components of verdicts that stand on refereed work
    ("N. Mora Cuellar, A. Iosevich, N. Kulkarni, I. Rojas Aravena, A. Yavicoli, arXiv:2607.03584; geometric "
     "case: a release dated 2026-10-06 (not on arXiv), exposition A. Iosevich, A. Yavicoli, arXiv:2611.02454",
     "Jul-Nov 2026", "{ar^n}+A is never measure universal; the geometric-sequence case", ["P058"], "part",
     "component of PARTIALLY SOLVED"),
    ("Y. Deng, C. Fan, S. Guo, Z. Guo, Y. Luo, arXiv:2609.18670", "Sep 2026",
     "sharp Strichartz estimates on T^1 for 2 < p < 6", ["P106", "P105"], "part", "component of PARTIALLY SOLVED"),
    ("X. Chen, arXiv:2611.24906", "Nov 2026",
     "infinite cascades for cubic defocusing NLS on the square torus", ["P151", "P122"], "part",
     "component of PARTIALLY SOLVED"),
    ("X. Wu, X. Xiao, arXiv:2610.23836", "Oct 2026",
     "uniform restriction lower bounds and nongeodesic common nodal curves", ["P246"], "part",
     "component of PARTIALLY SOLVED"),
    ("I. D. Shkredov, arXiv:2603.14116; X. Zhang, arXiv:2605.02518", "Mar-May 2026",
     "Zaremba with an absolute constant for prime (and squarefree) denominators", ["P264"], "part",
     "component of PARTIALLY SOLVED"),
    ("D. Kosz, J. Niksiński, B. Wróbel, arXiv:2604.15844", "Apr 2026",
     "dimension-free estimates for discrete maximal functions over cross-polytopes (q = 1)", ["P408"], "part",
     "component of PARTIALLY SOLVED"),
    ("S. Kittle, C. Kogler, arXiv:2611.17277", "Nov 2026",
     "explicit non-Garsia Bernoulli convolutions with continuous density", ["P087"], "part",
     "component of PARTIALLY SOLVED"),
    ("D. Pezzi, arXiv:2603.10927", "Mar 2026",
     "sharp torus eigenfunction bounds for large p (loss removed for p > 2d/(d-4))", ["P113"], "part",
     "component of PARTIALLY SOLVED"),
    ("A. Knezevitch, arXiv:2506.12582", "Jun 2025",
     "quasi-invariance of Gaussian measures for odd powers >= 5 (defocusing)", ["P129"], "part",
     "component of PARTIALLY SOLVED"),
    ("Z. Tong, Y. Li, arXiv:2610.22072", "Oct 2026",
     "nonpersistence of full-dimensional tori with polynomially decaying actions", ["P130"], "part",
     "component of PARTIALLY SOLVED"),
    ("K. Buck, A. Carballeira, J. Gómez-Serrano, J. Shi, arXiv:2609.23685; F. Shao, D. Wei, Z. Zhang, "
     "arXiv:2610.19757; M. Cadiot, A. D. Ionescu, S. Palasek, arXiv:2610.06678", "Sep-Oct 2026",
     "blow-up for energy-supercritical defocusing NLS (d = 3, 4, 5; computer-assisted) and real-valued NLW",
     ["P153"], "part", "components of SOLVED (negative), which stands on Merle-Raphaël-Rodnianski-Szeftel"),
    ("H. Cao, Y. Shi, Z. Zhang, arXiv:2603.07180", "Mar 2026",
     "Hölder IDS for quasi-periodic operators on Z^d with any non-constant analytic potential (perturbative)",
     ["P156"], "part", "component of PARTIALLY SOLVED"),
    ("Le Quang-Ham, arXiv:2609.33327; Yao Zhi, arXiv:2611.24034", "Sep-Nov 2026",
     "prime-field Zarankiewicz / incidence bounds; exponent 49/38 for shifted products", ["P197"], "part",
     "component of PARTIALLY SOLVED"),
    ("D. Arsénio, arXiv:2609.33876", "Sep 2026",
     "Bourgain-Brezis selection maps in critical Besov and Triebel-Lizorkin spaces (p <= 2)", ["P210"], "part",
     "component of PARTIALLY SOLVED"),
    ("C. Demeter, arXiv:2611.29806", "Nov 2026",
     "uniform L^2 restriction of T^4 eigenfunctions to the paraboloid P^3", ["P233"], "part",
     "component of PARTIALLY SOLVED"),
    ("S. Chenakkod, M. Dereziński, X. Dong, arXiv:2508.14234", "Aug 2025",
     "Nelson-Nguyen conjecture up to sub-polylogarithmic factors", ["P329"], "part",
     "component of PARTIALLY SOLVED"),
    ("X. Li, Y. Zhong, arXiv:2610.02407", "Oct 2026",
     "non-malleable affine extractors for every constant entropy rate", ["P342"], "part",
     "component of PARTIALLY SOLVED"),
    ("H. Choi, arXiv:2610.37653; T. Y. Hou, X. Qin, P. Song, W. Zhang, arXiv:2610.40553, 2610.40552", "Oct 2026",
     "non-uniqueness for 2D Euler with vorticity in all L^p, p < infinity (2610.37653, 2610.40553); "
     "uniqueness/non-uniqueness dichotomy (2610.40552)",
     ["P423"], "part",
     "component of PARTIALLY SOLVED; revised 22 December 2026: SOLVED (claimed; negative, dimension 2)"),
    # claimed progress on problems that stay STILL OPEN
    ("S. Chen, Y. Li, D. Xi, Z.-F. Xu, arXiv:2605.09334", "May 2026",
     "the Mahler conjecture in three dimensions", ["P061"], "progress", "P061 stays STILL OPEN (n >= 4)"),
    ("O. Friedland, A. Naor, P. Youssef, arXiv:2608.21112; O. Friedland, arXiv:2608.17743", "Aug 2026",
     "Banach-Mazur radius of l_inf^n: n^{5/8}(log n)^{-1/8} <~ R(n) <~ n^{2/3}", ["P070"], "progress",
     "P070 stays STILL OPEN"),
    ("D. Spector, C. B. Stockdale, arXiv:2609.05377", "Sep 2026",
     "weak-type (1,1) constant of the Hardy-Littlewood maximal function is O(sqrt(n) log n)", ["P418"],
     "progress", "P418 stays STILL OPEN"),
    ("S. Brazitikos, C. Pandis, arXiv:2608.07216; P. Bizeul, B. Klartag, arXiv:2510.20511; P. Bizeul, "
     "arXiv:2607.29458; Hmadi-Liakopoulos, arXiv:2608.10853", "2025-2026",
     "isotropic M-bounds, which give a polylog upper bound by the worker's combination", ["P067"], "progress",
     "P067 PARTIALLY SOLVED stands on the refereed lower bound (Gluskin-Milman 2004)"),
]

OLDER_PREPRINTS = [
    ("P052", "Q. Guan, arXiv:2412.09075, and B. Klartag, J. Lehec, arXiv:2412.15044 (Dec 2024)",
     "an independent alternative proof exists (P. Bizeul, arXiv:2501.06854)"),
    ("P228", "A. Mudgal, arXiv:2411.10404 (Nov 2024)",
     "builds on the refereed weak polynomial Freiman-Ruzsa theorem (Gowers-Green-Manners-Tao, Ann. Math. 2025)"),
    ("P278", "J. Chaika, D. Robertson, arXiv:2411.08180 (Nov 2024)",
     "confirmed by V. V. Ryzhikov, arXiv:2607.11852v2 (2026)"),
]

CORRECTIONS = [
    ("P070", "ZB-005", "BG",
     "The catalog's \"upper bound n^{5/9} log^C n (Youssef, 2014)\" is wrong: Youssef (Mathematika 60 (2014), "
     "arXiv:1206.0654) proves (2n)^{5/6}. Current bounds are n^{5/8}(log n)^{-1/8} <~ R(n) <~ n^{2/3} (2026 "
     "preprints). The catalog's SOLVED becomes STILL OPEN."),
    ("P074", "ZB-012", "BG",
     "The catalog's OPEN (log factor for n = 3, 4) is out of date: SOLVED by Siegel, Constr. Approx. 62 (2025), "
     "arXiv:2307.15285."),
    ("P099", "ZB-026", "BG",
     "Papadimitrakis's 1992 counterexample in dimensions 5-6 perturbs a cylinder-type body, not the ball, so the "
     "local formulation (1.11) is not literally covered by it. Verdict: SOLVED (global; local caveat)."),
    ("P058", "MEM-020", "BG",
     "arXiv:2001.02395 (\"A proof of the Erdős similarity conjecture\") was withdrawn by its authors (gap in "
     "Proposition 3.3) and must not be cited as a solution."),
    ("P127", "ZB-056", "NT1, deep status",
     "The roots-of-unity case E_n (b_0(E_n) ~ log n), which the catalog proposed as a new special case and a "
     "target, was already proved by Yu. Vymenets, Algebra i Analiz 7:4 (1995) 123-156, Theorem 2."),
    ("P161", "ZC-007", "PDE",
     "The cataloger's SOLVED is not supported. Van Schaftingen's elementary proofs concern the div-free L^1 "
     "estimates, not the dual (L^inf selection) statement; Bourgain-Brezis state three times (CRAS 2002, JAMS "
     "2003, JEMS 2007) that they have no direct proof. Verdict: STILL OPEN."),
    ("P283", "AX1-065", "NT1",
     "The catalog's PARTIAL (real Landis conjecture in the plane) is superseded: Frank-Ivanisvili, "
     "arXiv:2608.00802 (unrefereed), construct real-potential solutions decaying like exp(-c|x|^{4/3}) in d >= 3, "
     "which (worker's deduction) makes the exponent 4/3 sharp for real potentials and answers the Q^{1+} question "
     "negatively; the remark \"there are no counterexamples for real potentials\" is no longer true."),
    ("P416", "AX3-061", "NT2, deep status",
     "Exponent 0 for log d(q) is already in the literature, missed by Bourgain-Demeter and later papers: "
     "Konyagin-Steger, Math. Notes 55 (1994), Theorem 1, and Letendre, arXiv:1810.11436, Cor. 2.8. The catalog's "
     "UNCLEAR becomes PARTIALLY SOLVED."),
    ("P374, P406, P407", "AX3-011, AX3-051, AX3-052", "NT2, OTHER",
     "These rest on Bourgain-Watt, arXiv:1709.04340, withdrawn in v2 (16 Jul 2023): \"Theorems 1, 2 and 3 lose "
     "their status as theorems\". The catalog already notes the withdrawal; the batches confirm STILL OPEN for "
     "all three (the questions are moot as stated) and that recent papers still use 1273/4053 from "
     "arXiv:1505.04161."),
    ("P194", "ZC-013", "HA",
     "Citation refinement: the all-dimensions answer with the exact estimates is P. Mironescu, \"Lifting of "
     "S^1-valued maps in sums of Sobolev spaces\", HAL hal-00747663 (2008); the catalog cites the related C. R. "
     "Math. note (346 (2008)). Verdict unchanged (SOLVED)."),
    ("P076", "ZB-017", "BG",
     "Duplicate of P018 (ZA-014): both are the finite-dimensional P_lambda problem (Bourgain restates the 1982 "
     "question in 1989). Both rows are kept; both are STILL OPEN."),
    ("P368, P372", "AX3-006, E2-2f, E2-NoteRS", "HA, OTHER, status_early",
     "Overlapping rows: the catalog quote for P368 contains both Problem 10.2 (E2-2f, SOLVED by Pisier, Math. "
     "Res. Lett. 24 (2017)) and the \"Note added\" question (E2-NoteRS), which is also catalogued as P372 (STILL "
     "OPEN). HA's verdict for P368 is therefore PARTIALLY SOLVED; status_early.md has E2-2f SOLVED."),
    ("P420", "AX3-066", "OTHER",
     "Correction to the source paper, not to the catalog: the worker's check finds BMSW's decay estimate (eq:121) "
     "false at the parity frequency xi = (1/2, ..., 1/2) (needs audit). The goal it served is reached by the "
     "Sept 2026 ball preprints."),
]

WITHDRAWN = [
    ("arXiv:2001.02395", "\"A proof of the Erdős similarity conjecture\"; withdrawn (gap in Proposition 3.3)",
     ["P058"]),
    ("arXiv:1709.04340", "Bourgain-Watt; v2 (16 Jul 2023): Propositions 2 and 3 have a gap, Theorems 1-3 lose "
     "their status", ["P374", "P406", "P407"]),
    ("arXiv:2107.09991", "Oganesyan, claimed disproof of the Cilleruelo-Granville conjecture; withdrawn in v2 "
     "(22 Aug 2021, \"a mistake in Lemma 2\")", ["P231", "P232"]),
    ("arXiv:2605.02480", "Le Balc'h-Yu; v3 (Sep 2026) withdraws the claimed result with a potential",
     ["P301"]),
]

NOTES = [
    "BG writes UNCLEAR for P079, P081 and P144, where an unrefereed preprint claims an answer that has not been "
    "verified; other batches write SOLVED (claimed) in comparable situations. The verdicts are kept as written "
    "and tagged [claimed answer].",
    "P369 is Bourgain–Lewko Problem 10.3 (AX3-007, E2-Ave), the problem attacked in targets/sidon-ave; AX3-008 "
    "(E2-Decomp) is P370.",
    "P212 and P213 (Bourgain–Brezis Open Problems 3 and 4) share targets/bb-singular.",
]
