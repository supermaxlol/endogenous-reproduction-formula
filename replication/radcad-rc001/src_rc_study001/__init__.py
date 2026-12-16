"""RC-001: an artificial-organism analogue for recursive-coherence experiments."""

from .model import INITIAL_STATE, STATE_UPDATE_BLOCKS, build_model
from .sweeps import build_factorial_parameters, build_mode_comparison_parameters

__all__ = [
    "INITIAL_STATE",
    "STATE_UPDATE_BLOCKS",
    "build_model",
    "build_factorial_parameters",
    "build_mode_comparison_parameters",
]
