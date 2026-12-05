import os
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("my-server", host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))

@mcp.tool()
def say_hello(name: str) -> str:
    """Kisi ko namaste bolta hai"""
    return f"Namaste {name}!"

if __name__ == "__main__":
    mcp.run(transport="streamable-http")
