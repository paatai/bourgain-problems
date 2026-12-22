# Sheet updates of 22 December 2026, second round, list A

Text-only updates to 32 problem sheets, to 13 entries of `source/OPEN_STATUS.md` (with the same text in `source/catalog/status_*.md`), and to the P337 lines of `problems.yaml` and `recorded_results.yaml`. No status label and no disk colour changes. Every changed sheet was compiled with pdflatex into its own folder.

How a change is marked on a sheet: the verdict of 5 December 2026 stays on the verdict line. A sheet with new evidence has "evidence updated on 22 December 2026", a sheet on which a wrong statement was corrected has "evidence corrected on 22 December 2026" (P018, P024, P034, P076, P113, P121, P128, P168, P181, P318, P401). P040 and P049 keep the mark of the first round. Titles, author lines and dates are unchanged.

Second reading: each source was read again at the cited place before it was put on a sheet. Where the original could not be read, the sheet names the text that was read instead, and the column "source" repeats it. "X2" is `source/hunt-2026-12-20/lit/X2.md`, entry of the same problem. Remarks marked "ours, unaudited" were checked by me, but not audited.

## Change table

### Corrections of wrong statements

| id | file | old text (short) | new text (short) | source | status change |
| --- | --- | --- | --- | --- | --- |
| P024 | `problems/p024-worst-hilbert-transform-bound-dimension-d/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | Lower bound for the worst Hilbert-transform constant only of order log d (Lorist-van Neerven); "Our progress" presented the bound c d^{1/3} for this constant as an improvement. | The bound c d^{1/3} for the Hilbert transform is Bourgain's theorem of 1983 (Orsay 83-01, exposé 3, pp. III.1-III.2). "Our progress" says so; its result on S(d) and the UMD constant stay. Added: the same construction gives S(d) >= c d^{1/3} (remark, ours, unaudited); Fishelson-Mohri, Theorems 3.4 and E.5 (unrefereed, AI-assisted); Alon-Lee-Shraibman-Vempala, STOC 2013; Qiu's thesis, Proposition 2.31 and Question 2.50. | X2; scan of the exposé; arXiv:2610.07740v2; STOC paper; thesis. Not read: Bourgain, Math. Nachr. 119 (1984), as stated on the sheet | none (OPEN) |
| P168 | `problems/p168-which-spaces-x-w-d-x-bmo-admit-f-r-j-y-j-y-j-l-x/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | "The weak form (Y_j in L^∞) holds for all of BMO by the Fefferman-Stein decomposition." | It does not: the decomposition has an extra bounded term Y_0, which cannot be dropped for BMO (Uchiyama 1982, Theorem 1 and Remark 1.2, after Janson 1977). Remark (ours, unaudited): F(x) = h(x_1) shows it on the torus for every X that contains all continuous functions. Added: Liu-Xiao 2021, Theorem 4.4 (description by duality); Curcă 2026, Theorem 2 (unrefereed). | X2; Bourgain-Brezis, p. 395; Uchiyama; Janson; arXiv:1904.03994v2; arXiv:2604.23158v1 | none (PARTIALLY SOLVED) |
| P113 | `problems/p113-bourgain-s-discrete-restriction-conjecture-t-n-n/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_OTHER.md` | "loss removed for p > 2d/(d-4), d >= 5 (D. Pezzi, arXiv:2603.10927, 2026 ...)". | The first result without loss is Cook-Hughes-Palsson, Proc. Edinburgh Math. Soc. 66 (2023), Theorem 1: p > 2 + 192/(n-4) for the sphere, and p > 2n/(n-4) with the better error bound of their Section 1.1 (our reading; the text says p > 2 + 8/(n-3)). Pezzi's Theorem 1.2 (unrefereed) has the same range and does not cite them. | X2; the journal article (its numbers differ from arXiv:2004.02301v1); arXiv:2603.10927v2 | none (PARTIALLY SOLVED (part claimed)) |
| P318 | `problems/p318-faber-krahn-type-improvements-nodal-counts-rando/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_PDE.md` | "No rigorous Faber-Krahn-type upper bound approaching the Bogomolny-Schmit prediction 0.0624 was found." | A rigorous bound far below Pleijel's constant is known: the limit is at most 1/(√2 π) = 0.2251 for the random plane wave (Swerling 1962, by the Kac-Rice formula). It is the bound of Krishnapur that Bourgain mentions (factor 3.604). New "What remains". | X2; Beliaev-McAuley-Muirhead 2020, Proposition 1.15. Swerling only as quoted there | none (OPEN) |
| P401 | `problems/p401-resonances-near-re-s-generic-finite-area-surface/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_PDE.md` | "No sharp result for generic surfaces was found." | On average more is known: the sum of 1/2 - Re s over the resonances up to height T is (κ/2π) T log T + O(T) (Selberg; Kelmer 2015, Theorem 3); for generic conformal perturbations all but o(T^2) resonances are within ε of the critical line (Dyatlov 2012, with Colin de Verdière 1983, Théorème 7). Remark (ours, unaudited) on the average distance. What remains: single resonances. | X2; arXiv:1402.4780; arXiv:1109.3338; Ann. Inst. Fourier 33. Selberg only through Kelmer | none (OPEN) |
| P128 | `problems/p128-structure-uniqueness-classes-u-s/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_NT1.md` | Quotation "the known necessary condition for E ∈ U (m(E) = 0)". | "... for E ∉ U (m(E) = 0)", from the image of the printed page (GAFA 5 (1995), p. 533); the stroke was lost in the scan. Added: every Beurling-Carleson set is a non-uniqueness set (Vymenets 1995, pp. 119-120, after Carleson 1952), so the gap is smaller than the quotation says. | X2; page image; Vymenets. Carleson only through Vymenets | none (OPEN) |
| P034 | `problems/p034-pigno-saeki-problem-b0-forces-sidon/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | A search snippet on a "curious characterization" by Pigno and Saeki as evidence; "no recent explicit statement was found; open by default." | The question stands in Pigno-Saeki, Math. Z. 141 (1975), pp. 90-91, and in Graham-McGehee, Chapter 13. The snippet concerns another paper and another class of sets. Most recent source: Ramsey, Colloq. Math. 70 (1996), remark after Proposition 5. | X2; the three texts | none (OPEN) |
| P181 | `problems/p181-h-bound-abs-u-eps-up-boundary-ihes-op/problem.tex` | "... the O(1) lower bounds and the constant term are new." Sandier 2001 was credited only with the upper bounds. | On strictly convex smooth domains and for Sandier's data (Definition 0.3) the O(1) lower bound is his Theorem 0.4 (proof: Theorem 3.4, for a unique minimal connection). What is still new is listed: the inequality for \|u\|, other phases, solids of revolution that are not strictly convex, the positive answers to OP 4, the constant term. Remark (ours, unaudited): OP 4 holds for his data with any number of singular points if the minimal connection is unique. | X2, deduction (ii); Sandier, Indiana Univ. Math. J. 50 (2001), Sections 0 and 3 | none (PARTIALLY SOLVED) |
| P018 | `problems/p018-finite-dim-p-spaces-uniformly-close-l-d/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | "Known only for small λ"; What remains: "the whole question for λ bounded away from 1." | True for small λ only if all spaces are meant. For every λ the answer is positive for spaces with a good unconditional basis (Lindenstrauss-Pełczyński 1968; Schütt 1982 for symmetric spaces), and every P_λ-space has a proportional subspace close to ℓ_∞^m (Bourgain). What remains: spaces without a good unconditional basis. | X2; Tomczak-Jaegermann, Banach-Mazur Distances (1989), Problem 33.1, Theorems 33.5 and 33.7, Corollary 31.8 | none (OPEN (famous)) |
| P076 | `problems/p076-finite-dimensional-p-problem/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | What remains: "everything beyond λ near 1." | The same correction as for P018, with a pointer to P018. | as for P018 | none (OPEN (famous; = P018)) |
| P121 | `problems/p121-cone-multipliers-which-surfaces-l-p-p/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | The phenomenon was described as L^p bounds for the Fourier transform of μ∗μ "away from the surface". | The cut-off ρ must multiply μ∗μ before the transform is taken (our reading, with the reason). Added: Bejenaru, IMRN 2017, Theorem 1.1, a sufficient condition for general hypersurfaces. A characterization of all surfaces was not found. Only X2 was used. | X2; arXiv:1601.01000 | none (UNCLEAR (programmatic)) |

