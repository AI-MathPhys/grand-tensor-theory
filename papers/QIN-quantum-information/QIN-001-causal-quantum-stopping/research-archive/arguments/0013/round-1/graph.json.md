# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful stationary density and $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives the entire emission, including preparation partners, discarded input coordinates and coherent records of alternative operations. Its initial memory is independent of the input and every reference. It acts only on its memory and past or present emissions and never feeds back into the system. Classical records, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut is charged, including any persistent ancilla. A register of dimension $r$ can be stored in $\lceil\log_2 r\rceil$ qubits. Only the first success time $\tau$ is public. Exact stopping requires the subchannel of $\tau=i$ to equal $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{i,j}\lvert i\rangle\langle j\rvert\otimes L(\lvert i\rangle\langle j\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0\mid J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $\Delta_i=p_{i+1}-p_i$, $\mathcal R_i=K^i-p_iD$ and $R_i=J(\mathcal R_i)$. Isolated optimality permits a different detector at each deadline. Simultaneous optimality requires one detector attaining cumulative probability $p_i$ at every deadline. The peak coherent dimension of a detector is the supremum over cuts of the essential supremum of its retained dimension $r_i$ on live histories $i<\tau$, using input $\omega$. Equivalently, peak at most $r$ means $\Pr_\omega\{\exists i<\tau\mid r_i>r\}=0$. The norms $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ denote the operator, trace and Hilbert–Schmidt norms. The diamond norm is the supremum of the induced trace norm after adjoining an identity on a finite reference of arbitrary dimension. An asterisk denotes adjoint. Operator inequalities between maps mean complete positive order. All system operators act on finite dimensional spaces. Inverses on singular supports are taken on their ranges. Write $u_E$ for the uniform density on a space $E$, $D_f(X)=\operatorname{Tr}(X)f$ and $D_f^E(X)=\operatorname{Tr}(P_EX)f$ for an input projection $P_E$. Put $D^E=D_\omega^E$. Preparation rules specified on densities extend linearly by input trace. Classical sums include integrals.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at deadline $i$. One causal detector attains all these bounds with peak coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$. The essential peak convention in [[reset_model]] is independent of the choice of faithful test input.

**Proposed proof**

Extend earlier successful subchannels to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting the detector outcomes gives $K^i$. Complete positivity of the difference proves the upper bound by the Choi criterion [@choi]. In finite dimensions this criterion follows by factoring a positive Choi matrix into vectorized Kraus columns. Rank gives $p_0=0$. Applying $\mathrm{id}\otimes K$ proves monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_iB_\omega+R_{i+1}.$$

Retain a purification of the failed subchannel. After the next emission write its vectorized Kraus columns as a matrix $F$ and concatenate separate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Write $F=\sum_j\sqrt{a_j}u_jv_j^*$ and $G=\sum_j\sqrt{a_j}u_jw_j^*$ using the same positive eigenvalues and left eigenvectors. On the occupied purifying support send the coordinatewise conjugates of $v_j$ to those of $w_j$. Add unused output coordinates if necessary and complete orthonormal bases to extend this map to an isometry on the entire incoming memory and emission. Measuring the two output blocks releases success or keeps a purification of the new failure. Unused coordinates have probability zero. This implements any positive decomposition of a purified subchannel, including with a nonminimal dilation and a reference entangled input. A zero residual ends the recursion. Faithfulness and maximality make every nonzero $R_i$ singular, proving the peak bound.

Nonnegative summation of survival indicators proves the mean formula. If $p_i\to1$, the nonzero residual divided by $S_i$ is the Choi matrix of a channel and has trace $d$. Thus $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ preserves $\omega$, so $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate.

For each measurable history event its probability is the expectation of a positive input effect. Zero expectation on a faithful density forces that effect to vanish. Apply this fact at each cut and take a countable union. The peak convention therefore applies to every input, including inputs correlated with a reference. This is the compatibility argument inherited from the supplied notes.

Uses reset_model

## fixed_target_distinction

proposition

The coefficient in [[reset_model]] for the prescribed stationary replacement can be strictly smaller than the largest coefficient obtained by optimizing the replacement state.

**Proposed proof**

Measure a two dimensional input in the defining basis and prepare the classical distribution given by the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing any dominated replacement preserves domination and its coefficient. The largest classical mass dominated by both rows is the sum of their componentwise minima, equal to $1/2$. Normalizing those minima attains this value. The choice of replacement matters in comparisons with [@doeblin] and [@exclusion].

Uses reset_model

## exchange_graph

lemma

For a finite collision example let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify the reference and the second factor of $B$ with $\mathbb C^m$. Let $S$ exchange these two factors. Define an isometry $G$ from their tensor product by $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2,$$ with the bit on the output. There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$. For a positive matrix $H$ on the graph domain let $D_H$ be the mean of its two partial traces and put $$\delta(H)=\|(\mathrm{id}\otimes(E-T))(GHG^*)\|_1.$$ Then $$\|H-I\operatorname{Tr}(H)/N\|_1\le2\delta(H).$$ In particular $\operatorname{rank}H\le r$ implies $\delta(H)\ge(1-r/N)\operatorname{Tr}(H)$.

**Proposed proof**

The two diagonal bit blocks of $R$ are $I/(2N)$, so its reference marginal is $u$ and the Choi criterion gives the channel assertion. Dephasing gives $u\otimes u_B$. Taking the reference trace of the cross block gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates. The reference marginal of $GHG^*$ is $D_H$. Directly $$2\delta(H)=\|H-D_H\otimes u\|_1+\|SHS-D_H\otimes u\|_1.$$ Tracing the first factor in each difference and averaging gives $\|D_H-u\operatorname{Tr}(H)\|_1\le\delta(H)$. At least one of the two original differences has norm at most $\delta(H)$. Undoing the exchange when necessary and applying the triangle inequality proves the first inequality. Testing the traceless difference on the kernel of $H$ proves the rank inequality, since the expectation of a traceless Hermitian matrix on any projection is bounded by half its trace norm.

Uses reset_model

## rotating_model

definition

For a second family of channels fix an integer $m\ge10^4$, put $d=100m$ and $\omega=I/d$, and choose $0<h\le m^{-5}$. Use orthogonal sectors $S,Y,H,F,J_0,T$ of dimensions $(2,4,8,4,10,72)m$. Write $S=A\oplus C$ with both summands of dimension $m$. Identify $Y=S\otimes\mathbb C^2$, $H=(A'\oplus C')\otimes\mathbb C^4$ and $F=\mathbb C^m\otimes\mathbb C^4$, where $A',C'$ are copies of $A,C$. Put $$c=1/100,\quad\chi=1/m,\quad e=m^{-1/2},\quad q=1-e,$$ $$\bar e=(1-\chi)e,\quad w=12/100,\quad\ell=1+wd\bar e,$$ $$\rho=1-h,\qquad s=1-\ell h,\qquad a=1/(wd).$$ Let $U$ be the cyclic shift on a fixed orthonormal basis of $\mathbb C^m$ and let $v$ be its first basis vector. Inside $J_0$ choose a unit vector $p$ and an orthogonal $m$ dimensional space $Q$ identified with $\mathbb C^m$. Set $$a_0=(ed+q)/2,\qquad t=\sqrt{1-q/a_0},$$ $$Z=\sqrt{q(I_Q+vv^*)},\qquad\psi=(tp+v)/\sqrt{1+t^2},$$ $$\Psi=\psi\psi^*,\qquad\sigma=q\omega+e\Psi.$$ Let $V$ send $S$ to $H\oplus F$ by the coherent transmission $I_A\oplus I_C/\sqrt2$ into $A'\oplus C'$ with a uniform four dimensional tag, together with replacement of half the input mass in $C$ by $u_F$. Write $V_H$ for its transmitted part and $V_0=V(u_S)$.

Define $W$ on $H$ by discarding its tag, measuring $A',C'$ and preparing $\sigma$ on $A'$. On $C'$ prepare the block $2a_0(p+tv)(p+tv)^*/d$ in $\mathbb Cp\oplus Q$. Define $W$ on $F$ by tracing its tag and placing $2mZXZ/d$ in $Q$ for the resulting density $X$. On both $C'$ and $F$ place $q\omega$ restricted to the complement of $J_0$ and put the remaining trace uniformly on the orthogonal complement of $\mathbb Cp\oplus Q$ inside $J_0$. All unmentioned cross blocks vanish.

The channel $K$ first measures the sectors $S,Y,H,F,\mathbb C\psi$, the orthogonal complement of $\mathbb C\psi$ inside $J_0$, and $T$. Except on $\mathbb C\psi$ it waits with probability $\rho$ and otherwise activates. A wait is the identity except on $F$, where it applies $U$ to the first factor. On $\mathbb C\psi$ the wait probability is $s$. At activation $S$ transmits to $Y$ with a uniform tag, $Y$ discards its tag and applies $(1-c)D+cV$, and $H,F$ apply $\chi D+(1-\chi)W$. Both parts of $J_0$ activate by $D$. The sector $T$ activates by $D_\theta$, where $$\theta=\omega+a_Y(\omega-u_Y)+ca_V(\omega-V_0),$$ $$a_Y=1/36,\qquad a_V=1/18.$$ Every sector label, alternative label, preparation partner and discarded tag is emitted. The detector has complete access to a fresh isometric dilation of these rules.

Uses reset_model

## private_refinement

lemma

Fix a pure reference and input test in [[reset_model]]. At a cut the surviving reference and system density admits a decomposition $\sum_jX_jX_j^*$ into column matrices whose widths are at most the actual retained dimensions on their private histories. A component has mass $\|X_j\|_2^2$. Every future outcome is a positive summand of its free continuation. Mathematical refinements can be propagated through the unchanged detector without increasing physical memory. Conversely every finite ensemble decomposition of a purified survivor is realizable with retained dimension equal to the rank of the selected component. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ For pure components projected with total squared loss $v$, the square roots of the total probabilities of any continuation event before and after projection differ by at most $\sqrt v$.

**Proposed proof**

Condition on the classical record and resolve the joint reference, system and memory density into subnormalized pure vectors. Writing memory coordinates as columns gives the asserted factors without adding quantum coordinates. The future detector is an instrument on memory and subsequent emissions. Forgetting its outcomes gives free continuation of each component. Linearity permits propagation of the mathematical refinement through the original instrument. The converse follows by applying the occupied support isometry of [[causal_envelope]] to the concatenated factors. To prove the cross inequality, factor the positive matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz give the result. Scalar Cauchy–Schwarz gives the same estimate for sums of cross norms in terms of total diagonal masses. Stack the pure vectors in orthogonal summands. A continuation event acts by a contraction on this stack by dilation of the instrument followed by an event projection. The reverse triangle inequality proves the probability estimate. Conditional matrix densities with respect to the classical record measure give the integral versions.

Uses reset_model, causal_envelope

## finite_exchange_model

definition

Use [[exchange_graph]] with a system of dimension $d=8192m$ and uniform equilibrium $\omega$. The sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$, respectively. Put $$x=1/8192,\quad y=2x,\quad j=12x,\quad w=8x,$$ $$t_0=1-33x,\quad\alpha=1/16,\quad\lambda=1-\alpha,$$ $$q=7/8,\quad e=1-q,\quad g=e+qw,$$ and $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$. Define $L(a,b,\varepsilon)$ by diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$, for $a,b>0$ and $\varepsilon\in\{-1,1\}$. Set $$W=D_{q\omega_0}+L(qw,g,1),$$ $$W_X=L(9/16,7/16,-1)\operatorname{Tr}_{\mathrm{tag}}.$$ Measure the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda D+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a complete fresh isometric dilation.

Uses reset_model, exchange_graph

## dominant_mode_compression

theorem

Let $K$ be a mixing unital channel on dimension $d\ge5$. Suppose its restriction to traceless matrices has a simple positive eigenvalue $\rho$ strictly dominant in modulus. Suppose a Hermitian left eigenoperator for $\rho$ has simple largest and smallest eigenvalues. Under [[reset_model]] there is one simultaneously optimal exact detector and a finite channel dependent cut after which its coherent dimension is at most $4d$ on all live histories up to null events.

**Proposed proof**

Choose traceless Hermitian right and left eigenoperators $H,L$ with $\operatorname{Tr}(LH)=1$. Such a choice follows from preservation of adjoints, simplicity and the nonzero pairing of left and right eigenvectors of a simple eigenvalue. Unitality and trace preservation separate the scalar and traceless spaces. Finite dimensional spectral expansion gives $$J(K^i-D)=\rho^iL^T\otimes H+o(\rho^i).$$ The nonzero traceless Hermitian operators have both signs. Thus $s_0=-d\lambda_{\min}(L^T\otimes H)>0$. The minimum eigenvalue formula for the uniform target gives $S_i/\rho^i\to s_0$. No finite $S_i$ vanishes because the traceless eigenvalue is nonzero. Put $C_i=R_i/S_i$. Then $$C_i\to C_\infty=I/d+L^T\otimes H/s_0,$$ $$S_{i+1}/S_i\to\rho.$$ Work in an eigenbasis of $L^T$. Reserve the two extremal reference directions in a space $E$ and write $F=E^\perp$. The limiting operator is diagonal in the reference coordinate. Every diagonal output block on $F$ is positive definite, since the corresponding eigenvalue of $L^T$ is strictly between its two extrema and the minimum of the product spectrum can occur only at an extremum.

Write $A_i,B_i,D_i$ for the $E,E$ block, the $E,F$ block and the $F,F$ block of $C_i$. For all sufficiently late cuts $D_i$ is invertible with uniformly bounded inverse for this channel. For every unordered pair $J$ of reference basis directions in $F$, form $D_{i,J}$ on that pair by assigning each of its diagonal blocks weight $1/(d-3)$ and taking the corresponding two off diagonal blocks of $D_i$ unchanged. Extend by zero on the other directions. These matrices sum to $D_i$. Each converges on its pair to a strictly positive operator, so all are positive for sufficiently late cuts.

