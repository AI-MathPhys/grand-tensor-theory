# Spontaneous Reference-Frame Formation in Unlabelled Quantum Matter

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-004** · [Formerly GTT-037](../../../registry.json) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *New Journal of Physics* | 04 of 10 · Upstream studies | 14–28+ person-weeks |

**Research programme** · III-II

## Scope

Ask whether a local device can acquire a shared orientation from its own matter and pass that orientation to a replacement. Distinguish agreement between neighbors, orientation relative to an external frame and a choice of time direction.

## Proposed abstract

Two neighboring devices may agree on an ordering of their arms even when the distribution of the entire system is invariant under reflection. We seek a local physical procedure that creates such agreement, retains it through a change of material support and uses it on an independent input. The observables are the density of usable references, the delay needed to acquire one and the error accumulated in transferring it. We compare information present in the geometry with information that a local interaction can actually read.

## Research plan

The finite-reference bounds in V158 take a directional resource as given. Begin here with random neighborhoods, indistinguishable components and no externally supplied arm labels. A fixed graph allows changes in the material that carries a frame while its edges remain fixed.

- [ ] Freeze a law on rooted hosts, initial occupations and observation radii before choosing a frame. Enumerate all roots on small hosts. Carry ambiguous, inactive and disconnected cases into the denominator.
- [ ] Compute exchanges preserving each rooted neighborhood. Bound the frequency of indistinguishable arms as a function of radius. Where the graph is asymmetric, bound the time needed for the distinguishing signal to reach the port.
- [ ] Rank arms by local return moments as a benchmark. Then replace the ranking calculation by scattering into a finite pointer and a second region that reads it. Measure the disturbance to a load entangled with a distant spectator.
- [ ] Blind the procedure to vertex indices. Test relabelled and reflected copies, reversed currents and loss of the phase reference. Report relative agreement when the absolute sign averages to zero.
- [ ] Transfer the pointer to disjoint material twice. Remove access to the original support, close a loop and compare the transported operation with the original in a common physical frame.
- [ ] Bound the density of simultaneously usable references at a fixed deadline, or prove a radius–delay obstruction for a specified class of local rules. Include a slower, wider receiver as a challenge.

## Related papers

The reference state is supplied in [GTT-CTL-001](../CTL-001-finite-charge-references/). Use the obstruction in [GTT-CTL-003](../CTL-003-symmetry-accessibility/) as a minimum performance test and the sampled geometries of [GTT-ORG-003](../../ORG-self-organization/ORG-003-quantum-module-assembly/) as a second population.

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Overview · Directional control on repeated uses](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1104-L1113) · `gt155m:uses`
- [Overview · Orientation under repair and assembly](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1727-L1737) · `colreg:orientation`
- [Theorem 6.62 · Exact recovery capacity of a finite charge reference](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L16798-L16829) · `thm:gt113-reference-capacity`
