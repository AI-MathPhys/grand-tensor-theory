# When does forgetting history make correction cheaper?

[Project](../README.md) / [Background and references](README.md) / [Exact enumeration](../verification/allocation.py)

This working note treats a binary observation and a fixed inference target. The derivations below are part of the AI-generated proposal and await review. The numerical example uses hypothetical costs. Whether a practical network simulator can expose the required information cheaply remains open.

## 1. What a continuation decision can use

Draw a parameter from the prior and let $A$ be the full simulator's acceptance indicator at a fixed ABC tolerance. Let $B$ be a coupled cheap indicator, $S$ the data already available at the decision, and $C(S)>0$ the conditional expected cost of completing the coupled draw. The variable $S$ may contain the parameter, the cheap output and diagnostics collected on the cheap path. It must exclude future information that would require the very work being allocated.

Write $\Delta=A-B$, $D(S)=\mathbb E[\Delta^2\mid S]$ and $V=\operatorname{Var}(A)$. Introduce a coin $J$ with success probability $r(S)$, independent of the potential correction and cost given $S$. On success simulate the conditional completion. Set $W=B+J\Delta/r(S)$. A zero probability is allowed only on strata known to have $\Delta=0$ almost surely, where we return $B$. Elsewhere assume integrability of $D/r$.

**Variance identity.** Given the potential outputs and $S$, the estimator's mean is $A$ and its variance is $\Delta^2(1/r-1)$. Averaging gives

$$
\mathbb E W=\mathbb E A,\qquad
\operatorname{Var}(W)=V-\mathbb E D+\mathbb E[D/r].
$$

The last term uses the convention $0/0=0$ on the exact strata. The coupling determines $D$. A conditional mean discrepancy can miss cancellations between positive and negative corrections within a stratum.

## 2. The value of a predictor at fixed work

For a finite partition into strata fix the incremental budget $\mathbb E[Cr]=b$ with $0<b<\mathbb E[C\,1_{\{D>0\}}]$. The cheap simulation cost is common to the policies being compared. The variance minimizer is

$$
r_*(S)=\min\{1,\sqrt{D(S)/(\lambda C(S))}\},
\qquad \mathbb E[Cr_*]=b.
$$

Indeed for every positive multiplier $\lambda$ separately minimize $D/r+\lambda Cr$ on each stratum. Its derivative vanishes at the square root, with the upper endpoint active when the root exceeds one. As the multiplier increases, allocated work falls continuously from the maximum useful budget to zero and strictly decreases once some positive stratum is unsaturated. Integration cancels the common budget term. At or above the maximum useful budget complete all positive strata. For empirical estimates use a positive floor on every unproved stratum and clip the square root to that interval, provided the budget covers the floor.

In the absence of saturation the optimized variance is

$$
V-\mathbb E D+\frac{(\mathbb E\sqrt{CD})^2}{b}.
$$

For constant cost $C=1$ the improvement over a constant continuation $r=b$ is exactly $\operatorname{Var}(\sqrt{D})/b$. This is a testable criterion for the value of observing a cheap diagnostic. For nested diagnostics $S_0\subset S_1$, write $D_j=\mathbb E[\Delta^2\mid S_j]$. The same coupling gives $D_0=\mathbb E[D_1\mid S_0]$. Concavity of the square root implies $\mathbb E\sqrt{D_0}\ge\mathbb E\sqrt{D_1}$. With caps, every coarser decision remains admissible on the finer partition. Neither comparison charges for computing the finer diagnostic.

If the cheap baseline costs $c$ and collecting the diagnostic costs $d$ per trial, let $V_0,V_1>0$ be the respective achieved variances. At fixed incremental budget $b$, the diagnostic improves the large-budget variance per unit computational effort exactly when

$$
d < (c+b)(V_0/V_1-1).
$$

This follows by comparing $(c+b)V_0$ and $(c+b+d)V_1$. It gives an explicit timing target before building a new memory estimator. Training, failed completions and random stream storage all count towards costs.

## 3. Exact relay experiment

