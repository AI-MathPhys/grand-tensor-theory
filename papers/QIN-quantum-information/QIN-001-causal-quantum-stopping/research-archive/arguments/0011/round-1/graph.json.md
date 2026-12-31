# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on the matrices over a complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful stationary density and put $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives its entire emission. Its initial memory is independent of the system and every reference. It acts only on memory and emissions and never feeds back into the system. Classical records, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut counts toward the coherent dimension. Only the first success time $\tau$ is public. Exact stopping requires the subchannel of $\tau=i$ to equal $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{i,j}\lvert i\rangle\langle j\rvert\otimes L(\lvert i\rangle\langle j\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0:J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $R_i=J(K^i)-p_iB_\omega$ and $\Delta_i=p_{i+1}-p_i$. Isolated optimality permits a different detector at every deadline. Simultaneous optimality requires one detector attaining cumulative probability $p_i$ at every deadline. The norms $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ are the operator, trace and Hilbert–Schmidt norms. An asterisk denotes adjoint. Inverses on singular supports are taken on their ranges. All spaces at any fixed cut are finite dimensional. Preparation rules on densities extend linearly by input trace. Sums over classical records include integrals.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at deadline $i$. A single causal detector attains all these bounds with coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$.

**Proposed proof**

Extend earlier successful subchannels to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting every outcome gives $K^i$. Complete positivity of the difference proves the upper bound by the Choi criterion [@choi]. In finite dimensions the criterion follows by factoring a positive Choi matrix into vectorized Kraus columns. Rank gives $p_0=0$. Applying $\mathrm{id}\otimes K$ gives monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_iB_\omega+R_{i+1}.$$ Retain a purification of the failed subchannel. After the next emission write its Kraus column matrix as $F$ and concatenate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Write $F=\sum_j\sqrt{a_j}u_jv_j^*$ and $G=\sum_j\sqrt{a_j}u_jw_j^*$ using the common positive eigenvalues and left eigenvectors. On the occupied purifying support send the coordinatewise conjugates of $v_j$ to those of $w_j$. Add unused output coordinates as needed and complete orthonormal bases to extend this map to an isometry on the whole incoming memory and emission. Measuring the two output blocks releases success or keeps a purification of the new failure. Unused coordinates have probability zero. This construction implements every positive decomposition of a purified subchannel, including for nonminimal dilations and reference entangled inputs. A zero residual ends the recursion. Faithfulness and maximality make each nonzero $R_i$ singular, proving the dimension bound. Nonnegative summation of survival indicators proves the mean formula. If $p_i\to1$, every nonzero residual divided by $S_i$ is the Choi matrix of a channel and has trace $d$. Thus $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ preserves $\omega$, so $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate. This establishes the purification argument inherited from the supplied notes.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient in [[reset_model]] can be strictly smaller than the largest coefficient obtained by optimizing the replacement state.

**Proposed proof**

Measure a two dimensional input in the defining basis and prepare the classical distribution given by the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing any dominated replacement preserves domination and its coefficient. The largest classical mass dominated by both rows is the sum of their componentwise minima, equal to $1/2$. Normalizing those minima attains this value. This is the distinction relevant to the comparisons with [@doeblin] and [@exclusion].

Uses reset_model

## rotating_model

definition

Fix an integer $m\ge10^4$, put $d=100m$ and $\omega=I/d$, and choose $0<h\le m^{-5}$. Use orthogonal sectors $S,Y,H,F,J_0,T$ of dimensions $(2,4,8,4,10,72)m$. Write $S=A\oplus C$ with both summands of dimension $m$. Identify $Y=S\otimes\mathbb C^2$, $H=(A'\oplus C')\otimes\mathbb C^4$ and $F=\mathbb C^m\otimes\mathbb C^4$, where $A',C'$ are copies of $A,C$. Use $u_E$ for the uniform density on any space $E$. Put $$c=1/100,\quad\chi=1/m,\quad e=m^{-1/2},\quad q=1-e,$$ $$\bar e=(1-\chi)e,\quad w=12/100,\quad\ell=1+wd\bar e,$$ $$\rho=1-h,\qquad s=1-\ell h.$$ Write $D_f$ for replacement by $f$. Let $U$ be the cyclic shift on a fixed orthonormal basis of $\mathbb C^m$ and let $v$ be its first basis vector. Inside $J_0$ choose an orthogonal unit vector $p$ and an $m$ dimensional space $Q$ identified with $\mathbb C^m$. Set $$a_0=(ed+q)/2,\qquad t=\sqrt{1-q/a_0},$$ $$Z=\sqrt{q(I_Q+vv^*)},\qquad \psi=\frac{p+v/t}{\|p+v/t\|},\qquad\Psi=\psi\psi^*.$$ Write $\sigma=q\omega+e\Psi$. Let $V$ send $S$ to $H\oplus F$ by the coherent Kraus transmission $I_A\oplus I_C/\sqrt2$ into $A'\oplus C'$ with a uniform four dimensional tag and by replacement of half the input mass in $C$ by $u_F$. Put $V_0=V(u_S)$. Define $W$ on $H$ by discarding its tag, measuring $A',C'$ and preparing $\sigma$ on $A'$. On $C'$ prepare the block $$2a_0(p+tv)(p+tv)^*/d$$ in $\mathbb Cp\oplus Q$. Define $W$ on $F$ by tracing its tag and placing $2mZXZ/d$ in $Q$ for the resulting density $X$. On both $C'$ and $F$ place $q\omega$ restricted to the complement of $J_0$ and put the remaining trace uniformly on the orthogonal complement of $\mathbb Cp\oplus Q$ inside $J_0$. In these rules all unmentioned cross blocks vanish. The channel $K$ first measures the sectors $S,Y,H,F,\mathbb C\psi$, the orthogonal complement of $\mathbb C\psi$ inside $J_0$, and $T$. Except on $\mathbb C\psi$ it waits with probability $\rho$ and otherwise activates. A wait is the identity except on $F$, where it applies $U$ to the first factor. On $\mathbb C\psi$ the wait probability is $s$. At activation $S$ transmits to $Y$ with a uniform tag, $Y$ discards its tag and applies $(1-c)D+cV$, and $H,F$ apply $\chi D+(1-\chi)W$. Both parts of $J_0$ activate by $D$. The sector $T$ activates by $D_\theta$, where $$\theta=\omega+a_Y(\omega-u_Y)+ca_V(\omega-V_0),$$ $$a_Y=1/36,\qquad a_V=1/18.$$ Every sector label, alternative label, preparation partner and discarded tag is emitted. The detector has complete access to a fresh isometric dilation of these rules.

Uses reset_model

## exchange_graph

lemma

For a separate finite collision model let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify the reference and the second factor of $B$ with $\mathbb C^m$. Let $S$ exchange those factors and define $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2,$$ with the bit on the output. There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$. For positive $H$ on the graph domain let $D_H$ be the mean of its two partial traces and put $$\delta(H)=\|(\mathrm{id}\otimes(E-T))(GHG^*)\|_1.$$ Then $$\|H-I\operatorname{Tr}(H)/N\|_1\le2\delta(H).$$ In particular $\operatorname{rank}H\le r$ implies $\delta(H)\ge(1-r/N)\operatorname{Tr}(H)$.

**Proposed proof**

The two diagonal bit blocks of $R$ are $I/(2N)$, so its reference marginal is $u$ and the Choi criterion proves the channel assertion. Dephasing gives $u\otimes u_B$. Taking the reference trace of the cross block gives $s_0=(I_2+X_2/m)\otimes u/2$, with $X_2$ exchanging the bit coordinates. The reference marginal of $GHG^*$ is $D_H$. Directly $$2\delta(H)=\|H-D_H\otimes u\|_1+\|SHS-D_H\otimes u\|_1.$$ Tracing the first factor in each difference and averaging gives $\|D_H-u\operatorname{Tr}(H)\|_1\le\delta(H)$. At least one original difference has norm at most $\delta(H)$. Undoing the exchange when necessary proves the first inequality. Testing the traceless difference on the kernel of $H$ gives the rank inequality, since a projection expectation of a traceless Hermitian matrix is bounded by half its trace norm.

