# Publishing the course website (20261)

Students use <https://msfasha.github.io/307307-BI-Methods-Generative-AI/>.
Only the current semester folder (`20261/`) is published. Older semesters are not.

## Material versions

Teaching sources are in `20261/material/`:

- `Agentic AI/`: Module 0 (setup) and Modules 1–6.
- `AI Governance/v1/`: the earlier original governance material, retained as an archive.
- `AI Governance/v2/`: the revised academic-format material.
- `AI Governance/CURRENT_VERSION`: the single source of truth for the published governance version.

The website, GitHub README student links, rolling release and download bundles publish only the designated current governance version. Archived versions are available in the repository, not included in the current student downloads. Existing Pages URLs and release-asset names stay unchanged.

To prepare v3, copy the entire active version folder (including notes, images and activities) to a new version directory. Edit the new files there; leave the prior versions unchanged. When ready to publish, change `CURRENT_VERSION` to `v3`, run the commands below, and commit the new folder, version setting and regenerated README together:

```bash
python3 20261/site/build.py
python3 20261/site/publish_release.py --write-readme --no-push
```

Never run the historical `20261/rename_modules.sh` script on the versioned material; it predates this layout. Git does not track ignored editable PPTX/DOCX files on a local computer, so preserve those separately or arrange them manually in the appropriate version after pulling the restructure.

## How it works

- `20261/site/build.py` stages the teaching files, runs `quarto render`, and zips the downloads.
  It never edits the teaching sources. Output goes to `20261/_build/site/` (gitignored).
- `.github/workflows/publish-course.yml` runs the build on GitHub and deploys to GitHub Pages.
  It runs on every push to `main` that touches `20261/**`, or manually (Actions tab > Run workflow).
- One-time setup (done): repo Settings > Pages > Source = **GitHub Actions**.
- Quarto is only a Markdown/notebook-to-HTML converter here. No R is used and no code is executed
  (`execute: enabled: false`), so labs show saved outputs only.

## Student downloads (GitHub Release, for networks that block GitHub Pages)

Some university networks block `msfasha.github.io` but not github.com. The repository `README.md`
is the student front door: a "For students" table (generated between the `STUDENT-LINKS` markers)
links to every PDF and ZIP, plus the committed notebooks, which GitHub renders in the browser.
The downloadable files are attached to one rolling release, tag `materials`, and the links use
`releases/latest/download/<file>`. There is no second repository and no generated file in git.

`20261/site/publish_release.py` copies the module PDFs (notes, slides, activity, extended notes) and
the two ZIPs built by `build.py` into one flat folder (`20261/_build/release`, names like
`module-3-slides.pdf`), checks that the README table matches, and uploads with `gh release`.
The GitHub Actions workflow runs it after the build with the built-in token; locally it needs `gh auth login`.

- After adding, renaming or removing a PDF or notebook, run `python3 20261/site/publish_release.py --write-readme`
  and commit the README. The workflow fails on a stale table, so students never see broken links.
- `--no-push` stages and checks without uploading. Run `build.py` first (it builds the ZIPs).
- Keep "latest" on this release: it is the only release, and the script passes `--latest`.

## README link (keep this)

The top of the repository `README.md` must keep a link that opens the course website, right under the title,
as in the Applied Statistics repo:

```md
[Open the student course website](https://msfasha.github.io/307307-BI-Methods-Generative-AI/) (current semester, 20261).
```

When starting a new semester, update this link text and the `SRC`/paths in `20261/site/build.py` and the workflow.
Also set the repository "Website" field (the gear next to About on the repo home page) to the same URL.

Preview locally: `python3 20261/site/build.py`, then open `20261/_build/site/index.html`.

## What each module folder must contain

Files are found by name suffix, so keep these names:

| File | Becomes |
|---|---|
| `*_notes.md` (+ `img/`) | Lecture notes (HTML) |
| `*_notes.pdf`, `*_slides.pdf`, `*_activity.pdf` | PDF links and the PDF zip |
| `*.ipynb` | Lab (HTML) and notebook download |
| `*.csv`, `*.txt`, `support files/` | Lab data, included in the notebooks zip |
| `extended/*.pdf` | "Extended lecture notes: name (PDF) - (optional)" links (whole text is the link) (not in the PDF zip, they are large) |

PPTX/DOCX are gitignored, so they never reach the site. Folders starting with `skip_` are ignored.
To add or rename a module, edit the `MODULES` list at the top of `build.py`.
Extended slides for modules without a natural match (Evaluating Agents, Multi-Agent, Multi-Modal,
Code Agents) live under Module 6 `extended/`.

Notebook downloads are staged under `_dl/` on purpose: Quarto rewrites any link to a rendered `.ipynb` into its
`.html`, so the raw copies live in a folder it does not render.

## Theme (keep this)

This look is now the shared theme for all courses. The full spec is `petra_theme/petra_theme.md`
(beside the course folders, copy in the Applied Statistics repo at `assets/petra-theme.md`).
Keep `20261/site/styles.css` and `307312-Applied-Statistics/assets/petra-brand.css` in sync with it.


Petra burgundy `#7a1f3d` on Quarto's `cosmo` theme: headings and links burgundy, navbar burgundy
with **white** links, search icon included. All of it is in `20261/site/styles.css`. Layout: homepage lists modules under
"Agentic AI" and "AI Governance", then Downloads (labs zip, PDFs zip, GitHub link); each module has
its own page of links.

## Before you publish

Notebooks and notes become public. Check for API keys first (placeholders like `YOUR_GEMINI_API_KEY` are fine).

## Module page layout

One line per item; several formats of the same item are listed side by side, not as separate lines:
`Lecture notes: HTML · PDF`, `Lab: HTML · Notebook (.ipynb)`, `Slides: PDF`, `Activity: PDF`.
Extended lectures are one linked line each: `Extended lecture notes: <name> (PDF) - (optional)`.
