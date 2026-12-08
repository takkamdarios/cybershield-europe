# MCP server

Restricted defensive tools implemented in `cybershield_mcp/server.py`:

- `list_security_alerts`
- `get_security_incident`
- `list_asset_risks`
- `get_control_status`
- `get_remediation_progress`
- `get_security_metrics`

## Run

```powershell
$env:CYBERSHIELD_API_BASE="http://127.0.0.1:8000"
$env:CYBERSHIELD_MCP_TOKEN="<jwt from /api/v1/auth/login>"
python -c "from cybershield_mcp.server import invoke; print(invoke('get_security_metrics'))"
```

Authorization via API bearer token, argument validation, and JSONL execution audit are required. Model/tool outputs are untrusted. No autonomous configuration changes or offensive actions.

Unit tests: `python -m pytest -q tests` from this directory.
