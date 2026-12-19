"""Quickstart example for neuroflux."""

from neuroflux import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    track_neuroplasticity,
)


def main() -> None:
    entropy = analyze_life_entropy({"deep_work": 25.0, "health": 10.0, "rest": 12.0})
    assert 0.0 <= entropy.normalized_entropy <= 1.0  # noqa: S101

    habits = evaluate_fractal_habits({"name": "daily", "completions": [True, True, False, True], "children": []})
    assert 0.0 <= habits.macro_resilience <= 1.0  # noqa: S101

    plast = track_neuroplasticity([{"hours": 2.0, "focus": 0.9}, {"hours": 3.0, "focus": 0.85}])
    assert plast.effective_hours > 0.0  # noqa: S101

    orbit = compute_kaizen_orbit(entropy=entropy.normalized_entropy, drift=0.2)
    assert orbit.perigee_days >= 1  # noqa: S101
    print("neuroflux quickstart passed:", round(entropy.normalized_entropy, 3), orbit.recommended_mode)


if __name__ == "__main__":
    main()
