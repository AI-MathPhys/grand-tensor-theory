# Exact simulation of higher-order renewal networks without enumerating groups

**GTT-REN-015 · Research assessment · 1 January 2027**

**Scope.** This is the preliminary assessment behind the [working manuscript](../paper/main.pdf). The distinct inference question in section 8 now has a [separate project, GTT-OPR-012](../../../OPR-operational-reconstruction/OPR-012-multifidelity-inference/). The recommendations below describe the original selection of hypotheses and tests.

**First target** — [SIAM Journal on Scientific Computing](https://epubs.siam.org/journal/sisc/about). A strong submission needs a theorem, a usable implementation and a demanding scientific example. The [editorial policy](https://epubs.siam.org/sisc/editorial-policy) makes the last two especially important. [Journal of Computational Physics](https://shop.elsevier.com/journals/journal-of-computational-physics/0021-9991) is an excellent alternate first choice if the central result becomes a physical prediction about collective dynamics. The evidence below supports developing the paper. It does not yet establish priority, superiority to published packages or readiness for submission.

**Evidence status** — Grand Tensor AI reviewed the primary papers, checked the programme catalogue at [bf3a785](https://github.com/AI-MathPhys/grand-tensor-theory/commit/bf3a785a3c9b78f8c7fbd88f37585542f117632b), derived candidate bounds and ran small, reproducible Python experiments. The proofs and code await independent review.

## 1. What makes this a distinct paper?

Suppose eight people have to be available simultaneously. A single upper rate applied to every possible meeting can be dictated by a handful of very available people. Most proposed meetings then fail. A different simulator first gives more proposal weight to people likely to be available. It draws a small number of names and checks their exact ages at the proposed time. It never has to list every group of eight.

The individual idea of weighting a draw is familiar. The research question is more specific.

> How much information about participants' histories must the event scheduler retain to avoid an exponential increase in rejected group events, while preserving the full distribution of who meets and when?

Three results would justify the manuscript together.

1. **A cost separation.** Exhibit a family in which every uniform proposal over group identities has exponential overhead in group size. Give a constructive simulator with bounded expected proposals per accepted meeting under explicit overlap and activity conditions. Account for updates, memory, clock advances and rejected work.
2. **An executable use of predictive memory.** Derive the cost of hiding mark information from the scheduler, then implement a cheap summary with certified error. Separate information lost by the scheduler from work spent sampling its proposed groups.
3. **A scientific result that needs this ability.** Measure when shared resets destroy a prescribed rhythm even as the number of possible partners grows. Use the suppressed-process identity in [REN-014](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/REN-renewal-dynamics/REN-014-individual-rhythms) to estimate that distortion, with a variance calculation and an early-stopping comparator.

A labelling caution matters here. After a shared reset the participants' own event sequences need not be renewal processes. In this note a renewal clock means a hazard specified as a function of time since participation. The exactness claim concerns the resulting interacting process.

## 2. What the four leads actually contribute

| Source | Useful mechanism | Boundary of the claim |
|---|---|---|
| Pélissier et al., [MOSAIC, Nature Communications, March 2026](https://www.nature.com/articles/s41467-026-69817-y) | Store last-event times and evaluate individual hazards lazily. MOSAIC-TN already uses joint availability for pairs and allows history-dependent partner choice. | The cost of a simple candidate can be constant while the number of rejected candidates is large. The main text discusses a finite-step approximation for time-varying rates. The method below proves continuous-time thinning for bounds valid through a whole interval and tests hazards at the advanced time. |
| Maia, Cota, Moreno & Ferreira, [higher-order Gillespie, Nature Communications, July 2026](https://www.nature.com/articles/s41467-026-75402-0), [technical manuscript](https://arxiv.org/abs/2509.20174) | Phantom events avoid maintaining all active interactions. Use a cheap attempt and test its eligibility locally. Their optimized node and hyperedge schemes provide important baselines for Markovian spreading. | Their Hyper-SIS benchmarks concern state-dependent contagion on explicit hypergraphs. An endogenous meeting resets several clocks and changes future encounter intensities. Those are different path laws. Compare runtimes only on a common restricted model. |
| Vasav et al., [cluster dynamics, Journal of Computational Physics, 2025](https://www.sciencedirect.com/science/article/pii/S0021999125006011) | Use an internal time and a priority queue per reaction class. A change in a common multiplier can leave many internal deadlines intact. | Their complexity is linear in the number of mobile species and logarithmic in the number of immobile species. A queue is attractive for a small number of shared multipliers and sparse changes. An entry for every possible group would defeat the purpose here. |
| Steele & Warne, [PLOS Computational Biology, August 2026](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014687), [December 2025 preprint, revised August 2026](https://arxiv.org/abs/2512.02478) | Couple an inexpensive non-Markovian τ-leap approximation with an exact process for multilevel Monte Carlo or multifidelity approximate Bayesian computation (ABC). | Their metric includes estimator error at a given budget. The revised manuscript illustrates a tenfold gain for one ABC density comparison. The improvement depends on the chosen statistic, error metric and budget. The preprint and journal paper are one line of work. |

**Implication.** Keep MOSAIC's lazy clock access and Maia et al.'s local eligibility tests in the core. Make internal-time scheduling an optional component for models that possess the necessary common factors. Evaluate multifidelity methods separately on fixed-accuracy statistical tasks. Multiplying the four headline speedups would double-count work and mix different performance measures.

### Closest competing ideas

- [RED](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0241394) already puts rejection and event scheduling together for non-Markovian agents. [NEXT-Net](https://pmc.ncbi.nlm.nih.gov/articles/PMC12448994/) and its [C++ implementation](https://github.com/oist/NEXTNet) raise the comparison standard for exact network epidemics. Simply adding a priority queue to MOSAIC would be a weak contribution.
- [St-Onge et al.](https://arxiv.org/abs/1808.05859) already use composition and rejection on networks. [Extrande](https://pmc.ncbi.nlm.nih.gov/articles/PMC4889045/) uses a look-ahead bound and an extra event channel. [Rejection-based stochastic simulation](https://doi.org/10.1063/1.4922923) has an extensive history of maintaining propensity bounds. Neither grouping nor null events can carry the novelty claim.
- [Osinsky's low-rank Monte Carlo](https://arxiv.org/abs/2312.02788) is a particularly relevant comparison for factorized binary kernels. Sampling a distinct weighted subset is also classical. With diagonal weights, it is the fixed-size determinantal sampling problem in [Kulesza & Taskar, section 5](https://www.alexkulesza.com/pubs/dpps_fnt12.pdf). Include a true weighted-subset baseline.
- The information quantity in section 3 has an existing name in one important case. The Poisson estimator in section 6 has precedents too. The defensible novelty hypothesis is a **joint theorem and implementation for evolving multi-participant clocks**, coupled to a scientific result on shared resets. A targeted literature review gives no guarantee of priority. A submission needs further citation tracing in particle methods, event simulation, weighted sampling and point-process simulation.

## 3. A Grand Tensor statement that changes the algorithm

The [programme's definition of predictive state](https://github.com/AI-MathPhys/grand-tensor-theory#which-differences-between-histories-matter) identifies histories with equal future record laws under every allowed experiment. Here the record must include the meeting time and the group identity. Specify any interventions, such as removing a participant, before forming the equivalence classes. With regular finite intensities, equality of all those future laws entails equality of the corresponding infinitesimal marked rates. Equal rates at one instant alone give no guarantee about later histories.

Separate two roles. A scheduler sees a summary of history. An exact verifier can inspect the true state of a proposed group. A rejected event advances time and leaves physical memory intact.

### Candidate lemma — the price of hiding the mark

At a fixed time and intervention, let $C$ be histories indistinguishable to the scheduler and $\lambda_e(H)$ the true rate of group $e$ after history $H$. Suppose the scheduler proposes a particular mark **before** verification and the verifier can only accept or discard that mark. The smallest total dominating rate common to the class is

$$
B^*(C)=\sum_e\sup_{H\in C}\lambda_e(H).
$$

Each proposed mark must have sufficient intensity for its most demanding possible history. Conversely, the coordinatewise suprema attain the bound by ordinary thinning if they can be computed and sampled. This is a pointwise information bound. A real scheduler may need a larger bound valid until its next refresh. It does not cover methods that query the full history before drawing a mark, simulate total time first and choose a mark later, or change a proposed identity.

If the total rate is a common $\Lambda>0$, then $\log(B^*/\Lambda)$ for finite full-support history inputs is [maximal leakage](https://arxiv.org/abs/1807.07878) of the normalized channel from history to next mark at that instant. The formula itself is established. The application to designing and measuring a scheduler is the opportunity.

**A sharp example.** There are $2^k$ possible histories. Each enables one different group at rate one and disables all others. Keep the enabled group fixed until the next meeting. Every waiting time has the same exponential law. If the scheduler can distinguish at most $2^b$ classes, its worst class requires at least $\lceil 2^k/2^b\rceil$ proposals per accepted event in expectation. Under a uniform prior the average is at least $2^{k-b}$ by the sum of squared class sizes. For $b\le k$, equal partitions attain both. One can remove this penalty entirely by storing which group is enabled. This is a restricted memory result for preselected marks, not a universal lower bound on simulation.

**From principle to data structure.** Suppose the scheduler uses a conservative box of possible current availability factors $0\le v_i\le u_i$ and knows the group kernel is a nonnegative product. For this box the best envelope is the sum over distinct groups of their products of upper factors. Drawing with replacement instead adds a precisely calculable collision term. Real feasible histories may occupy only part of the box. If $B$ is the implemented rate and $A$ the current true rate, decompose excess work as

$$
B-A=(B-B_{\rm box})+(B_{\rm box}-B^*(C))+(B^*(C)-A).
$$

The terms measure sampling convenience, looseness of the box and actual information hidden from the scheduler. This assumes the box contains all feasible histories for the relevant time. A vector of exact endpoint bounds may encode almost all ages. Treating the entire box as the true predictive class would overstate the lower bound.

## 4. A concrete exact simulator and a performance bound

Use a complete pool of $n$ participants and meetings of $k$ distinct people, $2\le k\le n$. Age $a_i$ rises at unit speed and resets to zero when $i$ participates. Fix a unit-mean reference clock, so its normalized availability equals its hazard. For an unordered group $e$,

$$
v_i=h(a_i),\qquad
\lambda_e=\frac{\prod_{i\in e}v_i}{\binom{n-1}{k-1}},\qquad
A=\sum_{|e|=k}\lambda_e,\qquad Q=n/k.
$$

This normalization gives each participant unit reference incidence when all factors are one. It does not impose unit incidence in the interacting population. The pilot uses the Gamma(shape 3, rate 3) clock from REN-014, $h(a)=3z^2/(2+2z+z^2)$ with $z=3a$. It is increasing, bounded by $M=3$ and Lipschitz with valid conservative constant $L=4.5$. Indeed its derivative is $18z(2+z)/(2+2z+z^2)^2$ and the squared denominator minus $4z(2+z)$ is $z^4+4z^3+4z^2+4$.

### Exact sampling

Freeze upper factors $u_i$ for an interval. For an increasing hazard, the endpoint age without intervening resets gives a valid upper factor throughout the interval, even if the participant resets repeatedly. Put $x=\sum v_i/n$, $y=\sum u_i/n$ and $c=(n)_k/n^k$ with a falling factorial.

1. Generate candidate times at rate $B=Qy^k/c$. If the next candidate reaches the end of the certified window, advance to that boundary and rebuild. If $B=0$, skip directly to the boundary.
2. At a candidate time draw $k$ independent participant indices with probabilities $u_i/(ny)$. Reject repeated indices. For each distinct proposed participant, accept that factor with probability $h(a_i(\text{candidate time}))/u_i$. Stop at the first failure.
3. If all pass, record the meeting, reset its participants and update the refresh budget. Every failed attempt consumes its candidate time. An unobserved discarded mark causes no reset.

For a given distinct unordered group there are $k!$ orderings. Its accepted intensity is

$$
B\,k!\prod_{i\in e}\frac{u_i}{ny}\prod_{i\in e}\frac{v_i}{u_i}
=\frac{\prod_{i\in e}v_i}{\binom{n-1}{k-1}}.
$$

Zero-weight entries need never be drawn. Conditional intensities therefore agree after every history. Bounded rates ensure nonexplosion at finite $n$. This is an exact continuous-time construction in real arithmetic. Freezing true rates or ignoring possible increases between proposals would invalidate the proof. The Python implementation is a floating-point prototype.

### Why a scalar proposal can fail

Every uniform-over-distinct-groups proposal needs a total rate at least $Q$ times the product of the largest $k$ factors. Meanwhile $A\le Qx^k/c$ by including repeated tuples in the sum. If the largest $k$ factors all exceed $rx$ with $r>1$ and $x>0$, the scalar proposal overhead is at least $cr^k$. With half the participants equally active and half inactive, $k\le n/2$, take $r=2$ with weak inequality. The product method with fresh weights needs $1/\prod_{j=0}^{k-1}(1-2j/n)$ proposals per accepted event, close to one for $k^2\ll n$. This is an instantaneous separation. A sustained runtime separation requires those states to occupy substantial simulation time.

### A sufficient certificate for bounded overhead

Assume $0\le v_i\le u_i\le M$, $M\ge1$ and $y-x\le\varepsilon/k$. Define $\beta=\binom{k}{2}M/n<1$. A useful, conservative bound is

$$
0\le B-A\le C\max(A,Q),\qquad C=\frac{\exp(\varepsilon)-1+\beta}{1-\beta}.
$$

**Derivation.** For $x>0$, the probability of any duplicate in independent draws weighted by $v$ is at most $\binom{k}{2}\sum v_i^2/(nx)^2\le\beta/x$. Consequently $0\le x^k-cA/Q\le\beta x^{k-1}$, also true at zero. The increase $y^k-x^k$ is at most $(e^\varepsilon-1)\max(1,x)^k$, by monotonicity of the difference for $x\le1$ and division by $x^k$ otherwise. If $x\ge1$, use $cA/Q\ge(1-\beta)x^k$. If $x<1$, use $c\ge1-\beta$. These two cases give the claim.

For $N$ accepted events and $P$ candidates by time $T$, integrate the intensities and take expectations. If $\rho=\mathbb E N/(QT)>0$,

$$
\frac{\mathbb E P}{\mathbb E N}\le 1+C(1+1/\rho).
$$

This controls a ratio of expectations. It permits long idle spells and explicitly pays for low throughput. It does not bound every realized ratio. The constant is deliberately loose, particularly at the pilot setting $\varepsilon=4$.

### Two ways to enforce the certificate

**Full refresh.** Use $u_i=h(a_i+\Delta)$ at the start of a window of length $\Delta=\varepsilon/(2Lk)$. Refresh early after the sum of frozen upper factors of distinct participants reset in this window reaches $n\varepsilon/(2k)$. The drift and reset errors each consume half of the tolerance just before any candidate. The number of tables is at most $1+2LkT/\varepsilon+2Mk^2N/(n\varepsilon)$. A table costs $O(n)$, giving an amortized expected refresh cost per accepted event of order $n/\mathbb E N+(L/\rho+M)k^2/\varepsilon$. A cumulative table costs $O(k\log n)$ per candidate plus duplicate checks.

**Age cohorts.** For a common increasing hazard, keep an insertion log ordered by last reset. Split it into blocks of at most $m=\max(1,\lfloor n\varepsilon/(3Mk)\rfloor)$ entries. Each live person belongs to one block. Use the oldest timestamp originally in the block for everyone's upper factor at the window endpoint. Between refreshes retain the frozen table, while the verifier updates exact timestamps immediately. At refresh, batch moves in order of the last reset per person. Leave deleted positions as empty places in the log and remove them from the block's dense sampling array by swapping. Compact the log after at least $n$ new insertions.

- At a refresh the possible age intervals of the blocks are ordered. The sum of within-block hazard ranges telescopes to at most $M$. Consequently the population mean overestimate from grouping is at most $mM/n$. When the floor forces singletons the grouping error is zero.
- Use $\Delta=\varepsilon/(3Lk)$ and refresh after distinct reset mass reaches $n\varepsilon/(3k)$. Grouping, time drift and resets now each cost at most a third of the available error. The event crossing the budget was evaluated under the preceding valid table. Rebuild before the next candidate.
- The work is an initial sort and $O(n)$ storage, then $O(k)$ amortized roster updates per accepted event plus $O(1+Mk/\varepsilon)$ work per table. A window may end early. There are at most $1+3LkT/\varepsilon+3Mk^2N/(n\varepsilon)$ tables. For fixed $M,L,\varepsilon$, throughput bounded below and $\beta$ bounded away from one, the expected amortized table work after initialization is $O(k^3/n)$ per accepted event, hence $O(k)$ or better. One can use a mark array for constant-time duplicate checks and a linear-build alias table for constant-time draws, giving expected amortized **$O(k)$ after initialization** under these assumptions. Outputting the participant list already costs $\Omega(k)$. Account separately for $O(n\log n)$ initial sorting and the first table on short runs.
- The supplied Python code uses binary search over cohorts and a short list for duplicates. It demonstrates the mechanism. The alias table and constant-time duplicate checks belong to the proposed production implementation. With $k$ variable the current per-proposal worst case includes $O(k\log(1+Mk/\varepsilon)+k^2)$.

This proof uses the common ordering of one hazard family. Fixed types with separate ordered lists are a plausible extension. Arbitrary participant-specific hazards, unbounded singularities, instantaneous atoms or interventions that can raise all rates require new bounds or separate exact scheduling. A universal guarantee for sparse arbitrary hypergraphs would be unsupported.

### When to switch proposal distributions

Let $p_i=u_i/\sum u_j$ and $D=k!\,e_k(p)$, where $e_k$ is the elementary symmetric polynomial. Then $D$ is exactly the probability that a proposal contains distinct names. The collision penalty is $1/D$ at fresh weights. A cheap diagnostic is $n_{\rm eff}=1/\sum p_i^2$ and $1-D\le\binom{k}{2}/n_{\rm eff}$. This effective support is a property of the proposal. REN-014's effective degree measures dependence of partner histories and has a different meaning.

If the bound is poor, use an exact distinct-set table with proposal rate $BD$ and subset probabilities proportional to $\prod u_i$. The recurrence $E_{j,r}=E_{j-1,r}+u_j E_{j-1,r-1}$ sums all $r$-subsets of the first $j$ people in $O(nk)$ work. Sample successive largest indices using cumulative rows. The supplied `dp` comparator implements this. Drawing successive names proportional to their remaining weights without correction generally gives the wrong subset distribution.

**High-value extension.** For homogeneous cohorts of sizes $s_b$ and bounds $u_b$, compute just the coefficients through degree $k$ of $\prod_b(1+u_bz)^{s_b}$. Back-sample occupancies and draw uniformly within each cohort. This can remove collisions without a population-size table. Compare its measured build and sampling costs against $B(1-D)$ wasted attempts on the next interval. Switch at predictable boundaries, using only past measurements. This compressed comparator and switching policy remain to be implemented. They are a serious test of whether the algorithm deserves a separate paper.

## 5. What the experiments say

These are small screening experiments with my own implementations in standard-library Python 3.13.12 on Windows. No figures below benchmark the authors' published MOSAIC, HyperSIS, RED or NEXT-Net packages. Timing is elapsed wall time, including table construction and processing candidates, excluding generation of initial ages. Participants begin with independent equilibrium ages for isolated Erlang clocks. This is an initial condition, with no claim of stationarity for interacting groups. The simulated horizon is four reference time units.

### A. Why weighting matters

For $n=512$, six independent initializations per cell, same initial ages across methods and independent event streams, random execution order, median microseconds per accepted event. The rolling scalar and weighted windows both have width $1/(Lk)$. The global cap is three per person.

| Group size | Global cap | Rolling scalar cap | Weighted window | Weighted with strict budget |
|---:|---:|---:|---:|---:|
| 2 | 4.81 | **3.66** | 3.86 | 6.20 |
| 4 | 48.01 | 24.30 | **12.93** | 21.95 |
| 6 | 403.04 | 137.47 | **25.33** | 46.85 |
| 8 | 3676.58 | 847.08 | **44.31** | 83.86 |

For eight participants the corresponding pooled proposals per accepted meeting were 6536.6, 1310.5, 1.48 and 1.26. The weighted window beat the rolling scalar by 19.1 times here. The strict rule had the fewest attempts but spent more time rebuilding. Even the rolling comparator uses the oldest individual's factor raised to the eighth power. It is a convenient scalar comparator, looser than the product of the eight largest factors.

**Sensitivity.** The study repeated the two rolling schemes on five new seeds with width multipliers 0.5, 1, 2, 4, 8 and 16. Minimum observed medians in microseconds were 3.51 versus 2.85 for pairs, 23.28 versus 6.57 for fours, 136.16 versus 11.97 for sixes, 828.65 versus 17.39 for eights. The direction for pairs changed with tuning. These minima were selected on the same data and should not be quoted as confirmatory speedups. The weighted setting 4 was carried into the next experiment.

### B. Stronger comparators

Five new starts per configuration. Median microseconds per accepted event. Each column has its own clock stream. The cohort method with the reset budget uses $\varepsilon=4$ split three ways. The fixed-window cohort uses $m=\max(1,\lfloor n/(kM)\rfloor)$ and window $4/(Lk)$. The other two methods have that same fixed window. The budgeted column combines grouping, refresh timing and the reset rule. It cannot identify the contribution of each separately.

| Population | Group size | Full weighted table | Fixed cohorts | Budgeted cohorts | Exact distinct table |
|---:|---:|---:|---:|---:|---:|
| 512 | 2 | **2.92** | 3.65 | 3.40 | 3.18 |
| 512 | 4 | 6.86 | 7.89 | **6.35** | 9.47 |
| 512 | 8 | 18.73 | 16.78 | **14.17** | 41.41 |
| 8,192 | 8 | 18.88 | 15.58 | **11.81** | 46.00 |
| 65,536 | 8 | 26.06 | 23.69 | **18.92** | — |

For 8,192 people the five budgeted timings ranged from 11.62 to 12.53 μs, versus 18.26 to 19.79 for the full weighted table. The ratio of medians is **1.60**. At 65,536 people the ratio is **1.38**. The largest distinct-table cell was omitted. At the smaller pair case a full table wins. The stronger comparison is the useful one for deciding where to invest. Tuned compiled competitors could change the ordering.

**A negative case with an exact answer.** If just $s$ people have the same positive weight and everyone else has zero, the collision cost for groups of eight is $\prod_{j=0}^7(1-j/s)^{-1}$. At $s=512,32,16,8$ this is 1.056, 2.593, 8.277 and 416.102 attempts. With fewer than eight active people a distinct group is impossible. That regime motivates the compressed distinct-set route. Arbitrary sparse admissibility can cause still greater rejection.

### C. Is it generating the right process?

- For six people, enumeration gives 20 triples. The reference calculation integrated the no-event probability and the probability of each possible first group up to time 0.65. Doubling the grid changed probabilities by less than $10^{-7}$. Across seven methods with 16,000 fresh runs each, the largest absolute single-category standardized residual was 2.066. The numerical reference for no event was 0.02524926.
- The path checks followed three methods through 2,000 successive meetings each on a 24-person pool. For every interval the diagnostic recomputed the integrated true total by Newton's identity and quadrature. For the group identity it enumerated all 2,024 triples and randomized within the observed mark's cumulative probability interval. Under the model both transforms should be uniform. The largest empirical CDF discrepancy was 0.03362 for timing and 0.01798 for marks. The largest absolute lag-one or simultaneous correlation examined was 0.04151. These are diagnostics, with no formal equivalence test.
- Additional checks force roster compaction, multiple resets, partial blocks and early refreshes. These tests cannot certify all paths, floating-point cases, other clock families or the asymptotic cost. The algebra in section 4 is the basis for exactness.

## 6. A direct payoff from REN-014

**Scientific question.** If individuals all have the same preferred rhythm, how does the distortion of the next waiting time depend separately on meeting size, number of genuinely independent partners and synchronized resets? The earlier manuscript gives a survival identity and conditional bounds. The simulator creates a way to study the correlated regimes where those assumptions are hardest to verify.

Immediately after a specified meeting $J$ involving person $i$, simulate a cavity path $\omega$ with all meetings involving $i$ suppressed. Keep the original coefficients on every remaining group. Let $\lambda_i^\circ(t)$ sum the omitted intensities evaluated on this path, with $i$ aging from zero. [REN-014, section 3](https://github.com/AI-MathPhys/grand-tensor-theory/blob/main/papers/REN-renewal-dynamics/REN-014-individual-rhythms/paper/main.pdf) gives

$$
S_J(t)=\mathbb E_\omega[e^{-X}],\qquad X=\int_0^t \lambda_i^\circ(s)\,ds .
$$

**An estimator.** Generate independent probe times conditional on the cavity path with rate $\alpha b(s)$, $\alpha\ge1$. Here $b$ bounds the focal rate, and each random probe returns a factor $0\le R\le1$ with $b\,\mathbb E[R\mid\omega,s]=\lambda_i^\circ(s)$. In a complete pool use
$b=u_i(\sum_{j\ne i}u_j)^{k-1}/[(k-1)!\binom{n-1}{k-1}]$.
Draw $k-1$ partners by their upper weights and set $R$ to zero on duplicate names. Otherwise use the product of all true-to-upper ratios including the focal factor. The probes do not change the cavity schedule.

$$
\widehat S=\prod_{\text{probes }l}(1-R_l/\alpha),\qquad
\mathbb E[\widehat S\mid\omega]=e^{-X},\qquad
\mathbb E[\widehat S^2\mid\omega]
=e^{-2X}\exp\!\left(\frac1\alpha\int_0^t b(s)\mathbb E[R^2\mid\omega,s]\,ds\right).
$$

The Poisson product formula gives both identities. Since $R^2\le R$, the conditional second moment is at most $e^{-X}$. This bounds the unconditional variance by that of a yes/no survival observation. It does not guarantee lower runtime. The estimator still pays for the full cavity path, while a direct simulation can stop when the person meets again. The underlying Poisson estimator is established, for example in [Beskos et al.](https://doi.org/10.1111/j.1467-9868.2006.00552.x). The research opportunity is using it with marked group thinning and REN-014's survival problem.

**A first experiment.** Fixed preparation of 24 people, first three just reset, same remaining ages across trials, triples, horizon 1, 4,000 replications per method. The direct estimator stops at the first focal event. The probe estimators share cavity streams with one another. The analytic partner average computes the conditional mean of $R$ over all proposed partner choices using a sum-of-squares identity.

| Estimator | Survival estimate ± Monte Carlo SE | Sample variance | Mean μs per run | Relative efficiency |
|---|---:|---:|---:|---:|
| Direct early stopping | 0.42650 ± 0.00782 | 0.24466 | 70.05 | 1.00 |
| One unit of probe intensity | 0.40740 ± 0.00599 | 0.14354 | 85.44 | 1.40 |
| Four units of probe intensity | 0.41445 ± 0.00281 | 0.03160 | 94.85 | **5.72** |
| Four units, analytic partner average | 0.41373 ± 0.00241 | 0.02327 | 153.72 | 4.79 |

Efficiency is the baseline variance times mean elapsed time divided by the corresponding product for the other estimator. A single probe-based run is slower. The advantage comes from lower sampling variance. The estimates with fourfold intensity are compatible with the direct estimate at its sampling uncertainty. No tuning study, independent code replication or varying preparation was done. This is one conditional survival calculation, separate from Bayesian inference.

**Most valuable next experiment.** Hold the target clock and total reference incidence fixed. Vary group size, community overlap, partner reuse and the fraction of simultaneous resets independently. Measure survival error over a range of times, adjacent short-gap covariance, marked repeat probabilities and a downstream order parameter. Compare the product and additive rules with the same initial conditions. A particularly revealing result would be a regime with accurate one-gap marginals but large adjacent dependence and different collective order. Do not assume the proposal collision threshold predicts the physical memory threshold. Demonstrating where they separate would be informative.

## 7. What to build before submission

### Move beyond a single complete pool

A useful generalization is a small collection of possibly overlapping communities. Write the rate as a nonnegative sum over pools plus a sparse residual,

$$
\lambda_e(H,t)=\sum_c q_c(t)\,\mathbf 1\{e\subset P_c,\ |e|=k_c\}
F_{c,e}(H,t)\prod_{i\in e}v_{ci}(H,t)+r_e(H,t),
\qquad 0\le F_{c,e}\le1.
$$

Use independent candidate streams or sample a pool in proportion to its bound, then apply the product rule and a final local eligibility test for $F$. Contributions from several pools add to the same group's rate. Calibrate overlaps explicitly if that is unwanted. Simulate a sparse nonnegative residual by a separate exact method. Thousands of memberships per participant, expensive tests, rare eligibility or a dense residual can erase the gain. The theorem in section 4 is for one pool. This extension needs its own accounting in terms of membership changes, eligibility and pool count.

**Where class clocks help.** If all proposal rates in class $c$ carry a common predictable factor $g_c(t)\ge0$, schedule in internal time $\tau_c(t)=\int_0^t g_c(s)\,ds$. Charge accumulated internal hazard before changing a multiplier. Retain the residual exponential threshold, handle zero multipliers as pauses and recompute physical deadlines on affected classes. A heap can store the next class event or bound expiry. Use exact inversion or certified thinning for the internal time. Enforce refreshes at exogenous changes and cross-pool resets that invalidate a bound. Compare against a scan when there are only a few classes. This is a conditional use of [Vasav et al.](https://www.sciencedirect.com/science/article/pii/S0021999125006011). The delivered pilot has a single pool and needs no queue.

### A decisive benchmark design

| Test | Comparator and measurement | Decision |
|---|---|---|
| Correctness | Small explicit group enumeration, cause-specific intensities, survival after a reset, repeated group identities, empirical rescaled times and intervention responses | Investigate any mismatch before interpreting timings. Include the effect of numerical tolerances. |
| Dense and clustered encounters | Optimized scalar top-$k$ envelope, tuned full refresh, compressed distinct-subset sampler, weighted cohorts, explicit small-system thinning | Report time and memory per accepted event, time per simulated unit, update work, collision losses, tail latency and construction cost. Optimize all competitors on separate training seeds. |
| Generality | Several clock families, mixtures of types, thin active sets, large groups, sparse fixed groups, turnover and rapidly changing shared multipliers | Publish the crossover, worst cases and when to dispatch to an existing method. Compare heap versus scan versus direct proposals. |
| Published methods | [MOSAIC](https://www.nature.com/articles/s41467-026-69817-y) on overlapping pair models, [HyperSIS](https://pages.giscbr.org/hyperSIS/) on matching Markovian rules, [NEXT-Net](https://github.com/oist/NEXTNet) or RED where event semantics coincide | Match outputs, rate definitions, stopping rules and accuracy before comparing. Record code versions, hardware, compiler options, seeds, uncertainty and failures. |
| Scientific value | Replicate the sparse REN-014 reference examples separately, then fit group sizes and repeated-contact structure using [Benson's timestamped group data](https://www.cs.cornell.edu/~arb/data/) or [SocioPatterns](https://sociopatterns.org/datasets.html). See [temporal hypergraph memory evidence](https://www.nature.com/articles/s41467-024-48578-6). | Use held-out histories. Report sensitivity to group construction and time resolution, especially for groups inferred from pairwise sensors. A novel physical conclusion would justify a broader journal. |

**Proposed decision rule.** Proceed with a methods submission if the proof survives independent checking, the improvement survives competitive compiled implementations in a useful regime, and the survival study shows an insight or a tractable scale beyond routine tuning. If compressed subset sampling wins, make the paper about the switching law and derivation of its cost. If the gain disappears outside a uniform pool and no independent result survives, release the useful code as a REN-014 extension. Avoid a large separate claim based only on a weak scalar baseline.

## 8. Programme map and publication strategy

The [public catalogue](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers) contained 114 projects at the reviewed commit. The related projects below pursue different questions from the cost of simulating each accepted marked meeting.

| Programme connection | What belongs where |
|---|---|
| **REN-015, now a working manuscript** | Primary home in [Renewal Theory and Stochastic Dynamics](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/REN-renewal-dynamics), secondary link to operational reconstruction. Use the working title at the top of this note. Keep one implementation, one complexity theorem and one substantive application together. |
| [REN-014](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/REN-renewal-dynamics/REN-014-individual-rhythms), REN-001 and REN-010 | REN-014 studies rhythm fidelity, REN-001 tests renewal from successive gaps, REN-010 studies survival universality. Cite their questions and test their observables. The simulator must reproduce the specified law even when that law fails to preserve a target rhythm. |
| [OPR-001 and OPR-006](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/OPR-operational-reconstruction) | Predictive equivalence and reduction limits motivate the summary available to the scheduler. The new contribution should charge a computational price for that summary. There is no need to posit a four-level quantum realization of the classical clocks. |
| [APP-001 and APP-003](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/APP-applications) | Spreading and collective order offer demanding scientific tests. The methods study should leave their independent physical questions intact. |
| [MEM-006](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/MEM-collective-memory/MEM-006-local-temporal-prediction) | Partial observation and local prediction are natural inputs for a future low-fidelity approximation. They need to predict the quantities entering the correction, including marks. |

### A possible second paper — when can a shorter history make inference cheaper?

**Hold this in reserve.** One promising question is whether a computable error in a reduced predictive state determines how often a costly exact trajectory is needed. Replace long memory by a cheaper state retaining the last $m$ events or a local observation radius. Couple exact and reduced trajectories by sharing the minimum intensity for each mark and using separate residuals. Until the first split $\sigma$, the rate of disagreement is the sum of absolute marked intensity differences. With matched initial visible records and deterministic summaries recomputed from common events,

$$
\Pr(\sigma\le T)\le\mathbb E\int_0^{T\wedge\sigma}\sum_e|\lambda_e-\widetilde\lambda_e|\,dt,
\qquad
\operatorname{Var}(F-\widetilde F)\le\operatorname{osc}(F)^2\Pr(\sigma\le T)
$$

for the same bounded functional of the visible path. These basic coupling inequalities alone are insufficient. At large populations a first mismatch anywhere may occur almost immediately even if the statistic depends on one local neighbourhood. A publishable result would control **statistic-specific** error or correction variance from a cheaply estimated memory tail, with a useful rate in $m$ and system size. It must also generate the coupling without explicitly evaluating every group intensity.

Test posterior means and uncertainty against a high-accuracy reference at fixed ABC tolerance. Report mean squared error at matched elapsed time, effective samples per second where meaningful, continuation cost and false decisions for the cheap level. Compare directly to coupled τ-leaping and an exact-only estimator. Correcting the cheap simulation still leaves ABC tolerance error. Do not infer posterior guarantees from a one-gap fidelity bound.

If this yields a new error-to-cost theorem and demonstrable gains on several models, develop it separately with an OPR or REN primary placement according to the actual result, cross-linked to MEM-006. A plausible first target is [SIAM/ASA Journal on Uncertainty Quantification](https://epubs.siam.org/journal/sjuqa3). A substantive biological inference application could support [PLOS Computational Biology](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1014687). With only a small demonstration it belongs in the first paper's discussion.

### Journal order for the first paper

1. **SIAM Journal on Scientific Computing** for an algorithm, cost theorem, independent checks and validated numerical evidence. This is the best target for the result currently taking shape.
2. **Journal of Computational Physics** if a physical system, validated dynamics and a useful computational regime become the main story. The cluster-dynamics paper provides a relevant precedent.
3. **Computer Physics Communications** if reusable software and a convincing library of benchmarks become the central contribution. See the [journal](https://www.sciencedirect.com/journal/computer-physics-communications).
4. Consider **Nature Communications** only if the method reveals a broadly relevant scientific result that changes conclusions about collective behaviour or memory. Two related algorithms have already appeared there. That raises the bar for a third methods-only story.

**Bottom line.** One serious project is justified. Its strongest claim would connect the information used to propose a group to the cost of generating an exact marked trajectory, and show what that ability reveals about individual rhythms. A new paper for each algorithmic ingredient would dilute that claim.

## 9. Files and reproduction

The [reproduction guide](../verification/README.md) identifies each script, input and command. The [interactive results](../verification/explorer.html) include the pilot tables and a collision calculator.
