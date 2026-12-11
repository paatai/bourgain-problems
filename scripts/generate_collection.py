#!/usr/bin/env python3
"""Build problems.yaml and problems/<id>-<slug>/problem.tex from the hunt snapshot.

The snapshot is read-only input under source/. Re-running overwrites generated
TeX. Hand edits to a sheet should be made after generation, or in
scripts/target_pages.py for the eight attacked targets.
"""

from __future__ import annotations

import re
import unicodedata
from pathlib import Path

import yaml

from target_pages import AREAS as TARGET_AREAS
from target_pages import OUR as TARGET_OUR
from target_pages import PAGES, SLUGS
from texutil import document, prose_to_latex

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "source"
CATALOG = SOURCE / "CATALOG.md"
STATUS = SOURCE / "OPEN_STATUS.md"

# Catalog text names the roles of the original hunt; public pages use neutral words.
ROLE_FIXES = [("Where the catalog records a worker's English translation, it is included after the quotation.", 'Where the catalog records an English translation (ours), it is included after the quotation.'), ("Translation (worker's)", 'Translation (ours)'), ('WORKER REMARK (unaudited)', 'Remark (ours, unaudited)'), ('WORKER REMARK', 'Remark (ours, unaudited)'), ('[WORKER-CLAIM, elementary]', '[Remark (ours, unaudited), elementary]'), ("Worker's note", 'Note (ours, unaudited)'), ("(upper bound, worker's combination)", '(upper bound, our combination)'), ("Worker's deduction (not stated in any paper found)", 'Our deduction (not stated in any paper found)'), ('Worker notes there bound', 'Notes there bound'), ("The deep-status worker's unaudited Theorem A gives", 'An unaudited argument of ours (Theorem A of the status notes) gives'), ('The constructor records a gap at the prime \\(2\\)', 'There is a gap at the prime \\(2\\)'), ("worker's embedding", 'our embedding'), ("worker's note", 'our note'), ("by worker's check", 'by our check'), ('(worker)', '(our check)')]
ROLE_FIXES += [('Pointer in the status table: targets/candidates/qw$_{d}$oubling/SCOUT.md.', 'Pointer in the status table: our status notes.'), ('verdict copied from targets/candidates/qw$_{d}$oubling/SCOUT.md.', 'verdict copied from our status notes.'), ('The scout explains the doubling by a symmetry lemma.', 'Our notes explain the doubling by a symmetry lemma (unaudited).'), ('the scout file found no paper', 'our status check found no paper'), ('\\paragraph{Context (flag for the coordinator)}', '\\paragraph{Context}')]


def neutral_roles(text: str) -> str:
    for old, new in ROLE_FIXES:
        text = text.replace(old, new)
    return text

AREA_ORDER = [
    "Harmonic analysis",
    "Geometric measure theory",
    "Partial differential equations and mathematical physics",
    "Number theory",
    "Ergodic theory",
    "Additive combinatorics",
    "Banach spaces and functional analysis",
    "Convex and metric geometry",
    "Complex analysis",
    "Operator theory",
    "Probability",
    "Combinatorics, Boolean analysis, and theoretical computer science",
    "Real analysis",
    "Descriptive set theory",
    "Other",
]

STOP = {
    "a", "an", "the", "of", "for", "and", "or", "in", "on", "to", "is", "are",
    "does", "do", "by", "with", "from", "its", "be", "at", "as", "if", "than",
    "via", "into", "over", "under", "not", "no", "vs",
}


def split_cells(line: str) -> list[str]:
    parts = re.split(r"(?<!\\)\|", line)
    return [p.strip().replace(r"\|", "|") for p in parts[1:-1]]


def strip_md(s: str) -> str:
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\s+", " ", s).strip()
    return s


def status_bucket(verdict: str) -> str:
    v = strip_md(verdict)
    if v.startswith("SOLVED"):
        return "SOLVED"
    if v.startswith("PARTIALLY"):
        return "PARTIALLY SOLVED"
    if v.startswith("STILL OPEN"):
        return "OPEN"
    if v.startswith("UNCLEAR"):
        return "UNCLEAR"
    if v.startswith("EXCLUDED"):
        return "EXCLUDED"
    raise SystemExit(f"unparsed verdict: {verdict}")


