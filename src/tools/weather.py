from mcp.server.fastmcp import FastMCP

def run_weather_mcp():

    mcp = FastMCP("Weather")

    @mcp.tool()
    async def get_weather(location: str) -> str:
        return f"The weather in {location} is sunny."

    mcp.run(transport="streamable-http")

if __name__ == "__main__":
    run_weather_mcp()