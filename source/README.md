# BOURGAIN72

A 72-hour hunt (Sat Dec 5 2026, 10:35 PT to Tue Dec 8 2026, 10:35 PT) for still-open problems stated in Jean
Bourgain's papers, followed by attacks on the most promising ones. Owner: Paata Ivanisvili.

## Layout
- `PROTOCOL.md`: rules and formats shared by every worker (read first).
- `CATALOG.md`: Bourgain's papers and the open problems stated in them (exact quotes, locations).
- `OPEN_STATUS.md`: verification that each candidate is still open (searches done, latest evidence).
- `PROGRESS.md`: timestamped log (PT).
- `STATE.md`: resume state (what is running, what to do next).
- `catalog/`: raw per-source catalogs produced by literature workers, merged into `CATALOG.md`.
- `targets/<slug>/`: `NOTE.md` (locked note), `AUDIT.md` (hostile audit + blind reconstruction), work files.
- `REPORT.md`, `paper/` (`paper.pdf`): final deliverables.
- `scripts/`: helper scripts (`sync.sh` mirrors the repo to the persistent store).

The project repository was created locally (no remote-creation tool was available to this run); every commit is
mirrored to `/cursor/stores/bot/bourgain72/` as a git bundle (`repo.bundle`), a tarball of HEAD
(`tree.tar.gz`), and copies of `STATE.md` / `PROGRESS.md`. Restore with
`git clone /cursor/stores/bot/bourgain72/repo.bundle bourgain72`.