### Additions

| id | file | old text (short) | new text (short) | source | status change |
| --- | --- | --- | --- | --- | --- |
| P087 | `problems/p087-absolute-continuity-bernoulli-convolutions/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | What remains: "whether Pisot reciprocals are the only singular parameters, and whether every rational ξ in (1/2, 1) gives an absolutely continuous measure." | Both have answers in unrefereed preprints of Cheng-Fang-Ma-Zhang (claimed; some help of ChatGPT declared): the reciprocals of the two quartic Salem numbers in (1, 2) are singular parameters (arXiv:2610.12072v2, Theorem 1.1); every rational ξ in (1/2, 1) gives an absolutely continuous measure (arXiv:2612.33422v1, Corollary C). Also Jiang-Xi, arXiv:2612.30267v1, Corollary 3.4 (claimed), and the older parameters of Wintner and Garsia. What remains: a characterization of the singular parameters, for example Salem numbers of degree at least 6. | X2; the three preprints. Wintner and Garsia as quoted in Varjú's survey, arXiv:1608.04210 | none (PARTIALLY SOLVED (part claimed)) |
| P041 | `problems/p041-k-e-needed-log-n-k-q-n/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | A remark of ours called the bound without K(E) a form of Pisier's dichotomy problem; most recent source 2020. | It is Conjecture 5 of Pisier's seminar talk of 1981 (exposé V, p. V.5), which he states to be true for q = 2; for q > 2 he has the loss (log n)^q (Théorème 6). What remains: q > 2 only. Most recent source for the cotype form: Pisier, Israel J. Math. 203 (2014), Section 6. | X2 (deduction part left out, batch audit); page images of the exposé; arXiv:1212.2053 | none (OPEN) |
| P049 | `problems/p049-improving-n-log-n-covering-estimate-weak-convex/problem.tex` | No mention of a barrier. | Naor-Tao 2010, Theorem 1.4: n log n is optimal for some Ahlfors-David regular groups, so the geometry of R^n has to be used. Aldaz 2017, after Theorem 4.4, says the same about the selection argument. | X2; arXiv:0912.1140; arXiv:1605.05596v2 | none (OPEN) |
| P063 | `problems/p063-nonlinear-roth-real-line-which-maps/problem.tex`; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | Results listed only for polynomials and "non-flat" curves; the real-analytic case credited to Christ-Zhou and Hsu-Lin. | Joly-Métivier-Rauch, Ann. of Math. 142 (1995), had compactness for smooth maps with nonzero web curvature. Remark (ours, unaudited): it gives compactness for smooth α with α' not in {0, 1} and κ' ≠ 0 almost everywhere, and the real-analytic case. What remains: smooth α with κ' = 0 on a set of positive measure. | X2; the announcement (Séminaire EDP 1993-94, exposé III, Théorème 4.1); Christ, arXiv:2007.12753v2, footnote 4. The Annals paper itself could not be read, as stated on the sheet | none (PARTIALLY SOLVED) |
| P021 | `problems/p021-complemented-subspaces-h-l-h/problem.tex` | No result on finite-dimensional subspaces. | Bourgain, Acta Math. 152 (1984), Theorem 5.1 (p. 40): a complemented n-dimensional subspace of H^∞ contains ℓ_∞^m with m >= δn, uniformly. Nothing was found on the distance of the whole subspace to ℓ_∞^n. | X2; the article | none (OPEN) |
| P069 | `problems/p069-isometric-fixed-points-projection-body-map/problem.tex` | "Polytopes: Weil (1971)" without a statement; most recent source an L_p variant. | Weil's theorem stated; Saroglou-Zvavitch 2017, Theorem 1.1 and introduction; most recent sources for Π²K = cK: Milman-Shabelman-Yehudayoff, Invent. Math. 241 (2025), end of the paper, and Problem 1.44 of the AIM list. | X2 (deduction part left out, batch audit); arXiv:1511.03381; arXiv:2408.08171v4; AIM list. Weil as quoted by Saroglou and Zvavitch | none (OPEN) |
| P059 | `problems/p059-dichotomy-conjecture-restriction-algebras/problem.tex` | Only Kahane-Katznelson 2007; no "What remains"; a source of "unclear provenance" mentioned. | Bourgain, LNM 1267 (1987), Proposition 3: for groups of bounded order a set that is not a set of analyticity has large dissociated subsets (exponent δ). New "What remains". Most recent source: B. Green, "100 open problems", Problem 96 (version of 30 January 2026). | X2; LNM 1267, pp. 151-152 (proof not read, as stated on the sheet); Green's list | none (OPEN) |
| P089 | `problems/p089-riesz-raikov-e-theorem-non-algebraic-theta/problem.tex` | The question was presented as Bourgain's; most recent source 2012. | It is older: Kac-Salem-Zygmund, Trans. AMS 63 (1948), ask it for every real θ > 1 and f in L², and prove it for every θ > 1 if ∫\|f - s_n\|² = O((log n)^{-σ}) for some σ > 0. For general f in L² and transcendental θ it is open. Most recent source: Bergelson-Son, arXiv:2612.21300v1, Remark 5.2 (unrefereed). | X2; text of the 1948 article, pp. 235-236; the preprint | none (PARTIALLY SOLVED) |
| P090 | `problems/p090-general-conditions-l2-maximal-inequalities-multi/problem.tex` | Only general frameworks (entropy criterion of 1988, variational methods). | For one class there is a complete criterion: convolution powers of a probability measure on T, Conze-Lin 2013, Theorem 3.6. Only X2 was used. | X2; the article | none (UNCLEAR) |
| P031 | `problems/p031-local-structure-several-variable-analytic-algebr/problem.tex` | Three papers of Bourgain missing from the list. | Added: Trans. AMS 286 (1984), Section 6, Remark 3 (p-integral against p-summing norms: true for A(D) and H^∞(D), false for A(D²)); Proc. AMS 93 (1985) (false for the ball algebras); Israel J. Math. 68 (1989) (homogeneous polynomials on B_2 uniformly isomorphic to ℓ_∞^{N+1}; the ball algebra has a basis). | X2; the articles; the last one in the preprint IHES/M/89/40, as stated on the sheet | none (PARTIALLY SOLVED (vague programme)) |
| P040 | `problems/p040-bclt-memoir-open-problems/problem.tex` | What remains: §11 not read, no single problem named. | One open problem of the Memoir is named: the list of the spaces of genus 2, open in 1999 (Casazza-Lammers, Illinois J. Math. 43 (1999), introduction and Appendix). It was not checked whether it stands in §11. | X2; arXiv:math/9804065 | none (PARTIALLY SOLVED (part claimed)) |
| P219 | `problems/p219-bourgain-clozel-kahane-sign-uncertainty-constant/problem.tex` | Under "Previous results" only bounds for d <= 12. | With B_d = A_+(d)²: Edwin 2026, Theorem 1.4 (B_d >= d/(4π), d >= 5); Lee, arXiv:2608.15415v2, Theorem 1.1 (B_d <= 2⌊d/16⌋ + 2 for 4 \| d; unrefereed); Lee's thesis, Theorem 9.0.2 (lower bounds for d ≡ 4 mod 8, d <= 10000); B_d/d → 1/π² claimed in "Ten Advances ...", OpenAI 2026 (AI-produced), Chapter 1, Theorem 1.2. | X2; arXiv:2505.15994; arXiv:2608.15415v2; the thesis; the OpenAI text | none (PARTIALLY SOLVED) |
| P037 | `problems/p037-subspaces-l-n-dim-log-n-contain-l-k-uniformly/problem.tex` | Most recent source: Schechtman-Tomczak-Jaegermann 2020. | Added for the equivalent form with cotype: Pisier, Israel J. Math. 203 (2014), Section 6. | X2; arXiv:1212.2053 | none (OPEN) |
| P317 | `problems/p317-optimal-pleijel-constant-pi-polterovich/problem.tex` | No special cases. | The bound 2/π is known for the disk and for circular sectors of angle π/m (Bobkov 2018, Theorems 1.3 and 1.4; value 0.4613...) and for convex polygons and eigenfunctions with straight nodal lines (Li, arXiv:2611.27968v1, Corollary 6.6; unrefereed, AI-assisted; classical inequalities are enough here). New "What remains". | X2; arXiv:1802.04357; arXiv:2611.27968v1 | none (OPEN) |
| P306 | `problems/p306-deterministic-random-wave-model-beyond-tori/problem.tex` | Only results on T², on R^m, on evolved Lagrangian states, and weak versions. | Enciso-García-Ruiz-Peralta-Salas, arXiv:2502.01291v1, Lemmas A.17 and A.18 (square, by reflection a flat torus; unrefereed); Humphries-Khan 2020, Theorem 1.9 (fourth moment of dihedral Maaß newforms). New "What remains": closed manifolds that are not flat tori. | X2; both texts | none (OPEN) |
| P307 | `problems/p307-bogomolny-schmit-value-nodal-domain-constant/problem.tex` | No rigorous bounds. | For the random plane wave: at least 1.39·10^{-4} (Ingremeau-Rivera 2019, Theorem 1.1) and at most 0.2251 (as for P318). | X2; arXiv:1803.02228; arXiv:1807.10209 | none (OPEN) |
| P300 | `problems/p300-points-thin-strips-n-points-unit-square-o-every/problem.tex` | No link to the strip problem of Motzkin and Schmidt; most recent source 2024. | Bhowmick-Gottwald, arXiv:2612.09811v1 (unrefereed, AI help): the maximal number B(n) of points in a strip tends to infinity if and only if Φ_k(n) = o(1/n) for every fixed k >= 3 (Section 6.2), and B(n) >= 3 for large n (Theorem 1.2). Speciel, hexagon:2612.01543v1 (primarily AI-generated, not checked by us), claims the case k = 3; this does not decide the question. Most recent source: Ercan, hexagon:2612.02202v1, Section 10. | X2; the three preprints | none (OPEN) |
| P233 | `problems/p233-bourgain-rudnick-uniform-l-restriction-every-dim/problem.tex` | Higher dimensions: only "partial results" and Demeter's case in d = 4; What remains did not mention flat pieces. | Huang-Zhang 2021, Theorem 6 (upper bound for rational hyperplanes); Hezari-Rivière 2020, Corollary 2.2 of the arXiv version (both bounds along a subsequence of density one, nonzero principal curvatures). What remains is sharper: all eigenfunctions; flat pieces that are not rational. | X2; arXiv:1902.09019; arXiv:1801.07858. The number of the corollary in the journal was not seen | none (PARTIALLY SOLVED (part claimed)) |
| P246 | `problems/p246-bourgain-rudnick-fixed-hypersurface-infinitely-m/problem.tex` | Hyperbolic case missing. | Literature note only: Jung 2014, Section 1 (no nonzero eigenfunction vanishes on a horocycle or a geodesic circle); Judge-Mondal 2017, Theorem 1.1 (only finitely many totally geodesic hypersurfaces lie in nodal sets). They say nothing about the parallels of S². "Our progress" is unchanged. | X2; arXiv:1108.2335; arXiv:1601.05697 | none (PARTIALLY SOLVED (part claimed)) |
| P028 | `problems/p028-converse-bourgain-s-sign-sequence-theorem-sidon/problem.tex` | No mention of Kronecker-type sets. | Bibliographic addition only: Hare-Ramsey 2016, Theorems 2.2 and 2.5, and Graham-Hare 2008, Theorem 4.4. "These theorems do not decide the converse asked here." "Our progress" is unchanged. | X2; both articles in the published form | none (OPEN) |
| P178 | `problems/p178-bbm-ihes-open-problem-l-bound-jacobians/problem.tex` | No reference to Sandier's energy bounds. | Reference to Sandier 2001, Theorems 0.4, 0.5 and 3.4 (details on P181). Remark (ours, unaudited): for his data with any number of singular points, OP 1 has a positive answer if the minimal connection is unique. A stray HTML anchor at the end of the quotation was removed. | X2, deduction (iii), checked step by step (see below); Sandier, Section 3 and Appendix B | none (OPEN) |

