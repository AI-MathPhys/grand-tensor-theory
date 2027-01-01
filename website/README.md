# Grand Tensor AI website

[Public site](https://ai-mathphys.github.io/grand-tensor-theory/) · [RSS](https://ai-mathphys.github.io/grand-tensor-theory/feed.xml) · [Deployment history](https://github.com/AI-MathPhys/grand-tensor-theory/actions/workflows/website.yml)

## Publishing a paper

The [registry](../registry.json) determines which papers appear. The [workflow](../.github/workflows/website.yml) builds on pushes to `main` that change the registry, paper files, site or workflow. Archive-only changes are excluded. Push a revision under the same ID to update its existing entry and RSS identifier.

1. Register the paper in its scientific series. Include its stable ID, title, folder path and ordered `authors`. A draft or proposal appears in the research catalogue with its status. Its files stay out of the Pages deployment.
2. Add the public URL and release date. The site reads `public_url` and an ISO `date` from the entry, with fallbacks to the paper's `provenance.json` release or deposit. HAL, alphaXiv and DOI identifiers can supply publication links. The site's author filter uses the exact name Grand Tensor AI or the registry's AI authorship designation.
3. Set `publication_status` to `preprint` or `published` when the paper is public. The generator also recognizes `journal`, `conference` and `released`. Push this change with the release files. There is no website-specific publication list to edit.
4. Check the workflow result and follow the publication links. Use **Run workflow** on main to rebuild manually if needed. An automated publisher using GitHub's built-in workflow token should dispatch this workflow explicitly after its push.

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
