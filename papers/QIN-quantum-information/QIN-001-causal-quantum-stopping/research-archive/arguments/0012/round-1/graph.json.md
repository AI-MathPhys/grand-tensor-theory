# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a complex Hilbert space of dimension $d\ge2$. Let $\omega$ be a faithful stationary density and put $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives the entire emission. Its initial memory is independent of the system and every reference. It acts only on its memory and emissions and never feeds back into the system. Classical records, private randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut counts toward the coherent dimension. Only the first success time $\tau$ is public. Exact stopping requires the subchannel of $\tau=i$ to equal $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use input first unnormalized Choi matrices $$J(L)=\sum_{i,j}\lvert i\rangle\langle j\rvert\otimes L(\lvert i\rangle\langle j\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0:J(K^i)\succeq pB_\omega\}.$$ Write $S_i=1-p_i$, $\Delta_i=p_{i+1}-p_i$, $\mathcal R_i=K^i-p_iD$ and $R_i=J(\mathcal R_i)$. Isolated optimality permits a different detector at each deadline. Simultaneous optimality requires one detector attaining cumulative probability $p_i$ at every deadline. The norms $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ denote the operator, trace and Hilbert–Schmidt norms. The diamond norm is the supremum of the induced trace norm after tensoring with an identity on a finite reference of arbitrary dimension. An asterisk denotes adjoint. Every operator at a fixed cut acts on finite dimensional spaces. Inverses on singular supports are taken on their ranges. Preparation rules on densities extend linearly by input trace. Write $D_f$ for replacement by $f$, $u_E$ for the uniform density on a space $E$, and $D_f^E(X)=\operatorname{Tr}(P_EX)f$ for replacement restricted to an input projection $P_E$. Write $D^E=D_\omega^E$. Sums over classical records include integrals.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at deadline $i$. One causal detector attains all these bounds with coherent dimension at most $d^2-1$. The least extended mean stopping time is $$T_*=\sum_{i\ge0}S_i.$$ Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i$ is positive. In that case $T_*<\infty$.

**Proposed proof**

Extend earlier successful subchannels to the observation by free evolution. Since $KD=D$, their sum is the cumulative success probability times $D$. Forgetting all outcomes gives $K^i$. Complete positivity of the difference proves the upper bound by the Choi criterion [@choi]. In finite dimensions this criterion follows by factoring a positive Choi matrix into vectorized Kraus columns. Rank gives $p_0=0$. Applying $\mathrm{id}\otimes K$ gives monotonicity and $$(\mathrm{id}\otimes K)R_i=\Delta_iB_\omega+R_{i+1}.$$ Retain a purification of the failed subchannel. After the next emission write its Kraus column matrix as $F$ and concatenate factors of the two terms on the right as $G$. Then $FF^*=GG^*$. Write $F=\sum_j\sqrt{a_j}u_jv_j^*$ and $G=\sum_j\sqrt{a_j}u_jw_j^*$ using the same positive eigenvalues and left eigenvectors. On the occupied purifying support send the coordinatewise conjugates of $v_j$ to those of $w_j$. Add unused output coordinates if necessary and complete orthonormal bases to extend this map to an isometry on the whole incoming memory and emission. Measuring the two output blocks releases success or keeps a purification of the new failure. Unused coordinates have probability zero. This implements any positive decomposition of a purified subchannel, including with a nonminimal dilation and a reference entangled input. A zero residual ends the recursion. Faithfulness and maximality make every nonzero $R_i$ singular, proving the dimension bound.

Nonnegative summation of survival indicators proves the mean formula. If $p_i\to1$, each nonzero residual divided by $S_i$ is the Choi matrix of a channel and has trace $d$. Thus $K^i\to D$. Conversely $$S_i\le\|B_\omega^{-1}\|\,\|J(K^i-D)\|.$$ If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ preserves $\omega$, so $LD=DL=D$. Iteration gives $S_{nj}\le(1-p_j)^n$. Monotonicity proves summability. The case $p_j=1$ is immediate. This is the purification argument inherited from the supplied notes.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient in [[reset_model]] can be strictly smaller than the largest coefficient obtained by optimizing the replacement state.

**Proposed proof**

Measure a two dimensional input in the defining basis and prepare the classical distribution given by the corresponding row of a transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. Its stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing any dominated replacement preserves domination and its coefficient. The largest classical mass dominated by both rows is the sum of their componentwise minima, equal to $1/2$. Normalizing those minima attains this value. This distinction matters in comparisons with [@doeblin] and [@exclusion].

Uses reset_model

## rotating_model

definition

Fix an integer $m\ge10^4$, put $d=100m$ and $\omega=I/d$, and choose $0<h\le m^{-5}$. Use orthogonal sectors $S,Y,H,F,J_0,T$ of dimensions $(2,4,8,4,10,72)m$. Write $S=A\oplus C$ with both summands of dimension $m$. Identify $Y=S\otimes\mathbb C^2$, $H=(A'\oplus C')\otimes\mathbb C^4$ and $F=\mathbb C^m\otimes\mathbb C^4$, where $A',C'$ are copies of $A,C$. Put $$c=1/100,\quad\chi=1/m,\quad e=m^{-1/2},\quad q=1-e,$$ $$\bar e=(1-\chi)e,\quad w=12/100,\quad\ell=1+wd\bar e,$$ $$\rho=1-h,\qquad s=1-\ell h,\qquad a=1/(wd).$$ Let $U$ be the cyclic shift on a fixed orthonormal basis of $\mathbb C^m$ and let $v$ be its first basis vector. Inside $J_0$ choose a unit vector $p$ and an orthogonal $m$ dimensional space $Q$ identified with $\mathbb C^m$. Set $$a_0=(ed+q)/2,\qquad t=\sqrt{1-q/a_0},$$ $$Z=\sqrt{q(I_Q+vv^*)},\qquad \psi=\frac{p+v/t}{\|p+v/t\|},\qquad\Psi=\psi\psi^*.$$ Write $\sigma=q\omega+e\Psi$. Let $V$ send $S$ to $H\oplus F$ by the coherent transmission $I_A\oplus I_C/\sqrt2$ into $A'\oplus C'$ with a uniform four dimensional tag, together with replacement of half the input mass in $C$ by $u_F$. Put $V_0=V(u_S)$.

Define $W$ on $H$ by discarding its tag, measuring $A',C'$ and preparing $\sigma$ on $A'$. On $C'$ prepare the block $2a_0(p+tv)(p+tv)^*/d$ in $\mathbb Cp\oplus Q$. Define $W$ on $F$ by tracing its tag and placing $2mZXZ/d$ in $Q$ for the resulting density $X$. On both $C'$ and $F$ place $q\omega$ restricted to the complement of $J_0$ and put the remaining trace uniformly on the orthogonal complement of $\mathbb Cp\oplus Q$ inside $J_0$. All unmentioned cross blocks vanish.

The channel $K$ first measures the sectors $S,Y,H,F,\mathbb C\psi$, the orthogonal complement of $\mathbb C\psi$ inside $J_0$, and $T$. Except on $\mathbb C\psi$ it waits with probability $\rho$ and otherwise activates. A wait is the identity except on $F$, where it applies $U$ to the first factor. On $\mathbb C\psi$ the wait probability is $s$. At activation $S$ transmits to $Y$ with a uniform tag, $Y$ discards its tag and applies $(1-c)D+cV$, and $H,F$ apply $\chi D+(1-\chi)W$. Both parts of $J_0$ activate by $D$. The sector $T$ activates by $D_\theta$, where $$\theta=\omega+a_Y(\omega-u_Y)+ca_V(\omega-V_0),$$ $$a_Y=1/36,\qquad a_V=1/18.$$ Every sector label, alternative label, preparation partner and discarded tag is emitted. The detector has complete access to a fresh isometric dilation of these rules.

Uses reset_model

## exchange_graph

lemma

For a separate finite collision model let $m\ge16$, $u=I_m/m$, $N=m^2$ and $B=\mathbb C^2\otimes\mathbb C^m$. Identify the reference and the second factor of $B$ with $\mathbb C^m$. Let $S$ exchange these two factors and define $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2,$$ with the bit on the output. There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$. For a positive matrix $H$ on the graph domain let $D_H$ be the mean of its two partial traces and put $$\delta(H)=\|(\mathrm{id}\otimes(E-T))(GHG^*)\|_1.$$ Then $$\|H-I\operatorname{Tr}(H)/N\|_1\le2\delta(H).$$ In particular $\operatorname{rank}H\le r$ implies $\delta(H)\ge(1-r/N)\operatorname{Tr}(H)$.

**Proposed proof**

The two diagonal bit blocks of $R$ are $I/(2N)$, so its reference marginal is $u$ and the Choi criterion gives the channel assertion. Dephasing gives $u\otimes u_B$. Taking the reference trace of the cross block gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates. The reference marginal of $GHG^*$ is $D_H$. Directly $$2\delta(H)=\|H-D_H\otimes u\|_1+\|SHS-D_H\otimes u\|_1.$$ Tracing the first factor in each difference and averaging gives $\|D_H-u\operatorname{Tr}(H)\|_1\le\delta(H)$. At least one original difference has norm at most $\delta(H)$. Undoing the exchange when necessary and applying the triangle inequality proves the first inequality. Testing the traceless difference on the kernel of $H$ proves the rank inequality, since the expectation of a traceless Hermitian matrix on any projection is bounded by half its trace norm.

Uses reset_model

## private_refinement

lemma

Fix a maximally entangled test input on a reference and an input subspace in [[reset_model]]. At a cut the surviving reference and system density admits a decomposition $\sum_j X_jX_j^*$ into column matrices whose widths are at most the actual retained dimensions on their private histories. A component has mass $\|X_j\|_2^2$. Every future outcome is a positive summand of its free continuation. Mathematical refinements can be propagated through the original detector without increasing physical memory. Conversely every finite ensemble decomposition of a purified survivor is realizable with retained dimension equal to the rank of the selected component. For a positive block matrix with diagonal blocks $A,B$ and cross block $C$, $$\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B)}.$$ For pure components projected with total squared loss $v$, the square roots of the total probabilities of any continuation event before and after projection differ by at most $\sqrt v$.

**Proposed proof**

