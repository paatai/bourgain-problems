# Bourgain open-problems hunt, 20-21 December 2026

A 24-hour continuation of the hunt, from Sunday 20 December 2026, about 19:05 PT, to Monday 21 December 2026, about
19:05 PT. It continues from the state of this repository on `main` at commit cf468b7 (the catalog is not restarted).

Goals: work on the problems that are still open or only partial, and search the literature for problems that are
already resolved.

## Rules (set by Paata Ivanisvili)
- Status disks: green only for a solution produced by the hunt after both a hostile audit and an independent blind
  reconstruction; yellow when the problem was already solved in the literature, with the citation; half red half green
  for partial progress; red while still open.
- Every author line reads exactly "Curated by Paata Ivanisvili", with no affiliation, address or email.
- Any new PDF says that the proof was generated using Grok Bot using Grok Build. Earlier item-specific attribution
  exceptions stay unchanged.
- No chasing of explicit constants and no constant-only improvements.
- No company email anywhere. Commits: Paata Ivanishvili <ivanishvili.paata@gmail.com>, no Co-authored-by trailers.
- README intro stays "A public collection of open problems found in Bourgain's papers, assembled by Grok Bot".
- Pull requests #3 and #4 (artnoage) are left as they are.
- Work goes on a new branch with a pull request; nothing is merged into main.

## Files
- `STATE.md`: resume state (what is running, what to do next). Read first when resuming.
- `LOG.md`: timestamped log (PT) of every literature check, attempt, audit and blind reconstruction.
- `LITERATURE.md`: literature checks, one entry per problem checked, with verdicts and citations.
- `ATTEMPTS.md`: solution attempts, one entry per target, with the audit and blind-reconstruction record.
- `lit/`: raw reports of the literature-sweep batches.
- `targets/<slug>/`: notes, proof attempts (`CONSTRUCTOR.md`), hostile audits (`AUDIT.md`) and blind reconstructions
  (`BLIND.md`) for each attacked problem.

## Extension, 21-22 December 2026
The hunt went on for another 24 hours, from Monday 21 December 2026, 20:05 PT, to Tuesday 22 December 2026, 20:05 PT. The rules
are in `EXTENSION.md`. The results are in the part "Extension" of `ATTEMPTS.md`: for every changed problem the number of
audits and reconstructions, the parts that were only audited, the work that was stopped, and the sources that could not be
read. The working files in `targets/` were kept as they were written; a status line at the top of such a file ("not audited
yet") gives the state at that time.

## Gate
A claimed solution is recorded as solved (green) only when a hostile audit and an independent blind reconstruction
(made from the statement alone, before reading the proof) both rate it VALID. A literature resolution (yellow) needs
the citation to be checked against the problem sheet by a second, independent reader.
