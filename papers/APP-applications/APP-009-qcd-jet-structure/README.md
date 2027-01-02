# Predicting the internal structure of QCD jets from wide-angle radiation

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-009** · [Operational Reconstruction](../../OPR-operational-reconstruction/) · [Collective Memory](../../MEM-collective-memory/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Find a conditional distribution of radiation inside a jet that distinguishes shower models after they agree on the average density of resolved splittings.

## Scope

A jet records the particles emerging from a collision. Repeatedly undoing a Cambridge/Aachen clustering and following the harder branch gives a sequence of resolved splittings on the primary Lund plane. We will compare wide and narrow angular regions within the same jet. The ordering describes a reconstruction of the final state. It cannot establish the physical chronology of the parton shower.

## Proposed abstract

Particle jets offer a detailed view of how quarks and gluons radiate, yet the average pattern of radiation can hide differences in how emissions are organised within individual jets. We propose to measure how much a jet’s wider branches reveal about its narrow core once the momentum and structure of the intervening branch are known. Using public proton collision data from CMS, we will compare jets with similar local kinematics and ask whether their outer radiation improves predictions of the next resolved splitting. We will then test shower models adjusted to agree on the average radiation pattern, tracing any remaining differences through hadronisation and detector reconstruction. If the same angular correlations survive these checks, they could guide improvements to shower simulations in regions where conventional measurements give little leverage. Agreement would instead bound the predictive value of retaining a more detailed branching history at the resolution of the data.

## Core pillars

1. **An observable with an explicit resolution.** Define three disjoint angular bands along the primary branch and a minimum relative transverse momentum. Use the outer record $H$ and the middle record $S$ to predict the widest resolved splitting in the inner band $Y$, including a distinct outcome for no splitting. Record the jet momentum, rapidity, remaining branch momentum and the angular boundary in $S$.
2. **The value of a longer record.** Compare conditional log scores for $Y$ with and without $H$ on unseen events. The population gain for the true conditional laws is $I(Y;H\mid S)$. A fitted score difference also reflects estimation error. Check it against direct binned estimates, matched simulated samples and a null process with known conditional independence.
3. **A discriminating shower test.** Compare QCD shower models after matching single-emission densities and jet spectra on training data. Predict the most sensitive conditional bins before inspecting the test sample. Vary recoil, hadronisation and quark–gluon composition separately in simulation to identify competing explanations.

## Research and writing plan

- [ ] Reproduce the MIT Open Data jet selection, document particle-flow inputs, trigger acceptance and jet energy corrections, and keep all jets from a collision in one split. Reserve whole run ranges for the final comparison.
- [ ] Freeze angular bands and resolution cuts after testing angular ordering inversions, momentum conservation, soft additions and collinear splittings. Quantify migrations across the cuts with the corresponding generator and detector samples.
- [ ] Benchmark against the last splitting alone, emission counts and a flexible predictor with the same local inputs. Check for a spurious gain from conditioning on jet selection, pileup, changing flavour mixtures or unequal model capacity.
- [ ] Compare PYTHIA and Herwig at particle level. Require detector closure on independent simulations before interpreting a difference in data as a particle-level effect. Otherwise report the reconstructed observable with its acceptance limits.
- [ ] Estimate uncertainties by resampling collisions and varying detector and modelling assumptions. If local predictors reproduce the conditional tables, report the smallest additional gain the analysis could have detected.
- [ ] Open the paper with two matched jet trees. Show where the conditional predictions separate on the Lund plane, then carry those bins through the detector comparison. Archive the cuts, binned counts, covariance estimates, generator settings and analysis code.

## Related papers

- [GTT-OPR-001 · Minimal representations of interaction histories](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) motivates comparing records by the predictions they support.
- [GTT-MEM-002 · Predictive complexity, decision memory and behavioral utility](../../MEM-collective-memory/MEM-002-decision-memory/) motivates measuring the loss from discarding part of a record.

## Source passages

- [Grand Tensor monograph, conditional information by lag](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L14221-L14235). The jet analysis adapts the conditional score comparison to angular bands. Declustering gives a finite, nonstationary record, so the stationary entropy identities require separate justification.
- Dreyer, Salam and Soyez, [The Lund Jet Plane](https://arxiv.org/abs/1807.04758), for the primary declustering prescription and the likelihood approximation across Lund regions.
- [CMS 2011A jet data in MOD format](https://zenodo.org/records/3340205), including the particle-flow fields, selection and links to corresponding simulated samples.
- CMS, [Primary Lund jet plane density at 13 TeV](https://cms-results.web.cern.ch/cms-results/public-results/publications/SMP-22-007/index.html), for the single-emission measurement and model comparisons. Its collision energy and jet selection differ from those of the proposed open-data study.
- Lifson, Salam and Soyez, [Calculating the primary Lund Jet Plane density](https://arxiv.org/abs/2007.06578), for clustering effects and the perturbative reference.
