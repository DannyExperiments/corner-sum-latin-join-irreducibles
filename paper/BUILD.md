# Manuscript build

Run the following in this directory on a TeX Live system with AMS-LaTeX and BibTeX.

    latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex

A local Tectonic build with a cached offline TeX bundle produced the enclosed A4 PDF. The pinned build workflow compiles the LaTeX and bibliography on a clean runner.
