# Historical arguments

These are proposals from this round. Read the challenge and later corrections before reuse.

## reset_model

definition

Let $K$ be a completely positive trace preserving map on matrices over a complex Hilbert space of finite dimension $d\ge2$. Let $\omega$ be a faithful invariant density and put $D(X)=\operatorname{Tr}(X)\omega$. Each step uses a fresh copy of a specified isometric dilation. The detector receives the complete emission. Its initial apparatus is independent of the input and every reference. It acts on its memory and emissions without feedback into the system. Classical records, randomization, private discards, fresh workspace and a classical counter are free. Every quantum system crossing a cut is charged. Classical outcomes belong to standard Borel spaces with measurable instrument kernels.

Only the first success time $\tau$ is public. Exact certification requires the operation of $\tau=i$ to equal $q_iD$ for some $q_i\ge0$. Private refinements need not reset. Use the input first unnormalized Choi matrix $$J(L)=\sum_{a,b}\lvert a\rangle\langle b\rvert\otimes L(\lvert a\rangle\langle b\rvert).$$ Put $B_\omega=I\otimes\omega$ and $$p_i=\max\{p\ge0\mid J(K^i)\succeq pB_\omega\}.$$ Define $R_i=J(K^i)-p_iB_\omega$. Simultaneous exact optimality prescribes successful operation $(p_i-p_{i-1})D$ at every $i\ge1$. Isolated optimality permits a different detector for each deadline. Peak coherent dimension is the supremum over cuts of the essential supremum of the live register dimension, tested on $\omega$. Dimension one permits classical storage alone. Write $u_H$ for the uniform density on a space $H$, and $D_f(X)=\operatorname{Tr}(X)f$. An asterisk denotes adjoint. Inverses on singular supports act on their ranges. Write $\|\cdot\|$, $\|\cdot\|_1$ and $\|\cdot\|_2$ for operator, trace and Hilbert–Schmidt norms.

## mask_interpolation

lemma

Let $0<p<1/2$ be fixed. On $r_0\le n$ sites let $L$ be a Bernoulli loss mask of parameter $p$. Suppose vectors $w_L$ in a common Hilbert space satisfy $\|w_L\|\le1$ and $$|\langle w_L,w_{L'}\rangle|\le2^{|L\cap L'|-b}$$ for every pair of masks, with $b>0$. Put $a_0=p/(1-p)$, $R_0=\min(a_0/2,b/(10n))$ and $\theta_0=\ln(1/a_0)/\ln(1/R_0)$ for $n\ge1$. Then $$\|\mathbb E w_L\|\le2^{-b\theta_0/4}.$$

**Proposed proof**

