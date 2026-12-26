SHELL := /bin/bash
PANDOC := pandoc
LATEXMK := latexmk
CHAPTERS := $(sort $(wildcard chapters/*.md))
CONVERTED := $(patsubst chapters/%.md,build/chapters/%.tex,$(CHAPTERS))

.PHONY: all book check clean
all: book
check:
	python3 tools/check.py

build/chapters/%.tex: chapters/%.md
	mkdir -p build/chapters
	$(PANDOC) --from=markdown-auto_identifiers --to=latex --top-level-division=chapter -o $@ $<

build/parent-guide.tex: parent-guide.md
	mkdir -p build
	$(PANDOC) --from=markdown-auto_identifiers --to=latex --top-level-division=chapter -o $@ $<

book: check $(CONVERTED) build/parent-guide.tex main.tex style/book.sty
	$(LATEXMK) -lualatex -interaction=nonstopmode -halt-on-error -file-line-error -output-directory=build main.tex
	cp build/main.pdf book.pdf

clean:
	rm -rf build book.pdf
