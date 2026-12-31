# The Spatial Cost of Quantum Direction Discrimination

[All papers](../../README.md) · [Quantum Control, Symmetry and Reference Frames](../README.md) · **GTT-CTL-005** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal | Original research rank | Estimated effort |
| --- | --- | --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Physical Review A* | 02 of 02 · Transport and readout | 8–16 person-weeks |

**Research programme** · I.1134–1138 · Real measurements and physical references

## Scope

A reader restricted to real operations cannot distinguish a state from its complex conjugate in isolation. A moving wave packet can supply a reference if the reader compares different sites coherently. How much spatial coherence must a single measurement have to resolve the direction in an unknown translated packet?

## Proposed abstract

We consider two conjugate internal states carried by the same lattice wave packet. The reader has a fixed real basis and does not know the packet center. We seek matching upper and lower bounds on the worst-case discrimination error as the packet broadens. Translation averaging and a symmetry of the momentum distribution reduce the converse to a bounded polynomial approximation problem. A finite sequence of delays and real mixing operations supplies the constructive test. We will determine when additional spatial range improves the error exponent and how the result changes if the packet is discarded or a separate reference is supplied.

## Research plan

### Calibration experiment

Fix the site and internal bases before choosing the hypotheses. On the line use a normalized amplitude $g_\sigma(x)\propto\exp[-x^2/(4\sigma^2)]\exp(-i\pi x/2)$, translating both hypotheses by the same unknown integer $a$. Tensor it with one of the two equiprobable internal states $u_\pm=(1,\pm i)^T/\sqrt2$. These payloads are conjugate. The common packet retains the same current for both signs.

Let $\psi_{a,\pm}=T_a g_\sigma\otimes u_\pm$. For a binary effect $0\le E\le I$ with real entries and $E_{xy}=0$ for $|x-y|>r$, define

$$
P_r^*(\sigma)=\inf_E\sup_{a\in\mathbb Z}
\frac{\langle I-E\rangle_{\psi_{a,+}}+\langle E\rangle_{\psi_{a,-}}}{2}.
$$

The range applies to the final effect expressed on the received input. Report the range of each gate, circuit depth, number of auxiliary rails and physical runtime separately. A reader may depend on $\sigma$ and $r$ but has no access to $a$.

**Candidate result to audit.** At $r=0$ the error is $1/2$. For fixed positive integer $r$ as $\sigma\to\infty$, test

$$
P_r^*(\sigma)=\Theta_r(\sigma^{-2n}),\qquad n=\lceil r/2\rceil.
$$

### Proof sequence

- [ ] **Separate reference resources.** First trace out position. Establish the exact tie for real effects on conjugate payloads. With one independent supplied qubit $\omega$, derive the lower bound $(1-|\operatorname{Tr}(\sigma_y\omega)|)/2$ by moving conjugation onto the reference. Identify the hypotheses for attainability and reuse. Restore the common packet and remove the qubit before testing the range law.
- [ ] **Minimax reduction.** Average any candidate over translations from $-N$ to $N$. Control the boundary terms and pass to a matrix-element limit. Check positivity, normalization, reality and range on finitely supported vectors. Justify convergence for the Gaussian tails and show that the invariant effect does no worse than the original worst translation.
- [ ] **Symmetry.** In momentum space take half the difference of the two internal expectations of $2E-I$. Prove the resulting contrast $q(p)$ is odd, bounded by one and has degree at most $r$. Average with $q(-\pi-p)$ using the packet symmetry. Derive $q(-\pi/2+\delta)=\cos\delta\,P(\sin^2\delta)$ with $\deg P\le n-1$. Check why an even increment in range adds no surviving harmonic.
- [ ] **Uniform converse.** Restrict to $h=\sigma^2\sin^2\delta\in[1/10,1/2]$ and lower-bound the rescaled density there. Compare $P(h/\sigma^2)$ with $(1-h/\sigma^2)^{-1/2}$. Integrate against the $n$th derivative of a polynomial vanishing to order $n$ at both endpoints. Bound the remainder below uniformly over coefficients depending on $\sigma$. A Taylor expansion for a fixed reader is insufficient.
- [ ] **Attaining effect.** For the unit shift $S$, set $C=i(S-S^\dagger)/2$ with symbol $-\sin p$. Test the odd polynomial