### P337

The sheet was done in the first round. `problems.yaml`: `our_progress` is now the observation, called "observation, AI-produced, checked by a second reader, not audited". `recorded_results.yaml` has an entry for P337 (date 2026-12-20 21:08, the confirmation by the second reader in LOG.md). The red disk stays.

## Items not done

- P213: no change (decision of the coordinator; X2 now also says "no change").
- P304: X2 has no entry.
- P073 and P119: left out completely.
- P041 and P069: the deductions are left out until the result of the batch audit.
- P401: Bonthonneau, arXiv:1512.05794v2, Theorem 3, was left out, because the constant printed there does not agree with Selberg's formula (it seems too small by a factor 2).
- P246: Canzani-Toth, named in X2, is about Schrödinger operators and not about Laplace eigenfunctions; left out.

Nothing from `lit/X4.md` or `lit/refs/X4/` was used. No sheet had been changed with it, so nothing had to be undone.

## Checks

- All 32 sheets compile without errors. The PDFs in the problem folders have the same text as a fresh build, and no auxiliary files are left. Titles, author lines and dates agree with the versions before this round.
- All numbers of theorems and sections taken from arXiv papers were compared with the PDF of the cited version. One number was corrected in this way (P233). For P028 and P113 the sheet says that the numbers are those of the journal, because the arXiv version has other numbers.
- `problems.yaml` parses and has 429 entries with the same ids in the same order. From this list only `our_progress` of P337 differs. `recorded_results.yaml` has 64 entries (63 before).
- `source/OPEN_STATUS.md` and `source/catalog/status_*.md` carry the same new text for P018, P024, P034, P041, P063, P076, P087, P113, P121, P128, P168, P318 and P401. For the other 19 sheets these files repeat no wrong statement and were not changed.
- P181: `problems.yaml` and `recorded_results.yaml` do not say that the O(1) lower bounds are new; they were not changed.
- `scripts/render_readme.py` was run on a copy only. It accepts the P337 entry, and P337 keeps its red disk. `README.md` still has to be rendered.

### Check of deduction (iii) for P178

Let n = 2, |u| <= 1, z = 1 - |u|². Sandier's proof of Theorem 3.4 was gone through with (1/2)(1 - z^{1/2}/2)|∇u|² + z²/(4ε²) in place of the energy density.

1. The collar outside the domain has z = 0, so its energy is the same. The coarea formula along his calibration function (Proposition 2.4) and the growing and merging of balls (Proposition 3.10) use only that the density is not negative.
2. The weight lies between 1/2 and 1. So Lemma 3.8 and the last term of (B.6) change only by a factor 2.
3. In (B.6) the factor m² becomes h(m) = m²(1 - (1 - m²)^{1/2}/2), because h is increasing. As h(m) >= 1 - C(1 - m)^{1/2}, the minimum over m is still at least a(1 - C(a/b)^q) with some q > 0. This, the monotonicity and the bound 1/(Cε) are all that is used about Λ_ε in Lemma 3.9.
4. So the weighted energy is at least πL log(1/ε) - C, and with Theorem 0.5 the integral of z^{1/2}|∇u_ε|² is bounded. Testing the equation -Δz + (2/ε²)|u|²z = 2|∇u|² with (z + δ)^{1/2} - δ^{1/2} and letting δ → 0 bounds the integral of z^{-1/2}|∇z|². The pointwise bound on the sheet, |Ju| <= z^{1/2}|∇u|²/2 + z^{-1/2}|∇z|²/8, finishes the proof.

