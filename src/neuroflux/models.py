"""Data models for Life Entropy, Fractal Habits, Neuroplasticity, and Kaizen-Orbit."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any


@dataclass(frozen=True, slots=True)
class EntropyReport:
    """Life Entropy Monitor report (#205)."""

    normalized_entropy: float
    disorder_index: float
    neglected_domains: list[str]
    domain_shares: dict[str, float]

    def to_dict(self) -> dict[str, Any]:
        """Serialize report."""
        return asdict(self)


@dataclass(frozen=True, slots=True)
class FractalHabitReport:
    """Fractal Habit Builder report (#204)."""

    macro_resilience: float
    node_scores: dict[str, float]
    collapsed: bool

    def to_dict(self) -> dict[str, Any]:
        """Serialize report."""
        return asdict(self)


@dataclass(frozen=True, slots=True)
class PlasticityReport:
    """Neuroplasticity Myelination Tracker report (#206)."""

    effective_hours: float
    myelination_level: float
    recent_gain: float
    plateau_detected: bool
    trajectory: list[float] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        """Serialize report."""
        return asdict(self)


@dataclass(frozen=True, slots=True)
class KaizenOrbitReport:
    """Kaizen-Orbit apogee/perigee review schedule (#238)."""

    perigee_days: int
    apogee_days: int
    stress_index: float
    recommended_mode: str

    def to_dict(self) -> dict[str, Any]:
        """Serialize report."""
        return asdict(self)