Condition on the classical record and resolve the joint reference, system and memory density into subnormalized pure vectors. Writing memory coordinates as columns gives the asserted factors without adding quantum coordinates. The future detector is an instrument on memory and subsequent emissions. Forgetting its outcomes gives free continuation of each component. Linearity permits propagation of the mathematical refinement through the unchanged instrument. The converse follows by applying the occupied support isometry of [[causal_envelope]] to the concatenated factors. To prove the cross inequality, factor the positive matrix into row blocks $F,G$ of one column matrix. Then $C=FG^*$, and trace norm duality and Hilbert–Schmidt Cauchy–Schwarz give the result. Scalar Cauchy–Schwarz gives the same estimate for sums of cross norms in terms of total diagonal masses. Stack the pure vectors in orthogonal summands. A continuation event acts by a contraction on this stack by dilation of the instrument followed by an event projection. The reverse triangle inequality proves the probability estimate. Conditional matrix densities with respect to the classical record measure give the integral versions.

Uses reset_model, causal_envelope

## release_probability

definition

Suppose $K$ is mixing and unital, $\omega=I/d$ and $S_i>0$ at every finite cut. Let $A$ be an input subspace of dimension $m$. For a detector let $\mathcal G_i$ be its surviving operation after cut $i$, with $\mathcal G_0=\mathrm{id}$, and let $r_i$ be its actual coherent dimension on the private history. For $0\le\epsilon<1$ call a detector admissible at tolerance $\epsilon$ if $$\|\mathcal G_i-\mathcal R_i\|_\diamond\le\epsilon S_i$$ at every cut. This definition allows imperfect successful subchannels. Define $$L_k^\epsilon(r)=\sup\Pr_{u_A}\{\exists i\ge k:i<\tau,\ r_i\le r\mid\tau>k\},$$ with supremum over these detectors. Write $L_k=L_k^0$. A release occurs only on a live history. A permanent reduction from cut $k$ means $r_i\le r$ at every live cut $i\ge k$. The conditional error of a successful subchannel $H_i$ of input independent probability $q_i>0$ is $\|H_i/q_i-D\|_\diamond$. These two error conventions concern different operations.

Uses reset_model, causal_envelope

## rotating_balance

lemma

The rules in [[rotating_model]] define a channel preserving $\omega=I/d$. One has $\theta\succeq\omega/3$, $V_0\preceq12.5\omega$ and $$WV=D_\sigma,\qquad W(u_{H\oplus F})=\sigma.$$ The first composition includes the measurement of $H,F$. In particular $$KV=\rho V+hD_{(1-\bar e)\omega+\bar e\Psi}.$$

**Proposed proof**

The coherent transmission has squared input effect $I_A\oplus I_C/2$. The additional replacement supplies the missing $C$ effect. The specified $C'$ block has trace $2e$, since $a_0(1-t^2)=q$. The $F$ block has trace at most $4mq/d$. Adding the outside trace $0.9q$ in either case leaves nonnegative unused trace. On $F$ the unused trace is a positive linear functional, so its replacement is completely positive.

The equal mixture of the $C'$ preparation and $W(u_F)$ has on $\mathbb Cp\oplus Q$ the block $$[a_0(p+tv)(p+tv)^*+q(I_Q+vv^*)]/d.$$ After subtracting $qI/d$ on this space the diagonal coefficients on $p,v$ are $a_0t^2/d,a_0/d$ and the cross coefficient is $a_0t/d$. This positive rank one matrix has trace $e$ and range $\mathbb C\psi$. Equality of the outside densities and total trace gives the mixture $\sigma$. The weights of the $C'$ and $F$ components agree after $V$ on a $C$ input and on the uniform $H\oplus F$ input. On $A'$ the output is already $\sigma$. The input measurement at activation removes the remaining coherences. The $F$ wait preserves its uniform density, proving the formula for $KV$.

The largest eigenvalue of $V_0$ relative to $\omega$ is $12.5$ on $A'$. The uniform density of $Y$ has relative density $25$ there. The subtraction supports in $\theta$ are disjoint. Thus $\theta\succeq(1-24/36)\omega$ and its trace is one. If every sector activated at rate $h$, the deviation of the stationary average divided by $h$ would be $$0.02(u_Y-\omega)+0.04c(V_0-\omega)$$ $$ {}+w\bar e(\Psi-\omega)+0.72(\theta-\omega).$$ The first two terms cancel the last one. Acceleration of the single direction $\psi$ adds $(\ell-1)(\omega-\Psi)/d$, canceling the remaining deviation. This verifies the balance with the specified holding rates.

Uses rotating_model

## finite_exchange_model

definition

Use [[exchange_graph]] with a separate system of dimension $d=8192m$ and uniform equilibrium $\omega$. The sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$, respectively. Put $$x=1/8192,\quad y=2x,\quad j=12x,\quad w=8x,$$ $$t_0=1-33x,\quad\alpha=1/16,\quad\lambda=1-\alpha,$$ $$q=7/8,\quad e=1-q,\quad g=e+qw,$$ and $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z=(E-T)/2$, appending a uniform four dimensional tag to obtain $C_4,Z_4$. Define $L(a,b,\varepsilon)$ by diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$, for $a,b>0$ and $\varepsilon\in\{-1,1\}$. Set $$W(\rho)=q\omega_0+L(qw,g,1)(\rho),$$ $$W_X(\rho)=L(9/16,7/16,-1)(\operatorname{Tr}_{\mathrm{tag}}\rho).$$ Measure the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda D+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ given by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. Use a complete fresh isometric dilation.

Uses reset_model, exchange_graph

## spectral_release

theorem

Under [[release_probability]] put $Q_A=P_A^T\otimes I$ and $W_A=Q_A/m$. One simultaneously optimal detector satisfies, for every $k$, $$S_kL_k(1)\ge\sum_{i\ge k}\operatorname{Tr}(W_A Z_i),$$ where $Z_i=\min(R_i,\Delta_i I/d)$ is defined by spectral calculus. For $1\le r<md$ one has $$L_k(r)\ge\frac{(r+1-d(d-m))_+}{md}.$$ If $Q_A$ reduces every $R_i$ for $i\ge k$, then $$L_k(r)\ge\frac{r+1}{md}.$$ Here $x_+=\max(x,0)$.

**Proposed proof**

Unitality gives $(\mathrm{id}\otimes K)Z_i\preceq\Delta_i I/d$. Resolve $Z_i$ into pure components with classical descriptions and accept all of them at the next step. The complementary purification supplies the remaining increment and the entire next residual, since its free continuation is $$R_{i+1}+\Delta_i I/d-(\mathrm{id}\otimes K)Z_i.$$ Apply [[causal_envelope]] repeatedly. The released histories succeed at the next step, so releases at different cuts are disjoint. This proves the first inequality.

If $R_i-Z_i$ has rank at most $r$, every remaining live history at this cut can release. Otherwise the spectral projection above $\Delta_i/d$ has rank at least $r+1$. Its trace against $Q_A$ is at least $r+1-d(d-m)$, by the dimension of the orthogonal complement of $Q_A$. The released probability is consequently at least $\Delta_i(r+1-d(d-m))_+/(md)$. Sum until the first low rank remainder, where all remaining survival qualifies, or sum indefinitely using $\sum_{i\ge k}\Delta_i=S_k$. For a reducing subspace one can purify the two input blocks separately and clip the $A$ block alone. Its projection above threshold has trace at least $r+1$ against $Q_A$ whenever its remainder has rank greater than $r$. Free dynamics preserves the input blocks. Repeating the construction proves the stronger inequality.

Uses release_probability, causal_envelope, private_refinement

## rotating_survivors

lemma

In [[rotating_model]] define $b_i=ih\rho^{i-1}$ for $i\ge1$, $b_0=0$, and $B_i=c\binom{i}{2}h^2\rho^{i-2}$ for $i\ge2$, with $B_0=B_1=0$. Define $u_i,v_i,P_i$ by zero initial values and $$u_{i+1}=su_i+h\bar e\rho^i,$$ $$v_{i+1}=sv_i+h\bar e c b_i,\qquad P_{i+1}=sP_i+h\bar e B_i.$$ Put $U_i=\rho^i+cb_i+v_i$ and $S_i'=\rho^i+b_i+B_i+P_i$. On initial $S$ the free channel at time $i$ is the sum of $(1-S_i')D$ and the positive operation $$\rho^i\mathrm{id}_S+b_i E_Y+B_i V+P_iD_\Psi,$$ where $E_Y$ appends the uniform tag to the transmitted input. On $u_Y$ the analogous residual density is $\rho^iu_Y+cb_iV_0+v_i\Psi$, with replacement coefficient $1-U_i$. The same replacement coefficient is available on arbitrary $Y$ inputs. The bounds $$u_i\le a\rho^i,\qquad v_i\le acb_i,\qquad P_i\le aB_i$$ hold, and all three sequences are nonnegative. Furthermore $$S_i'-S_{i+1}'=h(1-c)b_i+h(1-\bar e)B_i+\ell hP_i.$$ In particular $p_i\le1-S_i'$.

**Proposed proof**

At time zero the identity expression is exact. The first activation from $S$ produces $E_Y$. Its next activation produces replacement or the transmitted channel $V$. By [[rotating_balance]] the latter is preserved in a wait and its activation produces the common replacement with excess $\bar e\Psi$. The terminal direction survives at rate $s$. Stationarity preserves every accumulated copy of $D$. These observations prove the formulas by induction using $b_{i+1}=\rho b_i+h\rho^i$ and $B_{i+1}=\rho B_i+chb_i$. Starting at $Y$ removes the first transition. Its tag is discarded on activation.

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

In [[rotating_model]] let $1\le n\le m$ and choose uniformly a subset of $n$ Fourier eigenvectors of $U$, with projection $P$. Set $$T_P=mP/n,\quad g=(T_P-I)v,\quad G=m/n-1,$$ $$\Pi=I_Q-vv^*,\quad\lambda=(1-\chi)q,$$ $$b=\sqrt2\lambda/\sqrt{1+t^2},\qquad z=hb/(\rho da).$$ There is a finite ensemble of completely positive maps $X$ supported on input $S$ with Choi rank at most $4+n\lceil m/4\rceil+2m$ such that $$KX\succeq\rho X$$ in completely positive order. Put $u_0=az^2G$, $\eta=du_0/(m-1)$, $\xi=\Pi/(m-1)$ and $\mathcal Y=V+aD_\Psi^S$, extending $V$ by zero off $S$. The ensemble satisfies $$\mathbb E X=\mathcal Y+u_0D_\xi^C,$$ $$K\mathcal Y-\rho\mathcal Y=h(1+a)D^S.$$ One can instead use the uncompressed uniform tag in each branch, with rank at most $4+4mn+2m$. For either version the same statements hold with $b=z=0$ and $\eta=0$ whenever $G\le e$.

