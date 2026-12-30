# Autonomous self-calibration under internal drift

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *PLOS Computational Biology / Physical Review E* | 12 of 12 · Response and memory studies | 12–24+ person-weeks |

**Research programme** · Program M · Self-calibration

## Scope

Characterize when optimal action under a memory budget requires information about a drifting internal component after the external task state is accounted for.

## Proposed abstract

A controller with reliable hardware may profit most from storing external facts. If its sensors or actuators drift, the same budget may be better spent in part on calibration. We will identify when every near-optimal controller must retain information about its own condition, including controllers that mix internal and external information in a single code.

## Research plan

Use an external Markov state $W_t$, an independently specified hardware state $D_t$ with drift parameter $\eta$, a controlled observation channel and a delayed task reward. A finite-state controller carries at most $2^B$ messages $M_t$. Specify which observations are still visible at action time. One candidate measure of additional calibration information is $I(M_t;D_t\mid W_t)$ at a fixed decision time. Test this definition against information available for free at readout.

- [ ] Reproduce the T154 allocation curve for its original budget and reliability law. Check the crossing by evaluating the discrete alternatives, including ties. Change the observations and loss to measure sensitivity to the assumed architecture.
- [ ] Solve a small unrestricted finite-horizon controller problem. Compare joint codes, separate world and calibration registers, reactive policies and a controller with free access to hardware state. Include randomized strategies where relevant.
- [ ] Construct two hidden hardware histories with the same external evidence but incompatible optimal actions. Derive a lower bound on regret from indistinguishability at decision time, including current observations and side channels.
- [ ] Look for an optimal implicit code that defeats any proposed necessity of a labelled register. Check interventions that change the hardware while holding external evidence fixed, and reverse the roles as a control.
- [ ] Extend the strongest small example to repeated decisions with a charged calibration action. Publish the policy tables, independent value bounds and phase diagram with the zero-drift and costless-observation limits.

## What would justify a separate paper?

Establish a necessity region over all admissible controllers or a counterexample showing exactly why a restricted allocation threshold disappears. Compare with partially observed control and information-constrained decision theory. Limit claims to operational task performance.

## Related papers

Use [GTT-MEM-002](../MEM-002-decision-memory/) for the one-query benchmark, [GTT-MEM-004](../MEM-004-changing-reference-frames/) for ambiguous orientations and [GTT-ORG-001](../../ORG-self-organization/ORG-001-renewal-resource-bounds/) for explicit accounting of renewal resources.

[GTT-OPR-008](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) treats calibration by an external experimenter. [GTT-MEM-006](../MEM-006-local-temporal-prediction/) assumes known rates and measures the cost of discarding part of the observation record.

## Source passages

- [Collective memory · T66 · Detecting calibration errors](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L14201-L14233)
- [Collective memory · T147 · Delayed consequences and reactive controls](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L16199-L16216)
- [Collective memory · T154 · Finite-capacity self-modeling](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L16368-L16394)
- [Research Note 42 · Part XVII · Self-calibration](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L9257-L9281)
