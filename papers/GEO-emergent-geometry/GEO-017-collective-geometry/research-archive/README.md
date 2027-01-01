# GTT-GEO-017 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Initial question and assumptions

Can the timing of interactions reduce a difference between the propagation speeds of two fields? This first calculation takes a periodic timing record as input. A ring of twelve sites supplies the timing. The fields propagate on a separate three-dimensional lattice. Identifying both with observables of one microscopic system remains a research objective.

### Inherited criterion

Use the [inertial model and cone bounds](../../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L152863-L152936). During each probe measurement freeze the spatially uniform real symmetric matrices $M\succ0$, $K_a\succ0$ and $U\succeq m_0^2M$ with $m_0>0$. Use a common clock and zero drift. In the Euclidean $D_3$ chart the six roots are $r_a=e_i\pm e_j$ for $i<j$. Write

$$
A_a=M^{-1/2}K_a M^{-1/2},\quad
C(k)=\sum_a(k\cdot r_a)^2 A_a,\quad
\sigma=\max_a\frac{\lambda_{\max}(A_a)-\lambda_{\min}(A_a)}{2}.
$$

For a unit covector $k$, the eigenvalues of $C(k)$ are the squared characteristic speeds. The monograph bounds the best uniform operator-norm error in fitting $C(k)$ by a scalar quadratic form times the identity between $4\sigma/5$ and $4\sigma$. Thus $\sigma=0$ is equivalent to one cone. The test concerns the principal symbol. Mass terms and finite lattice dispersion can still distinguish measured waves.

## A conditional two-field calculation

Between measurements, hold $M$ fixed. In a fixed orthonormal basis of the normalized fields write

$$
A_a=s_a I+x_a Z+y_a X,\qquad
Z=\begin{pmatrix}1&0\\0&-1\end{pmatrix},\qquad
X=\begin{pmatrix}0&1\\1&0\end{pmatrix}.
$$

Then $s_a>\sqrt{x_a^2+y_a^2}$ and $\sigma=\max_a\sqrt{x_a^2+y_a^2}$. The choice of basis for the following physical update is part of the hypothesis.

Assign one phase $p_i$ in $\{0,\ldots,5\}$ to each site. For each of the twelve ring edges $(i,i+1\bmod 12)$ let $b=|p_i-p_{i+1}|$ and $d=\min(b,6-b)$. Read every edge once per period. For $d=0$ do nothing. For $d=1$ use $R=X$, and for $d=2$ or $3$ use $R=Z$. Apply the same update to all six matrices,

$$
T_R(A)=(1-\eta)A+\eta R A R^{\mathsf T},\qquad 0<\eta<1/2.
$$

This convex combination preserves the trace and the initial lower eigenvalue bound. The two conjugations reverse the signs of different components. With $q=1-2\eta$, an $X$ update multiplies $x_a$ by $q$ and leaves $y_a$ fixed. A $Z$ update multiplies $y_a$ by $q$ and leaves $x_a$ fixed. Their order is immaterial.

### Exact contraction and a sharp control

For counts $n_X,n_Z$ in one period, the update and its worst-case contraction factor are

$$
(x_a,y_a)\longmapsto(q^{n_X}x_a,q^{n_Z}y_a),\qquad
\rho=\sup_{\sigma>0}\frac{\sigma_{\rm after}}{\sigma_{\rm before}}
=q^{\min(n_X,n_Z)}.
$$

The larger multiplier bounds the norm of each pair. A small perturbation in just the slower component attains equality while preserving positivity. For a repeated schedule, both counts must be positive to attract **every** initial pair to zero. In that case $A_a\to s_a I$ and $G=\sum_a s_a r_a r_a^{\mathsf T}$. Since $\sum_a r_a r_a^{\mathsf T}=4I_3$, the limiting tensor satisfies $G\succeq4(\min_a s_a) I_3$. Different initial half-traces can give different limits.

There are at most twelve updates, so $\min(n_X,n_Z)\le6$. The cyclic phase sequence

$$
(0,1,5,3,2,4,5,1,0,4,3,2)
$$

uses each phase twice and gives six edges of each type. It therefore minimizes the worst-case factor even with two active sites required at every tick. At $\eta=1/4$ its factor is $1/64$. In contrast, the travelling wave has twelve $X$ updates and preserves every $y_a$. A small diagonal difference alone can disappear rapidly in that wave, which explains why a test in only one field basis component could misidentify attraction.

### Perturbations and loss of attraction

Suppose each block of periods contains at least one update of each type. Let the total additive error in the traceless pair at each root, measured at the end of a block, be at most $\varepsilon$ in Euclidean norm. As long as the matrices remain admissible,

$$
\sigma_{j+1}\le q\sigma_j+\varepsilon,\qquad
\limsup_{j\to\infty}\sigma_j\le\frac{\varepsilon}{1-q}.
$$

This bound controls splitting, leaving drift in the half-traces unconstrained. Every update fixes scalar matrices. Switching from the scrambled schedule to the wave after exact agreement cannot by itself recreate a split. A new perturbation in $y_a$ tests whether attraction survives the switch.

## Independent check against jump records

In the [renewal reconstruction](../../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L11596-L11632), express both the jump vectors and the wave coefficients in the same physical chart and units. The anchored root components in RC.9 require a change of basis before comparison with the Euclidean roots above. For mesh $h$ and directed rates $k_a^\pm$, measure

$$
B=h^2\sum_a(k_a^++k_a^-)r_a r_a^{\mathsf T},\qquad
\beta=h\sum_a(k_a^+-k_a^-)r_a .
$$

For the zero-drift wave model, the [incidence test](../../../../draft_notes/Grand_Tensor_Monograph_V163.tex#L152780-L152861) requires $\beta=0$ and $G=B=N^2g^{-1}$. Inferring the lapse $N$ and spatial metric $g$ individually needs the speed density as well.

Take $s_a=2$ for all six directions. After convergence $G=8I_3$. In the same units at $h=1$, symmetric rates of one per orientation give $B=8I_3$. Symmetric rates of one half give $B=4I_3$. Both have zero drift. The second choice demonstrates that perfect agreement between probes can coexist with a failed renewal comparison.

## Evidence and scope

The [finite check](../verification/README.md) was run with exact fractions for three periods of each schedule and both synthetic rate choices. It tests the assumed map and the numerical examples. The analytic argument above has no independent review recorded. The rates were supplied separately, so neither agreement nor disagreement constitutes a measurement from the ring.

The next experiment needs a local law producing both the timing record and the probe couplings. An independent estimate of the jump rates should use the observed root labels and waiting times before comparing the inferred geometry with wave data. A common cone alone leaves the gravitational field equations and any autonomous gauge dynamics open.
