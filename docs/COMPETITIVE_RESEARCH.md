# Competitive Research: `neuroflux` vs Focus, Time-Tracking & Habit Tools (2025–2026)

## Executive Summary

`neuroflux` (`v1.0.1`) is a zero-dependency deterministic CLI, Python SDK, and `stdio` MCP tool backed by a Pure Safe Rust core (`#![forbid(unsafe_code)]`). It replaces brittle all-or-nothing habit streaks and raw keyboard-hour counters with four mathematical diagnostics: **normalized Shannon life entropy**, **fractal habit-tree resilience**, **focus-weighted myelination plasticity curves**, and **Kaizen-Orbit review scheduling**.

Modern personal-performance stacks have moved past naive 25-minute Pomodoro buzzers toward **privacy-first passive auditing (`ActivityWatch`)**, **cloud focus blockers (`RescueTime`)**, **momentum-aware Flowtime timers**, and **physiological HRV tracking**. `neuroflux` occupies the lightweight, local-first **mathematical analytics layer** that turns raw hours, habit trees, and focus sessions into deterministic entropy and review-cadence signals with zero telemetry.

## Key Research Findings (2025–2026)

1. **Passive awareness alone does not fix workflows:** Reviews comparing **`ActivityWatch`** and **`RescueTime`** emphasize that raw time-at-keyboard logs expose hours spent in Slack or browsers without recommending structured review cadences — [Locu](https://locu.app/), [RescueTime](https://www.rescuetime.com/).
2. **Privacy-first local storage drives developer adoption:** **`ActivityWatch`** leads open-source desktop tracking specifically because all window/URL history stays strictly local on the user's machine—matching `neuroflux`'s zero-egress design.
3. **Cognitive load & HRV reveal fatigue before raw hours do:** Neuroergonomics research links sustained cognitive overload to suppressed HRV (RMSSD, LF/HF ratio) and executive fatigue, validating `neuroflux`'s focus-weighted `effective_hours` over naive clock time — [NIH / PMC](https://pmc.ncbi.nlm.nih.gov/), [ResearchGate](https://www.researchgate.net/).
4. **Rigid 25-minute timers shatter flow states:** Modern Flowtime and overtime focus engines count upward past zero to preserve the 15–20 minute warm-up required for deep immersion — [Flowa Apps](https://flowa-apps.com/).
5. **Shannon entropy quantifies life/time balance objectively:** Measuring normalized entropy $H \in [0, 1]$ across categories flags single-bucket over-concentration earlier than subjective weekly retrospectives.
6. **Fractal habit resilience avoids streak-break abandonment:** Modeling nested micro-habits yields graceful partial scores (`macro_resilience`) instead of resetting progress to zero after one missed day.

## Named Competitor Profiles

### `ActivityWatch` (`ActivityWatch/activitywatch`)
The premier open-source, privacy-first desktop time tracker. Automatically records active windows, applications, and browser URLs locally with zero cloud dependency. Strictly superior for *collecting* passive digital behavior, whereas `neuroflux` *analyzes* allocation entropy, habit resilience, and review orbits.

### `RescueTime`
A mature commercial automatic time tracker categorizing apps into productive vs distracting buckets with built-in Focus Sessions and site blocking. Convenient turnkey SaaS, at the cost of cloud telemetry and recurring subscriptions.

### Flowtime / Overtime Focus Engines
Flexible focus timers that replace rigid 25-minute Pomodoro alarms with momentum-preserving overtime sessions. Great for interactive daily work blocks, complementary to `neuroflux`'s offline quantitative modeling.

### HRV / Biometric Wearables (Smart Rings & Bands)
Physiological trackers estimating autonomic stress and recovery via heart-rate variability (RMSSD). Uniquely capture somatic fatigue that software-only tools cannot observe.

## 10-Dimension Competitive Comparison Matrix

| Dimension | `neuroflux` (`v1.0.1`) | `ActivityWatch` | `RescueTime` | Flowtime Timers | HRV Wearables |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Primary Role** | Entropy/habit/orbit math | Local desktop tracker | Cloud tracker & blocker | Interactive focus timer | Biometric recovery |
| **2. Runtime Dependencies** | **0 (Python + Safe Rust)** | Desktop app + SQLite | Cloud SaaS agent | Mobile/Desktop app | Hardware + app |
| **3. Shannon Life Entropy** | **Yes** (`analyze_life_entropy`) | No | No | No | No |
| **4. Fractal Habit Resilience** | **Yes** (`evaluate_fractal_habits`) | No | No | No | No |
| **5. Focus-Weighted Plasticity** | **Yes** (`track_neuroplasticity`) | No | Productivity score | Session log | Recovery score |
| **6. Kaizen-Orbit Scheduling** | **Yes** (`compute_kaizen_orbit`) | No | No | No | No |
| **7. Passive OS Window Capture** | No | **Yes** (local) | **Yes** (cloud) | No | No |
| **8. Physiological HRV Sensing** | No | No | No | No | **Yes** |
| **9. Zero-Egress Privacy** | **Yes (100% local)** | **Yes (100% local)** | No (cloud) | Varies | Usually cloud |
| **10. Rust `#![forbid(unsafe_code)]`** | **Yes** | Rust/Python server | Closed SaaS | Closed | Closed |

## When Competitors Are Strictly Superior

Choose a specialized tool instead of `neuroflux` when your need sits at the capture or hardware layer:

- **Automatic local window/app/URL time capture:** Choose **`ActivityWatch`**.
- **Hosted automatic categorization with distraction site blocking:** Choose **`RescueTime`**.
- **Interactive momentum-preserving deep-work sessions:** Use a **Flowtime** / overtime focus timer.
- **Objective physiological fatigue and sleep/recovery tracking:** Use an **HRV wearable** (smart ring or fitness band).

## Verified Primary Sources

1. `ActivityWatch` vs `RescueTime` (`Locu`) — `https://locu.app/`
2. `RescueTime` Focus Sessions — `https://www.rescuetime.com/`
3. Cognitive Load & HRV (`NIH / PMC`) — `https://pmc.ncbi.nlm.nih.gov/`
4. Neuroergonomics & Mental Fatigue (`ResearchGate`) — `https://www.researchgate.net/`
5. Flow State & Overtime Timers (`Flowa Apps`) — `https://flowa-apps.com/`

## Detailed Evaluation Rubric

| Axis | `neuroflux` | `ActivityWatch` | `RescueTime` | HRV Wearables |
| :--- | :--- | :--- | :--- | :--- |
| **Install Footprint** | **0 PyPI deps** | Desktop daemon | Cloud agent | Hardware purchase |
| **Automation / Capture** | Input-driven | **Automatic local** | **Automatic cloud** | **Automatic somatic** |
| **Habit-Tree Modeling** | **Native (fractal)** | None | None | None |
| **Adaptive Review Cadence** | **Native (`perigee_days`)** | None | Weekly email | Daily readiness |
| **Deterministic CLI/MCP** | **Yes** | REST API | Cloud API | Mobile app |
| **Zero-Egress Guarantee** | **100%** | **100%** | No | Rarely |

## Complementary Deep-Work Stack

1. **Passive Capture (`ActivityWatch`):** Records raw application and URL time locally without leaving your device.
2. **Quantitative Analytics (`neuroflux`):** Feeds weekly hours, habit completions, and focus ratings into `analyze_life_entropy()`, `evaluate_fractal_habits()`, `track_neuroplasticity()`, and `compute_kaizen_orbit()` to tune review cadence objectively.
3. **Biometric Check (HRV):** Aligns heavy cognitive blocks with high physiological readiness windows.

## Risk & Limitation Summary

- **Not a background daemon:** Consumes explicit dictionaries, trees, and session lists rather than polling OS windows.
- **Not a medical device:** `track_neuroplasticity()` and `analyze_life_entropy()` are productivity heuristics, not clinical diagnostics.
- **Input quality dependence:** Self-reported `focus` scores require honest calibration to keep `effective_hours` meaningful.

## Frequently Asked Questions

- **Does `neuroflux` replace `ActivityWatch`?** No—use `ActivityWatch` to gather raw hours locally and `neuroflux` to score balance, resilience, and review orbits.
- **Why normalized entropy?** Scaling Shannon entropy to `[0.0, 1.0]` makes balance comparable even when the number of tracked categories changes.
- **Does `neuroflux` require Rust?** No—pure Python executes with exact parity when `rust/` is not built.
- **Is any data sent to the cloud?** Never—100% local, zero-egress execution.

## Sign-Off Criteria

- Confirm `python examples/quickstart.py` passes cleanly.
- Confirm zero third-party runtime dependencies in `pyproject.toml`.
- Confirm `rust/` enforces `#![forbid(unsafe_code)]`.
- Confirm all cited URLs remain accurate each release cycle.
- Re-run `pytest -q --repos neuroflux` after any doc edit.
- Confirm zero personal time logs appear in committed fixtures.

## Additional Optimization Notes

- Combine weekly `ActivityWatch` exports with `analyze_life_entropy()` to catch silent schedule drift.
- Keep root habit trees compact (3–5 macro pillars) so `macro_resilience` stays interpretable.
- Track `perigee_days` across sprints to verify routines stabilize over time.
- Re-benchmark Rust acceleration vs Python fallback on large synthetic habit trees.
- Preserve strict MIT licensing across source and documentation.
- Check Python `3.11+` compatibility before every minor release.
- Maintain strict local-first, zero-egress execution posture.
- Document any new plasticity or orbit parameters clearly inside `docs/spec.md`.
- Keep cold CLI startup fast for synchronous daily check-in hooks.
- Re-verify Rust/Python parity after compiler updates.

## Review & Benchmarking Checklist

- Re-run `python examples/quickstart.py` before tagging new releases.
- Verify `analyze_life_entropy()` calibration across 3, 5, and 8 time categories.
- Validate `evaluate_fractal_habits()` resilience across multi-level habit trees.
- Confirm `track_neuroplasticity()` penalizes distracted sessions appropriately.
- Confirm `compute_kaizen_orbit()` tightens review cadence as entropy rises.
- Keep all cited URLs (`locu.app`, `rescuetime.com`, `pmc.ncbi.nlm.nih.gov`, `flowa-apps.com`) current.
- Re-run `pytest -q --repos neuroflux` after doc updates.
- Verify Rust/Python parity tests stay green on every commit.
- Confirm zero personal time logs appear in committed fixtures.
- Track Python `3.11+` compatibility on every minor release.
- Maintain strict local-first, zero-egress execution posture.
- Compare weekly entropy reports against subjective recovery ratings.
- Document any new focus-weighting curves inside `docs/spec.md`.
- Check cold CLI startup timing after dependency or code updates.
- Verify `recommended_mode` labels remain intuitive for end users.
- Keep MIT license notices intact across all distributed files.
