# Selection of Coherent Quantum Instruments through Material Turnover

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-004** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* | 09 of 10 · Upstream studies | 14–28+ person-weeks |

**Research programme** · Δ-III and R-II

## Scope

Determine how the permitted set of competing phases changes the invasion thresholds. Test whether replacing material can favor the relative phases of a coherent instrument when competitors have the same individual outcome probabilities. Determine which information the physical environment must retain to make the preference observable.

## Proposed abstract

Two devices can agree on every single-record probability while leaving different coherent states for the next interaction. We compare six-output instruments under a common supply of incoming material and a fixed physical return path. A competitor with a passive filter can match one successful return exactly. The central question is whether a measurable advantage survives the filter, its failure path and repeated replacement. We seek a region of physical parameters with a robust preference or an equivalence theorem describing what the environment cannot select. A central test varies two phase angles under a fixed fault route. We will check whether admitting intermediate angles changes both the preferred writer and the direction of the response to correlated faults.

## Research plan

On four inputs set $s=(1,1,1,1)^T/2$, $S=ss^\dagger$ and let $P_{ij}$ project onto the normalized difference of coordinates $i,j$. Use $K_e=P_e/\sqrt2+c_e S$ with $c_e=(\sqrt2+2\sigma_e)/6$. Take $\sigma_e=+1$ on $12,13,14$ and $-1$ elsewhere. Compare with $|c_e|$ at the same flight time and under the same output unitary.

- [ ] Check normalization and equality of $K_e^\dagger K_e$ for each label. Prove an indistinguishability statement for protocols that access only these probabilities on independently supplied inputs. Identify which continuations break its hypotheses.
- [ ] Before the common output unitary, projection onto the uniform record gives $A_s=I/\sqrt3$ and $A_u=(I-S)/\sqrt3+\sqrt{2/3}S$. Test $C=I-S+S/\sqrt2$, for which $CA_u=A_s$. Include the complementary failure operator $S/\sqrt2$. Charge the filter and avoid counting a consumed record as a second delivery.
- [ ] Specify a downstream physical task such as reactivating a depleted receiver that then transmits an independent load. Freeze the task and resource accounting before revealing target labels. Compare all 64 sign choices, continuous deformations and a passive collector.
- [ ] Vary path marking, coherence lifetime and material exchange independently. Pair the hosts and initial stocks. Measure service after two replacements and at increasing depths. Use phase-sensitive probes on independent copies only to identify each contender.
- [ ] Require a mechanism for changes in abundance before estimating invasion rates. Separate occurrence, persistence and growth. Bound the advantage over the strongest rival across a parameter interval or exhibit a physical intervention that eliminates it.

### Counterexample to selection from a restricted phase set

- [ ] **Freeze the comparison.** Reconstruct the driven checkpoint 114 test at date 64 with the unobserved diagonal mixture $s=6333/65536$, fault marginal $\lambda=30562/65536$ and $A=159/160$. After emission one, move each selected contact from client A to B with probability $\eta$, taking $(2,4)$ to $(3,5)$. Keep the two-seat joint fault probability $v$ separate from $\eta$. Preserve both installed caps, the original 1,581 positions, failed grants and replacement budget.
- [ ] **Four choices per angle.** Recover the 64 conjugations from two independent flips and two fourth-root phases. This competitor family differs from the 64 branch-sign assignments above. Check which conjugations commute through the input, contacts and receiver. Reproduce the survival vectors of writers 1064 and 1072, then derive the two rare-invasion conditions from the population map.
- [ ] **Enlarge the family.** Compare a paid $16\times16$ phase grid per flip pair to the continuous two-angle optimum. Record the eight extra address bits per ticket, the 96 supplied draw bits, rounding and the calibration assumption. For one routed cut derive a degree-two trigonometric survival polynomial in the exposed angle. Recover its five coefficients from the four axes and the point $(3+4i)/5$. Enclose every stationary value, then check the optimizer against the printed grid.
- [ ] **Test the reversal.** Independently bracket both invasion thresholds in $\eta$. The notes predict $(0.80,0.83)$ with thresholds decreasing in $v$ for the fourth-root family, versus $(0.29,0.37)$ with thresholds increasing in $v$ for the continuous optimum. Check signs on the full admissible interval of $v$, coincidence at $v=\lambda^2$, and which initial mixtures lead to coexistence or priority. At $\eta=0,1$ exhibit the invisible angle explicitly.
- [ ] Release coefficients, root brackets and growth curves against the strongest admissible rival. Compare the ideal optimum, finite precision and finite populations separately. Test added phase noise and a second routed cut, which can invalidate the degree bound. Require a physical supply and reproduction mechanism before interpreting the result as autonomous selection.

## Scope and non-overlap

[GTT-ORG-003](../ORG-003-quantum-module-assembly/) measures whether a working module forms. The competition here begins with installed writers. [GTT-CTL-005](../../CTL-quantum-control/CTL-005-direction-discrimination/) asks what a terminal real effect can distinguish. A change in observability can alter invasion rates without producing a new intrinsic preference for the signed instrument.

## Related papers

The coupling sign in [GTT-MIC-002](../../MIC-microscopic-interactions/MIC-002-interaction-sign/) and the branch phases here have different operational meanings. Compare work disturbance with [GTT-QIN-004](../../QIN-quantum-information/QIN-004-work-resolution/) and hold the outlet count fixed when testing the advantage suggested by [GTT-ORG-002](../ORG-002-damage-selection/).

The reserve project [GTT-MIC-007](../../MIC-microscopic-interactions/MIC-007-coherent-phase-selection/) tests phase sensitivity on a single ring. To use its result for selection, supply a physical link from the measured contrast to survival or reproduction.

## Cross-project validation

Compare discrete and continuous phase choices under the same fault route with outlet number held fixed. Use the matched service and survival measures in [GTT-ORG-002](../ORG-002-damage-selection/) and formation counts in [GTT-ORG-003](../ORG-003-quantum-module-assembly/); keep driven and closed cohorts separate when testing invasion.

## Source passages

### Working notes for the proposed tests

- `GT_Delta_III_Competing_Phases_V070.tex`, V067–068 for the baseline, V069 (`sec:delta69`) for discrete routes and V070 (`sec:delta70`) for the enlarged phase family. Rebuild the critical-point calculation if `d70coeff.json` and `d70critical.csv` are unavailable.

### [The Grand Tensor · V158](../../../draft_notes/Grand_Tensor_Monograph_V158.tex)

- [Overview · Energy conservation for the signed tetrahedral instrument](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L1203-L1209)
- [Theorem 11.314 · Spectral work and complete histories](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L55217-L55231) · `v137:history-work-compatibility`
- [Theorem 11.316 · Work calibration and disturbance](../../../draft_notes/Grand_Tensor_Monograph_V158.tex#L55337-L55357) · `v136:work-accuracy-disturbance`
