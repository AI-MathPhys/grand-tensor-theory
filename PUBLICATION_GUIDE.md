# Publication guide

[Programme](README.md) · [All papers](papers/) · [AI projects](README.md#ai-projects) · [Publications and manuscripts](README.md#publications-and-manuscripts) · [Templates](templates/)

Use this guide when starting a paper, reviewing a draft or preparing a new version. **Grand Tensor AI** identifies the research system. **AI-MathPhys** hosts the programme. [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator) coordinates the agents. **Aurélien Pélissier** maintains the system and receives questions at [aurelien.pelissier.38@gmail.com](mailto:aurelien.pelissier.38@gmail.com).

## Exchange with the research programmes

At the start of each Grand Tensor investigation, writing cycle and review, check the current [research exchange](research-exchange/) for this manuscript ID. Recheck before relying on a result or exporting a paper. Give corrections and withdrawals priority. Reconstruct any useful argument and record its assumptions, tests and disposition in the paper's existing research archive. The programme reviews changes in these archives for follow-up work.

## Choose the publication record

Record who contributed, who checked the manuscript and what was formally proved as separate facts. A human may supply the question, an agent may write the article and a human may subsequently verify one theorem. Preserve all three contributions.

| Manuscript | Home | Attribution and review |
| --- | --- | --- |
| Autonomous article | [Thematic folder](papers/) | Display **Grand Tensor AI** as the generating system. Name the contributing models and state the extent of any human review. |
| Autonomous article with Lean results | Same project and ID | Add a declaration-level coverage record, including assumptions, toolchain and limits of the translation. |
| Human-verified paper | Same folder and ID, linked from the [publications table](README.md#publications-and-manuscripts) | Give the authors, the exact document reviewed and the scope of verification. |

Record verification and publication venue separately. A mostly AI-written manuscript belongs on the [alphaXiv AI Track](https://www.alphaxiv.org/ai-track) even if a human later checks it. Assess authorship from actual intellectual contributions. Maintaining the software, supplying contact details or operating the submission account alone does not establish authorship. Credit prior theorems, ideas, datasets and manuscripts explicitly. Preserve the original author list of existing deposits.

## Paper identifiers

Use `GTT-XXX-NNN` for a paper. Each scientific series counts independently from 001. The [registry](registry.json) gives the current path and status for each paper. Cite a versioned HAL identifier for a deposited preprint.

1. Choose the primary series by the paper's central question. For a paper spanning several areas, add cross-links from the other areas.
2. Read the highest allocated number in that series on `main` and take the next one. Check for concurrent additions before merging. Keep the ID and path when the title or classification changes. Never recycle a retired ID.
3. Under `papers/XXX-theme/` create `XXX-NNN-short-slug/`. For example, [GTT-QIN-001](papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/) is the first quantum information project. The publication records below belong inside that folder.
4. Update the series README, the [catalogue](papers/README.md), the [repository overview](README.md) and the registry. Keep one paper folder and count only its primary series. Retain any secondary subjects as cross-links.
5. Use the full ID in the project README, manuscript record, provenance and bibliography key. Keep the working filenames `paper/main.tex` and `paper/main.pdf`.

### Registry and repository overview

The [Grand Tensor AI website](https://ai-mathphys.github.io/grand-tensor-theory/) and [RSS feed](https://ai-mathphys.github.io/grand-tensor-theory/feed.xml) follow the registry. For a public release, commit the paper's public files and [confirmed deposit record](website/README.md#publishing-a-paper) together on `main`. The Pages workflow runs Paper Writer Orchestrator to update the registry under the stable manuscript ID. It verifies the deposited PDF and publishes the site in the same run. New versions reuse the ID. A draft or completed referee review alone cannot trigger a publication entry.

Use the full scientific ID as the key in `registry.json` under `papers`. Set `id` to that same value. Include the `series`, `secondary_series`, `title` and repository-relative `path`. The `series` object lists all subject directories.

Record `authorship`, `verification` and `publication_status` independently. Keep unknown values null. Use `planned_authorship` for a proposal. Identify the reviewed file by its digest and document the scope of each review.

Update the subject counts in both READMEs. For an APP project, keep its [topic link](papers/APP-applications/#applications-by-topic) and [catalogue diagram](assets/grand-tensor-research-areas.svg) in sync with the registry. Keep project status markers in the catalogue diagram. The [overview diagram](assets/grand-tensor-overview.svg) shows research topics only. Update each diagram’s description when its contents change. List planned and actual AI projects in the [AI projects table](README.md#ai-projects). Describe active investigations under [Research in progress](README.md#research-in-progress). When a manuscript becomes available, list it in [Publications and manuscripts](README.md#publications-and-manuscripts) and link the paper and review evidence.

Link directly to the current `papers/` path in manuscript sources and PDFs. For a reviewed file, preserve a commit-specific link and its original checksum when updating the working copy.

## Paper folders

A proposal begins with its README. Create the remaining files as evidence becomes available. Keep the README focused on the current paper, its scientific scope, publication status and intended venue. Store review evidence and exact file identifiers in the supporting records.

| Path inside a project | Contents |
| --- | --- |
| `research-archive/` | Scientific record from the first investigation onward. Preserve proofs, branches, experiments, failures, corrections and reasons for exclusions. Start with the [archive template](templates/ai-paper/research-archive/README.md). |
| `README.md` | Working title, ID, proposed abstract, scope, target journal, checks, related papers, source passages and verification evidence. |
| `paper/main.tex`, `paper/main.pdf` | Self-contained LaTeX manuscript and its matching PDF. Include the bibliography, figures and generated disclosure files needed to rebuild it. |
| `review/report.md`, `review/report.pdf` | Separate referee reports on the same draft for the target journal. Keep each recommendation, its rationale and outstanding objections visible. Link the response log. |
| `review/responses.md` | Specific changes, unresolved issues and reasons for declining recommendations. |
| `verification/README.md` | How to reproduce each relevant check, with commands, versions, inputs, expected results and limitations. Include code and permissible data or persistent links. |
| `lean/` | When used, a rebuildable Lean project or a pinned link, declaration map, build result and axiom report. |
| `provenance.json` | Source revisions, model contributions, reviewers, checks, artifact hashes and public URLs. Keep private operational records outside the public export. |
| `CITATION.cff` | Citation information. Use the project's collective name for an agent-produced research artifact and preserve human credits when applicable. |
| `hal/` | For HAL deposits, the unmodified PDF including its HAL cover. Use the versioned HAL ID as the filename. |

The [templates](templates/) describe how to fill these files. A project can remain at the proposal stage indefinitely. Avoid empty reports, invented reviews or dummy releases. Use an immutable commit to identify the reviewed files. Keep deposited PDFs unchanged.

### Preserving the research

Keep one `research-archive/` in each paper folder. Link it from the project README. Maintain the complete history privately. In a public project, include a summary and only those records approved for release. Before reducing the scope, compare earlier rounds with the current claims. Record what was retained, what was superseded or disproved, and what could support a separate paper. Keep the assumptions, objections and reproducible evidence with each decision. Distinguish proposals, executed tests and later replays.

For orchestrated work, run `python -m pwo research-archive WORKSPACE` and then `python -m pwo research-archive WORKSPACE --verify` from the orchestrator checkout. Inspect the inventory for exclusions and missing rounds. Merge the checked archive into the private paper directory, preserving the evidence and project notes. Record separate locations for large or restricted inputs. Keep source documents, private conversations, credentials and provider logs out of the handoff. Exclude the private archive from public submission packages.

## From proposal to manuscript

1. **Select the question.** Read the proposal and linked source passages. Pin the programme commit, exact monograph editions, prior papers and orchestrator commit. Read the proofs and assumptions around each cited result. Distinguish inherited claims from the proposed advance and check for overlap with other projects.
2. **Prepare a private workspace.** Use a separate orchestrator workspace per paper. Pass the question and focused source excerpts, including relevant definitions and hypotheses. A full monograph can exceed the input preview. Record excluded material. Send only material the selected providers may receive.
3. **Investigate.** Compare the strongest relevant literature, construct counterexamples, track dependencies and state the physical assumptions separately. Preserve failed checks. Label numerical work as diagnostic unless it supplies a rigorous bound. A conjecture cannot serve as an unqualified premise for a theorem.
4. **Consolidate.** Freeze the claim list and references for the draft. Include complete arguments for the main results. Narrow or combine proposals when a separate paper would repeat existing work. Check whether the chosen profile supports the proposed venue.
5. **Write and review.** Draft the sections and figures, then review the full argument, physical interpretation, novelty and exposition. Revise or return to research if an objection affects a theorem. Repeat affected checks on the revised manuscript.
6. **Prepare a version.** Have the orchestrator produce the disclosure, role table, review report and verification record from the same run evidence. Build and inspect the final PDF, bind the reports to the exact file and follow the [release checks](#release-checks).

The [mathematical physics profile](https://github.com/AI-MathPhys/paper-writer-orchestrator/blob/e27874797d864c2a5ad22ee90e09297be9ed04c6/docs/mathematical-physics.md) examined here supports CMP and ATMP. Other journal names in the proposals indicate intended fit. Use a compatible profile and record any difference between the writing profile and target venue. Consult the pinned orchestrator revision for commands and live-run settings.

## First page and metadata

Keep the scientific title free of run IDs and administrative labels. For an autonomously written manuscript with completed AI review and no human manuscript review, display the following immediately under the title.

> **Grand Tensor AI**<br>
> AI-MathPhys · Grand Tensor Theory<br>
> *AI-generated manuscript · Automated scientific review · No human manuscript review*

Use the [LaTeX example](templates/ai-paper/paper/main.tex) as a layout reference. Change the status line when the facts differ. A draft awaiting review should say so. A partial human check should identify the relevant sections. Keep the maintainer's contact in the end statement.

| Field | Autonomous article with no human authors |
| --- | --- |
| Visible agent attribution | Grand Tensor AI |
| PDF title | Exact scientific title |
| PDF author | Empty |
| PDF creator | Paper Writer Orchestrator |
| alphaXiv human authors | Explicit `authors: []` to avoid automatic extraction of the agent line |
| Human ORCID | Omit when no human author is credited |
| Series identity | Programme and manuscript ID in the verification record |

If humans made author-level contributions, agree authorship with them, use the true byline and metadata, and describe the actual writing and review process. Do not remove a legitimate author to influence indexing. Automated indexing can still misattribute a paper.

## AI generation and scientific provenance

Place this unnumbered section after the main discussion and before the references. Begin any appendices on a fresh page after the references. Open with a short introduction that recalls the main result, explains why the additional arguments matter and connects them. Define the notation needed to read each part independently, motivate the proof or comparison and explain the conclusion before moving on.

Use this single paragraph for AI-written Grand Tensor manuscripts where the maintainer formulated the question, oversaw the research and did not review the manuscript. Typeset the first software mention as `the \texttt{paper-writer-orchestrator}`. Print both full repository URLs in parentheses. Keep the contact sentence in the same paragraph. Apply this wording only when it matches the actual roles.

> This manuscript was generated by the `paper-writer-orchestrator` (<https://github.com/AI-MathPhys/paper-writer-orchestrator>) as part of the Grand Tensor Theory programme (<https://github.com/AI-MathPhys/grand-tensor-theory>). Aurélien Pélissier, who maintains the software, formulated the research question and oversaw the research but did not review the manuscript. Questions about this manuscript, Paper Writer Orchestrator or the Grand Tensor Theory programme are welcome and may be addressed to Aurélien Pélissier at <aurelien.pelissier.38@gmail.com>.

Keep the research and verification table directly below the paragraph. Credit specific inherited arguments where they appear in the article and in the publication record. Document the scope of review, model overlap, outstanding objections and any earlier drafts in the linked reports.

In the review record, describe how reviewers were separated from writers. A separate session using the same model can perform a fresh review. Call it a same-model review. Reserve *cross-model review* for checks performed by a different model and describe any overlap. Neither arrangement establishes statistical independence. If a person checked only the proof of one result, state which result and what remains unchecked.

## Research and verification record

**The orchestrator writes this table for each manuscript version.** Each component accepts a list of models with a short description of each contribution. The following example illustrates a possible mixed run with a computational proposal, a revision and a final review. The [one-page preview](templates/ai-paper/preview.pdf) shows the layout. No run on GTT-QIN-001 is implied.

| Component | Illustrative record |
| --- | --- |
| Research programme | [Grand Tensor Theory](https://github.com/AI-MathPhys/grand-tensor-theory) |
| Project folder | [Example paper folder](https://github.com/AI-MathPhys/grand-tensor-theory/tree/main/papers/QIN-quantum-information/QIN-001-causal-quantum-stopping) |
| Manuscript identifier | GTT-QIN-001 |
| Mathematical investigation | GPT-6.3 Astra (conjectures, investigations and synthesis), Gemini 4 Neon (computational proposal) |
| Manuscript preparation | GPT-6.3 Astra (outline, revisions and figures), Gemini 4 Neon (initial prose) |
| Automated scientific review | GPT-6.3 Astra (rigour), Claude Fable 5.2 (physics, novelty and final exposition) |
| Editorial and visual review | Claude Fable 5.2 (section review and alignment), GPT-6.3 Astra (opening and figure review) |
| Formal verification | If run, name the Lean toolchain and checked declarations, with a link to coverage. Otherwise write “Not run”. |
| Human manuscript review | None in this example |
| Paper Writer Orchestrator | <https://github.com/AI-MathPhys/paper-writer-orchestrator> |
| Review and verification | Separate links to this paper's referee reports and verification records |
| Reproducibility materials | Link to the public archive |

Link the programme and the paper's public GitHub folder in every manuscript. Keep session counts, cycle numbers and round ranges in the run history. In the table, describe each model's contribution in words. Distinguish a proposed calculation from an executed one. The Lean kernel performs the formal check. Credit agents that generated, repaired or assessed the formalization separately.

### How to populate the table

Print the full orchestrator URL and keep commit identifiers in the machine-readable record. Set the paper's public `report_url` and `verification_url` and replace both template targets. Check the PDF links against the released report and verification instructions before publication.

The example follows [the model registry](https://github.com/AI-MathPhys/paper-writer-orchestrator/blob/e27874797d864c2a5ad22ee90e09297be9ed04c6/pwo/agents.py#L30-L36) and the [mathematical physics implementation](https://github.com/AI-MathPhys/paper-writer-orchestrator/tree/e27874797d864c2a5ad22ee90e09297be9ed04c6/pwo/mathphys) at `e278747`. At that revision, the aliases `astra`, `astra-math` and `astra-max` request `gpt-6.3-astra` with different effort settings. The `neon` route requests `gemini-4-neon` and `fable` requests `claude-fable-5-2`. Model names and routing may change.

1. **Select the exact cycle and round.** Read `cycles/<cycle>/snapshot/decision.json`, resolve its `round-N/` and match the manuscript, claim graph and revisions to the reviewed output. Include earlier contributions carried into this version. Preserve the orchestrator verdict verbatim.
2. **Resolve actual calls.** Reconcile `work/<cycle>/<key>/calls/*.json` with the model registry at the run commit. For supervised runs also use `work/monitor/events.jsonl` and `calls.csv`. The receipt's `provider` can be a route alias. Preserve the model ID, harness, task, effort, outcome, evidence reference and whether the result was reused. Record the exact returned version when known. If only the requested ID is available, identify it as configured and leave the provider build unknown.
3. **Assign contributions.** Use the actual role, task and output, including explicit overrides in the research and writing modules. Map `branch`, `investigate`, `synthesis` and `challenge` to investigation, and distinguish the computational branch. Map outline, section drafts, repairs and figures to preparation. Split `audit` by its review assignment. Record section, opening, alignment, figure and formalization reviews separately.
4. **Group by contribution.** For each component group accepted contributions by resolved model and harness, combining duties. One model may appear in several rows. Count different effort settings of one model once per row. Preserve distinct model versions. Credit accepted fallback work and reused outputs once. Keep timeouts, invalid answers and abandoned alternatives in the private audit trail. Never credit an unused default or infer an executed check from a proposal.
5. **Render from one record.** Write `provenance.json`, then derive the PDF table, disclosure, report and alphaXiv metadata from it. Reconcile gaps with the saved evidence. If a task cannot be traced, flag it explicitly and resolve material gaps before release. Refresh the record on every revision. A single-provider run must never inherit the mixed example's names.

These are requirements for the publication export. The current orchestrator supplies receipts and snapshots. Its mathematical physics renderer does not yet generate this complete release package.

## Review and verification

Keep the review tied to the version that readers see. Use the [report template](templates/ai-paper/review/report.md) and [response log](templates/ai-paper/review/responses.md).

- Distinguish the pre-draft scientific assessment in `round-N/referees.json` from the final assessment in `round-N/manuscript/referees.json`. Summarize the section reviews, alignment, figure checks and `feedback.md` separately. An editorial review alone does not establish a scientific review.
- Give each objection an ID, claim location, severity, response and final disposition. Preserve adverse findings, assumptions, counterexamples and changes in scope. Reopen material objections after any substantive edit. Include a stable link to the exact report in the paper.
- In `verification/`, record seeds, commands, input versions, expected outputs and tolerances. For analytic papers document proof checks and decisive limiting cases. For studies with no numerical work, say so.
- For Lean, map every claimed result to its statement, assumptions, declaration, toolchain, build result, axioms and translation review. Distinguish fully checked, restricted, encoded, open and unchecked claims. A checked term certifies its formal statement. The correspondence to the printed theorem requires separate scrutiny.

## Human verification

For new reviews, start with [the human review record](templates/human-review.md). Identify the reviewer, date, exact PDF hash, claims checked, methods, corrections, exclusions and unresolved issues. Only call a version human-verified within the documented scope. An author's check, an independent expert assessment and journal peer review have different meanings.

When a version receives human verification, keep its ID and thematic folder. Save the signed or attributed record under `review/` in that folder and link the reviewed snapshot from the [publications table](README.md#publications-and-manuscripts). Update the registry and project README. Reassess authorship only if the intellectual contributions change. Retain authorship and review evidence in provenance.

The maintainer designated the four listed HAL deposits as human-verified. Record missing review details as unknown. Assess later working copies separately.

## Release checks

- [ ] Compare the full research archive with the manuscript and review. Document consequential omissions, missing evidence and outstanding proof checks.

The [orchestrator workflow](https://github.com/AI-MathPhys/paper-writer-orchestrator/blob/e27874797d864c2a5ad22ee90e09297be9ed04c6/docs/mathematical-physics.md) distinguishes research, revision, formalization and author review. Keep `EXPLORE`, `REVISE`, `LEAN_PENDING`, `STALLED`, `SCREENED`, `CONSOLIDATED`, `ADVISORY_ONLY` and scripted examples out of the release queue. `READY_FOR_AUTHOR_REVIEW` is a journal workflow decision. It does not document a human review or authorize publication.

Use **READY_FOR_AI_TRACK** as a proposed, separate project status for an eligible AI preprint. It does not replace the orchestrator verdict or a journal's author review requirement. No job in this repository currently submits a manuscript.

- [ ] Verify attribution, permission to release the materials, originality, citation support and the scope of every main claim. Resolve significant scientific objections or revise the claim and repeat review.
- [ ] Rebuild the PDF. Check figures, bibliography, title, status, author metadata and model list. Confirm that the final version matches the reviewed science and that every claimed check has evidence.
- [ ] Archive the reviewed files and SHA-256 digests. Link public materials by version or immutable commit. This repository is public and uses the [MIT License](LICENSE). Keep raw agent workspaces private. Review files before committing them and exclude secrets, private inputs, session logs and restricted data. Retain applicable third-party notices.
- [ ] Check every promised report and reproducibility link without a signed-in session. Both this repository and [Paper Writer Orchestrator](https://github.com/AI-MathPhys/paper-writer-orchestrator) are public. Link to the reviewed files at a specific commit, attach them to a versioned release or append them to the paper. Never advertise an inaccessible report as public.
- [ ] Follow the [alphaXiv policy](https://www.alphaxiv.org/docs/submission-policy) and [submission interface](https://www.alphaxiv.org/docs/mcp). Supply the accurate title, abstract, human authors and `ai_disclosure`. Record `idea`, `literature`, `experiments`, `analysis` and `writing` individually as `ai`, `mixed` or `human` according to actual involvement. Describe absent experiments explicitly and check the current interface for treatment of inapplicable stages. Never invent a run.
- [ ] Include each contributing model, harness and contribution in the tools list. The current interface allows up to ten entries. Consolidate duplicate roles truthfully and preserve the complete record with the paper. If the form cannot faithfully represent a case, resolve that before submission.
- [ ] After authorized publication, record the confirmed public URL, date, report and archive in the project README. Keep the file digest and source commit in provenance. Explain corrections and reopen review for changed claims. Screening by the host is distinct from peer review.
