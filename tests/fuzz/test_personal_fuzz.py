"""Fuzz tests for NaN/Inf/negative inputs and MCP 4 MiB frame guard."""

from __future__ import annotations

import io
import json

from life_entropy_fractal_plasticity.engine import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    myelination_level,
    shannon_entropy_normalized,
    track_neuroplasticity,
)
from life_entropy_fractal_plasticity.mcp_server import MAX_MESSAGE_BYTES, serve_stdio


def test_fuzz_nan_inf_and_empty_inputs_never_crash() -> None:
    assert shannon_entropy_normalized([float("nan"), float("inf"), -5.0, 0.0]) == 0.0
    assert myelination_level(float("nan"), rate_k=float("inf")) == 0.0
    assert analyze_life_entropy({}).normalized_entropy == 0.0
    assert evaluate_fractal_habits({}).macro_resilience == 0.0
    assert track_neuroplasticity([]).myelination_level == 0.0
    orb = compute_kaizen_orbit(float("nan"), float("inf"))
    assert orb.perigee_days >= 1


def test_fuzz_mcp_4mib_guard_and_bad_json() -> None:
    oversized = "x" * (MAX_MESSAGE_BYTES + 128)
    stdin = io.StringIO(oversized + "\n{bad-json}\n[]\n")
    stdout = io.StringIO()
    assert serve_stdio(stdin=stdin, stdout=stdout) == 0
    lines = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
    assert len(lines) == 3
    assert lines[0]["error"]["code"] == -32600
    assert lines[1]["error"]["code"] == -32700
    assert lines[2]["error"]["code"] == -32600
