# GTT-OPR-011 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Distributing the filter stages

The [collective dynamics manuscript](../../../../draft_notes/Collective_Emergence_and_Memory_V3.tex#L2461-L2484) gives the stability determinant and the resonant cubic for a cascade with saturating inputs. This preliminary argument asks whether the sign of that cubic can change when all linear loop products are held fixed.

Write $h_n$ for the unit-rate Erlang kernel with Laplace transform $(1+s)^{-n}$. Use a separate chain of $n_{ij}$ stages from source $j$ to destination $i$. The two measured signals obey

$$
x_i=g\sum_j A_{ij}(h_{n_{ij}}*\tanh x_j),\qquad
A=\begin{pmatrix}-7/4&3/4\\-3/2&1/2\end{pmatrix},\qquad
n_{ij}=4+d_i-d_j.
$$

Use $d=(2,0)$ or $d=(0,2)$. For $z=1+s$ let $D=\operatorname{diag}(z^{-d_1},z^{-d_2})$. Before the common gain, the transfer matrix is $K=z^{-4}DAD^{-1}$. Each step $j\to i$ contributes a factor $D_{ii}/D_{jj}$ that cancels on any closed walk. The same cancellation holds if each entry of $A$ receives an arbitrary static multiplier common to the two networks. Open paths can change, including the two individual cross-links.

Conversely, take two sets of nonzero scalar link transfers on the same strongly connected directed graph at a regular frequency. If corresponding closed-walk products agree, multiply the ratios of the transfers along a path from a fixed root to vertex $i$. Appending a common return path proves that this product is independent of the chosen path. These products give the diagonal factors relating the two transfer matrices. The argument at one frequency does not guarantee that an arbitrary choice of factors yields causal filters.

## First loss of stability

With the displayed $A$ and unmodified gains, the four chains contain 16 states. The determinant lemma applied to the linearization at zero gives

$$
z^{16}\det(I-gK)=z^8(z^4+g)(z^4+g/4).
$$

Indeed, $A$ has eigenvalues $-1$ and $-1/4$. The polynomial identity extends across $z=0$. As $g$ increases from zero, the rightmost roots of the first quartic have real part $-1+g^{1/4}/\sqrt{2}$ in the $s$ plane. They reach $s=\pm i$ at $g=4$ with crossing speed $1/16$. The second quartic crosses at $g=16$. All remaining modes are stable at the first crossing.

## Cubic coefficient and the missing amplitude ratio

Use the right vector $v=(1,1)^{\mathsf T}$ and the left row $w=(2,-1)$ of $A$ at eigenvalue $-1$. At $s=i$ set $q=Dv$, $p=wD^{-1}$, so $pq=1$. With $F=I-gK$, differentiating the simple eigenvalue $1+g z^{-4}$ of $F$ gives

$$
p F_s q=4/(1+i).
$$

Multiply column $j$ of $K$ by $e^{\epsilon_j}$. Write $\sigma_j$ for the derivative of the critical root with respect to $\epsilon_j$ at zero. Differentiating $Fq=0$ and using $pgK=p$ gives

$$
\sigma_j=\frac{p_jq_j}{p F_s q},\qquad
(\sigma_1,\sigma_2)=\frac{1+i}{4}(2,-1).
$$

To relate these derivatives to saturation, write the full system at the crossing as $\dot y=Ty+E\tanh(By)$ with $x=By$. The matrix $T$ contains the open chains, $E$ injects the two signals and $B$ includes the common gain. Choose a right vector $r$ of $T+EB$ at $i$ with $Br=q$, and a left row $\ell$ with $\ell r=1$. Scaling the signal from source $j$ scales column $j$ of $E$, so eigenvalue differentiation in the full system gives $\sigma_j=(\ell E)_j q_j$.

Write $y=rH+\bar r\bar H+\cdots$. There are no quadratic terms. The three ways of selecting one conjugate factor cancel the $1/3$ in the cubic of $\tanh$. Projecting onto $\ell$ gives the coefficient of $H|H|^2$ in $\dot H$,

$$
b=-\sum_j\sigma_j|q_j|^2,\qquad
\operatorname{Re} b=\frac{|q_2|^2-2|q_1|^2}{4}.
$$

For $d=(2,0)$ the two moduli are $(1/2,1)$ and $\operatorname{Re}b=1/8$. For $d=(0,2)$ they are $(1,1/2)$ and $\operatorname{Re}b=-7/16$. Rescaling the critical vector preserves the sign. With a positive crossing speed the radial equation gives an unstable small branch below threshold in the first case and a stable small branch above it in the second.

## Evidence and limits

The executed check reproduces both signs by projecting the full 16-state systems. Computing the left mode by inverting an eigenvector matrix was unreliable because the repeated eigenvalue at $-1$ can be defective. The script solves the transposed eigenproblem directly and normalizes the left row against the critical right vector.

For the same saturation law and an isolated simple Hopf pair, the formula for $b$ also applies to finite realizations of stable strictly proper rational filters. If all real sensitivities share one strict sign, the mode amplitudes cannot reverse the sign of the cubic. With mixed signs, the range of amplitudes attainable at fixed loop data remains to be characterized. A local subcritical branch alone cannot establish hysteresis or a large stable cycle. The derivation awaits independent review.
