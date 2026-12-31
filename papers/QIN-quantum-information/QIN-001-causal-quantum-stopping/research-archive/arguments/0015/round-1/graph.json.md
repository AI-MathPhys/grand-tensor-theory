# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful invariant density and $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives the entire emission, including preparation partners, discarded input coordinates and coherent records of alternative operations. Its initial memory is independent of the input and every reference. It acts only on its retained memory and the emissions and has no feedback into the system. Classical records, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut is charged. Only the first success time $\tau$ is public. Exact stopping requires the operation of $\tau=i$ to be $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{a,b}\lvert a\rangle\langle b\rvert\otimes L(\lvert a\rangle\langle b\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0\mid J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $\Delta_i=p_{i+1}-p_i$, $\mathcal R_i=K^i-p_iD$ and $R_i=J(\mathcal R_i)$. Isolated optimality permits a different detector at each deadline. Simultaneous optimality requires cumulative probability $p_i$ at every deadline under one detector. The peak coherent dimension is the supremum over cuts of the essential supremum of the retained dimension on live histories $i<\tau$, tested on $\omega$. Dimension one means classical storage alone. A register of dimension $r$ requires $\lceil\log_2r\rceil$ qubits. All system operators act on finite dimensional spaces. An asterisk denotes adjoint. Inverses on singular supports are taken on their ranges. Use $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ for operator, trace and Hilbert–Schmidt norms. Map inequalities denote complete positive order. Write $u_E$ for the uniform density on a space $E$ and $D_f(X)=\operatorname{Tr}(X)f$. Preparation rules specified on densities extend linearly by input trace. Classical sums include integrals over measurable records.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative probability at most $p_i$ at deadline $i$. One causal detector attains all these bounds with peak coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$. The peak convention is independent of the faithful test density.

**Proposed proof**

Extend earlier successful operations to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting all outcomes gives $K^i$. Complete positivity of the difference gives the upper bound by Choi positivity [@choi]. In finite dimensions the criterion follows by factoring a positive Choi matrix into vectorized Kraus columns. Rank gives $p_0=0$. Applying $\mathrm{id}\otimes K$ proves monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_i B_\omega+R_{i+1}.$$

Retain a purification of the failed operation. After the next emission write its vectorized Kraus columns as a matrix $F$ and concatenate separate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Using the positive eigenvalues and corresponding left eigenvectors of this common matrix, write $$F=\sum_j\sqrt{a_j}u_jv_j^*,\qquad G=\sum_j\sqrt{a_j}u_jw_j^*.$$ On the occupied purifying support send the coordinatewise conjugates of the $v_j$ to those of the $w_j$. Add unused output coordinates when necessary and complete the orthonormal systems to extend the map to an isometry on the entire incoming memory and emission. Measuring the two column blocks releases success or retains a purification of the new failure. This implements any positive decomposition of a purified operation, including for a nonminimal dilation and reference entangled inputs. A vanishing residual terminates the recursion. Faithfulness and maximality make every nonzero $R_i$ singular, proving the peak bound.

Nonnegative summation of survival indicators gives the mean formula. If $p_i\to1$, every nonzero $R_i/S_i$ is a channel Choi matrix of trace $d$. Thus $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ fixes $\omega$, hence $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate. If all $p_i$ vanish, the upper bound excludes almost sure stopping.

Every measurable history event has a positive input effect. Zero expectation on a faithful density forces that effect to vanish. Apply this observation at each cut and take a countable union. The purification argument is inherited from the supplied calculations.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient of [[reset_model]] can be strictly smaller than the coefficient obtained by optimizing over replacement densities.

**Proposed proof**

Measure a two dimensional input in a fixed basis and prepare the classical distribution in the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing a dominated replacement preserves domination and its mass. The largest common classical mass is the sum of the componentwise minima, equal to $1/2$. Normalizing those minima attains it. This distinction is relevant to the comparison with [@doeblin] and [@exclusion].

Uses reset_model

## exchange_graph

lemma

