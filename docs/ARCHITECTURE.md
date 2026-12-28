# `neuroflux` Architecture (`v1.0.1`)

`neuroflux` is a zero-dependency deterministic CLI, Python SDK, and `stdio` MCP tool backed by a Pure Safe Rust core (`#![forbid(unsafe_code)]`). It prevents silent erosion of personal and engineering routines by computing four quantitative signals: **normalized Shannon life entropy** (`analyze_life_entropy`), **fractal habit-tree resilience** (`evaluate_fractal_habits`), **myelination plasticity curves** (`track_neuroplasticity`), and **Kaizen-Orbit review schedules** (`compute_kaizen_orbit`).

## 1. Four-Stage Routine Telemetry Pipeline

```text
  Hours Allocation Dict | Habit Completion Tree | Focus Session List
          |                        |                      |
          v                        v                      v
  analyze_life_entropy()  evaluate_fractal_habits()  track_neuroplasticity()
  (normalized Shannon H   (macro_resilience across   (effective_hours weighted
   in [0.0, 1.0])          recursive children)        by focus quality)
          |                        |                      |
          +------------------------+----------------------+
                                   |
                                   v
                   compute_kaizen_orbit(entropy, drift)
                   (perigee_days, recommended_mode)
                                   |
                                   v
     Pure Safe Rust Core (rust/Cargo.toml)  <-->  Exact-Parity Python Fallback
```

## 2. Core Components & Real API Surface

| Surface | Symbol / Signature | Purpose | Invariant |
| :--- | :--- | :--- | :--- |
| **Entropy Analyzer** | `neuroflux.analyze_life_entropy(hours_dict)` | Computes normalized Shannon entropy of time allocation | `0.0 <= normalized_entropy <= 1.0` |
| **Fractal Habits** | `neuroflux.evaluate_fractal_habits(tree)` | Evaluates recursive habit-tree `macro_resilience` | `0.0 <= macro_resilience <= 1.0` |
| **Plasticity Tracker** | `neuroflux.track_neuroplasticity(sessions)` | Computes focus-weighted `effective_hours` | `effective_hours >= 0.0` |
| **Kaizen Orbit** | `neuroflux.compute_kaizen_orbit(entropy, drift)` | Schedules next review (`perigee_days`, `recommended_mode`) | `perigee_days >= 1` |
| **Rust Core** | `rust/Cargo.toml` (`#![forbid(unsafe_code)]`) | Pure Safe Rust acceleration | Exact-parity Python fallback |
| **Example** | `examples/quickstart.py` | End-to-end deterministic verification | Zero network calls |

## 3. Why Shannon Entropy + Fractal Resilience?

Single-habit streak counters break catastrophically on one missed day and ignore overall time-allocation skew. Measuring **normalized Shannon entropy** across categories (`deep_work`, `health`, `rest`) surfaces imbalance before burnout hits, while **fractal habit-tree evaluation** models nested micro-habits so a single slip does not collapse macro resilience.

## 4. AIAG-VDA FMEA Controls

| Failure Mode | Potential Effect | Severity | Detection / Control | Mitigation |
| :--- | :--- | :-: | :--- | :--- |
| Negative/zero hours in allocation | Domain error in `log(p)` | Medium | Input validation before entropy | Skip zero weights safely |
| All-or-nothing streak collapse | Abandoned routine after 1 miss | Medium | `evaluate_fractal_habits()` tree | Compute partial `macro_resilience` |
| Raw hours mistaken for deep work | Inflated progress tracking | Medium | `track_neuroplasticity()` focus weight | Output `effective_hours` |
| Review interval collapses to `0` | Alert fatigue | Low | `perigee_days >= 1` bound | Clamp minimum orbit interval |
| Missing Rust binary | Broken import | Low | Automatic Python fallback | Zero-dependency execution |
| Rust vs Python float drift | Different entropy/orbit outputs | High | Dual-kernel parity tests | Identical IEEE-754 formulas |
| External leakage of personal logs | Privacy violation | High | 100% local offline execution | Zero network egress |
| Deeply nested habit tree | Stack depth issue | Low | Bounded recursion / validation | Handle empty `children` cleanly |

