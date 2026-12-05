import asyncio

from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage

from app.core.config import get_settings
from app.llm.models import get_chat_model

SERVER = {
    "mcpServers": {
        "postgres": {
            "command": "uvx",
            # "args": ["postgres-mcp@0.3.0"],
            "args": ["--overrides", "fix.txt", "postgres-mcp@0.3.0"],
            "env": {
                "DATABASE_URI": "postgresql://postgres:usmanALI%40786@localhost:5432/test"
            },
        }
    }
}


async def main():
    async with MCPAdapter(target=SERVER) as mcp:
        postgres_mcp_tools = await mcp.list_tools()

        agent = create_agent(
            model=get_chat_model(settings=get_settings()), tools=postgres_mcp_tools
        )

        query = "Which postgres version am I running?"

        result = await agent.ainvoke({"messages": [HumanMessage(content=query)]})

        print(result["messages"][-1].text)


if __name__ == "__main__":
    asyncio.run(main())
