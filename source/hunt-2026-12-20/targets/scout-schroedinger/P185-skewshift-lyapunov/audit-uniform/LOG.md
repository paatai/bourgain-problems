# Log of auditor A, audit of `CONSTRUCTOR-5-uniform.md` (Theorem U, Corollary V)

22 December 2026, times are system clock (UTC). The clock of the coordinator's messages is about 11 minutes ahead of it. One core, no git, no change of files outside `audit-uniform/` and `AUDIT-7-uniform.md`.

| Time | What |
|---|---|
| 19:34 | Order received. Object read in the state of 19:28 (`frozen-1945.md`): Section 1, Part A, Lemma B.1. |
| 19:37 | Own verdict on these parts written (`own-verdict-before-comparison.md`). Its heading says 19:45; the time stamp of the file, 19:37:24, is right. |
| 19:38 | The author's `test_sums.py`, its output and `check_identity.py` opened. |
| 19:40 | Second state frozen (`frozen-sys1940.md`): Part C up to (C.5). Checked by hand. |
| 19:43 | Third state frozen (`frozen-sys1943.md`): Parts C and D complete. Checked by hand. |
| 19:49 | [D] read again: Lemma 3, Lemma 4, Section 5, with the question what they use about \(q\) and \(\varepsilon\). |
| 19:51 | Final state frozen (`frozen-sys1951.md`, `6255fc04…`). The author's tests of Parts C and D opened. |
| 19:51–19:54 | Seven web searches; Fiedler–Jurkat–Körner, Cellarosi–Selk and other texts opened. |
| 19:56 | Reruns of `check_identity.py`, `test_convergents.py`, `test_drift.py`: output identical. |
| 19:57 | First draft of the report. |
| 19:58–20:01 | Draft compared with the outputs and the sources; list of corrections. |
| 20:01–20:04 | Second derivation of all formulas with the final text. Nothing new. |
| 20:04–20:27 | Outlier of test 8 examined (`partD_match*.py`), test 6 repeated with 48 values of \(\Gamma_K\). |
| 20:10 | Verdict on all parts sent to the coordinator. |
| 20:17 | Error in `partD_match2.py` found and corrected (see below). |
| 20:19–20:23 | Reruns of all other programs in `uniform/` (`rerun_all.sh`): same numbers. |
| 20:26–20:36 | `partD_match5.py`: spread over the fractions for decreasing \(\eta\). |
| 20:30 | Object read once more against the text of the report. Nothing new. |
| 20:36–20:39 | Numbers of all tables compared with the outputs, report finished, generated files (`*.so`, `__pycache__`, binaries) removed, hashes written, final message sent. |

## Own errors, corrected

- The first draft (19:57) contained numbers in two columns of the table of test 8 and some bibliographic details that I had not taken from the files. All numbers are now generated from the output files (`make_tables.py`) or compared with them. The first draft was marked as not to be used and was never sent.
- `partD_match2.py`: the first version used the wrong \(h\) for 377/610, because two fractions with \(q=610\) had the same key. The output `out_partD_match2_BUG.txt` is wrong in the column 377/610 and must not be used. The corrected output is `out_partD_match2.txt`.
- `partD_match.py`, part (2): \(\chi'\) is matched there by a change of \(1/\eta\) by up to \(1/(2\varrho^2)\), which is not small for \(\varrho=0.074\). So part (2) is no fair comparison for the outlier. It is replaced by `partD_match2.py` to `partD_match5.py`.

## What I did not read

- `AUDIT-4-bulk-B.md` and `audit-bulk/B/` (audit of [D] by the author of the object). Single lines of the report appeared in results of text searches. The program `rerun_all.sh` runs programs of this folder without showing them to me.
- `audit-uniform-2/` and `AUDIT-8-uniform-second.md` (second audit, by another agent, under way since 20:06). I have only seen the names of the files.

## Programs (`num/`)

`partA_sup.py`, `partA_nolog.py`, `count12.py` (Section 1, Part A); `partB_block.py` (one block); `partC_cell.py`, `partC_fixed.py`, `partC_fixed2.py`, `partC_identity.py` (one cell, identity (C.6), drift); `partD_lyap.py`, `partD_match.py`, `partD_match_guarded.py` (the same program, importable), `partD_match2.py`, `partD_match3.py`, `partD_match4.py`, `partD_match5.py` (Lyapunov exponent); `partD_rot.py`, `rot.c` (rotation number); `partD_conv.py` (good convergents); `make_tables.py` and `tables.md` (tables of tests 8 and 9); `rerun_all.sh`, `rerun/` (reruns of the author's programs). Each program `X.py` has the output `out_X.txt`. They use `common.py`, `lib.c`, `lemma1_discrete_functions.py`, `lyaplib.py`, `lyap8.c` from my audit of [D] (`audit-bulk/A/`).
