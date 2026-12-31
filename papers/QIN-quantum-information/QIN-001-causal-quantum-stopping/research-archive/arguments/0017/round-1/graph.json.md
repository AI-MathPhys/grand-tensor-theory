# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful invariant density and put $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives the entire emission, including preparation partners, discarded input coordinates and coherent records of alternative operations. Its initial apparatus is independent of the input and every reference. It acts only on retained memory and emissions. There is no feedback into the system. Classical information, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut is charged. Classical records take values in standard Borel spaces and instruments have measurable transition kernels.

Only the first success time $\tau$ is public. Exact stopping requires the operation of $\tau=i$ to equal $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{a,b}\lvert a\rangle\langle b\rvert\otimes L(\lvert a\rangle\langle b\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0\mid J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $\Delta_i=p_{i+1}-p_i$, $\mathcal R_i=K^i-p_iD$ and $R_i=J(\mathcal R_i)$. Isolated optimality permits a different detector at each deadline. Simultaneous optimality requires cumulative probability $p_i$ at every deadline under one detector.

Peak coherent dimension is the supremum over cuts of the essential supremum of retained dimension on live histories $i<\tau$, tested on $\omega$. Dimension one means classical storage alone. A register of dimension $r$ requires $\lceil\log_2r\rceil$ qubits. An asterisk denotes adjoint. All system and charged register matrices are finite dimensional. Inverses on singular supports are taken on their ranges. Write $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ for operator, trace and Hilbert–Schmidt norms. Map inequalities denote complete positive order. Write $u_E$ for the uniform density on a space $E$ and $D_f(X)=\operatorname{Tr}(X)f$. Preparation rules specified on densities extend linearly by input trace.

## normal_tail_estimate

lemma

For each $n$ let $X_{n,1},\ldots,X_{n,n}$ be independent identically distributed centered real variables with variance $v_n>0$ and $|X_{n,1}|\le B_0$ for a constant $B_0$ independent of $n$. If $nv_n\to\infty$, their sum divided by $\sqrt{nv_n}$ converges in distribution to a standard normal variable. The limiting probabilities of being at most $-1/4$ and at least $1/4$ both exceed $0.39$.

**Proposed proof**

The third absolute moment is at most $B_0v_n$. Taylor expansion of the characteristic function of one summand divided by $\sqrt{nv_n}$ gives, at fixed real $t$, $$1-\frac{t^2}{2n}+O\left(\frac{B_0|t|^3}{n\sqrt{nv_n}}\right).$$ Raising to the $n$th power gives $\exp(-t^2/2)$.

Add an independent centered Gaussian of variance $\delta^2>0$ to the normalized sum. The characteristic function acquires the integrable factor $\exp(-\delta^2t^2/2)$. The Gaussian Fourier integral and dominated convergence give convergence of the smoothed densities on bounded intervals to the centered Gaussian density of variance $1+\delta^2$. The second moments are $1+\delta^2$, so Chebyshev's inequality controls the tails uniformly. This gives convergence of the smoothed distribution functions. At a fixed threshold the original distribution function is bounded above and below by the smoothed functions at thresholds displaced by $r>0$, with error at most $\delta^2/r^2$. Let $\delta\downarrow0$ with $r=\sqrt\delta$. Continuity of the Gaussian distribution proves the assertion. Its upper tail at $1/4$ exceeds $1/2-1/(4\sqrt{2\pi})>0.39$, and symmetry gives the other tail.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at deadline $i$, where $$p_i=\lambda_{\min}(B_\omega^{-1/2}J(K^i)B_\omega^{-1/2}).$$ One causal detector attains all these bounds with peak coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$. The peak convention is independent of the faithful test density.

**Proposed proof**

Extend earlier successes to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting all outcomes gives $K^i$. Complete positivity of the difference gives the upper bound by Choi positivity [@choi]. In finite dimensions this criterion follows by factoring a positive Choi matrix into vectorized Kraus columns. Conjugation by $B_\omega^{-1/2}$ gives the eigenvalue formula. Rank gives $p_0=0$. Applying $\mathrm{id}\otimes K$ proves monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_i B_\omega+R_{i+1}.$$

Retain a purification of the failed operation. After the next emission write its vectorized Kraus columns as a matrix $F$ and concatenate separate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Using the positive eigenvalues and corresponding orthonormal eigenvectors of the common matrix, write $$F=\sum_j\sqrt{a_j}u_jv_j^*,\qquad G=\sum_j\sqrt{a_j}u_jw_j^*.$$ The two families of right singular vectors are orthonormal. On the occupied purifying support send the coordinatewise conjugates of the $v_j$ to those of the $w_j$. Add unused output coordinates when necessary and complete the orthonormal systems to an isometry on the entire incoming memory and emission. Measuring the two column blocks releases success or retains a purification of the new failure. This implements any positive decomposition of a purified operation, including for a nonminimal dilation and reference entangled inputs. Unoccupied coordinates can be assigned arbitrary physical continuation. A vanishing residual terminates the recursion. Since $B_\omega$ is positive definite, maximality makes every nonzero $R_i$ singular. Its rank is at most $d^2-1$.

Nonnegative summation of survival indicators gives the mean formula, including infinite means. If $p_i\to1$, every nonzero $R_i/S_i$ is a channel Choi matrix of trace $d$. Thus $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ fixes $\omega$, hence $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate. If all $p_i$ vanish, the upper bound excludes almost sure stopping.

Every measurable history event has a positive input effect. Zero expectation on a faithful density forces that effect to vanish. Apply this observation at each cut and take a countable union. The purification construction is inherited from the supplied calculations.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient in [[reset_model]] can be strictly smaller than the coefficient obtained by optimizing over replacement densities.

**Proposed proof**

Measure a two dimensional input in a fixed basis and prepare the classical distribution in the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing a dominated replacement preserves domination and its mass. The largest common classical mass is the sum of the componentwise minima, equal to $1/2$. Normalizing those minima attains it. The target convention therefore matters in comparisons with [@doeblin] and [@exclusion].

Uses reset_model

## spectral_column_test

lemma

Let $v$ be a possibly subnormalized pure vector on $Z'\otimes A_1\otimes A_2\otimes C_0$, with $\dim Z'=M$ and $\dim C_0=D_0$. Let $\sigma_1,\sigma_2$ be arbitrary positive matrices on $A_1,A_2$, respectively. There exist projections $P_i$ on $Z'\otimes A_i$ such that, writing $\rho^v_{Z'A_i}$ for the corresponding marginal of $vv^*$, $$\sum_{i=1}^2\operatorname{Tr}(P_i\rho^v_{Z'A_i})\ge\|v\|^2,$$ $$\operatorname{Tr}(P_i(u_{Z'}\otimes\sigma_i))\le D_0\operatorname{Tr}(\sigma_{3-i})/M.$$ The matrices $\sigma_i$ need not be marginals of $v$.

**Proposed proof**

Choose eigenbases of $\sigma_1,\sigma_2$ with eigenvalues $a_j,b_k$. Decompose $v$ into columns on $Z'A_1$ indexed by $k$ and a basis coordinate of $C_0$. From each column retain the $A_1$ coordinates satisfying $a_j\le b_k$. Let $P_1$ project onto the span of these truncated columns. If $v'$ is the truncation of a column $v_0$, then $\langle v',v_0\rangle=\|v'\|^2$. Since $v'$ lies in the range of $P_1$, one has $\|P_1v_0\|^2\ge\|v'\|^2$. Thus the actual expectation captures at least the squared mass of the coordinates satisfying $a_j\le b_k$.

