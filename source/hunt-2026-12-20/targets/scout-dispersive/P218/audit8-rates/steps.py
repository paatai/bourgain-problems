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
import math


def g(s, logR, d):
    """max(0, max_j [6 log(1+j^2 R^(d+1)) - s j]) over integers j >= 1."""
    j0 = 12 / s
    cands = {1, 2}
    if j0 > 1:
        cands |= {math.floor(j0), math.floor(j0) + 1}
    best = 0.0
    for j in cands:
        t = 2 * math.log(j) + (d + 1) * logR
        best = max(best, 6 * (t + math.log1p(math.exp(-t))) - s * j)
    return best


def min_sigma(logX, logR, d):
    """smallest s with n_q g(s) <= X (bisection; g is decreasing)."""
    logn = math.log(2) + d * logR

    def ok(s):
        v = g(s, logR, d)
        return v == 0 or math.log(v) + logn <= logX

    lo, hi = 1e-6, 20 * (d + 1) * logR + 50
    if ok(lo):
        return 0.0
    for _ in range(45):
        mid = (lo + hi) / 2
        if ok(mid):
            hi = mid
        else:
            lo = mid
    return hi


def total_loss(loglam, logR, d, qstep):
    """losses 2 sigma, added until a loss of 1e-6 is enough (then log(1/eh) > c n_q log R)."""
    logX, tot, n = math.log(300) + loglam, 0.0, 0
    while True:
        s = min_sigma(logX, logR, d)
        if s == 0.0:
            return tot, n
        tot += 2 * s
        n += 1
        logX += math.log(qstep)


def min_lambda(logR, d, qstep):
    lo, hi = 0.0, math.log(1e6) + 2 * math.log(logR)
    for _ in range(16):
        mid = (lo + hi) / 2
        if total_loss(mid, logR, d, qstep)[0] <= math.exp(mid) / 10:
            hi = mid
        else:
            lo = mid
    return math.exp(hi), total_loss(hi, logR, d, qstep)[1]


print("smallest lam_q / (log R_q)^2 for one ring (number of steps with a loss in brackets);")
print("asymptotic value 120 d (d+1)/log(factor per step)")
for d in (1, 2):
    for qstep in (1.2, 2.0):
        row = []
        for logR in (50, 100, 300, 1000):
            lam, n = min_lambda(float(logR), d, qstep)
            row.append("log R = %d: %.1f (%d)" % (logR, lam / logR ** 2, n))
        print("d = %d, factor %.1f, asymptotic %.0f:  %s"
              % (d, qstep, 120 * d * (d + 1) / math.log(qstep), ";  ".join(row)), flush=True)
