"""Collect results/*.json into markdown tables (results/TABLES.md). NUMERICAL."""
import glob
import json
import math
import os
import re

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
# closure weights are rint(2^16 Lambda_float32) - round(2^16 t): per-vertex error <= 2^-16 + 2e-6, i.e. at most
# 2^-17 + 1e-6 after dividing the sum over the 2^(n-1) odd points by 2^n
MARGIN = 1e-5


def load(pattern):
    out = {}
    for fn in sorted(glob.glob(os.path.join(RES, pattern))):
        m = re.search(r"_n(\d+)\.json$", fn)
        if m:
            out[int(m.group(1))] = json.load(open(fn))
    return out


def f4(x):
    return f"{x:.4f}"


def e2(x):
    return f"{x:+.2e}"


def table(header, rows):
    s = "| " + " | ".join(header) + " |\n|" + "|".join("---" for _ in header) + "|\n"
    for r in rows:
        s += "| " + " | ".join(str(c) for c in r) + " |\n"
    return s


def sec_sieve():
    fam = load("families_n*.json")
    rows = []
    for n in sorted(fam):
        D = fam[n]
        psi_odd = sum(l["sumL"] for l in D["layers"])
        rows.append([n, D["pi"], f"{D['psi'] / 2 ** n:.6f}", e2(psi_odd / 2 ** n - 1)])
    return table(["n", "pi(2^n) (= OEIS A007053)", "psi(2^n-1)/2^n", "E(1_odd) = psi_odd/2^n - 1"], rows)


def sec_natural():
    fam = load("families_n*.json")
    rows = []
    for n in sorted(fam):
        nat = [r for r in fam[n]["rows"] if not r["kind"].startswith("adv")]
        absE = sorted(abs(r["E"]) for r in nat)
        m05 = [abs(r["R"] - 1) for r in nat if r["mu"] >= 0.05]
        m01 = [abs(r["R"] - 1) for r in nat if r["mu"] >= 0.01]
        worst = max(nat, key=lambda r: abs(r["E"]))
        okS = all(r["S1_ok"] and r["S2_ok"] for r in fam[n]["rows"])
        rows.append([n, len(nat), f"{absE[-1]:.2e}", f"{np.median(absE):.1e}", f"{max(m05):.2e}", f"{max(m01):.2e}",
                     pretty(worst["name"]), "yes" if okS else "NO"])
    return table(["n", "#families", "max abs E", "median abs E", "max abs(R-1), mu>=0.05", "max abs(R-1), mu>=0.01",
                  "family attaining max abs E", "S1,S2 hold (all)"], rows)


def pretty(name):
    name = re.sub(r"n/2\+-", "n/2-", name)
    name = re.sub(r"n/2\+0sqrt\(n\)", "n/2", name)
    name = re.sub(r"([+-])1sqrt\(n\)", r"\1sqrt(n)", name)
    name = re.sub(r"(\d)sqrt\(n\)", r"\1 sqrt(n)", name)
    return name.replace("|", "\\|")


def stem(name):
    return re.sub(r"\(k=\d+\)|\d+ terms|l=\d+|layer \d+", "", name).strip()


def sec_natural_detail(ns=(16, 20, 24, 28)):
    fam = load("families_n*.json")
    ns = [n for n in ns if n in fam]
    stems = []
    by = {}
    for n in ns:
        for r in fam[n]["rows"]:
            if r["kind"].startswith("adv"):
                continue
            s = stem(r["name"])
            if s not in by:
                by[s] = {}
                stems.append(s)
            by[s][n] = r
    rows = []
    for s in stems:
        cells = [pretty(s)]
        for n in ns:
            r = by[s].get(n)
            cells.append(f"{r['mu']:.3g} / {r['R'] - 1:+.1e} / {r['E']:+.1e}" if r else "--")
        rows.append(cells)
    return table(["family"] + [f"n={n}: mu / R-1 / E" for n in ns], rows)


def two_layer_heuristic(n):
    """max_l 2(1-delta)(|L_l| + e^{-delta(l+1)} |L_{l+1}|)/2^n with delta = 2/(n ln 2) (idealised prime density)."""
    d, dl = n - 1, 2 / (n * math.log(2))
    return max(2 * (1 - dl) * (math.comb(d, l) + math.exp(-dl * (l + 1)) * math.comb(d, l + 1)) / 2 ** n
               for l in range(d))