Couple two masks independently across sites with correlation parameter $z$. The four probabilities for double loss, first only, second only and neither are $p^2+zp(1-p)$, $p(1-p)(1-z)$ twice, and $(1-p)^2+zp(1-p)$. Their products define a polynomial $f(z)=\mathbb E\langle w_L,w_{L'}\rangle$ extended to complex $z$. Expand the vector function in products of centered normalized Bernoulli coordinates. Only identical index sets pair, each contributing the corresponding power of $z$ times a squared coefficient norm. Thus $f(z)=\sum_jb_jz^j$ with $b_j\ge0$ and $\sum_jb_j\le1$. In particular $|f|\le1$ on the closed unit disk.

At $z=-a_0$ the double loss weight vanishes. Taking absolute values of the product formula and using the overlap bound gives $$|f(z)|\le2^{-b}(1+5p(1-p)|z+a_0|)^n.$$ The coefficient five counts a double weight for double loss and single weights for the three remaining outcomes. Put $\psi(w)=(w-a_0)/(1-a_0w)$. For $|w|\le R_0$ one has $|\psi(w)+a_0|\le2R_0$. Consequently $|f(\psi(w))|\le2^{-b}e^{b/4}\le2^{-b/2}$. On $|w|=1$ the modulus is at most one. The maximum principle on the annulus applied to the logarithm of the modulus minus the harmonic interpolation in $\ln|w|$ gives $f(0)=f(\psi(a_0))\le2^{-b\theta_0/2}$. Zeros are handled by deleting small disks and shrinking them, since the logarithm tends to minus infinity there. Independent masks correspond to $z=0$, giving $f(0)=\|\mathbb E w_L\|^2$.

## causal_envelope

theorem

Under [[reset_model]] every exact detector has cumulative success probability at most $p_i$ at time $i$, where $$p_i=\lambda_{\min}(B_\omega^{-1/2}J(K^i)B_\omega^{-1/2}).$$ One causal detector attains all these bounds with peak coherent dimension at most $d^2-1$. The minimum extended mean stopping time is $\sum_{i\ge0}(1-p_i)$. Almost sure stopping is possible precisely when $K^i\to D$, equivalently when some $p_i>0$. In this case the minimum mean is finite.

**Proposed proof**

Extend previous successes by free evolution. Since $KD=D$, their sum at time $i$ is the cumulative success probability times $D$. Forgetting outcomes gives $K^i$. Complete positivity of the remainder proves the bound. A completely positive map has positive Choi matrix by application to the unnormalized maximally entangled projector. Conversely a factorization of a positive Choi matrix into vectorized columns gives Kraus operators by reshaping the columns. Equality on matrix units determines the map. Conjugation by $B_\omega^{-1/2}$ gives the formula. Rank gives $p_0=0$.

Applying $\mathrm{id}\otimes K$ proves monotonicity and $$(\mathrm{id}\otimes K)R_i=(p_{i+1}-p_i)B_\omega+R_{i+1}.$$ Retain a purification of the failure operation. After the next emission let $F$ contain its vectorized Kraus columns and let $G$ concatenate separate factors of the two terms on the right. Then $FF^*=GG^*$. Write their common positive spectral data as $a_j,u_j$. There are orthonormal families $v_j,w_j$ with $$F=\sum_j\sqrt{a_j}u_jv_j^*,\qquad G=\sum_j\sqrt{a_j}u_jw_j^*.$$ On the occupied purifying support send the coordinatewise conjugates of $v_j$ to those of $w_j$. Enlarge the unused output space if necessary and complete the orthonormal families to an isometry on the full incoming apparatus. Measuring the two column blocks releases success or retains a purification of the next failure. This works for nonminimal dilations. A vanishing residual ends the recursion. The same construction implements any finite positive decomposition of a purified operation. Equality of operations implies equality on every reference extension. Maximality makes each nonzero residual singular, giving the asserted width.

The mean formula follows by nonnegative summation of the survival indicators. If $p_i\to1$, every nonzero $R_i/(1-p_i)$ is a channel Choi matrix of trace $d$, so $K^i\to D$. Conversely $1-p_i\le\|B_\omega^{-1}\|\|J(K^i-D)\|$. If $0<p_j<1$, write $K^j=p_jD+(1-p_j)L$. The channel $L$ fixes $\omega$, hence $LD=DL=D$. Iteration gives $1-p_{nj}\le(1-p_j)^n$. Monotonicity gives summability. The case $p_j=1$ is immediate. If every coefficient vanishes, the upper bound excludes almost sure stopping. Finally, any history event has a positive input effect. Its vanishing expectation on a faithful density forces that effect to vanish, proving independence of the faithful test used for the peak convention.

The single decomposition argument is the finite dimensional purifying realization of [@raginsky], supplied preprint, pp. 7–8, Theorems 3.1 and 3.3. The recursion inherited from the supplied calculations imposes the required emission times directly.

Uses reset_model

## fixed_target_distinction

proposition

The prescribed stationary coefficient of [[reset_model]] can be strictly smaller than the coefficient optimized over arbitrary replacement densities.

**Proposed proof**

Measure in a binary basis and prepare the classical distribution given by the corresponding row of the transition matrix with rows $(1/10,9/10)$ and $(3/5,2/5)$. The stationary distribution is $(2/5,3/5)$. The smallest entrywise ratio to this distribution is $1/4$. Dephasing a dominated replacement preserves domination and mass. The largest common mass is therefore the sum of the column minima, equal to $1/2$, attained by normalizing these minima. The fixed target program is the singleton specialization of [@doeblin], supplied arXiv v2, p. 11, equation (V.10). The unrestricted positive program is given in [@exclusion], supplied arXiv v3, p. 15, Definition 7, and p. 42, equation (6.22).

Uses reset_model

## reported_register

definition

A register consists of $n$ qubits. Independently at each site the carrier is clean, erased or phase noisy with respective fixed probabilities $a,\nu,s$, where $a>\nu>0$, $s\ge0$ and $a+\nu+s=1$. The detector receives the flags after encoding. Each noisy coordinate undergoes the diagonal phase flip $\operatorname{diag}(1,-1)$ independently with probability $0<\eta<1/2$. A fresh classical report with at most $M\ge1$ values may depend stochastically on the flags, the hidden phase string and preceding classical information. Conditional on these data its generation is independent of the encoded state and all other detector side information. No shared entanglement, quantum bypass or feedback to a sender retaining quantum information is allowed. Forward classical records produced before the independent noise are free.

Let $L$ be the erased set, $l=|L|$, $f$ the number of noisy positions and $z$ their phase string. Put $\pi_f(z)=\eta^{|z|}(1-\eta)^{f-|z|}$ and $$R_n=n-2l,\qquad I_n=R_n+\log_2\pi_f(z),$$ $$T_n=\min(R_n,I_n+\log_2 M).$$ Let $F_n(j,M)$ be the supremum of entanglement fidelity for transmitting $j$ logical qubits, optimizing encoders, reports and decoders. Fidelity is the expectation of the normalized maximally entangled projector after transmitting half of its pure state. The storage version uses fresh independent registers at successive live cuts, with all quantum information crossing each cut sent through the register.

Uses reset_model

## rotated_graph

lemma

Let $p=2^r$ and $t=2r^2$ for sufficiently large integer $r$. There are distinct $r$ qubit Pauli matrices $W_1,\ldots,W_t$ whose conjugation average $\mathcal A$ contracts the Hilbert–Schmidt norm of traceless matrices by a factor at most $\lambda_r=2/\sqrt r$. The same bound holds with arbitrary spectator coefficients on the subspace of zero partial trace over the acted-on factor. For $F=O=\mathbb C^p$ define $$G_t v=t^{-1/2}\sum_{i=1}^t\lvert i\rangle(W_i\otimes I)v.$$ Its normalized range projection is the normalized Choi density of a channel $V_t$ with output $B=\mathbb C^t\otimes O$. Dephasing the label or replacing the output gives $D_{u_B}$ after $V_t$, and $V_t(u_F)=u_B$.

**Proposed proof**

Choose the Paulis independently and uniformly modulo scalar phases. For each nonidentity Pauli the conjugation sign is a fair sign. The exponential Markov inequality and $(e^z+e^{-z})/2\le e^{z^2/2}$ give probability at most $2e^{-t\lambda^2/2}$ that its mean sign exceeds $\lambda$ in absolute value. A union bound at $\lambda=2/\sqrt r$ gives $2\cdot4^re^{-4r}$. The repeat probability is at most $t(t-1)/(2\cdot4^r)$. Their sum is below one for large $r$. Expansion in the normalized Pauli basis with spectator matrix coefficients proves the contraction, also for the adjoint average. The diagonal label blocks of the normalized projection are $I/(tp^2)$, proving the reference marginal and dephasing assertion. The off diagonal reference traces vanish by Pauli orthogonality. Thus the uniform input gives the uniform output.

Uses reset_model

## survivor_tree

proposition

Fix a finite horizon and prescribed public successful operations under [[reset_model]]. A realization of coherent dimension at most $r$ exists exactly when there is a measurable tree of positive Choi matrices with root $J(\mathrm{id})$ satisfying the following conditions. At a live node $v$ of matrix $X_v$, a probability kernel $\mu_v$ on private labels, a positive successful matrix $Y_v$ and positive survivor densities $X_{v,w}$ satisfy $$(\mathrm{id}\otimes K)X_v=Y_v+\int X_{v,w}\,d\mu_v(w).$$ Every live child has rank at most $r$ almost everywhere. At each level the integral of the successful matrices against the preceding product of kernels equals the prescribed public Choi matrix. A consistent infinite tree implements the corresponding infinite law.

**Proposed proof**

Resolve the independent initial apparatus and private discards into Kraus coordinates mathematically. Apply the detector to a maximally entangled input and reference. On each refined live history the memory coordinates give a purification of its Choi density. Their number bounds its rank. Continue the unchanged physical instrument on the refinements. Forgetting the next outcomes gives the node equality. Integration restores the public operation. A dominating kernel is obtained by normalizing the survivor trace measure at each node of positive mass. At zero mass use zero densities. Polarization of the finitely many matrix entries gives measurable densities, positive almost everywhere by testing a countable dense set of vectors.

Conversely retain the purification of a selected matrix and its classical label. Measurable factors can be chosen by ordering eigenvalues and applying Gram–Schmidt to the projected coordinate vectors in each eigenspace. The factorization of the integral uses square integrable column coordinates over the label space. The equality at the node gives the support isometry of [[causal_envelope]] into the direct sum of successful and surviving coordinates. The incoming occupied support is finite dimensional. Extend the isometry by unused coordinates. Compressing label projections gives a normalized instrument, retaining the corresponding survivor coordinates. Iteration gives the claimed physical realization. A consistent infinite tree specifies instruments directly at each finite history.

For finite classical refinements the fixed strategy criterion of [@memory], supplied preprint, pp. 5–6, Proposition 3 and Theorem 3, requires nested positive refinements with deterministic continuations and bounded prefix rank. Exposing emissions and timely public flags as free detector wires and completing stopped paths by dummy continuations allows such a realization to be connected to the dilation. Refining its private discards gives the tree above. In the reverse direction the support extensions just constructed define a detector on arbitrary free inputs. Its refined prefixes have at most the prescribed number of purifying coordinates and its future instruments are deterministic after summing outcomes. It therefore supplies a compatible fixed strategy of the required cost. This direction can change the detector on free inputs. The optimization fixes only the operations after connection. No interchange of an infinite horizon limit and a minimum is required.

Uses reset_model, causal_envelope

## exchange_graph

lemma

Let $m\ge16$, $N=m^2$, $u=I_m/m$, $B=\mathbb C^2\otimes O$ and $F=O=\mathbb C^m$. Let $S$ exchange $F,O$ and $Z=F\otimes O$. With the bit on the output define $$Gv=(\lvert0\rangle v+\lvert1\rangle Sv)/\sqrt2.$$ There is a channel $V$ with $R=J(V)/m=GG^*/N$. Let $E$ dephase the output bit and $T$ replace the output by $u_B$. Both $EV$ and $TV$ prepare $u_B$, and $s_0=V(u)\preceq3u_B/2$.

For a normalized density $\xi$ on $FBL$ with arbitrary inaccessible spectator $L$, put $\rho=(\mathrm{id}_{FL}\otimes E)\xi$, with factors reordered, and $$\delta=\|\rho-\xi_{FL}\otimes u_B\|_1,\qquad v=\operatorname{Tr}(((I-GG^*)\otimes I_L)\xi).$$ Then $$\|\rho-u_F\otimes u_B\otimes\xi_L\|_1\le2\delta+4\sqrt v.$$

**Proposed proof**

The diagonal bit blocks of $R$ are $I/(2N)$. Its reference marginal is $u$, proving the channel assertion by Choi factorization. Dephasing yields $u\otimes u_B$. Taking the reference trace of the off diagonal blocks gives $s_0=(I_2+X_2/m)\otimes u/2$, where $X_2$ exchanges the bit coordinates.

Let $J$ flip the bit and exchange $F,O$. Its positive eigenspace is the range of $G$. For a positive block matrix with diagonal blocks $A,B'$ and cross block $C$, factor its rows as $H_1,H_2$. Then $C=H_1H_2^*$ and $\|C\|_1\le\sqrt{\operatorname{Tr}(A)\operatorname{Tr}(B')}$ by Hilbert–Schmidt Cauchy–Schwarz. Applied to the eigenspaces of $J$ this gives $\|\xi-J\xi J\|_1\le4\sqrt{v(1-v)}$. Taking marginals gives $\|\xi_{FL}-\xi_{OL}\|_1\le4\sqrt v$. Tracing the reference and bit in the definition of $\delta$ bounds $\|\xi_{OL}-u\otimes\xi_L\|_1$ by $\delta$. The triangle inequality proves the estimate.

