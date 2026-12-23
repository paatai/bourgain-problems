# AI-generated (hostile audit, 22 Dec 2026). Bibliographic data by title from Crossref.
import json, urllib.parse, urllib.request, time
Q = [
 ("Haus-Thomann", "Dynamics on resonant clusters for the quintic non linear Schrodinger equation", "Haus"),
 ("Haus-Procesi KAM", "KAM for beating solutions of the quintic NLS", "Haus"),
 ("Haus-Procesi APDE", "Growth of Sobolev norms for the quintic NLS on T2", "Haus"),
 ("Giuliani", "Sobolev norms explosion for the cubic NLS on irrational tori", "Giuliani"),
 ("Giuliani circle", "Transfers of energy through fast diffusion channels in some resonant PDEs on the circle", "Giuliani"),
 ("BCGW", "Almost global existence for some Hamiltonian PDEs with small Cauchy data on general tori", "Bernier"),
 ("BCGW SP", "Exponential stability of solutions to the Schrodinger-Poisson equation", "Bernier"),
 ("BFG", "Rational normal forms and stability of small solutions to nonlinear Schrodinger equations", "Bernier"),
 ("Faou-Grebert", "A Nekhoroshev-type theorem for the nonlinear Schrodinger equation on the torus", "Faou"),
 ("BMP", "An abstract Birkhoff normal form theorem and exponential type stability of the 1d NLS", "Biasco"),
 ("Bambusi", "Nekhoroshev theorem for small amplitude solutions in nonlinear Schrodinger equations", "Bambusi"),
 ("Poschel", "On Nekhoroshev estimates for a nonlinear Schrodinger equation and a theorem by Bambusi", "Poschel"),
 ("Bourgain-Kaloshin", "On diffusion in high-dimensional Hamiltonian systems", "Bourgain"),
 ("Guardia-Haus-Procesi", "Growth of Sobolev norms for the analytic NLS on T2", "Guardia"),
 ("Grebert-Thomann", "Resonant dynamics for the quintic nonlinear Schrodinger equation", "Grebert"),
 ("Carles-Faou", "Energy cascades for NLS on the torus", "Carles"),
 ("Bernier-Camps", "Long time stability for cubic nonlinear Schrodinger equations on non-rectangular flat tori", "Bernier"),
 ("Nguyen", "On the resonant dynamics of KAM tori quintic NLS linear stability", "Nguyen"),
 ("Liu-Xiang", "Exact global control of small divisors in rational normal form", "Liu"),
]
for name, t, a in Q:
    u = "https://api.crossref.org/works?rows=3&query.bibliographic=%s&query.author=%s" % (urllib.parse.quote(t), urllib.parse.quote(a))
    try:
        r = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40))
        print("##", name)
        for it in r["message"]["items"]:
            print("  ", (it.get("title") or [""])[0][:110], "|", (it.get("container-title") or [""])[0], "|", it.get("volume"), it.get("issue"), it.get("page") or it.get("article-number"), "|", it.get("issued", {}).get("date-parts", [[None]])[0][0], "|", it["DOI"])
    except Exception as e:
        print("##", name, "ERR", e)
    time.sleep(1.0)
