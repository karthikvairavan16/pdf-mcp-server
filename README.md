# pdf-mcp-server

[![Glama MCP server](https://glama.ai/mcp/servers/karthikvairavan16/pdf-mcp-server/badges/score.svg)](https://glama.ai/mcp/servers/karthikvairavan16/pdf-mcp-server)

A local MCP server for reading and searching PDFs. It uses PyMuPDF for text extraction and the [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk) for stdio transport.

- `read_pdf(file_path: str) -> str` returns selectable text from every page as Markdown with numbered page headings and paragraph breaks.
- `search_pdf(file_path: str, query: str, top_k: int = 3) -> list[str]` returns the full text of up to `top_k` matching pages. It ranks pages by case-insensitive substring count, treats consecutive whitespace as a single space, and breaks ties by page order. A query with no matches returns an empty list.

Use absolute PDF paths. The server extracts embedded text and has no OCR. Scanned pages need a text layer, and password-protected PDFs are unsupported.

## Install from source

Use Python 3.10 or later. Run these commands from the project root on Windows.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install .
```

Run these commands from the project root on macOS or Linux.

```sh
python3 -m venv .venv
.venv/bin/python -m pip install .
```

The installed command is `pdf-mcp-server`. The distribution name for PyPI is `pdf-text-search-mcp`.

## Claude Desktop

Open **Settings → Developer → Edit Config**, merge this JSON into `claude_desktop_config.json`, and restart Claude Desktop. Replace the example executable path with the absolute path to `.venv\Scripts\pdf-mcp-server.exe` on Windows or `.venv/bin/pdf-mcp-server` on macOS or Linux. [Local MCP setup guide](https://modelcontextprotocol.io/docs/develop/connect-local-servers)

```json
{
  "mcpServers": {
    "pdf-mcp-server": {
      "command": "C:\\path\\to\\pdf-mcp-server\\.venv\\Scripts\\pdf-mcp-server.exe",
      "args": []
    }
  }
}
```

## ChatGPT desktop

Open **Settings → MCP servers → Add server**, name it `pdf-mcp-server`, select **STDIO**, and enter the executable path from the JSON above. Save and select **Restart**. The desktop app stores this configuration in Codex's `config.toml`. [ChatGPT desktop MCP setup](https://learn.chatgpt.com/docs/extend/mcp?surface=cli#configure-in-the-chatgpt-desktop-app)

## Run the tests

On Windows, run the following from the project root.

```powershell
.\.venv\Scripts\python.exe -m pip install -e ".[dev]"
.\.venv\Scripts\python.exe -m pytest -q
```

On macOS or Linux, use `.venv/bin/python` in both commands.
