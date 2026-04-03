from __future__ import annotations

import numpy as np
from scipy.integrate import solve_ivp

try:
    from .parameters import MalariaParameters
except ImportError:  # Allows notebook imports without package context.
    from parameters import MalariaParameters


def compute_forces_of_infection(
    human_infectious: float, mosquito_infectious: float, parameters: MalariaParameters
) -> tuple[float, float]:
    mosquito_population = parameters.mosquito_to_human_ratio
    human_force = (
        parameters.mosquito_biting_rate_per_day
        * parameters.probability_mosquito_to_human
        * (mosquito_infectious / mosquito_population)
    )
    mosquito_force = (
        parameters.mosquito_biting_rate_per_day
        * parameters.probability_human_to_mosquito
        * human_infectious
    )
    return human_force, mosquito_force


def malaria_ode_system(
    time_days: float, state: np.ndarray, parameters: MalariaParameters
) -> np.ndarray:
    (
        human_susceptible,
        human_exposed,
        human_infectious,
        human_recovered,
        mosquito_susceptible,
        mosquito_exposed,
        mosquito_infectious,
    ) = state

    human_population = 1.0
    mosquito_population = parameters.mosquito_to_human_ratio

    human_force, mosquito_force = compute_forces_of_infection(
        human_infectious=human_infectious,
        mosquito_infectious=mosquito_infectious,
        parameters=parameters,
    )

    human_latent_rate_per_day = 1.0 / parameters.human_latent_period_days
    mosquito_latent_rate_per_day = 1.0 / parameters.mosquito_latent_period_days

    human_births = parameters.human_mortality_rate_per_day * human_population
    mosquito_births = (
        parameters.mosquito_mortality_rate_per_day * mosquito_population
    )

    d_human_susceptible = (
        human_births
        - human_force * human_susceptible
        - parameters.human_mortality_rate_per_day * human_susceptible
    )
    d_human_exposed = (
        human_force * human_susceptible
        - human_latent_rate_per_day * human_exposed
        - parameters.human_mortality_rate_per_day * human_exposed
    )
    d_human_infectious = (
        human_latent_rate_per_day * human_exposed
        - parameters.human_recovery_rate_per_day * human_infectious
        - parameters.human_mortality_rate_per_day * human_infectious
    )
    d_human_recovered = (
        parameters.human_recovery_rate_per_day * human_infectious
        - parameters.human_mortality_rate_per_day * human_recovered
    )

    d_mosquito_susceptible = (
        mosquito_births
        - mosquito_force * mosquito_susceptible
        - parameters.mosquito_mortality_rate_per_day * mosquito_susceptible
    )
    d_mosquito_exposed = (
        mosquito_force * mosquito_susceptible
        - mosquito_latent_rate_per_day * mosquito_exposed
        - parameters.mosquito_mortality_rate_per_day * mosquito_exposed
    )
    d_mosquito_infectious = (
        mosquito_latent_rate_per_day * mosquito_exposed
        - parameters.mosquito_mortality_rate_per_day * mosquito_infectious
    )

    return np.array(
        [
            d_human_susceptible,
            d_human_exposed,
            d_human_infectious,
            d_human_recovered,
            d_mosquito_susceptible,
            d_mosquito_exposed,
            d_mosquito_infectious,
        ],
        dtype=float,
    )


def solve_malaria_ode(
    parameters: MalariaParameters,
    initial_state: np.ndarray,
    time_span_days: tuple[float, float],
    time_step_days: float = 1.0,
) -> solve_ivp:
    time_start, time_end = time_span_days
    time_eval = np.arange(time_start, time_end + time_step_days, time_step_days)
    return solve_ivp(
        malaria_ode_system,
        (time_start, time_end),
        initial_state,
        t_eval=time_eval,
        args=(parameters,),
    )


def compute_basic_reproduction_number(parameters: MalariaParameters) -> float:
    human_latent_rate_per_day = 1.0 / parameters.human_latent_period_days
    mosquito_latent_rate_per_day = 1.0 / parameters.mosquito_latent_period_days

    a = parameters.mosquito_biting_rate_per_day
    b_mh = parameters.probability_mosquito_to_human
    b_hm = parameters.probability_human_to_mosquito
    m_ratio = parameters.mosquito_to_human_ratio

    mu_h = parameters.human_mortality_rate_per_day
    mu_m = parameters.mosquito_mortality_rate_per_day
    gamma_h = parameters.human_recovery_rate_per_day

    f_matrix = np.array(
        [
            [0.0, 0.0, 0.0, a * b_mh / m_ratio],
            [0.0, 0.0, 0.0, 0.0],
            [0.0, a * b_hm * m_ratio, 0.0, 0.0],
            [0.0, 0.0, 0.0, 0.0],
        ],
        dtype=float,
    )
    v_matrix = np.array(
        [
            [human_latent_rate_per_day + mu_h, 0.0, 0.0, 0.0],
            [-human_latent_rate_per_day, gamma_h + mu_h, 0.0, 0.0],
            [0.0, 0.0, mosquito_latent_rate_per_day + mu_m, 0.0],
            [0.0, 0.0, -mosquito_latent_rate_per_day, mu_m],
        ],
        dtype=float,
    )
    next_generation_matrix = f_matrix @ np.linalg.inv(v_matrix)
    eigenvalues = np.linalg.eigvals(next_generation_matrix)
    return float(np.max(eigenvalues.real))


def compute_human_incidence(
    state_trajectories: np.ndarray, parameters: MalariaParameters
) -> np.ndarray:
    human_susceptible = state_trajectories[0]
    mosquito_infectious = state_trajectories[6]
    mosquito_population = parameters.mosquito_to_human_ratio
    human_force = (
        parameters.mosquito_biting_rate_per_day
        * parameters.probability_mosquito_to_human
        * (mosquito_infectious / mosquito_population)
    )
    return human_force * human_susceptible
