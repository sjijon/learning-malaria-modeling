# Context: Toy model

## Model structure
- Humans (fractions): `S_h → E_h → I_h → R_h`
- Mosquitoes (ratio per human): `S_m → E_m → I_m`
- Forces of infection:
  - `λ_h = a b_mh (I_m / m)`
  - `λ_m = a b_hm I_h`
- Humans sum to 1; mosquitoes sum to `m` (mosquitoes per human).

## ODE system
Human compartments:
```
dS_h/dt = μ_h − λ_h S_h − μ_h S_h
dE_h/dt = λ_h S_h − σ_h E_h − μ_h E_h
dI_h/dt = σ_h E_h − γ_h I_h − μ_h I_h
dR_h/dt = γ_h I_h − μ_h R_h
```

Mosquito compartments:
```
dS_m/dt = μ_m m − λ_m S_m − μ_m S_m
dE_m/dt = λ_m S_m − σ_m E_m − μ_m E_m
dI_m/dt = σ_m E_m − μ_m I_m
```

With `σ_h = 1/τ_h` and `σ_m = 1/τ_m`.

## R0 (next-generation matrix)
```
R0 = sqrt( (a^2 b_mh b_hm m / ((γ_h + μ_h) μ_m)) * (σ_h/(σ_h + μ_h)) * (σ_m/(σ_m + μ_m)) )
```

## Parameter defaults (from Mandal et al. 2011, Table 4)
- `m` mosquito-to-human ratio: 10.0
- `a` biting rate: 0.3 day^-1
- `b_mh`: 0.3 per bite
- `b_hm`: 0.5 per bite
- `γ_h`: 0.02 day^-1
- `μ_h`: 0.017 year^-1 (converted to day^-1)
- `μ_m`: 0.1 day^-1
- `τ_h`: 14 days
- `τ_m`: 10 days

## Source files and API
- `malaria_toy_model/src/parameters.py`
  - `MalariaParameters` dataclass
- `malaria_toy_model/src/model.py`
  - `compute_forces_of_infection(human_infectious, mosquito_infectious, parameters)`
  - `malaria_ode_system(time_days, state, parameters)`
  - `solve_malaria_ode(parameters, initial_state, time_span_days, time_step_days=1.0)`
  - `compute_basic_reproduction_number(parameters)`
  - `compute_human_incidence(state_trajectories, parameters)`
- `malaria_toy_model/src/plotting.py`
  - `plot_compartment_time_series(...)`
  - `plot_incidence_curve(...)`
  - `plot_tornado_diagram(...)`

## Notebook outlines
- `notebooks/01_malaria_model.ipynb`
  - Literature review link
  - ODE system (MathJax)
  - `R0` formula
  - Parameter table with sources
  - Baseline simulation + plots
  - Intervention scenario (higher recovery rate)
- `notebooks/02_sensitivity_analysis.ipynb`
  - Baseline run
  - ±20% one-at-a-time sweeps
  - Tornado plots for `R0` and cumulative incidence

## Design decisions
- Deterministic ODE to match project choices.
- Constant populations via birth/mortality terms.
- No seasonality included (kept minimal).
- Incidence defined as `λ_h * S_h`.
- Default time horizon in notebooks: 5 years.

## Setup commands
- `pip install -r requirements.txt`
