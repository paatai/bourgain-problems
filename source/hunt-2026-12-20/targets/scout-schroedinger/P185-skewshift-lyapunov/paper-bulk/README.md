# Draft of the second P185 paper (energies inside (-2,2)), for the auditors

22 December 2026. AI-generated, not refereed. Copies of the build files; the build directory is outside the repository.

- `part3.tex`: Section 2 (reductions, complex phase, interaction picture, Gauss sums, resonances). Same mathematics as Sections 2 to 4 of `CONSTRUCTOR-4-bulk.md`, new wording.
- `part4.tex`: Section 3 (matrix of one cell, Landau-Zener lemma). Same mathematics as Lemmas 1 and 2 of `CONSTRUCTOR-4-bulk.md`, with the closed form of the drift.
- `part5.tex`: Sections 4 and 5. NEW PROOF of the main theorem from the matrix of one cell on: A >= 30, error 34 A^(-5/2). This part has not been audited by anybody.
- `test_new.py`: floating point tests of the formulas in `part5.tex` (no proof).

Added 22 December 2026, 19:40 UTC:

- Two versions of the paper can be built: main theorem of `part5.tex` ("sharp", A >= 30, error 34 A^(-5/2)) or Theorem D' ("fallback", A >= 70, error 63/A^2, files `build/part5b_*.tex`, text of Section 7 of `AUDIT-4-bulk-A.md` in the notation of the paper). Command: `./make.sh sharp|fallback PROVENANCEFILE` in the build directory outside of the repository. All parts are in `build/`.
- Installed in `papers/` since 19:37 UTC: the version with Theorem D'.
- `part3.tex`, `part4.tex`, `part5.tex` in this folder are the files under audit and are not changed. The build files differ from them only in: `part4.tex`, line 59 (one display is split into two lines, same formulas); `part5.tex`, lines 9, 23, 90 (three headings: "Choice of $T$ and $\eps_0$" is now "Choice of the constants", "The function $f$" is now "The gain in one cell", "The mean of $\log|f|$ on horizontal lines" is now "Mean values on horizontal lines").
- `num/`: outputs that are used in Section 8 of the paper (`a30.out`, `a70.out`, `center.out`, `e8.out`).

Added 22 December 2026, 20:10 UTC (after `AUDIT-6-sharper.md`, VALID WITH MINOR FIXES; the installed paper is not changed yet):

- `build/` is now the next version ("sharp", 21 pages): abstract shortened to about 200 words; fixes F1 (short form), F2, F3, F4, F5 of AUDIT-6; the lower bound in the section on the idea of the proof is now `0.49 s h_0^2`.
- One more correction, found while rereading: the identity `z_K^+ + z_K^- = 2 z_K + chi'` holds modulo 2 pi only (the numbers b_j are phases). It is used only inside of exponentials of i times an integer combination, so nothing else changes. Files `build/part3_build.tex` (equation `eq:sumphase`) and `build/part5_build.tex` (one sentence). The audited files `part3.tex`, `part4.tex`, `part5.tex` are unchanged.

Added 20:23 UTC: version 2 (tex e64cec7e24744b0e..., pdf 57f0e9462596a87f..., 21 pages) is in the build folder outside the repository, with `CHANGES.md` and two diffs. The files in `build/` belong to version 2. The audited files `part3.tex`, `part4.tex`, `part5.tex` in this folder are unchanged.

Added 22 December 2026, 21:16 UTC: FINAL version (22 pages, tex 5ec08a5a11ff5845..., pdf afb982bf0bc86e12...) in the build folder outside the repository; version 2 is kept there in `v2/`. Only texts were changed (introduction, one table entry and one paragraph of the section on computations, Provenance, bibliography); Sections 2 to 7 and all numbers are those of version 2. The files in `build/` belong to the final version (`./make.sh sharp prov_sharp1.txt`). Not installed in `papers/` by me: there is still the version with A >= 70 until the comparison of the changed lines is finished.
