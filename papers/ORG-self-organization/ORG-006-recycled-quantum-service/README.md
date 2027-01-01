# Positive-Rate Quantum Service with Recycled Matter

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-006** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* |

## Scope

Can a finite strip of reused matter deliver intact quantum operations repeatedly at a positive rate per installed site and unit time? Follow every return to the same physical sites. Count a pair only when both customers pass together with their coherent outputs, records and private references intact.

## Proposed abstract

We study a two-row occupation lattice with a fixed service schedule. Measurements between service opportunities redistribute the available matter. Service and failed attempts feed material back into later trials. We aim to derive a positive long-run throughput at fixed accuracy under a bounded, externally supplied contract. The proof must handle the correlations between successive visits to the same cell. We will also estimate the cost of controlling the joint error of a growing history and identify which external operations are still essential.

## Model and candidate bound

Start with the complete occupation word, the allowed bonds and the conserved charge of every connected component. Compare randomized reservations with a fixed set of $M$ stations on $L$ columns. For the fixed schedule, test two measured intervals of free motion per period and a return that brings the incoming matter into the working cell. Sum over all measurement outcomes. Keep the released customers and failure records in the history.

For $L\ge56$ and occupation fraction in $[1/4,3/4]$ in **each** component, the candidate fixed-schedule bound on the almost sure limiting number of intact passes per column per period is

$$
\liminf_{r\to\infty}\frac{\sum_{i=1}^r Y_i}{rL}
\ \ge\ \frac{M}{L}\,\frac{8}{4\cdot8^8},
$$

where $Y_i$ counts full pair passes in period $i$. In the disconnected case fix both row charges. Prove the eight-pattern estimate by sampling without replacement and derive the conditional pass probability from the actual instrument. Justify the time average by contraction within the sector and a bounded martingale argument. The empty strip fails forever. A positive aggregate rate permits arbitrarily long waits for a particular customer.

## What must be paid for?

Divide the column rate by installed sites per column and elapsed time per period. Require a positive density of stations and uniform upper bounds on both costs at fixed accuracy. Price the following explicitly.

- Count the clocks, addressed interactions, powered holds, cancellation, protected workers, sign reference, meters, pointers and any random inputs.
- Include every reservation, rejected word, retry, routing step, reset and replacement. Charge the worst concurrent load at the outlets and document who supplies the returning material and its correlations.
- Count both archives and coherent exports. Bound the cost of streaming records out or charge for growing local storage. Give the alternative with no outlet separately.

Removing proposal coins still leaves supplied timing, measurements and custody. Autonomous operation requires deriving or replacing each such service.

## Verification and failure tests

- [ ] Enumerate small words through length nine. Compare the measured four-column dynamics with the transition calculation and reproduce the 164 bond-mask and charge cases. Check normalization, sector conservation and contraction independently.
- [ ] Follow two visits to a cell with entangled customers. Include refusal, dirty return and the full failure log. Test whether a change in the return code invalidates the occupation kernel.
- [ ] Reproduce the finite-horizon bounds without assuming independent visits. Keep the failed direct-power calculation as a numerical control and compare stable exponential differences and repeated doubling.
- [ ] For $b$ opportunities at resolution $n$, audit the adaptive joint error estimate $O(b/n^2)$. Driving this bound to zero requires $n/\sqrt b\to\infty$. With positive serial check times the resulting schedule loses rate. Test parallel or local alternatives before asserting a universal tradeoff.
- [ ] Remove one supplied operation at a time. Report the first transition that can no longer be implemented and the least added resource that restores it.

## Relation to other papers

[GTT-ORG-001](../ORG-001-renewal-resource-bounds/) treats resident memory and information crossing a boundary. Here the question is whether a particular reused medium can support the traffic. [GTT-MIC-006](../../MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) and [GTT-MIC-008](../../MIC-microscopic-interactions/MIC-008-adaptive-quantum-reception/) address microscopic realization and reception. [GTT-ORG-004](../ORG-004-turnover-selection/) asks whether a service advantage leads to selection under competition.

## Source passages

Renewal, volume VI, R-II.1763–1765 (pp. 387–395, stochastic service, mixing, history error and costs) and R-II.1766–1769 (pp. 396–406, admission, return codes, fixed stations and repeated visits). Audit the later cost ledger alongside the rate calculation.