def sec_exact():
    ex = load("exact_n*.json")
    rows = []
    for n in sorted(ex):
        D = ex[n]
        a, b = D["max"], D["min"]
        H = two_layer_heuristic(n)
        rows.append([n, f"{a['opt']['E']:+.4f}", f"{a['opt']['mu']:.3f}", f"{a['opt']['R']:.3f}", f"{a['opt']['I']:.2f}",
                     f"{a['opt']['E'] * math.sqrt(n):.3f}", f"{H:.4f} ({a['opt']['E'] / H:.2f})",
                     f"{a['construction']['two_layer']['E'] / a['opt']['E']:.4f}",
                     f"{b['opt']['E']:+.4f}", f"{b['opt']['mu']:.3f}", f"{b['opt']['R']:.3f}", f"{b['opt']['I']:.2f}",
                     f"{-b['opt']['E'] * math.sqrt(n):.3f}", f"{b['construction']['two_layer']['E'] / b['opt']['E']:.4f}",
                     f"{a['time']:.0f}+{b['time']:.0f}"])
    return table(["n", "E_max", "mu", "R", "I", "sqrt(n) E_max", "heuristic H_n (E_max/H_n)", "2-layer/exact",
                  "E_min", "mu", "R", "I", "sqrt(n) abs(E_min)", "2-layer/exact", "time (s)"], rows)


def sec_exact_terms():
    ex = load("exact_n*.json")
    rows = []
    for n in sorted(ex):
        for tag in ("max", "min"):
            o = ex[n][tag]["opt"]
            B = o["mu"] * math.sqrt(math.log(n) / n) + o["I"] / n + 1 / n
            L = math.sqrt(o["I"]) * n ** (-2 / 7) * math.log(n)
            rows.append([n, tag, f"{abs(o['E']):.4f}", f"{B:.4f}", f"{abs(o['E']) / B:.2f}", f"{L:.2f}",
                         f"{n ** (-1 / 28) * math.log(n):.2f}"])
    return table(["n", "side", "abs(E)", "B = mu sqrt(log n/n) + I/n + 1/n", "abs(E)/B",
                  "sqrt(I) n^(-2/7) log n", "n^(-1/28) log n"], rows)


def sec_large():
    fam = load("families_n*.json")
    se = load("search_n*.json")
    ex = load("exact_n*.json")
    rows = []
    for n in sorted(set(fam) | set(se)):
        if n < 16:
            continue
        adv = [r for r in fam.get(n, {}).get("rows", []) if r["kind"] in ("adv+", "adv-")]
        cp = max([r["E"] for r in adv if r["kind"] == "adv+" and "2-layer" in r["name"]], default=float("nan"))
        cm = min([r["E"] for r in adv if r["kind"] == "adv-" and "2-layer" in r["name"]], default=float("nan"))
        fp = se[n]["flip"]["max"]["best"]["E"] if n in se else float("nan")
        fm = se[n]["flip"]["min"]["best"]["E"] if n in se else float("nan")
        gp = se[n]["greedy"]["max"]["E"] if n in se else float("nan")
        gm = se[n]["greedy"]["min"]["E"] if n in se else float("nan")
        xp = ex[n]["max"]["opt"]["E"] if n in ex else float("nan")
        xm = ex[n]["min"]["opt"]["E"] if n in ex else float("nan")
        best = np.nanmax([cp, fp, xp])
        rows.append([n, f"{xp:+.4f}" if xp == xp else "--", f"{cp:+.4f}", f"{two_layer_heuristic(n):.4f}",
                     f"{fp:+.4f}" if fp == fp else "--",
                     f"{gp:+.4f}" if gp == gp else "--", f"{best * math.sqrt(n):.3f}",
                     f"{xm:+.4f}" if xm == xm else "--", f"{cm:+.4f}", f"{fm:+.4f}" if fm == fm else "--",
                     f"{gm:+.4f}" if gm == gm else "--"])
    return table(["n", "E_max exact", "2-layer (best l)", "heuristic H_n", "local flip", "greedy up-closure",
                  "sqrt(n) x best E_max",
                  "E_min exact", "2-layer", "local flip", "greedy"], rows)


