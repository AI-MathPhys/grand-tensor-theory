# Propagation of Curvature Compactness in Forced Lattice Gauge Evolutions

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-002** · [Formerly GTT-011](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L465-L470) · [Programme PDF, p. 20](../../../draft_notes/Publication_Programme.pdf#page=20)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Annales Henri Poincaré* | 31 of 33 · Original programme | 18–36+ person-weeks |

## Scope

Derive strong compactness of forced lattice curvature from initial fields and accumulated forcing. Test the commuting criterion on a genuinely noncommuting family.

## Proposed abstract

Bounded lattice curvature energy can coexist with oscillations that survive in the quadratic stress. For forced periodic Maxwell or Cartan evolution under a uniform stability condition, the proposed criterion for compactness in $C([0,T],L^2)$ is the disappearance of high-frequency tails in both the initial fields and the accumulated propagated forcing. The latter quantity allows cancellation over time. We ask whether the criterion extends to noncommuting gauge fields through uniform control of the commutator between propagation and a covariant frequency cutoff.

## Research plan

The Standard Model–Einstein manuscript treats stable periodic Cartan evolution and gives a bounded-energy wave with a stress defect. V158 also identifies a weak limit under additional connection hypotheses. The proposed extension needs uniform strong control.

- [ ] Reproduce the commuting criterion and the null-wave counterexample. Preserve cancellation in the propagated sum of the forcing.
- [ ] Specify the gauge, transport and interpolation for a noncommuting family. Bound the commutator of propagation with a covariant frequency cutoff uniformly in mesh size.
- [ ] Verify the resulting source condition on actual data and show how it removes the quadratic stress defect. Delimit the theorem if the commutator estimate fails.

## Related papers

[Preprint L](../GEO-008-emergent-spacetime/) controls curvature energy and [preprint V](../GEO-010-variational-closure-einstein-sm/) already detects a stress defect. The new task is to derive compactness from the initial data and sources. [GTT-GEO-006](../GEO-006-gauge-stabilizers/) treats a different loss of control at the constraint stage.

## Source passages

### [Renewal Standard Model–Einstein Continuum Emergence · V17](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex)

- [A bounded exact gauge wave with nonzero stress defect](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L19628-L19647) · `prop:classical-null-wave`
- [Positive phase energy and accumulated forcing](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L19844-L19871) · `ccint:lem:cartan-phase-energy`
- [Exact causal compactness criterion](../../../draft_notes/SM_Einstein_Continuum_Monograph_V17.tex#L19907-L19928) · `ccint:thm:causal-compactness`

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Theorem 16.624 · A source-resolved curvature compactness criterion](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L168942-L168964) (p. 2067) · `thm:GT-source-resolved-curvature-compactness`
