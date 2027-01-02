# Neighbour persistence and the onset of collective motion in active matter

[All papers](../../README.md) · [Applications and Nature Portfolio](../README.md) · **GTT-APP-012** · [Self-Organization](../../ORG-self-organization/) · [Renewal Theory and Stochastic Dynamics](../../REN-renewal-dynamics/) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** To be decided · **Verification** Pending

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nature Physics* | *Nature Communications* |

**First objective.** Predict how the onset of directed motion shifts when moving particles give more weight to established neighbours or to recent arrivals, while keeping their total response strength fixed.

## Scope

In [GTT-APP-003](../APP-003-collective-order-memory/), the timing of interactions changes collective order on a network. In a moving population, a turn also changes who remains within reach. Here the central issue is whether this feedback shifts the transition to directed motion. The primary test will compare freely moving particles with particles responding to a recorded sequence of neighbours. Archived animal trajectories will test the local predictions under more realistic sensory constraints.

## Proposed abstract

When an assembly of moving particles begins to travel in a common direction, its members also spend longer beside the same neighbours. This makes it difficult to tell whether persistent encounters help a group to order or simply record order that has already formed. We propose to disentangle these effects by varying how much influence new and familiar neighbours exert while keeping the total strength of social response fixed. We will predict when an initial turn should prolong an encounter enough to amplify a small directional bias, then test this prediction in simulations where movement either changes future contacts or leaves their sequence fixed. Archived recordings of marching locusts will provide an independent test of the predicted turning response. The comparison could identify when a description of collective motion must account for the way each movement reshapes the next interaction.

## Core pillars

1. **An encounter clock.** Define encounter age as the continuous time that another particle has remained within a specified sensory region. Derive how relative heading, speed and local crowding affect the chance of leaving that region. Use elapsed time alone when predicting a turn.
2. **A prediction for the onset of order.** Couple the distribution of encounter ages to the growth of a weak directional bias. Estimate contact loss and turning responses in the disordered regime, then predict which way the ordering threshold moves when older contacts receive more influence.
3. **A feedback test.** Compare the shift in threshold between two weighting rules under free motion and under replay of identical contact schedules. In replay, allow headings to evolve while fixing the neighbour lists. A difference between these shifts measures the contribution of movement-dependent contact renewal within the model.

## Research and writing plan

- [ ] Implement periodic systems of self-propelled particles with uniform, recent-neighbour and established-neighbour weighting. Normalise weights at each update. Match speed, noise, density and sensory radius, and measure any resulting differences in crowding and encounter durations.
- [ ] Compare the prediction with a model using instantaneous geometry and with a model that includes persistence of the focal particle's own heading. Permute encounter ages within comparable neighbourhoods and repeat replay using schedules from both weighting rules.
- [ ] Freeze the predicted direction of the shift before sweeping density. Measure polarisation, spatial bands and hysteresis from independent ordered and disordered starts over multiple sizes. Separate a finite-system crossover from evidence for a transition in large populations.
- [ ] Reconstruct encounters in the Australian plague locust tracks, withholding entire hopper bands. Compare forecasts of turning after conditioning on bearings, relative motion, activity state and local density. Test a bearing-based model of directional choice and audit loss of track identity at the image boundary.
- [ ] Use the desert locust recordings to check which sensory assumptions transfer between species. Restrict inference from the animal data to observable local responses. If replay accounts for the entire shift, narrow the claim to the effect of a given contact sequence.
- [ ] Illustrate the feedback with two trajectories that begin side by side, then pair the predicted transition curves with the replay results and the field comparison. Release the update rules, independent seeds, trajectory filters and held-out predictions.

## Related papers

- [GTT-APP-003 · The temporal organization of interactions shapes collective order and memory](../APP-003-collective-order-memory/)
- [GTT-ORG-005 · Collective phase order at finite local population](../../ORG-self-organization/ORG-005-finite-population-order/)
- [GTT-REN-004 · Recurrence and exchange rates of tagged pairs](../../REN-renewal-dynamics/REN-004-tagged-pair-recurrence/)

## Source passages

- [Collective emergence, from site histories to a stability determinant](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2449-L2467) gives the fixed-graph comparison. Moving contacts require a separate derivation.
- [Buhl and colleagues, *From disorder to order in marching locusts*](https://doi.org/10.1126/science.1127548) motivates the comparison across densities.
- [Weinburd and colleagues’ hopper-band dataset on Dryad](https://doi.org/10.5061/dryad.n02v6wwzz) documents tracking and movement states in field recordings.
- [Sayin and colleagues, *The behavioral mechanisms governing collective motion in swarming locusts*](https://doi.org/10.1126/science.adq7832) and the [associated experimental archive](https://zenodo.org/records/14353283) motivate a comparison with responses to neighbour bearings.
