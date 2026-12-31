# GTT-ORG-001 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## Why simultaneous readout costs initial order

Use base-two von Neumann entropy $S$ and binary relative entropy $d_2(p\Vert q)=p\log_2(p/q)+(1-p)\log_2((1-p)/(1-q))$ with the continuous endpoint convention. The entropy deficit is relative entropy to the maximally mixed state. Unitary evolution of the enlarged system preserves it. By subadditivity the global deficit dominates the sum of the deficits of disjoint final slots.

Measure the projector onto the service image in slot $j$. Its unconditional probability $p_j$ is at least the probability of a simultaneous grant and pass because the corresponding flags commute. The maximally mixed probability is the fractional rank $q_j$. Data processing bounds the slot deficit below by $d_2(p_j\Vert q_j)$. A four-dimensional isometric input gives rank four. Two images together span at most eight dimensions.

By joint convexity the mean bound is at least $d_2(\bar p\Vert\bar q)$. For $\bar p\ge\eta(1-\epsilon)>q\ge\bar q$ this is bounded below by $d_2(\eta(1-\epsilon)\Vert q)$. Retain the trivial zero bound when the required probability is at most $q$. The check also constructs states uniform within the two projection sectors. Such spectra attain the single-projector entropy bound. They need not implement the required joint service with private references.

## What changes for a powered device

The inequality accounts for restricted final support. It gives no direct heat cost. A consumed output, a dynamically located slot and an uncharged external memory all change the hypotheses. The controlled nine-site compression benchmark in the proposal addresses a different storage obligation.

In the intermittent model, compare the loss rate $\delta$ with the switching rate $a$. At fixed $\delta/a$ first test a reserve with unrestricted local capacity. Then give every cell capacity one and force all replenishment to cross the root. A refill at depth $d$ now requires at least $d$ edge traversals if units are created only at the root. Compare with a star and a bounded-degree tree, including the root's finite service rate. The local test still assumes external power, a drive for each controlled transfer, clients and a loss sink.