**Proposed proof**

In the Fourier basis $v$ has constant coordinate modulus $1/\sqrt m$. Choose the phases of the basis so its coordinates are equal. Then $v^*T_Pv=1$, $g\perp v$, $\|g\|^2=G$, $\mathbb E T_P=I$ and $\mathbb E g=0$. Permutation invariance of the chosen coordinates makes $\mathbb E gg^*$ scalar on $v^\perp$ and zero on $v$. Its trace is $G$, giving $$\mathbb E gg^*=G\Pi/(m-1).$$

Keep the coherent $H$ transmission of $V$. In the $F$ part divide an orthonormal basis of input $C$ into groups of at most four coordinates. For each group $J$ let $R_J$ be an isometry from its span into the four dimensional tag, extended by zero on its orthogonal complement. Independently of $P$ choose a common tag unitary $W_0$ uniformly from the products of the cyclic shift and phase in dimension four. For the $F$ alternative use the operation $$X_F(L)=\frac{T_P}{2m}\otimes\sum_J W_0R_J L R_J^*W_0^*$$ on input $C$. Tracing the tag gives $T_P\operatorname{Tr}(L)/(2m)$. Averaging the shift and phase first removes off diagonal entries and then equalizes the diagonal, so the mean conditional on $P$ is $T_P\otimes u_4$ times $\operatorname{Tr}(L)/(2m)$. There are at most $n\lceil m/4\rceil$ Kraus columns. The wait on $F$ preserves this operation because $UT_P=T_PU$. The alternative with uniform tag in each branch uses the same traced density and at most $4mn$ columns.

Add terminal preparations $a\Psi$ on input $A$ and $a(\psi+zg)(\psi+zg)^*$ on input $C$, each multiplied by the corresponding input trace. Together these add at most $2m$ Kraus columns. The coherent $H$ part has four. Averaging gives the asserted mean by the covariance calculation. The formula for $K\mathcal Y$ follows from [[rotating_balance]], $K\Psi=s\Psi+\ell h\omega$ and $a(\ell-1)=\bar e$.

To check positivity in every branch, the sector measurement removes the cross term between $\psi$ and $g$. The change of the $F$ filling trace vanishes since $\operatorname{Tr}(Z^2(T_P-I))=0$. The wait preserves the transmitted $H,F$ parts. Subtracting $\rho X$ leaves preparations on the two input blocks. The $A$ density is $h(1+a)\omega$. The $C$ density multiplied by $d/h$ is $$ (1+a+u_0)I+(1-\chi)Z(T_P-I)Z$$ $$ {}-b(\psi g^*+g\psi^*).$$ The last coefficient is $b=\rho daz/h$. The diagonal $\Psi$ term cancels by $a(\ell-1)=\bar e$. The residual $gg^*$ preparation evolves at the ordinary rate, supplying its activation trace $u_0$.

Put $y=\sqrt2\lambda v-b\psi$ and $c_0=1+a+u_0$. The displayed matrix equals $$c_0I+\lambda\Pi(T_P-I)\Pi+yg^*+gy^*.$$ Here $\Pi y=0$. Positivity of $T_P$ and $v^*T_Pv=1$ give $\Pi T_P\Pi\succeq gg^*$ by completing the square on the $v$ coordinate. Also $$\|y\|^2=2\lambda^2t^2/(1+t^2)\le\lambda^2.$$ Completing the square with $\lambda gg^*+yg^*+gy^*$ bounds the matrix below by $c_0I-\lambda\Pi-yy^*/\lambda\succeq0$. This proves the branchwise positive split.

For $b=z=0$ use the Schur complement of the $c_0I$ block on the orthogonal complement of $\Pi$. The remaining block dominates $$(c_0-\lambda)\Pi+(\lambda-2\lambda^2/c_0)gg^*.$$ Now $c_0=1+a$, $c_0-\lambda\ge e$ and $\lambda-2\lambda^2/c_0\ge-1$. The bound $G\le e$ suffices. All order statements concern Choi matrices of the indicated maps. The individual maps become physical subchannels when multiplied by the ensemble weights and the survivor coefficients used below.

Uses rotating_model, rotating_balance, reset_model

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients through four collisions are $0,0,\lambda,\lambda+\alpha q,1$. Every isolated deadline admits a classical optimal detector. One simultaneously optimal detector has peak dimension $N$.

**Proposed proof**

Attach sector vectors $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map with trace multiplier $a+b$. The channel rules are trace preserving. By [[exchange_graph]], $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The equation for $\theta_0$ cancels all stationary deviations. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded respectively by $1/2,3\alpha/2,27/32,e/4+21/32$. Their supports are disjoint by sector. Thus $t_0\theta_0\succeq0.15\omega$ and the balance defines a density.

After $W$ or $W_X$ one further collision gives replacement on every input, since it removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ in dimension $N$. At three split its free output into $qD$ and replacement by $eu_P$ using [[causal_envelope]]. All remaining survivors reset at four. Output $Q$ on the initial $A$ test witnesses maximality of the candidate coefficients at the first three positive deadlines.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are already replaced at one. These schedules admit thinning to the stated probabilities. On $T_0$ put $F_i=K^{i-1}\theta_0-p_i'\omega$ for the candidate coefficients $p_i'$. Applying the sector rules gives $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ Using $xs_0\preceq3\omega/4$, $xu_P\preceq\omega/8$ and disjoint supports gives $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. The returning populations satisfy $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$. Consequently the first returning preparation can supply $F_2$ and the next can supply $F_3$. Each selection is a measurement on the preparation partner, with effect the transpose of the desired density conjugated by the inverse square root of the available density. The block diagonal preparations permit recording the returning sector. Accept the complementary mass at each step. These rules prove domination on all input sectors and the fourth collision identity.

For isolated classical attainment only the third collision on $A$ needs a different construction. Choose a uniform vector $v$ in an orthonormal basis of the graph range. In $X$ take the same vector with an independent uniform tag basis vector and an independent random sign on its second bit coordinate, denoting it by $v_X$. Its averaged density is $u\otimes u_X$ because the sign dephases $R$. Both $E$ and $T$ after tracing the tag give identical operators on $v_Xv_X^*$ and $vv^*$. Put $\kappa=16\alpha\sqrt{qwg}/\sqrt{63}$. The specified constants satisfy $\kappa\le\lambda j$, as follows by squaring. At two use the ensemble of subnormalized vectors $\sqrt\alpha v\pm\sqrt\kappa v_X$ with equiprobable signs. Its mean is $\alpha R+\kappa u\otimes u_X$. Complete the remaining replacement by a pure ensemble with its sector recorded. The second emission purifies the required Choi state after the independent first tag has been measured. Thus [[causal_envelope]] realizes this ensemble with only its classical description retained.

