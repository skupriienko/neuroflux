"""Property-based tests for Shannon entropy, myelination monotonicity, and habit bounds."""

from __future__ import annotations

from life_entropy_fractal_plasticity.engine import (
    compute_kaizen_orbit,
    fractal_habit_resilience,
    myelination_level,
    shannon_entropy_normalized,
)


def test_property_entropy_always_in_unit_interval() -> None:
    for weights in ([1.0, 1.0], [1.0, 2.0, 4.0], [100.0, 0.001, 0.001], [5.0, 5.0, 5.0, 5.0, 5.0]):
        h = shannon_entropy_normalized(weights)
        assert 0.0 <= h <= 1.0


def test_property_myelination_strictly_increasing_in_hours() -> None:
    prev = 0.0
    for hrs in (1.0, 5.0, 15.0, 40.0, 100.0):
        cur = myelination_level(hrs, rate_k=0.05)
        assert prev < cur < 1.0
        prev = cur


def test_property_habit_resilience_and_orbit_bounds() -> None:
    for seq in ([True] * 5, [False] * 5, [True, False, True, False]):
        s = fractal_habit_resilience(seq, decay=0.8)
        assert 0.0 <= s <= 1.0
    orb = compute_kaizen_orbit(0.5, 0.5)
    assert 1 <= orb.perigee_days <= orb.apogee_days
