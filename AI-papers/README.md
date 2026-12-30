# Grand Tensor Research Programme

*Independent Studies in Mathematical Physics and Quantum Information*

[The Grand Tensor](../README.md) · [Research areas](#research-areas) · [Publication status](#publication-status) · [Shared tests](#shared-tests) · [Existing preprints](#existing-preprints) · [Publication guide](../PUBLICATION_GUIDE.md)

How can elementary interactions generate persistent physical structures? These 43 studies examine the roles of quantum memory, renewal and physical selection, then ask how much of geometry and field theory can be reconstructed from finite observations. Each study aims to establish an independently checkable result with explicit assumptions and reproducible evidence.

**AI authorship and verification.** Grand Tensor AI is the research agent identity used for AI-generated manuscripts. Each manuscript has its own authorship, verification and review record. The [four human-verified preprints](#existing-preprints) form a separate collection. Journal names below indicate intended venues.

## Research areas

| Research area | Paper IDs | Count |
| --- | --- | ---: |
| **A. Microscopic Foundations** | | **13** |
| [I. Microscopic Interactions and Emergent Quantum Dynamics](#i-microscopic-interactions-and-emergent-quantum-dynamics) | 03, 27, 39, 43 | 4 |
| [II. Quantum Control, Symmetry and Reference Frames](#ii-quantum-control-symmetry-and-reference-frames) | 29, 34, 36, 37 | 4 |
| [III. Quantum Memory, Measurement and Information](#iii-quantum-memory-measurement-and-information) | 01, 19, 25, 30, 31 | 5 |
| **B. Renewal and Physical Organization** | | **10** |
| [IV. Renewal Theory and Stochastic Dynamics](#iv-renewal-theory-and-stochastic-dynamics) | 04, 07, 26, 28, 32, 41 | 6 |
| [V. Self-Organization, Robustness and Physical Selection](#v-self-organization-robustness-and-physical-selection) | 35, 38, 40, 42 | 4 |
| **C. Gauge Fields, Geometry and Continuum Physics** | | **16** |
| [VI. Lattice Gauge Theory and Renormalization](#vi-lattice-gauge-theory-and-renormalization) | 02, 13, 16, 17 | 4 |
| [VII. Spectral Theory and the Mass Gap](#vii-spectral-theory-and-the-mass-gap) | 05, 08, 09, 14, 15 | 5 |
| [VIII. Emergent Geometry, Matter and Continuum Limits](#viii-emergent-geometry-matter-and-continuum-limits) | 10, 11, 12, 18, 20, 21, 33 | 7 |
| **D. Mathematical Structures and Arithmetic** | | **4** |
| [IX. Symplectic Dynamics and Arithmetic Reconstruction](#ix-symplectic-dynamics-and-arithmetic-reconstruction) | 06, 22, 23, 24 | 4 |
| **Total** | | **43** |

## Publication status

| Status | Meaning |
| --- | --- |
| ⚪ Proposed | A research plan is available. |
| 🔵 In progress | Mathematical or computational investigation has begun. |
| 🟣 Manuscript | A complete draft is available in the project folder. |
| 🟠 Under review | Scientific review is underway. The project record identifies the review process. |
| 🟢 Preprint | A public version is available at the linked repository or preprint server. |
| ✅ Published | A peer-reviewed article has appeared. |

[GTT-001](01-causal-quantum-stopping/) has a [complete manuscript](01-causal-quantum-stopping/paper/main.pdf) and an [automated review](01-causal-quantum-stopping/review/report.md). Its conclusions await independent verification. [GTT-031](31-sequential-quantum-memory/) is investigating the gap between static dimension and sequential memory.

The two-digit folder prefix fixes each series ID. For example, folder 03 corresponds to GTT-003. Individual project pages retain their original research ranks and effort estimates. The [original programme](../draft_notes/Publication_Programme.pdf) and its [LaTeX source](../draft_notes/Publication_Programme.tex) cover IDs 01–33. IDs 34–43 have a separate planning order.

## How the areas connect

The arrows show research questions that connect the areas. Whether a single microscopic law realizes the whole sequence remains open.

```mermaid
flowchart TD
    I["I. Microscopic interactions"] --> II["II. Control and reference frames"]
    I --> III["III. Quantum memory"]
    I --> IV["IV. Renewal theory"]
    II --> V["V. Physical selection"]
    III --> V
    IV --> V
    V --> GT["Grand Tensor"]
    IX["IX. Arithmetic reconstruction"] -.-> GT
    GT --> VI["VI. Lattice gauge theory"]
    GT --> VII["VII. Spectral theory"]
    GT --> VIII["VIII. Geometry and matter"]
    VI --> VII
    VI --> VIII
    style GT fill:#16365c,color:#fff,stroke:#16365c
```

## Where to begin

For a first proof check, examine the simultaneous deadlines in [GTT-001](01-causal-quantum-stopping/) or the longest wavelength in [GTT-002](02-su3-covariance/). For autonomous dynamics, start with [GTT-034](34-quantum-start-cost/) and [GTT-036](36-symmetry-accessibility/). One asks how a device learns when to act. The other asks which operations its symmetries permit.

The [first twelve weeks](../draft_notes/Publication_Programme.pdf#page=22) give the original schedule for one researcher. The first cycle envisaged three to five submissions. Related studies may be combined when their results share the same proof.

## Part A — Microscopic Foundations

### I. Microscopic Interactions and Emergent Quantum Dynamics

How can simple interactions keep particles in contact, implement quantum operations and generate an effective Hamiltonian?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-003 | [Persistent contact of hard-core bosons on line graphs](03-line-graph-contact/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-027 | [Detecting the sign of a microscopic interaction](27-interaction-sign/) | ⚪ Proposed | Physical Review A |
| GTT-039 | [Universality of quantum instruments on unweighted graphs](39-unweighted-instruments/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-043 | [Emergence of effective Hamiltonians from autonomous collisions](43-collision-hamiltonians/) | ⚪ Proposed | Annales Henri Poincaré |

### II. Quantum Control, Symmetry and Reference Frames

What resources let a device establish a time origin, distinguish equivalent paths and pass a reference frame to another device?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-029 | [Optimal recovery with finite quantum charge references](29-finite-charge-references/) | ⚪ Proposed | Physical Review A |
| GTT-034 | [The physical cost of starting an autonomous quantum operation](34-quantum-start-cost/) | ⚪ Proposed | Quantum |
| GTT-036 | [Symmetry protection versus computational accessibility](36-symmetry-accessibility/) | ⚪ Proposed | Physical Review A |
| GTT-037 | [Spontaneous reference-frame formation in quantum matter](37-reference-frame-formation/) | ⚪ Proposed | New Journal of Physics |

### III. Quantum Memory, Measurement and Information

How much memory does a process require, and what can an observer learn without disturbing its future evolution?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-001 | [Quadratic coherent memory for simultaneous quantum reset deadlines](01-causal-quantum-stopping/) | 🟣 Manuscript v1 | Quantum |
| GTT-019 | [Fisher information in restricted source families](19-restricted-source-information/) | ⚪ Proposed | Electronic Journal of Statistics |
| GTT-025 | [Certification of heralded coherent quantum operations](25-heralded-source-tests/) | ⚪ Proposed | Quantum Information and Computation |
| GTT-030 | [Work resolution versus quantum disturbance](30-work-resolution/) | ⚪ Proposed | Quantum |
| GTT-031 | [Static factorization rank versus sequential quantum memory](31-sequential-quantum-memory/) | 🔵 In progress | Quantum Information Processing |

## Part B — Renewal and Physical Organization

### IV. Renewal Theory and Stochastic Dynamics

When does a return erase the influence of earlier events, and how can observations distinguish regeneration from recurrence?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-004 | [Detecting marked renewal from consecutive waiting times](04-two-gap-renewal/) | ⚪ Proposed | Journal of Applied Probability |
| GTT-007 | [Additive charges and regeneration](07-additive-charges/) | ⚪ Proposed | Bernoulli |
| GTT-026 | [Reversible lumpability from discrete observations](26-reversible-lumpability/) | ⚪ Proposed | Stochastic Processes and their Applications |
| GTT-028 | [Recurrence and exchange rates of tagged pairs](28-tagged-pair-recurrence/) | ⚪ Proposed | Journal of Applied Probability |
| GTT-032 | [Fluctuation limits of renewal–interchange processes](32-renewal-interchange/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-041 | [The physical origin of renewal in closed interacting systems](41-closed-system-renewal/) | ⚪ Proposed | Journal of Mathematical Physics |

### V. Self-Organization, Robustness and Physical Selection

Which structures assemble, survive damage and continue to function as their material components change?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-035 | [Resource bounds for autonomous quantum renewal](35-renewal-resource-bounds/) | ⚪ Proposed | Quantum |
| GTT-038 | [Selection of redundant quantum architectures under damage](38-damage-selection/) | ⚪ Proposed | Physical Review Research |
| GTT-040 | [Spontaneous assembly of coherent quantum modules](40-quantum-module-assembly/) | ⚪ Proposed | Physical Review Research |
| GTT-042 | [Selection of coherent quantum instruments through material turnover](42-turnover-selection/) | ⚪ Proposed | Quantum |

## Part C — Gauge Fields, Geometry and Continuum Physics

### VI. Lattice Gauge Theory and Renormalization

How do gauge-field correlations and fluctuations change with coupling strength, system size and coarse graining?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-002 | [Low-temperature covariance in the SU(3) principal chiral model](02-su3-covariance/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-013 | [Concentration of Wilson plaquettes](13-wilson-plaquette-concentration/) | ⚪ Proposed | Mathematical Physics, Analysis and Geometry |
| GTT-016 | [Multiscale gauge-field block averages](16-gauge-block-averages/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-017 | [Strong-coupling contraction of Wilson transfer operators](17-wilson-contraction/) | ⚪ Proposed | Letters in Mathematical Physics |

### VII. Spectral Theory and the Mass Gap

Which energy scales can local measurements reveal, and how accurately can finite calculations resolve the spectrum?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-005 | [Spectral curvature from two-time correlations](05-transfer-multiplet-curvature/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-008 | [The energy-density threshold and the mass gap](08-energy-density-threshold/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-009 | [Wilson transfer spectra on growing spatial tori](09-growing-torus-spectra/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-014 | [The gauge-invariant spectrum of a single SU(3) cube](14-su3-cube/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-015 | [Certified spectral bounds for non-Abelian transfer operators](15-certified-transfer-spectra/) | ⚪ Proposed | Journal of Computational Physics |

### VIII. Emergent Geometry, Matter and Continuum Limits

When do finite descriptions of geometry and matter have stable symmetries, controlled responses and consistent continuum limits?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-010 | [Mixed gauge and metric variations of spectral determinants](10-mixed-determinant-response/) | ⚪ Proposed | Advances in Theoretical and Mathematical Physics |
| GTT-011 | [Propagation of curvature compactness](11-curvature-compactness/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-012 | [Singular collective field couplings](12-singular-collective-fields/) | ⚪ Proposed | Journal of Functional Analysis |
| GTT-018 | [Dimension-five bilinear matching in background fields](18-bilinear-matching/) | ⚪ Proposed | Journal of High Energy Physics |
| GTT-020 | [Conformal Hessian bounds on cyclic lattices](20-conformal-hessians/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-021 | [Constraint correction near gauge stabilizers](21-gauge-stabilizers/) | ⚪ Proposed | Classical and Quantum Gravity |
| GTT-033 | [Symmetry enhancement in multiscale incidence structures](33-incidence-symmetry/) | ⚪ Proposed | Linear Algebra and its Applications |

## Part D — Mathematical Structures and Arithmetic

### IX. Symplectic Dynamics and Arithmetic Reconstruction

Which mathematical structures can finite observations recover, and when do arithmetic constraints obstruct reconstruction or control?

| ID | Paper | Status | Target journal |
| --- | --- | --- | --- |
| GTT-006 | [Recovering symplectic intertwiners from return matrices](06-symplectic-returns/) | ⚪ Proposed | Linear Algebra and its Applications |
| GTT-022 | [Cohomological obstructions to symplectic lifting](22-symplectic-lifting/) | ⚪ Proposed | Journal of Algebra |
| GTT-023 | [Frobenius rigidity and common markings](23-frobenius-markings/) | ⚪ Proposed | International Journal of Number Theory |
| GTT-024 | [Dense symplectic control and arithmetic obstructions](24-symplectic-control/) | ⚪ Proposed | SIAM Journal on Control and Optimization |

<a name="vi-upstream-physics"></a>

## Shared tests

- **Timing and control (34, 36, 39, 43).** Use the same ports, input code and reference across comparisons. Establish what the prepared graph can implement, then test a second request and intermediate times. Report any external trigger or phase reference.
- **Renewal and orientation (35, 37, 41).** Keep the old client, its reference and every failure record through replacement. Measure the event law, accessible frame and total resource cost separately. Test whether the original material can be removed without changing the next call.
- **Formation and selection (38, 40, 42).** Count all attempted assemblies. Measure service and survival before classifying the operation. Compare four and six outlets first, then compare phases at fixed outlet count. Keep a failed assembly distinct from a working device that loses in competition.

For a common finite control, use an open two-rail ladder with intact rails and independent rungs present with probability 17/20. Freeze the graph before each run. On hard-core sites use $H=-\sum_{\{i,j\}\in E}(a_i^\dagger a_j+a_j^\dagger a_i+n_i n_j)$ in units with $\hbar=1$. Report the preparation, active sector, clock, readout and elapsed time. This benchmark supplies the geometry. A moving assembly, a maintained bath or an externally switched coupling needs its own model description and resource account.

For a joint claim, identify the same host, preparation, intervention and deadline in all contributing studies. Publish the failures alongside the successful cases. The linked V158 passages provide starting points for the proposed extensions.

## Existing preprints

The [human-verified collection](../Human-verified-papers/) preserves the four HAL deposits, the working LaTeX and the corresponding formalization links. The letters retain their original meaning in every project plan.

| ID | Preprint | HAL record | Deposited PDF |
| --- | --- | --- | --- |
| D | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](../Human-verified-papers/D-action-multiplicity-duality/) | [hal-05755429v1](https://hal.science/hal-05755429v1) | [PDF](../Human-verified-papers/D-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| V | [Variational Closure of Finite Einstein-Standard-Model Actions](../Human-verified-papers/V-variational-closure-einstein-sm/) | [hal-05755431v1](https://hal.science/hal-05755431v1) | [PDF](../Human-verified-papers/V-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |
| P | [From Predictive Dynamics to Spectral Geometry](../Human-verified-papers/P-predictive-spectral-geometry/) | [hal-05752672v1](https://hal.science/hal-05752672v1) | [PDF](../Human-verified-papers/P-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| L | [Renewal Geometry and the Emergence of Lorentzian Spacetime](../Human-verified-papers/L-emergent-spacetime/) | [hal-05744772v2](https://hal.science/hal-05744772v2) | [PDF](../Human-verified-papers/L-emergent-spacetime/hal/hal-05744772v2.pdf) |

## Preparing a paper

Read the [publication guide](../PUBLICATION_GUIDE.md) and [templates](../templates/) before drafting. Use the proposal README and the linked LaTeX passages as inputs to [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). Record the source commit and identify inherited claims, unresolved estimates and comparisons with prior work. For proposals 04, 07, 19, 26 and 32, check the existing renewal manuscripts for overlap before opening a separate submission.

The original plan refers to V157 under key **G**. The project pages link to **V158** with source ranges and labels. For long files that GitHub cannot preview, search the local LaTeX source for the label printed next to the link. Source keys **Y**, **S** and **A** refer to the Yang–Mills, Standard Model–Einstein and arithmetic manuscripts in [draft_notes](../draft_notes/).

As papers are completed and reviewed, the plan is to release them individually on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). Update the status in both the project README and this index when the evidence changes. Record each public link, version and date in the individual project folder.
