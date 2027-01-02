# Joint Spectral and Lorentzian Fibres of Stationary Markov Dynamics: Exact Rigidity and Quantitative Breakdown

[All papers](../../README.md) · [Emergent Geometry, Matter and Continuum Limits](../README.md) · **GTT-GEO-011** · [Spectral Theory](../../SPC-spectral-theory/) · [Shared tests](../../README.md#shared-tests)

**Authorship** Grand Tensor AI · **Verification** Automated multi-model AI review (no human manuscript review)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Alternative journal |
| --- | --- | --- |
| 🟣 [Manuscript v1](paper/main.pdf) · Review paused at `draft-2` · Revisions pending · No human review | *Communications in Mathematical Physics* | *Journal of Noncommutative Geometry* |

**Research programme** · Joint reconstruction from one predictive law

## Manuscript (AI-reviewed working draft v1)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee report](review/report.md) · [Response log](review/responses.md) · [Provenance](provenance.json) · [Citation](CITATION.cff) · [Research archive](research-archive/)

**Working manuscript title:** *Joint Spectral and Lorentzian Fibres of Stationary Markov Dynamics: Exact Rigidity and Quantitative Breakdown*  
**Status:** AI-generated working draft (`draft-2`, `PAUSED`) · Automated referee revisions still open (109 logged items) · No human manuscript review  
**Latest automated audit:** rigor (astra-math:REVISE/neon:PASS); physics (opus:REVISE/neon:PASS); novelty (REVISE); exposition (REVISE)  
**Target journal:** *Communications in Mathematical Physics* · **PDF SHA-256:** `cd18b0096e7e320a061cc9fbd4273f772f5e8e5bb0427e69819bd542a3900c47`

For strictly positive stationary finite-lattice Markov jump processes, marked spectral observables (masses, conductances) hide extensive cycle currents. Adjoining calibrated Lorentzian observables (metric, lapse, shift from short-time moments) constrains kinetics, leaving hidden-current structure and large-volume tolerance stability unresolved. On $d$-dimensional $A_d$ root lattices ($d\ge 2$) with nondegenerate second moments, root-dyadic independence characterizes the hidden current-difference subspace by weight-independent longitudinal invariance and local zero drift. It vanishes on fully observed three-dimensional open-boundary subgraphs and collapses to Fourier equal-phase cycles on finite Bravais quotients with distinct signed roots. Under inexact matching on such quotients, exact nonlinear residuals absorbing spectral mismatches bound current-difference distance to this subspace: drift residuals have quotient-independent sensitivity; second-moment residuals are amplified by the inverse smallest nonzero singular value of the normalized constraint operator (longitudinal differences and drift on divergence-free currents). Minimum-spanning-tree bounds tie small singular values of this operator to cycles in graphs linking nearby Fourier phases, and as quotient volume grows these clustered-phase cycles produce an extensive near-null subspace below any fixed positive normalized tolerance, even where only homogeneous currents are exactly invisible. Exact periodic rigidity yields no volume-uniform reconstruction; because near-null currents escape both observables at fixed tolerance, testing whether they alter relaxation rates requires dynamical probes.

## Scope

Can two systems have the same noncommutative spectral geometry and the same Lorentzian geometry while giving measurably different predictions? The first task is to identify exactly which directed currents survive both tests. The second is to design the smallest additional experiment that recovers them.

## Proposed abstract

A stationary network can carry a circulating current without changing its metric spectral triple. A reconstruction of spacetime from local jump statistics can detect some directed information through the shift vector. We ask how much remains invisible when both reconstructions use the same rates, clocks and observation sites. On a periodic tetrahedral lattice we seek a classification of all positive rates compatible with the two outputs, and measurements that distinguish the resulting processes. We will test which distinctions survive relabelling, experimental error and lattice refinement. The comparison concerns a specified pair of geometric observables. Its scope depends on which records the experiment retains.

## Scope and non-overlap

| Paper | Established question or input | Boundary for this proposal |
| --- | --- | --- |
| [GTT-SPC-006 · From Predictive Dynamics to Spectral Geometry](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/) | Reconstruct a spectral triple given compatible first-order data. Classify stationary currents at fixed graph metric and describe spectral reconstruction with calibration marks. | Use the graph Hodge–Dirac construction and its current ambiguity as inputs. A new example of two processes sharing a spectral triple alone is insufficient. |
| [GTT-GEO-008 · Renewal Geometry and the Emergence of Lorentzian Spacetime](../GEO-008-emergent-spacetime/) | Recover the spatial metric, lapse and shift from calibrated moments and a density. Identify the three-dimensional local kernel of the six rate differences. | Use the finite reconstruction under its stated hypotheses. Repeating the local rank count or the conditional Einstein limit does not settle global compatibility. |
| **GTT-GEO-011** | Impose both sets of constraints on one stationary law, with the same edges meeting at adjacent sites. | Determine the remaining global ambiguity and how to observe it. Show which assumptions about calibration, marks and boundaries are essential. |

## Research plan

### 1. Fix the two maps and the common experiment

- [ ] Declare the vertices, edge labels, clock units, initial preparation, allowed interventions and retained observations. Start with distinguishable sites and a calibrated spatial frame. Address changes of coordinates and graph automorphisms in a second comparison.
- [ ] Let $S$ retain the marked graph Hodge–Dirac triple with vertex masses and symmetric conductances. Let $A$ retain the local Arnowitt–Deser–Misner (ADM) fields $(g,N,\beta)$ in that frame. Fix the positive speed density $\varrho$ and mesh $h$. Distinguish the stationary masses from the speed density. Check when both arise from the same admissible instrument.
- [ ] Define the joint fibre at a process $G$ as the set of admissible $G'$ with $S(G')=S(G)$ and $A(G')=A(G)$. First work with literal equality of marked data. For the unmarked comparison require one common identification of the underlying process. Independent changes of basis on the two outputs can enlarge the apparent ambiguity.
- [ ] Keep the complete winner and waiting-time law available as an external test of the reconstruction. Retaining it inside the geometric output can identify every directed rate and trivialize the question. State what the observer knows in each experiment.

### 2. Classify the finite joint fibre

Use the periodic vertex set $(\mathbb Z/L\mathbb Z)^3$ with $L\ge3$. The six positive directions are $e_1,e_2,e_3,e_2-e_1,e_3-e_1,e_3-e_2$. Write $c_a(x)$ and $j_a(x)$ for symmetric traffic and oriented half-current on the edge from $x$ to $x+r_a$. For fixed positive masses $m_x$, the two outgoing rates along axis $a$ are

$$
k_a^+(x)=\frac{c_a(x)+j_a(x)}{m_x},\qquad
k_a^-(x)=\frac{c_a(x-r_a)-j_a(x-r_a)}{m_x}.
$$

Require $|j_a(x)|<c_a(x)$ and zero discrete divergence. The spectral output fixes $m,c$ in this marked experiment. On the same rates compute

$$
\mathcal B_h=h^2\sum_a(k_a^++k_a^-)r_ar_a^T,\qquad
\beta_h=h\sum_a(k_a^+-k_a^-)r_a .
$$

For positive definite $\mathcal B_h$, check the inversion $N=\varrho^{1/3}(\det\mathcal B_h)^{1/6}$ and $g=N^2\mathcal B_h^{-1}$ at each vertex.

- [ ] For a current difference $u=j'-j$, prove that preserving the second moment imposes $u_a(x)=u_a(x-r_a)$ separately for every direction, using independence of the six dyadics. Then show that preserving the shift reduces to $\sum_a u_a(x)r_a=0$ at every site. Establish sufficiency, stationarity, and intersection with the strict positivity bounds for the perturbed rates.
- [ ] **Candidate dimension law.** Test whether the marked spectral fibre has dimension $5L^3+1$ and the joint fibre has dimension $4L-1$ at every strictly positive admissible point in this rate model. The local three-dimensional kernel cannot be chosen independently at every vertex because the two endpoints share an edge.
- [ ] **Fourier proof route.** For a lattice character with frequencies $(q_1,q_2,q_3)$, assign the four tetrahedral labels frequencies $(0,q_1,q_2,q_3)$ modulo $L$. A direction survives longitudinal translation only when its endpoint frequencies coincide. Compute the cycle space of the equal-frequency subgraphs. Check the three constant modes and the four possible triples of equal frequencies. Account for conjugate modes and frequencies equal to their own negatives when $L$ is even.
- [ ] Derive a feasibility test for prescribed pairs $(S,A)$, including inconsistent calibrations and positivity obstructions. Characterize the boundary where some rates vanish, and test what changes when stationary support disconnects.

### 3. Separate the processes operationally

- [ ] At constant positive traffic and uniform mass start at zero current. Use the relation $r_1+r_4-r_2=0$ to add the same small circulation at each site. Compare the unperturbed law with the perturbed law. Verify both geometric outputs directly and compute the probability that the next jump goes along $+r_1$ from a marked vertex.
- [ ] Construct a second perturbation that preserves the spectral data while changing the shift. For a control going the other way, hold the outgoing rate sums and drift fixed and look for distinct spectral data compatible with stationarity. Report an obstruction if this control is impossible in a chosen class.
- [ ] Compare full event records with observations at fixed clock spacing. Optimize a set of edge measurements that separates the joint fibre. For scalar linear readings, prove a dimension lower bound and select independent rows attaining it. Report conditioning and sampling cost separately. A single measurement with many outcomes can supply several coordinates.
- [ ] Remove the vertex and orientation marks. Determine which distinctions survive a common relabelling, time reversal or an allowed change of foliation. In a homogeneous system, test whether a constant shift is removable by a frame change. Supply an invariant witness or state precisely which physical reference it costs.

### 4. Stability and refinement

- [ ] Bound the distance to the exact joint fibre when both reconstructed outputs are known within tolerance. Track the smallest nonzero singular value of the scaled constraint matrix, the minimum rate, mesh and clock errors. Look for almost invisible modes as $L$ grows.
- [ ] Compare periodic and open boundaries and delete a family of links. Test whether the dimension law survives nonuniform positive traffic and masses, and identify which global cycles remain after defects. Separate a change in graph topology from loss of measurement access.
- [ ] On a fixed physical volume with $h=1/L$, hold the target metric and a finite observation window fixed. Compare local jump observables with probes of fixed physical resolution. Determine whether a distinguishing signal survives refinement or requires resolving individual jumps. State the additional assumptions required for a continuum spacetime interpretation.

## Independent checks and deliverables

Run `python3 verification/check_joint_fibre.py` from this folder. The [standard-library check](verification/check_joint_fibre.py) uses exact rational row reduction on the divergence, second-moment and drift constraints. It works directly in edge coordinates without using the proposed Fourier count.

| Side $L$ | Oriented edge variables | Spectral fibre dimension | Joint fibre dimension |
| ---: | ---: | ---: | ---: |
| 3 | 162 | 136 | 11 |
| 4 | 384 | 321 | 15 |
| 5 | 750 | 626 | 19 |

These checks concern the finite linear system. They leave the all-size proof, physical compatibility and continuum interpretation open.

- [ ] Release a second implementation using Fourier modes, explicit positive witness rates, reconstructed operator matrices and full-word probability comparisons. Include residuals, failed cases and tests of all mass and orientation conventions.
- [ ] Deliver a theorem with a precise equivalence relation, reconstruction algorithm and counterexamples at each failed hypothesis. Keep finite classification, statistical recovery and continuum claims distinct.

## What would justify a separate paper?

Require a global classification or a sharp compatibility obstruction for the two simultaneous reconstructions, together with an observable separation or identifiability theorem. Check prior work on nonreversible Markov generators, graph Hodge theory, discrete tomography and inverse problems for jump processes. A rank computation on one periodic lattice is a starting point. If the result reduces to the two existing local arguments, return the example to the parent manuscripts. Any claim about general noncommutative geometry or physical spacetime must specify the class reached and the additional geometric data supplied.

## Related papers

[GTT-OPR-001](../../OPR-operational-reconstruction/OPR-001-minimal-history-representations/) provides the predictive equivalence test. [GTT-OPR-008](../../OPR-operational-reconstruction/OPR-008-predictive-calibration/) concerns uncertainty in calibrated observations. [GTT-GEO-010](../GEO-010-variational-closure-einstein-sm/) addresses passage from finite actions to continuum equations under additional assumptions.

[GTT-GEO-012](../GEO-012-ricci-tomography/) takes a calibrated Lorentzian frame as input and reconstructs its Ricci tensor. [GTT-SPC-007](../../SPC-spectral-theory/SPC-007-perron-response/) tests which directed responses can change while scalar pressure stays fixed.

## Source passages

- [SPC-006 · HAL](https://hal.science/hal-05752672v1), section 2.3 and Theorem S1.8. For the working manuscript see the [joint inverse problem](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/paper/main.tex#L1224-L1231) and [stationary currents](../../SPC-spectral-theory/SPC-006-predictive-spectral-geometry/paper/main.tex#L2597-L2645).
- [GEO-008 · HAL](https://hal.science/hal-05744772v2). For the working manuscript see the [six roots and jump moments](../GEO-008-emergent-spacetime/paper/main.tex#L1048-L1072) and [finite ADM frame](../GEO-008-emergent-spacetime/paper/main.tex#L4587-L4605).
- The two sets of coordinates appear in *The Renewal Grand Tensor*, [RC.10–11](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L11596-L11632) and [SP.22–24](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L220339-L220362). The proposed joint count and measurement problem require separate verification.
