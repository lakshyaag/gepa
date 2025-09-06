# Copyright (c) 2025 Lakshya A Agrawal and the GEPA contributors
# https://github.com/gepa-ai/gepa

from dataclasses import dataclass
from typing import Any

from gepa.logging.logger import LoggerProtocol
from gepa.proposer.reflective_mutation.base import LanguageModel, ReflectionComponentSelector


@dataclass
class GEPAConfig:
    """
    Minimal central configuration for GEPA core functions.

    All fields are optional so that callers can provide only the values they
    want to override; non-None values take precedence over direct kwargs.
    """

    # Reflection-based configuration
    reflection_lm: LanguageModel | str | None = None
    candidate_selection_strategy: str | None = None
    skip_perfect_score: bool | None = None
    reflection_minibatch_size: int | None = None
    perfect_score: float | None = None

    # Component selection configuration
    module_selector: ReflectionComponentSelector | str | None = None

    # Merge-based configuration
    use_merge: bool | None = None
    max_merge_invocations: int | None = None

    # Budget
    max_metric_calls: int | None = None

    # Logging
    logger: LoggerProtocol | None = None
    run_dir: str | None = None
    use_wandb: bool | None = None
    wandb_api_key: str | None = None
    wandb_init_kwargs: dict[str, Any] | None = None
    use_mlflow: bool | None = None
    mlflow_tracking_uri: str | None = None
    mlflow_experiment_name: str | None = None
    track_best_outputs: bool | None = None
    display_progress_bar: bool | None = None

    # Reproducibility
    seed: int | None = None
    raise_on_exception: bool | None = None

