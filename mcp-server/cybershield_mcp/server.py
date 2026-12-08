"""Restricted defensive MCP tool server for CyberShield Europe.

Tools are read/summarize oriented. No configuration changes or offensive actions.
Run against a local API with a bearer token from an authorized role.
"""

from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from datetime import UTC, datetime
from typing import Any

API_BASE = os.environ.get("CYBERSHIELD_API_BASE", "http://127.0.0.1:8000")
TOKEN = os.environ.get("CYBERSHIELD_MCP_TOKEN", "")
AUDIT_LOG = os.environ.get("CYBERSHIELD_MCP_AUDIT", "mcp-audit.jsonl")

ALLOWED_TOOLS = {
    "list_security_alerts",
    "get_security_incident",
    "list_asset_risks",
    "get_control_status",
    "get_remediation_progress",
    "get_security_metrics",
}


def _audit(tool: str, args: dict[str, Any], ok: bool, detail: str) -> None:
    record = {
        "utc_timestamp": datetime.now(UTC).isoformat(),
        "tool": tool,
        "args": args,
        "ok": ok,
        "detail": detail,
    }
    with open(AUDIT_LOG, "a", encoding="utf-8") as handle:
        handle.write(json.dumps(record) + "\n")


def _api_get(path: str) -> Any:
    if not TOKEN:
        raise RuntimeError("CYBERSHIELD_MCP_TOKEN is required")
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        headers={"Authorization": f"Bearer {TOKEN}", "Accept": "application/json"},
        method="GET",
    )
    with urllib.request.urlopen(req, timeout=15) as resp:
        return json.loads(resp.read().decode("utf-8"))


def invoke(tool: str, arguments: dict[str, Any] | None = None) -> dict[str, Any]:
    args = arguments or {}
    if tool not in ALLOWED_TOOLS:
        _audit(tool, args, False, "tool not allowed")
        return {"error": "tool_not_allowed", "tool": tool}

    try:
        if tool == "list_security_alerts":
            data = _api_get("/api/v1/alerts")
        elif tool == "get_security_incident":
            incident_id = args.get("incident_id")
            if not incident_id:
                raise ValueError("incident_id required")
            data = _api_get(f"/api/v1/incidents/{incident_id}")
        elif tool == "list_asset_risks":
            data = _api_get("/api/v1/risks")
        elif tool == "get_control_status":
            # Control evidence module is partial; return honest stub from assessments
            data = _api_get("/api/v1/governance/assessments")
        elif tool == "get_remediation_progress":
            risks = _api_get("/api/v1/risks")
            data = {
                "treating": [r for r in risks if r.get("status") == "treating"],
                "accepted": [r for r in risks if r.get("status") == "accepted"],
            }
        elif tool == "get_security_metrics":
            data = _api_get("/api/v1/metrics/ciso")
        else:
            raise RuntimeError("unreachable")
        _audit(tool, args, True, "ok")
        return {"tool": tool, "result": data, "untrusted": True}
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError, ValueError, RuntimeError) as exc:
        _audit(tool, args, False, str(exc))
        return {"error": str(exc), "tool": tool}


if __name__ == "__main__":
    print(json.dumps({"allowed_tools": sorted(ALLOWED_TOOLS), "api_base": API_BASE}, indent=2))
