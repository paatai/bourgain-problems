# P302, note (scout-dispersive, 22 December 2026)

Question (BBZ, JEMS 2013, Remark after the continuity result): Lipschitz dependence of e^{-it(-Delta+V)} on V in L^p on other manifolds. Open part: T^d, d >= 3 (Kerdelhue, Remark 2.3), in particular p >= d/2.

Plan: (1) V(x) = cW(mx) keeps the L^p norm; on (2 pi/m)-periodic functions -Delta + V is m^2 H_0 + cW, and for m -> infty the propagator on an eigenspace becomes exp(-itc P_E W P_E). So continuity in L^p forces uniform L^{2p'} bounds
for eigenfunctions. (2) Converse by interpolation of spectral windows, uniform resolvent bounds for |Im z| >= Lambda and Kato smoothing. (3) Arithmetic at the critical exponent: r_3 and r_4 are irregular; for even d >= 6 add the peaks of
sum_{|k|^2 = lambda} e^{ikx} at the points 2 pi l/p, |l|^2 = 0 mod p, p | lambda, p = 1 mod 4. (4) Positive smoothness through decoupling (Strichartz at 2(d+2)/d with N^eps loss, frequency cubes, Galilean invariance).

Load-bearing checks: averaging error O(m^{-2}) uniform on [0,T] with constants that may depend on W; sum over windows needs p > p_0 strictly; duality exponents; disjointness of bumps; character sum for d even only.