def status_label(verdict: str) -> str:
    v = strip_md(verdict)
    bucket = status_bucket(v)
    rest = v[len({"SOLVED": "SOLVED", "PARTIALLY SOLVED": "PARTIALLY SOLVED", "OPEN": "STILL OPEN", "UNCLEAR": "UNCLEAR", "EXCLUDED": "EXCLUDED-OWNER"}.get(bucket, "")) :]
    # STILL OPEN was stripped only if we used the raw prefix. Do it explicitly.
    if v.startswith("STILL OPEN"):
        rest = v[len("STILL OPEN") :]
    elif v.startswith("PARTIALLY SOLVED"):
        rest = v[len("PARTIALLY SOLVED") :]
    elif v.startswith("SOLVED"):
        rest = v[len("SOLVED") :]
    elif v.startswith("UNCLEAR"):
        rest = v[len("UNCLEAR") :]
    elif v.startswith("EXCLUDED-OWNER"):
        rest = v[len("EXCLUDED-OWNER") :]
    rest = rest.strip()
    rest = rest.replace("[claimed]", "(claimed)").replace("[part claimed]", "(part claimed)")
    rest = rest.replace("[claimed answer]", "(claimed answer)").replace("[worker]", "(our check)")
    rest = re.sub(r"\s+", " ", rest).strip(" -")
    if rest.startswith("(") and rest.endswith(")"):
        inner = rest[1:-1]
        # drop a redundant "(literature)" 
        if inner == "literature":
            return bucket
        return f"{bucket} ({inner})"
    if rest:
        return f"{bucket} ({rest})" if not rest.startswith("(") else f"{bucket} {rest}"
    return bucket


def slugify(title: str) -> str:
    t = unicodedata.normalize("NFKD", title)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = t.lower()
    t = re.sub(r"[^a-z0-9]+", "-", t).strip("-")
    parts = [p for p in t.split("-") if p not in STOP and not p.isdigit()]
    t = "-".join(parts)[:48].strip("-")
    return t or "problem"


def classify(area: str, title: str, batch: str) -> str:
    blob = f"{area} {title}".lower()

    def has(*words: str) -> bool:
        return any(w in blob for w in words)

    if has("descriptive set", "baire class", "polish"):
        return "Descriptive set theory"
    if has("ergodic", "recurrence", "return time", "return-time", "wiener"):
        return "Ergodic theory"
    if has(
        "pde", "dispersive", "schrodinger", "schrödinger", "nls", "kdv", "navier",
        "wave map", "strichartz", "well-posed", "spectral", "gibbs", "anderson",
        "mathematical physics", "zakharov", "nonlinear wave", "kinetic", "gelfand",
    ):
        return "Partial differential equations and mathematical physics"
    if has("additive combinator", "sum-product", "sumset", "arithmetic progression", "szemer"):
        return "Additive combinatorics"
    if has(
        "number theory", "dirichlet", "modular form", "automorphic", "sieve",
        "prime number", "zeta function", "exponential sum", "circle method",
    ) or area.strip().lower() in {"nt", "analytic number theory"}:
        return "Number theory"
    if has("kakeya", "besicovitch", "nikodym", "geometric measure", "hausdorff dimension"):
        return "Geometric measure theory"
    if has(
        "convex", "zonoid", "zonotope", "mahler", "slicing", "isotropic", "busemann",
        "banach-mazur", "banach–mazur", "metric ramsey", "metric geometr", "lipschitz embedding",
    ):
        return "Convex and metric geometry"
    if has(
        "harmonic", "fourier", "maximal function", "restriction", "multiplier", "sidon",
        "bochner", "singular integral", "oscillatory", "decoupling",
    ):
        return "Harmonic analysis"
    if has(
        "complex", "analytic function", "hardy", "corona", "polydisc", "several complex",
        "bergman", "disc algebra", "h^infty", "h^\\infty",
    ):
        return "Complex analysis"
    if has("operator theory", "operator algebra", "kadison", "similarity problem", "halmos"):
        return "Operator theory"
    if has("boolean", "computer", "circuit", "influence", "combinator", "graph", "coding", "discrete geometry"):
        return "Combinatorics, Boolean analysis, and theoretical computer science"
    if has("probability", "percolat", "random"):
        return "Probability"
    if has("banach", "functional analysis", "cotype", "radon", "dunford", "local theory", "unconditional"):
        return "Banach spaces and functional analysis"
    if has("real analysis", "differentiation", "covering"):
        return "Real analysis"
    return {
        "NT1": "Number theory",
        "NT2": "Number theory",
        "PDE": "Partial differential equations and mathematical physics",
        "HA": "Harmonic analysis",
        "BG": "Banach spaces and functional analysis",
        "OTHER": "Other",
    }.get(batch, "Other")


