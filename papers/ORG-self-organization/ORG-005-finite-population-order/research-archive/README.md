# GTT-ORG-005 · Phase offsets at finite population

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## A control without a loop

The [fixed-graph phase reduction](../../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2074-L2097) describes the large-population approximation without imposed offsets. The experiment here adds a rotation on each link. In the continuous phase reference model, replace $\sin(\theta_j-\theta_i)$ by $\sin(\theta_j-\theta_i+A_{ij})$. Under a local change of frame,

$$
\theta_i\mapsto\theta_i+\phi_i,\qquad
A_{ij}\mapsto A_{ij}+\phi_i-\phi_j,
$$

the argument of the sine stays fixed. Choose a root and set the frame angles recursively along a spanning tree to cancel its offsets. Each remaining link then measures a signed cycle sum modulo $2\pi$. This comparison requires observables and preparations transformed in the same frames. For a single edge there is no remaining offset.

For the microscopic model the same transformation preserves the allowed values of a block only for quarter turns. Use $W=e^{iA_{12}}\overline{z_1}z_2$, which is invariant under the simultaneous changes above with $z_i\mapsto e^{i\phi_i}z_i$. The experiment measures the real parts of its first three powers and the local intensity $\lvert z_1\rvert^2$. The last observable has no explicit dependence on the phase assigned to the link.

## The microscopic chain

At each of two sites take $M=2$ blocks with $B=u+iv$, $u,v\in\{-1,1\}$, and let $z_i$ be the mean of $B$ over site $i$. An independent unit-rate tick resets a binary flag to one. The flag expires at rate one. Just before a tick let $r$ be the flag and take $a_r=\eta+\delta(2r-1)$. Use the field and update probabilities

$$
h_i=\frac{g z_i}{1+b\lvert z_i\rvert^2}+\frac{\kappa}{M}(e^{i A_{ij}}z_j-z_i),\qquad
\Pr(B'=iB)=\frac{1+a_r+\operatorname{Im}(\overline B h_i)}{2}.
$$

The other outcome is $B'=-iB$. The probability follows from the [block update](../../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L666-L688) because a positive rotation sets $u'=-v$. For each tested setting the program checks that both probabilities are strictly positive. There are eight types per block, hence $\binom{M+7}{7}=36$ occupation states per site. Counting jumps with their multiplicities gives a continuous-time chain on $36^2=1296$ states.

Conditional on a waiting time $T$, the flag survives with probability $e^{-T}$. The conditional mean strength is $\eta+\delta(2e^{-T}-1)$. With $\eta=1/2$ and $\theta=4\delta$ this matches the [continuous assignments](../../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L712-L735). The transition probabilities are affine in strength and the field reads only the spin means. Consequently the two constructions give the same spin paths in law. The continuous assignments preserve the strength marginal across the timing comparisons. The binary representation preserves the conditional mean and changes the record of the strength itself.

## Which observable detects the offset first?

Write $A=A_{12}$ and use the column generator $Q_0+\kappa V(A)$. For a simple stationary law expand $\pi=\sum_{r\ge0}\kappa^r\pi_r$ near zero exchange. For $r\ge1$ solve

$$
Q_0\pi_r=-V(A)\pi_{r-1},\qquad \mathbf 1^\top\pi_r=0.
$$

The uncoupled law is independent of $A$. Each factor of $V$ contributes only frequencies $0,\pm1$ in $A$, so $\pi_r$ has angular frequencies of magnitude at most $r$. Multiplication by $W^n$ shifts these frequencies by $n$. Quarter-turn symmetry requires a multiple of four. A nonconstant harmonic is first possible at order $4-n$ for $n=1,2,3$, and at order four for local intensity.

For $g=1$, $b=12$, $\eta=1/2$ and $\delta=-1/4$, the stationary difference between $0^\circ$ and $45^\circ$ at $\kappa=0.1$ is about $3.31\times10^{-7}$ for the first harmonic and $0.02793$ for the third. The coefficient of $\kappa$ in the third-harmonic difference is about $0.3131$ for long-wait preference, $0.2986$ for independent strengths and $0.2853$ for short-wait preference.

## What remains open

The independent-strength control rules out attributing the whole effect to temporal dependence. The calculation leaves open the rate of decay with population size, the role of amplitude fluctuations and the response on a graph with cycles. To connect the test to spatial order, compare offset assignments on a ring at fixed total phase and establish which error estimates hold uniformly in volume. A short-range offset measurement alone cannot decide long-range order or establish an emergent dynamical gauge field.
