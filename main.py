from mcp.server.mcpserver import MCPServer

mcp = MCPServer("Time Awareness")

from datetime import datetime
from zoneinfo import ZoneInfo


@mcp.tool()
def get_current_datetime() -> str:
    """Returns the current date and time in Indian Standard Time. """
    now = datetime.now(ZoneInfo("Asia/Kolkata"))
    return now.isoformat()


if __name__ == "__main__":
    mcp.run(transport="stdio")