# Noncommutative response geometry

[All papers](../../README.md) · [Operational Reconstruction and Response Theory](../README.md) · **GTT-OPR-003** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review Letters / Physical Review Research* | 03 of 12 · Response and memory studies | 12–24+ person-weeks |

**Research programme** · Ordered interactions and quantum dynamics

## Scope

Quantify the largest error made by replacing an ordered sequence of weak quantum interactions with its subsequence counts through order $k$.

## Proposed abstract

Can two schedules with the same multiplicities and the same ordered pair counts be distinguished by a single qubit? We use a six-event example to motivate a general problem. Given a fixed alphabet of channels, we seek bounds on the order of the temporal statistics required for a prescribed measurement accuracy. We will determine when noncommuting dynamics attain those bounds and how dissipation changes the answer.

## Research plan

Let $w=w_1\ldots w_n$ act from left to right by $\Phi_{w_n}\cdots\Phi_{w_1}$. Let $N_u(w)$ count subsequences at strictly increasing indices, with gaps allowed. Compare words with equal $N_u$ for every $|u|\le k$. Use a common input, alphabet and readout. First compare output trace distances and then half the diamond norm when a reference is allowed.

**Calibration case.** For $AABBAA$ and $ABAABA$, the counts of $AA,AB,BA,BB$ are $(6,4,4,1)$. Let $A$ and $B$ completely dephase along Bloch axes $z$ and $(x+z)/\sqrt2$. Prepare and measure $+z$. Each change of axis multiplies the surviving component by $1/\sqrt2$. Two and four changes give probabilities $3/4$ and $5/8$. This comparison matches subsequence counts only. It does not match all time-resolved pair marginals.

- [ ] Verify the example with both Bloch projections and Kraus matrices. Enumerate short equivalence classes and compare commuting, classical stochastic and coherent channels of matched dimension.
- [ ] Set $\Phi_a=(1-\eta)I+\eta\Lambda_a$ with each $\Lambda_a$ a channel. Expand in $\Lambda_a-I$ and bound the unmatched tail by a binomial sum. Check the normalization at $k=0$, $k=n$ and $\eta=0$.
- [ ] Find fixed-dimensional witnesses whose leading difference occurs at order $k+1$. Determine when matrix identities force cancellation. Require the same channels at each occurrence of a letter.
- [ ] Study the regime $n\eta=O(1)$ and separately the long dissipative regime. Quantify the benefit of recording a recent suffix when trace distances contract. Compare these costs with storing the full word.
- [ ] Release the enumeration, exact small witnesses and certified bounds. Test whether the effect persists when both letters arise from a common collision law. List any external choice of order, timing or apparatus.

## What would justify a separate paper?

Target a sharp upper and lower bound for a specified physical channel family or a dimension-dependent obstruction to saturation. The six-event example and a formal power expansion alone are insufficient. Compare with binomial equivalence of words, product expansions and temporal-network noncommutativity.

## Control for redundant response coordinates

Expand an ordered response into words, then group all contributions that yield the same measured terminal amplitude. For an expansion map $B$ and an observed quadratic form $G$, compare the full pullback $B^*GB$ with the form obtained by dropping its cross terms. Test a cancellation using amplitudes $1$ and $-1$ at a common endpoint. A nonzero diagonal sum can survive even though the measured response vanishes. Identify an intervention that separates the two words before treating their individual energies as observable.

Use the arithmetic draft's `thm:arithmetic-expansion-pullback` and `affsel:thm:defect` as finite checks. Compare with the [shifted-prime calculation](../../ANT-analytic-number-theory/ANT-002-reciprocal-mobius-sums/), where retaining the original selection rule matters. Keep the qubit response bound as the primary objective.

## Related papers

[GTT-OPR-001](../OPR-001-minimal-history-representations/) defines response equivalence. [GTT-MIC-004](../../MIC-microscopic-interactions/MIC-004-collision-hamiltonians/) asks which channels and drifts a common collision can generate. [GTT-QIN-005](../../QIN-quantum-information/QIN-005-sequential-quantum-memory/) studies the memory needed to realize continuations.

## Source passages

- [A curvature principle governs spreading in temporal networks](https://github.com/AI-MathPhys/temporal-network-curvature/blob/815f9e679f64daac58aefb418f7fe81b208ecc57/manuscript/Temporal_Network_Curvature_manuscript.pdf) · Multiplicity ordering and the scope of the scalar rank spectrum.
- [Collective emergence V3 · Part C · Successive interactions](../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L1015-L1079)
- [Temporal networks and noncommuting interactions](https://arxiv.org/abs/1305.2938)
- [Subsequence counts and binomial equivalence](https://www.sciencedirect.com/science/article/abs/pii/S0304397523006552)
