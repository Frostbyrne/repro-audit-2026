# repro-audit-2026: an execution-based reproducibility audit of 2026 ML papers

**Question.** When a 2026 ML paper links public code and reports a result that should be reproducible
on a CPU, does running the released code on a clean machine reproduce the number?

**Population.** Papers listed on Hugging Face Daily Papers between 2026-09-01 and 2026-11-30 that
link a GitHub repository: 2,032 papers. We draw a seeded random sample of 400 (seed 20261207).

**Protocol** (pre-registered per paper in `specs/`):
1. Triage. Each sampled paper is classified from its repository and paper text: no code released;
   needs a GPU or large compute; needs gated or unavailable data; no CPU-feasible reported number;
   or a candidate.
2. For each candidate, before anything is run, we record the exact claim (location in the paper,
   metric, reported value, tolerance), the commit, and the README's install and run commands.
3. Execution. A clean `ubuntu-latest` GitHub Actions runner (4 vCPU, 16 GB) runs the spec with a
   25-minute budget (`harness/run_spec.py`). We record clone, install, run, metric parse, and
   whether the value matches within tolerance.
4. Failure taxonomy and dataset: `results/`.

Related work: ReproRepo (arXiv 2606.18237) audits paper and repository snapshots *without* execution.
This audit executes the code.

Status: in progress.
