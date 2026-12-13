# MCP Time Awareness

A minimal [Model Context Protocol](https://modelcontextprotocol.io) (MCP) server that gives AI assistants like Claude access to the **current date and time in Indian Standard Time (IST)**.

Language models don't have a live clock. This server fixes that by exposing a single tool the model can call whenever it needs to know "now".

## Features

- `get_current_datetime`: returns the current date and time in `Asia/Kolkata` (UTC+05:30) as an ISO 8601 string, e.g. `2026-12-13T09:56:22.123456+05:30`
- Runs over `stdio`, so it works with any MCP-compatible client
- Built with Python and the official MCP SDK

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/) (recommended package manager)

## Installation

```bash
git clone https://github.com/omwakhare-16/mcp-time-awareness.git
cd mcp-time-awareness
uv sync
```

## Usage

### Run the server directly

```bash
uv run main.py
```

The server communicates over stdio, so it will appear to wait silently. That's expected. It's meant to be launched by an MCP client.

### Test with the MCP Inspector

```bash
uv run mcp dev main.py
```

This opens a browser UI where you can call `get_current_datetime` and see the response.

### Connect to Claude Desktop

Open Claude Desktop's config file (**Settings → Developer → Edit Config**) and add:

```json
{
  "mcpServers": {
    "time-awareness": {
      "command": "uv",
      "args": [
        "--directory",
        "D:\\path\\to\\mcp-time-awareness",
        "run",
        "main.py"
      ]
    }
  }
}
```

Replace the path with the actual location of the project on your machine (on Windows, use double backslashes). Restart Claude Desktop, and the tool will appear in the tools menu.

## Example

Ask Claude:

> What's today's date and time?

Claude calls `get_current_datetime` and answers with the live IST time instead of guessing.

## Project structure

```
mcp-time-awareness/
├── main.py          # MCP server and tool definition
├── pyproject.toml   # Project metadata and dependencies
├── uv.lock          # Locked dependency versions
└── src/             # Package folder
```

## Roadmap

- [ ] Accept a timezone parameter instead of hardcoding IST
- [ ] Add a tool to convert times between timezones
- [ ] Add a tool to calculate the difference between two dates
- [ ] Clear error messages for invalid timezone input

## License

See the [LICENSE](LICENSE) file for details.

## Author

**Om Wakhare**: [GitHub](https://github.com/omwakhare-16)
