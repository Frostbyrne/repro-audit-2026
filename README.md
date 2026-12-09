# repro-audit-2026: an execution-based reproducibility audit of 2026 ML papers

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25011742.svg)](https://doi.org/10.5281/zenodo.25011742)

**Question.** A 2026 ML paper links public code. Can an outsider with an ordinary CPU machine actually
re-run it, and does it regenerate the paper's numbers?

**Answer, for every paper (2,032) featured on Hugging Face Daily Papers from September to November 2026 that
links a GitHub repository:**

- **Only 51 papers (2.5%) let an outsider re-execute any experimental number** without a GPU, a paid API or
  gated data.
- **One linked repository in ten contains no code at all.**
- **One paper in six depends on paid model APIs.**
- When a CPU check *was* possible, the released code usually worked: **133 of 150 pre-registered claims
  reproduced**.

## 1. What it would take to check each paper (full population, n = 2,032)

| What reproducing the paper's results needs | Papers | Share |
|---|---:|---:|
| GPU or large compute | 1,089 | 53.6% |
| A **paid model API** | 331 | 16.3% |
| Nothing to run: the linked repository has **no code files** | 211 | 10.4% |
| Gated or very large data | 95 | 4.7% |
| Code for the reported experiments missing or incomplete | 86 | 4.2% |
| Code present, but no reported number regenerable on CPU | 38 | 1.9% |
| Not an experimental paper | 30 | 1.5% |
| Repository deleted or private | 2 | 0.1% |
| **A specific reported number regenerable on a 4-core CPU in ≤ 25 min** | **150** | **7.4%** |

## 2. What happened when we ran them (150 pre-registered claims)

| What the check re-executes | Claims | Share of all papers | Reproduced, first run | Reproduced, final |
|---|---:|---:|---:|---:|
| **T1: an experiment or model** (training, checkpoint eval, simulation, solver) | 51 | 2.5% | 34 | **40** |
| **T2: an analysis of raw data** (fits, classical models, annotation statistics) | 21 | 1.0% | 16 | **19** |
| **T3: recomputing tables from released result logs** | 78 | 3.8% | 69 | **74** |
| **All** | **150** | 7.4% | **119 (79%)** | **133 (89%)** |

"Final" means after **one** round of fixes to the *audit's own* errors. Those fixes are documented
per spec in the `deviation` field, applied to 17 specs, and leave the claimed value unchanged.

The 17 final non-reproductions:

| Cause | Claims |
|---|---:|
| Confirmed defect in the released repo (reported upstream, see below) | 6 |
| Numeric discrepancy beyond tolerance | 4 |
| Undetermined | 3 |
| External host failure (TLS certificate, dataset download timeout) | 2 |
| Audit-side error still unresolved after one fix round | 1 |
| Exceeds the audit's 25-minute CPU budget | 1 |

The six confirmed repo defects are mundane, and each is easy to fix:
- a dependency imported but not declared;
- two scripts that resolve `results/` relative to the wrong directory after a release re-layout;
- a metadata CSV left incomplete by later community additions;
- a pinned Hugging Face dataset revision that no longer exists;
- an artifact manifest hashed from CRLF copies, so the check always fails.

## 3. Takeaways

1. **External re-execution is rare, not because code fails but because almost nothing is checkable.** Most
   2026 headline results need GPUs, and one paper in six depends on paid APIs whose models will be retired.
   When CPU re-execution was possible, 40 of 51 T1 checks reproduced.
2. **"Reproduce" scripts mostly re-aggregate logs.** Half of all CPU-checkable claims (78 of 150) only
   recompute tables from released outputs. That verifies bookkeeping, not the experiment, but it is
   increasingly the only reproducibility affordance that LLM-agent papers offer.
3. **Automated reproduction has its own error rate.** 15 of 31 first-run failures were the audit's own
   mistakes:
   - `apt-get` without `sudo`;
   - a torch/torchvision CPU-wheel mismatch;
   - a `pkill` pattern that killed its own shell;
   - parse regexes that read the wrong table row.

   Reports from automated reproducers should attribute failures before blaming authors. This audit did that
   with a separate agent pass and an adversarial verification pass (`results/attribution_full.json`,
   `results/defect_verification.json`).

## Population and protocol

- **Population.** All 2,032 papers on Hugging Face Daily Papers between 2026-09-01 and 2026-11-30 that link a
  GitHub repository (`data/pool_enriched.json`). The audit began with a seeded random sample of 400 (seed
  20261207). In that sample the candidate share was 7.8%, against 7.4% in the census.
- **Triage** (`results/triage_full.json`). LLM agents read each repository's README and file tree, plus the
  paper HTML, and assigned one category with a written reason. Agents did not execute code.
- **Pre-registration.** For each CPU-feasible candidate, the exact claim was written to `specs/<id>.json`
  *and committed before any execution*. A claim records its location, metric, reported value and tolerance,
  along with the commit SHA and the setup and run commands.
- **Execution.** A clean GitHub Actions runner (4 vCPU, 16 GB, no GPU) with a 25-minute budget per paper
  (`harness/run_spec.py`, `.github/workflows/run.yml`). Runs used: 47829073707, 47833186696, 47833687397,
  47842337517 and 47875472009. Logs are in `results/runs*/`.
- **Depth tiers** (`tier` column) were assigned by agents from each spec and run log.
- **Outcomes.** `results/outcomes_full.csv` gives, for each claim, the tier, reported and observed values,
  first-run and final stage, and cause.

## Limitations

- Hugging Face Daily Papers skews toward large-model work, so the GPU share is higher than for ML as a whole.
- Triage used LLM agents. In a **blind re-triage** of 50 random non-candidate papers, the two passes agreed on
  the exact category for 82% and on candidate versus not for 94% (`results/blind_retriage50.json`). All
  disagreements found *more* CPU-checkable claims, mostly T3, so **7.4% is a lower bound**. The T1 share is
  much less affected.
- A reproduced T1 check covers **one** CPU-feasible number. It does not certify a paper's headline results,
  which usually need a GPU.
- Specs adapt GPU instructions to CPU where needed, for example by installing CPU torch wheels. Each such
  adaptation is noted in the spec.
- Related work: ReproRepo (arXiv 2606.18237) audits repositories at scale **without** executing them. This
  audit executes.

## Upstream reports

Defects were reported only after a separate adversarial verification, a duplicate search and an
AI-contribution-policy check. Each issue discloses that an AI agent did the audit. See `OUTREACH.md`.
