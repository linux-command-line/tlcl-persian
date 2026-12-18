# ساخت کتاب «خط فرمان لینوکس» از منبع LaTeX (XeLaTeX + xepersian)
#
#   make            ساخت PDF  ->  build/tlcl-persian-1st-edition.pdf
#   make check      بررسی ساختار منبع (بدون نیاز به TeX)
#   make stats      آمار منبع
#   make outline    ساخت دوبارهٔ docs/outline.md
#   make watch      ساخت خودکار با هر ذخیره
#   make clean      پاک‌کردن فایل‌های ساخت
#
# متغیرها:  make NAME=my-name   |   make PY=python

NAME    ?= tlcl-persian-1st-edition
MAIN    := main
BUILD   := build
LATEXMK ?= latexmk
PY      ?= python3

SOURCES := $(MAIN).tex $(wildcard preamble/*.tex parts/*.tex chapters/*.tex frontmatter/*.tex backmatter/*.tex) $(wildcard images/*) $(wildcard fonts/*.ttf)
LMFLAGS := -xelatex -jobname=$(NAME) -outdir=$(BUILD) -interaction=nonstopmode -halt-on-error -file-line-error

.DEFAULT_GOAL := pdf

all: pdf

pdf: $(BUILD)/$(NAME).pdf

$(BUILD)/$(NAME).pdf: $(SOURCES)
	$(PY) tools/check.py --quiet
	$(LATEXMK) $(LMFLAGS) $(MAIN).tex
	@echo "PDF: $@"

check:
	$(PY) tools/check.py

stats:
	$(PY) tools/check.py stats

outline:
	$(PY) tools/check.py outline

watch:
	$(LATEXMK) $(LMFLAGS) -pvc $(MAIN).tex

clean:
	-$(LATEXMK) -C -outdir=$(BUILD) -jobname=$(NAME) $(MAIN).tex
	rm -rf $(BUILD)

help:
	@sed -n '2,13p' Makefile

.PHONY: all pdf check stats outline watch clean help