Uses reset_model, causal_envelope

## reported_mask_bound

lemma

In [[reported_register]] condition on the noisy positions and a pure encoding refinement $v$ on a reference $Z$ of dimension $2^j$ and the carriers. For $b>0$ put $A=\{T_n\le j-b\}$. Grant knowledge of $A$ to the decoder. For every mask and report with positive joint conditional probability of $A$, purify the conditional phase channel and let $H$ be the resulting marginal on $Z$ and the inaccessible erasure and phase environment $L'$. Put $U=u_Z\otimes H_{L'}$. Then $$\mathbb E[1_A\|\sqrt H\sqrt U\|_1]\le2^{-b\theta_0/4},$$ with $p=\nu/(a+\nu)$ and $\theta_0$ as in [[mask_interpolation]]. The expectation includes the conditional report distribution. The estimate is uniform over encoders, report kernels, logical dimensions and noisy positions.

**Proposed proof**

For fixed erasure mask $L$ write $q_y=\Pr(A,y\mid L)$ and let $\pi_y$ be the conditional phase distribution on $A,y,L$. Omit zero weights. With the noisy positions already fixed, $$\sum_yq_y\|\pi_y\|_\infty\le2^{j-b-R_n}.$$ When $R_n\le j-b$ use total probability. Otherwise an adverse string satisfies $\pi_f(z)\le2^{j-b-R_n}/M$, and multiplying its probability by the report kernel cannot increase it. Summing the maximum joint mass over at most $M$ reports proves the inequality.

The conditional phase channel appends to computational coordinate $x$ of the noisy carriers the unit environment vector $$\phi_x=\sum_z\sqrt{\pi_y(z)}(-1)^{x\cdot z}\lvert z\rangle.$$ Binary character orthogonality gives $\sum_x\phi_x\phi_x^*\preceq2^f\|\pi_y\|_\infty I$. For the resulting purified vector choose a vector with marginal dominated by $U$ on $ZL'$ and overlap $\|\sqrt H\sqrt U\|_1$. Indeed if the original amplitude matrix is $A_0$, maximize its real trace pairing with $\sqrt U C$ over rectangular contractions $C$. Singular value decomposition gives the maximum $\|A_0^*\sqrt U\|_1$. The maximizing vector has norm at most one.

