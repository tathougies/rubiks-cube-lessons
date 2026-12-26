# The Mathematics of the Rubik's Cube

Ten lessons in patterns, permutations, symmetry, and group theory, aimed at a mathematically curious second- or third-grader who knows fractions, long division, and factorization. The practical goal is to solve a standard 3×3 cube by the end.

**Status: workbook in development.** Lesson 1 is a finished student-facing chapter; lessons 2–10 remain detailed, teachable outlines. The Markdown is the canonical curriculum source; the LaTeX book is generated from it.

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

The beginner-method algorithms in this outline are conventional but depend on consistent viewing orientation. Each algorithm needs a verified, diagrammed execution case before this becomes a standalone child-facing textbook. `tools/check.py` validates structural information, not full cube group behavior. A simulator with orientation conventions and property-based tests is a planned next milestone.

## Student workbook chapters

Lesson 1 is now written for the child, with vector diagrams, physical experiments, answer space, and a corresponding parent answer key. Use `make lesson1` for the standalone printable chapter. The remaining lessons are outline drafts. The Actions artifact includes both PDFs.
