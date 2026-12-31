#!/usr/bin/env python3
"""Rewrite README.md from problems.yaml.

Pass --existing-only to list a sheet only when its PDF is already on disk.
The default lists every non-solved, non-excluded problem.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]

# A table column is never narrower than the longest unbreakable run in it, and a long digit fraction has no break
# opportunity (GitHub strips <wbr>). Spaces around the slash let numerator and denominator wrap separately.
LONG_FRACTION = re.compile(r"(\d{10,})/(\d{10,})")
# An underscore after a sign that is neither a letter, a digit nor a space can open or close emphasis in Markdown. With two
# of them in a cell, as in the norms of P151, GitHub drops both and sets the text between them in italics.
UNDERSCORE = re.compile(r"(?<=[^\w\s])_")


def esc(text: str) -> str:
    text = text.replace("\n", " ").replace("|", "/").replace("[", "(").replace("]", ")")
    text = LONG_FRACTION.sub(r"\1 / \2", text)
    return UNDERSCORE.sub(r"\\_", text.strip())


def link(text: str, url: str) -> str:
    return f"[{esc(text)}]({url})"


DISK_ALT = {"solved": "solved", "partial": "partial", "open": "open", "known": "known"}


def load_project_status() -> dict[str, str]:
    path = ROOT / "project_status.yaml"
    if not path.is_file():
        return {}
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    out: dict[str, str] = {}
    for kind in ("solved", "partial"):
        for pid in (data.get(kind) or {}):
            out[str(pid)] = kind
    return out


DISK_PX = 20

# Run of no-break spaces in the header of the disk column. GitHub gives every image max-width: 100%, so an image
# alone can be squeezed; six spaces (about 25 px at GitHub's 16 px font) keep the column wider than DISK_PX, so
# every disk keeps its size.
DISK_HEADER = "&nbsp;" * 6


def link_url(url: str) -> str:
    return url.replace("(", "%28").replace(")", "%29").replace(" ", "%20")


def load_solution_links() -> dict[str, list]:
    path = ROOT / "solution_links.json"
    if not path.is_file():
        return {}
    return json.loads(path.read_text(encoding="utf-8"))


def linked_solution(rec: dict, links: dict[str, list]) -> str:
    sol = (rec.get("solution") or "").replace("\n", " ").strip()
    if rec["id"] not in links:
        raise SystemExit(
            f"solution_links.json has no entry for the solved problem {rec['id']}: every reference in the "
            "Solution column must be a link (journal page or DOI, else arXiv abs page, else another stable URL)"
        )
    out, pos = [], 0
    for text, url in links[rec["id"]]:
        i = sol.find(text, pos)
        if i < 0:
            raise SystemExit(f"solution_links.json: {rec['id']}: {text!r} not found in the solution text")
        out.append(esc_part(sol[pos:i]))
        out.append(f"[{esc_part(text)}]({link_url(url)})")
        pos = i + len(text)
    out.append(esc_part(sol[pos:]))
    return "".join(out).strip()


def esc_part(text: str) -> str:
    text = text.replace("\n", " ").replace("|", "/").replace("[", "(").replace("]", ")")
    return UNDERSCORE.sub(r"\\_", text)


def load_recorded() -> dict[str, dict]:
    path = ROOT / "recorded_results.yaml"
    if not path.is_file():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def recorded_entry(pid: str, recorded: dict[str, dict]) -> dict:
    rec = recorded.get(pid) or {}
    date = str(rec.get("date") or "").strip()
    title = str(rec.get("title") or "").strip()
    keywords = [str(k).strip() for k in (rec.get("keywords") or []) if str(k).strip()]
    if not date or not title or len(keywords) < 5:
        raise SystemExit(
            f"recorded_results.yaml: {pid} needs a date, a short title and at least five keywords "
            "(see the comment at the top of that file)"
        )
    return {"date": date, "title": title, "keywords": keywords}


def paper_paths(rec: dict) -> list[str]:
    found = {f"papers/{p.name}" for p in (ROOT / "papers").glob(f"{rec['id'].lower()}-*.pdf")}
    if rec.get("papers"):  # explicit order of the papers
        if set(rec["papers"]) != found:
            raise SystemExit(f"problems.yaml: {rec['id']}: the key papers must list exactly {sorted(found)}")
        return list(rec["papers"])
    rel = f"papers/{rec['id'].lower()}-{rec['slug']}.pdf"
    if (ROOT / rel).is_file():
        return [rel]
    # otherwise papers/<id>-<other-slug>.pdf (a paper may carry its own title slug; a problem may have several papers)
    return sorted(found)


def paper_link(rec: dict) -> str:
    paths = paper_paths(rec)
    if len(paths) == 1:
        return f"[paper (PDF)]({link_url(paths[0])})"
    return " ".join(f"[paper {i} (PDF)]({link_url(rel)})" for i, rel in enumerate(paths, 1))


def external_links(rec: dict) -> str:
    return " ".join(f"[{esc(text)}]({link_url(url)})" for text, url in (rec.get("links") or []))


def progress_extras(rec: dict) -> str:
    extras = " ".join(x for x in (paper_link(rec), external_links(rec)) if x)
    return f" {extras}" if extras else ""


def disk_kind(rec: dict, project: dict[str, str]) -> str:
    if rec["id"] in project:
        return project[rec["id"]]
    return "known" if rec["status"] == "SOLVED" else "open"


def disk_img(kind: str) -> str:
    return f'<img src="assets/status/{kind}.svg" width="{DISK_PX}" height="{DISK_PX}" alt="{DISK_ALT[kind]}">'


def disk(rec: dict, project: dict[str, str]) -> str:
    return disk_img(disk_kind(rec, project))


def anchor(area: str) -> str:
    slug = area.lower()
    for ch in " ,/":
        slug = slug.replace(ch, "-")
    while "--" in slug:
        slug = slug.replace("--", "-")
    return slug.strip("-")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--existing-only", action="store_true")
    args = ap.parse_args()
    data = yaml.safe_load((ROOT / "problems.yaml").read_text(encoding="utf-8"))
    areas = data.get("areas") or []
    problems = data["problems"]
    project = load_project_status()
    recorded = load_recorded()
    solution_links = load_solution_links()

    def have_pdf(rec: dict) -> bool:
        if not rec.get("pdf"):
            return False
        if not args.existing_only:
            return True
        return (ROOT / rec["pdf"]).is_file()

    sheets = [p for p in problems if p["status"] in {"OPEN", "PARTIALLY SOLVED", "UNCLEAR"} and have_pdf(p)]
    missing = [
        p
        for p in problems
        if p["status"] in {"OPEN", "PARTIALLY SOLVED", "UNCLEAR"} and p.get("pdf") and not have_pdf(p)
    ]
    solved = [p for p in problems if p["status"] == "SOLVED"]
    excluded = [p for p in problems if p["status"] == "EXCLUDED"]

    def count(status: str) -> int:
        return sum(1 for p in problems if p["status"] == status)

    by_area: dict[str, list] = defaultdict(list)
    for p in sheets:
        by_area[p["area"]].append(p)
    solved_by: dict[str, list] = defaultdict(list)
    for p in solved:
        solved_by[p["area"]].append(p)

    ordered = [a for a in areas if a in by_area] + sorted(set(by_area) - set(areas))
    solved_ordered = [a for a in areas if a in solved_by] + sorted(set(solved_by) - set(areas))

    def sort_key(p: dict):
        return (p.get("year") or 0, p["id"])

    lines: list[str] = []
    lines.append("# Open problems from Jean Bourgain's papers")
    lines.append("")
    lines.append("A public collection of open problems found in Jean Bourgain's papers, assembled by Grok Bot.")
    lines.append("")
    lines.append(
        "The literature status is the verdict of 5 December 2026, revised for P079, P080, P081, P144 and P159 (7 December), P302 (Kerdelhue 2013, found by this project's audit), P272, P389 (9 December: Bourgain's conditional theorems with the unrefereed November 2026 formal proofs in Lean of the Riemann hypothesis, certified, and of GRH for Dirichlet L-functions, kernel-checked only), P171, P205, P106, P023, P054, P404, P175, P109, P117, P232, P418, P428, P072, P116, P050, P030, P315, P316, P061, P277, P281, P092 (21 December: unrefereed 2026 preprints and formal proofs, see the Solution column), P045, P060, P067, P110, P161, P162, P368, P370, P372, P423 (22 December, see the Solution column) and P028, P037, P041, P064, P068, P070, P122, P151, P152, P223, P262, P266, P301, P305, P317, P344, P345, P350, P403, P406, P408 (29-31 December, see the Solution column: unrefereed texts of 2026 checked by this project; exceptions: the answer to P122 rests on refereed papers of 1996-2021, and of the two preprints for P064 only one was checked) and P199 (30 December: open again, because the authors withdrew its only source, arXiv:2008.10171), on a catalog of 429 problems from 243 papers. "
        "A row in the tables below is one problem. Click any cell of an open, partially solved, or unclear problem to open its PDF."
    )
    lines.append("")
    lines.append(
        "Status disks at the end of each problem line: "
        f"{disk_img('solved')} solved by this project (passed hostile audit and blind reconstruction), or by a credited author whose proof was checked against the sheet with no fatal gap found · "
        f"{disk_img('partial')} partial progress by this project or by a credited author · "
        f"{disk_img('open')} still open · "
        f"{disk_img('known')} solved before, in the literature."
    )
    lines.append("")
    lines.append(
        "How to read the green and half disks: unless another author is named, the proofs under *Our progress* and in "
        "`papers/` were generated by an AI system (Grok Bot using Grok Build) and were checked only by other AI agents "
        "of the same system. They are not refereed, and unless a sheet says otherwise no mathematician has checked them. "
        "A disk records a claim that passed these checks. It does not say that the result is established. "
        "The same holds for the yellow disks: where the Solution column says that this project checked, audited or rebuilt a proof, AI agents of the same system did it, "
        "and no human of this project has checked it."
    )
    lines.append("")
    ours = {p["id"]: project[p["id"]] for p in problems if p["id"] in project}
    stray = [p["id"] for p in problems if p["id"] in ours and p["status"] not in {"OPEN", "PARTIALLY SOLVED", "UNCLEAR"}]
    if stray or len(ours) != len(project):
        raise SystemExit(f"project_status.yaml lists problems that are not open sheets: {stray or sorted(set(project) - set(ours))}")

    def count_lit_only(status: str) -> int:
        return sum(1 for p in problems if p["status"] == status and p["id"] not in ours)

    count_rows = [
        ("OPEN", count_lit_only("OPEN"), "PDF"),
        ("PARTIALLY SOLVED IN THE LITERATURE", count_lit_only("PARTIALLY SOLVED"), "PDF"),
        ("UNCLEAR", count_lit_only("UNCLEAR"), "PDF"),
        ("PARTIALLY SOLVED IN THIS REPO", sum(1 for k in ours.values() if k == "partial"), "PDF"),
        ("SOLVED IN THIS REPO", sum(1 for k in ours.values() if k == "solved"), "PDF"),
        ("SOLVED IN THE LITERATURE", count("SOLVED"), "citation only"),
        ("EXCLUDED", count("EXCLUDED"), "not worked"),
    ]
    total = sum(n for _, n, _ in count_rows)
    if total != len(problems):
        raise SystemExit(f"count rows sum to {total}, not {len(problems)}")
    lines.append("## Counts")
    lines.append("")
    lines.append("| Status | Problems | Sheet |")
    lines.append("| --- | ---: | --- |")
    for label, n, sheet in count_rows:
        lines.append(f"| {label} | {n} | {sheet} |")
    lines.append(f"| Total | {total} | |")
    lines.append("")
    lines.append(
        "Each problem is counted in exactly one row. SOLVED IN THIS REPO counts the green disks (a full solution or "
        "disproof that passed a hostile audit and a blind reconstruction, or a credited author's full solution checked "
        "against the sheet with no fatal gap found) and PARTIALLY SOLVED IN THIS REPO the half "
        "disks (audited partial progress, or a credited author's partial result checked against the sheet). These problems are not counted again in OPEN, PARTIALLY SOLVED IN THE "
        "LITERATURE or UNCLEAR, which are the literature verdicts of the remaining problems with a sheet (red disks). "
        "SOLVED IN THE LITERATURE counts the yellow disks."
    )
    lines.append("")
    counted = {p["id"] for p in sheets}
    former = sorted(d.name[:4].upper() for d in (ROOT / "problems").iterdir() if (d / "problem.pdf").exists() and d.name[:4].upper() not in counted)
    lines.append(f"Problem PDFs in this commit: **{len(sheets)}**" + (f", and the former sheets of {', '.join(former)}, which are solved in the literature" if former else "") + ".")
    if missing:
        lines.append("")
        lines.append(
            f"{len(missing)} further open, partially solved, or unclear problems are in `problems.yaml` and do not yet have a compiled PDF in this commit."
        )
    lines.append("")
    attacked = [p for p in sheets if (p.get("our_progress") or "No progress yet.") != "No progress yet."]
    lines.append(
        f"Sheets with no work in this collection: **{len(sheets) - len(attacked)}** (our progress: No progress yet.)."
    )
    lines.append("")
    lines.append(
        "Sheets where this collection has a recorded argument, newest first "
        "(date: when the result shown was recorded in the project's audit records, Pacific time):"
    )
    lines.append("")
    lines.append(f"| Date (PT) | ID | Title and keywords | Our progress | {DISK_HEADER} |")
    lines.append("| --- | --- | --- | --- | :---: |")
    entries = [(p, recorded_entry(p["id"], recorded)) for p in attacked]
    entries.sort(key=lambda e: e[0]["id"])
    entries.sort(key=lambda e: e[1]["date"], reverse=True)
    for p, r in entries:
        progress = esc(p.get("our_progress") or "") + progress_extras(p)
        lines.append(
            f"| {esc(r['date'])} | [{p['id']}]({p['pdf']}) | {esc(r['title'])}<br>*{esc(', '.join(r['keywords']))}* | "
            f"{progress} | {disk(p, project)} |"
        )
    lines.append("")
    lines.append("## Areas")
    lines.append("")
    for area in ordered:
        lines.append(f"- [{area}](#{anchor(area)}) ({len(by_area[area])})")
    lines.append("")
    worked = sorted(p["id"] for p in attacked)
    lines.append(
        "Status in the tables is the literature verdict. "
        "Our progress is work recorded in this collection. "
        "A blank attack is the sentence “No progress yet.” "
        f"The {len(worked)} problems with recorded work are {', '.join(worked[:-1])} and {worked[-1]}. "
        "Their progress lines use the audit files and do not go beyond them."
    )
    lines.append("")

    header = f"| ID | Title and source | Year | Status | Our progress | {DISK_HEADER} |"
    sep = "| --- | --- | ---: | --- | --- | :---: |"
    for area in ordered:
        lines.append(f"## {area}")
        lines.append("")
        lines.append(header)
        lines.append(sep)
        for p in sorted(by_area[area], key=sort_key):
            url = p["pdf"]
            year = str(p["year"]) if p.get("year") else ""
            progress = link(p.get("our_progress") or "No progress yet.", url) + progress_extras(p)
            lines.append(
                f"| {link(p['id'], url)} | {link(p['title'], url)}<br>*{link(p['paper'], url)}* | {link(year, url)} | "
                f"{link(p['status_label'], url)} | {progress} | {disk(p, project)} |"
            )
        lines.append("")

    lines.append("## Solved problems")
    lines.append("")
    lines.append(
        "These are the problems whose literature verdict is SOLVED. "
        "The last column cites the solution recorded in the status table. No problem sheet is maintained for them; a former sheet that is linked there or still lies in `problems/` is older than the solution."
    )
    lines.append("")
    sheader = f"| ID | Title and source | Year | Solution | {DISK_HEADER} |"
    ssep = "| --- | --- | ---: | --- | :---: |"
    for area in solved_ordered:
        lines.append(f"### {area}")
        lines.append("")
        lines.append(sheader)
        lines.append(ssep)
        for p in sorted(solved_by[area], key=sort_key):
            year = str(p["year"]) if p.get("year") else ""
            lines.append(
                f"| {esc(p['id'])} | {esc(p['title'])}<br>*{esc(p['paper'])}* | {esc(year)} | "
                f"{linked_solution(p, solution_links)} | {disk(p, project)} |"
            )
        lines.append("")

    lines.append("## Excluded")
    lines.append("")
    if excluded:
        lines.append(
            "The following problems are excluded by the owner and are not given sheets: "
            + ", ".join(f"{p['id']} ({p['title']})" for p in excluded)
            + ". They are Bourgain's 1993 $L^1$ question and its parent rank-one question."
        )
    lines.append("")
    lines.append("## Lean formalization")
    lines.append("")
    lines.append("See [Left to Solve](LEFT_TO_SOLVE.md) for proposed problems and links to existing Lean statements.")
    lines.append("")
    lines.append("## How to contribute")
    lines.append("")
    lines.append(
        "Solved one of these problems, or know that it is already solved in the literature? You are welcome to fork this repository and open a pull request (or an issue) with a complete proof or a precise citation. A problem's disk turns green only after a hostile audit and an independent blind reconstruction, or, for a credited author's proof, after a check against the sheet finds no fatal gap; a solution found in the literature gets a yellow disk. Pull requests are reviewed before merging."
    )
    lines.append("")
    lines.append("## Adding a problem")
    lines.append("")
    lines.append(
        "Copy `problems/template.tex` to `problems/<id>-<slug>/problem.tex`. "
        "Keep the author line exactly as it is in `problems/template.tex`, with no affiliation, address or email. Fill in the verbatim statement with its citation, a restatement that includes the definitions, the previous results with citations and exponents, and a progress section. "
        "If nothing has been proved, the progress section is the sentence “No progress yet.” "
        "Do not describe an argument as proved unless an audit record says so. The words to use for new work are: “verified (passed hostile audit and blind reconstruction)”, “claimed, audit pending”, “conditional on X”, or “gap found”; for a credited author's proof checked against the sheet, “claimed by <author>, checked against this sheet, no fatal gap found”."
    )
    lines.append("")
    lines.append(
        "Add one entry to `problems.yaml` with `id`, `title`, `area`, `year`, `paper`, `status` (`OPEN`, `PARTIALLY SOLVED`, or `UNCLEAR`), `status_label`, `our_progress`, `slug`, and `pdf` (the path `problems/<id>-<slug>/problem.pdf`). "
        "Use an area already listed in the `areas` sequence so the new sheet joins that section."
    )
    lines.append("")
    lines.append(
        "A standalone paper for a problem goes in `papers/<id>-<slug>.pdf` (lower-case id, normally the same slug as the sheet; files `papers/<id>-*.pdf` with another slug are also accepted); "
        "the problem's rows then link it as “paper (PDF)”, or as “paper 1 (PDF)”, “paper 2 (PDF)” if there are several."
    )
    lines.append("")
    lines.append("Then run:")
    lines.append("")
    lines.append("```bash")
    lines.append("scripts/build.sh")
    lines.append("```")
    lines.append("")
    lines.append(
        "`scripts/build.sh` compiles every `problems/*/problem.tex` to `problem.pdf` and rewrites the tables in this file from `problems.yaml`. "
        "It needs Python 3, PyYAML (`pip install pyyaml`), and `pdflatex`. "
        "The script does not regenerate the TeX from the catalog; edit `problem.tex` directly. "
        "`scripts/generate_collection.py` rebuilds the TeX and `problems.yaml` from `source/` and overwrites those files."
    )
    lines.append("")
    lines.append("Prepared with Grok Bot and Cursor agents.")
    lines.append("")
    (ROOT / "README.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"README: {len(sheets)} sheets, {len(solved)} solved, {len(missing)} missing pdf")


if __name__ == "__main__":
    main()
