# When Does Adaptive Memory Pay? The Temporal Structure of Environmental Change

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-009** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Research* |

## Scope

Two environments change at the same average rate. One changes on a regular schedule whose phase the observer cannot see. The other changes at unpredictable times. Can an observer with one bit of memory justify the cost of a warning in one environment but gain nothing from it in the other?

## Proposed abstract

We compare copying the latest report with updating a binary record using a signal about whether an earlier observation survived. A regular disturbance and independent disturbances can give the copying policy the same average reward. We ask when their temporal structure changes the optimum over all admissible randomized updates. We will derive the minimum communication needed to beat copying and the prices at which a warning ceases to pay. The paper separates the value of information from the physical cost of delivering it and from competition between devices.

## Matched experiment

Use a hidden binary sign with persistence factor $7/8$, comparison correlation $1/2$, transfer factor $19/20$ and early survival probability $3/4$. Add one sign flip every $n$ blocks with uniformly hidden initial phase, or an independent flip with probability $1/n$ in each block. Match the extra flip rate, primary work opportunities and available sensors.

Start the store fair and independent. Allow one fixed randomized update with fresh coins, an early purchase or a clean late option, the primary report and a restricted read. A monitor observes survival alone. After the report a call can trigger a pulse. The reader can use silence. Exclude a phase input, visible reset, persistent random seed and returned score. Evaluate the same policy from the initial distribution through the long run.

## Quantitative predictions to reproduce

For fast primary hazard $q=1/4$, measure **incremental expected work per block above copying**. The last column prices a call and a pulse attempt equally, charges both when both occur and assumes reliable delivery. Prices are in millionths of one timely reserve part per event.

| Mean spacing | Extra flips | Best gross increment | Break-even equal price |
| --- | --- | ---: | ---: |
| 49 | Periodic | 0 | No strict gain at zero cost |
| 49 | Independent | 0.0000301558023 | 83.71500 |
| 50 | Periodic | 0.0000247695015 | 68.93776 |
| 50 | Independent | 0.0000797604419 | 221.96694 |

For slow hazard $q=1/16$ the predicted increment is zero in all four cases. The fast, periodic 50-block case also predicts that any strict gain needs more than 0.265970 calls and 0.057842 pulse attempts per block. With independent delivery, one attempt per call and no receipt, the necessary delivery probability exceeds 0.930960. These are separate necessary bounds.

## Research and verification plan

- [ ] Derive the primary work frontier and the stationary recurrences over the hidden phase. Average the information available to the reader before optimizing its decision. Verify the periodic result by a full cycle and the independent result by the averaged transition.
- [ ] Certify the global optimum over stationary binary randomized policies. Pair an explicit feasible policy with a bound excluding improvement on the zero side. Scramble the retained bit, break the tag correlation, suppress the report and remove the monitor in separate controls.
- [ ] For each pair of prices optimize work minus call and attempt charges jointly over the same policy. Count unsuccessful attempts. Check the break-even cases with interval bounds and compare with charging the gross optimum after the fact.
- [ ] Vary the spacing distribution at fixed mean, then allow a larger store or a visible clock. Identify the exact information constraint behind any reversal.
- [ ] Convert work into delivered service with finite queues, cold starts and physical replacement. A warning that helps two writers equally does not establish selection between them.

## Relation to other papers

[GTT-MEM-002](../MEM-002-decision-memory/) compares prediction and decision requirements. [GTT-MEM-008](../MEM-008-historical-information/) studies historical information and its lifetime. Here the target is the price of updating a given memory in different temporal environments. [GTT-ORG-004](../../ORG-self-organization/ORG-004-turnover-selection/) asks whether any remaining difference affects establishment or displacement.

## Source passages

Historical Information H447 and H463–H472 (work frontier, availability of reports and the binary policy class). Collective Geometry C509–C512 (matched writers, gross gains, necessary traffic and reoptimized linear prices). All numerical entries above are working predictions for independent replication.
