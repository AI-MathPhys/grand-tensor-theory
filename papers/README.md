# Grand Tensor Research Programme

*Independent Studies in Mathematical Physics, Quantum Information, Analysis and Geometry*

[The Grand Tensor](../README.md) · [Research areas](#research-areas) · [Publication status](#publication-status) · [Shared tests](#shared-tests) · [Publications and manuscripts](../README.md#publications-and-manuscripts) · [Publication guide](../PUBLICATION_GUIDE.md)

How can elementary interactions generate persistent physical structures? These 94 studies examine which responses distinguish interaction histories, how memory survives renewal and how physical selection acts, then ask how much of geometry and field theory can be reconstructed from finite observations. The mathematical projects study spectral estimates, arithmetic reconstruction, nonlinear evolution and the geometry of deformations. Each study aims to establish an independently checkable result with explicit assumptions and reproducible evidence.

**One catalogue, fourteen scientific areas.** Each paper appears once under its primary subject. The [AI projects](../README.md#ai-projects) and [human-verified versions](../README.md#human-verified-versions) link to the same records. Grand Tensor AI identifies the research agent for AI-generated manuscripts. “AI planned” describes the research plan. A dash means no review is recorded. Human verification applies only to the linked HAL version and does not imply peer review. Journal names indicate possible venues.

## Research areas

| Research area | Series directory | Count |
| --- | --- | ---: |
| **A. Operational and Microscopic Foundations** | | **28** |
| [I. Operational Reconstruction and Response Theory](#i-operational-reconstruction-and-response-theory) | [OPR](OPR-operational-reconstruction/) | 9 |
| [II. Microscopic Interactions and Emergent Quantum Dynamics](#ii-microscopic-interactions-and-emergent-quantum-dynamics) | [MIC](MIC-microscopic-interactions/) | 7 |
| [III. Quantum Control, Symmetry and Reference Frames](#iii-quantum-control-symmetry-and-reference-frames) | [CTL](CTL-quantum-control/) | 5 |
| [IV. Quantum Memory, Measurement and Information](#iv-quantum-memory-measurement-and-information) | [QIN](QIN-quantum-information/) | 7 |
| **B. Renewal, Memory and Physical Organization** | | **24** |
| [V. Renewal Theory and Stochastic Dynamics](#v-renewal-theory-and-stochastic-dynamics) | [REN](REN-renewal-dynamics/) | 12 |
| [VI. Collective Memory and Persistent Information](#vi-collective-memory-and-persistent-information) | [MEM](MEM-collective-memory/) | 7 |
| [VII. Self-Organization, Robustness and Physical Selection](#vii-self-organization-robustness-and-physical-selection) | [ORG](ORG-self-organization/) | 5 |
| **C. Gauge Fields, Geometry and Continuum Physics** | | **30** |
| [VIII. Lattice Gauge Theory and Renormalization](#viii-lattice-gauge-theory-and-renormalization) | [LGT](LGT-lattice-gauge-theory/) | 6 |
| [IX. Spectral Theory and the Mass Gap](#ix-spectral-theory-and-the-mass-gap) | [SPC](SPC-spectral-theory/) | 10 |
| [X. Emergent Geometry, Matter and Continuum Limits](#x-emergent-geometry-matter-and-continuum-limits) | [GEO](GEO-emergent-geometry/) | 14 |
| **D. Mathematical Structures and Arithmetic** | | **12** |
| [XI. Symplectic Dynamics and Arithmetic Reconstruction](#xi-symplectic-dynamics-and-arithmetic-reconstruction) | [ARI](ARI-arithmetic-reconstruction/) | 4 |
| [XII. Analytic Number Theory and Spectral Methods](#xii-analytic-number-theory-and-spectral-methods) | [ANT](ANT-analytic-number-theory/) | 6 |
| [XIII. Nonlinear Partial Differential Equations](#xiii-nonlinear-partial-differential-equations) | [PDE](PDE-nonlinear-equations/) | 1 |
| [XIV. Algebraic Geometry and Deformation Theory](#xiv-algebraic-geometry-and-deformation-theory) | [ALG](ALG-algebraic-geometry/) | 1 |
| **Total** | | **94** |

## Publication status

| Status | Meaning |
| --- | --- |
| ⚪ Proposed | A research plan is available. |
| 🔵 In progress | Mathematical or computational investigation has begun. |
| 🟣 Manuscript | A complete draft is available in the project folder. |
| 🟠 Under review | Scientific review is underway. The project record identifies the review process. |
| 🟢 Preprint | A public version is available at the linked repository or preprint server. |
| ✅ Published | A peer-reviewed article has appeared. |

[GTT-QIN-001](QIN-quantum-information/QIN-001-causal-quantum-stopping/) has a [complete manuscript](QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) and an [automated review](QIN-quantum-information/QIN-001-causal-quantum-stopping/review/report.md). Its conclusions await independent verification. [GTT-QIN-005](QIN-quantum-information/QIN-005-sequential-quantum-memory/) is investigating the gap between static dimension and sequential memory.

**In reserve** describes research priority. These studies remain proposals. The [renewal studies](#renewal-studies) and [archive studies](#archive-studies) each contain three reserve plans. Each specifies a preliminary result to obtain before drafting a manuscript.

Each paper keeps its **GTT-XXX-NNN** ID. Numbers advance independently within each series. The [registry](../registry.json) lists each paper under its scientific ID. See the [naming guide](../PUBLICATION_GUIDE.md#paper-identifiers) for new entries.

The [original programme](../draft_notes/Publication_Programme.pdf) and its [LaTeX source](../draft_notes/Publication_Programme.tex) give the initial research schedule. Project pages include research ranks and effort estimates.

**Companion publication.** Aurélien Pélissier’s [A curvature principle governs spreading in temporal networks](https://github.com/AI-MathPhys/temporal-network-curvature) is a companion study with its own repository and [Zenodo preprint](https://doi.org/10.5281/zenodo.25469638). It examines how the response to repeated exposure changes the effect of contact timing on spreading. It is listed separately from the numbered projects.

## How the areas connect

The arrows show research questions that connect the areas. Whether a single microscopic law realizes the whole sequence remains open.

```mermaid
flowchart TD
    OPR["OPR · Response theory"] --> MIC["MIC · Microscopic interactions"]
    OPR --> REN["REN · Renewal theory"]
    MIC --> CTL["CTL · Quantum control"]
    MIC --> QIN["QIN · Quantum memory"]
    REN --> MEM["MEM · Collective memory"]
    QIN --> MEM
    CTL --> ORG["ORG · Physical organization"]
    MEM --> ORG
    ORG --> GT["Grand Tensor"]
    ARI["ARI · Arithmetic reconstruction"] -.-> GT
    GT --> LGT["LGT · Lattice gauge theory"]
    GT --> SPC["SPC · Spectral theory"]
    GT --> GEO["GEO · Geometry and matter"]
    OPR -.-> ANT["ANT · Analytic number theory"]
    ANT -.-> SPC
    LGT --> SPC
    LGT --> GEO
    SPC -.-> PDE["PDE · Nonlinear equations"]
    GEO -.-> ALG["ALG · Algebraic geometry"]
    style GT fill:#16365c,color:#fff,stroke:#16365c
```

## Where to begin

For a first proof check, examine the simultaneous deadlines in [GTT-QIN-001](QIN-quantum-information/QIN-001-causal-quantum-stopping/) or the longest wavelength in [GTT-LGT-001](LGT-lattice-gauge-theory/LGT-001-su3-covariance/). For autonomous dynamics, start with [GTT-CTL-002](CTL-quantum-control/CTL-002-quantum-start-cost/) and [GTT-CTL-003](CTL-quantum-control/CTL-003-symmetry-accessibility/). One asks how a device learns when to act. The other asks which operations its symmetries permit.

For autonomous operation after preparation, audit [GTT-MIC-006](MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/). The [mixed-command corollary](MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/replacement-bound.md) tests continuation and exchange in the same run. Start by checking the physical output map and the propagation bound with an entangled reference.

For a microscopic transport test, begin with [GTT-MIC-005](MIC-microscopic-interactions/MIC-005-quantum-relay-width/). Try to rule out perfect delivery on one strip before studying many relays. The companion proposal [GTT-CTL-005](CTL-quantum-control/CTL-005-direction-discrimination/) asks how much of a delivered packet a reader must access. Their ranks and effort estimates are local to this pair.

The [first twelve weeks](../draft_notes/Publication_Programme.pdf#page=22) give the original schedule for one researcher. The first cycle envisaged three to five submissions. Related studies may be combined when their results share the same proof.

## Suggested parallel studies

These five studies can proceed independently. The selection is a recommendation. Actual activity and review status appear in the project tables.

| Project | Focus | First test |
| --- | --- | --- |
| [GTT-QIN-005](QIN-quantum-information/QIN-005-sequential-quantum-memory/) | Sequential quantum memory | Audit the controlled separation under a complete accounting of persistent side information. |
| [GTT-MEM-001](MEM-collective-memory/MEM-001-correlated-renewal/) | Correlated renewal | Recover both lifetime benchmarks and test a higher independence order. |
| [GTT-MEM-002](MEM-collective-memory/MEM-002-decision-memory/) | Decision memory | Bound the number of stored bits at a nonzero tolerance for regret. |
| [GTT-CTL-002](CTL-quantum-control/CTL-002-quantum-start-cost/) | Autonomous operation | Bound the physical cost of accepting a fresh request at an unscheduled time. |
| [GTT-OPR-003](OPR-operational-reconstruction/OPR-003-noncommutative-response/) | Noncommutative response | Find the first unmatched order a fixed-dimensional device can detect. |

The twelve response and memory proposals comprise [OPR-001 through OPR-005](OPR-operational-reconstruction/), [MEM-001 through MEM-005](MEM-collective-memory/), [GTT-REN-007](REN-renewal-dynamics/REN-007-switching-renewal/) and [GTT-ORG-005](ORG-self-organization/ORG-005-finite-population-order/). Their ranks apply within this set. Person-week estimates are planning assumptions. Check the cited work for overlap and state the additional theorem or experiment before drafting a separate paper.

## Renewal studies

These ten projects draw on earlier working notes by A. Pélissier. The first seven are ranked within this group. The last three are in reserve. All ten have a reproducible calculation in their project folder. Those checks cover the examples specified in the plans. The proposed theorems still require independent work.

| Priority | Plan | First objective |
| --- | --- | --- |
| 1 | [GTT-GEO-012](GEO-emergent-geometry/GEO-012-ricci-tomography/) | Recover curvature from ten calibrated readings and bound the effect of drift and resolution. |
| 2 | [GTT-OPR-009](OPR-operational-reconstruction/OPR-009-record-orientation/) | Compare fixed-time and event-triggered observations of the same binary record. |
| 3 | [GTT-GEO-013](GEO-emergent-geometry/GEO-013-tetrahedral-flavour/) | Identify which deformations can produce relative mixing and a CP-odd invariant. |
| 4 | [GTT-REN-011](REN-renewal-dynamics/REN-011-fractional-extinction/) | Decide whether all positive solutions approach the predicted terminal coefficient. |
| 5 | [GTT-SPC-007](SPC-spectral-theory/SPC-007-perron-response/) | Measure a directed response of transfers with identical pressure functions. |
| 6 | [GTT-QIN-006](QIN-quantum-information/QIN-006-hidden-renewal-instruments/) | Find the least monitoring needed to recover the first-return operation. |
| 7 | [GTT-REN-012](REN-renewal-dynamics/REN-012-degenerate-currents/) | Certify a positive current variance even when one-step contraction fails. |
| In reserve | [GTT-SPC-008](SPC-spectral-theory/SPC-008-critical-network-locality/) | Show a nonzero fourth-order response survives gradient cancellation and boundary changes. |
| In reserve | [GTT-MIC-007](MIC-microscopic-interactions/MIC-007-coherent-phase-selection/) | Find a physical rule for the winding sign or a matched pair that reverses it. |
| In reserve | [GTT-QIN-007](QIN-quantum-information/QIN-007-predictive-screens/) | Obtain a uniform recovery bound or an impossibility result for a fixed predictive screen. |

## Archive studies

Five proposals are ranked within this group. Three are in reserve. Each plan links a small reproducible calculation and describes the evidence required for an independent paper. The calculations check particular examples. All eight projects await scientific review.

| Priority | Plan | First objective |
| --- | --- | --- |
| 1 | [GTT-SPC-009](SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) | Determine how transmission concentrates on one sign sector as network size and observation depth grow. |
| 2 | [GTT-LGT-005](LGT-lattice-gauge-theory/LGT-005-quartic-blocking/) | Derive the cell resolvent for periodic sources and measure the depth dependence of the first quantum correction. |
| 3 | [GTT-LGT-006](LGT-lattice-gauge-theory/LGT-006-plaquette-memory/) | Locate the loss of a spectral mode and test whether magnetic mixing restores it for the same observable. |
| 4 | [GTT-GEO-014](GEO-emergent-geometry/GEO-014-ward-truncation/) | Bound the missing mixed variation and determine which source terms restore gauge covariance. |
| 5 | [GTT-SPC-010](SPC-spectral-theory/SPC-010-lattice-summation/) | Classify summation shifts beyond a scalar coordinate split and test which survive physical normalization. |
| In reserve | [GTT-MEM-007](MEM-collective-memory/MEM-007-clock-calibration/) | Establish which timing and reset measurements identify first loss under correlated renewal. |
| In reserve | [GTT-PDE-001](PDE-nonlinear-equations/PDE-001-critical-spectral-transfer/) | Construct near-extremal interacting solutions or prove a uniform dynamical improvement over the moment bound. |
| In reserve | [GTT-ALG-001](ALG-algebraic-geometry/ALG-001-semiregularity-fourfolds/) | Compute the obstruction directions realized in one geometric family and test semiregularity on them. |

### Additions to existing plans

- [GTT-LGT-004](LGT-lattice-gauge-theory/LGT-004-wilson-contraction/) compares the strong-electric heat-kernel bound with a separate bare Wilson estimate.
- [GTT-GEO-013](GEO-emergent-geometry/GEO-013-tetrahedral-flavour/) tests how port choices and a stopping rule enter a proposed flavour calculation.
- [GTT-ARI-001](ARI-arithmetic-reconstruction/ARI-001-symplectic-returns/) tests the cubic bracket sign. [GTT-ARI-003](ARI-arithmetic-reconstruction/ARI-003-frobenius-markings/) distinguishes local spectra from a marked two-prime comparison.
- [GTT-QIN-007](QIN-quantum-information/QIN-007-predictive-screens/) tests whether a reference reveals distinctions that sequential observations miss. It remains in reserve under the renewal studies.

The source passages identify working manuscripts from the ATMP and Emergent Spacetime archives by filename, version or line range. These archives are held separately. The project folders contain the definitions and inputs needed to run the preliminary checks.

## Part A — Operational and Microscopic Foundations

### I. Operational Reconstruction and Response Theory

Which histories can an experiment distinguish? Can changing when a record is sampled reverse its observed orientation? [Browse OPR](OPR-operational-reconstruction/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-OPR-001 | [Minimal representations of interaction histories](OPR-operational-reconstruction/OPR-001-minimal-history-representations/) | ⚪ Proposed | AI planned | — | Physical Review Research |
| GTT-OPR-002 | [The hierarchy of temporal interaction order](OPR-operational-reconstruction/OPR-002-temporal-interaction-order/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-OPR-003 | [Noncommutative response geometry](OPR-operational-reconstruction/OPR-003-noncommutative-response/) | ⚪ Proposed | AI planned | — | Physical Review Letters / Physical Review Research |
| GTT-OPR-004 | [Identifying shared physical events from partial interventions](OPR-operational-reconstruction/OPR-004-shared-event-identification/) | ⚪ Proposed | AI planned | — | Physical Review E |
| GTT-OPR-005 | [Optimal temporal couplings for collective instability](OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) | ⚪ Proposed | AI planned | — | Journal of Statistical Physics |
| GTT-OPR-006 | [Noncommuting Limits in Predictive State Reduction](OPR-operational-reconstruction/OPR-006-predictive-state-limits/) | ⚪ Proposed | AI planned | — | The Annals of Applied Probability |
| GTT-OPR-007 | [Observation Renormalization and the Identifiability of Temporal Memory](OPR-operational-reconstruction/OPR-007-observation-renormalization/) | ⚪ Proposed | AI planned | — | Bernoulli |
| GTT-OPR-008 | [Robust Certification of Predictive Dynamics from Finite Calibration Data](OPR-operational-reconstruction/OPR-008-predictive-calibration/) | ⚪ Proposed | AI planned | — | Electronic Journal of Statistics |
| GTT-OPR-009 | [Orientation, Irreversibility and Hidden Memory in Noisy Predictive Dynamics](OPR-operational-reconstruction/OPR-009-record-orientation/) | ⚪ Proposed | AI planned | — | Physical Review Research |

### II. Microscopic Interactions and Emergent Quantum Dynamics

Which microscopic interactions can sustain contact, transmit a bit, implement a quantum instrument or select a phase? [Browse MIC](MIC-microscopic-interactions/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-MIC-001 | [Persistent contact of hard-core bosons on line graphs](MIC-microscopic-interactions/MIC-001-line-graph-contact/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-MIC-002 | [Detecting the sign of a microscopic interaction](MIC-microscopic-interactions/MIC-002-interaction-sign/) | ⚪ Proposed | AI planned | — | Physical Review A |
| GTT-MIC-003 | [Universality of quantum instruments on unweighted graphs](MIC-microscopic-interactions/MIC-003-unweighted-instruments/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-MIC-004 | [Emergence of effective Hamiltonians from autonomous collisions](MIC-microscopic-interactions/MIC-004-collision-hamiltonians/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-MIC-005 | [How Wide Must a Quantum Relay Be to Preserve One Bit?](MIC-microscopic-interactions/MIC-005-quantum-relay-width/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-MIC-006 | [Autonomous Realization of Repeated Quantum Instruments with Record-Dependent Material Replacement under a Single Time-Independent Interaction](MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-MIC-007 | [Coherent Phase Selection under Dephasing and Cyclic Symmetry](MIC-microscopic-interactions/MIC-007-coherent-phase-selection/) | ⚪ Proposed · In reserve | AI planned | — | Physical Review A |

### III. Quantum Control, Symmetry and Reference Frames

What resources let a device detect an arrival, establish an orientation and read a direction from the spatial coherence of a packet? [Browse CTL](CTL-quantum-control/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-CTL-001 | [Optimal recovery with finite quantum charge references](CTL-quantum-control/CTL-001-finite-charge-references/) | ⚪ Proposed | AI planned | — | Physical Review A |
| GTT-CTL-002 | [The physical cost of starting an autonomous quantum operation](CTL-quantum-control/CTL-002-quantum-start-cost/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-CTL-003 | [Symmetry protection versus computational accessibility](CTL-quantum-control/CTL-003-symmetry-accessibility/) | ⚪ Proposed | AI planned | — | Physical Review A |
| GTT-CTL-004 | [Spontaneous reference-frame formation in quantum matter](CTL-quantum-control/CTL-004-reference-frame-formation/) | ⚪ Proposed | AI planned | — | New Journal of Physics |
| GTT-CTL-005 | [The Spatial Cost of Quantum Direction Discrimination](CTL-quantum-control/CTL-005-direction-discrimination/) | ⚪ Proposed | AI planned | — | Physical Review A |

### IV. Quantum Memory, Measurement and Information

How much quantum memory does a process require? Which measurements reveal hidden events, and when can the resulting records preserve a quantum state? [Browse QIN](QIN-quantum-information/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-QIN-001 | [Quadratic coherent memory for simultaneous quantum reset deadlines](QIN-quantum-information/QIN-001-causal-quantum-stopping/) | 🟣 Manuscript v1 | AI | [Automated review](QIN-quantum-information/QIN-001-causal-quantum-stopping/review/report.md) | Quantum |
| GTT-QIN-002 | [Fisher information in restricted source families](QIN-quantum-information/QIN-002-restricted-source-information/) | ⚪ Proposed | AI planned | — | Electronic Journal of Statistics |
| GTT-QIN-003 | [Certification of heralded coherent quantum operations](QIN-quantum-information/QIN-003-heralded-source-tests/) | ⚪ Proposed | AI planned | — | Quantum Information and Computation |
| GTT-QIN-004 | [Work resolution versus quantum disturbance](QIN-quantum-information/QIN-004-work-resolution/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-QIN-005 | [Static factorization rank versus sequential quantum memory](QIN-quantum-information/QIN-005-sequential-quantum-memory/) | 🔵 In progress | AI planned | — | Quantum Information Processing |
| GTT-QIN-006 | [Identifiability of Hidden Quantum Renewal Instruments](QIN-quantum-information/QIN-006-hidden-renewal-instruments/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-QIN-007 | [Predictive Screens and Reconstruction of Quantum Information](QIN-quantum-information/QIN-007-predictive-screens/) | ⚪ Proposed · In reserve | AI planned | — | Communications in Mathematical Physics |

## Part B — Renewal, Memory and Physical Organization

### V. Renewal Theory and Stochastic Dynamics

When does a return erase the past? How do memory and nonreversibility change extinction times and current fluctuations? [Browse REN](REN-renewal-dynamics/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-REN-001 | [Detecting marked renewal from consecutive waiting times](REN-renewal-dynamics/REN-001-two-gap-renewal/) | ⚪ Proposed | AI planned | — | Journal of Applied Probability |
| GTT-REN-002 | [Additive charges and regeneration](REN-renewal-dynamics/REN-002-additive-charges/) | ⚪ Proposed | AI planned | — | Bernoulli |
| GTT-REN-003 | [Reversible lumpability from discrete observations](REN-renewal-dynamics/REN-003-reversible-lumpability/) | ⚪ Proposed | AI planned | — | Stochastic Processes and their Applications |
| GTT-REN-004 | [Recurrence and exchange rates of tagged pairs](REN-renewal-dynamics/REN-004-tagged-pair-recurrence/) | ⚪ Proposed | AI planned | — | Journal of Applied Probability |
| GTT-REN-005 | [Fluctuation limits of renewal–interchange processes](REN-renewal-dynamics/REN-005-renewal-interchange/) | ⚪ Proposed | AI planned | — | The Annals of Applied Probability |
| GTT-REN-006 | [The physical origin of renewal in closed interacting systems](REN-renewal-dynamics/REN-006-closed-system-renewal/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |
| GTT-REN-007 | [Hidden memory across switching renewal processes](REN-renewal-dynamics/REN-007-switching-renewal/) | ⚪ Proposed | AI planned | — | Bernoulli |
| GTT-REN-008 | [Quantitative Renewal Limits under Fast Environmental Mixing](REN-renewal-dynamics/REN-008-fast-environment-renewal/) | ⚪ Proposed | AI planned | — | Stochastic Processes and their Applications |
| GTT-REN-009 | [Synchronization Laws for Overlapping Renewal Processes](REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) | ⚪ Proposed | AI planned | — | Probability Theory and Related Fields |
| GTT-REN-010 | [Quantitative Universality of Post-Event Survival Laws](REN-renewal-dynamics/REN-010-post-event-survival/) | ⚪ Proposed | AI planned | — | Journal of Statistical Physics |
| GTT-REN-011 | [Finite-Time Extinction and Universal Terminal Scaling in Fractional Memory Dynamics](REN-renewal-dynamics/REN-011-fractional-extinction/) | ⚪ Proposed | AI planned | — | Nonlinearity |
| GTT-REN-012 | [Degenerate Currents and Quantitative Response Completeness in Nonreversible Markov Chains](REN-renewal-dynamics/REN-012-degenerate-currents/) | ⚪ Proposed | AI planned | — | Bernoulli |

### VI. Collective Memory and Persistent Information

How long can a collective system preserve a record, use it and pass its interpretation to a new reader? [Browse MEM](MEM-collective-memory/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-MEM-001 | [Memory lifetimes under correlated renewal](MEM-collective-memory/MEM-001-correlated-renewal/) | ⚪ Proposed | AI planned | — | The Annals of Applied Probability |
| GTT-MEM-002 | [Predictive complexity, decision memory and behavioral utility](MEM-collective-memory/MEM-002-decision-memory/) | ⚪ Proposed | AI planned | — | IEEE Transactions on Information Theory |
| GTT-MEM-003 | [When reading a memory renews it](MEM-collective-memory/MEM-003-renewal-by-reading/) | ⚪ Proposed | AI planned | — | Physical Review Research |
| GTT-MEM-004 | [Preserving information under changing reference frames](MEM-collective-memory/MEM-004-changing-reference-frames/) | ⚪ Proposed | AI planned | — | Journal of Statistical Physics |
| GTT-MEM-005 | [Autonomous self-calibration under internal drift](MEM-collective-memory/MEM-005-autonomous-self-calibration/) | ⚪ Proposed | AI planned | — | PLOS Computational Biology / Physical Review E |
| GTT-MEM-006 | [Local Prediction in Partially Observed Temporal Networks](MEM-collective-memory/MEM-006-local-temporal-prediction/) | ⚪ Proposed | AI planned | — | The Annals of Applied Probability |
| GTT-MEM-007 | [Clock Calibration and the Identifiability of Memory Lifetimes](MEM-collective-memory/MEM-007-clock-calibration/) | ⚪ Proposed · In reserve | AI planned | — | Journal of Applied Probability |

### VII. Self-Organization, Robustness and Physical Selection

Which structures assemble, survive damage and keep working as their material changes? How does the set of competing phases affect selection? [Browse ORG](ORG-self-organization/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ORG-001 | [Resource bounds for autonomous quantum renewal](ORG-self-organization/ORG-001-renewal-resource-bounds/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-ORG-002 | [Selection of redundant quantum architectures under damage](ORG-self-organization/ORG-002-damage-selection/) | ⚪ Proposed | AI planned | — | Physical Review Research |
| GTT-ORG-003 | [Spontaneous assembly of coherent quantum modules](ORG-self-organization/ORG-003-quantum-module-assembly/) | ⚪ Proposed | AI planned | — | Physical Review Research |
| GTT-ORG-004 | [Selection of coherent quantum instruments through material turnover](ORG-self-organization/ORG-004-turnover-selection/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-ORG-005 | [Collective phase order at finite local population](ORG-self-organization/ORG-005-finite-population-order/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |

## Part C — Gauge Fields, Geometry and Continuum Physics

### VIII. Lattice Gauge Theory and Renormalization

How do gauge-field correlations and fluctuations change with coupling strength, system size and coarse graining? [Browse LGT](LGT-lattice-gauge-theory/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-LGT-001 | [Low-temperature covariance in the SU(3) principal chiral model](LGT-lattice-gauge-theory/LGT-001-su3-covariance/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-LGT-002 | [Concentration of Wilson plaquettes](LGT-lattice-gauge-theory/LGT-002-wilson-plaquette-concentration/) | ⚪ Proposed | AI planned | — | Mathematical Physics, Analysis and Geometry |
| GTT-LGT-003 | [Multiscale gauge-field block averages](LGT-lattice-gauge-theory/LGT-003-gauge-block-averages/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-LGT-004 | [Strong-coupling contraction of Wilson transfer operators](LGT-lattice-gauge-theory/LGT-004-wilson-contraction/) | ⚪ Proposed | AI planned | — | Letters in Mathematical Physics |
| GTT-LGT-005 | [Exact Quartic Response under Compact SU(2) Lattice Blocking](LGT-lattice-gauge-theory/LGT-005-quartic-blocking/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-LGT-006 | [Spectral Memory of SU(3) Plaquette Responses](LGT-lattice-gauge-theory/LGT-006-plaquette-memory/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |

### IX. Spectral Theory and the Mass Gap

Which energies, geometric responses and transport corrections can finite measurements resolve? [Browse SPC](SPC-spectral-theory/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-SPC-001 | [Spectral curvature from two-time correlations](SPC-spectral-theory/SPC-001-transfer-multiplet-curvature/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |
| GTT-SPC-002 | [The energy-density threshold and the mass gap](SPC-spectral-theory/SPC-002-energy-density-threshold/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-SPC-003 | [Wilson transfer spectra on growing spatial tori](SPC-spectral-theory/SPC-003-growing-torus-spectra/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-SPC-004 | [The gauge-invariant spectrum of a single SU(3) cube](SPC-spectral-theory/SPC-004-su3-cube/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |
| GTT-SPC-005 | [Certified spectral bounds for non-Abelian transfer operators](SPC-spectral-theory/SPC-005-certified-transfer-spectra/) | ⚪ Proposed | AI planned | — | Journal of Computational Physics |
| GTT-SPC-006 | [From Predictive Dynamics to Spectral Geometry](SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | 🟢 Preprint | Human | [Human-verified](https://hal.science/hal-05752672v1) | Journal of Noncommutative Geometry |
| GTT-SPC-007 | [Geometric Response Beyond Scalar Pressure in Renewal Processes](SPC-spectral-theory/SPC-007-perron-response/) | ⚪ Proposed | AI planned | — | Journal of Statistical Physics |
| GTT-SPC-008 | [Local versus Nonlocal Continuum Corrections on Critical Renewal Networks](SPC-spectral-theory/SPC-008-critical-network-locality/) | ⚪ Proposed · In reserve | AI planned | — | Annales Henri Poincaré |
| GTT-SPC-009 | [Global Sign Selection in Tetrahedral Networks](SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) | ⚪ Proposed | AI planned | — | Journal of Statistical Physics |
| GTT-SPC-010 | [Finite Renormalization Shifts from the Order of Lattice Summation](SPC-spectral-theory/SPC-010-lattice-summation/) | ⚪ Proposed | AI planned | — | Mathematical Physics, Analysis and Geometry |

### X. Emergent Geometry, Matter and Continuum Limits

Which features of geometry and matter can finite observations reconstruct, from directional curvature to relative flavour mixing? [Browse GEO](GEO-emergent-geometry/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-GEO-001 | [Mixed gauge and metric variations of spectral determinants](GEO-emergent-geometry/GEO-001-mixed-determinant-response/) | ⚪ Proposed | AI planned | — | Advances in Theoretical and Mathematical Physics |
| GTT-GEO-002 | [Propagation of curvature compactness](GEO-emergent-geometry/GEO-002-curvature-compactness/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-GEO-003 | [Singular collective field couplings](GEO-emergent-geometry/GEO-003-singular-collective-fields/) | ⚪ Proposed | AI planned | — | Journal of Functional Analysis |
| GTT-GEO-004 | [Dimension-five bilinear matching in background fields](GEO-emergent-geometry/GEO-004-bilinear-matching/) | ⚪ Proposed | AI planned | — | Journal of High Energy Physics |
| GTT-GEO-005 | [Conformal Hessian bounds on cyclic lattices](GEO-emergent-geometry/GEO-005-conformal-hessians/) | ⚪ Proposed | AI planned | — | Journal of Statistical Physics |
| GTT-GEO-006 | [Constraint correction near gauge stabilizers](GEO-emergent-geometry/GEO-006-gauge-stabilizers/) | ⚪ Proposed | AI planned | — | Classical and Quantum Gravity |
| GTT-GEO-007 | [Symmetry enhancement in multiscale incidence structures](GEO-emergent-geometry/GEO-007-incidence-symmetry/) | ⚪ Proposed | AI planned | — | Linear Algebra and its Applications |
| GTT-GEO-008 | [Renewal Geometry and the Emergence of Lorentzian Spacetime](GEO-emergent-geometry/GEO-008-emergent-spacetime/) | 🟢 Preprint | Human | [Human-verified](https://hal.science/hal-05744772v2) | Classical and Quantum Gravity |
| GTT-GEO-009 | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) | 🟢 Preprint | Human | [Human-verified](https://hal.science/hal-05755429v1) | Advances in Theoretical and Mathematical Physics |
| GTT-GEO-010 | [Variational Closure of Finite Einstein-Standard-Model Actions](GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) | 🟢 Preprint | Human | [Human-verified](https://hal.science/hal-05755431v1) | Communications in Mathematical Physics |
| GTT-GEO-011 | [Beyond Spectral Geometry: A Common Predictive Origin of Noncommutative Geometry and Lorentzian Spacetime](GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-GEO-012 | [Ricci Tensor Tomography from Calibrated Causal Diamonds](GEO-emergent-geometry/GEO-012-ricci-tomography/) | ⚪ Proposed | AI planned | — | Classical and Quantum Gravity |
| GTT-GEO-013 | [Tetrahedral Cycle Geometry and the Limits of Flavour Reconstruction](GEO-emergent-geometry/GEO-013-tetrahedral-flavour/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |
| GTT-GEO-014 | [Ward Identities after Spectral Truncation](GEO-emergent-geometry/GEO-014-ward-truncation/) | ⚪ Proposed | AI planned | — | Letters in Mathematical Physics |

## Part D — Mathematical Structures and Arithmetic

### XI. Symplectic Dynamics and Arithmetic Reconstruction

Which mathematical structures can finite observations recover, and when do arithmetic constraints obstruct reconstruction or control? [Browse ARI](ARI-arithmetic-reconstruction/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ARI-001 | [Recovering symplectic intertwiners from return matrices](ARI-arithmetic-reconstruction/ARI-001-symplectic-returns/) | ⚪ Proposed | AI planned | — | Linear Algebra and its Applications |
| GTT-ARI-002 | [Cohomological obstructions to symplectic lifting](ARI-arithmetic-reconstruction/ARI-002-symplectic-lifting/) | ⚪ Proposed | AI planned | — | Journal of Algebra |
| GTT-ARI-003 | [Frobenius rigidity and common markings](ARI-arithmetic-reconstruction/ARI-003-frobenius-markings/) | ⚪ Proposed | AI planned | — | International Journal of Number Theory |
| GTT-ARI-004 | [Dense symplectic control and arithmetic obstructions](ARI-arithmetic-reconstruction/ARI-004-symplectic-control/) | ⚪ Proposed | AI planned | — | SIAM Journal on Control and Optimization |

### XII. Analytic Number Theory and Spectral Methods

How much can finite calculations tell us about zeros, prime correlations and spectral positivity? These six proposals separate finite theorems from claims that require uniform estimates as the support, degree or modulus grows. [Browse ANT](ANT-analytic-number-theory/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ANT-001 | [Sharp real-rootedness thresholds under polynomial heat flow](ANT-analytic-number-theory/ANT-001-polynomial-heat-flow/) | ⚪ Proposed | AI planned | — | Constructive Approximation |
| GTT-ANT-002 | [Maximal reciprocal Möbius sums and shifted prime correlations](ANT-analytic-number-theory/ANT-002-reciprocal-mobius-sums/) | ⚪ Proposed | AI planned | — | International Mathematics Research Notices |
| GTT-ANT-003 | [Certified Weil positivity for Dirichlet L-functions](ANT-analytic-number-theory/ANT-003-dirichlet-weil-positivity/) | ⚪ Proposed | AI planned | — | Mathematics of Computation |
| GTT-ANT-004 | [The cost of positive spectral interpolation](ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/) | ⚪ Proposed | AI planned | — | Journal of Approximation Theory |
| GTT-ANT-005 | [Gaussian evolution and positivity thresholds of Weil forms](ANT-analytic-number-theory/ANT-005-gaussian-weil-evolution/) | ⚪ Proposed | AI planned | — | Journal of Number Theory |
| GTT-ANT-006 | [Logarithmic displacement of critical points in growing Hermite blocks](ANT-analytic-number-theory/ANT-006-hermite-critical-points/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Analysis and Applications |

### XIII. Nonlinear Partial Differential Equations

How does nonlinear transfer across Fourier scales constrain the growth of a critical norm? [Browse PDE](PDE-nonlinear-equations/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-PDE-001 | [Necessary Spectral Transfer for Critical Sobolev Growth in Navier–Stokes](PDE-nonlinear-equations/PDE-001-critical-spectral-transfer/) | ⚪ Proposed · In reserve | AI planned | — | Nonlinearity |

### XIV. Algebraic Geometry and Deformation Theory

Which possible obstruction directions occur in actual deformations of sheaves and complexes? [Browse ALG](ALG-algebraic-geometry/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ALG-001 | [Semiregularity Obstructions on Abelian Fourfolds](ALG-algebraic-geometry/ALG-001-semiregularity-fourfolds/) | ⚪ Proposed · In reserve | AI planned | — | Algebraic Geometry |

## Shared tests

- **Arithmetic and spectral estimates (ANT).** Record the range of every maximum and the dependence of error terms on support, degree, conductor and modulus. Test the finite statement independently. Identify the estimate still needed to pass to a growing family. [Starting points and checks](ANT-analytic-number-theory/README.md#where-to-begin)

- **Response equivalence (OPR and GTT-REN-007).** Specify the observers, time window and allowed continuations. Match the stated statistics exactly, then give a permitted experiment that separates the histories. Distinguish an event subsequence from a marginal trajectory of a fixed set of constituents.
- **Persistence (MEM and GTT-ORG-005).** Specify which relation must survive, which resources change and which question arrives after replacement. Report the first loss separately from later recovery. State the order of the population, volume and time limits.
- **Joint geometry ([GTT-GEO-011](GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/)).** Construct the [spectral triple](SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) and [Lorentzian data](GEO-emergent-geometry/GEO-008-emergent-spacetime/) from the same calibrated process. Hold both outputs fixed and test whether a directed observation can still distinguish the histories.

### Tests for the archive studies

- **Selection and observation.** For [GTT-SPC-009](SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) report absolute transmitted weight alongside the conditional fraction. Compare the disappearance of a response mode in [GTT-LGT-006](LGT-lattice-gauge-theory/LGT-006-plaquette-memory/) with the full-sector bound in [GTT-LGT-004](LGT-lattice-gauge-theory/LGT-004-wilson-contraction/).
- **Order of operations.** In [GTT-LGT-005](LGT-lattice-gauge-theory/LGT-005-quartic-blocking/) hold blocking depth fixed before expanding the integral. In [GTT-GEO-014](GEO-emergent-geometry/GEO-014-ward-truncation/) specify when the projector moves. In [GTT-SPC-010](SPC-spectral-theory/SPC-010-lattice-summation/) specify the exhaustion before attributing a finite discrepancy to the field theory.
- **Reserve criteria.** Record an actual first loss in [GTT-MEM-007](MEM-collective-memory/MEM-007-clock-calibration/), a dynamically realized transfer in [GTT-PDE-001](PDE-nonlinear-equations/PDE-001-critical-spectral-transfer/) and an actual obstruction space in [GTT-ALG-001](ALG-algebraic-geometry/ALG-001-semiregularity-fourfolds/). Each calculation in the folder illustrates a weaker preliminary test.

### Tests for the renewal studies

- **Hidden records.** Compare fixed-time and stopped observations in [GTT-OPR-009](OPR-operational-reconstruction/OPR-009-record-orientation/). For [GTT-QIN-006](QIN-quantum-information/QIN-006-hidden-renewal-instruments/) retain every unresolved branch, then test the reference separately in [GTT-QIN-007](QIN-quantum-information/QIN-007-predictive-screens/).
- **Currents.** Use [GTT-REN-012](REN-renewal-dynamics/REN-012-degenerate-currents/) to test for an exact telescoping term before estimating a fourth cumulant in [GTT-SPC-008](SPC-spectral-theory/SPC-008-critical-network-locality/). Check the loop order of [GTT-SPC-007](SPC-spectral-theory/SPC-007-perron-response/) and the counted orientation of [GTT-MIC-007](MIC-microscopic-interactions/MIC-007-coherent-phase-selection/) separately.
- **Inversion and limits.** Record the smallest singular value of the measurement design in [GTT-GEO-012](GEO-emergent-geometry/GEO-012-ricci-tomography/) and the spectral gaps of both sectors in [GTT-GEO-013](GEO-emergent-geometry/GEO-013-tetrahedral-flavour/). For [GTT-REN-011](REN-renewal-dynamics/REN-011-fractional-extinction/) report uncertainty in the extinction time before fitting a terminal coefficient.

### Temporal records and predictive state

The seven temporal studies share examples. Each has its own mathematical question and a criterion for combining the work with an existing paper.

- **Time scales.** [GTT-REN-008](REN-renewal-dynamics/REN-008-fast-environment-renewal/) bounds the error for a block of marked gaps. [GTT-OPR-006](OPR-operational-reconstruction/OPR-006-predictive-state-limits/) asks how long a record must be to distinguish preparations. Use the same reset model and report how the event count, time horizon and mixing time scale together.
- **Observation and control.** [GTT-OPR-007](OPR-operational-reconstruction/OPR-007-observation-renormalization/) changes which events are recorded. [GTT-REN-010](REN-renewal-dynamics/REN-010-post-event-survival/) changes the physical intensity after preparation. [GTT-OPR-008](OPR-operational-reconstruction/OPR-008-predictive-calibration/) propagates uncertainty from measured experimental probabilities to future controlled predictions. State which changes affect the dynamics and which affect only the log.
- **Shared resets.** [GTT-REN-009](REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) measures coincidence frequencies on a fixed graph. [GTT-MEM-006](MEM-collective-memory/MEM-006-local-temporal-prediction/) bounds forecast error after discarding distant observations. Keep the complete event trace as a benchmark and disclose the information given to each predictor.

Record the preparation, observation window, censoring, missing labels and failure probability for every comparison. The temporal ranks apply within these seven proposals. Their source passages identify separate working TeX notes by filename, line range and mathematical label. These references describe starting calculations for independent checks.

### Autonomous quantum dynamics

- **Record-dependent replacement (GTT-MIC-006).** Keep the same graph and deadline for all command words. Test the signed cross terms and the displaced clients together. Pair real offers only within uninterrupted runs of replace commands. Count unreadable outcomes as failures.
- **Timing and control (GTT-CTL-002, GTT-CTL-003, GTT-MIC-003, GTT-MIC-004).** Use the same ports, input code and reference across comparisons. Establish what the prepared graph can implement, then test a second request and intermediate times. Report any external trigger or phase reference. Compare a continuing carrier with jointly prepared replacements at the same timing offsets.
- **Renewal and orientation (GTT-ORG-001, GTT-CTL-004, GTT-REN-006).** Keep the old client, its reference and every failure record through replacement. Measure the event law, accessible frame and total resource cost separately. Compare exact archive sizes with a continuing client and fresh clients. Distinguish a supplied pointer, its transmission and recovery from local formation.
- **Formation and selection (GTT-ORG-002, GTT-ORG-003, GTT-ORG-004).** Count all attempted assemblies. Measure service and survival before classifying the operation. Compare four and six outlets first, then compare phases at fixed outlet count. Keep the driven and closed cohorts separate. Test invasion against discrete and continuous phase choices under the same fault route.
- **Transport and readout.** In [GTT-MIC-005](MIC-microscopic-interactions/MIC-005-quantum-relay-width/) vary the number of independent strips per handoff and allow a joint receiver. In [GTT-CTL-005](CTL-quantum-control/CTL-005-direction-discrimination/) send a single translated packet and vary the range of the measurement effect. Publish errors against these two resource axes separately. [GTT-CTL-004](CTL-quantum-control/CTL-004-reference-frame-formation/) uses both as controls for spontaneous orientation.

For a common finite control, use an open two-rail ladder with intact rails and independent rungs present with probability 17/20. Freeze the graph before each run. On hard-core sites use $H=-\sum_{\{i,j\}\in E}(a_i^\dagger a_j+a_j^\dagger a_i+n_i n_j)$ in units with $\hbar=1$. Report the preparation, active sector, clock, readout and elapsed time. This benchmark supplies the geometry. A moving assembly, a maintained bath or an externally switched coupling needs its own model description and resource account.

For a joint claim, identify the same host, preparation, intervention and deadline in all contributing studies. Publish the failures alongside the successful cases. The original proposals link to V158. The updated plans also identify V160 and the working notes by filename and section. Record the source version used for any replication and flag unavailable data.

## Preparing a paper

Read the [publication guide](../PUBLICATION_GUIDE.md) and [templates](../templates/) before drafting. For AI projects, use the proposal README and the linked LaTeX passages as inputs to [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). Record the source commit and identify inherited claims, unresolved estimates and comparisons with prior work. For proposals GTT-REN-001, GTT-REN-002, GTT-QIN-002, GTT-REN-003 and GTT-REN-005, check the existing renewal manuscripts for overlap before opening a separate submission.

The original plan refers to V157 under key **G**. The corresponding project pages link to **V158** with source ranges and labels. For the twelve response and memory proposals, start with each plan’s source passages. The companion notes in `tn-prx-latex` are pinned to a specific revision and require separate repository access. For long files that GitHub cannot preview, search the local LaTeX source for the label printed next to the link. Source keys **Y**, **S** and **A** refer to the Yang–Mills, Standard Model–Einstein and arithmetic manuscripts in [draft_notes](../draft_notes/).

For eligible AI manuscripts, the plan is to release each reviewed version on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). Update the status in the project README, its series README, this catalogue, the registry and the [repository overview](../README.md) when the evidence changes. Record each public link, version and date in the individual project folder.
