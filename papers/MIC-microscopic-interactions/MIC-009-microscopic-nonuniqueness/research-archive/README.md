# GTT-MIC-009 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Why contact can disappear

In a clique of size $m$, the uniform one-particle state has hopping eigenvalue $m-1$. The uniform two-particle state has eigenvalue $2(m-2)$ and one occupied edge. Relative to one particle in each of two isolated cliques, the energy difference is $g-2$. A single bridge couples the uniform sectors at order $1/m$. This motivates the scale $m(g-2)$.

At resonance the proposed limiting matrix in the ordered count basis $(20,11,02)$ has adjacent entries $\sqrt2$ and diagonal $(\lambda,0,\lambda)$. At $\lambda=0$ the central state couples to the symmetric outer pair with strength two, giving double-occupation probability $\sin^2(2T)$. Large detuning suppresses transfer. Extending this calculation to the full dynamics requires a bound on excursions outside the uniform sectors over time $mT$.

## Exact finite reduction

Separate the bridge endpoint of each clique. In the tuple $(a,i,b,j)$ the two bits are the endpoint occupations and $i,j$ count ordinary sites occupied. The eight tuples with total two span the permutation-invariant subspace for $m\ge3$. Use normalized orbit sums. For the first clique the within-orbit hopping contribution is $i(m-1-i)$ and the amplitude to fill its empty endpoint is $\sqrt{i(m-i)}$. The bridge hop has amplitude one. The interaction counts each fully occupied pair inside one clique and the occupied bridge. The script verifies the resulting matrix by embedding it in the full two-particle space at $m=4$.

## A distinct return experiment

For each of two triples $(v_i,u_i,w_i)$ of cliques, prepare one excitation uniformly on $v_i$. A timed sequence of aligned permutations on a single bridge is intended to populate antisymmetric port modes. With a calibrated zero degree field, couple $u_1$ to $u_2$ for time $s$, then $u_2$ to $w_2$ for $\pi/4$. Detect occupation of both $u_1,u_2$.

The two proposed limiting amplitudes just before the last mixer are $e^{igs}/2$ and $-\cos(s)/2$. The first row $(1,i)/\sqrt2$ gives

$$
p_g(s)=\frac{1+\cos^2 s-2\cos s\sin(gs)}8.
$$

Omitting the mixer gives $1/4$ at either sign. At $s=0.4$ the predicted contrast $p_{-1}-p_{+1}$ is $\sin(0.8)/4$. A count probability requires repeated trials to estimate. The proposed cost per trial is $O(\sqrt m)$ flight time and $O(m^{3/2})$ timed swaps, with $O(m^{-1/2})$ probability error. These scales depend on the allowed controls. The pilot checks the last interference step only. The preparation of the two modes, the resource lower bound and sensitivity to an unknown field remain to be verified.
