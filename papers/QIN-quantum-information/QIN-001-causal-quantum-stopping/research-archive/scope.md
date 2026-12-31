# Did consolidation cut too much?

This historical assessment concerns v2. See the [v3 decisions](v3/README.md) for the results of the subsequent review.

[Inventory](inventory.md) · [Original scope decision](selection.json) · [Reviewed version](https://github.com/AI-MathPhys/grand-tensor-theory/blob/e2fedd99d5bbc08054b08950b39e8c1b3c4ae660/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/paper/main.pdf) · [Recorded objections](https://github.com/AI-MathPhys/grand-tensor-theory/blob/e2fedd99d5bbc08054b08950b39e8c1b3c4ae660/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/review/responses.md)

**The scope narrowed too early for one result in particular.** The four-collision construction might let an observer certify a large memory requirement using only sector populations. That would change how the reader understands the same theorem. The noisy coding and late-time results ask different questions and deserve separate treatment.

This is an assessment of archived work. Only the version linked above received the final three-model review. The candidate arguments below need review against the revised proof before anyone adds them to a manuscript.

## Where the cuts occurred

The compact editor selected seven of the 21 entries at the end of round 20. The released graph includes two definitions, a proposition, a lemma and three theorems. Some of that material is inherited. Theorem 12.456 of Pélissier’s V158 monograph supplies simultaneous attainment and the universal upper bound. The new separation allows private outcomes to be pooled.

The larger cut happened **before** that editorial decision. Round 19 had 48 entries. Its population witness, for example, was already absent from round 20. Earlier work on how long the memory must persist was absent too. The seven selected entries are exactly the dependencies of the last round's quadratic-storage result. That is an economical proof of one claim. Dependency closure alone cannot tell us which applications make that claim more consequential.

The 20 graphs contain 526 entries under 176 labels. An entry may be a definition, an intermediate lemma, a different version of an old argument or an unsuccessful direction. Renaming and changes of assumptions make the label count a poor measure of novelty. One example is the stable peak bound in round 11. Much of it survived as Theorem 5.1 under a different name. Another is the conversion from dimension to qubits. It is implicit in v2, though worth stating explicitly.

## First choice for an expanded Paper 01

[Round 19](rounds/0019.md) · [Observation model](arguments/0019/round-1/graph.json.md#survivor_observations) · [Budget](arguments/0019/round-1/graph.json.md#population_budget) · [Cross-block estimate](arguments/0019/round-1/graph.json.md#erased_spectator) · [Claim](arguments/0019/round-1/graph.json.md#stable_quadratic_peak)

A reader of v2 learns that the optimal policy can force a large quantum register. The stability test in the theorem involves joint survivor states of the system and an entangled reference. The next natural question is how to detect the memory requirement if one can observe only the system and the stopping record.

At $k=1$ the family in round 19 has the sector dimensions, transition parameters and stationary state used in v2. Prepare the uniform input on $A$ and privately choose a run to terminate at cut two or three. Write $r_i(H)$ for the joint probability that the detector has not yet announced success and that the system lies in sector $H$ at the chosen observation. The proposed score is

$$
W_{\rm pop}=r_3(P)-\frac{3}{32}r_2(B)-10^4\{r_2(B^\perp)+r_3(P^\perp)\}.
$$

The ideal survivor gives $1/512$. The archived argument proposes that a score within $10^{-6}$ of that value from below would by itself force a register of dimension greater than $m^2/2$ with probability greater than $1/32$. This criterion concerns the memory needed to reproduce a score in a trusted channel. It does not certify that every success is an exact reset. It assumes no feedback, no advance disclosure of the observation choice and, for estimation, independent repetitions with the same detector.

**Why this is plausible.** Positivity bounds the projected survivor by the unconditional second output. This controls the mass outside the exchange graph. The score controls the remaining success and failure masses needed in the cross-block estimate. The remainder of the proof uses the same rank obstruction as Theorem 5.1. The [arithmetic replay](checks/population.py) confirms the scalar margin over the full dimension interval. It does not verify the operator argument.

**What needs checking.** Transfer the estimates to the final proof's subprobability integral over small-register histories. An older proof cannot silently assume a common finite bound on all live registers. Check the score without assuming an exact public law, preserve the private random choice of cut, and verify that no reference measurement is required. Ask the three reviewers to test the resulting statement independently. A separate terminal binary measurement proposed in the same round needs its own derivation.

**Practical limitation.** The $10^4$ penalty amplifies calibration errors. The historical sufficient per-population tolerance $10^{-6}/40004$ is about $2.5\times10^{-11}$. The finite-sample orders in [population precision](arguments/0019/round-1/graph.json.md#population_precision) concern other terminal score tests under a promise gap. They cannot be quoted as the cost of this four-population test. Present this as an observability result unless an implementable precision analysis supports stronger language.

## What else belongs where?

| Material | Recommended treatment | Scientific reason |
|---|---|---|
| [Fixed versus optimized reset target](arguments/0020/round-1/graph.json.md#fixed_target_distinction) | Short example in Section 2 | The same binary channel gives weights $1/4$ and $1/2$. This makes the distinction from an arbitrary replacement state concrete. |
| [Qubit witness](earlier/pilot/paper01.tex) and [exact check](earlier/v1/verification/check.py) | Optional warm-up or appendix | One deadline alone already requires coherent storage there. The main family instead admits a classical optimum at every isolated deadline. The two mechanisms must be distinguished. |
| [Noiseless register size](arguments/0020/round-1/graph.json.md#physical_consequence) | One sentence after Theorem 5.1 | Quadratic dimension means $2\log_2 d+O(1)$ qubits in the worst case. The noisy extension of the same entry requires a different experiment. |
| [Persistence and integrated cost](arguments/0008/round-1/graph.json.md#integrated_storage) | Strongest alternative second act, or a companion paper on duration | The earlier v1 draft asks how long a monitor must keep a register. The random clock changes the channel. The argument needs its own observation window, timing tolerance and accessible clock assumptions. |
| [Rotating model](arguments/0014/round-1/graph.json.md#exact_peak_fraction) and [interruption law](arguments/0014/round-1/graph.json.md#temporary_release_law) | Companion on late survivors, accuracy and memory release | The proposed limit $1/4$ for peak dimension divided by $m^2$ is for a different family with a slow mode. It cannot sharpen the constant for v2. The order of the late-time and large-dimension limits matters. |
| [Noisy storage with reports](arguments/0020/round-1/graph.json.md#reported_exact_threshold) and [partial recovery](arguments/0020/round-1/graph.json.md#partial_recovery_example) | Separate quantum information paper | The threshold uses an enlarged transmission experiment. Partial recovery obstructs transferring the converse to the original graph. The earlier literature objections to the coding claims remain outside the v2 review. |
| [Low-memory trade-offs](rounds/0005.md) and [random clocks](rounds/0006.md) | Retain the negative tests and earlier constructions as background | Different private records and access to clock labels change what can be proved. A matching name or rate is insufficient to merge the models. |

## Decision for this version

Keep v2 as a reproducible, reviewed baseline. Before posting it, prioritize a bounded consolidation of the population witness and the binary example. The trigger for a new version is a checked implication from observable statistics to the same memory lower bound with honest precision assumptions. If that transfer fails, preserve the obstruction here and keep v2. A longer paper is warranted only to the extent that it explains more of the physics of that same detector.

Avoid reinstating the isolated open-problem claim concerning width below $N$. The v2 review identified a candidate width-$N-1$ refinement. The revision correctly restricts the conclusion to the interval supplied by the proof.
