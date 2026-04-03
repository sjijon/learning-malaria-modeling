from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np


def plot_compartment_time_series(
    time_days: np.ndarray,
    state_trajectories: np.ndarray,
    compartment_indices: list[int] | None = None,
    compartment_labels: list[str] | None = None,
    ax: plt.Axes | None = None,
) -> plt.Axes:
    if ax is None:
        _, ax = plt.subplots()

    if compartment_indices is None:
        compartment_indices = list(range(state_trajectories.shape[0]))

    if compartment_labels is None:
        compartment_labels = [
            "S_h",
            "E_h",
            "I_h",
            "R_h",
            "S_m",
            "E_m",
            "I_m",
        ]

    for index in compartment_indices:
        ax.plot(time_days, state_trajectories[index], label=compartment_labels[index])

    ax.set_xlabel("Time (days)")
    ax.set_ylabel("Population fraction or mosquitoes per human")
    ax.legend()
    return ax


def plot_incidence_curve(
    time_days: np.ndarray, incidence: np.ndarray, ax: plt.Axes | None = None
) -> plt.Axes:
    if ax is None:
        _, ax = plt.subplots()

    ax.plot(time_days, incidence, color="tab:red")
    ax.set_xlabel("Time (days)")
    ax.set_ylabel("Incidence (per human per day)")
    return ax


def plot_tornado_diagram(
    parameter_labels: list[str],
    low_values: np.ndarray,
    high_values: np.ndarray,
    baseline_value: float,
    ax: plt.Axes | None = None,
    title: str | None = None,
    xlabel: str | None = None,
) -> plt.Axes:
    if ax is None:
        _, ax = plt.subplots()

    low_deltas = np.array(low_values) - baseline_value
    high_deltas = np.array(high_values) - baseline_value
    max_impacts = np.maximum(np.abs(low_deltas), np.abs(high_deltas))
    sort_order = np.argsort(max_impacts)

    sorted_labels = [parameter_labels[i] for i in sort_order]
    sorted_low = low_deltas[sort_order]
    sorted_high = high_deltas[sort_order]
    y_positions = np.arange(len(sorted_labels))

    ax.barh(y_positions, sorted_low, color="tab:blue", label="-20%")
    ax.barh(y_positions, sorted_high, color="tab:orange", label="+20%")

    ax.set_yticks(y_positions)
    ax.set_yticklabels(sorted_labels)
    ax.axvline(0.0, color="black", linewidth=1)
    ax.legend()

    if title:
        ax.set_title(title)
    if xlabel:
        ax.set_xlabel(xlabel)

    return ax
