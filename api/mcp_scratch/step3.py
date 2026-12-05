import asyncio
from pathlib import Path

from langchain.agents import create_agent
from langchain.mcp import MCPAdapter
from langchain.messages import HumanMessage

from app.core.config import get_settings
from app.llm.models import get_chat_model

# async def main():
#     async with MCPAdapter(Path("orders_server.py")) as mcp:
#         tools = await mcp.list_tools()
#         for tool in tools:
#             print(tool.name)


#  manually tool call
# async def main():
#     async with MCPAdapter(target=Path("orders_server.py")) as mcp:
#         tools = {tool.name: tool for tool in await mcp.list_tools()}
#         result = await tools["get_order"].ainvoke(
#             input={"order_id": "Scom20261002"}
#         )
#         print(result)


# agentically call
async def main():
    async with MCPAdapter(target=Path("orders_server.py")) as mcp:
        postgres_mcp_tools = await mcp.list_tools()

        agent = create_agent(
            model=get_chat_model(settings=get_settings()),
            tools=postgres_mcp_tools,
            system_prompt="",
        )

        query = "where is my order Scom20261001?"

        result = await agent.ainvoke(input={"messages": [HumanMessage(content=query)]})

        print(result["messages"][-1].text)


if __name__ == "__main__":
    asyncio.run(main())
