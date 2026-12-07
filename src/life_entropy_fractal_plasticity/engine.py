"""Core Python engine with Rust parity for Life Entropy, Fractal Habits, Neuroplasticity, and Kaizen-Orbit."""

from __future__ import annotations

import math
from typing import Any

from life_entropy_fractal_plasticity.models import (
    EntropyReport,
    FractalHabitReport,
    KaizenOrbitReport,
    PlasticityReport,
)


def shannon_entropy_normalized(weights: list[float]) -> float:
    """Compute normalized Shannon entropy in [0.0, 1.0] (parity with rust/src/lib.rs)."""
    positive = [w for w in weights if math.isfinite(w) and w > 0.0]
    n = len(positive)
    if n <= 1:
        return 0.0
    total = sum(positive)
    if total <= 0.0:
        return 0.0
    h = 0.0
    for w in positive:
        p = w / total
        if p > 0.0:
            h -= p * math.log(p)
    max_h = math.log(float(n))
    if max_h <= 0.0:
        return 0.0
    return max(0.0, min(1.0, h / max_h))


def analyze_life_entropy(
    domain_hours: dict[str, float],
    *,
    neglect_threshold: float = 0.10,
) -> EntropyReport:
    """Analyze multi-domain Shannon entropy and flag neglected domains."""
    clean = {k: max(0.0, float(v)) for k, v in domain_hours.items() if math.isfinite(float(v))}
    total = sum(clean.values())
    shares = {k: (round(v / total, 4) if total > 0.0 else 0.0) for k, v in sorted(clean.items())}
    norm_h = round(shannon_entropy_normalized(list(clean.values())), 6)
    disorder = round(1.0 - norm_h, 6)
    neglected = [k for k, share in shares.items() if share < neglect_threshold]
    return EntropyReport(
        normalized_entropy=norm_h,
        disorder_index=disorder,
        neglected_domains=neglected,
        domain_shares=shares,
    )


def fractal_habit_resilience(completions: list[bool], *, decay: float = 0.8) -> float:
    """Compute resilient habit score in [0.0, 1.0] without hard streak reset (Rust parity)."""
    if not completions:
        return 0.0
    d = max(0.1, min(0.99, float(decay)))
    score = 0.0
    for done in completions:
        score = score * d + (1.0 - d) if done else score * d
    return max(0.0, min(1.0, score))


def evaluate_fractal_habits(
    habit_tree: dict[str, Any],
    *,
    decay: float = 0.8,
) -> FractalHabitReport:
    """Recursively score a micro/meso/macro fractal habit tree."""
    node_scores: dict[str, float] = {}

    def _score_node(node: dict[str, Any]) -> float:
        nid = str(node.get("id", "habit"))
        children = node.get("children") or []
        if children:
            child_scores = [_score_node(dict(c)) for c in children]
            val = sum(child_scores) / len(child_scores)
        else:
            completions = [bool(x) for x in (node.get("completions") or [])]
            val = fractal_habit_resilience(completions, decay=decay)
        node_scores[nid] = round(val, 6)
        return val

    macro = round(_score_node(habit_tree), 6) if habit_tree else 0.0
    return FractalHabitReport(
        macro_resilience=macro,
        node_scores=node_scores,
        collapsed=macro < 0.15,
    )


def myelination_level(effective_hours: float, *, rate_k: float = 0.05) -> float:
    """Compute myelination curve S(t) = 1 - exp(-k * effective_hours) (Rust parity)."""
    if (
        not math.isfinite(effective_hours)
        or not math.isfinite(rate_k)
        or effective_hours <= 0.0
        or rate_k <= 0.0
    ):
        return 0.0
    return max(0.0, min(1.0, 1.0 - math.exp(-rate_k * effective_hours)))


def track_neuroplasticity(
    sessions: list[dict[str, float]],
    *,
    rate_k: float = 0.05,
    plateau_epsilon: float = 0.005,
) -> PlasticityReport:
    """Track deliberate-practice myelination curve and detect learning plateaus."""
    cum_eff = 0.0
    trajectory: list[float] = []
    for sess in sessions:
        hours = max(0.0, float(sess.get("hours", 0.0)))
        focus = max(0.0, min(1.0, float(sess.get("focus", 1.0))))
        if math.isfinite(hours) and math.isfinite(focus):
            cum_eff += hours * focus
        trajectory.append(round(myelination_level(cum_eff, rate_k=rate_k), 6))

    level = trajectory[-1] if trajectory else 0.0
    recent_gain = round(trajectory[-1] - trajectory[-2], 6) if len(trajectory) >= 2 else level
    plateau = len(trajectory) >= 3 and recent_gain < plateau_epsilon
    return PlasticityReport(
        effective_hours=round(cum_eff, 4),
        myelination_level=level,
        recent_gain=recent_gain,
        plateau_detected=plateau,
        trajectory=trajectory,
    )


def compute_kaizen_orbit(entropy: float, drift: float) -> KaizenOrbitReport:
    """Compute Keplerian Kaizen-Orbit perigee/apogee review cadence (Rust parity)."""
    e = max(0.0, min(1.0, float(entropy) if math.isfinite(entropy) else 0.5))
    d = max(0.0, min(1.0, float(drift) if math.isfinite(drift) else 0.5))
    stress = max(0.0, min(1.0, 0.5 * e + 0.5 * d))
    perigee = max(1, int(round((1.0 - stress) * 6.0 + 1.0)))
    apogee = max(perigee, int(round((1.0 - stress) * 60.0 + 30.0)))
    mode = "perigee-tactical" if stress >= 0.6 else ("balanced-orbit" if stress >= 0.3 else "apogee-strategic")
    return KaizenOrbitReport(
        perigee_days=perigee,
        apogee_days=apogee,
        stress_index=round(stress, 4),
        recommended_mode=mode,
    )
