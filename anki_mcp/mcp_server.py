from typing import Any
import urllib.request
from mcp.server.fastmcp import FastMCP
import json

mcp = FastMCP("Anki Flashcard MCP")

ANKI_CONNECT_URL = "http://127.0.0.1:8765"


def format_request(action, **params):
    return json.dumps({"action": action, "params": params, "version": 6}).encode(
        "utf-8"
    )


def make_request(action: str, **params: Any) -> dict:
    request_data = format_request(action, **params)
    resp = json.load(urllib.request.urlopen(ANKI_CONNECT_URL, request_data))
    if resp.get("error"):
        raise Exception(resp["error"])
    return resp.get("result")


@mcp.tool()
def get_anki_projects() -> str:
    """Get a list of Anki projects. Returns a JSON string list."""
    return json.dumps(make_request("deckNames"))


def start_mcp_server():
    """Start the MCP server."""
    print("Starting Anki MCP server...")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    start_mcp_server()