At three the two terminal cross blocks cancel because $\kappa\sqrt{63}/16=\alpha\sqrt{qwg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select this failure using the current purifying emission. All unpaired components succeed. The averaged failure is $\alpha e u\otimes u_P$, as required. The other isolated deadlines use the replacement flag or certain success. No reset condition was imposed on the individual private histories.

Uses finite_exchange_model, exchange_graph, causal_envelope, private_refinement

## slow_mode_release

theorem

Under [[release_probability]] suppose $m\ge\gamma d$ with $0<\gamma\le1$. On traceless complex matrices let $g$ count the Jordan blocks of largest size among eigenvalues of $K$ of largest modulus. Then $$\liminf_{k\to\infty}L_k(1)\ge\frac{\gamma}{\gamma+g}.$$ The limit is taken separately for each channel.

**Proposed proof**

Put $X_i=dR_i/S_i$, $\phi(X)=\operatorname{Tr}(Q_AX)/(md)$ and $E_i=(K-D)^i/S_i$ for $i\ge1$. Then $\phi(X_i)=1$ and $X_i-I=dJ(E_i)$. The channel with Choi matrix $R_i/S_i$ is bistochastic. It contracts the Hilbert–Schmidt norm, since a unital completely positive map satisfies $L(X)^*L(X)\preceq L(X^*X)$ by an isometric dilation and trace preservation gives the norm inequality. Its traceless restriction is $E_i$. The largest nontrivial spectral modulus $\rho_0$ is positive, since otherwise the traceless restriction would be nilpotent and some $S_i$ would vanish. If the largest leading block size is $b$, a maximal Jordan block bounds $\|(K-D)^i\|_{2\to2}$ below by a positive channel dependent multiple of $i^{b-1}\rho_0^i$ eventually. Contractivity gives $S_i\ge\|(K-D)^i\|_{2\to2}$. The Jordan expansion therefore expresses $E_i$ as an operator of rank at most $g$ plus an operator tending to zero in norm. At fixed dimension the sum of squared singular values is at most $g+o(1)$. Choi rearrangement preserves the squared Hilbert–Schmidt norm of a superoperator. Consequently $$\phi((X_i-I)^2)\le g/\gamma+o(1).$$ Put $c_0=1+g/\gamma\ge2$. For $x\ge0$, $\min(x,1)\ge2x/c_0-x^2/c_0^2$. For $0\le t\le1$ one also has $\min(x,t)\ge t\min(x,1)$. Apply these inequalities with $t=\Delta_i/S_i$ to the spectral distribution of $X_i$ under $\phi$. The clipped probability in [[spectral_release]] is at least $\Delta_i(1/c_0-o(1))$. The supremum of the absolute errors over $i\ge k$ tends to zero for the fixed channel. Summing the survival decrements proves the result.

Uses spectral_release, release_probability

## spectral_tail_obstruction

theorem

Under [[release_probability]] let $t_k(r)$ be the sum of the eigenvalues after the first $r$ in decreasing order of $Q_AR_kQ_A/(mS_k)$, for $1\le r<md$. Then $$L_k(1)\ge\frac{r+1}{2d^2}t_k(r)^2.$$ If $r/d^2$ is bounded below and $L_k(r)$ tends to zero along a sequence of channels and cuts, the canonical exact purification at that cut on the entangled test is within trace norm $o(1)$ of a pure state of Schmidt rank at most $r$ across memory versus reference and system.

**Proposed proof**

Write $c_0=(r+1)/d^2$. Beyond its leading $r$ eigenvectors $R_i$ has eigenvalues at most $dS_i/(r+1)$ by its trace. On that spectral complement the clipped eigenvalues are at least $c_0\Delta_i/S_i$ times the original eigenvalues. The compression of the leading spectral part to $Q_A$ has rank at most $r$. The remaining compressed part has trace at least $mS_it_i(r)$ by the variational characterization of the largest $r$ eigenvalues. The clipped mass on $u_A$ is therefore at least $c_0\Delta_i t_i(r)$.

Free evolution on the reference and output test space is bistochastic. It cannot increase the sum of the largest $r$ eigenvalues, since its adjoint takes a rank $r$ projection to an effect of trace $r$. The intervening subtracted success has test mass $S_k-S_i$. Consequently $$S_it_i(r)\ge S_kt_k(r)-(S_k-S_i).$$ In particular $t_i(r)\ge(t_k(r)-1+S_i/S_k)_+$. Insert this bound into [[spectral_release]]. The left endpoint sum on the partition with coordinates $1-S_i/S_k$ dominates the integral of $(t_k(r)-x)_+$ over $[0,1]$. The integral is $t_k(r)^2/2$. The Schmidt coefficients of a purification are the square roots of the eigenvalues of its reduced density. Normalized truncation has trace norm distance $2\sqrt{t_k(r)}$ from that purification. This is a state approximation statement and supplies no causal realization of the truncated state.

Uses spectral_release, private_refinement

## activation_eligibility

lemma

On initial $H$ or $F$ in [[rotating_model]] a classical detector can supply exact cumulative successful subchannels of mass at least $1-\rho^i-b_i$ at every time $i$. These successes can be withheld and thinned to any nondecreasing cumulative law below this bound. The two parts of $J_0$ admit the same conclusion.

**Proposed proof**

First consider an activation that used $W$, and count time from its output. Write $a_W(X)=\operatorname{Tr}(\Psi W(X))$ on the corresponding input sector. Put $\delta=q(\ell-1)/d$. Let $J_1$ apply the activation rule in every sector, including $D$ on $\Psi$. The balance computation in [[rotating_balance]] gives $J_1(\omega)=\omega+(\ell-1)(\Psi-\omega)/d$. The output of $W$ agrees with $q\omega$ outside $J_0$, and $J_1$ resets all of $J_0$. Hence $$J_1W=D_{(1-\delta)\omega+\delta\Psi}.$$ Until the first subsequent activation the nonaccelerated portion waits at rate $\rho$. Its only internal motion is the shift of a uniform $F$ component. Activation at age $j\ge1$ on this portion supplies $$h\rho^{j-1}(D_{(1-\delta)\omega+\delta\Psi}-a_W(\cdot)\omega).$$ The accelerated portion supplies $\ell h s^{j-1}a_W(\cdot)\omega$. Keep these latter outputs in a classical pool and assign $h\rho^{j-1}a_W(\cdot)\omega$ to age $j$. This is feasible causally because $1-s^j\ge1-\rho^j$ at every age. All withheld portions remain the same subchannel by stationarity. Thus at each age there is a pooled preparation $h\rho^{j-1}D_{(1-\delta)\omega+\delta\Psi}$.

Apply [[terminal_selection]] with its one step delay. At age $j\ge1$ the unavailable mass is bounded by $$\rho^{j-1}+\delta h\sum_{r=1}^{j-1}\rho^{r-1}s^{j-1-r}$$ $$ {}\le(1+q/d)\rho^{j-1}.$$ This counts even the unassigned accelerated pool as unavailable. At age zero the bound one suffices. The original activation includes the immediate success alternative $\chi D$. Since $(1-\chi)(1+q/d)\le\rho$, the unavailable mass after the original activation is at most $\rho^j$ for all $j\ge0$. Convolving with its geometric first activation gives the upper bound $\rho^i+b_i$ on unavailable mass. From $J_0$ the first active reset occurs at rate at least $h$. Whenever newly available subchannels are scalar copies of $D$, unused portions remain such copies. Announcing exactly the desired increments from this pool gives the thinning assertion.

Uses rotating_balance, terminal_selection, rotating_survivors

## balancing_survivor

lemma

For the preparation $\theta$ in [[rotating_model]] put $F_j=K^j\theta-(1-U_j)\omega$, using [[rotating_survivors]]. Then $$F_j=\rho^j\theta+cb_j[\omega+a_Y(\omega-V_0)]$$ $$ {}+(1+a_Y)v_j\omega+ca_Vu_j\omega-(a_Yv_j+ca_Vu_j)\Psi.$$ These operators are positive. On the orthogonal complement of $\psi$ one has $$0\preceq F_{j+1}-\rho F_j\preceq0.012h(\rho^j+cb_j)\omega.$$ Also $F_j(T)\ge0.72(\rho^j+cb_j)$, where parentheses denote sector mass. A classical detector starting with the purifiable preparation $\theta$ can attain $1-U_j$ at any isolated horizon $j$. It can attain the entire law $1-U_j$ with one step of delay.

**Proposed proof**

The difference $\omega-u_Y$ evolves after $j$ steps to $\rho^j(\omega-u_Y)+cb_j(\omega-V_0)+v_j(\omega-\Psi)$. The difference $\omega-V_0$ evolves to $\rho^j(\omega-V_0)+u_j(\omega-\Psi)$. These identities follow from [[rotating_balance]] and [[rotating_survivors]]. Substitution gives the formula. Off $\psi$ every term in the grouped expression is positive, since $1+a_Y-12.5a_Y>0$. On $\psi$ use $du_j\le\rho^j/w$ and $dv_j\le cb_j/w$. The coefficients remaining on $\rho^j/d$ and $cb_j/d$ are at least $1-ca_V/w$ and $1-a_Y/w$, respectively. The assertion about $T$ follows from the positive coefficients there. For the difference on the complement of $\psi$, the increments of $u_j,v_j$ relative to multiplication by $\rho$ are nonnegative by their geometric bounds. They are at most $h\bar e\rho^j$ and $h\bar e c b_j$. The other contribution is $ch\rho^j[\omega+a_Y(\omega-V_0)]$. Substitution of the constants proves the stated upper bound.

For isolated attainment with $jh\le0.1$, select $(1-U_j)\omega$ immediately from the preparation. Its coefficient is at most $1-\rho^j\le jh$, and $\theta\succeq\omega/3$. Withhold this success until the observation. For $jh>0.1$ construct the required failure. Outside $\psi$ retain first the paths with no activation, contributing $\rho^j\theta$ there. The additional required density is positive and at most $2cb_j\omega$ there, by the displayed formula, $u_j\le a\rho^j$, $v_j\le acb_j$ and $\rho^j\le10b_j$. Paths whose last activation is a return from $T$ at step $r$ and which subsequently wait outside $\psi$ contribute $$h(K^{r-1}\theta)(T)\rho^{j-r}\theta$$ on that complement. The $T$ population before the return is at least $0.72$ by the two difference formulas. Summing these disjoint last returns supplies at least $0.24b_j\omega$. Each preparation can be resolved in a common eigenbasis of $\theta,V_0,u_Y,\Psi$ and the sector projections. The waiting shift preserves the uniform $F$ part. The required additional density can therefore be selected classically by recording the most recent return and canceling its designation upon a later activation. On $\psi$ use only the final idle label. Its available mass is $s(K^{j-1}\theta)(\Psi)$. The evolution formulas and the bounds on $u_i,v_i$ give $(K^{j-1}\theta)(\Psi)\ge0.99/d$, since $b_i\le1$. Also $s\ge0.999$ and $$F_j(\Psi)\le[(1+a_Y+ca_V)\rho^j+2cb_j]/d<0.96/d.$$ Here $\rho^j\le\exp(-0.1)$. These terminal selections are disjoint from the nonaccelerated selections. Their complement is the required replacement.

For the delayed realization, maintain at intended cut $j$ a private pending partition with failure density $F_j$. A decision about whether a new output lies along $\psi$ can be completed from its input sector label at the following step. This measurement is part of the channel. Retain all nonaccelerated idle failures. They supply $\rho F_j$ off $\psi$. From returning $T$ activations select the extra nonaccelerated density $F_{j+1}-\rho F_j$. It fits because $hF_j(T)\theta\succeq0.24h(\rho^j+cb_j)\omega$. Resolve returning preparations classically as before. Among the remaining outputs in $\psi$ retain the fraction supplying $F_{j+1}(\Psi)$. It is available because $$KF_j=F_{j+1}+(U_j-U_{j+1})\omega.$$ All nonaccelerated selections were specified by wait labels or preparation outcomes and exclude $\psi$. The aggregate free output and prescribed failure are block diagonal relative to $\psi$ and its complement. Reading this sector at the next step gives the same continuation as the prescribed input measurement applied to the pending partition. Its complementary success evolves into $(U_j-U_{j+1})\omega$ at that step. The same emission supplies the labels needed to advance the retained failures. This inductively realizes the delayed law from $F_0=\theta$.

Uses rotating_model, rotating_balance, rotating_survivors, causal_envelope

## rotating_envelope

theorem

For [[rotating_model]] the optimal coefficients are $$p_i=1-\rho^i-b_i-B_i-P_i.$$ The channel is mixing and unital and has positive survival at every finite deadline. Every isolated deadline admits an optimal classical detector. One classical exact detector has cumulative probabilities $p_{i-1}$ for $i\ge1$ and mean stopping time $T_*+1$. In particular $$0\le p_i-p_{i-1}\le2hS_{i-1}\quad(i\ge1).$$

**Proposed proof**

The upper bound is [[rotating_survivors]]. First give the isolated policy on $Y$. Before its first activation keep the transmitted input in the freely evolving system. If that activation occurs with $j$ steps remaining, use the replacement flag or the $V$ flag. From $V$ retain as failure the paths of $j$ waits, supplying $c\rho^j V$ on the activated input. Their average is unchanged by the shift. The additional required failure is $cu_jD_\Psi$. At $j=0$ it vanishes. At $j\ge1$ the first replacement alternative, left in equilibrium, supplies $(1-c)sD_\Psi/d$ from its final accelerated idle label. This dominates the required term because $cu_j\le c/(wd)$ and $(1-c)s\ge c/w$. All remaining paths succeed. The freely evolved activation output is the sum of the displayed failure and a scalar copy of $D$ by [[rotating_survivors]]. This construction uses only flags, a clock count and a terminal label.

On initial $S$ prepend its geometric first transmission. The resulting failure is exactly the one in [[rotating_survivors]]. On initial $T$ prepend its geometric first activation to the isolated policy of [[balancing_survivor]]. Its subsequent law is the one from $Y$. Thus the two prefixed laws coincide. Initial $Y$ alone has an earlier law, since prefixing an independent geometric wait delays it. The $H,F,J_0$ policies of [[activation_eligibility]] dominate the target. Classical thinning at the observation makes all initial sector coefficients equal. The first input sector measurement removes off diagonal input blocks between these sectors, so equality of the coefficients proves the prescribed subchannel on the complete input and every reference.

For simultaneous classical attainment with one step of delay, on $Y$ take the initial replacement when available and read the $V$ flag otherwise. On the transmitted alternative read the common activation time from $H,F$. All waiting histories together preserve $V$. Its active output pooled over these sectors is replacement by $(1-\bar e)\omega+\bar e\Psi$ by [[rotating_balance]]. Apply [[terminal_selection]] and delay earlier replacement decisions by the same step. Prefixing the $S$ transmission gives the required delayed law. The delayed policy of [[balancing_survivor]] prefixed by the first $T$ activation gives the same law. The remaining sectors admit thinning by [[activation_eligibility]], and the policy from $Y$ can likewise retain unused successes.

Finite survival is positive because of $\rho^i$. All four survivor terms tend to zero at fixed $m,h$, by the recursions and $s<\rho<1$. Mixing follows from [[causal_envelope]]. The mean formula follows by shifting the convergent tail sum. The relative increment estimate follows from [[rotating_survivors]] and $\ell P_i\le(a+\bar e)B_i$.

Uses rotating_survivors, activation_eligibility, balancing_survivor, terminal_selection, causal_envelope

## late_rotating_masses

lemma

In [[rotating_model]] use the input first Choi matrix restricted to $S$, divided by $m$. Thus the tests on the reference summands $A,C$ each have trace one before evolution. Normalize all future masses by $B_k$ at a cut $k\ge2$. At fixed $m,h$ as $k\to\infty$, $$S_k/B_k\to1+a,\qquad P_k/B_k\to a,$$ $$(\rho^k+b_k)/B_k\to0,\qquad\Delta_{k-1}/S_k\to h/\rho,$$ $$h\sum_{i\ge k}B_i/B_k\to1,\qquad h\sum_{i\ge k}(\rho^i+b_i)/B_k\to0.$$ Moreover $\ell h\sum_{i\ge k}P_i/B_k=O(e)$ eventually. The eventual upper constants are absolute. The exact survivor on this test is supported on the transmitted lines in $S,Y,H$ with their tags, the space $C\otimes F$ and the full reference tensored with $\mathbb C\psi$. The line in $H$ before its tag is proportional to $$\lvert\Phi_A\rangle+\lvert\Phi_C\rangle/\sqrt2,$$ where $\lvert\Phi_A\rangle,\lvert\Phi_C\rangle$ are normalized maximally entangled vectors into $A',C'$.

**Proposed proof**

The support follows from [[rotating_survivors]] and [[rotating_envelope]]. On the projected $H$ line a component with reference $A$ mass $a'$ has reference $C$ mass $a'/2$ and $C$ marginal $a'I_C/(2m)$ after tracing the output. The transmitted lines in $S,Y$ use equal amplitudes on the two reference summands.

For fixed $j$, $B_{k+j}/B_k\to\rho^j$. For $k\ge2$ this ratio is bounded by $(1+j)^2\rho^j$, summable at fixed $h$. Summing gives the first tail limit. The lower polynomial degrees give the other tail limit by the same domination. For the past convolution defining $P_k/B_k$ the terms are bounded by the geometric series $h\bar e\rho^{-1}(s/\rho)^j$. Its sum is $a$, and each ratio of the polynomial factors tends to one. This proves $P_k/B_k\to a$. The other ratio limits follow from [[rotating_survivors]], including the increment limit since $1-\bar e+\ell a=1+a$. The bound $P_i\le aB_i$ gives the final tail estimate because $\ell a=a+\bar e=O(e)$. These arguments take the late time limit at fixed channel parameters.

Uses rotating_envelope, rotating_survivors, private_refinement

## first_release_accounting

lemma

Use [[late_rotating_masses]] and a detector admissible in [[release_probability]] with $u=d\epsilon/h^2\le1$. Mark the first live cut at or after $k$ of dimension at most $r$. Refine there by [[private_refinement]]. Index first marked components by $b$ and their surviving descendants at age $j$ by positive densities $X_{b,j}$ in the stated normalization. Let $Y_{b,j}$ be their successful densities at age $j+1$. Let $P_*$ be the ideal support projection of [[late_rotating_masses]], and let $P_H$ project onto the full transmitted line in $H$ with its four tag coordinates. Put $$a_{b,j}=\tfrac23\operatorname{Tr}(P_HX_{b,j}),\qquad M=\sum_b a_{b,0}.$$ Let $F_{b,j}$ be the $C\otimes F$ compression after tracing the tag, and $D_{b,j}$ the reference $C$ density in the terminal direction $\psi$. There are positive matrices $G_{b,j},N_{b,j}$ such that, with $\mathcal U=I_C\otimes U$, $$F_{b,j+1}\preceq\rho\mathcal U F_{b,j}\mathcal U^*+G_{b,j},$$ $$D_{b,j+1}\preceq sD_{b,j}+N_{b,j}.$$ Uniformly for $0<x\le1/4$ and sufficiently late $k$, $$\sum_{b,j<2x/h}\operatorname{Tr}G_{b,j}=O(x+e),$$ $$\sum_b\operatorname{Tr}D_{b,0}+\sum_{b,j\ge0}\operatorname{Tr}N_{b,j}=O(e).$$ At every age $\sum_b\operatorname{Tr}X_{b,j}=O(1)$. Over all ages the total mass is $O(1/h)$ and $$\sum_{b,j}\operatorname{Tr}((I-P_*)X_{b,j})=O(\epsilon/h).$$ For arbitrary $0\le l_{b,j}\le1$ one has $$\sum_b l_{b,j}a_{b,j}\ge\rho^j\sum_b l_{b,j}a_{b,0}-O(m^{-2}+\epsilon/h).$$ The conditional probability on $u_A$ of a marked cut is at most $M+O(e)+o_k(1)$. The term $o_k(1)$ tends to zero at fixed $m,h$. All estimates are uniform over the detectors.

**Proposed proof**

Write $X_i^{\mathrm{all}}$ for the actual total surviving density at absolute time $i$ in the stated normalization, and $X_i^0$ for the ideal one. The unnormalized entangled test vector has squared norm two. Thus the diamond bound gives $$\|X_i^{\mathrm{all}}-X_i^0\|_1\le2\epsilon S_i/B_k.$$ The total success at the next time is the free continuation of $X_i^{\mathrm{all}}$ minus $X_{i+1}^{\mathrm{all}}$. Trace norm contractivity on Hermitian matrices gives total success deviations bounded by $2\epsilon(S_i+S_{i+1})/B_k$. By [[late_rotating_masses]] the sums of both kinds of deviations over absolute times $i\ge k$ are $O(\epsilon/h)$. Put $E=\epsilon/h$ for this proof. The total surviving mass summed over these times is $O(1/h)$.

First marks are disjoint histories. Their descendants present at each absolute time are dominated by the total survivor at that time. This proves the total mass and leakage estimates, including when distinct marks occur at different absolute times. At a fixed age the descendants have total mass bounded by the initial surviving mass at $k$, which is $O(1)$. In particular no multiplicity factor for the number of possible first marks occurs.

Free continuation dominates the next survivor of every component by [[private_refinement]]. In $F$ take the direct wait explicitly and assign all remaining arrivals to $G_{b,j}$. Its trace is bounded by $h\operatorname{Tr}X_{b,j}+\ell h\operatorname{Tr}(X_{b,j}|_\Psi)$ using the full reference in the second term. The first term summed over the indicated ages costs $O(x+h)$. The second summed over all ages costs $O(e+\ell h E)$ by [[late_rotating_masses]] and the trace deviations. This proves the first influx estimate.

For the terminal direction take the direct idle part with coefficient $s$ and include all other free contributions in $N_{b,j}$. At each absolute time the total of this positive influx is bounded by evaluating its defining positive map on the full survivor. On the ideal survivor the full reference trace of the influx is $$2(P_{i+1}-sP_i+\Delta_i/d)/B_k.$$ This follows by subtracting the direct idle term from the free continuation of [[rotating_survivors]]. Summing gives $O(e)$, and the change on actual survivors is bounded by $O(\ell h E)$. To bound first marked terminal masses, follow previously unmarked live histories. Their terminal mass at the next step is at most the preceding terminal mass plus the positive influx, less the mass removed at new marks. Telescoping and adding the initial terminal mass at $k$ proves the asserted $O(e)$ bound. The same reasoning applies on either reference summand.

The $H$ line projection at the next age receives its direct wait $\rho P_HX_{b,j}P_H$, positive additional arrivals and the subtraction of the projected success. The aggregate projected success over all absolute times is at most $4S_k/(mdB_k)+O(E)$ by the rank of $P_H$ and the success deviation bound. Iteration, multiplication by $l_{b,j}\le1$ and summation over first marks prove the persistence estimate.

For the transmitted lines in $S,Y$ the first marked mass is bounded by their initial mass plus the sum of free influxes, by the same telescoping argument. On the ideal survivor the two line influxes have total trace bounded by $$2h\rho^i/B_k+3\Delta_i/(mdB_k).$$ Indeed the first line has only a direct wait in the residual, and the second receives the first transmission from $S$. The change on actual survivors is $O(\ell h E)$ after summation. Thus the two lines contribute $O(m^{-2})+o_k(1)$. The projected $F$ block has no reference $A$ mass. On the projected $H$ line the reference $A$ mass equals $a_{b,0}$. Replacing the full first marked states by their support compressions changes their summed reference $A$ mass by $O(\sqrt E+E)$ by factoring the states and applying Cauchy–Schwarz. Since $E\le h/d$, this is $O(e)$. Adding the terminal estimate and dividing by the actual $u_A$ survival at $k$, at least $(1-\epsilon)S_k/B_k$, proves the probability assertion. All arguments can first be applied at a finite absolute horizon. Increasing that horizon uses nonnegative summation.

Uses late_rotating_masses, private_refinement, release_probability, rotating_balance

## permanent_compression

theorem

Use [[fourier_compression]] and let $$r_n=\max\{d,4+n\lceil m/4\rceil+2m\}.$$ For every sufficiently late opening cut $k$ there is one detector with exact successful resets whose survivor is $\mathcal R_i$ for $i<k$ and $$\mathcal G_i=\mathcal R_i+\eta S_iD\qquad(i\ge k).$$ Its relative survival diamond error is at most $\eta$. At fixed channel parameters, conditional on survival on $u_A$ to observation $i$, the probability of permanent reduction to dimension at most $r_n$ from $i$ tends to one as $i\to\infty$. The same construction with uniform tags works with $r_n$ replaced by $\max\{d,4+4mn+2m\}$.

**Proposed proof**

Write $\mathcal W=\mathcal Y+\eta(1+a)D^S$. Complete the ensemble mean in [[fourier_compression]] to $\mathcal W$ by adding preparations $\eta(1+a)\omega$ on $A$ and $\eta(1+a)\omega-u_0\xi$ on $C$. These are positive because $u_0\xi=\eta\Pi/d$. Resolve each addition by a measurement in an input basis, so each resulting Choi matrix has rank at most $d$. Since $\Pi$ lies in the ordinary terminal sector, $$K\Pi=\rho\Pi+h(m-1)\omega.$$ Each added branch therefore admits continuation by $\rho$ times itself, with positive remaining success. The same property holds for the original ensemble by [[fourier_compression]]. In aggregate $$K\mathcal W-\rho\mathcal W=h(1+a)(1+\eta)D^S.$$ A selected branch can keep its classical label and a purification of rank at most $r_n$ forever on its surviving histories, by the splitting construction of [[causal_envelope]].

At every cut $i\ge k$ allocate coefficient $M_i=P_i/a$ to this ensemble. Then $M_i\le B_i$ and $(1+a)M_i\le S_i$. On input $S$ the positive residual terms $B_iV+P_iD_\Psi$ dominate $M_i\mathcal Y$. The surplus $\eta S_iD$ dominates $\eta(1+a)M_iD^S$. The input sector measurement makes this a domination on the full input space. Thus $\mathcal G_i-M_i\mathcal W$ is completely positive. From [[rotating_survivors]] one obtains $$M_{i+1}-\rho M_i=h(\ell-1)(B_i-M_i)\ge0,$$ $$\Delta_i/h-(1+a)M_i=(1-c)b_i+(1-\bar e)(B_i-M_i)\ge0.$$ The total success required at $i+1$ is $(1+\eta)\Delta_iD$. The self continuing branches supply $h(1+a)(1+\eta)M_iD^S$, which fits this increment. The free continuation of the purified complement therefore decomposes into the next complement, the positive new ensemble coefficient $M_{i+1}-\rho M_i$, and the remaining positive success. Each split is realized by [[causal_envelope]]. This recursion replenishes the compressed branches without using a large register on a previously compressed surviving history.

At the opening, the success required from the preceding exact survivor is $(\Delta_{k-1}-\eta S_k)D$. It is positive for all sufficiently late $k$. Indeed [[late_rotating_masses]] gives $\Delta_{k-1}/S_k\to h/\rho$, while $$\eta=\frac{wb^2h^2G}{\rho^2(m-1)}<h/\rho$$ for the allowed parameters and $G\le m-1$. The opening survivor can be split immediately into the ensemble and its complement. All earlier steps can use [[causal_envelope]]. The error is exactly $\eta S_i$ in diamond norm after opening because $D$ is a channel. The probability fraction already in permanently compressed branches on $u_A$ at time $i$ is $$\frac{(1+a)M_i}{S_i}\longrightarrow1$$ by [[late_rotating_masses]]. This proves the assertion for a single detector at each fixed opening.

For comparison, the smaller coefficient $(1-3e)B_k\rho^{i-k}$ proposed in the original test also fits for sufficiently late $k$. It is then at most $M_i$ by the ratio limit at $k$ and $M_{i+1}\ge\rho M_i$. Omitting replenishment with that choice gives the weaker successive late time and large dimension conclusion.

Uses fourier_compression, rotating_survivors, rotating_envelope, late_rotating_masses, causal_envelope

## rotation_tests

lemma

Use [[first_release_accounting]] with $r=\lfloor\alpha m^2\rfloor$ and fixed $0<\alpha<1/4$. For each marked component choose a projection $P_b$ on $C\otimes\mathbb C^m$ containing the range of $F_{b,0}$ and of rank at most $4r$. Write $z_j=U^{-j}v$, $\Pi_j=I_C\otimes z_jz_j^*$ and $$l_{b,j}=\operatorname{Tr}(\Pi_j(I-P_b))/m.$$ Identify projection onto $Q$ with its coordinate map into $\mathbb C^m$. On reference $C$ and terminal output define the row operator $$L_{b,j}=(I_C\otimes z_j^*)(I-P_b)$$ $$ {}\cdot(I_C\otimes U^{-j}Z^{-1})(I_C\otimes(Q-vp^*/t)).$$ Extend it by zero outside this reference and terminal output. Let $P_p=I_C\otimes p^*$ with the same reference restriction. For $\sqrt e\le x\le1/4$ let $I_x$ consist of integer ages satisfying $x\le hj<2x$. With $u=d\epsilon/h^2\le1$ there are absolute constants $c_1,C_1>0$ such that $$-\sum_{b,j\in I_x}\operatorname{Re}\operatorname{Tr}(L_{b,j}Y_{b,j}P_p^*)$$ $$ {}\ge\frac{c_1x}{d}(1-4\alpha)M-\frac{C_1}{d}(xm^{-2}+e+\sqrt u).$$ The bound is uniform for sufficiently large $m$ and sufficiently late $k$.

**Proposed proof**

At marking the full state has column rank at most $r$. Projection onto $C\otimes F$ and tracing its four dimensional tag multiply that rank by at most four. This proves existence of $P_b$. On a complete rotation $\sum_{j=0}^{m-1}\Pi_j=I$. The mean of $l_{b,j}$ on a period is $1-\operatorname{rank}(P_b)/m^2\ge1-4\alpha$. The row annihilates the terminal $\psi$, since $(Q-vp^*/t)(p+v/t)=0$. It annihilates every other sector of the ideal survivor. Its norm is bounded by an absolute constant because $q,t$ are bounded away from zero.

First evaluate free activation on $\widehat X_{b,j}=P_*X_{b,j}P_*$. The reference $C$ marginal from the $C'$ part of the $H$ line is $a_{b,j}I_C/(2m)$ by [[late_rotating_masses]]. On $p+tv$ the terminal coordinate map gives $-qv/(a_0t)$ and $Z^{-1}v=v/\sqrt{2q}$. Thus the cross trace from this part is exactly $$-\frac{h(1-\chi)q}{dt\sqrt{2q}}a_{b,j}l_{b,j}.$$ The nonreplacement $F$ output has no $p$ component. The unused terminal filling is annihilated by the row. For a replacement from a positive reference density $D'$ the cross trace is $$-\frac{\operatorname{Tr}((I-P_b)(D'\otimes z_jz_j^*))}{dt\sqrt{2q}},$$ times its nonnegative weight. It is real and nonpositive even for a nonuniform reference marginal. The remaining projected free inputs supply no positive cross term. Measurement of the incoming sectors removes cross terms between different sectors in free evolution.

We next bound the cost of this support projection. For a positive matrix $X$ with trace $v'$ and lost trace $w'$ under an orthogonal projection, factorization gives a trace norm change at most $2\sqrt{v'w'}+w'$. The activation part of the channel has trace multiplier at most $\ell h$. By [[first_release_accounting]] and Cauchy–Schwarz the sum of the activation changes over all descendants is $$O(\ell h\sqrt{(1/h)(\epsilon/h)}+\ell\epsilon)=O(\ell\sqrt\epsilon).$$ For idle terminal outputs the sector measurement separates $\psi$ from its orthogonal complement. The former is annihilated by $L_{b,j}$, while the latter costs at most the total leakage $O(\epsilon/h)$. Other idle sectors do not meet the row. Both errors together are $O(e/d)$ since $h\le m^{-5}$ and $d\epsilon/h^2\le1$.

The successful density is free continuation minus $X_{b,j+1}$. For the subtracted survivors the total squared row mass is $O(\epsilon/h)$ by annihilation of the ideal support. Their total $p$ mass is $O(1/(hd))$ by [[late_rotating_masses]], the bound $P_i\le aB_i$ and the total survival deviation. The cross inequality in [[private_refinement]] therefore bounds the summed additional cross trace by $$O(\sqrt{\epsilon/(h^2d)})=O(\sqrt u/d).$$ This estimate allows interference in each selected outcome.

On $I_x$ the factor $\rho^j$ is bounded below by an absolute positive constant. The interval contains $x/h+O(1)$ integers. Omitting the incomplete rotation periods costs at most $2m$ terms, a vanishing fraction uniformly because $x\ge\sqrt e$ and $h\le m^{-5}$. Apply the weighted persistence estimate of [[first_release_accounting]] and then the period mean to each initial component. Multiplying by the activation coefficient and including the two error bounds proves the result.

Uses first_release_accounting, late_rotating_masses, rotating_model, private_refinement

## opening_error

proposition

Use the detector of [[permanent_compression]] with $\eta>0$. At its opening cut $k$ accept independently a fraction $\mu=\eta/(1+\eta)$ of the newly formed failures and continue the remaining histories by the same detector. The stopping probabilities then equal the optimal probabilities at every time. All conditional successful channels are exactly $D$ except at the opening, where the conditional diamond error is $$\frac{\eta\|\mathcal R_k-S_kD\|_\diamond}{(1+\eta)\Delta_{k-1}}.$$ This error has order $\eta/h$ at sufficiently late openings. The relative survival error after this change is at most $2\eta/(1+\eta)$ and can exceed $\eta$.

**Proposed proof**

The additional success at the opening is $\mu(\mathcal R_k+\eta S_kD)$. Adding it to the previous opening success gives $$\Delta_{k-1}D+\mu(\mathcal R_k-S_kD).$$ Its trace multiplier is $\Delta_{k-1}$. All subsequent successes of the previous detector are multiplied by $1-\mu=1/(1+\eta)$ and thus have the exact prescribed probabilities. The displayed conditional error follows by dividing by the opening probability. The surviving operation at every subsequent cut is $(1-\mu)\mathcal R_i+\mu S_iD$, which gives the relative bound by the triangle inequality for two channels.

On any initial density in $S$ the normalized ideal survivor has no output in $T$, whereas $\omega$ gives $T$ mass $0.72$. The two outcome measurement of $T$ and its complement bounds $\|\mathcal R_k/S_k-D\|_\diamond$ below by $1.44$. Its upper bound is two. The increment limit in [[late_rotating_masses]] proves the asserted order. The same lower bound gives relative survival error at least $1.44\mu$, exceeding $\eta$ for the small positive values here. The conditional error and the specified survival tolerance therefore require separate accounting.

Uses permanent_compression, late_rotating_masses, rotating_survivors, release_probability

## rotation_influx_bound

lemma

Under [[rotation_tests]] there is an absolute constant $C_2$ such that $$\sum_{b,j\in I_x}\operatorname{Tr}(L_{b,j}Y_{b,j}L_{b,j}^*)\le C_2(x^2+e)/d.$$ Also the successful $p$ mass summed over all marked histories and ages is $O(1/d)$.

**Proposed proof**

Positive selection is dominated by free continuation on each refined component. The change from projecting active inputs onto the ideal support costs $O(\ell\sqrt\epsilon)$ in the squared row test by the trace norm estimate in [[rotation_tests]]. Idle leakage costs $O(\epsilon/h)$ because the measurement isolates the terminal direction. Their sum is $O(e/d)$. It suffices to bound the projected free terms.

For the $C'$ part the squared row of $p+tv$ costs at most a constant times $1/a_0^2$. Its preparation weight is $2a_0/d$, so its total cost over the interval is $O(x/(a_0d))$ by the age mass bound in [[first_release_accounting]]. Here $1/a_0=O(e)$. The projected idle terminal row vanishes.

For the nonreplacement $F$ contribution put $\widetilde F_{b,j}=\mathcal U^{-j}F_{b,j}\mathcal U^j$. Undoing $Z$ gives an upper bound per age and component of $$\frac{2mh}{d}\operatorname{Tr}(\Pi_j(I-P_b)\widetilde F_{b,j}(I-P_b)).$$ The untwisted density is dominated by its initial part plus the positive untwisted influxes up to this age, with multipliers at most one, by [[first_release_accounting]]. The initial part vanishes under $I-P_b$. On any interval of length at most $2x/h+1$ the sum of the $\Pi_j$ is bounded by $(2x/(mh)+3)I$ by grouping complete periods. Use this bound for every earlier positive influx and sum. The result is $O((x+mh)(x+e)/d)$.

For a replacement from a positive reference matrix $D'$ the row trace is bounded by $$\frac{C_3}{d}\operatorname{Tr}(\Pi_j(I-P_b)(D'\otimes I)(I-P_b))$$ for an absolute $C_3$. This follows by bounding the output operator between the two factors $I-P_b$ by a constant times the identity on the output coordinate. The sum of the trace on the right without its scalar coefficient over a complete period is at most $m\operatorname{Tr}D'$. The same upper bound holds over a partial period. When $D'$ is scalar the pointwise bound is $C_3\operatorname{Tr}(D')/d$.

The projected $H$ and $Y$ transmitted lines have scalar reference marginals on $C$. Their replacement contributions cost $O((x\chi+e)/d)$, using the vanishing late $Y$ tail in [[late_rotating_masses]] and the total survival deviation. For the $F$ replacement the reference marginal is the partial trace of $\widetilde F_{b,j}$. Dominate it by the initial marginal plus the positive influx marginals as above. Period summation gives $O(\chi(x+mh)(1+x+e)/d)$.

For accelerated returns the marginal is $D_{b,j}$. Its initial mass and all positive influx masses sum to $O(e)$ by [[first_release_accounting]]. A single influx matrix $D'$ contributes at later ages with factors at most $s^n$. Grouping periods from its arrival bounds the weighted replacement trace sum by $$\frac{C_3m\operatorname{Tr}D'}{d(1-s^m)}.$$ Multiplication by the activation rate $\ell h$ gives at most $2C_3\operatorname{Tr}D'/d$, since $m\ell h\le1$ and $1-(1-\ell h)^m\ge m\ell h/2$. Thus even a concentrated returning reference marginal contributes only $O(e/d)$ in total. All other projected terms have no terminal row. Using $mh\le e$, $\chi\le e$ and $x\ge\sqrt e$ proves the first assertion.

The ideal successful $p$ mass over absolute times is at most $S_k/(dB_k)$. The aggregate success deviations add $O(\epsilon/h)$ by [[first_release_accounting]]. Since marked histories are disjoint at each absolute time and $\epsilon/h\le h/d$, this proves the second assertion.

Uses rotation_tests, first_release_accounting, late_rotating_masses

## accurate_announcements

theorem

Use [[fourier_compression]] with $\eta>0$ and width $r_n$ in [[permanent_compression]]. For every $\zeta>0$ there is one detector with exact optimal stopping probabilities at all times, conditional diamond error at most $\zeta$ at every announcement of positive probability, and relative survival diamond error at most $\eta$ at every cut. At each fixed channel parameter choice its conditional probability on $u_A$ of permanent reduction to width $r_n$ from observation $i$ tends to one as $i\to\infty$. The onset of the reduction may depend on $\zeta$.

**Proposed proof**

Use $u_0,\xi,\mathcal Y$ from [[fourier_compression]]. Define a completely positive map on $S$, extended by zero elsewhere, by $$\mathcal W'=\frac{1+a}{1+a+u_0}(\mathcal Y+u_0D_\xi^S).$$ The map inside parentheses is the ensemble mean of [[fourier_compression]] plus $u_0D_\xi^A$. Resolve the latter by input basis. Since $K\xi=\rho\xi+h\omega$, every added branch can retain itself with factor $\rho$ and has rank at most $m-1$. Thus the entire ensemble has the required width. Its trace multiplier on $S$ is $1+a$, the same as $\mathcal Y$, and $$K\mathcal W'-\rho\mathcal W'=h(1+a)D^S.$$ Moreover $$\mathcal W'-\mathcal Y\preceq u_0D_\xi^S\preceq\eta D^S,$$ $$\|\mathcal W'-\mathcal Y\|_\diamond\le2u_0.$$ The norm bound follows by writing the difference as $u_0/(1+a+u_0)$ times the difference of two completely positive maps of trace multiplier $1+a$ on $S$.

Put $N_i=P_i/a$, $L_i=B_i-N_i$ and $j_i=h(\ell-1)L_i$. These are nonnegative. By [[rotating_survivors]], $$N_{i+1}=\rho N_i+j_i,\qquad L_{i+1}=sL_i+chb_i.$$ Choose a starting cut $k$ and set $M_i=0$ through $k$. Subsequently use $M_{i+1}=\rho M_i+j_i$. Then $0\le M_i\le N_i$, and for $i\ge k$ one has $M_i=N_i-\rho^{i-k}N_k$. In particular $M_i/B_i\to1$ at fixed parameters by [[late_rotating_masses]] and the quadratic polynomial factor in $B_i$.

At cut $i$ retain a purification of $\mathcal R_i-M_i\mathcal Y$ and an ensemble of total coefficient $M_i\mathcal W'$. The complement is positive because $M_i\le N_i\le B_i$ and $aM_i\le P_i$. At an injection step the free complement must supply the next complement, $j_i\mathcal W'$ and the success $$\Delta_iD-h(1+a)M_iD^S+j_i(\mathcal Y-\mathcal W').$$ On $S$ the unperturbed success coefficient is at least $h(1-\bar e)L_i$ by [[permanent_compression]]. It dominates $\eta j_i$, since $\eta(\ell-1)\le1-\bar e$ for the stated parameters. This last inequality follows directly from $\eta=wb^2h^2G/(\rho^2(m-1))$, $G\le m-1$ and $h\le m^{-5}$. The success is therefore completely positive. Off $S$ it equals $\Delta_iD$. The complement split is realized by [[causal_envelope]]. Previously compressed histories continue by the factor $\rho$ and supply $h(1+a)M_iD^S$ of success.

The total success at $i+1$ is thus $\Delta_iD+j_i(\mathcal Y-\mathcal W')$ after initiation, with trace multiplier exactly $\Delta_i$. Its conditional diamond error is at most $2u_0j_i/\Delta_i$. At fixed channel parameters $L_i/B_i\to0$ and $\Delta_i/(hB_i)\to1+a$ by [[late_rotating_masses]], so $j_i/\Delta_i\to0$. Choose $k$ large enough that every subsequent conditional error is at most $\zeta$. Before initiation use the exact detector. The surviving operation differs from $\mathcal R_i$ by $M_i(\mathcal W'-\mathcal Y)$ and hence has error at most $2u_0M_i\le\eta S_i$, since $2(m-1)\le d$. Finally its already compressed fraction on $u_A$ is $(1+a)M_i/S_i\to1$. This construction spreads the change over the small influx of new compressed histories. It avoids the single enlarged conditional error of [[opening_error]] and preserves the original survival tolerance.

Uses fourier_compression, permanent_compression, late_rotating_masses, rotating_survivors, causal_envelope, opening_error

## unital_lifetime

theorem

For [[rotating_model]] let $0<\alpha<1/4$ be fixed, $r=\lfloor\alpha m^2\rfloor$ and $u=d\epsilon/h^2$. Put $x_0=\max\{\sqrt e,u^{1/4}\}$. When $x_0\le1/4$, let $J$ be the number of integers $j\ge0$ with $2^jx_0\le1/4$. There is an absolute constant $C_4$ such that $$\limsup_{k\to\infty}L_k^\epsilon(r)\le\frac{C_4}{1-4\alpha}(x_0+J^{-1/2}).$$ In particular the conditional probability of any live cut of dimension at most $r$ during the remaining lifetime tends to zero if $\epsilon=o(h^2/m)$. At zero error the bound is $O_\alpha((\log m)^{-1/2})$. The dimension limit is uniform over $0<h\le m^{-5}$ after taking the late time limit for each channel.

**Proposed proof**

For a dyadic interval in [[rotation_tests]] write $p_x$ for the successful $p$ mass on its marked histories. Hilbert–Schmidt Cauchy–Schwarz applied to $L_{b,j}Y_{b,j}^{1/2}$ and $P_pY_{b,j}^{1/2}$, followed by [[rotation_influx_bound]], bounds the absolute cross sum by $$\sqrt{C_2(x^2+e)p_x/d}.$$ Comparing with [[rotation_tests]] and using $x\ge x_0$ gives $$ (1-4\alpha)M\le C_5(\sqrt{dp_x}+m^{-2}+x_0).$$ Indeed $e/x\le x_0$ and $\sqrt u/x\le x_0$ in this range. The half open age intervals with $x=2^jx_0$ are disjoint. A successful first marked history contributes to just one age and hence at most one interval. The second assertion of [[rotation_influx_bound]] gives $\sum_x dp_x=O(1)$. Averaging the displayed inequality over the $J$ intervals and applying scalar Cauchy–Schwarz gives $$ (1-4\alpha)M\le C_6(J^{-1/2}+m^{-2}+x_0).$$ Apply the probability estimate of [[first_release_accounting]] and take the supremum over detectors and the late time limit. The absolute constants in the estimates are independent of $h$ once the starting cut is sufficiently late for its particular channel. Under $\epsilon=o(h^2/m)$ one has $x_0\to0$ and $J\to\infty$. When $\epsilon=0$, $x_0=m^{-1/4}$ and $J$ has order $\log m$. This proves all assertions. In particular exact simultaneous stopping requires sustained storage on the specified input even though every isolated deadline is attainable classically by [[rotating_envelope]].

Uses rotation_tests, rotation_influx_bound, first_release_accounting, rotating_envelope

## sharp_survival_scale

theorem

For [[rotating_model]] fix $0<\alpha<1/4$ and put $r=\lfloor\alpha m^2\rfloor$. Relative survival diamond error $o(h^2/m)$ forces the probability of any release at this width, conditional on survival at a sufficiently late observation on $u_A$, to tend to zero. Conversely there are exact reset detectors with relative survival error $$\eta=\left(w((4\alpha)^{-1}-1)+o(1)\right)h^2/m$$ for which permanent reduction to this width has conditional probability tending to one as the observation time tends to infinity. In particular the stability scale at $r=\lfloor m^2/16\rfloor$ has order $h^2/m$. The displayed coefficient is an attainable upper bound. The dimension limit is uniform in the allowed rates after the late time limit at fixed parameters.

**Proposed proof**

The converse against release is [[unital_lifetime]]. For the construction choose $$n=\left\lfloor\frac{r-2m-4}{\lceil m/4\rceil}\right\rfloor.$$ For sufficiently large $m$ this is between one and $m$ and $r_n\le r$. Moreover $n/m\to4\alpha$, so $G\to(4\alpha)^{-1}-1$. In [[fourier_compression]] one has $b\to1$, since $q,t\to1$, $\chi\to0$, and $\rho\to1$ uniformly for $h\le m^{-5}$. Consequently the formula for $\eta$ in [[permanent_compression]] gives the stated asymptotic coefficient. That theorem supplies the required causal policy. In particular the originally proposed choice $n=\lfloor m/128\rfloor$ with uniform tags also fits $r=\lfloor m^2/16\rfloor$ for sufficiently large $m$ and gives the same order.

To see that the vanishing regime cannot be extended to every fixed positive multiple of $h^2/m$, mix the constructed detector with a simultaneously optimal exact detector by a private initial coin. A weight $t_0$ on the constructed detector multiplies its survival error by $t_0$. The conditional probability of eventual permanent compression at late observations is at least $t_0(1+\eta)/(1+t_0\eta)$ in the late limit, by the probabilities of the two initial alternatives. Every fixed positive fraction of the attainable tolerance therefore permits a positive limiting release probability. These estimates establish the order without determining the optimal positive coefficient.

Uses unital_lifetime, fourier_compression, permanent_compression

## exact_peak_fraction

theorem

Let $r_*(m,h)$ be the minimum worst case coherent dimension over all simultaneously optimal exact detectors for [[rotating_model]], where dimension is charged on live histories of positive probability. Then $$r_*(m,h)/m^2\longrightarrow1/4$$ uniformly for $0<h\le m^{-5}$. Furthermore, at zero error one detector achieves permanent reduction to dimension $4+2m+\lceil m/(1+e)\rceil\lceil m/4\rceil$ on a fraction tending to one of late survivors on $u_A$ at fixed channel parameters. This latter dimension equals $m^2/4-m^{3/2}/4+O(m)$.

**Proposed proof**

For any fixed $\alpha<1/4$, a detector bounded everywhere by $\lfloor\alpha m^2\rfloor$ would have $L_k(\lfloor\alpha m^2\rfloor)=1$ for every $k$. This contradicts [[unital_lifetime]] for sufficiently large $m$, uniformly in the allowed rates. Thus the lower limit of the peak ratio is at least $1/4$.

For the upper bound use the tag construction in [[fourier_compression]] with $n=m$, omitting the added terminal preparations. This gives an ensemble of Choi rank at most $4+m\lceil m/4\rceil$ averaging to $V$. Each member $V'$ is unchanged on an ordinary wait. Its $F$ marginal after tracing the tag is exactly the one required by $V$, and its $H$ transmission is unchanged. Consequently $$KV'=\rho V'+hD_{(1-\bar e)\omega+\bar e\Psi}.$$ Split the last term into immediate success $h(1-\bar e)D$ and terminal failure $h\bar e D_\Psi$ by [[causal_envelope]]. The latter can be resolved into input basis components with classical descriptions. Its later success occurs on activation of the terminal direction. Each surviving $V'$ branch continues in the same width.

On initial $S$ follow the first transmission and on the activation in $Y$ use the replacement alternative or create this ensemble from the purifying emission. The independent transmission tag can be read in a basis and discarded. The ensemble decomposition of the resulting $V$ is implementable by the support isometry of [[causal_envelope]]. The resulting law is exactly [[rotating_survivors]]. On initial $Y$ the same procedure starts one transmission earlier and its successful replacements can be withheld and thinned. On $H,F,J_0$ use [[activation_eligibility]]. On $T$ wait for the first activation, then retain a purification of $F_j$ in [[balancing_survivor]]. Since $KF_j-F_{j+1}=(U_j-U_{j+1})\omega$, each step is realizable in dimension at most $d$. These sector policies give the common cumulative law [[rotating_envelope]]. The peak is at most $\max\{d,4+m\lceil m/4\rceil\}$, proving the leading fraction.

For the late reduction choose $n=\lceil m/(1+e)\rceil$. Then $G\le e$ and the zero displacement case of [[fourier_compression]] applies. Use [[permanent_compression]] at $\eta=0$. Its late fraction tends to one, and the stated expansion follows from $e=m^{-1/2}$. This provides a sufficient lower order correction and makes no claim of finite dimensional optimality for that correction.

Uses unital_lifetime, fourier_compression, permanent_compression, activation_eligibility, balancing_survivor, rotating_survivors, rotating_envelope, causal_envelope

## timing_sensitivity

corollary

For [[rotating_model]] an exact classical detector incurs cumulative deficit at most $2hS_{i-1}$ at cut $i\ge1$. On an entangled input supported on $A$, the reduced reference and system state of the canonical optimal survivor has rank at most $m+7$ at every cut. Nevertheless, the lifetime conclusion [[unital_lifetime]] is enforced by sufficiently accurate survival observations on the complete input. Exact timing with arbitrarily small positive conditional reset error alone does not enforce that conclusion.

**Proposed proof**

The delayed policy of [[rotating_envelope]] has deficit $p_i-p_{i-1}$ and the stated estimate. Its public subchannels are scalar replacements. Restricted to reference $A$, the four terms of the survivor in [[rotating_survivors]] have ranks at most $1,2,4,m$. The first three are transmitted maximally entangled lines with their tags. The fourth is uniform on the reference and pure on the system. Their supports are orthogonal. The rank bound follows. The coherent transmission common to $A$ and $C$ is required by the full input specification and is absent from a test of the $A$ marginal alone. The two statements about accuracy follow from [[unital_lifetime]] and [[accurate_announcements]] with the choice of $n$ in [[sharp_survival_scale]]. The latter conclusion allows the onset time to depend on the conditional tolerance.

Uses rotating_envelope, rotating_survivors, unital_lifetime, accurate_announcements, sharp_survival_scale

## stable_quadratic_peak

theorem

In [[finite_exchange_model]] use the normalized maximally entangled test on $A$. Let $G_i$ denote its surviving reference and system density for an arbitrary detector after tracing the detector. Put $$\epsilon_2=\|G_2-\alpha R\|_1,\qquad\epsilon_3=\|G_3-\alpha e u\otimes u_P\|_1.$$ If $\epsilon_2,\epsilon_3\le10^{-12}$, the probability on $u_A$ of retained dimension greater than $N/2$ at cut two exceeds $1/32$. In particular the worst case peak coherent dimension has order $d^2$ even among unital channels reaching equilibrium in four collisions with classical isolated optima and a fixed positive third success increment.

**Proposed proof**

Put $\epsilon=10^{-12}$. Refine the second survivors by [[private_refinement]] and project their reference and system coordinates onto the graph in $B$. The lost squared norm is at most $\epsilon$. Write $a_i$ for the projected masses and $GH_iG^*$ for their normalized graph densities, ignoring zero mass components. The ranks of $H_i$ are bounded by the actual memory dimensions and $\sum_i a_i\ge\alpha-\epsilon$.

The unprojected third success from the second survivors is the free continuation of $G_2$ minus $G_3$. Its distance from $\alpha q u\otimes\omega$ is at most $2\epsilon$ by trace norm contractivity and [[finite_exchange_envelope]]. By the probability estimate in [[private_refinement]] the projected successful $Q,P$ masses are each at most $(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$. The projected failure has $Q$ amplitude at most $2\sqrt\epsilon$ and $P$ amplitude at most $\sqrt{\alpha e+\epsilon}+\sqrt\epsilon$.

On each projected component the free terminal cross norm is $c_*a_i\delta(H_i)$, with $c_*=\sqrt{qwg}/2$. The free cross block is the sum of the selected success and failure cross blocks. Apply the cross bound of [[private_refinement]] to both outcomes, giving $$c_*\sum_i a_i\delta(H_i)\le(\sqrt{\alpha qw+2\epsilon}+\sqrt\epsilon)^2$$ $$ {}+2\sqrt\epsilon(\sqrt{\alpha e+\epsilon}+\sqrt\epsilon).$$ Here $c_*>0.005$, $w=1/1024$ and $\alpha=1/16$. The right hand side is less than $0.000054$. Hence the discrepancy sum is less than $0.18\alpha$. By [[exchange_graph]] every component of dimension at most $N/2$ costs discrepancy at least $1/2$ per unit mass. The projected mass of the higher dimension components therefore exceeds $\alpha-\epsilon-0.36\alpha>1/32$. Their actual mass is at least their projected mass. Classical record probabilities agree on the entangled test and on $u_A$.

The third success increment is $\alpha q=7/128$, independent of dimension. Since $N=d^2/8192^2$, the conclusion gives a quadratic lower order. The universal upper order is [[causal_envelope]]. The errors here are unnormalized errors of the surviving test. They give a fixed accuracy separation without implying a probability independent conditional error at rare announcements. The contrast in sensitivity between this finite collision example and [[sharp_survival_scale]] concerns different physical channels and different observation regimes.

Uses finite_exchange_envelope, exchange_graph, private_refinement, causal_envelope, sharp_survival_scale
