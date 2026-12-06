#!/usr/bin/env python3
"""Rewrite README.md from problems.yaml.

Pass --existing-only to list a sheet only when its PDF is already on disk.
The default lists every non-solved, non-excluded problem.
"""

from __future__ import annotations

import argparse
from collections import defaultdict
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]


def esc(text: str) -> str:
    text = text.replace("\n", " ").replace("|", "/").replace("[", "(").replace("]", ")")
    return text.strip()


def link_row(cells: list[str], url: str) -> str:
    linked = [f"[{esc(c)}]({url})" for c in cells]
    return "| " + " | ".join(linked) + " |"


def plain_row(cells: list[str]) -> str:
    return "| " + " | ".join(esc(c) for c in cells) + " |"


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


def disk_kind(rec: dict, project: dict[str, str]) -> str:
    if rec["id"] in project:
        return project[rec["id"]]
    return "known" if rec["status"] == "SOLVED" else "open"


def disk(rec: dict, project: dict[str, str]) -> str:
    kind = disk_kind(rec, project)
    return f'<img src="assets/status/{kind}.svg" width="42" alt="{DISK_ALT[kind]}">'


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
    lines.append(
        "A private collection of problems stated in Jean Bourgain's papers, "
        "assembled for Paata Ivanisvili (Department of Mathematics, University of California, Irvine)."
    )
    lines.append("")
    lines.append(
        "The literature status is the verdict of 5 December 2026 on a catalog of 429 problems from 243 papers. "
        "A row in the tables below is one problem. Click any cell of an open, partially solved, or unclear problem to open its PDF."
    )
    lines.append("")
    lines.append(
        'Status disks at the end of each problem line: '
        '<img src="assets/status/solved.svg" width="42" alt="solved"> solved by this project (passed hostile audit and blind reconstruction) · '
        '<img src="assets/status/partial.svg" width="42" alt="partial"> partial progress by this project · '
        '<img src="assets/status/open.svg" width="42" alt="open"> still open · '
        '<img src="assets/status/known.svg" width="42" alt="known"> solved before, in the literature.'
    )
    lines.append("")
    lines.append("## Counts")
    lines.append("")
    lines.append("| Status | Problems | Sheet |")
    lines.append("| --- | ---: | --- |")
    lines.append(f"| OPEN | {count('OPEN')} | PDF |")
    lines.append(f"| PARTIALLY SOLVED | {count('PARTIALLY SOLVED')} | PDF |")
    lines.append(f"| UNCLEAR | {count('UNCLEAR')} | PDF |")
    lines.append(f"| SOLVED | {count('SOLVED')} | citation only |")
    lines.append(f"| EXCLUDED | {count('EXCLUDED')} | not worked |")
    lines.append("")
    lines.append(f"Problem PDFs in this commit: **{len(sheets)}**.")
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
    lines.append("| Date (PT) | ID | Title | Keywords | Our progress |  |")
    lines.append("| --- | --- | --- | --- | --- | :---: |")
    entries = [(p, recorded_entry(p["id"], recorded)) for p in attacked]
    entries.sort(key=lambda e: e[0]["id"])
    entries.sort(key=lambda e: e[1]["date"], reverse=True)
    for p, r in entries:
        lines.append(
            f"| {esc(r['date'])} | [{p['id']}]({p['pdf']}) | {esc(r['title'])} | {esc(', '.join(r['keywords']))} | "
            f"{esc(p.get('our_progress') or '')} | {disk(p, project)} |"
        )
    lines.append("")
    lines.append("## Areas")
    lines.append("")
    for area in ordered:
        lines.append(f"- [{area}](#{anchor(area)}) ({len(by_area[area])})")
    lines.append("")
    lines.append(
        "Status in the tables is the literature verdict. "
        "Our progress is work recorded in this collection. "
        "A blank attack is the sentence ``No progress yet.'' "
        "The eight problems that were attacked are P092, P127, P212, P213, P252, P299, P328, P369 and P417. "
        "Their progress lines use the audit files and do not go beyond them."
    )
    lines.append("")

    header = "| ID | Title | Source | Year | Status | Our progress |  |"
    sep = "| --- | --- | --- | ---: | --- | --- | :---: |"
    for area in ordered:
        lines.append(f"## {area}")
        lines.append("")
        lines.append(header)
        lines.append(sep)
        for p in sorted(by_area[area], key=sort_key):
            year = str(p["year"]) if p.get("year") else ""
            lines.append(
                link_row(
                    [
                        p["id"],
                        p["title"],
                        p["paper"],
                        year,
                        p["status_label"],
                        p.get("our_progress") or "No progress yet.",
                    ],
                    p["pdf"],
                )[:-1]
                + f"| {disk(p, project)} |"
            )
        lines.append("")

    lines.append("## Solved problems")
    lines.append("")
    lines.append(
        "These are the problems whose literature verdict is SOLVED. "
        "The last column cites the solution recorded in the status table. No problem sheet is kept for them."
    )
    lines.append("")
    sheader = "| ID | Title | Source | Year | Solution |  |"
    ssep = "| --- | --- | --- | ---: | --- | :---: |"
    for area in solved_ordered:
        lines.append(f"### {area}")
        lines.append("")
        lines.append(sheader)
        lines.append(ssep)
        for p in sorted(solved_by[area], key=sort_key):
            year = str(p["year"]) if p.get("year") else ""
            lines.append(
                plain_row(
                    [p["id"], p["title"], p["paper"], year, p.get("solution") or ""]
                )[:-1]
                + f"| {disk(p, project)} |"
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
    lines.append("## Adding a problem")
    lines.append("")
    lines.append(
        "Copy `problems/template.tex` to `problems/<id>-<slug>/problem.tex`. "
        "Keep the author line as Paata Ivanisvili. Fill in the verbatim statement with its citation, a restatement that includes the definitions, the previous results with citations and exponents, and a progress section. "
        "If nothing has been proved, the progress section is the sentence ``No progress yet.'' "
        "Do not describe an argument as proved unless an audit record says so. The words to use for new work are: ``verified (passed hostile audit and blind reconstruction)'', ``claimed, audit pending'', ``conditional on X'', or ``gap found''."
    )
    lines.append("")
    lines.append(
        "Add one entry to `problems.yaml` with `id`, `title`, `area`, `year`, `paper`, `status` (`OPEN`, `PARTIALLY SOLVED`, or `UNCLEAR`), `status_label`, `our_progress`, `slug`, and `pdf` (the path `problems/<id>-<slug>/problem.pdf`). "
        "Use an area already listed in the `areas` sequence so the new sheet joins that section."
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
