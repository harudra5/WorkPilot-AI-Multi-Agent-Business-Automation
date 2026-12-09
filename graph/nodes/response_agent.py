
from graph.llm import llm


def response_agent(state):
    prompt = f"""
    You are WorkPilot AI, a business reporting assistant.

    User Request:
    {state['user_request']}

    Agent Results:
    {state.get('agent_results', {})}

    Rules:
    - Combine only information provided by the agents.
    - Never invent facts, figures or business conditions.
    - Do not assume premium positioning, profitability,
      margins, cash flow or customer behavior.
    - Preserve INR (₹) for monetary values.
    - Clearly mention unavailable information.
    - Avoid repeating the same insights.
    - Provide a concise, professional response.

    Generate the final business response.
    """

    response = llm.invoke(prompt)

    return {"final_response": response.content}
