# Life Entropy & Fractal Plasticity

Personal-systems telemetry suite for Shannon life-domain entropy, fractal habit resilience, neuroplasticity myelination, and Kaizen-Orbit scheduling.

[![CI](https://github.com/skupriienko/life-entropy-fractal-plasticity/actions/workflows/ci.yml/badge.svg)](https://github.com/skupriienko/life-entropy-fractal-plasticity/actions/workflows/ci.yml) [![Python 3.11+](https://img.shields.io/badge/python-3.11+-3776AB.svg?logo=python&logoColor=white)](https://www.python.org/) [![Safe Rust](https://img.shields.io/badge/rust-%23![forbid(unsafe__code)]-DEA584.svg?logo=rust&logoColor=black)](rust/Cargo.toml) [![Zero Dependencies](https://img.shields.io/badge/dependencies-0%20runtime-2ea44f.svg)](pyproject.toml) [![MCP 2026-07-28](https://img.shields.io/badge/MCP-2026--07--28-6f42c1.svg)](https://modelcontextprotocol.io/) [![License](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [![Try Live](https://img.shields.io/badge/Try%20Live-skupriienko.github.io%2F%23ai--lab-ff69b4.svg)](https://skupriienko.github.io/#ai-lab)

## Why It Exists & First-Principles Architecture

High-output engineers and researchers often over-index on a single workstream until burnout or skill decay sets in. `life-entropy-fractal-plasticity` models personal time allocation, habit trees, focused practice sessions, and spaced-repetition orbits using information theory and exponential decay dynamics—delivering reproducible JSON diagnostics with zero external runtime dependencies and Pure Safe Rust parity.

| Module | Responsibility |
| :--- | :--- |
| `engine.py` | Core Python engine with Rust parity for Shannon entropy, fractal habit scoring, myelination curves, and Kaizen orbits |
| `models.py` | Typed dataclasses (`EntropyReport`, `FractalHabitReport`, `PlasticityReport`, `KaizenOrbitReport`) |
| `cli.py` | CLI with `entropy`, `habits`, `plasticity`, `orbit`, and `healthcheck` subcommands |
| `mcp_server.py` | Stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing 4 analytical tools |
| `license_guard.py` | MIT open-source license status helper |
| `rust/` | Pure Safe Rust (`#![forbid(unsafe_code)]`) core worker with deterministic Python parity |

## Installation

```bash
pip install "git+https://github.com/skupriienko/life-entropy-fractal-plasticity.git"
```

Optional Pure Safe Rust worker build:

```bash
cargo build --release --manifest-path rust/Cargo.toml
```

## CLI Quickstart

```bash
python -m life_entropy_fractal_plasticity.cli entropy domains.json --threshold 0.10 --json
python -m life_entropy_fractal_plasticity.cli habits habits.json --decay 0.8 --json
python -m life_entropy_fractal_plasticity.cli plasticity sessions.json --json
python -m life_entropy_fractal_plasticity.cli orbit skills.json --json
```

## Python API Quickstart

```python
from life_entropy_fractal_plasticity import (
    analyze_life_entropy,
    evaluate_fractal_habits,
    myelination_level,
    compute_kaizen_orbit,
)

entropy_report = analyze_life_entropy({"engineering": 32.0, "health": 8.0, "reading": 5.0})
myelin = myelination_level([{"hours": 2.0, "focus": 0.9}, {"hours": 1.5, "focus": 0.85}])
```

## MCP Server Configuration

`life-entropy-fractal-plasticity` ships a zero-dependency stdio JSON-RPC 2.0 MCP server (`2026-07-28`) exposing: `life_entropy_analyze`, `fractal_habit_score`, `neuroplasticity_track`, `kaizen_orbit_schedule`.

```json
{
  "mcpServers": {
    "life-entropy-fractal-plasticity": {
      "command": "life-entropy-fractal-plasticity-mcp",
      "args": []
    }
  }
}
```

## License

Licensed under **MIT**. See [LICENSE](LICENSE) for full terms.
