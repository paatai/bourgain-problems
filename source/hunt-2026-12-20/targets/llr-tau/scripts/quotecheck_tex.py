# Mechanical check of the quotations in papers/p217-long-lubotzky-reid-property-tau.tex against the texts in refs/ (not committed).
# Quotations: everything between `` and '' with at least MINW words, and every quote environment. Formulas are not checked: a quotation
# is cut at $...$, \[...\], \cite, "[...]" and list markers, and the runs of at least MINRUN words in between are searched, reduced to
# lower-case ASCII letters and digits (accents folded). Result: OK (all runs in one text), PART, MISS. PART and MISS: check by eye.
# usage: python3 quotecheck_tex.py > quotecheck_tex.out     (run inside scripts/)
import glob, os, re, unicodedata

MINW, MINRUN = 6, 4
here = os.path.dirname(os.path.abspath(__file__))
import sys
tex = sys.argv[1] if len(sys.argv) > 1 else os.path.join(here, "..", "..", "..", "..", "..", "papers", "p217-long-lubotzky-reid-property-tau.tex")


def squash(t):
    t = unicodedata.normalize("NFKD", t)
    t = re.sub(r"-\s*\n\s*", "", t)
    return re.sub(r"[^a-z0-9]", "", t.lower())


texts = {}
for f in sorted(glob.glob(os.path.join(here, "..", "refs", "*.txt")) + glob.glob(os.path.join(here, "..", "refs", "src_cm", "*.tex"))):
    t = open(f, encoding="utf8", errors="replace").read()
    if f.endswith(".tex"):
        t = re.sub(r"\$[^$]*\$", " ", t)
    texts[os.path.splitext(os.path.basename(f))[0]] = squash(t)
texts["Nori_OCR"] = squash("\n".join(open(f, encoding="utf8", errors="replace").read()
                                     for f in sorted(glob.glob(os.path.join(here, "..", "refs", "nori_pages", "*.txt")))))


def detex(q):
    q = re.sub(r"\\cite(\[[^\]]*\])?\{[^}]*\}", " | ", q)
    q = re.sub(r"\\\[.*?\\\]", " | ", q, flags=re.S)
    q = re.sub(r"\$[^$]*\$", " | ", q)
    q = q.replace("[\\dots]", " | ")
    q = re.sub(r"\[([A-Z])\]", r"\1", q)
    q = re.sub(r"\\(textbf|emph|mathrm)\{([^}]*)\}", r"\2 | ", q)
    q = re.sub(r"\\(small|smallskip|noindent|quad|qquad)\b", " ", q)
    q = q.replace("\\'e", "é").replace("\\`e", "è").replace("\\^e", "ê").replace("\\'E", "É").replace("~", " ").replace("\\ ", " ")
    return re.sub(r"\\[a-zA-Z]+|[{}]", " ", q)


src = open(tex, encoding="utf8").read()
quotes = [(m.start(), m.group(1)) for m in re.finditer(r"``(.+?)''", src, flags=re.S)]
quotes += [(m.start(), m.group(1)) for m in re.finditer(r"\\begin\{quote\}(.+?)\\end\{quote\}", src, flags=re.S)]
tot = {"OK": 0, "PART": 0, "MISS": 0}
for pos, q in sorted(quotes):
    for part in re.split(r"\n\s*\n", q):
        if len(part.split()) < MINW:
            continue
        runs = []
        for run in re.split(r"[|;:()]|[^\x00-\x7f\u00c0-\u017f]", detex(part)):
            words = run.split()
            if len(words) >= MINRUN:
                words = words[1:-1] if len(words) > MINRUN + 2 else words
                runs.append(squash(" ".join(words)))
        if not runs:
            continue
        best, name = max((sum(r in t for r in runs), n) for n, t in texts.items())
        st = "OK" if best == len(runs) else ("PART" if best else "MISS")
        tot[st] += 1
        print("%-4s %2d/%-2d %-16s line~%-4d %s" % (st, best, len(runs), name, src[:pos].count("\n") + 1, " ".join(part.split())[:88]))
        for r in runs:
            if st != "OK" and r not in texts[name]:
                print("        not found:", r[:120])
print(tot)
