# Historical Information, Collective Order and Memory Lifetimes

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-008** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Research* |

**First objective.** Construct two stationary environments with the same block entropies at every length and the same history laws at every proper subset of ports, then measure how long the same physical reader preserves a bit in each.

## Scope

A channel label tells a device where to find a signal. A delay tells it when to use that signal. We ask which information about the past survives if a statistic discards this pairing. Hold the reader, replacement rule and clock fixed while changing only the assignment of signals to ports.

## Proposed abstract

Can the information in a history predict the lifetime of a collective memory? We study a stationary source whose only dependence involves all channels. Reversing the ports preserves the entire block entropy curve. It also preserves the law of everything seen by any observer missing even one channel. Yet a delayed parity reader can see perfect agreement in one wiring and fair independent signs in the other. We derive a first-error law for majority replacement and compare it with a growth test driven by the same observations. We then ask how much labelled information a device must acquire to predict or recover its performance when the wiring is unknown.

## A matched pair of environments

Draw independent rows $U_t$ of $m\ge2$ signs, indexed by $j=0,\ldots,m-1$, with

$$
p_c(u)=2^{-m}\left(1+c\prod_j u_j\right),\qquad -1\le c\le1.
$$

Observe $X_{t,j}=U_{t-j,j}$ or $Y_{t,j}=X_{t,m-1-j}$. For $L$ consecutive observations of the whole array the common entropy in bits is

$$
H_L=mL-(L-m+1)_+J,\qquad J=1-h_2((1+c)/2),
$$

where $h_2$ is binary entropy. Each complete source row contributes one deficit $J$. Every partial row is uniform. A reader wired to the original delays computes

$$
W_t(Z)=\prod_{j=0}^{m-1}Z_{t-m+1+j,j}.
$$

For $X$ it reads a whole row. For $Y$ its factors come from distinct rows. The [research record](research-archive/README.md) gives the independence argument for overlapping reads and the resulting lifetime calculation.

## Research plan

- [ ] Reconstruct the entropy curve and its first and second differences. Prove equality of every proper channel projection for arbitrarily long histories. State which lag convention places the information increment at $m-1$.
- [ ] Price the delay lines, a parity register and the replacement clock. Reverse both the input and the reader as a control. Compare with a permutation-invariant reader on the same observations.
- [ ] Measure the first incorrect majority, the probability of subsequent recovery and the remaining information about the original bit separately. Repeat with common disturbances that persist across generations.
- [ ] Determine a minimal labelled statistic for a specified family of readers. Start with independent row parities, then test whether a mean still suffices when successive readings cluster.
- [ ] Give the reader an unknown permutation and a finite calibration interval. Bound the cost of learning the useful delays and compare against a device that spends the same resources on redundancy. Include errors during calibration.
- [ ] Compare first passage with the long-run log growth of a multiplicative process. Seek a condition under which a single measured statistic predicts both responses across a stated family of interventions.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The script enumerates 4,096 windows. It then evaluates a separate 41-voter experiment. At perfect parity, the mean time to the first wrong majority is about 119,614 generations with aligned ports and two generations after reversal. Reducing the parity bias to 0.99 already brings the first figure below 200.

## What would justify a separate paper?

A useful result would identify the information about channel identities and delays that is necessary and sufficient for a priced class of readers. The port permutation alone establishes a limitation of scalar summaries. A general lifetime prediction also needs a model for how the device reads and acts.

## Related papers and prior work

[GTT-MEM-001](../MEM-001-correlated-renewal/) fixes a renewal mechanism and studies correlated errors. [GTT-MEM-007](../MEM-007-clock-calibration/) asks how to calibrate elapsed time. Here the clock and reader are fixed and the channel assignment changes. [Leighton and Lynn](https://arxiv.org/abs/2512.13933) decompose history dependence by lag. The comparison here asks what a physical reader can use at a given lag.

## Cross-project validation

Give [GTT-QIN-007](../../QIN-quantum-information/QIN-007-predictive-screens/) both the labelled arrays and the entropy curves alone. Require predictions for both wirings before revealing the first-error times. With [GTT-MEM-002](../MEM-002-decision-memory/) compare the cost of the best reader with that of storing a complete predictive history.

## Source passages

The working document `Historical_Information_Programme_V001.tex`, H05–H07 (pages 6–9), supplies the delayed parity, majority replacement and growth tests. It is a separate research source. The definitions and pilot inputs are included here.
