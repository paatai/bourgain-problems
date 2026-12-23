"""Auditor A: tables of AUDIT-7-uniform.md, tests 8 and 9, generated from the output files (no number is typed by hand)."""
import re, collections
T = collections.OrderedDict(); cols = []
for l in open("out_partD_lyap.txt"):
    m = re.match(r"\s*A = +(\d+)\s+1/eta = +([\d.]+)\s+p/q = +(\S+)\s+lambda = (\S+) \| (\S+) (\S+) (\S+) \|", l)
    if m:
        c = (m[1], m[2]); cols.append(c) if c not in cols else None; T.setdefault(m[3], {})[c] = ", ".join(m[i] for i in (5, 6, 7))
print("| \\(p/q\\) | " + " | ".join("\\(A=%s\\), \\(\\frac1\\eta=%s\\)" % c for c in cols) + " |"); print("|---" * (len(cols) + 1) + "|")
for f, r in T.items(): print("| %s | " % f + " | ".join(r.get(c, "–") for c in cols) + " |")
print(); R = collections.OrderedDict()
for l in open("out_partD_rot.txt"):
    m = re.match(r"\s*A = (\d+)\s+1/eta = +([\d.]+)\s+(\S+)\s+\| min (\S+)\s+max (\S+)\s+at the edge: (\S+)\s+stat. error (\S+)", l)
    if m: R.setdefault((m[1], m[2]), []).append((float(m[4]), float(m[5]), float(m[7]), int(m[3].split("/")[1])))
print("| \\(A\\) | \\(1/\\eta\\) | \\(q\\) up to | minimum | maximum | statistical error at most | largest modulus for each \\(q\\) |"); print("|---" * 7 + "|")
for (A, N), v in R.items(): print("| %s | %s | %d | %.2f | %.2f | %.2f | %s |" % (A, N, max(x[3] for x in v), min(x[0] for x in v), max(x[1] for x in v), max(x[2] for x in v), ", ".join("%.2f" % max(-x[0], x[1]) for x in v)))
print(); R = collections.OrderedDict()
for l in open("out_partD_match2.txt"):
    m = re.match(r"\s*s = (\S+) varrho = (\S+) 1/eta = +(\S+) .*?\| (.*?)\s+\[", l)
    if m: v = [float(x) for x in re.findall(r"(\d\.\d+)\(", m[4])]; R.setdefault((m[1], m[2]), {})[m[3]] = (min(v), max(v), len(v))
N = ["512.6", "2048.6", "8192.6"]
print("| \\(s\\) | \\(\\varrho\\) | " + " | ".join("\\(\\frac1\\eta=%s\\)" % n for n in N) + " |"); print("|---" * 5 + "|")
for (s, r), d in R.items(): print("| %s | %s | " % (s, r) + " | ".join("%.3f to %.3f" % d[n][:2] if n in d else "–" for n in N) + " |")
print(); print("largest spread for each 1/eta:", {n: round(max(d[n][1] - d[n][0] for d in R.values() if n in d), 3) for n in N}, "number of fractions:", {n: set(d[n][2] for d in R.values() if n in d) for n in N})
print(); cur = None
for l in open("out_partD_match3.txt"):
    m = re.match(r"reference (\S+) h = (\S+) .*L/L_\* = (\S+)\(", l)
    if m: cur = m[1]; print("| %s | %s |" % (m[1], m[3]), end=" "); vals = []
    m = re.match(r"\s+(\d+/\d+)\s+M = .*L/L_\* = (\S+)\(", l)
    if m: print("%s: %s;" % (m[1], m[2]), end=" " if m[1].split("/")[1] != "2003" else "|\n")