Let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify the reference and the second factor of $B$ with $\mathbb C^m$. Let $S$ exchange these two factors. Define an isometry $G$ from their tensor product $Z$ by $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2,$$ with the bit on the output. There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and let $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$. For a positive matrix $H$ on $Z$ with an arbitrary finite spectator $L$ put $$\delta(H)=\|(\mathrm{id}\otimes(E-T)\otimes\mathrm{id}_L)(GHG^*)\|_1,$$ where $G$ is extended by the identity on $L$. Then $$\|H-u_Z\otimes H_L\|_1\le2\delta(H),\qquad H_L=\operatorname{Tr}_ZH.$$ Without a spectator, $\operatorname{rank}H\le r$ implies $\delta(H)\ge(1-r/N)\operatorname{Tr}(H)$.

**Proposed proof**

The diagonal bit blocks of $R$ are $I/(2N)$. Its reference marginal is $u$, so Choi factorization gives a channel. Dephasing yields $u\otimes u_B$. Taking the reference trace of the off diagonal blocks gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates.

Identify the two graph factors and let $M$ be the average of the two single factor marginals of $H$, keeping $L$ in each. The reference and spectator marginal of $GHG^*$ is $M$. With tensor factors reordered as necessary, $$2\delta(H)=\|H-M\otimes u\|_1+\|SHS-M\otimes u\|_1.$$ Tracing the first factor in each difference and averaging gives $\|M-u\otimes H_L\|_1\le\delta(H)$. At least one of the original differences has norm at most $\delta(H)$. Undo the exchange if necessary and apply the triangle inequality. Without a spectator test the resulting traceless difference on the kernel of $H$. Its expectation on a projection is bounded in absolute value by half its trace norm. This proves the rank assertion.

Uses reset_model

## survivor_tree

proposition

Fix a finite horizon and prescribed public successful operations in [[reset_model]]. A realization with coherent dimension at most $r$ exists exactly when there is a tree of positive Choi matrices with root $J(\mathrm{id})$ having the following properties. At a live node $v$ with matrix $X_v$, its next private survivors have matrices $X_w$ and its successful part has matrix $Y_v$, with $$(\mathrm{id}\otimes K)X_v=Y_v+\sum_{w\text{ child of }v}X_w.$$ Every live child has rank at most $r$. At each level the sum of the $Y_v$ is the prescribed public success Choi matrix. The same criterion holds with specified integer widths on individual histories. A consistent infinite tree implements the corresponding infinite law. The matrices are weighted operations, including the probabilities of reaching their nodes.

**Proposed proof**

Purify the independent initial apparatus and resolve its discarded systems mathematically. Apply the detector to a maximally entangled input and reference of full input rank. Condition on the classical records and refine each discarded operation into Kraus coordinates. On a refined survivor the memory coordinates are columns of a purification of its Choi matrix. Their number bounds the rank. Continue the unchanged detector on these mathematical refinements. Linearity preserves its public law and forgetting the next outcomes gives free continuation at every node. This proves necessity without requiring a private reset.

Conversely retain a purification of each selected $X_v$ and its classical node label. The support isometry of [[causal_envelope]] implements the displayed decomposition and retains a purification of each live child within its prescribed width. The root is physical and each decomposition consists of positive summands of its free continuation. Induction makes every weighted branch trace nonincreasing. For continuous records take matrix densities with respect to the scalar trace measure of the instrument. Measurable spectral factors can be chosen by ordering eigenvalues and applying Gram–Schmidt to coordinate projections within each eigenspace. The corresponding map into the direct integral of the outcome spaces is an isometry on the occupied support by the same factor identity. Measuring the classical coordinate gives the required instrument. A consistent infinite tree specifies the detector step by step. This assertion requires no exchange of a horizon limit and an infimum over trees. The criterion formulates the realization problem for comparison with [@memory].

Uses reset_model, causal_envelope

## finite_exchange_model

definition

For each $d\ge131072$ put $m=\lfloor d/8192\rfloor$ and use [[exchange_graph]]. The uniform equilibrium is $\omega=I/d$. Orthogonal sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$, respectively. Put $$x=m/d,\quad y=2x,\quad j=12x,\quad w=8x,$$ $$t_0=1-33x,\quad\alpha=1/16,\quad\lambda_F=15/16,$$ $$q=7/8,\quad e=1-q,\quad g=e+qw,$$ and $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z_0=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$. Define $L(a,b,\varepsilon)$ by diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$, for $a,b>0$ and $\varepsilon\in\{-1,1\}$. Set $$W=D_{q\omega_0}+L(qw,g,1),$$ $$W_X=L(9/16,7/16,-1)\operatorname{Tr}_{\mathrm{tag}}.$$ Measure the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda_FD+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a complete fresh isometric dilation.

