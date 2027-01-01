# Predictive Screens and Reconstruction of Quantum Information

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-007** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* |

## Scope

A predictive screen is a fixed channel through which a successor must answer later questions. When does passing those tests certify recovery of a logical code, including entanglement with an inaccessible reference? Separate one decision, all allowed continuations, one observable algebra and the whole code. Require a common decoder for each claimed guarantee.

## Proposed abstract

A device can deliver a perfect classical record while losing the entire phase of a qubit. This ambiguity can survive inspection of **all** discarded matter together. We will characterize the range of compatible channels when the replacement stock is fixed, then ask which changes of stock or late tests on spent material certify coherent transfer. The quantitative target is a bound on worst-case recovery error with explicit dependence on code dimension, the conditioning of the tests and experimental error. We seek matching failure examples when a test direction is missing.

## Three experiments that separate the claims

**A question asked after replacement.** Store two independently variable bits. Permit fresh updates that toggle either bit. Ask for the first bit, the second or their parity only after retirement. For zero error, one fixed question about the first bit needs two classical states. The whole menu needs four. A third independent mark inspected only at intake gives eight possible original records but creates no extra future task. For uniform files and questions without updates, check the success frontier $1/2,3/4,5/6,1$ for one through four records. Test explicitly whether the compressed record can still be updated.

**One gate, one stock.** A unitary acts on an old qubit and independent finite stock $b$ including a successor qubit. Require perfect discrimination of the two basis inputs on the successor and identical joint exhaust states on those inputs. No key, original carrier or reference is available for that decision. In a fixed output basis, test the sharp claim that the channel fixes populations and sends $\rho_{01}\mapsto\gamma\rho_{01}$ with

$$
\max(0,2p_{\max}-1)\le |\gamma|\le 1,\qquad p_{\max}=\lambda_{\max}(b).
$$

Derive the lower bound from the controlled relative unitary on the stock and construct all intermediate magnitudes. With a fair mixed stock bit, compare a swap with a controlled phase followed by a swap. The exhaust alone is constant even on coherent inputs. The dephasing case leaves phase information in correlations. A Bell input then gives half-diamond recovery error at least $1/2$ against any decoder acting only on the successor.

**One gate, several inspections.** Keep the gate fixed. First require input independence of the entire spent block for spanning stock changes and a spanning input panel. In the unitary setting test the sharper criterion of two stock preparations whose joint commutant consists only of scalars. State the structural assumptions excluding hidden factors before extending the result to several species. Compare exact factorization with a noisy test using opposite Pauli preparations at each stock site. Count the cost of the joint read separately.

For an operational alternative, use a centered qubit and $k$ centered stock qubits. On separate inspection trials encode two fair signs on stock site $i$, then give the spent block a random late request for one sign. Include all missed deadlines in success $p_i$. Reproduce the proposed bound for the Bloch matrix $R$ of the original service,

$$
1-\det R\le\sum_{i=1}^k\left[2-4(2p_i-1)_+^2\right].
$$

Derive a uniform decoder guarantee or identify what further calibration it requires. A volume bound alone does not specify the recovery rotation. Compare [GTT-QIN-009](../QIN-009-retirement-capacity/), which optimizes over possible contacts.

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

Derive a uniform recovery guarantee from restricted predictive tests or construct a quantitative family that rules out such a guarantee despite increasingly accurate records. If the result reduces to single-state recovery, retain the examples as controls for [GTT-QIN-006](../QIN-006-hidden-renewal-instruments/).

## Related papers and prior work

Compare [universal recovery and approximate sufficiency](https://arxiv.org/abs/1509.07127) and [near-optimal quantum error correction](https://arxiv.org/abs/0907.5391). [GTT-QIN-003](../QIN-003-heralded-source-tests/) certifies a heralded operation. [GTT-QIN-005](../QIN-005-sequential-quantum-memory/) studies sequential memory costs. [GTT-MEM-004](../../MEM-collective-memory/MEM-004-changing-reference-frames/) follows a record across frame changes.

## Source passages

Foundations F828–F834, especially equations 1401, 1404 and 1407–1408. Recheck the restrictions on independent stock, joint exhaust inspections and access to an idle reference for each test.

A. Pélissier, *Bridge Geometry from Renewal Memory*, lines 1008–1144 (`prop:trichotomy` and `thm:transition`) and 1883–1902 (`thm:reconstruction`). Compare *Renewal Records and Apparent Wavefunction Collapse*, lines 226–303 and 343–398. A moment-design condition controls ensemble averages and needs a separate argument for access to particular measurements.

A. Pélissier, `0-Upstream-ATMP/notes.tex`, lines 21387–21475 (parallel extension, Choi fibres and `prop:v42-rebit-strict-completion`). Compare [Hardy and Wootters on real-vector-space theory](https://arxiv.org/abs/1005.4870). The counterexample motivates the quantitative recovery criterion.