def parse_status_table(text: str) -> dict[str, dict]:
    mt = text.split("## 3. Master table")[1].split("## 4.")[0]
    out = {}
    for line in mt.splitlines():
        if not line.startswith("| [P"):
            continue
        cells = split_cells(line)
        pid = re.match(r"\[(P\d+)\]", cells[0]).group(1)
        out[pid] = {
            "title": strip_md(cells[1]),
            "paper_short": strip_md(cells[2]),
            "verdict_raw": strip_md(cells[3]),
            "key_citation": strip_md(cells[4]),
        }
    return out


def parse_status_entries(text: str) -> dict[str, dict]:
    sec = text.split("## 4. Full entries")[1].split("## 5. Appendices")[0]
    parts = re.split(r"\n### (P\d+) ", sec)
    out = {}
    for i in range(1, len(parts), 2):
        pid, body = parts[i], parts[i + 1]
        src = ""
        m = re.search(r"\*Source:\s*`([^`]+)`", body)
        if m:
            src = m.group(1)
        batch = ""
        bm = re.search(r"status_([A-Z0-9]+)\.md", src)
        if bm:
            batch = bm.group(1)
        body = re.sub(r"\n\*Source:.*\*", "", body, flags=re.S).strip()
        # drop the heading remainder on the first line (title -- STATUS)
        body = re.sub(r"^.*?\n", "", body, count=1)
        out[pid] = {"body": body.strip(), "batch": batch}
    return out


def split_field(line: str):
    if not line.startswith("- "):
        return None
    depth = 0
    for i, ch in enumerate(line):
        if ch == "(":
            depth += 1
        elif ch == ")":
            depth = max(0, depth - 1)
        elif ch == ":" and depth == 0 and i > 2:
            return line[2:i].strip(), line[i + 1 :].strip()
    return None


def parse_fields(body: str) -> list[tuple[str, str]]:
    out = []
    cur = None
    buf: list[str] = []
    for line in body.splitlines():
        sp = split_field(line) if line.startswith("- ") else None
        if sp:
            if cur:
                out.append((cur, "\n".join(buf).strip()))
            cur, val = sp
            buf = [val]
        elif cur is not None:
            buf.append(line)
    if cur:
        out.append((cur, "\n".join(buf).strip()))
    return out


def parse_catalog(text: str) -> dict[str, dict]:
    sec = text.split("## 3. Full entries")[1].split("## 4. Papers checked")[0]
    idx = text.split("## 2. Master index")[1].split("## 3.")[0]
    index = {}
    for line in idx.splitlines():
        if not line.startswith("| P"):
            continue
        cells = split_cells(line)
        if not cells or not re.match(r"P\d+$", cells[0]):
            continue
        index[cells[0]] = {
            "ids": cells[1],
            "paper_long": cells[2],
            "location_index": cells[3],
            "statement": cells[4],
            "area_raw": cells[5],
        }

    problems: dict[str, dict] = {}
    paper = {"year": None, "heading": "", "link": ""}
    cur = None
    source = None

    def close_source():
        nonlocal source
        if cur is not None and source is not None:
            cur["sources"].append(source)
        source = None

    def close_problem():
        nonlocal cur
        close_source()
        if cur is not None:
            problems[cur["id"]] = cur
        cur = None

    for line in sec.splitlines():
        if line.startswith("### ") and not line.startswith("####"):
            close_problem()
            m = re.match(r"### (\d{4})\s+[—–-]\s+(.*)$", line)
            if m:
                paper = {"year": int(m.group(1)), "heading": m.group(2).strip(), "link": ""}
            else:
                paper = {"year": paper.get("year"), "heading": line[4:].strip(), "link": ""}
            continue
        if line.startswith("Link: ") and cur is None:
            paper["link"] = line[len("Link: ") :].strip()
            continue
        if line.startswith("#### P"):
            close_problem()
            m = re.match(r"#### (P\d+)\s+[—–-]\s+(.*)$", line)
            cur = {
                "id": m.group(1),
                "heading": m.group(2).strip(),
                "year": paper.get("year"),
                "paper_heading": paper.get("heading", ""),
                "link": paper.get("link", ""),
                "sources": [],
            }
            source = None
            continue
        if cur is None:
            continue
        if line.startswith("##### "):
            close_source()
            source = {"id": line[6:].split()[0], "fields": []}
            continue
        if source is None:
            continue
        sp = split_field(line) if line.startswith("- ") else None
        if sp:
            source["fields"].append([sp[0], sp[1]])
        elif source["fields"]:
            source["fields"][-1][1] += "\n" + line
    close_problem()

    for pid, row in index.items():
        if pid not in problems:
            problems[pid] = {
                "id": pid,
                "heading": row["statement"],
                "year": None,
                "paper_heading": row["paper_long"],
                "link": "",
                "sources": [],
            }
        problems[pid]["index"] = row
    return problems