Pull this vector back through the phase isometry. For each computational coordinate $x$ its marginal on reference and erased carriers is dominated by $u_Z\otimes\sigma_{Lyx}$, where $\sigma_{Lyx}$ compresses $H_{L'}$ against $\phi_x$ on the phase environment. Projecting onto the accessible coordinate before tracing can only decrease the marginal, proving this domination. Average the pulled vectors with weights $q_y$, adding zero for missing weight, to obtain $w_L$. Convexity of the outer product preserves the slice domination with $S_{Lx}=\sum_yq_y\sigma_{Lyx}$. Hence $$\sum_x\operatorname{Tr}S_{Lx}\le2^{f+j-b-R_n}.$$

For two masks assign their common losses to the first, giving disjoint lost systems $A_1=L$ and $A_2=L'\setminus L$. Partial trace preserves the respective dominations. At fixed $x$ the remaining common complement has dimension $D_0=2^{n-f-|L\cup L'|}$. Diagonalize the two dominating spectator matrices with eigenvalues $a_i,b_k$. The reference-valued entries of the two slices can be written $\sqrt{a_i/2^j}g_{ikc}$ and $\sqrt{b_k/2^j}h_{ikc}$ for a complement coordinate $c$. Null eigenspaces give zero entries. Conjugating each column outer product by the inverse square root of its dominating marginal gives $\sum_i\|g_{ikc}\|^2\le1$ and $\sum_k\|h_{ikc}\|^2\le1$. Cauchy–Schwarz bounds the slice overlap by $D_0\sqrt{\operatorname{Tr}S_{Lx}\operatorname{Tr}S_{L'x}}/2^j$. Summing over $x$ gives $$|\langle w_L,w_{L'}\rangle|\le2^{n-f-|L\cup L'|-j}2^{f+j-b-(R_n+R_n')/2}$$ $$ {}=2^{|L\cap L'|-b}.$$ Here $R_n'=n-2|L'|$. The negative sign on the averaged carrier score is essential.

Conditional on the noisy positions the other losses are independent with probability $p$. Apply [[mask_interpolation]]. Pairing the mean vector with the original unit encoding gives precisely the integrated adverse root fidelity. No division by the probability of the adverse event is used.

Uses reported_register, mask_interpolation

## finite_exchange_model

definition

Take integers $m\ge16$ and $8192m\le d\le8704m$. Use [[exchange_graph]] and equilibrium $\omega=I/d$. Orthogonal sectors $A,Y,B,X,Q,P,T_0$ have dimensions $m,2m,2m,12m,8m,8m,d-33m$. Put $x=m/d$, $y=2x$, $j=12x$, $w=8x$, $t_0=1-33x$, $\alpha=1/16$, $\lambda_F=15/16$, $q=7/8$, $e=1-q$, $h=qw$ and $g=e+h$. Put $\omega_0=\omega-w(u_Q+u_P)$. Identify $Y$ with the input of $V$ and a two dimensional tag, $X$ with $B$ and a six dimensional tag, and $Q,P$ with $B$ and a four dimensional tag. Put $C=(E+T)/2$ and $Z_0=(E-T)/2$. Append a uniform four dimensional tag to obtain $C_4,Z_4$.

For $a,b>0$ and $\varepsilon\in\{-1,1\}$ let $L(a,b,\varepsilon)$ have diagonal blocks $aC_4,bC_4$ on $Q,P$ and both off diagonal blocks $\varepsilon\sqrt{ab}Z_4$. Define $$W=D_{q\omega_0}+L(h,g,1),\qquad W_X=L(9/16,7/16,-1)\operatorname{Tr}_{\mathrm{tag}}.$$ The collision channel measures the input sector. From $A$ transmit identically to $Y$ with a uniform tag. From $Y$ discard the tag and apply $\lambda_FD+\alpha V$. From $B,X$ use $W,W_X$. From $Q,P$ prepare $\omega$. From $T_0$ prepare $\theta_0$ defined by $$t_0(\theta_0-\omega)=x(\omega-u_Y)+y\alpha(\omega-s_0)$$ $$ {}+2xe(\omega-u_P)+j(\omega-\sigma_X),$$ where $\sigma_X=(9u_Q+7u_P)/16$. All preparation rules extend linearly by input trace. Every collision uses a fresh complete isometric dilation.

Uses reset_model, exchange_graph

## reported_transmission

theorem

Under [[reported_register]], uniformly over integers $j\ge0$ and $M\ge1$, $$F_n(j,M)=\Pr(T_n\ge j)+O((\ln n)^2/\sqrt n).$$ The constant may depend on the fixed noise parameters. In particular for pure erasure with probability $0<\nu<1/2$, putting $C=1-2\nu$ and $V=4\nu(1-\nu)$ gives $$F_n(j,1)=\Phi((nC-j)/\sqrt{nV})+o(1)$$ uniformly in $j$, where $\Phi$ is the standard normal distribution function.

**Proposed proof**

Refine the encoder on half of a maximally entangled input into pure normalized vectors and grant the refinement labels to the decoder. These labels precede the independent noise. On an adverse conditional component of [[reported_mask_bound]], dilate the decoder by an isometry $V_0$ on accessible coordinates. Let $\Pi$ project the reference and decoded output onto the target maximally entangled vector. The projected vector $\Pi V_0v$ has marginal $u_Z\otimes\tau$ on $ZL'$, with $\tau\preceq H_{L'}$ because tracing the target coordinates kills the cross terms between $\Pi$ and its complement. Pullback by $V_0^*$ contracts only the complementary coordinates. The conditional fidelity is consequently at most the polar maximum $\|\sqrt H\sqrt U\|_1$ in [[reported_mask_bound]]. Outside the adverse event use the bound one. Averaging gives $$F_n(j,M)\le\Pr(T_n>j-b)+2^{-b\theta_0/4}.$$

For the reverse bound take $1\le j\le n$. Represent Pauli operators modulo phase by binary vectors of length $2n$, with alternating pairing $[(x,y),(x',y')]=x\cdot y'+y\cdot x'$. Choose uniformly a totally isotropic subspace of dimension $n-j$. The simultaneous positive eigenspace of commuting Hermitian representatives of a basis has dimension $2^j$, since the expansion of the product of the positive eigenprojections has only one term of nonzero trace. A nonzero Pauli difference belongs to the orthogonal complement of the isotropic subspace with probability $(2^{n+j}-1)/(2^{2n}-1)\le2^{j-n}$. This follows by transitivity on nonzero vectors, obtained by extending paired vectors to symplectic bases, and counting nonzero vectors in the orthogonal complement. Distinct syndromes give orthogonal translated code spaces. A union bound thus controls the probability of a competing error for any actual allowed error.

For a mask with $R_n\ge j+b$ allow the strings satisfying $I_n+\log_2M\ge j+b$. Their number is at most $M2^{R_n-j-b}$ because each has conditional probability at least $2^{j+b-R_n}/M$. Partition them evenly among $M$ reports, assigning other strings arbitrarily. Each class has at most $2^{R_n-j-b}+1$ allowed strings. Fill erased coordinates with independent uniform qubits, which is the average over the $4^l$ Pauli errors there by Pauli expansion. For an allowed actual error the mean syndrome collision probability is at most $2^{j-n+2l}(2^{R_n-j-b}+1)\le2^{1-b}$. Undo a unique allowed candidate and use any output otherwise. Averaging fixes a deterministic encoding with fidelity at least $\Pr(T_n\ge j+b)-2^{1-b}$.

Take $b=C_0(\ln n)^2$ for a sufficiently large fixed constant. The interpolation remainder is $O(n^{-1})$ since $\theta_0$ is bounded below by a positive constant times $1/\ln n$. Conditional on the noisy positions and phase string, $T_n$ is a translate of minus twice a binomial variable of parameters $n-f,p$. The probability of $n-f<(a+\nu)n/2$ is $O(n^{-1})$ by Chebyshev's inequality. Otherwise the largest binomial atom is $O(n^{-1/2})$. To see this, the ratio of adjacent probabilities is $(N_0-i)p/((i+1)(1-p))$ for $N_0=n-f$. A mode is within one of $N_0p$, and summing logarithmic ratios within $\sqrt{N_0}$ of the mode bounds them by a constant. Thus at least a constant multiple of $\sqrt{N_0}$ atoms have mass comparable to the mode. The interval of width $2b$ has probability $O(b/\sqrt n)$ uniformly in its center and the report budget. This removes the shifts. For $j=0$ fidelity is one, while $\Pr(T_n<0)$ tends to zero at least as fast as $O(n^{-1})$ by the positive mean of $I_n$ and Chebyshev's inequality. For $j>n$ use the converse and $T_n\le n$ with the same interval estimate.

