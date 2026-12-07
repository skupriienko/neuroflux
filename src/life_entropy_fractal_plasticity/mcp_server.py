"""MCP 2026-07-28 stdio JSON-RPC 2.0 server for life-entropy-fractal-plasticity."""

from __future__ import annotations

import json
import sys
from typing import Any, TextIO

from life_entropy_fractal_plasticity import __version__
from life_entropy_fractal_plasticity.engine import (
    analyze_life_entropy,
    compute_kaizen_orbit,
    evaluate_fractal_habits,
    track_neuroplasticity,
)

PROTOCOL_VERSION = "2026-07-28"
MAX_MESSAGE_BYTES = 4 * 1024 * 1024  # 4 MiB guard

TOOLS: list[dict[str, Any]] = [
    {
        "name": "life_entropy_analyze",
        "description": "Compute normalized Shannon entropy and domain neglect alerts.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "domain_hours": {"type": "object", "additionalProperties": {"type": "number"}},
                "neglect_threshold": {"type": "number", "default": 0.10},
            },
            "required": ["domain_hours"],
        },
    },
    {
        "name": "fractal_habit_score",
        "description": "Score a self-similar micro/meso/macro habit tree using resilient decay.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "habit_tree": {"type": "object"},
                "decay": {"type": "number", "default": 0.8},
            },
            "required": ["habit_tree"],
        },
    },
    {
        "name": "neuroplasticity_track",
        "description": "Compute deliberate-practice myelination curve and plateau detection.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "sessions": {"type": "array", "items": {"type": "object"}},
                "rate_k": {"type": "number", "default": 0.05},
            },
            "required": ["sessions"],
        },
    },
    {
        "name": "kaizen_orbit_schedule",
        "description": "Compute Keplerian perigee/apogee review cadence from entropy and drift.",
        "inputSchema": {
            "type": "object",
            "properties": {
                "entropy": {"type": "number"},
                "drift": {"type": "number"},
            },
            "required": ["entropy", "drift"],
        },
    },
]


def _jsonrpc_result(req_id: Any, result: dict[str, Any]) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "result": result}


def _jsonrpc_error(req_id: Any, code: int, message: str) -> dict[str, Any]:
    return {"jsonrpc": "2.0", "id": req_id, "error": {"code": code, "message": message}}


def _tool_text_result(payload: dict[str, Any], *, is_error: bool = False) -> dict[str, Any]:
    return {
        "content": [{"type": "text", "text": json.dumps(payload)}],
        "isError": is_error,
    }


def _dispatch_tool(name: str, args: dict[str, Any]) -> dict[str, Any]:
    if name == "life_entropy_analyze":
        domains = {str(k): float(v) for k, v in dict(args.get("domain_hours") or {}).items()}
        rep_e = analyze_life_entropy(domains, neglect_threshold=float(args.get("neglect_threshold", 0.10)))
        return _tool_text_result(rep_e.to_dict(), is_error=False)

    if name == "fractal_habit_score":
        rep_h = evaluate_fractal_habits(dict(args.get("habit_tree") or {}), decay=float(args.get("decay", 0.8)))
        return _tool_text_result(rep_h.to_dict(), is_error=False)

    if name == "neuroplasticity_track":
        sessions = [dict(s) for s in (args.get("sessions") or [])]
        rep_p = track_neuroplasticity(sessions, rate_k=float(args.get("rate_k", 0.05)))
        return _tool_text_result(rep_p.to_dict(), is_error=False)

    if name == "kaizen_orbit_schedule":
        orb = compute_kaizen_orbit(float(args.get("entropy", 0.5)), float(args.get("drift", 0.5)))
        return _tool_text_result(orb.to_dict(), is_error=False)

    raise KeyError(f"Unknown tool: {name}")


def handle_request(msg: dict[str, Any]) -> dict[str, Any] | None:
    """Handle a single JSON-RPC 2.0 MCP request."""
    method = msg.get("method")
    req_id = msg.get("id")

    if method == "notifications/initialized":
        return None

    if method == "initialize":
        return _jsonrpc_result(
            req_id,
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {"listChanged": False}},
                "serverInfo": {"name": "life-entropy-fractal-plasticity", "version": __version__},
            },
        )

    if method == "ping":
        return _jsonrpc_result(req_id, {})

    if method == "tools/list":
        return _jsonrpc_result(req_id, {"tools": TOOLS})

    if method == "tools/call":
        params = msg.get("params")
        if not isinstance(params, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid params: expected object.")
        tool_name = params.get("name")
        if not isinstance(tool_name, str):
            return _jsonrpc_error(req_id, -32602, "Invalid params: missing tool name.")
        arguments = params.get("arguments") or {}
        if not isinstance(arguments, dict):
            return _jsonrpc_error(req_id, -32602, "Invalid params: arguments must be an object.")
        try:
            result = _dispatch_tool(tool_name, arguments)
        except KeyError as exc:
            return _jsonrpc_error(req_id, -32601, str(exc))
        except (ValueError, TypeError) as exc:
            return _jsonrpc_error(req_id, -32602, str(exc))
        return _jsonrpc_result(req_id, result)

    return _jsonrpc_error(req_id, -32601, f"Method not found: {method}")


def serve_stdio(stdin: TextIO = sys.stdin, stdout: TextIO = sys.stdout) -> int:
    """Run the MCP stdio JSON-RPC 2.0 loop with a 4 MiB line guard."""
    for raw_line in stdin:
        if len(raw_line.encode("utf-8", errors="replace")) > MAX_MESSAGE_BYTES:
            err = _jsonrpc_error(None, -32600, f"Message exceeds {MAX_MESSAGE_BYTES} bytes limit.")
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        stripped = raw_line.strip()
        if not stripped:
            continue

        try:
            payload = json.loads(stripped)
        except json.JSONDecodeError as exc:
            err = _jsonrpc_error(None, -32700, f"Parse error: {exc}")
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        if not isinstance(payload, dict):
            err = _jsonrpc_error(None, -32600, "Invalid Request: expected JSON object.")
            stdout.write(json.dumps(err) + "\n")
            stdout.flush()
            continue

        response = handle_request(payload)
        if response is not None:
            stdout.write(json.dumps(response) + "\n")
            stdout.flush()

    return 0


def main() -> int:
    """Entry point for life-entropy-fractal-plasticity-mcp."""
    return serve_stdio()


if __name__ == "__main__":
    raise SystemExit(main())
