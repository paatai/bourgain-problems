"""As t6_bands.py, other parameters and another frequency (sqrt2-1), s = c*zeta_*."""
import numpy as np, t6_bands as t
for lam, u in ((6., 16.3), (.5, 5.2), (2.5, 9.1), (2.5, 30.)):
    t.lam = lam
    for c in (.01, .03):
        for zs in (.2, .05, .0125):
            row = []
            for p, q in ((29, 70), (70, 169)):
                B = [t.bands(p, q, c * zs, u, .0123 + j / (3 * q)) for j in range(3)]
                row.append((t.measure(B, u, u + zs, 'cap') / zs, t.measure(B, u, u + zs, 'cup') / zs))
            print(f"lam={lam} u={u} (4+2lam={4+2*lam}) s={c}*zeta_* zeta_*={zs:<7} lam*u*sin(pi s)={lam*u*np.sin(np.pi*c*zs):.3f}: " + "  ".join(f"q={q}: cap {r[0]:.4f} cup {r[1]:.4f}" for q, r in zip((70, 169), row)), flush=True)
