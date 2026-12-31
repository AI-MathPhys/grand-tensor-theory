# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a finite complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful invariant density and put $D(X)=\operatorname{Tr}(X)\omega$. Every step uses a fresh copy of a specified isometric dilation. The detector receives its entire emission, including preparation partners, discarded input coordinates and coherent records of alternative operations. Its initial apparatus is independent of the input and every reference. It acts only on its memory and emissions. There is no feedback into the system. Classical storage, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut is charged. Classical records take values in standard Borel spaces with measurable instrument kernels.

Only the first success time $\tau$ is public. Exact certification means that the operation of $\tau=i$ equals $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{a,b}\lvert a\rangle\langle b\rvert\otimes L(\lvert a\rangle\langle b\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0\mid J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $\Delta_i=p_{i+1}-p_i$, $\mathcal R_i=K^i-p_iD$ and $R_i=J(\mathcal R_i)$. Isolated optimality permits a different exact detector at each specified deadline. Simultaneous exact optimality requires the public successful operation at every $i\ge1$ to be $$(p_i-p_{i-1})D.$$ Every exact minimum budget below imposes this latter requirement, including at times of zero increment.

The peak coherent dimension is the supremum over cuts of the essential supremum of retained dimension on live histories $i<\tau$, tested on $\omega$. Dimension one means classical storage alone. A register of dimension $r$ requires $\lceil\log_2r\rceil$ qubits. An asterisk denotes adjoint. All system and charged register matrices are finite dimensional. Inverses on singular supports act on their ranges. Write $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ for operator, trace and Hilbert–Schmidt norms. Map inequalities denote complete positive order. Write $u_E$ for the uniform density on a space $E$ and $D_f(X)=\operatorname{Tr}(X)f$. Preparation rules on densities extend linearly by input trace.

## normal_tail_estimate

lemma

For each $n$ let $X_{n,1},\ldots,X_{n,n}$ be independent identically distributed centered real variables with variance $v_n>0$ and $|X_{n,1}|\le B_0$ for an absolute constant $B_0$. If $nv_n\to\infty$, their sum divided by $\sqrt{nv_n}$ converges in distribution to a standard normal variable. Write $\Phi$ for its distribution function. The convergence of distribution functions is uniform in the threshold. The limiting probabilities of being at most $-1/4$ and at least $1/4$ both exceed $0.39$.

**Proposed proof**

The third absolute moment is at most $B_0v_n$. Taylor expansion of the characteristic function of one normalized summand gives at fixed real $t$ $$1-\frac{t^2}{2n}+O\left(\frac{B_0|t|^3}{n\sqrt{nv_n}}\right).$$ Raising to the $n$th power gives $\exp(-t^2/2)$.

Add an independent centered Gaussian of variance $\delta^2>0$ to the normalized sum. The characteristic function acquires the integrable factor $\exp(-\delta^2t^2/2)$. The Gaussian Fourier integral and dominated convergence give convergence of the smoothed densities on bounded intervals to the centered Gaussian density of variance $1+\delta^2$. The second moments are $1+\delta^2$, so Chebyshev's inequality controls the tails uniformly. The original distribution function is bounded above and below by the smoothed functions at thresholds displaced by $b>0$, with error at most $\delta^2/b^2$. Let $\delta\downarrow0$ with $b=\sqrt\delta$. Continuity of the Gaussian distribution gives pointwise convergence. A finite grid with arbitrarily small successive Gaussian probability increments and small exterior tails, followed by monotonicity between grid points, gives uniform convergence. The upper tail at $1/4$ exceeds $1/2-1/(4\sqrt{2\pi})>0.39$, and symmetry gives the other tail.

## binomial_moderate_tail

lemma

Let $0<p<1$ be fixed and let $J$ be binomial with parameters $n,p$. Uniformly for $1\le z=o(\sqrt n)$, $$\ln\Pr(J\ge np+z\sqrt{np(1-p)})$$ $$ {}=-z^2/2-\ln z+O_p(1+z^3/\sqrt n).$$ Integer rounding of the endpoint is included.

**Proposed proof**

Write $b_j=\Pr(J=j)$. The ratio $b_{j+1}/b_j=(n-j)p/((j+1)(1-p))$ shows that a mode $j_0$ is within one of $np$. Chebyshev's inequality puts at least a fixed positive probability in an interval of length $O_p(\sqrt n)$ about $np$, giving $b_{j_0}\ge c_p/\sqrt n$. The same ratio formula shows that probabilities within $\sqrt n$ of the mode are at least a fixed positive multiple of the modal probability, since the sum of the absolute logarithmic ratios there is bounded. Summation gives $b_{j_0}\le C_p/\sqrt n$.

For $0\le i=o(n)$, expanding the logarithm of the ratio at $j_0+i$ gives $$\ln(b_{j_0+i+1}/b_{j_0+i})=-i/[np(1-p)]+O_p(1/n+i^2/n^2).$$ Sum to the first integer $j$ at or above the endpoint. This yields $$\ln b_j=-\tfrac12\ln n-z^2/2+O_p(1+z^3/\sqrt n).$$ The ratio decreases with the index. At $j$ it is at most $1-c_pz/\sqrt n$ for all sufficiently large $n$, after adjusting constants on the bounded $z$ range. Geometric summation bounds the tail above by $C_p b_j\sqrt n/z$. For the next $\lfloor c\sqrt n/z\rfloor$ indices the logarithmic ratio has magnitude at most $C_p z/\sqrt n$. These probabilities are at least a fixed positive multiple of $b_j$. Their sum gives the reverse bound with a smaller constant. Taking logarithms proves the assertion.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at deadline $i$, where $$p_i=\lambda_{\min}(B_\omega^{-1/2}J(K^i)B_\omega^{-1/2}).$$ One causal detector attains all these bounds with peak coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$. The peak convention is independent of the faithful test density.

**Proposed proof**

Extend earlier successes to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting all detector outcomes gives $K^i$. Complete positivity of the difference gives the upper bound. Indeed a completely positive map has positive Choi matrix by application to the unnormalized maximally entangled projector. Conversely factoring a positive Choi matrix into vectorized columns and reshaping each column as a Kraus operator gives a completely positive map with the prescribed matrix. The matrix entries determine the map on all matrix units. Conjugating by $B_\omega^{-1/2}$ now gives the eigenvalue formula. Rank gives $p_0=0$.

Applying $\mathrm{id}\otimes K$ proves monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_iB_\omega+R_{i+1}.$$ Retain a purification of the failed operation. After the next emission write its vectorized Kraus columns as a matrix $F$ and concatenate separate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Using the positive eigenvalues and corresponding orthonormal eigenvectors of the common matrix, write $$F=\sum_j\sqrt{a_j}u_jv_j^*,\qquad G=\sum_j\sqrt{a_j}u_jw_j^*.$$ The two families of right singular vectors are orthonormal. On the occupied purifying support send the coordinatewise conjugates of the $v_j$ to those of the $w_j$. Add unused output coordinates when necessary and complete the orthonormal systems to an isometry on the entire incoming memory and emission. Measuring the two column blocks releases success or retains a purification of the new failure. Unoccupied coordinates can have arbitrary trace preserving continuation. A vanishing residual terminates the recursion.

The same argument implements any positive decomposition of a purified operation, including with a nonminimal initial dilation. Equality of Choi matrices gives equality on every reference extension by linearity. In particular the output on a joint input of a public success of weight $q$ is the product of $q\omega$ and the original reference marginal. Since $B_\omega$ is positive definite, maximality makes every nonzero $R_i$ singular. Retaining its support costs at most $d^2-1$ coherent dimensions.

Nonnegative summation of survival indicators proves the mean formula, including infinite means. If $p_i\to1$, each nonzero $R_i/S_i$ is a channel Choi matrix of trace $d$, so $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ fixes $\omega$, hence $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate. If every coefficient vanishes, the upper bound excludes almost sure stopping.

Every measurable history event has a positive input effect. Zero expectation on a faithful density forces that effect to vanish. Apply this observation at each cut and take a countable union.

The single decomposition argument is the finite dimensional purifying realization in [@raginsky], supplied preprint, pp. 7–8, Theorems 3.1 and 3.3. The common dilation of Theorem 4.2, p. 13, has no emission-time restriction. The recursion above, inherited from the supplied calculations, imposes that restriction at each step. No limiting choice of terminal measurements is used.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient in [[reset_model]] can be strictly smaller than the coefficient obtained by optimizing over replacement densities. For a finite classical chain with a positive stationary law, an observer who knows the starting state and observes the current state can attain the common prescribed stationary coefficients at all times with a randomized stopping rule.

**Proposed proof**

Measure a two dimensional input in a fixed basis and prepare the classical distribution in the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing a dominated replacement preserves domination and its mass. The largest common classical mass is the sum of the componentwise minima, equal to $1/2$. Normalizing those minima attains it.

For a transition matrix $P$ with positive stationary distribution $\pi$, put $a_n=\min_{i,j}P^n(i,j)/\pi(j)$. Stationarity makes $a_n$ nondecreasing. For at least two states $a_0=0$. From starting state $i$, the joint mass arriving alive at $j$ at time $n$ is $P^n(i,j)-a_{n-1}\pi(j)$ by induction and stationarity. Stop with probability equal to $(a_n-a_{n-1})\pi(j)$ divided by this mass, using zero at a zero denominator. The numerator lies between zero and the denominator. This proves the common law by induction. For a single state immediate stopping suffices.

The fixed-start induction appears in the supplied Berkeley report of [@aldous], pp. 7–8, Proposition (3.2) and equations (3.5)–(3.6). Its maximal separation is defined on pp. 5–6. Substitution of the common coefficient is the additional classical deduction used here. The fixed stationary quantum program is the singleton specialization of [@doeblin], arXiv v2, p. 11, equation (V.10). The arbitrary physical replacement program is given on pp. 3–4, Proposition III.3 and Corollary III.4, with normalized output first Choi convention, and in [@exclusion], arXiv v3, p. 15, Definition 7, with input first convention. The Hermitian alternative in Appendix B, p. 99, equations (B.21)–(B.25), need not give a physical replacement.

Uses reset_model

## spectral_column_test

lemma

Let $v$ be a possibly subnormalized pure vector on $Z'\otimes A_1\otimes A_2\otimes C_0$, with $\dim Z'=M$ and $\dim C_0=D_0$. Let $\sigma_1,\sigma_2$ be arbitrary positive matrices on $A_1,A_2$, respectively. There exist projections $P_i$ on $Z'\otimes A_i$ such that, writing $\rho^v_{Z'A_i}$ for the corresponding marginal of $vv^*$, $$\sum_{i=1}^2\operatorname{Tr}(P_i\rho^v_{Z'A_i})\ge\|v\|^2,$$ $$\operatorname{Tr}(P_i(u_{Z'}\otimes\sigma_i))\le D_0\operatorname{Tr}(\sigma_{3-i})/M.$$ The matrices $\sigma_i$ need not be marginals of $v$.

**Proposed proof**

Choose eigenbases of $\sigma_1,\sigma_2$ with eigenvalues $a_j,b_k$. Decompose $v$ into columns on $Z'A_1$ indexed by $k$ and a basis coordinate of $C_0$. From each column retain the $A_1$ coordinates satisfying $a_j\le b_k$. Let $P_1$ project onto the span of these truncated columns. If $v'$ is the truncation of $v_0$, then $\langle v',v_0\rangle=\|v'\|^2$. Since $v'$ lies in the range of $P_1$, one has $\|P_1v_0\|^2\ge\|v'\|^2$. Thus the actual expectation captures at least the squared mass of the indicated coordinates.

