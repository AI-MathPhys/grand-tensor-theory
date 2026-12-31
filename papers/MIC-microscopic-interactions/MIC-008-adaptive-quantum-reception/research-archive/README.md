# GTT-MIC-008 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## What the finite calculation establishes

The difference projectors sum to $2(I-S)$, each is orthogonal to $S$ and the squared coefficients of $S$ sum to one. Thus $W^\dagger W=I$. Within each control sector the ideal action composes an optional swap with an isometry. Distinct exported controls and old labels make those sectors orthogonal. The program checks all 16 input columns in each sector.

A failed intact replacement leaves label zero. Every following intact replacement must then succeed. Every string of $m$ intact offers has at least $\lfloor m/2\rfloor$ grants, even with the least favorable starting label. This is a pathwise lower bound when the grant bits are recorded. For a physical process at half trace distance at most $\epsilon$ from the ideal history, the event of falling below this bound has probability at most $\epsilon$, including when the sender stops on a recorded history.

## Physical estimate to reconstruct

Use powers of two $n$ sufficiently large, at most $n$ post-seed visits and a stationary output for each visit. The proposed scaling has $w=n^2$, resident angular rate $\omega=\Theta(n^{-4})$ and

$$
\Delta=\frac{7}{4\omega}+2,\qquad
B_n=\Delta+2n(\Delta+w),\qquad D_n=\lceil B_n+2w\rceil.
$$

Classical nominal launches in $[\Delta,B_n]$ are spaced by at least $\Delta$. Allow one time unit of jitter and require each release within $w$ of its nominal launch. Retain the actual times. A stopped history runs through $D_n$ without another visitor.

The target is an adaptive half trace distance $O((1+\log n)/n)$ including the receiver, outputs, displaced words and references. A proof needs a common graph, estimates uniform on ideal prefixes with arbitrary references and isolation of previously released registers. A sender can modify those registers between traversals. A proof based on reading all outputs together at the end would miss this intervention.

If the graph uses $\Theta(n^5)$ sites, its volume times $D_n$ divided by $\lfloor n/2\rfloor$ is $\Theta(n^9)$ on the full workload. This gives an expensive finite receiver. A positive service rate per site and time remains a separate research question.

## Failure controls

Reverse the phases of three branches and test the writer against half of a maximally entangled pair. Replace a refused arrival by an independent maximally mixed system and keep its reference. Both changes evade marginal tests. The next physical check is to reoffer the refused system at the earliest legal time with a command controlled by a preceding output. The pilot contains no Hamiltonian simulation.
