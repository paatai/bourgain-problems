"""Exact (rational) check of all exponents used in Section 2 of the object, N = 2..60.
Everything is written as in the text; Fractions only."""
from fractions import Fraction as F
import math
ok = True
def need(c, msg):
    global ok
    if not c:
        ok = False
        print("FAIL:", msg)
for N in range(2, 61):
    q = 1 + F(1, 2*(N-1))
    need(1 < q < 2, f"1<q<2, N={N}")
    need(q < F(N, N-1), f"q<N/(N-1), N={N}")
    need(q*(N-1) == F(2*N-1, 2) and q*(N-1) < N, f"q(N-1)=N-1/2<N, N={N}")
    C7 = 4*(F(N)/q + F(1, 2)) + 1
    # (d): i * t^{1-N/q} * i^{1/2} m^{1/4}, t = dl/i, m^{1/4} = i^{-C7/4}
    e2 = 1 + (F(N)/q - 1) + F(1, 2) - C7/4
    need(e2 == F(-1, 4), f"second term exponent {e2}, N={N}")
    # first term: i * t^{1-N/q} * i t^{N/q} = i^2 t = dl i
    need((1 - F(N)/q) + F(N)/q == 1, "t-power of the first term")
    # C_7 >= 0 and the b, R, core exponents
    need(F(2)/q - 1 > 0, "eps'^(2/q-1) bounded")
    need(F(1)/q > F(1, 2), "m^(1/q) <= m^(1/2) for m<=1")
    # Theorem C (i): t^{-1} (t^{q-N} I)^{1/q} = (t^{-N} I)^{1/q}
    for qq in (F(3, 2), q):
        need(-1 + (qq - N)/qq == F(-N)/qq, "Theorem C (i) power of t_j")
    # (ii) int A_iA_j : t_i^{1-N} t_j^{1-N} t_j^N = t_i^{1-N} t_j; sum_j t_j <= 2 t_i -> t_i^{2-N}
    need((1-N) + N == 1, "power of t_j in int A_i A_j")
    # Lemma 7 scaling: A(x,r) ~ r^{N-2}; |grad|_{L^q(S)} = (r^{q-N+1} int)^{1/q}
    # (2.1): Theta = r^{2-N}E ; r^{2-N} r^{N-2} = 1; mean over s of s^{q-N+1} int_{dB_s} -> t^{q-N} int_{B_t}
    need((q - N + 1) - 1 == q - N, "(2.1) power after the mean over s")
    # (D2): (i/(2^i eps))^{p-2} * eps^0: power of eps is 2-p, decay 2^{-(p-2)i}
print("N = 2..60: all exponents as stated:", ok)
# sums over the scales: finite for every al>0, p>2; crude size for N=3,4
for N in (2, 3, 4, 6):
    q = 1 + F(1, 2*(N-1)); C7 = float(4*(F(N)/q + F(1, 2)) + 1)
    for al in (0.125, 0.25, 0.5, 1.0):
        s = sum(i**(2*al+2+C7) * 2.0**(-2*al*i) for i in range(6, 4000))
        print(f"N={N} C_7={C7:.3f} al={al}: sum_i i^(2al+2+C7) 2^(-2al i) = {s:.3e} (finite)")
# J+1 >= k/8 : J = largest j with 2^{-j}/32 >= 2 eps^{1/8}
def J(k): return math.floor((k/8)/math.log(2) - 6)
kk = next(k for k in range(1, 2000) if all(J(m)+1 >= m/8 for m in range(k, 2000)))
print("J+1 >= k/8 for all integers k >=", kk, "(so eps_0 <= exp(-%d); allowed: eps_0 is 'as small as needed')" % kk)