Order the columns by increasing $b_k$ and apply Gram–Schmidt, omitting zero remainders. Each new orthonormal vector uses only coordinates with $a_j\le b_k$, because all preceding columns do. Its expectation under $u_{Z'}\otimes\sigma_1$ is at most $b_k/M$. There are at most $D_0$ columns for each $k$. Summing proves the first product bound. Interchange the systems and truncate using $b_k<a_j$. The second construction gives the other product bound. The two coordinate events partition all squared mass, including ties and zero eigenvalues.

Uses reset_model

## adverse_mask_fidelity

lemma

Fix $0<p<1/2$. Let $v$ be any unit vector on a space $Z$ of dimension $N$, on $r_0\le n$ qubits and on an additional space of dimension $D\ge1$. Erase each of the qubits independently with probability $p$, calling the erased set $L$. Let $H_L'$ be the marginal of $vv^*$ on $ZL$, $\sigma_L=\operatorname{Tr}_Z H_L'$ and $U_L=u_Z\otimes\sigma_L$. For $b>0$ put $$E_b=\{r_0-2|L|+\log_2D\le\log_2N-b\}.$$ Set $a_0=p/(1-p)$ and $R_0=\min(a_0/2,b/(10n))$ for $n\ge1$. Then $$\mathbb E[1_{E_b}\|\sqrt{H_L'}\sqrt{U_L}\|_1]\le2^{-b\theta/4},$$ where $\theta=\ln(1/a_0)/\ln(1/R_0)$. The estimate is uniform over $r_0,N,D,v$ for the fixed $p$. In particular for $D=1$ and $b=n^{1/4}$ the expectation tends to zero. The constants need not be uniform as $p$ increases to $1/2$.

**Proposed proof**

Write $v$ as an amplitude matrix $A$ for the split $ZL$ and its complement. Polar decomposition supplies a vector $w_L$ on the same full space whose $ZL$ marginal is bounded by $U_L$ and whose overlap with $v$ equals $\|\sqrt{H_L'}\sqrt{U_L}\|_1$. Indeed maximize the real trace pairing of $A$ with $\sqrt{U_L}C$ over rectangular contractions $C$. The maximum is $\|A^*\sqrt{U_L}\|_1$, equal to the displayed root fidelity. Set $w_L=0$ outside $E_b$. Every vector so obtained has norm at most one.

For two adverse masks $L,L'$ let $j=|L\cap L'|$. Assign shared sites to the first mask, so $A_1=L$ and $A_2=L'\setminus L$ are disjoint. Their common complement including the additional register has dimension $$D_0=D2^{r_0-|L|-|L'|+j}\le N2^{j-b}.$$ The marginal of $w_L$ on $ZA_1$ is dominated by a uniform $Z$ factor times a density on $A_1$. The analogous assertion for $w_{L'}$ on $ZA_2$ follows by partial trace. Diagonalize the two dominating densities with eigenvalues $a_i,b_k$. Write their reference-valued vector entries, indexed also by a common complement coordinate $c$, as $\sqrt{a_i/N}g_{ikc}$ and $\sqrt{b_k/N}h_{ikc}$. Use zero entries on null eigenspaces. For each $k,c$, marginal domination gives $\sum_i\|g_{ikc}\|^2\le1$ by conjugating the outer product of that column by the inverse square root of its dominating marginal. Likewise $\sum_k\|h_{ikc}\|^2\le1$ for each $i,c$. Cauchy–Schwarz gives $$|\langle w_L,w_{L'}\rangle|\le D_0/N\le2^{j-b}.$$ Indeed the two squared sums in the inner product estimate are bounded by $\sum_{k,c}b_k=D_0$ and $\sum_{i,c}a_i=D_0$, with the common factor $1/N$. This reasoning also applies to any vectors of norm at most one having the same marginal dominations.

Couple the Bernoulli masks independently across sites with correlation parameter $z$. The four probabilities at one site for two losses, first only, second only and neither are $$p^2+zp(1-p),\quad p(1-p)(1-z),$$ $$p(1-p)(1-z),\quad(1-p)^2+zp(1-p).$$ Their product defines a polynomial $f(z)=\mathbb E\langle w_L,w_{L'}\rangle$, extended to complex $z$. Expand the vector valued function $L\mapsto w_L$ in products of centered normalized Bernoulli coordinates. A product indexed by a subset pairs only with the identical subset, contributing $z$ to the power of its cardinality times the squared norm of its coefficient. Thus $$f(z)=\sum_{j=0}^{r_0}b_j'z^j,\qquad b_j'\ge0,\quad\sum_jb_j'\le1.$$ In particular $|f|\le1$ on the closed unit disk.

At $z=-a_0$ the probability of a double loss vanishes. Taking absolute values in the product formula and weighting double losses by two gives $$|f(z)|\le2^{-b}(1+5p(1-p)|z+a_0|)^n.$$ The single-site bound follows from the four affine weights and their values at $-a_0$. Put $\psi(w)=(w-a_0)/(1-a_0w)$. On $|w|\le R_0$, one has $|\psi(w)+a_0|\le2R_0$. Hence $|f(\psi(w))|\le2^{-b}e^{b/4}\le2^{-b/2}$. On the outer circle $|w|=1$ the modulus is at most one. The maximum principle on the annulus, applied to the logarithm of the modulus minus the harmonic interpolation of these bounds in $\ln|w|$, gives $$f(0)=f(\psi(a_0))\le2^{-b\theta/2}.$$ Zeros cause no difficulty since the logarithm tends to minus infinity there. Equivalently one may apply the maximum principle away from small disks around the zeros and then shrink those disks.

Independent masks correspond to $z=0$, so $f(0)=\|\mathbb E w_L\|^2$. Pairing the mean with $v$ proves the estimate. At $b=n^{1/4}$, $b\theta$ tends to infinity for fixed $p$. The argument does not divide by the adverse event probability and is uniform over the dimensions and input vector stated in the lemma.

Uses reset_model

## survivor_tree

proposition

Fix a finite horizon and prescribed public successful operations in [[reset_model]]. A realization of coherent dimension at most $r$ exists exactly when there is a measurable tree of positive Choi matrices with root $J(\mathrm{id})$ satisfying the following conditions. At a live node $v$ with matrix $X_v$, let $\mu_v$ be a probability kernel on private survivor labels, let $X_{v,w}$ be the measurable matrix density of its surviving children and let $Y_v$ be its successful part. Require $$(\mathrm{id}\otimes K)X_v=Y_v+\int X_{v,w}\,d\mu_v(w).$$ Every live child has rank at most $r$ almost everywhere. At each level the integral of $Y_v$ against the preceding product of kernels is the prescribed public success Choi matrix. Conditions on nodes hold almost everywhere for the corresponding path measures. The same assertion holds for measurable bounds on coarse private histories when each refinement inherits the width of its coarse history. A consistent infinite tree implements the corresponding infinite law.

For a finite horizon and finite classical refinements, optimizing the fixed strategy memory criterion of [@memory], supplied preprint, pp. 5–6, Proposition 3 and Theorem 3, over compatible detectors gives this resource optimization. Equality of the public operations after connection to the channel does not require equality of the detector strategies on arbitrary free emission inputs.

**Proposed proof**

Purify the independent initial apparatus and resolve discarded operations mathematically into Kraus coordinates. Apply the detector to a maximally entangled input and reference of full input rank. Condition on the classical history and the additional mathematical refinements. The retained memory coordinates on a refined survivor are columns of a purification of its Choi density. Their number bounds its rank. Continue the unchanged detector on every refinement, using only its actual classical information. Linearity preserves the public law. The charged width is that of the actual history. Forgetting the next outcomes gives free continuation at every node.

For general records choose a dominating probability kernel by normalizing the trace measure of the surviving operation at a node of positive survivor mass. Use a zero density and an arbitrary probability kernel when that mass vanishes. Scalar disintegration and polarization of the finitely many matrix entries give measurable matrix densities. Positivity follows almost everywhere by testing a countable dense set of vectors. Weighted node densities need not individually be trace nonincreasing.

Conversely retain a purification of the selected matrix and its private label. Measurable spectral factors can be chosen by ordering eigenvalues and applying Gram–Schmidt to projected coordinate vectors within each eigenspace. The factor of the survivor integral has square integrable column coordinates over the next label space. The equality at the node gives the support isometry of [[causal_envelope]] into the direct sum of the success coordinates and the direct integral of survivor coordinates. The occupied incoming support is finite dimensional. Extend its isometry by adjoining unused coordinates. Compression of the projection for a measurable set of output labels gives a positive effect bounded by the identity. These effects sum to the identity on the incoming space. Keeping the corresponding survivor coordinates realizes the required instrument and widths. Integrating successive events from the root gives the physical path operations.

For the comparison with the fixed strategy theorem, expose the successive emission inputs and timely public flags as free detector wires. Complete stopped paths by deterministic dummy steps. Proposition 3 of [@memory], pp. 5–6, requires positive full continuations summing to the prescribed deterministic strategy, deterministic normalization after the chosen cut and prefix rank at most the allowed quantum dimension. Theorem 3, p. 6, requires nested refinements satisfying these conditions simultaneously. Given such a realization, record the classical prefix labels, refine the private discards, and connect its inputs to the successive fixed dilations. Conditional deterministic continuation gives the node equality above. The purified prefix memory supplies at most the prescribed number of columns. Summing over future labels recovers the specified public operations. This proves the implication from each compatible bounded strategy to the tree.

In the reverse direction the preceding support construction makes an instrument on the actual memory and each fresh emission. Its trace preserving extension off the occupied support defines a strategy on arbitrary free detector inputs. Resolve all its discards into private Kraus labels. A refined live prefix has one vector of amplitudes with at most the prescribed number of retained coordinates, so its prefix Choi rank is at most that number. Continuing the actual instruments and summing later labels gives deterministic continuation from that prefix. The refined full strategies sum to the constructed deterministic detector. These are the positive refinements required by the fixed strategy criterion. Connecting this detector gives the prescribed public operations, although the detector on free inputs can differ from another realization of those operations. The single cut version follows by imposing the bound only at the selected cut.

This reduction uses full access to the purifying emissions in its reverse direction. The construction of deterministic sequential networks from normalized prefixes in [@lite07f2e6c24], supplied preprint, p. 7, Theorem 3, gives the corresponding finite network realization. Its rank bounds on p. 8 are upper bounds for a chosen dilation. A terminal measurement as in Theorem 10, p. 17, does not itself impose timely public flags. The measurable construction above supplies the general record formulation directly. A consistent infinite tree specifies an instrument at every finite history. No interchange of a horizon limit and memory minimization is asserted.

Uses reset_model, causal_envelope

## private_refinement

lemma

For a pure reference and input test, a surviving density admits a decomposition into column matrices $X_j$ with contributions $X_jX_j^*$ and masses $\|X_j\|_2^2$. Their widths are bounded by the actual retained dimensions on the respective histories. Mathematical refinements can be propagated through the unchanged detector. Future outcomes are positive summands of the corresponding free continuations. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ If a stack of pure components is projected with total squared loss $v$, the square roots of the probabilities of any continuation event before and after projection differ by at most $\sqrt v$. These assertions allow an inaccessible spectator undergoing identity evolution.

**Proposed proof**

Apply the refinement argument of [[survivor_tree]] to the chosen pure test, keeping inaccessible systems on the reference and system side of the factorization. Factor a positive block matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz give the cross inequality. Scalar Cauchy–Schwarz gives the corresponding integrated bound in terms of the total diagonal masses. Stack pure vectors in orthogonal summands, using a direct integral for continuous records. A continuation event acts by a contraction on this stack, by dilation of the instrument followed by projection onto the event. The reverse triangle inequality proves the final estimate. The refinement leaves the physical detector's information unchanged.

Uses survivor_tree

## exchange_graph

lemma

Let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify a reference $F$ and the second factor $O$ of $B$ with $\mathbb C^m$. Let $S$ exchange $F,O$ and put $Z=F\otimes O$. With the bit on the output define the isometry $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2.$$ There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and let $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$.

For a normalized joint density $\xi$ on $FBL$, with $L$ any finite inaccessible spectator, put $\rho=(\mathrm{id}_{FL}\otimes E)\xi$ with factors reordered. Define $$\delta=\|\rho-\xi_{FL}\otimes u_B\|_1,$$ $$D'=\|\rho-u_F\otimes u_B\otimes\xi_L\|_1.$$ If $v=\operatorname{Tr}(((I-GG^*)\otimes I_L)\xi)$, then $D'\le2\delta+4\sqrt v$. For $\xi=GHG^*$ supported on the graph, $$D'=\|H-u_Z\otimes H_L\|_1.$$ Without a spectator, a graph density of rank at most $r$ has $\delta\ge1-r/N$.

**Proposed proof**

The diagonal bit blocks of $R$ are $I/(2N)$. Its reference marginal is $u$, so Choi factorization gives a channel. Dephasing yields $u\otimes u_B$. Taking the reference trace of the off diagonal blocks gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates.

Let $J$ flip the bit and exchange $F,O$. Its positive eigenspace is the range of $G$. The diagonal blocks of $\xi$ in the two eigenspaces have traces $1-v,v$. The cross inequality in [[private_refinement]] gives $$\|\xi-J\xi J\|_1\le4\sqrt{v(1-v)}.$$ Taking marginals gives $\|\xi_{FL}-\xi_{OL}\|_1\le4\sqrt v$. Tracing the reference and bit in the definition of $\delta$ gives $\|\xi_{OL}-u\otimes\xi_L\|_1\le\delta$. The triangle inequality proves the assertion for $D'$.

On the graph the two dephased blocks are $H/2$ and $SHS/2$. Their distances from the corresponding uniform product are equal. Without a spectator the kernel of a rank $r$ density has uniform mass at least $1-r/N$. Testing the traceless difference on this kernel gives trace norm at least $2(1-r/N)$. The bound for $\delta$ follows.

The ensemble definition and maximally entangled overlap bound in [@schmidt], supplied preprint, pp. 1–2, Definition 1 and Lemma 1, concern individual bipartite densities with bounded component Schmidt ranks. The estimate here concerns the dephased output of a specified channel on a surviving density and remains valid with an arbitrary inaccessible spectator. The relation to physical memory requires the instrument refinement in [[private_refinement]].

Uses reset_model, private_refinement

## finite_exchange_model

definition

Fix integers $k\ge1$, $m\ge16$ and $8192k^2m\le d\le8704k^2m$. Use [[exchange_graph]]. The equilibrium is $\omega=I/d$. Orthogonal sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$, respectively. Put $$x=m/d,\quad y=2x,\quad j=12x,\quad w=8x,$$ $$t_0=1-33x,\quad\alpha=1/(16k),\quad\lambda_F=1-\alpha,$$ $$q=7/8,\quad e=1-q,\quad h=qw,\quad g=e+h.$$ Set $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z_0=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$.

For $a,b>0$ and $\varepsilon\in\{-1,1\}$ let $L(a,b,\varepsilon)$ have diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$. Define $$W=D_{q\omega_0}+L(h,g,1),$$ $$W_X=L(9/16,7/16,-1)\operatorname{Tr}_{\mathrm{tag}}.$$ The collision channel measures the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda_FD+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a fresh complete isometric dilation at every collision. The fixed increment experiment has $k=1$. The capacity experiments use $m=2^r$ and $d=8192k^2m$.

Uses reset_model, exchange_graph

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients from deadline zero through four are $0,0,\lambda_F,\lambda_F+\alpha q,1$. Every isolated deadline admits a classical optimal detector. There is a simultaneously optimal exact detector of peak coherent dimension at most $N=m^2$. This detector uses dimension $N$ only at the second cut on initial sector $A$.

**Proposed proof**

Attach the sector vectors with coordinates $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map of trace multiplier $a+b$. All channel rules preserve trace. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The equation for $\theta_0$ cancels the stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded by $1/2,3\alpha/2,27/32,e/4+21/32$, respectively. Their supports are disjoint by sector. Since $x\le1/8192$, this proves $t_0\theta_0\succeq0.15\omega$. Its trace is $t_0$. Thus the preparation is positive and the channel fixes the uniform density.

After $W$ or $W_X$ one further collision gives replacement on every input. It removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ using [[causal_envelope]]. Discard the purification of this failure immediately. Its output is supported on $P$, which resets at the next collision regardless of correlations. Testing output sector $Q$ on initial $A$ gives the upper bounds at the first three positive deadlines, since the respective free probabilities of $Q$ are $0,\lambda_Fw,(\lambda_F+\alpha q)w$.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are replaced at one. Each schedule can be thinned to the proposed law by withholding scalar replacements, which remain stationary. Only classical choices need be retained.

On $T_0$ write $F_i=K^{i-1}\theta_0-p_i'\omega$ for the proposed coefficients $p_i'$. The sector rules give $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ The inequalities $xs_0\preceq3\omega/4$ and $xu_P\preceq\omega/8$ give $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. Writing parentheses for sector mass, one has $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$. The first returning preparation therefore supplies $F_2$, and the next supplies $F_3$, since $0.15>1.001e$. A preparation partner realizes a positive subdensity by the transposed effect obtained by conjugating that subdensity with the inverse square root of the available density on its support. The preparations are block diagonal, so the returning sector can be recorded classically. Accept the complementary mass at each step. These calculations also prove the fourth collision identity on every initial sector.

For isolated classical attainment only the third collision on $A$ requires a different construction. Choose uniformly a vector $v$ in an orthonormal basis of the graph range. In $X$ take the corresponding vector with an independent uniform tag basis vector and a random sign on its second bit coordinate, denoting it by $v_X$. The averaged density of $v_X$ is $u\otimes u_X$, since the sign dephases $R$. After tracing the tag, $E$ and $T$ give the same respective operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa_0=16\alpha\sqrt{hg}/\sqrt{63}$. The inequality $\kappa_0\le\lambda_Fj$ reduces to $$g\le1296\lambda_F^2k^2x.$$ Its left side is at most $1/8+7/8192$ and its right side is at least $1296(15/16)^2/8704$.

At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt{\kappa_0}v_X$ with equal signs. Its mean outer product is $\alpha R+\kappa_0u\otimes u_X$. Complete the remaining positive replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. The support isometry of [[causal_envelope]] realizes the ensemble with only its classical description retained.

At three the terminal cross blocks cancel because $\kappa_0\sqrt{63}/16=\alpha\sqrt{hg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select that failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$. The pooled successful operation has the prescribed third deadline weight. The remaining isolated deadlines use the replacement flag or certain success. Equality of the pooled Choi matrices proves the required statements on every reference extension. Initial sector measurement removes all input cross blocks, so the sector policies combine into the full public operations.

Uses finite_exchange_model, exchange_graph, causal_envelope

## terminal_partial_recovery

lemma

Consider a sequence of ensembles of normalized graph components after erasure in [[finite_exchange_model]], with graph density $H$ on $ZL$, inaccessible lost system $L$, and $U=u_Z\otimes H_L$. Suppose a collection of components of total probability $p_0$ satisfies $$\mathbb E[1_{\mathrm{collection}}\|\sqrt H\sqrt U\|_1]=o(1).$$ A selected failure on each component is a positive operator dominated by its full free third continuation, including the spectator. If it has zero $Q$ mass componentwise, its total $P$ mass from the collection is at most $g(p_0/2+o(1))$. The expectation is over the whole ensemble. The estimate is uniform in the spectator dimension and permits different selections on different components.

**Proposed proof**

Identify the two graph factors. Put $M=(H_{FL}+H_{OL})/2$ with the single factor marginals identified on the same space. Let $D_i$ be $M$ on graph factor $i$ and $L$, tensored with the uniform density on the other factor. Dephase the terminal bit for the estimate and undo the exchange in its second block. After tracing the independent tag, the two terminal diagonal blocks for bit $i$ are $h(H+D_i)/4$ and $g(H+D_i)/4$. Their cross block is $\sqrt{hg}(H-D_i)/4$. These formulas follow by substitution into [[finite_exchange_model]].

A positive failure of zero $Q$ mass has zero cross block. Apply the row operator with entries $-\sqrt{g/h}(2X-I)$ and $I$ to its domination by the free terminal density. Its selected $P$ block is unchanged. The trace of that block divided by $g$ is bounded by $$\|(I-X)\sqrt H\|_2^2+\|X\sqrt{D_i}\|_2^2$$ for every matrix $X$ on $ZL$. This is the elementary positive block minimization. In general, for positive diagonal blocks $A,B$ and upper cross block $C$, the largest positive subtractable lower block is $B-C^*A^\dagger C$, where the inverse acts on the range. Positivity implies that $C$ has range in the range of $A$, as follows by testing against its kernel. Completing the quadratic form on that range proves the formula. Equivalently the displayed trace minimization has the parallel-sum form obtained by completing the square with $H+D_i$. The following estimate uses the relation between both choices of $D_i$ and the same $H$.

Let $F$ be the positive spectral projection of $H-U$. Write $e_1=\operatorname{Tr}((I-F)H)$ and $e_2=\operatorname{Tr}(FU)$. Their sum is at most $\|\sqrt H\sqrt U\|_1$. To verify this, put $A=\sqrt H$ and $B=\sqrt U$. Testing $H-U$ with the sign of $A-B$ gives $$\|H-U\|_1\ge\operatorname{Tr}(|A-B|(A+B)).$$ In an eigenbasis of $A-B$ the last trace is at least $\operatorname{Tr}(A-B)^2$. Thus $1-\|H-U\|_1/2\le\operatorname{Tr}(AB)\le\|AB\|_1$.

Let $L_i'$ be the partial trace of $F$ over the other graph factor divided by $m$, with the two resulting spaces identified. For $\delta>0$ take $P$ to be the spectral projection of $L_1'+L_2'$ above $\delta$, and let $P_i$ be its lift to factor $i$ and $L$. Put $A_0=\operatorname{Tr}(PM)$. Then $$\|F(I-P_i)\sqrt{D_i}\|_2^2\le\delta,$$ $$\operatorname{Tr}(P_{3-i}D_i)\le2e_2/\delta.$$ The first expression equals $\operatorname{Tr}((I-P)L_i'(I-P)M)$. The second is $\operatorname{Tr}(P(u\otimes H_L))$, bounded by the expectation of $(L_1'+L_2')/\delta$ in that density. The projections need not commute with the spectator marginal.

Use $X_i=F(I-P_i(I-P_{3-i})/2)$. Orthogonality of $F$ and $I-F$ gives $$\sum_i\|(I-X_i)\sqrt H\|_2^2\le2e_1+(1-A_0)/2.$$ Here $\sum_i\operatorname{Tr}(P_iH)=2A_0$, and contraction by $FP_i$ bounds the last squared terms by the corresponding complements of $P_{3-i}$. Expanding $X_i=F(I-P_i)+FP_i/2+FP_iP_{3-i}/2$ gives $$\|X_i\sqrt{D_i}\|_2\le\sqrt\delta+\sqrt{A_0}/2+\sqrt{2e_2/\delta}/2.$$ The sum of the two squared bounds is at most $A_0/2$ plus a term whose integral on the collection tends to zero. Indeed let $r_1$ be the integrated root fidelity there and choose $\delta=\sqrt{r_1}+1/n$ along a sequence indexed by $n\to\infty$. Then $\delta\to0$ and $r_1/\delta\to0$. Cauchy–Schwarz bounds the integrated square root terms by the square roots of the integrated quantities. Combining the two parts and integrating gives $p_0/2+o(1)$. Every estimate preceding integration is dimension independent. This proves the asserted bound on total selected mass.

Uses exchange_graph, finite_exchange_model, private_refinement

## survivor_observations

definition

In [[finite_exchange_model]] let $G_i$ be the unnormalized surviving reference and system density at cut $i$ on a normalized maximally entangled input between $F$ and $A$. For $k=1$ the reference criterion at tolerance $0<\epsilon\le10^{-12}$ is $$\|G_2-\alpha R\|_1\le\epsilon,$$ $$\|G_3-\alpha e u\otimes u_P\|_1\le\epsilon.$$ Each observation terminates its tested run.

For the population criterion prepare $u_A$ independently of the detector. Choose privately whether to observe at two or three. Let $r_i(H)$ be the probability of survival through $i$ and detection in sector $H$ at that observation. Write $b=r_2(B)$, $o=r_2(B^\perp)$ and $z=r_3(P^\perp)$. For $k=1$ put $$W_{\mathrm{pop}}=r_3(P)-3b/32-10^4(o+z).$$ The population criterion is $W_{\mathrm{pop}}\ge1/512-10^{-6}$.

The terminal criterion for general $k$ uses the same preparation and a binary measurement at three with effects $(I\pm(P-Q))/2$, where sector symbols in operators denote projections. Write $\zeta=\pm1$ for the outcome, $t_i=\Pr(\tau>i)$ and $d_i=\mathbb E[\zeta 1_{\tau>i}]$ for $i=2,3$. Continue the system freely to this measurement after any earlier success. Set $L_k=512k^2$ and $$W_k=((L_k+1)d_3-(L_k-1)t_3)/2$$ $$ {}-3t_2/32-L_k(t_2-8d_2).$$ The assigned terminal criterion is $$W_k\ge1/(512k)-10^{-6}/k^2.$$ The ideal score criterion replaces the right side by $1/(512k)$. These observation criteria impose no exact identity on successful operations. The dynamics and emission access are trusted. The detector receives no information about the observation choice before the relevant decisions. Statistical statements concern independent preparations and independent repetitions of a fixed detector.

Uses finite_exchange_model, finite_exchange_envelope

## partial_recovery_example

proposition

In the terminal graph problem of [[terminal_partial_recovery]] there are pure encodings with a lost subsystem for which the root fidelity with the uniform product tends to zero, yet a failure of zero $Q$ mass can select half the available $P$ mass. Vanishing product fidelity on an individual component therefore does not imply vanishing selectable terminal failure.

**Proposed proof**

Let $m$ tend to infinity through powers of two. Encode the graph purification basis $\lvert i j\rangle$ by the isometry $$\lvert i j\rangle\longmapsto(\lvert0,i\rangle\lvert j\rangle+\lvert1,j\rangle\lvert i\rangle)/\sqrt2.$$ Orthogonality of the flag values and basis vectors verifies the isometry. Lose the last register and retain the first register and flag. Let $A_i$ be the maximally entangled density on graph factor $i$ and the loss, tensored with the uniform density on the other factor. Tracing the accessible coordinates gives $H=(A_1+A_2)/2$. Its loss marginal is uniform. Its rank is at most $2m$, whereas the product comparison is uniform in dimension $m^3$. Cauchy–Schwarz on its eigenvalues bounds the root fidelity by $\sqrt2/m$.

In the notation of [[terminal_partial_recovery]], $H\succeq A_i/2$ and $D_i\succeq A_i/2$. For the second inequality $M$ is the average of a maximally entangled density and the uniform product density on a factor and the loss. The terminal block expression is a sum of positive terms linear in $H$ and $D_i$ separately. Replacing both by $A_i/2$ gives a positive lower block with zero cross part and $P$ diagonal $gA_i/4$. This diagonal alone is a selectable positive failure for bit $i$. Summing over the two bits gives mass $g/2$. The independent tag can be restored throughout. The accessible register and fresh emission purify the reference, system and lost subsystem, so the support isometry of [[causal_envelope]] implements the split. This example concerns an individual pattern. It supplies no simultaneous random mask coding theorem.

Uses terminal_partial_recovery, causal_envelope

## population_budget

lemma

Under the terminal criterion of [[survivor_observations]], purify $u_A$ mathematically using $F$. Let $\mu$ be the second surviving mass inside $B$ orthogonal to the exchange graph. Let $s_P$ be the mass of third success on $P$ and $f_Q=r_3(Q)$. Then $$0.0608/k<b\le\alpha+\lambda_Fy,\qquad\mu\le\lambda_Fy/2,$$ $$s_P+(L_k-2)o+L_kf_Q\le A_k,$$ where $$A_k=\alpha h+(g-3/32)\lambda_Fy+10^{-6}/k^2.$$ In particular $A_k=O(k^{-2})$ and $o+f_Q=O(k^{-4})$ with absolute constants. For $k=1$ either population criterion gives $$\mu<0.000115,\qquad s_P+510o+512f_Q<0.0000618.$$ Both ideal scores at $k=1$ equal $1/512$. The reference criterion implies both population criteria at $k=1$.

**Proposed proof**

The purification changes no event probability on the detector and system. By [[private_refinement]] the second surviving density is dominated by the free second density $\alpha R+\lambda_Fu\otimes\omega$. Its $B$ mass is at most $\alpha+\lambda_Fy$. The graph has rank $N$ in dimension $2N$, so the complementary mass is at most $\lambda_Fy/2$.

Free continuation of $B$ has $P$ mass $gb$. The exterior sectors contribute at most $o$. The channel sector measurement removes all cross terms in this free continuation. Thus $r_3(P)+s_P\le gb+o$. Substitution into $W_{\mathrm{pop}}$ at $k=1$ gives $$s_P+9999o+10^4z\le A_1$$ and $(g-3/32)b\ge1/512-10^{-6}$.

For the terminal measurement the free contrast $P-Q$ on $B$ is $e=1/8$. Its largest expectation on the other initial sectors is $5x/(4t_0)$. Indeed the contrast vanishes from $A,Y,Q,P$, equals $-1/8$ from $X$, and the balancing formula gives $5x/(4t_0)$ from $T_0$. Forgetting the third decision on second survivors yields $$d_2\le b/8+5xo/(4t_0).$$ The first term of $W_k$ equals $r_3(P)-L_kf_Q$ minus $(L_k-1)/2$ times the surviving mass outside $P,Q$. Using $10L_kx/t_0<1$ gives $$W_k\le(g-3/32)b-s_P-(L_k-2)o-L_kf_Q.$$ Since $g-3/32=1/32+h$ and $\alpha/32=1/(512k)$, substitution of the upper bound on $b$ proves the budget. The lower bound on $b$ follows from $g-3/32\le1/32+7/8192$ and the threshold. At $k=1$ substitution gives $A_1<0.0000618$.

Under simultaneous optimality the second survivor is $\alpha R$ and the third survivor is $\alpha e u\otimes u_P$. Consequently $d_2=\alpha/8$ and $W_k=\alpha(e-3/32)=1/(512k)$. Under the reference criterion each population differs from its ideal value by at most $\epsilon$. The terminal contrast at two is a norm one test on the free continuation of $G_2$, and the terminal contrast at three is a norm one test on $G_3$. Trace norm contractivity bounds both contrast errors by $\epsilon$. The two score errors are below $20002\epsilon$ and $5200\epsilon$, respectively. These are smaller than $10^{-6}$.

Uses survivor_observations, private_refinement, finite_exchange_envelope

## memory_channel_model

definition

A physical memory is a fixed finite dimensional quantum channel $\mathcal N$. At each live cut the detector completes that cut's public decision before encoding. It may use at most $n$ independent parallel copies of $\mathcal N$ to convey quantum information to the next step. The copies are fresh at different cuts. Arbitrary encoding, decoding, discarded coordinates and classical conditioning are permitted. There is no quantum bypass, shared entanglement across the cut or additional noise report. Input and output dimensions of $\mathcal N$ may differ.

Let $e_n(j)$ be the infimum of entanglement infidelity for transmitting $j$ qubits through $\mathcal N^{\otimes n}$ with trace preserving encoding and decoding. Entanglement infidelity is one minus the expectation of the normalized maximally entangled projector after transmitting one half of its pure state. The capacity $Q(\mathcal N)$ is the supremum of rates $R$ for which $\lfloor nR\rfloor$ qubits can be transmitted with infidelity tending to zero. No classical side channel is included in this definition of capacity.

In the capacity experiments of [[finite_exchange_model]] put $\ell=2r=\log_2N$. Let $n_1(k,r)$ and $n_1^0(k,r)$ be the minimum peak numbers of uses meeting the assigned and ideal terminal score criteria of [[survivor_observations]], respectively. Let $n_2(k,r)$ be the minimum peak number of uses realizing public successful operation $(p_i-p_{i-1})D$ at every $i\ge1$. An impossible budget is infinity and division by infinity gives zero. Variable lengths can be padded to the peak length by independent dummy inputs whose outputs are ignored.

Uses finite_exchange_model, survivor_observations

## erased_spectator

lemma

Refine second survivors before memory noise as in [[private_refinement]], project onto their actual sector $B$ and normalize the resulting ensemble by its total mass $b$. Allow any trace preserving memory channel with an inaccessible purifying environment $L$. One may condition on noise labels whose distribution is independent of the encoded component and whose conditional evolutions are trace preserving. Conditional on a pure encoded component and such labels, define $\xi,\delta,D',v$ as in [[exchange_graph]] after tracing the accessible apparatus. Let $s',f'$ be its successful $P$ mass and failed $Q$ mass at three. Expectations use the normalized projected ensemble. Then $$\delta\le2(\sqrt{s'/g}+\sqrt{f'/h}),$$ $$\sqrt{b\mathbb E s'}\le\sqrt{s_P}+\sqrt o,$$ $$\sqrt{b\mathbb E f'}\le\sqrt{f_Q}+\sqrt o,\qquad\mathbb E v=\mu/b.$$ Under the terminal criterion, $$\mathbb E(s'/g+f'/h+v)=O(k^{-1})$$ uniformly over memory channels and private realizations. At $k=1$, under either population criterion, $$2\sqrt{\mathbb E\delta^2}<0.466,\qquad4\sqrt{\mathbb E v}<0.175.$$ Consequently $\sqrt{\mathbb E(D')^2}<0.641$. For an event of probability $p>0$ determined by independent noise labels, $$\mathbb E[D'\mid\mathrm{event}]<0.466/\sqrt p+0.175.$$ Under the reference criterion at $k=1$ one has $\sqrt{\mathbb E(D')^2}<0.34$. At simultaneous exact optimality for any $k$, $v=0$ almost surely, $f'=0$ almost surely, $\mathbb E s'=h$ and $\mathbb E(D')^2\le16h/g$.

**Proposed proof**

Tracing all register outputs preserves the reference and system marginal, so the projected sector mass and graph leakage can be computed before noise. On a normalized $B$ component the free terminal cross norm is $\sqrt{hg}\delta/2$, and the free masses on $Q,P$ are $h,g$. This follows by substituting the joint density with spectator into $W$ and tracing the independent tag. The successful and failed cross blocks sum to the free block. By [[private_refinement]] their norms sum to at most $\sqrt{hs'}+\sqrt{gf'}$. This proves the first inequality. The inaccessible spectator remains on the reference side throughout the test.

Removing the exterior sector costs at most $\sqrt o$ in each selected amplitude by [[private_refinement]]. This proves the next two inequalities. The leakage identity follows by tracing the register. The bounds $b=\Theta(k^{-1})$, $g\ge1/8$, $h=\Theta(k^{-2})$ and [[population_budget]] give the uniform order estimate.

At $k=1$ the triangle inequality in square mean and weighted Cauchy–Schwarz give $$2\sqrt{\mathbb E\delta^2}\le4\sqrt{0.0000618 C_0/b},$$ where $$C_0=1/g+1/(512h)$$ $$ {}+(g^{-1/2}+h^{-1/2})^2/510.$$ Since $7/8704\le h\le7/8192$ and $g=1/8+h$, one has $C_0<13.28$. The stated estimates follow from $b>0.0608$, the bound on $\mu$ and [[exchange_graph]]. Conditional on the stated event, Cauchy–Schwarz bounds twice the mean of $\delta$ by $0.466/\sqrt p$. The mean graph leakage is unchanged because the event is independent of each pre-noise component and its conditional channel acts only on the register.

For the reference criterion $b\ge\alpha-\epsilon$, $o\le\epsilon$ and $\mu\le\epsilon$. The unprojected third success is the free continuation of $G_2$ minus $G_3$. Its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$ by trace norm contractivity and [[finite_exchange_envelope]]. Consequently $s_P\le\alpha h+2\epsilon$ and $f_Q\le\epsilon$. The same calculation gives the following bound with $B_0$ denoting the expression in parentheses. $$\sqrt{\mathbb E(D')^2}\le4B_0/\sqrt b,$$ $$B_0=\frac{\sqrt{\alpha h+2\epsilon}+\sqrt\epsilon}{\sqrt g}+\frac{2\sqrt\epsilon}{\sqrt h}+\sqrt\epsilon.$$ The parameter bounds make this less than $0.34$. At exact optimality the graph and sector projections lose zero mass. The public failure has zero $Q$ mass, so positivity gives $f'=0$ on almost every component. The public success has $P$ mass $\alpha h$, giving $\mathbb E s'=h$ after division by $\alpha$. Squaring the first inequality and using [[exchange_graph]] proves the exact bound. The success probability budget is imposed after integration over private refinements.

Uses population_budget, exchange_graph, private_refinement, finite_exchange_envelope

## purification_distance

lemma

For densities $A,B$ let $d_p(A,B)$ be the least Euclidean distance of unit purifications in a common enlarged purifying space. Then $$d_p(A,B)^2=2-2\|\sqrt A\sqrt B\|_1.$$ This distance obeys the triangle inequality, is contractive under channels and is unchanged by tensoring a common density. If a pure vector on $ZC$ is sent through an isometry from $C$ to $OL$, and its resulting marginal $H$ on $ZL$ satisfies $$d_p(H,u_Z\otimes H_L)\le\delta,$$ there is an encoding into $C$ and decoding from $O$ transmitting a space of dimension $\dim Z$ through that channel with entanglement infidelity at most $4\delta^2$. The encoder may discard an ancillary system.

**Proposed proof**

Write purifications as amplitude matrices. Their squared distance is two minus twice the real trace pairing. Factoring the two matrices by their positive square roots leaves a contraction between the purifying coordinates. A singular value decomposition maximizes the pairing at $\|\sqrt A\sqrt B\|_1$. Padding permits the maximum to be realized by alignment of purifying spaces, including when either purification is fixed. Align a middle purification in two successive comparisons to obtain the triangle inequality. Dilation followed by partial trace proves contractivity. Tensoring the same purification and tracing it back gives equality for a common tensor factor.

Let $v$ be the original vector and $V$ the channel isometry. Contractivity gives $d_p(v_Z,u_Z)\le\delta$. Adjoin a pure ancillary coordinate to the input if necessary. Align a purification of $u_Z$ with $v$ at distance at most $\delta$. The aligned vector is obtained from a maximally entangled state by an isometry on its second half into $C$ and the ancillary space. Discard that ancillary coordinate in the physical encoder. On the original output vector $(I\otimes V)v$, alignment with a purification of $u_Z\otimes H_L$ gives an isometry on $O$ into a decoded space and an auxiliary space, with distance at most $\delta$ from a product of a maximally entangled vector and a purification of $H_L$. Use this same isometry on the aligned encoder output. The triangle inequality bounds the total vector error by $2\delta$. Projection onto the complement of the maximally entangled vector bounds the infidelity by its square. Discard the auxiliary coordinates locally. The two choices of isometry define a deterministic code without a classical side channel.

Uses memory_channel_model

## pauli_coding

lemma

For integers $n\ge j\ge1$ there is a random stabilizer encoding of $j$ qubits into $n$ qubits with the following property. For a fixed Pauli error and a specified set of competing Pauli errors, the probability over encodings of a distinct competitor with the same syndrome is at most $2^{j-n}$ times the number of competitors. Corrections on a unique allowed syndrome are valid on arbitrary reference extensions.

If a channel transmits $j$ qubits in $n\ge1$ uses with entanglement infidelity $p$, then for every $p<t<1/2$ its unassisted capacity is at least $$[j-H_2(t)-2jt]/n,$$ where $H_2(t)=-t\log_2t-(1-t)\log_2(1-t)$. Every strictly smaller positive rate is achievable with exponentially decreasing infidelity. Consequently every rate strictly below $Q(\mathcal N)$ is achievable with exponentially decreasing infidelity.

**Proposed proof**

Represent Pauli strings up to scalar phase by pairs of binary vectors of length $n$. Their commutation sign is determined by the alternating form $$[(x,y),(x',y')]=x\cdot y'+y\cdot x'$$ over the two element field. Choose uniformly a totally isotropic subspace $S$ of dimension $n-j$. Such spaces exist by taking coordinate vectors of the first type. Choose commuting Hermitian representatives of a basis and take their simultaneous positive eigenspace. The product of the positive eigenprojections has trace $2^j$, since every nonempty product of independent generators is a traceless Pauli. This defines the encoding space.

A nonzero binary vector belongs to $S^\perp$ with probability $(2^{n+j}-1)/(2^{2n}-1)\le2^{j-n}$. Indeed any nonzero vector can be paired with a vector of pairing one and the construction continued on the nondegenerate orthogonal complement. Maps between resulting symplectic bases act transitively on nonzero vectors and preserve the distribution of $S$. Counting nonzero vectors in $S^\perp$ proves the formula. Two errors have equal syndrome exactly when their difference belongs to $S^\perp$. Distinct syndromes have orthogonal translated code spaces. The union bound proves the claim. Syndrome measurement and inversion of a unique candidate act identically on the encoded information.

For the capacity assertion compose the given encoder, channel and decoder to form a channel on $j$ qubits. Conjugate its input by a uniform Pauli and undo that Pauli at its output. Averaging gives a Pauli mixture. Indeed expand the Kraus operators in the Pauli basis orthonormal for normalized trace. A cross term of two distinct Paulis changes sign under conjugation by some Pauli and averages to zero. The diagonal coefficients are nonnegative and sum to one. The identity coefficient equals the maximally entangled expectation, hence is $1-p$.

Repeat independently on $B_0$ blocks. The probability of more than $tB_0$ erroneous blocks is exponentially small. For sufficiently small $s>0$ the exponential Markov bound is $[(1-p+pe^s)e^{-st}]^{B_0}$, whose base is less than one by its derivative at zero. The number of strings on at most $tB_0$ erroneous blocks is at most $$2^{B_0(H_2(t)+2jt)}.$$ The binary subset bound follows by weighting each subset of size at most $tB_0$ by its probability under independent inclusion of probability $t$. Each such weight is at least $2^{-B_0H_2(t)}$. Each erroneous block has at most $2^{2j}$ Pauli labels. Apply the first assertion on $jB_0$ qubits to correct this set, taking a logical length strictly below $B_0(j-H_2(t)-2jt)$. The mean collision probability decreases exponentially. Averaging fixes both a deterministic stabilizer code and deterministic Pauli conjugations with this total error bound. No shared randomness remains.

Unused channel uses can be filled with fixed inputs. A smaller logical length can be obtained by choosing the outer code dimension accordingly. Given any rate below the capacity in [[memory_channel_model]], choose a finite inner code of larger rate and sufficiently small error so that the displayed lower bound still exceeds the desired rate. Repetition with the outer code gives exponential reliability for all sufficiently large lengths. This is a direct coding argument. No optimality of a particular stabilizer construction is asserted.

Uses memory_channel_model

## carrier_erasure_model

definition

A special physical register in [[memory_channel_model]] consists of qubits. Conditional on the preceding information and encoded survivor, fresh independent carrier flags have probabilities $a,\nu,s$ for clean, erased and phase noisy, respectively, where $a+\nu+s=1$. Clean carriers undergo identity evolution. Erased carriers become inaccessible. A phase noisy carrier receives $\operatorname{diag}(1,-1)$ with independent probability $0<\eta<1/2$ and identity otherwise. The detector learns the flags privately after encoding and does not learn the flips. Noise is independent between cuts. Pure erasure has $s=0$ and $a=1-\nu$.

The default model has no additional report. When expressly allowed, a finite valued private noise report is generated freshly after encoding conditional on the complete preceding classical history, current flags and current phase string. Given these variables it is independent of the encoded state and all other detector side information. Common conditional support means that for every such preceding history and mask the set of report values of positive probability is identical for all phase strings. A reliable count report is a deterministic function of the actual register flags and hidden flip count, possibly chosen using preceding information.

At $k=1$ let $n_*$ be the minimum peak budget realizing public successful operation $(p_i-p_{i-1})D$ at every $i\ge1$. Let $n_{\mathrm{obs}},n_{\mathrm{pop}},n_{\mathrm{end}}$ be the minimum budgets meeting the reference, population and terminal criteria, respectively. Put $\ell=\log_2N$ and $k_0=\lceil\ell\rceil$. In converses with peak budget $n$, the counts $c,l,f$ of clean, erased and phase noisy carriers and the hidden number $t$ of phase flips refer to an independently padded register of length $n$ at cut two.

Uses memory_channel_model, survivor_observations

## high_arrival_model

definition

For integers $r$ sufficiently large put $m=2^r$, $d=8192m$, $x=m/d$, $\alpha=1-1/r$, $\lambda_F=1/r$, $q=x/r^2$, $e=1-q$, $h=8xq$ and $g=e+h$. Modify [[finite_exchange_model]] to sector dimensions $m,2m,4m,8m,8m,8m,d-31m$. The output $B$ now has a four dimensional label and an $m$ dimensional coordinate. In place of $G$ use the isometry $$G_4v=\tfrac12\sum_{i=0}^3\lvert i\rangle U_iv,$$ where $U_0=I$, $U_1=S$, $U_2=U\otimes I$ and $U_3=(U\otimes I)S$, with $U$ any traceless diagonal unitary on $F$. The channel $V$ has normalized Choi density $G_4G_4^*/m^2$. Dephase the entire four dimensional label in $E$. The sectors $X,Q,P$ now carry two dimensional additional tags. Use the same channel rules as in [[finite_exchange_model]], changing the balancing formula to $$t_0(\theta_0-\omega)=x(\omega-u_Y)+2x\alpha(\omega-s_0)$$ $$ {}+4xe(\omega-u_P)+8x(\omega-\sigma_X),$$ with $t_0=1-31x$ and the same relative proportions in $\sigma_X$.

Use the terminal measurement and $t_i,d_i$ of [[survivor_observations]]. Put $L=r^2$ and $c=1/r$. The score is $$W'=((L+1)d_3-(L-1)t_3)/2$$ $$ {}-(g-c)t_2-L(t_2-d_2/e).$$ Require $W'\ge\alpha(c-h)-r^{-2}$. Let $n'_1(r)$ be the minimum peak budget in [[memory_channel_model]] for this score. Let $n'_2(r)$ be the minimum peak budget realizing successful operation $(p_i-p_{i-1})D$ at every $i\ge1$ for the modified channel.

Uses finite_exchange_model, exchange_graph, survivor_observations, memory_channel_model

## stable_quadratic_peak

theorem

In the fixed increment experiment of [[finite_exchange_model]], either population criterion of [[survivor_observations]] forces a noiseless detector to retain dimension greater than $N/2$ at cut two with probability greater than $1/32$ on input $u_A$. The conclusion holds under the reference criterion and under the requirement that every public successful operation be $(p_i-p_{i-1})D$. Consequently the worst case peak coherent dimension for simultaneous exact optimality has order $d^2$ for all sufficiently large $d$, even among unital channels reaching equilibrium after four collisions with classical isolated optima and fixed third success increment $7/128$.

If only exactness of each announced reset is required with freely chosen stopping probabilities, the same channel permits deterministic stopping at four with classical storage alone.

**Proposed proof**

Use [[erased_spectator]] with a trivial spectator. A pure refined second survivor of width at most $N/2$ has reference and system density of rank at most $N/2$ after projection onto $B$. Dephasing its bit gives rank at most $N$. The uniform comparison density acts on a space of dimension $2N$. Testing the kernel of the dephased density gives $D'\ge1$. Thus the normalized $B$ fraction of histories of width at most $N/2$ is below $0.641^2$. The actual probability of larger width is at least their projected mass, which exceeds $$0.0608(1-0.641^2)>1/32.$$ The reference criterion implies both population criteria by [[population_budget]]. Simultaneous exact optimality has the ideal score. Private record probabilities agree on an entangled purification and its input marginal $u_A$.

For every $d\ge131072$ choose $k=1$ and $m=\lfloor d/8192\rfloor$. Then $m\ge d/8704$. The isolated policies and third increment follow from [[finite_exchange_envelope]]. The universal upper order follows from [[causal_envelope]]. The leading noiseless qubit cost is $2\log_2d$.

Finally, forgetting every emission and announcing success deterministically at four gives the exact successful operation $K^4=D$. This policy violates the required earlier increments. It demonstrates why the precise public stopping law is essential to the memory lower bound.

The counterexample after Theorem 3 of [@memory], supplied preprint, p. 6, already exhibits an incompatibility between individual cut costs for a specified state preparation. Here the isolated optimizations allow distinct detector strategies, all their private refinements are permitted, and the lower bound controls a positive probability of large memory under a population tolerance. These conclusions use the constructed channel and probability estimates in addition to the realization criterion.

Uses erased_spectator, population_budget, finite_exchange_envelope, causal_envelope

## transmission_extraction

theorem

In [[memory_channel_model]] there are absolute constants $c_0,C_0>0$ such that for every $k\ge1$, $r\ge4$ and $n\ge0$, meeting the assigned terminal criterion implies $$e_n(2r)\le C_0/k.$$ Conversely $e_n(2r)\le c_0/k$ suffices even for the ideal score criterion. One may take $c_0=10^{-4}$. The constants are independent of the memory channel, its environment dimension and the detector's classical records.

**Proposed proof**

Use the projected ensemble of [[erased_spectator]], retaining the whole purifying environment of $\mathcal N^{\otimes n}$. For a normalized component put $\sigma=\xi_{FL}\otimes u_B$. Trace the independent terminal tag and factor the free $Q,P$ block into row matrices $\sqrt h A,\sqrt g B_1$ with columns grouped by third success and failure. Such a factorization exists by concatenating positive factors of the two selected operations. Its row identities are $$AA^*=B_1B_1^*=(\rho+\sigma)/2,$$ $$AB_1^*=B_1A^*=(\rho-\sigma)/2.$$ Thus $(A+B_1)/\sqrt2$ and $(A-B_1)/\sqrt2$ purify $\rho,\sigma$. Reverse the signs of the failure columns of the latter purification. Their new squared distance is $2(s'/g+f'/h)$. In particular $$d_p(\rho,\sigma)^2\le2(s'/g+f'/h).$$

The reflection $J$ of [[exchange_graph]] changes a purification of $\xi$ by Euclidean distance $2\sqrt v$. Marginal contraction and the triangle inequality therefore give $$d_p(\xi_{FL},u_F\otimes\xi_L)\le2\sqrt v+d_p(\rho,\sigma).$$ It follows that $$d_p(\rho,u_F\otimes u_B\otimes\xi_L)\le2d_p(\rho,\sigma)+2\sqrt v.$$ The expected square of the left side is $O(k^{-1})$ by [[erased_spectator]]. Select a pure projected and padded encoded refinement with squared distance at most twice this mean. The selection serves to construct a code. The physical detector need never identify this refinement.

Align purifications of the last two densities and project both onto output bit zero. The uniform product has projected norm $1/\sqrt2$. If the original distance is $a_0<1/\sqrt2$, the other projection is nonzero and normalization increases the distance to at most $2\sqrt2a_0$. This follows by inserting the first projected vector divided by the norm of the second and using the reverse triangle inequality. The bit zero block of $\rho$ is precisely that obtained by slicing the original pure component before memory noise and tracing its accessible output afterward. The sliced input is a pure vector on $Z$ and the channel inputs. Its normalized $ZL$ marginal has distance at most $2\sqrt2a_0$ from $u_Z\otimes\xi_L$. Its own $L$ marginal has the same upper bound on its distance from $\xi_L$. A second triangle inequality gives distance at most $4\sqrt2a_0$ from the uniform product with its own marginal. Apply [[purification_distance]]. For the bounded range of $k$ where this projection estimate is unnecessary, enlarge the absolute constant using $e_n(2r)\le1$. This proves necessity for arbitrary private realizations.

For sufficiency let $G_+$ be $G$ and let $G_-$ reverse the sign of its second bit component. Their ranges are orthogonal and span $FB$. Write $R_\pm=G_\pm G_\pm^*/N$. The full second $B$ density is $$\alpha R_++\lambda_Fy(R_++R_-)/2.$$ Retain this whole density by measuring the corresponding positive decomposition of the free second operation. Store the sign classically and encode a purification of the selected graph of dimension $N$. The complement succeeds at two. The score imposes no reset identity on that complement. Both graph signs have identical dephased and replacement images and therefore identical free terminal densities.

At three accept the entire preparation outside $Q,P$ by its accessible emission flag. On the terminal part use the ideal joint measurement selecting all $P$ mass as failure and all $Q$ mass as success. This is a positive decomposition of the ideal graph continuation, realized by [[causal_envelope]]. Pulled back to the input of this continuation, the effects of successful $P$ and failed $Q$ are positive, bounded by $gI$ and $hI$, and annihilate the respective ideal purified vector. These bounds follow from the sector masses of $W$ on every density supported in $B$. An effect bounded by $aI$ and annihilating a unit vector has expectation at most $a$ times the infidelity with that vector. Hence the losses on a decoded graph are bounded by $ge_n(2r)$ and $he_n(2r)$. Each sign has a fixed identification of its purification with a maximally entangled vector. The external marginal at two is unchanged by encoding and decoding.

Put $b_0=\alpha+\lambda_Fy$. The attained score is at least $$b_0(g-3/32)-b_0(g+L_kh)e_n(2r).$$ The excess of its first term over $1/(512k)$ is $\alpha h+\lambda_Fy(g-3/32)$. This is at least $2(15/16)/(32\cdot8704k^2)$. Also $b_0<0.063/k$ and $g+L_kh<0.565$. These estimates prove the stated sufficiency constant. The infimum defining $e_n$ is attained because finite dimensional encoding and decoding channels form compact sets in Choi coordinates. Other initial sectors can use classical continuations for the observation experiment. The detector stores no quantum information at the other cuts.

Uses memory_channel_model, purification_distance, erased_spectator, exchange_graph, causal_envelope, population_budget

## register_padding

lemma

In [[carrier_erasure_model]] variable length detectors can be simulated with exactly $n$ carriers at each live cut. A converse permitting reliable count reports may grant the simulator the total hidden flip count on the padded register. Padding preserves the common conditional support property of additional reports.

**Proposed proof**

Retain the original length as classical information. Prepare each dummy carrier in the positive eigenstate of the bit exchange operator, independently of the encoded state. Ignore all dummy outputs when no report is required. When the total count is granted, measure each phase noisy dummy in the exchange eigenbasis. A phase flip changes the positive eigenstate into the negative eigenstate. Subtract the recovered dummy count from the total to reconstruct the actual count. Erased dummies require no reconstruction because a carrier cannot be erased and phase noisy simultaneously.

For a report with common conditional support, use its specified kernel on the actual positions and actual string. Conditional on the preceding information and padded mask its support remains independent of the padded string. The original reduced instrument is reproduced. The padded flags and flip count have a law independent of the preceding encoding and its length. The stronger grant of a total count is used only in count report converses.

Uses carrier_erasure_model

## complementary_loss_test

lemma

For a normalized pure vector on $Z'\otimes A_1\otimes A_2\otimes C_0$, with $\dim Z'=M$ and $\dim C_0=D_0$, put $$d_i=\|\rho_{Z'A_i}-u_{Z'}\otimes\rho_{A_i}\|_1.$$ Then $d_1+d_2\ge2-4D_0/M$. For a pure encoded $B$ component of [[erased_spectator]] and a uniform erased subset of size $l$ among $c+l$ carriers, $$\mathbb E D'\ge1-2^{1+(c-l)_+}/N,$$ where $x_+=\max(x,0)$. The same bound with $(c-l)_+$ replaced by zero holds for independent losses of probability at least $1/2$.

**Proposed proof**

Apply [[spectral_column_test]] with the true marginals as positive matrices. A projection distinguishes equal trace densities by at most half their trace norm difference. The sum of actual expectations is at least one and the sum of product expectations at most $2D_0/M$. This proves the first assertion.

Purify bit dephasing by copying the bit coherently to a fresh qubit and retaining that qubit in the common system $C_0$. The tested space is $Z'=FB$ of dimension $2N$. Tracing the copied bit gives the dephased density in $D'$.

When $c\ge l$, couple two uniform erased sets of size $l$ by choosing them disjointly. The common system including the copied bit has dimension $2^{1+c-l}$. Both masks have the required marginal distribution. Average the first assertion. When $c<l$, couple two uniform erased sets whose union is all carriers. Assign their intersection to one of the sets to obtain disjoint subsets covering the carriers. Apply the first assertion with only the copied bit common. Tracing excess lost coordinates decreases trace distance and preserves the product comparison. Each full lost marginal therefore has at least the distance of its assigned subset.

For independent losses of probability $p\ge1/2$, use independent uniform random variables at each site. Put a site in the first erased set when its variable is at most $p$ and in the second when it is at least $1-p$. Both masks have the required independent law and their union is all sites. The same partition argument applies.

Uses spectral_column_test, erased_spectator

## identifiable_erasure_code

lemma

For integers $n\ge j\ge1$ and the flag distribution of [[carrier_erasure_model]] there is a deterministic encoding of $j$ qubits into $n$ carriers with a collection of bad masks identifiable from the flags alone, of probability $$\beta\le\mathbb E\min(1,2^{j+l-c}),$$ such that all other masks allow exact recovery against every lost coordinate and every phase string on the noisy coordinates. For pure erasure the bound is $\mathbb E\min(1,2^{2J+j-n})$. More generally, if a set of allowed phase strings $\mathcal A$ is specified for each mask, there is a random encoding with syndrome correction for which the probability over encodings of a competing allowed error, conditional on any actual allowed error and mask, is at most $$\min(1,2^{j-n+2l}|\mathcal A|).$$

**Proposed proof**

Fill the erased positions locally with independent uniform qubits. On the encoded density this equals the uniform average over the $4^l$ Pauli strings supported on the erased positions, by expansion in the Pauli basis. The equality holds on every reference extension. The other possible errors are the phase strings on the noisy coordinates.

For the full error group on a mask there are $4^l2^f-1$ nonzero differences. In the construction of [[pauli_coding]] declare a mask bad when any such difference belongs to the syndrome kernel. The union bound and $n=c+l+f$ give a bad probability over encodings at most $\min(1,2^{j+l-c})$. Averaging over masks supplies a deterministic encoding for the specified distribution. All errors on each good mask have distinct syndromes and are corrected. For a restricted set of allowed strings, fixing an actual error leaves at most $4^l|\mathcal A|$ competing differences. Apply the fixed error bound of [[pauli_coding]]. The recovery acts identically on the logical information, including its correlations with any reference.

Uses carrier_erasure_model, pauli_coding

## rotated_graph

lemma

Let $p=2^r$ and $t=2r^2$ for sufficiently large integer $r$. There exist distinct $r$ qubit Pauli matrices $W_1,\ldots,W_t$ such that their conjugation average $\mathcal A$ satisfies $$\|\mathcal A(X)\|_2\le\lambda_r\|X\|_2,\qquad\lambda_r=2/\sqrt r,$$ for every traceless $X$. After tensoring with an identity this bound holds on matrices whose partial trace over that factor vanishes, uniformly in all spectator dimensions.

On $Z=F\otimes O$ with $\dim F=\dim O=p$ define $$G_t v=t^{-1/2}\sum_{j=1}^t\lvert j\rangle(W_j\otimes I)v.$$ Its normalized range projection $G_tG_t^*/p^2$ is the normalized Choi density of a channel $V_t$ with output $B=\mathbb C^t\otimes O$. Dephasing the entire label or replacing the output gives $D_{u_B}$ after $V_t$, and $V_t(u_F)=u_B$.

**Proposed proof**

Choose $t$ Pauli matrices independently and uniformly modulo scalar phases, taking Hermitian representatives. For every nonidentity Pauli the conjugation sign of a uniform Pauli is a fair sign, because its symplectic pairing is a nonzero binary linear functional. The mean of $t$ independent fair signs has absolute value exceeding $\lambda$ with probability at most $2\exp(-t\lambda^2/2)$. This follows by exponential Markov inequality and $(e^z+e^{-z})/2\le e^{z^2/2}$ for real $z$. A union bound over the $4^r-1$ nonidentity Paulis at $\lambda=2/\sqrt r$ gives probability at most $2\cdot4^r e^{-4r}$. The probability of repeated matrices is at most $t(t-1)/(2\cdot4^r)$. Their sum is below one for large $r$. Thus a sample with both properties exists.

The normalized Pauli matrices form an orthonormal Hilbert–Schmidt basis. Conjugation averaging acts diagonally on this basis with the sampled signs as eigenvalues. Expanding with arbitrary spectator matrix coefficients proves the asserted uniform contraction. The adjoint average has the same bound.

The diagonal label blocks of the normalized range projection are $I/(tp^2)$. They give the required reference marginal and both replacement identities. The reference trace of each off diagonal block is a scalar multiple of $\operatorname{Tr}(W_iW_j^*)I$, which vanishes for $i\ne j$. The remaining diagonal blocks give the uniform output on the uniform input. Positivity and the reference marginal establish the channel by Choi factorization.

Uses reset_model, pauli_coding

## binary_capacity

theorem

For every fixed finite dimensional memory channel $\mathcal N$ in [[memory_channel_model]], along every sequence $k,r\to\infty$ with $\ln k=o(r)$, $$\lim\frac{2r}{n_1(k,r)}=\lim\frac{2r}{n_1^0(k,r)}=Q(\mathcal N).$$ If $Q(\mathcal N)=0$, both budgets are infinite for all sufficiently large $k$ uniformly in $r\ge4$. Whenever $k=r\to\infty$ and $n_1(k,r)$ is finite, $$n_1(k,r)Q(\mathcal N)\ge2r-O(1).$$ The experiment uses the unentangled preparation $u_A$, the stopping record and the single binary terminal measurement of [[survivor_observations]].

**Proposed proof**

If the assigned criterion is attainable with $n$ uses, [[transmission_extraction]] supplies a $2r$ qubit code with infidelity at most $C_0/k$. For large $k$ choose $t=2C_0/k<1/2$. The capacity lower bound of [[pauli_coding]] gives $$nQ(\mathcal N)\ge2r-H_2(t)-4rt.$$ A zero length transmission cannot have that small infidelity. A decoder without a channel output prepares a fixed state and its maximally entangled expectation is $2^{-4r}$. The displayed lower bound is positive for all sufficiently large $k$ uniformly in $r\ge4$. This proves the zero capacity assertion, the upper limiting rate and the additive bound when $k=r$.

For positive capacity fix $0<R<Q(\mathcal N)$. By [[pauli_coding]] choose a rate strictly between $R$ and $Q(\mathcal N)$ with exponentially decreasing infidelity. At length $n=\lceil2r/R\rceil$ the outer code can transmit $2r$ logical qubits with error at most $e^{-cn}$ for some fixed $c>0$ and all sufficiently large $r$. Since $\ln k=o(r)$, this is below $10^{-4}/k$. Sufficiency in [[transmission_extraction]] gives the ideal score. The lower limiting rate for that more restrictive criterion is therefore at least $R$. Let $R$ increase to capacity and use $n_1\le n_1^0$.

All coding limits are taken for the fixed channel. The proof uses an actual finite transmission code for each attainable experiment and independent repetitions of that code. It assumes no strong converse for an arbitrary memory channel. A passing detector of known budget gives the displayed capacity lower bound. A failed detector gives no upper bound on the optimized performance. The equality requires minimization over detectors, the stated joint limit and the shrinking score tolerance.

Uses transmission_extraction, pauli_coding, memory_channel_model

## exact_phase_support

lemma

In [[carrier_erasure_model]], with no additional report or with a fresh finite valued report having common conditional support, every simultaneously optimal exact detector admits the following mathematical reduction at cut two. Replace the phase noisy coordinates by complete computational dephasing and resolve their computational values. Conditional on their positions and these values, the remaining pure graph encoding undergoes erasures on the other carriers. There are positive third failure selections dominated by the corresponding full free continuations, including the lost systems, whose $Q$ mass is zero on almost every individual component. The successful $P$ mass has unconditional ensemble mean at most $h$ per unit of initial graph mass. No bound of $h$ on an individual component or on a conditional adverse ensemble is asserted. In particular at $k=1$ the padded counts satisfy $$\Pr(c-l\le\ell-6)<0.13.$$ These conclusions are uniform in $0<\eta<1/2$.

**Proposed proof**

Use [[register_padding]]. The exact second survivor on the specified test is $\alpha R$, so every positive refinement lies on the graph. Condition on a pure encoded refinement and a flag mask. The third public failure has zero $Q$ mass. Positivity forces zero failure on $Q$ for almost every refinement and every report and phase string of positive conditional probability. There are finitely many strings and reports at fixed length. Freshness and common conditional support imply that every possible phase string must be accommodated at each available report value.

Let $M$ be the third success effect on the accessible apparatus and fresh emission, pulling processing after noise back into this effect. Slice the free $Q$ amplitude over reference, system and lost carriers. Zero failure means that $M$ acts as identity on every resulting detector vector for every supported phase string. These vector families are phase translates of the family before the flips. Their span is invariant under the full diagonal phase group on the noisy coordinates. Its orthogonal projection $P_0$ satisfies $P_0\preceq M$. Fourier inversion over that finite group isolates each noisy computational coordinate, so $P_0$ is block diagonal in those coordinates.

Replacing $M$ by $P_0$ preserves zero $Q$ failure and cannot increase successful $P$ mass. Its expectations are unchanged by complete dephasing of the noisy coordinates. The forced span is identical for all available report values on a fixed preceding refinement and mask. This replacement is a mathematical lower bound on mandatory success. The detector need never learn the hidden refinement.

Resolve the dephased coordinates in their computational basis before sampling the remaining conditional erased subset. This gives pure graph and carrier components on $c+l$ carriers. The resolution depends only on the encoded component and noisy positions. Conditional on those positions and counts, erasures remain uniform. The selection may depend on the mask. Zero $Q$ failure holds on every resulting component outside a null set. The original unconditional mean successful $P$ mass is $h$ per unit graph mass by [[erased_spectator]]. The replacement effect can only decrease this mean. Consequently the auxiliary ensemble satisfies $\mathbb E(D')^2\le16h/g$ by the same cross estimate.

On $c-l\le\ell-6$ the conditional mean distance in [[complementary_loss_test]] is at least $31/32$, since $\ell\ge8$. At $k=1$ it follows that $$\Pr(c-l\le\ell-6)\le(16h/g)(32/31)^2<0.13.$$ This uses the unconditional second moment and the conditional distance lower bound separately.

Uses carrier_erasure_model, register_padding, erased_spectator, complementary_loss_test

## phase_environment_test

lemma

In [[carrier_erasure_model]] at $k=1$ condition on the phase noisy positions, padded counts $c,l,f$ and hidden flip count $t$. Put $L_t=\binom ft$ and $$T_n=(c-l)_++f-\log_2L_t.$$ For every normalized pure encoded $B$ component, purify bit dephasing and retain the erased carriers and conditional phase environment as inaccessible spectators as in [[erased_spectator]]. For every $\lambda>0$, averaging over the remaining uniform erased subset gives $$\mathbb E D'\ge\frac1{1+\lambda}-\frac{2^{1+T_n}}{N\lambda}.$$ When $a\le\nu$, one may instead condition only on the noisy positions and flip count and replace $T_n$ by $\widehat T_n=f-\log_2L_t$. Every detector satisfying either population criterion obeys $$\Pr(T_n\le\ell-18)<0.35.$$ The same conclusion holds with $\widehat T_n$ when $a\le\nu$. Under the reference criterion the constants $0.35$ can be replaced by $0.13$. These conclusions permit no additional report or a reliable count report.

**Proposed proof**

Grant the full padded count by [[register_padding]]. Couple two uniform erased sets among the nonphase carriers as in [[complementary_loss_test]]. If they overlap, retain only their assigned disjoint subsets $A_1,A_2$ as lost systems. Tracing excess lost coordinates decreases the distance. Purify bit dephasing by adding its copied bit to the common system. Then $M=2N$ is the tested dimension and $D_0=2^{1+(c-l)_+}$ is the common dimension.

Given the flip count, the phase strings are uniform on strings of weight $t$. For each computational coordinate $x$ of the $f$ noisy carriers a purification appends the unit vector $$\phi_x=L_t^{-1/2}\sum_{|z|=t}(-1)^{x\cdot z}\lvert z\rangle.$$ The binary scalar product is taken modulo two. Put $F_x=\phi_x\phi_x^*$. Orthogonality of binary characters gives $\sum_xF_x=2^fI/L_t$. Write the initial pure vector as $\sum_xv_x\otimes\lvert x\rangle$, with $v_x$ on $Z'A_1A_2C_0$. The marginal on $Z'A_i$ and the phase environment is $$\rho_i=\sum_x\rho^{v_x}_{Z'A_i}\otimes F_x.$$ Put $\sigma_i=\operatorname{Tr}_{Z'}\rho_i$ and $\sigma_i^x=(I\otimes\phi_x^*)\sigma_i(I\otimes\phi_x)$.

Apply [[spectral_column_test]] at each $x$ to $v_x$ and the two compressed matrices, obtaining projections $P_{ix}$. Put $$A_i'=\sum_xP_{ix}\otimes F_x,\qquad B_i'=A_i'(A_i'+\lambda I)^{-1}.$$ These matrices satisfy $0\preceq B_i'\preceq I$. Since $A_i'\succeq P_{ix}\otimes F_x$, inverse order gives $$B_i'\succeq(P_{ix}\otimes F_x)/(1+\lambda).$$ Indeed $A\mapsto I-\lambda(A+\lambda I)^{-1}$ preserves positive order. Summing expectations separately on the positive summands of $\rho_i$ shows that the two actual expectations sum to at least $1/(1+\lambda)$.

For the product densities use $B_i'\preceq A_i'/\lambda$. The other inequality of [[spectral_column_test]] gives $$\operatorname{Tr}(B_i'(u_{Z'}\otimes\sigma_i))\le\frac{D_0}{M\lambda}\sum_x\operatorname{Tr}(\sigma_{3-i}^x).$$ The character identity makes the sum $2^f/L_t$. Each product expectation is at most $2^{T_n}/(N\lambda)$. Effect discrimination bounds half the trace distance from below by the difference in expectations. Add the two inequalities and average over the coupling. The bounded effects accommodate the nonorthogonality of the phase environment vectors.

If $a\le\nu$, conditional on the noisy positions the remaining losses are independent with probability at least one half whenever nonphase positions exist. Couple their masks to cover all such positions as in [[complementary_loss_test]]. If there are none, the partition has two empty sets. Only the copied bit is common. The preceding proof gives the bound with $\widehat T_n$.

On either adverse event choose $\lambda=2^{-8}$. The conditional mean lower bound exceeds $0.994$. If the event has probability $p>0$, [[erased_spectator]] yields $0.994<0.466/\sqrt p+0.175$, implying $p<0.35$. For the reference criterion square mean gives $p<0.34^2/0.994^2<0.13$. The full padded count permits reconstruction of any actual count report. The conditional channel above includes all the information in that grant. Common conditional support alone would be insufficient for this observation converse.

Uses register_padding, spectral_column_test, complementary_loss_test, erased_spectator

## revealed_dephasing_obstruction

proposition

At $k=1$ without an additional phase report, no finite budget in [[carrier_erasure_model]] meets any of the three observation criteria if $\nu\ge a+s(1-2\eta)$.

**Proposed proof**

A phase channel with flip probability $\eta$ equals a mixture of identity of weight $1-2\eta$ and complete computational dephasing of weight $2\eta$. Extend the description by revealing this mixture choice privately. The detector may ignore the grant, so impossibility with the grant suffices. Resolve the completely dephased coordinates mathematically in their computational bases. Conditional on their positions the remaining carriers are identities or erasures with independent erasure probability $\nu/(1-2s\eta)$. The denominator is positive. The hypothesis makes this probability at least one half.

The computational resolutions depend on the encoded state and dephased positions. They are independent of the remaining loss masks conditional on those positions. Apply the covering coupling of [[complementary_loss_test]] to each resulting pure component. The mean lower bound on $D'$ is $1-2/N$. Summing over all resolutions preserves the population budgets and mean graph leakage. The unconditional bound of [[erased_spectator]] gives mean $D'<0.641$, contradicting $N\ge256$. The reference criterion implies the population criterion. The mixture argument makes no assertion for an additional report about the original hidden phase string.

Uses carrier_erasure_model, complementary_loss_test, erased_spectator, population_budget

## pooled_erasure_attainment

proposition

For every $k$ in [[finite_exchange_model]], suppose a coding procedure for the graph purification at cut two has an identifiable rejection event of probability $\beta$ independent of the encoded information. On acceptance assume it restores the purification exactly. After tracing the register assume each event leaves the reference and system marginal unchanged up to its probability. If $\beta\le h/g$, simultaneous exact optimality is possible. In particular $n\ge k_0$ and $$\mathbb E\min(1,2^{k_0+l-c})\le h/g$$ suffice in [[carrier_erasure_model]]. Every isolated optimal deadline remains attainable with classical storage.

**Proposed proof**

Use the simultaneous policy of [[finite_exchange_envelope]], embedding the $N$ dimensional purification of $V$ into $k_0$ logical qubits. It is the only cut requiring quantum storage. Encode the purification and perform the procedure after the private noise flags become available.

On rejection accept the entire graph branch at collision three. On acceptance the free continuation of the restored graph operation has output $q\omega+eu_P$, with the reference unchanged and decoupled. Its available coefficient of $u_P$ is $g=e+h$. The condition $\beta\le h/g$ gives $e/(1-\beta)\le g$. Select $eu_P/(1-\beta)$ as failure on each accepted branch using [[causal_envelope]]. The complement succeeds. Since rejection preserves the reference and system marginal up to its probability, pooling the two events gives failure exactly $eu_P$ and success exactly $q\omega$ per unit graph operation. The terminal failure is supported on $P$ and succeeds at four with no coherent storage.

The full mask procedure of [[identifiable_erasure_code]] meets the assumptions because flags are independent of the encoded state. More generally, an event determined by a Pauli error and its syndrome preserves the external marginal up to its probability. Every definite Pauli has a deterministic syndrome on the whole code, and the Pauli mixture is independent of the encoded information. Other initial sectors use the classical policies of [[finite_exchange_envelope]].

The positive split is an application of the dominated-operation realization in [@raginsky], supplied preprint, pp. 7–8. The compensation uses the additional available $P$ mass on accepted histories and the requirement of exactness only for the public sum. A rejected private component need not itself reset. This sufficient construction supplies no general necessity of the rejection threshold for arbitrary encodings.

Uses carrier_erasure_model, identifiable_erasure_code, finite_exchange_envelope, causal_envelope

## ordinary_erasure_transmission

theorem

Fix $0<p<1/2$ and transmit $j$ logical qubits through $n$ independent qubit erasures of probability $p$. Allow arbitrary encoding channels, shared classical randomness and forward classical records generated before the independent erasures. The decoder knows the erased positions and may use arbitrary local ancillary systems. Exclude feedback to a sender retaining quantum information, shared entanglement and uncharged quantum communication. Let $F_n(j)$ be the supremum of entanglement fidelity over these codes. Put $C=1-2p$, $V=4p(1-p)$. Uniformly in integers $j\ge0$, $$F_n(j)=\Phi((nC-j)/\sqrt{nV})+o(1).$$ Thus the largest logical length at fixed infidelity $0<\epsilon<1$ satisfies $$j_n(\epsilon)=nC+\sqrt{nV}\Phi^{-1}(\epsilon)+o(\sqrt n).$$ At every fixed rate strictly above $C$, fidelity tends to zero exponentially, uniformly over codes.

More generally, a noiseless decoder register of charged dimension $D$ supplied by the encoder changes the converse threshold by $\log_2D$. For $J$ binomial with parameters $n,p$ and the parameters of [[adverse_mask_fidelity]], every such code satisfies $$F_e\le\Pr(n-2J+\log_2D>j-b)+2^{-b\theta/4}.$$

**Proposed proof**

Refine the encoding instrument on half of a maximally entangled state into pure normalized vectors $v$ on the reference $Z$ of dimension $2^j$, the carriers and the charged decoder register. Grant all encoder refinement labels to the decoder. Their weights are independent of the future mask. The reference marginal of a component need not be uniform.

For mask $L$ let $V_L$ dilate the decoder on the accessible coordinates and let $\Pi$ project the reference and decoded output onto the target maximally entangled vector. Suppress identity factors. The conditional fidelity is $\langle v,V_L^*\Pi V_Lv\rangle$. The projected vector $\Pi V_Lv$ has marginal $u_Z\otimes\tau_L$ on $ZL$. Tracing over the target coordinates kills the cross terms between $\Pi$ and $I-\Pi$, so $\tau_L\preceq\sigma_L$, where $\sigma_L$ is the original lost marginal. Pullback by $V_L^*$ contracts only the complementary coordinates and therefore preserves this domination. In amplitude matrix form the resulting vector is $\sqrt{U_L}C_L$ for a contraction $C_L$ on the occupied support. The maximization in [[adverse_mask_fidelity]] bounds the conditional fidelity by $\|\sqrt{H_L'}\sqrt{U_L}\|_1$. Applying that lemma with $r_0=n$ and averaging the pre-erasure refinements proves the converse inequality. The bound is independent of the number of labels and the mask-dependent choices of decoder.

For $D=1$ and $1\le j\le n$, [[identifiable_erasure_code]] with pure erasure gives $$F_n(j)\ge\Pr(n-2J\ge j+b)-2^{-b}.$$ The good masks are corrected exactly. Choose $b=n^{1/4}$. The two remainders vanish and both shifts are $o(\sqrt n)$. Uniform convergence in [[normal_tail_estimate]] and uniform continuity of the Gaussian distribution function give the asserted profile on this range, including the possible lattice endpoints. For $j=0$ fidelity is one. For $j>n$ the same converse tends uniformly to zero because $C<1$. The Gaussian expression does as well. Invert the profile at fixed $\epsilon$ by comparing integer lengths immediately above and below $nC+\sqrt{nV}(\Phi^{-1}(\epsilon)\pm\delta)$ for arbitrary fixed $\delta>0$. The upper bound applies to every length exceeding the upper comparison. The lower comparison is attainable. Let $\delta\downarrow0$.

For a fixed rate excess $\gamma>0$ take $j\ge n(C+\gamma)$ and $b=\gamma n/2$. The radius and interpolation exponent of [[adverse_mask_fidelity]] are then fixed positive constants. The first probability in its transmission consequence is exponentially small. Indeed $X=n-2J$ is a sum of bounded independent scores of mean $C$, and the exponential Markov bound has base $\mathbb E\exp(s(X_1-C-\gamma/2))<1$ for sufficiently small fixed $s>0$ by its derivative at zero. This proves the exponential converse. The fixed error normal coefficient requires fixed $p$ and no such rate gap.

The supplied preprint of [@lit76461f0376], pp. 7–10, equations (34)–(63), gives an erased-marginal moment calculation and an argument for Haar-distributed inputs. Such an ensemble conclusion leaves exceptional encoders unrestricted. In particular the extracted claim of a uniform $Cd^{-n}$ bound for a completely erased marginal requires qualification when its rank is at most $2^{nR}<d^n$. The assisted experiment in [@litda025cd718], supplied preprint, p. 10 and pp. 17–18, equations (64)–(70), retains sender systems and permits communication after the receiver learns which pairs survived. Its expected fidelity is determined by $\min(1,2^{n-J}/2^j)$. Sending entangled pairs and teleporting after learning the surviving positions gives fidelity tending to one at rates strictly between $1-2p$ and $1-p$ under that assistance. This verifies the importance of the absence of such feedback here. The present proof is independent of the collision construction and makes no historical priority assertion.

Uses adverse_mask_fidelity, identifiable_erasure_code, normal_tail_estimate, memory_channel_model

## rotated_terminal_bound

lemma

Use the terminal channel construction of [[finite_exchange_model]] with the graph $G_t$ of [[rotated_graph]], dephasing its entire label. For a normalized graph component with joint density $H$ on $FOL$, including any inaccessible spectator $L$, let $U=u_{FO}\otimes H_L$. A selected positive failure dominated by the full free terminal density and having zero $Q$ mass has $P$ mass at most $$2g(\|\sqrt H\sqrt U\|_1+\lambda_r).$$ The estimate is uniform over the spectator and the selection.

**Proposed proof**

Put $M=(\mathcal A\otimes\mathrm{id}_L)(H_{FL})$. After terminal label dephasing, undo rotation $W_j$ in the reference coordinate of block $j$ for the mathematical estimate. The replacement density there is $D_j=W_j^*MW_j\otimes u_O$ with spectator factors understood. The free diagonal blocks on $Q,P$ are $h(H+D_j)/(2t)$ and $g(H+D_j)/(2t)$. Their cross block is $\sqrt{hg}(H-D_j)/(2t)$.

A selected failure with zero $Q$ mass has zero cross block. Apply the row operator of [[terminal_partial_recovery]] to its domination by the free block. If $F_j$ is the positive spectral projection of $H-D_j$, its $P$ trace is bounded by $$\frac{2g}{t}\left(\operatorname{Tr}((I-F_j)H)+\operatorname{Tr}(F_jD_j)\right).$$ The sign calculation in [[terminal_partial_recovery]] bounds the parenthesis by $\operatorname{Tr}(\sqrt H\sqrt{D_j})$.

Write $Y=\sqrt M\otimes I_O/\sqrt p$ with factors reordered. The average of $\sqrt{D_j}$ equals the adjoint conjugation average of $Y$ on $F$. Its deviation in Hilbert–Schmidt norm from its projection onto matrices scalar on $F$ is at most $\lambda_r$, by [[rotated_graph]] and $\|Y\|_2=1$. That projection is $$\frac{I_F}{p}\otimes\operatorname{Tr}_F(\sqrt M)\otimes\frac{I_O}{\sqrt p}.$$ For a positive matrix $B$ on $F\otimes L$, the normalized partial trace satisfies $$[\operatorname{Tr}_F(B)/p]^2\preceq\operatorname{Tr}_F(B^2)/p.$$ To see this, average conjugation by a complete Pauli basis on $F$ and expand the positive average of the squared deviations from the average matrix. Applying the inequality to $B=\sqrt M$ gives $(\operatorname{Tr}_F\sqrt M)^2\preceq pH_L$. Positive square root order then bounds the displayed projection by $\sqrt U$. Square root order follows by integrating the order preserving maps $X\mapsto X(X+sI)^{-1}$ against $s^{-1/2}/\pi$ on $s>0$ in the spectral formula for $\sqrt X$.

Pair the averaged square root with $\sqrt H$. The deviation contributes at most $\lambda_r$ by Hilbert–Schmidt Cauchy–Schwarz. The scalar part contributes at most $\operatorname{Tr}(\sqrt H\sqrt U)\le\|\sqrt H\sqrt U\|_1$. Summing the terminal bounds proves the assertion. No commutation of the spectator coefficients has been assumed.

Uses rotated_graph, terminal_partial_recovery, finite_exchange_model

## double_transmission_model

definition

Take $p=2^r$, $t=2r^2$, $m=tp/2$ and $d=8192m$ for sufficiently large integer $r$. Construct two disjoint copies of the six sectors $A,Y,B,X,Q,P$ of [[finite_exchange_model]] at $k=1$ with common parameter $m$. Share the uniform equilibrium $\omega=I/d$ and the remaining sector $T_0$ of weight $t_0=1-66/8192$. In copy one use the original exchange graph. In copy two identify $A$ with a $p$ dimensional input and a tag of dimension $t/2$. Discard this tag and transmit the input to $Y$ with a uniform tag of dimension $t$. Discard the latter tag before the channel $V_t$ of [[rotated_graph]]. Identify $B$ with its $tp=2m$ dimensional output. Dephase its full label in the terminal construction. Keep the six dimensional auxiliary tag and four dimensional terminal tags. In copy $i$ set $\omega_{0,i}=\omega-w(u_{Q_i}+u_{P_i})$.

All other collision rules act in their corresponding copies with common $x=1/8192$, $y=2x$, $j=12x$, $w=8x$, $\alpha=1/16$, $\lambda_F=15/16$, $q=7/8$, $e=1/8$, $h=qw$ and $g=e+h$. The returning preparation is defined by $$t_0(\theta_0-\omega)=\sum_{i=1}^2 A_i,$$ where the summands here denote preparation deviations $$A_i=x(\omega-u_{Y_i})+y\alpha(\omega-s_{0,i})$$ $$ {}+2xe(\omega-u_{P_i})+j(\omega-\sigma_{X_i}).$$ Here $s_{0,i}$ and $\sigma_{X_i}$ are the corresponding transmission and auxiliary stationary images. The initial sector measurement and complete emission access are unchanged. Let $n_*^{(2)}$ be the minimum peak budget under [[carrier_erasure_model]] realizing successful operation $(p_i-p_{i-1})D$ at every $i\ge1$ for this enlarged channel.

Uses finite_exchange_model, rotated_graph, carrier_erasure_model

## erasure_tail_converse

theorem

In the pure erasure model of [[carrier_erasure_model]] at $k=1$, let $J$ be the padded loss count, binomial with parameters $n,\nu$. Every finite budget meeting either population criterion satisfies $$\Pr(2J\ge n-\ell+6)<0.35.$$ Under the reference criterion or simultaneous exact optimality the bound is $0.13$. Thus all four budgets are infinite for $\nu\ge1/2$. In the general model simultaneous exact optimality is impossible with any finite register whenever $a\le\nu$, in the absence of additional reports or with fresh reports having common conditional support.

**Proposed proof**

For pure erasure condition on the loss count. On the displayed event [[complementary_loss_test]] gives conditional mean distance at least $31/32$. If its probability is $p>0$, [[erased_spectator]] gives $31/32<0.466/\sqrt p+0.175$. Thus $p<0.35$. For the reference criterion the square mean bound gives $p\le0.34^2(32/31)^2<0.13$. Exact optimality implies the reference criterion. Since $\ell\ge8$, the event includes $2J\ge n$. At $\nu=1/2$ the latter event has probability at least half by symmetry. At larger $\nu$ a coupling by independent uniform variables shows that its probability cannot decrease.

For the exact assertion with concealed phases condition on the number of nonphase carriers. If this number is zero then $c=l=0$. Otherwise the conditional clean probability is $a/(a+\nu)\le1/2$. Binomial symmetry and monotonicity give $\Pr(c\le l)\ge1/2$. This contradicts [[exact_phase_support]] for every finite $n$ under its report hypotheses.

Uses carrier_erasure_model, erased_spectator, complementary_loss_test, exact_phase_support

## phase_coding_bound

proposition

For a phase string $z$ of weight $t$ on the $f$ noisy carriers put $\pi_f(z)=\eta^t(1-\eta)^{f-t}$ and $$I_n=n-2l+\log_2\pi_f(z).$$ In [[carrier_erasure_model]], for $n\ge k_0$ and $b_0>0$ there is a deterministic encoding and decoding procedure whose probability of incorrect or rejected recovery is at most $$\beta_{b_0}=\Pr(I_n<k_0+b_0)+2^{-b_0}.$$ Without additional reports the detector has zero second reference observation error and third error at most $2\alpha\beta_{b_0}$. If a noiseless private bit reports whether $I_n\ge k_0+b_0$, then $\beta_{b_0}\le h/g$ suffices for simultaneous exact optimality.

**Proposed proof**

For each mask use the allowed set $\mathcal A=\{z\mid I_n\ge k_0+b_0\}$. Every element has conditional probability at least $2^{k_0+b_0-n+2l}$, so $$|\mathcal A|\le2^{n-2l-k_0-b_0}.$$ Apply the restricted syndrome estimate of [[identifiable_erasure_code]]. Conditional on any allowed actual error, the mean probability of a competitor is at most $2^{-b_0}$. Reject when there is no unique allowed candidate and undo a unique candidate otherwise. Averaging over masks and errors supplies a deterministic code with the stated total bound.

Without the bit the detector may incorrectly decode an error outside the allowed set. Use the recovered register for the ideal third decision whenever a correction is produced and any physical third decision on rejection. The second survivor is unchanged. Every correctly decoded component gives the ideal third operation. Two subnormalized positive outputs of trace at most one differ in trace norm by at most two. Multiplication by the graph coefficient and summation over exceptional components proves the error bound. Remaining survivors can be stopped at four for the observation experiment.

With the bit reject every error outside the allowed set. On an affirmative bit also reject ambiguous syndromes. Every accepted correction is exact. The bit depends only on flags and hidden flip count. The Pauli representation implies that event probabilities are independent of the encoded information and their external marginals are preserved up to those probabilities. Apply [[pooled_erasure_attainment]].

Uses identifiable_erasure_code, pooled_erasure_attainment, survivor_observations

## moderate_storage_law

theorem

Use the capacity experiments of [[memory_channel_model]] with independent erasures of fixed probability $0<\nu<1/2$. Put $C=1-2\nu$, $V=4\nu(1-\nu)$ and $\ell=2r$. Along every sequence $k,r\to\infty$ with $\ln k=o(r)$, the budgets $n_1,n_2$ satisfy, for $i=1,2$, $$n_i=\ell/C+(\sqrt{2i}+o(1))\sqrt{V\ell\ln k}/C^{3/2}.$$ The same assertion with $i=1$ holds for the ideal score budget $n_1^0$. When $k=r$, the excess $Cn_i-2r$ is positive for large $r$ and $$\frac{(Cn_i-2r)^2}{Vn_i}=2i\ln r-\ln\ln r+O_\nu(1).$$

**Proposed proof**

For the assigned observation, [[erased_spectator]] and [[exchange_graph]] give $\mathbb E(D')^2=O(k^{-1})$. Under exact optimality the corresponding bound is $16h/g=O(k^{-2})$. Conditional on $n-2J\le\ell-6$, where $J$ is the loss count, the coupling of [[complementary_loss_test]] gives mean distance at least $31/32$. Therefore a necessary condition for budget $n_i$ is $$\Pr(n_i-2J\le\ell-6)=O(k^{-i}).$$ For the more restrictive ideal observation the same necessary bound holds. Padding is as in [[register_padding]].

For sufficiency [[identifiable_erasure_code]] gives an identifiable rejection probability bounded by $$\Pr(n-2J<\ell+4\log_2k)+k^{-4}.$$ Under exact certification the allowed rejection $h/g$ is bounded below by a positive absolute multiple of $k^{-2}$ by [[pooled_erasure_attainment]]. Under the ideal observation score an upper bound $10^{-4}/k$ on the rejection probability suffices by [[transmission_extraction]], since the decoder may output a fixed state on rejection and its infidelity is at most that probability. Thus a sufficiently small constant times $k^{-i}$ for the displayed tail suffices in each problem.

Take $n$ equal to the ceiling of $\ell/C+A\sqrt{V\ell\ln k}/C^{3/2}$ with fixed $A>0$. The standardized endpoint of the loss tail is $A\sqrt{\ln k}(1+o(1))$. The $O(\log k)$ coding displacement is negligible at that scale because $\ln k=o(r)$. By [[binomial_moderate_tail]] the logarithm of either tail, with the corresponding bounded or logarithmic displacement, is $-(A^2/2+o(1))\ln k$. Choosing $A>\sqrt{2i}$ proves the upper bound.

For the minimum budget the necessary tail implies $n_i>\ell-6$. The upper bound gives $\limsup Cn_i/\ell\le1$. A strictly negative limiting relative excess along a subsequence would put the required adverse event above a probability tending to one by concentration of the loss count. Hence $n_i\sim\ell/C$. If $(Cn_i-\ell)/\sqrt{Vn_i}$ were bounded above along any subsequence, the necessary tail would have a positive limiting lower bound by [[normal_tail_estimate]]. Thus the standardized excess tends to positive infinity. A vanishing relative excess is fully compatible with this divergence. Apply [[binomial_moderate_tail]] at the minimum budget. Any subsequence with leading coefficient strictly below $\sqrt{2i}$ violates the necessary tail bound. This proves the two leading coefficients.

When $k=r$, write $z=(Cn-2r)/\sqrt{Vn}$. Throughout the established range $z=\Theta(\sqrt{\ln r})$, one has $z^3/\sqrt n=o(1)$. Both endpoint displacements change $z^2$ by $o(1)$. The necessary bound gives $z^2+2\ln z\ge2i\ln r-O_\nu(1)$. Conversely choose an integer $n$ with $z^2+2\ln z$ just above $2i\ln r$ by a sufficiently large fixed constant. The rounding increment is $o(1)$. The sufficient bound holds by the same tail estimate. The function $z$ increases with $n$. Hence the minimum satisfies $z^2+2\ln z=2i\ln r+O_\nu(1)$. Since $2\ln z=\ln\ln r+O_\nu(1)$, the sharpened formula follows.

Uses memory_channel_model, erased_spectator, exchange_graph, complementary_loss_test, register_padding, identifiable_erasure_code, pooled_erasure_attainment, transmission_extraction, binomial_moderate_tail, normal_tail_estimate

## double_transmission_envelope

theorem

The channel of [[double_transmission_model]] is unital, satisfies $K^4=D$ and has optimal coefficients $0,0,15/16,15/16+7/128,1$. All isolated optima admit classical storage. Simultaneous exact optimality is possible with coherent dimension $m^2$, and the fixed increment population tests on the first copy force dimension greater than $m^2/2$ at cut two with probability greater than $1/32$ on $u_{A_1}$.

**Proposed proof**

The two channel constructions have the same replacement identities by [[exchange_graph]] and [[rotated_graph]]. Each terminal rule is completely positive and trace preserving by the sector vector factorization of [[finite_exchange_envelope]]. The two balancing deviations have disjoint negative supports across copies. The largest negative relative contribution is $27/32$. Hence $t_0\theta_0\succeq0.14\omega$. The trace and stationary cancellation prove unitality.

The returning survivor formulas of [[finite_exchange_envelope]] become $$F_2=\alpha\omega+\frac{\alpha}{t_0}\sum_i[x(\omega-s_{0,i})+ye(\omega-u_{P_i})],$$ $$F_3=\alpha e\left[\omega+\frac{x}{t_0}\sum_i(\omega-u_{P_i})\right],\qquad F_4=0.$$ Positivity follows from disjoint negative supports and $xs_{0,i}\preceq3\omega/4$, $xu_{P_i}\preceq\omega/8$. The upper bounds are $1.001\alpha\omega$ and $1.001\alpha e\omega$. The returning masses are at least $t_0$ at one and $t_0\alpha$ at two. Since $0.14>1.001e$, the returning preparations supply the required positive selections. All other initial sectors have the eligibility and fourth collision identities of [[finite_exchange_envelope]]. The first copy gives the stated upper witnesses at each deadline.

In the second copy the discarded input tag can be measured and forgotten at the first step. The input to the second graph channel is the $p$ dimensional logical coordinate. The assignment extends to arbitrary references and the discarded tag by taking its partial trace. Independent random signs on the $t$ output label coordinates of the auxiliary vector dephase its averaged graph density and preserve the two terminal images individually. Thus the signed pairing proof of [[finite_exchange_envelope]] applies with the same mass $\kappa_0$ and available $\lambda_Fj$. This proves isolated classical attainment. Simultaneous purification costs $m^2$ on the first copy and $p^2$ on the second. Both are available within the stated peak.

For the first copy the free contrast from the other copy is zero, since its preparation outside its own terminal sectors has equal mass on $P_1,Q_1$. The returning contrast on the first copy is still $5x/(4t_0)$. The calculation of [[population_budget]] requires only $5120x/t_0<1$, which holds for the new $t_0$. The same sector and graph mass bounds therefore apply. The proof of [[stable_quadratic_peak]] gives the stated probability and dimension. The enlarged experiment thus preserves a uniform positive quadratic prefactor.

Uses double_transmission_model, finite_exchange_envelope, exchange_graph, rotated_graph, population_budget, stable_quadratic_peak

## carrier_reliability_law

theorem

At $k=1$ in the pure erasure model of [[carrier_erasure_model]] put $c_\nu=1-2\nu$ and $V_\nu=\nu(1-\nu)$. Let $d\to\infty$. For any of $n_*,n_{\mathrm{obs}},n_{\mathrm{pop}},n_{\mathrm{end}}$, denoted by $n_\circ$, uniformly along sequences with $0<\nu<1/2$ and $\nu\ell\to\infty$, one has $$n_\circ=\frac{\ell}{c_\nu}+\Theta\left(\frac{\sqrt{V_\nu\ell}}{c_\nu^{3/2}}+\frac{V_\nu}{c_\nu^2}\right).$$ The order constants can be chosen absolute. If $\nu\ell$ stays bounded, then $n_\circ=\ell+O(1)$ with an additive constant allowed to depend on that bound. For $\nu\ge1/2$ all four budgets are infinite.

**Proposed proof**

The impossibility statement is [[erasure_tail_converse]]. For the upper bound let $J$ be binomial with parameters $n,\nu$. Suppose $$nc_\nu\ge\ell+16+64\sqrt{nV_\nu}.$$ Then $n\ge k_0$. Outside $J-n\nu>32\sqrt{nV_\nu}$ one has $2J+k_0-n\le-15$. Chebyshev's inequality bounds the exceptional probability by $1/1024$ for positive variance. At zero variance it is empty. Therefore $$\mathbb E\min(1,2^{2J+k_0-n})\le1/1024+2^{-15}.$$ This is below $h/g$ throughout the fixed increment family. Apply [[pooled_erasure_attainment]]. Exact optimality meets the other criteria by [[population_budget]].

Put $A=\ell+16$, $c=c_\nu$ and $V=V_\nu$. The positive root of the sufficient inequality in $\sqrt n$ is $$\frac{64\sqrt V+\sqrt{4096V+4cA}}{2c}.$$ Rounding its square upward gives a sufficient integer. The elementary square root inequality bounds the result by $$\ell/c+O(1/c+\sqrt{V\ell}/c^{3/2}+V/c^2).$$ If $\nu\ell\to\infty$, the first error term is absorbed by the second. If $\nu\ell$ is bounded then $c\to1$ and the bound is $\ell+O(1)$.

Necessity in [[erasure_tail_converse]] gives $n>\ell-6$, since otherwise its event has probability one. Thus $nV_\nu\to\infty$ in the divergent regime. If $nc_\nu-\ell\le\sqrt{nV_\nu}/2$ along a subsequence, the standardized endpoint of the necessary upper tail event is at most $1/4+3/\sqrt{nV_\nu}$. By [[normal_tail_estimate]] its limiting lower probability exceeds $0.39$, contradicting the bound $0.35$. This argument applies to every sequence in the stated regime.

Write $D_0=nc_\nu-\ell$. Eventually $D_0\ge\sqrt{nV_\nu}/2$. Thus $n\ge\ell/c_\nu$ and $D_0\ge\sqrt{V_\nu\ell/c_\nu}/2$. Also $4D_0^2\ge V_\nu(\ell+D_0)/c_\nu$ implies $D_0\ge V_\nu/(4c_\nu)$. The maximum of these lower bounds is at least half their sum. Division by $c_\nu$ proves the lower order with absolute constants. In the bounded regime $n>\ell-6$ suffices for the additive lower bound.

Uses erasure_tail_converse, pooled_erasure_attainment, population_budget, normal_tail_estimate, carrier_erasure_model

## hidden_phase_law

theorem

In [[carrier_erasure_model]] take $k=1$, $s>0$ and fixed $a,\nu,s,\eta$ and positive reference tolerance. Let $d\to\infty$ and put $$C_{\mathrm{ex}}=a-\nu,\qquad C_{\mathrm{obs}}=a-\nu+s(1-H_2(\eta)).$$ In the absence of extra reports, or with fresh finite valued reports of common conditional support, if $a>\nu$ then $$n_*=\ell/C_{\mathrm{ex}}+\Theta(\sqrt\ell).$$ If $a\le\nu$ the exact budget is infinite under those report assumptions. The exact estimates are uniform in the magnitude of the positive concealed flip probability.

For the observation problems assume no additional report or allow a reliable count report. If $a\ge\nu$, each of $n_{\mathrm{obs}},n_{\mathrm{pop}},n_{\mathrm{end}}$, denoted by $n_\circ$, satisfies $$n_\circ=\ell/C_{\mathrm{obs}}+\Theta(\sqrt\ell).$$ Both fluctuation orders have strictly positive lower constants. The observation constants may depend on the fixed noise parameters and tolerance. No fluctuation coefficient is asserted.

**Proposed proof**

For exact certification with $a>\nu$, the count $W_n=c-l$ sums independent scores $1,-1,0$ with probabilities $a,\nu,s$. Its mean is $nC_{\mathrm{ex}}$ and variance $nV$, where $V=a+\nu-(a-\nu)^2>0$. By [[exact_phase_support]] one must have $n>\ell-6$. If $nC_{\mathrm{ex}}-\ell\le\sqrt{nV}/4$ along a subsequence, the standardized lower tail $W_n\le\ell-6$ has limiting lower probability exceeding $0.39$ by [[normal_tail_estimate]]. This contradicts the necessary bound. The excess budget is therefore bounded below by a positive multiple of $\sqrt\ell$.

For the upper bound take the ceiling of $\ell/C_{\mathrm{ex}}+A\sqrt\ell$ with sufficiently large fixed $A$. With $b_n=n^{1/4}$ one has $$\mathbb E\min(1,2^{k_0-W_n})\le\Pr(W_n<k_0+b_n)+2^{-b_n}.$$ Chebyshev's inequality makes this smaller than $h/g$ for sufficiently large $A$ and then all sufficiently large $d$. Apply [[pooled_erasure_attainment]]. Both arguments use only the support of the phase distribution. At $a\le\nu$ apply [[erasure_tail_converse]].

For the observation problems the score $I_n$ of [[phase_coding_bound]] sums independent carrier scores. They are $1$ on clean carriers, $-1$ on erased carriers, $1+\log_2(1-\eta)$ on noisy carriers without a flip and $1+\log_2\eta$ on noisy carriers with a flip. Its mean is $nC_{\mathrm{obs}}$ and variance $nV_I$ with $V_I>0$. For $a\ge\nu$ the mean rate is positive. Choose the ceiling of $\ell/C_{\mathrm{obs}}+A\sqrt\ell$. With $b_0=n^{1/4}$ Chebyshev's inequality in [[phase_coding_bound]] gives $2\alpha\beta_{b_0}\le\epsilon$ for sufficiently large fixed $A$ and then sufficiently large $d$. By [[population_budget]] this meets both population criteria.

For necessity put $U_n=-\log_2\Pr(t\mid f)$. The identity $\Pr(t\mid f)=\binom ft\pi_f(z)$ gives $$T_n=I_n+(l-c)_++U_n.$$ Conditional on $f$ there are at most $n+1$ values of $t$, so $\Pr(U_n>b_0)\le(n+1)2^{-b_0}$. In particular $U_n/\sqrt n\to0$ in probability. Since $T_n\le n$, [[phase_environment_test]] implies $n>\ell-18$.

If $a>\nu$, the probability of $l>c$ tends to zero by Chebyshev's inequality. If $nC_{\mathrm{obs}}-\ell\le\sqrt{nV_I}/4$ along a subsequence, restrict $U_n$ to at most $n^{1/4}$ and $l$ to at most $c$. The normal limit at the displaced endpoint gives limiting lower probability exceeding $0.39$ for $T_n\le\ell-18$. This contradicts [[phase_environment_test]].

At equality $a=\nu$ put $Y_n=f+\log_2\pi_f(z)$. Its independent scores are zero off the noisy positions and equal to the two noisy scores on them. Its mean is $nC_{\mathrm{obs}}$ and variance $nV_Y$ with $V_Y>0$. The covering coupling in [[phase_environment_test]] gives $\widehat T_n=Y_n+U_n$ and the same necessary probability bound $0.35$. If $nC_{\mathrm{obs}}-\ell\le\sqrt{nV_Y}/4$ along a subsequence, the normal limit and the surprisal estimate again give a limiting lower probability exceeding $0.39$. This establishes a positive fluctuation lower bound at equality. In each case the required positive multiple of $\sqrt n$ in the score excess gives a positive multiple of $\sqrt\ell$ in the budget excess.

Uses carrier_erasure_model, survivor_observations, exact_phase_support, phase_environment_test, erasure_tail_converse, pooled_erasure_attainment, phase_coding_bound, normal_tail_estimate, pauli_coding

## high_arrival_capacity

theorem

For all sufficiently large $r$ the channel of [[high_arrival_model]] is unital, reaches equilibrium after four collisions, has optimal coefficients $0,0,\lambda_F,\lambda_F+\alpha q,1$ and admits classical isolated optima. Every detector meeting its population score has second surviving mass in $B$ equal to $1-O(1/r)$. For every fixed finite dimensional memory channel, $$\lim_{r\to\infty}2r/n'_1(r)=Q(\mathcal N).$$ For pure erasure of fixed probability $0<\nu<1/2$ and either $n=n'_1(r)$ or $n=n'_2(r)$, $$n(1-2\nu)-2r\sim4\sqrt{n\nu(1-\nu)\ln r}.$$

**Proposed proof**

The diagonal label blocks of the normalized Choi density are $I/(4m^2)$, giving a channel and $EV=TV=D_{u_B}$. For the stationary image the off diagonal reference traces between $I,U\otimes I$ and between $S,(U\otimes I)S$ vanish. Each other off diagonal reference trace has norm one before normalization by the exchange identity on matrix units. The diagonal reference traces are $mI$. The block row sum bound gives $s_0\preceq(1+2/m)u_B$. The negative relative balancing contributions on $Y,B,Q,P$ are bounded by $1/2$, $\alpha(1+2/m)/2$, $9/16$ and $e/2+7/16$. Thus $t_0\theta_0\succeq0.05\omega$ for large $r$. The stationary cancellation and reset following $W,W_X$ are the identities in [[finite_exchange_envelope]].

The formulas there for $F_2,F_3,F_4$ remain valid with the new parameters and $y=2x$. In particular $F_4=0$. On $T_0$ the first preparation has combined $Q,P$ mass at least $0.05(16x)/t_0$. The next collision on this mass prepares $\omega$. For sufficiently large $r$ this mass exceeds $\lambda_F+\alpha q$, which tends to zero. Choose the required second success and withhold a stationary portion for third success. At four accept the complement, whose free evolution gives the remaining scalar replacement by the fourth collision identity. The other initial sectors use the eligibility argument of [[finite_exchange_envelope]]. On $A$ the test of output $Q$ proves the upper bounds. For isolated pairing use independent uniform signs on the four label coordinates of the auxiliary vector. They dephase the graph on average and preserve its dephased and replacement images individually. The required mass is at most $16\sqrt{8/63}\,x/r<8x/r=\lambda_Fj$, since $g\le1$ and $\alpha\le1$. The cross cancellation and positive $P$ selection of [[finite_exchange_envelope]] apply with the two dimensional tag. The exact optimal policy uses one purification of dimension $m^2$.

Use $b,o,s_P,f_Q,\mu$ as in [[population_budget]] with this graph. The exterior free contrast is nonpositive. From $T_0$ it equals $x(1-4e)/t_0$, from $X$ it is $-1/8$, and the remaining exterior sectors have zero contrast. Thus $d_2\le eb$. The free $P$ mass is at most $gb+o$. Consequently $$W'\le cb-s_P-(L-1)o-Lf_Q.$$ Free domination gives $b\le\alpha+4x/r$ and $\mu\le4x/r$. Substituting the required score and $h=8x^2/r^2$ gives $$b=1-O(1/r),\quad s_P=O(r^{-2}),\quad o+f_Q=O(r^{-4}).$$ The terminal row calculation of [[erased_spectator]] uses only $E,T$ and the two terminal amplitudes. It gives $\mathbb E\delta^2=O(r^{-2})$ and $\mathbb E v=O(r^{-1})$.

For a graph supported joint density write $H$ for its inverse image on $FOL$ and $M$ for its reference and spectator marginal. The first two label blocks of the dephasing discrepancy imply $$\|H-M\otimes u\|_1+\|SHS-M\otimes u\|_1\le4\delta.$$ The first term bounds $\|H_{OL}-u\otimes H_L\|_1$ and the second bounds $\|H_{OL}-M\|_1$. A triangle inequality gives $\|H-u_Z\otimes H_L\|_1\le8\delta$. The four dephased blocks have equal distance from their uniform product after undoing their unitaries. For an arbitrary component, normalized projection onto the graph changes its purifying vector by at most $\sqrt{2v}$ and its density by at most $2\sqrt v$. If $v=1$ use the trace norm bound two. Applying the graph estimate and triangle inequalities gives $D'\le8\delta+C_1\sqrt v$ for an absolute constant $C_1$.

For code extraction select a pure refinement with $\delta+v=O(1/r)$. On the normalized graph projection the purification distance of dephasing from replacement is at most $\sqrt\delta+2\sqrt{2v}$. Indeed for densities $A,B$, testing $A-B$ with the sign of $\sqrt A-\sqrt B$ gives a lower bound $\operatorname{Tr}(|\sqrt A-\sqrt B|(\sqrt A+\sqrt B))$, at least $\operatorname{Tr}(\sqrt A-\sqrt B)^2$ in the eigenbasis of the difference. Thus $d_p(A,B)^2\le\|A-B\|_1$ by [[purification_distance]]. The projection terms follow from contractivity. For block diagonal densities of the same uniform label weights the squared purification distance is the average of the squared block distances by the square root formula. Apply the preceding first two label argument in purification distance using marginal contraction. The projected graph density on $ZL$ is within purification distance $O(r^{-1/2})$ of $u_Z\otimes H_L$. Undoing the graph isometry is legitimate on the occupied support. The projection acts on the reference and system before memory noise, giving a pure encoded input vector. By [[purification_distance]] this yields a transmission code with infidelity $O(1/r)$. The capacity converse of [[binary_capacity]] now applies. For achievability insert an exponentially accurate transmission code into the ideal graph policy. Trace distance from the ideal pure purification is at most twice the square root of the infidelity by purification and the pure state overlap formula. Each term of the score changes by at most a constant times $r^2$ times this distance, eventually below the allowed $r^{-2}$ in total.

For pure erasure the proof of [[complementary_loss_test]] copies a four dimensional label. The ratio $D_0/M$ is unchanged since the tested dimension is now $4N$. On the adverse event $n-2J\le2r-6$ its conditional mean $D'$ is at least $31/32$. Conditional graph leakage has unchanged mean because the padded mask is independent of the preceding encoding. If the event has probability $p_0$, the preceding bound on $D'$ gives $31/32\le O(1/(r\sqrt{p_0}))+O(r^{-1/2})$. Hence $p_0=O(r^{-2})$. Exact optimality has the ideal score and obeys the same necessity. Conversely [[pooled_erasure_attainment]] applies with the new positive terminal split and allows rejection $h/g=\Theta(r^{-2})$. The binomial argument in [[moderate_storage_law]] with exponent two gives the stated common coefficient. The storage decision is reached with probability tending to one, while its third success increment $\alpha q$ tends to zero.

Uses high_arrival_model, finite_exchange_envelope, erased_spectator, purification_distance, binary_capacity, complementary_loss_test, pooled_erasure_attainment, moderate_storage_law

## private_noise_bit

theorem

Under the hypotheses of [[hidden_phase_law]] with $a\ge\nu$, allow a noiseless private bit after each encoding. The bit may be a deterministic function of that cut's actual flags and hidden flip count, chosen using preceding information. Let $n_{\mathrm{bit}}$ be the minimum peak budget realizing public successful operation $(p_i-p_{i-1})D$ at every $i\ge1$. Then $$n_{\mathrm{bit}}=\ell/C_{\mathrm{obs}}+\Theta(\sqrt\ell).$$ It suffices to use the bit at cut two. If the reported bit instead undergoes an independent binary flip of probability strictly between zero and one at every finite dimension, the exact budget obeys the common conditional support conclusion of [[hidden_phase_law]]. At $a=\nu=0$ even independent corruption of probability $\exp(-d)$ precludes every finite exact budget. A fresh report which independently suppresses a true affirmative with probability $10^{-3}$ and never produces a false affirmative still permits the displayed exact rate.

**Proposed proof**

For attainment use $b_0=n^{1/4}$ and report whether $I_n\ge k_0+b_0$. The bit is a function of the flags and flip count. With $n$ the ceiling of $\ell/C_{\mathrm{obs}}+A\sqrt\ell$, the variance calculation of [[hidden_phase_law]] and Chebyshev's inequality make $\beta_{b_0}\le h/g$ for sufficiently large $A$ and $d$. Apply [[phase_coding_bound]] and [[pooled_erasure_attainment]].

An exact optimal detector meets all observation criteria. By [[register_padding]] the full padded count suffices to simulate the reliable report at each actual length. The converse of [[phase_environment_test]] grants this count. The observation lower bound proof of [[hidden_phase_law]] therefore gives the same positive fluctuation order for $n_{\mathrm{bit}}$.

Under independent binary corruption of probability strictly between zero and one, both received values have positive conditional probability for every phase string at every preceding history and mask. The support hypothesis of [[exact_phase_support]] applies independently of the magnitude of the corruption. The exact lower bounds of [[hidden_phase_law]] apply unchanged. Ignoring the corrupted bit supplies the corresponding upper bound when $a>\nu$.

For the one sided suppression report use the same threshold and reject on every received negative. Every received affirmative is genuine. The preceding exact recovery procedure remains valid on its accepted event and has total rejection probability at most $\beta_{b_0}+10^{-3}$. Throughout the fixed increment family $h/g>0.006$. Choose $A$ so that this larger rejection probability is at most $h/g$. The pooled positive split proves exact attainment. A perfect count report can simulate the one sided report by local randomization, so the count converse also bounds its rate. This example explains why the conditional support hypothesis is needed.

Uses hidden_phase_law, register_padding, phase_coding_bound, pooled_erasure_attainment, phase_environment_test, exact_phase_support, erasure_tail_converse

## population_precision

proposition

Assume the independent repetitions, trusted channel dynamics, complete emission access and private observation choices of [[survivor_observations]]. In the ordinary terminal experiment put $L=512k^2$, $\Delta=10^{-6}/k^2$ and $W_0=1/(512k)$. In [[high_arrival_model]] put $L=r^2$, $\Delta=r^{-2}$ and $W_0=\alpha(c-h)$. Absolute calibration errors below $\Delta/(22L)$ in each of the four terminal moments suffice to keep the ordinary score error below $\Delta/2$. In the high arrival experiment $\Delta/(8L)$ suffices for all sufficiently large $r$. In the two observation population experiment an error below $10^{-6}/40004$ in each population suffices for a score error below $10^{-6}/2$.

With access only to the stopping record and the binary terminal outcome, consider the promise that the true score is at least $W_0$ or is below $W_0-\Delta$. For error probability $0<\delta\le1/4$ the worst case number of independent repetitions required to distinguish these hypotheses has orders $$\Theta(k^7\ln(1/\delta)),\qquad\Theta(r^6\ln(1/\delta))$$ in the ordinary and high arrival experiments, respectively. These statements concern the specified score gap and allow arbitrary detector implementations within the model.

**Proposed proof**

For calibration, sum the absolute coefficients of the four moments in the score. They total $10L+3/32$ in the ordinary experiment and at most $4L$ for large $r$ in the high arrival experiment. The two observation population sum is less than $20002$. The asserted sufficient errors follow.

For the sampling assertion put $I_i=1_{\tau>i}$. Use $a_0=3/32$ in the ordinary experiment and $a_0=g-c$ in the high arrival experiment. In both cases a single trial score is $$X=(1_{\zeta=1}-L1_{\zeta=-1})I_3$$ $$ {}+[L(\zeta/e-1)-a_0]I_2.$$ Its expectation is the specified score. In the ordinary experiment $e=1/8$, so $|X|\le11LI_2$. By [[population_budget]], under the upper hypothesis $t_2=b+o\le0.063/k$. Hence $\mathbb E X^2=O(k^3)$.

In the high arrival experiment the free contrast also satisfies $d_2\ge eb-o$, since exterior contrasts are at least minus one. By [[high_arrival_capacity]], the upper hypothesis implies $o=O(r^{-4})$. Therefore $$\Pr(I_2=1,\zeta=-1)\le qb/2+o=O(r^{-2}).$$ The positive outcome score is bounded because $Lq/e=O(1)$. The negative outcome score has magnitude $O(r^2)$. Hence $\mathbb E X^2=O(r^2)$ under the upper hypothesis.

Let $V$ be the corresponding upper bound on the second moment under the upper hypothesis and let $D_0$ bound $|X|$ for all detectors. Use a block of $M$ trials. Reject the upper hypothesis if the empirical second moment exceeds $2V$ or the empirical mean falls below $W_0-\Delta/2$. Writing $s_2=\mathbb E X^2$, the variance of the empirical second moment is at most $D_0^2s_2/M$. When $s_2\le V$, the probability of an erroneous second moment rejection is at most $D_0^2/(MV)$. When $s_2>4V$, the probability of passing the second moment test is at most $D_0^2/(MV)$. For $s_2\le4V$ the probability of a mean decision error across the promised gap is at most $16V/(M\Delta^2)$. Choose $M$ a sufficiently large constant times $V/\Delta^2+D_0^2/V$. Both errors are then below $1/8$. For independent blocks, the probability of an erroneous majority among $B_0$ blocks is at most $2^{B_0}(1/8)^{B_0/2}$ by summing over subsets. This gives the claimed upper orders.

For necessity start with the exact optimal detector. Withhold mass $u_0=2\Delta/(L+a_0)$ of second successes until three, independently thinning that class. The withheld operation is a scalar replacement and remains so at three. Both affected success classes have fair terminal outcomes because their output is stationary. The score decreases by exactly $2\Delta$. The third success class gains mass $u_0$ and the second loses mass $u_0$. The other outcome probabilities are unchanged. These are valid probabilities for all sufficiently large parameters. If $P_0$ is the ideal record law and $P_1$ the modified one, direct summation gives $$\sum_x\frac{(P_1(x)-P_0(x))^2}{P_0(x)}=u_0^2(1/\lambda_F+1/(\alpha q)).$$ Denote the sum by $\chi^2$. It has orders $k^{-7}$ and $r^{-6}$, respectively. For a rejection event with both errors at most $\delta$, Cauchy–Schwarz applied to the product likelihood ratio on $M$ trials gives $(1-\delta)^2\le\delta(1+\chi^2)^M$. Taking logarithms proves the lower orders. The two single trial laws have total variation distance $u_0$, so sufficiently large systematic uncertainty can also obscure the distinction. Without the promised separation of scores, arbitrarily close alternatives admit no uniform finite sampling guarantee.

Uses survivor_observations, population_budget, high_arrival_model, high_arrival_capacity, finite_exchange_envelope

## exact_fluctuation_bracket

theorem

In the fixed increment experiment take $d=8192m$ and let $m\to\infty$. In [[carrier_erasure_model]] fix $0<\nu<a$ with $s\ge0$. Assume no additional reports or fresh finite valued reports with common conditional support as in [[exact_phase_support]]. Put $C_*=a-\nu$, $V_*=a+\nu-C_*^2$ and $\theta=7/1031$. Every sequence realizing public successful operation $(p_i-p_{i-1})D$ at all times with peak budgets $n$ satisfies $$\Pr(c-l\le\ell-n^{1/4})\le2h/g+o(1).$$ The minimum exact budget obeys $$\liminf\frac{n_*C_*-\ell}{\sqrt{n_*V_*}}\ge\Phi^{-1}(1-2\theta),$$ $$\limsup\frac{n_*C_*-\ell}{\sqrt{n_*V_*}}\le\Phi^{-1}(1-\theta).$$ These are bounds on the fluctuation coefficient for the original channel.

**Proposed proof**

Apply the mandatory projection and computational resolution of [[exact_phase_support]]. Conditional on the noisy positions and resolved computational coordinates, a pure graph encoding remains on $r_0=c+l$ nonphase carriers. The erased subset has independent Bernoulli law with parameter $p=\nu/(a+\nu)<1/2$. This includes pure erasure. The auxiliary selection has zero $Q$ failure componentwise. Its unconditional mean successful $P$ mass is at most $h$ per unit initial graph mass.

The adverse event is $E_b$ of [[adverse_mask_fidelity]] with $D=1$, $b=n^{1/4}$ on the remaining carriers. Since $n>\ell-6$ by [[exact_phase_support]], the length tends to infinity. Uniformity permits integration over preceding histories and computational resolutions. Write $p_0$ for the event probability. By [[terminal_partial_recovery]] its total selected failure mass on $P$ is at most $g(p_0/2+o(1))$. Its available mass is $gp_0$. Thus its mandatory success consumes at least $gp_0/2-o(1)$ of the unconditional successful $P$ budget. This contribution cannot exceed the total $h$, proving the tail inequality. No componentwise upper bound on successful $P$ mass was used.

For the minimum length [[carrier_reliability_law]] or [[hidden_phase_law]] gives $n_*\sim\ell/C_*$. The independent scores $1,-1,0$ have mean $C_*$ and variance $V_*>0$. Since $n_*^{1/4}/\sqrt{n_*V_*}\to0$, [[normal_tail_estimate]] and $h/g=7/1031$ turn the necessary probability bound into the lower quantile. Any subsequence on which the standardized excess stays below that quantile by a fixed amount would have larger limiting lower tail probability.

For sufficiency choose $z>\Phi^{-1}(1-\theta)$ and take the ceiling of $$\ell/C_*+z\sqrt{V_*\ell}/C_*^{3/2}.$$ The standardized excess tends to $z$. The coding bound of [[identifiable_erasure_code]] is at most $\Pr(c-l<k_0+n^{1/4})+2^{-n^{1/4}}$. Its limit is $\Phi(-z)<\theta$. Hence [[pooled_erasure_attainment]] applies for all sufficiently large dimensions. The standardized excess increases with positive length, so the minimum satisfies the same limiting upper bound. Let $z$ decrease to the displayed upper quantile.

Uses exact_phase_support, adverse_mask_fidelity, terminal_partial_recovery, normal_tail_estimate, carrier_reliability_law, hidden_phase_law, identifiable_erasure_code, pooled_erasure_attainment

## sharp_double_fluctuation

theorem

In [[double_transmission_model]] assume no additional noise report and fix $0<\nu<a$ with $s=1-a-\nu\ge0$. When $s>0$ allow any fixed $0<\eta<1/2$. Put $C_*=a-\nu$, $V_*=a+\nu-C_*^2$, $\theta=7/1031$ and $L=2\log_2d$. Along the specified family as $r\to\infty$, $$n_*^{(2)}=L/C_*+\Phi^{-1}(1-\theta)\sqrt{V_*L}/C_*^{3/2}$$ $$ {}+o(\sqrt L).$$ The same conclusion holds for fresh finite valued additional reports having common conditional support. The coefficient concerns the enlarged channel and the complete optimal public stopping law.

**Proposed proof**

Use the second input sector and its logical maximally entangled test with a fixed input tag. Exact optimality and positivity force every refined second survivor onto its graph and force zero $Q_2$ mass on almost every third failure. The phase support reduction of [[exact_phase_support]] uses only this zero mass property and the action of the diagonal phase group on the register. Its proof applies to the larger output label. It gives a mathematical selection with zero $Q_2$ failure componentwise and unconditional mean successful $P_2$ mass at most $h$ per unit initial graph mass. The selection is dominated by the corresponding full free continuation including the lost spectator.

Conditional on the phase noisy positions and their computational resolution, the remaining encoding is pure on a space of dimension $p^2$ and $c+l$ carriers, with independent erasure probability $\nu/(a+\nu)<1/2$. For a peak length $n$ set $$E_n=\{c-l\le2\log_2p-n^{1/4}\}.$$ The first copy and [[exact_phase_support]] imply $n\to\infty$. By [[adverse_mask_fidelity]] the integrated product root fidelity on $E_n$ tends to zero uniformly over all conditional encodings. The contraction parameter $\lambda_r$ of [[rotated_graph]] also tends to zero. Integrating [[rotated_terminal_bound]] therefore bounds selectable $P_2$ failure on this event by $o(1)$. Its total available mass is $g\Pr(E_n)$. Mandatory success on this event costs at least $g\Pr(E_n)-o(1)$ of the unconditional budget. Consequently $$\Pr(E_n)\le h/g+o(1)=\theta+o(1).$$ The argument does not impose the unconditional budget on each mask separately.

For sufficiency use a code of [[identifiable_erasure_code]] carrying $\lceil2\log_2m\rceil$ logical qubits. It accommodates either graph purification by embedding the smaller space. The same good masks permit recovery on either copy. Apply the positive split of [[pooled_erasure_attainment]] separately in the two sectors. This gives exact public certification whenever $$\Pr(c-l<\lceil2\log_2m\rceil+n^{1/4})+2^{-n^{1/4}}\le\theta.$$ Classical choices between the input sectors require no additional quantum resource.

The first copy lower bound and the last sufficient condition imply $n_*^{(2)}\sim L/C_*$. Indeed the first copy gives the leading necessary rate by [[exact_phase_support]] and concentration, and any fixed positive excess fraction gives the sufficient condition by Chebyshev's inequality. Both $L-2\log_2p$ and $L-2\log_2m$ are $O(\log r)=o(\sqrt L)$. The two tail conditions thus differ in their standardized endpoints by $o(1)$ at lengths of order $L$. By [[normal_tail_estimate]] the necessary condition implies $$\liminf\frac{n_*^{(2)}C_*-L}{\sqrt{n_*^{(2)}V_*}}\ge\Phi^{-1}(1-\theta).$$ Conversely for each fixed $z>\Phi^{-1}(1-\theta)$ take the ceiling of $L/C_*+z\sqrt{V_*L}/C_*^{3/2}$. The sufficient lower tail tends to $\Phi(-z)<\theta$. Letting $z$ decrease to the lower quantile gives the matching upper limit. Substitution of $n_*^{(2)}\sim L/C_*$ proves the expansion. The second sector suppresses the individual partial recovery mechanism of [[partial_recovery_example]] through its uniform contraction on spectator coefficients. The argument leaves the coefficient in [[exact_fluctuation_bracket]] unresolved.

Uses double_transmission_envelope, exact_phase_support, adverse_mask_fidelity, rotated_graph, rotated_terminal_bound, identifiable_erasure_code, pooled_erasure_attainment, normal_tail_estimate, partial_recovery_example, exact_fluctuation_bracket

## physical_storage_consequence

corollary

There are unital channels reaching exact equilibrium after four collisions for which every isolated optimal reset deadline is attainable with classical storage, while realizing the public successful operation $(p_i-p_{i-1})D$ at every $i\ge1$ requires $2\log_2d+O(1)$ noiseless qubits. In the fixed increment family either population measurement of [[survivor_observations]] enforces the same leading storage order on an unentangled input. Under independent erasure at fixed probability $0<\nu<1/2$, the minimum peak physical register for this complete optimal law or for any of the three observation criteria has size $$\frac{2\log_2d}{1-2\nu}+\Theta_\nu(\sqrt{\log d}).$$ With no erasures and clean probability $0\le a<1$, the exact and observation rates in logical qubits per physical qubit, without additional reports, are respectively $$a,\qquad1-(1-a)H_2(\eta).$$ At $a=0$ the exact budget is infinite for every positive concealed flip probability, whereas the observation rate approaches one as $\eta\downarrow0$. The private indicator of [[private_noise_bit]] restores the latter rate for exact optimal certification. More generally the optimized scaled terminal experiments of [[binary_capacity]] determine the unassisted transmission capacity of the physical memory.

**Proposed proof**

The fixed channel and classical isolated policies are supplied by [[finite_exchange_envelope]]. The noiseless lower bound is [[stable_quadratic_peak]] and the upper bound uses a purification of dimension $N$. As $m=\lfloor d/8192\rfloor$, one has $\ell=2\log_2d+O(1)$. Substitution into [[carrier_reliability_law]] proves the erasure assertion. Setting $\nu=0$ in [[hidden_phase_law]] gives the indicated rates and impossibility at zero clean probability under its exact report convention. Binary entropy tends to zero as the positive flip probability tends to zero. The indicator assertion follows from [[private_noise_bit]]. These rate statements take the large dimension limit at fixed positive phase noise before the weak noise limit. The optimized capacity conclusion is [[binary_capacity]], with its joint growth condition on the experiment parameters and the measurement precision specified in [[population_precision]].

The detector has no feedback, so register losses cannot change the reduced dynamics or equilibrium. The classical isolated policies remain available. The memory requirement arises from preserving correlations needed to make later public decisions compatible with earlier ones. Deterministic stopping at four gives an exact reset without any quantum register and fails the required earlier deadlines, as proved in [[stable_quadratic_peak]]. Exact optimal certification under common conditional support requires accommodation of every concealed disturbance of positive conditional probability. Finite observation accuracy permits exploitation of their distribution.

The population inequalities are resource witnesses within the specified physical model. Meeting a score does not imply exact reset of a reference entangled input. Indeed [[phase_coding_bound]] supplies detectors meeting the observation thresholds in a regime where exact optimal certification is impossible. The reference observations concern unnormalized surviving operations. Conditioning a subnormalized operation on a rare announcement entails division by its probability, so these observations give no success probability independent guarantee on conditional state error. A single successful experiment of known register size gives a capacity lower bound through [[transmission_extraction]] and [[pauli_coding]]. The limiting equality requires optimization over the allowed detectors.

Uses finite_exchange_envelope, stable_quadratic_peak, carrier_reliability_law, hidden_phase_law, private_noise_bit, phase_coding_bound, binary_capacity, survivor_observations, population_precision, transmission_extraction, pauli_coding
