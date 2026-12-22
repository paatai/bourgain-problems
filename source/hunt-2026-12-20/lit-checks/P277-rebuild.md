# P277 / P281: fresh-VM rebuild and hostile audit of the composed Chowla + GRH Lean proof

Hostile independent verifier, 21 December 2026 (UTC), on a fresh VM (8 cores, 47 GB RAM).
I took nothing from earlier readers' logs, from GitHub Actions or from published verification reports. Every number
and every quoted output below was produced on this VM from a fresh clone. The audit changed nothing else in the
repository; this report is the only file it adds. Read it with `lit-checks/P277.md` (second reader) and
`lit-checks/P281.md`.

## 0. Verdict

**P277 (Sarnak's Möbius disjointness, BSZ form): CONFIRMED. The catalog label "SOLVED (claimed)" is warranted.**

**P281 (Möbius orthogonality for general rank-one maps): CONFIRMED, as a corollary of P277.** Apply it only together
with P277.

What I verified (details in §§1–4):
1. The composed build (Lean Pool @9504d6a, Lean 4.36.0, Mathlib fc4f59e5) compiles from source on this VM with zero
   errors and zero warnings (`warningAsError = true`). All 2,687 Lean Pool modules were compiled here.
2. `OrdinaryChowla.affineRealCutoff` and `OrdinaryChowla.indexedShifts` depend on exactly `[propext,
   Classical.choice, Quot.sound]`. Two independent methods give this: Lean's `#print axioms`, and my own walk over
   every proof term of the 246,412 constants in the proof closure. Negative controls show that both methods catch
   `sorry` and planted axioms. Lean's kernel then re-checked, module by module on this VM, every declaration of
   every module in the import closure outside Lean core, with each module's imports loaded as at compilation: all
   2,687 Lean Pool modules (97,000 declarations) and all 5,544 library modules (434,372 declarations, 424,043 of
   them Mathlib's). No module failed. Each module's
   exported interface matched its replayed proofs. Controls show that this replay rejects a false theorem whose
   compile-time kernel check was skipped, a planted axiom and a tampered interface. The two independent kernels
   (nanoda, con-ron) did not finish the 6.4 GB export of the proof closure on this VM; they hit stack, fuel and
   memory limits, and neither rejected anything (§2.3).
3. GRH enters as a proved theorem, `GRH.New.grh`, with the same three axioms. It lies in the proof closure of both
   terminal theorems. Its statement is not vacuous: it says that every Dirichlet L-function (Mathlib's
   `DirichletCharacter.LFunction`, of every character and every modulus) has no zero with Re s > 1/2, the pole
   excepted. I also proved in Lean that it implies the openai/math (= Vojdanovski `Chowla.DirichletGRH`)
   `trivialZeros` statement word for word.
4. The terminal statements use only Mathlib and core constants. Each is definitionally equal to a restatement I
   elaborated from Mathlib alone. From them I derived in Lean, unconditionally, EKLR's condition (Ch) for μ and for λ,
   each with exactly the three standard axioms. EKLR Theorem 4.10 and a textbook reduction from continuous maps to
   homeomorphisms (re-checked by hand, §4.4) give BSZ's statement for every zero-entropy continuous map. That is the
   question on the P277 sheet.

This is a **machine-checked formal claim of AI-produced, unrefereed mathematics**. The verdict certifies the Lean
proof: it is complete, it uses only the three standard axioms, and its statements say what the catalog needs. It does
**not** certify that any human has understood the proof of Chowla's conjecture or of GRH. The sources say no human
has, and none has refereed it. The dynamical step (EKLR Theorem 4.10 and the continuous-map reduction) and the
rank-one entropy count are informal human mathematics. EKLR is refereed; the other two are short textbook arguments.
Neither is formalized.

## 1. Build (task 1)

| item | value |
| --- | --- |
| repository | `LeanPool/lean-pool`, fresh `git clone` |
| commit | `9504d6adfaeb62ecc14af523c53a188f58b55bd3` (Vlado-V, 18 Dec 2026 04:03 UTC, "Prove ordinary Chowla correlations of all orders (#1412)") |
| toolchain | `lean-toolchain` = `leanprover/lean4:v4.36.0`, installed by elan from releases.lean-lang.org; Lean githash `611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9` |
| Mathlib | `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` (tag v4.36.0, "chore: bump toolchain to v4.36.0 (#46085)") per `lake-manifest.json` |
| other dependencies | batteries `b4b25a38`, aesop `66ff77cf`, Qq `ff055a2f`, plausible `054b228c`, importGraph `8370c640`, proofwidgets `2f0f3520`, LeanSearchClient `4fb58e74`, Cli `50810f72`, TauCeti `aa3cfad1` (TauCeti is not in the import closure) |
| Mathlib oleans | 9,117 files from `cache.mathlib.org` (`lake exe cache get`). Lean Pool's own Lake artifact cache was **not** used. |
| command | `lake build LeanPool.OrdinaryChowla` (lakefile: `requiresModuleSystem = true`, `warningAsError = true`) |
| result | `Build completed successfully (17187 jobs).`, exit status 0 |
| time | wall 56 min 53 s, CPU 414 min (8 cores), 21 Dec 04:46–05:43 UTC |
| compiled here | 2,687 Lean Pool modules (1,887 `LeanPool.OrdinaryChowla.*`, 800 `LeanPool.GeneralizedRiemannHypothesis.*`) plus 3 linter-plugin modules. No "Replayed" or "Fetched" lines, and no warning or error lines. |

The job count (17,187) and the OrdinaryChowla module count (1,887) equal the figures that `P277.md` (line 37)
quotes from AdemB10's report. I did not rebuild build (B) (Pouly @0ab1014, `separate`); it was not needed, because
(A) built and passed every check.

## 2. Axioms (task 2)

### 2.1 `#print axioms`, verbatim

Run from a non-module file that imports `LeanPool.OrdinaryChowla`, `LeanPool.OrdinaryChowla.Correlations` and
`LeanPool.GeneralizedRiemannHypothesis.Main`, so that all private (proof) parts are loaded:

```
'OrdinaryChowla.affineRealCutoff' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.indexedShifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.affine' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.shifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.signedShifts' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.patterns' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.patternsInProgression' depends on axioms: [propext, Classical.choice, Quot.sound]
'OrdinaryChowla.localUniformityReal' depends on axioms: [propext, Classical.choice, Quot.sound]
'Chowla.shift_chowla' depends on axioms: [propext, Classical.choice, Quot.sound]
'Chowla.Ladder.theta_of_grh' depends on axioms: [propext, Classical.choice, Quot.sound]
'Chowla.Terminal.terminal_estimate' depends on axioms: [propext, Classical.choice, Quot.sound]
'GRH.New.grh' depends on axioms: [propext, Classical.choice, Quot.sound]
'GRH.LFunction_ne_zero_of_half_lt_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'GRH.riemannHypothesis' depends on axioms: [propext, Classical.choice, Quot.sound]
'GRH.LFunction_eq_zero_re' depends on axioms: [propext, Classical.choice, Quot.sound]
'GRH.LFunction_eq_zero_re_of_isPrimitive' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Negative controls in the same run. The first is a local `sorry`, the second a local planted `axiom`, and the third a
`sorry` in a separately compiled imported module:

```
'auditNegativeControlSorry' depends on axioms: [sorryAx]
'auditNegativeControlAxiom' depends on axioms: [auditPlantedAxiom]
'auditImportedUsesSorry' depends on axioms: [sorryAx]
```

No `sorryAx`, no project axiom, no `Lean.ofReduceBool` / `Lean.trustCompiler`, and no `native_decide` auxiliary axiom
(which Lean 4.36 would show as `…native_decide.ax_…`).

### 2.2 Why `#print axioms` alone is not enough in Lean 4.36, and the independent check

In Lean 4.36, `#print axioms c` does not re-walk proofs across module boundaries. Each module stores a table of axiom
lists for its own declarations, computed when its `.olean` is written (`exportedAxiomsExt` in
`Lean/Util/CollectAxioms.lean`: "Downstream modules look up pre-computed entries for imported declarations, so axiom
collection never crosses module boundaries"). The answer above is therefore partly metadata recorded by the build:
by my own compilation for Lean Pool modules, and by Mathlib's CI for the 9,117 cached Mathlib files.

So I wrote my own command, which walks the actual terms. Starting from the constant, it collects every constant
reached through types, definition bodies, theorem proofs, opaque values, constructors and recursor rules. It lists
the axioms reached, and every referenced name missing from the environment. It uses no precomputed table. Results:

| root | constants in proof closure | axioms reached (term walk) | missing names | `GRH.New.grh` in closure |
| --- | --- | --- | --- | --- |
| `OrdinaryChowla.affineRealCutoff` | 246,412 (Mathlib 164,100; OrdinaryChowla 30,717; GRH 41,911; Init 9,442; Batteries 233; Std 6; Aesop 3) | `Quot.sound, Classical.choice, propext` | none | yes |
| `OrdinaryChowla.indexedShifts` | 246,334 | `Quot.sound, Classical.choice, propext` | none | yes |
| `GRH.LFunction_ne_zero_of_half_lt_re` | 212,143 (GRH 41,910) | `Quot.sound, Classical.choice, propext` | none | yes |
| control `auditNegativeControlSorry` | 325 | `sorryAx` | none | – |
| control `auditNegativeControlAxiom` | 10 | `auditPlantedAxiom` | none | – |
| control `auditImportedUsesSorry` (imported) | 327 | `sorryAx` | none | – |

"Missing names: none" means the loaded environment is closed under references, so the walk saw every proof body. The
proof closure contains exactly two `opaque` constants, both from Lean core: `String.Internal.append` and
`Lean.opaqueId`. Opaque constants have kernel-checked values and cannot be unfolded, so they add no logical strength.
There are no `unsafe` or `partial` constants.

### 2.3 Kernel re-checks

Lean's kernel checked every declaration when it was compiled; Lean core skips that check only under the option
`debug.skipKernelTC`, which nothing in this build sets (§3.4). Constants that Lean "realizes" on demand are
elaborated with the check off but are re-checked when they are added to the module ("we'll re-typecheck anyway",
`Lean/Environment.lean`). Compilation alone does not rule out an `.olean` altered afterwards, so I re-checked.

**What compilation checks.** Lean Pool and Mathlib use Lean's module system. When `lean` compiles a module it loads
each import at level `exported` (`processHeaderCore` in `Lean/Elab/Import.lean`): the import's public interface only,
except for `import all` (Lean Pool has one, of a Mathlib p-adic measure module). In that interface an imported
theorem is its statement (an axiom-shaped constant, see `Lean/Environment.lean`), and a definition not marked
`@[expose]` has no body. So the kernel checked each Lean Pool proof with the bodies of most imported definitions
opaque. Every whole-closure check loads every body instead, and then the kernel's lazy unfolding can take far
costlier paths than compilation did.

| re-check | scope | result |
| --- | --- | --- |
| **per-module kernel replay, imports as compiled** (my driver `ReplayProbe.lean`: a verbatim copy of Lean 4.36's `Kernel.Environment.replay`, with each module's imports loaded at level `exported`, exactly as `processHeaderCore` loads them when compiling) plus an **interface check** (below) | all 2,687 Lean Pool modules in the closure, with `maxRecDepth` 512 (the compile-time default). Every declaration of each module's private part, proofs included, is sent to Lean's kernel again (except `unsafe` and `partial` ones, which Lean's replay also skips and no proof can use) | **all 2,687 accepted** (exit status 0): 97,000 kernel declarations (an inductive type with its constructors and recursor counts as one), 0 failures; slowest module `New.Exchange.GridParameters`, 42.7 s; wall 11 min 28 s with 7 jobs. Interface check: 98,270 private constants; 118,616 exported constants compared; **0 mismatches** |
| the same, for the libraries | all 5,544 non-core library modules in the closure (Mathlib 5,338, Aesop 132, Batteries 58, Qq 14, ImportGraph 2), with `maxRecDepth` 10⁶ because some Mathlib declarations raise it with `set_option` (a recursion bound is a resource limit, so raising it cannot make the kernel accept an ill-typed term) | **all 5,544 accepted** (exit status 0; the root modules `Aesop` and `Qq` only re-export and contain no declarations): 434,372 kernel declarations (Mathlib 424,043, Aesop 5,893, Batteries 3,699, Qq 569, ImportGraph 168), 0 failures; slowest module `Mathlib.RingTheory.Etale.QuasiFinite`, 11.1 s; wall 8 min 46 s with 7 jobs. Interface check (final version): 442,053 private constants; 764,168 exported constants compared; **0 mismatches** |
| `leanexport` (lean4export 3.1.0) | writes the proof closures of 12 roots (the five Lean Pool theorems quoted in §2.1–3 and the seven `audit_*` compositions of §3–4) as a self-contained NDJSON file, every body included | exit 0; 6,410,459,638 bytes, sha256 `ac90120371638e55b56744d01f58c36c246d0095397f94e89a7405f2f2ce95f3`; 242,888 declarations (198,053 theorems, 42,039 definitions, 2,787 inductive blocks, 4 quotient primitives, 2 opaques, 3 axioms); 7 min 37 s, 17.2 GB peak memory |
| my scanner of the export (Python, independent of Lean) | declaration kinds, axioms, unsafe flags, and every name in the file's name table | axioms exactly `propext`, `Quot.sound`, `Classical.choice`; opaques only `String.Internal.append`, `Lean.opaqueId`; no unsafe or partial declaration; the names `sorryAx`, `Lean.ofReduceBool`, `Lean.trustCompiler` and anything containing `native_decide` or `implemented_by` do not occur at all; all seven probed roots present |
| con-ron `--verified --jobs=4` (independent kernel) | type check of the export | **did not complete.** No rejection among the first 133,722 records (con-ron reports the first failing record in record order), then `con-ron: error: fuel exhausted: whnfCore [at thm _private.LeanPool.GeneralizedRiemannHypothesis.New.Data.DataExist.0.GRH.exists_data._proof_1_77, fold position 133723]`, exit 3, after 8 min at 17.2 GB. The fuel bound is built into its verified core; there is no option to raise it. |
| nanoda 0.4.17 (independent kernel, Rust), permitted axioms = the three standard ones | type check of the export | **did not complete.** First run: `thread 'main' has overflowed its stack` after 9 min 54 s (8 MB stack). Second run, 8 GiB stack: no verdict after 57 min, at 46 GB of RAM plus 10 GB of swap and still growing, with 2.3 GB of stack in use; I stopped it. |
| `leanchecker --fresh LeanPool.OrdinaryChowla` (Lean kernel) | every constant of the closure replayed into an empty kernel environment, every body visible | **did not complete.** Twice, also with an 8 GiB stack, after 32 min: `(kernel) deep recursion detected` while replaying `_private.LeanPool.GeneralizedRiemannHypothesis.New.Filling.NearTerms.0.GRH.Filling.pow_le_tailScale._proof_1_4`. |
| `leanchecker --from-export` (Lean kernel) | the export file, every body visible | not completed: I stopped it twice to free memory for the runs above. It uses the same replay as `--fresh` and would meet the same declaration. |

**Why the whole-closure checks stall, tested directly.** `pow_le_tailScale` is proved with `rify`, `grw` and
`grind` (`New/Filling/NearTerms.lean`, line 377). Replaying its auxiliary proof `_proof_1_4` on top of the module's
imports loaded as compiled takes **0.3 s** (with `maxRecDepth` 0 or 512), and the whole module (171 declarations)
3.6 s; Lake reported 46 s for compiling that module. The same single replay with every body visible had not
finished after **26 min** when I stopped it. The `exists_data` proof where con-ron stalled closes a real-number
inequality with `ring_nf; rfl` (`New/Data/DataExist.lean`, line 130), the kind of goal that sends a kernel into deep
unfolding of numerals once definitions are transparent. None of these failures is a rejection: they are a stack
limit, a fuel limit and a memory limit.

**The interface check.** Downstream modules are compiled against a module's public and server parts
(`.olean`, `.olean.server`), not against its private part (`.olean.private`), which is what the replay re-checks.
So for every module the driver also checks that each constant in the two exported parts is backed by the replayed
private part. It must be either the identical declaration, compared as a whole (definition bodies, inductive types,
constructors and recursor rules included), or, for a theorem or a definition that is not exposed, an axiom-shaped
or opaque constant with exactly the same type and universe parameters. A constant that is safe in an exported part
may not be `unsafe` or `partial` in the private part. The private part may contain no axiom, apart from `unsafe`
ones, which no proof can use. (The Lean Pool replay ran with a first version of this check; I then tightened it to
the version just described and ran it again on all 2,687 Lean Pool modules, as a separate pass.)

**Why the per-module replay is a complete re-check.** Module by module, the kernel re-checks every declaration
against the interfaces its imports export, and the interface check shows that each exported interface is backed by
the replayed private part. By induction over the import graph, every declaration is then valid in the full
environment: making opaque constants transparent, and replacing exported statements by the theorems themselves,
cannot invalidate a typing derivation. The axiom audits (§2.1–2.2 and the scanner) are made in that full
environment, where every theorem carries its proof. The induction starts from Lean core (`Init`, `Std`, `Lean`:
141 modules of the toolchain), which I did not replay.

The export checkers were tested on this VM before use, on three small exports. `tamper_ok` holds three true arithmetic
theorems. `tamper_bad` is the same file with one field changed: `auditTamperB : 2 + 3 = 5 := rfl` is given the
statement of `auditTamperA`, `2 + 2 = 4`, and keeps its own proof. `neg` exports a theorem that uses an imported
`sorry`. Verbatim results, with exit status:

| file | nanoda | con-ron | `leanchecker --from-export` |
| --- | --- | --- | --- |
| `tamper_ok` | `Checked 43 declarations with no errors` (0) | `con-ron: accepted 26 declarations (--verified)` (0) | `Lean default kernel accepts the solution` (0) |
| `tamper_bad` | `panicked at src/tc.rs:955:71: assertion failed: self.def_eq(u, v)` (101) | `con-ron: rejected: type mismatch in declaration [at thm auditTamperB, fold position 28] (--verified)` (1) | `Lean default kernel rejects the solution: while replaying declaration 'auditTamperB': (kernel) declaration type mismatch, 'auditTamperB' has type Eq (HAdd.hAdd 2 3) (HAdd.hAdd 2 3) but it is expected to have type Eq (HAdd.hAdd 2 2) 4` (1) |
| `neg` (`sorry`) | `Error: export file declares unpermitted axiom "sorryAx"` (1) | `con-ron: declined (296 declarations checked, 2 skipped for tolerated axioms) (--verified): 2 via sorryAx; first skipped: auditImportedSorry, auditImportedUsesSorry` (2) | `Lean default kernel accepts the solution` (0) |

So all three checkers really type-check proofs, and nanoda and con-ron also enforce the axiom list;
`leanchecker --from-export` accepts `sorryAx`, so it is a type check only.

The per-module replay was tested on four small modules compiled on this VM. Verbatim results:

- `AuditSkipKernel` adds `auditBadThm : False := True.intro` through `addDecl` under `set_option debug.skipKernelTC
  true`, so the compiler's kernel check is skipped. It compiles with exit status 0, and Lean prints
  `'auditBadThm' does not depend on any axioms`: `#print axioms` cannot see a skipped kernel check. The replay
  rejects it, exit status 1: `uncaught exception: while replaying declaration 'auditBadThm': (kernel) declaration
  type mismatch, 'auditBadThm' has type True but it is expected to have type False`.
- `AuditAxiomCtl` declares `axiom auditCtlAxiom : (0 : Nat) = 1` and a theorem that uses it:
  `INTERFACE MISMATCH AuditAxiomCtl: auditCtlAxiom: genuine axiom in the private part`, exit status 1.
- `AuditIface` (`theorem auditIfaceA : (2 : Nat) + 2 = 4 := rfl` and `@[expose] def auditIfaceD : Nat := 5`)
  passes: `interface constants compared 4, mismatches 0`, exit status 0.
- `AuditIfaceTampered` is a copy of `AuditIface` written with Lean's own `saveModuleDataParts`: the private part is
  unchanged, but the public and server parts state `auditIfaceA : False` and give `auditIfaceD` the body `6`. A
  module importing it would be compiled against `False`. Its private part replays fine, and the interface check
  reports `auditIfaceA: signature differs between part 0 and the private part`, `auditIfaceD: differs between part 0
  and the private part` and the same two lines for part 1: `mismatches 4`, exit status 1.

A first version of the interface check flagged one legitimate pattern in Batteries. Lean exports the compiler-only
helpers `f._unsafe_rec` of recursive functions, which are `partial` definitions in the private part, as `unsafe`
axioms. The kernel never lets a safe declaration refer to an unsafe or partial constant, so these cannot enter a
proof, and the final check accepts them.

### 2.4 Spot check of the Mathlib cache against Mathlib's git sources

The kernel replays show that the cached Mathlib proofs are valid. They cannot show that a cached *definition* is the
one in Mathlib's source: a consistently altered cache would still type-check. So I recompiled, from the git sources
of Mathlib fc4f59e5 on this VM (with Mathlib's option `maxSynthPendingDepth = 3`), the eight modules that define
the objects in the statements: `ArithmeticFunction.Moebius`, `ArithmeticFunction.Liouville`,
`DirichletCharacter.Basic` (`IsPrimitive`, `conductor`), `LSeries.Basic`, `LSeries.ZMod` (`ZMod.LFunction`),
`LSeries.HurwitzZeta`, `LSeries.DirichletContinuation` (`DirichletCharacter.LFunction`) and `LSeries.RiemannZeta`
(`RiemannHypothesis`). Each compiled with exit status 0. The files are not byte-identical to the cached ones: plain
`lean` records module metadata differently from Lake. So I compared contents instead, with a small Lean program
that loads both versions with `readModuleDataParts` and compares every declaration in all three parts (`.olean`,
`.olean.server`, `.olean.private`): name, kind, universe parameters, type and value (proof). Result for all eight:
every declaration identical (for example Moebius 45/45/50 declarations per part, `DirichletCharacter.Basic`
114/114/129, `DirichletContinuation` 45/45/47), with the same declaration order, imports and extension-entry counts:
`ALL DECLARATIONS IDENTICAL`. Control: a copy of `Liouville.lean` in which one proof is replaced by an equivalent
one (`ite_eq_right h` by `(ite_eq_right h).trans rfl`) is reported as `differs: ArithmeticFunction.liouville_apply`,
`MISMATCH`.

## 3. The GRH sub-proof (task 3, the crux)

### 3.1 Where GRH enters

The only point of contact is `LeanPool/OrdinaryChowla/Correlations.lean`, lines 27–31:

```lean
theorem shift_chowla : ShiftChowla :=
  Minimax.ordinary_of_native
    (Ladder.theta_of_grh GRH.LFunction_ne_zero_of_half_lt_re)
    (Terminal.terminal_estimate GRH.LFunction_ne_zero_of_half_lt_re)
    Minimax.all_comparisons Direct.exists_source Direct.exists_native_inverse
```

The consumers have the elaborated types
`Chowla.Ladder.theta_of_grh : GRH.DirichletLNonvanishingRightOfHalf → Chowla.Ladder.Theta` and
`Chowla.Terminal.terminal_estimate : GRH.DirichletLNonvanishingRightOfHalf → Chowla.Minimax.TerminalBound`. The
argument supplied is the theorem `GRH.LFunction_ne_zero_of_half_lt_re : GRH.DirichletLNonvanishingRightOfHalf :=
New.grh`. The hypothesis as consumed and the theorem as proved are the **same constant**, and the kernel checked the
application. No `Chowla.DirichletGRH` and no `trivialZeros` appear anywhere in build (A). The kind of each constant in
the environment:

```
GRH.New.grh: theorem, defined in module LeanPool.GeneralizedRiemannHypothesis.New.Main
GRH.LFunction_ne_zero_of_half_lt_re: theorem, defined in module LeanPool.GeneralizedRiemannHypothesis.Main
GRH.riemannHypothesis: theorem, defined in module LeanPool.GeneralizedRiemannHypothesis.Main
GRH.DirichletLNonvanishingRightOfHalf: def, defined in module LeanPool.GeneralizedRiemannHypothesis.Statements
Chowla.shift_chowla: theorem, defined in module LeanPool.OrdinaryChowla.Correlations
DirichletCharacter.LFunction: def, defined in module Mathlib.NumberTheory.LSeries.DirichletContinuation
DirichletCharacter.IsPrimitive: def, defined in module Mathlib.NumberTheory.DirichletCharacter.Basic
RiemannHypothesis: def, defined in module Mathlib.NumberTheory.LSeries.RiemannZeta
auditPlantedAxiom: AXIOM, defined in module «this file»          (control)
```

`GRH.New.grh` is a `lemma` with a 40-line tactic proof (`LeanPool/GeneralizedRiemannHypothesis/New/Main.lean`, line
187). Its proof closure has 212,143 constants, 41,910 of them from the 800-module GRH package, and only the three
standard axioms (§2). Source attribution in the files: lsernau/grh-lean @72fead1 ("compact edition"), © Anthropic,
authors Levent Alpöge, Luke Sernau, Anthropic contributors.

### 3.2 The statement proved, as elaborated

```
def GRH.DirichletLNonvanishingRightOfHalf : Prop :=
∀ (modulus : ℕ) [inst : NeZero modulus] (character : DirichletCharacter ℂ modulus) (s : ℂ),
  1 / 2 < s.re → character ≠ 1 ∨ s ≠ 1 → DirichletCharacter.LFunction character s ≠ 0
def DirichletCharacter.LFunction : {N : ℕ} → [NeZero N] → DirichletCharacter ℂ N → ℂ → ℂ :=
fun {N} [NeZero N] χ s => ZMod.LFunction (⇑χ) s
def ZMod.LFunction : {N : ℕ} → [NeZero N] → (ZMod N → ℂ) → ℂ → ℂ :=
fun {N} [NeZero N] Φ s => ↑N ^ (-s) * ∑ j, Φ j * HurwitzZeta.hurwitzZeta (ZMod.toAddCircle j) s
```

### 3.3 Vacuity checks

- **`LFunction` is Mathlib's.** The statement closure of `GRH.LFunction_ne_zero_of_half_lt_re` has 5,189 constants.
  All come from Mathlib, Init or Batteries except two: the statement's own `def`, and
  `GRH.RiemannZetaZerosOnLine._proof_1 : (1 + 1).AtLeastTwo`. The second is the auto-generated side proof for the
  numeral `2` in `1 / 2`, and it is proof-irrelevant. Moreover `theorem audit_halfPlane : Audit.HalfPlane :=
  GRH.LFunction_ne_zero_of_half_lt_re` type-checks. Here `Audit.HalfPlane` is the same text elaborated in a file that
  imports only Mathlib, so the proved proposition is definitionally Mathlib's.
- **Its meaning is pinned by kernel-checked Mathlib theorems in the replayed environment:**
  `DirichletCharacter.LFunction_eq_LSeries : 1 < s.re → LFunction χ s = LSeries (fun n => χ n) s`, with
  `LSeries f s = ∑' n, if n = 0 then 0 else f n / n ^ s`, and `DirichletCharacter.differentiableAt_LFunction :
  s ≠ 1 ∨ χ ≠ 1 → DifferentiableAt ℂ (LFunction χ) s`. A function differentiable on the connected open set ℂ \ {1}
  that agrees with the Dirichlet series on Re s > 1 is the analytic continuation of the series. So `LFunction` is
  L(s, χ) everywhere except the single point excluded below.
- **Quantifiers and exclusions.** The statement covers every modulus N ≥ 1 (`NeZero`) and **every** Dirichlet
  character, not only primitive ones. That is stronger than GRH for primitive characters, since an imprimitive
  L-function differs from the primitive one by finitely many Euler factors, which vanish only on Re s = 0. The only
  exclusion is `character ≠ 1 ∨ s ≠ 1`, i.e. the single point s = 1 for the trivial character, which is the pole.
  On Re s > 1/2 there are no trivial zeros to exclude.
- **`trivialZeros` (openai/math and Vojdanovski's `Chowla.DirichletGRH`).** Build (A) never uses it. The set it
  excludes is {−2, −4, …} for q = 1, {0, −2, −4, …} for even χ with q > 1, and {−1, −3, …} for odd χ. These are
  exactly the trivial zeros of primitive L-functions (the poles of the gamma factor). Primitivity rules out the
  principal character mod q > 1. Nontrivial zeros are never non-positive integers, so the exclusion removes only
  genuine trivial zeros, and the statement is not vacuous. `IsPrimitive` (`χ.conductor = n`) and `NeZero` are
  Mathlib's, and the statement quantifies over all moduli and all primitive characters.
- **The two forms are formally linked.** I proved in Lean `Audit.dirichletGRH_of_halfPlane : Audit.HalfPlane →
  Audit.DirichletGRH`, where `Audit.DirichletGRH` and `Audit.trivialZeros` are the openai/math 0a7d702 /
  Vojdanovski 843dda5 bodies word for word, including `open scoped Classical`. The proof uses Mathlib's functional
  equation for primitive characters (`IsPrimitive.completedLFunction_one_sub`),
  `LFunction_eq_completed_div_gammaFactor`, Mathlib's description of where the gamma factor vanishes
  (`gammaFactor_eq_zero_iff_of_even` / `_of_odd`), and ζ(0) = −1/2, ζ(1) ≠ 0 for modulus 1. Composed:
  `theorem audit_OAI_GRH : Audit.DirichletGRH`, with axioms `[propext, Classical.choice, Quot.sound]`. So the GRH
  proved here also gives the `trivialZeros` form that the conditional chain (a) consumes. (I did not rebuild
  843dda5; this is a statement match.)
- **RH.** `GRH.riemannHypothesis : RiemannHypothesis` is Mathlib's definition `∀ s, riemannZeta s = 0 → (¬∃ n, s =
  -2 * (n + 1)) → s ≠ 1 → s.re = 1 / 2`; `theorem audit_mathlib_RiemannHypothesis : RiemannHypothesis :=
  GRH.riemannHypothesis` type-checks.

### 3.4 Escape-hatch grep over the import closure

The static import closure of `LeanPool.OrdinaryChowla` has 8,373 modules: Mathlib 5,338, OrdinaryChowla 1,887,
GRH 800, Aesop 132, Batteries 58, Qq 14, ImportGraph 2, plus 141 Lean core modules from the toolchain, which are not
scanned. I scanned the sources of all non-core modules, with comments and string literals stripped:

| pattern | hits | where | in proof closure? |
| --- | --- | --- | --- |
| `sorry` | 5 | Aesop `Script.Step` (tactic script generator), Mathlib `Tactic.TFAE` (3, metaprogram quotations), Mathlib `ConditionalExpectation.Basic:123` (`#guard_msgs in #check μ[f \| m] (sorry : α)`, a notation test that creates no declaration) | no |
| `admit` | 1 | Aesop `Script.Step:61` (`preGoal.admit`, metaprogram) | no |
| `axiom ` | 0 | – | – |
| `native_decide`, `decide +native`, `ofReduceBool`, `trustCompiler` | 0 | – | – |
| `@[implemented_by]` | 14 | Aesop 11, Batteries 3 (compiled code only; ignored by the kernel) | no |
| `extern` | 0 | – | – |
| `opaque` | 16 | Aesop 11, Batteries 1, Mathlib 3, Qq 1 (metaprogramming) | no (the only opaques in the closure are core's `String.Internal.append`, `Lean.opaqueId`) |
| `unsafe` | 177 | Aesop 61, Batteries 8, Mathlib 106, Qq 2 (tactic code) | no (the kernel forbids it; the term walk finds none) |
| `partial def` | 325 | Aesop 57, Batteries 47, Mathlib 199, Qq 22 | no |
| `addDecl` / `modifyEnv` / `setEnv` | 63 | Aesop, Batteries, Mathlib, Qq (tactic infrastructure) | – |
| `skipKernelTC`, `debug.*`, `set_option warn.sorry` | 0 | – | – |
| `elab` / `macro` / `syntax` / `initialize` | 738 | Aesop, Batteries, Mathlib, Qq; **none in Lean Pool** | – |

**Lean Pool itself has no hits** apart from false positives: a mathematical `Kernel` namespace in the Weil
representation code (`Kernel.ω_ω`, `Kernel.lift`, `GRH.Kernel.raises`) and 16 `@[irreducible]` definitions, which
only affect unfolding. Lean Pool defines no elaborators, macros, syntax or environment-modifying code in this closure.
The only `sorry`s anywhere in `LeanPool/OrdinaryChowla` and `LeanPool/GeneralizedRiemannHypothesis` (all files, not
only the closure) are in the two statement-only files `OrdinaryChowla/Challenge.lean` and
`GeneralizedRiemannHypothesis/Challenge.lean`. Neither is in the import closure. The same direct grep finds no
`axiom` declaration, no `set_option`, and no `elab`, `macro`, `syntax` or `initialize` in either directory.

The lakefile (`lakefile.toml`) sets only `pp.unicode.fun`, `relaxedAutoImplicit = false`,
`weak.linter.mathlibStandardSet`, `maxSynthPendingDepth = 3` and `warningAsError = true`. Nothing there affects the
kernel; in particular there is no `debug.skipKernelTC`. The one build-time plugin (`LeanPoolLinters:shared`, built
locally from `scripts/ci/LeanPoolLinters*.lean`) contains a `longProof` linter and a `challenge_pair` linter. The
latter turns off `warn.sorry` only in `LeanPool.*.Challenge` files, none of which is in this closure. The plugin is
native code that runs inside the compiler, so the build itself has to trust it. The kernel replays and the external
checkers in §2.3 do not load it.

## 4. Fidelity (task 4)

### 4.1 `affineRealCutoff` gives EKLR's (Ch) for μ, by a machine-checked derivation

Elaborated statement (from the build):

```
@OrdinaryChowla.affineRealCutoff : ∀ {k m : ℕ}, 0 < k → ∀ (a : Fin k → ℕ) (b : Fin k → ℤ), (∀ (i : Fin k), 0 < a i) →
  (∀ (i j : Fin k), i ≠ j → ↑(a i) * b j ≠ ↑(a j) * b i) → ∀ (s : Finset (Fin k)) (r : Fin k → ℕ),
  (∀ i ∈ s, Odd (r i)) → ∀ (a' : Fin m → ℕ) (b' : Fin m → ℤ), (∀ (j : Fin m), 0 < a' j) → ∀ (e : Fin m → ℕ),
  (∀ (j : Fin m), Even (e j)) → (∀ (j : Fin m), 0 < e j) → ∀ (c : ℤ → ℂ) (d : ℤ), 0 < d → Function.Periodic c d →
  (fun x => ∑ n ∈ Finset.Icc 1 ⌊x⌋₊, (c ↑n * ∏ i, if i ∈ s then ↑(ArithmeticFunction.moebius (↑(a i) * ↑n + b i).toNat) ^ r i
     else ↑(ArithmeticFunction.liouville (↑(a i) * ↑n + b i).toNat)) * ∏ j, ↑(ArithmeticFunction.moebius (↑(a' j) * ↑n + b' j).toNat) ^ e j)
  =o[Filter.atTop] fun x => ↑x
```

Its statement closure (1,738 constants) uses only Mathlib, Init and Batteries. The Möbius and Liouville functions are
Mathlib's: `moebius n = if Squarefree n then (-1) ^ Ω n else 0` and `liouville n = if n = 0 then 0 else (-1) ^ Ω n`.
They are pinned by the kernel-checked `isMultiplicative_moebius`, `moebius_apply_prime_pow`, `liouville_apply`,
`cardFactors_mul` and `cardFactors_apply_prime`.

I proved `Audit.chowlaMu_of_affineRealCutoff : Audit.AffineRealCutoff → Audit.ChowlaMu` in a Mathlib-only file and
composed it as `theorem audit_EKLR_Ch_mu : Audit.ChowlaMu` (axioms `[propext, Classical.choice, Quot.sound]`; its
proof closure has 246,419 constants and contains `GRH.New.grh`). `Audit.AffineRealCutoff` is the statement above,
retyped in a Mathlib-only file; `@OrdinaryChowla.affineRealCutoff` inhabits it, so the two are definitionally equal.
The instantiation is slopes 1, intercepts the shifts, s = all main forms with r ≡ 1, the μ² factors as the extra
forms with e ≡ 2, and c ≡ 1 with d = 1. The conclusion, as elaborated:

```
def Audit.ChowlaMu : Prop :=
∀ (r : ℕ) (a : Fin (r + 1) → ℕ), a 0 = 0 → StrictMono a →
  ∀ (i : Fin (r + 1) → ℕ), (∀ (t : Fin (r + 1)), i t = 1 ∨ i t = 2) → (∃ t, i t = 1) →
    Filter.Tendsto (fun N => (∑ n ∈ Finset.Icc 1 N, ∏ t, ↑(ArithmeticFunction.moebius (n + a t)) ^ i t) / ↑N)
      Filter.atTop (nhds 0)
```

This is EKLR Definition 4.1 for z = μ word for word: (1/N) Σ_{n≤N} z^{i_0}(n) z^{i_1}(n+a_1) ⋯ z^{i_r}(n+a_r) → 0
for all r ≥ 0, 1 ≤ a_1 < … < a_r, and i_s ∈ {1, 2} not all equal to 2. It includes the mixed μ/μ² correlations.

### 4.2 `indexedShifts` is the Formal Conjectures statement, and gives (Ch) for λ

`theorem audit_FC_chowla_liouville_conjecture : Audit.FCChowlaLiouville := OrdinaryChowla.indexedShifts`
type-checks. Here `Audit.FCChowlaLiouville` is the body of Formal Conjectures' `chowla_liouville_conjecture` (FC
280e5a84, `@[category research open, AMS 11]`) word for word. From it I proved `Audit.chowlaLambda_of_FC` and
composed `theorem audit_EKLR_Ch_lambda : Audit.ChowlaLambda`: EKLR (Ch) for z = λ with exponents in {1, 2}, not all
2, using λ(m)² = 1 for m ≥ 1. Axioms: `[propext, Classical.choice, Quot.sound]`.

### 4.3 EKLR Theorem 4.10: (Ch) ⇒ (S)

From the arXiv source of El Abdalaoui, Kułaga-Przymus, Lemańczyk, de la Rue, arXiv:1410.1673v3 (published DCDS 37(6)
(2017) 2899–2944); numbering from the TeX counters:
- Definition 4.3: z ∈ {−1, 0, 1}^ℕ* satisfies (S) if, "for each homeomorphism T of a compact metric space X,
  (1/N) Σ_{n≤N} f(T^n x) z(n) → 0 for each f ∈ C(X) and each x ∈ X that is completely deterministic".
- Definition 2.8: x is completely deterministic if h(T, ν) = 0 for every ν ∈ Q-gen(x). "Note that by the
  variational principle … if the topological entropy of T is zero, then all points are completely deterministic.
  Hence (S) implies (S0)."
- **Theorem 4.10 (Sarnak). (Ch) implies (S).** The proof starts "Assume that z ∈ {−1, 0, 1}^ℕ* satisfies (Ch)", so
  it applies to z = μ and to z = λ.

With §4.1, this gives (S), hence (S0), for μ, for every homeomorphism of a compact metric space.

### 4.4 Gap 1: homeomorphisms versus continuous maps (closed)

BSZ, as quoted on the P277 sheet, asks for every continuous T : X → X of zero topological entropy on a compact metric
space, every x and every f ∈ C(X). I re-derived the reduction in `P277.md` §5.3 and agree with it. Let
D = {|w| ≤ ‖f‖_∞}, Φ(w) = (f(T^n w))_{n≥0} ∈ D^ℕ and K = Φ(X). Then (K, σ) is a topological factor of (X, T), so
h_top(σ|_K) = 0. Put v ∈ D^ℤ with v_n = f(T^n x) for n ≥ 0 and v_n = 0 for n < 0. Let S be the two-sided shift on D^ℤ
(a homeomorphism of a compact metric space) and F(w) = w_0. Every ν quasi-generic for v is S-invariant, and its
projection to the non-negative coordinates is quasi-generic for Φ(x) and supported on K. That projection has zero
entropy by the variational principle. ν is the natural extension of it, so h(S, ν) = 0, and v is completely
deterministic. Theorem 4.10 applied to (D^ℤ, S, v, F) gives (1/N) Σ_{n≤N} f(T^n x) μ(n) → 0. The only extra
ingredients are textbook facts: factors do not raise entropy, the variational principle, entropy of natural
extensions, and the fact that an invariant measure on D^ℤ is determined by its one-sided marginals. **The gap is
closed**, at the level of informal mathematics.

### 4.5 Gap 2: the μ² completely-deterministic step (not needed on this route)

The μ² step is needed only if one starts from Chowla for λ alone, e.g. Pouly's `separate` (build B) or the Formal
Conjectures statement. To get μ one then uses EKLR Corollary 6.6, "(Ch) for λ ⇒ (Ch) for μ", via μ = λ·μ², Remark 6.5
(μ² "yields a system with discrete spectrum [Cellarosi–Sinai], in particular μ² is completely deterministic") and
Proposition 6.4; Remark 6.8 gives the same with (S). That is refereed but informal. **Build (A) does not need it:**
(Ch) for μ, including the μ² factors, is machine-checked directly (§4.1). In P281 the "deterministic point" is the
orbit point of a zero-entropy system, which is completely deterministic by the variational principle (the EKLR remark
quoted above). λ is also covered directly: §4.2 plus Theorem 4.10 with z = λ.

### 4.6 P281 (rank-one)

I re-checked `P281.md` §2. Bourgain's standard model X ⊂ {0,1}^{ℤ+} with the shift is a continuous map of a compact
metric space. For every choice of cutting and spacer parameters, the words of length h_m number at most (h_m + 1)²:
a window that starts inside a copy of B_m is determined by its offset i and by min(i, a), where a is the next spacer
run, and a window that starts inside a spacer run is determined by its count of leading 1s. Since p(n) is
submultiplicative, h_top = inf_n (1/n) log p(n) ≤ inf_m 2 log(h_m + 1)/h_m = 0. Every uniquely ergodic model also has
zero topological entropy, by the variational principle. So BSZ's statement (P277) gives
(1/N) Σ_{n≤N} μ(n) φ(T^n x) → 0 for every point and every continuous φ, for every finite-measure rank-one
transformation. That includes the case the sheet leaves open: unbounded parameters with no rigidity, e.g. mixing
rank-one maps of Ornstein type. The a.e./L² form follows from the continuous one by the ergodic theorem. No
rank-one-specific argument is involved, so P281 inherits every caveat of P277.

## 5. Verdict

- **P277: CONFIRMED** — "SOLVED (claimed)" is warranted. Machine-checked: Chowla's conjecture for μ and λ in EKLR's
  form (Ch), unconditionally, with GRH for Dirichlet L-functions proved inside the same build, using only `propext`,
  `Classical.choice` and `Quot.sound`. Informal and refereed: EKLR Theorem 4.10 and the textbook reduction to
  continuous maps.
- **P281: CONFIRMED as a corollary of P277** — "SOLVED (claimed)", applied only together with P277.
- Provenance: AI-produced, unrefereed, and not understood by any human, per the sources (`P277.md` §7). This verdict
  certifies the Lean proof, not human comprehension.

## 6. What this audit does not cover

- **Trusted base.** The Lean 4.36.0 kernel and toolchain binaries, as distributed (not rebuilt from source),
  including the 141 Lean core modules (`Init`, `Std`, `Lean`) in the closure, which I did not replay.
- **No independent kernel completed.** Every completed re-check of the full proof used Lean's own kernel (at
  compilation, and in the per-module replay). The independent kernels nanoda 0.4.17 and con-ron were shown to work
  on small controls, but on the 6.4 GB export of the proof closure they stopped at stack, fuel and memory limits on
  this 47 GB VM, without rejecting anything (§2.3). Whether nanoda finishes with more memory is untested. Both also
  ship in the same toolchain archive: independent implementations, but not independently sourced.
- **Mathlib oleans** came from `cache.mathlib.org`; I did not rebuild all of Mathlib. Every cached Mathlib
  declaration in the closure was re-checked by Lean's kernel, module by module (§2.3). The definitions in the
  statements were matched against Mathlib's git sources (§2.4), and μ, λ and `LFunction` are pinned by
  kernel-checked characterizations (§3.3, §4.1).
- **Informal steps.** EKLR Theorem 4.10, the continuous-map reduction and the rank-one entropy count are not
  formalized.
- **Out of scope.** Build (B) (Pouly @0ab1014) was not rebuilt. Lean Pool's GRH package states only RH and Dirichlet
  GRH; it has **no** Extended Riemann Hypothesis for Dedekind zeta functions. So this audit does not cover the ERH
  gate that LITERATURE.md mentions for P225.

## 7. Reproduction

```bash
git clone https://github.com/LeanPool/lean-pool && cd lean-pool && git checkout 9504d6adfaeb62ecc14af523c53a188f58b55bd3
lake exe cache get                       # Mathlib only; do not run `lake cache get --service lean-pool`
time lake build LeanPool.OrdinaryChowla  # 17,187 jobs, ~57 min on 8 cores
sudo sysctl -w vm.max_map_count=2097152  # importing all of Mathlib + Lean Pool in one process exceeds the default 65,530 maps
```

The audit files (`AuditDeriv.lean`: Mathlib-only restatements and derivations; `AuditCompose.lean`: definitional
checks and compositions; `AuditLambda.lean`: (Ch) for λ; `Audit.lean`: `#print axioms`, term walk, provenance,
negative controls) were compiled with the toolchain's `lean` and `LEAN_PATH` taken from `lake env`.

The per-module replay driver `ReplayProbe.lean` is built against the toolchain (it links lean4export's `LeanExport`
library, which ships with Lean 4.36.0) and run once per module, seven at a time:

```bash
T=~/.elan/toolchains/leanprover--lean4---v4.36.0; export PATH=$T/bin:$PATH LEAN_PATH=...   # from `lake env`
lean -c ReplayProbe.c -o ReplayProbe.olean ReplayProbe.lean
leanc ReplayProbe.c -o replayprobe -L$T/lib/lean -lLeanExport -lLake_shared -lInit_shared \
  -lleanshared_2 -lleanshared_1 -lleanshared -Wl,-rpath,$T/lib/lean
./replayprobe module LeanPool.GeneralizedRiemannHypothesis.New.Main 512 exported   # kernel replay + interface check
./replayprobe interface LeanPool.GeneralizedRiemannHypothesis.New.Main              # interface check only
```

The whole-closure checks of §2.3 need far more than this VM: nanoda used an 8 GiB stack (`ulimit -s 8388608`)
and more than 56 GB of memory, and I added 96 GB of swap for it. The audit files, the driver, the negative-control
modules and all logs are kept on the audit VM; they are not committed, per instructions.
