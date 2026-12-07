"""Mutation tests verifying domain neglect, habit collapse, and focus degradation."""

from __future__ import annotations

from life_entropy_fractal_plasticity.engine import (
    analyze_life_entropy,
    evaluate_fractal_habits,
    track_neuroplasticity,
)


def test_mutation_neglecting_domain_drops_entropy() -> None:
    balanced = analyze_life_entropy({"a": 10.0, "b": 10.0, "c": 10.0})
    neglected = analyze_life_entropy({"a": 29.0, "b": 0.5, "c": 0.5})
    assert neglected.normalized_entropy < balanced.normalized_entropy
    assert len(neglected.neglected_domains) == 2


def test_mutation_all_false_completions_triggers_collapse() -> None:
    rep = evaluate_fractal_habits({"id": "root", "completions": [False, False, False, False]})
    assert rep.collapsed is True
    assert rep.macro_resilience == 0.0


def test_mutation_zero_focus_yields_zero_myelination() -> None:
    rep = track_neuroplasticity([{"hours": 10.0, "focus": 0.0}])
    assert rep.myelination_level == 0.0
