# GTT-REN-013 · Research record

[Proposal](../README.md) · [Reproduction instructions](../verification/README.md) · [Source code](../verification/check.py)

## What later access requires

The starting point is the protection of baseline opportunities when an additional introduction uses separate resources and leaves the original schedule intact. With overlapping cohorts, a match at the end of one participant's schedule can remove a partner from the beginning of another person's schedule. The access indicator therefore follows the same person across the two policies through their own deadline.

## The two-cohort calculation

Conditional on an early match, write $D$ for the original partner's absence at the later deadline and $B$ for a willing backup. Put $d=\Pr(D)$, $b=\Pr(B)$ and $z=\Pr(D\cap B)$. The four cells have masses $z,d-z,b-z,1-d-b+z$. Nonnegativity gives

$$
\max(0,d+b-1)\le z\le\min(d,b).
$$

The later loss is $\alpha(d-z)$, where $\alpha$ is the early match probability. Both endpoints are attainable as joint laws. The independence benchmark uses $z=db$. If $\alpha>0$, some coupling can eliminate the loss precisely when $b\ge d$. Eliminating loss under every coupling requires $d=0$ or $b=1$. Realizing a favourable coupling may demand information that is unavailable when the backup is assigned.

## A scheduling obstruction

Condition on a departure that leaves two successive baseline clients without service. Both would have received service under the baseline, and each needs service at arrival. Two substitutes, A and B, can each serve once. The first client accepts either. The second accepts only one, with their identity revealed after the first assignment.

With advance knowledge the scheduler can always protect both clients. Without it, using A first loses the second match if the second client needs A, and similarly for B. Skipping loses the first match. A fair random choice minimizes the worst-case probability of any loss at $1/2$.

Now let a signal name the substitute needed later with symmetric error $\varepsilon\le1/2$. Reserving the named substitute and using the other succeeds for both clients except on a signal error. Under a uniform prior on the two possible needs, no decision rule has smaller average error than $\varepsilon$. This lower-bounds worst-case error even for randomized rules, and the stated policy attains it in each scenario.

## Scope decisions

The two examples isolate distinct limits. The first concerns whether backup availability coincides with need. The second concerns whether a feasible assignment can be made using only the information available at the decision time. The numerical checks treat them separately. Combining them requires a joint model for departure, information, eligibility and return.

The second benchmark minimizes the probability that **any** protected client loses a match. A bound for the worst individual loss probability is a different optimization. Neither calculation assumes that a replacement partner can be diverted from an existing commitment without consequence. The full programme must track those commitments, subsequent re-entry and strategic responses.
