# Grand Tensor Research Programme

*Independent Studies in Mathematical Physics and Quantum Information*

[The Grand Tensor](../README.md) · [Research areas](#research-areas) · [Publication status](#publication-status) · [Shared tests](#shared-tests) · [Existing preprints](#existing-preprints) · [Publication guide](../PUBLICATION_GUIDE.md)

How can elementary interactions generate persistent physical structures? These 47 studies examine the roles of quantum memory, renewal and physical selection, then ask how much of geometry and field theory can be reconstructed from finite observations. Each study aims to establish an independently checkable result with explicit assumptions and reproducible evidence.

**One catalogue, nine scientific areas.** Each paper appears once under its primary subject. The [AI project index](../AI-papers/) and [human-verified index](../Human-verified-papers/) link to the same records. Grand Tensor AI identifies the research agent for AI-generated manuscripts. “AI planned” describes the research plan. A dash means no review is recorded. Human verification applies only to the linked HAL version and does not imply peer review. Journal names indicate possible venues.

## Research areas

| Research area | Series directory | Count |
| --- | --- | ---: |
| **A. Microscopic Foundations** | | **13** |
| [I. Microscopic Interactions and Emergent Quantum Dynamics](#i-microscopic-interactions-and-emergent-quantum-dynamics) | [MIC](MIC-microscopic-interactions/) | 4 |
| [II. Quantum Control, Symmetry and Reference Frames](#ii-quantum-control-symmetry-and-reference-frames) | [CTL](CTL-quantum-control/) | 4 |
| [III. Quantum Memory, Measurement and Information](#iii-quantum-memory-measurement-and-information) | [QIN](QIN-quantum-information/) | 5 |
| **B. Renewal and Physical Organization** | | **10** |
| [IV. Renewal Theory and Stochastic Dynamics](#iv-renewal-theory-and-stochastic-dynamics) | [REN](REN-renewal-dynamics/) | 6 |
| [V. Self-Organization, Robustness and Physical Selection](#v-self-organization-robustness-and-physical-selection) | [ORG](ORG-self-organization/) | 4 |
| **C. Gauge Fields, Geometry and Continuum Physics** | | **20** |
| [VI. Lattice Gauge Theory and Renormalization](#vi-lattice-gauge-theory-and-renormalization) | [LGT](LGT-lattice-gauge-theory/) | 4 |
| [VII. Spectral Theory and the Mass Gap](#vii-spectral-theory-and-the-mass-gap) | [SPC](SPC-spectral-theory/) | 6 |
| [VIII. Emergent Geometry, Matter and Continuum Limits](#viii-emergent-geometry-matter-and-continuum-limits) | [GEO](GEO-emergent-geometry/) | 10 |
| **D. Mathematical Structures and Arithmetic** | | **4** |
| [IX. Symplectic Dynamics and Arithmetic Reconstruction](#ix-symplectic-dynamics-and-arithmetic-reconstruction) | [ARI](ARI-arithmetic-reconstruction/) | 4 |
| **Total** | | **47** |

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

Each paper keeps its **GTT-XXX-NNN** ID. Numbers advance independently within each series. The [registry](../registry.json) maps old IDs and paths to current ones. See the [naming guide](../PUBLICATION_GUIDE.md#paper-identifiers) for new entries. The old GTT-001 directory preserves the links embedded in its v1 PDF.

The [original programme](../draft_notes/Publication_Programme.pdf) and its [LaTeX source](../draft_notes/Publication_Programme.tex) use the original numbers 01–33. Proposals 34–43 have a separate planning order. Research ranks and effort estimates remain on each project page.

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

For a first proof check, examine the simultaneous deadlines in [GTT-QIN-001](QIN-quantum-information/QIN-001-causal-quantum-stopping/) or the longest wavelength in [GTT-LGT-001](LGT-lattice-gauge-theory/LGT-001-su3-covariance/). For autonomous dynamics, start with [GTT-CTL-002](CTL-quantum-control/CTL-002-quantum-start-cost/) and [GTT-CTL-003](CTL-quantum-control/CTL-003-symmetry-accessibility/). One asks how a device learns when to act. The other asks which operations its symmetries permit.

The [first twelve weeks](../draft_notes/Publication_Programme.pdf#page=22) give the original schedule for one researcher. The first cycle envisaged three to five submissions. Related studies may be combined when their results share the same proof.

## Part A — Microscopic Foundations

### I. Microscopic Interactions and Emergent Quantum Dynamics

How can simple interactions keep particles in contact, implement quantum operations and generate an effective Hamiltonian? [Browse MIC](MIC-microscopic-interactions/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-MIC-001 | [Persistent contact of hard-core bosons on line graphs](MIC-microscopic-interactions/MIC-001-line-graph-contact/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-MIC-002 | [Detecting the sign of a microscopic interaction](MIC-microscopic-interactions/MIC-002-interaction-sign/) | ⚪ Proposed | AI planned | — | Physical Review A |
| GTT-MIC-003 | [Universality of quantum instruments on unweighted graphs](MIC-microscopic-interactions/MIC-003-unweighted-instruments/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-MIC-004 | [Emergence of effective Hamiltonians from autonomous collisions](MIC-microscopic-interactions/MIC-004-collision-hamiltonians/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |

### II. Quantum Control, Symmetry and Reference Frames

What resources let a device establish a time origin, distinguish equivalent paths and pass a reference frame to another device? [Browse CTL](CTL-quantum-control/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-CTL-001 | [Optimal recovery with finite quantum charge references](CTL-quantum-control/CTL-001-finite-charge-references/) | ⚪ Proposed | AI planned | — | Physical Review A |
| GTT-CTL-002 | [The physical cost of starting an autonomous quantum operation](CTL-quantum-control/CTL-002-quantum-start-cost/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-CTL-003 | [Symmetry protection versus computational accessibility](CTL-quantum-control/CTL-003-symmetry-accessibility/) | ⚪ Proposed | AI planned | — | Physical Review A |
| GTT-CTL-004 | [Spontaneous reference-frame formation in quantum matter](CTL-quantum-control/CTL-004-reference-frame-formation/) | ⚪ Proposed | AI planned | — | New Journal of Physics |

### III. Quantum Memory, Measurement and Information

How much memory does a process require, and what can an observer learn without disturbing its future evolution? [Browse QIN](QIN-quantum-information/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-QIN-001 | [Quadratic coherent memory for simultaneous quantum reset deadlines](QIN-quantum-information/QIN-001-causal-quantum-stopping/) | 🟣 Manuscript v1 | AI | [Automated review](QIN-quantum-information/QIN-001-causal-quantum-stopping/review/report.md) | Quantum |
| GTT-QIN-002 | [Fisher information in restricted source families](QIN-quantum-information/QIN-002-restricted-source-information/) | ⚪ Proposed | AI planned | — | Electronic Journal of Statistics |
| GTT-QIN-003 | [Certification of heralded coherent quantum operations](QIN-quantum-information/QIN-003-heralded-source-tests/) | ⚪ Proposed | AI planned | — | Quantum Information and Computation |
| GTT-QIN-004 | [Work resolution versus quantum disturbance](QIN-quantum-information/QIN-004-work-resolution/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-QIN-005 | [Static factorization rank versus sequential quantum memory](QIN-quantum-information/QIN-005-sequential-quantum-memory/) | 🔵 In progress | AI planned | — | Quantum Information Processing |

## Part B — Renewal and Physical Organization

### IV. Renewal Theory and Stochastic Dynamics

When does a return erase the influence of earlier events, and how can observations distinguish regeneration from recurrence? [Browse REN](REN-renewal-dynamics/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-REN-001 | [Detecting marked renewal from consecutive waiting times](REN-renewal-dynamics/REN-001-two-gap-renewal/) | ⚪ Proposed | AI planned | — | Journal of Applied Probability |
| GTT-REN-002 | [Additive charges and regeneration](REN-renewal-dynamics/REN-002-additive-charges/) | ⚪ Proposed | AI planned | — | Bernoulli |
| GTT-REN-003 | [Reversible lumpability from discrete observations](REN-renewal-dynamics/REN-003-reversible-lumpability/) | ⚪ Proposed | AI planned | — | Stochastic Processes and their Applications |
| GTT-REN-004 | [Recurrence and exchange rates of tagged pairs](REN-renewal-dynamics/REN-004-tagged-pair-recurrence/) | ⚪ Proposed | AI planned | — | Journal of Applied Probability |
| GTT-REN-005 | [Fluctuation limits of renewal–interchange processes](REN-renewal-dynamics/REN-005-renewal-interchange/) | ⚪ Proposed | AI planned | — | The Annals of Applied Probability |
| GTT-REN-006 | [The physical origin of renewal in closed interacting systems](REN-renewal-dynamics/REN-006-closed-system-renewal/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |

### V. Self-Organization, Robustness and Physical Selection

Which structures assemble, survive damage and continue to function as their material components change? [Browse ORG](ORG-self-organization/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ORG-001 | [Resource bounds for autonomous quantum renewal](ORG-self-organization/ORG-001-renewal-resource-bounds/) | ⚪ Proposed | AI planned | — | Quantum |
| GTT-ORG-002 | [Selection of redundant quantum architectures under damage](ORG-self-organization/ORG-002-damage-selection/) | ⚪ Proposed | AI planned | — | Physical Review Research |
| GTT-ORG-003 | [Spontaneous assembly of coherent quantum modules](ORG-self-organization/ORG-003-quantum-module-assembly/) | ⚪ Proposed | AI planned | — | Physical Review Research |
| GTT-ORG-004 | [Selection of coherent quantum instruments through material turnover](ORG-self-organization/ORG-004-turnover-selection/) | ⚪ Proposed | AI planned | — | Quantum |

## Part C — Gauge Fields, Geometry and Continuum Physics

### VI. Lattice Gauge Theory and Renormalization

How do gauge-field correlations and fluctuations change with coupling strength, system size and coarse graining? [Browse LGT](LGT-lattice-gauge-theory/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-LGT-001 | [Low-temperature covariance in the SU(3) principal chiral model](LGT-lattice-gauge-theory/LGT-001-su3-covariance/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-LGT-002 | [Concentration of Wilson plaquettes](LGT-lattice-gauge-theory/LGT-002-wilson-plaquette-concentration/) | ⚪ Proposed | AI planned | — | Mathematical Physics, Analysis and Geometry |
| GTT-LGT-003 | [Multiscale gauge-field block averages](LGT-lattice-gauge-theory/LGT-003-gauge-block-averages/) | ⚪ Proposed | AI planned | — | Annales Henri Poincaré |
| GTT-LGT-004 | [Strong-coupling contraction of Wilson transfer operators](LGT-lattice-gauge-theory/LGT-004-wilson-contraction/) | ⚪ Proposed | AI planned | — | Letters in Mathematical Physics |

### VII. Spectral Theory and the Mass Gap

Which energy scales can local measurements reveal, and how accurately can finite calculations resolve the spectrum? [Browse SPC](SPC-spectral-theory/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-SPC-001 | [Spectral curvature from two-time correlations](SPC-spectral-theory/SPC-001-transfer-multiplet-curvature/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |
| GTT-SPC-002 | [The energy-density threshold and the mass gap](SPC-spectral-theory/SPC-002-energy-density-threshold/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-SPC-003 | [Wilson transfer spectra on growing spatial tori](SPC-spectral-theory/SPC-003-growing-torus-spectra/) | ⚪ Proposed | AI planned | — | Communications in Mathematical Physics |
| GTT-SPC-004 | [The gauge-invariant spectrum of a single SU(3) cube](SPC-spectral-theory/SPC-004-su3-cube/) | ⚪ Proposed | AI planned | — | Journal of Mathematical Physics |
| GTT-SPC-005 | [Certified spectral bounds for non-Abelian transfer operators](SPC-spectral-theory/SPC-005-certified-transfer-spectra/) | ⚪ Proposed | AI planned | — | Journal of Computational Physics |
| GTT-SPC-006 | [From Predictive Dynamics to Spectral Geometry](SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | 🟢 Preprint | Human | [Human-verified](https://hal.science/hal-05752672v1) | Journal of Noncommutative Geometry |

### VIII. Emergent Geometry, Matter and Continuum Limits

When do finite descriptions of geometry and matter have stable symmetries, controlled responses and consistent continuum limits? [Browse GEO](GEO-emergent-geometry/)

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

## Part D — Mathematical Structures and Arithmetic

### IX. Symplectic Dynamics and Arithmetic Reconstruction

Which mathematical structures can finite observations recover, and when do arithmetic constraints obstruct reconstruction or control? [Browse ARI](ARI-arithmetic-reconstruction/)

| ID | Paper | Status | Authorship | Verification | Target journal |
| --- | --- | --- | --- | --- | --- |
| GTT-ARI-001 | [Recovering symplectic intertwiners from return matrices](ARI-arithmetic-reconstruction/ARI-001-symplectic-returns/) | ⚪ Proposed | AI planned | — | Linear Algebra and its Applications |
| GTT-ARI-002 | [Cohomological obstructions to symplectic lifting](ARI-arithmetic-reconstruction/ARI-002-symplectic-lifting/) | ⚪ Proposed | AI planned | — | Journal of Algebra |
| GTT-ARI-003 | [Frobenius rigidity and common markings](ARI-arithmetic-reconstruction/ARI-003-frobenius-markings/) | ⚪ Proposed | AI planned | — | International Journal of Number Theory |
| GTT-ARI-004 | [Dense symplectic control and arithmetic obstructions](ARI-arithmetic-reconstruction/ARI-004-symplectic-control/) | ⚪ Proposed | AI planned | — | SIAM Journal on Control and Optimization |

<a name="vi-upstream-physics"></a>

## Shared tests

- **Timing and control (GTT-CTL-002, GTT-CTL-003, GTT-MIC-003, GTT-MIC-004).** Use the same ports, input code and reference across comparisons. Establish what the prepared graph can implement, then test a second request and intermediate times. Report any external trigger or phase reference.
- **Renewal and orientation (GTT-ORG-001, GTT-CTL-004, GTT-REN-006).** Keep the old client, its reference and every failure record through replacement. Measure the event law, accessible frame and total resource cost separately. Test whether the original material can be removed without changing the next call.
- **Formation and selection (GTT-ORG-002, GTT-ORG-003, GTT-ORG-004).** Count all attempted assemblies. Measure service and survival before classifying the operation. Compare four and six outlets first, then compare phases at fixed outlet count. Keep a failed assembly distinct from a working device that loses in competition.

For a common finite control, use an open two-rail ladder with intact rails and independent rungs present with probability 17/20. Freeze the graph before each run. On hard-core sites use $H=-\sum_{\{i,j\}\in E}(a_i^\dagger a_j+a_j^\dagger a_i+n_i n_j)$ in units with $\hbar=1$. Report the preparation, active sector, clock, readout and elapsed time. This benchmark supplies the geometry. A moving assembly, a maintained bath or an externally switched coupling needs its own model description and resource account.

For a joint claim, identify the same host, preparation, intervention and deadline in all contributing studies. Publish the failures alongside the successful cases. The linked V158 passages provide starting points for the proposed extensions.

## Existing preprints

These four papers already appear under SPC and GEO. The [human-verified index](../Human-verified-papers/) explains which versions the designation covers. Both the letters and former FND identifiers remain valid aliases.

| ID | Historical aliases | Preprint | HAL version | Deposit |
| --- | --- | --- | --- | --- |
| GTT-SPC-006 | P, GTT-FND-001 | [From Predictive Dynamics to Spectral Geometry](SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | [hal-05752672v1](https://hal.science/hal-05752672v1) | [PDF](SPC-spectral-theory/SPC-006-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| GTT-GEO-008 | L, GTT-FND-002 | [Renewal Geometry and the Emergence of Lorentzian Spacetime](GEO-emergent-geometry/GEO-008-emergent-spacetime/) | [hal-05744772v2](https://hal.science/hal-05744772v2) | [PDF](GEO-emergent-geometry/GEO-008-emergent-spacetime/hal/hal-05744772v2.pdf) |
| GTT-GEO-009 | D, GTT-FND-003 | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) | [hal-05755429v1](https://hal.science/hal-05755429v1) | [PDF](GEO-emergent-geometry/GEO-009-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| GTT-GEO-010 | V, GTT-FND-004 | [Variational Closure of Finite Einstein-Standard-Model Actions](GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) | [hal-05755431v1](https://hal.science/hal-05755431v1) | [PDF](GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |

## Preparing a paper

Read the [publication guide](../PUBLICATION_GUIDE.md) and [templates](../templates/) before drafting. For AI projects, use the proposal README and the linked LaTeX passages as inputs to [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). Record the source commit and identify inherited claims, unresolved estimates and comparisons with prior work. For proposals GTT-REN-001, GTT-REN-002, GTT-QIN-002, GTT-REN-003 and GTT-REN-005, check the existing renewal manuscripts for overlap before opening a separate submission.

The original plan refers to V157 under key **G**. The project pages link to **V158** with source ranges and labels. For long files that GitHub cannot preview, search the local LaTeX source for the label printed next to the link. Source keys **Y**, **S** and **A** refer to the Yang–Mills, Standard Model–Einstein and arithmetic manuscripts in [draft_notes](../draft_notes/).

For eligible AI manuscripts, the plan is to release each reviewed version on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track). Update the status in the project README, its series README, this index, the registry and any relevant views when the evidence changes. Record each public link, version and date in the individual project folder.
