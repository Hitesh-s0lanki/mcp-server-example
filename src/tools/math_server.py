from mcp.server.fastmcp import FastMCP

def run_math_mcp():

    mcp = FastMCP("Math")

    @mcp.tool()
    def add(a: int, b: int) -> int:
        print(f"Adding {a} and {b}")
        return a + b

    @mcp.tool()
    def multiply(a: int, b: int) -> int:
        print(f"Multiplying {a} and {b}")
        return a * b
    
    mcp.run(transport="stdio")

if __name__ == "__main__":
    run_math_mcp()