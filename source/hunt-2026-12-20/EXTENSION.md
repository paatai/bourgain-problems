# Extension of the hunt: 21 December 20:05 PT to 22 December 20:05 PT (04:05 UTC Dec 22 to 04:05 UTC Dec 23)

Paata Ivanisvili extended the hunt by 24 hours on Monday 21 December 2026, 8:04 PM PT. The protocols of the first
window stay in force (ATTACK_, AUDIT_, BLIND_, LIT_, LIT_CHECK_, MAPPING_PROTOCOL.md), with the additions below.

## Timetable (UTC)
- Constructors stop at 20:00 UTC on 22 December (noon PT).
- Audits, blind reconstructions and second readers: as soon as possible, at the latest 01:30 UTC on 23 December.
- Assembly from 02:30 UTC; final report about 04:05 UTC on 23 December.

## Rules for every worker (in addition to your protocol)
- Work only in the file(s) named in your kickoff message. Do not run git, do not push, do not open pull requests, and
  do not post or comment anywhere. Everything stays private until the final report.
- Never put an email address or an affiliation of Paata Ivanisvili in any file.
- Do not chase explicit constants.
- P231: the disk stays as it is, by decision of Paata Ivanisvili. Do not revisit it.
- Do not work on P358 or P232: they overlap open pull requests of another contributor.
- Never cite a source you have not fetched and read at the place you cite. Mark AI-generated or unrefereed sources.
- If you are blocked by a content safeguard, stop, say so in your final message, and list what you covered.
- Closed for this extension, by decision of Paata Ivanisvili (do not work on them): the audit of P246, second readings
  of P286, P287 and P363, sweeps of new sources since 19 December, and forward-citation sweeps for number theory,
  additive combinatorics, combinatorics and geometric measure theory.
  Also closed (22 December, 06:09 UTC): listing L. Eriksson's AIRR records, and comparing his P372 paper with ours.
  Also closed (22 December, 06:28 UTC): auditing L. Eriksson's preprint on the full converse in P028. Do not check it as
  part of another task either; if something depends on it, write "unchecked".
  Also closed (22 December, 07:18 UTC): sources and precise formulations for the problems labelled UNCLEAR (worker X4). Do
  not use `lit/X4.md` as a work list and do not check, extend or continue its entries.

## Facts established in the first window (use them, do not re-derive)
- What the independently checked formal L-function statements cover (Sutherland's pages, checked in lit/M1.md): the
  Riemann hypothesis; GRH for every primitive Dirichlet L-function; no Landau-Siegel zeros for real Dirichlet
  characters; ERH for the Dedekind zeta function of every number field; Hecke L-functions of FINITE-order characters;
  Artin L-functions (holomorphy and the zeros in the critical strip). NOT covered: GL(2) L-functions (holomorphic
  forms, Maass forms, half-integral weight, Rankin-Selberg), Hecke characters of infinite order, symmetric powers
  (claims exist without a formal proof).
- Also checked: abc and Szpiro (over Q and number fields), Vojta (truncated height inequality), Bombieri-Lang (weak and
  uniform), Erdos-Szemeredi, Skolem, squarefree numbers in short intervals.
- A. Radomskii, arXiv:2612.26799 (unrefereed; lattice points on short arcs of circles, Cor. 1.2), is the basis of the
  yellow disks P232, P315 and P316.
- Local data: Palomar registry (3,612 entries) /home/ubuntu/work/lit/L05/palomar_all.jsonl; Hexagon (7,130 entries)
  /home/ubuntu/work/lit/L05/hexagon/all.jsonl; arXiv math metadata 1 Nov to 21 Dec 2026 /home/ubuntu/work/lit/L05/oai/;
  openai/math local copies in /home/ubuntu/work/formal/ (commit 25d68c0, 20 Dec 2026).

## New work in the extension
- Audits of the unaudited claims of the first window: P372 (rs-tensor), P371 (strong-elton), P246 (sphere-parallels),
  P010 (ti-l1-complemented), P028 Theorem K (sign-converse); blind reconstructions of those that pass.
- Second readers for the literature items left open in the first window.
- A sweep of new sources since 19 December, and a forward-citation sweep.
- New constructor attacks: P026 (minimum-norm lifting), P027 (operators on the disc algebra), P370, P371 (general case).
