from typing import Any, Optional
import httpx
from mcp.server.fastmcp import FastMCP
from fda_device_apis import register_all_fda_tools

# Initialize FastMCP server
mcp = FastMCP("fda")

# Register all FDA tools from the organized module
register_all_fda_tools(mcp)


if __name__ == "__main__":
    # Initialize and run the server
    mcp.run(transport='stdio')
