# A curvature principle governs spreading in temporal networks

[All papers](../../README.md) · [APP](../README.md) · [Publications and manuscripts](../../../README.md#publications-and-manuscripts) · [Registry](../../../registry.json) · [Publication guide](../../../PUBLICATION_GUIDE.md#human-verification)

**GTT-APP-001** · Related areas [OPR](../../OPR-operational-reconstruction/), [REN](../../REN-renewal-dynamics/)

**Aurélien Pélissier** · [Zenodo 10.5281/zenodo.25551918](https://doi.org/10.5281/zenodo.25551918) · [alphaXiv](https://www.alphaxiv.org/abs/2701.curvature-principle-temporal-networks) · 22 Dec 2026 · [Companion repository](https://github.com/AI-MathPhys/temporal-network-curvature)

**Authorship** Human · **Publication** Preprint on Zenodo and alphaXiv · **Verification** Human-verified and finalized preprint (with Lean 4 proof checks in the companion repository).

## Scope

How does the temporal organization of interactions govern spreading across disparate complex systems? This paper establishes a universal curvature principle relating the distribution of repeated interactions to the discrete curvature $\Delta^2 f(k) = f(k+1) - 2f(k) + f(k-1)$ of the recipient response law, resolving why the same bursty temporal pattern accelerates one spreading process while inhibiting another.

## Abstract

The search for universal principles governing collective behaviour has long motivated the study of complex networks. Advances in time-resolved measurements have revealed striking regularities in the temporal organization of interactions. Yet the same organization can accelerate one process and inhibit another, leaving the general relationship between network structure and collective dynamics unresolved. Here we assemble the Temporal Network Atlas, encompassing 5.8 billion events in systems ranging from cosmic-ray detector arrays to ant colonies and human societies. Despite the diversity of these systems, we establish a universal curvature principle relating the distribution of interactions to how their effects change with repeated exposure. Extending this principle to collective spreading yields parameter-free predictions that we validate across empirical networks and controlled physical experiments. We further show how this principle guides real-world decisions, from communication scheduling to contact prioritization, even when individual responses are incompletely known. Our findings locate universality in the relationship between interactions and their consequences, motivating a shift from timing-centred to response-centred network science.

## Preprint, data, and code

| Purpose | Resource | Details |
| --- | --- | --- |
| Cite the preprint | [Zenodo record 25551918](https://doi.org/10.5281/zenodo.25551918) · [alphaXiv](https://www.alphaxiv.org/abs/2701.curvature-principle-temporal-networks) · [Citation](CITATION.cff) | 116-page preprint (main article and Supplementary Information A–H), 22 Dec 2026 |
| Download PDF | [Pelissier_Curvature_Principle_Temporal_Networks.pdf](https://zenodo.org/records/25551918/files/Pelissier_Curvature_Principle_Temporal_Networks.pdf) | Hosted on Zenodo |
| Dataset | [Temporal Network Atlas (10.5281/zenodo.25033849)](https://doi.org/10.5281/zenodo.25033849) | 5.8 billion events and Supplementary Data 1 |
| Code and Lean checks | [AI-MathPhys/temporal-network-curvature](https://github.com/AI-MathPhys/temporal-network-curvature) | Reproducibility suite, physical experiment protocols (Robotarium, FIT IoT-LAB, GossipSub), and [Lean 4 proofs](https://github.com/AI-MathPhys/temporal-network-curvature/tree/main/lean) |

## Review and formalization

The manuscript is finalized and human-reviewed by the sole author, with machine-checked proof modules in Lean 4 covering the core curvature identities and stochastic-dominance inequalities in the companion repository. This status does not imply journal peer review.

**Target journal** *Nature* (prospective).

## Related projects

- [GTT-APP-003 · The temporal organization of interactions shapes collective order and memory](../APP-003-collective-order-memory/) — holds all marginal timing and interaction distributions fixed to isolate finite-frequency timing–interaction covariance $\Delta(s)$.
- [GTT-APP-004 · Persistence, internal coherence and external grounding decouple under complete substrate turnover](../APP-004-collective-memory-turnover/) — extends temporal organization to persistent, externally grounded collective memory under complete physical replacement.
- [GTT-OPR-010 · Hidden Temporal Dependence Can Reverse the Ranking of Network Interventions](../../OPR-operational-reconstruction/OPR-010-intervention-rankings/)
