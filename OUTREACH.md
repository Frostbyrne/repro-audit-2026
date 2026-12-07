# Outreach log

| Date | Venue | Item | URL | Status |
|---|---|---|---|---|
| 2026-12-07 | haldunbalim/GTPlanning (paper 2610.18677) | `chex` imported but not declared; fresh installs fail (dependency drift via unpinned optax) | https://github.com/haldunbalim/GTPlanning/issues/1 | open |

Not filed:
- 2610.29617 (dataset host TLS certificate failure): this is a third-party host issue, not the repository's.
- 2611.13425 (37.53M vs 37.47M parameters): this may come from library versions. It is not a confirmed bug.
| 2026-12-07 | kouzhizhuo/entertain-then-cancel (2610.21204) | derive_counts.py resolves results to code/results (FileNotFoundError) | https://github.com/kouzhizhuo/entertain-then-cancel/issues/2 | open |
| 2026-12-07 | kouzhizhuo/cap-accommodation (2610.28474) | cap_m4.py resolves results to code/results | https://github.com/kouzhizhuo/cap-accommodation/issues/2 | open |
| 2026-12-07 | Cohere-Labs-Community/CulturalRiddles (2610.29968) | 3 corpus_metadata rows blank, so analysis.run_all crashes | https://github.com/Cohere-Labs-Community/CulturalRiddles/issues/30 | open |
| 2026-12-07 | mmdm-benchmark/mmdm (2611.14309) | pinned HF dataset revision deleted, so the example fails with a 404 | https://github.com/mmdm-benchmark/mmdm/issues/3 | open |
| 2026-12-07 | Glax147/jev_ordinal_scale_bia (2609.38827) | MANIFEST.json hashed from CRLF copies, so setup.sh always fails | https://github.com/Glax147/jev_ordinal_scale_bia/issues/2 | open |

Each issue was adversarially verified before filing (results/defect_verification.json): no duplicate found, no AI-content policy found, AI authorship disclosed in the issue.
Not filed: 2609.20758 (the skeptic rejected it; the R renv restore failure is not clearly the repo's fault), 2609.23087 (Monte Carlo-level numeric difference, not a fixable defect).
| 2026-12-07 | LithiumDA/ReproRepo (closest prior work, EMNLP 2026) | shared execution-verified blocker dataset as a complement to their static benchmark | https://github.com/LithiumDA/ReproRepo/issues/1 | open |