Uses reset_model

## private_refinement

lemma

Fix a maximally entangled test input on a reference and an input subspace in [[reset_model]]. At a cut, the surviving reference and system density admits a decomposition $\sum_j X_jX_j^*$ into column matrices of widths at most the actual retained dimensions on their private histories. A component has mass $\|X_j\|_2^2$. Every future outcome is a positive summand of its free continuation. Mathematical refinements can be carried through the original detector without increasing its physical memory. Conversely every finite ensemble decomposition of a purified survivor is realizable with retained dimension equal to the rank of the chosen component. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ For pure components projected with total squared loss $v$, the square roots of the total probabilities of any continuation event before and after projection differ by at most $\sqrt v$.

**Proposed proof**

Condition on the classical record and resolve the joint reference, system and memory density into subnormalized pure vectors. Writing memory coordinates as columns gives the asserted factors without adding quantum coordinates. The future detector is an instrument on memory and subsequent emissions. Forgetting its outcomes gives free continuation of each component. Linearity permits propagation of the mathematical refinement through the unchanged instrument. The converse follows by applying the occupied support isometry in [[causal_envelope]] to the concatenated factors. To prove the cross inequality factor the positive matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz give the result. Scalar Cauchy–Schwarz gives the same estimate for the sum of cross norms in terms of the total diagonal masses. Stack the pure vectors in orthogonal summands. A continuation event is a contraction on this stack by dilation of the instrument followed by an event projection. The reverse triangle inequality gives the probability estimate. Conditional matrix densities with respect to the classical record measure give the integral versions. All finite time estimates involve positive integrable masses.

Uses reset_model, causal_envelope

## release_probability

definition

Suppose $K$ is mixing and unital, so $\omega=I/d$, and $S_i>0$ at every finite cut. Let $A$ be an input subspace of dimension $m$, $P_A$ its projection and $u_A=P_A/m$. Let $r_i$ be the actual coherent dimension on the private history at cut $i$. Define $$L_k(r)=\sup\Pr_{u_A}\{\exists i\ge k:i<\tau,\ r_i\le r\mid\tau>k\},$$ where the supremum is over simultaneously optimal exact detectors. A release is an event on a live history. The cut on which the detector announces success is excluded. Put $Q_A=P_A^T\otimes I$ and $W_A=Q_A/m$. For a positive matrix, scalar clipping means applying the scalar minimum to its eigenvalues.

Uses reset_model, causal_envelope

## rotating_balance

lemma

The rules in [[rotating_model]] define a channel preserving $\omega=I/d$. One has $\theta\succeq\omega/3$, $V_0\preceq12.5\omega$, and $$WV=D_\sigma,\qquad W(u_{H\oplus F})=\sigma,$$ where the first composition uses the measured $H,F$ sectors. In particular $KV=\rho V+hD_{(1-\bar e)\omega+\bar e\Psi}$.

**Proposed proof**

The coherent transmission has squared input effect $I_A\oplus I_C/2$. The additional replacement supplies the missing $C$ effect. The specified $C'$ block has trace $2e$, since $a_0(1-t^2)=q$. The $F$ block has trace at most $4mq/d$. Adding the outside trace $0.9q$ in each case leaves a nonnegative unused trace. On $F$ the unused trace is a positive linear functional, so its replacement is completely positive. The equal mixture of the $C'$ preparation and $W(u_F)$ has on $\mathbb Cp\oplus Q$ the block $$[a_0(p+tv)(p+tv)^*+q(I_Q+vv^*)]/d.$$ After subtracting $qI/d$ on that space the remaining diagonal coefficients on $p,v$ are $a_0t^2/d,a_0/d$ and the cross coefficient is $a_0t/d$. This positive rank one matrix has trace $e$ and range $\mathbb C\psi$. Equality of the outside densities and total trace gives the mixture $\sigma$. The weights of the $C'$ and $F$ components are equal both after $V$ on a $C$ input and on the uniform $H\oplus F$ input. On $A'$ the output is already $\sigma$. The input measurement at activation removes the remaining coherences. The $F$ wait preserves its uniform density, proving the formula for $KV$. The largest eigenvalue of $V_0$ relative to $\omega$ is $12.5$ on $A'$. The stationary density of $Y$ has relative density $25$ on its sector. The two subtraction supports in $\theta$ are disjoint. Thus $\theta\succeq(1-24/36)\omega$ and its trace is one. If every sector activated at rate $h$, the deviation of the stationary average divided by $h$ would be $$0.02(u_Y-\omega)+0.04c(V_0-\omega)$$ $$ {}+w\bar e(\Psi-\omega)+0.72(\theta-\omega).$$ The first two terms cancel the last one. Acceleration of the single direction $\psi$ adds $(\ell-1)(\omega-\Psi)/d$, canceling the remaining deviation. This verifies unitality including the different holding rates.

Uses rotating_model

## finite_exchange_model

definition

Use [[exchange_graph]] with a new system of dimension $d=8192m$ and uniform equilibrium $\omega$. The sectors $A,Y,B,X,Q,P,T_0$ have respective dimensions $m,2m,2m,12m,8m,8m,d-33m$. Put $x=1/8192$, $y=2x$, $j=12x$, $w=8x$, $t_0=1-33x$, $\alpha=1/16$, $\lambda=1-\alpha$, $q=7/8$, $e=1-q$, $g=e+qw$ and $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$. Define $L(a,b,\epsilon)$ by diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\epsilon\sqrt{ab}Z_4$, for $a,b>0$ and $\epsilon\in\{-1,1\}$. Set $$W(\rho)=q\omega_0+L(qw,g,1)(\rho),$$ $$W_X(\rho)=L(9/16,7/16,-1)(\operatorname{Tr}_{\mathrm{tag}}\rho).$$ Measure the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda D+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a complete fresh dilation.

Uses reset_model, exchange_graph

## spectral_release

theorem

Under [[release_probability]] one simultaneously optimal detector satisfies, for every $k$, $$S_kL_k(1)\ge\sum_{i\ge k}\operatorname{Tr}(W_A Z_i),\qquad Z_i=\min(R_i,\Delta_i I/d).$$ For $1\le r<md$ one has $$L_k(r)\ge\frac{(r+1-d(d-m))_+}{md},$$ where $x_+=\max(x,0)$. If $Q_A$ reduces every $R_i$ for $i\ge k$, then $$L_k(r)\ge\frac{r+1}{md}.$$ In particular a family with a fixed positive fraction of the full quadratic dimension and a vanishing release probability cannot be constructed by measuring the tested sector at the first interaction.

**Proposed proof**

Unitality gives $(\mathrm{id}\otimes K)Z_i\preceq\Delta_i I/d$. Resolve $Z_i$ into pure components with classical descriptions. Accept all of them at the next step. The complementary purification supplies the remaining increment and the entire next residual, since its free continuation is $$R_{i+1}+\Delta_i I/d-(\mathrm{id}\otimes K)Z_i.$$ Apply [[causal_envelope]] repeatedly. The released histories succeed at the next step and hence the releases at different cuts are disjoint. This proves the first inequality. If $R_i-Z_i$ has rank at most $r$, every remaining live history at this cut can release. Otherwise the spectral projection above $\Delta_i/d$ has rank at least $r+1$. Its trace against $Q_A$ is at least $r+1-d(d-m)$, since the orthogonal complement of $Q_A$ has dimension $d(d-m)$. The released probability is consequently at least $\Delta_i(r+1-d(d-m))_+/(md)$. Sum until the first low rank remainder, where all remaining survival mass qualifies, or sum indefinitely using $\sum_{i\ge k}\Delta_i=S_k$. For a reducing subspace one can purify the two input blocks separately and clip the $A$ block alone. Its projection above threshold has trace at least $r+1$ against $Q_A$ whenever its remainder has rank greater than $r$. The free dynamics preserves the input blocks. Repeating the argument gives the stronger inequality.

