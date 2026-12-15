#!/usr/bin/env bash
# Build English and German 16:9 Beamer PDFs for Episode 11.
set -euo pipefail
cd "$(dirname "$0")"

build() {
  local lang="$1"
  local def="$2"
  local out="episode11_automated_driving_${lang}"
  local tex="${out}.tex"
  printf '\\newcommand{\\ENDE}[2]{%s}\n\\input{episode11_automated_driving_beamer.tex}\n' "$def" > "$tex"
  pdflatex -interaction=nonstopmode -halt-on-error "$tex" >/tmp/ep11_"$lang".log
  pdflatex -interaction=nonstopmode -halt-on-error "$tex" >/tmp/ep11_"$lang".log
  echo "wrote ${out}.pdf"
}

build en '#1'
build de '#2'
echo done
