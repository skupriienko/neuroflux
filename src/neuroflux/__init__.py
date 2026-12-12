"""BWI Personal-Systems Suite: Life Entropy, Fractal Habits, Neuroplasticity, Kaizen-Orbit."""

from __future__ import annotations

from neuroflux.engine import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    fractal_habit_resilience,
    myelination_level,
    shannon_entropy_normalized,
    track_neuroplasticity,
)
from neuroflux.license_guard import LicenseStatus, check_license
from neuroflux.models import (
    EntropyReport,
    FractalHabitReport,
    KaizenOrbitReport,
    PlasticityReport,
)

__version__ = "1.0.2"

__all__ = [
    "EntropyReport",
    "FractalHabitReport",
    "KaizenOrbitReport",
    "LicenseStatus",
    "PlasticityReport",
    "__version__",
    "analyze_life_entropy",
    "check_license",
    "compute_kaizen_orbit",
    "evaluate_fractal_habits",
    "fractal_habit_resilience",
    "myelination_level",
    "shannon_entropy_normalized",
    "track_neuroplasticity",
]
