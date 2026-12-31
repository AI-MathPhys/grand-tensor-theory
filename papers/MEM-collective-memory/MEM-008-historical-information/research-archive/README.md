# GTT-MEM-008 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Overlapping windows

The aligned reading is the parity of row $t-m+1$. In a reversed reading the row indices are $t-2m+2+2j$. Consider the product of any nonempty finite set of reversed readings. Only the earliest reading uses the earliest row, and it uses just one fair coordinate from it. Independence of rows makes the product expectation zero. All nonconstant sign moments vanish, which proves joint uniformity. Distinct rows within one reading alone would establish only its marginal law.

For $L\ge1$ put $h_L=H_L-H_{L-1}$ with $H_0=0$. The sole nonzero drop $h_L-h_{L+1}$ for $c\ne0$ is $J$ at $L=m-1$. Reversing the reader along with the ports restores the aligned law. This control matters whenever rewiring is free.

## First incorrect majority

At each generation an odd number $n$ of voters copy the previous majority. Multiply every copy by the same unobserved reading, then flip each independently with probability $p$, independently of the source and all earlier flips. Write $b$ for the mean reading and $q=\Pr\{\mathrm{Bin}(n,p)>n/2\}$. The change probability is

$$
h=\frac{1+b}{2}q+\frac{1-b}{2}(1-q)
  =\frac{1-b(1-2q)}{2}.
$$

Starting correct, the first error has mean $1/h$ for $h>0$. A second flip can restore the original sign. In fact the correlation with the initial majority after $t$ generations is $(1-2h)^t$. A reader that remembers the shared gate can undo it. The meaning of loss therefore depends on what the reader keeps.

## A different observable

Multiply a positive amplitude by $1.2$ on a positive reading and by $0.6$ otherwise. The mean log increment is $[(1+b)\log 1.2+(1-b)\log 0.6]/2$. At $c=1$ its sign changes when the ports reverse. This is a prescribed response rule. Interpreting it as collective order in interacting matter would require a mechanism for local coupling and replacement.

## Limits of the comparison

For fixed $0\le c<1$, even perfect independent voting leaves a hazard of at least $(1-c)/2$ when aligned. Persistent shared noise can also invalidate the geometric waiting law. The next test should match the one-step reader law while varying the durations of error runs.
