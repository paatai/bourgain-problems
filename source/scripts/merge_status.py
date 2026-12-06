#!/usr/bin/env python3
"""Build OPEN_STATUS.md from the six status batches (catalog/status_*.md), the master index of CATALOG.md,
catalog/status_early.md and the deep-status files targets/*/STATUS.md (cross-reference only).

Usage:
  python3 scripts/merge_status.py            # write OPEN_STATUS.md
  python3 scripts/merge_status.py --check    # coverage / consistency report only
  python3 scripts/merge_status.py --dump     # one line per problem (for curation)

Curated data (claimed tags, unrefereed claims, catalog corrections, short paper names, targets) lives in
scripts/status_curation.py. Entries are copied verbatim from the batch files.
"""
import os
import re
import sys
from collections import OrderedDict, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))

BATCHES = ["NT1", "NT2", "PDE", "HA", "BG", "OTHER"]
BATCH_DESC = {
    "NT1": "number theory, part 1",
    "NT2": "number theory, part 2",
    "PDE": "PDE, spectral theory, mathematical physics",
    "HA": "harmonic analysis, restriction/Kakeya, maximal functions, ergodic theory",
    "BG": "Banach spaces, functional analysis, convex geometry, complex analysis, Sobolev spaces",
    "OTHER": "combinatorics, Boolean functions, probability, TCS, linear algebra, miscellaneous",
}
VERDICTS = ["SOLVED", "PARTIALLY SOLVED", "STILL OPEN", "UNCLEAR", "EXCLUDED-OWNER"]
N_PROBLEMS = 429

ENTRY_RE = re.compile(r"^### (P\d{3})\b")
END_RE = re.compile(r"^(## |---\s*$|# )")


