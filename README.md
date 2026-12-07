# life-entropy-fractal-plasticity

Zero-dependency **BWI Personal-Systems Suite** (MIT) with `#![forbid(unsafe_code)]` Rust core + Python fallback parity:

1. **Life Entropy Monitor (#205)**: Shannon/Boltzmann multi-domain disorder (`H = -sum(p * ln(p))`) and neglect alerts against target allocations.
2. **Fractal Habit Builder (#204)**: Self-similar micro/meso/macro habit tree that survives missed days via exponential resilience decay without streak collapse.
3. **Neuroplasticity Tracker (#206)**: Deliberate-practice myelination curve (`1 - exp(-k * hours * focus)`) and plateau detector.
4. **Kaizen-Orbit (#238)**: Apogee/perigee periodic review scheduler adapting cadence to entropy and goal drift.

## Usage

Requires Python `>= 3.11` with zero third-party runtime dependencies (plus optional `rust/` crate tested with `cargo test`).

```bash
life-entropy-fractal-plasticity entropy domains.json --json
life-entropy-fractal-plasticity habits habits.json --json
life-entropy-fractal-plasticity plasticity sessions.json --json
life-entropy-fractal-plasticity orbit --entropy 0.42 --drift 0.15 --json
life-entropy-fractal-plasticity-mcp
```

## License

MIT License ([LICENSE](LICENSE)).
