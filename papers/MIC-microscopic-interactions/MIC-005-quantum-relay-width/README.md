# How Wide Must a Quantum Relay Be to Preserve One Bit?

[All papers](../../README.md) · [Microscopic Interactions and Emergent Quantum Dynamics](../README.md) · **GTT-MIC-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Quantum* | 01 of 02 · Transport and readout | 12–24+ person-weeks |

**Research programme** · III.1000–1002 · Interacting transport and regeneration

## Scope

How many parallel pieces of matter must carry a single classical bit when every relay discards its carriers? Start with a fixed interacting Hamiltonian. Derive a limit on distinguishability for each flight, including joint encodings across strips. Then ask how many times a fresh receiver must replicate the bit to keep the final error below a prescribed tolerance.

## Proposed abstract

A particle may have a nonzero chance of escaping a detector while a code still transmits its message perfectly. We investigate a stronger obstruction on two-rail quantum ladders. If the inaccessible output retains every input cross term with a uniform norm bound, even an entangled writer cannot make the two received states perfectly distinguishable. We seek to derive that bound from propagation with hard-core exclusion and an attractive interaction. A complementary construction uses occupation imbalance and majority decisions. Comparing the two estimates would determine the width needed for repeated transmission and expose which preparation and processing resources the construction consumes.

## Research plan

### Experiment and target

Use long open strips with intact rails, an arbitrary fixed subset of rungs and hard-core sites. In units with $\hbar=1$, take

$$
H=-\sum_{\{i,j\}\in E}(a_i^\dagger a_j+a_j^\dagger a_i+n_i n_j).
$$

Each strip has disjoint input and output regions of at most $K$ sites each. Fix $K\ge2$ and a flight deadline $T>0$. The writer replaces its region independently of the remaining stock. For that stock, draw a stationary fair sign which flips between columns with probability $1/5$. Given the path, occupy each site independently with probability $1/2+s_j/4$ in column $j$, where $s_j=\pm1$. Trace out the overwritten sites. Keep the path hidden. Use fresh independent strips across width and stages.

At each of $d$ stages, allow joint encoding on $r$ strips, free flight for times at most $T$ and joint processing of the designated outputs. Only these outputs reach the next stage. No persistent side record, hidden bypass, control during flight or message-dependent choice of date or mask is available. Define $r_{\min}$ by optimizing allowed placements, times and protocols for one equiprobable bit. Require a converse uniform over rung masks and placements. A construction can choose adjacent columns.

**Candidate result to audit.** For sufficiently long strips, uniformly for $d\ge1$ and $0<\varepsilon\le1/4$, the least width for final error at most $\varepsilon$ obeys

$$
r_{\min}(d,\varepsilon)=\Theta_{K,T}\!\left(\log(d/\varepsilon)\right).
$$

### Proof sequence

- [ ] **Escape of an entire packet.** On a full or half-infinite strip, tag one particle in a finitely supported $k$-particle vector. At distance $m$ beyond its initial front, rescale the tagged slice by $m!/(it)^m$. Bound backtracking and collisions in spectator norm. Keep the unitary rail rotation even when the mean rung density fails to converge. Use induction to obtain a nonzero component with all particles outside any finite target at every $t\ne0$.
- [ ] **Uniformity.** For vacuum surroundings let $C_0$ be the amplitude map for an empty receiver. Prove a positive lower bound on its least singular value at fixed $K,T$ on sufficiently long strips. Treat ends, receding clusters of sites, changing masks and $t\to0$ explicitly. Challenge compactness with delocalized superpositions over widely separated sender sites.
- [ ] **Coherent inputs.** Write the complementary channel as $\Psi(X)=\sum_y C_y X C_y^\dagger$ in the receiver occupation basis. After a left inverse of $C_0$, show the map is $I+\mathcal N$ with $\mathcal N^{K+1}=0$ by charge lowering. Bound the finite inverse series in induced trace norm with arbitrary spectators. This linear inverse is a proof device. It need not be a physical decoder.
- [ ] **Occupied matter.** Condition the exterior on a finite empty neighborhood of the receiver. Lower-bound its weight independently of length. Bound the distant exterior's influence for $t\le T$ and justify continuity of the complementary dilation in a common environment. Invert the perturbed map, then recover the unconditional bound using a purification flag. Track the inverse norm $B>1$ including the probability cost. No observer may select successful empty neighborhoods.
- [ ] **Cascade.** Tensor the amplified inverses and use the fidelity of receiver outputs to bound trace-distance contraction by $\sqrt{1-B^{-2r}}$. Prove the step for cross terms of arbitrary joint pure inputs, then extend to traceless Hermitian differences. Check that regeneration is a common channel for both signs. Derive $1-2\varepsilon\le(1-B^{-2r})^{d/2}$ and invert it, retaining the small-$d$ case.
- [ ] **Achievability.** Write opposite rail occupations in a source column and read the adjacent imbalance at $t=\min(T,1/128)$. Recheck the commutator estimate for the signed mean $\gamma\ge t^2-2592t^4>0$. Count ties as failures. Bound the probability of any wrong decision by $d\exp(-r\gamma^2/2)$. Charge the aligned writer, vote, clock, reset and discarded material separately. Report the size of the sufficient constant alongside the asymptotic order.

