from graph.llm import llm


def customer_agent(state):

    prompt = f"""
    You are a Customer Support Agent.

    Handle customer-related requests.

    Request: {state['user_request']}

    Provide a helpful response.
    """

    response = llm.invoke(prompt)

    return {
        "agent_results": {
            **state.get("agent_results", {}),
            "customer": response.content
        }
    }