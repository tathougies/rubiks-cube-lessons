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

build/chapters/%.tex: chapters/%.md
	mkdir -p build/chapters
	$(PANDOC) --from=markdown-auto_identifiers --to=latex --top-level-division=chapter -o $@ $<

build/parent-guide.tex: parent-guide.md
	mkdir -p build
	$(PANDOC) --from=markdown-auto_identifiers --to=latex --top-level-division=chapter -o $@ $<

book: check $(CONVERTED) build/parent-guide.tex main.tex style/book.sty style/workbook.sty style/turns.sty
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
	cp build/main.pdf book.pdf

clean:
	rm -rf build book.pdf lesson-*.pdf worksheet-*.pdf site-output

.PHONY: lesson1
lesson1: build/chapters/01-geometry.tex lesson-01.tex style/book.sty style/workbook.sty
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build lesson-01.tex
	cp build/lesson-01.pdf lesson-01.pdf

.PHONY: site
site: book lesson1 lesson2 worksheet1 worksheet2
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