### Independent checks and failure cases

- [ ] Enumerate all masks at lengths 3–6 in small charge sectors. Build the generator twice, by allowed occupation hops and by restricting the full spin operator. Compare $C_0$ singular values, the inverse residual on matrix units and trace distances for product and entangled writers. Save the worst mask, ports, time and precision. Short perfect transfers would constrain the length cutoff.
- [ ] At $d=1,4,16,64$ and $\varepsilon=0.01,0.1$, compare the analytic sufficient width with exact single-hop imbalance distributions and repeated vote errors. Report any disagreement before fitting an exponent. A finite search cannot certify the uniform gap.
- [ ] Relax one assumption at a time with a persistent relay bit, correlated strips, an interrupted flight or a common connected gas. Identify exactly where the converse breaks. Release reproducible sector matrices, masks, tolerance checks and a table of failed extensions.

## Scope and non-overlap

[GTT-ORG-001](../../ORG-self-organization/ORG-001-renewal-resource-bounds/) prices the archive and sustained service of a device. [GTT-CTL-004](../../CTL-quantum-control/CTL-004-reference-frame-formation/) asks how a usable orientation forms. Here the opening sign and the regeneration apparatus are supplied. Width counts simultaneous flight channels for one classical decision. The construction makes no claim about an unknown qubit, spontaneous frame formation or positive service per unit volume and time.

## What would justify a separate paper?

Compare with Niesen, Fragouli and Tuninetti, *Scaling Laws for Line Networks: From Zero-Error to Min-Cut Capacity*, and with quantum channel contraction and zero-error transmission results. The main test is whether the interacting dynamics force the uniform loss for coherent encoders on occupied strips. If only the repetition estimate survives, move it to [GTT-ORG-001](../../ORG-self-organization/ORG-001-renewal-resource-bounds/). If the populated extension fails, assess the all-particle escape theorem independently and publish its exact domain.

## Related papers

[GTT-MIC-001](../MIC-001-line-graph-contact/) studies persistent contact on a different graph class. [GTT-MIC-003](../MIC-003-unweighted-instruments/) tests prepared instruments. [GTT-CTL-005](../../CTL-quantum-control/CTL-005-direction-discrimination/) quantifies a restriction on the terminal reader, while the relay converse permits arbitrary receiver measurements.

## Cross-project validation

For a common finite transport control, use an open two-rail ladder with intact rails and independent rungs present with probability $17/20$, freezing the sampled graph before each run. Use the unit hopping and density-interaction Hamiltonian in the model above, and report preparation, active sector, clock, readout and elapsed time. This is a benchmark geometry, not a replacement for a converse uniform over admissible rung masks. Vary the number of independent strips per handoff and permit a joint receiver. In [GTT-CTL-005](../../CTL-quantum-control/CTL-005-direction-discrimination/), the distinct resource is the spatial range of a reader of a single translated packet; plot error against these two resource axes separately.

## Source passages

- `GT_III_Origins_V100_f3.tex`, lines 10006–10010 for the stock and graph. See III.1000–1000d for propagation, III.1001–1001f for the uniform channel bound and III.1002–1002d for the relay claim, controls and cost ledger. III.1003–1003f tests a different prepared transfer.
- These working-note arguments are candidates for independent reconstruction. Archive the exact source revision and the first failed or reproduced estimate with the proof record.
