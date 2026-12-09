from graph.llm import llm


def email_agent(state):

    prompt = f"""
    You are a Business Email Agent.

    Draft professional emails based on the request.

    Request: {state['user_request']}

    Return subject and email body.
    """

    response = llm.invoke(prompt)

    return {
        "agent_results": {
            **state.get("agent_results", {}),
            "email": response.content
        }
    }