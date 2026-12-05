import sys
from langchain.mcp import MCPAdapter
from app.core.config import get_settings
import asyncio

settings = get_settings()

SERVER = {
    "mcpServers": {
        "orders": {
            "command": sys.executable,
            "args": [
                "-m",
                "mcp_server.orders_server"
            ],
            "env": {
                "CLAUSE_DATABASE_URI": settings.database_uri
            }
        }
    }
}


def orders_mcp():
    return MCPAdapter(target=SERVER)


async def check():
    async with orders_mcp() as mcp:
        tools = {
            tool.name: tool
            for tool in await mcp.list_tools()
        }

        result = await tools["get_order"].ainvoke(
            input={"order_id": "Scom20261002"}
        )

        print(result)


if __name__ == "__main__":
    asyncio.run(check())
