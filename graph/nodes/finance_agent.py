
from graph.llm import llm
from mcp_client.client import get_mcp_tools


async def finance_agent(state):
    tools = await get_mcp_tools()

    summary_tool = next(
        tool for tool in tools
        if tool.name == "fetch_sales_summary"
    )

    financial_data = await summary_tool.ainvoke({})

    
    prompt = f"""
        You are a Finance Analysis Agent.

        Analyze only the supplied financial data.

        Financial Data:
        {financial_data}

        User Request:
        {state['user_request']}

        Rules:
        - Treat the supplied database summary as the source of truth.
        - Copy all numerical values exactly as provided.
        - Never multiply, scale, or reinterpret numerical values.
        - Total revenue must remain exactly as supplied.
        - Average revenue per record must remain exactly as supplied.
        - Use INR (₹).
        - Never invent numbers.
        - Do not claim profit, margins or cash flow.
        - Mention unavailable information.
        - Keep the analysis concise.
    """


    response = await llm.ainvoke(prompt)

    return {
        "agent_results": {
            **state.get("agent_results", {}),
            "finance": response.content
        }
    }
