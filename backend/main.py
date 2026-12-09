from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import uuid4

from graph.workflow import workpilot_graph


app = FastAPI(
    title="WorkPilot AI",
    description="Multi-Agent Business Automation Platform",
    version="1.0.0"
)


class TaskRequest(BaseModel):
    user_request: str


@app.get("/")
def home():
    return {
        "message": "WorkPilot AI API is running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.post("/run")
async def run_task(request: TaskRequest):
    try:
        config = {
            "configurable": {
                "thread_id": str(uuid4())
            }
        }

        result = await workpilot_graph.ainvoke(
            {
                "user_request": request.user_request,
                "task_plan": [],
                "agent_results": {},
                "current_agent_index": 0,
                "requires_approval": False,
                "approved": False,
                "final_response": ""
            },
            config=config
        )

        return {
            "status": "success",
            "selected_agents": result.get("task_plan", []),
            "results": result.get("agent_results", {}),
            "final_response": result.get("final_response", "")
        }

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )
