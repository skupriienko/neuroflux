# neuroflux

![Version](https://img.shields.io/badge/version-1.0.1-blue.svg) [![CI](https://github.com/skupriienko/neuroflux/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/neuroflux/actions/workflows/ci.yml) ![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-blue.svg) ![License: MIT](https://img.shields.io/badge/license-MIT-green.svg) ![Rust Core](https://img.shields.io/badge/rust-pure%20safe%20core-orange.svg)

`neuroflux` is a zero-dependency deterministic CLI, Python SDK, and Stdio MCP tool designed for reproducible local verification with zero external telemetry.

## The Problem
Personal and team routines erode silently when time allocation skews, micro-habits collapse, or skill acquisition hits a plateau. `neuroflux` measures normalized Shannon life entropy, fractal habit-tree resilience, myelination plasticity curves, and Kaizen-Orbit review schedules with a Pure Safe Rust core.

```
Hours / Habits -> [Shannon Entropy] -> [Fractal Resilience] -> [Plasticity + Kaizen Orbit]
```

## Installation

```bash
pip install -e . --no-build-isolation --no-deps
```

Optional Pure Safe Rust core build (falls back to exact-parity pure Python automatically):

```bash
cargo build --manifest-path rust/Cargo.toml --release
```

## Quickstart

Deterministic `neuroflux` workflows and examples for **Quickstart** are documented below.

### Python API (`examples/quickstart.py`)

```python
"""Quickstart example for neuroflux."""

from neuroflux import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    track_neuroplasticity,
)


def main() -> None:
    entropy = analyze_life_entropy({"deep_work": 25.0, "health": 10.0, "rest": 12.0})
    assert 0.0 <= entropy.normalized_entropy <= 1.0

    habits = evaluate_fractal_habits({"name": "daily", "completions": [True, True, False, True], "children": []})
    assert 0.0 <= habits.macro_resilience <= 1.0

    plast = track_neuroplasticity([{"hours": 2.0, "focus": 0.9}, {"hours": 3.0, "focus": 0.85}])
    assert plast.effective_hours > 0.0

    orbit = compute_kaizen_orbit(entropy=entropy.normalized_entropy, drift=0.2)
    assert orbit.perigee_days >= 1
    print("neuroflux quickstart passed:", round(entropy.normalized_entropy, 3), orbit.recommended_mode)


if __name__ == "__main__":
    main()
```

Run the verified example:

```bash
python examples/quickstart.py
```

### CLI

```bash
neuroflux --help
```

Available subcommands: `entropy`, `habits`, `plasticity`, `orbit`, `healthcheck`

### MCP Server (Stdio JSON-RPC 2.0)

```json
{
  "mcpServers": {
    "neuroflux": {
      "command": "neuroflux-mcp",
      "args": []
    }
  }
}
```

## Technical Architecture & Specialist Reference

Full technical specification: [docs/spec.md](docs/spec.md)

- `engine.py` — `analyze_life_entropy`, `evaluate_fractal_habits`, `track_neuroplasticity`, `compute_kaizen_orbit`.
- `rust/` — Pure Safe Rust core (`life_entropy_core`) with exact Python fallback parity.

### Verification

```bash
pytest -q
cargo test --manifest-path rust/Cargo.toml -q
```

## Competitive Comparison Matrix

| Capability | `neuroflux` | Habit Trackers | Spreadsheets | Learning Logs |
| :--- | :--- | :--- | :--- | :--- |
| Normalized Shannon entropy | Built-in | None | Manual formula | None |
| Fractal habit-tree resilience | Built-in | Flat streaks | Manual | None |
| Kaizen-Orbit review cadence | Deterministic | Fixed reminders | Manual | Manual |
| Pure Safe Rust + MCP stdio | Yes | Mobile/Cloud | Local file | App-only |

See [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md) and [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for details.

## When NOT to Use

Do not use `neuroflux` as a medical/neurological diagnostic tool or clinical habit-therapy platform.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for details.