For pure erasure $T_n=n-2l$. The centered independent summands have variance $V$. Their normalized characteristic function tends to $e^{-t^2/2}$ by the second order Taylor expansion with bounded third moments. Adding an independent Gaussian of variance $\delta^2$ gives integrable Fourier transforms and convergence of the smoothed densities on bounded intervals by dominated convergence. Uniform second moment bounds control the tails. Removing the Gaussian by shifting thresholds by $\sqrt\delta$ incurs probability at most $\delta$ by Chebyshev's inequality. Letting $\delta$ decrease to zero proves convergence of the distribution functions. A finite grid and monotonicity give uniform convergence because the Gaussian distribution function is continuous. This proves the stated profile without an assumption on a typical encoder.

Uses reported_register, reported_mask_bound

## finite_exchange_envelope

theorem

The channel in [[finite_exchange_model]] is unital and satisfies $K^4=D$. Its optimal coefficients from deadline zero through four are $0,0,\lambda_F,\lambda_F+\alpha q,1$. Every isolated deadline admits a classical optimal detector. Simultaneous exact optimality is possible with peak coherent dimension $N=m^2$, used only at the second cut on initial sector $A$.

**Proposed proof**

Attach the sector vectors with coordinates $(\sqrt a,\varepsilon\sqrt b)/\sqrt2$ and $(\sqrt a,-\varepsilon\sqrt b)/\sqrt2$ to the outputs of $E,T$, append the uniform tag and add the two maps. This realizes $L$ as a completely positive map of trace multiplier $a+b$. The preparation equation cancels the stationary deviations since $WV$ prepares $q\omega+eu_P$, $W(u_B)=q\omega+eu_P$ and $W_X(u_X)=\sigma_X$. The negative relative contributions to $t_0(\theta_0-\omega)$ on $Y,B,Q,P$ are bounded respectively by $1/2,3\alpha/2,27/32,e/4+21/32$. These sectors are disjoint. Consequently $t_0\theta_0\succeq0.15\omega$. Its trace is $t_0$, proving positivity and stationarity.

After $W$ or $W_X$ one further collision gives replacement. It removes the terminal cross blocks and resets $Q,P$, while $K\omega_0=(1-2w)\omega$. On $A$ accept the replacement at two and retain a purification of $V$ of dimension $N$. At three split its continuation into $qD$ and replacement by $eu_P$ using [[causal_envelope]]. The failed output lies in $P$ and resets at four without stored quantum information. Testing the free probability of $Q$ on initial $A$ gives the upper witnesses $0,\lambda_Fw,(\lambda_F+\alpha q)w$ at the first three deadlines.

On $B,X$ all mass is eligible at two. On $Y$ the first replacement is eligible at two and the remaining mass at three. Initial $Q,P$ are replaced at one. Withholding scalar replacements, which remain stationary, gives the required schedule in each case.

On $T_0$ put $F_i=K^{i-1}\theta_0-p_i'\omega$ for the proposed coefficients. Substitution gives $$F_2=\alpha\omega+[\alpha x(\omega-s_0)+\alpha ye(\omega-u_P)]/t_0,$$ $$F_3=\alpha e[\omega+x(\omega-u_P)/t_0],\qquad F_4=0.$$ Since $xs_0\preceq3\omega/4$ and $xu_P\preceq\omega/8$, one has $0\preceq F_2\preceq1.001\alpha\omega$ and $0\preceq F_3\preceq1.001\alpha e\omega$. The returning masses satisfy $\theta_0(T_0)\ge t_0$ and $F_2(T_0)\ge t_0\alpha$, where parentheses denote sector mass. The first returning preparation therefore supplies $F_2$ and the next supplies $F_3$, since $0.15>1.001e$. A preparation partner realizes each positive subdensity by conjugating with the inverse square root of the available density on its support and transposing the resulting effect. The block diagonal preparations allow the returning sector to be recorded classically. Accept the complement at each step. This also proves the fourth collision identity on every initial sector.

For isolated classical attainment only deadline three on $A$ needs a different construction. Choose uniformly a vector $v$ in an orthonormal basis of the graph range. In $X$ use its corresponding vector $v_X$ with an independent uniform tag basis vector and a random sign on the second bit coordinate. The average outer product of $v_X$ is $u\otimes u_X$. The dephased and replacement images agree individually with those of $v$ after tracing the tag. Put $\kappa=16\alpha\sqrt{hg}/\sqrt{63}$. The inequality $\kappa\le\lambda_Fj$ reduces to $g\le1296\lambda_F^2x$, which holds since $g\le1/8+7/8192$ and $x\ge1/8704$.

At two use the signed ensemble $\sqrt\alpha v\pm\sqrt\kappa v_X$ with equal signs. Its mean outer product is $\alpha R+\kappa u\otimes u_X$. Complete the remaining positive replacement by a pure ensemble. The second emission realizes this decomposition by [[causal_envelope]] after measurement of the independent first tag. Only classical descriptions cross the cut. At three the terminal cross blocks cancel because $\kappa\sqrt{63}/16=\alpha\sqrt{hg}$. The available $P$ block dominates $\alpha e(\mathrm{id}\otimes C_4)(vv^*)$. Select this failure on the current purification. Accept all unpaired components. The averaged failure is $\alpha e u\otimes u_P$, giving the required pooled successful operation. The other isolated deadlines use the replacement flag or certain success. Measurement of the initial sector removes input cross blocks, so the sector policies combine on arbitrary reference extensions.

Uses finite_exchange_model, exchange_graph, causal_envelope

## report_transition

corollary

