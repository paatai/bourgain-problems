# Log of auditor A (P185, Theorem D and Corollary E)

- 17:45  Request received. Protocol, object (sha256 799255cb...), sheet read. Copy in object_frozen.md.
- 17:46-17:55  First complete reading; every formula derived again by hand. Own verdict written (own-verdict-before-comparison.md) before opening `bulk/` or another audit.
- 17:52-17:58  `sec2_identities.py`: 182 cases, identities (2.1)-(2.6) and the paired part of Step 3 to 1.6e-58. `lemma1*.py`: exact cell matrices against the three-factor formula.
  First test (Euler error of the windows not separated): C/T + C_T sqrt(eps) in most cases, slower for 1/3 and 2/5. Second test (`lemma1_discrete.py`, `lemma1_corrected.py`): windows as discrete products with the resonant
  terms only and the known second order phase T sqrt(eps) removed: the rest decreases like 1/T in all cases, down to 0.7-0.9 percent for 2/5 and 3/7 at eps = 1e-10. Lemma 1 confirmed, open point closed.
