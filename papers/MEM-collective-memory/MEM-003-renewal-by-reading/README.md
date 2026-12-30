# When reading a memory renews it

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-003** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Research* | 04 of 12 · Response and memory studies | 12–24+ person-weeks |

**Research programme** · Reader replacement and physical feedback

## Scope

Determine when the physical consequence of reading a record improves the ability of a replacement reader to answer an independent question.

## Proposed abstract

Two devices can deliver the same immediate answer and have opposite long-term effects on memory. A returned signal can replace an unrelated carrier or overwrite a contributor to the original answer. We seek a threshold for useful maintenance that survives locality, noisy routing and accounting for missed requests. We also ask which intervention can distinguish renewal caused by actual use from replay that produces the same output statistics.

## Research plan

Store a fair sign $S$ across $N$ carriers and measure their mean alignment $x$. Requests arrive at rate $N\lambda$. A sampled pair is accepted with probability $a$ on agreement and $b$ on disagreement. The answer flips with probability $\epsilon$. Permission to write has probability $r$, translation has mean sign $d$, and the write displaces a uniformly chosen contributor with probability $\rho$ or an independent carrier otherwise. Each carrier flips at rate $\mu$. The proposed linear growth rate at zero is

$$
\lambda r\left[\frac{(1-\rho)(a-b)}{2}-a\{1-(1-2\epsilon)d\}\right]-2\mu.
$$

- [ ] Derive the birth and death rates including chance overlap. At $a=1,b=0.2,\epsilon=0.04,\mu=0.128,\lambda=d=1$ verify the predicted independent-displacement threshold $r=0.8$. Check the contributor-only arm and the zero-noise limit.
- [ ] Compute first loss, later recovery and useful delivery before a fixed deadline. Count all preparations and preserve outstanding obligations. Distinguish a surviving sign from a sign reconstructed after a loss.
- [ ] Match acceptance, write count and immediate yield across policies. Include silent storage, matched replay, a dummy return and a reversal downstream of the local answer. Determine whether replay remains indistinguishable without the reversal.
- [ ] Replace uniform sampling by a bounded-degree graph and finite transport time. Derive a controlled correction to the growth rate or construct two graphs with the same local statistics and different maintenance outcomes.
- [ ] Charge readout, translation, queueing and replacement separately. Test multiple generations with old carriers retired before fresh questions. Report bounds on maintenance per attempted job and per successful job.

## What would justify a separate paper?

Require a locality or resource theorem beyond the existing mean-field calculation, with a matched intervention that diagnoses the physical return. If different mechanisms induce the same observable process, delimit the experiments that cannot distinguish them.

## Related papers

Compare the quantum budget in [GTT-ORG-001](../../ORG-self-organization/ORG-001-renewal-resource-bounds/) and material selection in [GTT-ORG-004](../../ORG-self-organization/ORG-004-turnover-selection/). [GTT-OPR-004](../../OPR-operational-reconstruction/OPR-004-shared-event-identification/) develops intervention bounds for the shared events.

## Source passages

- [Research Note 42 · Part I · Renewal test, displacement generator and four arms](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L140-L237)
- [Research Note 42 · Part IX · Vetoing individual writes](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L4919-L4942)
- [Research Note 42 · Part XVI · Population density and escape barrier](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/grantensor_bridge.tex#L8937-L9039)