Uses reset_model, exchange_graph

## private_refinement

lemma

For a pure reference and input test, a surviving density admits a decomposition $\sum_jX_jX_j^*$ into column matrices whose widths are at most the actual retained dimensions on their respective private histories. A component has mass $\|X_j\|_2^2$. Its future outcomes are positive summands of its free continuation. Mathematical refinements can be propagated through the unchanged detector. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ If a stack of pure components is projected with total squared loss $v$, the square roots of the total probabilities of any continuation event before and after projection differ by at most $\sqrt v$. These conclusions allow an inaccessible spectator that undergoes identity evolution.

**Proposed proof**

The refinement argument of [[survivor_tree]] applies to the chosen pure test, including refinements hidden from the detector. A spectator remains on the reference and system side of each factorization. Factor a positive block matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz prove the cross inequality. Scalar Cauchy–Schwarz gives the same estimate for sums of cross norms in terms of summed diagonal masses. Stack the pure vectors in orthogonal summands. A continuation event acts by a contraction on the stack, by dilation of the instrument followed by projection onto the event. The reverse triangle inequality proves the last estimate.

Uses survivor_tree

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients from deadline zero through four are $0,0,\lambda_F,\lambda_F+\alpha q,1$. Every isolated deadline admits a classical optimal detector. One simultaneously optimal detector has peak dimension at most $N=m^2$. Its only necessary use of this upper bound is the second cut on initial sector $A$.

**Proposed proof**

Attach sector vectors $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map of trace multiplier $a+b$. All channel rules preserve trace. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The equation for $\theta_0$ cancels the stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded by $1/2,3\alpha/2,27/32,e/4+21/32$, respectively. Their supports are disjoint by sector. Since $1/8704\le x\le1/8192$, one has $t_0\theta_0\succeq0.15\omega$. The balance therefore defines a density.

After $W$ or $W_X$ one further collision gives replacement on every input. It removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ by [[causal_envelope]]. Discard the purification of this failure immediately. Its output is supported on $P$, which resets at the next collision regardless of correlations. Testing the output sector $Q$ on initial $A$ gives the upper bounds at the first three positive deadlines.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are replaced at one. These schedules admit thinning to the proposed law by withholding scalar replacements, which remain stationary.

On $T_0$ put $F_i=K^{i-1}\theta_0-p_i'\omega$ for the proposed coefficients $p_i'$. The sector rules give $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ Using $xs_0\preceq3\omega/4$, $xu_P\preceq\omega/8$ and the sector supports gives $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. The returning populations obey $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$, where parentheses denote sector mass. The first returning preparation therefore supplies $F_2$ and the next supplies $F_3$. Indeed $t_0\theta_0\succeq0.15\omega$ and $0.15>1.001e$. A preparation partner realizes a desired positive subdensity by the transposed effect obtained by conjugating the subdensity with the inverse square root of the available density. These block diagonal preparations permit recording the returning sector classically. Accept the complementary mass at each step. This establishes the fourth collision identity and the required simultaneous policies.

For isolated classical attainment only the third collision on $A$ needs another construction. Choose uniformly a vector $v$ in an orthonormal basis of the graph range. In $X$ take the corresponding vector with an independent uniform tag basis vector and a random sign on its second bit coordinate, denoting it by $v_X$. The averaged density of $v_X$ is $u\otimes u_X$, since the sign dephases $R$. After tracing the tag both $E$ and $T$ give the same respective operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa_0=16\alpha\sqrt{qwg}/\sqrt{63}$. The inequality $\kappa_0\le\lambda_Fj$ reduces after squaring to $(e+7x)/9\le144\lambda_F^2x$, valid for $x\ge1/8704$. At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt{\kappa_0}v_X$ with equal signs. Its mean is $\alpha R+\kappa_0u\otimes u_X$. Complete the remaining replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. Thus the support isometry of [[causal_envelope]] realizes the ensemble with only its classical description retained.

