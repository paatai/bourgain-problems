"""Sanity check: FFT conjugate of g = cot(t/2) 1_{gam<|t|<bet} versus the closed form
(bet-gam)/pi + (1/pi) cot(x/2)[L_gam - L_bet]  (sign convention of ABGHV (5))."""
import numpy as np
from common import conj_truncated_cot

M = 2 ** 20
x = -np.pi + 2 * np.pi * (np.arange(M) + 0.5) / M
for gam, bet in [(0.05, 1.0), (0.01, 0.5), (0.2, 2.0)]:
    g = np.where((np.abs(x) > gam) & (np.abs(x) < bet), 1 / np.tan(x / 2), 0.0)
    c = np.fft.fft(g)
    k = np.fft.fftfreq(M, d=1.0 / M)
    # conjugate: multiplier -i sgn(k)
    gt = np.real(np.fft.ifft(-1j * np.sign(k) * c))
    formula = (bet - gam) / np.pi + conj_truncated_cot(x, gam, bet)
    mask = (np.abs(np.abs(x) - gam) > 1e-2) & (np.abs(np.abs(x) - bet) > 1e-2)
    err = np.max(np.abs(gt - formula)[mask])
    l1_fft = np.sum(np.abs(gt - (bet - gam) / np.pi)) * 2 * np.pi / M
    l1_formula = np.sum(np.abs(conj_truncated_cot(x, gam, bet))) * 2 * np.pi / M
    print(f"gam={gam} bet={bet}: max|fft-formula| away from jumps = {err:.2e}; "
          f"L1(h) fft={l1_fft:.5f} formula={l1_formula:.5f}; L1(g)={np.sum(np.abs(g))*2*np.pi/M:.5f}")
