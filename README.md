# MCP Weather Server

A Model Context Protocol (MCP) server implementation using [FastMCP](https://github.com/jlowin/fastmcp) that provides real-time weather alerts and forecasts via the National Weather Service (NWS) API.

## Features

### Tools
- **get_alerts**: Fetch active weather alerts for a specific US state (e.g., "CA", "NY").
- **get_forecast**: Retrieve detailed weather forecasts for specific latitude and longitude coordinates.

### Resources
- **Documents**: Access virtual documents via `file://documents/{name}`.
- **Settings**: Retrieve application configuration settings via `config://settings`.

### Prompts
- **Code Review**: A structured prompt for code analysis.
- **Debug Assistant**: An interactive prompt sequence for troubleshooting errors.

## Installation

This project uses [uv](https://github.com/astral-sh/uv) for dependency management.

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd mcp-repo
   ```

2. Install dependencies:
   ```bash
   uv sync
   ```

## Usage

### Running the Server

You can run the server using the MCP CLI:

```bash
uv run mcp run Server/weather.py
```

### Transport Methods

The server supports multiple transport methods:

#### Stdio (Standard Input/Output)
Ideal for local integration with LLM clients like Claude Desktop.
```bash
uv run Server/weather.py
```

#### SSE (Server-Sent Events)
For web-based or remote integration.
```bash
uv run mcpserver/server.py
```

### Testing with Clients

The project includes example clients for testing:
- `mcpserver/client-stdio.py`: Tests the stdio transport.
- `mcpserver/client-sse.py`: Tests the SSE transport.

## Project Structure

- `Server/weather.py`: Main MCP server implementation (Tools, Resources, Prompts).
- `mcpserver/`: Alternative server implementations and client test scripts.
- `mcp.json`: MCP configuration file.
- `pyproject.toml`: Project metadata and dependencies.

## Dependencies

- `mcp[cli]`: The Model Context Protocol SDK.
- `httpx`: For asynchronous HTTP requests to the NWS API.
- `asyncio`: For asynchronous programming.

## License

[Add License Information Here]
