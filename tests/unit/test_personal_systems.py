"""Unit tests for Life Entropy, Fractal Habits, Neuroplasticity, Kaizen-Orbit, and MIT license."""

from __future__ import annotations

from life_entropy_fractal_plasticity.engine import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    fractal_habit_resilience,
    myelination_level,
    shannon_entropy_normalized,
    track_neuroplasticity,
)
from life_entropy_fractal_plasticity.license_guard import check_license


def test_life_entropy_uniform_vs_neglected() -> None:
    uniform = analyze_life_entropy({"health": 10, "work": 10, "craft": 10, "rest": 10})
    assert uniform.normalized_entropy == 1.0
    assert uniform.neglected_domains == []

    skewed = analyze_life_entropy({"health": 1, "work": 90, "craft": 9})
    assert "health" in skewed.neglected_domains
    assert skewed.disorder_index > 0.3


def test_fractal_habit_survives_missed_day_without_reset() -> None:
    score = fractal_habit_resilience([True, True, True, False, True], decay=0.8)
    assert score > 0.5

    tree = {
        "id": "macro-health",
        "children": [
            {"id": "micro-walk", "completions": [True, True, False, True]},
            {"id": "micro-sleep", "completions": [True, True, True, True]},
        ],
    }
    rep = evaluate_fractal_habits(tree)
    assert rep.collapsed is False
    assert rep.macro_resilience > 0.4


def test_neuroplasticity_curve_and_plateau() -> None:
    sessions = [{"hours": 2.0, "focus": 0.9}, {"hours": 2.0, "focus": 0.9}, {"hours": 0.05, "focus": 0.5}]
    rep = track_neuroplasticity(sessions, rate_k=0.05, plateau_epsilon=0.01)
    assert rep.myelination_level > 0.0
    assert rep.plateau_detected is True


def test_kaizen_orbit_cadence_adapts_to_stress() -> None:
    low = compute_kaizen_orbit(0.1, 0.1)
    high = compute_kaizen_orbit(0.9, 0.9)
    assert high.perigee_days <= low.perigee_days
    assert high.apogee_days <= low.apogee_days
    assert high.recommended_mode == "perigee-tactical"


def test_mit_license_guard() -> None:
    lic = check_license()
    assert lic.authorized is True
    assert lic.tier == "mit-oss"
    assert shannon_entropy_normalized([1.0]) == 0.0
    assert myelination_level(0.0) == 0.0
