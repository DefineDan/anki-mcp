from typing import Any
import urllib.request
from mcp.server.fastmcp import FastMCP
import json
from dataclasses import dataclass
from typing import Optional

ANKI_CONNECT_URL = "http://127.0.0.1:8765"

mcp = FastMCP("Anki Flashcard MCP")


@dataclass
class Note:
    front: str  # front side of the flashcard
    back: str  # backside of the flashcard
    model: str = "Basic"  # type of the card
    tags: Optional[list[str]] = None  # tags for the card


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
def get_anki_decks() -> str:
    """Get a list of existing Anki decks. Returns a JSON string list."""
    return json.dumps(make_request("deckNames"))


@mcp.tool()
def add_note(note: Note, deck: str) -> str:
    """
    Create a new Anki note.
    Input schema:
    - note: NoteModel (front, back, tags)
    - deck: str (existing deck name)
    Conventions:
    - For math use LaTeX syntax with \\(...\\) for inline and \\[…\\] for display math.
    - Escape backslashes (e.g., \\() when placing into JSON or string literals.
    - DON'T use Markdown (no `**`, `#`, or `$...$`).
    """
    note_dict = {
        "deckName": deck,
        "modelName": note.model,
        "fields": {"Front": note.front, "Back": note.back},
        "options": {"allowDuplicate": False},
        "tags": note.tags or [],
    }
    return json.dumps(make_request("addNote", note=note_dict))


def start_mcp_server():
    """Start the MCP server."""
    print("Starting Anki MCP server...")
    mcp.run(transport="stdio")


if __name__ == "__main__":
    start_mcp_server()