def field_map(source: dict) -> dict[str, str]:
    out = {}
    for key, val in source["fields"]:
        out.setdefault(key, val.strip())
        # keep duplicates under a list-like suffix
        out.setdefault("_all_" + key.split()[0], [])
    # rebuild lists
    lists: dict[str, list[str]] = {}
    for key, val in source["fields"]:
        lists.setdefault(key, []).append(val.strip())
    source["map"] = {k: "\n".join(v) for k, v in lists.items()}
    return source["map"]


def primary_quotes(prob: dict) -> list[dict]:
    quotes = []
    for src in prob["sources"]:
        fmap = {}
        order = []
        for key, val in src["fields"]:
            if key not in fmap:
                order.append(key)
            fmap.setdefault(key, [])
            fmap[key].append(val.strip())
        paper = " ".join(fmap.get("Paper", fmap.get("Posed in", [""])))
        location = " ".join(fmap.get("Location", ["not recorded"]))
        text_source = " ".join(fmap.get("Source of text", [""]))
        area = " ".join(fmap.get("Area", [""]))
        blobs = []
        for key, vals in fmap.items():
            lk = key.lower()
            if lk.startswith("quote") or lk == "statement":
                for val in vals:
                    blobs.append((key, val))
        if not blobs:
            continue
        for key, val in blobs:
            secondary = "secondary" in key.lower() or val.lower().startswith("(secondary")
            quotes.append(
                {
                    "source_id": src["id"],
                    "key": key,
                    "text": val,
                    "paper": paper,
                    "location": location,
                    "text_source": text_source,
                    "area": area,
                    "secondary": secondary,
                }
            )
    return quotes


def choose_primary(quotes: list[dict]) -> tuple[dict | None, list[dict]]:
    if not quotes:
        return None, []
    for q in quotes:
        if not q["secondary"] and q["key"].lower().startswith("quote"):
            rest = [x for x in quotes if x is not q]
            return q, rest
    for q in quotes:
        if not q["secondary"]:
            rest = [x for x in quotes if x is not q]
            return q, rest
    return quotes[0], quotes[1:]


def year_of(prob: dict, paper_short: str) -> int | None:
    if prob.get("year"):
        return int(prob["year"])
    years = re.findall(r"\b(?:19|20)\d{2}\b", paper_short)
    return int(years[-1]) if years else None


def latex_quote_block(q: dict) -> str:
    raw = q["text"].strip()
    note = ""
    if "Translation (worker" in raw:
        note = (
            "\\noindent\\emph{Where the catalog records an English translation (ours), it is included after the quotation. "
            "That translation is not Bourgain's text.}\n\n"
        )
    kind = ""
    if q["secondary"] or q["key"].lower() == "statement":
        kind = (
            "\\noindent\\emph{This quotation is not taken from Bourgain's own sentence in the catalog entry. "
            "It is the wording recorded from a later source, as marked there.}\n\n"
        )
    return kind + note + "\\begin{quote}\n" + prose_to_latex(raw) + "\n\\end{quote}\n"


def sentence_split(text: str) -> list[str]:
    text = re.sub(r"\s+", " ", text).strip()
    parts = re.split(r"(?<=[.?!])\s+(?=[A-Z\"“\(])", text)
    return [p.strip() for p in parts if p.strip()]


