# Predictive Screens and Reconstruction of Quantum Information

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* | **In reserve** · [Renewal studies](../../README.md#renewal-studies) | 16–32+ person-weeks |

> **In reserve.** Obtain a uniform recovery bound or an impossibility result for a fixed predictive screen.

## Scope

A predictive screen is a specified compression channel through which an observer tries to reproduce future measurements. When can the same screen preserve entanglement with an inaccessible reference? Separate recovery of one known state, an observable algebra and an entire code.

## Proposed abstract

Two pairs of systems can have identical classical correlations while retaining very different amounts of coherent information. We will characterize the measured families for which a finite predictive error implies a uniform quantum recovery guarantee. We seek a dimension-sensitive upper bound with a converse family, and a criterion for choosing among screens of the same size. Any interpretation involving spacetime connectivity requires additional geometric assumptions.

## Corrected controls

Consider two independent value bits $v_L,v_R$ and correlated sheet bits $s_L,s_R$ on a 16-point space. Use the normalized law

$$
p(s_L,v_L,s_R,v_R)=
\frac{1+m(-1)^{s_L+s_R}}{16},\qquad -1\le m\le1.
$$

The draft's denominator eight gives mass two. With the correction, both marginals are uniform, the sheet correlation is $m$, and mutual information in nats is $[(1+m)\log(1+m)+(1-m)\log(1-m)]/2$ with $0\log0=0$. Interchanging the roles of sheet and value preserves the information and removes the sheet correlation. The cusp in $|m|$ comes from taking an absolute value. This finite classical example by itself gives no entanglement or thermodynamic transition.

For a quantum comparison let $\mathcal E$ encode a logical code, $\mathcal N$ compress it and $\mathcal R$ decode to the logical system. The target error is

$$
\epsilon_{\rm code}=\tfrac12\inf_{\mathcal R}
\|\mathcal R\mathcal N\mathcal E-\mathrm{id}_{\rm code}\|_\diamond .
$$

A constant channel can always prepare one known state. A relative-entropy defect must specify the reference state or ensemble, support assumptions, logarithm base and a recovery map common to the inputs. For root fidelity $F\ge e^{-s/2}$, use half trace distance $D\le\sqrt{1-F^2}\le\sqrt{1-e^{-s}}$. The weaker full-norm bound $2\sqrt{1-e^{-s}}$ follows directly. A sharper constant needs a separate argument.

## Does predictive equivalence survive adding a reference?

Fix the class of systems, the allowed sequential experiments and the joint operations available when a reference bypasses the screen. Compare two equivalence relations on processes. The first identifies processes with identical sequential input–output statistics. The second requires equality under every admissible parallel extension by an identity process. State exactly which faithful state–process correspondence and spanning assumptions would turn equality of the relations into local tomography.

In real quantum theory let $J$ be the real two-dimensional skew rotation with $J_{12}=-1$, $J_{21}=1$ and zero diagonal. The real symmetric states

$$
\rho_\pm=(I_4\pm J\otimes J)/4
$$

have maximally mixed marginals. Every product of real symmetric effects has the same expectation on them, since $\mathrm{tr}(AJ)=0$ for symmetric $A$. The joint projector $(I_4+J\otimes J)/2$ distinguishes them perfectly. With normalized Choi conventions these states define process examples. In complex quantum theory the local Hermitian direction $iJ$ is available to a complete measurement panel. Restricting the panel in a complex experiment must be an explicit assumption.

## Research plan

- [ ] Fix a finite family of preparations, allowed future instruments, a horizon and a dimension budget. Define predictive error by the largest total variation distance of their output laws under one decoder. Compare a commutative record algebra with a quantum memory of equal Hilbert-space dimension.
- [ ] Build an obstruction from the identity and full dephasing in the record basis. They agree on all classical preparations there. A Bell pair detects the loss of coherence. Prove a lower bound against every decoder using separability of the output across the reference cut.
- [ ] Augment the observations by coherent probes and a reference. Express a tomographically complete panel as a frame on the logical matrix space. Bound the diamond error using the dual frame, logical dimension and uniform test error. Prove a lower bound when one operator direction is omitted.
- [ ] Compare the resulting certificate with a rotated Petz decoder and optimal recovery by a finite-dimensional semidefinite programme. Track whether the same recovery works for all code states and all allowed observation times. Include a full-rank perturbation of the dephased control.
- [ ] Optimize over a finite candidate family of screens. Reserve independent data for selection or use simultaneous confidence regions. Test whether a screen that predicts one-step records fails on a two-step intervention. State conditions for uniformity as the horizon grows.

- [ ] Give the channels and the full real ancillary experiment corresponding to the two states. Verify trace preservation and prove equality for admissible single-system sequential contexts. Identify which memory wires would already constitute a parallel reference.
- [ ] Define a stable equivalence by testing the same pair after extension. Prove compatibility with the allowed sequential and parallel compositions. State which assumption is used in each direction of the proposed connection to local tomography.
- [ ] Quantify the separation after adding equal white noise to both Choi states. Compare a restricted complex panel, a complete complex panel and one joint reference measurement. Bound the change in recovery error when converting panel accuracy to reference-assisted accuracy with a fixed decoder.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Checks the corrected classical probabilities and one pair of quantum outputs. Optimal decoding, complete positivity constraints on alternative screens and uniform recovery remain research questions.

[Instructions and output](verification/README.md#archive-example) · [Python calculation](verification/archive_check.py)

The additional check tests positivity, a normalized Choi marginal, nine spanning real product effects and one separating joint projector. These finite examples do not settle the general reconstruction criterion.

## What would justify a separate paper?

Promote only if restricted predictive tests give a new uniform recovery guarantee, or if a quantitative family rules one out despite increasingly accurate records. If the result reduces to single-state recovery, retain the examples as controls for [GTT-QIN-006](../QIN-006-hidden-renewal-instruments/).

## Related papers and prior work

Compare [universal recovery and approximate sufficiency](https://arxiv.org/abs/1509.07127) and [near-optimal quantum error correction](https://arxiv.org/abs/0907.5391). [GTT-QIN-003](../QIN-003-heralded-source-tests/) certifies a heralded operation. [GTT-QIN-005](../QIN-005-sequential-quantum-memory/) studies sequential memory costs. [GTT-MEM-004](../../MEM-collective-memory/MEM-004-changing-reference-frames/) follows a record across frame changes.

## Source passages

A. Pélissier, *Bridge Geometry from Renewal Memory*, lines 1008–1144 (`prop:trichotomy` and `thm:transition`) and 1883–1902 (`thm:reconstruction`). Compare *Renewal Records and Apparent Wavefunction Collapse*, lines 226–303 and 343–398. A moment-design condition controls ensemble averages and needs a separate argument for access to particular measurements.

A. Pélissier, `0-Upstream-ATMP/notes.tex`, lines 21387–21475 (parallel extension, Choi fibres and `prop:v42-rebit-strict-completion`). Compare [Hardy and Wootters on real-vector-space theory](https://arxiv.org/abs/1005.4870). The counterexample motivates the quantitative reserve criterion.

## Release history

Research proposal held in reserve with a preliminary calculation. The source passages refer to working notes by A. Pélissier. No standalone manuscript or review has been released.
