# Remark in the proof of Lemma 18 (final text): "The sums over single intervals H have the size log(1/eta), but their total over the six intervals is bounded."
# d_m = (s^2 eta/8)[cot pi(rho-u_m) + cot pi(rho+u_m)], u_m = eta(m - 1/2 - c). Windows of half width T/sqrt(eta) around c - rho/eta, c, c + rho/eta; the two inner gaps are cut at their midpoints.
import numpy as np
s, T = 4., 3.
for r in (.12, .3):
    for eta in (1e-4, 1e-6, 1e-8):
        c = .37; w = T / np.sqrt(eta); e = r / eta; h = .5 / eta
        cuts = [(-h, -e - w), (-e + w, -e / 2), (-e / 2, -w), (w, e / 2), (e / 2, e - w), (e + w, h)]; S = []
        for a, b in cuts:
            m = np.arange(np.floor(a + c) + 1, np.floor(b + c) + 1); u = eta * (m - .5 - c)
            S.append(float(np.sum(s * s * eta / 8 * (1 / np.tan(np.pi * (r - u)) + 1 / np.tan(np.pi * (r + u))))))
        print("varrho = %.2f eta = %.0e: %s | total %.4f | log(1/eta) = %.1f" % (r, eta, "  ".join("%8.3f" % x for x in S), sum(S), np.log(1 / eta)))
