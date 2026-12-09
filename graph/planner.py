from graph.llm import llm


def planner(state):

    prompt = f"""
    Create a simple execution plan for this business request.

    Request: {state['user_request']}

    Required agents: {state['task_plan']}

    Return clear, numbered steps.
    """

    response = llm.invoke(prompt)

    return {"execution_plan": response.content}