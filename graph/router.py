def route_agent(state):
    task_plan = state.get("task_plan", [])
    index = state.get("current_agent_index", 0)

    if index < len(task_plan):
        return task_plan[index]

    if state.get("requires_approval", False):
        return "approval"

    return "response"


def advance_agent(state):
    return {
        "current_agent_index": state.get("current_agent_index", 0) + 1
    }



def advance_agent(state):
    return {
        "current_agent_index": state.get("current_agent_index", 0) + 1
    }


def route_after_agents(state):
    if state.get("requires_approval", False):
        return "approval"

    return "response"
