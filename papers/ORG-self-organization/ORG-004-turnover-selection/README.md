# Selection of Coherent Quantum Instruments through Material Turnover

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-004** · [Formerly GTT-042](../../../registry.json) · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* | 09 of 10 · Upstream studies | 14–28+ person-weeks |

**Research programme** · Δ-III and R-II

## Scope

Test whether replacing material can favor the relative phases of a coherent instrument when competitors have the same individual outcome probabilities. Determine which information the physical environment must retain to make the preference observable.

## Proposed abstract

Two devices can agree on every single-record probability while leaving different coherent states for the next interaction. We compare six-output instruments under a common supply of incoming material and a fixed physical return path. A competitor with a passive filter can match one successful return exactly. The central question is whether a measurable advantage survives the filter, its failure path and repeated replacement. We seek a region of physical parameters with a robust preference or an equivalence theorem describing what the environment cannot select.

## Research plan

On four inputs set $s=(1,1,1,1)^T/2$, $S=ss^\dagger$ and let $P_{ij}$ project onto the normalized difference of coordinates $i,j$. Use $K_e=P_e/\sqrt2+c_e S$ with $c_e=(\sqrt2+2\sigma_e)/6$. Take $\sigma_e=+1$ on $12,13,14$ and $-1$ elsewhere. Compare with $|c_e|$ at the same flight time and under the same output unitary.

- [ ] Check normalization and equality of $K_e^\dagger K_e$ for each label. Prove an indistinguishability statement for protocols that access only these probabilities on independently supplied inputs. Identify which continuations break its hypotheses.
- [ ] Before the common output unitary, projection onto the uniform record gives $A_s=I/\sqrt3$ and $A_u=(I-S)/\sqrt3+\sqrt{2/3}S$. Test $C=I-S+S/\sqrt2$, for which $CA_u=A_s$. Include the complementary failure operator $S/\sqrt2$. Charge the filter and avoid counting a consumed record as a second delivery.
- [ ] Specify a downstream physical task such as reactivating a depleted receiver that then transmits an independent load. Freeze the task and resource accounting before revealing target labels. Compare all 64 sign choices, continuous deformations and a passive collector.
- [ ] Vary path marking, coherence lifetime and material exchange independently. Pair the hosts and initial stocks. Measure service after two replacements and at increasing depths. Use phase-sensitive probes on independent copies only to identify each contender.
- [ ] Require a mechanism for changes in abundance before estimating invasion rates. Separate occurrence, persistence and growth. Bound the advantage over the strongest rival across a parameter interval or exhibit a physical intervention that eliminates it.

## Related papers

The coupling sign in [GTT-MIC-002](../../MIC-microscopic-interactions/MIC-002-interaction-sign/) and the branch phases here have different operational meanings. Compare work disturbance with [GTT-QIN-004](../../QIN-quantum-information/QIN-004-work-resolution/) and hold the outlet count fixed when testing the advantage suggested by [GTT-ORG-002](../ORG-002-damage-selection/).

## Source passages

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Overview · Energy conservation for the signed tetrahedral instrument](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1203-L1209)
- [Theorem 11.314 · Spectral work and complete histories](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L55217-L55231) · `v137:history-work-compatibility`
- [Theorem 11.316 · Work calibration and disturbance](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L55337-L55357) · `v136:work-accuracy-disturbance`
