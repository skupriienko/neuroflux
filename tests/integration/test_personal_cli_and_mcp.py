"""Integration tests for CLI commands and MCP 2026-07-28 stdio JSON-RPC 2.0 server."""

from __future__ import annotations

import io
import json
from pathlib import Path

import pytest

from life_entropy_fractal_plasticity import cli
from life_entropy_fractal_plasticity.mcp_server import PROTOCOL_VERSION, serve_stdio


def test_cli_all_subcommands(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    domains_file = tmp_path / "domains.json"
    domains_file.write_text(json.dumps({"health": 10, "work": 10, "craft": 10}), encoding="utf-8")

    habits_file = tmp_path / "habits.json"
    habits_file.write_text(json.dumps({"id": "daily", "completions": [True, True, False, True]}), encoding="utf-8")

    sessions_file = tmp_path / "sessions.json"
    sessions_file.write_text(json.dumps([{"hours": 2.0, "focus": 0.9}]), encoding="utf-8")

    assert cli.main(["healthcheck", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["status"] == "ok"

    assert cli.main(["entropy", str(domains_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["normalized_entropy"] == 1.0

    assert cli.main(["habits", str(habits_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["collapsed"] is False

    assert cli.main(["plasticity", str(sessions_file), "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["myelination_level"] > 0.0

    assert cli.main(["orbit", "--entropy", "0.2", "--drift", "0.2", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["recommended_mode"] == "apogee-strategic"


def test_mcp_stdio_full_session() -> None:
    requests = [
        {"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": PROTOCOL_VERSION}},
        {"jsonrpc": "2.0", "method": "notifications/initialized"},
        {"jsonrpc": "2.0", "id": 2, "method": "ping"},
        {"jsonrpc": "2.0", "id": 3, "method": "tools/list"},
        {
            "jsonrpc": "2.0",
            "id": 4,
            "method": "tools/call",
            "params": {"name": "life_entropy_analyze", "arguments": {"domain_hours": {"a": 5, "b": 5}}},
        },
        {
            "jsonrpc": "2.0",
            "id": 5,
            "method": "tools/call",
            "params": {"name": "kaizen_orbit_schedule", "arguments": {"entropy": 0.8, "drift": 0.8}},
        },
    ]
    stdin = io.StringIO("\n".join(json.dumps(r) for r in requests) + "\n")
    stdout = io.StringIO()
    assert serve_stdio(stdin=stdin, stdout=stdout) == 0

    responses = [json.loads(line) for line in stdout.getvalue().strip().splitlines()]
    assert len(responses) == 5
    assert responses[0]["result"]["protocolVersion"] == PROTOCOL_VERSION
    assert responses[1]["result"] == {}
    assert len(responses[2]["result"]["tools"]) >= 4

    ent_payload = json.loads(responses[3]["result"]["content"][0]["text"])
    assert ent_payload["normalized_entropy"] == 1.0

    orb_payload = json.loads(responses[4]["result"]["content"][0]["text"])
    assert orb_payload["recommended_mode"] == "perigee-tactical"