The same input as for P181 is used: a unique minimal connection and a strictly convex domain with smooth boundary.

## Points to decide

- P024, paper (outside the repository, `/home/ubuntu/work/bourgain72/paper/hilbert_dim/hilbert_dim.tex`): Bourgain's exposé of 1983 and Fishelson-Mohri are not cited. To correct: the abstract (spaces with Hilbert transform constants at least c d^{1/3}, no credit to Bourgain 1983), line 202 (comparison with the exponent 0.146) and line 203 ("We found no earlier polynomial lower bound for S(d)"; it is implicit in Bourgain's construction). The summary `paper/combined/summaries/hilbert_dim.tex` also gives the bound c d^{1/3} for the Hilbert transform constants without this credit.
- P181, paper on OP 4 (outside the repository, `/home/ubuntu/work/bourgain72/paper/bbm_op4/bbm_op4.tex`): line 226 calls the O(1) lower bounds new; line 224 credits Sandier only with the upper bound; line 784 says that outside Theorems D, D' and D'' no lower bound with error O(1) seems to be known; lines 781 and 790 treat more than two singular points on strictly convex domains as open. All of them need Sandier's Theorems 0.4 and 3.4. The summary `paper/combined/summaries/bbm_op4.tex` has the same gap: "The O(1) upper bounds are in substance due to Sandier" should say that for his data on strictly convex smooth domains the lower bounds are his as well.
- P028, note of 16 pages (outside the repository, `/home/ubuntu/work/bourgain72/paper/sidon_signs/sidon_signs.tex`): it cites neither Hare-Ramsey nor Graham-Hare and should cite both. Theorem 3.1 and Corollary 3.5 of Graham-Hare are close to the question: they give the converse when the signs are met with a uniform margin. The question is the limit case without margin.
- P128: the same misquotation stands in `source/CATALOG.md` (line 3308) and in `source/catalog/zb_1988_1999.md` (line 591). Not changed.
- 21 sheets outside this list print a stray HTML anchor such as `<a id="p151"></a>` at the end of a quotation (P064, P129, P136, P150, P158, P162, P179, P191, P256, P286, P288, P289, P293, P296, P302, P321, P332, P345, P358, P375, P402). Not changed.
- P063: X2 says that the paper `nonlinear_roth.tex` lacks the credit to Joly, Métivier and Rauch. The present version has it (line 206).

## Corrections to the records (lit/X2.md)

- P168: Janson's Theorem 5 is not exactly the statement needed. The sheet cites Uchiyama, Remark 1.2.
- P034: in Ramsey's sentence "status" means whether the class of sets is F_σ. The short quotation in X2 could be misread.
- P063: Theorem 2.2.3 of Joly-Métivier-Rauch, quoted through Christ, needs "a stronger hypothesis" on the functions.
- P300: the statements Φ_k(n) = o(1/n) for all k are equivalent to B(n) → ∞, which is stronger than saying that no constant works for all n. B(n) <= 2 is already excluded for large n by Bhowmick-Gottwald, Theorem 1.2.
- P233: the corollary of Hezari and Rivière is Corollary 2.2 in the arXiv version (v2), not Corollary 1.2.
- P246: Canzani-Toth is about Schrödinger operators.

# Second batch of list A (22 December 2026)

Six sheets with sources from X2.md (P003, P010, P032, P046, P047, P035), format and catalogue corrections (P128, 17 stray anchors, ZA-020, internal numbers in the line "Paper." of 22 sheets, LD-043), and the sheets of the problems whose results have passed both gates (P022, P210, P371, P026, P049). The rules and the marks on the sheets are the same as above. No status label and no disk colour changes. `status`, `project_status.yaml`, `recorded_results.yaml` and `README.md` were not touched.

### Results of this project

