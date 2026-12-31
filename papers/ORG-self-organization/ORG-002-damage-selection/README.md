# Selection of Redundant Quantum Architectures under Physical Damage

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-002** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Research* | 05 of 10 · Upstream studies | 8–16 person-weeks |

**Research programme** · Δ-III

## Scope

Determine when extra output paths compensate for the material and time needed to maintain them. Compare loss of a complete outlet, damage to one bond and correlated faults on a common four-state service task.

## Proposed abstract

A compact quantum device can supply more useful output per site when intact, yet lose its advantage after a single failure. We compare a balanced four-outlet architecture with six-outlet devices having one or two attachments per outlet. An analytic envelope predicts changes in the leading design as the probability of damage increases. We test these predictions under fixed readout, unequal recovery costs and measured sequences of faults. The aim is to identify the regions in which a redundancy advantage survives physical accounting and resource competition.

## Research plan

Separate three statements. A change in the best rate is a design comparison. An increase in population share requires a specified competition law. Spontaneous occurrence requires a formation model. Establish the first result independently of the other two.

- [ ] Freeze the input distribution, service test and intact decoder for each design. Include the input port, readout and recovery hardware in $V_i$. Preserve failures. Compare a common deadline with a separately reported optimized one.
- [ ] For disruption probability $p$, derive every crossing of $r_i(p)=[(1-p)Y_i^0+pY_i^1]/(V_i t)$ using unrounded intact and damaged yields at fixed time $t$. Specify whether $Y_i^1$ is a worst-case or mean conditional yield. Recompute the envelope when recovery changes elapsed time.
- [ ] Erase each outlet and break each non-feed bond separately. Repeat with clustered damage and timing jitter. A missing edge at preparation and a cut applied during evolution define different experiments.
- [ ] Add one receiver site to the leading device, then vary the overhead for every contender. Find the smallest cost perturbation that removes a winning interval. Repeat after matching bond count and readout bandwidth.
- [ ] Use measured fault and repair histories to compare long-run service per total time. Test rare introduction into a competing population only with an explicit common feeder and a mechanism for changing abundance.
- [ ] Publish the crossover conditions, uncertainty bands and reversals. Include an inert collector and an independently optimized compact rival. Identify any conclusion that depends on the chosen recovery operation.

## Related papers

Use [GTT-ORG-001](../ORG-001-renewal-resource-bounds/) for stock accounting and [GTT-ORG-003](../ORG-003-quantum-module-assembly/) for formation frequencies. Keep the outlet-count comparison separate from the relative-phase test in [GTT-ORG-004](../ORG-004-turnover-selection/).

## Cross-project validation

Use [GTT-ORG-003](../ORG-003-quantum-module-assembly/) for formation frequencies, counting all attempted assemblies and measuring service and survival before classification. Compare four and six outlets first; then vary phases at fixed outlet count in the control from [GTT-ORG-004](../ORG-004-turnover-selection/). Keep driven and closed cohorts distinct.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Overview · Exposure, blockage and work under permanent damage](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1704-L1715) · `gt153:exposure`
- [Overview · Repair, coexistence and reserve drift](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1727-L1742) · `gt153m:drift`
