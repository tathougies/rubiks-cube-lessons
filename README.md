# The Mathematics of the Rubik's Cube

Ten lessons in patterns, permutations, symmetry, and group theory, aimed at a mathematically curious second- or third-grader who knows fractions, long division, and factorization. The practical goal is to solve a standard 3×3 cube by the end.

**Status: workbook in development.** Lessons 1–4 are finished student-facing chapters; lessons 5–10 remain detailed, teachable outlines. The Markdown is the canonical curriculum source; the LaTeX book is generated from it.

## Build

Requirements: `pandoc`, `latexmk`, `lualatex`, and a reasonably complete TeX Live installation (including `texlive-latex-extra` / `texlive-luatex`).

```sh
make check   # check chapter inventory and algorithm metadata
make book    # builds book.pdf
make clean
```

On every push or pull request, GitHub Actions runs checks, compiles `book.pdf`, and uploads a downloadable **rubiks-cube-book** artifact. The build also runs on `workflow_dispatch`.

## Structure

- `curriculum/COURSE.md` — objectives, sequencing, pedagogy, accuracy notes.
- `chapters/01-*.md` … `10-*.md` — student lesson outlines, with exercises and solving milestones.
- `parent-guide.md` — **at the end of the book**, contains preparation, teaching notes, answers, and error recovery.
- `main.tex`, `style/book.sty` — LuaLaTeX design system.
- `tools/check.py`, `tools/algorithms.json` — simple manuscript and algorithm checks.
- `.github/workflows/build.yml` — reproducible PDF build and artifact upload.

## Editorial principles

1. **Predict → experiment → observe → explain → generalize → prove.**
2. Every mathematical idea is tied to a concrete action.
3. Do not treat algorithm memorization as understanding; also do not delay practical solving until the last chapter.
4. Explain mathematical impossibility only after ample manipulation of real pieces.
5. All images of actual cube states should eventually come from a verified cube-state renderer, not guessed AI diagrams.

## Correctness notes

The beginner-method algorithms in this outline are conventional but depend on consistent viewing orientation. Each algorithm needs a verified, diagrammed execution case before this becomes a standalone child-facing textbook. `tools/check.py` validates structural information, not full cube group behavior. The facelet simulator in `tools/test_turns.py` and `tools/cross.py` tests turn conventions and the complete Lesson 3 daisy/cross method on 400 deterministic scrambles. The cross diagrams are generated from reachable cube states; Lesson 4 adds inverse and first-layer corner tests on 300 deterministic scrambles in `tools/corners.py`. Later algorithms still need verification.

## Student workbook chapters

Lessons 1–4 are now written for the child, with vector diagrams, physical experiments, answer space, and a corresponding parent answer key. Use `make lesson1`, `make lesson2`, `make lesson3`, and `make lesson4` for the standalone printable chapters. The remaining lessons are outline drafts. The Actions artifact includes all generated PDFs.

## Website and GitHub Pages

`make site` compiles the book and the standalone student workbooks and worksheets, extracts every chapter and the parent guide as separate PDFs using actual PDF bookmarks, and builds the static website in `site-output/`. Install Python's `pypdf` package in addition to the toolchain above (on Ubuntu: `python3-pypdf`).

On a push to `main`, GitHub Actions builds the site, uploads the PDFs as downloadable artifacts, and deploys the static site directly from a Pages artifact. Generated PDFs and site output are not committed to Git. In repository **Settings → Pages**, set **Build and deployment → Source** to **GitHub Actions**.

The intended public address is https://tathougies.github.io/rubiks-cube-lessons/ once Pages is enabled and deployed.

Edit `site/index.html`, `site/style.css`, or `tools/build_site.py` on main; the legacy gh-pages branch is no longer used for deployment. The site generator marks chapters 5–10 as outlines until they are developed into student workbooks.

### Short worksheet path

Use `make worksheet1`, `make worksheet2`, `make worksheet3`, or `make worksheet4` to build short one-page mini-lessons. Lessons 3 and 4 have four sheets. The full illustrated chapter remains available separately for reference and enrichment. The website presents the worksheet as the primary student activity, with the chapter available as an optional supplement.
