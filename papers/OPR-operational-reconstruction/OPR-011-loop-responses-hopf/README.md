# Identical Linear Loop Responses Can Hide Opposite Hopf Bifurcations

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-011** · [Self-Organization](../../ORG-self-organization/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🔵 In progress · [Exploration cycle 1](research-archive/exploration_notes_cycle_0001.tex) | *Physical Review E* |

**First objective.** Determine which local amplitude measurements tell us whether stable small oscillations appear when a feedback network loses stability.

## Scope

Suppose an observer knows the product of the linear transfer functions along every labelled closed walk, at every frequency. The observer knows the local saturation law but cannot measure individual links. Which predictions about the onset of oscillations follow from these data? How much more can the observer learn by comparing the amplitudes at two sites?

## Proposed abstract

When a signal returns to its starting point, its total attenuation records little about where the attenuation took place. That distinction matters if the signal passes through a saturating response at each site. We construct two networks with identical linear responses around every closed walk, identical linear stability spectra and the same first oscillatory instability. In one network a stable small periodic orbit appears above the threshold. In the other, the nearby periodic orbit is unstable and lies below the threshold. A single ratio of local amplitudes distinguishes these outcomes. We will determine when linear loop measurements suffice to predict the type of onset and which additional measurements give a reliable decision when the filters are uncertain.

## A two-site test

Each link passes its input through a chain of unit-rate filters. Both sites use the same saturation function $\tanh$. Keep the signed coupling matrix fixed, put four filter stages on each self-link and exchange the lengths of the two chains between sites. Each round trip still traverses eight stages.

In the [preliminary calculation](research-archive/README.md), both systems first lose stability at gain $g_c=4$ and angular frequency $\omega_c=1$. Let $R$ be the amplitude at site 1 divided by that at site 2 in the critical mode. The real part of the cubic coefficient $b$ determines the type of onset in the specified normalization.

| Stages from 2 to 1 | Stages from 1 to 2 | $R$ | $\operatorname{Re} b$ | Local periodic branch |
| ---: | ---: | ---: | ---: | --- |
| 6 | 2 | $1/2$ | $+1/8$ | Subcritical, unstable below $g_c$ |
| 2 | 6 | $2$ | $-7/16$ | Supercritical, stable above $g_c$ |

The decision boundary for this family is $R=1/\sqrt{2}$. A measurement interval crossing that boundary leaves the sign unresolved. Exactly at the boundary the cubic test is inconclusive. The local calculation leaves open the existence of large oscillations and hysteresis.

## Research plan

- [ ] Classify the changes of link filters that preserve all closed-walk products and admit stable causal realizations. Distinguish shifts of pure delays from changes in attenuation at the critical frequency.
- [ ] Use the sensitivity of the critical eigenvalue to a gain change at each site to characterize when the sign of the cubic term is fixed by loop data alone.
- [ ] When sensitivities have mixed signs, bound the possible cubic coefficients over admissible filters. Determine the minimum set of amplitude ratios that resolves their sign, allowing for measurement error.
- [ ] Estimate those ratios by weak forcing on the stable side of the crossing. Check calibration, proximity to other modes and error at finite distance from the threshold.
- [ ] Continue both periodic branches numerically and measure their stability. Test larger networks, perturbed filter rates and unequal saturation strengths.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The script constructs both 16-state systems and checks their linear response, crossing speed and resonant cubic coefficient. The research record gives the argument for arbitrary closed walks.

## What would justify a separate paper?

A useful result would identify the networks for which the loop observations determine the onset type, and give a reliable measurement strategy with a matching lower bound when they do not. The two-site calculation supplies a test case.

## Related papers and prior work

[GTT-OPR-005](../OPR-005-optimal-temporal-couplings/) varies assignments of interaction strengths to waiting times to optimize the first linear threshold. Here the threshold and frequency coincide throughout the comparison. Compare [componentwise time shifts in delay networks](https://arxiv.org/abs/1206.1170) and [changes of Hopf criticality under model reduction](https://doi.org/10.1186/2190-8567-1-9). Both networks here retain their full filter dynamics.

## Cross-project validation

Use the finite populations in [GTT-ORG-005](../../ORG-self-organization/ORG-005-finite-population-order/) to test how precisely local mode amplitudes can be measured under fluctuations. Distinguish a stable periodic orbit near onset from spatial order that persists as the system grows.

## Source passages

A. Pélissier, *The temporal organization of interactions shapes collective order and memory*, gives the [linear response and stability determinant](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2449-L2467) and the [oscillatory crossing and cubic projection](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2469-L2484). The comparison at fixed loop responses and the amplitude-ratio test are developed here.
