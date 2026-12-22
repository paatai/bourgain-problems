"""P218, audit of Section 16, item 50: what the KAM step of Section 12 costs in ONE ring,
if the losses may be chosen freely (different in every step) and the radii are arbitrary.

One ring q with n_q = 2 R_q^d modes. The KAM step (Prop. 24, 29) needs
    kap0 * log L_step <= log(1/eh),
    log L_step >= n_q * g(sigma),   g(s) = max(0, max_{j>=1} [6 log(1+j^2 R^(d+1)) - s j]),
where sigma is the loss in every angle of the ring, W_k is as in (11.7), and the factor
(1+|k|)^2 is dropped (this only helps the scheme). kap0 = 1 is taken (this also helps).
log(1/eh) starts with 300 lam_q (ring q has just been opened) and is multiplied by q_step
in every step (6/5 in the text; 2 for a quadratic scheme). Each step costs 2 sigma of the
strip lam_q/10. The script computes the smallest lam_q for which the strip suffices and
divides it by (log R_q)^2. If the quotient stays bounded from below, no choice of the
radii and of the losses gives lam_q = (log R_q)^kappa with kappa < 2.
"""
import mpmath as mp

mp.mp.dps = 40


def g(s, logR, d):
    """max(0, max_j [6 log(1+j^2 R^(d+1)) - s j]) over integers j >= 1."""
    if s <= 0:
        return mp.inf
    best = mp.mpf(0)
    j0 = 12 / s
    cands = {1, 2, 3}
    if j0 > 1:
        cands |= {int(mp.floor(j0)), int(mp.floor(j0)) + 1}
    for j in cands:
        if j >= 1:
            v = 6 * (2 * mp.log(j) + (d + 1) * logR
                     + mp.log(1 + mp.exp(-2 * mp.log(j) - (d + 1) * logR))) - s * j
            best = max(best, v)
    return best


def min_sigma(logX, logR, d):
    """smallest s with n_q g(s) <= X (bisection; g is decreasing)."""
    logn = mp.log(2) + d * logR
    lo, hi = mp.mpf(10) ** (-12), 20 * (d + 1) * logR + 50
    if g(lo, logR, d) == 0 or mp.log(g(lo, logR, d)) + logn <= logX:
        return mp.mpf(0)
    for _ in range(90):
        mid = (lo + hi) / 2
        v = g(mid, logR, d)
        if v == 0 or mp.log(v) + logn <= logX:
            hi = mid
        else:
            lo = mid
    return hi


def total_loss(loglam, logR, d, qstep):
    logX = mp.log(300) + loglam
    tot, n, full = mp.mpf(0), 0, None
    while True:
        s = min_sigma(logX, logR, d)
        tot += 2 * s
        n += 1
        logX += mp.log(qstep)
        if s < mp.mpf(10) ** (-6) or n > 200000:
            return tot, n


def min_lambda(logR, d, qstep):
    lo, hi = mp.mpf(0), mp.log(10 ** 6) + 2 * mp.log(logR)
    for _ in range(18):
        mid = (lo + hi) / 2
        tot, _n = total_loss(mid, logR, d, qstep)
        if tot <= mp.exp(mid) / 10:
            hi = mid
        else:
            lo = mid
    return mp.exp(hi)


print("smallest lam_q / (log R_q)^2 for one ring; asymptotic value 120 d (d+1)/log(qstep)")
for d in (1, 2):
    for qstep in (mp.mpf(6) / 5, mp.mpf(2)):
        asym = 120 * d * (d + 1) / mp.log(qstep)
        row = []
        for logR in (50, 100, 300, 1000):
            lam = min_lambda(mp.mpf(logR), d, qstep)
            row.append("log R = %d: %s" % (logR, mp.nstr(lam / logR ** 2, 5)))
        print("d = %d, factor per step %s, asymptotic %s;  %s"
              % (d, mp.nstr(qstep, 3), mp.nstr(asym, 5), ";  ".join(row)), flush=True)
