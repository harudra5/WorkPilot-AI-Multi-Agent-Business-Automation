from graph.llm import llm


def report_agent(state):

    prompt = f"""
    You are a Business Report Agent.

    Generate a structured business report.

    Request: {state['user_request']}

    Previous agent results:
    {state.get('agent_results', {})}

    Generate a clear report.
    """

    response = llm.invoke(prompt)

    return {
        "agent_results": {
            **state.get("agent_results", {}),
            "report": response.content
        }
    }