Use the fixed positive source of the [relay example](README.md#from-a-correction-to-a-cost). Given $\theta$ uniform on $\{1/2,3/4\}$, let $B=1\{U<1/2\}$ and $A=1\{U<(1+\theta^m)/2\}$ for a common uniform $U$. Conditional on $B=1$ the correction vanishes. Conditional on $B=0$ its second moment is $\theta^m$. Here the zero can be certified analytically. That step would be unsafe on a rare stratum just because a pilot observed no disagreements.

Each policy uses $b=0.08$ with unit incremental cost. The first continues unconditionally with probability $b$. The second continues with probability $2b$ only when $B=0$. The finest uses

$$
r(\theta,0)=\frac{4b\,\theta^{m/2}}{(1/2)^{m/2}+(3/4)^{m/2}},\qquad
r(\theta,1)=0.
$$

All these probabilities are at most $4b<1$. The table gives per-trial variances for the same unbiased evidence estimate. The last column divides the exact-only variance-cost product by the finest policy's product, taking exact cost one and cheap cost 0.05.

| Relays | Constant | Observe $B$ | Observe $B,\theta$ | Relative efficiency |
| ---: | ---: | ---: | ---: | ---: |
| 2 | 2.54468 | 1.27515 | 1.22632 | 1.31 |
| 4 | 1.33038 | 0.73834 | 0.66205 | 2.80 |
| 8 | 0.54838 | 0.38585 | 0.33548 | 5.72 |
| 16 | 0.27885 | 0.26317 | 0.25594 | 7.51 |

At eight relays the finer decision gains over the $B$-only rule if its additional cost is below approximately 0.0195 exact runs per trial. The [script](../verification/allocation.py) enumerates possible continuations with rational arithmetic, confirms the budget, and checks moments against the analytic expression for each policy. The [CSV](../verification/allocation.csv) includes the evidence. Unlike the constant-rate optimization in the original example, this comparison holds the expected number of completions fixed.

## 4. From discarded history to a local correction

A global path split can be a poor predictor of local error. The following sufficient bound prices events by the sites they can influence. Consider two finite networks with identical possible marked groups $e$ and uniformly bounded conditional intensities $\lambda_e$ and $\tilde\lambda_e$. Couple using a common Poisson proposal for each group and a shared threshold. Thus a one-sided event has instantaneous rate $|\lambda_e-\tilde\lambda_e|$. Shared events apply the same local update in both systems. A clean site remains clean under a shared update unless some dependency is already dirty. For the reset rule a shared meeting sets all participating ages to zero, irrespective of their old ages.

Mark sites dirty permanently on initial local disagreement or participation in a one-sided event. Assume common events cannot newly dirty a site, as for pure resets. Let $L_j(t)$ be the dirty indicator. Work conditional on information $S_0$ available **before** generating both future paths, with the coupling valid under that conditioning. Suppose deterministic nonnegative bounds, possibly depending on $S_0$, satisfy

$$
|\lambda_e(t)-\tilde\lambda_e(t)|
\le a_e(t)+\sum_j l_{ej} L_j(t-).
$$

Here $a_e(t)$ bounds the effect of omitted memory even when all relevant sites are clean. For product intensities of weight $w_e$ and arity $k$ with factors bounded by $M$, telescoping the product gives $l_{ej}=w_e M^k 1_{\{j\in e\}}$ when a dirty site's factor can change by at most $M$. For clean sites with factor errors at most $\epsilon_j(t)$ one may take $a_e=w_e M^{k-1}\sum_{j\in e}\epsilon_j(t)$. These coarse constants can grow rapidly with arity.

Put $z_i(t)=\mathbb E[L_i(t)\mid S_0]$, $f_i(t)=\sum_{e\ni i}a_e(t)$ and $K_{ij}=\sum_{e\ni i} l_{ej}$. By counting every one-sided event through $i$, including those after it was first marked, compensation gives

$$
z(t)\le z(0)+\int_0^t (f(u)+Kz(u))\,du .
$$

Iteration preserves order because $K$ is nonnegative. The remainder after $r$ iterations is bounded in maximum norm by $(t\|K\|_\infty)^r/r!$ since $0\le z_i\le1$. Summing the series gives the componentwise bound

$$
z(T)\le e^{TK}z(0)+\int_0^T e^{(T-u)K}f(u)\,du .
$$

If the binary statistic uses only histories of sites in $O$ through $T$ and the same observation noise, it agrees whenever those sites remain clean. Thus $\mathbb E[\Delta^2\mid S_0]\le\min(1,\sum_{i\in O}z_i(T))$. The powers of $K$ count directed routes of influence, so disconnected discrepancies drop out. The bound can still saturate at one. Conditioning afterwards on a cheap trajectory can change the intensities. This argument alone cannot supply a guarantee for $D(S)$ after seeing $B$.

### A finite-horizon separation

For each $n$ take one observed pair and $n$ disjoint remote pairs. On each pair compare a rate-one Poisson meeting process with rate $1+\delta$, sharing the rate-one part. Let $\delta=1/n$ on the observed pair and $\delta=1$ elsewhere. For fixed $T>0$ the probability of any one-sided event is $1-\exp[-T(n+1/n)]$, tending to one. For the indicator of no observed meeting the correction second moment is exactly

$$
e^{-T}(1-e^{-T/n})\le T/n.
$$

The local bound with $K=0$ gives $T/n$. This example isolates locality by an intensity perturbation. It has no non-Markovian mechanism. A more demanding test would place an age-dependent remote perturbation inside a connected sequence of overlapping groups and charge for estimating only the part of the matrix exponential relevant to the observation.

## 5. What the proposal still needs

For a posterior expectation, replace the evidence correction by $(g(\theta)-\mu)\Delta$ in the leading ratio variance and divide by the squared evidence. The target $\mu$ is unknown. Estimate it independently in a pilot and test denominator stability and finite-sample bias. A predictor of evidence error can allocate effort poorly to a tail functional.

The next experiment should report the cost of forming the decision, the distribution of conditional mismatches on held-out paths and the accuracy of estimated posterior means at matched wall time. Compare the best constant rule, the cheap output alone and added diagnostics of local history. These tests distinguish a useful predictor from a bound that is true but too expensive or too large to guide computation.
