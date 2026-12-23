# P306, log (UTC, 22 December 2026)
- 07:53-08:04: literature: Bourgain 1303.2881, Ingremeau 1712.03431, Romaniega-Sartori 2011.03467, Enciso et al. 2502.01291, Sartori 2208.04208, Han 2209.03403, Garcia-Ruiz 2305.14906, Ingremeau-Rivera 2011.02943, Abert et al. 1810.05601, Nazarov-Sodin 1507.02017; local arXiv index; five web searches. No explicit example on a sphere found.
- 08:04-08:26: proof first with N(l) <= log log l (Jacobi-Anger expansion), then improved to N(l) = l^{o(1)} by moments; weights c_j; necessity of equidistribution; nodal count in all dimensions by sections.
- 08:26-08:40: written; hostile reread (signs, constants in Lemma 3 and 4, uniformity in x_0, frame, semicontinuity, Step 6). No gap found.
- code/checks.py (all identities confirmed), code/nodal.py (illustration).
- 09:23: Section 7 of CONSTRUCTOR.md now cites the clean rerun code/nodal_run2.out (l <= 200; the case l = 260 was not reached within the time limit). The first output file mixed two of my runs and was deleted. No statement or proof changed.
