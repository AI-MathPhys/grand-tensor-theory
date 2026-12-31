# Publication templates

Start each project with its own [research archive](ai-paper/research-archive/README.md). Keep it separate from the manuscript and deposit files.

[Paper identifiers](../PUBLICATION_GUIDE.md#paper-identifiers) · [Registry](../registry.json) · [Publication guide](../PUBLICATION_GUIDE.md) · [All papers](../papers/) · [AI projects](../README.md#ai-projects) · [Publications and manuscripts](../README.md#publications-and-manuscripts)

[Preview the byline, AI statement and multi-model table in one page](ai-paper/preview.pdf).

These templates describe what the publication stage of Paper Writer Orchestrator should produce. The project folder is the destination. Keep the live orchestrator workspace and its private receipts separate.

| File | How to use it |
| --- | --- |
| [Project README additions](ai-paper/README.md) | Append the relevant fields to the existing proposal. Keep its research plan and ID. |
| [Provenance](ai-paper/provenance.json) | Populate from the version's source and execution records. An empty value means unknown or pending, never a passed check. |
| [LaTeX manuscript](ai-paper/paper/main.tex) | Demonstration using the AMS article class. Keep the project's scientific body, theorem environments and references. |
| [Generated fields](ai-paper/paper/record.tex) | Illustrative mixed routing only. Regenerate the file from the current record for every version. |
| [End statement](ai-paper/paper/disclosure.tex) | Place after the main argument, followed by the bibliography. Start the appendices on a new page with an introduction to their argument. |
| [Scientific report](ai-paper/review/report.md) and [responses](ai-paper/review/responses.md) | Fill from final scientific and editorial reviews, then render a readable report PDF. |
| [Verification](ai-paper/verification/README.md) | Record checks, inputs, expected results and coverage. Add the Lean project or a pinned reference when used. |
| [Citation example](ai-paper/CITATION.cff.example) | Produce `CITATION.cff` for the released artifact. Use the actual author list for human papers. |
| [Human review](human-review.md) | Store the completed review against the exact version checked. |

## Multi-model data

Use one object per distinct model and harness in `models`. Give it a local key, the model identifier resolved from the pinned registry, the reported version when available, and its harness. Use the local key in any number of entries in `contributions`. A component can receive work from any number of models. Record substantive changes to drafts as well as first drafts.

For example, these two contributions share the same scientific review row. The evidence IDs below illustrate the format. A live export must use its own records.

```json
{
  "models": [
    {"key": "m1", "configured_id": "gpt-6.3-astra", "reported_version": null, "harness": "Codex"},
    {"key": "m2", "configured_id": "claude-fable-5-2", "reported_version": null, "harness": "Claude Code"}
  ],
  "contributions": [
    {"component": "scientific_review", "model": "m1", "role": "audit", "task": "rigour", "evidence": ["R1"]},
    {"component": "scientific_review", "model": "m2", "role": "audit", "task": "physics and novelty", "evidence": ["R2"]}
  ]
}
```

Use `investigation`, `preparation`, `scientific_review`, `editorial_review` and `formalization` as component names, adding others for distinct contributions. The same evidence can support multiple duties. Keep receipt paths, raw conversations and internal task data private. Use stable public references to the relevant report findings or verification records.

## Rendering the example

From `templates/ai-paper/paper/`, run `pdflatex -no-shell-escape -halt-on-error main.tex` twice. The sample deliberately displays a template notice and leaves links unpublished. It cannot be used as a review attestation. For a real manuscript the exporter must supply escaped LaTeX text, valid versioned links and the review wording warranted by the evidence. Remove the demonstration notice only after replacing the sample values and body. The [guide](../PUBLICATION_GUIDE.md#release-checks) lists the final checks.