Uses release_probability, causal_envelope, private_refinement

## rotating_survivors

lemma

In [[rotating_model]] define $b_i=ih\rho^{i-1}$ for $i\ge1$, $b_0=0$, and $B_i=c\binom{i}{2}h^2\rho^{i-2}$ for $i\ge2$, with $B_0=B_1=0$. Define $u_i,v_i,P_i$ by zero initial values and $$u_{i+1}=su_i+h\bar e\rho^i,$$ $$v_{i+1}=sv_i+h\bar e c b_i,\qquad P_{i+1}=sP_i+h\bar e B_i.$$ Put $U_i=\rho^i+cb_i+v_i$ and $S_i'=\rho^i+b_i+B_i+P_i$. On initial $S$ the free channel at time $i$ is the sum of $(1-S_i')D$ and the positive survivor $$\rho^i\mathrm{id}_S+b_i E_Y+B_i V+P_iD_\Psi,$$ where $E_Y$ appends the uniform tag to the transmitted input. On $Y$ after discarding the tag the survival expression for the free evolution from $u_Y$ is $\rho^iu_Y+cb_iV_0+v_i\Psi$, with replacement coefficient $1-U_i$. The rules after the first activation give the same coefficient on arbitrary $Y$ inputs. The coefficients satisfy $$0\le u_i\le\rho^i/(wd),\quad 0\le v_i\le cb_i/(wd),\quad 0\le P_i\le B_i/(wd).$$ The candidate increments are $$S_i'-S_{i+1}'=h(1-c)b_i+h(1-\bar e)B_i+\ell hP_i.$$ In particular $p_i\le1-S_i'$.

**Proposed proof**

For $i=0$ the identity expression is exact. The first activation from $S$ produces $E_Y$. Its next activation produces replacement or the transmitted channel $V$. By [[rotating_balance]] the latter is preserved at a wait and its activation produces the common replacement with excess $\bar e\Psi$. The terminal direction survives at rate $s$. Stationarity preserves every accumulated copy of $D$. These observations prove the displayed formula by induction using $b_{i+1}=\rho b_i+h\rho^i$ and $B_{i+1}=\rho B_i+ch b_i$. Starting at $Y$ removes the first such transition. The unchanged tag of a waiting $Y$ input causes no difficulty, since the tag is discarded on its activation. For any of the three driving sequences $f_i=\rho^i,cb_i,B_i$, one has $f_j\le f_i\rho^{j-i}$ for $j\le i$. The corresponding forced recursion has solution $h\bar e\sum_{j<i}s^{i-1-j}f_j$. It is at most $h\bar e f_i/(\rho-s)=f_i/(wd)$. Summation of the survivor coefficients gives the increment identity. Testing a reference vector in $S$ and an output vector in $T$ annihilates the displayed survivor at every positive time. This proves the domination upper bound. At time zero use [[causal_envelope]].

Uses rotating_model, rotating_balance, causal_envelope

## terminal_selection

lemma

Consider the channel of [[rotating_model]]. A classically identified preparation $(1-z)\omega+z\Psi$ with $0\le z\le1$ permits a classical detector that realizes the following law with one step of delay. Its prescribed immediate success has probability $1-z$, and the remaining probability $z$ succeeds after an independent geometric waiting time with activation probability $\ell h$. The assertion also holds for a pooled preparation subchannel equal to a scalar times that replacement. At any specified positive horizon $j$ the isolated cumulative success $1-zs^j$ is classically attainable without delay.

**Proposed proof**

At the next step the input sector label identifies the mass in $\Psi$. The idle portion there has mass $s((1-z)/d+z)$ and the active portion has mass $\ell h((1-z)/d+z)$. Select masses $sz$ and $\ell hz$ from these two portions by classical thinning. The first is still $\Psi$. The second is a copy of $\omega$ and can be reserved for delayed success. Free evolution of the whole preparation is $(1-zs)\omega+zs\Psi$. Subtracting the two selected portions leaves $(1-z)\omega$, which can be announced at this step. Repeat on the selected $\Psi$ survivors, delaying the selected active successes by one step. Every withheld success evolves freely as $\omega$. The same calculations hold on arbitrary references for a pooled replacement. For an isolated observation after $j\ge1$ steps the free preparation is $(1-zs^j)\omega+zs^j\Psi$. Select the required failure $zs^j\Psi$ from the terminal idle $\Psi$ label. Its available mass is $s((1-zs^{j-1})/d+zs^{j-1})$. The complement is the desired exact success.

Uses rotating_model, rotating_balance

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its coefficients through four collisions are $0,0,\lambda,\lambda+\alpha q,1$. Every isolated deadline admits a classical optimal detector. One simultaneously optimal detector has peak dimension $N$.

**Proposed proof**

