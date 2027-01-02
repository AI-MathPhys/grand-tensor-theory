# The hidden history of battery degradation

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-018** · [Collective Memory](../../MEM-collective-memory/) · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Energy* | *Nature Communications* |

**First objective.** Establish when a short electrical test at retirement can replace a missing usage record in predictions of a battery’s performance under a specified second use.

## Scope

A battery offered for reuse may have a measured capacity and little documentation of the conditions under which it aged. Prior experiments already show that earlier use can affect later degradation. The proposed advance is to put a price, in measurement time and prediction error, on recovering that information. The first comparison concerns capacity retention during a common second-life duty cycle. Any recommendation about alternative uses requires independent evidence under those loads. Capacity retention alone cannot establish safety.

## Proposed abstract

Decisions about reusing batteries often depend on how much charge a cell can still store. Cells that retain the same capacity can nevertheless age differently under the same subsequent load, leaving buyers uncertain about the value of a battery whose operating history is missing. We propose to measure how much of that history can be recovered through a short electrical test at retirement. Using records that follow individual cells from their first use into a second duty cycle, we will compare forecasts based on capacity, diagnostic voltage curves and earlier operating conditions. We will then examine which parts of the diagnostic curve remain informative when the original ageing conditions change. A reliable way to identify when a brief measurement is sufficient, and when a longer record is essential, could make battery grading more closely reflect the service a cell can deliver in its next application.

## Core pillars

1. **A common load after retirement.** Compare cells of the same chemistry and design within a narrow capacity range. Align their subsequent measurements by energy delivered. Define a primary outcome at a common throughput that enough cells actually reach, with early failure recorded separately.
2. **The cost of a diagnostic.** Compare capacity and resistance, where available, with progressively longer segments of a standardised voltage curve. Charge the test for initial conditioning, elapsed time and charge transferred. Use only measurements obtainable before the second use begins.
3. **The value of history.** Measure the change in forecast error when a full first-life record is added to each diagnostic. Compare this gain with the cost of misranking two cells for a fixed service requirement. A diagnostic may preserve the ranking even if it cannot reconstruct the original ageing process.

## Research and writing plan

- [ ] Reconstruct cell identities, temperatures, rest periods, current profiles and reference tests. Audit missing cycles and exclude features that rely on later capacity measurements. Treat the 18-cell first-to-second-life study as a feasibility sample.
- [ ] Reproduce an established path-dependence comparison in the Oxford data. Use it to test candidate diagnostic features under different sequences of storage and cycling. Check the availability of a common subsequent load before pooling any outcomes.
- [ ] Freeze the baseline, curve segments and grading loss before testing. Compare simple voltage and resistance features with a degradation model and a predictor using the recorded history. Estimate the effect of temperature and starting charge on each diagnostic.
- [ ] Keep every record from a cell in one split. Hold out whole ageing protocols and, where available, manufacturing lots. Resample cells rather than cycles and report uncertainty in both forecast error and the number of reversed rankings.
- [ ] Require independent replication before claiming that a diagnostic replaces history. If the records are too sparse, report which pairs remain ambiguous and what precision a larger archive would need. Test alternative duty cycles in simulation and label them separately.
- [ ] Build the figures around two equally graded cells, their subsequent trajectories and the forecast loss as test duration increases. Release the cell-level splits, diagnostic definitions and scripts for reproducing the comparison.

## Related papers

- [GTT-MEM-002 · Predictive complexity, decision memory and behavioral utility](../../MEM-collective-memory/MEM-002-decision-memory/) motivates measuring the information needed for a particular grading decision.
- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) provides a starting point for checking which predictions a limited calibration supports.
- [GTT-APP-014 · Predicting the recovery of memory after rejuvenation in spin glasses](../APP-014-glass-memory/) studies how reheating reveals magnetic memory. The present target is the amount of future service an electrical test can predict.

## Source passages

- [Grand Tensor monograph, target calibration and missing measurements](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L5237-L5291). Use the linear criterion as a local check on candidate diagnostics and test nonlinear prediction separately.
- [Oxford path-dependence study](https://doi.org/10.1002/batt.202000160) and its [experimental archive](https://ora.ox.ac.uk/objects/uuid%3Ade62b5d2-6154-426d-bcbb-30253ddb7d1e) describe variations in the sequence of ageing conditions.
- [Mowri’s first- and second-life records](https://data.mendeley.com/datasets/rvhjw633df/1) and the [experimental protocol](https://www.sciencedirect.com/science/article/pii/S2352340925009291) describe the reference tests, subsequent duty cycle and gaps in storage.
- [First-life signatures at matched retirement health](https://www.sciencedirect.com/science/article/pii/S0306261926010135) set the prior benchmark for residual differences after conventional screening.
