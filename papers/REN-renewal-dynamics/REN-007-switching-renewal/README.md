# Hidden memory across switching renewal processes

[All papers](../../README.md) · [Renewal Theory and Stochastic Dynamics](../README.md) · **GTT-REN-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Bernoulli* | 08 of 12 · Response and memory studies | 8–16 person-weeks |

**Research programme** · Controlled renewal and hidden state

## Scope

Determine which controlled switches reveal dependence on a previous setting even when every fixed-setting experiment yields independent and identically distributed gaps.

## Proposed abstract

A renewal law measured at each constant setting can conceal a record of which setting was previously in use. We ask how many controlled transitions and timing probes identify the observable memory of the last setting, and how the answer changes when the hidden device retains longer histories. We will derive tests that distinguish a genuine reset from a transient effect of initialization.

## Research plan

Let the silent generator be $-A$, shared across settings. At setting $u$, take nonnegative report matrices $J_m^u=(J_m^u\mathbf1)\xi^u$ with $\xi^u$ a reset distribution. Require generator normalization and almost-sure reporting. Change setting immediately after a report. For a probe panel $g_a$, write $Y^r_{ia}=\mathbb E_i[g_a(T)]$ under destination $r$. The next probe row after $v\to r$ is $\xi^vY^r$.

- [ ] Check the two-state example with $h=(1+z)^{-1}$ and Laplace shift $(v-u)(h^2-h)$. At $v=0.8,u=0.25,z=1$ recover $-0.1375$. Compare a report-time switch to a switch at an arbitrary clock time.
- [ ] Characterize observational equivalence by the common null space of the destination panels. Specify when equality of a finite panel implies equality for all continuations. Construct a rank-deficient panel that misses a genuine difference.
- [ ] Minimize the set of source-destination trials required to resolve the classes under a known family. Give a lower bound using two models that agree on every tested switch. Distinguish learning the classes from recovering hidden coordinates.
- [ ] Remove the rank-one reset condition. Either derive a finite test depth under a dimension bound or give matched examples that defeat all one-switch tests. Include mark-dependent resets and a switch with a cost.
- [ ] For bounded Laplace probes derive confidence regions using independent episodes or justified mixing assumptions. Quantify sample size in terms of separation and conditioning. Release synthetic traces, randomized switch orders and exact reference predictions.

## What would justify a separate paper?

Require a controlled identifiability or minimal-design theorem that goes beyond the existing example. If a single passive two-gap argument settles the whole problem, incorporate the result into GTT-REN-001.

## Related papers

[GTT-REN-001](../REN-001-two-gap-renewal/) tests passive regeneration, [GTT-REN-003](../REN-003-reversible-lumpability/) handles reversible coarse observations and [GTT-OPR-001](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) studies closure under continuations.

[GTT-OPR-008](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) quantifies uncertainty after calibrating a controlled model. [GTT-REN-008](../REN-008-fast-environment-renewal/) examines how quickly reset history fades under a fixed mixing law. [GTT-OPR-006](../../OPR-operational-reconstruction/OPR-006-predictive-state-limits/) tests whether growing observation windows recover residual distinctions.

## Source passages

- [Research Note 42 · Part XVI · Theorem C2 and the two-state switch](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L9124-L9129)
- [Collective emergence V3 · Part D · Limits of passive fluctuation data](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1119-L1139)