Define $T_i$ on $F$ with output coordinates in $E\oplus F$ by $T_ix=(B_iD_i^{-1}x,x)$. Let $A_i'=A_i-B_iD_i^{-1}B_i^*\succeq0$, extended by zero off $E$. With $n_0=\binom{d-2}{2}$ put $$C_{i,J}=T_iD_{i,J}T_i^*+A_i'/n_0.$$ Schur factorization proves $\sum_J C_{i,J}=C_i$. Each term is supported on the two reserved and two chosen reference directions, hence has rank at most $4d$. Since $B_i\to0$, its limit assigns strictly positive diagonal weights to the four corresponding blocks of $C_\infty$.

The identity $K(H)=\rho H$ gives $$(\mathrm{id}\otimes K)C_\infty-\rho C_\infty=(1-\rho)I/d.$$ The same identity holds on each limiting summand with its positive diagonal weights. Consequently on the four reference directions of $J$ the limit of $$(\mathrm{id}\otimes K)C_{i,J}-(S_{i+1}/S_i)C_{i+1,J}$$ is positive definite. All terms vanish outside that fixed support. There are finitely many pairs. Convergence therefore gives positivity for every pair at every cut beyond one common finite cut. Split the purified residual there into $S_iC_{i,J}$ and continue each label with survivor $S_{i+1}C_{i+1,J}$. The positive differences sum to $\Delta_iB_\omega$. The support isometry of [[causal_envelope]] implements the splits, retaining the label classically. Earlier cuts use the unrestricted construction. No uniform onset time over channels is asserted.

Uses reset_model, causal_envelope

## rotating_balance

lemma

The rules in [[rotating_model]] define a channel preserving $\omega=I/d$. One has $\theta\succeq\omega/3$, $V_0\preceq12.5\omega$ and $$WV=D_\sigma,\qquad W(u_{H\oplus F})=\sigma.$$ The first composition includes measurement of $H,F$. In particular $$KV=\rho V+hD_{(1-\bar e)\omega+\bar e\Psi}.$$

**Proposed proof**

The coherent transmission has squared input effect $I_A\oplus I_C/2$. The additional replacement supplies the missing $C$ effect. The specified $C'$ block has trace $2e$, since $a_0(1-t^2)=q$. The $F$ block has trace at most $4mq/d$. Adding the outside trace $0.9q$ in either case leaves nonnegative unused trace. On $F$ the unused trace is a positive linear functional, so its replacement is completely positive.

The equal mixture of the $C'$ preparation and $W(u_F)$ has on $\mathbb Cp\oplus Q$ the block $$[a_0(p+tv)(p+tv)^*+q(I_Q+vv^*)]/d.$$ After subtracting $qI/d$ on this space the diagonal coefficients on $p,v$ are $a_0t^2/d,a_0/d$ and the cross coefficient is $a_0t/d$. This positive rank one matrix has trace $e$ and range $\mathbb C\psi$. Equality of the outside densities and total trace gives the mixture $\sigma$. The weights of the $C'$ and $F$ components agree after $V$ on a $C$ input and on the uniform $H\oplus F$ input. On $A'$ the output is already $\sigma$. The measurement at activation removes the remaining coherences. The $F$ wait preserves its uniform density, proving the formula for $KV$.

The largest eigenvalue of $V_0$ relative to $\omega$ is $12.5$ on $A'$. The uniform density of $Y$ has relative density $25$ on $Y$. The subtraction supports in $\theta$ are disjoint. Thus $\theta\succeq(1-24/36)\omega$ and its trace is one. If every sector activated at rate $h$, the deviation of the stationary average divided by $h$ would be $$0.02(u_Y-\omega)+0.04c(V_0-\omega)$$ $$ {}+w\bar e(\Psi-\omega)+0.72(\theta-\omega).$$ The first two terms cancel the last one. Acceleration of the single direction $\psi$ adds $(\ell-1)(\omega-\Psi)/d$, canceling the remaining deviation. This verifies the balance with the specified holding rates.

Uses rotating_model

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients from deadline zero through four are $0,0,\lambda,\lambda+\alpha q,1$. Every isolated deadline admits a classical optimal detector. One simultaneously optimal detector has peak dimension at most $N$.

**Proposed proof**

Attach sector vectors $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map with trace multiplier $a+b$. The channel rules are trace preserving. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The equation for $\theta_0$ cancels all stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded respectively by $1/2,3\alpha/2,27/32,e/4+21/32$. Their supports are disjoint by sector. Thus $t_0\theta_0\succeq0.15\omega$ and the balance defines a density.

After $W$ or $W_X$ one further collision gives replacement on every input, since it removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ using [[causal_envelope]]. Discard the purification of this failure immediately. Its output is supported on $P$, which resets at the next collision regardless of its correlations. Retaining that purification would require $8N$ coordinates on the full $A$ input. The discarded version has peak at most $N$. The output sector $Q$ on the initial $A$ test witnesses maximality of the candidate coefficients at the first three positive deadlines.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are already replaced at one. These schedules admit thinning to the stated probabilities. On $T_0$ put $F_i=K^{i-1}\theta_0-p_i'\omega$ for the candidate coefficients $p_i'$. Applying the sector rules gives $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ Using $xs_0\preceq3\omega/4$, $xu_P\preceq\omega/8$ and disjoint supports gives $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. The returning populations satisfy $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$, where parentheses denote sector mass. Consequently the first returning preparation can supply $F_2$ and the next can supply $F_3$. Each selection is a measurement on the preparation partner, with effect the transpose of the desired density conjugated by the inverse square root of the available density. The block diagonal preparations permit recording the returning sector. Accept the complementary mass at each step. These rules prove domination on all input sectors and the fourth collision identity.

For isolated classical attainment only the third collision on $A$ needs a different construction. Choose a uniform vector $v$ in an orthonormal basis of the graph range. In $X$ take the same vector with an independent uniform tag basis vector and an independent random sign on its second bit coordinate, denoting it by $v_X$. Its averaged density is $u\otimes u_X$ because the sign dephases $R$. Both $E$ and $T$ after tracing the tag give identical operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa=16\alpha\sqrt{qwg}/\sqrt{63}$. Substitution and squaring give $\kappa\le\lambda j$. At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt\kappa v_X$ with equiprobable signs. Its mean is $\alpha R+\kappa u\otimes u_X$. Complete the remaining replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. Thus [[causal_envelope]] realizes this ensemble with only its classical description retained.

At three the two terminal cross blocks cancel because $\kappa\sqrt{63}/16=\alpha\sqrt{qwg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select this failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$, as required. The other isolated deadlines use the replacement flag or certain success. No reset condition was imposed on the individual private histories.

Uses finite_exchange_model, exchange_graph, causal_envelope, private_refinement

## rotating_survivors

lemma

In [[rotating_model]] define $b_i=ih\rho^{i-1}$ for $i\ge1$, $b_0=0$, and $B_i=c\binom{i}{2}h^2\rho^{i-2}$ for $i\ge2$, with $B_0=B_1=0$. Define $u_i,v_i,P_i$ by zero initial values and $$u_{i+1}=su_i+h\bar e\rho^i,$$ $$v_{i+1}=sv_i+h\bar e cb_i,\qquad P_{i+1}=sP_i+h\bar e B_i.$$ Put $U_i=\rho^i+cb_i+v_i$ and $S_i'=\rho^i+b_i+B_i+P_i$. On initial $S$ the free channel at time $i$ is the sum of $(1-S_i')D$ and the positive operation $$\rho^i\mathrm{id}_S+b_i E_Y+B_iV+P_iD_\Psi,$$ where $E_Y$ appends the uniform tag to the transmitted input. On $u_Y$ the analogous residual density is $\rho^iu_Y+cb_iV_0+v_i\Psi$, with replacement coefficient $1-U_i$. The same replacement coefficient is available on arbitrary $Y$ inputs. The bounds $$u_i\le a\rho^i,\qquad v_i\le acb_i,\qquad P_i\le aB_i$$ hold, and all three sequences are nonnegative. Furthermore $$S_i'-S_{i+1}'=h(1-c)b_i+h(1-\bar e)B_i+\ell hP_i.$$ In particular $p_i\le1-S_i'$.

**Proposed proof**

At time zero the identity expression on $S$ is exact. The first activation from $S$ produces $E_Y$. Its next activation produces replacement or the transmitted channel $V$. By [[rotating_balance]] the latter is preserved in a wait and its activation produces the common replacement with excess $\bar e\Psi$. The terminal direction survives at rate $s$. Stationarity preserves every accumulated copy of $D$. These observations prove the formulas by induction using $b_{i+1}=\rho b_i+h\rho^i$ and $B_{i+1}=\rho B_i+chb_i$. Starting at $Y$ removes the first transition. Its tag is discarded on activation.

For any driving sequence $f_i=\rho^i,cb_i,B_i$, one has $f_j\le f_i\rho^{j-i}$ for $j\le i$. The corresponding forced recursion has solution $h\bar e\sum_{j<i}s^{i-1-j}f_j$. This is at most $h\bar e f_i/(\rho-s)=af_i$. Summation of the survivor coefficients gives the increment identity. Testing a reference vector in $S$ and an output vector in $T$ annihilates the displayed survivor at every positive time. This proves the domination upper bound. At time zero use [[causal_envelope]].

Uses rotating_model, rotating_balance, causal_envelope

## terminal_selection

lemma

In [[rotating_model]] a classically identified preparation $(1-z)\omega+z\Psi$, $0\le z\le1$, permits a classical detector realizing the following law with one step of delay. The prescribed immediate success has probability $1-z$, and the remaining probability $z$ succeeds after an independent geometric waiting time with activation probability $\ell h$. The assertion holds also for a pooled preparation subchannel equal to a scalar times that replacement. At any specified positive horizon $j$ the isolated cumulative success $1-zs^j$ is classically attainable without delay.

**Proposed proof**

At the next step the input sector label identifies the mass in $\Psi$. Its idle portion has mass $s((1-z)/d+z)$ and its active portion has mass $\ell h((1-z)/d+z)$. Select masses $sz$ and $\ell hz$ from these portions by classical thinning. The first is still $\Psi$. The second is a copy of $\omega$ that can be reserved for delayed success. Free evolution of the whole preparation is $(1-zs)\omega+zs\Psi$. Subtracting the two selected portions leaves $(1-z)\omega$, which can be announced at this step. Repeat on the selected $\Psi$ survivors, delaying the selected active successes by one step. Every withheld success evolves freely as $\omega$. These identities hold on arbitrary references for a pooled replacement.

For an isolated observation after $j\ge1$ steps the free preparation is $(1-zs^j)\omega+zs^j\Psi$. Select the required failure $zs^j\Psi$ from the terminal idle $\Psi$ label. Its available mass is $s((1-zs^{j-1})/d+zs^{j-1})$. The complement is the desired exact success.

Uses rotating_model, rotating_balance

## fourier_compression

lemma

In [[rotating_model]] let $n/m$ stay bounded away from zero, with $1\le n\le m$. Choose a number $0\le b\le1$. With probability $b$ choose a uniform subset of $n$ Fourier eigenvectors of $U$ and with probability $1-b$ take all $m$. Let $P$ denote their projection and put $$F_0=1-b(1-n/m),\qquad T_P=P/F_0,$$ $$\tau_P=v^*T_Pv,\quad g=(T_P-\tau_PI)v,\quad\Pi=I_Q-vv^*,$$ $$\phi=(tv-p)/\sqrt{1+t^2},\qquad y=g+(\tau_P-1)\phi,$$ $$z=h/(\rho da),\qquad\lambda=(1-\chi)q.$$ For all sufficiently large $m$ there is a finite ensemble of completely positive operations $X$ supported on input $S$, with Choi rank at most $4+\operatorname{rank}(P)\lceil m/4\rceil+2m$, such that $KX\succeq\rho X$. Write $$\mathcal Y=V+aD_\Psi^S,\qquad H_0=az^2\mathbb E yy^*,$$ $$u_0=\operatorname{Tr}H_0=\frac{wh^2}{\rho^2d}(F_0^{-1}-1).$$ Then $$\mathbb EX=\mathcal Y+D_{H_0}^C,\qquad K\mathcal Y-\rho\mathcal Y=h(1+a)D^S.$$ The positive matrix $H_0$ is supported on $\psi^\perp\cap J_0$. For $b=1$ one has $H_0=u_0\Pi/(m-1)$. In this latter case zero displacement $z=0$ is also admissible, with $H_0=0$, whenever $m/n-1\le e$.

**Proposed proof**

In the Fourier basis $v$ has constant coordinate modulus $1/\sqrt m$. Choose phases so that the coordinates are equal. Then $\tau_P=\operatorname{rank}(P)/(mF_0)$, $g\perp v$, $\mathbb ET_P=I$ and $\mathbb Ey=0$. Since $g\perp\phi$ and $\mathbb E\tau_P=1$, $$\mathbb E\|y\|^2=\mathbb E(v^*T_P^2v)-1=F_0^{-1}-1.$$ If $b=1$ then $\tau_P=1$. Permutation invariance of the Fourier coordinates makes $\mathbb Egg^*$ scalar on $v^\perp$ and zero on $v$. Its trace is $m/n-1$. Also $y\perp\psi$ in every branch.

Keep the transmitted part $V_H$. Divide an orthonormal basis of input $C$ into groups of at most four coordinates. For each group $J$ let $R_J$ be an isometry from its span into the four dimensional tag, extended by zero on its orthogonal complement. Independently of $P$ choose a common tag unitary $W_0$ uniformly from the products of the cyclic shift and phase in dimension four. For the $F$ alternative use $$X_F(L)=\frac{T_P}{2m}\otimes\sum_J W_0R_JLR_J^*W_0^*$$ on input $C$. Tracing the tag gives $T_P\operatorname{Tr}(L)/(2m)$. Averaging the shift and phase removes off diagonal entries and equalizes the diagonal, giving conditional mean $T_P\otimes u_4$ times $\operatorname{Tr}(L)/(2m)$. There are at most $\operatorname{rank}(P)\lceil m/4\rceil$ Kraus columns. The wait on $F$ preserves this operation since $UT_P=T_PU$.

