# Automated scientific review

Quadratic coherent memory for simultaneous quantum reset deadlines · GTT-QIN-001 · v1

## Automated scientific review

Quadratic coherent memory for simultaneous quantum reset deadlines

GTT-QIN-001  /  v1     •     2026-12-29 21:40 UTC     •     CMP writing profile

### Decision

All four manuscript referees passed the revised text. The orchestrator records ADVISORY_ONLY because the writers and reviewers used the same model family. The manuscript is ready for independent mathematical scrutiny. No human has verified it or submitted it for journal review as part of this workflow.

| Review lens | Vote | Basis of the assessment |
|---|---|---|
| Rigor | PASS | Both future outcomes must remain positive on each private refinement. The rank argument survives pooling and discards. |
| Physics | PASS | The cost concerns a detector with full emission access and no feedback. The duration bound has a specified input and clock. |
| Novelty | PASS | The fixed-target construction has a named source. The additional result separates isolated and joint memory requirements. |
| Exposition | PASS | The text distinguishes the public law from private decisions and explains the timing of the isolated policy. |

### What the result means

Imagine choosing the detector after learning the deadline. A classical record then suffices in the constructed family. If the same device must be optimal at every deadline, its early announcement spends a resource that a later measurement could have used. Replacing that resource requires a coherent register of dimension proportional to the square of the system dimension. The number of qubits grows logarithmically.

### Reviewed files  /  SHA-256

`Manuscript PDF    60c561c102c6b9d3a44f8597ffe737a09067aad6f70042abef62328f11626bc1`

`Article record         1df0ebc7b825dd271e48b22314432c1ad6259011b0a4a777860d43f34c67fbac`

`Claims and proofs  c1a85e9d8453b51fe050482fcbfdf56c465c490e568d20a0f395827cca0c8c98`

