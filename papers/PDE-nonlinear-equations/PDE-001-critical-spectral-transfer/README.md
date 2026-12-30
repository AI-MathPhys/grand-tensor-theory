# Necessary Spectral Transfer for Critical Sobolev Growth in Navier–Stokes

[All papers](../../README.md) · [Nonlinear Partial Differential Equations](../README.md) · **GTT-PDE-001** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Research priority | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Nonlinearity* | **In reserve** · [Archive studies](../../README.md#archive-studies) | 18–36+ person-weeks |

> **In reserve.** Construct near-extremal interacting solutions or prove a uniform dynamical improvement over the moment bound.

## Scope

For a smooth mean-free unforced velocity on the periodic three-torus, determine the minimum nonlinear transfer required to double the squared critical homogeneous Sobolev norm. Work first with real divergence-free Galerkin data and explicit viscosity $\nu>0$. The question concerns conditional growth on a regular time interval.

## Proposed abstract

The nonlinear term conserves kinetic energy and can change the distribution of energy over Fourier radii. We will quantify the amount of redistribution needed for growth of the critical norm. A completed square gives a lower bound using just two spectral moments. The main problem is whether incompressible triad interactions permit near equality over an entire growth interval, with constants independent of the Fourier cutoff.

## Correct normalization and a sharper starting inequality

Count both members of each real Fourier pair with consistent Parseval normalization. Write $\lambda_k=|k|$, $y_k=\lambda_k|\widehat u_k|^2$, $E=\sum y_k$, $Y=\sum\lambda_k y_k$, $D=\sum\lambda_k^2 y_k$ and $K=\sum y_k/\lambda_k$. Here $E$ is the **square** of the critical norm. Define $T_k$ as the real inner product of $\widehat u_k$ with the nonlinear part of its time derivative. Then $\sum T_k=0$ and $J=\sum\lambda_kT_k=E'/2+\nu D$.

For $E>0$ set $V=D-Y^2/E$. Where $V>0$ completion of the square gives

$$
\frac{J^2}{V}=2\nu E'+4\nu^2\frac{Y^2}{E}+\frac{(J-2\nu V)^2}{V}.
$$

On a single occupied radius $V=J=0$. Set both quotients to zero there and verify the equality directly. Do not assume continuity across the zero set. Integrating between $E(a)=\Lambda$ and $E(b)=2\Lambda$ costs at least $2\nu\Lambda+4\nu^2\int_a^bY^2/E\,dt$ on the left, with $Y^2/E\ge E^3/K^2$. This is a necessary condition. It supplies no upper bound on the available transfer.

## Research plan

- [ ] Derive the balances with a projected convolution and no aliasing. Audit factors of two for conjugate pairs and helicities. Check zero solutions, viscously decaying single-shell data and the case of an interval with vanishing dispersion.
- [ ] Determine equality conditions for the square identity and the original current minimization separately. Find which sign and radius constraints on the nonlinear transfer are discarded by using only $\sum T_k=0$.
- [ ] Enumerate noncollinear interacting triads with both helical polarizations. Compare exact instantaneous transfer with the optimizer under moment constraints. Report energy in newly excited modes outside a candidate triad.
- [ ] Search for full Galerkin trajectories realizing first doubling. Fix viscosity, initial resources and crossing convention before optimization. Separate an instantaneous near equality from an integrated one. Compare with a shear and with unconstrained synthetic transfers.
- [ ] Attempt a positive lower bound on the residual square for a specified class, or construct an approaching sequence. Track the constants when the cutoff grows. Prove stability to omitted interactions before passing to a smooth solution.
- [ ] State which topology controls the nonlinear quotient at small dispersion and what extra estimates would be needed beyond the smooth interval. Publish the spectral files, truncation error and failures to double.

## Reproducible check

[Instructions and expected output](verification/README.md) · [Python calculation](verification/check.py)

The exact three-mode calculation includes the three conjugates, tests kinetic cancellation and nonzero critical transfer, then checks the square identity. It is an instantaneous test. A triad need not be invariant under the full flow.

## What would justify a separate paper?

Keep in reserve until actual dynamics give a sharp attainable cost or force a cutoff-uniform improvement for a meaningful class. No general existence, regularity or blow-up conclusion follows from this estimate.

## Related papers and prior work

Compare [Miller's eigenfunction proximity criterion](https://arxiv.org/abs/2005.14152). Clarify the distinction between proximity to a Laplacian eigenspace and the cost of traversing a growth interval. [GTT-SPC-009](../../SPC-spectral-theory/SPC-009-signed-tetrahedral-networks/) uses a different spectral estimate for discrete graph transfers. The models share no dynamical assumption.

## Source passages

A. Pélissier, `NavierStokes.txt` in the nested Navier–Stokes archive, V113, lines 107553–107722, and V114, lines 108292–108509 (`thm:V114-harmonic-current-identity` and `cor:V114-doubling-current`). The arithmetic-radius square above retains the stronger intermediate moment before applying Cauchy–Schwarz.

## Release history

Research proposal with a preliminary calculation. The source references identify working notes. No standalone manuscript or independent review has been released for this project.
