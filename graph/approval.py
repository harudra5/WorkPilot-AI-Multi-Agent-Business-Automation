
from langgraph.types import interrupt


def approval_node(state):
    decision = interrupt({
        "message": "Please approve this business operation.",
        "user_request": state["user_request"]
    })

    return {
        "approved": decision == "yes"
    }


def route_after_agents(state):
    if state.get("requires_approval", False):
        return "approval"

    return "response"
