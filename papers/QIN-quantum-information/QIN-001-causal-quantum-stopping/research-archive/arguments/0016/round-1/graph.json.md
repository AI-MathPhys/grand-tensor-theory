# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful invariant density and put $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives the entire emission, including preparation partners, discarded input coordinates and coherent records of alternative operations. Its initial apparatus is independent of the input and every reference. It acts only on its retained memory and the emissions. There is no feedback into the system. Classical information, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut is charged. Classical records take values in standard Borel spaces and instruments have measurable transition kernels.

Only the first success time $\tau$ is public. Exact stopping requires the operation of $\tau=i$ to equal $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{a,b}\lvert a\rangle\langle b\rvert\otimes L(\lvert a\rangle\langle b\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0\mid J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $\Delta_i=p_{i+1}-p_i$, $\mathcal R_i=K^i-p_iD$ and $R_i=J(\mathcal R_i)$. Isolated optimality permits a different detector at each deadline. Simultaneous optimality requires cumulative probability $p_i$ at every deadline under one detector.

The peak coherent dimension is the supremum over cuts of the essential supremum of the retained dimension on live histories $i<\tau$, tested on $\omega$. Dimension one means classical storage alone. A register of dimension $r$ requires $\lceil\log_2r\rceil$ qubits. All system matrices are finite dimensional. An asterisk denotes adjoint. Inverses on singular supports are taken on their ranges. Use $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ for operator, trace and Hilbert–Schmidt norms. Map inequalities denote complete positive order. Write $u_E$ for the uniform density on a space $E$ and $D_f(X)=\operatorname{Tr}(X)f$. Preparation rules specified on densities extend linearly by input trace.

## normal_tail_estimate

lemma

For each $n$ let $X_{n,1},\ldots,X_{n,n}$ be independent identically distributed centered real variables with variance $v_n>0$ and $|X_{n,1}|\le B$ for a constant $B$ independent of $n$. If $nv_n\to\infty$, their sum divided by $\sqrt{nv_n}$ converges in distribution to a standard normal variable. In particular, along any such sequence the probabilities of being at most $-1/2$ or at least $1/2$ both have limits greater than $0.29$.

**Proposed proof**

The third absolute moment is at most $Bv_n$. Taylor expansion of the characteristic function of one summand divided by $\sqrt{nv_n}$ gives, at fixed real $t$, $$1-\frac{t^2}{2n}+O\left(\frac{B|t|^3}{n\sqrt{nv_n}}\right).$$ Raising to the $n$th power gives $\exp(-t^2/2)$.

For completeness add an independent centered Gaussian of variance $\delta^2>0$ to the normalized sum. Its characteristic function acquires the integrable factor $\exp(-\delta^2t^2/2)$. The Gaussian Fourier integral and dominated convergence give convergence of the smoothed densities on bounded intervals to the centered Gaussian density of variance $1+\delta^2$. The second moments are $1+\delta^2$, so Chebyshev's inequality controls the tails uniformly and gives convergence of the smoothed distribution functions. At a fixed threshold the original distribution function is bounded above and below by the smoothed functions at thresholds displaced by $h>0$, with error at most $\delta^2/h^2$. Let $\delta\downarrow0$ with $h=\sqrt\delta$. Continuity of the Gaussian distribution proves the assertion. Its upper tail at $1/2$ exceeds $1/2-1/(2\sqrt{2\pi})>0.29$, and symmetry gives the other tail.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at deadline $i$. One causal detector attains all these bounds with peak coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$. The peak convention is independent of the faithful test density.

**Proposed proof**

Extend earlier successes to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting all outcomes gives $K^i$. Complete positivity of the difference gives the upper bound by Choi positivity [@choi]. In finite dimensions the criterion follows by factoring a positive Choi matrix into vectorized Kraus columns. Rank gives $p_0=0$. Applying $\mathrm{id}\otimes K$ proves monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_i B_\omega+R_{i+1}.$$

Retain a purification of the failed operation. After the next emission write its vectorized Kraus columns as a matrix $F$ and concatenate separate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Using the positive eigenvalues and corresponding orthonormal eigenvectors of the common matrix, write $$F=\sum_j\sqrt{a_j}u_jv_j^*,\qquad G=\sum_j\sqrt{a_j}u_jw_j^*.$$ The two families of right singular vectors are orthonormal. On the occupied purifying support send the coordinatewise conjugates of the $v_j$ to those of the $w_j$. Add unused output coordinates when necessary and complete the orthonormal systems to an isometry on the entire incoming memory and emission. Measuring the two column blocks releases success or retains a purification of the new failure. The construction implements any positive decomposition of a purified operation, including for a nonminimal dilation and reference entangled inputs. Unoccupied coordinates can be assigned arbitrary physical continuation. A vanishing residual terminates the recursion. Since $B_\omega$ is positive definite, maximality makes every nonzero $R_i$ singular. Its rank is at most $d^2-1$.

Nonnegative summation of survival indicators gives the mean formula. If $p_i\to1$, every nonzero $R_i/S_i$ is a channel Choi matrix of trace $d$. Thus $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ fixes $\omega$, hence $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate. If all $p_i$ vanish, the upper bound excludes almost sure stopping.

Every measurable history event has a positive input effect. Zero expectation on a faithful density forces that effect to vanish. Apply this observation at each cut and take a countable union. The purification construction is inherited from the supplied calculations.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient in [[reset_model]] can be strictly smaller than the coefficient obtained by optimizing over replacement densities.

**Proposed proof**

Measure a two dimensional input in a fixed basis and prepare the classical distribution in the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing a dominated replacement preserves domination and its mass. The largest common classical mass is the sum of the componentwise minima, equal to $1/2$. Normalizing those minima attains it. The target convention therefore matters in comparisons with [@doeblin] and [@exclusion].

Uses reset_model

## exchange_graph

lemma

Let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify the reference and the second factor of $B$ with $\mathbb C^m$. Let $S$ exchange these two factors and write $Z$ for their tensor product. Define an isometry $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2,$$ with the bit on the output. There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and let $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$.

For a positive matrix $H$ on $Z$ and an arbitrary finite spectator $L$, extend $G$ by the identity on $L$ and put $$\delta(H)=\|(\mathrm{id}\otimes(E-T)\otimes\mathrm{id}_L)(GHG^*)\|_1.$$ With $H_L=\operatorname{Tr}_ZH$ one has $$\|H-u_Z\otimes H_L\|_1\le2\delta(H).$$ Without a spectator, $\operatorname{rank}H\le r$ implies $\delta(H)\ge(1-r/N)\operatorname{Tr}(H)$.

**Proposed proof**

The diagonal bit blocks of $R$ are $I/(2N)$. Its reference marginal is $u$, so Choi factorization gives a channel. Dephasing yields $u\otimes u_B$. Taking the reference trace of its off diagonal blocks gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates.

Identify the two graph factors and let $M$ be the average of the two single factor marginals of $H$, keeping $L$ in each. The reference and spectator marginal of $GHG^*$ is $M$. With tensor factors reordered as necessary, $$2\delta(H)=\|H-M\otimes u\|_1+\|SHS-M\otimes u\|_1.$$ Tracing the first factor in each difference and averaging gives $\|M-u\otimes H_L\|_1\le\delta(H)$. At least one of the original differences has norm at most $\delta(H)$. Undo the exchange if necessary and apply the triangle inequality. Without a spectator test the resulting traceless difference on the kernel of $H$. Its expectation on a projection is bounded in absolute value by half its trace norm. This gives the rank assertion.

Uses reset_model

## spectral_column_test

lemma

Let $v$ be a possibly subnormalized pure vector on $Z\otimes A_1\otimes A_2\otimes C_0$, with $\dim Z=N$ and $\dim C_0=D_0$. Let $\sigma_1,\sigma_2$ be arbitrary positive matrices on $A_1,A_2$, respectively. There exist projections $P_i$ on $Z\otimes A_i$ such that, writing $\rho^v_{ZA_i}$ for the corresponding marginal of $vv^*$, $$\sum_{i=1}^2\operatorname{Tr}(P_i\rho^v_{ZA_i})\ge\|v\|^2,$$ $$\operatorname{Tr}(P_i(u_Z\otimes\sigma_i))\le D_0\operatorname{Tr}(\sigma_{3-i})/N.$$ The matrices $\sigma_i$ need not be marginals of $v$.

**Proposed proof**

Choose eigenbases of $\sigma_1,\sigma_2$ with eigenvalues $a_j,b_k$. Decompose $v$ into columns $v_{kh}$ on $ZA_1$ indexed by $k$ and a basis coordinate $h$ of $C_0$. From each column retain the $A_1$ coordinates with $a_j\le b_k$. Let $P_1$ project onto the span of these truncated columns. If $v'$ is the truncation of a column $v_0$, then $\langle v',v_0\rangle=\|v'\|^2$. Since $v'$ lies in the range of $P_1$, this implies $\|P_1v_0\|^2\ge\|v'\|^2$. Hence the actual expectation captures at least the squared mass of the coordinates satisfying $a_j\le b_k$.

Order the columns by increasing $b_k$ and apply Gram–Schmidt, omitting zero remainders. Each new orthonormal vector uses only coordinates with $a_j\le b_k$, because all preceding columns do. Its expectation under $u_Z\otimes\sigma_1$ is at most $b_k/N$. There are at most $D_0$ columns for each $k$. The product expectation of $P_1$ is at most $D_0\operatorname{Tr}(\sigma_2)/N$.

Interchange the systems and truncate using the strict inequality $b_k<a_j$. The same argument gives $P_2$ with the second product bound. The two coordinate events partition all the squared mass, including eigenvalue ties and zeros.

Uses reset_model

## survivor_tree

proposition

Fix a finite horizon and prescribed public successful operations in [[reset_model]]. A realization with coherent dimension at most $r$ exists exactly when there is a measurable tree of positive Choi matrices with root $J(\mathrm{id})$ having the following properties. At a live node $v$ with matrix $X_v$, let $\mu_v$ be a probability kernel on its private survivor labels, let $X_{v,w}$ be a measurable matrix density for its surviving children, and let $Y_v$ be its successful part. Require $$(\mathrm{id}\otimes K)X_v=Y_v+\int X_{v,w}\,d\mu_v(w).$$ Every live child has rank at most $r$ almost everywhere. At each level the integral of $Y_v$ against the preceding product of transition kernels is the prescribed public success Choi matrix. The conditions on nodes hold almost everywhere for the corresponding path measures. Atomic kernels include finite and countable trees. The same criterion holds with specified measurable integer widths on individual histories. A consistent infinite tree implements the corresponding infinite law.

**Proposed proof**

Purify the independent initial apparatus and resolve its discarded systems mathematically. Apply the detector to a maximally entangled input and reference of full input rank. Condition on classical records and refine discarded operations into Kraus coordinates. On a refined survivor the memory coordinates are columns of a purification of its Choi density. Their number bounds its rank. Continue the unchanged detector on these mathematical refinements. Linearity preserves its public law. Forgetting the next outcomes gives free continuation at every node.

For general records one may choose a dominating probability kernel by normalizing the trace measure of the surviving operation at each node with nonzero survivor mass. Use a zero matrix density and an arbitrary probability kernel when this mass vanishes. Matrix entries have measurable densities with respect to these kernels, obtained in finite dimensions by scalar disintegration and polarization. Positivity holds almost everywhere. The matrices include the weights relative to the chosen path measures. Complete positive domination at a node applies to integrated event operations. Individual densities relative to a continuous reference measure need not be trace nonincreasing.

Conversely retain a purification of each selected matrix and its classical node label. The support isometry of [[causal_envelope]] implements the displayed decomposition. For continuous records choose measurable spectral factors by ordering eigenvalues and applying Gram–Schmidt to projected coordinate vectors within each eigenspace. The factor of the survivor integral is a map with square integrable column coordinates over the outcome space. Equality of the two positive matrices gives the required isometry on the occupied support into the corresponding direct integral, together with the success coordinates. Measuring the classical coordinate implements the instrument. Its integrated event operations are trace nonincreasing because they are positive summands of the free continuation. The retained purification has the prescribed width almost everywhere. Induction gives a physical realization. A consistent infinite tree specifies the detector step by step and requires no interchange of a horizon limit and an infimum over trees. This criterion specifies the realization problem for comparison with [@memory].

Uses reset_model, causal_envelope

## finite_exchange_model

definition

For each $d\ge131072$ put $m=\lfloor d/8192\rfloor$ and use [[exchange_graph]]. The equilibrium is $\omega=I/d$. Orthogonal sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$, respectively. Put $$x=m/d,\quad y=2x,\quad j=12x,\quad w=8x,$$ $$t_0=1-33x,\quad\alpha=1/16,\quad\lambda_F=15/16,$$ $$q=7/8,\quad e=1-q,\quad g=e+qw.$$ Set $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z_0=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$.

Define $L(a,b,\varepsilon)$ by diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$, for $a,b>0$ and $\varepsilon\in\{-1,1\}$. Set $$W=D_{q\omega_0}+L(qw,g,1),$$ $$W_X=L(9/16,7/16,-1)\operatorname{Tr}_{\mathrm{tag}}.$$ Measure the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda_FD+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a fresh complete isometric dilation of these operations at every collision.

Uses reset_model, exchange_graph

## private_refinement

lemma

For a pure reference and input test, a surviving density admits a decomposition into column matrices $X_j$ with density contributions $X_jX_j^*$ and masses $\|X_j\|_2^2$. Their widths are bounded by the actual retained dimensions on the respective private histories. Mathematical refinements can be propagated through the unchanged detector. Future outcomes are positive summands of the corresponding free continuations. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ If a stack of pure components is projected with total squared loss $v$, the square roots of the total probabilities of any continuation event before and after projection differ by at most $\sqrt v$. These assertions allow an inaccessible spectator undergoing identity evolution.

**Proposed proof**

The refinement argument of [[survivor_tree]] applies to the chosen pure test, including refinements hidden from the detector. A spectator remains on the reference and system side of each factorization. Factor a positive block matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz give the cross inequality. Scalar Cauchy–Schwarz gives the same estimate for sums or integrals of cross norms in terms of total diagonal masses. Stack pure vectors in orthogonal summands, using a direct integral for continuous records. A continuation event acts by a contraction on the stack, by dilation of the instrument followed by projection onto the event. The reverse triangle inequality proves the final estimate.

Uses survivor_tree

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients from deadline zero through four are $0,0,\lambda_F,\lambda_F+\alpha q,1$. Every isolated deadline admits a classical optimal detector. There is a simultaneously optimal detector of peak dimension at most $N=m^2$. This detector uses dimension $N$ only at the second cut on initial sector $A$.

**Proposed proof**

Attach the sector vectors $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map of trace multiplier $a+b$. All channel rules preserve trace. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The equation for $\theta_0$ cancels the stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded by $1/2,3\alpha/2,27/32,e/4+21/32$, respectively. Their supports are disjoint by sector. Since $1/8704\le x\le1/8192$, this proves $t_0\theta_0\succeq0.15\omega$. Its trace is $t_0$. Thus the balance defines a density and $K$ fixes the uniform density.

After $W$ or $W_X$ one further collision gives replacement on every input. It removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ by [[causal_envelope]]. Discard the purification of this failure immediately. Its output is supported on $P$, which resets at the next collision regardless of correlations. Testing output sector $Q$ on initial $A$ gives the upper bounds at each of the first three positive deadlines.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are replaced at one. These schedules admit thinning to the proposed law by withholding scalar replacements, which remain stationary.

On $T_0$ write $F_i=K^{i-1}\theta_0-p_i'\omega$ for the proposed coefficients $p_i'$. The sector rules give $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ The inequalities $xs_0\preceq3\omega/4$ and $xu_P\preceq\omega/8$, together with the sector supports, give $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. Writing parentheses for sector mass, one has $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$. The first returning preparation therefore supplies $F_2$, and the next supplies $F_3$, since $0.15>1.001e$. A preparation partner realizes a positive subdensity by the transposed effect obtained by conjugating that subdensity with the inverse square root of the available density. The preparations are block diagonal, so the returning sector can be recorded classically. Accept the complementary mass at each step. This proves the fourth collision identity and the simultaneous policies on every sector.

For isolated classical attainment only the third collision on $A$ needs another construction. Choose uniformly a vector $v$ in an orthonormal basis of the graph range. In $X$ take the corresponding vector with an independent uniform tag basis vector and a random sign on its second bit coordinate, denoting it by $v_X$. The averaged density of $v_X$ is $u\otimes u_X$, since the sign dephases $R$. After tracing the tag, $E$ and $T$ give the same respective operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa_0=16\alpha\sqrt{qwg}/\sqrt{63}$. The inequality $\kappa_0\le\lambda_Fj$ reduces after squaring to $(e+7x)/9\le144\lambda_F^2x$, valid for $x\ge1/8704$.

At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt{\kappa_0}v_X$ with equal signs. Its mean outer product is $\alpha R+\kappa_0u\otimes u_X$. Complete the remaining positive replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. The support isometry of [[causal_envelope]] therefore realizes the ensemble with only its classical description retained.

At three the terminal cross blocks cancel because $\kappa_0\sqrt{63}/16=\alpha\sqrt{qwg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select that failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$. The remaining isolated deadlines use the replacement flag or certain success. Equality of the pooled Choi matrices proves the required statements on arbitrary reference extensions. Initial sector measurement removes all input cross blocks, so the sector policies combine to give the full stated operations.

Uses finite_exchange_model, exchange_graph, causal_envelope

## survivor_observations

definition

In [[finite_exchange_model]] prepare a normalized maximally entangled vector between an $m$ dimensional external reference and the input sector $A$. For a detector let $G_i$ be the unnormalized surviving reference and system density at cut $i$, after tracing all detector and noise systems. Define $$\epsilon_2=\|G_2-\alpha R\|_1,$$ $$\epsilon_3=\|G_3-\alpha e u\otimes u_P\|_1.$$ The two observation criterion requires $\epsilon_2,\epsilon_3\le\epsilon$ for a specified $0<\epsilon\le10^{-12}$. These densities can be estimated on separate ensembles of identically prepared runs by recording survival frequencies and performing reference and system tomography on the survivors at the chosen cut. The observation terminates each tested run. All intermediate detector records remain private. The criterion imposes no accuracy requirement between the two observations. It concerns unnormalized operations on the specified test and includes information about correlations with a reference.

Uses finite_exchange_model, finite_exchange_envelope

## carrier_erasure_model

definition

In [[finite_exchange_model]] a physical register consists of qubits. At each cut the decision whether $\tau=i$ is completed before the noise at cut $i$. On a live history the detector encodes its retained memory. Conditional on all preceding information and the encoded survivor, independent carrier flags are then drawn with probabilities $a,\nu,s$ for clean, erased and phase noisy, respectively, where $a+\nu+s=1$. Clean carriers undergo identity evolution. Erased carriers become inaccessible. A phase noisy carrier receives $\operatorname{diag}(1,-1)$ with independent probability $0<\eta<1/2$ and identity otherwise. The detector learns the flags privately after encoding. It does not learn the phase flips. All noise is independent between cuts. No quantum system bypasses the register noise. Arbitrary fresh encodings and conditioning on earlier flags are permitted.

A peak budget of $n$ means at most $n$ physical carriers before the noise on every live history, up to null events. Shorter registers may be padded by independent dummy qubits. Write $n_*$ for the least budget giving simultaneous exact optimality and $n_{\mathrm{obs}}$ for the least budget meeting [[survivor_observations]], taking value infinity if no finite budget suffices. The ideal public deadlines continue to refer to the system channel $K$. Put $R_0=\log_2N$ and $k_0=\lceil R_0\rceil$. For the flags at the second cut write $c,l,f$ for their clean, erased and phase noisy counts. Write $t$ for the hidden number of flips. The pure erasure model has $s=0$ and $a=1-\nu$.

Uses finite_exchange_model, survivor_observations

## erased_spectator

lemma

For a detector satisfying [[survivor_observations]], refine its second survivors immediately before register noise as in [[private_refinement]] and project their reference and system coordinates onto the graph in $B$. Normalize the resulting ensemble by its total projected mass $M$. Keep a purifying environment of the register noise as an inaccessible spectator $L$. On each pure projected component write $H$ for the normalized joint density on the graph coordinate $Z$ and $L$ after tracing accessible detector coordinates. Put $$D_L=\|H-u_Z\otimes H_L\|_1.$$ Then $$M\ge\alpha-\epsilon,\qquad\sqrt{\mathbb E D_L^2}<0.34.$$ The expectation includes the normalized projected ensemble and independent noise flags. The assertion also holds after mathematically resolving the hidden flip count and purifying its conditional noise. At zero observation error one has $\mathbb E D_L^2\le16qw/g$. Noiseless storage is included by taking a trivial spectator.

**Proposed proof**

The reference and system marginal is unchanged when a trace preserving register noise channel is applied and its outputs are discarded. The second observation therefore permits projection before noise with squared loss at most $\epsilon$ and mass $M\ge\alpha-\epsilon$. Conditional noise channels, including the channels obtained by resolving flip counts, have probabilities independent of the encoding. Their pure dilations can be used separately and combined in an orthogonal stack.

For each normalized projected component keep the noise environment mathematically. It is inaccessible to the detector during the next decision. By [[exchange_graph]] and [[finite_exchange_model]] the free terminal cross norm is $\sqrt{qwg}\delta(H)/2$, while the free masses on $Q,P$ are $qw,g$. Let $s_P$ be the selected successful mass on $P$ and $f_Q$ the selected failure mass on $Q$ for this component. The two selected cross blocks sum to the free block. Their norms sum to at most $\sqrt{qw s_P}+\sqrt{g f_Q}$ by [[private_refinement]]. It follows that $$D_L\le4(\sqrt{s_P/g}+\sqrt{f_Q/(qw)}).$$

The unprojected third success is the free continuation of $G_2$ minus $G_3$. By [[finite_exchange_envelope]] and trace norm contractivity its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$. The projection bound of [[private_refinement]] applied to the entire continuation gives $$\sqrt{M\mathbb E s_P}\le\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon,$$ $$\sqrt{M\mathbb E f_Q}\le2\sqrt\epsilon.$$ Taking the triangle inequality in the space of square integrable random variables yields $$\sqrt{\mathbb E D_L^2}\le\frac4{\sqrt M}\left(\frac{\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon}{\sqrt g}+\frac{2\sqrt\epsilon}{\sqrt{qw}}\right).$$ Substitution of $M\ge1/16-10^{-12}$, $1/1088\le w\le1/1024$, $q=7/8$ and $g=1/8+qw$ bounds this expression by a number below $0.34$. At zero error the two mean masses are $qw$ and zero. Squaring gives the exact bound. All estimates use the public outcome budgets after summing over private refinements.

Uses carrier_erasure_model, exchange_graph, private_refinement, finite_exchange_envelope

## identifiable_erasure_code

lemma

Fix integers $n\ge k\ge1$ and a flag distribution in [[carrier_erasure_model]]. There is a deterministic encoding of $k$ qubits into $n$ qubits and a set of bad flag masks identifiable from the flags alone, with probability $$\beta\le\mathbb E\min(1,2^{k+l-c}),$$ such that every other mask allows exact recovery against all erased coordinates and all possible phase strings on the noisy coordinates. The code may depend on the fixed flag probabilities. For pure erasure the bound becomes $\mathbb E\min(1,2^{2J+k-n})$.

More generally, suppose a prescribed set of allowed phase strings $\mathcal A$ is given for each mask. There is a syndrome measurement and a correction rule for which, conditional on any actual allowed error and its mask, the probability over a random code of a competing allowed error is at most $$\min(1,2^{k-n+2l}|\mathcal A|).$$ All recoveries are valid on arbitrary reference extensions.

**Proposed proof**

Represent Pauli strings up to scalar phase by pairs of binary vectors of length $n$. The commutation sign is determined by the alternating bilinear form $$[(x,y),(x',y')]=x\cdot y'+y\cdot x'$$ over the two element field. Choose uniformly a totally isotropic subspace $S$ of dimension $n-k$. Such subspaces exist by taking coordinate vectors of the first type. Choose commuting Hermitian representatives of a basis and take their simultaneous positive eigenspace. The product of the corresponding positive eigenprojections has trace $2^k$, since every nonempty product of the independent generators is a traceless Pauli. This defines the encoding space.

A nonzero binary vector belongs to $S^\perp$ with probability $(2^{n+k}-1)/(2^{2n}-1)\le2^{k-n}$. To see this, pair any fixed nonzero vector with a vector having pairing one and continue on the nondegenerate orthogonal complement to construct a symplectic basis. Maps between such bases preserve the form and act transitively on nonzero vectors. Uniform choice of $S$ is invariant under these maps. Counting nonzero vectors in the space $S^\perp$ of dimension $n+k$ proves the probability formula.

The erased positions can be filled locally with independent uniform qubits. On the encoded density this channel equals the uniform average over the $4^l$ Pauli strings supported on the lost positions, as follows by expansion in the Pauli basis. This equality holds on every reference extension. The other possible errors are the specified phase strings. The simultaneous eigenvalues of the stabilizer generators give a syndrome. Two Pauli errors have equal syndrome exactly when their binary difference belongs to $S^\perp$. Distinct syndromes have orthogonal translated code spaces. Measuring the syndrome and undoing the unique candidate recovers the input whenever there is no competitor.

For the full error group on a mask there are $4^l2^f-1$ nonzero differences. Declare the mask bad when any of these belongs to $S^\perp$. The union bound and $n=c+l+f$ give a bad probability over codes at most $\min(1,2^{k+l-c})$. Averaging over masks supplies a deterministic code for the specified flag distribution. On a good mask every possible error is corrected. For a restricted set of allowed phase strings, fixing the actual error leaves at most $4^l|\mathcal A|$ competing differences. The same union bound gives the second assertion. The syndrome and inverse Pauli construction acts identically on the encoded information and hence preserves entanglement with any reference.

Uses carrier_erasure_model

## stable_quadratic_peak

theorem

In [[finite_exchange_model]], a noiseless detector meeting [[survivor_observations]] retains dimension greater than $N/2$ at the second cut with probability greater than $1/32$ on input $u_A$. Consequently the worst case peak coherent dimension for simultaneous exact certification has order $d^2$ for all sufficiently large $d$, even among unital channels reaching equilibrium after four collisions with classical isolated optima and a fixed positive third success increment.

**Proposed proof**

Use [[erased_spectator]] with trivial spectator. On every projected component of width at most $N/2$, the normalized graph density $H$ has rank at most $N/2$. Its kernel has uniform mass at least $1/2$. Testing this kernel gives $\|H-u_Z\|_1\ge1$. The projected fraction of these components is therefore less than $0.34^2$. The actual probability of larger width is at least the projected mass of those histories, which exceeds $$(\alpha-10^{-12})(1-0.34^2)>1/32.$$ Probabilities of private records agree on the entangled test and on $u_A$.

The third success increment in [[finite_exchange_envelope]] is $\alpha q=7/128$. Since $m\ge d/8704$, the lower bound is quadratic. The upper order follows from [[causal_envelope]]. In qubits the leading term is $2\log_2d$. This argument uses both unnormalized observations. A detector can reproduce prescribed scalar stopping probabilities by independent randomization, so timing data alone cannot imply the conclusion.

Uses erased_spectator, finite_exchange_envelope, causal_envelope

## complementary_loss_test

lemma

For a normalized pure state on $Z\otimes A_1\otimes A_2\otimes C_0$, with $\dim Z=N$ and $\dim C_0=D_0$, put $$d_i=\|\rho_{ZA_i}-u_Z\otimes\rho_{A_i}\|_1.$$ Then $d_1+d_2\ge2-4D_0/N$. In particular, for a pure state on $Z$ and $c+l$ carriers, a uniform erased subset $L$ of size $l$ satisfies $$\mathbb E D_L\ge1-2^{1+(c-l)_+}/N,$$ where $x_+=\max(x,0)$.

**Proposed proof**

Apply [[spectral_column_test]] with the two true marginals as the positive matrices. A projection distinguishes equal trace densities by at most half their trace norm difference. The sum of the actual expectations is at least one and the sum of the product expectations is at most $2D_0/N$. This proves the first assertion.

When $c\ge l$, couple two uniform erased sets of size $l$ by choosing them disjointly. The unused common system has dimension $2^{c-l}$. Both marginal distributions of the erased set are uniform. Averaging the first assertion gives the required inequality. When $c<l$, couple two uniform erased sets whose union is all carriers. Partition their union into two disjoint sets, each contained in its corresponding erased set, by assigning their intersection arbitrarily. Apply the first assertion to this partition with $D_0=1$. Partial trace cannot increase the distance and preserves the corresponding product target. Each original lost marginal therefore has distance at least that of its assigned subset. Averaging completes the proof.

Uses spectral_column_test, erased_spectator

## pooled_erasure_attainment

proposition

In [[carrier_erasure_model]] suppose a coding procedure for the graph purification at the second cut has an identifiable rejection event of probability $\beta$ independent of the encoded information. Assume that on acceptance it restores the purification exactly, and that after tracing the register each of the two events leaves the reference and system marginal unchanged up to its probability. If $\beta\le qw/g$, simultaneous exact attainment is possible. In particular, $n\ge k_0$ and $$\mathbb E\min(1,2^{k_0+l-c})\le qw/g$$ suffice. All isolated optimal deadlines remain attainable with classical storage for every noise parameter.

**Proposed proof**

Use the simultaneous policy of [[finite_exchange_envelope]], embedding the $N$ dimensional purification of $V$ into $k_0$ logical qubits. This is the only cut of that policy requiring quantum storage. Encode the purification and perform the specified procedure after the private noise flags become available.

On rejection accept the entire surviving graph branch at collision three. On acceptance the free continuation of the restored graph operation has output $q\omega+eu_P$, with reference unchanged and decoupled. Its available coefficient of $u_P$ is $g=e+qw$. The inequality $\beta\le qw/g$ gives $$e/(1-\beta)\le g.$$ Select $eu_P/(1-\beta)$ as failure on every accepted branch by the support isometry of [[causal_envelope]]. The complement succeeds. Since rejection has left the reference and system marginal unchanged up to its probability, pooling the two events gives failure exactly $eu_P$ and success exactly $q\omega$ per unit graph operation. The rejected private branches need not reset separately. The terminal failure is supported on $P$ and succeeds at four with no coherent storage.

The full mask procedure of [[identifiable_erasure_code]] satisfies the hypotheses, since flags are independent of the encoded state and the good masks admit exact recovery. More generally, when an identifiable event is defined by Pauli errors and syndrome outcomes, each definite Pauli error has a deterministic syndrome on the entire code. The event then leaves the external marginal unchanged up to its probability, by the Pauli mixture representation in [[identifiable_erasure_code]]. Other initial sectors use the classical policies of [[finite_exchange_envelope]]. The isolated policies use no charged quantum carriers, so their operation is unaffected by register noise.

Uses carrier_erasure_model, identifiable_erasure_code, finite_exchange_envelope, causal_envelope

## exact_phase_support

lemma

In [[carrier_erasure_model]] any simultaneously optimal exact detector obeys $$\Pr(c-l\le R_0-6)<0.13.$$ The assertion is uniform over $0<\eta<1/2$. It still holds if the detector receives an additional private report whose conditional distribution, given the flags, has the same support for every possible hidden phase string. For this last assertion the report has finitely many values and is generated independently of the encoded state conditional on the flags and phase string.

**Proposed proof**

The exact second survivor on the specified test is $\alpha R$, so every positive refinement lies on the graph. Condition on a pure encoded refinement, the flags and, if present, a report of positive probability. The third public failure has zero $Q$ mass. Positivity forces zero failure on $Q$ for almost every refinement and every hidden string having positive conditional probability. All phase strings on the $f$ noisy coordinates have positive probability under the hypotheses.

Let $M$ be the success effect of the third decision on the accessible apparatus, including the fresh emission. Slice the free $Q$ amplitude over the reference, system and lost carriers. Zero failure means that $M$ acts as identity on every resulting detector vector for every phase string. These vector families are phase translates of the family before the flips. Their span is invariant under the entire diagonal phase group on the noisy coordinates. Its orthogonal projection $P_0$ satisfies $P_0\preceq M$. Fourier inversion over the group isolates every noisy computational coordinate. Thus $P_0$ is block diagonal in those coordinates.

Replacing $M$ by $P_0$ preserves zero $Q$ failure and cannot increase the successful $P$ mass. Its expectations are unchanged by replacing the hidden flips with complete dephasing. In the presence of a report the forced span is the same for each report value, since every phase string remains possible. The projection can therefore be chosen independently of that report.

Resolve the completely dephased coordinates mathematically in their computational basis before sampling the remaining conditional erased subset. This produces pure graph and carrier components on $c+l$ carriers. The computational resolution depends only on the encoded component and the noisy positions. Conditional on these positions and the counts, erasures are still uniform. The projected success test may depend on the erased subset, which is allowed. Its mean successful $P$ mass is at most $qw$ per unit graph mass and its $Q$ failure is zero. The cross estimate in [[erased_spectator]] consequently gives $\mathbb E D_L^2\le16qw/g$ for this auxiliary ensemble.

On $c-l\le R_0-6$, the common dimension in [[complementary_loss_test]] is at most $N/64$, since $R_0\ge8$. The conditional mean distance is at least $31/32$. Conditional Cauchy–Schwarz now gives $$\Pr(c-l\le R_0-6)\le(16qw/g)(32/31)^2<0.13.$$ The proof uses a necessary projection contained in the actual success effect. It imposes no requirement that each private outcome itself be an exact reset.

Uses carrier_erasure_model, erased_spectator, complementary_loss_test

## phase_environment_test

lemma

In [[carrier_erasure_model]] condition on the phase noisy positions, the counts $c,l,f$ and the hidden flip count $t$. Put $L_t=\binom ft$ and $$T_n=(c-l)_++f-\log_2 L_t.$$ For any pure encoded graph component, let $D_L$ denote its distance in [[erased_spectator]] with the erased carriers and a purification of the conditional phase noise retained as spectators. For every $\lambda>0$, averaging over the remaining uniform erased subset gives $$\mathbb E D_L\ge\frac1{1+\lambda}-\frac{2^{1+T_n}}{N\lambda}.$$ In consequence every detector satisfying [[survivor_observations]] obeys $$\Pr(T_n\le R_0-18)<0.13.$$ This conclusion continues to hold for an additional private report determined by the flags and the hidden flip count.

**Proposed proof**

Couple two uniform erased sets among the nonphase carriers as in [[complementary_loss_test]]. If they overlap, retain only their assigned disjoint subsets $A_1,A_2$ as lost systems. Tracing out excess lost coordinates decreases the distance. Write $C_0$ for the remaining common system, of dimension $D_0=2^{(c-l)_+}$.

Given the flip count, the error strings are uniform on the strings of weight $t$. For each computational coordinate $x$ of the $f$ noisy carriers a purification appends the unit vector $$\phi_x=L_t^{-1/2}\sum_{|z|=t}(-1)^{x\cdot z}\lvert z\rangle.$$ Here the binary scalar product is taken modulo two. Put $F_x=\phi_x\phi_x^*$. Orthogonality of the binary characters gives $$\sum_xF_x=2^fI/L_t.$$ Write the initial pure vector as $\sum_x v_x\otimes\lvert x\rangle$, where $v_x$ belongs to $ZA_1A_2C_0$. The marginal on $ZA_i$ and the phase environment is $$\rho_i=\sum_x\rho^{v_x}_{ZA_i}\otimes F_x.$$ Put $\sigma_i=\operatorname{Tr}_Z\rho_i$ and define the positive compression $\sigma_i^x=(I\otimes\phi_x^*)\sigma_i(I\otimes\phi_x)$.

Apply [[spectral_column_test]] at each $x$ with $v_x$ and the two compressed matrices. Let $P_{ix}$ be the resulting projections. Put $$A_i'=\sum_xP_{ix}\otimes F_x,\qquad B_i'=A_i'(A_i'+\lambda I)^{-1}.$$ These are well defined finite matrices and $0\preceq B_i'\preceq I$. Since $A_i'\succeq P_{ix}\otimes F_x$, inverse order gives $$B_i'\succeq(P_{ix}\otimes F_x)/(1+\lambda).$$ Indeed the function $A\mapsto I-\lambda(A+\lambda I)^{-1}$ preserves positive order. Summing its expectations separately on the positive summands of $\rho_i$ shows that the two actual expectations sum to at least $1/(1+\lambda)$.

For the product densities use $B_i'\preceq A_i'/\lambda$. The other inequality of [[spectral_column_test]] gives $$\operatorname{Tr}(B_i'(u_Z\otimes\sigma_i))\le\frac{D_0}{N\lambda}\sum_x\operatorname{Tr}(\sigma_{3-i}^x).$$ The preceding character identity makes the sum $2^f/L_t$. Each product expectation is thus at most $2^{T_n}/(N\lambda)$. Effect discrimination bounds half the trace distance from below by the difference in expectations. Adding the two inequalities and averaging over the coupling proves the first assertion. The construction of $B_i'$ is necessary because the environment vectors for different computational coordinates need not be orthogonal.

On the event $T_n\le R_0-18$, choose $\lambda=2^{-8}$. The lower bound exceeds $31/32$. The conditional version of [[erased_spectator]] and Cauchy–Schwarz give $$\Pr(T_n\le R_0-18)\le0.34^2(32/31)^2<0.13.$$ A report determined by the flags and $t$ supplies no further distinction within the conditional ensemble used here. The detector can depend on that information throughout the argument.

Uses spectral_column_test, complementary_loss_test, erased_spectator

## phase_coding_bound

proposition

For a phase string $z$ of weight $t$ on the $f$ noisy carriers, write $\pi_f(z)=\eta^t(1-\eta)^{f-t}$ and define the random score $$I_n=n-2l+\log_2\pi_f(z).$$ In [[carrier_erasure_model]], for $n\ge k_0$ and $b>0$ there is a deterministic encoding and decoding procedure whose probability of incorrect or rejected recovery is at most $$\beta_b=\Pr(I_n<k_0+b)+2^{-b}.$$ Without additional reports it affords a detector with $\epsilon_2=0$ and $\epsilon_3\le2\alpha\beta_b$. If an additional noiseless private bit reports whether $I_n\ge k_0+b$, then $\beta_b\le qw/g$ suffices for simultaneous exact optimality.

**Proposed proof**

For each mask use the allowed phase set $\mathcal A=\{z\mid I_n\ge k_0+b\}$. Each element has conditional probability at least $2^{k_0+b-n+2l}$, so $$|\mathcal A|\le2^{n-2l-k_0-b}.$$ Apply the restricted syndrome estimate of [[identifiable_erasure_code]]. Conditional on an allowed actual error, the mean probability of a competitor is at most $2^{-b}$. Reject when the syndrome has no unique allowed candidate. Undo a unique candidate otherwise. Averaging over masks and errors supplies a deterministic code with total probability of an error outside the allowed set or a competitor at most $\beta_b$.

Without the private bit the detector may incorrectly decode an error outside the allowed set. Use the recovered register for the ideal third decision whenever a correction is produced and any physical third decision on rejection. The second survivor is unchanged. On every correctly decoded component the third operation is ideal. The difference between two subnormalized positive outputs of trace at most one has trace norm at most two. Multiplying by the graph coefficient $\alpha$ and summing over exceptional components proves the error bound. The remaining survivors can all be stopped at four for this observation criterion.

With the private bit reject every error outside the allowed set. On an affirmative bit reject also every ambiguous syndrome. Every accepted correction is now exact. The bit depends only on the flags and hidden flip count. By the Pauli representation, all event probabilities are independent of the encoded information and their external marginals are preserved up to their probabilities. The rejection probability is at most $\beta_b$. Apply [[pooled_erasure_attainment]].

Uses identifiable_erasure_code, pooled_erasure_attainment, survivor_observations

## erasure_tail_converse

theorem

In the pure erasure model of [[carrier_erasure_model]], let $J$ have the binomial distribution with parameters $n,\nu$. Every finite budget meeting [[survivor_observations]] satisfies $$\Pr(2J\ge n-R_0+6)<0.13.$$ Hence both observation and exact budgets are infinite for $\nu\ge1/2$. In the general model simultaneous exact certification is impossible with any finite register whenever $a\le\nu$.

**Proposed proof**

For pure erasure condition on the loss count in [[erased_spectator]]. Each projected encoding is pure on its graph coordinate and padded carriers. On the displayed event [[complementary_loss_test]] gives conditional mean distance at least $31/32$. The second moment bound yields the claimed probability as in [[phase_environment_test]]. Since $R_0\ge8$, the event includes $2J\ge n$. At $\nu=1/2$ this latter event has probability at least half by symmetry. For larger $\nu$ a coupling by independent uniform random variables shows that the probability cannot decrease.

For the exact assertion with concealed phases, condition on the number of nonphase carriers. If this number is zero then $c=l=0$. Otherwise the conditional clean probability is $a/(a+\nu)\le1/2$. Binomial symmetry and monotonicity give $\Pr(c\le l)\ge1/2$. This contradicts [[exact_phase_support]] for every finite $n$.

Uses carrier_erasure_model, erased_spectator, complementary_loss_test, exact_phase_support, phase_environment_test

## carrier_reliability_law

theorem

In the pure erasure model of [[carrier_erasure_model]] put $c_\nu=1-2\nu$ and $V_\nu=\nu(1-\nu)$. Let $d\to\infty$. For either $n_\circ=n_*$ or $n_\circ=n_{\mathrm{obs}}$, uniformly along sequences with $0<\nu<1/2$ and $\nu R_0\to\infty$, one has $$n_\circ=\frac{R_0}{c_\nu}+\Theta\left(\frac{\sqrt{V_\nu R_0}}{c_\nu^{3/2}}+\frac{V_\nu}{c_\nu^2}\right).$$ The constants in the two sided order bound can be chosen absolute. If $\nu R_0$ stays bounded, then $n_\circ=R_0+O(1)$, with the additive constant allowed to depend on that bound. For $\nu\ge1/2$ no finite budget suffices. The numerical coefficient of the fluctuation correction is not determined.

**Proposed proof**

The impossibility statement is [[erasure_tail_converse]]. For the upper bound let $J$ be binomial with parameters $n,\nu$. Suppose $$nc_\nu\ge R_0+16+64\sqrt{nV_\nu}.$$ Then $n\ge k_0$. Outside the event $J-n\nu>32\sqrt{nV_\nu}$ one has $2J+k_0-n\le-15$. Chebyshev's inequality bounds the event by $1/1024$ for positive variance. At zero variance it is empty. Therefore $$\mathbb E\min(1,2^{2J+k_0-n})\le1/1024+2^{-15}.$$ This is less than $qw/g$ throughout $1/1088\le w\le1/1024$. Apply [[pooled_erasure_attainment]].

Put $A=R_0+16$, $c=c_\nu$ and $V=V_\nu$. The positive root of the sufficient inequality in $\sqrt n$ is $$\frac{64\sqrt V+\sqrt{4096V+4cA}}{2c}.$$ Rounding its square upward gives a sufficient integer. The inequality $\sqrt{s+t}\le\sqrt s+\sqrt t$ bounds this integer by $$R_0/c+O(1/c+\sqrt{VR_0}/c^{3/2}+V/c^2).$$ When $\nu R_0\to\infty$, the term $1/c$ is absorbed by the square root term. When $\nu R_0$ is bounded, $c\to1$ and the upper bound is $R_0+O(1)$.

For necessity [[erasure_tail_converse]] implies $n>R_0-6$. Otherwise its event has probability one. In particular $nV_\nu\to\infty$ along every sequence in the divergent regime. If $nc_\nu-R_0\le\sqrt{nV_\nu}$ along a subsequence, the standardized lower endpoint of the necessary tail event is at most $1/2+3/\sqrt{nV_\nu}$. By [[normal_tail_estimate]] its limiting lower probability exceeds $0.29$, contradicting the bound $0.13$. This argument applies to every sequence in the stated regime.

Write $D'=nc_\nu-R_0$. Eventually $D'\ge\sqrt{nV_\nu}$, so $n\ge R_0/c_\nu$ and $D'\ge\sqrt{V_\nu R_0/c_\nu}$. Also $D'^2\ge V_\nu(R_0+D')/c_\nu$ implies $D'\ge V_\nu/c_\nu$. The maximum of these two bounds is at least half their sum. Division by $c_\nu$ gives the lower order with absolute constants. In the bounded regime $n>R_0-6$ suffices for the stated additive lower bound. The exact construction supplies the upper bound for both budgets.

Uses erasure_tail_converse, pooled_erasure_attainment, normal_tail_estimate, carrier_erasure_model

## hidden_phase_law

theorem

In [[carrier_erasure_model]] suppose $s>0$ and fix $a,\nu,s,\eta$ and the positive tolerance in [[survivor_observations]]. Define binary entropy in bits by $$H_2(\eta)=-\eta\log_2\eta-(1-\eta)\log_2(1-\eta).$$ Put $$C_{\mathrm{ex}}=a-\nu,\qquad C_{\mathrm{obs}}=a-\nu+s(1-H_2(\eta)).$$ If $a>\nu$, the minimum exact budget satisfies $$n_*=R_0/C_{\mathrm{ex}}+\Theta(\sqrt{R_0}).$$ If $a\le\nu$, it is infinite. The exact estimates are uniform in the magnitude of the positive concealed flip probability. If $a\ge\nu$, the minimum observation budget satisfies $$n_{\mathrm{obs}}=R_0/C_{\mathrm{obs}}+\Theta(\sqrt{R_0}).$$ The constants in the last order bound may depend on the fixed noise parameters and tolerance. Both fluctuation orders have strictly positive lower constants. No fluctuation coefficient is asserted.

**Proposed proof**

First consider exact certification for $a>\nu$. The count $W_n=c-l$ is a sum of independent scores $1,-1,0$ with probabilities $a,\nu,s$. Its mean is $nC_{\mathrm{ex}}$ and its variance is $nV$, where $V=a+\nu-(a-\nu)^2>0$. The necessary inequality of [[exact_phase_support]] gives $n>R_0-6$. If $nC_{\mathrm{ex}}-R_0\le\sqrt{nV}/2$ along a subsequence, the standardized lower tail $W_n\le R_0-6$ has limiting lower probability greater than $0.29$ by [[normal_tail_estimate]]. This contradicts the necessary bound. Hence the excess budget is bounded below by a positive multiple of $\sqrt{R_0}$.

For the upper bound choose $n$ to be the ceiling of $R_0/C_{\mathrm{ex}}+A\sqrt{R_0}$ with a sufficiently large fixed $A$. With $b_n=n^{1/4}$ one has $$\mathbb E\min(1,2^{k_0-W_n})\le\Pr(W_n<k_0+b_n)+2^{-b_n}.$$ Chebyshev's inequality makes this smaller than $qw/g$ for sufficiently large $A$ and all sufficiently large $d$. Apply [[pooled_erasure_attainment]]. Both arguments use only the support of the phase distribution, so their constants are independent of $\eta$. For $a\le\nu$ apply [[erasure_tail_converse]].

For the approximate problem the score $I_n$ of [[phase_coding_bound]] is a sum of independent one carrier scores. They are $1$ on clean carriers, $-1$ on erased carriers, $1+\log_2(1-\eta)$ on noisy carriers without a flip and $1+\log_2\eta$ on noisy carriers with a flip. The mean is $nC_{\mathrm{obs}}$ and the variance is $nV_I$ with $V_I>0$, since $s>0$ and $0<\eta<1/2$. For $a\ge\nu$ the mean rate is positive. Choose $n$ to be the ceiling of $R_0/C_{\mathrm{obs}}+A\sqrt{R_0}$. With $b=b_n$, Chebyshev's inequality in [[phase_coding_bound]] gives $2\alpha\beta_b\le\epsilon$ for sufficiently large fixed $A$ and then sufficiently large $d$. This proves the upper bound.

For the converse compare the score with the conditional count in [[phase_environment_test]]. Write $U_n=-\log_2\Pr(t\mid f)$ for the surprisal of the flip count given the noisy count. The identity $\Pr(t\mid f)=\binom ft\pi_f(z)$ gives $$T_n=I_n+(l-c)_++U_n.$$ For every $b>0$, the conditional distribution of $t$ has at most $n+1$ values, whence $$\Pr(U_n>b)\le(n+1)2^{-b}.$$ In particular $U_n/\sqrt n\to0$ in probability. The bound $T_n\le n$ and [[phase_environment_test]] imply $n>R_0-18$.

If $a>\nu$, the probability that $l>c$ tends to zero by Chebyshev's inequality. Consequently $(T_n-I_n)/\sqrt n\to0$ in probability. If $nC_{\mathrm{obs}}-R_0\le\sqrt{nV_I}/2$ along a subsequence, the normal limit and the preceding comparison imply a limiting lower probability greater than $0.29$ for $T_n\le R_0-18$. For example, one may first restrict $U_n$ to at most $n^{1/4}$ and use the normal limit at the resulting displaced endpoint. This contradicts [[phase_environment_test]].

At equality $a=\nu$ put $Y_n=f+\log_2\pi_f(z)$. It is a sum of independent scores, zero off the noisy positions and equal to the two noisy scores on them. Its mean is $nC_{\mathrm{obs}}$ and its variance is $nV_Y$ with $V_Y>0$. Conditional on the noisy positions and flip count, symmetry gives probability at least $1/2$ of $c\le l$, including the case of no nonphase positions. On that event $T_n=Y_n+U_n$. Hence $$\Pr(T_n\le R_0-18)\ge\tfrac12\Pr(Y_n\le R_0-18-n^{1/4})-\Pr(U_n>n^{1/4}).$$ If $nC_{\mathrm{obs}}-R_0\le\sqrt{nV_Y}/2$ along a subsequence, [[normal_tail_estimate]] bounds the limiting lower probability by more than $0.29/2$. This again exceeds $0.13$. In both cases the necessary positive multiple of $\sqrt n$ in the score excess gives a positive multiple of $\sqrt{R_0}$ in the budget excess. The proof at equality uses the conditional symmetry rather than substituting a positive drift approximation at zero drift.

Uses carrier_erasure_model, survivor_observations, exact_phase_support, phase_environment_test, erasure_tail_converse, pooled_erasure_attainment, phase_coding_bound, normal_tail_estimate

## private_noise_bit

theorem

Under the hypotheses of [[hidden_phase_law]] with $a\ge\nu$, allow an additional noiseless private bit after each encoding. The bit may be an arbitrary deterministic function of that cut's flags and hidden flip count, independent of the encoded information. Let $n_{\mathrm{bit}}$ be the minimum peak budget for simultaneous exact optimality in this model. Then $$n_{\mathrm{bit}}=R_0/C_{\mathrm{obs}}+\Theta(\sqrt{R_0}).$$ It suffices to use the bit at the second cut. If instead any such bit is independently corrupted with a probability strictly between zero and one at every finite dimension, the exact budget obeys the unassisted exact conclusion of [[hidden_phase_law]]. In particular at $a=\nu=0$ even a corruption probability $\exp(-d)$ precludes every finite exact budget.

**Proposed proof**

For attainment use $b=n^{1/4}$ and report whether $I_n\ge k_0+b$. This is a function of the flags and flip count alone. Choose $n$ to be the ceiling of $R_0/C_{\mathrm{obs}}+A\sqrt{R_0}$. The mean and variance calculation in [[hidden_phase_law]] and Chebyshev's inequality make $\beta_b\le qw/g$ for sufficiently large $A$ and $d$. The reliable report construction of [[phase_coding_bound]] and the positive split of [[pooled_erasure_attainment]] give exact public operations.

For necessity an exact detector also meets the two observations. The converse of [[phase_environment_test]] permits every report in the stated class, because it conditions already on the full flip count and flags. The approximate lower bound proof of [[hidden_phase_law]] therefore gives the same positive fluctuation order for $n_{\mathrm{bit}}$.

With positive corruption probability strictly below one, both received values have positive conditional probability for every underlying phase string. The support hypothesis of [[exact_phase_support]] applies, independently of how small the corruption probability is. Its converse and the exact lower bound in [[hidden_phase_law]] apply unchanged. The detector can ignore the corrupted bit, giving the corresponding unassisted upper bound when $a>\nu$. For $a\le\nu$ the contradiction in [[erasure_tail_converse]] applies. This includes $a=\nu=0$.

Uses hidden_phase_law, phase_coding_bound, pooled_erasure_attainment, phase_environment_test, exact_phase_support, erasure_tail_converse

## physical_storage_consequence

corollary

There are unital channels reaching exact equilibrium after four collisions for which every isolated optimal reset deadline is attainable with classical storage, while simultaneous exact attainment requires $2\log_2d+O(1)$ noiseless qubits. For independent erasure of any fixed probability $0<\nu<1/2$, the minimum peak physical register has size $$\frac{2\log_2d}{1-2\nu}+\Theta_\nu(\sqrt{\log d}).$$ The same orders are forced by the two survivor observations of [[survivor_observations]]. With no erasures and with clean probability $0\le a<1$, the exact and observation rates in logical qubits per physical qubit are respectively $$a,\qquad 1-(1-a)H_2(\eta).$$ At $a=0$ the exact budget is infinite for every positive concealed flip probability, whereas the observation rate approaches one as $\eta\downarrow0$. A reliable private error indicator of the form in [[private_noise_bit]] restores this latter rate for exact certification. The system dynamics, equilibrium and isolated optimal probabilities are independent of the register noise.

**Proposed proof**

The finite channel and its isolated policies are given by [[finite_exchange_envelope]]. The noiseless lower bound is [[stable_quadratic_peak]] and the upper bound uses a purification of dimension $N$. Since $m=\lfloor d/8192\rfloor$, one has $R_0=2\log_2d+O(1)$. Substitution in [[carrier_reliability_law]] proves the fixed erasure assertion. Setting $\nu=0$ in [[hidden_phase_law]] gives the two indicated rates, with impossibility at zero clean probability. Binary entropy tends to zero as the positive flip probability tends to zero. The indicator assertion follows from [[private_noise_bit]]. These rate statements take the large dimension limit at fixed positive phase error probability before considering the weak noise limit.

The detector has no feedback, so its register losses and phase disturbances cannot alter the free system evolution. The classical isolated policies remain unchanged. The memory requirement arises when one apparatus must make successive public certifications compatible. Exact certification forces it to accommodate even very unlikely concealed disturbances. Fixed accuracy permits the apparatus to exploit their probability distribution. These conclusions concern the specified complete emission access and register noise model. The isolated constructions use the preparation partners and other emitted coordinates explicitly. The two observation estimates establish no lower bound from scalar deadline probabilities alone, and they do not give a success probability independent bound on the conditional state error of a rare individual announcement.

Uses finite_exchange_envelope, stable_quadratic_peak, carrier_reliability_law, hidden_phase_law, private_noise_bit, survivor_observations
