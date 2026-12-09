from graph.llm import llm


def supervisor(state):

    prompt = f"""
    You are WorkPilot AI, a business automation supervisor.

    Analyze the user request and identify the required agents.

    Available agents:
    - sales
    - finance
    - customer
    - email
    - report

    User request: {state['user_request']}

    Return only the required agent names as a comma-separated list.
    """

    response = llm.invoke(prompt)

    agents = [
        agent.strip().lower()
        for agent in response.content.split(",")
    ]

    return {"task_plan": agents}