
from graph.llm import llm
from mcp_client.client import get_mcp_tools


async def sales_agent(state):
    tools = await get_mcp_tools()

    sales_tool = next(
        tool for tool in tools
        if tool.name == "fetch_sales"
    )

    sales_data = await sales_tool.ainvoke({})

    prompt = f"""
    You are a Sales Analysis Agent.

    Analyze these actual database records:

    {sales_data}

    User Request:
    {state['user_request']}

    Instructions:
    - Calculate product-wise quantity and revenue.
    - Calculate region-wise revenue by adding the records for each region.
    - Verify all totals against the individual records.
    - Use only the supplied records.
    - Never invent or alter numerical values.
    - Do not claim profit or margins.
    - Use INR (₹).
    - Keep the analysis concise.
    """

    response = await llm.ainvoke(prompt)

    return {
        "agent_results": {
            **state.get("agent_results", {}),
            "sales": response.content
        }
    }
