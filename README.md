# The Grand Tensor

*From elementary interactions to spacetime, matter and memory*

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

[Grand Tensor AI website](https://ai-mathphys.github.io/grand-tensor-theory/) · [Publications](https://ai-mathphys.github.io/grand-tensor-theory/#publications) · [RSS feed](https://ai-mathphys.github.io/grand-tensor-theory/feed.xml)

[Origins and First Principles](#origins-and-first-principles) · [Common carrier](#from-a-microscopic-rule-to-a-common-carrier) · [Noncommutative geometry](#where-noncommutative-geometry-fits) · [Domain loadings](#one-framework-different-loadings) · [Results and open questions](#what-we-have-and-what-remains-open) · [Applications](papers/APP-applications/) · [Paper catalogue](papers/README.md)

## Origins and First Principles

**What must survive one interaction to shape the next?** Two systems can look identical now and respond differently to the same next encounter. The **Renewal Grand Tensor** records the probabilities of possible continuations of an interaction history, including what happens when an experimenter intervenes.

The **open research objective** is to determine how much of this structure follows from a single physical principle. One candidate principle is that a record must still be able to guide a later interaction after its physical carrier has been replaced. Could that requirement determine the microscopic rule, the process it generates and the laws we observe at larger scales?

![The search for first principles leads to the open problem of realizing the Renewal Grand Tensor. The blue panel covers geometry and fields, the finite action–multiplicity duality and a proposed correspondence between physics and arithmetic. Loop quantum gravity and string theory are exploratory. The purple panel connects temporal networks and collective behaviour to persistent memory, learning and adaptation, and self-modelling. A dashed line links geometry and collective order. The applications panel illustrates eight fields.](assets/grand-tensor-overview.svg)

**Read across each blue section.** Each starts from the Grand Tensor. We can study spacetime and gauge transport directly from renewal dynamics. [Noncommutative geometry (NCG)](#where-noncommutative-geometry-fits) offers a complementary spectral reconstruction of geometry from those same interaction histories.

**Read the purple column from top to bottom.** Repeated contacts can give rise to [synchrony and travelling waves](papers/APP-applications/APP-003-collective-order-memory/). When a group [retains information as its members change](papers/APP-applications/APP-004-collective-memory-turnover/), past experience can shape how it responds to the next encounter. The final step explores [self-modelling](papers/APP-applications/APP-010-agent-self-models/), where a system uses that experience to predict its own behaviour.

**Geometry and collective order.** The dashed line raises questions in both directions. If two networks [carry different currents](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/) but share the same spectral and Lorentzian geometry, could the same disturbance [fade in one and grow in the other](papers/GEO-emergent-geometry/GEO-016-hidden-circulation/)? In the other direction, could the timing of interactions [bring fields with different propagation speeds to a common spacetime geometry](papers/GEO-emergent-geometry/GEO-017-collective-geometry/)?

The [finite duality](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) between actions and matter multiplicity holds under specific assumptions on a common carrier and requires no particular geometric framework. [Arithmetic](papers/ARI-arithmetic-reconstruction/) is a separate loading with its own observables at primes. Its proposed duality with the Einstein–Standard Model remains open.

**Applications.** In a [temporal network](papers/APP-applications/APP-001-temporal-network-curvature/), the way contacts are distributed across recipients can change how far a signal spreads. A [quantum decoder](papers/APP-applications/APP-002-renewal-qec/) faces a related problem when it uses earlier measurements to choose a correction. Both studies ask which details of a record matter for a prediction. The [applications programme](papers/APP-applications/) proposes to test this idea in settings as different as [neutron star bursts and earthquakes](papers/APP-applications/APP-007-incomplete-renewal/) and [radiation inside particle jets](papers/APP-applications/APP-009-qcd-jet-structure/).

The [seven research tracks](papers/README.md#origins-and-first-principles) test the proposed principle of renewal. Consider a system that uses a past encounter to decide when to replace a component. The tracks investigate which record guides that decision, how one local rule could assemble and renew the system, and why this mechanism might prevail over alternatives. A further test replaces the reader itself and asks whether its successor can still act on the record.

A [domain loading](#one-framework-different-loadings) specifies how to interpret interaction histories in a particular setting. One aim is to determine which features of geometry, matter, arithmetic or collective behaviour follow from the common process and which require further assumptions.

## Which differences between histories matter?

For a history $h$, let $G_h(y\mid\pi)$ be the probability of seeing future record $y$ when we run the experiment $\pi$. The rule for identifying two pasts is

$$
h\sim h'
\quad\Longleftrightarrow\quad
G_h(y\mid\pi)=G_{h'}(y\mid\pi)
\quad\text{for every allowed }(\pi,y).
$$

The predictive state $[h]$ collects all histories that pass this test. A single experiment that distinguishes two pasts is enough to show that the system must retain some information about their difference.

## From a microscopic rule to a common carrier

To test [physical realization](papers/MIC-microscopic-interactions/), we start with a candidate local rule. Its derivation from first principles remains open. In this model, each site of a graph holds at most one particle. With unit hopping strength, the same interaction acts on every edge of the graph, giving the microscopic Hamiltonian

$$
H_{\mathrm{micro}}=-\sum_{\{i,j\}\in E}
\left(a_i^\dagger a_j+a_j^\dagger a_i+n_i n_j\right),
\qquad n_i=a_i^\dagger a_i.
$$

Here $E$ is the set of edges, and $n_i$ measures occupancy at site $i$. The first two terms move a particle into a vacant neighbor. The last lowers the energy when both sites are occupied. This rule would have to produce encounters, returns and durable records. Can those dynamics also build a clock, establish a shared orientation, prepare the next input and replace spent material? A decisive test is whether one system can do all of this repeatedly, with its resources accounted for, while generating the particular process below.

The **common carrier** is the state space on which successive operations act. In the leading quantum model it has four dimensions. Picture four vertices of a tetrahedron. One mode is the equal superposition of all four vertices. The other three independent directions describe differences between vertices. Each of six possible edge outcomes combines a pair difference with the common mode. Its relative sign matters when amplitudes meet again. Two instruments can therefore agree on every immediate outcome probability and disagree about a later experiment.

Between encounters an effective **Hamiltonian** $H_*$ evolves that same state. Starting from a normalized state $\psi$, the joint probability of observing edges $e$ and $f$ in that order at contacts scheduled $t$ apart is

$$
p(e,f\mid t,\psi)=\left\lVert K_f\,e^{-itH_*}K_e\psi\right\rVert^2 .
$$

Read the product from right to left. The first contact $K_e$ changes the state, the flight mixes its components, and the second contact $K_f$ probes what survived. The challenge is to derive both the six operations and the intervening evolution from the same microscopic interaction. Four is a memory dimension for this model. A derivation of spacetime dimension requires further geometric arguments.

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

**A sign that only the second contact reveals.** Start from $\psi=e_2$ and compare the signed model with one that replaces just the negative coefficient $c_{23}=(\sqrt{2}-2)/6$ by its absolute value. The first edge has the same distribution in both models because $R_{23}P_0=0$. For the sequence $23$ then $12$, the formula above gives the following probabilities, rounded to six decimals.

| Observation | Signed | With $\lvert c_{23}\rvert$ |
| --- | ---: | ---: |
| First edge is $23$ | 0.252383 | 0.252383 |
| Both edges in order, $t=0$ | 0.032022 | 0.032022 |
| Both edges in order, $t=1$ | 0.036536 | 0.051259 |

The vectors $s,H_*s,H_*^2s,H_*^3s$ span the carrier. This makes the model a concrete test of how a timing reference and later interventions reveal coherent dynamics. Establishing which observations determine the generator uniquely is a separate inverse problem.

</details>

**Renewal** asks when the predictive state starts afresh. For ordinary renewal at a chosen completion event, all completed histories must give the same future law and another completion must occur with probability one. In a finite predictive model, let $r_{\mathcal C}$ count the distinct predictive states reached at completions in $\mathcal C$. If there is only one, call it $z_\star$. Let $Q_{z_\star}$ contain the transition probabilities for steps without a completion, restricted to states reachable from $z_\star$ before the next completion. Then

$$
\text{ordinary renewal}
\quad\Longleftrightarrow\quad
r_{\mathcal C}=1
\quad\text{and}\quad
\rho(Q_{z_\star})<1 .
$$

The first condition expresses reset. The second says that the probability of waiting forever vanishes, since the spectral radius $\rho$ is less than one.

The choice of what we observe matters. A device can generate a fresh sequence of symbols while a hidden rate still correlates successive waiting times. When we physically replace a component, which correlations with earlier clients must the replacement preserve, and where does the remaining information go?

## Where noncommutative geometry fits

The programme treats **noncommutative geometry (NCG)** as one geometric description of interaction histories. The Grand Tensor generalizes the spectral description in two directions. It asks which physical histories can give rise to a geometry, and it retains predictions that the geometry alone can lose. For example, take a triangle with equal vertex masses. Let the clockwise and counterclockwise transition rates at each vertex be

$$
k_{\mathrm{cw}}=c+j,\qquad k_{\mathrm{ccw}}=c-j,\qquad |j|<c .
$$

The symmetric weight is always $c$. Reversing $j$ reverses the circulating current and leaves the associated graph spectral geometry unchanged. Counting directed transitions distinguishes the two processes. This is information the Grand Tensor can retain even when the spectral triples agree. [GTT-GEO-011](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/) asks whether those differences remain detectable when we also know the Lorentzian metric, lapse and shift.

In [*From Predictive Dynamics to Spectral Geometry*](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/), a finite history algebra $\mathcal A$ with trace $\tau$ and a compatible first-order variation $\partial$ gives a spectral triple $(\mathcal A,\mathcal H,D)$,

$$
\mathcal H=L^2(\mathcal A,\tau)\oplus\mathcal H_1,
\qquad
D=\begin{pmatrix}0&\partial^\dagger\\ \partial&0\end{pmatrix}.
$$

Here $\mathcal H_1$ represents one-forms. The Dirac operator $D$ encodes geometric variation through its commutators with observables. The Hamiltonian $H_*$ above generates evolution between contacts. Identifying the two would require an additional physical argument.

<details>
<summary>In what sense does the framework contain NCG?</summary>

The working monograph gives a precise scope for the claim. When the construction may include calibrated reference operations and other data specific to the target, every finite spectral triple in the stated class admits a marked renewal realization. Separable compact-resolvent triples can be recovered as strong limits, meaning the approximations converge on each fixed vector. Different renewal models can have the same spectral image.

If the approximations must also preserve products in operator norm, only the spectrally quasidiagonal subclass is recovered. Thus the inclusion depends on which operations and limits are allowed. Deriving the required differential data from one autonomous microscopic rule remains a separate problem.

See the working monograph, “Renewal spectralization and the category-dependent relation to noncommutative geometry,” especially SP.7–9, SP.22–24 and SP.26–28.

</details>

**Quantum gravity (exploratory).** Alongside NCG, two proposals test ideas from loop quantum gravity (LQG). They ask whether [eliminating hidden vertices preserves loop transport](papers/LGT-lattice-gauge-theory/LGT-007-hidden-vertex-holonomy/) and when [a noisy clock obscures the orientation of a quantum tetrahedron](papers/CTL-quantum-control/CTL-006-tetrahedral-orientation/). A string theory proposal tests whether [a random worldsheet clock respects the symmetry of a torus](papers/GEO-emergent-geometry/GEO-015-worldsheet-clocks/). A separate study of [confining flux tubes](papers/SPC-spectral-theory/SPC-011-flux-tube-spectra/) asks which measured energies distinguish interacting strings from independent oscillators. Deriving gravitational area operators or worldsheet dynamics from the Grand Tensor remains open.

## One framework, different loadings

A **loading** selects histories, identifies the operations and observables they represent, and supplies any extra fields, symmetries, units or boundary data. For a loading $L$, write $\jmath_L$ for the assignment of domain operations to operators on the carrier. For compatible operations $A$ and $B$ it must preserve composition and adjoints according to

$$
\jmath_L(BA)=\jmath_L(B)\jmath_L(A),
\qquad
\jmath_L(A^\dagger)=\jmath_L(A)^\dagger .
$$

This lets us test a proposed interpretation on entire sequences. The resulting predictions must also agree with the measurements in that domain.

| Domain | What the loading adds and what it should explain |
| --- | --- |
| [Spacetime and matter](papers/GEO-emergent-geometry/) | Calibrated clocks, local frames, gauge transport and matter fields give a route from renewal geometry to a common gravity–matter action. The ultimate target is the full **Einstein–Standard Model (ESM)**, including its continuum dynamics and the origin of its physical parameters. |
| [Yang–Mills theory](papers/LGT-lattice-gauge-theory/) | Gauge transformations and ordered link products turn closed histories into Wilson loops. The programme asks which finite estimates survive refinement and increasing volume, and whether they can establish a [mass gap](papers/SPC-spectral-theory/) in the continuum. |
| [Arithmetic](papers/ARI-arithmetic-reconstruction/) | The arithmetic loading assigns Frobenius operators to primes. Their traces provide a test for a correspondence with Wilson loops. A proposed **ESM–arithmetic duality** would identify corresponding observables and explain why their compositions and symmetries agree across the two descriptions. |
| [Analytic number theory](papers/ANT-analytic-number-theory/) | Group factorizations by their product and track which cancellations survive a fixed shift. Study how finite polynomial and spectral tests behave as degree or support grows. These projects leave GRH and the twin prime conjecture open. |
| [Temporal networks](papers/OPR-operational-reconstruction/) | An event records who interacted with whom and when. A response law says how repeated exposure changes an outcome. [*A curvature principle governs spreading in temporal networks*](https://doi.org/10.5281/zenodo.25469638) studies why the same timing pattern can accelerate one spreading process and inhibit another. [Paper, data and code](https://github.com/AI-MathPhys/temporal-network-curvature) |
| [Network interventions](papers/OPR-operational-reconstruction/OPR-010-intervention-rankings/) | Two schedules can use the same number of links and differ in their chance of success. The first study asks which observations reveal the better schedule. The second asks how to [protect later entrants](papers/REN-renewal-dynamics/REN-013-access-under-turnover/) when a successful match causes someone to leave. |
| [Collective behaviour](papers/ORG-self-organization/) and [memory](papers/MEM-collective-memory/) | Couple local responses across a population. Ask when shared order emerges, which records remain useful after their physical carriers change, and how a system can use its own history to maintain or recalibrate itself. |
| [Geometry and collective order](papers/GEO-emergent-geometry/GEO-016-hidden-circulation/) | Do [linear responses around feedback loops](papers/OPR-operational-reconstruction/OPR-011-loop-responses-hopf/) tell us whether stable oscillations will emerge? Does synchronization depend only on the [total phase shift around each loop](papers/ORG-self-organization/ORG-005-finite-population-order/#when-does-synchronization-depend-only-on-loop-phases), or does it matter where along the loop the shift occurs? |

<details>
<summary>Examples of what a loading lets us calculate</summary>

**Spacetime and matter.** For the finite, source-complete systems studied in the [action–multiplicity preprint](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/), the action algebra and the matter multiplicity algebra satisfy the mutual commutant relations

$$
\mathcal A_{\mathrm{act}}'=\mathcal M_{\mathrm{type}},
\qquad
\mathcal M_{\mathrm{type}}'=\mathcal A_{\mathrm{act}} .
$$

The prime denotes all operators commuting with every member of the algebra. This identifies which transformations can mix copies of matter while leaving the specified actions unchanged. The proposed arithmetic correspondence would require a further construction.

**Gauge transport.** Take a closed path $\gamma$ traversing links $\ell_1,\ldots,\ell_m$. If each link transports an $N$-component state by $U_\ell$, the normalized Wilson loop is

$$
W(\gamma)=\frac{1}{N}\operatorname{Tr}
\left(U_{\ell_m}\cdots U_{\ell_1}\right).
$$

Changing the local basis conjugates the product at the starting point and leaves its trace unchanged. A comparison with Frobenius traces would need an independently justified assignment of arithmetic data to loops.

**Temporal networks.** Suppose $f(k)$ is the response to $k$ exposures. Compare two recipients who each receive $k$ exposures with a pair who receive $k-1$ and $k+1$. The total exposure stays fixed. For $k\ge1$, the change in total response is

$$
\Delta^2 f(k)=f(k+1)-2f(k)+f(k-1).
$$

Positive curvature favors concentrating these exposures. Negative curvature favors sharing them equally. This two-recipient calculation illustrates the local mechanism studied in the [temporal network paper](https://doi.org/10.5281/zenodo.25469638).

</details>

**Observers and consciousness.** A further question is when a system becomes a reader of its own records. One can disrupt a correlation while preserving its marginal statistics and test whether the system loses the ability to maintain itself. One can also ask whether an internal model distinguishes the system's own actions from external events. These are operational tests of meaning, agency and self-modelling. Whether such capacities entail subjective experience remains open.

## What we have and what remains open

**Results so far.** At finite resolution, the working theory reconstructs a minimal predictor from complete future statistics. For the specified tetrahedral experiment, short outcome sequences at generic sampling intervals can certify a four-dimensional quantum memory. A prepared two-particle collision implements the six signed branches with total success probability $1/50$ per attempt. The [four HAL preprints](#publications-and-manuscripts) develop spectral geometry from predictive dynamics, a calibrated route to Lorentzian spacetime, a finite duality between spacetime–gauge actions and matter multiplicity, and a classical limit for finite gravity–matter actions under explicit convergence assumptions. The memory and collision claims are documented in the working notes (overview and `gt158q:twobody`). The publication table below records the review status of individual manuscripts.

**Autonomous operation after preparation.** [GTT-MIC-006](papers/MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) examines a candidate theorem for a different, many-body construction. An internal audit reports that a single permanent interaction on a prepared graph can write signed records and use them to replace clients in the same history. The proposed error falls as $O(1/k)$ for a family of graphs growing with depth $k$. The occupied-graph and propagation estimates await independent verification. The construction supplies the incoming carriers, timing, phase reference and final readout. Its throughput vanishes as depth grows.

**Open research.** The central missing step is one autonomous physical model that forms, operates and renews the signed process from a simple initial state. It must generate the timing, orientation and material supply used in successive calls, and explain why the signed process prevails over competing phases. Even if one such model succeeds, the [first-principles question](#origins-and-first-principles) remains. Could a different local rule meet the same requirements and give different experimental predictions? The full ESM derivation, a continuum Yang–Mills mass gap and the proposed ESM–arithmetic duality each require further results. The [paper catalogue](papers/README.md) splits these questions into independently testable projects.

[Research programme](#research-programme) · [Publications and manuscripts](#publications-and-manuscripts) · [Research in progress](#research-in-progress) · [AI projects](#ai-projects) · [Research methodology](#research-methodology) · [Working documents](#working-documents)

## Research programme

The [full catalogue](papers/README.md) groups 137 projects by their primary scientific question. Each project has one folder. The [registry](registry.json) records authorship, verification and publication status separately.

| Series | Research area | Projects |
| --- | --- | ---: |
| **OPR** | [Operational Reconstruction and Response Theory](papers/OPR-operational-reconstruction/) | 12 |
| **MIC** | [Microscopic Interactions and Emergent Quantum Dynamics](papers/MIC-microscopic-interactions/) | 9 |
| **CTL** | [Quantum Control, Symmetry and Reference Frames](papers/CTL-quantum-control/) | 6 |
| **QIN** | [Quantum Memory, Measurement and Information](papers/QIN-quantum-information/) | 9 |
| **REN** | [Renewal Theory and Stochastic Dynamics](papers/REN-renewal-dynamics/) | 15 |
| **MEM** | [Collective Memory and Persistent Information](papers/MEM-collective-memory/) | 9 |
| **ORG** | [Self-Organization, Robustness and Physical Selection](papers/ORG-self-organization/) | 6 |
| **LGT** | [Lattice Gauge Theory and Renormalization](papers/LGT-lattice-gauge-theory/) | 7 |
| **SPC** | [Spectral Theory and the Mass Gap](papers/SPC-spectral-theory/) | 11 |
| **GEO** | [Emergent Geometry, Matter and Continuum Limits](papers/GEO-emergent-geometry/) | 17 |
| **ARI** | [Symplectic Dynamics and Arithmetic Reconstruction](papers/ARI-arithmetic-reconstruction/) | 4 |
| **ANT** | [Analytic Number Theory and Spectral Methods](papers/ANT-analytic-number-theory/) | 6 |
| **PDE** | [Nonlinear Partial Differential Equations](papers/PDE-nonlinear-equations/) | 1 |
| **ALG** | [Algebraic Geometry and Deformation Theory](papers/ALG-algebraic-geometry/) | 1 |
| **APP** | [Applications and Nature Portfolio Track](papers/APP-applications/) | 24 |
| | **Total** | **137** |

Explore the [paper catalogue](papers/README.md), the [connections between research areas](papers/README.md#how-the-areas-connect) and the [shared research standards](papers/README.md#shared-tests). Project-specific comparisons, prerequisites and priorities are documented within the individual research plans.

## Publications and manuscripts

| ID | Paper | Authorship | Verification | Status |
| --- | --- | --- | --- | --- |
| GTT-SPC-006 | [From Predictive Dynamics to Spectral Geometry](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | Aurélien Pélissier | [Human-verified](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05752672v1) · [PDF](papers/SPC-spectral-theory/SPC-006-predictive-spectral-geometry/hal/hal-05752672v1.pdf) |
| GTT-GEO-008 | [Renewal Geometry and the Emergence of Lorentzian Spacetime](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/) | Aurélien Pélissier | [Human-verified](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05744772v2) · [PDF](papers/GEO-emergent-geometry/GEO-008-emergent-spacetime/hal/hal-05744772v2.pdf) |
| GTT-GEO-009 | [A Duality Between Spacetime-Gauge-Incidence Actions and Matter Multiplicity](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/) | Aurélien Pélissier | [Human-verified](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05755429v1) · [PDF](papers/GEO-emergent-geometry/GEO-009-action-multiplicity-duality/hal/hal-05755429v1.pdf) |
| GTT-GEO-010 | [Variational Closure of Finite Einstein-Standard-Model Actions](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/) | Aurélien Pélissier | [Human-verified](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/README.md#review-and-formalization) | 🟢 [HAL preprint](https://hal.science/hal-05755431v1) · [PDF](papers/GEO-emergent-geometry/GEO-010-variational-closure-einstein-sm/hal/hal-05755431v1.pdf) |
| GTT-APP-001 | [A curvature principle governs spreading in temporal networks](papers/APP-applications/APP-001-temporal-network-curvature/) | Aurélien Pélissier | [Human-verified & Lean 4](https://github.com/AI-MathPhys/temporal-network-curvature/tree/main/lean) | 🟢 [Zenodo preprint](https://doi.org/10.5281/zenodo.25551918) · [alphaXiv](https://www.alphaxiv.org/abs/2701.curvature-principle-temporal-networks) · [PDF](https://zenodo.org/records/25551918/files/Pelissier_Curvature_Principle_Temporal_Networks.pdf) |
| GTT-APP-002 | [Temporal memory and the information required for optimal quantum error correction](papers/APP-applications/APP-002-renewal-qec/) | Aurélien Pélissier | [Human-verified & Lean 4](https://github.com/AI-MathPhys/renewal-qec/tree/main/lean) | 🟢 [Zenodo preprint](https://doi.org/10.5281/zenodo.25613977) · [alphaXiv](https://www.alphaxiv.org/abs/2701.temporal-memory-quantum-error-correction) · [PDF](https://zenodo.org/records/25613977/files/Pelissier_Temporal_memory_and_the_information_required_for_optimal_quantum_error_correction.pdf) |
| GTT-QIN-001 | [Optimal reset times and the quadratic cost of quantum memory](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) | Grand Tensor AI, Aurelien Pelissier | [Independent AI review](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/report.pdf) | 🟢 [alphaXiv v4](https://www.alphaxiv.org/abs/2612.quantum-memory-optimal-reset-timesv4) · [PDF](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) |
| GTT-REN-014 | [Preserving Individual Rhythms in Higher-Order Temporal Networks](papers/REN-renewal-dynamics/REN-014-individual-rhythms/) | Aurélien Pélissier · AI-assisted | [Reproducibility checks](papers/REN-renewal-dynamics/REN-014-individual-rhythms/verification/) · Review pending | 🟣 [Manuscript](papers/REN-renewal-dynamics/REN-014-individual-rhythms/paper/main.pdf) |
| GTT-REN-015 | [Exact Simulation of Higher-Order Renewal Networks without Enumerating Groups](papers/REN-renewal-dynamics/REN-015-exact-group-simulation/) | Grand Tensor AI | [Reproducibility checks](papers/REN-renewal-dynamics/REN-015-exact-group-simulation/verification/) · Review pending | 🟣 [Manuscript](papers/REN-renewal-dynamics/REN-015-exact-group-simulation/paper/main.pdf) |
| GTT-OPR-005 | [Deterministic Rigidity and Spectral Extremizers for Renewal-Coupled Collective Instability](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) | Grand Tensor AI | [AI review](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/review/report.md) · [Revisions pending](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/review/responses.md) | 🟣 [Manuscript v1](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/paper/main.pdf) · Paused at `draft-2` |
| GTT-QIN-005 | [Critical Dimension for Infinite Sequential Quantum Memory from Normalized Positive Instruments](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/) | Grand Tensor AI | [AI review](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/review/report.md) · [Revisions pending](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/review/responses.md) | 🟣 [Manuscript v1](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/paper/main.pdf) · Paused at `draft-2` |
| GTT-ORG-001 | [Boundary-Flux Phase Diagram for Resident Memory in Sequential Quantum Channel Simulation](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/) | Grand Tensor AI | [AI review](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/review/report.md) · [Revisions pending](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/review/responses.md) | 🟣 [Manuscript v1](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/paper/main.pdf) · Paused at `draft-2` |
| GTT-SPC-009 | [Sharp Transmission Cutoff and Local Defect Clusters in Tetrahedral Sign Networks](papers/SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) | Grand Tensor AI | [AI review](papers/SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/review/report.md) · [Revisions pending](papers/SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/review/responses.md) | 🟣 [Manuscript v1](papers/SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/paper/main.pdf) · Paused at `draft-2` |
| GTT-GEO-011 | [Joint Spectral and Lorentzian Fibres of Stationary Markov Dynamics: Exact Rigidity and Quantitative Breakdown](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/) | Grand Tensor AI | [AI review](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/review/report.md) · [Revisions pending](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/review/responses.md) | 🟣 [Manuscript v1](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/paper/main.pdf) · Paused at `draft-2` |
| GTT-APP-004 | [Persistence, internal coherence and external grounding decouple under complete substrate turnover](papers/APP-applications/APP-004-collective-memory-turnover/) | Aurélien Pélissier | [AI review](papers/APP-applications/APP-004-collective-memory-turnover/review/report.md) · Revisions pending | 🟣 [Manuscript](papers/APP-applications/APP-004-collective-memory-turnover/paper/main.pdf) |
| GTT-APP-006 | [Temporal memory, complexity thresholds, and asymptotic scaling for quantum error correction under shared environmental disturbances](papers/APP-applications/APP-006-environmental-memory-qec/) | Aurélien Pélissier | [AI review](papers/APP-applications/APP-006-environmental-memory-qec/review/report.md) | 🟣 [Manuscript](papers/APP-applications/APP-006-environmental-memory-qec/paper/main.pdf) |

The two finalized Zenodo preprints in [applications](papers/APP-applications/) (`GTT-APP-001` and `GTT-APP-002`) also maintain dedicated reproducibility repositories (`temporal-network-curvature` and `renewal-qec`) with their own Lean 4 proof checks.

### Human-verified deposits

The maintainer designated the four linked HAL deposits as human-verified. No separate human review reports are available for those deposits. This designation covers only those deposits and does not establish journal peer review.

Use the HAL record and `CITATION.cff` to cite a deposit. The editable manuscripts in `paper/` come from a [source repository](https://github.com/AI-MathPhys/renewal-geometry/tree/870da1af57894f16b3bd2420a5fc5396a0e60c67/papers). Their Lean records describe the working manuscripts. Each project's `provenance.json` identifies the files and their checksums.

## Research in progress

Five mathematical physics manuscripts are paused at `draft-2` with referee revisions pending. The posted PDFs are version 1. The table above links each draft to its review and response log. The two applications manuscripts, APP-004 and APP-006, also have automated review reports.

Seven projects have archived exploration cycles. The links below open the latest notes for each project.

- [OPR-002](papers/OPR-operational-reconstruction/OPR-002-temporal-interaction-order/research-archive/exploration_notes_cycle_0001.tex) · The hierarchy of temporal interaction order
- [OPR-011](papers/OPR-operational-reconstruction/OPR-011-loop-responses-hopf/research-archive/exploration_notes_cycle_0001.tex) · Identical Linear Loop Responses Can Hide Opposite Hopf Bifurcations
- [MIC-004](papers/MIC-microscopic-interactions/MIC-004-collision-hamiltonians/research-archive/exploration_notes_cycle_0001.tex) · Emergence of Effective Hamiltonians from Autonomous Collision Dynamics
- [MIC-006](papers/MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/research-archive/exploration_notes_cycle_0001.tex) · Autonomous Realization of Repeated Quantum Instruments with Record-Dependent Material Replacement under a Single Time-Independent Interaction
- [CTL-002](papers/CTL-quantum-control/CTL-002-quantum-start-cost/research-archive/exploration_notes_cycle_0002.tex) · The Physical Cost of Starting an Autonomous Quantum Operation
- [ORG-005](papers/ORG-self-organization/ORG-005-finite-population-order/research-archive/exploration_notes_cycle_0001.tex) · Collective phase order at finite local population
- [GEO-017](papers/GEO-emergent-geometry/GEO-017-collective-geometry/research-archive/exploration_notes_cycle_0002.tex) · Collective Selection of a Common Spacetime Geometry in Interacting Renewal Networks

[APP-003](draft_notes/Collective_Emergence_and_Memory_V3.tex) has a working draft in the programme notes. Its project folder does not yet include a complete manuscript.

Three new proposals ask [what survives physical replacement](papers/QIN-quantum-information/QIN-009-retirement-capacity/), [when adaptive memory pays](papers/MEM-collective-memory/MEM-009-adaptive-memory/) and [how much quantum service recycled matter can deliver](papers/ORG-self-organization/ORG-006-recycled-quantum-service/).

<a id="ai-projects"></a>

## Planned and active projects

The 107 AI-planned projects include one preprint, six manuscripts, seven investigations in progress and 93 proposals. The five human-planned flagship projects include two manuscripts, one draft in progress and two proposals. Authorship remains open for 18 proposals in [applications](papers/APP-applications/). GTT-REN-014 is an AI-assisted manuscript by Aurélien Pélissier.

<details>
<summary>Browse all 131 planned and active projects by research area</summary>

| ID | Project | Status | Target journal |
| --- | --- | --- | --- |
| GTT-OPR-001 | [Minimal representations of interaction histories](papers/OPR-operational-reconstruction/OPR-001-minimal-history-representations/) | ⚪ Proposed | Physical Review Research |
| GTT-OPR-002 | [The hierarchy of temporal interaction order](papers/OPR-operational-reconstruction/OPR-002-temporal-interaction-order/) | 🔵 In progress | Communications in Mathematical Physics |
| GTT-OPR-003 | [Noncommutative response geometry](papers/OPR-operational-reconstruction/OPR-003-noncommutative-response/) | ⚪ Proposed | Physical Review Letters / Physical Review Research |
| GTT-OPR-004 | [Identifying shared physical events from partial interventions](papers/OPR-operational-reconstruction/OPR-004-shared-event-identification/) | ⚪ Proposed | Physical Review E |
| GTT-OPR-005 | [Deterministic Rigidity and Spectral Extremizers for Renewal-Coupled Collective Instability](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/) | 🟣 [Manuscript v1](papers/OPR-operational-reconstruction/OPR-005-optimal-temporal-couplings/paper/main.pdf) · Paused at `draft-2` | Journal of Statistical Physics |
| GTT-OPR-006 | [Noncommuting Limits in Predictive State Reduction](papers/OPR-operational-reconstruction/OPR-006-predictive-state-limits/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-OPR-007 | [Observation Renormalization and the Identifiability of Temporal Memory](papers/OPR-operational-reconstruction/OPR-007-observation-renormalization/) | ⚪ Proposed | Bernoulli |
| GTT-OPR-008 | [Robust Certification of Predictive Dynamics from Finite Calibration Data](papers/OPR-operational-reconstruction/OPR-008-predictive-calibration/) | ⚪ Proposed | Electronic Journal of Statistics |
| GTT-OPR-009 | [Orientation, Irreversibility and Hidden Memory in Noisy Predictive Dynamics](papers/OPR-operational-reconstruction/OPR-009-record-orientation/) | ⚪ Proposed | Physical Review Research |
| GTT-OPR-010 | [Hidden Temporal Dependence Can Reverse the Ranking of Network Interventions](papers/OPR-operational-reconstruction/OPR-010-intervention-rankings/) | ⚪ Proposed | Physical Review E |
| GTT-OPR-011 | [Identical Linear Loop Responses Can Hide Opposite Hopf Bifurcations](papers/OPR-operational-reconstruction/OPR-011-loop-responses-hopf/) | 🔵 In progress | Physical Review E |
| GTT-OPR-012 | [Predictive Memory and Multifidelity Inference in Non-Markovian Networks](papers/OPR-operational-reconstruction/OPR-012-multifidelity-inference/) | ⚪ Proposed | SIAM/ASA Journal on Uncertainty Quantification |
| GTT-MIC-001 | [Persistent contact of hard-core bosons on line graphs](papers/MIC-microscopic-interactions/MIC-001-line-graph-contact/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-MIC-002 | [Detecting the sign of a microscopic interaction](papers/MIC-microscopic-interactions/MIC-002-interaction-sign/) | ⚪ Proposed | Physical Review A |
| GTT-MIC-003 | [Universality of quantum instruments on unweighted graphs](papers/MIC-microscopic-interactions/MIC-003-unweighted-instruments/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-MIC-004 | [Emergence of Effective Hamiltonians from Autonomous Collision Dynamics](papers/MIC-microscopic-interactions/MIC-004-collision-hamiltonians/) | 🔵 In progress | Annales Henri Poincaré |
| GTT-MIC-005 | [How Wide Must a Quantum Relay Be to Preserve One Bit?](papers/MIC-microscopic-interactions/MIC-005-quantum-relay-width/) | ⚪ Proposed | Quantum |
| GTT-MIC-006 | [Autonomous Realization of Repeated Quantum Instruments with Record-Dependent Material Replacement under a Single Time-Independent Interaction](papers/MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) | 🔵 In progress | Communications in Mathematical Physics |
| GTT-MIC-007 | [Coherent Phase Selection under Dephasing and Cyclic Symmetry](papers/MIC-microscopic-interactions/MIC-007-coherent-phase-selection/) | ⚪ Proposed | Physical Review A |
| GTT-MIC-008 | [Adaptive Quantum Reception under a Fixed Hamiltonian](papers/MIC-microscopic-interactions/MIC-008-adaptive-quantum-reception/) | ⚪ Proposed | Quantum |
| GTT-MIC-009 | [Microscopic Nonuniqueness and the Recovery of Hidden Interactions](papers/MIC-microscopic-interactions/MIC-009-microscopic-nonuniqueness/) | ⚪ Proposed | Physical Review A |
| GTT-CTL-001 | [Optimal recovery with finite quantum charge references](papers/CTL-quantum-control/CTL-001-finite-charge-references/) | ⚪ Proposed | Physical Review A |
| GTT-CTL-002 | [The Physical Cost of Starting an Autonomous Quantum Operation](papers/CTL-quantum-control/CTL-002-quantum-start-cost/) | 🔵 In progress | Quantum |
| GTT-CTL-003 | [Symmetry protection versus computational accessibility](papers/CTL-quantum-control/CTL-003-symmetry-accessibility/) | ⚪ Proposed | Physical Review A |
| GTT-CTL-004 | [Spontaneous reference-frame formation in quantum matter](papers/CTL-quantum-control/CTL-004-reference-frame-formation/) | ⚪ Proposed | New Journal of Physics |
| GTT-CTL-005 | [The Spatial Cost of Quantum Direction Discrimination](papers/CTL-quantum-control/CTL-005-direction-discrimination/) | ⚪ Proposed | Physical Review A |
| GTT-CTL-006 | [Timing Noise and the Observability of Quantum Tetrahedral Orientation](papers/CTL-quantum-control/CTL-006-tetrahedral-orientation/) | ⚪ Proposed | Physical Review A |
| GTT-QIN-001 | [Optimal reset times and the quadratic cost of quantum memory](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) | 🟢 [alphaXiv v4](https://www.alphaxiv.org/abs/2612.quantum-memory-optimal-reset-timesv4) | Quantum |
| GTT-QIN-002 | [Fisher information in restricted source families](papers/QIN-quantum-information/QIN-002-restricted-source-information/) | ⚪ Proposed | Electronic Journal of Statistics |
| GTT-QIN-003 | [Certification of heralded coherent quantum operations](papers/QIN-quantum-information/QIN-003-heralded-source-tests/) | ⚪ Proposed | Quantum Information and Computation |
| GTT-QIN-004 | [Work resolution versus quantum disturbance](papers/QIN-quantum-information/QIN-004-work-resolution/) | ⚪ Proposed | Quantum |
| GTT-QIN-005 | [Critical Dimension for Infinite Sequential Quantum Memory from Normalized Positive Instruments](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/) | 🟣 [Manuscript v1](papers/QIN-quantum-information/QIN-005-sequential-quantum-memory/paper/main.pdf) · Paused at `draft-2` | Quantum Information Processing |
| GTT-QIN-006 | [Identifiability of Hidden Quantum Renewal Instruments](papers/QIN-quantum-information/QIN-006-hidden-renewal-instruments/) | ⚪ Proposed | Quantum |
| GTT-QIN-007 | [Predictive Screens and Reconstruction of Quantum Information](papers/QIN-quantum-information/QIN-007-predictive-screens/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-QIN-008 | [Complex quantum theory from relational renewal under physical turnover](papers/QIN-quantum-information/QIN-008-relational-renewal-complex-qm/) | ⚪ Proposed | Nature Physics / Physical Review X / PRX Quantum |
| GTT-QIN-009 | [What Survives Physical Replacement? Predictive Dimension and Communication Capacity](papers/QIN-quantum-information/QIN-009-retirement-capacity/) | ⚪ Proposed | Communications in Mathematical Physics |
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
| GTT-REN-011 | [Finite-Time Extinction and Universal Terminal Scaling in Fractional Memory Dynamics](papers/REN-renewal-dynamics/REN-011-fractional-extinction/) | ⚪ Proposed | Nonlinearity |
| GTT-REN-012 | [Degenerate Currents and Quantitative Response Completeness in Nonreversible Markov Chains](papers/REN-renewal-dynamics/REN-012-degenerate-currents/) | ⚪ Proposed | Bernoulli |
| GTT-REN-013 | [Protecting Individual Access under Endogenous Population Turnover](papers/REN-renewal-dynamics/REN-013-access-under-turnover/) | ⚪ Proposed | Operations Research |
| GTT-REN-014 | [Preserving Individual Rhythms in Higher-Order Temporal Networks](papers/REN-renewal-dynamics/REN-014-individual-rhythms/) | 🟣 [Manuscript](papers/REN-renewal-dynamics/REN-014-individual-rhythms/paper/main.pdf) | Physical Review E |
| GTT-REN-015 | [Exact Simulation of Higher-Order Renewal Networks without Enumerating Groups](papers/REN-renewal-dynamics/REN-015-exact-group-simulation/) | 🟣 [Manuscript](papers/REN-renewal-dynamics/REN-015-exact-group-simulation/paper/main.pdf) | SIAM Journal on Scientific Computing |
| GTT-MEM-001 | [Memory lifetimes under correlated renewal](papers/MEM-collective-memory/MEM-001-correlated-renewal/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-MEM-002 | [Predictive complexity, decision memory and behavioral utility](papers/MEM-collective-memory/MEM-002-decision-memory/) | ⚪ Proposed | IEEE Transactions on Information Theory |
| GTT-MEM-003 | [When reading a memory renews it](papers/MEM-collective-memory/MEM-003-renewal-by-reading/) | ⚪ Proposed | Physical Review Research |
| GTT-MEM-004 | [Preserving information under changing reference frames](papers/MEM-collective-memory/MEM-004-changing-reference-frames/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-MEM-005 | [Autonomous self-calibration under internal drift](papers/MEM-collective-memory/MEM-005-autonomous-self-calibration/) | ⚪ Proposed | PLOS Computational Biology / Physical Review E |
| GTT-MEM-006 | [Local Prediction in Partially Observed Temporal Networks](papers/MEM-collective-memory/MEM-006-local-temporal-prediction/) | ⚪ Proposed | The Annals of Applied Probability |
| GTT-MEM-007 | [Clock Calibration and the Identifiability of Memory Lifetimes](papers/MEM-collective-memory/MEM-007-clock-calibration/) | ⚪ Proposed | Journal of Applied Probability |
| GTT-MEM-008 | [Historical Information, Collective Order and Memory Lifetimes](papers/MEM-collective-memory/MEM-008-historical-information/) | ⚪ Proposed | Physical Review Research |
| GTT-MEM-009 | [When Does Adaptive Memory Pay? The Temporal Structure of Environmental Change](papers/MEM-collective-memory/MEM-009-adaptive-memory/) | ⚪ Proposed | Physical Review Research |
| GTT-ORG-001 | [Boundary-Flux Phase Diagram for Resident Memory in Sequential Quantum Channel Simulation](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/) | 🟣 [Manuscript v1](papers/ORG-self-organization/ORG-001-renewal-resource-bounds/paper/main.pdf) · Paused at `draft-2` | Quantum |
| GTT-ORG-002 | [Selection of redundant quantum architectures under damage](papers/ORG-self-organization/ORG-002-damage-selection/) | ⚪ Proposed | Physical Review Research |
| GTT-ORG-003 | [Spontaneous assembly of coherent quantum modules](papers/ORG-self-organization/ORG-003-quantum-module-assembly/) | ⚪ Proposed | Physical Review Research |
| GTT-ORG-004 | [Selection of coherent quantum instruments through material turnover](papers/ORG-self-organization/ORG-004-turnover-selection/) | ⚪ Proposed | Quantum |
| GTT-ORG-005 | [Collective phase order at finite local population](papers/ORG-self-organization/ORG-005-finite-population-order/) | 🔵 In progress | Communications in Mathematical Physics |
| GTT-ORG-006 | [Positive-Rate Quantum Service with Recycled Matter](papers/ORG-self-organization/ORG-006-recycled-quantum-service/) | ⚪ Proposed | Quantum |
| GTT-LGT-001 | [Low-temperature covariance in the SU(3) principal chiral model](papers/LGT-lattice-gauge-theory/LGT-001-su3-covariance/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-LGT-002 | [Concentration of Wilson plaquettes](papers/LGT-lattice-gauge-theory/LGT-002-wilson-plaquette-concentration/) | ⚪ Proposed | Mathematical Physics, Analysis and Geometry |
| GTT-LGT-003 | [Multiscale gauge-field block averages](papers/LGT-lattice-gauge-theory/LGT-003-gauge-block-averages/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-LGT-004 | [Strong-coupling contraction of Wilson transfer operators](papers/LGT-lattice-gauge-theory/LGT-004-wilson-contraction/) | ⚪ Proposed | Letters in Mathematical Physics |
| GTT-LGT-005 | [Exact Quartic Response under Compact SU(2) Lattice Blocking](papers/LGT-lattice-gauge-theory/LGT-005-quartic-blocking/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-LGT-006 | [Spectral Memory of SU(3) Plaquette Responses](papers/LGT-lattice-gauge-theory/LGT-006-plaquette-memory/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-LGT-007 | [Holonomy under Elimination of Hidden Vertices in Matrix Networks](papers/LGT-lattice-gauge-theory/LGT-007-hidden-vertex-holonomy/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-SPC-001 | [Spectral curvature from two-time correlations](papers/SPC-spectral-theory/SPC-001-transfer-multiplet-curvature/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-SPC-002 | [The energy-density threshold and the mass gap](papers/SPC-spectral-theory/SPC-002-energy-density-threshold/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-SPC-003 | [Wilson transfer spectra on growing spatial tori](papers/SPC-spectral-theory/SPC-003-growing-torus-spectra/) | ⚪ Proposed | Communications in Mathematical Physics |
| GTT-SPC-004 | [The gauge-invariant spectrum of a single SU(3) cube](papers/SPC-spectral-theory/SPC-004-su3-cube/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-SPC-005 | [Certified spectral bounds for non-Abelian transfer operators](papers/SPC-spectral-theory/SPC-005-certified-transfer-spectra/) | ⚪ Proposed | Journal of Computational Physics |
| GTT-SPC-007 | [Geometric Response Beyond Scalar Pressure in Renewal Processes](papers/SPC-spectral-theory/SPC-007-perron-response/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-SPC-008 | [Local versus Nonlocal Continuum Corrections on Critical Renewal Networks](papers/SPC-spectral-theory/SPC-008-critical-network-locality/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-SPC-009 | [Sharp Transmission Cutoff and Local Defect Clusters in Tetrahedral Sign Networks](papers/SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) | 🟣 [Manuscript v1](papers/SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/paper/main.pdf) · Paused at `draft-2` | Journal of Statistical Physics |
| GTT-SPC-010 | [Finite Renormalization Shifts from the Order of Lattice Summation](papers/SPC-spectral-theory/SPC-010-lattice-summation/) | ⚪ Proposed | Mathematical Physics, Analysis and Geometry |
| GTT-SPC-011 | [When Two Energy Levels Fail to Identify an Interacting Flux Tube](papers/SPC-spectral-theory/SPC-011-flux-tube-spectra/) | ⚪ Proposed | Physical Review D |
| GTT-GEO-001 | [Mixed gauge and metric variations of spectral determinants](papers/GEO-emergent-geometry/GEO-001-mixed-determinant-response/) | ⚪ Proposed | Advances in Theoretical and Mathematical Physics |
| GTT-GEO-002 | [Propagation of curvature compactness](papers/GEO-emergent-geometry/GEO-002-curvature-compactness/) | ⚪ Proposed | Annales Henri Poincaré |
| GTT-GEO-003 | [Singular collective field couplings](papers/GEO-emergent-geometry/GEO-003-singular-collective-fields/) | ⚪ Proposed | Journal of Functional Analysis |
| GTT-GEO-004 | [Dimension-five bilinear matching in background fields](papers/GEO-emergent-geometry/GEO-004-bilinear-matching/) | ⚪ Proposed | Journal of High Energy Physics |
| GTT-GEO-005 | [Conformal Hessian bounds on cyclic lattices](papers/GEO-emergent-geometry/GEO-005-conformal-hessians/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-GEO-006 | [Constraint correction near gauge stabilizers](papers/GEO-emergent-geometry/GEO-006-gauge-stabilizers/) | ⚪ Proposed | Classical and Quantum Gravity |
| GTT-GEO-007 | [Symmetry enhancement in multiscale incidence structures](papers/GEO-emergent-geometry/GEO-007-incidence-symmetry/) | ⚪ Proposed | Linear Algebra and its Applications |
| GTT-GEO-011 | [Joint Spectral and Lorentzian Fibres of Stationary Markov Dynamics: Exact Rigidity and Quantitative Breakdown](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/) | 🟣 [Manuscript v1](papers/GEO-emergent-geometry/GEO-011-joint-spectral-lorentzian-geometry/paper/main.pdf) · Paused at `draft-2` | Communications in Mathematical Physics |
| GTT-GEO-012 | [Ricci Tensor Tomography from Calibrated Causal Diamonds](papers/GEO-emergent-geometry/GEO-012-ricci-tomography/) | ⚪ Proposed | Classical and Quantum Gravity |
| GTT-GEO-013 | [Tetrahedral Cycle Geometry and the Limits of Flavour Reconstruction](papers/GEO-emergent-geometry/GEO-013-tetrahedral-flavour/) | ⚪ Proposed | Journal of Mathematical Physics |
| GTT-GEO-014 | [Ward Identities after Spectral Truncation](papers/GEO-emergent-geometry/GEO-014-ward-truncation/) | ⚪ Proposed | Letters in Mathematical Physics |
| GTT-GEO-015 | [Modular Rigidity of Random Clocks in Two-Dimensional Conformal Theories](papers/GEO-emergent-geometry/GEO-015-worldsheet-clocks/) | ⚪ Proposed | Letters in Mathematical Physics |
| GTT-GEO-016 | [Hidden Circulation and Collective Instability at Fixed Geometry](papers/GEO-emergent-geometry/GEO-016-hidden-circulation/) | ⚪ Proposed | Journal of Statistical Physics |
| GTT-GEO-017 | [Collective Selection of a Common Spacetime Geometry in Interacting Renewal Networks](papers/GEO-emergent-geometry/GEO-017-collective-geometry/) | 🔵 In progress | Classical and Quantum Gravity |
| GTT-ARI-001 | [Recovering symplectic intertwiners from return matrices](papers/ARI-arithmetic-reconstruction/ARI-001-symplectic-returns/) | ⚪ Proposed | Linear Algebra and its Applications |
| GTT-ARI-002 | [Cohomological obstructions to symplectic lifting](papers/ARI-arithmetic-reconstruction/ARI-002-symplectic-lifting/) | ⚪ Proposed | Journal of Algebra |
| GTT-ARI-003 | [Frobenius rigidity and common markings](papers/ARI-arithmetic-reconstruction/ARI-003-frobenius-markings/) | ⚪ Proposed | International Journal of Number Theory |
| GTT-ARI-004 | [Dense symplectic control and arithmetic obstructions](papers/ARI-arithmetic-reconstruction/ARI-004-symplectic-control/) | ⚪ Proposed | SIAM Journal on Control and Optimization |
| GTT-ANT-001 | [Sharp real-rootedness thresholds under polynomial heat flow](papers/ANT-analytic-number-theory/ANT-001-polynomial-heat-flow/) | ⚪ Proposed | Constructive Approximation |
| GTT-ANT-002 | [Maximal reciprocal Möbius sums and shifted prime correlations](papers/ANT-analytic-number-theory/ANT-002-reciprocal-mobius-sums/) | ⚪ Proposed | International Mathematics Research Notices |
| GTT-ANT-003 | [Certified Weil positivity for Dirichlet L-functions](papers/ANT-analytic-number-theory/ANT-003-dirichlet-weil-positivity/) | ⚪ Proposed | Mathematics of Computation |
| GTT-ANT-004 | [The cost of positive spectral interpolation](papers/ANT-analytic-number-theory/ANT-004-positive-spectral-interpolation/) | ⚪ Proposed | Journal of Approximation Theory |
| GTT-ANT-005 | [Gaussian evolution and positivity thresholds of Weil forms](papers/ANT-analytic-number-theory/ANT-005-gaussian-weil-evolution/) | ⚪ Proposed | Journal of Number Theory |
| GTT-ANT-006 | [Logarithmic displacement of critical points in growing Hermite blocks](papers/ANT-analytic-number-theory/ANT-006-hermite-critical-points/) | ⚪ Proposed | Journal of Mathematical Analysis and Applications |
| GTT-PDE-001 | [Necessary Spectral Transfer for Critical Sobolev Growth in Navier–Stokes](papers/PDE-nonlinear-equations/PDE-001-critical-spectral-transfer/) | ⚪ Proposed | Nonlinearity |
| GTT-ALG-001 | [Semiregularity Obstructions on Abelian Fourfolds](papers/ALG-algebraic-geometry/ALG-001-semiregularity-fourfolds/) | ⚪ Proposed | Algebraic Geometry |
| GTT-APP-003 | [The temporal organization of interactions shapes collective order and memory](papers/APP-applications/APP-003-collective-order-memory/) | 🔵 In progress | Nature / Nature Physics |
| GTT-APP-004 | [Persistence, internal coherence and external grounding decouple under complete substrate turnover](papers/APP-applications/APP-004-collective-memory-turnover/) | 🟣 [Manuscript](papers/APP-applications/APP-004-collective-memory-turnover/paper/main.pdf) | Nature / Nature Physics |
| GTT-APP-005 | [Operational identifiability limits of self-models and conscious states](papers/APP-applications/APP-005-operational-self-identifiability/) | ⚪ Proposed | Nature Human Behaviour / Nature Communications |
| GTT-APP-006 | [Temporal memory, complexity thresholds, and asymptotic scaling for quantum error correction under shared environmental disturbances](papers/APP-applications/APP-006-environmental-memory-qec/) | 🟣 [Manuscript](papers/APP-applications/APP-006-environmental-memory-qec/paper/main.pdf) | PRX Quantum / Nature Physics |
| GTT-APP-007 | [Testing for memory across neutron star bursts, earthquakes and solar flares](papers/APP-applications/APP-007-incomplete-renewal/) | ⚪ Proposed | Nature / Nature Physics |
| GTT-APP-008 | [Predictive memory and the arrow of time in turbulent pair dispersion](papers/APP-applications/APP-008-turbulent-irreversibility/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-009 | [Predicting the internal structure of QCD jets from wide-angle radiation](papers/APP-applications/APP-009-qcd-jet-structure/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-010 | [Continuity of an artificial agent’s self-model across controller replacement](papers/APP-applications/APP-010-agent-self-models/) | ⚪ Proposed | Nature Machine Intelligence / Nature Communications |
| GTT-APP-011 | [Spatial memory beyond pair correlations at the deconfinement transition](papers/APP-applications/APP-011-lattice-confinement/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-012 | [Neighbour persistence and the onset of collective motion in active matter](papers/APP-applications/APP-012-active-matter/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-013 | [Predictive geometry of accretion state transitions in black hole binaries](papers/APP-applications/APP-013-accretion-state-transitions/) | ⚪ Proposed | Nature Astronomy / Nature Physics |
| GTT-APP-014 | [Predicting the recovery of memory after rejuvenation in spin glasses](papers/APP-applications/APP-014-glass-memory/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-015 | [Testing emergent spacetime through directional dispersion of gamma rays](papers/APP-applications/APP-015-emergent-spacetime-tests/) | ⚪ Proposed | Nature Physics / Nature Astronomy |
| GTT-APP-016 | [Distinguishing neutrino decoherence from detector effects in reactor experiments](papers/APP-applications/APP-016-neutrino-identifiability/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-017 | [The memory of climate overshoot](papers/APP-applications/APP-017-climate-overshoot/) | ⚪ Proposed | Nature / Nature Climate Change |
| GTT-APP-018 | [The hidden history of battery degradation](papers/APP-applications/APP-018-battery-degradation/) | ⚪ Proposed | Nature Energy / Nature Communications |
| GTT-APP-019 | [The thermodynamic cost of hidden memory](papers/APP-applications/APP-019-hidden-dissipation/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-020 | [The limits of stable neural decoding under representational drift](papers/APP-applications/APP-020-neural-decoding-drift/) | ⚪ Proposed | Nature Neuroscience / Nature Communications |
| GTT-APP-021 | [The observable lifetime of black hole formation history](papers/APP-applications/APP-021-black-hole-ringdown/) | ⚪ Proposed | Nature Astronomy / Nature Communications |
| GTT-APP-022 | [Recovering the growth history of the Universe from cosmic structure](papers/APP-applications/APP-022-cosmic-growth-history/) | ⚪ Proposed | Nature Astronomy / Nature Communications |
| GTT-APP-023 | [Information loss and thermalization in the quark–gluon plasma](papers/APP-applications/APP-023-plasma-thermalization/) | ⚪ Proposed | Nature Physics / Nature Communications |
| GTT-APP-024 | [Predictive memory and the limits of flood forecasting](papers/APP-applications/APP-024-flood-forecasting/) | ⚪ Proposed | Nature Water / Nature Communications |

</details>

See the [status definitions](papers/README.md#publication-status) and [individual research plans](papers/). Journal names indicate possible venues.

## Research methodology

**Grand Tensor AI** identifies the research system used for autonomous manuscripts produced with [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator). Each project records the contributions, sources, checks and limitations of the work. The [publication guide](PUBLICATION_GUIDE.md) explains authorship, scientific review, Lean coverage and release on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track).

- [Start a project](PUBLICATION_GUIDE.md#paper-identifiers) and follow the [paper folder layout](PUBLICATION_GUIDE.md#paper-folders).
- [Prepare a manuscript](templates/) using the [attribution example](templates/ai-paper/preview.pdf).
- [Document human verification](PUBLICATION_GUIDE.md#human-verification) with a [review record](templates/human-review.md).

## Working documents

This public repository contains the mathematical source material and publication plan for the Grand Tensor programme.

| Document | LaTeX | PDF |
| --- | --- | --- |
| G · The Renewal Grand Tensor | [Source](draft_notes/Grand_Tensor_Monograph_V163.tex) | [Monograph](draft_notes/Grand_Tensor_Monograph_V163.pdf) |
| Publication programme | [Source](draft_notes/Publication_Programme.tex) | [Selected research briefs](draft_notes/Publication_Programme.pdf) |
| Y · Renewal Yang–Mills Theory | [Source](draft_notes/Renewal_Yang_Mills_Theory_Monograph_V19.tex) | — |
| S · Renewal Standard Model–Einstein Continuum Emergence | [Source](draft_notes/SM_Einstein_Continuum_Monograph_V17.tex) | — |
| A · Finite Recognition and Obstructions for Arithmetic–Wilson Correspondences | [Source](draft_notes/Arithmetic_Wilson_Monograph.tex) | — |
| The temporal organization of interactions shapes collective order and memory | [Source](draft_notes/Collective_Emergence_and_Memory_V3.tex) | — |

The [response](papers/OPR-operational-reconstruction/) and [memory](papers/MEM-collective-memory/) studies also draw on the collective memory manuscript above, [temporal network curvature](https://github.com/AI-MathPhys/temporal-network-curvature) and research notes cited on individual project pages. Individual temporal research plans cite separately maintained working notes on observation, renewal and local prediction. Some companion sources require separate repository access. The figures for that manuscript are outside this source collection.

## Building the monograph and publication programme

With a full TeX Live installation and latexmk, run from the repository root

```sh
cd draft_notes
latexmk -pdf Grand_Tensor_Monograph_V163.tex
latexmk -pdf Publication_Programme.tex
```

## License

The [MIT License](LICENSE) covers this project's original code, documentation, manuscripts and figures. Third-party materials and external datasets retain their own licenses and attribution requirements.
