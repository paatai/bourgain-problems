# P257, second step: K(disc) <= C N log(2+N), hence K_phi <= C_M E log E

Coordinator's notes, 22 December 2026. HEURISTIC PLAN, nothing here is proved or audited. Every step has to be checked and written in full.

## Goal
The proved local bound (targets/nodal-curvature/CONSTRUCTOR.md and BLIND.md) is K(Z in disc) <= C (1+N)^2, N = doubling index of the disc of radius
eps E^{-1/2}. Sum over the discs: E * average(N^2) <= C E^{3/2}, because N <= C sqrt(E) and average(N) <= C.
If the local bound is C (1+N) log(2+N), the same two inputs give K_phi <= C_M E log E (torus bound of Bourgain and Rudnick: E).

Numerics (coord script curv.py): u = Re f, f = sum a_k (sqrt(N) z)^k / sqrt(k!) random: K/(N log N) = 1.29, 1.08, 1.03, 0.97, 0.91 for N = 10, 20, 40, 80, 160.
So N log N is the right size for the disc (lower bound: a critical point in a strong field F: lines at distance d turn by 1/(F d), there are F d of
them, one unit per dyadic scale between 1/F and the distance to the next critical point).

## Harmonic model
u = Re f in a disc, g = f', W = g'/g = f''/f' = sum_j 1/(z-c_j) + h, at most CN critical points c_j, |h|, |h'| <= CN. Unit tangent tau of
Z = {u=0}: g tau in iR. Curvature kappa = |Im(tau W)|.

(I) Exact formula. Put P = g/W = f'^2/f'', c0 = f - P ("constant of the osculating exponential c0 + A exp(W z)"), Y = 1/W. Then c0' = g W'/W^2 = -g Y'.
    On Z:  kappa = |W| |Re c0| / |f - c0| = |W| |Re c0| / |P|,   and along Z:  |d(Re c0)/ds| = |g| |Im Y'|, so (1/|P|)|d Re c0| = |W| |Im Y'| ds.
    In the region where |Y'| = |W'|/|W|^2 is small (WKB region), |P| changes along Z like exp(-|W| s), so integration by parts gives
    int_Z kappa ds <= pi * (number of U-turns) + C int_Z |W| |Im Y'| ds.   U-turn = place where |Re c0| is comparable to |P|.
(II) Lines have density |W|/pi in the WKB region and Im Y' is harmonic there (mean value), so
    int_Z |W||Im Y'| ds <= C int int |W|^2 |Im Y'| dA = C int int |Im(W' conj(W)/W)| dA.
    Claim: this is <= C N log(2N). Pointwise identity (h = 0): with a_j = 1/(z-c_j) = e^{i arg W}(x_j + i y_j) one has sum y_j = 0 and
    |Im(W' conj(W)/W)| = 2 |sum x_j y_j|. For a cluster of m points seen from distance r in an outer field F the dyadic annulus contributes about
    min(m, rF) (lines m or rF, turning rF/m or m/(rF)).
    Telescoping lemma: m_k = mu(D(c,2^-k)) for a point c of the support, M_k = sum_{i>=1} 2^{-i} m_{k-i}; M_{k+1} = (m_k + M_k)/2, x_k = m_k/M_k <= 1,
    min(1, M_k/m_k - 1) <= 2(1-x_k) <= 4 log(M_k/M_{k+1}), so the sum over ALL scales k is <= 4 log(CN), however many scales there are.
    The deviation of a cluster from a pure power (second moment about its centroid) telescopes in the same way: (a-b)/a <= log(a/b).
(III) U-turns: f is close to a constant c* with Re c* != 0 on one side. Let Omega be the component of {|f - c*| < |Re c*|/2}; it is simply connected,
    f : Omega -> disc has degree d, Omega contains d-1 critical points, the number of U-turns along its boundary is about d, and d >= 2 because in the
    WKB region arg P turns many times. Different Omega are disjoint (or choose a disjoint subfamily). Parts cut by the boundary circle: use a good
    radius t with int_{|z|=t} |W| ds <= CN and argument principle for g (Gauss-Bonnet with corners; short arcs need a tree argument). Goal: <= CN.
(IV) Outside the WKB region: discs on which |W| * radius <= C, each with K <= C; count them by zeros of W (at most CN zeros of f''), by the critical points
    and by the budget of (II). Pure power regime of a cluster with small m (W = m/w + small, m < 1/eps_0): use the coordinate zeta = log(z-c), where the field is
    m+1 + small, so that only the deviation counts, not the number of scales.

## Variable coefficients
As in BLIND.md: w = u/p, p positive solution, G = 2 d_z w = F e^s, F holomorphic, dbar s = q bounded. Use W = F'/F and the real function a = Re(G/W) in place of
Re c0 (on Z = {w=0}). Then |da| <= |G| |Im(W'/W^2)| ds + C |G| (|ds/dz| + |q|)/|W| ds on Z. The extra terms cost int_Z (|grad s| + |q|) ds <= C N (length of Z times a
bounded or logarithmic factor). For (III) use w + i w*, p^2 grad w = rotated grad w* (quasiregular, Stoilow), or the holomorphic F.

## Optional, only if time remains
- A distribution bound |{x : N(x) > s}| <= C s^{-1-delta} would remove the logarithm: K_phi <= C_M E. For harmonic functions the weak L^2 bound holds
  (Riesz potential of the critical points). For eigenfunctions on analytic surfaces I do not know it.
