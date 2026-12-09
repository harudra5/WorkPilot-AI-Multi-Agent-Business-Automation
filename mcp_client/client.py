from langchain_mcp_adapters.client import MultiServerMCPClient


async def get_mcp_tools():
    client = MultiServerMCPClient({
        "database": {
            "command": "python",
            "args": ["-m", "mcp_servers.database_server"],
            "transport": "stdio"
        }
    })

    tools = await client.get_tools()
    return tools