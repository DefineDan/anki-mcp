# Anki-MCP

Minimal Model Context Protocol (MCP) server for adding flashcards to [Anki](https://apps.ankiweb.net/) via [AnkiConnect](https://ankiweb.net/shared/info/2055492159). Anki needs to be running in the background for the MCP server to work.

## Features
- Add notes (flashcards) to Anki decks using MCP tools directly from your LLM chat interface
- Designed for integration with Claude Desktop and other MCP clients

It only uses two AnkiConnect endpoints: adding notes and listing decks. There are many more we could expose as tools.

## Requirements
- Python 3.12+
- [AnkiConnect Add-on](https://ankiweb.net/shared/info/2055492159) installed and enabled in your Anki desktop app
- [MCP Python library](https://modelcontextprotocol.io/quickstart/server)

## Installation

1. **Install AnkiConnect**
   - Open Anki desktop
   - Go to Tools > Add-ons > Get Add-ons...
   - Paste the AnkiConnect add-on id and install
   - Restart Anki

2. **Install dependencies**
   ```bash
   pip install mcp[cli]>=1.13.0
   ```
   or setup the project using uv
    ```bash
    uv sync
    ```

3. **Start the MCP server**
   ```bash
   python anki_mcp
   ```

## Usage with Claude Desktop

In Claude Desktop you can register your own MCP server following this [documentation](https://modelcontextprotocol.io/quickstart/server#testing-your-server-with-claude-for-desktop). After registration, the tools should be visible in the UI. Make sure Anki is running for the MCP server to work as the AnkiConnect add-on spins up a local server with a simple HTTP API.

## References
- Based on [AnkiConnect](https://ankiweb.net/shared/info/2055492159)

