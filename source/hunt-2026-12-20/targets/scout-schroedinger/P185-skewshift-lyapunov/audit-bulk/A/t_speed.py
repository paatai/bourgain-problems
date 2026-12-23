import time, random; from lyaplib import *
rng = random.Random(1); t = time.time(); e0 = eps_generic(1, 1e-4); A = 6; lam = A * math.sqrt(e0); k = math.pi * .3; r = lyap(0, 1, e0, 2 * math.cos(k), lam, 10**7, rng); L = lam**2 / (16 * math.sin(k)**2)
print(r[0] / L, r[1] / L, "ns per site and orbit:", (time.time() - t) / (16 * 10**7) * 1e9)
