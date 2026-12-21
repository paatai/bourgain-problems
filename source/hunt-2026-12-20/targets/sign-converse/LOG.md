# sign-converse (P028): LOG (times UTC, 21 December 2026)

- 03:24 Start. Read ATTACK_PROTOCOL.md, sheet p028, project record (CONSTRUCTOR.md, AUDIT.md, BLIND1.md head),
  Lewko's AnalyticArguments.md, README.md, Challenge.lean, Verification.md.
- 03:45-03:55 Openness check. Searches: converse of Bourgain's sign theorem; citing works of JLMS 29 (1984);
  Lewko 2026 (arXiv:2606.06669 bounded torsion; github mrklwk/sidon-decomposition, commit da9acc7, 13 Dec 2026;
  Palomar registry entry PALOMAR-2026-12-15-000051, "The Sidon decomposition problem", Lean-checked, AI-developed);
  MathOverflow / Rademacher sign-system searches. Result: no treatment of the converse (2) => (1) found; the
  Sidon decomposition theorem (Lewko, AI-developed, Lean-checked) concerns a different question. P028 remains open.
  Lean sources read at the relevant places (refs/ Compression.lean, Sumset.lean, Density.lean, Growth.lean,
  Signs.lean, Expansion.lean): Lewko's lower bound `from_signs` uses only the hypothesis
  "for every sign vector eps there is a point w with |sum eps_x w(x)| >= 4t|A|" (Rademacher-type Sidon condition
  with +-1 coefficients), and the upper bound `sums_bound` holds in any abelian group.
