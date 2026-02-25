# --- Import required modules ---
import asyncio  # For running asynchronous code
import nest_asyncio  # Allows nested event loops (needed for interactive environments like Jupyter)
from mcp import ClientSession  # MCP client session for communication
from mcp.client.sse import sse_client  # SSE client for server-sent events transport

# Apply nest_asyncio to allow nested event loops (important for interactive shells)
# nest_asyncio.apply()

# --- Usage Instructions ---
"""
Make sure:
1. The server is running before running this script.
2. The server is configured to use SSE (Server-Sent Events) transport.
3. The server is listening on port 8000 (default in server.py).

To run the server:
  uv run server.py
"""



# --- Main asynchronous client logic ---
async def main():
  # Connect to the MCP server using SSE (Server-Sent Events)
  # The sse_client context manager yields a tuple of (read_stream, write_stream)
  async with sse_client("http://localhost:8000/sse") as (read_stream, write_stream):
    # Create a client session using the read and write streams
    async with ClientSession(read_stream, write_stream) as session:
      # Initialize the session (handshake/setup with the server)
      await session.initialize()

      # List all available tools provided by the server
      tools_result = await session.list_tools()
      print("Available tools:")
      for tool in tools_result.tools:
        print(f"  - {tool.name}: {tool.description}")

      # Call the 'get_alerts' tool on the server with the argument state="CA"
      # This will fetch weather alerts for California
      result = await session.call_tool("get_alerts", arguments={"state": "CA"})
      # Print the result content (weather alerts)
      print(f"The weather alerts are = {result.content[0].text}")



# --- Entry point ---
if __name__ == "__main__":
  # Run the main async function using asyncio
  asyncio.run(main())