"""Command-line interface for life-entropy-fractal-plasticity."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from life_entropy_fractal_plasticity import __version__
from life_entropy_fractal_plasticity.engine import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    track_neuroplasticity,
)


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="life-entropy-fractal-plasticity",
        description="BWI Personal-Systems Suite: Life Entropy, Fractal Habits, Neuroplasticity, Kaizen-Orbit",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    sub = parser.add_subparsers(dest="command", required=True)

    p_ent = sub.add_parser("entropy", help="Compute multi-domain Shannon entropy & neglect alerts")
    p_ent.add_argument("domains_path", type=Path, help="Path to JSON map of domain -> hours")
    p_ent.add_argument("--threshold", type=float, default=0.10, help="Neglect share threshold")
    p_ent.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    p_hab = sub.add_parser("habits", help="Score micro/meso/macro fractal habit tree")
    p_hab.add_argument("habits_path", type=Path, help="Path to habit tree JSON")
    p_hab.add_argument("--decay", type=float, default=0.8, help="Exponential decay factor")
    p_hab.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    p_pl = sub.add_parser("plasticity", help="Track neuroplasticity myelination curve & plateau")
    p_pl.add_argument("sessions_path", type=Path, help="Path to JSON list of {hours, focus}")
    p_pl.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    p_orb = sub.add_parser("orbit", help="Compute Kaizen-Orbit perigee/apogee review schedule")
    p_orb.add_argument("--entropy", type=float, required=True, help="Normalized disorder/entropy [0..1]")
    p_orb.add_argument("--drift", type=float, required=True, help="Goal drift index [0..1]")
    p_orb.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    p_hc = sub.add_parser("healthcheck", help="Check CLI readiness")
    p_hc.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON output")

    return parser


def main(argv: list[str] | None = None) -> int:
    """Entry point for life-entropy-fractal-plasticity CLI."""
    parser = _build_parser()
    args = parser.parse_args(argv)

    if args.command == "healthcheck":
        payload = {"status": "ok", "version": __version__, "pillars": ["entropy", "habits", "plasticity", "orbit"]}
        if args.as_json:
            print(json.dumps(payload))
        else:
            print(f"life-entropy-fractal-plasticity {__version__} OK")
        return 0

    if args.command == "orbit":
        orb = compute_kaizen_orbit(args.entropy, args.drift)
        if args.as_json:
            print(json.dumps(orb.to_dict()))
        else:
            print(f"Kaizen-Orbit: perigee={orb.perigee_days}d, apogee={orb.apogee_days}d ({orb.recommended_mode})")
        return 0

    if args.command == "entropy":
        if not args.domains_path.is_file():
            print(f"Error: file not found: {args.domains_path}", file=sys.stderr)
            return 2
        data = json.loads(args.domains_path.read_text(encoding="utf-8"))
        rep_e = analyze_life_entropy(data, neglect_threshold=args.threshold)
        if args.as_json:
            print(json.dumps(rep_e.to_dict()))
        else:
            print(f"Entropy: {rep_e.normalized_entropy} | Neglected: {rep_e.neglected_domains}")
        return 0

    if args.command == "habits":
        if not args.habits_path.is_file():
            print(f"Error: file not found: {args.habits_path}", file=sys.stderr)
            return 2
        tree = json.loads(args.habits_path.read_text(encoding="utf-8"))
        rep_h = evaluate_fractal_habits(tree, decay=args.decay)
        if args.as_json:
            print(json.dumps(rep_h.to_dict()))
        else:
            print(f"Fractal Habit Resilience: {rep_h.macro_resilience}")
        return 0

    if args.command == "plasticity":
        if not args.sessions_path.is_file():
            print(f"Error: file not found: {args.sessions_path}", file=sys.stderr)
            return 2
        sessions = json.loads(args.sessions_path.read_text(encoding="utf-8"))
        rep_p = track_neuroplasticity(sessions)
        if args.as_json:
            print(json.dumps(rep_p.to_dict()))
        else:
            print(f"Myelination: {rep_p.myelination_level} (plateau={rep_p.plateau_detected})")
        return 0

    return 2


if __name__ == "__main__":
    raise SystemExit(main())
