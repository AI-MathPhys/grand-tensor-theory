# When Two Energy Levels Fail to Identify an Interacting Flux Tube

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-011** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review D* |

**First objective.** Find a symmetry-resolved measurement that distinguishes an interacting confining string from independent modes with the same first two energies through order $R^{-3}$.

## Scope

For two static sources separated by $R$, compare the long-strip spectrum of an effective string with a stable Gaussian model that has hidden local oscillators. The string tension, endpoints and transverse field content are specified inputs. The Gaussian model treats space and time differently at finite momentum. It is a control for what the spectrum can identify when Lorentz symmetry has yet to be established independently. The physical question concerns flux tubes in gauge theory. A fundamental string interpretation would require additional evidence.

## Proposed abstract

The ground energy and first excitation of a long flux tube are natural probes of its internal dynamics. We ask how much of the interaction between transverse modes these measurements can establish. Integrating out a gapped oscillator changes the dispersion of a free transverse field and its finite-length vacuum energy in a correlated way. In four spacetime dimensions the resulting coefficients can match both open Nambu–Goto energies through cubic order in inverse length. We investigate where that agreement ends and identify a second energy difference that cancels the tension and endpoint offset. A practical test must resolve two quanta of the lowest harmonic separately from one quantum of the next harmonic.

## Matched spectra

Let $d=D-2$ be the number of transverse components, $\tau>0$ the tension and $\mu$ an endpoint offset. Use the open Arvis benchmark

$$
E_N^A=\mu+\tau R\sqrt{1+\frac{2\pi}{\tau R^2}(N-d/24)}.
$$

In the Gaussian control, the Euclidean kernel for momentum $p$ and frequency $\omega$ is $p^2+F(\omega^2)$ with $F(s)=(1-\lambda)s+\lambda m^2s/(s+m^2)$, $0<\lambda<1$ and $m>0$. Put $a=\lambda/m^2$. Matching the cubic ground term requires $a=5d/(12\pi\tau)$. Matching the first gap at this order requires $a=(1-d/12)/(\pi\tau)$. Their coincidence at $d=2$ depends on this model class and this benchmark.

Let $E_{11}$ denote two quanta of the lowest spatial harmonic, identified by symmetry and overlap. For the interaction observable

$$
\mathcal I(R)=E_{11}-2E_1+E_0
$$

additive Gaussian modes give zero exactly. The Arvis expansion gives $-\pi^2/(\tau R^3)+O(R^{-5})$. A significant nonzero value can exclude independent modes under the stated assignment. Other interactions may also produce it.

## Research plan

- [ ] Regulate the local oscillator count on a spatial lattice. Derive the bulk and endpoint subtractions and control the continuum and long-strip limits.
- [ ] Extend matching to a finite positive mixture of gapped oscillators. Establish the first order at which the joint match must fail.
- [ ] Resolve the two-quantum and second-harmonic channels using a matrix of static-source correlators. Check mixing, crossings and missing overlaps before assigning levels.
- [ ] Carry correlated fit errors into the second energy difference. Allow boundary corrections at $R^{-4}$ and test stability across lattice spacings and fit windows.
- [ ] Compare with a Lorentz-invariant free control and with interactions beyond the Arvis benchmark. State the weakest observation that excludes each model.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The pilot compares the unexpanded Gaussian determinant and light frequency with the benchmark at five lengths. It uses synthetic inputs. The [derivation](research-archive/README.md) gives the matching coefficients and the predicted residuals.

## What would justify a separate paper?

A robust exclusion test for a class of hidden-mode models, supported by a controlled error analysis or resolved flux-tube data, would justify a paper. A numerical fit to the first two levels alone would leave the ambiguity intact.

## Related papers and prior work

Start with J. F. Arvis, *The exact quark–antiquark potential in Nambu string theory*, Physics Letters B **127**, 106 (1983). Compare [string excitation energies](https://arxiv.org/abs/hep-th/0406205), [boundary corrections for open strings](https://arxiv.org/abs/1008.2636), [nonlinear Lorentz invariance](https://arxiv.org/abs/1111.5758), [dispersion and Casimir energy](https://arxiv.org/abs/gr-qc/0504076) and [resolved open flux-tube spectra](https://arxiv.org/abs/2411.07412).

## Cross-project validation

[GTT-SPC-005](../../SPC-spectral-theory/SPC-005-certified-transfer-spectra/) addresses errors in spectral truncation and [GTT-LGT-006](../../LGT-lattice-gauge-theory/LGT-006-plaquette-memory/) studies modes invisible to a particular response. Test whether the same two-quantum branch survives changes in cutoff and choice of source. [GTT-GEO-015](../../GEO-emergent-geometry/GEO-015-worldsheet-clocks/) studies the independent question of cycle exchange on a closed torus.

## Source passages

A. Pélissier, *Renewal Grand Tensor Monograph*, [elimination and memory](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L130615-L130655), [matrix interface gluing](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L213957-L213985) and [the separate evidence needed for confinement](https://github.com/AI-MathPhys/grand-tensor-theory/blob/16b0af5b9679e8f715c7f0c3ecbef4df8d3adfcb/draft_notes/Grand_Tensor_Monograph_V158.tex#L184732-L184742). The proposed strip model supplies a comparison spectrum independently of the gauge-theory dynamics.