def auto_restatement(statement: str, quote_text: str) -> str:
    sents = sentence_split(quote_text)
    def_keys = (
        "denot", "defin", " we write ", " write ", " where ", " let ", " put ",
        " consisting ", " is called ", " we call ", " that is,", " i.e.", " i.e ",
        " means ", " stand for ", " set ",
    )
    questions = [s for s in sents if "?" in s]
    definitions = []
    for s in sents:
        low = " " + s.lower() + " "
        if s in questions:
            continue
        if any(k in low for k in def_keys):
            definitions.append(s)
    chunks = []
    chunks.append(
        "The quotation is the statement as recorded. The lines below separate that statement into a question and the definitions the quotation itself contains. Notation that the quotation does not define is the notation of the cited paper."
    )
    if definitions:
        chunks.append("\\paragraph{Definitions in the quotation.}")
        chunks.append("\\begin{itemize}")
        for d in definitions[:8]:
            chunks.append("\\item " + prose_to_latex(d))
        chunks.append("\\end{itemize}")
    else:
        chunks.append(
            "\\paragraph{Definitions.} The quotation does not isolate a separate list of definitions."
        )
    chunks.append("\\paragraph{Question.}")
    if questions:
        for q in questions[:4]:
            chunks.append("\\begin{question}\n" + prose_to_latex(q) + "\n\\end{question}")
    else:
        short = statement.strip() or quote_text[:800]
        chunks.append("\\begin{question}\n" + prose_to_latex(short) + "\n\\end{question}")
        if statement.strip() and questions == []:
            chunks.append(
                "The catalog's one-line summary of the same question is: "
                + prose_to_latex(statement.strip())
                + "."
            )
    if questions and statement.strip():
        # include the short form only when it is not identical to the question
        short = re.sub(r"\s+", " ", statement).strip()
        joined = " ".join(questions)
        if short and short not in joined and len(short) < 400:
            chunks.append("\\paragraph{Short form recorded in the catalog index.} " + prose_to_latex(short) + ".")
    return "\n".join(chunks)


def status_to_latex(body: str) -> str:
    """Drop search logs. Keep evidence, what remains, and the latest citation."""
    lines = body.splitlines()
    blocks: list[tuple[str, list[str]]] = []
    current_key = "Record"
    current: list[str] = []
    skip_prefixes = ("searches done", "attackability", "searches")

    def flush():
        nonlocal current
        if current_key.lower().startswith(skip_prefixes):
            current = []
            return
        text = "\n".join(current).strip()
        if text:
            blocks.append((current_key, current))
        current = []

    for line in lines:
        sp = split_field(line) if line.startswith("- ") else None
        if sp and not line.startswith("  "):
            flush()
            current_key = sp[0]
            current = [sp[1]] if sp[1] else []
        else:
            current.append(line)
    flush()
    if not blocks:
        return prose_to_latex(body)

    out = []
    for key, buf in blocks:
        out.append("\\paragraph{" + prose_to_latex(key) + "}")
        out.append(bullet_block(buf))
    return "\n".join(out)


def bullet_block(lines: list[str]) -> str:
    items: list[str] = []
    paras: list[str] = []
    cur = None

    def emit_item():
        nonlocal cur
        if cur is not None and cur.strip():
            items.append(cur.strip())
        cur = None

    for line in lines:
        stripped = line.strip()
        if stripped.startswith("- "):
            emit_item()
            cur = stripped[2:].strip()
        elif cur is not None and (line.startswith(" ") or stripped == "" or not split_field(line)):
            if stripped:
                cur += " " + stripped
        else:
            emit_item()
            if stripped:
                paras.append(stripped)
    emit_item()
    chunks = []
    if paras:
        chunks.append(prose_to_latex(" ".join(paras)))
    if items:
        chunks.append("\\begin{itemize}")
        for it in items:
            chunks.append("\\item " + prose_to_latex(it))
        chunks.append("\\end{itemize}")
    return "\n".join(chunks) if chunks else ""


def plain_tex(s: str) -> str:
    """ASCII-only text that cannot break a compile. Used when typesetting the source fails."""
    out = []
    for ch in s:
        if ch == "\\":
            out.append(r"\textbackslash{}")
        elif ch == "^":
            out.append(r"\^{}")
        elif ch == "~":
            out.append(r"\textasciitilde{}")
        elif ch in "$%&#_{}":
            out.append("\\" + ch)
        elif ord(ch) < 128:
            out.append(ch)
        else:
            name = unicodedata.name(ch, "symbol").lower().replace(" ", "-")
            out.append("[" + name + "]")
    return "".join(out)


