# Spontaneous Reference-Frame Formation in Unlabelled Quantum Matter

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-004** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *New Journal of Physics* | 04 of 10 · Upstream studies | 14–28+ person-weeks |

**Research programme** · III-II

## Scope

Distinguish supplying an orientation, transporting it and recovering its meaning at a new reader. Ask whether a local device can acquire a shared orientation from its own matter and pass that orientation to a replacement. Distinguish agreement between neighbors, orientation relative to an external frame and a choice of time direction.

## Proposed abstract

Two neighboring devices may agree on an ordering of their arms even when the distribution of the entire system is invariant under reflection. We seek a local physical procedure that creates such agreement, retains it through a change of material support and uses it on an independent input. The observables are the density of usable references, the delay needed to acquire one and the error accumulated in transferring it. We compare information present in the geometry with information that a local interaction can actually read. A sequence of blind tests will identify which component first carries a usable sign and whether independent material can recover it after the original pointer leaves.

## Research plan

The finite-reference bounds in V158 take a directional resource as given. Begin here with random neighborhoods, indistinguishable components and no externally supplied arm labels. A fixed graph allows changes in the material that carries a frame while its edges remain fixed.

- [ ] Freeze a law on rooted hosts, initial occupations and observation radii before choosing a frame. Enumerate all roots on small hosts. Carry ambiguous, inactive and disconnected cases into the denominator.
- [ ] Compute exchanges preserving each rooted neighborhood. Bound the frequency of indistinguishable arms as a function of radius. Where the graph is asymmetric, bound the time needed for the distinguishing signal to reach the port.
- [ ] Rank arms by local return moments as a benchmark. Then replace the ranking calculation by scattering into a finite pointer and a second region that reads it. Measure the disturbance to a load entangled with a distant spectator.
- [ ] Blind the procedure to vertex indices. Test relabelled and reflected copies, reversed currents and loss of the phase reference. Report relative agreement when the absolute sign averages to zero.
- [ ] Transfer the pointer to disjoint material twice. Remove access to the original support, close a loop and compare the transported operation with the original in a common physical frame.
- [ ] Bound the density of simultaneously usable references at a fixed deadline, or prove a radius–delay obstruction for a specified class of local rules. Include a slower, wider receiver as a challenge.

### Separate formation, transmission and recovery

Freeze one population of rooted hosts. Randomize a global reflection independently of every experimental choice. Keep hidden labels for evaluation only. Use the same resource budget and deadline across the following comparisons.

| Experiment | Permitted resource | Observable and control |
| --- | --- | --- |
| Supplied orientation | Calibrated pointer at the first arm | Reverse the supplied sign and measure conditional agreement. Remove the pointer to test whether the geometry itself reveals the answer. |
| Transmission | One initial pointer, fresh disjoint carriers and no copy retained at the destination | Compare sign errors after one, two and three handoffs. Blind the receiver to site names, strip ordering and transmission dates. Repeat with independent rail reflections. |
| Recovery | Arriving material and the declared local reader | Compare an unrestricted reader with a real reader of bounded range. Trace out position, restore packet current, then add an independent reference qubit in separate trials. |
| Spontaneous formation | Unlabelled initial matter and the frozen local law | Demand a usable relation between two independently tested arms, then a successful task on a fresh client after both original supports are removed. Count ties and missing arms. |

- [ ] For every host report readiness, paired agreement, external sign accuracy and success of the independent task. Keep joint probabilities as well as conditional rates. Under reflection invariance prove when absolute accuracy is exactly one half while relative agreement can exceed chance.
- [ ] Localize failure by intervening at one interface per trial. Insert an ideal pointer, then an ideal transfer, then a calibrated reader. Keep every unrepaired component fixed. Scramble the pointer independently of geometry and check that useful agreement disappears. Test the return around a loop for accumulated orientation errors.
- [ ] Charge the first common ordering, the phase standard and any feedback that aligns the arms. Require a positive lower bound on the density of successful unsupplied trials at fixed deadline, or state the symmetry or propagation obstruction and the minimal added resource tested.

## Scope and non-overlap

[GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/) supplies an aligned writer and studies the width needed to transmit its bit. [GTT-CTL-005](../CTL-005-direction-discrimination/) starts with conjugate standards and a moving packet. Here both are calibration controls. Only the unsupplied trial can establish formation. [GTT-MEM-004](../../MEM-collective-memory/MEM-004-changing-reference-frames/) concerns preservation when the frame itself changes.

## Related papers

The reference state is supplied in [GTT-CTL-001](../CTL-001-finite-charge-references/). Use the obstruction in [GTT-CTL-003](../CTL-003-symmetry-accessibility/) as a minimum performance test and the sampled geometries of [GTT-ORG-003](../../ORG-self-organization/ORG-003-quantum-module-assembly/) as a second population.

## Cross-project validation

For a spontaneous-frame claim, compare transport and readout against the independent controls in [GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/) and [GTT-CTL-005](../CTL-005-direction-discrimination/). Distinguish a supplied pointer, transmission of that pointer, and recovery of a relation formed locally. Keep old clients, their references and failure records through replacement; report the event law, accessible frame and resource cost separately.

## Source passages

### Working notes for the proposed tests

- `GT_III_Origins_V100_f3.tex`, III.1002a–d for the orientation convention and charged replication, III.1003–1003f for a prepared transfer with an alternative reader.
- `GT_I_Realization_V087.tex`, I.1134–1138 for the distinction between an external standard and an accessible packet current.

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Overview · Directional control on repeated uses](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1104-L1113) · `gt155m:uses`
- [Overview · Orientation under repair and assembly](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1727-L1737) · `colreg:orientation`
- [Theorem 6.62 · Exact recovery capacity of a finite charge reference](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L16798-L16829) · `thm:gt113-reference-capacity`
