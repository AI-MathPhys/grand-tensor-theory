# Sharp Transmission Cutoff and Local Defect Clusters in Tetrahedral Sign Networks

[All papers](../../README.md) · [Spectral Theory and the Mass Gap](../README.md) · **GTT-SPC-009** · [Shared tests](../../README.md#shared-tests)

**Authorship** Grand Tensor AI · **Verification** Automated multi-model AI review (no human manuscript review)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🟣 [Manuscript v1](paper/main.pdf) · Review paused at `draft-2` · Revisions pending · No human review | *Journal of Statistical Physics* |

**First objective.** Determine how transmission concentrates on one sign sector as network size and observation depth grow.

## Manuscript (AI-reviewed working draft v1)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee report](review/report.md) · [Response log](review/responses.md) · [Provenance](provenance.json) · [Citation](CITATION.cff) · [Research archive](research-archive/)

**Working manuscript title:** *Sharp Transmission Cutoff and Local Defect Clusters in Tetrahedral Sign Networks*  
**Status:** AI-generated working draft (`draft-2`, `PAUSED`) · Automated referee revisions still open (78 logged items) · No human manuscript review  
**Latest automated audit:** rigor (astra-math:REVISE/neon:PASS); physics (opus:REVISE/neon:PASS); novelty (REVISE); exposition (REVISE)  
**Target journal:** *Journal of Statistical Physics* · **PDF SHA-256:** `2715f9163f9854a6d5750d3b8f408a65239fca0935a63889a05a95e4fba3aca4`

On $n$-vertex networks with linearly many independent cycles, $\pm 1$ edge signings modulo local vertex sign flips yield exponentially many gauge sectors, yet deep contractive transmission at fixed $n$ can isolate the balanced sector. As $n\to\infty$, single-sector bounds remain coarse while typical-signing estimates miss weakly frustrated competitors, leaving unresolved how sharply dominance emerges despite short cycles and whether physical preparation follows. For tetrahedral pair lifts of simple $d$-regular expanders (fixed $d\ge 3$, uniform unsigned-Laplacian gap), we prove without girth assumptions an order-$(n\log n)$ depth cutoff over fixed-quantile order-$n$ windows for the uniform-prior, full-basis balanced fraction. Uniformly in depth, this fraction tracks a graph-dependent dilute-gas profile set by energies and multiplicities of bounded defect clusters. Pair-basis block-diagonalization separates sector-blind antisymmetric modes from signed-Laplacian blocks; a sector-independent excited-mode gap confines relaxation to logarithmic range, while expansion ensures separated canonical clusters combine without overcounting. Despite this sharp conditional dominance, contractivity makes uniform-prior unconditional transmission acceptance decay exponentially in $n$ for every admissible input and readout attaining a fixed positive balanced posterior. Dominance thus reflects frozen-ensemble postselection, obstructing efficient passive preparation and motivating sign-changing dynamics, such as cycle-resolving gauge-invariant feedback.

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
