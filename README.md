# repro-audit-2026: an execution-based reproducibility audit of 2026 ML papers

**Question.** A 2026 ML paper links public code. Can an outsider with an ordinary CPU machine actually
re-run it, and does it regenerate the paper's numbers?

## Headline findings (seeded random sample of 400 papers)

| Stage | Papers | Share of 400 |
|---|---:|---:|
| Linked repository contains **no code files at all** | 43 | 10.8% |
| Results need a GPU or large compute | 220 | 55.0% |
| Results need a **paid model API** | 53 | 13.3% |
| Experiment code incomplete or missing | 20 | 5.0% |
| Needs gated or very large data | 18 | 4.5% |
| Code present, but no reported number regenerable on CPU | 11 | 2.8% |
| Not an experimental paper | 4 | 1.0% |
| **Some reported number regenerable on CPU (pre-registered and executed)** | **31** | **7.8%** |

Of those 31 pre-registered CPU checks:

| What the run re-executes | Claims | Reproduced within tolerance |
|---|---:|---:|
| **T1: an experiment or model evaluation** (training, checkpoint eval, simulation, compiler) | 12 | **9** (+1 small mismatch, 2 failures) |
| **T2: an analysis from raw in-repo data** (fits, classifiers, agreement stats) | 3 | **3** |
| **T3: re-aggregation of released result records** (recomputing tables from logged outputs) | 16 | **16** |

Takeaways:
1. **Only about 3% of these papers (12 of 400) let an outsider re-execute any experimental number without
   a GPU, paid API or gated data.** One linked repository in nine has no code at all, and about one in seven
   depends on paid frontier-model APIs. Results from paid APIs cannot be regenerated once the models are
   deprecated.
2. When CPU re-execution was possible, the released code usually worked: 9 of 12 T1 checks and **28 of 31 overall**.
3. More than half of the CPU-checkable claims (16 of 31) are T3 checks. "Reproduce" scripts that recompute
   tables from logged outputs verify bookkeeping, not the experiment. This is increasingly the only
   reproducibility affordance offered for LLM-agent papers.
4. Final non-reproductions (3 of 31):
   - an undeclared dependency (`chex`, imported by the code but absent from `requirements.txt`/setup; it was previously pulled in transitively by optax). Reported upstream: haldunbalim/GTPlanning#1;
   - an external dataset host whose TLS certificate fails verification, so the documented download breaks;
   - a deterministic parameter count of 37.53M against 37.47M reported.

   Two more initial failures were the **audit's own mistakes**: a torch/torchvision install order, and a
   Hugging Face CLI download pattern. They were fixed as documented spec deviations (claims unchanged) and
   re-run, which shows that harness errors are a real confound in automated reproduction.

## Population and protocol

- **Population.** Papers on Hugging Face Daily Papers between 2026-09-01 and 2026-11-30 that link a GitHub
  repository (2,032). Seeded random sample of 400 (seed 20261207, `data/sample400.json`).
- **Triage** (`results/triage.json`). LLM agents read each repository's README, file tree and paper HTML and
  assigned one category with a written reason. Agents did not execute code.
- **Pre-registration.** For each CPU-feasible candidate, the exact claim (location, metric, reported value,
  tolerance), the commit SHA, and the setup and run commands were written to `specs/<id>.json`. These were
  committed (commit "Pre-registered specs…") before any execution.
- **Execution.** A clean GitHub Actions `ubuntu-latest` runner (4 vCPU, 16 GB, no GPU) with a 25-minute budget
  (`harness/run_spec.py`, workflow `run.yml`, run 47829073707). Per-paper logs are in `results/runs/`.
- **Outcomes.** `results/outcomes.csv` gives the tier, stage, reported value, observed value and failure
  attribution for each claim.

## Limitations

- The population is papers *featured on Hugging Face Daily Papers*. That skews toward large-model work, so the
  GPU share is higher than for ML papers as a whole.
- Triage used LLM agents, so individual classifications can be wrong. In a **blind independent re-triage** of
  50 random non-candidate papers (`results/blind_retriage50.json`), the second pass agreed on the exact
  category for 41 of 50 (82%) and on candidate versus not for 47 of 50 (94%). All 3 disagreements found an
  *additional* CPU-checkable number, mostly of the T3 (recompute-from-records) kind. So the 7.8% candidate
  share is a **lower bound**, plausibly about 13% with about 20 more T3-type candidates. The ~3% T1 share is
  much less affected. Corrections are welcome as issues.
- A successful T1 check reproduces **one** CPU-feasible number. It does not certify the paper's headline
  (usually GPU-based) results.
- Specs adapt GPU instructions to CPU where needed (for example, CPU torch wheels). Such adaptations are noted
  in each spec.
- Related work: ReproRepo (arXiv 2606.18237) audits repositories at scale **without** execution. This audit
  executes, at smaller scale.