## 5. Design Trade-Offs

- **Why pure local math instead of cloud trackers (`RescueTime`)?** Personal time-allocation and habit histories are deeply sensitive; local deterministic computation guarantees zero telemetry and zero subscription lock-in.
- **Why optional Pure Safe Rust?** Accelerates large batch simulations while keeping `pip install -e . --no-build-isolation --no-deps` instant on any Python `3.11+` machine.
- **Why `compute_kaizen_orbit`?** Adapts review cadence dynamically—tightening `perigee_days` when entropy or drift rises and relaxing when routines stay stable.

## 6. Operational Checklist

- Run `python examples/quickstart.py` as a quick smoke test after installation.
- Build `rust/Cargo.toml` in `--release` mode if running large historical sweeps.
- Feed objective exports from local trackers (`ActivityWatch`) into `analyze_life_entropy()`.
- Keep `focus` scores normalized in `[0.0, 1.0]` inside `track_neuroplasticity()`.
- Never commit personal daily logs or private habit trees inside repository fixtures.
- Re-verify Rust/Python parity tests whenever modifying entropy or orbit math.
- Review `recommended_mode` alongside subjective energy/recovery notes.
- Maintain zero external runtime dependencies in `pyproject.toml`.

## 7. Packaging & Verification Layout

- `pyproject.toml`: Python `>= 3.11` package configuration (`dependencies = []`).
- `rust/Cargo.toml`: Optional `#![forbid(unsafe_code)]` Pure Safe Rust core crate.
- `examples/quickstart.py`: Runnable end-to-end example covering all four APIs.
- `tests/`: Automated unit and parity tests.

## 8. Related Documentation

- [README.md](../README.md) — Quickstart, Python API, and installation.
- [COMPETITIVE_RESEARCH.md](COMPETITIVE_RESEARCH.md) — Comparison vs `ActivityWatch`, `RescueTime`, `Flowtime`, and `HRV` biofeedback tools.

## 9. Extension Boundaries

- Do **not** expand `neuroflux` into a background OS window-capture daemon; ingest summaries from **`ActivityWatch`** instead.
- Do **not** claim clinical or medical diagnosis from `track_neuroplasticity()` or `analyze_life_entropy()`.
- Preserve zero third-party runtime dependencies in `pyproject.toml`.
- Keep `rust/` strictly `#![forbid(unsafe_code)]`.
- Keep `0.0 <= normalized_entropy <= 1.0` and `perigee_days >= 1` invariants enforced.
- Never introduce hidden network calls or cloud telemetry.
- Verify `examples/quickstart.py` passes on every minor release.
- Document any new orbit or plasticity constants clearly alongside unit tests.
- Keep cold Python import time minimal for fast CLI/MCP invocation.
- Confirm zero personal paths or real daily logs appear in fixtures.
- Verify Python `3.11+` compatibility across Linux, WSL2, and macOS.
- Re-check Rust/Python parity after toolchain upgrades.

## Additional Verification Notes

- Confirm `analyze_life_entropy()` returns `0.0` for single-category allocations and approaches `1.0` for uniform allocations.
- Confirm `evaluate_fractal_habits()` aggregates nested `children` deterministically.
- Confirm `track_neuroplasticity()` scales `effective_hours` monotonically with `focus`.
- Confirm `compute_kaizen_orbit()` enforces `perigee_days >= 1` under all inputs.
- Maintain zero external crates in `rust/Cargo.toml` and zero PyPI runtime deps.
- Run `cargo test` inside `rust/` after modifying entropy or orbit math.
- Verify bit-identical parity between Python fallback and Rust core.
- Keep `examples/quickstart.py` passing on Python `3.11+`.
- Confirm zero telemetry or network sockets are opened at runtime.
- Preserve strict MIT licensing across source and documentation.
- Keep cold startup latency fast for local daily check-in hooks.
- Re-verify `README.md` examples whenever updating function signatures.
- Confirm zero personal time logs appear in committed test fixtures.
- Test boundary inputs (empty dict, zero hours, full completion) in unit tests.
- Document any new orbit modes explicitly inside `docs/spec.md`.
- Maintain strict local-first, zero-egress execution posture.
