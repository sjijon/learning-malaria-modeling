# Context: Consistency

## Canonical file tree (top-level)
```
.
├── ai_approach/
│   ├── ai_approach.tex
│   └── ai_approach.pdf
├── malaria_overview/
│   ├── modeling_malaria.tex
│   ├── modeling_malaria.pdf
│   ├── references.bib
│   └── malaria_programs_stakeholders.{tex,pdf}
├── malaria_toy_model/
│   ├── README.md
│   ├── src/
│   │   ├── __init__.py
│   │   ├── model.py
│   │   ├── parameters.py
│   │   └── plotting.py
│   └── notebooks/
│       ├── 01_malaria_model.ipynb
│       └── 02_sensitivity_analysis.ipynb
├── requirements.txt
└── .cursor/context/
    ├── context_toy_model.md
    ├── context_literature_review.md
    ├── context_ai_approach.md
    └── context_consistency.md
```

## Cross-references
- `malaria_overview/modeling_malaria.tex` references the toy model notebook location.
- `malaria_toy_model/notebooks/01_malaria_model.ipynb` links to the literature review PDF.
- `README.md` links to the literature review PDF, toy model notebooks, and AI approach PDF.

## Naming conventions
- Overview folder: `malaria_overview`
- Model folder: `malaria_toy_model`
- Notebook numbering: `01_*` for baseline, `02_*` for sensitivity
- Context files: `context_*.md` under `.cursor/context/`

## Known issues
- None reported as of the last update.