Add terminal preparations $a\Psi$ on input $A$ and $a(\psi+zy)(\psi+zy)^*$ on input $C$. Together these add at most $2m$ columns. The coherent transmission has four. Averaging proves the claimed mean. The formula for $K\mathcal Y$ follows from [[rotating_balance]], $K\Psi=s\Psi+\ell h\omega$ and $a(\ell-1)=\bar e$.

For positivity in each branch the sector measurement removes the cross term between $\psi$ and $y$. The waits preserve the $H,F$ operations. Subtracting $\rho X$ leaves preparations on the two input blocks. The $A$ density is $h(1+a)\omega$. The $C$ density outside $\mathbb Cp\oplus Q$ is positive, since all surviving terms there are activated preparations. On $\mathbb Cp\oplus Q$ its density multiplied by $d/h$ is $$c_0I+(1-\chi)Z(T_P-I)Z-(\psi y^*+y\psi^*),$$ where $Z$ is extended by zero on $p$ and $$c_0=1+a+az^2\|y\|^2+\chi(\tau_P-1)/2.$$ This identity follows from $\rho daz/h=1$, the cancellation $a(\ell-1)=\bar e$ and the trace multiplier $\tau_P/2$ of the $F$ alternative. The terminal filling outside this space remains positive for every $T_P$ because the inactive and active parts have been separated before subtraction.

Write $b_0=\sqrt2\lambda v-\psi$. The displayed matrix becomes $$c_0I+\lambda\Pi(T_P-I)\Pi+2\lambda(\tau_P-1)vv^*$$ $$ {}-(\tau_P-1)(\psi\phi^*+\phi\psi^*)+b_0g^*+gb_0^*.$$ Positivity of $T_P$ gives $\Pi T_P\Pi\succeq gg^*/\tau_P$ by completing the square on the $v$ coordinate. Complete the square on $g$ with coefficient $\lambda/\tau_P$. It suffices to check $c_0-\lambda\ge0$ and positivity on the plane of $p,v$ of $$c_0I+2\lambda(\tau_P-1)vv^*$$ $$ {}-(\tau_P-1)(\psi\phi^*+\phi\psi^*)-\tau_Pb_0b_0^*/\lambda.$$ In the basis $\psi,\phi$ the first diagonal is $\tau_P+O(e)$, the second is $c_0-2\lambda t^2/(1+t^2)$ and the cross entry is $O(e)$. These estimates follow by inserting $v=(\psi+t\phi)/\sqrt{1+t^2}$ and using $1-t=O(e)$, $1-\lambda=O(e)$. Both $\tau_P$ and its inverse are bounded when $n/m$ is bounded away from zero. The second diagonal is at least $e-\chi/2\ge e/2$, since $2t^2/(1+t^2)\le1$. The determinant is therefore positive eventually, uniformly in $b$ and the allowed $h$. The same bounds give $c_0-\lambda\ge e/2$.

Finally take $b=1$ and omit the displacement. Then $\tau_P=1$, $\|g\|^2=m/n-1$ and the matrix is $c_0I+\lambda\Pi(T_P-I)\Pi+\sqrt2\lambda(vg^*+gv^*)$ with $c_0=1+a$. Taking the Schur complement on $\Pi^\perp$ leaves a lower bound $$(c_0-\lambda)\Pi+(\lambda-2\lambda^2/c_0)gg^*.$$ Here $c_0-\lambda\ge e$ and $\lambda-2\lambda^2/c_0\ge-1$. The assumed bound on $\|g\|^2$ suffices. Every branch becomes a physical subchannel when multiplied by the ensemble probabilities and survivor coefficients used below.

Uses rotating_model, rotating_balance, reset_model

## stable_quadratic_peak

theorem

In [[finite_exchange_model]] use the normalized maximally entangled test on $A$. Let $G_i$ denote its unnormalized surviving reference and system density for an arbitrary detector after tracing the detector. Put $$\epsilon_2=\|G_2-\alpha R\|_1,\qquad\epsilon_3=\|G_3-\alpha e u\otimes u_P\|_1.$$ If $\epsilon_2,\epsilon_3\le10^{-12}$, the probability on $u_A$ of retained dimension greater than $N/2$ at cut two exceeds $1/32$. The worst case peak coherent dimension consequently has order $d^2$, even among unital channels reaching equilibrium in four collisions with classical isolated optima and a fixed positive third success increment.

**Proposed proof**

Put $\epsilon=10^{-12}$. Refine the second survivors by [[private_refinement]] and project their reference and system coordinates onto the graph in $B$. The lost squared norm is at most $\epsilon$. Write $a_i$ for the projected masses and $GH_iG^*$ for their normalized graph densities, ignoring zero mass components. The ranks of $H_i$ are bounded by the actual memory dimensions and $\sum_i a_i\ge\alpha-\epsilon$.

