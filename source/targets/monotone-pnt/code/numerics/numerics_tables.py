"""Condensed tables for NUMERICS.md (written to results/NUMERICS_TABLES.md). NUMERICAL."""
import json
import math
import os

import numpy as np

import summarize as S


def headline():
    ex, fam, se = S.load("exact_n*.json"), S.load("families_n*.json"), S.load("search_n*.json")
    rows = []
    for n in sorted(set(ex) | set(fam)):
        if n in ex:
            a, b = ex[n]["max"]["opt"], ex[n]["min"]["opt"]
            emax, emin, src = a["E"], b["E"], "exact"
            cmax = f"{emax:+.4f} (mu {a['mu']:.3f}, R {a['R']:.3f})"
            cmin = f"{emin:+.4f} (mu {b['mu']:.3f}, R {b['R']:.3f})"
        else:
            adv = fam[n]["rows"]
            cands_p = [(r["E"], r["mu"], r["R"]) for r in adv if r["kind"] == "adv+"]
            cands_m = [(r["E"], r["mu"], r["R"]) for r in adv if r["kind"] == "adv-"]
            if n in se:
                for side, L in (("max", cands_p), ("min", cands_m)):
                    bst = se[n]["flip"][side]["best"]
                    L.append((bst["E"], bst["mu"], bst["R"]))
            emax, mua, Ra = max(cands_p)
            emin, mub, Rb = min(cands_m)
            src = "construction (lower bound)"
            cmax = f"{emax:+.4f} (mu {mua:.3f}, R {Ra:.3f})"
            cmin = f"{emin:+.4f} (mu {mub:.3f}, R {Rb:.3f})"
        m = max(abs(emax), abs(emin))
        nat = [r for r in fam[n]["rows"] if not r["kind"].startswith("adv")] if n in fam else []
        natE = f"{max(abs(r['E']) for r in nat):.1e}" if nat else "--"
        natR = f"{max(abs(r['R'] - 1) for r in nat if r['mu'] >= 0.05):.1e}" if nat else "--"
        rows.append([n, cmax, cmin, f"{m * math.sqrt(n):.3f}", f"{S.two_layer_heuristic(n) * math.sqrt(n):.3f}",
                     natE, natR, src])
    return S.table(["n", "sup_f E(f)", "inf_f E(f)", "sqrt(n) max abs(E)", "sqrt(n) H_n (two-layer heuristic)",
                    "natural families: max abs(E)", "natural, mu>=0.05: max abs(R-1)", "source"], rows)


KEEP = ["thr |x|>=n/2+-1sqrt(n)", "thr |x|>=n/2+0sqrt(n)", "thr |x|>=n/2+0.5sqrt(n)", "thr |x|>=n/2+1sqrt(n)",
        "thr |x|>=n/2+1.5sqrt(n)", "wthr uniform w, top 50%", "wthr uniform w, top 10%", "wthr exponential w, top 10%",
        "wthr geometric r=1.3, top 50%", "wthr geometric r=1.6, top 10%", "interval x>=0.9*2^n (r=2)",
        "tribes w=3 consecutive", "random DNF width 3,", "random DNF width 4,", "random DNF width 8,",
        "random DNF width 4,  (sparse)", "junta: maj of digits 1..9", "junta: >=7 of digits 1..9",
        "junta: maj of top 9 digits", "junta: random monotone, top 12 digits", "AND: low half >= med, high half >= med",
        "AND: low half >= med-2, high half >= med+2", "OR: low half >= med+1, high half >= med+1",
        "quadratic: sum x_j x_{j+1} >= (n-2)/4", "upclose primes |p|<=3", "upclose odd composites |x|<=3"]


