# Repository instructions for contributors and coding assistants

- `chapters/*.md` and `parent-guide.md` are the canonical source; do not edit generated `build/` files.
- Read `curriculum/COURSE.md` before revising instructional order.
- Use standard Singmaster notation and explicitly state the viewing convention whenever teaching an algorithm.
- Before representing an algorithm as verified, add a cube simulator test for the exact start/end piece states and orientation. The initial `tools/check.py` is only a structural validator.
- Keep parent guide after Lesson 10 via `\appendix` and `\input{build/parent-guide.tex}`.
- Run `make check` and `make book` after modifications. Avoid checking generated PDF files into Git; use GitHub Actions artifacts.
- Never invent diagram states; generate figures from verified piece-state data.