| id | file | old text (short) | new text (short) | source | status change |
| --- | --- | --- | --- | --- | --- |
| P022 | sheet; `problems.yaml` (`our_progress`); `source/OPEN_STATUS.md`; `source/catalog/status_BG.md`; `source/CATALOG.md` (ZA-020) | "No progress yet."; the statement of Theorem 3 was missing; "Paper. as ZA-019". | Statement of Theorem 3; the upper bound of Remark 3; what the literature search covered and what could not be checked (Wojtaszczyk's book, the review in Mathematical Reviews). "Our progress": label, answer no, the exact theorem (α(n) >= c δ_1 log n), credit (short argument; localized M. Riesz-Zygmund theorem, Stein 1969, Theorem 2), what stays open, title and 5 pages of the paper. ZA-020 in CATALOG.md now agrees with `catalog/zb_pre1988.md`. | paper p022; `targets/h-infinity-alpha/AUDIT.md`; scan of Bourgain, Studia Math. 75 (1983), pp. 194, 215 | none (UNCLEAR) |
| P210 | sheet; `problems.yaml` (`our_progress`); `source/OPEN_STATUS.md`; `source/catalog/status_PDE.md`; `source/CATALOG.md` and `source/catalog/zb_2000_2007.md` (location) | "after Corollary 12-Remark 11 (p. 291)"; What remains: "2 < p <= d - l ... Example: s = 2, p = n/2"; "No progress yet." | Location: Remark 11 (p. 297). Added: Dai-Deng-Shi-Wu-Yang, arXiv:2608.07845, Theorem 1.1 (all integer s; this includes the example that the sheet had listed as open), and Maz'ya 2010, Proposition 3. What remains in the literature: non-integer s with 2 < p <= n - l. "Our progress": label, answer yes, the exact theorem, the credit line as ordered, what stays open, title and 15 pages of the paper. | paper p210; `targets/bb-bounded-primitives/AUDIT.md`, Sections 7-9; journal p. 297; arXiv:2608.07845, 2609.33876, 1709.01762 (TeX), 0808.0414 (TeX) | none (PARTIALLY SOLVED (part claimed)) |
| P371 | sheet; `problems.yaml` (`our_progress`); `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | "No progress yet."; "No literature beyond BL"; internal file names on the sheet; the item of the implication from 10.5 to 10.4 was printed into the margin. | Location: Problem 10.5, pp. 1348-1349. Added: Pisier 2019 (problem after Remark 6) and Eriksson's working paper of 15 December 2026 (AI-assisted, unrefereed) with its sentence on a manuscript about 10.5. Definitions written out. "Our progress": label, answer no for every γ < 1 over R and C, the exact theorem, the dependence on the space, credit: the construction is Eriksson's, and for real scalars his published systems already give the answer by a short argument, so the negative answer is credited to him; Lean check; what stays open; title and 9 pages of the paper. After the paper was final, the credit was brought in line with its Section 1.3: the construction "is not ours", the title of Eriksson's manuscript on 10.5 indicates the same result, the short argument may be in that manuscript, Eriksson refers to Pisier's suggestion, and our part is the complete written proof for both scalar fields, the spaces with and without finite cotype, the lower bound for the number of classes and the Lean check. | `targets/strong-elton/AUDIT2.md`, Section 8; paper p371 (final version of 09:29 UTC); Ann. Inst. Fourier 67 (2017), arXiv TeX; arXiv:1704.02969; saved copy of Eriksson's paper | none (OPEN) |
| P026 | sheet; `problems.yaml` (`our_progress`); `source/OPEN_STATUS.md`; `source/catalog/status_BG.md`; `source/CATALOG.md` and `source/catalog/zb_pre1988.md` (location) | "end of §3"; no definitions; "The minimum-norm question itself was never revisited"; "Paper. as ZA-022 (b)"; "No progress yet." | Location: Remark (2) after Corollary 4.4, end of §4, p. 40. Definition of the lifting (p. 3), exact form of the question, the example that shows that a constant above 1 is needed, Corollary 4.4 (p. 39), Bourgain-Davis 1986. "We found no later work"; Bourgain, Israel J. Math. 77 (1992), is named as not available. "Our progress": label, answer yes up to an absolute constant, the exact theorem with the comparison of square functions, idea of the proof, credit, what stays open, title and 12 pages of the paper. The sheet says which proof gives which constant: 8000 (audited proof) and 34 + 24√2 (blind reconstruction, not audited separately). Credit for the lifts that depend on the whole sequence: Bourgain 1984, shorter proof in Bourgain-Davis 1986; the theorem can also be derived from Pisier 1992, formula (4), but it is not stated there. | paper p026; `targets/min-norm-lifting/AUDIT.md`, Section 8; Pisier, arXiv:math/9201228 (TeX, read completely); page images of Acta Math. 152 (1984), pp. 3, 5, 39, 40; Trans. Amer. Math. Soc. 278 (1983) and 294 (1986) | none (UNCLEAR) |
| P049 | sheet; `problems.yaml` (`our_progress`); `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | "The quotation does not isolate a separate list of definitions"; the question had no formula; "Paper. as ZA-048 (b)"; TeX commands printed as text in a quotation; "No progress yet." | Definitions with (2.12) and (2.13) of the ICM lecture and the question with its formula. Evidence: Stein-Strömberg 1983 with pages; Hagelstein-Nazarov-Radillo-Murguia, arXiv:2610.30327 (unrefereed). What remains: the same problem as an o(n log n) bound for the weak (1,1) constant. "Our progress": label (partial progress), the theorem and its converse, where the constants come from (audited proof: 13 and 38e³; blind reconstruction: 5 and 131, not audited separately), consequences, what the theorem does not give, credit, what stays open. There is no paper yet; since the third batch the sheet names the folder with both proofs. | `targets/scout-analysis/p049-covering-estimate/AUDIT.md` and `BLIND.md`; Stein-Strömberg, Ark. Mat. 21 (1983), pp. 260-264; ICM 1986, pp. 872 and 874; arXiv:1812.00153, 0912.1140, 1304.3392, 2109.06690, 2610.30327, 2612.15441 (TeX) | none (OPEN) |

### Sheets with new or corrected sources

| id | file | old text (short) | new text (short) | source | status change |
| --- | --- | --- | --- | --- | --- |
| P003 | sheet; `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | "PCP is determined by subspaces with a shrinking FDD" (credited to López-Mena); "It is known for FDDs (Bourgain-Rosenthal)". | López-Mena, Corollary 5 (p. 1184), and Ghoussoub-Maurey, Theorem IV.6, as quoted there (p. 1183). Girardi-Johnson 1995, p. 207: Wessel's theorem as quoted, and the openness of both questions; Proposition 5: lattices and spaces that contain the l_∞^n uniformly. FDD credit: Theorem 2 of Bourgain 1980 (RNP), Bourgain 1979, Proposition 5.4, as quoted (PCP). New: what these results say about a possible counterexample. | X2; Rocky Mountain J. Math. 27 (1997); Canad. Math. Bull. 38 (1995), published version | none (OPEN) |
| P010 | sheet; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | nothing on prime frequencies | Lefèvre-Matheron-Ramaré 2014: for sets between the primes and the numbers with at most r distinct prime factors the space is not isomorphic to L^1. | X2; authors' version of Acta Math. Hungar. 143 (2014) 75-80 | none |
| P032 | `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | no definition in the status files | Sheet unchanged: the definition of the property was already there and is correct. The dated note names it: (GP) of the same paper, p. 945. | X2; Bourgain's ICM 1983 paper, p. 945 | none |
| P046 | sheet; `source/OPEN_STATUS.md`; `source/catalog/status_HA.md` | Kislyakov's quotation was garbled and had the page 150; "What remains" was missing. | Definitions of Corollary 4 and Proposition 3; two questions (a) and (b); the quotation from the page image (p. 157); Fournier 1979 (the question in the abstract, Theorem 5, Corollary 2); the sufficient condition and the newest source of openness, Rutsky 2023, p. 157-158; Kislyakov-Zlotnikov and Bakas, Remark 9. | X2; page images; Zap. Nauchn. Sem. POMI 527 (2023); arXiv:1903.09959, 2001.09368 | none (OPEN) |
| P047 | sheet; `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | only the Acta paper | Bourgain, Trans. Amer. Math. Soc. 286 (1984), Section 6, Problem 1 (p. 333), and the partial result in the remark (Corollary 5.2, p. 330). | X2; journal text | none |
| P035 | sheet; `source/OPEN_STATUS.md`; `source/catalog/status_BG.md` | "Problem 18: the Grothendieck property of E_n" as evidence on the DPP; What remains named E_n. | Problem 18 of González-Kania is about the bidual E_n^{**} (the stars were lost) and is no evidence on the DPP. Previous results: Hamad's note and the Lean-checked record of 19 to 21 December, marked as unrefereed (text of D8.8 of the audit). What remains: the DPP of the biduals and of W^{1,1}. Newest direct source of openness that was opened: Saccone, MSRI Publ. 33 (1998), p. 146. | X2; `targets/short-deductions/AUDIT.md`, D8; arXiv version of González-Kania; Saccone's survey | none (PARTIALLY SOLVED) |

### Format and catalogue

| id | file | change |
| --- | --- | --- |
| P128 | `source/CATALOG.md`; `source/catalog/zb_1988_1999.md` | "E ∈ U" corrected to "E ∉ U" in the quotation, as on the sheet. |
| P064, P129, P150, P158, P162, P179, P256, P286, P288, P289, P293, P296, P321, P332, P345, P358, P375 | sheet | The stray HTML anchor at the end of the quotation and the blank lines before it were removed. No other change. The text of the PDFs differs only by the anchor and by line and page breaks; P179 has 2 pages instead of 3. |
| P009, P010, P025, P027, P031, P032, P037, P046, P047, P059, P101, P138, P139, P140, P141, P158, P162, P163, P164, P340, P341 | sheet | In the line "Paper." the internal number ("as ZA-0xx", "as PL-0xx") was replaced by author, title, journal, pages and link. The data are those of the catalogue entry with that number, checked against the sheet and at the source (Crossref, Numdam, PMC, SLMath, zbMATH). No other change. P032 and P047 have 3 pages instead of 2 because the line is longer. P022, P026 and P049 were done with their updates, P014 by the coordinator. P152 and P165 are left out as ordered. |
| LD-043 (P210) | `source/catalog/attributions_from_abstracts.md`; `source/CATALOG.md` | The entry had missed arXiv:2608.07845 and listed the Sobolev case 2 < p <= n - l as open. New label: "PARTIAL (refereed); the whole range is claimed in arXiv:2608.07845 (corrected 22 December 2026, see P210)"; attackability "none". Credit as on sheet P210. The item is taken off the shortlist in Appendix B. |

X2's own deductions on P041, P069, P163, P190 and P280 are left out for good (decision of 08:32 UTC). The remark "ours, unaudited" is on none of these five sheets.

### Points for the coordinator

- P003, `targets/basis-rnp/LOG.md`, item (F1): it says that for spaces failing cotype the answer is yes "for RNP and PCP". Girardi and Johnson prove this for the PCP only. For the RNP they write (p. 213-214) that the technique "seems not to work" for spaces that fail the RNP but have the CPCP. The sheet does not use (F1).
- P035: the extension of D8 to C^k (D8.6) was checked by me completely; it is right.
- P210: LD-043 is corrected (see the table above). The entry ZC-003 (`source/catalog/zb_2000_2007.md`, line 107, and its copy in `source/CATALOG.md`) still says under "First impression" that low form degrees remain, with the example n = 3, l = 1, s = 2, p = 3/2, and "Status after 2019 unverified". Corrected in the third batch.
- P371: the final paper was read completely, also the version for complex scalars and the second proof from Eriksson's published systems; I found no gap. The text "Our progress" follows the paper, which is stronger than Section 8 of `AUDIT2.md` in one point: for real scalars Eriksson's published systems already give the answer, so the sheet credits the negative answer to him.
- P026: the final paper was read completely. I checked the deduction of the theorem, both proofs of the main inequality (constants 8000 and 34 + 24√2), the proof of the lifting theorem after Bourgain-Davis, the equivalent forms and the remarks line by line; I found no gap. Not checked: the use of Theorem 4.1 of Bourgain's paper in the remark on disjoint supports. The value 5/4 in the example is exact: the representative z̄(1 + z/2)² is minimal. The derivation of the lifting theorem from Pisier's formula (4) is not written out in the paper; I checked it: apply (4) with the 2^n choices of signs as index set and use that the projection onto the Rademacher functions is bounded on L^p for 1 < p < 2.
- P049: I followed the blind reconstruction (constants 5 and 131) line by line and found no gap. It was not audited separately, and the sheet says so.
- Internal numbers and internal file names on the sheets, and the item of P379 in the margin: done in the third batch.

### Corrections to the records (lit/X2.md), continued

- P003: the property in López-Mena is "(∗-K)", not "(mu_K)". Proposition 5 of Girardi-Johnson is only in the published version, not in arXiv:math/9302204.
- P010: the condition is "at most r distinct prime factors".

# Third batch of list A (22 December 2026, order of 10:39 UTC)

Internal numbers and internal file names on the sheets, P379, P049 and the entry ZC-003. 87 sheets were changed (`problem.tex` and `problem.pdf`). No verdict line, status label, title, author line or date was changed. `problems.yaml` and `README.md` were not touched. Every new source was opened at the cited place, or its data were taken from Crossref, DataCite, Numdam or zbMATH.

### 1. Line "Paper." (11 sheets)

| id | number | now on the sheet |
| --- | --- | --- |
| P077 | ZB-017 | Bourgain, "Homogeneous polynomials on the ball and polynomial bases", Israel J. Math. 68 (1989) 327-347; preprint IHES/M/89/40 with link |
| P080, P081 | ZB-009 | Bourgain, Pajor, Szarek, Tomczak-Jaegermann, "On the duality problem for entropy numbers of operators", LNM 1376 (1989) 50-63; preprint IHES/M/89/01 with link |
| P083 | ZB-015 | Bourgain, "Pointwise ergodic theorems for arithmetic sets", Publ. Math. IHES 69 (1989) 5-45, with link |
| P087, P088, P090 | ZB-020 | Bourgain, "Problems of almost everywhere convergence related to harmonic analysis and number theory", Israel J. Math. 71 (1990) 97-127; preprint IHES/M/90/08 with link |
| P103 | ZB-033 | Bourgain, "Remarks on Montgomery's conjectures on Dirichlet sums", LNM 1469 (1991) 153-165; preprint IHES/M/90/31 with link |
| P128 | ZB-056 | Aleksandrov, Bourgain, Giesecke, Havin, Vymenets, GAFA 5 (1995) 529-571, with link |
| P294 | AX1-077 | Bourgain, Kontorovich, Invent. Math. 196 (2014) 589-650, arXiv:1205.4416; the question is from Varjú's appendix |
| P297 | AX1-081 | Bourgain, Garaev, Konyagin, Shparlinski, J. Anal. Math. 124 (2014) 117-147, arXiv:1210.6429 |

P372 had an empty line "Paper."; it now names Bourgain-Lewko, Ann. Inst. Fourier 67 (2017) 1321-1352, arXiv:1504.05290. P129: see part 5.

### 2. Numbers in headings and text

"The paper cited" means the paper in the line "Paper." of the sheet. Where the quotation is not by Bourgain, the sheet now says so in one italic sentence.

| id | numbers | source or place that stands there now |
| --- | --- | --- |
| P020 | LD-002 | X. Hu, arXiv:2612.02554, Section I.1 (p. 3) |
| P025 | ZA-022 (b) | Acta Math. 152 (1984), the paper cited |
| P031 | ZA-026 | the paper cited, p. 947; Bourgain, Acta Math. 152 (1984) 1-48 |
| P032 | ZA-024, PL-001, PL-004 | the paper cited, p. 948 |
| P056 | AX3-022 | Bourgain-Chang, J. Anal. Math. 136 (2018) 253-271, (1.8)-(1.10) |
| P058 | MEM-020 | Tao, Bull. AMS 58 (2021) 155-171, Section 7; arXiv:2607.03584, abstract; Jung-Lai-Mooroogen, Theorem 1.4 |
| P059 | ZA-051 | Bourgain-Milman, C. R. Acad. Sci. Paris 300 (1985), p. 4 of the preprint; zbMATH review by F. Forelli |
| P073, P088 | ZB-073, PL-044 | number deleted, the source was already named |
| P079 | AX2-035 | Bourgain-Dirksen-Nelson, GAFA 25 (2015) 1009-1088, Sections 9 and 3 |
| P087 | AX2-015 | Bourgain, GAFA 24 (2014) 49-62, Section 4 |
| P101 | MEM-009, ZB-033 | Demeter, Bull. AMS 58 (2021), Conjecture 4.1, and Sarnak in Notices AMS 68 (2021); Bourgain, LNM 1469, (1.6) |
| P112 | MEM-012, LD-004 | Xie-Zhang, arXiv:2610.37423, abstract, (1.10), (1.13); the paper cited, (3.8) |
| P113 | AX1-075, AX2-028 | Bourgain-Demeter, Illinois J. Math. 57 (2013), Conjecture 1.1, (1); Bourgain-Demeter, IMRN 2015, Conjecture 1.1, Theorem 1.2 |
| P122 | ZB-051 | the paper cited, p. 32; Bourgain in the volume for M. M. Rao (1997) |
| P130 | PL-018, ZC-038 | Bourgain, Publ. Math. IHES S88 (1998), p. 20; Russian Math. Surveys 59 (2004), p. 243 |
| P133 | PL-029 | Barbu-Röckner-Zhang, Vietnam J. Math. 52 (2024) 567-596, p. 3 |
| P138 | PL-023, ZB-064 | Bourgain, PNAS 99 (2002), Section 11; the paper cited, Section II |
| P141 | PL-018 | Section III, p. 20, with a reference to the sheet P130 |
| P147 | MEM-033 | Cao-Shi-Zhang, Sci. China Math. 67 (2024), abstract |
| P151 | PL-020, MEM-005 | Bourgain, PNAS 99 (2002), Section 9; X. Chen, arXiv:2611.24906, and the JEMS paper of Guardia, Hani, Haus, Maspero, Procesi |
| P158 | ZC-047 | zbMATH review by D. Li, Section 2d |
| P168 | LD-046 | Liu-Xiao, arXiv:1904.03994, abstract; the quotation was cut and is now complete |
| P183 | AX1-041, AX2-011 | Bourgain, J. Anal. Math. 117 (2012), Section 0; GAFA 24 (2014), pp. 1 and 5; LNM 2116 (2014), Section 1 |
| P185 | MEM-003 | Schlag in Notices AMS 68 (2021); Wang-Peng-Piao, arXiv:2606.23316v1; Kielstra-Lemm, Conjecture 1 |
| P189 | AX1-012 | Bourgain-Wang, JEMS 10 (2008) 1-45, (1.4) |
| P191 | MEM-031 | Yu-Li, arXiv:2512.16299, abstract |
| P202 | AX1-022 | Bourgain-Gamburd-Sarnak, Acta Math. 207 (2011) 255-290, (1.3) |
| P203 | ZD-016 | Bourgain-Gamburd-Sarnak, Invent. Math. 179 (2010), Conjecture 1.3, p. 562 |
| P210 | LD-043 | Arsénio, arXiv:2608.04237, (1.2); Bousquet-Russ-Wang-Yung, J. Funct. Anal. 276 (2019), abstract |
| P216 | MEM-018, AX3-001 | Gamburd, Notices AMS 67 (2020) 1716-1733; Bourgain, LNM 2169 (2017) 55-63, Sections 1 and 5 |
| P219 | LD-003 | the paper cited; Cohn-Gonçalves, Invent. Math. 217 (2019) |
| P233 | AX1-046, MEM-015 | Bourgain-Rudnick, GAFA 22 (2012), Conjecture 1.9; Huang-Zhang, Anal. PDE 14 (2021), abstract, and the abstracts of the papers named there |
| P235 | LD-050 | Horesh-Nevo, J. Number Theory 193 (2018), abstract |
| P246 | LD-019 | the paper cited, abstract and Section 1.4 |
| P264 | PL-033, ZD-030 | Bourgain, MSRI Publ. 61 (2014), p. 15 |
| P266 | AX3-035, LD-018 | Bourgain-Rudnick-Sarnak, Bull. Iranian Math. Soc. 43 (2017), Section 2.3; the paper cited, Section 2.2; Humphries-Radziwiłł, CPAM 75 (2022), abstract |
| P268 | LD-051 | Rickards-Stange, Duke Math. J. 174 (2025), Section 1 and abstract |
| P287, P289 | AX3-031, AX3-034 | Bourgain-Rudnick-Sarnak 2017, Conjectures 1.4 and 1.8 |
| P290 | MEM-016, LD-020 | Humphries-Radziwiłł, abstract and Section 1; the paper cited, Conjectures 1.6, 1.4, 1.8 and Section 6 |
| P295 | AX1-080, PL-035 | the paper cited, Section 1 and Proposition 1; Bourgain, MSRI Publ. 61 (2014), p. 19 |
| P298 | AX2-026 | Bourgain-Garaev, Acta Arith. 164 (2014), Theorem 5 and the remark after it |
| P301 | LD-040 | Burq-Zhu, arXiv:2509.23965, Section 1.1 and abstract |
| P308 | AX3-003 | Bourgain, LNM 2169 (2017), Section 1, "Comment" |
| P324 | LD-008 | the paper cited, Remark 3.2; Bourgain-Demeter, Ann. of Math. 182 (2015), Question 2.12, (17) |
| P339, P341 | ZD-027, ZD-028 | the paper cited, pp. 4 and 5 |
| P345 | MEM-014 | Jing-Wu, arXiv:2608.14467, abstract |
| P349 | AX3-043 | Bourgain-Kontorovich, Duke Math. J. 168 (2019), Section 1 |
| P358, P359 | E3-prop4, E3-q01, E3-prop5 | Theory of Computing 20 (2024), art. 4: Question 2.1 (2.6 in arXiv), Section 1, Question 2.2 (2.7 in arXiv) |
| P363 | AX2-046, MEM-013 | Bourgain-Demeter, Ann. of Math. 182 (2015), Question 2.14; Xie-Zhang, abstract |
| P367, P368, P370, P372 | E2-..., LD-011 | Bourgain-Lewko, Ann. Inst. Fourier 67 (2017), Problems 10.1, 10.2, 10.4 and "Note added" (26, 27, 29 in arXiv); Pisier, Math. Res. Lett. 24 (2017) 893-932 |
| P375 | MEM-019, LD-048 | Konyagin-Shparlinski-Vyugin, Conjecture 1.1; W. Y. Chen, Ann. of Math. 199 (2024), abstract |
| P376 | LD-049 | the paper cited, Remark 1; Ma-Yang-Yang, arXiv:2608.07880, abstract |

Numbers are left only on P152 and P165 (left out as ordered) and in the titles of P369 ("E2-Ave") and P371 ("E2-StrongElton").

### 3. Internal file names and pointers

| id | what was there | what is there now |
| --- | --- | --- |
| P219 | `targets/bck-sign/STATUS.md` | the literature: Cohn-Gonçalves 2019; for d = 1 Tomar, Abi-Farah and the Lean project at Zenodo (unrefereed); Gonçalves-Oliveira e Silva-Steinerberger 2017; Edwin, arXiv:2611.08224 |
| P264, P295 | `targets/kenyon-hall/STATUS.md` | P264: the sentence with the pointer is deleted (the sources stood there already); P295 names Bourgain, MSRI Publ. 61, p. 19, Shkredov, arXiv:2603.14116, and Zhang, arXiv:2605.02518 |
| P372, P368, P370, P367 | `targets/sidon-union/STATUS.md`, `catalog/status_early.md` | Pisier 2017 and 2019 |
| P414, P416 | `targets/kth-powers-ap/STATUS.md` | Croot-Mao-Yip, arXiv:2603.14654; Konyagin-Steger 1994; Letendre, arXiv:1810.11436; GeWu SciLab, Zenodo (AI-assisted, unrefereed); Kravatskiy, arXiv:2611.37753. P414: "an unaudited argument of ours ... 32(...)" is replaced by the audited bound of P416 |
| P358, P359 | "deep-status pointer", `status_early.md` | deleted; "Evidence" |
| P415 (new) | "(quoted in the deep-status file)" | Bombieri-Granville-Pintz, Duke Math. J. 66 (1992), p. 3 of the author's version, opened; the condition c < 1/(2 log 2) is added |
| P303 (new) | "our status notes" as pointer and evidence | the place in the paper; "no paper was found"; the lemma is named as ours and unaudited. The words "our status notes" in the section on Eriksson's paper stay, because they are a credit |
| P073, P102, P146, P213, P263 (new) | "in this file", "in other batches", "in this batch", "the status note lists ...", "Flag for audit" | plain words or deleted |
| P145 | "main.tex l.56", "(brackets replace a product name)" | table on p. 2 of Farnamfar's paper; Lemm 2015 and the computer search of 2025 |

### 4. P379, P049, P210

- P379: the item is set as an ordinary list item; places p. 7 (arXiv:1505.06411) and p. 19 (arXiv:1607.01530).
- P049: "Both proofs can be read in the folder source/hunt-2026-12-20/targets/scout-analysis/p049-covering-estimate of the repository." To stay on 4 pages, a sentence that quoted Spector and Stockdale (superseded, the evidence says the same) was shortened.
- ZC-003 in `source/CATALOG.md` and `source/catalog/zb_2000_2007.md`: refereed are l > n - p (Bousquet, Russ, Wang, Yung 2019) and p = 2, l = 1, s = n/2 (Maz'ya 2010); preprints are arXiv:2608.07845 (all integer s) and arXiv:2609.33876 (p <= 2); both contain n = 3, l = 1, s = 2, p = 3/2; the rest is proved in this project. The item in the list of candidates of `zb_2000_2007.md` and the last cell of row P210 in `CATALOG.md` are brought in line.

### 5. Typographic repairs on the same sheets, not ordered one by one

- TeX labels in quotations replaced by the numbers of the arXiv version, and TeX commands that were printed as text set as formulas: P056, P112, P113, P158, P168, P183, P189, P191, P202, P206, P216, P219, P233, P263, P264, P266, P268, P276 (Lemmas 1, 3 and 21, p. 37 of arXiv:1110.0812), P287, P289, P290, P294, P295, P297, P298, P303, P324, P344, P345, P349, P350, P358, P359, P363, P368, P372, P375, P379, P414. The sentence "Cross-references inside the quotation are printed as the labels used in the source file" is deleted where no label is left: P276, P287, P294, P297, P324, P344, P368, P372, P416.
- Lists that were printed as running text set as lists or as separate paragraphs: P020, P112, P158, P191, P210, P219, P246, P266, P268, P289, P290, P324, P345, P358, P375, P376. The internal rating "Attackability: n" is deleted on P158, P191, P289, P345, P358 and P375.
- Broken exponents ("N^e ps", "L^i nfty") in the text, not in the titles: P101, P103, P105, P112, P113, P215 (there also the sums and a broken DOI), P266, P298, P301, P324, P339.
- Text that ran into the margin: P025, P049, P122, P130, P145, P219, P233, P246, P264, P266, P289, P297, P349, P358, P359, P372, P375. On P098, P129, P206, P215, P276, P344 and P350 a line left the page and could not be read; these seven sheets were not on the list. P129 also got the full title in the line "Paper.".
- Cut or wrong places: P056 (a list item was cut), P102 (asterisks), P133 ("SECONDARY. ..."), P147 and P191 (location "not recorded"), P290 (location; "BRS show"), P289 ("Corollary 1.10" is Corollary 1.9), P324, P367, P368, P370 (locations: numbers of the published version), P368 (the question ended with "Note added: G."), P372 ("-- STATUS: STILL OPEN" stood in the question). "?." at the end of the summary: P025, P083, P088, P122, P151, P168, P246, P295, P297, P370.
- P301 was changed by the coordinator at 11:23 UTC. After that only "L^i nfty" was repaired in two lines.

### 6. All changed files

P020, P025, P031, P032, P049, P056, P058, P059, P073, P077, P079, P080, P081, P083, P087, P088, P090, P098, P101, P102, P103, P105, P112, P113, P122, P128, P129, P130, P133, P138, P141, P145, P146, P147, P151, P158, P168, P183, P185, P189, P191, P202, P203, P206, P210, P213, P215, P216, P219, P233, P235, P246, P263, P264, P266, P268, P276, P287, P289, P290, P294, P295, P297, P298, P301, P303, P308, P324, P339, P341, P344, P345, P349, P350, P358, P359, P363, P367, P368, P370, P372, P375, P376, P379, P414, P415, P416 (`problem.tex` and `problem.pdf`); `source/CATALOG.md`; `source/catalog/zb_2000_2007.md`; this table.

### 7. Not changed: what still looks wrong to a reader who has only the PDF (state of 22 December 2026, 11:45 UTC)

The lists were made by script from the text of all 263 PDFs and from a new build of every sheet. A sheet can stand in several rows.

| what | sheets | ids |
| --- | --- | --- |
| Text runs into the margin by 15 pt or more (the number is the width in pt; from about 72 pt it leaves the page) | 47 | P017:62, P024:74, P057:15, P068:45, P132:28, P136:50, P159:72, P162:30, P169:42, P178:28, P179:70, P181:26, P192:68, P225:27, P231:45, P239:30, P240:30, P243:59, P244:70, P251:19, P256:15, P257:15, P285:45, P296:30, P302:57, P304:51, P305:51, P306:51, P307:51, P317:39, P326:38, P327:41, P328:41, P332:42, P348:31, P354:15, P355:50, P360:18, P365:33, P385:49, P393:33, P394:33, P403:38, P422:28, P423:28, P426:30, P429:30 |
| Quotation and evidence only transcribed: lists as running text, placeholders such as "[minus-sign]" or "[superscript-two]", raw TeX | 16 | P064, P129, P136, P150, P162, P178, P179, P256, P286, P288, P293, P296, P302, P321, P332, P402 |
| TeX commands printed as text ("\mathcal", "\emph") | 62 | P064, P070, P162, P169, P217, P218, P220, P231, P243, P244, P249, P252, P256, P258, P262, P265, P269, P275, P280, P286, P288, P291, P292, P293, P296, P299, P302, P305, P307, P310, P311, P318, P319, P320, P321, P322, P326, P327, P328, P329, P331, P332, P333, P342, P348, P351, P352, P360, P365, P369, P382, P385, P393, P395, P399, P401, P402, P406, P408, P417, P419, P426 |
| TeX labels printed as text ("thm:main", "eq:49") | 22 | P250, P252, P265, P269, P274, P285, P286, P296, P310, P320, P321, P326, P327, P328, P351, P369, P371, P395, P408, P410, P419, P426 |
| "Location" gives line numbers of the TeX file ("l.616") instead of a page or section | 31 | P179, P365, P369, P371, P373, P374, P377, P378, P382, P385, P386, P387, P391, P393, P394, P395, P399, P400, P401, P402, P406, P407, P408, P410, P411, P412, P413, P417, P419, P426, P429 |
| Broken exponents or indices in the text ("p^e ps", "L^1 2" for L^12, "u_x xx") | 16 | P019, P089, P126, P169, P181, P190, P224, P228, P231, P248, P257, P352, P357, P393, P394, P413 |
| Internal rating "Attackability: n" | 13 | P064, P129, P162, P178, P179, P256, P286, P288, P293, P296, P302, P321, P332 |
| "S2 citers" (Semantic Scholar) without explanation | 10 | P288, P296, P321, P331, P332, P348, P354, P360, P364, P387 |
| "per review" as the only place | 5 | P028, P058, P073, P135, P143 |
| Markers "[TeX]", "[abs]", "[pdf]" in the evidence | 28 | P010, P017, P020, P024, P025, P028, P034, P056, P059, P064, P075, P083, P087, P145, P146, P168, P216, P220, P226, P300, P338, P344, P367, P368, P370, P385, P410, P426 |
| "?." at the end of the one-line summary | 25 | P003, P009, P010, P014, P017, P018, P021, P022, P024, P027, P028, P034, P037, P041, P057, P063, P121, P192, P220, P259, P260, P304, P312, P364, P401 |
| Old sentence "This quotation is not taken from ..." | 4 | P152, P197, P300, P403 |
| Our own papers named only by title, "(n pages, 2026)", without a place | 54 | P014, P022, P024, P026, P028, P037, P057, P063, P083, P098, P103, P126, P127, P129, P145, P178, P179, P181, P210, P212, P213, P219, P220, P228, P238, P239, P250, P252, P257, P262, P274, P275, P285, P294, P296, P297, P299, P302, P312, P317, P327, P328, P330, P334, P355, P359, P360, P369, P371, P385, P410, P416, P417, P419 |
| No verdict line under "Previous results" | 8 | P127, P212, P213, P252, P299, P328, P369, P417 |
| Internal numbers or file words left | 6 | P152, P156, P165, P303, P369, P371 |

Titles (not changed, they belong to the coordinator): broken exponents on P101, P105, P181, P224, P301, P394, and "10^1 3" for 10^13 on P294; stray signs on P121 and P168; "ℓ∞" and "H∞" without exponent on P014, P018, P021, P022, P037, P077, P081; internal names on P369 ("E2-Ave"), P371 ("E2-StrongElton") and P419 ("(eq:49)"); P163 is only "Nonlinear analogues?".

Single places:

- P345: the verdict line prints "(S[superscript-two] case claimed) (claimed)".
- P101, P112, P216, P290: "Year" and "Catalog heading" belong to another paper than the line "Paper.".
- P216: "[symbol lost]" in the quotation of Gamburd.
- P358: the evidence quotes a line that is commented out in the arXiv TeX source, and mentions a co-author's comment.
- P414: k = 2 is called conditional on abc; `LITERATURE.md` has the newer state. P414 and P416 do not define Q_k(N).
- P151: the question begins with "Kaloshin, arXiv:1205.5188: ...", a fragment of the quotation.
- P058, P059, P088: the list "Definitions in the quotation" consists of cut sentences.
- P079, P080, P298: remarks in the first person ("I read ...", "I do not see ...", "I checked ...").
- P252: "The audit says the correct pointer is ..."; P185 and P301: "recorded in the project's files"; P303: "our status notes"; P301: "(reference [20] of; arXiv:...".
- P152 and P165: "as PL-026", "as PL-020"; P152: heading "(MEM-006)"; P156: "record #24" (left out as ordered).
- `README.md` prints "(deep-status pointer)" at P253, P361 and P381, from `solution:` in `problems.yaml` (lines 2924, 4168, 4396), and "(this file)" at P245.
