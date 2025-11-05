"""Example MCP server module providing simple weather tools/resources.

This module defines a minimal MCP service named "Weather" using the
`FastMCP` helper. It provides:
    - a tool: `get_weather(location)` that returns a short weather string
    - resources: a generic weather statement and a per-city statement
    - a prompt: `get_prompt(topic)` returning a short inquiry template

Run this file directly to start the MCP server process used by the
examples in this repository:

        mcp run server.py or 
        mcp dev server.py (to use MCP Inspector)

Adjust or extend the tool/resource implementations for real integrations.
"""

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Weather")

@mcp.tool()
def get_weather(location: str) -> str:
    """
    Gets the weather given a location
    Args:
        location: location, can be city, country, state, etc.
    """
    return f"The weather in {location} is hot and dry"

@mcp.resource("weather://statement")
def get_weather_statement() -> str:
    """
    Returns the weather statement
    """
    return "This is an example weather statement"

@mcp.resource("weather://{city}/statement")
def get_weather_statement_from_city(city: str) -> str:
    """
    Returns the weather statement based on a particular city
    """
    return f"No special statements for this city: {city}"

@mcp.prompt()
def get_prompt(topic: str) -> str:
    """
    Returns a prompt related to asking for more information on weather concepts about {topic}
    Args:
        topic: the topic to do research on
    """
    return f"Describe the weather concept of {topic}"



if __name__ == "__main__":
    mcp.run()