def sec_random():
    fn = os.path.join(RES, "random_models.json")
    if not os.path.exists(fn):
        return "(missing)\n"
    R = json.load(open(fn))
    ex = load("exact_n*.json")
    groups = {}
    for r in R:
        groups.setdefault((r["n"], r["model"]), []).append(r)
    def mean_sd(a):
        return f"{a.mean():+.4f} +- {a.std(ddof=1):.4f}" if len(a) > 1 else f"{a[0]:+.4f}"

    rows = []
    for (n, model), L in sorted(groups.items()):
        emax = np.array([r["max"]["E"] for r in L])
        emin = np.array([r["min"]["E"] for r in L])
        pm = ex[n]["max"]["opt"]["E"] if n in ex else float("nan")
        pn = ex[n]["min"]["opt"]["E"] if n in ex else float("nan")
        rows.append([n, model, len(L), mean_sd(emax), mean_sd(emin), f"{pm:+.4f}", f"{pn:+.4f}"])
    return table(["n", "model", "#samples", "E_max (model; mean +- sd)", "E_min (model; mean +- sd)", "E_max (primes)",
                  "E_min (primes)"], rows)


def sec_param():
    pa = load("param_n*.json")
    out = ""
    rows = []
    mu0s = [0.2, 0.1, 0.05, 0.02, 0.01, 0.005]
    for n in sorted(pa):
        P = [r for r in pa[n] if not r.get("empty")]
        hi = [r for r in P if r["sign"] > 0]
        lo = [r for r in P if r["sign"] < 0]
        for mu0 in mu0s:
            fhi = [r["R"] for r in hi if r["mu"] >= mu0]
            flo = [r["R"] for r in lo if r["mu"] >= mu0]
            # value = max_U sum_U (Lambda - t)/2^n for sign +1, and = -max_U sum_U (t - Lambda)/2^n for sign -1
            ub = min((r["value"] + MARGIN) / (2 * mu0) + r["t"] / 2 for r in hi) if hi else float("nan")
            lb = max(r["t"] / 2 + (r["value"] - MARGIN) / (2 * mu0) for r in lo) if lo else float("nan")
            rows.append([n, mu0, f"{max(fhi):.3f}" if fhi else "--", f"{ub:.3f}", f"{min(flo):.3f}" if flo else "--",
                         f"{lb:.3f}" if lb > 0 else "0 (trivial)"])
    out += table(["n", "mu0", "max R found (mu>=mu0)", "certified upper bound on R", "min R found (mu>=mu0)",
                  "certified lower bound on R"], rows)
    out += "\nParametric optimisers U_t (argmax sum_U (Lambda - t) for t >= 2, argmax sum_U (t - Lambda) for t <= 2):\n\n"
    rows = []
    for n in sorted(pa):
        for r in pa[n]:
            if r.get("empty"):
                rows.append([n, r["t"], "+" if r["sign"] > 0 else "-", "empty", "", "", ""])
            else:
                rows.append([n, r["t"], "+" if r["sign"] > 0 else "-", f"{r['mu']:.5f}", f"{r['R']:.4f}",
                             f"{r['E']:+.5f}", f"{r['I']:.3f}"])
    out += table(["n", "t", "side", "mu", "R", "E", "I"], rows)
    return out


def sec_lagrange():
    se = load("search_n*.json")
    rows = []
    for n in sorted(se):
        for r in se[n].get("lagrange", []):
            rows.append([n, r["t"], "+" if r["sign"] > 0 else "-", f"{r['mu']:.4f}", f"{r['R']:.3f}", f"{r['E']:+.4f}"])
    return table(["n", "t", "side", "mu", "R", "E"], rows)


