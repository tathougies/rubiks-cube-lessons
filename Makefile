SHELL := /bin/bash
PANDOC := pandoc
LATEXMK := latexmk
CHAPTERS := $(sort $(wildcard chapters/*.md))
CONVERTED := $(patsubst chapters/%.md,build/chapters/%.tex,$(CHAPTERS))

.PHONY: all book check clean
all: book
check:
	python3 tools/check.py
	python3 tools/test_turns.py
	python3 tools/cross.py
	python3 tools/corners.py

build/chapters/%.tex: chapters/%.md
	mkdir -p build/chapters
	$(PANDOC) --from=markdown-auto_identifiers --to=latex --top-level-division=chapter -o $@ $<

build/parent-guide.tex: parent-guide.md
	mkdir -p build
	$(PANDOC) --from=markdown-auto_identifiers --to=latex --top-level-division=chapter -o $@ $<

book: check $(CONVERTED) build/parent-guide.tex main.tex style/book.sty style/workbook.sty style/turns.sty style/cycles.sty style/inverses.sty build/cross-diagrams.tex build/corner-diagrams.tex
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
	cp build/main.pdf book.pdf

clean:
	rm -rf build book.pdf lesson-*.pdf worksheet-*.pdf site-output

.PHONY: lesson1
lesson1: build/chapters/01-geometry.tex lesson-01.tex style/book.sty style/workbook.sty
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build lesson-01.tex
	cp build/lesson-01.pdf lesson-01.pdf

.PHONY: site
site: book lesson1 lesson2 lesson3 lesson4 worksheet1 worksheet2 worksheet3 worksheet4
	python3 tools/build_site.py

.PHONY: worksheet1
worksheet1: worksheets/01-geometry.tex style/book.sty style/workbook.sty
	mkdir -p build
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build -jobname=worksheet-01 worksheets/01-geometry.tex
	cp build/worksheet-01.pdf worksheet-01.pdf

.PHONY: lesson2 worksheet2
lesson2: build/chapters/02-notation.tex lesson-02.tex style/book.sty style/workbook.sty style/turns.sty
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build lesson-02.tex
	cp build/lesson-02.pdf lesson-02.pdf

worksheet2: worksheets/02-notation.tex style/book.sty style/workbook.sty style/turns.sty
	mkdir -p build
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build -jobname=worksheet-02 worksheets/02-notation.tex
	cp build/worksheet-02.pdf worksheet-02.pdf

build/cross-diagrams.tex: tools/cross.py tools/test_turns.py
	python3 tools/cross.py --generate

.PHONY: lesson3 worksheet3
lesson3: build/chapters/03-cycles.tex lesson-03.tex style/book.sty style/workbook.sty style/turns.sty style/cycles.sty build/cross-diagrams.tex
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build lesson-03.tex
	cp build/lesson-03.pdf lesson-03.pdf

worksheet3: worksheets/03-cycles.tex style/book.sty style/workbook.sty style/turns.sty style/cycles.sty build/cross-diagrams.tex
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build -jobname=worksheet-03 worksheets/03-cycles.tex
	cp build/worksheet-03.pdf worksheet-03.pdf

build/corner-diagrams.tex: tools/corners.py tools/cross.py tools/test_turns.py
	python3 tools/corners.py --generate

.PHONY: lesson4 worksheet4
lesson4: build/chapters/04-inverses.tex lesson-04.tex style/book.sty style/workbook.sty style/turns.sty style/inverses.sty build/corner-diagrams.tex
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build lesson-04.tex
	cp build/lesson-04.pdf lesson-04.pdf

worksheet4: worksheets/04-inverses.tex style/book.sty style/workbook.sty style/turns.sty style/inverses.sty build/corner-diagrams.tex
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build -jobname=worksheet-04 worksheets/04-inverses.tex
	cp build/worksheet-04.pdf worksheet-04.pdf
