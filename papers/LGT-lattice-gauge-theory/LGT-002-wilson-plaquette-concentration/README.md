# Simultaneous Plaquette Concentration for Periodic and Stationary SU(3) Wilson Measures

[All papers](../../README.md) · [Lattice Gauge Theory and Renormalization](../README.md) · **GTT-LGT-002** · [Formerly GTT-013](../../../registry.json) · [Programme entry](../../../draft_notes/Publication_Programme.tex#L319-L324) · [Programme PDF, p. 10](../../../draft_notes/Publication_Programme.pdf#page=10)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Mathematical Physics, Analysis and Geometry* | 12 of 33 · Original programme | 6–12 person-weeks |

## Scope

Pass from exponential moments of specified Wilson plaquettes to the probability of a connected cluster of atypical plaquettes. Retain the distinction between periodic time and stationary time at fixed spatial volume.

## Proposed abstract

A local large deviation estimate does not by itself control a connected region of atypical plaquettes. We study exponential moments for families of plaquettes under periodic $\mathrm{SU}(3)$ Wilson measures and their stationary-time limits at fixed spatial volume. The proposed bounds use an exponent $\beta/2$ within one orientation and $\beta/12$ across orientations. We ask how these estimates interact with the number of connected sets and whether they yield a uniform tail for the size of a bad cluster, strong enough to bound its contribution to a specified observable.

## Research plan

The Yang–Mills manuscript supplies separate moment estimates within one orientation and across orientations. An observable estimate needs additional control of how many connected sets can occur.

- [ ] Check the directional trace inequalities and the extent restriction $\log\beta\leq m$ before taking the stationary limit.
- [ ] Choose a defect threshold and an adjacency rule. Balance the exponential penalty against the count of connected plaquette sets meeting a fixed site.
- [ ] Use the resulting tail to bound the contribution to a named observable. State which constants remain uniform in the spatial sizes.

## Related papers

[GTT-LGT-001](../LGT-001-su3-covariance/) treats group-valued spins. Here the basic variables are link holonomies. A cluster bound may help isolate large fields for [GTT-LGT-003](../LGT-003-gauge-block-averages/) and [GTT-SPC-003](../../SPC-spectral-theory/SPC-003-growing-torus-spectra/), subject to a separate comparison of measures.

## Source passages

### [Renewal Yang–Mills Theory · V19](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex)

- [A pressure bound with a temporal boundary term](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L7786-L7793) · `prop:SU3-rect-pressure`
- [Uniform local moments in periodic and stationary time](../../../draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex#L7819-L7835) · `thm:SU3-simultaneous`