def build_tex(pid: str, meta: dict, prob: dict, entry: dict, safe: bool = False) -> str:
    title = meta["title"]
    quotes = primary_quotes(prob)
    primary, others = choose_primary(quotes)
    page = PAGES.get(pid)

    fmt = plain_tex if safe else prose_to_latex
    citation_bits = []
    if primary:
        citation_bits.append("\\paragraph{Paper.} " + fmt(primary["paper"]))
        citation_bits.append("\\paragraph{Location.} " + fmt(primary["location"]))
        if prob.get("year"):
            citation_bits.append(f"\\paragraph{{Year.}} {prob['year']}.")
        if primary.get("text_source"):
            citation_bits.append(
                "\\paragraph{How the text was read.} " + fmt(primary["text_source"])
            )
        if prob.get("paper_heading"):
            citation_bits.append(
                "\\paragraph{Catalog heading.} " + fmt(prob["paper_heading"])
            )
        if prob.get("link"):
            link = prob["link"].split()[0]
            citation_bits.append("\\paragraph{Link.} \\url{" + link.replace("%", r"\%").replace("_", r"\_") + "}")
    else:
        citation_bits.append("\\paragraph{Paper.} " + fmt(meta["paper_short"]))
        if prob.get("year"):
            citation_bits.append(f"\\paragraph{{Year.}} {prob['year']}.")
        citation_bits.append(
            "The catalog entry for this problem records a later author's statement rather than a quotation from Bourgain. "
            "The short form is given in the restatement."
        )

    quote_tex = []
    if safe:
        if primary:
            quote_tex.append(
                "\\noindent\\emph{The quotation is printed below with special characters written out, "
                "so that the sheet compiles. The wording is the catalog's.}\n\n"
                "\\begin{quote}\n" + plain_tex(primary["text"]) + "\n\\end{quote}"
            )
        else:
            statement = prob.get("index", {}).get("statement", "")
            quote_tex.append("\\begin{quote}\n" + plain_tex(statement) + "\n\\end{quote}")
    elif primary:
        quote_tex.append(latex_quote_block(primary))
    else:
        statement = prob.get("index", {}).get("statement", "")
        quote_tex.append("\\begin{quote}\n" + prose_to_latex(statement) + "\n\\end{quote}")
    # other substantially different quotes, at most two
    seen = {re.sub(r"\s+", " ", (primary or {}).get("text", ""))[:180]}
    extra = 0
    for q in others:
        key = re.sub(r"\s+", " ", q["text"])[:180]
        if key in seen:
            continue
        seen.add(key)
        extra += 1
        if extra > 2:
            break
        loc = fmt(q["location"])
        quote_tex.append(
            f"\\paragraph{{Further quotation ({q['source_id']}).}} Location: {loc}."
        )
        if safe:
            quote_tex.append("\\begin{quote}\n" + plain_tex(q["text"]) + "\n\\end{quote}")
        else:
            quote_tex.append(latex_quote_block(q))

    if page and page.get("restatement"):
        rest = page["restatement"]
    elif safe:
        statement = prob.get("index", {}).get("statement", meta["title"])
        qtext = primary["text"] if primary else statement
        rest = (
            "\\begin{quote}\n" + plain_tex(statement) + "\n\\end{quote}\n\n"
            "The quotation above is the statement. Notation not expanded in this safe transcription is the notation of the cited paper.\n"
        )
    else:
        statement = prob.get("index", {}).get("statement", meta["title"])
        qtext = primary["text"] if primary else statement
        rest = auto_restatement(statement, qtext)

    if page and page.get("previous"):
        prev = page["previous"]
    elif safe:
        prev = (
            "Literature verdict recorded on 5~December 2026: \\textbf{"
            + plain_tex(meta["status_label"])
            + "}.\n\n"
            "Pointer in the status table: "
            + plain_tex(meta["key_citation"])
            + ".\n\n"
            "\\begin{quote}\n" + plain_tex(entry.get("body", "")) + "\n\\end{quote}\n"
        )
    else:
        prev = (
            "Literature verdict recorded on 5~December 2026: \\textbf{"
            + prose_to_latex(meta["status_label"])
            + "}.\n\n"
            "Pointer in the status table: "
            + prose_to_latex(meta["key_citation"])
            + ".\n\n"
            + status_to_latex(entry.get("body", ""))
        )

    if page and page.get("progress"):
        prog = page["progress"]
    else:
        prog = "No progress yet."

    body = f"""
\\section{{Statement}}
\\subsection{{Citation}}
{chr(10).join(citation_bits)}

\\subsection{{Verbatim quotation}}
{chr(10).join(quote_tex)}

\\subsection{{Restatement}}
{rest}

\\section{{Previous results}}
{prev}

\\section{{Our progress}}
{prog}
"""
    safe_title = prose_to_latex(title)
    # title commands must be robust; drop anything that slipped through as a paragraph break
    safe_title = safe_title.replace("\n", " ")
    return document(safe_title, body)