def natural_detail(ns=(16, 20, 24, 28)):
    fam = S.load("families_n*.json")
    by = {}
    for n in ns:
        for r in fam[n]["rows"]:
            if not r["kind"].startswith("adv"):
                by.setdefault(S.stem(r["name"]), {})[n] = r
    rows = []
    for s in KEEP:
        if s not in by:
            continue
        cells = [S.pretty(s)]
        for n in ns:
            r = by[s].get(n)
            cells.append(f"{r['mu']:.3g} / {r['R'] - 1:+.1e} / {r['E']:+.1e}" if r else "--")
        rows.append(cells)
    return S.table(["family"] + [f"n={n}: mu / R-1 / E" for n in ns], rows)


def exact_compact():
    ex = S.load("exact_n*.json")
    rows = []
    for n in sorted(ex):
        a, b = ex[n]["max"], ex[n]["min"]
        H = S.two_layer_heuristic(n)
        rows.append([n, f"{a['opt']['E']:+.4f}", f"{a['opt']['mu']:.3f}", f"{a['opt']['R']:.3f}", f"{a['opt']['I']:.2f}",
                     f"{a['opt']['E'] / H:.2f}", f"{a['construction']['two_layer']['E'] / a['opt']['E']:.4f}",
                     f"{b['opt']['E']:+.4f}", f"{b['opt']['mu']:.3f}", f"{b['opt']['R']:.3f}", f"{b['opt']['I']:.2f}",
                     f"{b['construction']['two_layer']['E'] / b['opt']['E']:.4f}",
                     f"{max(abs(a['opt']['E']), abs(b['opt']['E'])) * math.sqrt(n):.3f}"])
    return S.table(["n", "E_max", "mu", "R", "I", "E_max/H_n", "two-layer/E_max", "E_min", "mu", "R", "I",
                    "two-layer/E_min", "sqrt(n) max abs(E)"], rows)


def terms_ratio(n, o):
    return abs(o["E"]) / (o["mu"] * math.sqrt(math.log(n) / n) + o["I"] / n + 1 / n)


def terms_compact():
    ex = S.load("exact_n*.json")
    worst_n = max(ex, key=lambda n: max(terms_ratio(n, ex[n][t]["opt"]) for t in ("max", "min")))
    rows = []
    for n in sorted(ex):
        if n % 2 and n not in (max(ex), worst_n):
            continue
        for tag in ("max", "min"):
            o = ex[n][tag]["opt"]
            a1 = o["mu"] * math.sqrt(math.log(n) / n)
            a2 = o["I"] / n
            B = a1 + a2 + 1 / n
            L = math.sqrt(o["I"]) * n ** (-2 / 7) * math.log(n)
            rows.append([n, tag, f"{abs(o['E']):.4f}", f"{a1:.4f}", f"{a2:.4f}", f"{1 / n:.4f}", f"{abs(o['E']) / B:.2f}",
                         f"{L:.2f}", f"{n ** (-1 / 28) * math.log(n):.2f}"])
    return S.table(["n", "side", "abs(E)", "mu sqrt(log n/n)", "I/n", "1/n", "abs(E)/(sum of the three)",
                    "sqrt(I) n^(-2/7) log n", "n^(-1/28) log n"], rows)


def frontier_compact():
    pa = S.load("param_n*.json")
    rows = []
    for n in sorted(pa):
        P = [r for r in pa[n] if not r.get("empty")]
        hi = [r for r in P if r["sign"] > 0]
        lo = [r for r in P if r["sign"] < 0]
        cells = [n]
        for mu0 in (0.2, 0.1, 0.05):
            ub = min((r["value"] + S.MARGIN) / (2 * mu0) + r["t"] / 2 for r in hi)
            lb = max(r["t"] / 2 + (r["value"] - S.MARGIN) / (2 * mu0) for r in lo)
            fhi = max([r["R"] for r in hi if r["mu"] >= mu0], default=float("nan"))
            flo = min([r["R"] for r in lo if r["mu"] >= mu0], default=float("nan"))
            fmt = lambda x: f"{x:.3f}" if x == x else "--"
            cells.append(f"[{max(lb, 0):.3f}, {ub:.3f}] (found {fmt(flo)}, {fmt(fhi)})")
        rows.append(cells)
    return S.table(["n", "mu >= 0.2: certified R range (found)", "mu >= 0.1", "mu >= 0.05"], rows)


