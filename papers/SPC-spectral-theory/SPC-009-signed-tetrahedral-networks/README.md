# Global Sign Selection in Tetrahedral Networks

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-009** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Journal of Statistical Physics* | Priority 1 of 5 · [Archive studies](../../README.md#archive-studies) | 10–20 person-weeks |

**First objective.** Determine how transmission concentrates on one sign sector as network size and observation depth grow.

## Scope

How much transmission time does a locally admissible, spectrally optimal pattern need to dominate the sum over all admissible patterns? Start with a graph of tetrahedra whose sign variables are fixed during each run. Treat the distribution over configurations and the detector as physical inputs.

## Proposed abstract

A connected network can admit many global sign assignments even when all elementary tetrahedra pass an identical local test. We will compare the cost of a single frustrated cycle with the collective weight of its competitors. For a family constructed from regular expanders we seek a two-sided depth estimate, followed by a characterization of the changes caused by local sources and preparation bias. A ring with an explicit diffusive scale provides a control.

## Signed graph and proposed bound

Let $H$ be a connected simple $d$-regular graph on $n$ vertices. Replace each vertex by a linked pair and each base edge by all four cross edges. Require every resulting cell to be switchable to all negative. After switching internal pair edges to negative, every triangle within a cell forces the same cross sign $-\tau_{ij}$ on all four cross edges. Residual simultaneous pair flips act by vertex switching on $\tau$. Setting a spanning tree positive in the base leaves $b=dn/2-n+1$ independent signs. The trivial class has $\tau=+1$ throughout.

For signed base adjacency $A_\tau$, the symmetric and antisymmetric coordinates of each pair split the normalized transfer. Give each switching class the same initial weight and excite the entire input basis uniformly. Then

$$
P_\tau\simeq\frac{-(I+2A_\tau)\oplus I_n}{2d+1},\qquad
W_\tau(t)=\mathrm{tr}(P_\tau^{2t})=\lVert P_\tau^t\rVert_F^2,\qquad
p_0(t)=\frac{W_0(t)}{\sum_{[\tau]}W_\tau(t)}.
$$

The proposed result for fixed $d\ge3$ and an unsigned combinatorial Laplacian gap at least $g>0$ is $p_0(t)\to0$ for $t\le c n\log n$ and $p_0(t)\to1$ for $t\ge C n\log n$ with suitable $0<c<C$. This leaves the transition window open. Here $p_0$ is the fraction of transmitted intensity. It describes a measurement on an ensemble of fixed configurations.

### Argument to audit

Let $f$ be the minimum number of negative base edges under switching, $\rho_\tau=\lVert P_\tau\rVert_{\rm op}$ and $\delta=d-\lambda_{\max}(A_\tau)$. A constant-vector test gives $1-\rho_\tau\le 8f/((2d+1)n)$. Choosing two negative chords in tree gauge gives $\binom b2$ distinct classes each with $f\le2$. Their combined weight is at least $\binom b2(1-16/((2d+1)n))^{2t}$ for large $n$, while $W_0\le2n$.

Conversely take a real top eigenvector $x$ with squared norm $n$. For $B_\tau x=(x_i-\tau_{ij}x_j)_{ij}$, Poincaré on the entrywise magnitudes gives $\lVert x-\mathrm{sign}(x)\rVert^2\le 2n\delta/g$. Assign either sign at zero. Apply $\lVert B_\tau\rVert\le\sqrt{2d}$ to obtain

$$
4f\le n\delta(1+2\sqrt{d/g})^2,\qquad
1-\rho_\tau\ge\frac{2\min(\delta,1)}{2d+1}\ge h f/n
$$

for $h=h(d,g)>0$. The second estimate uses the other spectral endpoint and $f\le dn/2$. Counting at most $\binom{dn/2}{f}$ classes for each $f$ gives $1-p_0(t)\le2n[(1+e^{-2ht/n})^{dn/2}-1]$. Check the constants and the quantifiers independently.

## Research plan

- [ ] Prove the switching classification and both spectral endpoints. Derive the ring competitor radius $(1+4\cos(\pi/n))/5$ for $n\ge3$. Compare the leading mode with the full trace before assigning a time scale to either quantity.
- [ ] Verify the counting argument on two families with known expansion. Determine whether short cycles, cuts or the distribution of near-minimal representatives control the transition window. Include a family with a shrinking gap.
- [ ] Derive an independent closed-walk count by summing the signs of all chord traversals. Only walks with even parity on every chord survive the uniform sector average. Compare the resulting trace with exact enumeration.
- [ ] Replace the basis average by one normalized input, then by a local input and output. Test the antisymmetric pair vector, which sees the same eigenvalue in every sector. State the overlap condition required for any upper-depth conclusion.
- [ ] Impose upper and lower bounds on the prior mass ratio to the trivial sector. Construct a biased ensemble that changes the scale. Measure absolute surviving intensity as well as the normalized fraction.
- [ ] For a claim of physical selection supply dynamics on the signs and a resource account for preparation, loss and readout. Compare against a frozen ensemble with the same conditional intensities.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

Prints base size, number of classes and the trivial fraction at depths 0, 1, 5 and 20 for the tetrahedron, complete bipartite graph with parts of size three, and cube. It tests the finite block formula and trace normalization. It cannot establish asymptotic concentration or sign dynamics.

## What would justify a separate paper?

Establish the two-sided scale and a quantitative condition for its survival under restricted excitation, or prove a sharp counterexample paired with a replacement criterion. Check whether a known graph-cover mixing result already implies the proposed bound. Uniqueness at each fixed size alone is insufficient.

## Related papers and prior work

Compare [connection Laplacian rounding](https://arxiv.org/abs/1204.3873) and [signed Cheeger inequalities](https://arxiv.org/abs/1411.3530) with the sum over all switching classes. [GTT-MIC-007](../../MIC-microscopic-interactions/MIC-007-coherent-phase-selection/) studies a counted quantum current. [GTT-ORG-004](../../ORG-self-organization/ORG-004-turnover-selection/) asks for selection under turnover. [GTT-GEO-013](../../GEO-emergent-geometry/GEO-013-tetrahedral-flavour/) uses a tetrahedral cycle space for flavour reconstruction.

## Source passages

A. Pélissier, `SM_emergence.tex`, lines 1765–1864, especially `thm:cyclic-nerve-gap-updated`, and `SM_emergence/Sm_emergence_full.tex`, lines 2030–2087. The ring is in the working notes. The regular-base extension and transmission law are proposals from the archive review, pp. 2–3.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
