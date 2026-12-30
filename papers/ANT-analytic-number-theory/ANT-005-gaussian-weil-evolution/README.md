# Gaussian evolution and positivity thresholds of Weil forms

[All papers](../../README.md) · [Analytic Number Theory and Spectral Methods](../README.md) · **GTT-ANT-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Number Theory* | *Journal of Mathematical Analysis and Applications* | 12–24+ person-weeks |

**Research programme** · Heat evolution of the explicit formula

## Scope

How much Gaussian smoothing is needed before the completed Weil form becomes nonnegative for every compactly supported test? Investigate the disappearance of its last negative intervals and the accuracy required to detect them.

## Proposed abstract

Gaussian averaging converts a signed quadratic form into a scalar heat equation whose coefficients are accessible from prime powers and the archimedean factor. We will study the onset of positivity, the order of contact at the threshold and the decay of negative mass. The objective is to quantify these phenomena in terms of the conductor and the local geometry of the symbol. Finite interpolation tests for the completed logarithmic derivative provide an independent check on what a finite computation can exclude.

## Evolution and threshold

Fix a primitive nonprincipal character $\chi$ of conductor $f$ and parity $\kappa$. Let $H_t$ be the centered Gaussian density of variance $2t$, $\psi$ the digamma function and $a_\chi(\xi)=\log(f/\pi)+\Re\psi((1/2+\kappa+i\xi)/2)$. Study, for $t>0$,

$$
m_{\chi,t}(\xi)=(H_t*a_\chi)(\xi)
-2\Re\sum_{n\ge2}\frac{\Lambda(n)\chi(n)}{\sqrt n}
 e^{-t(\log n)^2+i\xi\log n}.
$$

The proposed threshold is $\vartheta_\chi=\inf\{t>0:\inf_\xi m_{\chi,t}(\xi)\ge0\}$. Reconstruct the claim that $\vartheta_\chi=0$ is equivalent to GRH for this character. A new theorem needs quantitative information beyond that equivalence. Distinguish smoothing the Weil form from deforming the zeros of a completed function.

## Research plan

1. **Recover the scalar form.** Check the Fourier sign on complex tests, prove convergence of differentiated series for $t\ge t_0>0$, and justify positivity testing by increasingly long modulated packets. Prove $\partial_t m=\partial_\xi^2m$ and the semigroup identity.
2. **Control the search region.** Combine an explicit digamma bound with a majorant for the damped prime-power series. Derive a computable frequency cutoff on each closed positive time interval and prove eventual positivity. Track the dependence on $f$, parity and the lower time endpoint.
3. **Classify contacts.** At a hypothetical positive threshold derive the local rescaling near a zero of order $2r$. For an isolated quadratic contact with $a=\partial_\xi^2 m>0$, test the predictions that the negative width at time $\vartheta_\chi-h$ is asymptotic to $2\sqrt{2h}$ and that its negative mass is asymptotic to $4\sqrt{2}a h^{3/2}/3$. Derive error terms and handle simultaneous and degenerate contacts.
4. **Certify the numerics.** Separate the discarded prime powers, truncation of the gamma convolution, frequency mesh and rounding errors. Use interval bounds for derivatives between mesh points. Reuse the characters of ANT-003 while reporting support and heat time independently.
5. **Audit what finite observations imply.** For $\mathfrak L_\chi$ completed, form Pick matrices of $(\mathfrak L'_\chi/\mathfrak L_\chi)(1/2-iz)$ in $\Im z>1/2$. Compare finite jets with exhaustive sampling. A rational perturbation with a hidden pole tests general continuation and need not correspond to a Dirichlet function.

## Checks and publication decision

Test the entire pipeline on the synthetic heat solution $1-b e^{-t}\cos\xi$ with $b>1$ over one period. The threshold is $\log b$ and the contact curvature is one. Use that known answer to assess sensitivity to mesh spacing and truncation. A synthetic positive threshold says nothing about the zeros of a character.

Compare the test-function class with classical Weil criteria and [compact-window certification](https://arxiv.org/abs/2608.24827). Seek a conductor-dependent bound with a certified computation or a quantitative theorem relating contact geometry to detectability. If only the positivity equivalence and standard heat identities survive, combine them with ANT-003. A positive answer at any fixed smoothing time leaves the limit $t\downarrow0$ open.

## Reproducible first check

Test the smoothing sign and the predicted exponents of the negative width and mass on a periodic example. See [check_contact.py](verification/check_contact.py). Run from this directory with Python 3 and SymPy, with assertions enabled.

```sh
python3 verification/check_contact.py
```

## Related papers

- [GTT-ANT-003 · Certified Weil positivity for Dirichlet L-functions](../../ANT-analytic-number-theory/ANT-003-dirichlet-weil-positivity/)
- [GTT-OPR-008 · Robust Certification of Predictive Dynamics from Finite Calibration Data](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/)
- [GTT-ANT-004 · The cost of positive spectral interpolation](../../ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/)

## Source passages

Working draft `GRH_affine_integrated_V2.tex`, lines 9038–9530. Search by LaTeX label if line numbers change.

- `thm:gauss-scalar-symbol`
- `thm:gauss-threshold`
- `prop:gauss-contact`
- `obs:pick-hidden-pole`
- `thm:pick-exhaustive`

## Release history

Research plan only. No manuscript or reviewed version has been released.
