# Memory lifetimes under correlated renewal

[All papers](../../README.md) · [Collective Memory and Persistent Information](../README.md) · **GTT-MEM-001** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *The Annals of Applied Probability* | 01 of 12 · Response and memory studies | 12–24+ person-weeks |

**Research programme** · Collective memory and rare events

## Scope

Find the smallest possible first-loss lifetime of a redundant sign when the renewal inputs seen by every group of at most $r$ carriers have independent histories.

## Proposed abstract

Pairwise observations can suggest that each carrier renews independently even when a rare population-wide event destroys the stored sign. We seek sharp lifetime bounds under limited independence, starting from a sign-update model with a computable transition matrix. We will separate the contribution of a single adverse round from the cumulative effect of a sequence of weaker contractions.

## Research plan

Start at $m_0=1$. At each generation draw a fresh vector of uniform variables $U_i$ and, conditional on this vector and $m_t$, draw independent signs with means $\tanh(gU_i m_t)$. Their average is $m_{t+1}$. Stop at $\tau=\inf\{t\ge1:m_t\le0\}$. Match the histories of the inputs $U_i$. The signs themselves interact through $m_t$.

**Benchmarks to audit.** For $n=Bk$ with one uniform per group and independent groups, E54 proposes $\log\mathbb E\tau=\Theta_g(B(1+\log k))$ for fixed $g>e$. The pairwise-independent construction is a different model. At $n=128,g=4$ its expected lifetime is about $8{,}474$ rounds, versus $2.658\times10^{15}$ for independent inputs.

- [ ] Check the stopped negative-moment bound, the adverse-run upper bound and their uniformity in $B,k$. Keep the joint limit with both parameters growing separate from the fixed-group regime. Check odd and even populations.
- [ ] Rebuild the pairwise witness with $\ell=\lfloor\sqrt n/2\rfloor$, $p=\ell/(n-1)$ and all-low probability $p/(n-\ell)$. Otherwise choose exactly $\ell$ low coordinates uniformly. Draw independently inside the assigned intervals. Verify the two-coordinate law including the mixture weights.
- [ ] Audit both directions of the candidate worst-case $\Theta_g(n^{3/2})$ result for $g>2$. Check the cap near zero and whether any sequence of moderate contractions beats a single simultaneous shock.
- [ ] For $r=3,4$ optimize the distribution of low-coordinate counts subject to factorial moment constraints. Lift the discrete optimizer to continuous inputs and prove dynamical lower bounds against arbitrary allowed laws. Do not infer an exponent from a one-step calculation alone.
- [ ] Solve the killed chain by positive elimination and an independent high-precision linear solve. Release transition tests, first-loss distributions and censored simulations. Specify the precision required to resolve rare events.

## What would justify a separate paper?

Target matching upper and lower orders for at least one new independence class or a sharp crossover theorem for growing groups. Compare with extinction in random environments and extremal limited-independence results. Attribute E54–E56 separately from any extension.

## Related papers

[GTT-REN-001](../../REN-renewal-dynamics/REN-001-two-gap-renewal/) tests temporal regeneration. Here dependence is across carriers within a generation. Compare the cost of supplying independent resources in [GTT-ORG-001](../../ORG-self-organization/ORG-001-renewal-resource-bounds/) and the physical feedback in [GTT-MEM-003](../MEM-003-renewal-by-reading/).

## Source passages

- [Collective memory · E44 · Shared delays](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L1822-L1873)
- [Collective memory · E54 · Uniform bound and joint limit](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L2305-L2386)
- [Collective memory · E55–E56 · Pairwise witness and numerical checks](https://github.com/Aurelien-Pelissier/tn-prx-latex/blob/6c29e89f36c3e3fd94c55d4cb3842713c5f48106/collective_memory.tex#L2387-L2421)
- [Extremal probabilities under limited independence](https://arxiv.org/abs/0801.0059)
- [Extinction in a fluctuating environment](https://doi.org/10.1103/PhysRevLett.101.268103)
