# The Grand Tensor

*From elementary interactions to spacetime, matter and memory*

[Common carrier](#from-a-microscopic-rule-to-a-common-carrier) · [Domain loadings](#one-framework-different-loadings) · [Results and open questions](#what-we-have-and-what-remains-open) · [Paper catalogue](papers/README.md)

**What must survive one interaction to shape the next?** Two systems can look identical now and respond differently to the same next encounter. The **Renewal Grand Tensor** records the probabilities of possible continuations of an interaction history, including what happens when an experimenter intervenes. Two pasts describe the same predictive state exactly when every allowed future experiment gives the same conditional predictions. The tensor organizes those predictions across times, outcomes and choices of intervention.

## From a microscopic rule to a common carrier

The proposed primitive is a local interaction whose consequences can affect later encounters. One candidate uses quantum particles that hop between neighboring sites, exclude double occupation and interact when adjacent. The same local rule would have to produce encounters, returns and durable records. Can those dynamics also build a clock, establish a shared orientation, prepare the next input and replace spent material? A decisive test is whether one system can do all of this repeatedly, with its resources accounted for, while generating the particular process below.

The **common carrier** is the state space on which successive operations act. In the leading quantum model it has four dimensions. Picture four vertices of a tetrahedron. One mode is the equal superposition of all four vertices. The other three independent directions describe differences between vertices. Each of six possible edge outcomes combines a pair difference with the common mode. Its relative sign matters when amplitudes meet again. Two instruments can therefore agree on every immediate outcome probability and disagree about a later experiment.

Between encounters an effective **Hamiltonian** $H_*$ evolves that same state. The elapsed time can change what the next contact reveals. The challenge is to derive both the six operations and the intervening evolution from the same microscopic interaction. Four is a memory dimension for this model. A derivation of spacetime dimension requires further geometric arguments.

<details>
<summary>The signed tetrahedral model and its Hamiltonian</summary>

In the vertex basis of $\mathbb C^4$, let $s=(1,1,1,1)^T/2$, $P_0=ss^\dagger$ and $R_{ij}=(e_i-e_j)(e_i-e_j)^\dagger/2$. Mark vertex 1. Set $\sigma_{ij}=+1$ on edges incident to that vertex and $-1$ on the other three. The six branch operators are

$$
K_{ij}=\frac{R_{ij}}{\sqrt{2}}+\frac{\sqrt{2}+2\sigma_{ij}}{6}P_0,
\qquad \sum_{i<j} K_{ij}^{\dagger}K_{ij}=I .
$$

For a normalized state $\psi$, the probability of edge $ij$ is $\lVert K_{ij}\psi\rVert^2$. The two terms land in orthogonal subspaces, so this probability loses their relative sign. A subsequent evolution can mix those subspaces. In the reference model, a contact followed by a flight of duration $t$ has unnormalized output $e^{-itH_*}K_{ij}\psi$, with $\hbar=1$ and

$$
H_*=\begin{pmatrix}
2&1&0&0\\
1&-1&0&-1\\
0&0&-1&0\\
0&-1&0&0
\end{pmatrix}.
$$

The vectors $s,H_*s,H_*^2s,H_*^3s$ span the carrier. This makes the model a concrete test of how a timing reference and later interventions reveal coherent dynamics. Establishing which observations determine the generator uniquely is a separate inverse problem.

</details>

**Renewal** asks when the predictive state starts afresh. For ordinary renewal at a chosen completion event, all completed histories must give the same future law and another completion must occur with probability one. The choice of what we observe matters. A device can generate a fresh sequence of symbols while a hidden rate still correlates successive waiting times. When we physically replace a component, which correlations with earlier clients must the replacement preserve, and where does the remaining information go?

## One framework, different loadings

The long-term ambition is to unify the description of physical laws and complex systems through the way interactions leave observable consequences. A **loading** specifies how a particular domain uses the common framework. It selects histories, identifies the operations and observables they represent, and supplies any extra fields, symmetries, units or boundary data. The assignment must respect composition and reproduce the declared measurements. For example, a sequence of contacts can be read as accumulated exposures in a network or as ordered transport around a loop in a gauge theory. Each interpretation has its own tests.

| Domain | What the loading adds and what it should explain |
| --- | --- |
| [Spacetime and matter](papers/GEO-emergent-geometry/) | Calibrated clocks, local frames, gauge transport and matter fields give a route from renewal geometry to a common gravity–matter action. The ultimate target is the full **Einstein–Standard Model (ESM)**, including its continuum dynamics and the origin of its physical parameters. |
| [Yang–Mills theory](papers/LGT-lattice-gauge-theory/) | Gauge transformations and ordered link products turn closed histories into Wilson loops. The programme asks which finite estimates survive refinement and increasing volume, and whether they can establish a [mass gap](papers/SPC-spectral-theory/) in the continuum. |
| [Arithmetic](papers/ARI-arithmetic-reconstruction/) | Compare the action of Frobenius at primes with Wilson transport around loops. A proposed **ESM–arithmetic duality** would identify corresponding observables and explain why their compositions and symmetries agree across the two descriptions. |
| [Temporal networks](papers/OPR-operational-reconstruction/) | An event records who interacted with whom and when. A response law says how repeated exposure changes an outcome. [*A curvature principle governs spreading in temporal networks*](https://doi.org/10.5281/zenodo.25469638) studies why the same timing pattern can accelerate one spreading process and inhibit another. [Paper, data and code](https://github.com/AI-MathPhys/temporal-network-curvature) |
| [Collective behaviour](papers/ORG-self-organization/) and [memory](papers/MEM-collective-memory/) | Couple local responses across a population. Ask when shared order emerges, which records remain useful after their physical carriers change, and how a system can use its own history to maintain or recalibrate itself. |

**Observers and consciousness.** A further question is when a system becomes a reader of its own records. One can disrupt a correlation while preserving its marginal statistics and test whether the system loses the ability to maintain itself. One can also ask whether an internal model distinguishes the system's own actions from external events. These are operational tests of meaning, agency and self-modelling. Whether such capacities entail subjective experience remains open.

## What we have and what remains open

**Results so far.** At finite resolution, the working theory reconstructs a minimal predictor from complete future statistics. For the specified tetrahedral experiment, short outcome sequences at generic sampling intervals can certify a four-dimensional quantum memory. A prepared two-particle collision implements the six signed branches with total success probability $1/50$ per attempt. The [four deposited preprints](#publications-and-manuscripts) develop spectral geometry from predictive dynamics, a calibrated route to Lorentzian spacetime, a finite duality between spacetime–gauge actions and matter multiplicity, and a classical limit for finite gravity–matter actions under explicit convergence assumptions. The memory and collision claims are documented in the working notes (V160, overview and `gt158q:twobody`). The publication table below records the review status of individual manuscripts.

**Open research.** The central missing step is one autonomous physical model that forms, operates and renews the signed process from a simple initial state. It must generate the timing, orientation and material supply used in successive calls, and explain why the signed process prevails over competing phases. Even a successful construction would leave uniqueness open. The full ESM derivation, a continuum Yang–Mills mass gap and the proposed ESM–arithmetic duality each require further results. The [paper catalogue](papers/README.md) splits these questions into independently testable projects.

[Research programme](#research-programme) · [Publications and manuscripts](#publications-and-manuscripts) · [Research in progress](#research-in-progress) · [AI projects](#ai-projects) · [Research methodology](#research-methodology) · [Working documents](#working-documents)

## Research programme

The [full catalogue](papers/README.md) groups 68 projects by their primary scientific question. Each project has one folder. The [registry](registry.json) records authorship, verification and publication status separately.

| Series | Research area | Projects |
| --- | --- | ---: |
| **OPR** | [Operational Reconstruction and Response Theory](papers/OPR-operational-reconstruction/) | 8 |
| **MIC** | [Microscopic Interactions and Emergent Quantum Dynamics](papers/MIC-microscopic-interactions/) | 5 |
| **CTL** | [Quantum Control, Symmetry and Reference Frames](papers/CTL-quantum-control/) | 5 |
| **QIN** | [Quantum Memory, Measurement and Information](papers/QIN-quantum-information/) | 5 |
| **REN** | [Renewal Theory and Stochastic Dynamics](papers/REN-renewal-dynamics/) | 10 |
| **MEM** | [Collective Memory and Persistent Information](papers/MEM-collective-memory/) | 6 |
| **ORG** | [Self-Organization, Robustness and Physical Selection](papers/ORG-self-organization/) | 5 |
| **LGT** | [Lattice Gauge Theory and Renormalization](papers/LGT-lattice-gauge-theory/) | 4 |
| **SPC** | [Spectral Theory and the Mass Gap](papers/SPC-spectral-theory/) | 6 |
| **GEO** | [Emergent Geometry, Matter and Continuum Limits](papers/GEO-emergent-geometry/) | 10 |
| **ARI** | [Symplectic Dynamics and Arithmetic Reconstruction](papers/ARI-arithmetic-reconstruction/) | 4 |
| | **Total** | **68** |

See the [five suggested parallel studies](papers/README.md#suggested-parallel-studies), the [connections between research areas](papers/README.md#how-the-areas-connect) and the [shared tests for autonomous dynamics](papers/README.md#shared-tests).

## Publications and manuscripts

| ID | Paper | Authorship | Verification | Status |
| --- | --- | --- | --- | --- |
| GTT-SPC-006 | [From Predictive Dynamics to Spectral Geometry](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | Aurélien Pélissier | [Human-verified](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05752672v1) · [PDF](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| GTT-GEO-008 | [Renewal Geometry and the Emergence of Lorentzian Spacetime](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/) | Aurélien Pélissier | [Human-verified](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05744772v2) · [PDF](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/hal/hal-05744772v2.pdf) |
| GTT-GEO-009 | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) | Aurélien Pélissier | [Human-verified](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05755429v1) · [PDF](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| GTT-GEO-010 | [Variational Closure of Finite Einstein-Standard-Model Actions](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) | Aurélien Pélissier | [Human-verified](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05755431v1) · [PDF](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |
| GTT-QIN-001 | [Quadratic coherent memory for simultaneous quantum reset deadlines](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) | Grand Tensor AI | [Automated review](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/report.md) | 🟣 [Manuscript v1](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) |

### Human-verified versions

The maintainer designated the four linked HAL deposits as human-verified. No separate human review reports are available for those deposits. This designation covers the cited versions only and does not establish journal peer review.

Use the HAL record and `CITATION.cff` to cite a deposit. The editable manuscripts in `paper/` come from a [later source snapshot](https://github.com/AI-MathPhys/renewal-geometry/tree/870da1af57894f16b3bd2420a5fc5396a0e60c67/papers). Their Lean records describe the working manuscripts. Each project's `provenance.json` identifies both versions.

## Research in progress

**[GTT-QIN-005 · Static factorization rank versus sequential quantum memory](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/)** investigates when reproducing a sequence of measurements requires more memory than a static description suggests. A candidate example awaits independent checking. The next tests concern robustness and extension to a stationary process.

## AI projects

The AI programme includes one manuscript, one active investigation and 62 proposals. Planned AI authorship describes the intended workflow. Completed manuscripts carry their own contribution and review records.

<details>
<summary>Browse all 64 AI projects by research area</summary>

| ID | Project | Status | Target journal |
| --- | --- | --- | --- |
| GTT-OPR-001 | [Minimal representations of interaction histories](papers/OPR-operational-reconstruction/OPR-001-minimal-history-representations/) | ⚪ Proposed | Physical Review Research |
| GTT-OPR-002 | [The hierarchy of temporal interaction order](papers/OPR-operational-reconstruction/OPR-002-temporal-interaction-order/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-OPR-003 | [Noncommutative response geometry](papers/OPR-operational-reconstruction/OPR-003-noncommutative-response/) | ⚪ Proposed | Physical Review Letters / Physical Review Research |
| GTT-OPR-004 | [Identifying shared physical events from partial interventions](papers/OPR-operational-reconstruction/OPR-004-shared-event-identification/) | ⚪ Proposed | Physical Review E |
| GTT-OPR-005 | [Optimal temporal couplings for collective instability](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-OPR-006 | [Noncommuting Limits in Predictive State Reduction](papers/OPR-operational-reconstruction/OPR-006-predictive-state-limits/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-OPR-007 | [Observation Renormalization and the Identifiability of Temporal Memory](papers/OPR-operational-reconstruction/OPR-007-observation-renormalization/) | ⚪ Proposed | Bernoulli |
| GTT-OPR-008 | [Robust Certification of Predictive Dynamics from Finite Calibration Data](papers/OPR-operational-reconstruction/OPR-008-predictive-calibration/) | ⚪ Proposed | Electronic Journal of Statistics |
| GTT-MIC-001 | [Persistent contact of hard-core bosons on line graphs](papers/MIC-microscopic-interactions/MIC-001-line-graph-contact/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-MIC-002 | [Detecting the sign of a microscopic interaction](papers/MIC-microscopic-interactions/MIC-002-interaction-sign/) | ⚪ Proposed | Physical Review A |
| GTT-MIC-003 | [Universality of quantum instruments on unweighted graphs](papers/MIC-microscopic-interactions/MIC-003-unweighted-instruments/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-MIC-004 | [Emergence of effective Hamiltonians from autonomous collisions](papers/MIC-microscopic-interactions/MIC-004-collision-hamiltonians/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-MIC-005 | [How Wide Must a Quantum Relay Be to Preserve One Bit?](papers/MIC-microscopic-interactions/MIC-005-quantum-relay-width/) | ⚪ Proposed | Quantum |
| GTT-CTL-001 | [Optimal recovery with finite quantum charge references](papers/CTL-quantum-control/CTL-001-finite-charge-references/) | ⚪ Proposed | Physical Review A |
| GTT-CTL-002 | [The physical cost of starting an autonomous quantum operation](papers/CTL-quantum-control/CTL-002-quantum-start-cost/) | ⚪ Proposed | Quantum |
| GTT-CTL-003 | [Symmetry protection versus computational accessibility](papers/CTL-quantum-control/CTL-003-symmetry-accessibility/) | ⚪ Proposed | Physical Review A |
| GTT-CTL-004 | [Spontaneous reference-frame formation in quantum matter](papers/CTL-quantum-control/CTL-004-reference-frame-formation/) | ⚪ Proposed | New Journal of Physics |
| GTT-CTL-005 | [The Spatial Cost of Quantum Direction Discrimination](papers/CTL-quantum-control/CTL-005-direction-discrimination/) | ⚪ Proposed | Physical Review A |
| GTT-QIN-001 | [Quadratic coherent memory for simultaneous quantum reset deadlines](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) | 🟣 Manuscript v1 | Quantum |
| GTT-QIN-002 | [Fisher information in restricted source families](papers/QIN-quantum-information/QIN-002-restricted-source-information/) | ⚪ Proposed | Electronic Journal of Statistics |
| GTT-QIN-003 | [Certification of heralded coherent quantum operations](papers/QIN-quantum-information/QIN-003-heralded-source-tests/) | ⚪ Proposed | Quantum Information and Computation |
| GTT-QIN-004 | [Work resolution versus quantum disturbance](papers/QIN-quantum-information/QIN-004-work-resolution/) | ⚪ Proposed | Quantum |
| GTT-QIN-005 | [Static factorization rank versus sequential quantum memory](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/) | 🔵 In progress | Quantum Information Processing |
| GTT-REN-001 | [Detecting marked renewal from consecutive waiting times](papers/REN-renewal-dynamics/REN-001-two-gap-renewal/) | ⚪ Proposed | Journal of Applied Probability |
| GTT-REN-002 | [Additive charges and regeneration](papers/REN-renewal-dynamics/REN-002-additive-charges/) | ⚪ Proposed | Bernoulli |
| GTT-REN-003 | [Reversible lumpability from discrete observations](papers/REN-renewal-dynamics/REN-003-reversible-lumpability/) | ⚪ Proposed | Stochastic Processes and their Applications |
| GTT-REN-004 | [Recurrence and exchange rates of tagged pairs](papers/REN-renewal-dynamics/REN-004-tagged-pair-recurrence/) | ⚪ Proposed | Journal of Applied Probability |
| GTT-REN-005 | [Fluctuation limits of renewal–interchange processes](papers/REN-renewal-dynamics/REN-005-renewal-interchange/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-REN-006 | [The physical origin of renewal in closed interacting systems](papers/REN-renewal-dynamics/REN-006-closed-system-renewal/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-REN-007 | [Hidden memory across switching renewal processes](papers/REN-renewal-dynamics/REN-007-switching-renewal/) | ⚪ Proposed | Bernoulli |
| GTT-REN-008 | [Quantitative Renewal Limits under Fast Environmental Mixing](papers/REN-renewal-dynamics/REN-008-fast-environment-renewal/) | ⚪ Proposed | Stochastic Processes and their Applications |
| GTT-REN-009 | [Synchronization Laws for Overlapping Renewal Processes](papers/REN-renewal-dynamics/REN-009-overlapping-renewal-synchronization/) | ⚪ Proposed | Probability Theory and Related Fields |
| GTT-REN-010 | [Quantitative Universality of Post-Event Survival Laws](papers/REN-renewal-dynamics/REN-010-post-event-survival/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-MEM-001 | [Memory lifetimes under correlated renewal](papers/MEM-collective-memory/MEM-001-correlated-renewal/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-MEM-002 | [Predictive complexity, decision memory and behavioral utility](papers/MEM-collective-memory/MEM-002-decision-memory/) | ⚪ Proposed | IEEE Transactions on Information Theory |
| GTT-MEM-003 | [When reading a memory renews it](papers/MEM-collective-memory/MEM-003-renewal-by-reading/) | ⚪ Proposed | Physical Review Research |
| GTT-MEM-004 | [Preserving information under changing reference frames](papers/MEM-collective-memory/MEM-004-changing-reference-frames/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-MEM-005 | [Autonomous self-calibration under internal drift](papers/MEM-collective-memory/MEM-005-autonomous-self-calibration/) | ⚪ Proposed | PLOS Computational Biology / Physical Review E |
| GTT-MEM-006 | [Local Prediction in Partially Observed Temporal Networks](papers/MEM-collective-memory/MEM-006-local-temporal-prediction/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-ORG-001 | [Resource bounds for autonomous quantum renewal](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/) | ⚪ Proposed | Quantum |
| GTT-ORG-002 | [Selection of redundant quantum architectures under damage](papers/ORG-self-organization/ORG-002-damage-selection/) | ⚪ Proposed | Physical Review Research |
| GTT-ORG-003 | [Spontaneous assembly of coherent quantum modules](papers/ORG-self-organization/ORG-003-quantum-module-assembly/) | ⚪ Proposed | Physical Review Research |
| GTT-ORG-004 | [Selection of coherent quantum instruments through material turnover](papers/ORG-self-organization/ORG-004-turnover-selection/) | ⚪ Proposed | Quantum |
| GTT-ORG-005 | [Collective phase order at finite local population](papers/ORG-self-organization/ORG-005-finite-population-order/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-LGT-001 | [Low-temperature covariance in the SU(3) principal chiral model](papers/LGT-lattice-gauge-theory/LGT-001-su3-covariance/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-LGT-002 | [Concentration of Wilson plaquettes](papers/LGT-lattice-gauge-theory/LGT-002-wilson-plaquette-concentration/) | ⚪ Proposed | Mathematical Physics, Analysis and Geometry |
| GTT-LGT-003 | [Multiscale gauge-field block averages](papers/LGT-lattice-gauge-theory/LGT-003-gauge-block-averages/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-LGT-004 | [Strong-coupling contraction of Wilson transfer operators](papers/LGT-lattice-gauge-theory/LGT-004-wilson-contraction/) | ⚪ Proposed | Letters in Mathematical Physics |
| GTT-SPC-001 | [Spectral curvature from two-time correlations](papers/SPC-spectral-theory/SPC-001-transfer-multiplet-curvature/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-SPC-002 | [The energy-density threshold and the mass gap](papers/SPC-spectral-theory/SPC-002-energy-density-threshold/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-SPC-003 | [Wilson transfer spectra on growing spatial tori](papers/SPC-spectral-theory/SPC-003-growing-torus-spectra/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-SPC-004 | [The gauge-invariant spectrum of a single SU(3) cube](papers/SPC-spectral-theory/SPC-004-su3-cube/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-SPC-005 | [Certified spectral bounds for non-Abelian transfer operators](papers/SPC-spectral-theory/SPC-005-certified-transfer-spectra/) | ⚪ Proposed | Journal of Computational Physics |
| GTT-GEO-001 | [Mixed gauge and metric variations of spectral determinants](papers/GEO-emergent-geometry/GEO-001-mixed-determinant-response/) | ⚪ Proposed | Advances in Theoretical and Mathematical Physics |
| GTT-GEO-002 | [Propagation of curvature compactness](papers/GEO-emergent-geometry/GEO-002-curvature-compactness/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-GEO-003 | [Singular collective field couplings](papers/GEO-emergent-geometry/GEO-003-singular-collective-fields/) | ⚪ Proposed | Journal of Functional Analysis |
| GTT-GEO-004 | [Dimension-five bilinear matching in background fields](papers/GEO-emergent-geometry/GEO-004-bilinear-matching/) | ⚪ Proposed | Journal of High Energy Physics |
| GTT-GEO-005 | [Conformal Hessian bounds on cyclic lattices](papers/GEO-emergent-geometry/GEO-005-conformal-hessians/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-GEO-006 | [Constraint correction near gauge stabilizers](papers/GEO-emergent-geometry/GEO-006-gauge-stabilizers/) | ⚪ Proposed | Classical and Quantum Gravity |
| GTT-GEO-007 | [Symmetry enhancement in multiscale incidence structures](papers/GEO-emergent-geometry/GEO-007-incidence-symmetry/) | ⚪ Proposed | Linear Algebra and its Applications |
| GTT-ARI-001 | [Recovering symplectic intertwiners from return matrices](papers/ARI-arithmetic-reconstruction/ARI-001-symplectic-returns/) | ⚪ Proposed | Linear Algebra and its Applications |
| GTT-ARI-002 | [Cohomological obstructions to symplectic lifting](papers/ARI-arithmetic-reconstruction/ARI-002-symplectic-lifting/) | ⚪ Proposed | Journal of Algebra |
| GTT-ARI-003 | [Frobenius rigidity and common markings](papers/ARI-arithmetic-reconstruction/ARI-003-frobenius-markings/) | ⚪ Proposed | International Journal of Number Theory |
| GTT-ARI-004 | [Dense symplectic control and arithmetic obstructions](papers/ARI-arithmetic-reconstruction/ARI-004-symplectic-control/) | ⚪ Proposed | SIAM Journal on Control and Optimization |

</details>

See the [status definitions](papers/README.md#publication-status) and [individual research plans](papers/). Journal names indicate possible venues.

## Research methodology

**Grand Tensor AI** identifies the research system used for autonomous manuscripts produced with [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). Each project records the contributions, sources, checks and limitations of the work. The [publication guide](PUBLICATION_GUIDE.md) explains authorship, scientific review, Lean coverage and release on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track).

- [Start a project](PUBLICATION_GUIDE.md#paper-identifiers) and follow the [paper folder layout](PUBLICATION_GUIDE.md#paper-folders).
- [Prepare a manuscript](templates/) using the [attribution example](templates/ai-paper/preview.pdf).
- [Document human verification](PUBLICATION_GUIDE.md#human-verification) with a [version-specific review record](templates/human-review.md).

## Working documents

This private repository holds the mathematical source material and the publication plan for AI-MathPhys.

| Document | LaTeX | PDF |
| --- | --- | --- |
| G · The Grand Tensor, V158 | [Source](draft_notes/Grand_Tensor_Monograph_V158.tex) | [Monograph](draft_notes/Grand_Tensor_Monograph_V158.pdf) |
| Publication programme | [Source](draft_notes/Publication_Programme.tex) | [Research plan](draft_notes/Publication_Programme.pdf) |
| Y · Renewal Yang–Mills Theory, V19 | [Source](draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex) | — |
| S · Renewal Standard Model–Einstein Continuum Emergence, V17 | [Source](draft_notes/SM_Einstein_Continuum_Monograph_V17.tex) | — |
| A · Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences | [Source](draft_notes/Arithmetic_Wilson_Monograph.tex) | — |
| The temporal organization of interactions shapes collective order and memory, V3 | [Source](draft_notes/Collective_Emergence_and_Memory_V3.tex) | — |

The original programme uses the earlier name *Renewal Geometry*. Its **G** line numbers refer to V157. The corresponding plans link to V158. The [response](papers/OPR-operational-reconstruction/) and [memory](papers/MEM-collective-memory/) studies also draw on the V3 manuscript above, [temporal network curvature](https://github.com/AI-MathPhys/temporal-network-curvature) and research notes cited on individual project pages. The [temporal studies](papers/README.md#temporal-records-and-predictive-state) cite separately maintained working notes on observation, renewal and local prediction. Some companion sources require separate repository access. The V3 figures are outside this source collection.

## Building the monograph and publication programme

With a full TeX Live installation and latexmk, run from the repository root

```sh
cd draft_notes
latexmk -pdf Grand_Tensor_Monograph_V158.tex
latexmk -pdf Publication_Programme.tex
```
