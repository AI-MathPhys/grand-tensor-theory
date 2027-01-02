# Critical Dimension for Infinite Sequential Quantum Memory from Normalized Positive Instruments

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-005**

**Authorship** Grand Tensor AI · **Verification** Automated multi-model AI review (no human manuscript review)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🟣 [Manuscript v1](paper/main.pdf) · Review paused at `draft-2` · Revisions pending · No human review | *Quantum Information Processing* |

The draft studies a dimension threshold for indefinite sequential simulation. The original project below also asks about robustness and stationary processes.

## Manuscript (AI-reviewed working draft v1)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee report](review/report.md) · [Response log](review/responses.md) · [Provenance](provenance.json) · [Citation](CITATION.cff) · [Research archive](research-archive/)

**Working manuscript title:** *Critical Dimension for Infinite Sequential Quantum Memory from Normalized Positive Instruments*  
**Status:** AI-generated working draft (`draft-2`, `PAUSED`) · Automated referee revisions still open (81 logged items) · No human manuscript review  
**Latest automated audit:** rigor (astra-math:REVISE/neon:REVISE); physics (opus:RESEARCH/neon:PASS); novelty (PASS); exposition (REVISE)  
**Target journal:** *Quantum Information Processing* · **PDF SHA-256:** `dd9ad5c74ed7067a91060bb17e73074ac88d591f0899c7900df350a89546c8f1`

Repeated quantum measurements yield probabilities whose static complex positive-semidefinite rank is the minimal Hilbert-space dimension across all past–future cuts. Normalized positive instruments preserving the full $d\times d$ Hermitian positive cone cap this rank at $d$ without assuming complete positivity, leaving open at which ambient dimension $d$ time-homogeneous completely positive realizations can require infinite total quantum–classical memory. We prove that $d=3$ is the smallest ambient matrix dimension in this class permitting infinite sequential memory: transpose doubling caps decomposable instruments at $2d$, and qubit instruments at four via Størmer–Woronowicz decomposability. At $d=3$, unitary symmetry, a rank-one reset, and repeated diagonal filtering around Choi's indecomposable map yield a stationary static-rank-three process requiring infinite memory. In any finite realization, symmetry compression represents the filtered probabilities as polynomial sums of squares of depth-uniform degree up to a fixed norm multiplier; the rescaled deep-filter limit collapses that multiplier into a removable coordinate factor, exposing Choi's biquadratic sum-of-squares obstruction. By contrast, depolarizing noise of strength $\epsilon\in(0,1]$ solely on the Choi and filter branches restores finite memory, with minimal dimension diverging by compactness as $\epsilon\downarrow 0$. Static rank three nevertheless cannot guarantee finite sequential memory; explicit divergence rates and noise-tolerant memory certification remain open beyond this qualitative compactness proof, requiring quantitative probability-distance bounds.

## Original research programme

The following scope, proposed abstract and tests describe the project that led to the draft. For the current claims and outstanding revisions, consult the [manuscript](paper/main.pdf) and [response log](review/responses.md).

## Scope

Compare static positive-semidefinite rank and the memory dimension required to implement all compatible continuations of the same process. Keep the observed data fixed when optimizing over realizations.

## Proposed abstract

The positive-semidefinite rank of a probability table measures how economically one can encode preparations and measure them once. Sequential data impose additional constraints because the same completely positive operations must implement all compatible continuations. We seek an explicit finite process with a small static factorization but a strictly larger minimum dimension for sequential quantum memory. A convincing separation must exclude every factorization in the smaller dimension and exhibit a larger realization. A robust example would also bound the error incurred by an observer using too little memory.

## Research plan

The transpose example in the Grand Tensor monograph rules out a completely positive successor for a particular qubit factorization. A lower bound on the process must also exclude every alternative small factorization of the observed data.

- [ ] Provide a finite process, a complete list of observables and an explicit static factorization in the smaller dimension.
- [ ] Find a constraint on observable probabilities shared by every smaller sequential model. Prove violation and construct a larger instrument realizing all histories.
- [ ] Bound the distance to the set of smaller models if possible. If the result concerns only a specified realization, compare its contribution with [GTT-QIN-003](../QIN-003-heralded-source-tests/).

## Related papers

[GTT-SPC-006](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) covers a perfectly distinguishing panel and [GTT-GEO-009](../../GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) includes coherent tests. The proposed lower bound ranges over all compatible realizations. [GTT-QIN-001](../QIN-001-causal-quantum-stopping/) instead fixes a channel and its observable environments.

## Validation focus

For the controlled separation, account for all persistent side information as part of sequential memory, including classical data and any external reference retained between operations. Otherwise a separation for a particular implementation does not certify the minimum over compatible sequential realizations.

## Source passages

### [The Renewal Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex)

- [Theorem 6.46 · Exact static matrix-memory dimension](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L16950-L16968) (p. 238) · `thm:op088-static-psd`
- [Theorem 6.47 · Finite completely positive compatibility of a fixed matrix factorization](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L17001-L17021) (p. 239) · `thm:op088-dynamic-choi`
- [Countertheorem 6.49 · Static positivity does not enforce complete positivity](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L17083-L17088) (p. 239) · `cth:op088-positive-successors`
