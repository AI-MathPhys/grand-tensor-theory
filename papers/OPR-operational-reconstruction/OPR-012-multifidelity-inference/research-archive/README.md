# Research record for GTT-OPR-012

Aurélien Pélissier proposed combining simulation methods with Grand Tensor results and requested a separate investigation of predictive memory and multifidelity inference. Grand Tensor AI developed the example, calculation, code and research plan with OpenAI GPT-6 via Codex. No independent review is recorded. The initial [methods assessment, section 8](../../../REN-renewal-dynamics/REN-015-exact-group-simulation/research-archive/research-brief.md) gives the motivation.

## From a predictive loss to a correction

Write $p$ for the full conditional probability of a binary observation and $q$ for its conditional probability given a reduced record. For a shared uniform draw, $A=1\{U<p\}$ and $B=1\{U<q\}$. Then

$$
D=\mathbb E(A-B)^2=\mathbb E|p-q|
\le \sqrt{(\ln 2) I/2},
$$

where $I$ is the expected Bernoulli divergence in bits. This follows by Pinsker's inequality and Jensen's inequality. When $q$ is the true projection, $I$ is conditional mutual information between the observation and the discarded history given the retained record. A fitted approximation also incurs model error. The shared threshold attains the smallest possible disagreement conditional on those probabilities. An exact threshold can itself be as expensive as the original inference task.

In the relay example the symmetric channel copies its input with probability $(1+\theta)/2$. Its conditional mean multiplies by $\theta$ at each step. A fair source gives zero reduced mean. Hence the shared disagreement is $\delta=\theta^m/2$ while the lost bits are $1-h_2(1/2+\delta)=2\delta^2/\ln 2+O(\delta^4)$. This realizes square-root dependence at fixed parameter. Independent uniforms give disagreement $1/2$ at every depth. The relay is a finite diagnostic of predictive loss. The network claim remains open.

## From a correction to a cost

Fix the **positive** source and observe a positive terminal sign. Draw $\theta$ uniformly from $\{1/2,3/4\}$. With $p_\theta=(1+\theta^m)/2$, the evidence is $Z=\mathbb E_\theta p_\theta$ and the posterior mean is $\mathbb E_\theta[\theta p_\theta]/Z$. The information column averages fair-source information over the prior. Symmetry makes the divergence and disagreement identical for either source sign.

Draw an independent continuation $J$ of probability $r>0$ after the cheap draw. If selected, generate the expensive draw conditionally on the shared randomness. The single-sample estimator $W=B+J(A-B)/r$ satisfies

$$
\mathbb E W=Z,\qquad \operatorname{Var} W=V+(1/r-1)D,\qquad V=Z(1-Z).
$$

Condition on both potential outputs and use the law of total variance. Multiplying by the expected cost $c+rC$ and differentiating gives

$$
r_*=\min\{1,\sqrt{cD/[C(V-D)]}\}
$$

for $0<D<V$. Use $1$ when $D\ge V>0$ and omit correction when disagreement is known to vanish. With cheap cost $c=0.05$, incremental cost $C=1$ and exact-only cost $1$, the reported relative efficiency is $V/[(c+r_* C)\operatorname{Var} W]$. These choices describe a hypothetical allocation problem. They do not model the wall time of sampling a Bernoulli variable.

For a continuation $r(S)$ measurable in cheap information $S$, the extra variance is $\mathbb E[(1/r(S)-1)\mathbb E((A-B)^2\mid S)]$. An error predictor must be available at that decision. For posterior means replace the correction by $(g(\theta)-\mu)(A-B)$ in the first-order ratio variance, then divide by $Z^2$, where $\mu$ is the target posterior mean. Evaluate finite-sample ratio bias separately. Weights can be negative, denominator estimates can vanish, and correcting a simulator leaves the chosen ABC tolerance in place.

## Why a local bound matters

For a shared minimum-rate coupling of two marked point processes agreeing up to the first split $\sigma$, the expected integrated residual rate up to $T\wedge\sigma$ equals the probability of a split by $T$ under continuous bounded intensities. It bounds a common bounded path statistic's squared difference after multiplication by its squared range. Independent remote subsystems can drive that split probability to one without changing the focal statistic. A candidate refinement weights residual events by their chance of affecting the observed sites before the deadline. A useful proof must control that chance and the cost of computing it under partial observation.

The [follow-up derivation](local-corrections.md) gives the fixed-budget optimizer and a local propagation estimate. Its disjoint-pair example resolves the separation for Poisson perturbations. A connected network with genuine memory reduction and an affordable predictor remains the research target.

## Prior work and boundaries

- [Steele and Warne, PLOS Computational Biology](https://doi.org/10.1371/journal.pcbi.1014687) provide a non-Markovian simulation and inference comparator. The [preprint](https://arxiv.org/abs/2512.02478) is an earlier version.
- [Efficient multifidelity likelihood-free Bayesian inference with adaptive computational resource allocation](https://www.sciencedirect.com/science/article/pii/S0021999123006721) motivates allocation by estimator performance. The constant-rate calculation here is a baseline.
- [GTT-MEM-006](../../../MEM-collective-memory/MEM-006-local-temporal-prediction/) motivates the spatial and temporal truncations. Its proposed bounds are research objectives. No unproved guarantee is used in the finite calculation.