At three the terminal cross blocks cancel because $\kappa_0\sqrt{63}/16=\alpha\sqrt{qwg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select that failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$. The remaining isolated deadlines use the replacement flag or certain success. Equality of the pooled Choi matrices establishes the claims for arbitrary references.

Uses finite_exchange_model, exchange_graph, causal_envelope, private_refinement

## stable_quadratic_peak

theorem

In [[finite_exchange_model]] use the normalized maximally entangled test on $A$. Let $G_i$ denote its unnormalized surviving reference and system density for an arbitrary detector. Put $$\epsilon_2=\|G_2-\alpha R\|_1,\qquad\epsilon_3=\|G_3-\alpha e u\otimes u_P\|_1.$$ If both errors are at most $10^{-12}$, the probability on $u_A$ of retained dimension greater than $N/2$ at cut two exceeds $1/32$. Consequently the worst case peak coherent dimension has order $d^2$ for all sufficiently large $d$, even among unital channels reaching equilibrium in four collisions with classical isolated optima and a fixed positive third success increment.

**Proposed proof**

Put $\epsilon=10^{-12}$. Refine the second survivors by [[private_refinement]] and project their reference and system coordinates onto the graph in $B$. The squared norm lost is at most $\epsilon$. Write $a_i$ for the projected masses and $GH_iG^*$ for their normalized graph densities, ignoring zero mass components. Their ranks are bounded by the actual retained dimensions and $\sum_i a_i\ge\alpha-\epsilon$.

The unprojected third success from these survivors is the free continuation of $G_2$ minus $G_3$. Its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$ by trace norm contractivity and [[finite_exchange_envelope]]. By [[private_refinement]] the projected successful $Q,P$ masses are each at most $(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$. The projected failure has $Q$ amplitude at most $2\sqrt\epsilon$ and $P$ amplitude at most $\sqrt{\alpha e+\epsilon}+\sqrt\epsilon$.

For each projected component the free terminal cross norm is $c_*a_i\delta(H_i)$, where $c_*=\sqrt{qwg}/2$. Its cross block is the sum of the selected success and failure cross blocks. Apply the cross inequality of [[private_refinement]] to both outcomes to obtain $$c_*\sum_i a_i\delta(H_i)\le(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$$ $$ {}+2\sqrt\epsilon(\sqrt{\alpha e+\epsilon}+\sqrt\epsilon).$$ Here $1/1088\le w\le1/1024$, so $c_*>0.005$ and the right side is less than $0.000054$. The discrepancy sum is less than $0.18\alpha$. By [[exchange_graph]] every component of width at most $N/2$ costs discrepancy at least $1/2$ per unit mass. The projected higher dimension mass exceeds $\alpha-\epsilon-0.36\alpha>1/32$. Its actual mass is at least its projected mass. Probabilities of classical records agree on the entangled test and on $u_A$.

The third increment is $\alpha q=7/128$. Since $m\ge d/8704$, the lower bound is quadratic. The universal upper order follows from [[causal_envelope]]. In qubits these bounds have leading term $2\log_2d$. The errors in the statement are unnormalized errors on a specified entangled test. They do not assert an input independent lower bound on conditional state error for a rare announcement.

Uses finite_exchange_envelope, exchange_graph, private_refinement, causal_envelope

## carrier_erasure_model

definition

In [[finite_exchange_model]] suppose each retained qubit is independently erased with probability $\nu\in[0,1]$ at every cut. The locations are revealed after encoding. The detector has no access to an erased carrier. It may adapt to all previously observed masks, use fresh encodings and unlimited classical storage, and pool private outcomes. No quantum system bypasses the erasure channel. A peak budget of $n$ physical qubits means that every live history uses at most $n$ carriers before each erasure, up to null events. Shorter encodings may be padded by independent dummy qubits. Write $n_*(d,\nu)$ for the least budget giving simultaneous exact optimality, with value infinity if no finite budget suffices. Write $n_{\mathrm{obs}}(d,\nu)$ for the corresponding least budget under just the two error bounds of [[stable_quadratic_peak]]. Put $$R_0=\log_2N,\qquad c_\nu=1-2\nu,\qquad V_\nu=\nu(1-\nu).$$ The ideal public deadlines continue to refer to the noiseless channel $K$ of the system.

Uses finite_exchange_model, stable_quadratic_peak

## erased_spectator

lemma

For a detector in [[carrier_erasure_model]] satisfying the two observation bounds, refine and project its encoded second survivors immediately before erasure as in [[stable_quadratic_peak]]. Normalize the ensemble by its total projected mass $M$. On each pure projected component write $H$ for the joint density of the graph coordinate $Z$ and the lost carriers $L$ after tracing the surviving carriers. Define $$D_L=\|H-u_Z\otimes H_L\|_1.$$ Expectation over the projected ensemble and the independent mask satisfies $$\sqrt{\mathbb E D_L^2}<0.34.$$ In particular the mean decoupling error is less than $0.36$. At zero observation error one has $\mathbb E D_L^2\le16qw/g$.

**Proposed proof**

Pad shorter registers before drawing the mask. The reference and system marginal is unchanged by erasure when the lost carriers are traced out, so the second observation permits the same projection before erasure. Its mass satisfies $M\ge\alpha-\epsilon$, with $\epsilon=10^{-12}$. For each normalized projected component, keep the lost register mathematically as a spectator. It is inaccessible to the subsequent detector. The free terminal cross norm is $\sqrt{qwg}\delta(H)/2$ by [[exchange_graph]] and [[finite_exchange_model]]. The free $Q,P$ masses are $qw,g$. Let $s_P$ be the selected successful mass on $P$ and $f_Q$ the selected failure mass on $Q$ for this component and mask. The sum of the two cross norms is at most $\sqrt{qw s_P}+\sqrt{g f_Q}$ by [[private_refinement]]. Therefore $$D_L\le4(\sqrt{s_P/g}+\sqrt{f_Q/(qw)}).$$ The argument bounds the joint lost register, including correlations among its carriers.

The projection estimate of [[private_refinement]] applied to the whole continuation, including erasure, gives $$\sqrt{M\mathbb E s_P}\le\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon,$$ $$\sqrt{M\mathbb E f_Q}\le2\sqrt\epsilon.$$ The triangle inequality in the space of square integrable random variables gives $$\sqrt{\mathbb E D_L^2}\le\frac4{\sqrt M}\left(\frac{\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon}{\sqrt g}+\frac{2\sqrt\epsilon}{\sqrt{qw}}\right).$$ Substituting $M\ge1/16-10^{-12}$, $1/1088\le w\le1/1024$, $q=7/8$ and $g=1/8+qw$ gives a bound below $0.34$. At zero error the two mean masses are $qw$ and zero, respectively. The exact bound follows by squaring. No conditional reset assumption on a mask or private refinement has entered the proof.

Uses carrier_erasure_model, exchange_graph, private_refinement, stable_quadratic_peak

## identifiable_erasure_code

lemma

For integers $n\ge k\ge1$ there is a quantum encoding of $k$ qubits into $n$ qubits and a set of erasure masks identifiable from their locations alone such that every mask outside the set admits exact recovery, including on inputs entangled with an arbitrary reference. For independent erasures its bad mask probability satisfies $$\beta\le\mathbb E\min(1,2^{2J+k-n}),$$ where $J$ is binomial with parameters $n,\nu$.

**Proposed proof**

Represent Pauli strings up to scalar phase by pairs of binary vectors of length $n$. Their commutation sign is determined by the alternating bilinear form $[(a,b),(a',b')]=a\cdot b'+b\cdot a'$ over the two element field. This form is nondegenerate. Choose uniformly a totally isotropic subspace $S$ of dimension $n-k$. Such subspaces exist by taking coordinate vectors of the first type. Choose commuting Hermitian representatives of a basis and take their simultaneous positive eigenspace. The product of the corresponding positive eigenprojections has trace $2^k$, because every nonempty product of the independent generators is a traceless Pauli. Thus this space encodes $k$ qubits.

A nonzero binary vector belongs to $S^\perp$ with probability $(2^{n+k}-1)/(2^{2n}-1)\le2^{k-n}$. Indeed the group preserving the alternating form acts transitively on nonzero vectors. To see transitivity, pair any prescribed nonzero vector with another having pairing one, pass to their nondegenerate orthogonal complement and continue to a symplectic basis. Mapping one such basis to another preserves the form. Uniform choice of $S$ is invariant under these maps, and $S^\perp$ has dimension $n+k$. Counting its nonzero vectors proves the formula.

Declare a mask bad when some nonidentity Pauli supported on its lost positions belongs to $S^\perp$. There are at most $4^j-1$ such candidates for a mask of size $j$. The union bound gives conditional bad probability over codes at most $\min(1,2^{2j+k-n})$. Averaging first over masks and then over the finite code ensemble provides a deterministic code satisfying the claim.

For a good mask every nonidentity Pauli on the lost subsystem anticommutes with some generator. Its compression to the code is zero. Since these Paulis span the traceless matrices on the lost subsystem, the compression of every operator there is its normalized trace times the code identity. Let $V_c$ be the encoding isometry and $E_a$ its contraction against a lost subsystem basis vector. Applying the compression identity to matrix units yields $E_a^*E_b=2^{-j}\delta_{ab}I$. Thus the $2^{j/2}E_a$ are isometries with mutually orthogonal ranges in the surviving carriers. Measuring their range projections and applying the respective inverse isometries recovers the input exactly. Extend the recovery arbitrarily on the unused orthogonal complement. These operator identities imply recovery on every reference extension. The test for a bad mask depends only on the chosen code and the erased positions.

Uses carrier_erasure_model

## complementary_loss_test

lemma

Let a pure state be given on $Z\otimes A_1\otimes A_2\otimes C_0$, where $\dim Z=N$ and $\dim C_0=D_0$. For $j=1,2$ put $$d_j=\|\rho_{ZA_j}-u_Z\otimes\rho_{A_j}\|_1.$$ Then $$d_1+d_2\ge2-4D_0/N.$$ Consequently, for a pure state on $Z$ and $n$ carriers, if $L$ is a uniform subset of $l$ lost carriers, $$\mathbb E(D_L\mid l)\ge1-2^{1+(n-2l)_+}/N,$$ where $a_+=\max(a,0)$.

**Proposed proof**

Use eigenbases of $\rho_{A_1}$ and $\rho_{A_2}$ with eigenvalues $a_i$ and $b_j$. Decompose the pure vector into columns $v_{js}$ on $ZA_1$ by the $A_2$ basis and a basis $s$ of $C_0$. For each column retain only the $A_1$ coordinates with $a_i\le b_j$. Let $P_1$ project onto the span of all these truncated columns. For a column $v$ with truncation $v'$, orthogonal coordinate projection gives $\langle v',v\rangle=\|v'\|^2$. Since $v'$ belongs to the range of $P_1$, one has $\|P_1v\|^2\ge\|v'\|^2$. Thus the actual expectation of $P_1$ is at least the joint probability of $a_i\le b_j$ in the two eigenbases.

Order the columns by increasing $b_j$ and apply Gram–Schmidt, omitting zero remainders. Each new orthonormal vector uses only coordinates where $a_i\le b_j$, because all preceding columns do. Its expectation under $u_Z\otimes\rho_{A_1}$ is at most $b_j/N$. There are at most $D_0$ columns for each $j$. The product expectation of $P_1$ is therefore at most $D_0\sum_jb_j/N=D_0/N$.

Interchange the two systems and truncate using $b_j<a_i$. The same argument provides $P_2$ of product expectation at most $D_0/N$ and actual expectation at least the complementary joint probability. A projection distinguishes two equal trace densities by at most half their trace norm difference. Adding the two tests proves the first assertion, including degeneracies and zero eigenvalues.

If $2l\le n$, couple two uniform erased sets of size $l$ by choosing them disjointly. The remaining common system has dimension $2^{n-2l}$. Both marginal distributions of the erased set are uniform, so averaging the first assertion gives the claimed estimate. If $2l>n$, couple two uniform erased sets of size $l$ with union all carriers. Partition the carriers into two disjoint sets, the first contained in the first erased set and the second contained in the second erased set. Such a partition exists because their union is full. Apply the first assertion to this partition with $D_0=1$. Partial trace cannot increase trace norm distance, and tracing out lost carriers preserves the corresponding product target. The original two distances therefore dominate the two distances of the partition. Averaging completes the proof.

Uses erased_spectator

## pooled_erasure_attainment

proposition

Under [[carrier_erasure_model]] put $k_0=\lceil R_0\rceil$. If $n\ge k_0$ and $$\mathbb E\min(1,2^{2J+k_0-n})\le qw/g,$$ then $n_*(d,\nu)\le n$. All isolated optimal deadlines remain attainable with classical storage for every $\nu$.

**Proposed proof**

Use the deterministic encoding of [[identifiable_erasure_code]] for the purification of $V$ in the simultaneous policy of [[finite_exchange_envelope]], embedding its $N$ dimensional memory into $k_0$ logical qubits. This is the only cut of that policy requiring quantum storage. Let $\beta$ be the probability of a declared bad mask. It is independent of the input and the earlier instruments.

On a bad mask accept every surviving graph branch at collision three. On a good mask decode exactly. The free continuation of the graph operation has output $q\omega+eu_P$, with its reference unchanged and decoupled. The available coefficient of $u_P$ is $g=e+qw$. Since $\beta\le qw/g$, $$e/(1-\beta)\le g.$$ Thus on every good mask the positive subdensity $eu_P/(1-\beta)$ can be selected as failure by the support isometry of [[causal_envelope]]. The complement succeeds. Pooling over the masks gives failure exactly $eu_P$ and success exactly $q\omega$ per unit graph operation. These are equalities of operations on the full input sector, including any reference. The bad masks individually need not reset. The retained terminal failure lies in $P$ and succeeds at four without further coherent storage. The other initial sectors use the classical policies already proved in [[finite_exchange_envelope]]. Hence every prescribed public increment is attained.

The isolated policies of that theorem use no charged quantum carrier. Erasure therefore leaves their implementations unchanged.

Uses carrier_erasure_model, identifiable_erasure_code, finite_exchange_envelope, causal_envelope

## erasure_tail_converse

theorem

Let $J$ have the binomial distribution with parameters $n,\nu$. Every finite budget $n$ satisfying the two errors in [[stable_quadratic_peak]] under [[carrier_erasure_model]] obeys $$\Pr(2J\ge n-R_0+6)<0.13.$$ In particular $n_{\mathrm{obs}}(d,\nu)=n_*(d,\nu)=\infty$ for $\nu\ge1/2$.

**Proposed proof**

Condition on the loss count in [[erased_spectator]]. Each projected encoding is pure on its graph coordinate and padded carriers. Apply [[complementary_loss_test]] before averaging over the encoding. The conditional distribution of the mask is uniform because loss locations are independent of the encoded state. On the displayed event, if $2J\le n$, one has $2^{n-2J}/N\le2^{-6}$. If $2J>n$, then $1/N\le2^{-8}$ since $m\ge16$. Thus the conditional mean of $D_L$ is at least $31/32$ on this event. Conditional Cauchy–Schwarz and [[erased_spectator]] give $$\Pr(2J\ge n-R_0+6)\le0.34^2(32/31)^2<0.13.$$ Since $R_0\ge8$, the event includes $2J\ge n$. At $\nu=1/2$ this latter event has probability at least $1/2$ by binomial symmetry. For larger $\nu$ couple each erasure using the same independent uniform random number to see that the probability cannot decrease. This contradicts the necessary inequality for every finite $n$.

Uses carrier_erasure_model, erased_spectator, complementary_loss_test

## carrier_reliability_law

theorem

In [[carrier_erasure_model]] let $d\to\infty$. For either $n_\circ=n_*$ or $n_\circ=n_{\mathrm{obs}}$, and uniformly along sequences with $0<\nu<1/2$ and $\nu R_0\to\infty$, one has $$n_\circ=\frac{R_0}{c_\nu}+\Theta\left(\frac{\sqrt{V_\nu R_0}}{c_\nu^{3/2}}+\frac{V_\nu}{c_\nu^2}\right).$$ The constants in the two sided order bound can be chosen absolute. Equivalently $c_\nu n_\circ-R_0$ has positive order $\sqrt{n_\circ V_\nu}$. If $\nu R_0$ stays bounded, then $n_\circ=R_0+O(1)$, with the additive constant allowed to depend on that bound. For $\nu\ge1/2$ no finite budget suffices. For each fixed $0<\nu<1/2$ the leading ratio is $n_\circ/R_0\to1/(1-2\nu)$. The numerical coefficient of the fluctuation correction is not determined.

**Proposed proof**

The impossibility statement is [[erasure_tail_converse]]. For the upper bound let $J$ be binomial with parameters $n,\nu$. Its mean and variance are $n\nu$ and $nV_\nu$. Suppose $$nc_\nu\ge R_0+16+64\sqrt{nV_\nu}.$$ Then $n\ge\lceil R_0\rceil$. Outside the event $J-n\nu>32\sqrt{nV_\nu}$ one has $2J+\lceil R_0\rceil-n\le-15$. Chebyshev's inequality bounds the event by $1/1024$ when the variance is positive. With zero variance the event is empty. Consequently $$\mathbb E\min(1,2^{2J+\lceil R_0\rceil-n})\le1/1024+2^{-15}.$$ This is less than $qw/g$ throughout the permitted range $1/1088\le w\le1/1024$. Apply [[pooled_erasure_attainment]].

To solve the sufficient inequality put $A=R_0+16$, $c=c_\nu$ and $V=V_\nu$. The positive root in $\sqrt n$ is $$\frac{64\sqrt V+\sqrt{4096V+4cA}}{2c}.$$ Rounding the square of this root upward gives a sufficient integer. Using $\sqrt{s+t}\le\sqrt s+\sqrt t$ bounds that integer by $$R_0/c+O(1/c+\sqrt{VR_0}/c^{3/2}+V/c^2).$$ When $\nu R_0\to\infty$, the term $1/c$ is absorbed by the square root term. When $\nu R_0$ is bounded, $c\to1$ and this upper bound is $R_0+O(1)$.

For necessity [[erasure_tail_converse]] implies $n>R_0-6$ because otherwise its event has probability one. In particular $nV_\nu\to\infty$ along every sequence under the divergent hypothesis. For completeness, the standardized binomial counts converge to a standard normal variable along any such sequence. Indeed, for a centered Bernoulli variable $X$ of variance $V_\nu$ one has $\mathbb E|X|^3\le V_\nu$. Expanding its characteristic function at $t/\sqrt{nV_\nu}$ gives $$1-t^2/(2n)+O(|t|^3/(n\sqrt{nV_\nu})).$$ Taking the $n$th power gives $\exp(-t^2/2)$ for each fixed real $t$. The continuity theorem for characteristic functions gives the asserted convergence.

If $nc_\nu-R_0\le\sqrt{nV_\nu}$ along a subsequence, the standardized lower endpoint of the necessary tail event is at most $1/2+3/\sqrt{nV_\nu}$. Its limiting lower probability is at least the standard normal upper tail at $1/2$. This exceeds $0.13$, since the density is bounded by $1/\sqrt{2\pi}$ and the upper tail at zero is $1/2$. This contradicts [[erasure_tail_converse]]. The conclusion holds along every sequence with the divergent hypothesis, proving the uniform positive lower correction.

Write $D'=nc_\nu-R_0$. Eventually $D'\ge\sqrt{nV_\nu}$, so $n\ge R_0/c_\nu$ and $D'\ge\sqrt{V_\nu R_0/c_\nu}$. Also $D'^2\ge V_\nu(R_0+D')/c_\nu$ implies $D'\ge V_\nu/c_\nu$. The maximum of these two bounds is at least half their sum. Division by $c_\nu$ gives the claimed lower order. In the bounded regime $n>R_0-6$ suffices for the stated additive lower bound. The converse applies to both budgets, and the exact construction supplies the upper bound for both. These estimates prove the assertions without identifying an optimal normal quantile.

Uses erasure_tail_converse, pooled_erasure_attainment, carrier_erasure_model

## physical_storage_consequence

corollary

There are unital channels reaching exact equilibrium after four collisions for which every isolated optimal reset deadline is attainable using classical storage, while simultaneous exact attainment requires $2\log_2d+O(1)$ noiseless qubits. With independent carrier erasure of any fixed probability $0<\nu<1/2$, the minimum peak physical qubit count is $$\frac{2\log_2d}{1-2\nu}+\Theta_\nu(\sqrt{\log d}).$$ The same orders are forced by the two unnormalized survivor observations of [[stable_quadratic_peak]]. When $1-2\nu$ approaches zero sufficiently rapidly, the additional term of order $V_\nu/(1-2\nu)^2$ can dominate the leading fixed noise estimate. The system channel, its stationary density and all isolated optimal probabilities are independent of the detector noise.

**Proposed proof**

The finite channel and its isolated policies are [[finite_exchange_envelope]]. The noiseless lower bound is [[stable_quadratic_peak]] and the upper bound uses a purification in dimension $N$. Since $m=\lfloor d/8192\rfloor$, one has $R_0=2\log_2d+O(1)$. Substitution in [[carrier_reliability_law]] gives the fixed noise assertion and its uniform near-threshold qualification. For example if $1-2\nu=R_0^{-2}$, the term $V_\nu/(1-2\nu)^2$ has order $R_0^4$ while $R_0/(1-2\nu)$ has order $R_0^3$. The detector has no feedback, so its lost carriers cannot change the free evolution. The physical cost arises from the need to make successive public certifications compatible while preserving information that an isolated measurement may discard.

Uses finite_exchange_envelope, stable_quadratic_peak, carrier_reliability_law
