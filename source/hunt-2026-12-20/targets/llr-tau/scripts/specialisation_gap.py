"""Spectral gap of all specialisations tau -> t in F_p^* of the group
Gamma_tau = <u, v_tau>, u = [[1,1],[0,1]], v_tau = [[1,0],[tau,1]]  (tau transcendental: Gamma_tau has transcendental entries).

For every t the norm of P = (1/5)(1 + u + u^-1 + v + v^-1) on functions of sum zero on SL(2,p) is computed.
Illustration of Proposition 10 (most specialisations expand uniformly); numerical evidence only, no proof.
"""
import sys, time
import numpy as np
from product_gap import single

if __name__ == "__main__":
    primes = [int(x) for x in sys.argv[1:]] or [5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
    print(__doc__.split("\n")[0], __doc__.split("\n")[1])
    for p in primes:
        t0 = time.time()
        g = np.array([single(p, t)[0] for t in range(1, p)])
        o = np.argsort(-g)
        q = np.quantile(g, [0.5, 0.9])
        print(f"p={p:3d} |SL2|={p*(p*p-1):7d} norms: min={g.min():.4f} median={q[0]:.4f} 90%={q[1]:.4f} max={g.max():.4f} "
              f"worst t={[int(i)+1 for i in o[:4]]} [{time.time()-t0:.0f}s]", flush=True)
