# GTT-GEO-016 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Which currents preserve the two outputs?

Work on $(\mathbb Z/L\mathbb Z)^3$ with $4\mid L$. Put $v_0=0$ and $v_i=e_i$ for $i=1,2,3$. The six positive directions are $r_{ij}=v_j-v_i$ for $i<j$. Each edge from $x$ to $x+r$ has rate $1+u_r(x)$ and reverse rate $1-u_r(x)$ with $|u_r(x)|\le a<1$. Let $Q$ be the generator acting on column observables with row sums zero.

Fix unit mesh, site masses and speed density. Symmetric edge conductances are one. For each direction the sum of outgoing rates at $x$ is $2+u_r(x)-u_r(x-r)$. The six matrices $rr^{\mathsf T}$ are independent because the three mixed directions each determine a different off-diagonal entry, leaving the three axial directions. Matching the second moment and then the drift to zero current therefore requires exactly

$$
u_r(x)=u_r(x-r), \qquad \sum_r u_r(x)r=0.
$$

The first equation gives equal incoming and outgoing traffic in each direction, so the uniform mass is stationary. The second moment has diagonal entries six and off-diagonal entries minus two. Together with zero drift and the fixed density it yields the same spatial metric, lapse and shift. The graph Hodge–Dirac construction uses the fixed masses and conductances. These are the marked outputs of [GTT-GEO-011](../../GEO-011-joint-spectral-lorentzian-geometry/). The full directed generator can vary.

## Working argument for the maximum growth rate

Each edge belongs to a unique translated tetrahedron with vertices $z+v_i$. For its four labels form a skew matrix $C$ with $C_{ij}=u_{ij}(z+v_i)$ for $i<j$. To check row $i$, take $x=z+v_i$. Longitudinal invariance replaces every incident edge current by its value at $x$, including edges oriented toward $i$. In the drift sum $\sum_{k<j}u_{kj}(x)(v_j-v_k)$ the coefficient of $v_i$ is then minus the row sum of $C$ at $i$. All four coefficients vanish because they sum to zero and the vertices are affinely independent. Hence $C\mathbf 1=0$.

Write $P$ for orthogonal projection off the constants on four labels. The local symmetric generator is $-4P$. The squared norm of any row of $C$ is at most $2a^2$, since the extreme points of the zero-sum section of $[-a,a]^3$ are permutations of $(a,-a,0)$. Thus $\|C\|_F^2\le8a^2$. The restriction of $C$ to the three-dimensional complement of constants is real skew, so its nonzero singular values occur in a single equal pair if present. Consequently $\|C\|\le2a$.

For a unit right eigenvector $f$ of $Q$ with eigenvalue $-D+iB$, write $f_z$ for its restriction to a tetrahedron. Every site occurs four times. Summing the local quadratic forms and using $C=PCP$ gives

$$
D=4\sum_z\|Pf_z\|^2\le16,\qquad
|B|\le 2a\sum_z\|Pf_z\|^2=aD/2.
$$

This step allows spatial variation of the current. For the two-stage law $\dot X=-X+Y$, $\dot Y=-Y+gQX$, the temporal roots obey $(1+s)^2=g(-D+iB)$. The largest real part for this pair is

$$
-1+\sqrt{g(\sqrt{D^2+B^2}-D)/2}
\le -1+\sqrt{8g(\sqrt{1+a^2/4}-1)}.
$$

Send current $a$ around the oriented cycle $0\to1\to2\to3\to0$ at every tetrahedron, with zero on the other two edges. The currents are constant along each direction and the four displacements telescope to zero. The periodic mode $f(x)=i^{x_1+2x_2-x_3}$ multiplies by $i$ along each cycle edge. Its four local entries sum to zero, so each tetrahedron contributes $(-4+2ai)f_z$. The global eigenvalue $-16+8ai$ attains the bound. At gain two, setting the bound to zero gives $a_*=\sqrt{33}/8$.

## Fixed spatial resolution

The attaining mode repeats every four lattice steps along the first axis. To test the effect on smooth initial data, use a fixed physical torus and scale rates diffusively as $Q_h=Q/h^2$, with mesh $h$. Write $Q_{0,h}$ for zero current. Let $P_K$ project onto Fourier modes whose physical wavevectors satisfy $|k\cdot r|\le K$ for every direction, with $hK<\pi$. For translations $T_rf(x)=f(x+r)$ in lattice coordinates,

$$
Q_h-Q_{0,h}=h^{-2}\sum_r u_r(x)(T_r-T_{-r}).
$$

On this band the terms $2ih(k\cdot r)$ cancel pointwise by zero drift. The remaining multiplier for each direction has magnitude at most $h^3K^3/3$ by the sine remainder. Multiplication by $u_r$ costs at most $a$ in the uniform $\ell^2$ norm. Both semigroups are contractions because the symmetric parts of their generators are negative semidefinite. Only the zero-current evolution must preserve the band. Applying Duhamel's formula with that evolution on the right gives

$$
\|(Q_h-Q_{0,h})P_K\|\le 2ahK^3,\qquad
\|(e^{tQ_h}-e^{tQ_{0,h}})P_K\|\le 2athK^3.
$$

For fixed time and bandwidth the passive transport error thus vanishes uniformly in the allowed current. If feedback itself uses $P_K Q_h P_K$, its spatial eigenvalues have nonpositive real parts and imaginary parts bounded by $2ahK^3$. Since $\sqrt{D^2+B^2}-D\le |B|$, the growth rate is at most $-1+\sqrt{gahK^3}$. Filtering the observation after unrestricted feedback cannot change the underlying growth rates.

## Evidence and limits

The executed checks compare the attaining circulation with zero current and with a layered triangle current. The latter stays stable at the same current bound where the four-edge cycle grows. The single-stage response has largest real part $-1$ because the generator has a constant mode and all eigenvalues have nonpositive real parts. The separate passive transport check probes one input at three meshes.

The working argument concerns asymptotic linear growth for a specified additional response. Transient amplification, nonlinear ordering, nonuniform traffic and physical spacetime dynamics remain outside these checks. The analytic claims await independent review.