Suppose $s>0$ in [[reported_register]]. Put $H_2(\eta)=-\eta\log_2\eta-(1-\eta)\log_2(1-\eta)$. If $\log_2M=nsH_2(\eta)+y\sqrt n+O(1)$ and $j=n(1-2\nu)+z\sqrt n+O(1)$ for fixed real $y,z$, then $$F_n(j,M)\longrightarrow\Pr(G_R\ge z,G_I\ge z-y).$$ Here $(G_R,G_I)$ is a centered Gaussian pair with covariance equal to that of the one-carrier scores contributing to $(R_n,I_n)$. The score pairs are $(1,1)$ on a clean carrier, $(-1,-1)$ on an erased carrier and $(1,1+\log_2\pi_1(z'))$ on a noisy carrier with flip indicator $z'$.

**Proposed proof**

The respective one-carrier means are $1-2\nu$ and $1-2\nu-sH_2(\eta)$. Every fixed linear combination of the centered scores has the scalar Gaussian limit by the bounded summand argument in [[reported_transmission]], with a constant limit in a zero variance direction. Equivalently the joint characteristic functions converge to the centered Gaussian characteristic function. The same Gaussian smoothing argument in two dimensions gives convergence on rectangles whose boundaries have zero limiting probability. Both marginal variances are positive under the stated assumptions. The event $T_n\ge j$ is the intersection of $R_n\ge j$ and $I_n+\log_2M\ge j$. Substitution and [[reported_transmission]] give the limit.

Uses reported_transmission, reported_register

## rotated_terminal_bound

lemma

Use the terminal rule $W$ of [[finite_exchange_model]] with the graph of [[rotated_graph]], dephasing its full label. For a normalized graph component with inverse image density $H$ on $FOL$, where $L$ is an inaccessible spectator, put $U=u_{FO}\otimes H_L$. Any positive selected failure dominated by the full free continuation and having zero $Q$ mass has $P$ mass at most $$2g(\|\sqrt H\sqrt U\|_1+\lambda_r).$$

**Proposed proof**

Put $M_0=(\mathcal A\otimes\mathrm{id}_L)(H_{FL})$. Dephase the terminal label, trace the independent tag and undo $W_i$ on the reference in the mathematical calculation for block $i$. Put $D_i=W_i^*M_0W_i\otimes u_O$ with factors reordered. The free diagonal blocks on $Q,P$ are $h(H+D_i)/(2t)$ and $g(H+D_i)/(2t)$, with cross block $\sqrt{hg}(H-D_i)/(2t)$. Positive failure of zero $Q$ mass has zero cross block. Apply the row operator with entries $-\sqrt{g/h}(2X-I)$ and $I$ to the domination. The selected $P$ block is unchanged. Taking $X$ to be the positive spectral projection of $H-D_i$ bounds its trace by $$\frac{2g}{t}\left(1-\|H-D_i\|_1/2\right).$$ For positive densities $A,B$, testing $A-B$ against the sign of $\sqrt A-\sqrt B$ gives $$\|A-B\|_1\ge\operatorname{Tr}(|\sqrt A-\sqrt B|(\sqrt A+\sqrt B)).$$ In an eigenbasis of the difference the last trace is at least $\operatorname{Tr}(\sqrt A-\sqrt B)^2$. Thus the parenthesis is bounded by $\operatorname{Tr}(\sqrt H\sqrt{D_i})$.

The average of $\sqrt{D_i}$ is the adjoint conjugation average of $Y=\sqrt{M_0}\otimes I_O/\sqrt p$. Its deviation in Hilbert–Schmidt norm from the projection onto matrices scalar on $F$ is at most $\lambda_r$, since $\|Y\|_2=1$. That projection equals $I_F/p\otimes\operatorname{Tr}_F(\sqrt{M_0})\otimes I_O/\sqrt p$. Averaging conjugation by a complete Pauli basis and expanding the positive mean squared deviation gives $[\operatorname{Tr}_F(B)/p]^2\preceq\operatorname{Tr}_F(B^2)/p$ for positive $B$. Hence $(\operatorname{Tr}_F\sqrt{M_0})^2\preceq pH_L$. Positive square root order bounds the scalar projection by $\sqrt U$. This order follows by integrating $X(X+sI)^{-1}$ against $s^{-1/2}/\pi$ for $s>0$ in the scalar spectral formula for $\sqrt X$. Pairing with $\sqrt H$ and applying Hilbert–Schmidt Cauchy–Schwarz proves the assertion after summation. All bounds are independent of the spectator dimension.

Uses rotated_graph, finite_exchange_model

## double_transmission_model

definition

Take $p=2^r$, $t=2r^2$, $m=tp/2$ and $d=8192m$ for sufficiently large integer $r$. Construct two disjoint copies of the six sectors $A,Y,B,X,Q,P$ of [[finite_exchange_model]], with common equilibrium $I/d$ and remaining sector $T_0$ of weight $t_0=1-66/8192$. In copy one use the original exchange graph. In copy two identify $A$ with a $p$ dimensional input and a tag of dimension $t/2$. Discard this tag and transmit the logical input to $Y$ with a uniform tag of dimension $t$. Discard that tag before applying $V_t$ of [[rotated_graph]]. The output $B$ has dimension $tp=2m$. Dephase its full label in the terminal rule. The auxiliary and terminal tags retain their original dimensions.

All remaining rules act in their respective copies with $x=1/8192$, $y=2x$, $j=12x$, $w=8x$ and the original $\alpha,\lambda_F,q,e,h,g$. Use $\omega_{0,i}=\omega-w(u_{Q_i}+u_{P_i})$ in copy $i$. Define the returning preparation by $$t_0(\theta_0-\omega)=\sum_{i=1}^2 A_i,$$ where the preparation deviations are $$A_i=x(\omega-u_{Y_i})+y\alpha(\omega-s_{0,i})$$ $$ {}+2xe(\omega-u_{P_i})+j(\omega-\sigma_{X_i}).$$ The initial sector measurement and complete emission access are unchanged. The register between live decisions consists of $n$ carriers of [[reported_register]].

Uses finite_exchange_model, rotated_graph, reported_register

## partial_recovery_example

proposition

For the original two-coordinate graph of [[exchange_graph]] there are pure encodings with an inaccessible subsystem for which the root fidelity of the inverse graph density with the uniform product tends to zero, while a terminal failure of zero $Q$ mass selects half the available $P$ mass. Thus the full adverse probability charge used for the enlarged experiment does not follow from vanishing product fidelity alone in the original experiment.

**Proposed proof**

Let $m$ tend to infinity through powers of two. Encode the purification basis by the isometry $$\lvert i j\rangle\longmapsto(\lvert0,i\rangle\lvert j\rangle+\lvert1,j\rangle\lvert i\rangle)/\sqrt2.$$ Orthogonality of the two flags verifies the isometry. Lose the last register. Let $A_i$ be the maximally entangled density on graph factor $i$ and the lost register, tensored with the uniform density on the other graph factor. Tracing the accessible coordinates gives $H=(A_1+A_2)/2$. The lost marginal is uniform. Its product comparison with the uniform graph density is uniform in dimension $m^3$, whereas $H$ has rank at most $2m$. Cauchy–Schwarz on its eigenvalues bounds the root fidelity by $\sqrt2/m$.

Identify the two graph factors and put $M_0=(H_{FL}+H_{OL})/2$. Let $D_i$ be $M_0$ on factor $i$ and the loss, tensored with the uniform density on the other factor. Dephase the terminal bit and undo the exchange in the second block for the calculation. The free $Q,P$ diagonal blocks in bit $i$ are $h(H+D_i)/4$ and $g(H+D_i)/4$, with cross block $\sqrt{hg}(H-D_i)/4$. One has $H\succeq A_i/2$ and $D_i\succeq A_i/2$ because $M_0$ is the average of a maximally entangled density and a uniform product density. The terminal block is a sum of positive terms linear in $H$ and $D_i$ separately. Replacing both by $A_i/2$ gives a positive lower block with zero cross term and $P$ diagonal $gA_i/4$. This diagonal alone is a selectable failure. Summing over both bits gives mass $g/2$. The independent tag can be restored throughout. The accessible register and fresh emission purify the reference, system and lost subsystem, so [[causal_envelope]] implements the split. This example concerns one loss pattern and supplies no simultaneous random-mask coding theorem.

Uses exchange_graph, finite_exchange_model, causal_envelope

## quadratic_storage

theorem

In [[finite_exchange_model]] every simultaneously optimal exact detector on input $u_A$ retains coherent dimension greater than $N/2$ at cut two with probability greater than $1/32$. The conclusion persists if the unnormalized surviving densities $G_2,G_3$ on a normalized maximally entangled test between $F$ and $A$ satisfy $$\|G_2-\alpha R\|_1\le10^{-12},\qquad\|G_3-\alpha e u\otimes u_P\|_1\le10^{-12}.$$ Consequently the worst case peak dimension among channels with classical isolated optima and $K^4=D$ has order $d^2$.

**Proposed proof**

Refine the surviving instrument into pure contributions as in [[survivor_tree]], propagating the actual continuation on each refinement. Let $b$ be the second mass in $B$, $o$ its exterior mass and $\mu$ its mass in $B$ orthogonal to the graph. Write $s_P$ for third success mass on $P$ and $f_Q$ for third failure mass on $Q$. With $\epsilon=10^{-12}$ the hypotheses imply $b\ge\alpha-\epsilon$, $o,\mu,f_Q\le\epsilon$ and $s_P\le\alpha h+2\epsilon$. The last inequality follows by subtracting the third survivor from the free continuation of the second and using trace norm contractivity.

Project the refined pure components onto $B$ and normalize the resulting ensemble by $b$. On each normalized component use $\delta,v$ of [[exchange_graph]] with trivial spectator. Denote its selected success on $P$ and failure on $Q$ by $s',f'$. The free terminal cross norm is $\sqrt{hg}\delta/2$ and its two diagonal masses are $h,g$. The successful and failed cross blocks sum to the free one. The positive block inequality in [[exchange_graph]] therefore gives $$\delta\le2(\sqrt{s'/g}+\sqrt{f'/h}).$$ Stacking the pure components in orthogonal summands, the projection loses squared norm $o$. A continuation event acts by a contraction on this stack. The reverse triangle inequality gives $$\sqrt{b\mathbb E s'}\le\sqrt{s_P}+\sqrt o,\qquad\sqrt{b\mathbb E f'}\le\sqrt{f_Q}+\sqrt o.$$ Also $\mathbb E v=\mu/b$. These estimates hold for measurable refinements by integration.

Let $D'$ be the trace distance without the factor $1/2$ on the left of [[exchange_graph]]. Its square mean is bounded by $$\sqrt{\mathbb E(D')^2}\le4B_0/\sqrt b,$$ $$B_0=\frac{\sqrt{\alpha h+2\epsilon}+\sqrt\epsilon}{\sqrt g}+\frac{2\sqrt\epsilon}{\sqrt h}+\sqrt\epsilon.$$ Using $7/8704\le h\le7/8192$ gives a bound below $0.34$. A refined component of actual width at most $N/2$ has density rank at most $N/2$ after the sector projection. Bit dephasing doubles rank at most. The comparison density is uniform in dimension $2N$. Testing the kernel of the dephased density gives $D'\ge1$. Thus the fraction of projected mass at width at most $N/2$ is below $0.34^2$. The actual probability of larger width is at least $b(1-0.34^2)>1/32$. The input marginal of the entangled test is $u_A$, so the same private history probabilities hold on that preparation.