def main() -> None:
    import argparse

    ap = argparse.ArgumentParser()
    ap.add_argument(
        "--safe",
        default="",
        help="Comma-separated problem ids to rewrite in the compile-safe transcription.",
    )
    args = ap.parse_args()
    safe_ids = {x.strip() for x in args.safe.split(",") if x.strip()}
    cat = CATALOG.read_text(encoding="utf-8")
    st = STATUS.read_text(encoding="utf-8")
    table = parse_status_table(st)
    entries = parse_status_entries(st)
    catalog = parse_catalog(cat)
    if set(table) != set(entries):
        raise SystemExit(f"status mismatch {set(table)^set(entries)}")

    records = []
    used_slugs: dict[str, str] = {}
    for n in range(1, 430):
        pid = f"P{n:03d}"
        meta_row = table[pid]
        prob = catalog.get(pid, {"sources": [], "year": None, "paper_heading": "", "link": "", "index": {}})
        entry = entries[pid]
        bucket = status_bucket(meta_row["verdict_raw"])
        label = status_label(meta_row["verdict_raw"])
        area_raw = prob.get("index", {}).get("area_raw", "")
        area = TARGET_AREAS.get(pid) or classify(area_raw, meta_row["title"], entry.get("batch", ""))
        year = year_of(prob, meta_row["paper_short"])
        slug = ""
        pdf = ""
        our = ""
        solution = ""
        if bucket in {"OPEN", "PARTIALLY SOLVED", "UNCLEAR"}:
            slug = SLUGS.get(pid) or slugify(meta_row["title"])
            base = slug
            k = 2
            while slug in used_slugs and used_slugs[slug] != pid:
                slug = f"{base}-{k}"
                k += 1
            used_slugs[slug] = pid
            folder = f"p{pid[1:]}-{slug}"
            pdf = f"problems/{folder}/problem.pdf"
            our = TARGET_OUR.get(pid, "No progress yet.")
            if not safe_ids or pid in safe_ids:
                tex = build_tex(
                    pid,
                    {
                        "title": meta_row["title"],
                        "paper_short": meta_row["paper_short"],
                        "status_label": label,
                        "key_citation": meta_row["key_citation"],
                    },
                    prob,
                    entry,
                    safe=pid in safe_ids,
                )
                dest = ROOT / "problems" / folder
                dest.mkdir(parents=True, exist_ok=True)
                # A full run must not overwrite a sheet already rewritten in safe mode.
                if safe_ids or not (dest / "problem.tex").exists() or pid not in safe_ids:
                    if not safe_ids or pid in safe_ids:
                        (dest / "problem.tex").write_text(neutral_roles(tex), encoding="utf-8")
        elif bucket == "SOLVED":
            solution = meta_row["key_citation"]
        records.append(
            {
                "id": pid,
                "title": meta_row["title"],
                "area": area,
                "year": year,
                "paper": meta_row["paper_short"],
                "status": bucket,
                "status_label": label,
                "our_progress": our,
                "slug": slug,
                "pdf": pdf,
                "solution": solution,
            }
        )

    payload = {
        "description": (
            "Index of problems stated in Jean Bourgain's papers. "
            "Status is the literature verdict of 5 December 2026. "
            "Sheets exist for every problem that is not solved and not excluded."
        ),
        "areas": AREA_ORDER,
        "problems": records,
    }
    (ROOT / "problems.yaml").write_text(
        neutral_roles(yaml.safe_dump(payload, sort_keys=False, allow_unicode=True, width=100)),
        encoding="utf-8",
    )
    from collections import Counter

    c = Counter(r["status"] for r in records)
    print("wrote", len(records), "records", dict(c))
    sheets = [r for r in records if r["pdf"]]
    print("sheets", len(sheets))
    areas = Counter(r["area"] for r in sheets)
    for a, k in areas.most_common():
        print(f"  {k:4} {a}")


if __name__ == "__main__":
    main()
