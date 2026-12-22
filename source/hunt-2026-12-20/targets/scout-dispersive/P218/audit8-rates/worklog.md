# Work log, audit of Section 16 (P218, Theorem I and Corollary 44)

AI agent (hostile referee). Times are UTC of the machine (`date -u`), 22 December 2026.

- 18:24 order received. Hashes of the frozen files checked. Protocol read again.
- 18:24-18:45 Section 16 read twice. Sections 12 and 13 read line by line with one question: which relation between R_m, ell_m, rho_m is used here? Own list of rows. Sections 11, 14, 15, 17 and the theorem behind (P5) read for the parts that are quoted.
- 18:45 `s5.py` (S5). A first version gave a wrong threshold near kappa = 2 (floating point: j+1 = j for j > 10^16). Repaired with mpmath; the output agrees with the asymptotic formula.
- 18:51 `relations.py` (exponents, exact fractions, negative controls).
- 18:53 first complete version of `AUDIT8-RATES.md`; self-check, 11 corrections (numbers of rows, cross-references, wording of items 30, 44, 49).
- 18:56 first verdict sent to the coordinator.
- 18:57-19:01 second reading of the object, of Sections 11.1, 11.4, 12.1, 12.6-12.8. Correction: (S1) in case (1) needs L >= 400, not 100. (S3) for polynomial decay: fails only as "for every C".
- 19:01-19:13 `steps.py` (item 50). The first version (mpmath) was too slow and was stopped without output; the second one (floats) takes 25 seconds.
- 19:07-19:14 comparison with AUDIT8.md and AUDIT8-KAM.md (audits of Section 13, finished at 19:07) and with AUDIT8-LOC.md, AUDIT7.md, AUDIT7-KAM.md. No relation between the scales changes.
- 19:15 item 45: stronger statement for the modes that are not shell modes. Both scripts `relations.py`, `s5.py` run again: same output.
- Final version: see the status line of `AUDIT8-RATES.md`.

Not done: I did not look for errors in Theorems F, G, H that have nothing to do with the scales; no search in subscription databases.
