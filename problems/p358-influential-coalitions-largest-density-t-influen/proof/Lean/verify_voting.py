"""Check the coalition proof and its density extension, inspect dependencies, and replay with Lean's kernel."""
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
import hashlib
import os
import re
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory

base = Path(__file__).resolve().parent
project = Path(os.environ.get("LEAN_PROJECT", base)).resolve()
env = os.environ.copy()
for key in ("LEAN_PATH", "PATH"):
    paths = subprocess.check_output(["lake", "env", "printenv", key], cwd=project, text=True)
    env[key] = os.pathsep.join(str((project / p).resolve()) for p in paths.strip().split(os.pathsep) if p)

with TemporaryDirectory(prefix="p358-") as directory:
    tmp = Path(directory)
    env["LEAN_PATH"] = str(tmp) + os.pathsep + env["LEAN_PATH"]
    def run(*cmd):
        output = subprocess.run(cmd, env=env, cwd=tmp, stdout=subprocess.PIPE,
                                stderr=subprocess.STDOUT, text=True)
        # Lean wraps long axiom lists across lines. Only whitespace inside
        # the list is normalized. The exact ordered names are checked below.
        report = re.sub(r"depends on axioms: \[[^\]]+\]",
                        lambda m: " ".join(m.group(0).split()), output.stdout)
        print(report, end="", flush=True)
        output.check_returncode()
        return report.splitlines()

    run("lean", "--version")
    modules = [
        "RatePacking",
        "RateSingleton",
        "Influence",
        "Disjoint",
        "Quotas",
        "Separation",
        "Prediction",
        "RateReduction",
        "RateGap",
        "RateStability",
        "RateHarper",
        "RateCurve",
        "RateRusso",
        "RateSharp",
        "RateReserve",
        "RateAnalyticLogSobolev",
        "RateBoost",
        "RateAnalyticBounds",
        "RateSparseEntropy",
        "RateSparseScales",
        "RateSparseDyadic",
        "RateSparseHidden",
        "RateSparseMasks",
        "RateSparseGain",
        "RateSparseJoint",
        "RateSparseSign",
        "RateSparseTestDefs",
        "RateSparseTest",
        "RateSparseBiasCore",
        "RateSparseTruncDefs",
        "RateSparseBiasMask",
        "RateSparseBiasProjection",
        "RateSparseBias",
        "RateSparseLimitParams",
        "RateErasureBit",
        "RateSparseErasure",
        "RateSparseCore",
        "RateSparsePool",
        "RateSparseCells",
        "RateSparseLimit",
        "RateSparseTrunc",
        "RateSparseRareCore",
        "RateSparseRare",
        "RateSparseMean",
        "RateSparseOffer",
        "RateSparseConclusion",
        "RateSparseGeneral",
        "P358",
        "RateWideParams",
        "RateWideGain",
        "RateWideBudget",
        "RateWideProject",
        "RateWideLocal",
        "RateWideTheorem"
    ]
    audits = ["VotingChecks.lean"]
    for filename in [name + ".lean" for name in modules] + audits:
        target = tmp / filename
        shutil.copyfile(base / filename, target)
        print(hashlib.sha256(target.read_bytes()).hexdigest(), filename, flush=True)
    opts = ["-j2", "-DwarningAsError=true", "-DautoImplicit=false", "-DrelaxedAutoImplicit=false"]
    # Keep one worker by default. Compile only after the local imports finish.
    workers = int(os.environ.get("P358_WORKERS", "1"))
    imports = {m: {x for line in (tmp / (m + ".lean")).read_text().splitlines()
                   if line.startswith("import ") for x in line.split()[1:] if x in modules}
               for m in modules}
    ready = set()
    jobs = {}
    with ThreadPoolExecutor(max_workers=workers) as pool:
        while imports or jobs:
            for name in list(imports):
                if imports[name] <= ready:
                    job = pool.submit(run, "lean", *opts, "-o", name + ".olean", name + ".lean")
                    jobs[job] = name
                    del imports[name]
            if not jobs:
                raise RuntimeError(f"Unresolved imports {imports}")
            for job in wait(jobs, return_when=FIRST_COMPLETED).done:
                job.result()
                ready.add(jobs.pop(job))
    print("Strict compilation passed.", flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        reports = list(pool.map(lambda audit: run("lean", *opts, "-o", "VotingChecks.olean", audit), audits))
    report = [line for lines in reports for line in lines]
    names = [s.split()[-1] for audit in audits for s in (tmp / audit).read_text().splitlines()
             if s.startswith("#print axioms ")]
    required = [
        "P358.SparseLimit.ballot_step",
        "P358.SparseLimit.no_low_density_family",
        "P358.polynomial_coalitions",
        "P358.sublinear_coalitions",
        "P358.one_tenth",
        "P358.density_upper",
        "P358.no_polynomial_possibility",
        "SubmittedCoalition.negative_answer",
        "SubmittedDensity.negative_answer",
        "P358.Wide.local_gain",
        "P358.Wide.superpolynomial",
        "P358.Wide.tenth",
        "P358.Wide.density_ceiling"
    ]
    if names != required:
        raise SystemExit("Check list does not match the intended declarations.")
    standard = "depends on axioms: [propext, Classical.choice, Quot.sound]"
    for name in names:
        if f"'{name}' {standard}" not in report:
            raise SystemExit(f"Unexpected axiom report for {name}.")
    modules.append("VotingChecks")
    print("Axiom checks passed.", flush=True)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        replays = list(pool.map(lambda name: run("leanchecker", "--verbose", name), modules))
        for name, result in zip(modules, replays):
            if "replaying " + name not in result:
                raise SystemExit(f"Missing kernel replay for {name}.")
    print("Kernel replay passed for " + ", ".join(modules) + ".")