def sec_shadow():
    fam = load("families_n*.json")
    ex = load("exact_n*.json")
    rows = []
    for n in sorted(set(fam) | set(ex)):
        nat = [r for r in fam.get(n, {}).get("rows", []) if not r["kind"].startswith("adv")]
        adv = [r for r in fam.get(n, {}).get("rows", []) if r["kind"].startswith("adv")]
        opt = [ex[n][t]["opt"] for t in ("max", "min")] if n in ex else []
        okS = all(r["S1_ok"] and r["S2_ok"] for r in nat + adv + opt)
        c = lambda L, k: f"{max(abs(r[k]) / n for r in L):.1e}" if L else "--"
        rows.append([n, len(nat) + len(adv) + len(opt), "yes" if okS else "NO", c(nat, "dD"), c(nat, "dU"), c(adv, "dD"),
                     c(adv, "dU"), c(opt, "dD"), c(opt, "dU"), f"{n ** (-1 / 28) * math.log(n):.2f}"])
    return table(["n", "#f", "S1 & S2 hold", "nat max abs(dD)/n", "nat max abs(dU)/n", "adv max abs(dD)/n",
                  "adv max abs(dU)/n", "exact-opt abs(dD)/n", "exact-opt abs(dU)/n", "n^(-1/28) log n (Theorem A rate)"],
                 rows)


def sec_shadow_opt():
    ex = load("exact_n*.json")
    rows = []
    for n in sorted(ex):
        for tag in ("max", "min"):
            o = ex[n][tag]["opt"]
            rows.append([n, tag, f"{o['UL']:.4f}", f"{o['UL_pred']:.4f}", f"{o['S2_rhs']:.4f}", f"{o['DL']:.4f}",
                         f"{o['DL_pred']:.4f}", f"{o['S1_rhs']:.4f}", f"{o['S2_slack']:.4f}"])
    return table(["n", "side", "<U L,f>", "(n-1)mu - sum fhat(j)", "S2 rhs", "<D L,f>", "(n-1)mu + sum fhat(j)",
                  "S1 rhs", "S2 slack"], rows)


def sec_walsh():
    wa = load("walsh_n*.json")
    rows = []
    for n in sorted(wa):
        D = wa[n]
        W, B = D["W"], D["baseline"]
        Wc = D["W_cramer"]
        cells = [n, e2(D["hat_empty"] - 1), e2(D["hat_0"] + D["hat_empty"]), f"{D['max_hat_j']:.1e}"]
        for k in (1, 2, 3, 4):
            cells.append(f"{W[k]:.1e} ({W[k] / B[k]:.2f}; C {Wc[k] / B[k]:.2f})")
        cells.append(f"{D['prop2_bound']:.1e}")
        rows.append(cells)
    out = table(["n", "hat L(empty)-1", "hat L({0})+hat L(empty)", "max_j>=1 abs(hat L({j}))"] +
                [f"W_{k} (ratio to baseline; Cramer ratio)" for k in (1, 2, 3, 4)] + ["e^(-n^(3/7))"], rows)
    rows = []
    for n in sorted(wa):
        D = wa[n]
        if "identity" not in D:
            continue
        I = D["identity"]
        rows.append([n, f"{I['maxdiff_D']:.1e}", f"{I['maxdiff_U']:.1e}", f"{I['Dh_empty'] - (n + 1) / 2:+.1e}",
                     f"{I['Uh_empty'] - (n - 1) / 2:+.1e}", f"{I['Dh_0'] + (n - 3) / 2:+.1e}",
                     f"{I['Uh_0'] + (n - 1) / 2:+.1e}",
                     f"{np.max(np.abs(np.array(I['Dh_j']) - 0.5)):.1e}", f"{np.max(np.abs(np.array(I['Uh_j']) + 0.5)):.1e}",
                     f"{np.max(np.abs(np.array(I['Dh_0j']) + 0.5)):.1e}", f"{np.max(np.abs(np.array(I['Uh_0j']) - 0.5)):.1e}",
                     f"{D['norm_D_over_n']:.3f}", f"{D['norm_U_over_n']:.3f}"])
    out += "\n" + table(["n", "S3 identity max err (D)", "(U)", "hat DL(empty)-(n+1)/2", "hat UL(empty)-(n-1)/2",
                         "hat DL({0})+(n-3)/2", "hat UL({0})+(n-1)/2", "max abs(hat DL({j})-1/2)",
                         "max abs(hat UL({j})+1/2)", "max abs(hat DL({0,j})+1/2)", "max abs(hat UL({0,j})-1/2)",
                         "norm(D L)/n", "norm(U L)/n"], rows)
    return out