$$
c_n(x)=x\sum_{j=0}^{n-1}\binom{2j}{j}4^{-j}(1-x^2)^j.
$$

  Verify $|c_n(x)|\le1$ for $-1\le x\le1$. Show that $(I+c_n(C)\otimes\sigma_y)/2$ is a real effect of range $2n-1$. Bound its error by the $2n$th central momentum moment. Reconstruct the delay circuit separately, checking empty auxiliary inputs, boundary losses and the absence of a hidden complex phase standard.

### Numerical and physical checks

- [ ] For $r=0,\ldots,6$ and widths $4,8,16,32,64$, compute the analytic reader error by direct lattice summation and Fourier integration. Predict a tie at zero and exponents $2,2,4,4,6,6$ thereafter. Increase precision when the error approaches roundoff. Save the discarded norm and bound its induced error below the claimed scale.
- [ ] Optimize over bounded sine coefficients independently. Enclose the continuum constraint between sampled momenta using derivative bounds or a positive trigonometric polynomial certificate. Compare feasible upper bounds with certified lower bounds. Check translated centers, common free propagation and a truncated packet with discarded norm $o(\sigma^{-2n})$.
- [ ] Break one assumption per control. Allow a complex effect, a known center, a collective reader on multiple packets, a shifted carrier momentum or an asymmetric envelope. Separate changes in the exponent from changes in its prefactor. Release coefficients, circuit matrices, error intervals and any counterexample.

## Scope and non-overlap

[GTT-CTL-004](../CTL-004-reference-frame-formation/) studies how matter acquires or transmits an orientation. [GTT-CTL-002](../CTL-002-quantum-start-cost/) studies arrival times and initiation. This experiment starts with a released packet and asks which real measurement can read its directional resource. [GTT-MIC-002](../../MIC-microscopic-interactions/MIC-002-interaction-sign/) varies a Hamiltonian sign. Here the Hamiltonian is common and the input label varies.

## What would justify a separate paper?

Compare with [Wu et al., *Operational Resource Theory of Imaginarity*](https://arxiv.org/abs/2007.14847), maximally flat finite impulse response filters and covariant quantum discrimination. Determine which polynomial optimality results already exist. Require an independent minimax converse for the operational measurement class and a realizable reader or a robust extension to other packet laws. If standard results settle both without a new physical constraint, incorporate the calibration in [GTT-CTL-004](../CTL-004-reference-frame-formation/).

## Related papers

[GTT-CTL-001](../CTL-001-finite-charge-references/) treats finite charge references. [GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/) allows arbitrary readout during repeated classical relays. [GTT-QIN-003](../../QIN-quantum-information/QIN-003-heralded-source-tests/) helps distinguish conditional performance from the success probability of a physical implementation.

## Cross-project validation

Use a single translated packet when measuring the cost of direction discrimination; vary the range of the terminal measurement effect. Contrast with [GTT-MIC-005](../../MIC-microscopic-interactions/MIC-005-quantum-relay-width/), which varies the number of strips per handoff and allows joint receiver processing. Report errors against the two resource axes separately. The frozen-ladder transport benchmark in that project can be used when the packet preparation and output conventions match.

## Source passages

- `GT_I_Realization_V087.tex`, I.1107 for the packet convention, I.1134–1135 for the external reference, I.1136–1137 for the retained current and real delay circuit, I.1138 for the minimax argument (A1.240) and I.1139 for finite losses.
- The two reference experiments use different accessible systems. Record the basis and the point at which position is traced out in every reproduction.