The unprojected third success from the second survivors is free continuation of $G_2$ minus $G_3$. Its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$ by trace norm contractivity and [[finite_exchange_envelope]]. By the probability estimate in [[private_refinement]] the projected successful $Q,P$ masses are each at most $(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$. The projected failure has $Q$ amplitude at most $2\sqrt\epsilon$ and $P$ amplitude at most $\sqrt{\alpha e+\epsilon}+\sqrt\epsilon$.

On each projected component the free terminal cross norm is $c_*a_i\delta(H_i)$, with $c_*=\sqrt{qwg}/2$. The free cross block is the sum of the selected success and failure cross blocks. Apply the cross bound of [[private_refinement]] to both outcomes, giving $$c_*\sum_i a_i\delta(H_i)\le(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$$ $$ {}+2\sqrt\epsilon(\sqrt{\alpha e+\epsilon}+\sqrt\epsilon).$$ Here $c_*>0.005$, $w=1/1024$ and $\alpha=1/16$. The right hand side is less than $0.000054$. Hence the discrepancy sum is less than $0.18\alpha$. By [[exchange_graph]] every component of dimension at most $N/2$ costs discrepancy at least $1/2$ per unit mass. The projected mass of the higher dimension components therefore exceeds $\alpha-\epsilon-0.36\alpha>1/32$. Their actual mass is at least their projected mass. Classical record probabilities agree on the entangled test and on $u_A$.

The third success increment is $\alpha q=7/128$, independent of dimension. Since $N=d^2/8192^2$, this gives a quadratic lower order. The universal upper order is [[causal_envelope]]. The errors in this theorem are unnormalized errors on the specified entangled test.

Uses finite_exchange_envelope, exchange_graph, private_refinement, causal_envelope

## activation_eligibility

lemma

On initial $H$ or $F$ in [[rotating_model]] a classical detector can supply exact cumulative successful subchannels of mass at least $1-\rho^i-b_i$ at every time $i$. These successes can be withheld and thinned to any nondecreasing cumulative law below this bound. The two parts of $J_0$ admit the same conclusion.

**Proposed proof**

First consider an activation that used $W$, and count time from its output. Write $a_W(X)=\operatorname{Tr}(\Psi W(X))$ on the corresponding input sector. Put $\delta=q(\ell-1)/d$. Let $J_1$ apply the activation rule in every sector, including $D$ on $\Psi$. The balance computation in [[rotating_balance]] gives $J_1(\omega)=\omega+(\ell-1)(\Psi-\omega)/d$. The output of $W$ agrees with $q\omega$ outside $J_0$, and $J_1$ resets all of $J_0$. Hence $$J_1W=D_{(1-\delta)\omega+\delta\Psi}.$$ Until the first subsequent activation the nonaccelerated portion waits at rate $\rho$. Its only internal motion is the shift of a uniform $F$ component. Activation at age $j\ge1$ on this portion supplies $$h\rho^{j-1}(D_{(1-\delta)\omega+\delta\Psi}-a_W(\cdot)\omega).$$ The accelerated portion supplies $\ell h s^{j-1}a_W(\cdot)\omega$. Keep these latter outputs in a classical pool and assign $h\rho^{j-1}a_W(\cdot)\omega$ to age $j$. This is feasible causally because $1-s^j\ge1-\rho^j$ at every age. Withheld portions remain the same subchannel by stationarity. Thus at each age there is a pooled preparation $h\rho^{j-1}D_{(1-\delta)\omega+\delta\Psi}$.

Apply [[terminal_selection]] with its one step delay. At age $j\ge1$ the unavailable mass is bounded by $$\rho^{j-1}+\delta h\sum_{r=1}^{j-1}\rho^{r-1}s^{j-1-r}$$ $$ {}\le(1+q/d)\rho^{j-1}.$$ This counts even the unassigned accelerated pool as unavailable. At age zero the bound one suffices. The original activation includes the immediate success alternative $\chi D$. Since $(1-\chi)(1+q/d)\le\rho$, the unavailable mass after the original activation is at most $\rho^j$ for all $j\ge0$. Convolving with its geometric first activation gives the upper bound $\rho^i+b_i$ on unavailable mass. From $J_0$ the first active reset occurs at rate at least $h$. Whenever newly available subchannels are scalar copies of $D$, unused portions remain such copies. Announcing exactly the desired increments from this pool gives the thinning assertion.

Uses rotating_balance, terminal_selection, rotating_survivors

## balancing_survivor

lemma

For the preparation $\theta$ in [[rotating_model]] put $F_j=K^j\theta-(1-U_j)\omega$, using [[rotating_survivors]]. Then $$F_j=\rho^j\theta+cb_j[\omega+a_Y(\omega-V_0)]$$ $$ {}+(1+a_Y)v_j\omega+ca_Vu_j\omega-(a_Yv_j+ca_Vu_j)\Psi.$$ These operators are positive. On the orthogonal complement of $\psi$ one has $$0\preceq F_{j+1}-\rho F_j\preceq0.012h(\rho^j+cb_j)\omega.$$ Also $F_j(T)\ge0.72(\rho^j+cb_j)$. A classical detector beginning with a purifiable preparation $\theta$ can attain $1-U_j$ at any isolated horizon $j$. It can attain the entire law $1-U_j$ with one step of delay.

**Proposed proof**

The difference $\omega-u_Y$ evolves after $j$ steps to $\rho^j(\omega-u_Y)+cb_j(\omega-V_0)+v_j(\omega-\Psi)$. The difference $\omega-V_0$ evolves to $\rho^j(\omega-V_0)+u_j(\omega-\Psi)$. These identities follow from [[rotating_balance]] and [[rotating_survivors]]. Substitution gives the formula. Off $\psi$ every term in the grouped expression is positive, since $1+a_Y-12.5a_Y>0$. On $\psi$ use $du_j\le\rho^j/w$ and $dv_j\le cb_j/w$. The coefficients remaining on $\rho^j/d$ and $cb_j/d$ are at least $1-ca_V/w$ and $1-a_Y/w$, respectively. The assertion about $T$ follows from the positive coefficients there. For the difference on the complement of $\psi$, the increments of $u_j,v_j$ relative to multiplication by $\rho$ are nonnegative by their geometric bounds. They are at most $h\bar e\rho^j$ and $h\bar e cb_j$. The other contribution is $ch\rho^j[\omega+a_Y(\omega-V_0)]$. Substitution proves the stated upper bound.

For isolated attainment with $jh\le0.1$, select $(1-U_j)\omega$ immediately from the preparation. Its coefficient is at most $1-\rho^j\le jh$, and $\theta\succeq\omega/3$. Withhold this success until the observation. For $jh>0.1$ construct the required failure. Outside $\psi$ retain first the paths with no activation, contributing $\rho^j\theta$ there. The additional required density is positive and at most $2cb_j\omega$ there, by the displayed formula, $u_j\le a\rho^j$, $v_j\le acb_j$ and $\rho^j\le10b_j$. Paths whose last activation is a return from $T$ at step $r$ and which subsequently wait outside $\psi$ contribute $$h(K^{r-1}\theta)(T)\rho^{j-r}\theta$$ on that complement. The $T$ population before the return is at least $0.72$ by the two difference formulas. Summing these disjoint last returns supplies at least $0.24b_j\omega$. Each preparation can be resolved in a common eigenbasis of $\theta,V_0,u_Y,\Psi$ and the sector projections. The waiting shift preserves the uniform $F$ part and its action on basis labels can be recorded. Thus the required additional density can be selected classically by recording the most recent return and canceling its designation upon a later activation. On $\psi$ use only the final idle label. Its available mass is $s(K^{j-1}\theta)(\Psi)$. The evolution formulas and the bounds on $u_i,v_i$ give $(K^{j-1}\theta)(\Psi)\ge0.99/d$, since $b_i\le1$. Also $s\ge0.999$ and $$F_j(\Psi)\le[(1+a_Y+ca_V)\rho^j+2cb_j]/d<0.96/d.$$ Here $\rho^j\le\exp(-0.1)$. These terminal selections are disjoint from the nonaccelerated selections. Their complement is the required replacement.

For the delayed realization, maintain at intended cut $j$ a private pending partition with failure density $F_j$. A decision about whether a new output lies along $\psi$ can be completed from its input sector label at the following step. This measurement is part of the channel. Retain all nonaccelerated idle failures. They supply $\rho F_j$ off $\psi$. From returning $T$ activations select the extra nonaccelerated density $F_{j+1}-\rho F_j$. It fits because $hF_j(T)\theta\succeq0.24h(\rho^j+cb_j)\omega$. Resolve returning preparations classically as before. Among the remaining outputs in $\psi$ retain the fraction supplying $F_{j+1}(\Psi)$. It is available because $$KF_j=F_{j+1}+(U_j-U_{j+1})\omega.$$ All nonaccelerated selections were specified by wait labels or preparation outcomes and exclude $\psi$. The aggregate free output and prescribed failure are block diagonal relative to $\psi$ and its complement. Reading this sector at the next step gives the same continuation as the prescribed input measurement applied to the pending partition. Its complementary success evolves into $(U_j-U_{j+1})\omega$ at that step. The same emission supplies the labels needed to advance the retained failures. This inductively realizes the delayed law from $F_0=\theta$.

Uses rotating_model, rotating_balance, rotating_survivors, causal_envelope

## release_probability

definition

Suppose $K$ is mixing and unital, $\omega=I/d$ and $S_i>0$ at every finite cut. Let $A$ be an input subspace of dimension $m$. Write $\mathcal G_i$ for the actual surviving operation, with $\mathcal G_0=\mathrm{id}$. For $0\le\epsilon<1$ impose the relative survival condition $$\|\mathcal G_i-\mathcal R_i\|_\diamond\le\epsilon S_i$$ at every cut. Class $\mathsf U$ imposes this condition alone. Class $\mathsf T$ additionally requires the stopping probabilities to equal $\Delta_{i-1}$ on every input at each $i\ge1$. Class $\mathsf E$ additionally requires exact successful resets as in [[reset_model]], allowing their probabilities to vary. The latter two classes are defined separately within $\mathsf U$. For a detector $\mathcal M$ write $$L_k(\mathcal M,r)=\Pr_{u_A}\{\exists i\ge k\mid i<\tau,\ r_i\le r\mid\tau>k\},$$ where the conditioning is on survival at $k$. Let $L_k^\epsilon(r)$ be its supremum in $\mathsf U$, and use a class subscript for the corresponding restricted suprema. Write $L_k=L_k^0$. Define $C_k^\epsilon(r)$ and $P_k^\epsilon(r)$ by replacing the event with $r_k\le r$ and with $r_i\le r$ at every live cut $i\ge k$, respectively. The latter event is permanent compression beginning at $k$. For a successful subchannel $H_i$ of input independent probability $q_i>0$ its conditional announcement error is $\|H_i/q_i-D\|_\diamond$. This differs from relative survival error and from the unnormalized test errors of [[stable_quadratic_peak]].

Uses reset_model, causal_envelope, stable_quadratic_peak

## rotating_envelope

theorem

For [[rotating_model]] the optimal coefficients are $$p_i=1-\rho^i-b_i-B_i-P_i.$$ The channel is mixing and unital and has positive survival at every finite deadline. Every isolated deadline admits an optimal classical detector. One classical exact detector has cumulative probabilities $p_{i-1}$ for $i\ge1$ and mean stopping time $T_*+1$, where $$T_*=(2+c+c\bar e/\ell)/h.$$ Its relative mean excess is $h/(2+c+c\bar e/\ell)$. Also $$0\le p_i-p_{i-1}\le2hS_{i-1}\qquad(i\ge1).$$

**Proposed proof**

The upper bound is [[rotating_survivors]]. First give the isolated policy on $Y$. Before its first activation keep the transmitted input in the freely evolving system. If that activation occurs with $j$ steps remaining, use the replacement flag or the $V$ flag. From $V$ retain as failure the paths of $j$ waits, supplying $c\rho^jV$ on the activated input. Their average is unchanged by the shift. The additional required failure is $cu_jD_\Psi$. At $j=0$ it vanishes. At $j\ge1$ the first replacement alternative, left in equilibrium, supplies $(1-c)sD_\Psi/d$ from its final accelerated idle label. This dominates the required term because $cu_j\le c/(wd)$ and $(1-c)s\ge c/w$. All remaining paths succeed. The freely evolved activation output is the sum of the displayed failure and a scalar copy of $D$ by [[rotating_survivors]]. This construction uses only flags, a clock count and a terminal label.

On initial $S$ prepend its geometric first transmission. The resulting failure is exactly the one in [[rotating_survivors]]. On initial $T$ prepend its geometric first activation to the isolated policy of [[balancing_survivor]]. Its subsequent law is the one from $Y$. Thus the two prefixed laws coincide. Initial $Y$ alone has an earlier law, since prefixing an independent geometric wait delays it. The $H,F,J_0$ policies of [[activation_eligibility]] dominate the target. Classical thinning at the observation makes all initial sector coefficients equal. The first input sector measurement removes off diagonal input blocks between these sectors, so equality of the coefficients proves the prescribed subchannel on the complete input and every reference.

For simultaneous classical attainment with one step of delay, on $Y$ take the initial replacement when available and read the $V$ flag otherwise. On the transmitted alternative read the common activation time from $H,F$. All waiting histories together preserve $V$. Its active output pooled over these sectors is replacement by $(1-\bar e)\omega+\bar e\Psi$ by [[rotating_balance]]. Apply [[terminal_selection]] and delay earlier replacement decisions by the same step. Prefixing the $S$ transmission gives the required delayed law. The delayed policy of [[balancing_survivor]] prefixed by the first $T$ activation gives the same law. The remaining sectors admit thinning by [[activation_eligibility]], and the policy from $Y$ can likewise retain unused successes.

Finite survival is positive because of $\rho^i$. All four survivor terms tend to zero at fixed $m,h$, by the recursions and $s<\rho<1$. Mixing follows from [[causal_envelope]]. Geometric summation gives $\sum_i\rho^i=\sum_i b_i=1/h$, $\sum_iB_i=c/h$ and $\sum_iP_i=c\bar e/(\ell h)$. Shifting the convergent tail sum proves the delay and relative mean formulas. The increment estimate follows from [[rotating_survivors]] and $\ell P_i\le(a+\bar e)B_i$.

Uses rotating_survivors, activation_eligibility, balancing_survivor, terminal_selection, causal_envelope

## spectral_release

theorem

Under [[release_probability]] put $Q_A=P_A^T\otimes I$ and $W_A=Q_A/m$. There is one simultaneously optimal detector $\mathcal M$ satisfying, for every $k$, $$S_kL_k(\mathcal M,1)\ge\sum_{i\ge k}\operatorname{Tr}(W_AZ_i),$$ where $Z_i=\min(R_i,\Delta_i I/d)$ is defined by spectral calculus. For $1\le r<md$ one has $$L_k(r)\ge\frac{(r+1-d(d-m))_+}{md}.$$ If $Q_A$ reduces every $R_i$ for $i\ge k$, then $$L_k(r)\ge\frac{r+1}{md}.$$ Here $x_+=\max(x,0)$.

**Proposed proof**

Unitality gives $(\mathrm{id}\otimes K)Z_i\preceq\Delta_iI/d$. Resolve $Z_i$ into pure components with classical descriptions and accept all of them at the next step. The complementary purification supplies the remaining increment and the entire next residual, since its free continuation is $$R_{i+1}+\Delta_i I/d-(\mathrm{id}\otimes K)Z_i.$$ Apply [[causal_envelope]] repeatedly. The released histories succeed at the next step, so releases at different cuts are disjoint. This proves the assertion for the constructed detector and hence the same lower bound for the supremum.

If $R_i-Z_i$ has rank at most $r$, every remaining live history at this cut can release. Otherwise the spectral projection above $\Delta_i/d$ has rank at least $r+1$. Its trace against $Q_A$ is at least $r+1-d(d-m)$, by the dimension of the orthogonal complement of $Q_A$. The released probability is consequently at least $\Delta_i(r+1-d(d-m))_+/(md)$. Sum until the first low rank remainder, where all remaining survival qualifies, or sum indefinitely using $\sum_{i\ge k}\Delta_i=S_k$. For a reducing subspace one can purify the two input blocks separately and clip the $A$ block alone. Its projection above threshold has trace at least $r+1$ against $Q_A$ whenever its remainder has rank greater than $r$. Free dynamics preserves the input blocks. Repeating the construction proves the stronger inequality.

Uses release_probability, causal_envelope, private_refinement

## late_rotating_masses

lemma

In [[rotating_model]] use the input first Choi matrix restricted to $S$, divided by $m$. Thus the tests on the reference summands $A,C$ each have trace one before evolution. Normalize future masses by $B_k$ at a cut $k\ge2$. At fixed $m,h$ as $k\to\infty$, $$S_k/B_k\to1+a,\qquad P_k/B_k\to a,$$ $$(\rho^k+b_k)/B_k\to0,\qquad\Delta_{k-1}/S_k\to h/\rho,$$ $$h\sum_{i\ge k}B_i/B_k\to1,\qquad h\sum_{i\ge k}(\rho^i+b_i)/B_k\to0.$$ Moreover $\ell h\sum_{i\ge k}P_i/B_k=O(e)$ eventually. The eventual upper constants are absolute. The exact survivor on this test is supported on the transmitted lines in $S,Y,H$ with their tags, the space $C\otimes F$ and the full reference tensored with $\mathbb C\psi$. The line in $H$ before its tag is proportional to $$\lvert\Phi_A\rangle+\lvert\Phi_C\rangle/\sqrt2,$$ where $\lvert\Phi_A\rangle,\lvert\Phi_C\rangle$ are normalized maximally entangled vectors into $A',C'$. In all subsequent asymptotic assertions the late observation limit is taken first at fixed $m,h$. The dimension limit is then uniform over $0<h\le m^{-5}$. A term denoted $o_k(1)$ tends to zero in the first limit.

**Proposed proof**

The support follows from [[rotating_survivors]] and [[rotating_envelope]]. On the projected $H$ line a component with reference $A$ mass $a'$ has reference $C$ mass $a'/2$ and $C$ marginal $a'I_C/(2m)$ after tracing the output. The transmitted lines in $S,Y$ use equal amplitudes on the two reference summands.

For fixed $j$, $B_{k+j}/B_k\to\rho^j$. For $k\ge2$ this ratio is bounded by $(1+j)^2\rho^j$, summable at fixed $h$. Summing gives the first tail limit. The lower polynomial degrees give the other tail limit by the same domination. For the past convolution defining $P_k/B_k$ the terms are bounded by the geometric series $h\bar e\rho^{-1}(s/\rho)^j$. Its sum is $a$, and each ratio of the polynomial factors tends to one. This proves $P_k/B_k\to a$. The other ratio limits follow from [[rotating_survivors]], including the increment limit since $1-\bar e+\ell a=1+a$. The bound $P_i\le aB_i$ gives the final tail estimate because $\ell a=a+\bar e=O(e)$. The summable dominants depend on $h$. This argument supplies no dimension independent onset time.

Uses rotating_envelope, rotating_survivors, private_refinement

## slow_mode_release

theorem

Under [[release_probability]] suppose $m\ge\gamma d$ with $0<\gamma\le1$. On traceless complex matrices let $g$ count the Jordan blocks of largest size among eigenvalues of $K$ of largest modulus. Then $$\liminf_{k\to\infty}L_k(1)\ge\frac{\gamma}{\gamma+g}.$$ The limit is taken separately for each channel.

**Proposed proof**

Put $X_i=dR_i/S_i$, $\phi(X)=\operatorname{Tr}(Q_AX)/(md)$ and $E_i=(K-D)^i/S_i$ for $i\ge1$. Then $\phi(X_i)=1$ and $X_i-I=dJ(E_i)$. The channel with Choi matrix $R_i/S_i$ is bistochastic. It contracts the Hilbert–Schmidt norm, since a unital completely positive map satisfies $L(X)^*L(X)\preceq L(X^*X)$ by an isometric dilation and trace preservation gives the norm inequality. Its traceless restriction is $E_i$. The largest nontrivial spectral modulus $\rho_0$ is positive, since otherwise the traceless restriction would be nilpotent and some $S_i$ would vanish. If the largest leading block size is $b$, a maximal Jordan block bounds $\|(K-D)^i\|_{2\to2}$ below by a positive channel dependent multiple of $i^{b-1}\rho_0^i$ eventually. Contractivity gives $S_i\ge\|(K-D)^i\|_{2\to2}$. The Jordan expansion therefore expresses $E_i$ as an operator of rank at most $g$ plus an operator tending to zero in norm. At fixed dimension the sum of squared singular values is at most $g+o(1)$. Choi rearrangement preserves the squared Hilbert–Schmidt norm of a superoperator. Consequently $$\phi((X_i-I)^2)\le g/\gamma+o(1).$$ Put $c_0=1+g/\gamma\ge2$. For $x\ge0$, $\min(x,1)\ge2x/c_0-x^2/c_0^2$. For $0\le t\le1$ one also has $\min(x,t)\ge t\min(x,1)$. Apply these inequalities with $t=\Delta_i/S_i$ to the spectral distribution of $X_i$ under $\phi$. The clipped probability in [[spectral_release]] is at least $\Delta_i(1/c_0-o(1))$. The supremum of the absolute errors over $i\ge k$ tends to zero for the fixed channel. Summing the survival decrements proves the result.

Uses spectral_release, release_probability

## first_release_accounting

lemma

Use [[late_rotating_masses]] and a detector in [[release_probability]] with $u=d\epsilon/h^2$ bounded by a fixed constant. Mark the first live cut at or after $k$ of dimension at most $r$. Alternatively mark all live histories at $k$. Refine there by [[private_refinement]]. Index marked components by $b$ and their surviving descendants at age $j$ by positive densities $X_{b,j}$ in the stated normalization. Let $Y_{b,j}$ be their successful densities at age $j+1$. Let $P_*$ be the ideal support projection of [[late_rotating_masses]], and $P_H$ the projection onto its transmitted line in $H$ with the four tag coordinates. Put $$A_{b,j}=\tfrac23\operatorname{Tr}(P_HX_{b,j}),\qquad M=\sum_b A_{b,0}.$$ Let $F_{b,j}$ be the $C\otimes F$ compression after tracing the tag, and $D_{b,j}$ the reference $C$ density in the terminal direction $\psi$. With $\mathcal U=I_C\otimes U$ there are positive influxes satisfying $$F_{b,j+1}\preceq\rho\mathcal U F_{b,j}\mathcal U^*+G_{b,j},$$ $$D_{b,j+1}\preceq sD_{b,j}+N_{b,j}.$$ Uniformly for $0<x\le1/4$ and sufficiently late $k$, $$\sum_{b,j<2x/h}\operatorname{Tr}G_{b,j}=O(x+e),$$ $$\sum_b\operatorname{Tr}D_{b,0}+\sum_{b,j\ge0}\operatorname{Tr}N_{b,j}=O(e).$$ At every age $\sum_b\operatorname{Tr}X_{b,j}=O(1)$. Over all ages the total mass is $O(1/h)$ and $$\sum_{b,j}\operatorname{Tr}((I-P_*)X_{b,j})=O(\epsilon/h).$$ The transmitted masses satisfy $$A_{b,j+1}=\rho A_{b,j}+I_{b,j}-O_{b,j},$$ with nonnegative terms whose sums obey $$\sum_{b,j}(I_{b,j}+O_{b,j})=O(m^{-2}+\epsilon/h)+o_k(1).$$ In particular $h\sum_{b,j}A_{b,j}=M+O(m^{-2}+\epsilon/h)+o_k(1)$ and $\sum_{b,j}|A_{b,j+1}-A_{b,j}|=O(1)$. For first marks the conditional probability of a mark on $u_A$ is $M+O(e)+o_k(1)$. With all histories marked at $k$, the same estimate holds for any chosen subset of the initial marks with its corresponding sum of $A_{b,0}$.

**Proposed proof**

Write $X_i^{\mathrm{all}}$ for the actual total surviving density at absolute time $i$ in the stated normalization and $X_i^0$ for the ideal one. The entangled test vector has squared norm two. Thus $$\|X_i^{\mathrm{all}}-X_i^0\|_1\le2\epsilon S_i/B_k.$$ The total success at the next time is the free continuation of $X_i^{\mathrm{all}}$ minus $X_{i+1}^{\mathrm{all}}$. Trace norm contractivity on Hermitian matrices bounds its deviation from the ideal success by $2\epsilon(S_i+S_{i+1})/B_k$. By [[late_rotating_masses]] the sums of both kinds of deviations over absolute times $i\ge k$ are $O(\epsilon/h)$. Put $E=\epsilon/h$. The total surviving mass summed over these times is $O(1/h)$.

First marks are disjoint histories. Their descendants present at each absolute time are dominated by the total survivor there. This proves the total mass and leakage estimates, including when distinct marks occur at different absolute times. At a fixed age the descendants have total mass bounded by the surviving mass at $k$, which is $O(1)$. Thus no factor counting the possible first mark times enters the estimates.

Free continuation dominates the next survivor of every component by [[private_refinement]]. In $F$ take the direct wait explicitly and assign all remaining arrivals to $G_{b,j}$. Its trace is at most $h\operatorname{Tr}X_{b,j}+\ell h\operatorname{Tr}(X_{b,j}|_\Psi)$, with the full reference in the second term. The first term summed over the indicated ages costs $O(x+h)$. The second summed over all ages costs $O(e+\ell h E)$ by [[late_rotating_masses]]. This gives the first influx bound.

For the terminal direction take the direct idle part with coefficient $s$ and include all other free contributions in $N_{b,j}$. On the ideal survivor the full reference trace of the positive influx at absolute time $i$ is $$2(P_{i+1}-sP_i+\Delta_i/d)/B_k.$$ This follows by subtracting the direct idle term from the free continuation in [[rotating_survivors]]. Summing gives $O(e)$, and the change on actual survivors is $O(\ell h E)$. To bound first marked terminal masses, follow previously unmarked live histories. Their terminal mass at the next step is at most the preceding terminal mass plus the positive influx, less the mass removed at new marks. Telescoping and adding the initial terminal mass at $k$ proves the asserted bound.

The projected $H$ line receives its direct wait, positive further arrivals and the subtraction of projected success. Define $I_{b,j}$ and $O_{b,j}$ by multiplying the latter two masses by $2/3$. The total projected success over all absolute times is at most $4S_k/(mdB_k)+O(E)$ by the rank of $P_H$. The ideal free influx excluding the direct wait has sum bounded by a constant times $$\sum_{i\ge k}(chb_i+4\Delta_i/(md))/B_k.$$ This is $O(m^{-2})+o_k(1)$. The influx is a positive map of the input survivor, since the wait is a separate summand of the channel. The deviation on actual survivors costs $O(E)$. Summing the recurrence gives the mass and variation assertions, using vanishing total survival at infinity.

On the transmitted lines in $S,Y$ the initial mass and total positive influx into previously unmarked histories are $O(m^{-2})+o_k(1)+O(E)$. Indeed their ideal free influx is bounded by $(2h\rho^i+3\Delta_i/(md))/B_k$ at absolute time $i$. The projected $F$ block has no reference $A$ mass. On the projected $H$ line the reference $A$ mass equals $A_{b,0}$. Replacing the actual first marked states by their support compressions changes their total reference $A$ mass by $O(\sqrt E+E)$ by factorization and Cauchy–Schwarz. The conditional denominator lies between $(1-\epsilon)S_k/B_k$ and $(1+\epsilon)S_k/B_k$. Since $S_k/B_k\to1+a$ and $E=O(h/d)$, the terminal and other bounds prove the probability assertions. All arguments apply first at a finite absolute horizon. Nonnegative summation and the stated convergent bounds justify increasing the horizon.

Uses late_rotating_masses, private_refinement, release_probability, rotating_balance

## permanent_compression

theorem

Use [[fourier_compression]]. Put $r_n=\max\{d,4+n\lceil m/4\rceil+2m\}$. For sufficiently large $m$ there are detectors for which the conditional probability on $u_A$ of permanent compression to $r_n$ beginning at observation $i$ has lower limit at least $b$ as $i\to\infty$. In class $\mathsf U$ a sufficient relative survival tolerance is $$\epsilon_U=u_0/(1+a).$$ In class $\mathsf T$ a sufficient tolerance is $$\epsilon_T=2u_0/(1+a+u_0).$$ The latter detector can satisfy any prescribed positive uniform bound on conditional announcement error. For $b=1$ a detector in class $\mathsf E$ achieves limiting probability one with tolerance $$\epsilon_E=du_0/((m-1)(1+a)).$$ At zero displacement and $b=1$ the construction is simultaneously optimal and exact. Each assertion uses one detector after a sufficiently late opening and permits a large register on the remaining histories.

**Proposed proof**

Put $N_i=P_i/a$, $L_i=B_i-N_i$ and $j_i=h(\ell-1)L_i$. From [[rotating_survivors]] one obtains $$0\le N_i\le B_i,\qquad N_{i+1}=\rho N_i+j_i,$$ $$\Delta_i/h-(1+a)N_i=(1-c)b_i+(1-\bar e)L_i.$$ Also $N_i/B_i\to1$ and $S_i/B_i\to1+a$ by [[late_rotating_masses]]. On input $S$ the exact survivor dominates $N_i\mathcal Y$. The initial sector measurement gives this domination on the full input.

For class $\mathsf U$ put $\mathcal W=\mathcal Y+D_{H_0}^C$. At each $i\ge k$ retain an ensemble of coefficient $N_i\mathcal W$ and a purification of $\mathcal R_i-N_i\mathcal Y$. The ensemble exists by [[fourier_compression]]. Its previously selected branches continue with coefficient $\rho$ times their own operation. The remaining part of each free continuation is positive. Their total success is $$hN_i((1+a)D^S+u_0D^C),$$ since $KH_0=\rho H_0+hu_0\omega$. The free complement must supply the next complement, an injection $j_i\mathcal W$, and success $$\Delta_iD-h(1+a)N_iD^S-j_iD_{H_0}^C.$$ This is positive because $d u_0(\ell-1)\le1-\bar e$ eventually, using $u_0=O(h^2/d)$ for fixed positive limiting $n/m$. At opening the required success is $\Delta_{k-1}D-N_kD_{H_0}^C$, positive for sufficiently late $k$ since $du_0=O(h^2)$ and $\Delta_{k-1}/S_k\to h/\rho$. Use [[causal_envelope]] at every split. The survival discrepancy is $N_iD_{H_0}^C$ and has diamond norm $N_i u_0\le\epsilon_US_i$. Its trace on $u_A$ vanishes. The fraction of surviving $A$ histories already compressed permanently is at least $b(1+a)N_i/S_i\to b$.

For class $\mathsf T$ put $$\mathcal W'=\frac{1+a}{1+a+u_0}(\mathcal Y+D_{H_0}^S).$$ The operation in parentheses is the ensemble mean plus $D_{H_0}^A$. Resolve this additional term by an input basis measurement. Each added branch has rank at most $m$ and can retain itself with factor $\rho$ since $KH_0=\rho H_0+hu_0\omega$. The trace multiplier of $\mathcal W'$ on $S$ is $1+a$ and $$K\mathcal W'-\rho\mathcal W'=h(1+a)D^S.$$ Moreover $$\mathcal W'-\mathcal Y\preceq D_{H_0}^S,$$ $$\|\mathcal W'-\mathcal Y\|_\diamond\le\frac{2u_0(1+a)}{1+a+u_0}.$$ The norm bound is the triangle inequality applied to two completely positive maps with the same trace multiplier after normalization.

Choose $k$ and set $M_i=0$ through $k$. Subsequently put $M_{i+1}=\rho M_i+j_i$. Then $0\le M_i\le N_i$ and $M_i=N_i-\rho^{i-k}N_k$ for $i\ge k$. The quadratic polynomial factor in $B_i$ gives $M_i/B_i\to1$. Retain a purification of $\mathcal R_i-M_i\mathcal Y$ and coefficient $M_i\mathcal W'$ in the ensemble. The required complementary success at an injection is $$\Delta_iD-h(1+a)M_iD^S+j_i(\mathcal Y-\mathcal W').$$ Its unperturbed coefficient on $S$ is at least $h(1-\bar e)L_i$, which dominates $du_0j_i$. Thus the split is positive. Adding the success of the continuing branches gives total success $\Delta_iD+j_i(\mathcal Y-\mathcal W')$ with trace multiplier exactly $\Delta_i$. Its conditional error is bounded by $2u_0j_i/\Delta_i$. At fixed channel parameters $j_i/\Delta_i\to0$ because $L_i/B_i\to0$. Choose $k$ sufficiently late for every subsequent announcement to satisfy the prescribed positive error bound. Earlier announcements are exact. The survival norm bound is $\epsilon_TS_i$ by $M_i(1+a)\le S_i$. The fraction of the ensemble on input $A$ either in its low rank Fourier alternatives or in the added low rank terms is at least $b$. Its total fraction tends to one.

For class $\mathsf E$ take $b=1$ and write $\eta=\epsilon_E$. Complete the ensemble mean to $$\mathcal W''=\mathcal Y+\eta(1+a)D^S$$ by adding preparations $\eta(1+a)\omega$ on $A$ and $\eta(1+a)\omega-H_0$ on $C$. They are positive because $H_0=\eta(1+a)\Pi/d$. Resolve each by an input basis measurement. Each resulting branch has rank at most $d$. The identity $K\Pi=\rho\Pi+h(m-1)\omega$ gives positive continuation with coefficient $\rho$ for the added branches, including the difference on $C$, whose trace is nonnegative. In aggregate $$K\mathcal W''-\rho\mathcal W''=h(1+a)(1+\eta)D^S.$$ Prescribe $\mathcal G_i=\mathcal R_i+\eta S_iD$ for $i\ge k$ and exact survival earlier. Allocate coefficient $N_i$ to this ensemble. The complement is positive since $(1+a)N_i\le S_i$. The required success is $(1+\eta)\Delta_iD$ after opening, and the continuing ensemble supplies $h(1+a)(1+\eta)N_iD^S$. The scalar inequality at the beginning of the proof gives a positive remainder. The remaining free complement decomposes into that success, the next complement and $j_i\mathcal W''$. The opening success is $(\Delta_{k-1}-\eta S_k)D$, positive for sufficiently late $k$ since $\eta=O(h^2/m)$. All splits follow from [[causal_envelope]]. The fraction already permanently compressed is $(1+a)N_i/S_i\to1$. The argument also applies when $H_0=0$ and $\eta=0$.

Uses fourier_compression, rotating_survivors, rotating_envelope, late_rotating_masses, causal_envelope, release_probability

## rotation_tests

lemma

Use [[first_release_accounting]] with $r=\lfloor\alpha m^2\rfloor$ and fixed $0<\alpha<1/4$. For each low dimension marked component choose a projection $P_b$ on $C\otimes\mathbb C^m$ containing the range of $F_{b,0}$ and of rank $4r$. For other components marked at a prescribed cut put $P_b=I$. Write $J_b=I-P_b$, $z_j=U^{-j}v$, $\Pi_j=I_C\otimes z_jz_j^*$ and $l_{b,j}=\operatorname{Tr}(\Pi_jJ_b)/m$. Identify projection onto $Q$ with its coordinate map into $\mathbb C^m$. On the reference $C$ and terminal output define $$T_j=I_C\otimes U^{-j}Z^{-1}(Q-vp^*/t),$$ $$E_j=I_C\otimes z_j,\qquad L_{b,j}=E_j^*J_bT_j,$$ and $P_p=I_C\otimes p^*$, extending the rows by zero elsewhere. For any set of marked parents, the sum over those parents satisfies $$-\sum\operatorname{Re}\operatorname{Tr}(L_{b,j}(\mathrm{id}\otimes K)X_{b,j}P_p^*)$$ $$ {}\ge\frac{h(1-\chi)q}{dt\sqrt{2q}}\sum A_{b,j}l_{b,j}-O(e/d).$$ The error is uniform when $u=d\epsilon/h^2$ stays bounded. For $\sqrt e\le x\le1/4$ let $I_x$ consist of integer ages satisfying $x\le hj<2x$. For first marks and $u\le1$, there are absolute constants $c_1,C_1>0$ such that $$-\sum_{b,j\in I_x}\operatorname{Re}\operatorname{Tr}(L_{b,j}Y_{b,j}P_p^*)$$ $$ {}\ge\frac{c_1x}{d}(1-4\alpha)M-\frac{C_1}{d}(xm^{-2}+e+\sqrt u)$$ for sufficiently large $m$ and sufficiently late $k$.

**Proposed proof**

At marking the full state has column rank at most $r$ on a low dimension component. Projection onto $C\otimes F$ and tracing its four dimensional tag multiply that rank by at most four. This proves existence of the padded projections. On a complete rotation $\sum_{j=0}^{m-1}\Pi_j=I$. The mean of $l_{b,j}$ on a period is $1-4r/m^2$ for low dimension components. The row annihilates $\psi$, since $(Q-vp^*/t)(tp+v)=0$. It annihilates every other sector of the ideal survivor. Its norm is bounded by an absolute constant because $q,t$ are bounded away from zero.

Evaluate free activation first on $\widehat X_{b,j}=P_*X_{b,j}P_*$. The reference $C$ marginal from the $C'$ part of the $H$ line is $A_{b,j}I_C/(2m)$ by [[late_rotating_masses]]. On $p+tv$ the terminal coordinate map gives $-qv/(a_0t)$ and $Z^{-1}v=v/\sqrt{2q}$. Thus the cross trace from this part is exactly $$-\frac{h(1-\chi)q}{dt\sqrt{2q}}A_{b,j}l_{b,j}.$$ The nonreplacement $F$ output has no $p$ component. The unused terminal filling is annihilated by the row. For a replacement from a positive reference density $D'$ the cross trace is $$-\frac{\operatorname{Tr}(J_b(D'\otimes z_jz_j^*))}{dt\sqrt{2q}},$$ times its nonnegative weight. It is real and nonpositive even for a nonuniform reference marginal. The other projected free inputs supply no positive cross term. Measurement of the incoming sectors removes cross terms between different sectors in free evolution.

For a positive matrix $X$ with trace $v'$ and lost trace $w'$ under an orthogonal projection, factorization gives a trace norm change at most $2\sqrt{v'w'}+w'$. The activation part of the channel has trace multiplier at most $\ell h$. By [[first_release_accounting]] the sum of the activation changes over all descendants is $$O(\ell h\sqrt{(1/h)(\epsilon/h)}+\ell\epsilon)=O(\ell\sqrt\epsilon).$$ For idle terminal outputs the sector measurement separates $\psi$ from its orthogonal complement. The former is annihilated by the row, while the latter costs at most the total leakage $O(\epsilon/h)$. Other idle sectors do not meet the row. Both errors together are $O(e/d)$ under the stated bounds. This proves the free estimate.

The successful density is free continuation minus $X_{b,j+1}$. For the subtracted survivors the total squared row mass is $O(\epsilon/h)$ by annihilation of the ideal support. Their total $p$ mass is $O(1/(hd))$ by [[late_rotating_masses]], $P_i\le aB_i$ and the total survival deviation. The cross inequality in [[private_refinement]] bounds the summed additional cross trace by $$O(\sqrt{\epsilon/(h^2d)})=O(\sqrt u/d).$$ This estimate permits interference in the selected outcomes.

On $I_x$ the factor $\rho^j$ is bounded below by an absolute positive constant. The interval contains $x/h+O(1)$ ages. Omitting incomplete rotation periods costs at most $2m$ terms per component, a vanishing fraction uniformly since $x\ge\sqrt e$ and $h\le m^{-5}$. Iteration of the recurrence in [[first_release_accounting]] bounds the loss in the weighted transmitted mass at any age by $O(m^{-2}+\epsilon/h)+o_k(1)$. Apply the period mean to each initial component, multiply by the activation coefficient and include the two error bounds. Taking $k$ sufficiently late proves the assertion.

Uses first_release_accounting, late_rotating_masses, rotating_model, private_refinement

## temporary_compression

lemma

In [[rotating_model]] fix $0<\alpha<1/4$, $r=\lfloor\alpha m^2\rfloor$ and $0\le u=d\epsilon/h^2\le1/256$. Put $$\delta=\max(e,u),\qquad G=\sqrt{1+\log(1/\delta)}.$$ For all sufficiently large $m$ there is a constant $c_\alpha>0$ independent of $h,u$ such that $$\liminf_{k\to\infty}L_{k,\mathsf E}^\epsilon(r)\ge c_\alpha/G.$$ The detector may depend on the observation $k$. Every public announcement is an exact reset. After its first qualifying cut a history may increase its coherent dimension.

**Proposed proof**

Use [[fourier_compression]] with $b=1$ and $n=\lfloor2\alpha m\rfloor$. Write $G_F=m/n-1$, $X_F$ for its tagged $F$ operation, $F_I=D_{u_F}^C/2$, $g=(mP/n-I)v$ and $z=h/(\rho da)$. Thus $G_F$ is bounded by a constant depending only on $\alpha$. The parameters in this proof satisfy $G\ge2$ eventually. Put $v_*=u$ if $u>e$ and zero otherwise. At age $j\ge0$ define $$y_j=\min(1,Ghj/100),$$ $$L_j=4\mathbf1_{\{y_j\ge v_*\}}/(\delta+y_j).$$ Set $D_0'=0$ and $\rho D_{j+1}'=sD_j'+hL_j/d$. Put $z_0=z$ if $v_*>0$ and zero otherwise, and $z_{j+1}=z\mathbf1_{\{y_j<v_*\}}$. Write $A_j'=a-D_j'$. Use the following age dependent operation on input $S$, with the same private Fourier and tag choices throughout a surviving history, $$X_j=V_H+GX_F+y_jF_I+aD_\Psi^A$$ $$ {}+A_j'D_{(\psi+z_jg)(\psi+z_jg)^*}^C.$$ At birth $y_0=0$ and its rank is at most $4+n\lceil m/4\rceil+2m\le r$. The later ranks need not satisfy this bound.

We first prove $KX_j\succeq\rho X_{j+1}$ on each private branch. Geometric summation gives $$0\le D_j'\le4/[d\delta(\ell-1)],$$ hence $D_j'/a\le4/(d\delta\bar e)<0.041$ and $\ell D_j'\le e/10$ for all sufficiently large $m$. The displacement is present only before the positive forcing $L_j$ begins, so $A_j'=a$ whenever $z_j\ne0$. The coherent transmission and $X_F$ are unchanged under an ordinary wait. The new uniform $F$ component costs at most $$\rho d(y_{j+1}-y_j)/(8mh)\le G/8$$ in units $h/d$ on output $F$. Outside $J_0$ the additional activated preparation from $(G-1)X_F$ contributes at least $\lambda(G-1)/2$ in those units on input $C$, where $\lambda=(1-\chi)q$. For $G\ge2$ and large $m$ this covers the growth cost. The remaining activated terms are positive there. On input $A$ the original identity $KX_j-\rho X_{j+1}=h(1+a)D^A$ holds after restriction to that input.

On the plane of $p,Q$ write $\widehat Z=Z/\sqrt q$, extended by zero on $p$, and $c_j=1+a-\ell D_j'+A_j'z_j^2G_F$. Direct substitution of the recursion for $D_j'$ gives the following scaled $C$ density on this space, $$[c_j+\chi(G-1+y_j)/2]I+\lambda(y_j-1)\widehat Z^2$$ $$ {}+G\lambda\widehat Z T_P\widehat Z+L_j\Psi$$ $$ {}-\rho dA_{j+1}'z_{j+1}(\psi g^*+g\psi^*)/h$$ $$ {}+\rho d(A_j'z_j^2-A_{j+1}'z_{j+1}^2)gg^*/h.$$ Here $T_P=mP/n$. The last term is positive, including at the disappearance of displacement. While $z_{j+1}\ne0$, both terminal weights equal $a$ and $L_j=0$. The formula is the positive branch of [[fourier_compression]] with additional positive activated $F$ terms. The unused terminal filling is positive because the subtraction of the terminal preparations is supported on the displayed space.

Once $z_{j+1}=0$, drop the two positive squares and the nonnegative $\chi$ term. It suffices to check $$c_j I-\lambda(1-y_j)(I_Q+vv^*)+L_j\Psi.$$ On $Q\cap v^\perp$ the coefficient is at least $0.9(e+y_j)$ for large $m$. On the $p,v$ plane the determinant is $$c_j(c_j-2\lambda(1-y_j))$$ $$ {}+L_j[c_j-2\lambda(1-y_j)t^2/(1+t^2)].$$ The first term is at least $-1$ by completing the square. The bracket is at least $c_j-\lambda(1-y_j)\ge0.9(e+y_j)$. In this regime either $\delta=e$ or $y_j\ge\delta$. Thus the second term is at least $1.8$. The $p$ diagonal is positive, proving the required matrix inequality. This includes the first step without displacement when $u\le e$.

For later summation we need the mean positive success of an age $j$ branch. The averaged operation is $$\overline X_j=V_H+(G+y_j)F_I+aD_\Psi^A$$ $$ {}+A_j'D_\Psi^C+A_j'z_j^2G_FD_\xi^C,$$ where $\xi=\Pi/(m-1)$. Averaging removes every linear displacement. The formulas above, $\|\widehat Z\|^2=2$, $\mathbb ET_P=I$, and $W(u_F)\preceq12\omega$ give $$0\preceq K\overline X_j-\rho\overline X_{j+1}\preceq C_\alpha h(G+L_j)D^S.$$ To verify the stated uniform bound on the filling, the $F$ block at $u_F$ is $2Z^2/d$ with eigenvalues at most $4/d$. Its remaining mass is at most $1-0.9q$, spread over $9m-1$ dimensions. This gives the indicated bound for large $m$. The averaged squared displacement at a switch has scaled norm bounded by $\rho d a z^2G_F/h=O_\alpha(h)$. The other contributions in the mean formula are bounded by constants times $G+L_j$ in units $h/d$. This proves the order inequality on both input blocks.

We now schedule disjoint cohorts of newly compressed histories. Put $H=\lfloor1/h\rfloor$. At cuts $l=k,\ldots,k+H-1$ introduce the birth ensemble with coefficient $c' h B_l/G$, where $c'>0$ will depend only on $\alpha$. Continue each member at age $j$ by the factor $\rho$ and operation $X_{j+1}$. At cut $i\ge l$ its coefficient is at most $c'hB_i/G$ since $B_l\rho^{i-l}\le B_i$. The ages present at a cut form an interval of at most $H$ consecutive integers. On every such interval $I$ one has $$h\sum_{j\in I}L_j\le4+4h/e+400\log((1+\delta)/\delta)/G.$$ Indeed before the cutoff the summand vanishes. Afterwards it decreases until $y_j=1$ and is then at most four. Separate the first nonzero summand and compare the remaining decreasing portion with the integral under the change of variable $y=Ghj/100$. The right side is $O(G)$ uniformly in $u,h$. Thus the total mean success required by all continuing cohorts is at most $C_\alpha'c'hB_iD^S$.

Prescribe exact survival before $k$ and $\mathcal G_i=\mathcal R_i+\epsilon S_iD$ from $k$ onward. For sufficiently late $k$, $P_i\ge aB_i/2$ at every $i\ge k$ by [[late_rotating_masses]]. The sum of the non-displaced parts of the cohort means is dominated by the $B_iV+P_iD_\Psi^S$ part of the ideal survivor when $c'$ is sufficiently small. Indeed the summed coefficients are at most $c'B_i/G$, the $F$ multipliers are at most $G+1$, and the terminal weights are at most $a$. If displacement occurs then $u>e$. The number of displaced ages is at most $100u/(Gh)+2$. Thus the total excess preparation has trace multiplier at most $$C_\alpha''c' B_i h^2(u/G+h)/(dG).$$ Its normalized output is $\xi\preceq d\omega/(m-1)$. Since $h\le m^{-5}<u$ in this case and $d/(m-1)$ is bounded, this fits $\epsilon S_iD$ after decreasing $c'$. When displacement is absent the excess is zero.

At each cut purify the positive difference between the prescribed survivor and the allocated cohort means. The total required success after opening is $(1+\epsilon)\Delta_iD$, which dominates the continuing cohort successes since $\Delta_i\ge h(1-\bar e)B_i$ and $c'$ can be chosen sufficiently small independently of the cut. Subtracting the continuations from the free evolution identity for $\mathcal G_i$ leaves precisely a positive decomposition of the free complement into the next complement, any new birth and the remaining success. The opening success $(\Delta_{k-1}-\epsilon S_k)D$ is positive eventually by [[late_rotating_masses]]. The support construction of [[causal_envelope]] therefore implements the complete schedule. All cohort and complementary successful parts pool to the prescribed exact replacement.

Each birth on input $u_A$ has probability $c'hB_l(1+a)/G$. Birth events are disjoint because histories in a cohort never return to the unmarked complement. Dividing their sum by the actual survival $(1+\epsilon)S_k$ and taking $k\to\infty$ gives $$\frac{c'}{(1+\epsilon)G}(1-\rho^H).$$ The last factor is bounded below by a positive absolute constant for the allowed rates. A decrease of the constant proves the assertion.

Uses fourier_compression, first_release_accounting, rotating_survivors, late_rotating_masses, causal_envelope, release_probability

## opening_error

proposition

Use the class $\mathsf E$ detector of [[permanent_compression]] with $\eta=\epsilon_E>0$. At its opening cut $k$ accept independently a fraction $\mu=\eta/(1+\eta)$ of the newly formed failures and continue the remaining histories by the same detector. The stopping probabilities then equal the optimal probabilities at every time. All conditional successful channels are exactly $D$ except at the opening, where the conditional diamond error is $$\frac{\eta\|\mathcal R_k-S_kD\|_\diamond}{(1+\eta)\Delta_{k-1}}.$$ This error has order $\eta/h$ at sufficiently late openings. The relative survival error after this change is at most $2\eta/(1+\eta)$ and can exceed $\eta$.

**Proposed proof**

The additional success at the opening is $\mu(\mathcal R_k+\eta S_kD)$. Adding it to the previous opening success gives $$\Delta_{k-1}D+\mu(\mathcal R_k-S_kD).$$ Its trace multiplier is $\Delta_{k-1}$. All subsequent successes of the previous detector are multiplied by $1-\mu=1/(1+\eta)$ and thus have the exact prescribed probabilities. Dividing by the opening probability gives the conditional error. The surviving operation at every subsequent cut is $(1-\mu)\mathcal R_i+\mu S_iD$, which gives the relative bound by the triangle inequality for two channels.

On any initial density in $S$ the normalized ideal survivor has no output in $T$, whereas $\omega$ gives $T$ mass $0.72$. The two outcome measurement of $T$ and its complement bounds $\|\mathcal R_k/S_k-D\|_\diamond$ below by $1.44$. Its upper bound is two. The increment limit in [[late_rotating_masses]] proves the asserted order. The same lower bound gives relative survival error at least $1.44\mu$, exceeding $\eta$ for the small positive values here. This single opening adjustment has a different error budget from the gradual transfer in [[permanent_compression]].

Uses permanent_compression, late_rotating_masses, rotating_survivors, release_probability

## rotation_influx_bound

lemma

Under [[rotation_tests]] there is a constant $C_2$ such that for $\sqrt e\le x\le1/4$, $$\sum_{b,0\le hj<2x}\operatorname{Tr}(L_{b,j}Y_{b,j}L_{b,j}^*)\le C_2(x^2+e)/d.$$ The successful $p$ mass summed over all marked histories and ages is $O(1/d)$. On the absolute time interval $k\le i<k+x/h$ its sum is $O((x+h)/d+\epsilon/h)$ for sufficiently late $k$. Constants are uniform for bounded $u$ and absolute for $u\le1$.

**Proposed proof**

Positive selection is dominated by free continuation on each refined component. Projecting active inputs onto the ideal support costs $O(\ell\sqrt\epsilon)$ in the squared row test by the trace norm estimate in [[rotation_tests]]. Idle leakage costs $O(\epsilon/h)$ because the measurement isolates the terminal direction. Their sum is $O(e/d)$. It suffices to bound the projected free terms.

For the $C'$ part the squared row of $p+tv$ costs at most a constant times $1/a_0^2$. Its preparation weight is $2a_0/d$, so its total cost is $O((x+h)/(a_0d))$ by the age mass bound in [[first_release_accounting]]. Here $1/a_0=O(e)$. The projected idle terminal row vanishes.

For the nonreplacement $F$ contribution put $\widetilde F_{b,j}=\mathcal U^{-j}F_{b,j}\mathcal U^j$. Undoing $Z$ gives an upper bound per age and component of $$\frac{2mh}{d}\operatorname{Tr}(\Pi_jJ_b\widetilde F_{b,j}J_b).$$ The untwisted density is dominated by its initial part plus the positive untwisted influxes up to this age, with multipliers at most one, by [[first_release_accounting]]. The initial part vanishes under $J_b$. On any interval of length at most $2x/h+1$ the sum of the $\Pi_j$ is bounded by $(2x/(mh)+3)I$ by grouping complete periods. Apply this bound to each earlier positive influx and sum. The result is $O((x+mh)(x+e)/d)$.

For a replacement from a positive reference matrix $D'$ the row trace is bounded by $$\frac{C_3}{d}\operatorname{Tr}(\Pi_jJ_b(D'\otimes I)J_b)$$ for an absolute $C_3$. This follows by bounding the output operator between the two factors $J_b$ by a constant times the identity on the output coordinate. Over a complete period the sum of the trace without its scalar coefficient is at most $m\operatorname{Tr}D'$. The same upper bound holds over a partial period. For scalar $D'$ the pointwise bound is $C_3\operatorname{Tr}(D')/d$.

The projected $H$ and $Y$ transmitted lines have scalar reference marginals on $C$. Their replacement contributions cost $O((x\chi+e)/d)$, using the vanishing late $Y$ tail in [[late_rotating_masses]]. For the $F$ replacement the reference marginal is the partial trace of $\widetilde F_{b,j}$. Dominate it by the initial marginal plus the positive influx marginals. Period summation gives $O(\chi(x+mh)(1+x+e)/d)$.

For accelerated returns the marginal is $D_{b,j}$. Its initial mass and all positive influx masses sum to $O(e)$ by [[first_release_accounting]]. A single influx matrix $D'$ contributes at later ages with factors at most $s^n$. Grouping periods from its arrival bounds the weighted replacement trace sum by $$\frac{C_3m\operatorname{Tr}D'}{d(1-s^m)}.$$ Multiplication by the activation rate $\ell h$ gives at most $2C_3\operatorname{Tr}D'/d$, since $m\ell h\le1$ and $1-(1-\ell h)^m\ge m\ell h/2$. Thus even a concentrated returning reference marginal contributes only $O(e/d)$ in total. All other projected terms have no terminal row. Using $mh\le e$ and $\chi\le e$ proves the first assertion.

The ideal successful $p$ mass over absolute times is at most $S_k/(dB_k)$. The aggregate success deviations add $O(\epsilon/h)$ by [[first_release_accounting]]. On the stated shorter absolute interval the ideal mass is bounded by $2h\sum S_i/(dB_k)$ using [[rotating_envelope]]. Monotonicity gives the claimed short interval estimate. Disjointness of marked histories at each absolute time proves both assertions for their selected successes.

Uses rotation_tests, first_release_accounting, late_rotating_masses, rotating_envelope

## terminal_alignment

lemma

In the normalization of [[first_release_accounting]] suppose $u=d\epsilon/h^2$ remains bounded and either all histories are marked at $k$ or the conditional probability of a first mark tends to one in the successive limits of [[late_rotating_masses]]. Then $M=1+o(1)$ and $$h\sum_{b,j}\|D_{b,j+1}-aA_{b,j}u_C\|_1=o(a).$$ The omitted terminal mass of surviving children of unmarked parents, summed with weight $h$, is $o(a)$. The same assertions hold along sequences of detectors realizing these hypotheses.

**Proposed proof**

The probability estimate of [[first_release_accounting]] gives $M=1+o(1)$. Its recurrence gives $h\sum A_{b,j}=1+o(1)$. Projection of the $C'$ transmission onto $\psi$ supplies the terminal reference density $$h\bar e c_t A_{b,j}u_C,\qquad c_t=4t^2/(1+t^2)^2.$$ Indeed its incoming reference density is $A_{b,j}u_C/2$, the prepared rank one block has trace $2e$ and its squared overlap with $\psi$ is $c_t$. One has $1-c_t=(q/(ed))^2=O(e^2)$. Keeping only this activation and the direct terminal wait gives $$D_{b,j+1}\succeq sD_{b,j}+h\bar e c_t A_{b,j}u_C-N'_{b,j},$$ where $N'_{b,j}$ can be chosen positive with total trace $O(1/d)$. To see this, subtract the successful terminal compression, whose total mass is at most $S_k/(dB_k)+O(\epsilon/h)$. The change in the transmitted activation caused by its support projection has summed trace norm $O(\ell\sqrt\epsilon)$ by [[rotation_tests]]. Its negative part can be included in $N'_{b,j}$. The other free arrivals are positive, and the input measurement isolates the direct terminal wait.

Put $t_{b,j}=\operatorname{Tr}((aA_{b,j}u_C-D_{b,j})_+)$, where the positive part is defined by spectral calculus. The variational characterization of its trace, $a(\rho-s)=h\bar e$ and the recurrence of [[first_release_accounting]] give $$t_{b,j+1}\le st_{b,j}+aI_{b,j}+\operatorname{Tr}N'_{b,j}$$ $$ {}+h\bar e(1-c_t)A_{b,j}.$$ Initially $\sum_b t_{b,0}\le aM$. Sum the inequality using $1-s=\ell h$. The total coefficient correction is $O(\bar e e^2)=O(1/d)$, so $$h\sum_{b,j}t_{b,j}=O(a/\ell)=o(a).$$ Shifting $A_{b,j+1}$ to $A_{b,j}$ costs $O(ha)$ by the variation bound.

The total available terminal mass with reference $C$, summed over all absolute times with weight $h$, is $a+o(a)$. This follows from $P_i/B_i\to a$, the tail limit in [[late_rotating_masses]] and the survival error bound $O(\epsilon)$ after weighting. The target masses $aA_{b,j}u_C$ have the same summed trace up to $o(a)$. Since the negative discrepancies have summed trace $o(a)$, the positive discrepancies and all omitted terminal masses together have summed trace $o(a)$. This proves both conclusions. The argument counts children by their parent at the preceding cut, including children that first qualify for marking at their own cut.

Uses first_release_accounting, rotation_tests, late_rotating_masses

## unital_lifetime

theorem

For [[rotating_model]] let $0<\alpha<1/4$ be fixed, $r=\lfloor\alpha m^2\rfloor$ and $u=d\epsilon/h^2$. Put $x_0=\max\{\sqrt e,u^{1/4}\}$. When $x_0\le1/4$, let $J$ be the number of integers $j\ge0$ with $2^jx_0\le1/4$. There is an absolute constant $C_4$ such that $$\limsup_{k\to\infty}L_k^\epsilon(r)\le\frac{C_4}{1-4\alpha}(x_0+J^{-1/2}).$$ Thus the conditional probability of any live cut of dimension at most $r$ during the remaining lifetime tends to zero if $\epsilon=o(h^2/m)$. At zero error the bound is $O_\alpha((\log m)^{-1/2})$. A prescribed observation has the stronger bound $$\limsup_{k\to\infty}C_k^\epsilon(r)=O_\alpha(\sqrt{x_0}).$$ The conclusions use the successive limits in [[late_rotating_masses]].

**Proposed proof**

For a dyadic interval in [[rotation_tests]] write $p_x$ for the successful $p$ mass on its marked histories. Hilbert–Schmidt Cauchy–Schwarz applied to $L_{b,j}Y_{b,j}^{1/2}$ and $P_pY_{b,j}^{1/2}$, followed by [[rotation_influx_bound]], bounds the absolute cross sum by $$\sqrt{C_2(x^2+e)p_x/d}.$$ Comparing with [[rotation_tests]] and using $x\ge x_0$ gives $$ (1-4\alpha)M\le C_5(\sqrt{dp_x}+m^{-2}+x_0).$$ Indeed $e/x\le x_0$ and $\sqrt u/x\le x_0$ in this range. The half open age intervals with $x=2^jx_0$ are disjoint. Each successful first marked history contributes to just one age and hence at most one interval. By [[rotation_influx_bound]], $\sum_x dp_x=O(1)$. Averaging the displayed inequality over the $J$ intervals and applying scalar Cauchy–Schwarz gives $$ (1-4\alpha)M\le C_6(J^{-1/2}+m^{-2}+x_0).$$ Apply the probability estimate of [[first_release_accounting]] and take the supremum over detectors and the late time limit. The constants are independent of $h$ once the starting cut is sufficiently late for its particular channel. Under $\epsilon=o(h^2/m)$ one has $x_0\to0$ and $J\to\infty$. When $\epsilon=0$, $x_0=m^{-1/4}$ and $J$ has order $\log m$.

For a prescribed observation mark only the low dimension histories at $k$ and use the first interval at $x=x_0$. Its successful $p$ mass satisfies $dp_x=O(x_0)$ by the short absolute interval estimate in [[rotation_influx_bound]], applied to the interval of length $2x_0/h$ using the same increment bound. The displayed inequality and the initial mark estimate give the stronger bound. The argument has no assumption that the detector measures the waiting histories.

Uses rotation_tests, rotation_influx_bound, first_release_accounting, rotating_envelope

## centered_rotation_converse

theorem

Under [[rotating_model]] fix $0<\alpha<1/4$, put $f=4\alpha$, $r=\lfloor\alpha m^2\rfloor$, and suppose $u=d\epsilon/h^2\to u_*$ with $0\le u_*<\infty$ in the successive limits of [[late_rotating_masses]]. For the classes $\mathsf U,\mathsf T,\mathsf E$ of [[release_probability]] put respectively $\kappa=1,1/2,1/100$. Every limiting upper probability of compression at the prescribed cut is at most $$\min\{1,\kappa u_*/((w+\kappa u_*)(1-f))\}.$$ If the probability of any subsequent live release tends to one, then necessarily $$u_*\ge w(f^{-1}-1)/\kappa.$$

**Proposed proof**

For the prescribed cut mark all histories at $k$, setting $J_b=0$ for dimensions above budget in [[rotation_tests]]. For nearly certain subsequent release use first marks. In both cases [[terminal_alignment]] applies. Work along a subsequence attaining the limiting probability in question. In the prescribed case let $l$ be the limit of $(1-4r/m^2)\sum_{b\text{ low}}A_{b,0}$. In the first mark case put $l=1-f$. Subsequences suffice because all estimates below are uniform for bounded $u$.

Fix $0<x<1/4$ and consider parents at absolute times $k\le i<k+x/h$. Write $H_x=1-\exp(-x)$. The total ideal transmitted mass on this interval, multiplied by $h$, tends to $H_x$ by [[late_rotating_masses]] and the finite geometric sum, followed by $h\to0$. For prescribed marks the low dimension transmitted mass follows its initial mass times $\rho^j$ up to the summed influx and subtraction errors of [[first_release_accounting]]. For first marks the total unmarked transmitted mass weighted by $h$ is $o(1)$, since the full tail and the marked tail both have weighted mass $1+o(1)$.

For any projection $J_b$ the period average of $\operatorname{Tr}(\Pi_jJ_b)/m$ is $\operatorname{Tr}(J_b)/m^2$. Partial sums of its centered values are bounded by $2m$. Summation by parts against $A_{b,j}$ costs $O(mh)$ after summing over $b$, using the initial mass and variation bounds of [[first_release_accounting]]. This also holds for intervals truncated at different final ages. Consequently $$h\sum A_{b,j}l_{b,j}=lH_x+o(1)$$ on the absolute interval. The free cross estimate of [[rotation_tests]], multiplied by $d$, is therefore at least $lH_x/\sqrt2-o(1)$. All these parents have age at most $x/h$. By [[rotation_influx_bound]] the scaled absolute successful cross sum is at most $O(x^{3/2})+o(1)$, since its two diagonal masses are $O((x^2+e)/d)$ and $O((x+h)/d+\epsilon/h)$. Thus the surviving children must supply a cross sum of scaled magnitude at least $lH_x/\sqrt2-O(x^{3/2})-o(1)$.

Include the surviving children of all unmarked parents with $J_b=0$. In the surviving cross sum replace $J_b$ by $J_b-lI$. The removed row $E_j^*T_j=I_C\otimes v^*Z^{-1}(Q-vp^*/t)$ is independent of age. Its aggregate cross trace on the ideal survivor vanishes. The scaled cost of the change is at most $O(d\epsilon/h)=o(1)$ by the survival condition. Including all children at each absolute time is essential for this cancellation.

Apply Hilbert–Schmidt Cauchy–Schwarz to the centered sum with factors $T_jX_{b,j+1}^{1/2}$ and $(J_b-lI)E_jP_pX_{b,j+1}^{1/2}$. Use the same factors with $J_b=0$ for children of unmarked parents. The first factor annihilates $\psi$. On its orthogonal complement in $\mathbb Cp\oplus Q$ its squared norm is bounded by $$\max\{1/q,(1+t^2)/(2qt^2)\}=1+O(e).$$ The leakage there is tested with the normalized reference $C$ input alone. In class $\mathsf U$ its mass at cut $i$ is bounded by $\epsilon S_i/B_k$. In class $\mathsf T$ the survival difference is traceless on that test. Its positive part has at most half the trace norm. In class $\mathsf E$ the difference is a nonnegative scalar multiple of the replacement by [[causal_envelope]], and this output subspace has dimension $m$. Its leakage is therefore at most $m\epsilon S_i/(dB_k)$. The sum of squared first factors is bounded by $$(\kappa+o(1))\epsilon H_x/h.$$ Here and below the error in a multiplicative upper bound can be replaced by an additive $o(1)$ after scaling if $u_*=0$.

For the second factor replace the $p$ compression of the child by $|p^*\psi|^2D_{b,j+1}$. The summed trace norm cost with weight $h$ is $O(\sqrt{a\epsilon}+\epsilon)=o(a)$ by the aggregate leakage and the cross bound of [[private_refinement]]. The terminal alignment lemma replaces this by $|p^*\psi|^2aA_{b,j}u_C$ with another $o(a)$ cost and controls the unmarked children. Since $|p^*\psi|^2\to1/2$ and $$(J_b-lI)^2=(1-2l)J_b+l^2I,$$ the period calculation gives the sum of squared second factors as $$\frac{a}{2h}(H_xl(1-l)+o(1)).$$ Combining the two factors, using $a=1/(wd)$ and multiplying by $d$, proves $$lH_x/\sqrt2-O(x^{3/2})\le H_x\sqrt{\kappa u_*l(1-l)/(2w)}.$$ Send $x$ to zero after the two preceding limits. This yields $l^2\le\kappa u_*l(1-l)/w$. In the prescribed case $l$ is $1-f$ times the limiting low dimension probability by [[first_release_accounting]]. In the nearly certain first mark case it equals $1-f$. Solving the inequality proves both conclusions.

Uses terminal_alignment, first_release_accounting, rotation_tests, rotation_influx_bound, late_rotating_masses, release_probability

## sharp_survival_scale

theorem

For [[rotating_model]] fix $0<\alpha<1/4$, $r=\lfloor\alpha m^2\rfloor$, $f=4\alpha$ and suppose $d\epsilon/h^2\to u_*$ with $0\le u_*<\infty$. Use the successive limits of [[late_rotating_masses]]. In classes $\mathsf U$ and $\mathsf T$, the limiting supremal probabilities of compression at the prescribed observation and of permanent compression beginning there coincide. With $\kappa=1$ and $1/2$, respectively, their common value is $$\min\{1,\kappa u_*/((w+\kappa u_*)(1-f))\}.$$ In the three classes $\mathsf U,\mathsf T,\mathsf E$ the sharp scaled thresholds for the probability of any subsequent release to approach one are respectively $$w(f^{-1}-1),\quad2w(f^{-1}-1),\quad100w(f^{-1}-1).$$ At and above each threshold permanent compression can have limiting probability one. Below each threshold even the limiting upper probability of any subsequent release is strictly less than one. In particular the stability scale has order $h^2/m$. These statements do not specify the full probability of staggered releases below saturation.

**Proposed proof**

The upper bounds and necessity of the three thresholds are [[centered_rotation_converse]]. For the lower bounds set $$n=\left\lfloor\frac{r-2m-4}{\lceil m/4\rceil}\right\rfloor.$$ For sufficiently large $m$ this is positive, $r_n\le r$ and $n/m\to f$. Choose any fixed $b\in[0,1]$ in [[fourier_compression]]. The two tolerances in [[permanent_compression]] give $$d\epsilon_U/h^2\to w((1-b(1-f))^{-1}-1),$$ $$d\epsilon_T/h^2\to2w((1-b(1-f))^{-1}-1).$$ The convergence is uniform in the allowed rates because $\rho\to1$ uniformly. Solving either inequality with strict slack at $u_*$ and then letting $b$ increase to the resulting bound proves the two profiles, both for the lower and upper late limits. At zero scaled error the upper bound itself suffices.

For exact successful resets put $b=1$. Then $d\epsilon_E/h^2\to100w(f^{-1}-1)$. The difference from the other constants arises because the surviving deviation must be a scalar replacement on the complete output. At a threshold approached from either side, mix the corresponding constructed detector by a private initial coin with the exact simultaneously optimal detector of [[causal_envelope]]. If its required tolerance exceeds the given tolerance, give it weight equal to the ratio of the two tolerances. At equality of the limiting coefficients this weight tends to one, and the conditioning probabilities differ by a relative $O(\epsilon)$. The mixture preserves the corresponding class of accuracy conditions. This proves attainability at the limiting threshold as well as above it.

If a limiting upper probability of any release were one below a threshold, a subsequence of detectors with probabilities tending to one would contradict the second assertion of [[centered_rotation_converse]]. Finally $d=100m$ converts the scaled thresholds to the stated order. At $r=\lfloor m^2/16\rfloor$ the corresponding attainable and necessary scaled coefficients for saturation are $3w,6w,300w$. The prescribed observation profile and saturation thresholds concern different optimization events.

Uses centered_rotation_converse, fourier_compression, permanent_compression, unital_lifetime

## temporary_release_law

theorem

For [[rotating_model]] fix $0<\alpha<1/4$, put $r=\lfloor\alpha m^2\rfloor$, $0\le u=d\epsilon/h^2\le1/256$ and $$G=\sqrt{1+\log(1/\max(e,u))}.$$ There are positive constants $c_\alpha,C_\alpha$ independent of $m,h,u$ such that for sufficiently large $m$, $$c_\alpha/G\le\liminf_{k\to\infty}L_{k,\mathsf E}^\epsilon(r),$$ $$\limsup_{k\to\infty}L_k^\epsilon(r)\le C_\alpha/G.$$ In particular at zero error the optimal probability of any interruption of compulsory quadratic storage has order $(\log m)^{-1/2}$. A permanent reduction beginning at a prescribed observation has a smaller probability order at zero error.

**Proposed proof**

The lower bound is [[temporary_compression]]. For the upper bound let $x_0=\max(\sqrt e,u^{1/4})$. When $x_0\le1/4$, the number of intervals in [[unital_lifetime]] is comparable, up to positive absolute constants, to $1+\log(1/\max(e,u))$. Indeed the logarithm of $1/x_0$ lies between one quarter and one half of the logarithm of $1/\max(e,u)$. Also $x_0G$ is bounded. This proves the upper bound. If $x_0>1/4$, $G$ is bounded by an absolute constant and probability at most one suffices. At zero error $e=m^{-1/2}$. The prescribed observation estimate in [[unital_lifetime]] gives $O_\alpha(m^{-1/8})$ for the probability of low dimension at that cut and hence for permanent compression beginning there. This is $o((\log m)^{-1/2})$. The two resource questions therefore have distinct answers even when every successful announcement is exact.

Uses temporary_compression, unital_lifetime, release_probability

## exact_peak_fraction

theorem

Let $r_*(m,h)$ be the minimum essential peak coherent dimension over all simultaneously optimal exact detectors for [[rotating_model]], using the faithful input convention of [[reset_model]]. Then $$r_*(m,h)/m^2\longrightarrow1/4$$ uniformly for $0<h\le m^{-5}$. At zero error one detector also achieves permanent reduction to dimension $$4+2m+\lceil m/(1+e)\rceil\lceil m/4\rceil$$ on a fraction tending to one of late survivors on $u_A$ at fixed channel parameters. This latter dimension equals $m^2/4-m^{3/2}/4+O(m)$. The leading peak requirement corresponds to $2\log_2m-2+o(1)$ logarithmic units of quantum storage before rounding to whole qubits.

**Proposed proof**

For any fixed $\alpha<1/4$, a detector of essential peak at most $\lfloor\alpha m^2\rfloor$ would have conditional release probability one at every $k$ on $u_A$, by the faithfulness argument in [[causal_envelope]]. This contradicts [[unital_lifetime]] for sufficiently large $m$, uniformly in the allowed rates. Thus the lower limit of the peak ratio is at least $1/4$.

For the upper bound use the tag construction in [[fourier_compression]] with $n=m$, omitting the added terminal preparations. This gives an ensemble of Choi rank at most $4+m\lceil m/4\rceil$ averaging to $V$. Each member $V'$ is unchanged on an ordinary wait. Its $F$ marginal after tracing the tag is exactly the one required by $V$, and its $H$ transmission is unchanged. Consequently $$KV'=\rho V'+hD_{(1-\bar e)\omega+\bar e\Psi}.$$ Split the last term into immediate success $h(1-\bar e)D$ and terminal failure $h\bar e D_\Psi$ by [[causal_envelope]]. The latter can be resolved into input basis components with classical descriptions. Its later success occurs on activation of the terminal direction. Each surviving $V'$ branch continues in the same width.

On initial $S$ follow the first transmission and on activation in $Y$ use the replacement alternative or create this ensemble from the purifying emission. The independent transmission tag can be read in a basis and discarded. The ensemble decomposition of the resulting $V$ is implementable by the support isometry of [[causal_envelope]]. The resulting law is exactly [[rotating_survivors]]. On initial $Y$ the same procedure starts one transmission earlier and its successful replacements can be withheld and thinned. On $H,F,J_0$ use [[activation_eligibility]]. On $T$ wait for the first activation, then retain a purification of $F_j$ in [[balancing_survivor]]. Since $KF_j-F_{j+1}=(U_j-U_{j+1})\omega$, each step is realizable in dimension at most $d$. These sector policies give the common cumulative law [[rotating_envelope]]. The peak is at most $\max\{d,4+m\lceil m/4\rceil\}$, proving the leading fraction.

For the late reduction choose $n=\lceil m/(1+e)\rceil$ and $b=1$. Then $m/n-1\le e$ and the zero displacement case of [[fourier_compression]] applies. Use [[permanent_compression]] at zero tolerance. Its late fraction tends to one, and the stated expansion follows from $e=m^{-1/2}$. The logarithmic statement follows by taking base two logarithms of the leading peak formula. The lower order correction is sufficient for the late reduction and has no matching optimality assertion.

Uses unital_lifetime, fourier_compression, permanent_compression, activation_eligibility, balancing_survivor, rotating_survivors, rotating_envelope, causal_envelope

## accurate_announcements

corollary

In [[rotating_model]] fix $0<\alpha<1/4$ and $r=\lfloor\alpha m^2\rfloor$. For every prescribed $\zeta>0$ and sufficiently large $m$, one detector has the exact optimal stopping probabilities at all times, conditional diamond error at most $\zeta$ at every announcement of positive probability, and relative survival tolerance $$\epsilon=\left(\frac{2w}{100}((4\alpha)^{-1}-1)+o(1)\right)h^2/m.$$ Its conditional probability on $u_A$ of permanent reduction to width $r$ from observation $i$ tends to one as $i\to\infty$. The onset can depend on $\zeta$. For exact successful resets with adjustable probabilities the corresponding saturation coefficient in units $h^2/m$ is $w((4\alpha)^{-1}-1)$.

**Proposed proof**

Choose $b=1$ and $n$ as in [[sharp_survival_scale]]. The class $\mathsf T$ construction of [[permanent_compression]] gives the exact probabilities, fractional tolerance $2u_0/(1+a+u_0)$ and the asserted arbitrary positive announcement accuracy by delaying initiation of the small injections. Since $u_0=wh^2(m/n-1)/(\rho^2d)$ and $d=100m$, its tolerance has the displayed asymptotic coefficient. All injected histories have the required width and their fraction tends to one. The exact reset coefficient follows from the class $\mathsf E$ threshold in [[sharp_survival_scale]]. These coefficients concern saturation of the lifetime release probability. They do not determine the intermediate release law.

Uses permanent_compression, sharp_survival_scale, fourier_compression

## timing_sensitivity

corollary

For [[rotating_model]] an exact classical detector incurs cumulative deficit at most $2hS_{i-1}$ at cut $i\ge1$ and relative mean delay $h/(2+c+c\bar e/\ell)$. On the normalized maximally entangled input $\lvert\Phi_A\rangle=m^{-1/2}\sum_{j=1}^m\lvert j\rangle\lvert j\rangle$ supported on $A$, the reduced reference and system state of the canonical optimal survivor has rank at most $m+7$ at every cut. Nevertheless, sufficiently accurate observations of the surviving operation on the complete input force quadratic storage throughout almost every sufficiently late surviving run. Exact timing and arbitrarily small positive conditional announcement error alone do not force that conclusion.

**Proposed proof**

The delayed policy and both cost estimates are [[rotating_envelope]]. Restricted to the specified pure entangled test, the four terms of the survivor in [[rotating_survivors]] have ranks at most $1,2,4,m$. The first three are transmitted maximally entangled lines with their tags. The fourth is uniform on the reference and pure on the system. Their output supports are orthogonal. This proves the rank assertion for the stated test. An arbitrary mixed reference and input state need not satisfy this rank bound.

The coherent transmission common to $A$ and $C$ is required by the complete input specification. It is absent from a test of the $A$ marginal alone. The full input lifetime conclusion follows from [[unital_lifetime]] and its sharp small error order from [[temporary_release_law]]. The countervailing assertion about conditional announcements follows from [[accurate_announcements]], whose onset time can depend on the permitted error. The fixed accuracy separation of [[stable_quadratic_peak]] concerns a different channel and a finite observation interval. Together these results distinguish the physical cost of causally compatible certification from the cost of ordinary relaxation and from the rank of a single surviving test state.

Uses rotating_envelope, rotating_survivors, unital_lifetime, temporary_release_law, accurate_announcements, stable_quadratic_peak