def sec_parity():
    fn = os.path.join(RES, "parity.json")
    if not os.path.exists(fn):
        return "(missing)\n"
    rows = []
    for r in json.load(open(fn)):
        n = r["n"]
        lr = {int(k): v for k, v in r["layer_local_ratio"].items()}
        cen = [k for k in lr if abs(k - (n + 1) / 2) <= 3]
        amp = np.mean([abs(lr[k] - 1) for k in cen])
        agree = sum(1 for k in cen if (lr[k] - 1) * (-1) ** (k + 1) > 0)
        rows.append([n, f"{r['beta']:+.4f}", f"{r['beta_lambda']:+.4f}", f"{r['model_Q3']:+.4f}",
                     f"{r['model_Q15015']:+.4f}", f"{r['sqrt3_over_2_pow_n']:.4f}", f"{amp:.4f}",
                     f"{agree}/{len(cen)}"])
    return table(["n", "beta = (#even - #odd)/# (odd primes < 2^n)", "Lambda-weighted", "sieve model, x coprime to 3",
                  "sieve model, x coprime to 3*5*7*11*13", "(sqrt 3/2)^n",
                  "mean abs(rho_k - 1), layers abs(k-(n+1)/2) <= 3", "of these, sign(rho_k - 1) = (-1)^(k+1)"], rows)


def sec_layers(n=28):
    fam = load("families_n*.json")
    if n not in fam:
        n = max(fam)
    rows = []
    for l in fam[n]["layers"]:
        if l["count"] and l["k"] >= 1:
            rows.append([l["k"], int(l["count"]), f"{l['local_ratio']:.4f}"])
    return n, table(["k = abs(x)", "#odd x with abs(x)=k", "local ratio sum_{abs(x)=k} Lambda / (2 #)"], rows)


def sec_profile(n=24):
    ex = load("exact_n*.json")
    if n not in ex:
        n = max(ex)
    out = ""
    for tag in ("max", "min"):
        rows = []
        for l, cnt, fr, frp, frc in ex[n][tag]["profile"]:
            if 0.0005 < fr < 0.9995 or abs(l - (n - 1) / 2) <= 2:
                rows.append([l, cnt, f"{fr:.4f}", f"{frp:.4f}", f"{frc:.4f}"])
        out += f"\nn = {n}, side {tag}:\n\n" + table(["layer l = popcount(v)", "#L_l", "frac of L_l in U",
                                                   "frac of primes (Lambda>2) in U", "frac of others in U"], rows)
    return n, out


if __name__ == "__main__":
    parts = []
    parts.append("## Sieve validation\n\n" + sec_sieve())
    parts.append("## Natural families: summary per n\n\n" + sec_natural())
    parts.append("## Natural families: detail\n\n" + sec_natural_detail())
    parts.append("## Exact extremal monotone functions\n\n" + sec_exact())
    parts.append("## Exact optimisers vs Theorem A bound terms\n\n" + sec_exact_terms())
    parts.append("## Large n: constructions, local search, greedy\n\n" + sec_large())
    parts.append("## Random models\n\n" + sec_random())
    parts.append("## Ratio frontier\n\n" + sec_param())
    parts.append("## Lagrangian local search (heuristic; local optima of sum_U sign*(Lambda - t))\n\n" + sec_lagrange())
    parts.append("## Shadows: comparison inequalities and predictions\n\n" + sec_shadow())
    parts.append("## Shadows at the exact optimisers\n\n" + sec_shadow_opt())
    parts.append("## Walsh spectrum of Lambda and the level<=1 shadow table\n\n" + sec_walsh())
    parts.append("## Digit-sum parity bias of the primes (mod-3 effect)\n\n" + sec_parity())
    n, t = sec_layers()
    parts.append(f"## Local ratios by digit sum, n = {n}\n\n" + t)
    n, t = sec_profile()
    parts.append(f"## Layer profile of the exact optimisers, n = {n}\n" + t)
    with open(os.path.join(RES, "TABLES.md"), "w") as fh:
        fh.write("\n\n".join(parts))
    print("\n\n".join(parts))
