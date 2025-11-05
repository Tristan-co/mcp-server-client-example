"""Simple MCP stdio client example.

This module demonstrates how to start a stdio-backed MCP client, create a
session, and perform a few basic operations (list/call tools, read
resources, and fetch prompts). It's intentionally minimal and meant as a
reference/example for quickly wiring a client to a local MCP server.

Quick usage:
        uv run client_simple.py

Prerequisites:
        - The `uv` command (or the configured server command) must be available
            or adjusted in `server_params` below.
        - Adjust the `args` path in `server_params` if your repository layout
            differs.
"""

from mcp import ClientSession, StdioServerParameters, types
from mcp.client.stdio import stdio_client
import asyncio
import traceback

server_params = StdioServerParameters(
    command="uv",
    args=["--directory", "C:\\Users\\TTK\\Documents\\CodeRepo\\MCP-Complete-Guide-Build-and-Connect-Tools-for-LLMs-main\\Code Examples\\mcp-client", "run", "server.py"],  # Optional command line arguments
)

async def run():
    """Run a short demo client session.

    Starts the stdio client using `server_params`, opens a
    `ClientSession`, initializes it, and exercises a few representative
    calls: listing and calling tools, listing/reading resources, and
    fetching prompts. This is an example helper intended to be executed
    with `asyncio.run(run())`.

    Notes:
      - The function catches and prints exceptions for demo purposes.
      - No external side-effects are expected beyond communicating with
        the configured MCP server process.
    """
    try:
        print("Starting stdio_client...")
        async with stdio_client(server_params) as (read, write):
            print("Client connected, creating session...")
            async with ClientSession(read, write) as session:

                print("Initializing session...")
                await session.initialize()

                # TOOLS

                print("Listing tools...")
                tools = await session.list_tools()
                print("Available tools:", tools)

                print("Calling tool...")
                result = await session.call_tool("get_weather", arguments={"location": "San Francisco"})
                print("Tool result:", result)

                # RESOURCES

                print("Listing resources...")
                resources = await session.list_resources()
                print("Available resources:", resources)

                print("Listing resources templates...")
                resources = await session.list_resource_templates()
                print("Available resource templates:", resources)

                print("Getting resource")
                resource = await session.read_resource("weather://statement")
                print(resource)

                print("Getting resource template")
                resource = await session.read_resource("weather://Vancouver/statement")
                print(resource)

                # PROMPTS

                print("Listing prompts...")
                prompts = await session.list_prompts()
                print("Available prompts templates:", prompts)

                print("Prompt tool...")
                result = await session.get_prompt("get_prompt", arguments={"topic": "Water Cycle"})
                print("Prompt result:", result)

    except Exception as e:
        print("An error occurred:")
        traceback.print_exc()

if __name__ == "__main__":
    asyncio.run(run())
