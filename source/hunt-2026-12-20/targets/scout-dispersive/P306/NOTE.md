# P306, note (scout-dispersive, 22 December 2026)

Question (Bourgain, arXiv:1303.2881, Section 5): is there a compact manifold other than a flat torus where the random wave model is realized by explicit eigenfunctions?

Plan: S^d. Zonal functions p_l(<x,y_j>) with N = N(l) poles behave near a typical x like N plane waves with directions omega(x,y_j) and phases (l+(d-1)/2) dist(x,y_j). (1) Joint equidistribution of the phases: moments of order n involve only
integer combinations of at most n directions, V_k(x) = sum k_j w_j(x); measure of {|V_k| small} by an algebraic trick (product over all signs is a polynomial, Remez inequality on great circles). So N may be as large as l^{o(1)}. (2) Central limit theorem as N -> infty,
spectral measure = law of the directions weighted by sin^{-(d-1)}: uniform iff the pairs +-y_j are equidistributed (all even Funk-Hecke multipliers of sin^{-(d-1)} are positive). (3) Nodal domains: sandwich as in Sodin/Ingremeau; large domains are counted by hyperplane sections and Bezout (works in every dimension).

Load-bearing: Lemma 3 (transversality), Proposition 5, Step 6 of Section 5.