Order the columns by increasing $b_k$ and apply Gram–Schmidt, omitting zero remainders. Each new orthonormal vector uses only coordinates with $a_j\le b_k$, because all preceding columns do. Its expectation under $u_{Z'}\otimes\sigma_1$ is at most $b_k/M$. There are at most $D_0$ columns for each $k$. Summing gives the first product bound. Interchange the systems and truncate using $b_k<a_j$. The second construction gives the other product bound. The two coordinate events partition all squared mass, including eigenvalue ties and zeros.

Uses reset_model

## survivor_tree

proposition

Fix a finite horizon and prescribed public successful operations in [[reset_model]]. A realization of coherent dimension at most $r$ exists exactly when there is a measurable tree of positive Choi matrices with root $J(\mathrm{id})$ satisfying the following conditions. At a live node $v$ with matrix $X_v$, let $\mu_v$ be a probability kernel on its private survivor labels, let $X_{v,w}$ be a measurable matrix density for its surviving children, and let $Y_v$ be its successful part. Require $$(\mathrm{id}\otimes K)X_v=Y_v+\int X_{v,w}\,d\mu_v(w).$$ Every live child has rank at most $r$ almost everywhere. At each level the integral of $Y_v$ against the preceding product of kernels is the prescribed public success Choi matrix. Conditions on nodes hold almost everywhere for the corresponding path measures. The same assertion holds for specified measurable widths on coarse private histories if each finer label inherits the width of its coarse history. A consistent infinite tree implements the corresponding infinite law.

**Proposed proof**

Purify the independent initial apparatus and resolve discarded operations mathematically into Kraus coordinates. Apply the detector to a maximally entangled input and reference of full input rank. Condition on the classical history and the additional mathematical refinements. On a refined survivor the retained memory coordinates are columns of a purification of its Choi density. Their number bounds its rank. Continue the unchanged detector on each refinement, using only its actual classical information. Linearity preserves the public law. The width charged to every refinement is the width of its actual history. Forgetting the next outcomes gives free continuation at every node.

For general records choose a dominating probability kernel by normalizing the trace measure of the surviving operation at a node of positive survivor mass. Use a zero matrix density and an arbitrary probability kernel when this mass vanishes. Scalar disintegration and polarization give measurable matrix densities in finite dimensions. Positivity holds almost everywhere. The matrices include weights relative to the chosen path measures. Individual weighted node densities need not be trace nonincreasing operations.

Conversely retain a purification of each selected matrix and its private label. Choose measurable spectral factors by ordering eigenvalues and applying Gram–Schmidt to projected coordinate vectors within each eigenspace. The factor of the survivor integral has square integrable column coordinates over the next label space. The equality in the statement gives the support isometry of [[causal_envelope]] into the direct sum of the success coordinates and the direct integral of survivor coordinates. The occupied incoming support is finite dimensional. Extend its isometry to the full incoming memory and emission by adjoining unused coordinates.

The physical effect for a measurable set of outcomes is the compression by this isometry of the projection onto the corresponding output coordinates. It lies between zero and the identity on the incoming memory and emission. These effects sum to the identity. The resulting local instrument is trace nonincreasing on every event and trace preserving when outcomes are forgotten. Its application to the occupied purification implements the required matrix densities relative to the selected kernels. Integrating successive events from the root gives physical path operations by composition and integration of these local instruments. Their trace nonincrease follows at the root, independently of the normalization of individual densities. The retained purification has the prescribed width almost everywhere. The infinite assertion follows by specifying the instrument at every finite history. No exchange of a horizon limit with an optimization over trees is required. This gives the realization criterion on the present side of the comparison with [@memory].

Uses reset_model, causal_envelope

## adverse_mask_fidelity

lemma

Let $0<p<1/2$ be fixed. Let $v$ be any unit vector on a space $Z$ of dimension $N$ and $r\le n$ qubits. Erase each of these qubits independently with probability $p$, calling the erased set $L$. Put $H_L'=\operatorname{Tr}_{L^\perp}vv^*$, $\sigma_L=\operatorname{Tr}_Z H_L'$ and $U_L=u_Z\otimes\sigma_L$. For the event $$E_n=\{r-2|L|\le\log_2N-n^{1/4}\}$$ one has $$\mathbb E[1_{E_n}\|\sqrt{H_L'}\sqrt{U_L}\|_1]=o(1).$$ The convergence is uniform over $r,N,v$ as $n\to\infty$.

**Proposed proof**

Write $v$ as an amplitude matrix for the split $ZL$ and its complement. Polar decomposition supplies a vector $w_L$ on the same full space whose $ZL$ marginal is bounded by $U_L$ and whose overlap with $v$ equals $\|\sqrt{H_L'}\sqrt{U_L}\|_1$. Indeed if $A$ is the amplitude matrix of $v$, maximize the real trace pairing of $A$ with $\sqrt{U_L}C$ over rectangular contractions $C$. The maximum is $\|A^*\sqrt{U_L}\|_1$, equal to the displayed fidelity. Set $w_L=0$ outside $E_n$. All these vectors have norm at most one.

Consider two masks $L,L'$ in $E_n$ with intersection size $j$. Assign their shared sites to $L$ to obtain disjoint sets $A_1=L$ and $A_2=L'\setminus L$. Their common complement has dimension $$D_0=2^{r-|L|-|L'|+j}\le N2^{j-n^{1/4}}.$$ The marginal of $w_L$ on $ZA_1$ is dominated by a uniform $Z$ factor times a density on $A_1$. The analogous assertion for $w_{L'}$ on $ZA_2$ follows by partial trace. Choose eigenbases of these two densities with eigenvalues $a_i,b_k$. On the coordinates $a_i\le b_k$, the squared norm of $w_L$ is at most $D_0/N$. To see this, truncate each column indexed by $k$ and a common complement coordinate. Its outer product is bounded by the corresponding compression of the marginal, whose operator norm is at most $b_k/N$. Sum over columns. The same reasoning bounds the squared norm of $w_{L'}$ on the complementary coordinates by $D_0/N$. Splitting their inner product according to this partition gives $$|\langle w_L,w_{L'}\rangle|\le2^{1+(j-n^{1/4})/2}.$$

Couple the two Bernoulli masks independently across sites with correlation parameter $z$. At one site the four probabilities for two losses, first only, second only and neither are $$p^2+zp(1-p),\quad p(1-p)(1-z),$$ $$p(1-p)(1-z),\quad(1-p)^2+zp(1-p).$$ Their product defines a polynomial $f_n(z)=\mathbb E\langle w_L,w_{L'}\rangle$. The orthonormal expansion of the vector valued function $L\mapsto w_L$ in products of the centered normalized Bernoulli coordinates gives $$f_n(z)=\sum_{j=0}^r b_{n,j}z^j,\qquad b_{n,j}\ge0,\quad\sum_jb_{n,j}\le1.$$ Indeed a product indexed by a subset pairs only with the identical subset, contributing $z$ to the power of its cardinality times the squared norm of its coefficient.

At $z_0=-p/(1-p)$ the probability of a double loss is zero. In the derivative of fixed order $k$, only the differentiated sites can have a double loss. The total variation of each differentiated one site law is bounded by a constant, and there are at most $n^k$ ordered choices. The overlap estimate gives $$|f_n^{(k)}(z_0)|\le C_k n^k2^{(k-n^{1/4})/2}\to0.$$ This bound is uniform over the stated data. Since $|z_0|<1$, every subsequence admits a further subsequence with coefficientwise limits. The coefficient bounds give locally uniform convergence of the polynomials and all their fixed derivatives on the open unit disk, by summing the geometric tails with their polynomial derivative factors. Every derivative of the limiting analytic function vanishes at $z_0$. Its Taylor expansion and uniqueness of analytic continuation on the disk make the function identically zero. In particular $f_n(0)\to0$ uniformly, since any contrary sequence would have such a subsequence.

Independent masks correspond to $z=0$, so $f_n(0)=\|\mathbb E w_L\|^2$. Pairing this mean vector with $v$ proves the claim. No conditioning by division through the adverse probability occurs in this argument.

Uses spectral_column_test

## private_refinement

lemma

For a pure reference and input test, a surviving density admits a decomposition into column matrices $X_j$ with density contributions $X_jX_j^*$ and masses $\|X_j\|_2^2$. Their widths are bounded by the actual retained dimensions on their respective histories. Mathematical refinements can be propagated through the unchanged detector. Future outcomes are positive summands of the corresponding free continuations. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ If a stack of pure components is projected with total squared loss $v$, the square roots of the probabilities of any continuation event before and after projection differ by at most $\sqrt v$. These assertions allow an inaccessible spectator undergoing identity evolution.

**Proposed proof**

Apply the refinement argument of [[survivor_tree]] to the chosen pure test, keeping inaccessible systems on the reference and system side of the factorization. Factor a positive block matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz give the cross inequality. Scalar Cauchy–Schwarz gives the same estimate for integrated cross norms in terms of total diagonal masses. Stack pure vectors in orthogonal summands, using a direct integral for continuous records. A continuation event acts by a contraction on this stack, by dilation of the instrument followed by projection onto the event. The reverse triangle inequality proves the final estimate.

Uses survivor_tree

## exchange_graph

lemma

Let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify a reference $F$ and the second factor $O$ of $B$ with $\mathbb C^m$. Let $S$ exchange $F,O$ and put $Z=F\otimes O$. Define the isometry $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2,$$ with the bit on the output. There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and let $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$.

For a normalized density $\xi$ on $FB$ and a finite spectator $L$, let $\rho$ be its bit dephasing. With tensor factors reordered as needed put $$\delta=\|\rho-\xi_{FL}\otimes u_B\|_1,$$ $$D'=\|\rho-u_F\otimes u_B\otimes\xi_L\|_1.$$ If $v=\operatorname{Tr}((I-GG^*)\xi)$, with the identity on $L$ understood, then $$D'\le2\delta+4\sqrt v.$$ In particular for $\xi=GHG^*$ supported on the graph, $$\|H-u_Z\otimes H_L\|_1\le2\delta.$$ Without a spectator, a graph density of rank at most $r$ has $\delta\ge1-r/N$.

**Proposed proof**

The diagonal bit blocks of $R$ are $I/(2N)$. Its reference marginal is $u$, so Choi factorization gives a channel. Dephasing yields $u\otimes u_B$. Taking the reference trace of the off diagonal blocks gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates.

Let $J$ flip the bit and exchange $F,O$. Its positive eigenspace is the range of $G$. The two diagonal blocks of $\xi$ in its positive and negative eigenspaces have traces $1-v,v$. The cross inequality in [[private_refinement]] gives $$\|\xi-J\xi J\|_1\le4\sqrt{v(1-v)}.$$ Taking marginals therefore gives $\|\xi_{FL}-\xi_{OL}\|_1\le4\sqrt v$. Tracing the reference and bit in the definition of $\delta$ gives $\|\xi_{OL}-u\otimes\xi_L\|_1\le\delta$. The triangle inequality proves the displayed bound for $D'$.

On the graph the two dephased blocks are $H/2$ and $SHS/2$. Hence $D'=\|H-u_Z\otimes H_L\|_1$. In the absence of a spectator the kernel of a rank $r$ density has uniform mass at least $1-r/N$. Testing the traceless difference on this kernel gives trace norm at least $2(1-r/N)$. This proves the last assertion.

Uses reset_model, private_refinement

## finite_exchange_model

definition

For each integer $d\ge131072$ put $m=\lfloor d/8192\rfloor$ and use [[exchange_graph]]. The equilibrium is $\omega=I/d$. Orthogonal sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$, respectively. Put $$x=m/d,\quad y=2x,\quad j=12x,\quad w=8x,$$ $$t_0=1-33x,\quad\alpha=1/16,\quad\lambda_F=15/16,$$ $$q=7/8,\quad e=1-q,\quad h=qw,\quad g=e+h.$$ Set $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z_0=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$.

For $a,b>0$ and $\varepsilon\in\{-1,1\}$ define $L(a,b,\varepsilon)$ by diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$. Set $$W=D_{q\omega_0}+L(h,g,1),$$ $$W_X=L(9/16,7/16,-1)\operatorname{Tr}_{\mathrm{tag}}.$$ The collision channel measures the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda_FD+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a fresh complete isometric dilation of these operations at every collision.

Uses reset_model, exchange_graph

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients from deadline zero through four are $0,0,\lambda_F,\lambda_F+\alpha q,1$. Every isolated deadline admits a classical optimal detector. There is a simultaneously optimal detector of peak coherent dimension at most $N=m^2$. This detector uses dimension $N$ only at the second cut on initial sector $A$.

**Proposed proof**

Attach the sector vectors $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map of trace multiplier $a+b$. All channel rules preserve trace. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The equation for $\theta_0$ cancels the stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded by $1/2,3\alpha/2,27/32,e/4+21/32$, respectively. Their supports are disjoint by sector. Since $1/8704\le x\le1/8192$, this proves $t_0\theta_0\succeq0.15\omega$. Its trace is $t_0$. Thus the balance defines a density and $K$ fixes the uniform density.

After $W$ or $W_X$ one further collision gives replacement on every input. It removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ by [[causal_envelope]]. Discard the purification of this failure immediately. Its output is supported on $P$, which resets at the next collision regardless of correlations. Testing output sector $Q$ on initial $A$ gives the upper bounds at each of the first three positive deadlines.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are replaced at one. Each schedule can be thinned to the proposed law by withholding scalar replacements, which remain stationary. Only the corresponding classical choices need be retained.

On $T_0$ write $F_i=K^{i-1}\theta_0-p_i'\omega$ for the proposed coefficients $p_i'$. The sector rules give $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ The inequalities $xs_0\preceq3\omega/4$ and $xu_P\preceq\omega/8$, together with the sector supports, give $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. Writing parentheses for sector mass, one has $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$. The first returning preparation therefore supplies $F_2$, and the next supplies $F_3$, since $0.15>1.001e$. A preparation partner realizes a positive subdensity by the transposed effect obtained by conjugating the subdensity with the inverse square root of the available density on its support. The preparations are block diagonal, so the returning sector can be recorded classically. Accept the complementary mass at each step. These calculations also prove the fourth collision identity on every initial sector.

For isolated classical attainment only the third collision on $A$ needs another construction. Choose uniformly a vector $v$ in an orthonormal basis of the graph range. In $X$ take the corresponding vector with an independent uniform tag basis vector and a random sign on its second bit coordinate, denoting it by $v_X$. The averaged density of $v_X$ is $u\otimes u_X$, since the sign dephases $R$. After tracing the tag, $E$ and $T$ give the same respective operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa_0=16\alpha\sqrt{hg}/\sqrt{63}$. The inequality $\kappa_0\le\lambda_Fj$ reduces after squaring to $(e+7x)/9\le144\lambda_F^2x$, valid for $x\ge1/8704$.

At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt{\kappa_0}v_X$ with equal signs. Its mean outer product is $\alpha R+\kappa_0u\otimes u_X$. Complete the remaining positive replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. The support isometry of [[causal_envelope]] therefore realizes the ensemble with only its classical description retained.

At three the terminal cross blocks cancel because $\kappa_0\sqrt{63}/16=\alpha\sqrt{hg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select that failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$. The remaining isolated deadlines use the replacement flag or certain success. Equality of the pooled Choi matrices proves the required statements on arbitrary reference extensions. Initial sector measurement removes all input cross blocks, so the sector policies combine to give the full stated operations.

Uses finite_exchange_model, exchange_graph, causal_envelope

## terminal_partial_recovery

lemma

Consider an ensemble of normalized graph components after an erasure, with graph density $H$ on $ZL$, lost system $L$, $U=u_Z\otimes H_L$ and $Z=F\otimes O$ as in [[exchange_graph]]. Suppose a collection of components of total probability $p_0$ satisfies $$\mathbb E[1_{\mathrm{collection}}\|\sqrt H\sqrt U\|_1]=o(1).$$ If a selected positive failure has zero $Q$ mass on each component, then its total $P$ mass from this collection is at most $g(p_0/2+o(1))$. The expectation is over the whole ensemble. The bound allows a different selection on each component.

**Proposed proof**

Identify the two graph factors. Put $M=(H_{FL}+H_{OL})/2$, where the single factor marginals are identified on the same space. Let $D_i$ be $M$ on graph factor $i$ and $L$, tensored with the uniform density on the other factor. Dephase the terminal output bit for the estimate and undo the exchange in its second block. After tracing the independent tag, the two terminal diagonal blocks for bit $i$ are $h(H+D_i)/4$ and $g(H+D_i)/4$. Their cross block is $\sqrt{hg}(H-D_i)/4$. These formulas follow by substituting the graph density into [[finite_exchange_model]].

A positive failure of zero $Q$ mass has zero cross block. Apply the row operator with entries $-\sqrt{g/h}(2X-I)$ and $I$ to the domination by the free terminal density. The selected $P$ block is unchanged. For each bit its trace divided by $g$ is therefore bounded by $$\|(I-X)\sqrt H\|_2^2+\|X\sqrt{D_i}\|_2^2$$ for every matrix $X$ on $ZL$.

Let $F$ be the positive spectral projection of $H-U$. Write $e_1=\operatorname{Tr}((I-F)H)$ and $e_2=\operatorname{Tr}(FU)$. Their sum is at most $\|\sqrt H\sqrt U\|_1$. For completeness, with $A=\sqrt H$ and $B=\sqrt U$, trace duality gives $$\|H-U\|_1\ge\operatorname{Tr}(|A-B|(A+B)).$$ This follows by testing with the sign of $A-B$ and expanding $A^2-B^2$. In an eigenbasis of $A-B$ the last trace is at least $\operatorname{Tr}(A-B)^2$, because $A,B$ are positive. Thus $1-\|H-U\|_1/2\le\operatorname{Tr}(AB)\le\|AB\|_1$, proving the assertion.

Let $L_i'$ be the partial trace of $F$ over the other graph factor divided by $m$, with the two resulting spaces identified. For $\delta>0$ take $P$ to be the spectral projection of $L_1'+L_2'$ above $\delta$, and let $P_i$ be its lift to factor $i$ and $L$. Put $A_0=\operatorname{Tr}(PM)$. The choice of projection gives $$\|F(I-P_i)\sqrt{D_i}\|_2^2\le\delta,$$ $$\operatorname{Tr}(P_{3-i}D_i)\le2e_2/\delta.$$ Indeed the first expression equals $\operatorname{Tr}((I-P)L_i'(I-P)M)$. The second is $\operatorname{Tr}(P(u\otimes H_L))$, bounded by the expectation of $(L_1'+L_2')/\delta$ in that density. This construction does not require the spectral projections to commute with the spectator marginal.

Use $X_i=F(I-P_i(I-P_{3-i})/2)$. Orthogonality of $F$ and $I-F$ gives $$\sum_i\|(I-X_i)\sqrt H\|_2^2\le2e_1+(1-A_0)/2.$$ Here $\sum_i\operatorname{Tr}(P_iH)=2A_0$. Expanding $X_i=F(I-P_i)+FP_i/2+FP_iP_{3-i}/2$ gives $$\|X_i\sqrt{D_i}\|_2\le\sqrt\delta+\sqrt{A_0}/2+\sqrt{2e_2/\delta}/2.$$ The sum of the two squared bounds is $A_0/2$ plus a term whose integral over the collection tends to zero. To justify this uniformly, let $r_0$ be the integrated fidelity on the collection and choose $\delta=\sqrt{r_0}+1/n$ along any sequence indexed by $n\to\infty$. Then $\delta\to0$ and $r_0/\delta\to0$. Cauchy–Schwarz bounds all integrated square root terms by the corresponding square roots of integrated quantities. Combining the two parts and integrating proves the stated bound.

Uses exchange_graph, finite_exchange_model, private_refinement

## survivor_observations

definition

In [[finite_exchange_model]] let $G_i$ be the unnormalized surviving reference and system density at cut $i$ on a normalized maximally entangled input between a reference $F$ and $A$. The reference observation criterion at tolerance $0<\epsilon\le10^{-12}$ is $$\|G_2-\alpha R\|_1\le\epsilon,$$ $$\|G_3-\alpha e u\otimes u_P\|_1\le\epsilon.$$ These observations include survival frequencies and reference correlations. Each observation terminates its tested run.

For the population criterion prepare $u_A$ independently of the detector. Choose privately whether to observe at two or three. Let $r_i(H)$ be the probability of survival through $i$ and detection in sector $H$ at that observation. Put $b=r_2(B)$, $o=r_2(B^\perp)$ and $z=r_3(P^\perp)$. Define $$W_{\mathrm{pop}}=r_3(P)-3b/32-10^4(o+z).$$ The assigned criterion is $W_{\mathrm{pop}}\ge1/512-10^{-6}$.

A terminal version uses the same preparation and one binary measurement at three with effects $(I\pm(P-Q))/2$, where sector symbols in operators denote projections. Write $\zeta=\pm1$ for the outcome, $t_i=\Pr(\tau>i)$ and $d_i=\mathbb E[\zeta 1_{\tau>i}]$ for $i=2,3$. Continue the system freely to this measurement after a third collision success. Define $$W_{\mathrm{end}}=(513d_3-511t_3)/2-3t_2/32$$ $$ {}-512(t_2-8d_2).$$ The terminal criterion is $W_{\mathrm{end}}\ge1/512-10^{-6}$. Neither population criterion imposes exact successful operations. The detector receives no information about the choice of observation before completing the relevant decisions.

Uses finite_exchange_model, finite_exchange_envelope

## partial_recovery_example

proposition

In the terminal graph problem of [[terminal_partial_recovery]] there are pure encodings with a lost subsystem for which the fidelity with the uniform product density tends to zero, yet a failure of zero $Q$ mass can select half the available $P$ mass. Thus vanishing fidelity on an individual component does not imply vanishing selectable terminal failure.

**Proposed proof**

Let $m$ tend to infinity through powers of two. Encode the basis $\lvert i j\rangle$ of the graph purification by the isometry $$\lvert i j\rangle\longmapsto(\lvert0,i\rangle\lvert j\rangle+\lvert1,j\rangle\lvert i\rangle)/\sqrt2.$$ Orthogonality of the two flag values and the basis vectors verifies the isometry. Lose the last register and keep the first register and flag. For the normalized graph purification let $A_i$ be the maximally entangled density on graph factor $i$ and the loss, tensored with the uniform density on the other factor. After tracing the accessible coordinates the graph and loss density is $H=(A_1+A_2)/2$. Its loss marginal is uniform. Its rank is at most $2m$, whereas the product comparison is uniform in dimension $m^3$. Cauchy–Schwarz on the eigenvalues gives fidelity at most $\sqrt{2}/m$.

In the notation of [[terminal_partial_recovery]], $H\succeq A_i/2$ and $D_i\succeq A_i/2$. For the second inequality the single factor marginal $M$ is the average of a maximally entangled density and the uniform product density on a factor and the loss. The terminal block expression is a sum of positive terms linear in $H$ and $D_i$ separately. Replacing both by $A_i/2$ gives a positive lower block with zero cross part and $P$ diagonal $gA_i/4$. Thus this $P$ diagonal alone is a selectable positive failure for bit $i$. Summing the two bits gives mass $g/2$. The independent uniform tag can be restored throughout. The accessible register and fresh emission purify the reference, system and lost subsystem, so [[causal_envelope]] implements the split on occupied support. This example concerns an individual pattern. It supplies no coding theorem for simultaneously favorable and adverse random masks.

Uses terminal_partial_recovery, causal_envelope

## population_budget

lemma

Under either population criterion of [[survivor_observations]], purify $u_A$ mathematically using $F$. Let $\mu$ be the second surviving mass inside $B$ orthogonal to the exchange graph. Let $s_P$ be the mass of third success on $P$ and $f_Q=r_3(Q)$. Then $$b>0.0608,\qquad\mu\le\lambda_Fy/2<0.000115,$$ $$s_P+510o+512f_Q<0.0000618.$$ The assigned population criterion gives the stronger inequality $$s_P+9999o+10^4z\le\alpha h+(g-3/32)\lambda_Fy+10^{-6}.$$ Both ideal scores equal $1/512$. The reference criterion implies both population criteria.

**Proposed proof**

The purification changes no probability of an event acting only on the detector and system. By [[private_refinement]] the second surviving density is dominated by the free second density $\alpha R+\lambda_Fu\otimes\omega$. Its $B$ mass is at most $\alpha+\lambda_Fy$. The graph has rank $N$ in a space of dimension $2N$, so the complementary mass is at most $\lambda_Fy/2$.

Free continuation of the sector $B$ has $P$ mass $gb$. The exterior sectors contribute at most $o$. Sector measurement in the channel removes all cross terms in this free continuation. Thus $r_3(P)+s_P\le gb+o$. Substitution into $W_{\mathrm{pop}}$ proves the stronger inequality and $(g-3/32)b\ge1/512-10^{-6}$.

For the terminal version the free contrast $P-Q$ on $B$ is $e=1/8$. Its largest expectation on the other initial sectors is $5x/(4t_0)$. Indeed the contrast vanishes on the outputs from $A,Y,Q,P$, equals $-1/8$ from $X$, and the balancing formula gives $5x/(4t_0)$ from $T_0$. Forgetting the third decision on second survivors yields this free continuation. Therefore $$d_2\le b/8+5xo/(4t_0).$$ The first term of $W_{\mathrm{end}}$ equals $r_3(P)-512f_Q$ minus $511/2$ times the surviving mass outside $P,Q$. Using $5120x/t_0<0.63$ gives $$W_{\mathrm{end}}\le(g-3/32)b-s_P-510o-512f_Q.$$ For either criterion $g-3/32\le1/32+7/8192$. This gives the stated lower bound on $b$. The upper budget follows from $b\le\alpha+\lambda_Fy$ and $$\alpha h+(g-3/32)\lambda_Fy+10^{-6}<0.0000618.$$

Under simultaneous optimality the second survivor is $\alpha R$ and the third survivor is $\alpha e u\otimes u_P$. In particular $d_2=\alpha/8$, so both ideal scores are $\alpha(e-3/32)=1/512$. Under the reference criterion each population differs from its ideal value by at most $\epsilon$. The terminal contrast at two is a norm one test on the free continuation of $G_2$, and the terminal contrast at three is a norm one test on $G_3$. Trace norm contractivity bounds each contrast error by $\epsilon$. The two score errors are respectively below $20002\epsilon$ and $5200\epsilon$, both smaller than $10^{-6}$.

Uses survivor_observations, private_refinement, finite_exchange_envelope

## carrier_erasure_model

definition

In [[finite_exchange_model]] a physical register consists of qubits. At each cut the decision whether $\tau=i$ is completed before that cut's register noise. On a live history the detector chooses its register length and encodes its retained memory. Conditional on the entire preceding information and the encoded survivor, independent carrier flags are drawn with probabilities $a,\nu,s$ for clean, erased and phase noisy, respectively, where $a+\nu+s=1$. Clean carriers undergo identity evolution. Erased carriers become inaccessible. A phase noisy carrier receives $\operatorname{diag}(1,-1)$ with independent probability $0<\eta<1/2$ and identity otherwise. The detector learns the flags privately after encoding. It does not learn the phase flips. Noise is independent between cuts. No quantum system bypasses the register noise. Arbitrary fresh encoding and conditioning on earlier flags are permitted.

A peak budget $n$ means at most $n$ physical carriers before noise on every live history, up to null events. Write $n_*$ for the least budget giving simultaneous exact optimality. Write $n_{\mathrm{obs}},n_{\mathrm{pop}},n_{\mathrm{end}}$ for the least budgets meeting the three respective criteria of [[survivor_observations]]. An impossible budget is infinity. Put $\ell=\log_2N$ and $k_0=\lceil\ell\rceil$. For a register of length $n$ at cut two write $c,l,f$ for its clean, erased and phase noisy counts, and $t$ for the hidden number of phase flips. The pure erasure model has $s=0$ and $a=1-\nu$.

An additional private noise report, when allowed, is generated freshly after encoding conditional on the complete preceding history, current flags and current phase string. Given these variables its distribution is independent of the encoded state and all other detector side information. A reliable count report is a deterministic function of the actual register flags and hidden flip count, possibly chosen using the preceding history.

Uses finite_exchange_model, survivor_observations

## register_padding

lemma

For converse bounds in [[carrier_erasure_model]] a variable length detector of peak budget $n$ can be simulated with exactly $n$ carriers at each live cut. For a converse permitting a reliable count report, it suffices to grant the simulator the total hidden flip count on all $n$ carriers. For a report with phase independent conditional support, padding preserves that support property.

**Proposed proof**

Retain the original length as classical information. Prepare each dummy carrier in the positive eigenstate of the bit exchange operator, independently of the encoded state. Ignore all dummy outputs when no report is required. Their flags and flips are independent of the original detector and encoding.

When the total count is granted, measure each phase noisy dummy in the bit exchange eigenbasis. A phase flip changes the positive eigenstate into the negative eigenstate. Thus the number of dummy flips is recovered exactly. Subtract it from the total count to reconstruct the actual count. The original flags and count determine the original reliable report. Erased dummies require no reconstruction because a carrier cannot be both erased and phase noisy. For a report having phase independent conditional support, generate its given kernel using only the actual positions and actual string. Conditional on the full preceding history and padded mask its support remains independent of the padded string.

These operations reproduce the original reduced instrument and its register bound. The padded counts now have a distribution independent of the preceding encoding, including its original length. Granting a full count is used only for the count report converse.

Uses carrier_erasure_model

## identifiable_erasure_code

lemma

Fix integers $n\ge k\ge1$ and the flag distribution in [[carrier_erasure_model]]. Let $J$ denote the number of erased carriers, so $J$ is binomial with parameters $n,\nu$. There is a deterministic encoding of $k$ qubits into $n$ qubits and a collection of bad masks identifiable from the flags alone, with probability $$\beta\le\mathbb E\min(1,2^{k+l-c}),$$ such that every other mask allows exact recovery against all erased coordinates and all possible phase strings on the noisy coordinates. For pure erasure the bound becomes $\mathbb E\min(1,2^{2J+k-n})$.

More generally, suppose a prescribed set of allowed phase strings $\mathcal A$ is specified for each mask. There is a random encoding with syndrome measurement and correction for which, conditional on any actual allowed error and its mask, the probability over the encoding of a competing allowed error is at most $$\min(1,2^{k-n+2l}|\mathcal A|).$$ All recoveries are valid on arbitrary reference extensions.

**Proposed proof**

Represent Pauli strings up to scalar phase by pairs of binary vectors of length $n$. The commutation sign is determined by the alternating bilinear form $$[(x,y),(x',y')]=x\cdot y'+y\cdot x'$$ over the two element field. Choose uniformly a totally isotropic subspace $S$ of dimension $n-k$. Such spaces exist by taking coordinate vectors of the first type. Choose commuting Hermitian representatives of a basis and take their simultaneous positive eigenspace. The product of the corresponding positive eigenprojections has trace $2^k$, since every nonempty product of the independent generators is a traceless Pauli. This defines the encoding space.

A nonzero binary vector belongs to $S^\perp$ with probability $(2^{n+k}-1)/(2^{2n}-1)\le2^{k-n}$. Indeed any nonzero vector can be paired with a vector of pairing one and the construction continued on the nondegenerate orthogonal complement. Maps between the resulting symplectic bases act transitively on nonzero vectors and preserve the distribution of $S$. Counting the nonzero vectors in the space $S^\perp$ of dimension $n+k$ proves the formula.

Fill erased positions locally with independent uniform qubits. On the encoded density this equals the uniform average over the $4^l$ Pauli strings supported on those positions, by expansion in the Pauli basis. The equality holds on every reference extension. The other possible errors are the specified phase strings. The simultaneous eigenvalues of the stabilizer generators give a syndrome. Two errors have equal syndrome exactly when their binary difference belongs to $S^\perp$. Distinct syndromes have orthogonal translated code spaces. Measuring the syndrome and undoing the unique candidate recovers the input whenever there is no competitor.

For the full error group on a mask there are $4^l2^f-1$ nonzero differences. Declare the mask bad when any of these belongs to $S^\perp$. The union bound and $n=c+l+f$ give a bad probability over encodings at most $\min(1,2^{k+l-c})$. Averaging over masks supplies a deterministic encoding for the specified distribution. On a good mask every possible error is corrected. For a restricted set of allowed phase strings, fixing the actual error leaves at most $4^l|\mathcal A|$ competing differences. The same union bound proves the second assertion. The syndrome and inverse Pauli construction acts identically on the encoded information, preserving entanglement with every reference.

Uses carrier_erasure_model

## erased_spectator

lemma

Refine second survivors before noise as in [[private_refinement]], project onto the actual sector $B$ and normalize the resulting ensemble by its total mass $b$. Keep the purification of the second register noise as an inaccessible spectator $L$. Conditional on a pure encoded component and noise labels, define $\delta,D',v$ from [[exchange_graph]] after tracing the accessible apparatus. Expectations below use the normalized $B$ ensemble. Under either population criterion, $$2\sqrt{\mathbb E\delta^2}<0.466,\qquad4\sqrt{\mathbb E v}<0.175.$$ In particular $\sqrt{\mathbb E(D')^2}<0.641$. For any event of probability $p>0$ determined by padded flags and hidden flip count, $$\mathbb E[D'\mid\mathrm{event}]<0.466/\sqrt p+0.175.$$ These conclusions hold also after resolving the flip count and purifying its conditional noise.

Under the reference criterion one has $\sqrt{\mathbb E(D')^2}<0.34$. For exact simultaneous optimality $v=0$ almost surely and $\mathbb E(D')^2\le16h/g$. Noiseless storage is included by taking a trivial spectator.

**Proposed proof**

Tracing all register outputs preserves the reference and system marginal. The projected sector mass and graph leakage can therefore be computed before noise. By [[register_padding]] the padded noise labels are independent of the preceding encoding. Each conditional noise channel, including a channel obtained by resolving the flip count, admits a separate pure dilation. The environment is inaccessible during the third decision.

On a normalized $B$ component let $s',f'$ be the selected third successful $P$ mass and failed $Q$ mass. By [[finite_exchange_model]] the free terminal cross norm is $\sqrt{hg}\delta/2$, and the free masses on $Q,P$ are $h,g$. The successful and failed cross blocks sum to the free block. By [[private_refinement]] their norms sum to at most $\sqrt{hs'}+\sqrt{gf'}$. Thus $$\delta\le2(\sqrt{s'/g}+\sqrt{f'/h}).$$ This argument retains the spectator on the reference side. The actual detector can combine all accessible coordinates.

Removing the exterior sector costs at most $\sqrt o$ in each selected amplitude by [[private_refinement]]. Hence $$\sqrt{b\mathbb E s'}\le\sqrt{s_P}+\sqrt o,$$ $$\sqrt{b\mathbb E f'}\le\sqrt{f_Q}+\sqrt o.$$ Taking the triangle inequality in square mean and using [[population_budget]] gives $$2\sqrt{\mathbb E\delta^2}\le4\sqrt{0.0000618 C_0/b},$$ where $$C_0=1/g+1/(512h)$$ $$ {}+(g^{-1/2}+h^{-1/2})^2/510.$$ Since $7/8704\le h\le7/8192$ and $g=1/8+h$, one has $C_0<13.28$. The first bound follows from $b>0.0608$. The second follows from $\mathbb E v=\mu/b$ and [[population_budget]]. The estimate for $D'$ now follows from [[exchange_graph]] and the triangle inequality in square mean.

Conditional on the stated event, Cauchy–Schwarz bounds twice the mean of $\delta$ by $0.466/\sqrt p$. The mean complementary graph mass is unchanged because the event is independent of each pre-noise component and conditional noise acts only on its register. Thus the leakage term is bounded by $0.175$ without a factor $p^{-1/2}$.

For the reference criterion, $b\ge\alpha-\epsilon$, $o\le\epsilon$ and $\mu\le\epsilon$. The unprojected third success is the free continuation of $G_2$ minus $G_3$. Its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$ by trace norm contractivity and [[finite_exchange_envelope]]. Consequently $s_P\le\alpha h+2\epsilon$ and $f_Q\le\epsilon$. The same calculation gives $$\sqrt{\mathbb E(D')^2}\le\frac4{\sqrt b}\left(\frac{\sqrt{\alpha h+2\epsilon}+\sqrt\epsilon}{\sqrt g}+\frac{2\sqrt\epsilon}{\sqrt h}+\sqrt\epsilon\right).$$ The parameter bounds and $\epsilon\le10^{-12}$ make this less than $0.34$. At exact optimality the sector and graph projections lose zero mass, $\mathbb E s'=h$ and $\mathbb E f'=0$. The exact bound follows by squaring. All probability budgets have been imposed only after integration over private refinements.

Uses carrier_erasure_model, register_padding, exchange_graph, private_refinement, population_budget, finite_exchange_envelope

## pooled_erasure_attainment

proposition

In [[carrier_erasure_model]] suppose a coding procedure for the graph purification at cut two has an identifiable rejection event of probability $\beta$ independent of the encoded information. Assume that on acceptance it restores the purification exactly, and that after tracing the register each event leaves the reference and system marginal unchanged up to its probability. If $\beta\le h/g$, simultaneous exact attainment is possible. In particular, $n\ge k_0$ and $$\mathbb E\min(1,2^{k_0+l-c})\le h/g$$ suffice. All isolated optimal deadlines remain attainable with classical storage for every noise parameter.

**Proposed proof**

Use the simultaneous policy of [[finite_exchange_envelope]], embedding the $N$ dimensional purification of $V$ into $k_0$ logical qubits. This is its only cut requiring quantum storage. Encode the purification and perform the procedure after the private noise flags become available.

On rejection accept the entire surviving graph branch at collision three. On acceptance the free continuation of the restored graph operation has output $q\omega+eu_P$, with reference unchanged and decoupled. Its available coefficient of $u_P$ is $g=e+h$. The condition $\beta\le h/g$ gives $e/(1-\beta)\le g$. Select $eu_P/(1-\beta)$ as failure on each accepted branch by the support isometry of [[causal_envelope]]. The complement succeeds. Since rejection leaves the reference and system marginal unchanged up to its probability, pooling the two events gives failure exactly $eu_P$ and success exactly $q\omega$ per unit graph operation. The terminal failure is supported on $P$ and succeeds at four with no coherent storage.

The full mask procedure of [[identifiable_erasure_code]] meets the assumptions, since flags are independent of the encoded state. More generally, when an identifiable event is determined by the Pauli errors and syndrome outcomes, each definite Pauli error has a deterministic syndrome on the entire code. The event then preserves the external marginal up to its probability by the Pauli mixture representation. Other initial sectors use the classical policies of [[finite_exchange_envelope]]. The isolated policies use no charged quantum carriers. This proves exact pooled certification even though some rejected private branches cannot themselves provide a reset at three.

Uses carrier_erasure_model, identifiable_erasure_code, finite_exchange_envelope, causal_envelope

## stable_quadratic_peak

theorem

In [[finite_exchange_model]], either population criterion of [[survivor_observations]] forces a noiseless detector to retain dimension greater than $N/2$ at cut two with probability greater than $1/32$ on input $u_A$. This holds also under the reference criterion and under simultaneous exact optimality. Consequently the worst case peak coherent dimension for simultaneous exact certification has order $d^2$ for all sufficiently large $d$, even among unital channels reaching equilibrium after four collisions with classical isolated optima and a fixed third success increment $7/128$.

**Proposed proof**

Use [[erased_spectator]] with a trivial spectator. A pure refined second survivor of width at most $N/2$ has reference and system density of rank at most $N/2$ after projection onto $B$. Dephasing its bit gives rank at most $N$. The uniform comparison density acts on a space of dimension $2N$. Testing the kernel of the dephased density gives $D'\ge1$. Thus the normalized $B$ fraction of histories of width at most $N/2$ is below $0.641^2$. The actual probability of larger width is at least their projected mass, which exceeds $$0.0608(1-0.641^2)>1/32.$$ The reference criterion implies the population criterion by [[population_budget]]. Simultaneous exact attainment has the ideal score. Private record probabilities agree on the entangled purification and its input marginal $u_A$.

The finite channel and classical isolated policies are supplied by [[finite_exchange_envelope]]. Its third increment is $\alpha q=7/128$. Since $m\ge d/8704$, the lower bound is quadratic. The upper order follows from [[causal_envelope]]. In qubits the leading term is $2\log_2d$. The test uses population probabilities together with the known system dynamics. Scalar stopping probabilities alone can be generated by independent classical randomization and do not imply this conclusion.

Uses erased_spectator, population_budget, finite_exchange_envelope, causal_envelope

## complementary_loss_test

lemma

For a normalized pure state on $Z'\otimes A_1\otimes A_2\otimes C_0$, with $\dim Z'=M$ and $\dim C_0=D_0$, put $$d_i=\|\rho_{Z'A_i}-u_{Z'}\otimes\rho_{A_i}\|_1.$$ Then $d_1+d_2\ge2-4D_0/M$. In particular, for a pure encoded $B$ component of [[erased_spectator]] and a uniform erased subset of size $l$ among $c+l$ carriers, $$\mathbb E D'\ge1-2^{1+(c-l)_+}/N,$$ where $x_+=\max(x,0)$. The same bound with $(c-l)_+$ replaced by zero holds for independent losses of probability at least $1/2$.

**Proposed proof**

Apply [[spectral_column_test]] with the two true marginals as the positive matrices. A projection distinguishes equal trace densities by at most half their trace norm difference. The sum of the actual expectations is at least one and the sum of the product expectations is at most $2D_0/M$. This gives the first assertion.

For the encoded component purify bit dephasing by copying the bit coherently to a fresh qubit and retaining that qubit in the common system $C_0$. The tested space is now $Z'=FB$ of dimension $2N$. Tracing the copied bit gives exactly the dephased density in $D'$.

When $c\ge l$, couple two uniform erased sets of size $l$ by choosing them disjointly. The common system, including the copied bit, has dimension $2^{1+c-l}$. Both erased sets have the required uniform distribution. Average the first assertion. When $c<l$, couple two uniform erased sets whose union is all carriers. Assign their intersection to either set to obtain disjoint subsets covering the carriers. Apply the first assertion with the copied bit as the only common system. Tracing excess lost coordinates decreases trace distance and preserves the corresponding product comparison. Each full lost marginal therefore has at least the distance of its assigned subset.

For independent losses of probability $p\ge1/2$, use independent uniform random variables at each site. Put the site in the first erased set if its variable is at most $p$ and in the second if it is at least $1-p$. Each set has the correct independent law and their union is all sites. The same partition argument applies.

Uses spectral_column_test, erased_spectator

## phase_coding_bound

proposition

For a phase string $z$ of weight $t$ on the $f$ noisy carriers, write $\pi_f(z)=\eta^t(1-\eta)^{f-t}$ and put $$I_n=n-2l+\log_2\pi_f(z).$$ In [[carrier_erasure_model]], for $n\ge k_0$ and $b_0>0$ there is a deterministic encoding and decoding procedure whose probability of incorrect or rejected recovery is at most $$\beta_{b_0}=\Pr(I_n<k_0+b_0)+2^{-b_0}.$$ Without additional reports the resulting detector has zero second reference observation error and third error at most $2\alpha\beta_{b_0}$. If an additional noiseless private bit reports whether $I_n\ge k_0+b_0$, then $\beta_{b_0}\le h/g$ suffices for simultaneous exact optimality.

**Proposed proof**

For each mask use the allowed phase set $\mathcal A=\{z\mid I_n\ge k_0+b_0\}$. Each element has conditional probability at least $2^{k_0+b_0-n+2l}$, so $$|\mathcal A|\le2^{n-2l-k_0-b_0}.$$ Apply the restricted syndrome estimate of [[identifiable_erasure_code]]. Conditional on an allowed actual error, the mean probability of a competitor is at most $2^{-b_0}$. Reject when there is no unique allowed candidate and undo a unique candidate otherwise. Averaging over masks and errors supplies a deterministic code with total probability of an error outside the allowed set or a competitor at most $\beta_{b_0}$.

Without the private bit the detector may incorrectly decode an error outside the allowed set. Use the recovered register for the ideal third decision whenever a correction is produced and any physical third decision on rejection. The second survivor is unchanged. On every correctly decoded component the third operation is ideal. The difference between two subnormalized positive outputs of trace at most one has trace norm at most two. Multiplying by the graph coefficient $\alpha$ and summing over exceptional components proves the observation bound. All remaining survivors can be stopped at four for this observation experiment.

With the private bit reject every error outside the allowed set. On an affirmative bit reject also every ambiguous syndrome. Every accepted correction is now exact. The bit depends only on the flags and hidden flip count. The Pauli representation implies that all event probabilities are independent of the encoded information and that their external marginals are preserved up to their probabilities. The rejection probability is at most $\beta_{b_0}$. Apply [[pooled_erasure_attainment]].

Uses identifiable_erasure_code, pooled_erasure_attainment, survivor_observations

## exact_phase_support

lemma

In [[carrier_erasure_model]] any simultaneously optimal exact detector satisfies $$\Pr(c-l\le\ell-6)<0.13.$$ This bound is uniform over $0<\eta<1/2$. It holds also with a finite valued additional report generated freshly as specified in [[carrier_erasure_model]], provided that for each fixed complete preceding history and flag mask the report has the same conditional support for every possible phase string.

**Proposed proof**

Use [[register_padding]] for variable lengths. The exact second survivor on the specified test is $\alpha R$, so every positive refinement lies on the graph. Condition on a pure encoded refinement and a flag mask. The third public failure has zero $Q$ mass. Positivity forces zero failure on $Q$ for almost every refinement and each report and phase string having positive conditional probability. Freshness and the support assumption imply that every possible phase string must be accommodated at each available report value.

Let $M$ be the third success effect on the accessible apparatus, including the fresh emission, with any earlier processing after the noise pulled back into this effect. Slice the free $Q$ amplitude over the reference, system and lost carriers. Zero failure means that $M$ acts as identity on every resulting detector vector for every supported phase string. These vector families are phase translates of the family before the flips. Their span is invariant under the entire diagonal phase group on the noisy coordinates. Its orthogonal projection $P_0$ satisfies $P_0\preceq M$. Fourier inversion over the group isolates every noisy computational coordinate. Thus $P_0$ is block diagonal in those coordinates.

Replacing $M$ by $P_0$ preserves zero $Q$ failure and cannot increase successful $P$ mass. Its expectations are unchanged by replacing the hidden flips with complete dephasing. The forced span is identical for all available report values. The auxiliary projection can therefore be chosen independently of the report. This replacement is a mathematical lower bound on mandatory success. It need not be carried out by the detector on its hidden mathematical refinements.

Resolve the completely dephased coordinates in their computational basis before sampling the remaining conditional erased subset. This gives pure graph and carrier components on $c+l$ carriers. The resolution depends only on the encoded component and noisy positions. Conditional on these positions and counts, erasures remain uniform. The projected success test can depend on the erased subset. Its mean successful $P$ mass is at most $h$ per unit graph mass and its $Q$ failure is zero. The cross estimate of [[erased_spectator]] gives $\mathbb E(D')^2\le16h/g$ for this auxiliary ensemble.

On $c-l\le\ell-6$ the common dimension factor in [[complementary_loss_test]] is at most $N/64$, since $\ell\ge8$. The conditional mean distance is at least $31/32$. Hence $$\Pr(c-l\le\ell-6)\le(16h/g)(32/31)^2<0.13.$$

The conditional formulation of the report hypothesis is necessary. For example, if the detector holds an independent fair bit and a report transmits its binary sum with a hidden error indicator, the report alone has full support for either error value. Jointly with the retained bit it reveals the indicator exactly. Conditional on that preceding information the supports differ. Such a report is excluded by the stated hypothesis.

Uses carrier_erasure_model, register_padding, erased_spectator, complementary_loss_test

## phase_environment_test

lemma

In [[carrier_erasure_model]] condition on the phase noisy positions, the counts $c,l,f$ and the hidden flip count $t$. Put $L_t=\binom ft$ and $$T_n=(c-l)_++f-\log_2L_t.$$ For every normalized pure encoded $B$ component, purify bit dephasing and retain the erased carriers and the conditional phase environment as inaccessible spectators as in [[erased_spectator]]. For every $\lambda>0$, averaging over the remaining uniform erased subset gives $$\mathbb E D'\ge\frac1{1+\lambda}-\frac{2^{1+T_n}}{N\lambda}.$$ If $a\le\nu$, one may instead condition only on the noisy positions and flip count, replacing $T_n$ by $\widehat T_n=f-\log_2L_t$. Every detector satisfying either population criterion obeys $$\Pr(T_n\le\ell-18)<0.35.$$ The same conclusion holds with $\widehat T_n$ when $a\le\nu$. Under the reference criterion the constants $0.35$ can be replaced by $0.13$. These conclusions permit a reliable report determined by the actual flags and flip count.

**Proposed proof**

By [[register_padding]] grant the full padded count. Couple two uniform erased sets among the nonphase carriers as in [[complementary_loss_test]]. If they overlap, retain only their assigned disjoint subsets $A_1,A_2$ as lost systems. Tracing excess lost coordinates decreases the distance. Purify bit dephasing by adding its copied bit to the common system. Then $M=2N$ is the tested dimension and $D_0=2^{1+(c-l)_+}$ is the common dimension.

Given the flip count, the error strings are uniform on the strings of weight $t$. For each computational coordinate $x$ of the $f$ noisy carriers a purification appends the unit vector $$\phi_x=L_t^{-1/2}\sum_{|z|=t}(-1)^{x\cdot z}\lvert z\rangle.$$ The binary scalar product is taken modulo two. Put $F_x=\phi_x\phi_x^*$. Orthogonality of binary characters gives $$\sum_xF_x=2^fI/L_t.$$ Write the initial pure vector as $\sum_xv_x\otimes\lvert x\rangle$, where $v_x$ is on $Z'A_1A_2C_0$. The marginal on $Z'A_i$ and the phase environment is $$\rho_i=\sum_x\rho^{v_x}_{Z'A_i}\otimes F_x.$$ Put $\sigma_i=\operatorname{Tr}_{Z'}\rho_i$ and define the positive compression $\sigma_i^x=(I\otimes\phi_x^*)\sigma_i(I\otimes\phi_x)$.

Apply [[spectral_column_test]] at each $x$ with $v_x$ and the two compressed matrices. Let $P_{ix}$ be its projections. Put $$A_i'=\sum_xP_{ix}\otimes F_x,\qquad B_i'=A_i'(A_i'+\lambda I)^{-1}.$$ These finite matrices satisfy $0\preceq B_i'\preceq I$. Since $A_i'\succeq P_{ix}\otimes F_x$, inverse order gives $$B_i'\succeq(P_{ix}\otimes F_x)/(1+\lambda).$$ Indeed the function $A\mapsto I-\lambda(A+\lambda I)^{-1}$ preserves positive order. Summing expectations separately on the positive summands of $\rho_i$ shows that the two actual expectations sum to at least $1/(1+\lambda)$.

For the product densities use $B_i'\preceq A_i'/\lambda$. The other inequality of [[spectral_column_test]] gives $$\operatorname{Tr}(B_i'(u_{Z'}\otimes\sigma_i))\le\frac{D_0}{M\lambda}\sum_x\operatorname{Tr}(\sigma_{3-i}^x).$$ The character identity makes the sum $2^f/L_t$. Each product expectation is at most $2^{T_n}/(N\lambda)$. Effect discrimination bounds half the trace distance from below by the difference in expectations. Add the two inequalities and average over the coupling. This proves the first assertion. The bounded effects $B_i'$ accommodate the nonorthogonality of the phase environment vectors.

If $a\le\nu$, conditional on the noisy positions the remaining losses are independent with probability at least one half whenever there are nonphase positions. Couple their masks to cover all such positions as in [[complementary_loss_test]]. When there are none, the same partition has two empty sets. The only common coordinate is the copied bit. The preceding proof now gives the bound with $\widehat T_n$. This coupling allows the counts of clean and erased coordinates to differ between the two masks.

On either stated adverse event choose $\lambda=2^{-8}$. The conditional mean lower bound exceeds $0.994$. If its probability is $p>0$, [[erased_spectator]] yields $$0.994<0.466/\sqrt p+0.175.$$ In particular $p<0.35$. For the reference criterion square mean instead gives $p<0.34^2/0.994^2<0.13$. Granting the padded count permits reconstruction of any actual count report. The proof has conditioned on all the information in that grant before constructing the conditional phase environment.

Uses register_padding, spectral_column_test, complementary_loss_test, erased_spectator

## revealed_dephasing_obstruction

proposition

Without an additional phase report, no finite budget in [[carrier_erasure_model]] can meet any of the three observation criteria if $$\nu\ge a+s(1-2\eta).$$

**Proposed proof**

A phase channel with flip probability $\eta$ equals the mixture of identity with weight $1-2\eta$ and complete computational dephasing with weight $2\eta$. Extend the physical description by revealing this mixture choice privately. A detector can ignore the extra information, so impossibility with this grant suffices. Resolve the completely dephased coordinates mathematically in their computational bases. Conditional on their positions, the remaining carriers are identities or erasures with independent erasure probability $\nu/(1-2s\eta)$. The denominator is positive because $\eta<1/2$. The hypothesis makes this probability at least one half.

The computational resolutions depend on the encoded state and the dephased positions. They are independent of the remaining loss masks conditional on those positions. Apply the covering coupling of [[complementary_loss_test]] to each resulting pure component, including the copied bit. The mean lower bound on $D'$ is $1-2/N$. Summing over all resolutions preserves the population budgets and the mean complementary graph mass. The unconditional bound of [[erased_spectator]] gives mean $D'<0.641$, contradicting $N\ge256$. The reference criterion implies the population criterion. This argument uses the phase channel as a mixture and makes no assertion for an additional report about its original hidden phase string.

Uses carrier_erasure_model, complementary_loss_test, erased_spectator, population_budget

## erasure_tail_converse

theorem

In the pure erasure model of [[carrier_erasure_model]], let $J$ have the binomial distribution with parameters $n,\nu$. Every finite budget meeting either population criterion satisfies $$\Pr(2J\ge n-\ell+6)<0.35.$$ Under the reference criterion or simultaneous exact optimality the upper bound is $0.13$. Hence all four budgets are infinite for $\nu\ge1/2$. In the general model simultaneous exact optimality is impossible with any finite register whenever $a\le\nu$.

**Proposed proof**

For pure erasure condition on the loss count. On the displayed event [[complementary_loss_test]] gives conditional mean distance at least $31/32$. If the event has probability $p>0$, [[erased_spectator]] gives $$31/32<0.466/\sqrt p+0.175.$$ Thus $p<0.35$. For the reference criterion the square mean bound gives $p\le0.34^2(32/31)^2<0.13$. Exact optimality implies the reference criterion. Since $\ell\ge8$, the event includes $2J\ge n$. At $\nu=1/2$ this latter event has probability at least half by symmetry. For larger $\nu$ a coupling by independent uniform random variables shows that the probability cannot decrease.

For the exact assertion with concealed phases, condition on the number of nonphase carriers. If this number is zero then $c=l=0$. Otherwise the conditional clean probability is $a/(a+\nu)\le1/2$. Binomial symmetry and monotonicity give $\Pr(c\le l)\ge1/2$. This contradicts [[exact_phase_support]] for every finite $n$.

Uses carrier_erasure_model, erased_spectator, complementary_loss_test, exact_phase_support

## carrier_reliability_law

theorem

In the pure erasure model of [[carrier_erasure_model]] put $c_\nu=1-2\nu$ and $V_\nu=\nu(1-\nu)$. Let $d\to\infty$. For any one of $n_*,n_{\mathrm{obs}},n_{\mathrm{pop}},n_{\mathrm{end}}$, denoted by $n_\circ$, uniformly along sequences with $0<\nu<1/2$ and $\nu\ell\to\infty$, one has $$n_\circ=\frac{\ell}{c_\nu}+\Theta\left(\frac{\sqrt{V_\nu\ell}}{c_\nu^{3/2}}+\frac{V_\nu}{c_\nu^2}\right).$$ The two sided order constants can be chosen absolute. If $\nu\ell$ stays bounded, then $n_\circ=\ell+O(1)$, with the additive constant allowed to depend on that bound. For $\nu\ge1/2$ all four budgets are infinite. The numerical coefficient of the fluctuation correction is not determined.

**Proposed proof**

The impossibility statement is [[erasure_tail_converse]]. For the upper bound let $J$ be binomial with parameters $n,\nu$. Suppose $$nc_\nu\ge\ell+16+64\sqrt{nV_\nu}.$$ Then $n\ge k_0$. Outside the event $J-n\nu>32\sqrt{nV_\nu}$ one has $2J+k_0-n\le-15$. Chebyshev's inequality bounds the event by $1/1024$ for positive variance. At zero variance it is empty. Therefore $$\mathbb E\min(1,2^{2J+k_0-n})\le1/1024+2^{-15}.$$ This is less than $h/g$ throughout the specified dimension range. Apply [[pooled_erasure_attainment]]. Exact optimality meets the other three criteria by [[population_budget]].

Put $A=\ell+16$, $c=c_\nu$ and $V=V_\nu$. The positive root of the sufficient inequality in $\sqrt n$ is $$\frac{64\sqrt V+\sqrt{4096V+4cA}}{2c}.$$ Rounding its square upward gives a sufficient integer. The inequality $\sqrt{s+t}\le\sqrt s+\sqrt t$ bounds the result by $$\ell/c+O(1/c+\sqrt{V\ell}/c^{3/2}+V/c^2).$$ When $\nu\ell\to\infty$, the term $1/c$ is absorbed by the square root term. When $\nu\ell$ is bounded, $c\to1$ and the upper bound is $\ell+O(1)$.

For necessity [[erasure_tail_converse]] gives $n>\ell-6$. Otherwise its event has probability one. Thus $nV_\nu\to\infty$ in the divergent regime. If $nc_\nu-\ell\le\sqrt{nV_\nu}/2$ along a subsequence, the standardized lower endpoint of the necessary upper tail event is at most $1/4+3/\sqrt{nV_\nu}$. By [[normal_tail_estimate]] its limiting lower probability exceeds $0.39$, contradicting the bound $0.35$. The argument applies to every sequence in the stated regime.

Write $D_0=nc_\nu-\ell$. Eventually $D_0\ge\sqrt{nV_\nu}/2$. Thus $n\ge\ell/c_\nu$ and $D_0\ge\sqrt{V_\nu\ell/c_\nu}/2$. Also $4D_0^2\ge V_\nu(\ell+D_0)/c_\nu$ implies $D_0\ge V_\nu/(4c_\nu)$. The maximum of these two lower bounds is at least half their sum. Division by $c_\nu$ proves the lower order with absolute constants. In the bounded regime $n>\ell-6$ suffices for the stated additive lower bound.

Uses erasure_tail_converse, pooled_erasure_attainment, population_budget, normal_tail_estimate, carrier_erasure_model

## hidden_phase_law

theorem

In [[carrier_erasure_model]] suppose $s>0$ and fix $a,\nu,s,\eta$ and the positive reference tolerance in [[survivor_observations]]. Define binary entropy in bits by $$H_2(\eta)=-\eta\log_2\eta-(1-\eta)\log_2(1-\eta).$$ Put $$C_{\mathrm{ex}}=a-\nu,\qquad C_{\mathrm{obs}}=a-\nu+s(1-H_2(\eta)).$$ As $d\to\infty$, if $a>\nu$ the minimum exact budget satisfies $$n_*=\ell/C_{\mathrm{ex}}+\Theta(\sqrt\ell).$$ If $a\le\nu$ it is infinite. The exact estimates are uniform in the magnitude of the positive concealed flip probability. If $a\ge\nu$, each of $n_{\mathrm{obs}},n_{\mathrm{pop}},n_{\mathrm{end}}$, denoted by $n_\circ$, satisfies $$n_\circ=\ell/C_{\mathrm{obs}}+\Theta(\sqrt\ell).$$ Both fluctuation orders have strictly positive lower constants. The last constants may depend on the fixed noise parameters and tolerance. No fluctuation coefficient is asserted.

**Proposed proof**

For exact certification with $a>\nu$, the count $W_n=c-l$ is a sum of independent scores $1,-1,0$ with probabilities $a,\nu,s$. Its mean is $nC_{\mathrm{ex}}$ and its variance is $nV$, where $V=a+\nu-(a-\nu)^2>0$. By [[exact_phase_support]] one must have $n>\ell-6$. If $nC_{\mathrm{ex}}-\ell\le\sqrt{nV}/4$ along a subsequence, the standardized lower tail $W_n\le\ell-6$ has limiting lower probability exceeding $0.39$ by [[normal_tail_estimate]]. This contradicts the necessary bound. Hence the excess budget is bounded below by a positive multiple of $\sqrt\ell$.

For the upper bound choose $n$ to be the ceiling of $\ell/C_{\mathrm{ex}}+A\sqrt\ell$ with a sufficiently large fixed $A$. With $b_n=n^{1/4}$ one has $$\mathbb E\min(1,2^{k_0-W_n})\le\Pr(W_n<k_0+b_n)+2^{-b_n}.$$ Chebyshev's inequality makes this smaller than $h/g$ for sufficiently large $A$ and all sufficiently large $d$. Apply [[pooled_erasure_attainment]]. Both arguments use only the support of the phase distribution, so their constants are independent of $\eta$. For $a\le\nu$ apply [[erasure_tail_converse]].

For the observation problems the score $I_n$ of [[phase_coding_bound]] sums independent carrier scores. They are $1$ on clean carriers, $-1$ on erased carriers, $1+\log_2(1-\eta)$ on noisy carriers without a flip and $1+\log_2\eta$ on noisy carriers with a flip. Its mean is $nC_{\mathrm{obs}}$ and its variance is $nV_I$ with $V_I>0$, since $s>0$ and $0<\eta<1/2$. For $a\ge\nu$ the mean rate is positive. Choose $n$ to be the ceiling of $\ell/C_{\mathrm{obs}}+A\sqrt\ell$. With $b_0=n^{1/4}$, Chebyshev's inequality in [[phase_coding_bound]] gives $2\alpha\beta_{b_0}\le\epsilon$ for sufficiently large fixed $A$ and then sufficiently large $d$. By [[population_budget]] this also meets both population criteria.

For necessity put $U_n=-\log_2\Pr(t\mid f)$. The identity $\Pr(t\mid f)=\binom ft\pi_f(z)$ gives $$T_n=I_n+(l-c)_++U_n.$$ For every $b_0>0$ the conditional distribution of $t$ has at most $n+1$ values, whence $$\Pr(U_n>b_0)\le(n+1)2^{-b_0}.$$ In particular $U_n/\sqrt n\to0$ in probability. Since $T_n\le n$, [[phase_environment_test]] implies $n>\ell-18$.

If $a>\nu$, the probability that $l>c$ tends to zero by Chebyshev's inequality. Consequently $(T_n-I_n)/\sqrt n\to0$ in probability. If $nC_{\mathrm{obs}}-\ell\le\sqrt{nV_I}/4$ along a subsequence, restrict $U_n$ to at most $n^{1/4}$ and $l$ to at most $c$. The normal limit at the resulting displaced endpoint gives a limiting lower probability exceeding $0.39$ for $T_n\le\ell-18$. This contradicts [[phase_environment_test]].

At equality $a=\nu$ put $Y_n=f+\log_2\pi_f(z)$. It sums independent scores, zero off the noisy positions and equal to the two noisy scores on them. Its mean is $nC_{\mathrm{obs}}$ and its variance is $nV_Y$ with $V_Y>0$. The covering coupling in [[phase_environment_test]] gives $\widehat T_n=Y_n+U_n$ and the same necessary probability bound $0.35$. If $nC_{\mathrm{obs}}-\ell\le\sqrt{nV_Y}/4$ along a subsequence, the normal limit and the preceding surprisal estimate again give a limiting lower probability exceeding $0.39$. This proves the positive fluctuation lower bound also at equality. In both cases the required positive multiple of $\sqrt n$ in the score excess gives a positive multiple of $\sqrt\ell$ in the budget excess. No positive drift approximation has been used at zero drift.

Uses carrier_erasure_model, survivor_observations, exact_phase_support, phase_environment_test, erasure_tail_converse, pooled_erasure_attainment, phase_coding_bound, population_budget, normal_tail_estimate

## private_noise_bit

theorem

Under the hypotheses of [[hidden_phase_law]] with $a\ge\nu$, allow a noiseless private bit after each encoding. The bit may be a deterministic function of that cut's actual flags and hidden flip count, chosen using preceding information. Let $n_{\mathrm{bit}}$ be the minimum peak budget for simultaneous exact optimality. Then $$n_{\mathrm{bit}}=\ell/C_{\mathrm{obs}}+\Theta(\sqrt\ell).$$ It suffices to use the bit at cut two. If instead any such bit is independently corrupted with probability strictly between zero and one at every finite dimension, the exact budget obeys the unassisted exact conclusion of [[hidden_phase_law]]. In particular at $a=\nu=0$ even corruption probability $\exp(-d)$ precludes every finite exact budget.

**Proposed proof**

For attainment use $b_0=n^{1/4}$ and report whether $I_n\ge k_0+b_0$. This is a function of the flags and flip count alone. Choose $n$ to be the ceiling of $\ell/C_{\mathrm{obs}}+A\sqrt\ell$. The mean and variance calculation in [[hidden_phase_law]] and Chebyshev's inequality make $\beta_{b_0}\le h/g$ for sufficiently large $A$ and $d$. The reliable report construction of [[phase_coding_bound]] and the positive split of [[pooled_erasure_attainment]] give exact public operations.

For necessity an exact detector also meets all three observation criteria. By [[register_padding]] the full padded count suffices to simulate the reliable report at every actual register length. The converse of [[phase_environment_test]] grants this count. The observation lower bound proof of [[hidden_phase_law]] therefore gives the same positive fluctuation order for $n_{\mathrm{bit}}$.

With independent corruption probability strictly between zero and one, both received values have positive conditional probability for every phase string at every preceding history and mask. This remains true after padding. The support hypothesis of [[exact_phase_support]] applies independently of the size of the corruption probability. Its converse and the exact lower bound in [[hidden_phase_law]] apply unchanged. Ignoring the corrupted bit gives the corresponding unassisted upper bound when $a>\nu$. For $a\le\nu$ the contradiction in [[erasure_tail_converse]] applies. This includes $a=\nu=0$.

Uses hidden_phase_law, register_padding, phase_coding_bound, pooled_erasure_attainment, phase_environment_test, exact_phase_support, erasure_tail_converse

## exact_fluctuation_bracket

theorem

Fix $0<\nu<a$ in [[carrier_erasure_model]], with $s\ge0$ and no reliable phase report. Put $C_*=a-\nu$, $V_*=a+\nu-C_*^2$ and $\theta=7/1031$. Every sequence of simultaneously optimal exact detectors with peak budgets $n$ satisfies $$\Pr(c-l\le\ell-n^{1/4})\le2h/g+o(1)$$ as $d\to\infty$. With $\Phi$ the standard normal distribution function, the minimum budget satisfies $$\liminf_{d\to\infty}\frac{n_*C_*-\ell}{\sqrt{n_*V_*}}\ge\Phi^{-1}(1-2\theta),$$ $$\limsup_{d\to\infty}\frac{n_*C_*-\ell}{\sqrt{n_*V_*}}\le\Phi^{-1}(1-\theta).$$ These estimates give a bracket for the fluctuation coefficient.

**Proposed proof**

Apply the mandatory projection and computational resolution of [[exact_phase_support]]. Conditional on the noisy positions and resolved computational coordinates, a pure graph encoding remains on $r=c+l$ nonphase carriers. The erased subset is independent Bernoulli with parameter $p=\nu/(a+\nu)<1/2$. This description includes pure erasure. The auxiliary selection has zero $Q$ failure and mean successful $P$ mass at most $h$ per unit graph mass. It can depend on the mask and the refined component.

The event in the statement is exactly the event of [[adverse_mask_fidelity]] on the remaining carriers. Since $n>\ell-6$ by [[exact_phase_support]], the length tends to infinity. Uniformity of that lemma permits integration over the preceding histories and computational resolutions. Write $p_0$ for the event probability. By [[terminal_partial_recovery]] its failure mass on $P$ is at most $g(p_0/2+o(1))$. The available mass on $P$ is $gp_0$. Its mandatory success therefore costs at least $gp_0/2-o(1)$. The total budget $h$ implies the asserted tail inequality.

For the minimum length, [[carrier_reliability_law]] or [[hidden_phase_law]] gives $n_*\sim\ell/C_*$. The independent scores $1,-1,0$ have mean $C_*$ and variance $V_*>0$. Since $n_*^{1/4}/\sqrt{n_*V_*}\to0$, [[normal_tail_estimate]] and $h/g\to7/1031$ turn the necessary tail inequality into the stated lower quantile. More explicitly, any subsequence on which the standardized excess stays below that quantile by a fixed amount would have a limiting lower tail strictly larger than $2\theta$.

For sufficiency choose any $z>\Phi^{-1}(1-\theta)$ and take the ceiling of $$\ell/C_*+z\sqrt{V_*\ell}/C_*^{3/2}.$$ The standardized excess tends to $z$. The coding bound of [[identifiable_erasure_code]] is at most $\Pr(c-l<k_0+n^{1/4})+2^{-n^{1/4}}$. Its limit is $\Phi(-z)<\theta$. Hence [[pooled_erasure_attainment]] applies for all sufficiently large dimensions. The standardized excess is increasing in the positive length, so the minimum length satisfies the same upper bound in the limit. Let $z$ decrease to the asserted upper quantile. The necessary and sufficient constants differ.

Uses exact_phase_support, adverse_mask_fidelity, terminal_partial_recovery, normal_tail_estimate, carrier_reliability_law, hidden_phase_law, identifiable_erasure_code, pooled_erasure_attainment

## physical_storage_consequence

corollary

There are unital channels reaching exact equilibrium after four collisions for which every isolated optimal reset deadline is attainable with classical storage, while simultaneous exact attainment requires $2\log_2d+O(1)$ noiseless qubits. The population score of [[survivor_observations]], or its single terminal measurement version, enforces the same leading storage order on the unentangled input $u_A$. For independent erasure at fixed probability $0<\nu<1/2$ the minimum peak physical register for exact certification or any of the three observation criteria has size $$\frac{2\log_2d}{1-2\nu}+\Theta_\nu(\sqrt{\log d}).$$ With no erasures and clean probability $0\le a<1$, the exact and observation rates in logical qubits per physical qubit are respectively $$a,\qquad1-(1-a)H_2(\eta).$$ At $a=0$ the exact budget is infinite for every positive concealed flip probability, whereas the observation rate approaches one as $\eta\downarrow0$. A reliable private indicator of the form in [[private_noise_bit]] restores the latter rate for exact certification. The equilibrium, system dynamics and isolated optimal probabilities are independent of the register noise.

**Proposed proof**

The finite channel and its isolated policies are given by [[finite_exchange_envelope]]. The noiseless lower bound is [[stable_quadratic_peak]], and the upper bound uses a purification of dimension $N$. Since $m=\lfloor d/8192\rfloor$, one has $\ell=2\log_2d+O(1)$. Substitution in [[carrier_reliability_law]] proves the fixed erasure assertion. Setting $\nu=0$ in [[hidden_phase_law]] gives the indicated rates and impossibility at zero clean probability. Binary entropy tends to zero as the positive flip probability tends to zero. The indicator assertion follows from [[private_noise_bit]]. These rate statements take the large dimension limit at fixed positive phase noise before considering the weak noise limit.

The detector has no feedback, so its losses and phase disturbances cannot alter the system evolution. The classical isolated policies use the complete emitted preparation partners and records and remain available. Simultaneous decisions require preserving correlations that are absent from the public stopping probabilities alone. Exact certification forces accommodation of every concealed disturbance with positive conditional probability. Fixed accuracy permits the detector to exploit their probability distribution.

The population witnesses establish resource requirements within the specified dynamics and access model. Their finite penalties require accurate estimates of small leakage probabilities. Meeting a population threshold does not imply an exact reset of a reference entangled input. Indeed [[phase_coding_bound]] supplies detectors meeting these thresholds even in a regime of impossible exact certification. The observation bounds concern unnormalized surviving operations and provide no success probability independent guarantee on the conditional state error of a rare individual announcement.

Uses finite_exchange_envelope, stable_quadratic_peak, carrier_reliability_law, hidden_phase_law, private_noise_bit, phase_coding_bound, survivor_observations
