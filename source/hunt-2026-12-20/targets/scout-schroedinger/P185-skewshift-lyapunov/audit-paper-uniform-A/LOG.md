# Log, hostile reading of the printed paper (almost every frequency), auditor A

Times: system clock (UTC), 22 December 2026. One core, no git, no change outside of this folder and `../AUDIT-PAPER-UNIFORM-A.md`.

- 20:49 frozen copies `v1-frozen.tex` (2dccc777...), `v1-frozen.pdf` (aef531ba...).
- 20:49 to 20:58 complete reading, comparison with `CONSTRUCTOR-5-uniform.md` (6255fc04...), [D] and [LB] version 2 (e64cec7e...), all formulas again by hand.
- 21:00 to 21:02 labels of [LB] version 2, comparison with [LE], sources on Bourgain 2002.
- 21:02 `t1_count.py`; 21:04 `t5_cell_growth.py`, `t5b_small_norm.py`; 21:04 to 21:12 `t2_prop16.py`; 21:08 to 21:12 `t3_excluded.py` (time limit 200 s, last case not finished); 21:14 `t4_conv.py`.
- 21:15 `fixes_A.py`: every OLD text occurs once in version 1; test build with all NEW texts: no warnings, 20 pages.
- 21:19 report written and verdict sent. Until then I had not read AUDIT-8, PAPER-V1-CHECK.md, audit-uniform-2/ or any version after version 1.
- 21:19 copy of the author's working version (9ec81c32...), 21:21 copy of the final version (11d84809...). For the comparison with version 1 I used `git diff --no-index` once, on two files of this folder. The order was "no git". It did not touch the repository; after that only `diff` and Python.
- 21:20 oversight found: the remark after (7.3) of version 1 is false (report, Section 9.1).
- 21:21 `t6_phases.py`, 21:22 `t6b_phases.py`: the dependence on chi_0 is real; a correction that I had planned was dropped. 21:23 `t7_dos.py`; 21:24 `t8_exponent.py`.
- 21:25 to 21:27 comparison with the new build of the companion paper (5ec08a5a...) and with its file in `papers/` (584c8000...); texts N1 to N3, `fixes_A2.py`, test build in /tmp: no warnings, 20 pages. In this step I read `AUDIT-PAPER-BULK.md` (items R2 to R4, found by a search), which is about the companion paper.
- 21:28 Section 9 added to the report.