The checksums identify the [original reviewed PDF](https://github.com/AI-MathPhys/grand-tensor-theory/blob/901174d27191bf75fbc10f4116cbdc06c719b9ad/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) and the two local structured inputs for the final scientific panel. Individual findings are transcribed in review/assessments.md.

## What each result establishes

The key test is whether the lower bound applies to every detector compatible with the same public stopping law.

| Location | Result examined | Review and boundary |
|---|---|---|
| §2  /  2.1–2.4 | Stationary replacement is fixed. A purification gives simultaneous attainment and a dimension bound of d² − 1. | Inherited from Pélissier, V158, Theorem 12.456. Positive decompositions may hide a private outcome. |
| §3  /  3.1–3.4 | A unital jump channel reaches equilibrium in four collisions. Every isolated optimum admits classical storage. | The graph and balancing preparation require d ≥ 131072. The earlier public announcement removes mass needed for pairing. |
| §4  /  4.1–4.2 | An exact joint optimum has quadratic peak dimension even with a fixed third increment of 7/128. | The trace constraint controls the total weight of low-rank components. The general leading constant is open. |
| §4  /  4.3–4.6 | Small errors at two cuts still force a large register with probability exceeding 1/32 on the chosen input. | The error concerns unnormalized survivors. Only for exact resets can it be read directly as a probability deficit. |
| §5  /  5.1–5.4 | A random clock with accessible labels permits a common comparison of private histories frozen at different times. | The idle operation preserves selected coherence. An identity idle with a clock flag alone would be a different model. |
| §5  /  5.5–5.6 | On the same runs storage persists for order 1/a steps. Integrated excess dimension has order d²/a. | The guaranteed event has probability at least one in ten million on the specified input. The constants are conservative. |
| §6  /  6.1–6.2 | Two constructions match the powers of the accuracy thresholds as the scaled observation gap shrinks. | The thresholds differ in constants. Prior storage in the smaller-register construction is unrestricted. |

### Interpretation

These are worst-case existence results. They give no estimate of typical memory costs for a laboratory system. A lower bound on a deterministic interval with positive probability is weaker than a guarantee on every surviving trajectory.

## Objections and responses

The first audit of the claims passed rigor. Physics and novelty returned seven requests. After correction all three passed. The manuscript then received a separate four-lens review.

### R1    Prior work and scope

The reference comparison distinguishes the prescribed stationary ray from optimization over replacement states or Hermitian operators. Bisio and coauthors study the implementation of a specified strategy. Here the detector can vary over all strategies with the required public law. The review establishes this distinction against the supplied sources. It cannot establish exhaustive priority.

### R2    A classical policy must work on every input sector

An isolated detector cannot reveal its early successes on some sectors while delaying the others. The proof now keeps all such decisions private and uses stationarity to postpone their announcement. The analogous calendar construction defers public decisions until the second observation.

### R3    A single deadline can already be difficult

The qubit example forces the joint success effect up to scale. A classical record makes this effect separable, contradicting the negative partial-transpose witness. The paper gives the calculation to explain what the four-collision construction improves. Exact arithmetic verifies the witness and feasibility at probability 1/16.

### R4    Quantitative proof and timing

The preparation estimate now collects the two overlapping negative terms on the same sector. The proof states the lower bound on the sector weight used in the stability constant. The text distinguishes the unconditional increment from the probability given survival. Figure 1 stops the isolated policy at three. Figure 2 identifies the enlarged interval and the selected histories.

### Residual uncertainty

Independent verification should concentrate on the private refinement, the projection at a history-dependent cut and the terminal split in Theorem 6.2. The very small accuracy and duration constants can leave a single cut after rounding. The exact asymptotic coefficient for a one-dimension shortage in an earlier construction remains outside the manuscript.

## How the paper was produced

The writing workflow used the saved eighth synthesis after a separate scientific panel checked the corrected claims. The exploration supervisor itself called for further research.

| Cycle | h / min | Calls | Output |
|---|---|---|---|
| 01 | 1 / 39 | 22 | Demonstrated the gap between separate deadlines and one compatible detector. |
| 02 | 2 / 10 | 22 | Calculated the local price of a small shortage of memory in the first construction. |
| 03 | 3 / 55 | 21 | Tested the deficit estimate with a single missing dimension and private records. |
| 04 | 3 / 55 | 22 | Examined alternative decompositions and a possible converse for that exceptional case. |
| 05 | 4 / 18 | 21 | Left the exact exceptional coefficient open. It is unnecessary for the peak bound. |
| 06 | 4 / 31 | 22 | Changed the question from peak capacity to storage duration on a random clock. |
| 07 | 1 / 57 | 22 | Derived a linear duration obstruction with full emission access. The challenge asked for quadratic dimension. |
| 08 | 1 / 57 | 22 | Obtained a quadratic construction, a duration argument and matching orders for integrated costs. |

The first eight rounds took 24 h 23 min and returned 174 calls. Writing and review returned 150 calls. Round nine added 21 calls outside this article. Its challenger asked whether conditioning on survival at the end of a late interval changes the memory bound. See review/run.md.

### Separation of duties

Each cycle paired nine proposals with nine investigations, followed by synthesis and challenge. Separate sessions reviewed the abstract, introduction, five mathematical sections and discussion. A reader reconstructed the argument from the opening. An alignment reviewer checked the transitions. Two dedicated figure sessions drew the diagrams and reviewers inspected the renderings.

All sessions used GPT-6.3 Astra through signed-in Codex. Research used mainly extra-high effort, prose and editorial review used high effort, and figure generation used maximum effort. Separate contexts reduce direct carryover but leave shared-model errors possible. The scientific panel read structured text and proofs. Visual review was separate.

### Verification limits

The arithmetic checks sample five dimensions and six calendar windows. They cannot validate a theorem quantified over all detectors. Reviewers also suggested shorter paragraphs and different page breaks. Local edits addressed mathematical ambiguity, repeated displays and figure legibility. Ordinary page breaks in long proofs remain.

[Paper](../paper/main.pdf) · [Referee assessments by claim](assessments.md) · [Responses](responses.md) · [Run statistics](run.md) · [Verification](../verification/README.md)
