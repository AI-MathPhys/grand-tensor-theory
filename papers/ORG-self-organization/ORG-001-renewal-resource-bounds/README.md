# Boundary-Flux Phase Diagram for Resident Memory in Sequential Quantum Channel Simulation

[All papers](../../README.md) · [Self-Organization, Robustness and Physical Selection](../README.md) · **GTT-ORG-001** · [Shared tests](../../README.md#shared-tests)

**Authorship** Grand Tensor AI · **Verification** Automated multi-model AI review (no human manuscript review)

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| 🟣 [Manuscript v1](paper/main.pdf) · Review paused at `draft-2` · Revisions pending · No human review | *Quantum* |

**Research programme** · R-II and Δ-III

## Manuscript (AI-reviewed working draft v1)

[Paper PDF](paper/main.pdf) · [LaTeX](paper/main.tex) · [Referee report](review/report.md) · [Response log](review/responses.md) · [Provenance](provenance.json) · [Citation](CITATION.cff) · [Research archive](research-archive/)

**Working manuscript title:** *Boundary-Flux Phase Diagram for Resident Memory in Sequential Quantum Channel Simulation*  
**Status:** AI-generated working draft (`draft-2`, `PAUSED`) · Automated referee revisions still open (97 logged items) · No human manuscript review  
**Latest automated audit:** rigor (astra-math:REVISE/neon:REVISE); physics (opus:REVISE/neon:PASS); novelty (RESEARCH); exposition (REVISE)  
**Target journal:** *Quantum* · **PDF SHA-256:** `3ca9ed3b79bd7c18f2816e628062aea3f7840fe491eca7a92abd6016925454d5`

Unitarily simulating a noisy finite-dimensional quantum channel $\mathcal{N}$ over $k$ adaptive, reference-entangled contacts uses initially pure resident memory (counting all internal registers in qubits) and $b \ge 0$ fresh pure blank qubits supplied per call and irreversibly exported. Average entropy balance suggests matching $b$ to the maximal output von Neumann entropy $s$ of a minimal $r$-dimensional environment, without settling whether $b > s$ keeps memory bounded as $k \to \infty$. We prove that for $b \ge \log_2 r$, a single $(\mathcal{N}, b)$-dependent contact unitary achieves zero-error, zero-memory renewal for all $k$. Otherwise ($b < \log_2 r$), for sufficiently large predetermined $k$ and worst-case final half trace distance tolerance $\epsilon \in (0, 1/4]$, the minimal resident qubit count scales as $\Theta(k)$ for $b < s$, $\Theta(\sqrt{ku})$ at $b = s$, and $\Theta(\min\{k, \log_2 k + u\})$ for $s < b < \log_2 r$, where $u = \min\{k, \log_2(1/\epsilon)\}$; a single $(\mathcal{N}, b, k, \epsilon)$-dependent contact unitary achieves these optimal orders, and the $k$-threshold and $\Theta$-constants depend only on $(\mathcal{N}, b)$, not on $\epsilon$. Consequently, sending $k \to \infty$ at fixed $\epsilon$ yields $\Theta(\sqrt{k})$ at $b = s < \log_2 r$ and $\Theta(\log_2 k)$ for $s < b < \log_2 r$ (with $\epsilon$ entering the prefactor or crossover), whereas uniformity in $\epsilon$ ensures that taking $\epsilon \to 0^+$ before $k \to \infty$ forces $\Theta(k)$ in both regimes. For $b < \log_2 r$, these scalings stem from the strictly positive entropy-maximizing environment state: in its eigenbasis, surprise (negative log-eigenvalue) is bounded with conditional mean at most $s$ across adaptive inputs. Coherently buffering variable-length encodings of environment outcomes whose lengths track this surprise while draining $b$ qubits per contact achieves the adaptive upper bounds, matching in order (up to prefactors) the non-adaptive lower bounds forced by independent purifications of an entropy-maximizing input. Surpassing entropy balance ($b > s$) thus cannot guarantee bounded-memory renewal, which requires $b \ge \log_2 r$; because the sublinear-memory protocols use an unconstrained unitary with exact discrete timing, finite local-Hamiltonian propagation speed or autonomous-clock constraints could further raise their scaling.

## Original research programme

The following scope, proposed abstract and tests describe the project that led to the draft. For the current claims and outstanding revisions, consult the [manuscript](paper/main.pdf) and [response log](review/responses.md).

## Scope

Derive an exact storage benchmark for a continuing client and for a stream of independent clients. Bound the sustained delivery rate of a quantum device when its input stock, failure records, work storage and discarded material are charged to the same physical budget. Specify the information that each successful use must retain.

## Proposed abstract

How many times can a closed device serve an unknown quantum input before exhausting its resources? We compare a synchronized bank, a locally replenished queue and a reversible controller. The aim is a rate bound in terms of the joint information left by successive deliveries, together with protocols that approach it or avoid its assumptions through coherent reuse. The model retains failures and their correlations with earlier clients. A driven version measures the entropy and material currents required to keep the device working. We first ask how the charge sectors of an exactly reversible memory constrain compression when only the input replacement rule changes. We also ask how much initial order is needed to keep several signed outputs readable at once, and how the cost changes when a local user consumes them as they arrive. A charger with intermittent power tests whether a steady average supply can meet a delivery deadline.

## Research plan

The Grand Tensor monograph describes the cost of writing and reusing memories. The proposed extension tracks multiple clients through physical replacement. Establish the bound first for distinguishable classical archives and specify additional conditions for quantum side information.

- [ ] Fix a deadline, a physical volume $V$ in two-level sites and elapsed time $t$ including preparation. Count correct, timely deliveries $Y$. Report $\mathbb E Y/(Vt)$ together with a separate reference-inclusive error for the entire sequence.
- [ ] Reproduce a powered two-cell queue with one waiting position. For independent active departures with probability $p$, derive the stationary current $p(2-p)/(3-2p)$. Count the trial flags, blanks and old controls. Test the current again with overlapping quantum loads.
- [ ] If each completion adds at least $h>0$ conditional bits to a jointly recoverable classical archive, derive the hypotheses under which $h\mathbb E Y\le V$. Address variable stopping, imperfect decoding and already available side information. Construct a correlated tape for which summing marginal entropies fails.
- [ ] Attempt coherent uncomputation of the flags. Check joint decoupling of controller, archives and clients after a failed call and after a successful one. Charge residual correlations when the marginal controller state returns exactly.
- [ ] Replace powered routing by static contacts one operation at a time. Compare closed finite reserves with an explicit supply and exhaust at fixed boundary flux. Include renewal of the physical supports carrying the record.
- [ ] Give a tight bound for a stated class, or exhibit a working mechanism with vanishing incremental archive cost. Identify which information or material assumption limits each scaling claim.

### Exact archive benchmark

- [ ] Reconstruct the intact two-by-six ladder of R-II.005 with the unit hopping and attraction law $H=-\sum_{\{i,j\}\in E}(a_i^\dagger a_j+a_j^\dagger a_i+n_i n_j)$ (in units $\hbar=1$), flight time $7/4$ and vacancy charge. The top endpoints form a guard with one initial vacancy at the right. The inner four sites carry a single vacancy entangled with a four-dimensional reference. Supply a fresh bottom row with its left site vacant at each contact.
- [ ] Begin with a pure store of fixed charge. After each flight allow a call-dependent charge-preserving unitary on the store and departing matter. Restore each departing register to its pure one-vacancy blank. Demand exact joint decoding with references, with no hidden copy in a reader or bath. Count control, blank preparation and decoding space separately.
- [ ] **Continuing client.** Retain the top row. For top charge $b$, check $4\binom6b\le\binom9{7-b}$ with five initial store vacancies. Extend each sector isometry to a unitary online. Independently certify rank 80 for the sector $b=3$ after four contacts, with and without coherent marks. Compare with $\binom84=70$. Release a verified minor or eigenvalue enclosure and convert its margin to an approximate-storage test.
- [ ] **Fresh clients.** Export the four inner sites as well as the bottom row, retaining only the guard. For $N$ independent cells and $k$ calls per cell, prove necessity and sufficiency for one shared store of $m$ sites initially holding $t$ vacancies. At every guard charge $a=0,\ldots,2N$, test

$$
\binom m{t+N-a}\ \ge\ 4^{Nk}\binom{2N}{a}.
$$

  Treat invalid binomial coefficients as zero. Verify the first-call ranks, propagate full support, and prove that earlier cuts fit. Minimize over integer $t$ and seek $m_{\min}=2Nk+\tfrac12\log_2 k+O_N(1)$ for fixed $N$. Check $N=1,2,4$ by exact enumeration and compare against separate stores. Recompute the ranks for a retained final client.
- [ ] Use these two cases to stress-test the joint entropy bound above. Vary input correlations and allowed decoding error separately. Publish a boundary table stating which changes remove the finite-memory construction or invalidate the converse.

### Readable outputs and intermittent power

- [ ] **Charge the retained outputs.** Include blanks, clients, auxiliaries and retained environments in a closed unitary system of dimension $D$. At a common final time demand $m$ disjoint, preassigned output slots of dimension $6\times6\times4=144$. The mean probability of a grant and a passing projection together must be at least $\eta(1-\epsilon)$ for mean grant fraction $\eta$. Use separate commuting grant flags. Test the following lower bound on initial entropy deficit in bits, with $q=4/144$ for a fixed sign or $q=8/144$ as an upper bound for the span of two sign images.

$$
\log_2 D-S(\rho_{\rm in})\ \ge\
m\,d_2\!\left(\max\{q,\eta(1-\epsilon)\}\,\middle\|\,q\right).
$$

- [ ] **Change what must be retained.** At half grants and one percent error the two bounds are 1.579709 and 1.105828 bits per scheduled slot. Compare simultaneous readout with moving addresses and immediate local consumption. Include the address register and a physical recipient before extending the inequality. A zero lower bound at low occupancy leaves the actual cost open.
- [ ] **Test a leaky reserve.** Let a charger switch from closed to open and back with rate $a$ in each direction, admitting two units per open time and none while closed. Each stored unit is lost at rate $\delta$. A stored permission can bypass the first gate only. Keep the final acknowledgement, refusals, retries and restoration inside the deadline. Compare equal mean currents with different outage durations.
- [ ] **Replace the central store by local cells.** Compare one register with $M+1$ levels to a tree of $M$ unit cells powered at distributed gates. Charge every refill, search, permission transfer and missed retrieval. With a single supply point, test how the sum of occupied cell depths limits sustained service. Report volume, energy per delivery and timely output per site-time separately.

### Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py) · [Research record](research-archive/README.md)

The calculation tests the preparation inequality on explicit slot spectra. For the adaptive workload use the senders and deadlines of [GTT-MIC-008](../../MIC-microscopic-interactions/MIC-008-adaptive-quantum-reception/). Keep their supplied waves, orientation, waste sink and unused capacity in the resource account.

## Scope and non-overlap

The nine-site target concerns this controlled architecture. An autonomous rate theorem additionally needs a clock, a source of blanks and physical compression times. [GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/) measures parallel transmission width for a regenerated bit. A bound on archive size alone cannot supply that width.

## Related papers

[GTT-MIC-006](../../MIC-microscopic-interactions/MIC-006-autonomous-instrument-replacement/) provides a candidate finite-stock benchmark. At its stated graph size and runtime, a positive fraction of served offers still gives vanishing service per site and unit time.

Compare the detector memory of [GTT-QIN-001](../../QIN-quantum-information/QIN-001-causal-quantum-stopping/), the work measurements of [GTT-QIN-004](../../QIN-quantum-information/QIN-004-work-resolution/) and the statistical regeneration criterion of [GTT-REN-006](../../REN-renewal-dynamics/REN-006-closed-system-renewal/). A renewal law alone gives no bound on the cost of the controller.

## Cross-project validation

Keep the continuing-client and fresh-client archive problems at the same timing offsets, retaining all old clients, reference systems and failure records. The intact ladder is distinct from the sampled-rung transport control in [GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/); do not conflate archive size, transport width and physical service rate.

## Source passages

### Working notes for the proposed tests

- `GT_II_Sustainable_Renewal_V001.tex`, R04 (page 5), for the simultaneous output test. The separate Sustainable Renewal records R305, R310 and R315 compare intermittent charging, finite histories and local storage in volume IV.
- `GT_II_Renewal_V050_f2.tex`, R-II.005 (pages 490–492) and R-II.009–010 (pages 500–502), including the rank witnesses and pooled cut.
- See the [single-cell comparison](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L34395-L34407) and the [leakage test](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L34527-L34537) in *The Renewal Grand Tensor*.

### [The Renewal Grand Tensor](../../../draft_notes/Grand_Tensor_Monograph_V163.tex)

- [Overview · Preparation, entropy export and correlated reuse](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L928-L946)
- [Overview · Circulating stock, reserve and permanent losses](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L1946-L1961) · `colreg:reserve`
- [Theorem 12.464 · Simultaneously optimal reset times](../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L119161-L119174) · `gt156m:reset`