Attach the sector vectors $(\sqrt a,\epsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\epsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map of trace multiplier $a+b$. The active rules are trace preserving. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The defining equation for $\theta_0$ cancels all stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded respectively by $1/2,3\alpha/2,27/32,e/4+21/32$. They have disjoint supports by sector. Thus $t_0\theta_0\succeq0.15\omega$. In particular the balance defines a density. After $W$ or $W_X$ one further collision gives replacement on every input, since it removes the terminal cross blocks and resets $Q,P$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ using [[causal_envelope]]. All remaining survivors reset at four. Output $Q$ on the initial $A$ test witnesses maximality at each positive deadline.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are already replaced at one. These schedules can be thinned to the required probabilities. On $T_0$ put $F_i=K^{i-1}\theta_0-p_i'\omega$ for the stated candidate coefficients $p_i'$. Applying the sector rules gives $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ Using $xs_0\preceq3\omega/4$, $xu_P\preceq\omega/8$ and disjoint supports gives $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. The returning populations satisfy $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$. Consequently the first returning preparation can supply $F_2$ and the next can supply $F_3$. Each selection is a measurement on the preparation partner, with effect the transpose of the desired density conjugated by the inverse square root of the available density. The block diagonal preparations permit recording the returning sector. Accept the complementary mass at each step. This proves the asserted domination on all input sectors and the fourth collision identity.

For isolated classical attainment only the third collision on $A$ needs another construction. Choose a uniform vector $v$ in an orthonormal graph basis. In $X$ take the same vector with an independent uniform tag basis vector and an independent random sign on its second bit coordinate, denoting it by $v_X$. Its averaged density is $u\otimes u_X$ because the sign dephases $R$. Both $E$ and $T$ after tracing the tag give identical operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa=16\alpha\sqrt{qwg}/\sqrt{63}$. The specified constants satisfy $\kappa\le\lambda j$, as follows by squaring. At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt\kappa v_X$ with equiprobable signs. Its mean is $\alpha R+\kappa u\otimes u_X$. Complete the remaining replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. Thus [[causal_envelope]] realizes this ensemble with only its classical description retained. At three the two terminal cross blocks cancel because $\kappa\sqrt{63}/16=\alpha\sqrt{qwg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select this failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$, as required. The other isolated deadlines use the replacement flag or certain success. This proves the classical assertion without assuming a reset on private histories.

Uses finite_exchange_model, exchange_graph, causal_envelope, private_refinement

## coherent_clipping_limit

proposition

Write $R_i$ in input blocks relative to $A$ and its orthogonal complement, with diagonal blocks $U,V$ and cross block $C$. The largest positive subtractable operator supported on $A$ has block $U-CV^\dagger C^*$, with $V^\dagger$ the inverse on the occupied support. Even optimization over every positive $Z\preceq R_i$ satisfying $(\mathrm{id}\otimes K)Z\preceq\Delta_i I/d$ can give vanishing removable fraction in a family with $L_k(1)=1$.

**Proposed proof**

Positivity forces $C\ker V=0$, as follows by testing the quadratic form on vectors with arbitrary multiples of a kernel vector in the second component. Completing the square in that component proves the stated maximal subtraction. For the second assertion take $K=\lambda\mathrm{id}+(1-\lambda)D$ with $0<\lambda<1$. For $i\ge1$, $R_i=\lambda^i J(\mathrm{id})$ has rank one. Thus every admissible $Z$ is $zR_i$ with $0\le z\le1$. The largest eigenvalue of $(\mathrm{id}\otimes K)R_i$ is $\lambda^i(\lambda d+(1-\lambda)/d)$. Since $\Delta_i=\lambda^i(1-\lambda)$, the largest removable fraction is $(1-\lambda)/(\lambda d^2+1-\lambda)$. The detector can instead read the replacement alternative of a flagged dilation, accessible by the isometry in [[causal_envelope]], and stop at its first occurrence. Its memory is classical and its survival probability is $\lambda^i$. Small immediately removable mass therefore does not prove compulsory storage.

Uses spectral_release, causal_envelope

## slow_mode_release

theorem

Under [[release_probability]] suppose $m\ge\gamma d$ with $0<\gamma\le1$. On traceless complex matrices let $g$ count the Jordan blocks of largest size among the eigenvalues of $K$ of largest modulus. Then $$\liminf_{k\to\infty}L_k(1)\ge\frac{\gamma}{\gamma+g}.$$ The limit is taken separately for each channel. No assumption of classical isolated attainability is required.

**Proposed proof**

Put $X_i=dR_i/S_i$, $\phi(X)=\operatorname{Tr}(Q_AX)/(md)$ and $E_i=(K-D)^i/S_i$ for $i\ge1$. Then $\phi(X_i)=1$ and $X_i-I=dJ(E_i)$. The channel with Choi matrix $R_i/S_i$ is bistochastic. It contracts the Hilbert–Schmidt norm, since a unital completely positive map satisfies $L(X)^*L(X)\preceq L(X^*X)$ by an isometric dilation and trace preservation gives the norm inequality. Its traceless restriction is $E_i$. The largest nontrivial spectral modulus $\rho$ is positive, since otherwise the traceless restriction would be nilpotent and some $S_i$ would vanish. If the largest leading block size is $b$, one maximal Jordan block bounds $\|(K-D)^i\|_{2\to2}$ below by a positive channel dependent multiple of $i^{b-1}\rho^i$ eventually. Contractivity gives $S_i\ge\|(K-D)^i\|_{2\to2}$. The Jordan expansion therefore expresses $E_i$ as a rank at most $g$ operator plus an operator tending to zero in norm. At fixed dimension the sum of squared singular values is at most $g+o(1)$. Choi rearrangement preserves the squared Hilbert–Schmidt norm of a superoperator. Consequently $$\phi((X_i-I)^2)\le g/\gamma+o(1).$$ Put $c=1+g/\gamma\ge2$. For $x\ge0$, $\min(x,1)\ge2x/c-x^2/c^2$. For $0\le h\le1$ one also has $\min(x,h)\ge h\min(x,1)$. Apply these inequalities with $h=\Delta_i/S_i$ to the spectral distribution of $X_i$ under $\phi$. The clipped probability in [[spectral_release]] is at least $\Delta_i(1/c-o(1))$. The supremum of the absolute errors over $i\ge k$ tends to zero for the fixed channel. Summing the survival decrements proves the result without interchanging a dimension limit with the late time limit.

Uses spectral_release, release_probability

## spectral_tail_obstruction

theorem

Under [[release_probability]] let $t_k(r)$ be the sum of the eigenvalues after the first $r$ in decreasing order of $Q_AR_kQ_A/(mS_k)$, for $1\le r<md$. Then $$L_k(1)\ge\frac{r+1}{2d^2}t_k(r)^2.$$ In particular if $r/d^2$ is bounded below and $L_k(r)$ tends to zero along a sequence of channels and cuts, the canonical exact purification at that cut on the entangled test is within trace norm $o(1)$ of a pure state of Schmidt rank at most $r$ across memory versus reference and system.

**Proposed proof**

Write $c=(r+1)/d^2$. Beyond its leading $r$ eigenvectors $R_i$ has eigenvalues at most $dS_i/(r+1)$ by its trace. On that spectral complement the clipped eigenvalues are at least $c\Delta_i/S_i$ times the original eigenvalues. The compression of the leading spectral part to $Q_A$ has rank at most $r$. The compressed remaining part has trace at least $mS_it_i(r)$ by the variational characterization of the largest $r$ eigenvalues. Thus the clipped mass on $u_A$ is at least $c\Delta_i t_i(r)$. The compressed free evolution is bistochastic on the reference and output test space. It cannot increase the sum of the largest $r$ eigenvalues. Indeed the adjoint takes a rank $r$ projection to an effect of trace $r$, and testing against such effects gives the same variational upper bound. The intervening subtracted success has total test mass $S_k-S_i$. Therefore $$S_it_i(r)\ge S_kt_k(r)-(S_k-S_i).$$ In particular $t_i(r)\ge(t_k(r)-1+S_i/S_k)_+$. Insert this lower bound into [[spectral_release]]. The resulting left endpoint sum on the partition with coordinates $1-S_i/S_k$ dominates the integral of the decreasing function $(t_k(r)-x)_+$ on $[0,1]$. The integral is $t_k(r)^2/2$. The Schmidt coefficients of a purification are the square roots of the eigenvalues of its reduced density. Normalized truncation has trace norm distance $2\sqrt{t_k(r)}$ from that purification. This conclusion concerns approximation of a state, without asserting implementability of an exact truncated stopping rule.

Uses spectral_release, private_refinement

## activation_eligibility

lemma

On initial $H$ or $F$ in [[rotating_model]] a classical detector can supply exact cumulative successful subchannels of mass at least $1-\rho^i-b_i$ at every time $i$. These successes can be withheld and thinned to any nondecreasing cumulative law below this bound. The two parts of $J_0$ admit the same conclusion.

**Proposed proof**

First consider an activation that used $W$, and count the time from its output. Write $a(X)=\operatorname{Tr}(\Psi W(X))$ on the corresponding input sector. Put $\delta=q(\ell-1)/d$. Let $J_1$ be the channel that applies the activation rule in every sector, including $D$ on $\Psi$. The balance computation in [[rotating_balance]] gives $J_1(\omega)=\omega+(\ell-1)(\Psi-\omega)/d$. The output of $W$ agrees with $q\omega$ outside $J_0$, and $J_1$ resets all of $J_0$. Hence $$J_1W=D_{(1-\delta)\omega+\delta\Psi}.$$ Until the first subsequent activation, the nonaccelerated portion waits at rate $\rho$. The only internal motion is the shift of a uniform $F$ component. Its activation at age $j\ge1$ supplies $$h\rho^{j-1}(D_{(1-\delta)\omega+\delta\Psi}-a(\cdot)\omega).$$ The accelerated portion supplies $\ell h s^{j-1}a(\cdot)\omega$. Keep the latter outputs in a classical pool and assign $h\rho^{j-1}a(\cdot)\omega$ to age $j$. This is feasible causally because $1-s^j\ge1-\rho^j$ at every age. All withheld portions remain the same subchannel by stationarity. Thus at each age there is a pooled preparation $h\rho^{j-1}D_{(1-\delta)\omega+\delta\Psi}$. Apply [[terminal_selection]] with its one step delay. At age $j\ge1$ the unavailable mass is at most $$\rho^{j-1}+\delta h\sum_{r=1}^{j-1}\rho^{r-1}s^{j-1-r}$$ $$ {}\le(1+q/d)\rho^{j-1}.$$ This counts even the unassigned accelerated pool as unavailable. At age zero the bound one suffices. The original activation includes the immediate success alternative $\chi D$. Since $(1-\chi)(1+q/d)\le\rho$, the unavailable mass after the original activation is at most $\rho^j$ for all $j\ge0$. Convolving with its geometric first activation gives the upper bound $\rho^i+b_i$ on unavailable mass. From $J_0$ the first active reset occurs at rate at least $h$. Finally, whenever newly available subchannels are scalar copies of $D$, unused portions remain such copies. At each step announce exactly the increment of the desired smaller cumulative law from the available pool. This implements all its deadlines simultaneously using only classical records.

Uses rotating_balance, terminal_selection, rotating_survivors

## balancing_survivor

lemma

For the preparation $\theta$ in [[rotating_model]] put $F_j=K^j\theta-(1-U_j)\omega$, where $U_j$ is defined in [[rotating_survivors]]. Then $$F_j=\rho^j\theta+c b_j[\omega+a_Y(\omega-V_0)]$$ $$ {}+(1+a_Y)v_j\omega+ca_Vu_j\omega-(a_Yv_j+ca_Vu_j)\Psi.$$ These operators are positive. On the complement of $\Psi$ one has $$0\preceq F_{j+1}-\rho F_j\preceq0.012h(\rho^j+cb_j)\omega.$$ Here and below inequalities restricted to a subspace mean compression to that subspace. Moreover $F_j(T)\ge0.72(\rho^j+cb_j)$, where parentheses denote sector mass. A classical detector starting with the purifiable preparation $\theta$ can attain $1-U_j$ at any isolated horizon $j$. It can also attain the entire law $1-U_j$ with one step of delay.

**Proposed proof**

The difference $\omega-u_Y$ evolves after $j$ steps to $\rho^j(\omega-u_Y)+cb_j(\omega-V_0)+v_j(\omega-\Psi)$. The difference $\omega-V_0$ evolves to $\rho^j(\omega-V_0)+u_j(\omega-\Psi)$. These identities follow from [[rotating_balance]] and [[rotating_survivors]]. Substitution gives the formula for $F_j$. Off $\Psi$ every term in the grouped expression is positive, since $1+a_Y-12.5a_Y>0$. On $\Psi$ use $du_j\le\rho^j/w$ and $dv_j\le cb_j/w$. The coefficients remaining on $\rho^j/d$ and $cb_j/d$ are at least $1-ca_V/w$ and $1-a_Y/w$, respectively, and both are positive. The assertion about $T$ follows directly from the positive coefficients there. For the difference on the complement of $\Psi$, the increments of $u_j,v_j$ relative to multiplication by $\rho$ are nonnegative by the geometric bounds in [[rotating_survivors]]. They are at most $h\bar e\rho^j$ and $h\bar e c b_j$. Thus the upper bound follows from $c=0.01$, $\bar e\le0.01$ and the displayed values of $a_Y,a_V$. The term $ch\rho^j[\omega+a_Y(\omega-V_0)]$ gives the remaining positive contribution.

For isolated attainment with $jh\le0.1$, select $(1-U_j)\omega$ immediately from the preparation. Its coefficient is at most $1-\rho^j\le jh$, and $\theta\succeq\omega/3$. Withhold this success until the observation. For $jh>0.1$ construct the required failure. Outside $\Psi$ retain first the paths with no activation, contributing $\rho^j\theta$ there. The additional required density is positive and at most $2cb_j\omega$ there. Paths whose last activation is a return from $T$ at step $r$ and which subsequently wait outside $\Psi$ contribute $$h(K^{r-1}\theta)(T)\rho^{j-r}\theta$$ on that complement. The $T$ population before the return is at least $0.72$ by the two difference formulas above. Summing these disjoint last returns supplies at least $0.24b_j\omega$. Each preparation can be resolved in a common eigenbasis of $\theta,V_0,u_Y,\Psi$ and the sector projections. The waiting shift preserves the uniform $F$ part. Thus the required additional density can be selected classically, recording the most recent return and rejecting its designation if a later activation occurs. On $\Psi$ use only the final idle label. Its available mass is $s(K^{j-1}\theta)(\Psi)$. The evolution formulas and the bounds on $u_i,v_i$ give $(K^{j-1}\theta)(\Psi)\ge0.99/d$, since $b_i\le1$. Also $s\ge0.999$ and $$F_j(\Psi)\le[(1+a_Y+ca_V)\rho^j+2cb_j]/d<0.96/d.$$ Here $\rho^j\le\exp(-0.1)$. These terminal selections are disjoint from the nonaccelerated selections. Their complement is the required replacement.

For the delayed realization, at the intended cut $j$ maintain a private pending partition with failure density $F_j$. Allow the decision whether the new output lies along $\Psi$ to be made from its input sector label at the following step. This measurement is part of the prescribed channel. At the next intended transition retain all nonaccelerated idle failures. They supply $\rho F_j$ off $\Psi$. From the returning $T$ activations select the extra nonaccelerated density $F_{j+1}-\rho F_j$. It fits because $hF_j(T)\theta\succeq0.24h(\rho^j+cb_j)\omega$. Resolve the returning preparations classically as before. Among the remaining outputs in $\Psi$ retain the fraction supplying $F_{j+1}(\Psi)$. It is available because $$KF_j=F_{j+1}+(U_j-U_{j+1})\omega.$$ The assignment in $\Psi$ can be completed at the next step by its sector label, including on a return whose alternative was previously unresolved. All nonaccelerated selections were specified by wait labels or by preparation outcomes and exclude $\Psi$. The aggregate free output and prescribed failure are block diagonal relative to $\Psi$ and its complement. Reading this sector in the next step gives the same linear continuation as applying the prescribed input measurement to the pending partition. The complementary pending success therefore evolves into $(U_j-U_{j+1})\omega$ at the next step. The same emission also supplies the labels needed to advance the retained failures. This inductively implements the delayed law from $F_0=\theta$, with no coherent storage.

Uses rotating_model, rotating_balance, rotating_survivors, causal_envelope

## stable_quadratic_peak

theorem

In [[finite_exchange_model]] use the normalized maximally entangled test on $A$. Let $G_i$ denote its surviving reference and system density for an arbitrary detector after tracing the detector. Put $$\epsilon_2=\|G_2-\alpha R\|_1,\qquad\epsilon_3=\|G_3-\alpha e u\otimes u_P\|_1.$$ If $\epsilon_2,\epsilon_3\le10^{-12}$, the probability on $u_A$ of retained dimension greater than $N/2$ at cut two exceeds $1/32$. In particular the worst case peak coherent dimension has order $d^2$ even among unital channels reaching equilibrium in four collisions with classical isolated optima and a fixed positive third success increment.

**Proposed proof**

Put $\epsilon=10^{-12}$. Refine the second survivors by [[private_refinement]] and project their reference and system coordinates onto the graph in $B$. The lost squared norm is at most $\epsilon$. Write $a_i$ for the projected masses and $GH_iG^*$ for their normalized graph densities. The ranks of $H_i$ are bounded by the actual memory dimensions, and $\sum_i a_i\ge\alpha-\epsilon$. The unprojected third success from the second survivors is the free continuation of $G_2$ minus $G_3$. Its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$ by trace norm contractivity. The projected successful $Q,P$ masses are each at most $(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$ by [[private_refinement]]. The projected failure has $Q$ amplitude at most $2\sqrt\epsilon$ and $P$ amplitude at most $\sqrt{\alpha e+\epsilon}+\sqrt\epsilon$. On each projected component the free terminal cross norm is $c_*a_i\delta(H_i)$, with $c_*=\sqrt{qwg}/2$. Apply the cross bound of [[private_refinement]] to both outcomes, giving $$c_*\sum_i a_i\delta(H_i)\le(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$$ $$ {}+2\sqrt\epsilon(\sqrt{\alpha e+\epsilon}+\sqrt\epsilon).$$ Here $c_*>0.005$, $w=1/1024$ and $\alpha=1/16$. The right side is less than $0.000054$. Hence the discrepancy sum is less than $0.18\alpha$. By [[exchange_graph]] every component of dimension at most $N/2$ costs discrepancy at least $1/2$ per unit mass. The projected mass of the higher dimension components therefore exceeds $\alpha-\epsilon-0.36\alpha>1/32$. The actual mass is at least the projected mass. The classical record probabilities agree on the entangled test and on $u_A$. The third success increment is $\alpha q=7/128$, independent of dimension. Since $N=d^2/8192^2$, the conclusion gives a quadratic lower order. The universal matching upper order is [[causal_envelope]]. No optimal leading constant is asserted. The errors are unnormalized errors of the surviving test, equivalently of the cumulative success freely evolved to each observation by stationarity. They imply no probability independent conditional accuracy statement at a rare successful outcome.

Uses finite_exchange_envelope, exchange_graph, private_refinement, causal_envelope

## rotating_envelope

theorem

For [[rotating_model]] the optimal coefficients are $$p_i=1-\rho^i-b_i-B_i-P_i.$$ The channel is mixing, is unital and has positive survival at every finite deadline. Every isolated deadline admits an optimal classical detector. There is also one classical exact detector with cumulative probabilities $p_{i-1}$ for $i\ge1$. Its mean stopping time is $T_*+1$. In particular $$0\le p_i-p_{i-1}\le2hS_{i-1}\quad(i\ge1).$$

**Proposed proof**

The upper bound is [[rotating_survivors]]. First give the isolated policy on $Y$. Before its first activation keep the transmitted input. If that activation occurs with $j$ steps remaining, use the replacement flag or the $V$ flag. From $V$ retain as failure the paths of $j$ waits, supplying $c\rho^j V$ on the activated input. Their average is unchanged by the shift. The additional required failure is $cu_jD_\Psi$. At $j=0$ it vanishes. At $j\ge1$ the first replacement alternative, left in equilibrium, supplies $(1-c)sD_\Psi/d$ from its terminal accelerated idle label. This dominates the required term because $cu_j\le c/(wd)$ and $(1-c)s\ge c/w$. All remaining paths succeed. The activation output freely evolved for $j$ steps is a sum of the displayed failure and a scalar copy of $D$ by [[rotating_survivors]]. This construction uses only flags, the clock count and a terminal label. On initial $S$ prepend its geometric first transmission. The resulting failure is exactly the one in [[rotating_survivors]]. On initial $T$ prepend its geometric first activation to the isolated policy of [[balancing_survivor]]. Its subsequent law is the one from $Y$. Thus the two prefixed laws coincide. Initial $Y$ alone has an earlier law, since prefixing an independent geometric wait delays it. The $H,F,J_0$ policies of [[activation_eligibility]] also dominate the target. Classical thinning at the observation makes all initial sector coefficients equal. The first input sector measurement removes the off diagonal input blocks, so equality of the coefficients on the sectors gives the prescribed subchannel on the full input and every reference.

For simultaneous classical attainment with one step of delay, on $Y$ take the initial replacement when available and read the $V$ flag otherwise. On the transmitted alternative read the common activation time from $H,F$. All waiting histories together preserve $V$. Its active output pooled over these sectors is the replacement with density $(1-\bar e)\omega+\bar e\Psi$ by [[rotating_balance]]. Use [[terminal_selection]] to implement the intended law with one step of delay. Delay the earlier replacement decisions by the same step. Prefixing the $S$ transmission gives the desired delayed law. The delayed policy of [[balancing_survivor]] prefixed by the first $T$ activation gives the same law. The remaining sectors admit thinning by [[activation_eligibility]], and the policy from $Y$ can likewise be thinned by retaining unused exact successes. This proves the common classical policy. The survivor formula is positive at all finite times because of $\rho^i$. All four terms tend to zero at fixed $m,h$, as follows from the displayed recursions and $s<\rho<1$. Mixing follows from [[causal_envelope]]. The mean formula follows by shifting the convergent tail sum. The relative increment estimate follows from [[rotating_survivors]] and $\ell P_i\le(1/(wd)+\bar e)B_i$.

Uses rotating_survivors, activation_eligibility, balancing_survivor, terminal_selection, causal_envelope

## late_rotating_masses

lemma

In [[rotating_model]] use the input first Choi matrix restricted to $S$, divided by $m$ rather than $2m$. Thus the tests on the reference summands $A,C$ each have trace one before evolution. Normalize all future masses by $B_k$ at a cut $k\ge2$. At fixed $m,h$ as $k\to\infty$, $$S_k/B_k\to1+1/(wd),\qquad(\rho^k+b_k)/B_k\to0,$$ $$h\sum_{i\ge k}B_i/B_k\to1,\qquad h\sum_{i\ge k}(\rho^i+b_i)/B_k\to0.$$ Also $\ell h\sum_{i\ge k}P_i/B_k=O(e)$ eventually. The upper constants in these eventual estimates are absolute. At every cut the exact survivor on this test is supported on the transmitted lines in $S,Y,H$, the space $C\otimes F$ and the terminal direction $\Psi$. The line in $H$ before its tag is proportional to $$\lvert\Phi_A\rangle+\lvert\Phi_C\rangle/\sqrt2,$$ where $\lvert\Phi_A\rangle,\lvert\Phi_C\rangle$ are normalized maximally entangled vectors into $A',C'$.

**Proposed proof**

The support assertions follow from [[rotating_survivors]] and [[rotating_envelope]]. Positivity implies the same support inclusion for every refinement. The first two transmitted lines are the identity transmission on $S$ and its tagged copy in $Y$. In the $H$ line, a component with reference $A$ mass $a$ has reference $C$ mass $a/2$ and $C$ marginal $aI_C/(2m)$ after tracing the output. For each fixed $j$, $B_{k+j}/B_k\to\rho^j$. The ratio is bounded for $k\ge2$ by $(1+j)^2\rho^j$ up to an absolute factor, which is summable at fixed $h$. Summing gives the first tail limit. The corresponding lower polynomial degrees give the zero limit for the other sum, either by differentiating the geometric series or by the same domination. For the past convolution defining $P_k/B_k$, the terms are bounded by the geometric series $h\bar e\rho^{-1}(s/\rho)^j$. The limit of that series is $1/(wd)$. The bound $P_i\le B_i/(wd)$ in [[rotating_survivors]] gives the asserted $O(e)$ tail estimate, since $1/(wd)+\bar e=O(e)$. These arguments take the late time limit at fixed channel parameters. They do not assert a common mixing time for the family.

Uses rotating_envelope, rotating_survivors, private_refinement

## first_release_accounting

lemma

Fix a sufficiently late $k$ in [[late_rotating_masses]]. In any simultaneously optimal exact detector mark the first live cut at or after $k$ of dimension at most $r$. Refine at marking as in [[private_refinement]]. Index marked refinements by $b$ and denote their normalized surviving descendants at age $j$ by $X_{b,j}$, using the mass convention of [[late_rotating_masses]]. Let $a_{b,j}$ be their reference $A$ mass in $H$, $M=\sum_b a_{b,0}$, and let $F_{b,j}$ be their $C\otimes F$ density after tracing the four dimensional tag. Let $D_{b,j}$ be their reference $C$ density in the terminal direction $\Psi$. There exist positive influx matrices $G_{b,j},N_{b,j}$ such that, with $\mathcal U=I_C\otimes U$, $$F_{b,j+1}\preceq\rho\mathcal U F_{b,j}\mathcal U^*+G_{b,j},$$ $$D_{b,j+1}\preceq sD_{b,j}+N_{b,j}.$$ Uniformly for $0<x\le1/4$ and late enough $k$ one has $$\sum_{b,j<2x/h}\operatorname{Tr}G_{b,j}=O(x+e),$$ $$\sum_b\operatorname{Tr}D_{b,0}+\sum_{b,j\ge0}\operatorname{Tr}N_{b,j}=O(e).$$ At every age $j$ one has $\sum_b\operatorname{Tr}X_{b,j}=O(1)$. For any numbers $0\le l_{b,j}\le1$, $$\sum_b l_{b,j}a_{b,j}\ge\rho^j\sum_b l_{b,j}a_{b,0}-O(m^{-2}).$$ The conditional probability of a marked cut on $u_A$ is at most $M+O(e)+o_k(1)$, where $o_k(1)$ tends to zero at fixed $m,h$. All constants are independent of the detector.

**Proposed proof**

The first marks are disjoint histories. Their descendants at a fixed age are still disjoint, even when their absolute times differ. Total initial surviving mass in the stated normalization is $2S_k/B_k=O(1)$. This proves the age bound. At any absolute time the sum over all marked descendants present at that time is dominated by the exact total survivor. Its sector densities are given by [[late_rotating_masses]]. Positive free continuation of a component dominates its next survivor by [[private_refinement]]. The $F$ wait gives the first direct term and all other free contributions to that block can be assigned to $G_{b,j}$. Their trace is at most $h\operatorname{Tr}X_{b,j}+\ell h\operatorname{Tr}(X_{b,j}|_\Psi)$, where the restriction takes the full reference. Summing the first term over the age interval costs $O(x+h)$ and the second over all ages costs $O(e)$ by [[late_rotating_masses]]. For $x<h$ the stated bound still follows from $h\le e$. This proves the first influx estimate.

For the terminal direction take the direct idle part with coefficient $s$ and include all other free contributions in $N_{b,j}$. The sum over histories at a fixed absolute time is bounded by using the full exact survivor in the positive influx functional. From the transmitted $H,F$ components together it is bounded by $2hB_i(\bar e+1/d)/B_k$. From $Y$ it is at most $2hb_i/(dB_k)$, and the activated terminal contribution is at most $2\ell hP_i/(dB_k)$. There is no direct arrival from $S$. Summing gives $O(e)$. The first marked terminal masses obey the same bound after adding the initial mass $2P_k/B_k$. To see this, follow only previously unmarked live histories. Their terminal mass at the next step is bounded by the previous terminal mass plus the positive influx, less the mass removed at new marks. Telescoping proves the assertion. The argument applies to each reference summand and to the full reference.

For the transmitted $H$ line project on $\lvert\Phi_A\rangle$ with all four tag coordinates. Its mass at the next age is at least $\rho a_{b,j}$ minus the success mass in that projection. All other free arrivals are positive. The aggregate projected success over all absolute times after $k$ is at most $4S_k/(mdB_k)$, since every public success is a scalar replacement. Iterating this inequality, multiplying by the terminal weights $l_{b,j}\le1$ and summing first marks gives the stated $O(m^{-2})$ loss. The same projection argument on the transmitted lines in $S,Y$ bounds their mass at first marks by their initial mass plus their total free influx. For $S$ the arrivals into the line from replacements have weight at most a constant times $1/(md)$ per unit of ordinary activated mass. All its other arrivals are direct waits. For $Y$ include also $h\sum_{i\ge k}\rho^i/B_k=o_k(1)$ from $S$. The $H,F$ activation outputs on $S,Y$ are proportional to the uniform density, so their line fractions have the same rank bound. The total ordinary activated mass is bounded by [[late_rotating_masses]]. This gives $O(m^{-2})+o_k(1)$ for the two transmitted lines at first marks. The $F$ block has no reference $A$ mass. Adding the $H$ line and the terminal bound, and dividing by $S_k/B_k\ge1$, gives the conditional probability estimate. The use of disjoint first marks can first be made at a finite terminal time. Increasing that time gives the assertions by nonnegative summation.

Uses late_rotating_masses, private_refinement, rotating_balance

## rotation_tests

lemma

Use [[first_release_accounting]] and assume $4r\le m^2/4$. For each marked component choose a projection $P_b$ on $C\otimes\mathbb C^m$ containing the range of $F_{b,0}$ and of rank at most $4r$. Write $z_j=U^{-j}v$, $\Pi_j=I_C\otimes z_jz_j^*$ and $$l_{b,j}=\operatorname{Tr}(\Pi_j(I-P_b))/m.$$ Identify projection onto $Q$ with its coordinate map into $\mathbb C^m$. On the reference $C$ and the terminal output define the row operator $$L_{b,j}=(I_C\otimes z_j^*)(I-P_b)$$ $$ {}\cdot(I_C\otimes U^{-j}Z^{-1})(I_C\otimes(Q-vp^*/t)).$$ Extend it by zero outside that output. Let $P_p=I_C\otimes p^*$ and let $Y_{b,j}$ be the actual success density at age $j+1$ from $X_{b,j}$, compressed to the reference $C$. For every $\sqrt e\le x\le1/4$ let $I_x$ be the integer ages satisfying $x\le hj<2x$. There are absolute constants $c_1,C_1>0$ such that $$-\sum_{b,j\in I_x}\operatorname{Re}\operatorname{Tr}(L_{b,j}Y_{b,j}P_p^*)$$ $$ {}\ge c_1x(M-C_1m^{-2})/d.$$ The bound is uniform for sufficiently large $m$ and sufficiently late $k$.

**Proposed proof**

At marking the column rank of the full state is at most $r$. Projecting on the $F$ block and tracing its four dimensional tag multiplies this bound by at most four. This proves existence of $P_b$. At each complete rotation $\sum_{j=0}^{m-1}\Pi_j=I$, so the mean of $l_{b,j}$ on a period is $1-\operatorname{rank}(P_b)/m^2\ge3/4$. The terminal row annihilates $\psi$, since $(Q-vp^*/t)(p+v/t)=0$. It also annihilates every other possible survivor sector. Consequently its cross trace on success equals its cross trace on free continuation. This equality is taken separately in every refined history, before dropping any selection information.

For the $C'$ contribution of the $H$ line, the reference marginal before activation is $a_{b,j}I_C/(2m)$ by [[late_rotating_masses]]. The terminal preparation row on $p+tv$ equals $-qv/(a_0t)$. Also $Z^{-1}v=v/\sqrt{2q}$. The resulting cross trace is exactly $$-\frac{h(1-\chi)q}{dt\sqrt{2q}}a_{b,j}l_{b,j}.$$ The nonreplacement $F$ output has no $p$ component. The remaining terminal filling space is annihilated by the row. For a replacement from a positive reference density $D'$ the cross trace is $$-\operatorname{Tr}((I-P_b)(D'\otimes z_jz_j^*))/(dt\sqrt{2q}),$$ up to its nonnegative weight. Thus it is real and nonpositive even for a nonuniform reference marginal. Idle terminal contributions vanish. The sector measurement eliminates cross terms of different incoming sectors in the free continuation. These computations prove the sign bound on each component.

On $I_x$, $\rho^j$ is bounded below by an absolute positive constant, since $hj<1/2$ and $h$ is small. The interval contains $x/h+O(1)$ integers. Omitting at most two incomplete rotation periods costs at most $2m$ terms, a vanishing fraction uniformly because $x\ge\sqrt e$ and $h\le m^{-5}$. Apply the weighted persistence estimate of [[first_release_accounting]] at each age, then use the period mean for every initial component. Multiplication by the activation coefficient proves the claimed estimate.

Uses first_release_accounting, late_rotating_masses, rotating_model

## rotation_influx_bound

lemma

With the notation and assumptions of [[rotation_tests]] one has the uniform squared row estimate $$\sum_{b,j\in I_x}\operatorname{Tr}(L_{b,j}Y_{b,j}L_{b,j}^*)\le C_2(x^2+e)/d$$ for an absolute constant $C_2$.

**Proposed proof**

Success is dominated by free continuation on every refined component. Replace it by that continuation in the positive row test. All constants below are absolute because $q,t$ are bounded away from zero and $\|Z^{-1}\|$ is bounded. For the $C'$ part the squared row of $p+tv$ costs at most $C/a_0^2$. Its preparation weight is $2a_0/d$, so the total over the interval is at most $Cx/(a_0d)$ by the age mass bound of [[first_release_accounting]]. Here $1/a_0=O(e)$. The idle terminal row vanishes.

For the nonreplacement $F$ contribution write $\widetilde F_{b,j}=\mathcal U^{-j}F_{b,j}\mathcal U^j$. Undoing $Z$ gives the upper bound $$\frac{2mh}{d}\operatorname{Tr}(\Pi_j(I-P_b)\widetilde F_{b,j}(I-P_b))$$ per age and component. By [[first_release_accounting]] the untwisted density is dominated by its initially transmitted part plus the sum of the positive untwisted influxes up to this age, with multipliers at most one. The initial part vanishes under $I-P_b$. On any interval of length at most $2x/h+1$ the sum of the $\Pi_j$ is bounded by $(2x/(mh)+3)I$, by grouping complete periods. Apply this bound to each earlier positive influx and sum. The result is at most $C(x+mh)(x+e)/d$. The same estimate holds for partial periods because the bound used the full projection sum of a period.

For clarity, uniform replacement of the output does not imply a uniform reference density in a marked history. For any positive reference matrix $D'$ the replacement row trace is bounded by $$\frac C d\operatorname{Tr}(\Pi_j(I-P_b)(D'\otimes I)(I-P_b)).$$ This follows by bounding the output operator $U^{-j}Z^{-1}(Q-vp^*/t)(Q-vp^*/t)^*Z^{-1}U^j$ by a constant times the identity. The sum of the displayed trace without $C/d$ over a complete period is at most $m\operatorname{Tr}D'$. A partial period obeys the same upper bound. For the $H$ and $Y$ transmitted lines the reference is scalar on $C$, so the pointwise row bound is $C\operatorname{Tr}(D')/d$. Their replacement contributions cost $O((x\chi+e)/d)$, using the vanishing late $Y$ tail in [[late_rotating_masses]] and taking $k$ sufficiently large. The $F$ replacement marginal is the partial trace of $\widetilde F_{b,j}$. Bound it by the initial marginal plus the positive influx marginals as above. Period summation gives a contribution at most $C\chi(x+mh)(1+x+e)/d$.

For the accelerated returns the marginal is $D_{b,j}$. Its initial mass and the sum of all its positive influx masses are $O(e)$ by [[first_release_accounting]]. A single influx matrix $D'$ contributes in later ages with factors at most $s^n$. On periods starting immediately after its arrival, the replacement trace sum with these factors is at most $$\frac{Cm\operatorname{Tr}D'}{d(1-s^m)}.$$ Multiplication by the rate $\ell h$ gives at most $C\operatorname{Tr}D'/d$, since $m\ell h\le1$ and $1-(1-\ell h)^m\ge m\ell h/2$. This controls the entire accelerated contribution by $O(e/d)$ even for a concentrated returning reference marginal. All remaining free terms either have no terminal row or have already been included. Finally $mh\le e$, $\chi\le e$ and $x\ge\sqrt e$ give the asserted bound. The estimates used positive sums over ages and the actual emitted sector dynamics. They do not require the detector to distinguish the emitted alternatives.

Uses rotation_tests, first_release_accounting, late_rotating_masses

## unital_lifetime

theorem

For the channels in [[rotating_model]] take the tested input $A\subset S$, so $m=d/100$. Let $r=\lfloor m^2/16\rfloor=\lfloor d^2/160000\rfloor$. Uniformly for $0<h\le m^{-5}$, $$\limsup_{k\to\infty}L_k(r)\le\frac C{\sqrt{\log m}}$$ for an absolute constant $C$. Thus a mixing unital family with classical isolated optima can require coherent dimension greater than a fixed positive multiple of $d^2$ at every live cut from a late observation until certification, with conditional probability tending to one. All dilation outputs are accessible. A classical detector attains the full optimal distribution delayed by one step.

**Proposed proof**

Fix a detector and use the first marks in [[first_release_accounting]]. For a dyadic interval of ages as in [[rotation_tests]], Hilbert–Schmidt Cauchy–Schwarz applied to $L_{b,j}Y_{b,j}^{1/2}$ and $P_pY_{b,j}^{1/2}$ gives $$c_1^2x^2(M-C_1m^{-2})_+^2/d^2$$ $$ {}\le \frac{C_2(x^2+e)}d\sum_{b,j\in I_x}\operatorname{Tr}(P_pY_{b,j}P_p^*).$$ Here [[rotation_influx_bound]] supplies the first squared norm. Since $x^2\ge e$, each such interval uses successful $p$ mass at least $c_2(M-C_1m^{-2})_+^2/d$ for an absolute $c_2>0$. Take $x=2^j\sqrt e$ as long as $x\le1/4$, using a separate integer index for the dyadic intervals. These half open intervals are disjoint and their number is bounded below by a positive constant times $\log m$ for sufficiently large $m$. A successful first marked history contributes to only one age and interval. The sum over all absolute times of the successful $p$ mass on reference $C$, under the normalization of [[late_rotating_masses]], is at most $S_k/(dB_k)$. This is $O(1/d)$ for all sufficiently late $k$. Consequently $$M\le C_1m^{-2}+C_3/\sqrt{\log m}.$$ The probability bound of [[first_release_accounting]] proves the assertion after taking the supremum over detectors and the late time limit. The estimates are uniform in $h$ once the starting cut is sufficiently late for its particular channel. The number of cuts needed to reach this regime can depend on $h,m$. All sums over first marks and ages can be truncated before applying the bounds and then increased by monotone convergence. No assumption of a common classical refinement of the physical alternatives occurs in the argument. The isolated policies, mixing, uniform equilibrium and delayed policy follow from [[rotating_envelope]]. Together with [[causal_envelope]] this proves the matching quadratic order of the necessary peak dimension and the stated lifetime conclusion.

Uses rotation_tests, rotation_influx_bound, first_release_accounting, rotating_envelope, causal_envelope

## timing_sensitivity

corollary

For the family in [[unital_lifetime]] there is a classical detector whose successful state is exactly reset at every public time and whose cumulative deficit at every cut $i\ge1$ is at most $2hS_{i-1}$. On the entangled input supported on $A$ the reduced density of the canonical optimal survivor has rank at most $m+7$ at every cut. Consequently compulsory quadratic dimension in this family cannot be inferred from a quadratic Schmidt rank of that individual test state.

**Proposed proof**

The delayed policy of [[rotating_envelope]] has deficit $p_i-p_{i-1}$ and the claimed estimate. Its public subchannels are exact scalar replacements, so it incurs no conditional reference error. Restricted to the reference $A$, the four terms of the survivor in [[rotating_survivors]] have respective ranks at most $1,2,4,m$. The first three are transmitted maximally entangled lines with their tags. The fourth is uniform on the reference and pure on the system. Their supports are orthogonal. This proves the rank bound and explains why the complete input requirement matters. An optimal detector must preserve the coherent continuation common to $A$ and $C$. The single tested marginal alone does not encode that constraint.

Uses unital_lifetime, rotating_survivors, rotating_envelope
