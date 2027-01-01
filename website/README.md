# Grand Tensor AI website

[Public site](https://ai-mathphys.github.io/grand-tensor-theory/) · [RSS](https://ai-mathphys.github.io/grand-tensor-theory/feed.xml) · [Deployment history](https://github.com/AI-MathPhys/grand-tensor-theory/actions/workflows/website.yml)

## Publishing a paper

The [workflow](../.github/workflows/website.yml) runs the [orchestrator synchronizer](https://github.com/AI-MathPhys/paper-writer-orchestrator/blob/00e741749f49b3403cfc3cf63cc1ebce7e0bbe40/pwo/grand_tensor.py) on pushes to `main` that change the registry, papers, site or workflow. Archive-only changes are excluded. A daily reconciliation catches releases from bot pushes that bypass GitHub's normal triggers. It skips deployment when the registry is already current.

The publishing agent delivers the exact public PDF, ordered authors, metadata and confirmation under `papers/<series>/<paper>/`. Reuse the manuscript ID for each revision. The workflow creates or updates the paper's entry in [registry.json](../registry.json) automatically, preserving the RSS identifier, planned authorship and cross-links. No manual registry edit is needed.

- The [QIN-001 provenance](../papers/QIN-quantum-information/QIN-001-causal-quantum-stopping/provenance.json) illustrates a confirmed versioned deposit. The synchronizer reads the top-level provenance and checks the release date, published version, title, authors and PDF checksum.
- For an alphaXiv publication without a complete deposit history, the agent can include the successful response fields `status` and `url` in `alphaxiv/result.json`, with the Grand Tensor manuscript ID in `provenance.json`, the submitted metadata and the exact PDF. The synchronizer compares the public alphaXiv record and download without an API key. Never include credentials or private logs.
- HAL deposits use the deposit metadata and archived PDF in preference to an editable working copy. Drafts, nested checkpoints and research archives cannot create publication entries.

The workflow tests and builds the site before it pushes a registry change. It deploys that build directly because GitHub's workflow token does not trigger another push run. A conflicting identity, older version or PDF mismatch stops the update. Correct the release records in the paper folder and push them together. A repeat run on the same release produces no extra registry commit.

The site uses a HAL deposit PDF in preference to the editable version. Other papers normally supply `paper/main.pdf`. Use the entry's `pdf` for an alternative file relative to the paper folder. Public reports come from `review/report.pdf`, a declared report in provenance, or a link to `review/report.md`. Citation downloads use `CITATION.cff`. The abstract and byline can come from `alphaxiv/metadata.json`. Keep this metadata in sync with the released paper. The site never submits a manuscript.

## Local checks

From the repository root, with Python 3.10 or newer, use a fresh output directory.

~~~sh
python -B -m unittest discover -s website -v
python -B website/build.py _site
python -m http.server 8000 --bind 127.0.0.1 --directory _site
~~~

Open http://127.0.0.1:8000/. The complete HTML and RSS are built with the Python standard library. JavaScript adds search, filters, citation copying and geometric illustrations. No browser API keys or external font requests are involved.

The illustrations are mathematical line drawings, separate from the scientific figures. [Newsreader](https://fontsource.org/fonts/newsreader) and [DM Sans](https://fontsource.org/fonts/dm-sans) are self-hosted under their SIL Open Font Licenses in `assets/fonts/`.
