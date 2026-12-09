from typing import TypedDict


class WorkPilotState(TypedDict):

    user_request: str

    task_plan: list

    agent_results: dict

    requires_approval: bool

    approved: bool

    final_response: str

    execution_plan: str

    current_agent_index: int