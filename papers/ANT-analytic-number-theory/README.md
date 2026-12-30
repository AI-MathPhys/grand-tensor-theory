# ANT — Analytic Number Theory and Spectral Methods

[Research areas](../README.md#research-areas) · [Publication status](../README.md#publication-status) · [Paper registry](../../registry.json) · [Naming guide](../../PUBLICATION_GUIDE.md#paper-identifiers)

How much can finite calculations tell us about zeros, prime correlations and spectral positivity? These six proposals separate finite theorems from claims that require uniform estimates as the support, degree or modulus grows.

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ANT-001 | [Sharp real-rootedness thresholds under polynomial heat flow](ANT-001-polynomial-heat-flow/) | ⚪ Proposed | AI planned | — | Constructive Approximation |
| GTT-ANT-002 | [Maximal reciprocal Möbius sums and shifted prime correlations](ANT-002-reciprocal-mobius-sums/) | ⚪ Proposed | AI planned | — | International Mathematics Research Notices |
| GTT-ANT-003 | [Certified Weil positivity for Dirichlet L-functions](ANT-003-dirichlet-weil-positivity/) | ⚪ Proposed | AI planned | — | Mathematics of Computation |
| GTT-ANT-004 | [The cost of positive spectral interpolation](ANT-004-positive-spectral-interpolation/) | ⚪ Proposed | AI planned | — | Journal of Approximation Theory |
| GTT-ANT-005 | [Gaussian evolution and positivity thresholds of Weil forms](ANT-005-gaussian-weil-evolution/) | ⚪ Proposed | AI planned | — | Journal of Number Theory |
| GTT-ANT-006 | [Logarithmic displacement of critical points in growing Hermite blocks](ANT-006-hermite-critical-points/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Analysis and Applications |

“AI planned” describes the intended workflow. A dash means that no review is recorded. Journal names are possible venues.

## Where to begin

Start with **ANT-001**, **ANT-002** and **ANT-003** in parallel. They ask independent questions about polynomial extremizers, arithmetic cancellation and certified computation. ANT-004 studies how much accuracy is lost when a filter has large coefficients. ANT-005 and ANT-006 warrant separate manuscripts if the quantitative targets in their plans are met.

| Pair | Boundary between the studies |
| --- | --- |
| ANT-001 and ANT-006 | One fixes the degree and varies the roots. The other fixes a pattern of roots and lets the degree grow. |
| ANT-003 and ANT-005 | One certifies a whole support interval. The other varies the amount of smoothing over the full frequency line. |
| ANT-002 and ANT-004 | One preserves the exact shifted integer relation. The other compares positivity on discrete arithmetic samples with positivity on a continuous interval. |

## Evidence and source material

Each plan gives the assumptions, a first calculation, a publication criterion and search labels in the working draft `GRH_affine_integrated_V2.tex`. The draft is a research input. The six plans are self-contained starting points and the individual checks cover only the stated examples. Run them with Python 3 and SymPy from each project directory, with assertions enabled.

Keep three questions separate in every report.

1. Which statement holds at the recorded finite parameters, and what numerical error was certified?
2. Which constants depend on those parameters, and which estimates remain uniform when they grow?
3. Which additional argument would be needed for a conclusion about the generalized Riemann hypothesis (GRH) or prime pairs?

No project in this series claims a proof of GRH or the twin prime conjecture. The [ARI series](../ARI-arithmetic-reconstruction/) studies symplectic dynamics and arithmetic reconstruction. The proposed correspondence between arithmetic and physical observables remains a separate question.
