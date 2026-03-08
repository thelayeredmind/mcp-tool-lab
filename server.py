from mcp.server.fastmcp import FastMCP

mcp = FastMCP("tool-lab")

# Import and register tools from ../tools as you develop them

if __name__ == "__main__":
    mcp.run(transport="stdio")