Exact simultaneous optimality gives the displayed survivor identities with zero error. For every sufficiently large $d$ choose $m=\lfloor d/8192\rfloor$, which satisfies the dimension restrictions. The lower order follows from the probability estimate and the upper order from [[causal_envelope]]. Deterministic stopping at four would instead require no quantum memory, since $K^4=D$. It fails the prescribed earlier deadlines.

Uses survivor_tree, exchange_graph, finite_exchange_envelope, causal_envelope

## pooled_recovery

proposition

In [[finite_exchange_model]] suppose a register procedure stores the graph purification at the second cut. It has an identifiable rejection event of probability $\beta$ independent of the encoded information. On acceptance it restores the purification exactly. On either event tracing the register preserves the external marginal up to the probability of that event. If $\beta\le h/g$, the entire simultaneously optimal exact law is attainable.

**Proposed proof**

Use the policy of [[finite_exchange_envelope]]. On rejection accept the whole graph contribution at three. On acceptance its free continuation prepares $q\omega+eu_P$, with available $P$ mass $g$. Since $e/(1-\beta)\le g$, select failure $eu_P/(1-\beta)$ on each accepted graph contribution by [[causal_envelope]]. Pooling gives exactly $eu_P$ as failure and $q\omega$ as success per unit graph operation. The failure resets at four. All other sectors retain their classical policies. The construction does not impose individual reset on rejected histories.

Uses finite_exchange_envelope, causal_envelope

## double_transmission_envelope

theorem

The channel of [[double_transmission_model]] is unital, satisfies $K^4=D$ and has optimal coefficients $0,0,15/16,15/16+7/128,1$. Every isolated optimum admits classical storage. Simultaneous exact optimality is possible with noiseless coherent dimension $m^2$.

**Proposed proof**

Both graphs have the same replacement identities by [[exchange_graph]] and [[rotated_graph]]. The terminal rules are completely positive and trace preserving by the factorization in [[finite_exchange_envelope]]. The balancing deviations have disjoint negative supports across copies. The largest negative relative contribution is $27/32$, so $t_0\theta_0\succeq0.14\omega$. Trace preservation and the balancing equation give unitality.

