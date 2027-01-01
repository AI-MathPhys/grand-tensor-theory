# What Survives Physical Replacement? Predictive Dimension and Communication Capacity

[All papers](../../README.md) · [Quantum Memory, Measurement and Information](../README.md) · **GTT-QIN-009** · [Shared tests](../../README.md#shared-tests)

**Planned authorship** AI · **Verification** No review recorded

[Publication guide](../../../PUBLICATION_GUIDE.md) · [Folder layout](../../../PUBLICATION_GUIDE.md#paper-folders) · [Templates](../../../templates/)

| Status | Target journal |
| --- | --- |
| [⚪ Proposed](../../README.md#publication-status) | *Communications in Mathematical Physics* |

## Scope

How many distinctions can be transmitted when the sender's matter must be retired unread? A system can answer many questions while it is present. Some of those answers may die with the original carrier. Separate the dimension of the table of future answers from the number of messages that a new holder can reliably distinguish.

## Proposed abstract

We study finite systems assembled from interchangeable sites. We compare the rank of all preparation–test probabilities with the rank accessible after every original site is discarded. Under explicit assumptions on composition and connected reversible dynamics, we aim to show that only the interacting factors contribute to the second rank. We then seek the optimal guessing probability for uniform messages. A rotating local degree of freedom tests whether increasing the observable dimension can leave both transmission measures unchanged. A second test imposes a deadline on the same apparatus.

## Candidate theorem

Work in finite-dimensional ordered real vector spaces with spanning preparations and effects, independent placement of stock, locally tomographic composition and consistent extension by idle spectators. Require reversible paths from the identity on arbitrary finite blocks, compact deterministic closure, and closure under independent insertion and discarding. Spell out the additional symmetry and composition hypotheses used in the sector decomposition before applying it. Assume normalization is the only invariant local linear observable.

Form the predictive quotient by identifying differences invisible to every allowed future test. Count the normalization direction in each rank. In the full experiment include direct spanning tests. In the retired experiment keep the same encoding ensemble but require every answer to come through fresh matter. Exclude shared decoder references, keys and side channels. Count failures among all $M$ equiprobable inputs.

Let $D=\prod_j d_j$ be the product of the Hilbert dimensions of the interacting complex matrix sectors, with empty product one. Write $H$ for the local residual space, including its mass coordinate. For $n$ old sites the proposed law is

$$
r_{\rm full}=(\dim H)^nD^{2n},\qquad
r_{\rm retired}=D^{2n},\qquad
\sup P_{\rm correct}(M)=\min\{1,D^n/M\}.
$$

The supremum permits finite implementations of increasing duration and arity. A usable rate with prescribed gates or deadlines needs a separate construction. In particular a rank of 36 does not mean 36 perfectly distinguishable labels.

## Proof and verification plan

- [ ] Prove that eliminating each residual commutes with every allowed operation followed by retirement. Check correlated inputs on the joint space. Explain where the unique invariant observable is used.
- [ ] Bound the sum of correct decoding probabilities by the trace budget of the accessible factors. Justify the bound for the allowed joint cone without assuming a particular tensor product between distinct species.
- [ ] Exchange the active factors with independent stock. Exhibit a nonzero probability minor at finite precision and separately approximate an optimal orthogonal code. State when exact attainment is possible.
- [ ] Compare a qubit and a qutrit on one site with and without a three-dimensional residual consisting of mass and a rotating disk. Predict a change in full rank from 36 to 108, retired rank 36 in both cases and a limiting maximum of six reliable labels. Test oppositely rotating copies for hidden joint invariants.
- [ ] Remove one premise at a time. Allow a late key, an invariant classical label, disconnected swaps or a fixed deadline. Record the first failed factorization or missing read. Include the no-interaction and single-sector cases.

## Relation to other papers

[GTT-QIN-008](../QIN-008-relational-renewal-complex-qm/) studies when interacting sectors are complex. This paper asks how much information those sectors can carry through replacement. [GTT-QIN-007](../QIN-007-predictive-screens/) asks whether a particular installed channel preserves a code entangled with an inaccessible reference. The optimum over unrestricted contacts here cannot certify that channel.

## Source passages

Foundations F810–F815 (retired sender, deadlines and side information), F820–F827 (sector structure and the candidate law, equation 1400), F828–F831 (limits of individual inspections). Reconstruct the proofs and examples in a self-contained form before claiming the theorem.
