# Context: Literature review

## Purpose
Provide a concise LaTeX literature review of malaria epidemiology, modeling approaches, and the biological rationale for the toy model.

## File locations
- LaTeX source: `malaria_overview/modeling_malaria.tex`
- Compiled PDF: `malaria_overview/modeling_malaria.pdf`
- References: `malaria_overview/references.bib`

## Section structure
1. Malaria epidemiology and natural history
2. Mathematical modeling approaches for malaria
3. The model used in this project (biological rationale only)

## References included (BibTeX keys)
- `hay2010globalburden`
- `snow2005globaldistribution`
- `dalrymple2015malariamapping`
- `meibalan2016biologytransmission`
- `bousema2017determinants`
- `mandal2011mathematicalreview`
- `lover2014incubation`
- `reyburn2005casefatality`

## LaTeX conventions
- `\documentclass[11pt]{article}`
- `geometry` with 1-inch margins
- `xcolor` with `dvipsnames`
- `hyperref` with MidnightBlue links (`linkcolor`, `citecolor`, `urlcolor`)
- `natbib` with `plainnat`
- Includes a TikZ flow diagram of the malaria lifecycle

## Compile command
- `latexmk -pdf -interaction=nonstopmode -file-line-error modeling_malaria.tex`
