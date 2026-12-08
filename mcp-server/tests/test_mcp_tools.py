import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

os.environ["CYBERSHIELD_MCP_TOKEN"] = ""

from cybershield_mcp.server import ALLOWED_TOOLS, invoke


def test_disallowed_tool():
    result = invoke("run_shell", {})
    assert result["error"] == "tool_not_allowed"


def test_allowed_tools_catalog():
    assert "list_security_alerts" in ALLOWED_TOOLS
    assert "get_security_metrics" in ALLOWED_TOOLS
    assert len(ALLOWED_TOOLS) == 6


def test_missing_token_errors():
    result = invoke("list_security_alerts")
    assert "error" in result
