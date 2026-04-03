# Malaria toy model

## Model description
This toy model is a deterministic SEIR (humans) + SEI (mosquitoes) system:
- Humans: `S_h → E_h → I_h → R_h`
- Mosquitoes: `S_m → E_m → I_m`

Humans are normalized to a total population of 1, while mosquitoes are modeled as a ratio `m` (mosquitoes per human). The force of infection is:
- `λ_h = a b_mh (I_m / m)` for humans
- `λ_m = a b_hm I_h` for mosquitoes

The full ODE system and the next-generation-matrix `R0` derivation are documented in [`notebooks/01_malaria_model.ipynb`](notebooks/01_malaria_model.ipynb).

## Files
### `src/`
- `parameters.py` defines the `MalariaParameters` dataclass and literature-sourced defaults (Mandal et al. 2011, Table 4).
- `model.py` implements the ODE system, solver wrapper, `R0` via next-generation matrix, and incidence calculation.
- `plotting.py` contains helpers for time series, incidence curves, and tornado diagrams.
- `__init__.py` exposes the public API.

### `notebooks/`
- `01_malaria_model.ipynb` runs the baseline simulation, plots compartments and incidence, computes `R0`, and compares an intervention scenario.
- `02_sensitivity_analysis.ipynb` performs one-at-a-time ±20% sweeps and produces tornado plots for `R0` and cumulative incidence.

## Setup
1. Create a virtual environment (optional but recommended).
2. Install dependencies:
   - `pip install -r ../requirements.txt`
3. Open the notebooks in Jupyter and run all cells.

## Design decisions and rationale
- Deterministic ODEs are used to match the project’s chosen modeling approach.
- Human population is normalized to 1; mosquito populations are ratios per human (`m`) to simplify scaling.
- Births and natural mortality keep population sizes steady.
- No seasonality is included to keep the toy model minimal and focused.
- Parameters follow published ranges and default values reported in Mandal et al. 2011 (Malaria Journal).