def shadow_compact():
    fam, ex = S.load("families_n*.json"), S.load("exact_n*.json")
    rows = []
    for n in sorted(set(fam) | set(ex)):
        if n not in fam and n % 2:
            continue
        nat = [r for r in fam.get(n, {}).get("rows", []) if not r["kind"].startswith("adv")]
        adv = [r for r in fam.get(n, {}).get("rows", []) if r["kind"].startswith("adv")]
        opt = [ex[n][t]["opt"] for t in ("max", "min")] if n in ex else []
        allf = nat + adv + opt
        ok = all(r["S1_ok"] and r["S2_ok"] for r in allf)
        c = lambda L, k: f"{max(abs(r[k]) / n for r in L):.1e}" if L else "--"
        ca = lambda L, k: f"{max(abs(r[k]) for r in L):.2f}" if L else "--"
        rows.append([n, len(allf), "yes" if ok else "NO", c(nat, "dD"), c(nat, "dU"), c(adv + opt, "dD"),
                     c(adv + opt, "dU"), ca(adv + opt, "dD"), ca(adv + opt, "dU")])
    return S.table(["n", "#f", "S1 and S2 hold for all", "natural: max abs(dD)/n", "natural: max abs(dU)/n",
                    "adversarial+extremal: max abs(dD)/n", "max abs(dU)/n", "max abs(dD)", "max abs(dU)"], rows)


def walsh_compact():
    wa = S.load("walsh_n*.json")
    rows = []
    for n in sorted(wa):
        D = wa[n]
        W, B, Wc = D["W"], D["baseline"], D["W_cramer"]
        cells = [n, S.e2(D["hat_empty"] - 1), f"{D['max_hat_j']:.1e}"]
        for k in (1, 2, 3, 4):
            cells.append(f"{W[k]:.1e} ({W[k] / B[k]:.2f}; {Wc[k] / B[k]:.2f})")
        cells.append(f"{math.sqrt(W[n]):.4f}")
        cells.append(f"{D['identity']['maxdiff_D']:.0e}" if "identity" in D else "--")
        rows.append(cells)
    return S.table(["n", "hat L(empty) - 1", "max_{j>=1} abs(hat L({j}))"] +
                   [f"W_{k} (ratio to equal spreading; Cramer model ratio)" for k in (1, 2, 3, 4)] +
                   ["abs(hat L([n])) (top level)", "S3 identities: max error"], rows)


TEMPLATE = os.path.join(S.HERE, "NUMERICS_template.md")
TARGET = os.path.normpath(os.path.join(S.HERE, "..", "..", "NUMERICS.md"))


if __name__ == "__main__":
    parts = [("HEADLINE", headline()), ("NATURAL_DETAIL", natural_detail()), ("EXACT", exact_compact()),
             ("TERMS", terms_compact()), ("LARGE", S.sec_large()), ("RANDOM", S.sec_random()),
             ("FRONTIER", frontier_compact()), ("LAGRANGE", S.sec_lagrange()), ("SHADOW", shadow_compact()),
             ("WALSH", walsh_compact()), ("PARITY", S.sec_parity()), ("NATURAL_SUMMARY", S.sec_natural())]
    out = "\n".join(f"### {k}\n\n{v}" for k, v in parts)
    with open(os.path.join(S.RES, "NUMERICS_TABLES.md"), "w") as fh:
        fh.write(out)
    # NUMERICS.md = template with each line "<KEY>_TABLE" replaced by the generated table
    with open(TEMPLATE) as fh:
        text = fh.read()
    for k, v in parts:
        text = text.replace(f"\n{k}_TABLE\n", "\n" + v.rstrip("\n") + "\n")
    assert "_TABLE\n" not in text, "unfilled placeholder"
    with open(TARGET, "w") as fh:
        fh.write(text)
    print(f"wrote {TARGET} and results/NUMERICS_TABLES.md")
