# Own verdict, written before opening the files of the other readers

Written 22 December 2026, before opening CONSTRUCTOR.md, AUDIT-C.md, AUDIT-AB.md, BLIND.md or LOG.md.

Object: papers/p217-long-lubotzky-reid-property-tau.pdf
sha256 pdf 9b46bbe47cb3f5ebfce506a5cd478b77222ea3447036150f719978ac6b417af7
sha256 tex 05e0a43ae1ae0181aec0a777d773c1f4c9c195dfec9b9a95153e86f983a065da

- Theorem 1 (SL(2,C)): no error found. VALID.
- Theorem 2 (all n): no error found. VALID WITH MINOR FIXES (credits, two placeholders, one wording,
  one footnote on a small repairable gap in a quoted source).
- Theorem 2 is the whole conjecture of Long, Lubotzky and Reid (J. Topol. 1 (2008), p. 157).

Issues, most serious first:
1. Source gap: [SGV12, Prop. 17], first case, p. 19, says that the line of wedge^{dim h} h is not L-invariant
   if H is not normal. False if H is not normal but H^0 is (e.g. H finite and not central, L = SL_2,
   H = binary icosahedral group). [SGV12, Prop. 7] is used in Claim 2 of Step 1. Repair in five lines
   (a simple factor in which H is finite; elements of the free ping-pong group have infinite order there).
2. "belongs to none of the classes" (Section 1.3, Remark 20): proved for the class "Zariski dense subgroup
   with algebraic entries" only for the given representation and its conjugates.
3. Credits: Breuillard [Br15, Theorem 1.4] already gives an infinite family for all non virtually solvable
   groups (missing in the table); Salehi Golsefidy-Srinivas on gaps in products of two quasi-random groups
   (Trans. AMS 378 (2025)) and Becker-Breuillard arXiv:2512.15364 (mass on subvarieties) are missing.
