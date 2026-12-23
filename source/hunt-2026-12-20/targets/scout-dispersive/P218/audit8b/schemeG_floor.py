# Where does the floor of the active monomials with alpha != beta come from (schemeG.py)?  If it comes from the inactive boundary mode 3 (class (C) of Lemma 39), it must scale like the square of the coupling of mode 3.
import io, contextlib, re, numpy as np, schemeG as G
V = [.93, -.41, .214, .210, -.75, .55]
print("p = 2, rho = 1e-2, NF = 3; coupling of the boundary mode a_3 = max over x of |phi_1(x) phi_3(x)|")
for eps in (.04, .02, .01, .005):
    H = np.diag(V) + eps * (np.eye(6, k=1) + np.eye(6, k=-1)); E, W = np.linalg.eigh(H[:3, :3]); W = W[:, np.argsort(np.abs(W).argmax(0))]; cpl = np.abs(W[:, 0] * W[:, 2]).max()
    b = io.StringIO()
    with contextlib.redirect_stdout(b): G.run(2, eps, V, 1e-2)
    act = [float(x) for x in re.findall(r"other monomials in the active modes ([\d.e+-]+)", b.getvalue())]; bd = [float(x) for x in re.findall(r"inactive boundary mode ([\d.e+-]+)", b.getvalue())]
    e = re.search(r"\(e\): max.*? = ([\d.e+-]+) = ", b.getvalue()).group(1)
    print("eps = %.3f: a_3 = %.1e; active, alpha != beta, D = 3, 4, 5: %s; with the boundary mode: %s; error in (e) %s" % (eps, cpl, " ".join("%.1e" % x for x in act), " ".join("%.1e" % x for x in bd), e), flush=True)
