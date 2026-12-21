#!/usr/bin/env bash
# Rebuild the home page figures (TikZ -> PDF -> SVG), light and dark.
# Needs: python3, xelatex (TeX Live with pgf/pgfplots, mathastext, TeX Gyre fonts), pdftocairo (poppler).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p build && cd build
python3 ../make_figures.py
for f in *-light.tex *-dark.tex; do xelatex -interaction=nonstopmode -halt-on-error "$f" >/dev/null; done
for f in replay-*.pdf distance-*.pdf pcqa-*.pdf; do pdftocairo -svg "$f" "../../images/figures/${f%.pdf}.svg"; done

# Publication overview figures (files/). The SPIC 2026 one reads real data from a
# clone of github.com/michaelneri/emotion-recognition-human-movements: set EMO_REPO.
if [ -n "${EMO_REPO:-}" ]; then
  python3 ../make_paper_figures.py
  for f in spic2026-overview access2024-overview; do
    xelatex -interaction=nonstopmode -halt-on-error "$f.tex" >/dev/null
    pdftocairo -svg "$f.pdf" "../../files/$f.svg"
  done
fi
echo "Figures written to images/figures/"
