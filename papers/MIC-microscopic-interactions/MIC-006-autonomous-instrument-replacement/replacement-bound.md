# From a coherent history bound to a physical replacement count

[GTT-MIC-006 research plan](README.md) · [Finite checks](verification/check_history.py)

This note proves the counting and projection steps **conditional on** a common physical approximation theorem. It isolates what the propagation proof must deliver. It also extends the proposed mixed-command example to arbitrary fixed runs of replace commands.

## 1. Logical law

Let $s=(1,1,1,1)^t/2$, $S=ss^*$ and $d_{ab}=(|a\rangle-|b\rangle)/\sqrt{2}$ for $1\le a<b\le4$. Number the six edges $12,13,14,23,24,34$ from 1 to 6. Write $D_e=d_e d_e^*$ and set

$$
K_e=D_e/\sqrt 2+c_e S,\qquad
c_\pm=(\sqrt 2\pm 2)/6,\qquad
W=\sum_e|e\rangle\otimes K_e .
$$

Use $c_+$ on edges incident to 1 and $c_-$ on the others. The complete-graph Laplacian gives $\sum_e D_e=2(I-S)$. Since $D_eS=0$ and $3(c_+^2+c_-^2)=1$, we have $W^*W=I$. Disjoint edges give $K_e^*K_f=-S/18$. Replacing $c_-$ by its absolute value preserves every individual effect $K_e^*K_e$ but reverses this cross term. A test of branch populations cannot establish the sign.

For the logical flights write

$$
F(t)=e^{-itH},\qquad H=
\begin{pmatrix}
2&1&0&0\\
1&-1&0&-1\\
0&0&-1&0\\
0&-1&0&0
\end{pmatrix},\qquad h=T/2,\quad T=7/4.
$$

The initial write generates the first stored record $r$. Apply $F(h)$ before the first period and again after the last. The following table suppresses the command, key, receipt and archive factors, all of which must be retained. $X$ is the active client and $Y$ the incident client or prepared neutral payload. The age offset is $u$. The first two rows sum coherently over the six labels $e$.

| Condition | Next active | Outgoing | Next stored label |
| --- | --- | --- | --- |
| Continue $C$ | $F(h)K_eF(h)X$ | $Y$ | $e$ |
| Replace $R$ with marked request | $F(h-u)K_eY$ | $F(h+u)X$ | $e$ |
| Real $R$ without marked request | $F(T)X$ | $Y$ | $0$ |
| Vacant $R$ | $F(T)X$ | $Y$ | $r$ |

A real offer requests service if $r\in\{0,1,2,3\}$. Zero denotes the retry state. The marked receipt is $e_3$ in a separate **receipt** register. Count only a real $R$ with this receipt. A $C$ can carry that receipt without displacing anyone. A vacancy consumes a neutral token. On a swap the outgoing history saves the old record. On a skipped vacant $R$ the record stays in place. Together with the last stored label and fixed calendar these data distinguish the write paths. The displayed rule extends linearly to entangled inputs.

## 2. A counting lemma for fixed command words

Assume intact marks. Split the command word at each $C$. In each intervening run of $R$ commands let $m_i$ count only real offers. Empty runs contribute zero. With $N_R$ the number of replacements on a supported ideal history,

$$
N_R\ \ge\ B=\sum_i\left\lfloor m_i/2\right\rfloor.
$$

**Proof.** Within each run, group successive real offers disjointly into pairs. If the first pays, the pair is covered. If it misses, the rule stores zero. Intervening vacant $R$ commands preserve zero, so the second real offer requests service and its intact mark pays. Sum over pairs. Each separating $C$ writes a fresh label and can remove retry permission. This is why the pairing restarts at every $C$. The proof covers every branch, so it needs no independence or probability distribution on the clients.

For an all-$R$ word this gives $\lfloor m/2\rfloor$ for any placement of the $m$ offers. For all $C$ there are exactly $k+1$ continuing writes including the initial one. For $(CRR)^n$ with every offer present, each block has one continuing write and at least one replacement. The $n$ continuing writes occur on the active clients at their respective dates. The initial write is additional. No assertion of a common surviving client throughout the run is needed.

## 3. Transfer to the same physical experiment

Fix a classical calendar $c$ and a command word. Suppose the physical isometry $U E_c$ and the embedded ideal history $e^{-it_*\gamma}J_c V_c$ differ by at most $\epsilon$ in operator norm including an untouched reference. Assume the prescribed terminal frame makes the command and receipt projectors readable on the ideal image. Let $P_{\rm good}$ project onto valid output histories carrying that word, the required continuation labels and at least $B$ replacements. Count **all** unreadable sectors as failures. Write $P_{\rm bad}=I-P_{\rm good}$, extending both projections trivially over the reference.

The counting lemma implies $P_{\rm bad}J_c V_c=0$ on the specified input subspace. Hence for any unit vector there,

$$
\begin{aligned}
\Pr(\mathrm{failure})
&=\|P_{\rm bad}UE_c\psi\|^2\\
&=\|P_{\rm bad}(UE_c-e^{-it_*\gamma}J_cV_c)\psi\|^2
\le\epsilon^2.
\end{aligned}
$$

Purification gives the same conclusion for mixed inputs. This squaring works because ideal failure has zero amplitude. For a general norm-one observable the direct expectation comparison instead gives an error at most $2\epsilon$. The norm estimate controls the full joint output, including the displaced clients. A receipt count alone cannot verify their quantum states or ensure conditional fidelity on a very rare branch.

In particular with $k=3n$ and $\epsilon\le Ck/z$, $z\ge k^2$, the probability of valid continuing records and at least $n$ replacements is at least $1-C^2/(9n^2)$. The same input and deadline give both assertions. If the word is coherent, the ideal labels can be tested against the bound for each recorded word, provided the output retains those orthogonal command sectors. One cannot apply the all-$R$ quota to an unrestricted superposition.

## 4. Ways to falsify the inference

- Disable both real marks in a real, vacant, real all-$R$ sequence. Neither real offer pays. Counting damaged offers under the intact-mark theorem gives a false conclusion.
- Replace a neutral token by an absent carrier. There is no row of the table for that input. The skipped-slot proof cannot be reused without another physical argument.
- Relabel outputs by a client-dependent decoder or discard failure sectors. The assumed physical isometry or bad projector has then changed.
- Replace operator-norm control by agreement of the six output probabilities. The unsigned instrument above passes that weaker test.

The graph, occupied-sector reduction, uniform wave estimates and physical readability assumptions remain proof obligations of the main research plan. The counting lemma alone establishes none of them.
