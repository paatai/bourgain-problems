"""AUDITOR2: small-N constants used in ALT.md (Lemma 2: sigma_1 >= 0.49 N; Lemma D step 1: sigma_2/N <= 2.1/N^2;
Lemma 4: sigma^2 >= N^2/5, |F| <= 0.05, |F'| >= 1.9|q|/N^2; Lemma 5: (4/pi)^{1/2}(2+||A||^2)^{1/4} <= 1.2 N^{1/2}).
Shell parameters N need not be integers (Theorem A uses N 2^{-j} >= 10).  Run: python3 smallN_a2.py
"""
import math

worst = {}


def upd(key, val, N):
    if key not in worst or val < worst[key][0]:
        worst[key] = (val, N)


Ns = [n / 8 for n in range(6 * 8, 64 * 8 + 1)]  # N in [6, 64], step 1/8
for N in Ns:
    lo = math.ceil(N * N / 4)          # ||A||^2 integer in [N^2/4, N^2)
    hi = math.ceil(N * N) - 1
    for f2 in range(lo, hi + 1):
        if f2 < 2:
            continue
        s1 = math.sqrt((f2 + math.sqrt(f2 * f2 - 4)) / 2)   # det = 1: sigma_1^2 + sigma_2^2 = f2, sigma_1 sigma_2 = 1
        s2 = 1 / s1
        upd("sigma1/N - 0.49 (>=0 required)", s1 / N - 0.49, N)
        upd("2.1/N^2 - sigma2/N (>=0)", 2.1 / N ** 2 - s2 / N, N)
        upd("1.2 sqrt(N) - (4/pi)^.5 (2+f2)^.25 (>=0)", 1.2 * math.sqrt(N) - math.sqrt(4 / math.pi) * (2 + f2) ** 0.25, N)
    # Lemma 4, case |q| < N/100, |h| <= 1 <= |q|: worst cases over sigma in the allowed range
    for q in [1.0, N / 100 * 0.999] if N / 100 > 1 else [1.0]:
        if q >= N / 100:
            continue
        for h in [0.0, 1.0 / q]:
            smin2 = N * N / 4 - h * h - q * q
            upd("sigma^2 - N^2/5 (>=0)", smin2 - N * N / 5, N)
            for sg2 in [smin2, (N * N - h * h - q * q) * 0.999999]:
                sg = math.sqrt(sg2)
                F = 2 * sg * q / (sg2 + h * h - q * q)
                Fp = 2 * q * (sg2 + q * q - h * h) / (sg2 + h * h - q * q) ** 2
                upd("0.05 - |F| (>=0)", 0.05 - abs(F), N)
                upd("|F'| - 1.9 q/N^2 (>=0)", Fp - 1.9 * q / N ** 2, N)
    # case q in [1, N/100) generically: scan q on a grid
    if N / 100 > 1:
        for t in range(1, 50):
            q = 1 + (N / 100 - 1) * t / 50
            for h in [0.0, 1.0 / q]:
                smin2 = N * N / 4 - h * h - q * q
                for sg2 in [smin2, (N * N - h * h - q * q) * 0.999999]:
                    sg = math.sqrt(sg2)
                    F = 2 * sg * q / (sg2 + h * h - q * q)
                    Fp = 2 * q * (sg2 + q * q - h * h) / (sg2 + h * h - q * q) ** 2
                    upd("0.05 - |F| (>=0)", 0.05 - abs(F), N)
                    upd("|F'| - 1.9 q/N^2 (>=0)", Fp - 1.9 * q / N ** 2, N)

# Lemma 4, case 1 <= |q| < N/100 (non-empty only for N > 100): grid over N, q, h, sigma
for e in range(0, 400):
    N = 100.5 * (10 ** (4 * e / 400))
    for t in range(0, 60):
        q = 1 + (N / 100 - 1) * (t / 60) ** 2 * 0.9999
        for h in [0.0, 0.5 / q, 1.0 / q]:
            smin2 = max(N * N / 4 - h * h - q * q, 0)
            upd("L4: sigma^2 - N^2/5 (>=0)", smin2 - N * N / 5, N)
            smax2 = N * N - h * h - q * q
            for u in range(0, 21):
                sg2 = smin2 + (smax2 - smin2) * u / 20 * 0.999999
                sg = math.sqrt(sg2)
                F = 2 * sg * q / (sg2 + h * h - q * q)
                Fp = 2 * q * (sg2 + q * q - h * h) / (sg2 + h * h - q * q) ** 2
                upd("L4: 0.05 - |F| (>=0)", 0.05 - abs(F), N)
                upd("L4: |F'|/(q/N^2) - 1.9 (>=0)", Fp / (q / N ** 2) - 1.9, N)
                upd("L4: 0.5*|F'|/(1+F^2)/(q/N^2) - 0.94 (>=0)", 0.5 * Fp / (1 + F * F) / (q / N ** 2) - 0.94, N)

for k, (v, N) in sorted(worst.items()):
    print(f"{k:45s} min = {v:+.6g} at N = {N}")