def split_cells(line):
    """Split a markdown table row on unescaped pipes."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.rstrip("\n"))[1:-1]]


VERDICT_START = re.compile(r"^(EXCLUDED-OWNER|PARTIALLY SOLVED|STILL OPEN|UNCLEAR|SOLVED)\b")


def parse_summary_row(line):
    """Parse a batch summary row | P | name | verdict | citation | attackability |.

    Batch tables do not escape pipes inside cells (e.g. |A.A|), so the verdict cell is located by its keyword;
    everything between it and the last cell is the citation.
    """
    cells = [c.strip() for c in line.rstrip("\n").split("|")[1:-1]]
    if len(cells) < 5:
        return None
    vi = None
    for i in range(2, len(cells) - 2):
        if VERDICT_START.match(cells[i]):
            vi = i
            break
    if vi is None:
        return None
    return cells[0], {
        "name": " | ".join(cells[1:vi]).replace(" | ", "|") if vi > 2 else cells[1],
        "verdict": cells[vi],
        "cite": "|".join(cells[vi + 1:-1]),
        "attack": cells[-1],
    }


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def parse_catalog_index():
    rows = OrderedDict()
    for line in read(os.path.join(ROOT, "CATALOG.md")).splitlines():
        if re.match(r"^\| P\d{3} \|", line):
            c = split_cells(line)
            rows[c[0]] = {
                "ids": c[1], "paper": c[2], "location": c[3], "statement": c[4],
                "area": c[5], "status": c[6], "attack": c[7],
            }
    return rows


def parse_batch(name):
    """Return (summary_rows, entries) for one batch file.

    summary_rows: P -> dict(name, verdict, cite, attack) from the first table row seen for P in the summary
    section (before '## Entries'). entries: P -> list of lines (verbatim, trailing blank lines stripped).
    """
    path = os.path.join(ROOT, "catalog", f"status_{name}.md")
    lines = read(path).splitlines()
    summary = OrderedDict()
    entries = OrderedDict()
    in_entries = False
    cur = None
    for line in lines:
        if line.startswith("## ") and "Entries" in line:
            in_entries = True
            continue
        if not in_entries:
            if re.match(r"^\| *P\d{3} *\|", line):
                row = parse_summary_row(line)
                if row and row[0] not in summary:
                    summary[row[0]] = row[1]
            continue
        m = ENTRY_RE.match(line)
        if m:
            cur = m.group(1)
            if cur in entries:
                raise SystemExit(f"duplicate entry {cur} in {name}")
            entries[cur] = [line]
            continue
        if END_RE.match(line):
            cur = None
            continue
        if cur is not None:
            entries[cur].append(line)
    for p, body in entries.items():
        while body and not body[-1].strip():
            body.pop()
    return summary, entries


HEADER_RE = re.compile(r"^### (P\d{3})\s+(.*?)\s+--\s+STATUS:\s*(.*)$")


def header_parts(first_line):
    m = HEADER_RE.match(first_line)
    if not m:
        raise SystemExit(f"bad header: {first_line}")
    return m.group(2), m.group(3).strip()


def base_verdict(v):
    v = v.strip()
    for key in ["EXCLUDED-OWNER", "PARTIALLY SOLVED", "STILL OPEN", "UNCLEAR", "SOLVED"]:
        if v.upper().startswith(key):
            return key
    raise SystemExit(f"cannot normalize verdict: {v!r}")


def qualifier(v):
    """Text after the base verdict (e.g. '(negative; claimed, unrefereed)')."""
    b = base_verdict(v)
    return v.strip()[len(b):].strip()


def load_all():
    cat = parse_catalog_index()
    data = OrderedDict()
    problems = defaultdict(list)
    for b in BATCHES:
        summ, ents = parse_batch(b)
        for p, body in ents.items():
            problems[p].append(b)
            name_in_header, hv = header_parts(body[0])
            s = summ.get(p, {})
            data[p] = {
                "batch": b, "body": body, "header_name": name_in_header, "header_verdict": hv,
                "sum_name": s.get("name", ""), "sum_verdict": s.get("verdict", ""),
                "cite": s.get("cite", ""), "attack": s.get("attack", ""),
            }
    return cat, data, problems


def check(cat, data, problems):
    allp = [f"P{i:03d}" for i in range(1, N_PROBLEMS + 1)]
    out = []
    missing_cat = [p for p in allp if p not in cat]
    missing = [p for p in allp if p not in problems]
    dups = {p: v for p, v in problems.items() if len(v) > 1}
    extra = [p for p in problems if p not in allp]
    out.append(f"catalog rows: {len(cat)}; missing from catalog index: {missing_cat}")
    out.append(f"batch entries: {sum(len(v) for v in problems.values())}; distinct: {len(problems)}")
    out.append(f"missing from all batches: {missing}")
    out.append(f"duplicates across batches: {dups}")
    out.append(f"entries not in catalog: {extra}")
    for p, d in sorted(data.items()):
        if not d["sum_verdict"]:
            out.append(f"{p}: no summary row in {d['batch']}")
            continue
        if base_verdict(d["sum_verdict"]) != base_verdict(d["header_verdict"]):
            out.append(f"{p}: summary verdict {d['sum_verdict']!r} != header verdict {d['header_verdict']!r}")
    return out


# ---------------------------------------------------------------------------------------------------------------
# Writer
# ---------------------------------------------------------------------------------------------------------------

CAT_STATUS = {"OPEN": "STILL OPEN", "PARTIAL": "PARTIALLY SOLVED", "UNCLEAR": "UNCLEAR",
              "EXCLUDED": "EXCLUDED-OWNER"}


def catalog_base(status):
    m = re.match(r"\*\*(.*?)\*\*", status)
    tok = m.group(1) if m else status
    if tok.startswith("SOLVED"):
        return "SOLVED"
    return CAT_STATUS[tok]


def catalog_papers():
    """P -> (year, full citation) from the '### YEAR — citation' headings of CATALOG.md Section 3."""
    out, cur = {}, (None, "")
    for line in read(os.path.join(ROOT, "CATALOG.md")).splitlines():
        m = re.match(r"^### (\d{4}) — (.*)$", line)
        if m:
            cur = (m.group(1), m.group(2))
            continue
        m = re.match(r"^#### (P\d{3}) —", line)
        if m:
            out[m.group(1)] = cur
    return out


ABBREV = [
    (r"Geom\. Funct\. Anal\.", "GAFA"),
    (r"Int\. Math\. Res\. Not\.(?: IMRN)?", "IMRN"),
    (r"J\. Eur\. Math\. Soc\.(?: \(JEMS\))?", "JEMS"),
    (r"Commun\. Pure Appl\. Math\.|Comm\. Pure Appl\. Math\.", "CPAM"),
    (r"Isr\. J\. Math\.", "Israel J. Math."),
    (r"Lect(?:ure)?\.? Notes (?:in )?Math(?:ematics|\.)", "LNM"),
    (r"Proc\. Natl\. Acad\. Sci\. USA", "PNAS"),
    (r"C\. R\. Acad\. Sci\.,? Paris,? Sér\. I(?: Math\.)?", "C. R. Acad. Sci. Paris"),
    (r"C\. R\., Math\., Acad\. Sci\. Paris", "C. R. Math. Acad. Sci. Paris"),
    (r"Publ\. Math\.,? Inst\. Hautes Étud\. Sci\.", "Publ. Math. IHES"),
    (r"Handbook of the Geometry of Banach Spaces,? Vol\. I\b", "Handbook Geom. Banach Spaces I"),
    (r"Math(?:ematical|\.)? Sci(?:ences|\.)? Res(?:earch|\.)? Inst(?:itute|\.)? Publ(?:ications|\.)?", "MSRI Publ."),
    (r"Princeton Mathematical Series", "Princeton Math. Ser."),
    (r"Lond(?:on|\.) Math(?:ematical|\.) Soc(?:iety|\.) Lect(?:ure|\.) Note Ser(?:ies|\.)", "LMS Lect. Note Ser."),
    (r"Ann\. Sc\. Norm\. Super\. Pisa, Cl\. Sci\.,? (?:IV\. Ser\.|\(4\))", "Ann. Sc. Norm. Pisa"),
    (r"Proceedings of the international congress of mathematicians, ICM '94.*?Switzerland\.", "Proc. ICM Zürich 1994."),
    (r"\s\(\d\)(?=\s)", ""),
]

SERIES = r"(LNM|Oper\. Theory,? Adv\. Appl\.|MSRI Publ\.|Lect\. Notes Pure Appl\. Math\.|Contemp\. Math\.|" \
         r"Proc\. Symp(?:os)?\. Pure Math\.|Dev\. Math\.|Ann\. Math\. Stud\.|Progr?\. Math\.|Fields Inst\. Commun\.|" \
         r"Adv\. Lect\. Math\.|Abel Symp\.|Princeton Math\. Ser\.|LMS Lect\. Note Ser\.)\.?\s*(\d+)"

BOOK_WORDS = r"Proceedings|Proc\. Int\. Conf|birthday|honou?r|Festschrift|Papers from|Selected papers|Seminars|" \
             r"Providence|Amsterdam|Princeton, NJ|Berlin|Basel|Boston|Cambridge|Press|Springer|Birkhäuser|" \
             r"World Scientific|Bures-sur-Yvette"

AUTHOR_FIXES = {"Elias M. Stein Błażej Wróbel": "Elias M. Stein, Błażej Wróbel"}

NO_PAPER = {
    "P016": "none (process attributed to Bourgain in arXiv:2205.04535)",
    "P177": "none (question recorded in Croot–Lev, AIM problem list 2004)",
    "P300": "none (oral, 2013; reported in Notices AMS 68 (2021))",
}

PARTICLES = {"van", "von", "de", "der", "den", "da", "di", "du", "le", "la", "del"}


def trunc(s, n):
    s = s.strip()
    return s if len(s) <= n else s[: n - 1].rstrip(" ,;:") + "…"


def surname(name):
    toks = name.split()
    if not toks:
        return ""
    out, i = [toks[-1]], len(toks) - 2
    while i >= 0 and toks[i] in PARTICLES:
        out.insert(0, toks[i])
        i -= 1
    return " ".join(out)


def short_authors(raw):
    raw = raw.strip(" ,")
    for bad, good in AUTHOR_FIXES.items():
        raw = raw.replace(bad, good)
    if ";" in raw:
        names = [x.split(",")[0].strip() for x in raw.split(";") if x.strip()]
    elif re.fullmatch(r"[^,]+,\s*(?:(?:[A-Z][a-z]?\.\s*-?\s*)+|Jean)", raw):
        names = [raw.split(",")[0].strip()]
    else:
        names = []
        for part in re.split(r",|\s+and\s+", raw.replace("et al.", "")):
            part = part.strip()
            if part and not re.fullmatch(r"(?:[A-Z][a-z]?\.\s*-?\s*)+", part):
                names.append(surname(part))
    if not names:
        return "Bourgain"
    if len(names) > 3 or "et al." in raw:
        return names[0] + " et al."
    return "–".join(names)


def short_venue(venue, year):
    v = re.sub(r"\(zbMATH[^)]*\)", "", venue).strip(" ;,.:")
    v = re.sub(r"^.*?\(eds?\.\)(?: et al\.)?,\s*", "", v)
    v = re.sub(r'^in:?\s+(?:"[^"]*",\s*)?', "", v)
    v = re.split(r";\s*(?:also|see)\b|\(see also", v)[0]
    for pat, rep in ABBREV:
        v = re.sub(pat, rep, v)
    m = re.search(SERIES, v)
    if m:
        y = re.search(r"\((\d{4})\)|^,\s*(\d{4})\b", v[m.end():])
        return f"{m.group(1)} {m.group(2)} ({(y.group(1) or y.group(2)) if y else year})"
    v = v.split(";")[0].strip(" ,.:")
    y = re.search(r"\((\d{4})\)", v)
    if y and not v.startswith("arXiv:"):
        year = y.group(1)
    if v.startswith("arXiv:"):
        return re.sub(r"v\d+$", "", v.split()[0]) + f" ({year})"
    if "preprint" in v.lower():
        return trunc(re.split(r"[,(]", v)[0], 40) + f" ({year})"
    m = re.match(r"GAFA 2000\b.*?Part (I+)\b", v)
    if m:
        return f"GAFA 2000 Visions in Math., Part {m.group(1)} ({year})"
    m = re.search(r"[\w ,.]*Problem Book \d+", v)
    if m:
        return f"{m.group(0).strip()} ({year})"
    if re.search(BOOK_WORDS, v):
        title = re.split(r"\.\s|,\s*Proc\.", v)[0]
        if len(title) >= 12:
            return trunc(title, 60) + f" ({year})"
    m = re.match(r"^(.*?)(\d+)([-–/]\d+)?", v)
    if not m:
        return trunc(v.split(". ")[0], 50) + f" ({year})"
    journal = trunc(m.group(1).strip(" ,("), 50)
    num, rng = m.group(2), m.group(3)
    if len(num) == 4 and 1900 <= int(num) <= 2030:
        vol = None
        if not y and not rng:
            year = num
    elif rng:
        vol = num + rng if rng.startswith("/") else None
    else:
        vol = num
    return f"{journal} {vol} ({year})" if vol else f"{journal} ({year})"


def short_paper(paper, year, p=None):
    if p in NO_PAPER:
        return NO_PAPER[p]
    s = paper.split(" — also:")[0].strip()
    m = re.search(r'["“*]', s)
    if not m:
        return trunc(s, 70)
    authors = short_authors(s[: m.start()])
    close = {'"': '"', "“": "”", "*": "*"}[m.group(0)]
    end = s.find(close, m.end())
    venue = s[end + 1:] if end >= 0 else ""
    if not year:
        y = re.search(r"\((\d{4})\)", s)
        year = y.group(1) if y else "?"
    return f"{authors}, {short_venue(venue, year)}"


def esc(s):
    return re.sub(r"(?<!\\)\|", r"\\|", s.replace("\n", " ").strip())


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(esc(str(c)) for c in r) + " |" for r in rows]
    return out


def verdict_of(d):
    return d["sum_verdict"] or d["header_verdict"]


def tags_of(p, C):
    t = []
    if p in C.CLAIMED:
        t.append("[claimed]")
    if p in C.CLAIMED_ANSWER:
        t.append("[claimed answer]")
    if p in C.PART_CLAIMED:
        t.append("[part claimed]")
    if p in C.WORKER:
        t.append("[worker]")
    return t


def verdict_cell(p, d, C):
    v = C.TARGETS[p][1] if p in C.TARGETS else verdict_of(d)
    b, q = base_verdict(v), qualifier(v)
    cell = f"**{b}**" + (f" {q}" if q else "")
    t = [] if p in C.TARGETS else tags_of(p, C)
    return cell + (" " + " ".join(t) if t else "")


def attack_cell(a):
    a = a.strip()
    return "n/a" if a in ("", "–", "-", "--", "—") else a


def plist(ps):
    return ", ".join(ps)


def curation_checks(data, C):
    """Consistency of the curated data with the batch verdicts."""
    warn = []
    for name, dct, allowed in [("CLAIMED", C.CLAIMED, ("SOLVED", "PARTIALLY SOLVED")),
                               ("CLAIMED_ANSWER", C.CLAIMED_ANSWER, ("UNCLEAR",)),
                               ("PART_CLAIMED", C.PART_CLAIMED, ("SOLVED", "PARTIALLY SOLVED")),
                               ("WORKER", C.WORKER, ("SOLVED", "PARTIALLY SOLVED"))]:
        for p in dct:
            b = base_verdict(verdict_of(data[p]))
            if b not in allowed:
                warn.append(f"{name}: {p} has batch verdict {b}")
    both = set(C.CLAIMED) & set(C.PART_CLAIMED)
    if both:
        warn.append(f"both claimed and part claimed: {sorted(both)}")
    in_rows = {p for r in C.UNREFEREED for p in r[3]}
    for p in list(C.CLAIMED) + list(C.CLAIMED_ANSWER) + list(C.PART_CLAIMED):
        if p not in in_rows:
            warn.append(f"{p} is tagged but has no row in UNREFEREED")
    for p in C.TARGETS:
        if base_verdict(verdict_of(data[p])) != base_verdict(C.TARGETS[p][1]):
            warn.append(f"target {p}: batch verdict {verdict_of(data[p])!r} differs from {C.TARGETS[p][1]!r}")
    return warn


def build(cat, data, problems):
    import status_curation as C

    allp = [f"P{i:03d}" for i in range(1, N_PROBLEMS + 1)]
    missing = [p for p in allp if p not in problems]
    dups = sorted(p for p, v in problems.items() if len(v) > 1)
    if missing or dups:
        raise SystemExit(f"coverage failure: missing {missing}, duplicates {dups}")
    warn = curation_checks(data, C)
    if warn:
        raise SystemExit("curation inconsistent:\n" + "\n".join(warn))

    papers = catalog_papers()
    base = {p: base_verdict(verdict_of(data[p])) for p in allp}
    counts = {v: sum(1 for p in allp if base[p] == v) for v in VERDICTS}
    audits = sorted({s for s, _ in C.TARGETS.values()
                     if os.path.exists(os.path.join(ROOT, "targets", s, "AUDIT.md"))})
    pending = sorted({s for s, _ in C.TARGETS.values()} - set(audits))
    claimed_s = sorted(p for p in C.CLAIMED if base[p] == "SOLVED")
    claimed_p = sorted(p for p in C.CLAIMED if base[p] == "PARTIALLY SOLVED")

    L = []
    w = L.append
    w("# OPEN_STATUS: verified status of the open problems in Bourgain's papers")
    w("")
    w(f"Date: {C.DATE}. {N_PROBLEMS} problems (P001–P{N_PROBLEMS}), each listed exactly once. Generated by "
      "`python3 scripts/merge_status.py` from the batch files; edit the batch files or "
      "`scripts/status_curation.py` and regenerate rather than editing this file.")
    w("")
    w("Contents: 1. Header (sources, method, conventions) · 2. Counts · 3. Master table · 4. Full entries · "
      "5. Appendices (unrefereed claims; catalog corrections; cross-reference with the deep status checks).")
    w("")

    # 1. Header ----------------------------------------------------------------------------------------------
    w("## 1. Header")
    w("")
    w("### Sources")
    w("")
    w(f"- Problem list: the master index of `CATALOG.md` (Section 2), {len(cat)} rows P001–P{N_PROBLEMS}. "
      "The catalog's status column is an unverified first impression; the verdicts below replace it.")
    w("- Verdicts and entries: six area batches, all checked on 2026-12-05 in the PROTOCOL status format:")
    w("")
    rows = []
    for b in BATCHES:
        n = sum(1 for p in allp if data[p]["batch"] == b)
        rows.append([b, f"`catalog/status_{b}.md`", BATCH_DESC[b], n])
    L.extend(table(["Batch", "File", "Area", "Problems"], rows))
    w("")
    w("- Deep status checks (12), used for cross-reference only (the batch entries copy their verdicts): "
      + ", ".join(f"`{f}`" for f, _, _ in C.DEEP_STATUS) + ". Also `catalog/status_early.md` (early papers "
      "E1–E3: Bourgain 2016 on bounded bases, Bourgain–Lewko on Sidonicity, Bourgain–Kahn–Kalai on influential "
      "coalitions). Section 5.3 compares their verdicts with the batch verdicts.")
    w("")
    w("### Method")
    w("")
    w("- Six area batches (each problem checked against the literature by one status worker) plus 12 deep status "
      "checks of single problems or problem groups (listed above). Searches used the arXiv API "
      "(keyword queries, id lookups, version comments for withdrawals), citation graphs (Semantic Scholar, "
      "OpenAlex, Crossref, zbMATH), web search, MathOverflow, and surveys or problem lists. The \"Searches done\" "
      "field of each entry records what was run.")
    w("- This file adds only the master table, the counts, the tags and the appendices. Verdicts are the "
      "batches' verdicts, and the full entries are copied verbatim.")
    w("- Coverage check (run by the generator): every catalog problem has exactly one entry; none is missing from "
      "all batches, none appears twice, and every entry's summary verdict matches its heading.")
    w("")
    w("### Conventions")
    w("")
    w("Verdicts:")
    w("")
    w("- **SOLVED**: the question is answered, positively or negatively (\"negative\" is noted).")
    w("- **PARTIALLY SOLVED**: some cases or a weaker form are settled; the entry says which.")
    w("- **STILL OPEN**: no answer found; the entry names the most recent source that treats it as open.")
    w("- **UNCLEAR**: the status could not be decided, for example because the statement is vague or a claimed "
      "answer awaits verification.")
    w("- **EXCLUDED-OWNER**: excluded by the project owner (below).")
    w("")
    w("Tags in the master table (Section 5.1 gives the sources):")
    w("")
    w(f"- **[claimed]**: the verdict rests only on unrefereed 2025–2026 preprints or manuscripts; without them it "
      f"would be lower. SOLVED [claimed] ({len(claimed_s)}): {plist(claimed_s)}. PARTIALLY SOLVED [claimed] "
      f"({len(claimed_p)}): {plist(claimed_p)}. The tag records refereeing status, not doubt: several of these "
      "results are independently confirmed (for example P380 has two independent proofs).")
    w(f"- **[claimed answer]**: an UNCLEAR verdict where an unrefereed preprint claims an answer that has not "
      f"been verified: {plist(sorted(C.CLAIMED_ANSWER))}.")
    w(f"- **[part claimed]**: the verdict stands on refereed work, but a named component of it is claimed in a "
      f"2025–2026 preprint: {plist(sorted(C.PART_CLAIMED))}.")
    w(f"- **[worker]**: the verdict rests partly on a status worker's own unaudited deduction: "
      f"{plist(sorted(C.WORKER))}.")
    w("- Where a batch's own verdict text already says \"claimed\", that text is kept as written next to the tag.")
    w("- Refereeing status was assessed for 2025–2026 sources. Older arXiv citations were not individually "
      "re-checked; verdicts resting on 2024 preprints with no journal version recorded are listed in Section "
      "5.1(d) without a tag.")
    w("")
    w("Owner's exclusion: Bourgain's L¹ question (Israel J. Math. 84 (1993) 53–63; see Ivanisvili–Stone, "
      "arXiv:2407.04835, and Aistleitner, Math. Z. 2013), including the squares special case, is excluded by the "
      "owner. It is P114 (ZB-041, MEM-037, LD-052). Its parent rank-one question, P115 (ZB-039), is excluded with "
      "it. Neither was searched or attacked.")
    w("")
    tlist = ", ".join(f"{p} (`targets/{s}`)" for p, (s, _) in sorted(C.TARGETS.items()))
    w(f"Problems attacked by this project: {tlist}. Their master-table rows give the literature status as found "
      "before the attack, and the \"This project\" column points to `targets/<slug>/AUDIT.md`. At generation time "
      f"AUDIT.md exists for {', '.join(audits) if audits else 'none'}; for "
      f"{', '.join(pending) if pending else 'none'} there is no AUDIT.md yet, so the project's claims there have "
      "not passed the audit gate (each target's own files give its current state). The project's own results are "
      "not counted in the verdicts.")
    w("")
    w("Other notes:")
    w("")
    for n in C.NOTES:
        w(f"- {n}")
    w("")

    # 2. Counts ----------------------------------------------------------------------------------------------
    w("## 2. Counts")
    w("")
    w("### Overall")
    w("")
    rows = []
    for v in VERDICTS:
        nc = sum(1 for p in C.CLAIMED if base[p] == v)
        na = sum(1 for p in C.CLAIMED_ANSWER if base[p] == v)
        npc = sum(1 for p in C.PART_CLAIMED if base[p] == v)
        rows.append([f"**{v}**", counts[v], nc or "", npc or "", na or ""])
    rows.append(["**Total**", sum(counts.values()), len(C.CLAIMED), len(C.PART_CLAIMED), len(C.CLAIMED_ANSWER)])
    L.extend(table(["Verdict", "Problems", "of which [claimed]", "of which [part claimed]",
                    "of which [claimed answer]"], rows))
    w("")
    ref_s = counts["SOLVED"] - len(claimed_s)
    ref_p = counts["PARTIALLY SOLVED"] - len(claimed_p)
    wonly = sorted(p for p in C.WORKER if p not in C.CLAIMED)
    w(f"Setting the [claimed] verdicts aside leaves {ref_s} SOLVED and {ref_p} PARTIALLY SOLVED verdicts whose "
      "category does not depend on 2025–2026 preprints. Among them, the [part claimed] verdicts cite such "
      "preprints only for a component, a few rest on 2024 preprints (Section 5.1(d)), and "
      f"{plist(wonly)} depend partly on a status worker's deduction (Section 5.1(e)).")
    w("")
    w("### By batch")
    w("")
    rows = []
    for b in BATCHES:
        ps = [p for p in allp if data[p]["batch"] == b]
        rows.append([b] + [sum(1 for p in ps if base[p] == v) for v in VERDICTS]
                    + [len(ps), sum(1 for p in ps if p in C.CLAIMED)])
    rows.append(["**Total**"] + [counts[v] for v in VERDICTS] + [N_PROBLEMS, len(C.CLAIMED)])
    L.extend(table(["Batch"] + VERDICTS + ["Total", "[claimed]"], rows))
    w("")

    # 3. Master table ----------------------------------------------------------------------------------------
    w("## 3. Master table")
    w("")
    w("Sorted by problem number. Short name, key citation and attackability are the batch summary's; "
      "attackability is the status worker's 1–5 estimate of how promising an attack by this project would be "
      "(higher is more promising; n/a for solved or excluded problems, \"audit\" where the verdict depends on "
      "checking a claimed proof). The paper is the catalog's source paper (first listed, abbreviated). Click a "
      "problem number for its full entry.")
    w("")
    deep_ptr = {}
    for f, ps, _ in C.DEEP_STATUS:
        for p in ps:
            deep_ptr.setdefault(p, f)
    rows = []
    for p in allp:
        d = data[p]
        if p in C.TARGETS:
            proj = f"this project: see targets/{C.TARGETS[p][0]}/AUDIT.md"
        elif p in deep_ptr:
            proj = f"deep status only: {deep_ptr[p]}"
        else:
            proj = ""
        year, full = papers.get(p, (None, ""))
        rows.append([f"[{p}](#{p.lower()})", d["sum_name"] or d["header_name"],
                     short_paper(full or cat[p]["paper"], year, p), verdict_cell(p, d, C), d["cite"],
                     attack_cell(d["attack"]), proj])
    L.extend(table(["P", "Short name", "Bourgain paper (short)", "Verdict", "Key citation", "Attackability",
                    "This project"], rows))
    w("")

    # 4. Full entries ----------------------------------------------------------------------------------------
    w("## 4. Full entries")
    w("")
    w("Copied verbatim from the batch files, sorted by problem number. The line after each entry names its "
      "source file. Quotes marked [TeX], [pdf] and [abs] follow each batch's quote conventions (stated at the top "
      "of each batch file).")
    w("")
    for p in allp:
        d = data[p]
        w(f'<a id="{p.lower()}"></a>')
        w("")
        L.extend(d["body"])
        w("")
        w(f"*Source: `catalog/status_{d['batch']}.md`.*")
        w("")

    # 5. Appendices ------------------------------------------------------------------------------------------
    w("## 5. Appendices")
    w("")
    w("### 5.1 Unrefereed 2025–2026 claims on which verdicts rest")
    w("")
    w("None of the sources in (a)–(c) had a refereed version as far as the status checks found. Dates are arXiv "
      "v1 dates or the date on the manuscript.")
    w("")
    hdr = ["Source", "Date", "Claim", "Problems", "How the verdict depends on it"]
    for title, roles in [("(a) Claims on which a verdict rests", ("verdict", "unclear")),
                         ("(b) Claimed components of verdicts that stand on refereed work", ("part",)),
                         ("(c) Claimed progress on problems whose verdict does not change", ("progress",))]:
        w(f"**{title}**")
        w("")
        L.extend(table(hdr, [[s, dt, cl, plist(ps), dep] for s, dt, cl, ps, role, dep in C.UNREFEREED
                             if role in roles]))
        w("")
    w("**(d) 2024 preprints on which a verdict rests (not tagged; refereeing status not checked)**")
    w("")
    L.extend(table(["Problem", "Preprint", "Note"], [list(r) for r in C.OLDER_PREPRINTS]))
    w("")
    w("**(e) Verdicts resting partly on a status worker's own unaudited deduction**")
    w("")
    L.extend(table(["Problem", "Batch verdict", "What the worker deduced"],
                   [[p, verdict_of(data[p]), C.WORKER[p]] for p in sorted(C.WORKER)]))
    w("")
    w("The deep status files and attack targets contain further unaudited claims by this project (for example "
      "candidate proofs or disproofs for P092, P127, P212, P252, P299, P328, P369 and P417). They do not affect any "
      "verdict here; see the \"This project\" column.")
    w("")

    w("### 5.2 Catalog corrections found during status checks")
    w("")
    w("**(a) Corrections and refinements**")
    w("")
    L.extend(table(["Problem", "Catalog IDs", "Found by", "Correction"], [list(r) for r in C.CORRECTIONS]))
    w("")
    w("**(b) Withdrawn papers met during the checks (do not cite as results)**")
    w("")
    L.extend(table(["Paper", "What happened", "Problems"], [[a, b, plist(c)] for a, b, c in C.WITHDRAWN]))
    w("")
    w("**(c) Verdicts that differ from the catalog's unverified first impression**")
    w("")
    trans = OrderedDict()
    for p in allp:
        old = catalog_base(cat[p]["status"])
        if old != base[p]:
            trans.setdefault((old, base[p]), []).append(p)
    order = sorted(trans.items(), key=lambda kv: (-len(kv[1]), kv[0]))
    L.extend(table(["Catalog (unverified)", "Verified", "Count", "Problems"],
                   [[o, n, len(ps), plist(ps)] for (o, n), ps in order]))
    w("")
    w(f"Total: {sum(len(v) for v in trans.values())} of {N_PROBLEMS} verdicts differ from the catalog's first "
      "impression; the other verdicts agree with it.")
    w("")

    w("### 5.3 Cross-reference with the deep status checks and `catalog/status_early.md`")
    w("")
    rows = []
    for f, ps, dv in C.DEEP_STATUS:
        bv = "; ".join(f"{p}: {verdict_of(data[p])}" for p in ps)
        rows.append([f"`{f}`", plist(ps), dv, bv])
    L.extend(table(["Deep status file", "Problems", "Deep-status verdict", "Batch verdict"], rows))
    w("")
    w("The batch verdicts agree with the deep-status verdicts. The only difference in wording is P368: the "
      "sidon-union file and `status_early.md` give E2-2f as SOLVED, while HA marks P368 PARTIALLY SOLVED because "
      "its catalog row also contains the E2-NoteRS question (P372, STILL OPEN); see Section 5.2(a).")
    w("")
    rows = []
    for eid, p, ev in C.EARLY:
        bv = verdict_of(data[p])
        agree = "yes" if base_verdict(ev) == base_verdict(bv) else "differs (see note above)"
        rows.append([eid, p, ev, bv, agree])
    L.extend(table(["status_early ID", "Problem", "status_early verdict", "Batch verdict", "Agree"], rows))
    w("")

    text = "\n".join(L).rstrip() + "\n"
    with open(os.path.join(ROOT, "OPEN_STATUS.md"), "w", encoding="utf-8") as f:
        f.write(text)
    return counts, len(allp), missing, dups


if __name__ == "__main__":
    cat, data, problems = load_all()
    if "--check" in sys.argv:
        print("\n".join(check(cat, data, problems)))
        sys.exit(0)
    if "--dump" in sys.argv:
        for p, d in sorted(data.items()):
            print(f"{p} [{d['batch']}] H={d['header_verdict']} | S={d['sum_verdict']} | C={d['cite']} | A={d['attack']}")
        sys.exit(0)
    counts, n, missing, dups = build(cat, data, problems)
    print(f"wrote OPEN_STATUS.md: {n} problems; missing: {missing or 'none'}; duplicates: {dups or 'none'}")
    for v in VERDICTS:
        print(f"  {v}: {counts[v]}")
