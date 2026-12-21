# STATE (resume file; keep current)

Last updated: 2026-12-20 19:20 PT.

Window: Sun 20 Dec 2026 19:05 PT -> Mon 21 Dec 2026 19:05 PT (03:05 UTC Dec 21 -> 03:05 UTC Dec 22).
Branch: `cursor/bourgain-hunt-dec20-6e80` (from `main` at cf468b7). Pull request: see below.
Commit helper: `/home/ubuntu/work/commit.sh "subject" ["body"]` (author and committer Paata Ivanishvili
<ivanishvili.paata@gmail.com>, no trailers, secret scan kept). Reference copy of the Dec 5-11 private record:
`/home/ubuntu/work/bourgain72` (restored from `/cursor/stores/bot/bourgain72`, read-only).
Heartbeat: timer subscription every 45 minutes (sub_299200da-80cf-44ee-9720-7e8d4b7cd797); unsubscribe after the deadline.

## Plan and schedule (PT)
- 19:05-24:00 literature sweep of all 255 problems that are not green (15 batches, protocol `LIT_PROTOCOL.md`).
- 19:20 onward: attacks on six selected problems (`ATTEMPTS.md`, protocol `ATTACK_PROTOCOL.md`); each claimed
  solution goes to a hostile audit (`AUDIT_PROTOCOL.md`) and a blind reconstruction (`BLIND_PROTOCOL.md`).
- Literature resolutions: a second reader (`LIT_CHECK_PROTOCOL.md`) checks each RESOLVED finding against the sheet
  before the status changes; output `lit-checks/<id>.md`.
- Constructors stop by 12:00 PT Mon. No new attacks after about 13:00 PT Mon; audits, blind reconstructions and the
  write-up only.
- 17:30 PT Mon: final assembly (sheets, README via scripts/render_readme.py, PDFs), pull request updated.

## Running workers
Literature sweep (same VM, output `lit/<batch>.md`; batches listed in `LITERATURE.md`):
- L01 bc-9c0b74fd-b50b-59ce-9629-b7e2e3405023
- L02 bc-25f59b29-5f1c-50f5-9883-b9638a88b97d
- L03 bc-4e7811f7-4152-5453-9c4b-482668d2d82c
- L04 bc-65d7a879-7fc5-5122-b1a6-e70df1a0c30d
- L05 bc-63eb9e54-77d0-57b1-bb33-e093c4e0afb5
- L06 bc-c927d576-fbd8-5d23-914e-6762925d399c
- L07 bc-e4652b66-dd5f-58e9-ba6a-e3aeb8ba1e4e
- L08 bc-097c283e-b7ae-598f-b6d3-3f735c3bb3b6
- L09 bc-5b611bf8-7059-5d6c-a484-88e72af6ebb0
- L10 bc-ee91480c-7f64-5fdb-91b7-ee99a411cf62
- L11 bc-6c92b324-de3d-5cd8-80c2-d921beff3e8d
- L12 bc-b1dfe507-5144-54df-b32a-1441a5844dbf
- L13 bc-063f2c78-6c0f-5844-aa9d-ab70b790278f
- L14 bc-3ee021c8-c0d3-5083-8922-752cd0080fcd
- L15 bc-222705d5-8f77-5d30-a1ba-19da736d8e60

Attacks (same VM, output `targets/<slug>/`):
- P371 strong-elton: bc-0484b80f-e22c-53af-a9f0-b3b46166f8ef
- P372 rs-tensor: bc-69071bb6-db3c-5041-ab00-81d5407abd74
- P010 ti-l1-complemented: bc-d9d39072-9668-5d43-94e2-9352a32ea03e
- P273 hsp-deterministic: bc-04a34bce-cd1e-5849-8331-86e3fa69e919
- P246 sphere-parallels: bc-3d59c45c-17b8-50db-8367-1624803c2c6d
- P358 coalitions-delta: bc-48ede5d7-5ba0-51b2-b9e9-22c40709af8e

Second readers (output `lit-checks/<id>.md`):
- P171: bc-104510c7-5949-5e75-be34-b43112c5d30a

## Status changes so far
- P171: literature resolution found (Lewko, arXiv:2609.27023 v3, Theorem 1 (4)); second reader running.

## Next
- At each heartbeat: read new `lit/*.md` findings, launch a second reader for every RESOLVED or
  RESOLVED-PREPRINT item, launch audits and blind reconstructions for every CONSTRUCTOR.md claim,
  apply confirmed changes to the catalog, commit and push.
