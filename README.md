Note: This repo is the first test run of the public AI plan templates living in [ai-plans-for-learning-infectious-disease-modeling-repo](https://github.com/sjijon/ai-plans-for-learning-infectious-disease-modeling-repo). The executed plans were inspired by a precursor project I build to learn about the approaches used to model tuberculosis [https://github.com/sjijon/learning-tb-modeling](https://github.com/sjijon/learning-tb-modeling). No further development of this project (content, model, literature review) is planned, for now.

# Learning Malaria Modeling

## Purpose
Build a compact learning repo for malaria epidemiology and deterministic ODE modeling, with a literature review, a toy transmission model, and notebooks for baseline simulation and sensitivity analysis.

## Goals
- Learn malaria epidemiology and natural history
- Learn compartmental modeling and the next-generation matrix for `R0`
- Build and explore a toy SEIR+SEI malaria model
- Use AI plans/skills to keep work structured and reproducible

## Project structure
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
└── .cursor/
    └── context/
        ├── context_toy_model.md
        ├── context_literature_review.md
        └── context_consistency.md
```

## Components
- `malaria_overview/` contains the literature review ([`modeling_malaria.pdf`](malaria_overview/modeling_malaria.pdf)), its LaTeX source, and references.
- `malaria_toy_model/` contains the model code and notebooks. Start with [`01_malaria_model.ipynb`](malaria_toy_model/notebooks/01_malaria_model.ipynb), then run [`02_sensitivity_analysis.ipynb`](malaria_toy_model/notebooks/02_sensitivity_analysis.ipynb). See [`malaria_toy_model/README.md`](malaria_toy_model/README.md) for details.
- `ai_approach/` documents the AI workflow ([`ai_approach.pdf`](ai_approach/ai_approach.pdf)) and its LaTeX source.
- `requirements.txt` pins Python dependencies for the toy model.
