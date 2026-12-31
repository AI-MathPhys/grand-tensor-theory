# GTT-ORG-004 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## An intact contest with a common deadline

Use the difference projectors, $S$ and magnitudes $|c_e|$ of the proposal. For each bit string $\sigma$ define $W_e=U(P_e/\sqrt2+(-1)^{\sigma_e}|c_e|S)$ with

$$
U=\exp(-7iH_*/4),\qquad
H_*=\begin{pmatrix}
2&1&0&0\\
1&-1&0&-1\\
0&0&-1&0\\
0&-1&0&0
\end{pmatrix}.
$$

For counting, sum $W_e X W_e^\dagger$ over the first three labels to obtain $C_0(X)$ and over the last three for $C_1(X)$. Set $C=C_0+C_1$, $J_h=C_h\circ C\circ C$ and $\mathcal U(X)=UXU^\dagger$. The old command starts at zero. Each decision uses $J_h$ and stores $h$. When the old command is zero, apply $C$ to the active system. For old command one and new command one, apply $\mathcal U$ to that same system. Only the transition from one to zero releases and writes a fresh independent $I/4$. This counting calculation does not test coherence of the complete output.

## Extending a finite calculation

Let $b=J_0^*(I)$ and $B_1=(0,b)$. The backward recursion on the pair of old command sectors is

$$
B_{n+1}=\mathcal L^*(B_n),\qquad
\mathcal L^*(X,Y)=
\left(J_0^* C^* X+J_1^* C^* Y,\,
J_1^* \mathcal U^* Y+\tfrac14\operatorname{tr}(X)b\right).
$$

The probability at date $n$ is one quarter of the trace of the first component of $B_n$. The refresh term uses the tracial input. The map is positive and fixes $(I,I)$. If both target effects at date five lie below $0.23429I$ and both rival effects exceed $0.23511I$, their own maps preserve the respective bounds. This suffices for the tail once the earlier dates are checked.

The pilot uses a row radius equal to the sum of absolute real and imaginary parts of the off-diagonal entries. Reconstructing these bounds with directed rounding or integer error bounds is still required for certification. A common exogenous deadline weights the marginal differences directly because the same joint tie probability is subtracted from both payoffs.

## Where the inference ends

A deadline chosen by a controller that observes the state can bias the comparison. Correlating future replacements with the past changes the refresh map. A powered supply with retention and a finite population changes the question again. The calculations for $G$ and $R$ make no numerical prediction for the joint phase writer $Z$ in the driven population test.
