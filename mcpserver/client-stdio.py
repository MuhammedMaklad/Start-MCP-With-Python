# --- Imports ---
import asyncio  # For running asynchronous code
import nest_asyncio  # Allows nested event loops (not needed for scripts, only interactive environments)
from mcp import ClientSession, StdioServerParameters  # MCP client session and server parameter classes
from mcp.client.stdio import stdio_client  # Stdio client for communication with server via stdio

# --- Main asynchronous client logic ---
async def main():
  # --- Define server parameters ---
  # StdioServerParameters specifies how to launch the server process.
  # 'command' is the executable to run (here, 'python').
  # 'args' are the arguments passed to the command (here, 'server.py').
  server_params = StdioServerParameters(
    command="python",  # The command to run your server
    args=["server.py"],  # Arguments to the command
  )

  # --- Connect to the server ---
  # stdio_client launches the server and establishes stdio communication.
  # It yields (read_stream, write_stream) for interacting with the server.
  async with stdio_client(server_params) as (read_stream, write_stream):
    # --- Create a client session ---
    # ClientSession manages the protocol and tool calls.
    async with ClientSession(read_stream, write_stream) as session:
      # --- Initialize the connection ---
      # Performs handshake/setup with the server.
      await session.initialize()

      # --- List available tools ---
      # Fetches the list of tools exposed by the server.
      tools_result = await session.list_tools()
      print("Available tools:")
      for tool in tools_result.tools:
        print(f"  - {tool.name}: {tool.description}")

      # --- Call the Weather Tool ---
      # Calls the 'get_alerts' tool with state="CA" to fetch weather alerts for California.
      result = await session.call_tool("get_alerts", arguments={"state": "CA"})
      print(f"The weather alerts are = {result.content[0].text}")

# --- Entry point ---
if __name__ == "__main__":
  # Run the main async function using asyncio
  asyncio.run(main())