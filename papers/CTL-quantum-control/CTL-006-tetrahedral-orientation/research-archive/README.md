# GTT-CTL-006 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Orientation and timing

The pilot takes the spectral averaging law for an unobserved delay and applies it to a single recoupling experiment. It assumes a real reference basis. Reversing the clock direction while conjugating the state is an ambiguity unless an external calibration fixes that direction.

For wrapped Gaussian jitter with variance parameter $\sigma^2$, the multiplier is $h_k=e^{-2\sigma^2 k^2}$. The candidate minimum total variation of a signed linear rule that reconstructs $q$ without bias for all states is $1/h_n$. The highest-frequency pair gives a lower bound. For the construction, put $t_\ell=(2\ell+1)\pi/(4n)$ for $0\le\ell<2n$. The measure $\mu$ with weights $(-1)^\ell/(4n^2\sin^2 t_\ell)$ has multiplier $ik/n$ on the required frequencies. The series

$$
\sum_{r\ge0}\frac{(-2\sigma^2n^2)^r}{r!}\,\mu^{\ast(2r+1)}
$$

uses circular convolution and gives the inverse-noise derivative rule. The executed check computes its weights by discrete Fourier inversion.

## Statistical question

For fixed $\sigma>0$ let $N_\epsilon$ be the fewest copies giving absolute error at most $\epsilon$ with probability at least $2/3$ uniformly over states under the stated experiment. Let $b(x)=x(1-x^2)/2$ and let $c_\epsilon$ be the larger root of $b(x)=\epsilon$ in $[0,1]$. For $0<\epsilon<1/(3\sqrt3)$ the proposed limit is

$$
\lim_{n\to\infty}\frac{\log N_\epsilon}{4\sigma^2 n^2}=c_\epsilon^2.
$$

Truncating frequencies above $cn$ for $c>c_\epsilon$ controls the bias by a row-sum bound. For a lower bound choose $1/\sqrt3<c<c_\epsilon$ and conjugate states on $p$ adjacent levels near $cn$ with sine amplitudes. Their signals tend to $\pm b(c)\cos(\pi/(p+1))$ while the noisy outputs approach a common positive diagonal on that support. Bounding the distance between product purifications should control adaptive experiments.

## Evidence and limits

The operator identity and the large-spin behaviour of a nine-level packet were checked numerically. The statistical limit remains a proof target. Pre-pulse controls, a direct measurement of the signed operator and independent timing marks change the information available to the observer.
