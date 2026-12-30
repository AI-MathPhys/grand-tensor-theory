# The hierarchy of temporal interaction order

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-002** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* | 05 of 12 · Response and memory studies | 16–32+ person-weeks |

**Research programme** · Collective emergence and identifiability

## Scope

Find the lowest observation order that determines a collective response when microscopic generators obey explicit locality and rate constraints.

## Proposed abstract

A complete recording of a small group can conceal a current that changes the onset of order. The existing construction specifies such a current for a particular family of generators. We ask when a bounded perturbation hidden from low-order observations can move a macroscopic threshold by an amount that survives increasing system size. A quantitative converse would say which measurements rule out such a shift.

## Research plan

On a finite product space, fix a stationary law, symmetric conductances, a bound $b$ on the number of coordinates changed in one jump and a bound on the rate per site. Compare two observation models separately. One reports projected rates conditional on the full state. The other reports stationary coordinate-path laws on windows of length $T$. Define discrepancy as the maximum total variation distance over groups of at most $k$ coordinates in the latter model.

- [ ] Reproduce the support argument in the minimum-order theorem. Check exactly which conditioning is used. Test the implication from projected rates to path laws and the converse before using either.
- [ ] Build a basis of invisible skew-adjoint perturbations for small binary blocks. Enforce positivity and the same conductances. Record dimensions and explicit witnesses as $k$ and $b$ change.
- [ ] Choose one field, susceptibility and neutral crossing in advance. Derive the leading threshold shift with explicit dependence on the spectral gap and crossing slope. Track the normalization as blocks are replicated.
- [ ] Under observation error $\varepsilon$, bound the maximal response discrepancy or produce a sequence with vanishing discrepancy and a finite shift. Vary the window length and exclude growth of the microscopic rate budget.
- [ ] Use independent path simulations and exact generator exponentials on the same small cases. Include a reversible control and a case in which a hidden current has zero projection on the measured mode.

## What would justify a separate paper?

Require a robust lower bound with a matching converse under named assumptions, or a theorem showing which locality condition rules out a macroscopic difference. Keep the original exact construction in the source manuscript.

## Related papers

Compare passive sampling in [GTT-REN-003](../../REN-renewal-dynamics/REN-003-reversible-lumpability/) with the explicit intervention families of [GTT-OPR-004](../OPR-004-shared-event-identification/). The order here counts observed constituents. [GTT-OPR-003](../OPR-003-noncommutative-response/) instead counts events in subsequences.

[GTT-OPR-007](../OPR-007-observation-renormalization/) studies how missed observations mix native lag distributions. Its comparison keeps the physical interaction law fixed.

## Source passages

- [Collective emergence V3 · Part A · Observation model](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L653-L697)
- [Collective emergence V3 · Minimum interaction order and sharpness](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L772-L800)
- [Collective emergence V3 · Response at the first unobserved order](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1061-L1079)
- [Collective emergence V3 · Hidden delays of prescribed order](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2399-L2406)
