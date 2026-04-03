from dataclasses import dataclass


@dataclass
class MalariaParameters:
    mosquito_to_human_ratio: float = 10.0
    # dimensionless, [0.5-40]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    mosquito_biting_rate_per_day: float = 0.3
    # day^-1, [0.01-0.5]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    probability_mosquito_to_human: float = 0.3
    # per bite, [0.2-0.5]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    probability_human_to_mosquito: float = 0.5
    # per bite, [0.5]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    human_recovery_rate_per_day: float = 0.02
    # day^-1, [0.005-0.05]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    human_mortality_rate_per_day: float = 0.017 / 365.0
    # day^-1 (0.017 year^-1)
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    mosquito_mortality_rate_per_day: float = 0.1
    # day^-1, [0.05-0.5]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    human_latent_period_days: float = 14.0
    # days, [10-100]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)

    mosquito_latent_period_days: float = 10.0
    # days, [5-15]
    # Source: Mandal et al. 2011, Table 4 (DOI: 10.1186/1475-2875-10-202)
