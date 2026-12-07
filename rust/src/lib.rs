#![forbid(unsafe_code)]

/// Compute normalized Shannon entropy in [0.0, 1.0] for non-negative domain weights.
pub fn shannon_entropy_normalized(weights: &[f64]) -> f64 {
    let positive: Vec<f64> = weights.iter().copied().filter(|&w| w > 0.0 && w.is_finite()).collect();
    let n = positive.len();
    if n <= 1 {
        return 0.0;
    }
    let total: f64 = positive.iter().sum();
    if total <= 0.0 {
        return 0.0;
    }
    let mut h = 0.0;
    for w in positive {
        let p = w / total;
        if p > 0.0 {
            h -= p * p.ln();
        }
    }
    let max_h = (n as f64).ln();
    if max_h <= 0.0 {
        0.0
    } else {
        (h / max_h).clamp(0.0, 1.0)
    }
}

/// Compute fractal habit resilience score in [0.0, 1.0] using exponential decay without hard reset.
pub fn fractal_habit_resilience(completions: &[bool], decay: f64) -> f64 {
    if completions.is_empty() {
        return 0.0;
    }
    let d = decay.clamp(0.1, 0.99);
    let mut score = 0.0;
    for &done in completions {
        if done {
            score = score * d + (1.0 - d);
        } else {
            score *= d;
        }
    }
    score.clamp(0.0, 1.0)
}

/// Compute neuroplasticity myelination skill level S(t) = 1 - exp(-k * effective_hours).
pub fn myelination_level(effective_hours: f64, rate_k: f64) -> f64 {
    if effective_hours <= 0.0 || rate_k <= 0.0 || !effective_hours.is_finite() || !rate_k.is_finite() {
        return 0.0;
    }
    (1.0 - (-rate_k * effective_hours).exp()).clamp(0.0, 1.0)
}

/// Compute Kaizen-Orbit perigee (tactical) and apogee (strategic) review intervals in days.
pub fn kaizen_orbit_days(entropy: f64, drift: f64) -> (u32, u32) {
    let e = entropy.clamp(0.0, 1.0);
    let d = drift.clamp(0.0, 1.0);
    let stress = (0.5 * e + 0.5 * d).clamp(0.0, 1.0);
    let perigee = ((1.0 - stress) * 6.0 + 1.0).round() as u32;
    let apogee = ((1.0 - stress) * 60.0 + 30.0).round() as u32;
    (perigee.max(1), apogee.max(perigee))
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_shannon_entropy_uniform_is_one() {
        let h = shannon_entropy_normalized(&[10.0, 10.0, 10.0, 10.0]);
        assert!((h - 1.0).abs() < 1e-9);
    }

    #[test]
    fn test_fractal_habit_survives_missed_day() {
        let s = fractal_habit_resilience(&[true, true, true, false, true], 0.8);
        assert!(s > 0.5);
    }

    #[test]
    fn test_myelination_monotonic() {
        let s1 = myelination_level(10.0, 0.05);
        let s2 = myelination_level(50.0, 0.05);
        assert!(s2 > s1 && s2 < 1.0);
    }

    #[test]
    fn test_kaizen_orbit_shrinks_under_high_drift() {
        let (p_low, a_low) = kaizen_orbit_days(0.1, 0.1);
        let (p_high, a_high) = kaizen_orbit_days(0.9, 0.9);
        assert!(p_high <= p_low);
        assert!(a_high <= a_low);
    }
}