The returning survivors of [[finite_exchange_envelope]] are now $$F_2=\alpha\omega+\frac{\alpha}{t_0}\sum_i[x(\omega-s_{0,i})+ye(\omega-u_{P_i})],$$ $$F_3=\alpha e\left[\omega+\frac{x}{t_0}\sum_i(\omega-u_{P_i})\right],\qquad F_4=0.$$ The negative supports are disjoint and $xs_{0,i}\preceq3\omega/4$, $xu_{P_i}\preceq\omega/8$. These give positivity and upper bounds $1.001\alpha\omega$ and $1.001\alpha e\omega$. Returning masses are at least $t_0$ at one and $t_0\alpha$ at two. Since $0.14>1.001e$, the returning preparations supply both selections. The remaining sector policies and fourth collision identities follow directly from the replacement identities as in [[finite_exchange_envelope]]. Testing $Q_1$ on initial $A_1$ gives the upper witnesses.

In copy two measure and forget the discarded input tag. Apply the signed pairing of [[finite_exchange_envelope]] on the logical coordinate with independent random signs on all $t$ label coordinates of the auxiliary vector. They dephase its average while preserving the dephased and replacement images on each component. The required pairing weight and available auxiliary mass are unchanged. This implements the isolated third optimum with classical storage. The other isolated deadlines have the earlier classical policies. The simultaneous purification costs $m^2$ in copy one and $p^2$ in copy two. The input tag is discarded by partial trace, so these assignments extend to arbitrary references.

Uses double_transmission_model, finite_exchange_envelope, rotated_graph, exchange_graph

## reported_exact_threshold

theorem

In [[double_transmission_model]] let $M\ge2$ be the report alphabet size, possibly depending on $n$. Put $L_d=2\log_2d$ and $\theta=h/g=7/1031$. Along sequences $r\to\infty$ and $n=\Theta(\log d)$, simultaneous exact optimality requires $$\Pr(T_n<L_d)\le\theta+o(1).$$ It is attainable whenever $\limsup\Pr(T_n<L_d)<\theta$. These conclusions concern the enlarged experiment. They give a sharp limiting probability threshold under strict slack on either side.

**Proposed proof**

Use initial sector $A_2$ with a fixed input tag and a maximally entangled test of its logical coordinate. Exact optimality gives second survivor $\alpha$ times the normalized graph density. Positivity forces every pure refinement onto the graph. Undoing its isometry mathematically gives a pure vector on dimension $p^2$ and the encoded carriers. The third failure has zero $Q_2$ mass on every component outside a null set, since its public sum has zero such mass. The unconditional successful $P_2$ budget is $h$ per unit initial graph mass. These statements persist upon resolving a noise event and report because all conditional contributions are positive.

Put $b=n^{1/4}$ and $A=\{T_n\le2\log_2p-b\}$. Supply the event to the decoder for the converse. The conditional phase purification in [[reported_mask_bound]] includes all inaccessible coordinates. A physical failure is a positive summand of its free continuation even with these coordinates retained. By [[reported_mask_bound]] and [[rotated_terminal_bound]] the total selectable failure on $A$ is at most $$2g(2^{-b\theta_0/4}+\lambda_r\Pr(A)).$$ Its available $P_2$ mass is $g\Pr(A)$. Mandatory success therefore gives $$(1-2\lambda_r)\Pr(A)\le h/g+2^{1-b\theta_0/4}.$$ Both error terms vanish. Since $L_d-2\log_2p=O(\log r)$, the interval estimate in [[reported_transmission]] changes the adverse probability by $o(1)$ when replacing its threshold by $L_d$. This proves necessity uniformly over the private implementations.

For sufficiency put $J=\lceil2\log_2m\rceil$. Reserve one report value for rejection. On a mask with $R_n\ge J+b+1$ accept for consideration only strings with $I_n+\log_2M\ge J+b+1$. Their number is at most $M2^{R_n-J-b-1}$. Distribute them evenly among the other $M-1$ reports. Each class has size at most $2^{R_n-J-b}+1$ since $M/(M-1)\le2$. All excluded strings receive the rejection report. Apply the random syndrome construction of [[reported_transmission]] to this list in each class. Reject an ambiguous syndrome and undo a unique candidate. Every accepted error is corrected exactly. The mean rejection probability is at most $$\Pr(T_n<J+b+1)+2^{1-b}.$$ Averaging fixes a single deterministic code obeying this bound. The syndrome of a definite Pauli error is independent of the encoded logical vector. The filling of erased coordinates is a uniform Pauli mixture on the erased positions, so tracing the register preserves the external marginal up to the event probability. The same code accommodates both graph purifications by embedding the smaller logical space. The interval estimate again removes the threshold shift, since $J-L_d=O(1)$. Under the strict slack hypothesis the rejection probability is below $h/g$ for all sufficiently large dimensions. Apply [[pooled_recovery]] separately in each copy. The remaining initial sectors use the classical policies of [[double_transmission_envelope]].

The converse uses only the aggregate successful mass. It never requires each report or erased mask to obey that budget separately. The proof also explains why a reliable rejection value matters for exact certification.

Uses double_transmission_envelope, reported_mask_bound, reported_transmission, rotated_terminal_bound, pooled_recovery, survivor_tree

## physical_consequence

corollary

The channels of [[finite_exchange_model]] require $2\log_2d+O(1)$ noiseless qubits for the complete optimal public stopping law, although every isolated optimal deadline permits classical storage. For the enlarged experiment of [[double_transmission_model]], with $s>0$ and a report of $B_n=\log_2M\ge1$ reliable bits satisfying $B_n/n\to b_0$, the limiting logical storage threshold in bits per carrier is $$\min\{1-2\nu,\ a-\nu+s(1-H_2(\eta))+b_0\}.$$ Rates strictly below this threshold are attainable and rates strictly above it are impossible. At the transition the two score fluctuations are jointly relevant.

**Proposed proof**

The noiseless upper bound is the purification of [[finite_exchange_envelope]]. The positive probability lower bound of [[quadratic_storage]] implies the same leading qubit cost since $m$ is proportional to $d$. The two scores in [[reported_register]] have respective means per carrier $1-2\nu$ and $a-\nu+s(1-H_2(\eta))$. Their variances are finite and their averages converge in probability to these means by Chebyshev's inequality. Thus $T_n/n$ converges to the displayed minimum. For $L_d/n$ separated from that minimum by a fixed positive amount, the probability in [[reported_exact_threshold]] tends to zero or one as appropriate. The strict slack conditions apply since $0<\theta<1$. At $B_n=nsH_2(\eta)+O(\sqrt n)$ the joint limit of [[report_transition]] determines the limiting adverse probability.

The detector has no feedback, so changing its register or its private report leaves the reduced relaxation unchanged. The resource cost concerns the correlations needed for compatible public decisions. Deterministic stopping at four removes that cost while abandoning the earlier optimal increments. The error tolerance in [[quadratic_storage]] concerns unnormalized surviving operations on the specified test. It does not give a probability independent bound on conditional error after a rare announcement.

Uses quadratic_storage, finite_exchange_envelope, reported_register, reported_exact_threshold, report_transition
