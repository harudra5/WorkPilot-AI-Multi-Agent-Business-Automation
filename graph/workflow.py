
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import MemorySaver

from graph.state import WorkPilotState
from graph.supervisor import supervisor
from graph.planner import planner
from graph.router import route_agent, advance_agent
from graph.approval import approval_node

from graph.nodes.sales_agent import sales_agent
from graph.nodes.finance_agent import finance_agent
from graph.nodes.customer_agent import customer_agent
from graph.nodes.email_agent import email_agent
from graph.nodes.report_agent import report_agent
from graph.nodes.response_agent import response_agent


builder = StateGraph(WorkPilotState)

builder.add_node("supervisor", supervisor)
builder.add_node("planner", planner)

builder.add_node("sales", sales_agent)
builder.add_node("finance", finance_agent)
builder.add_node("customer", customer_agent)
builder.add_node("email", email_agent)
builder.add_node("report", report_agent)

builder.add_node("advance", advance_agent)
builder.add_node("approval", approval_node)
builder.add_node("response", response_agent)


builder.add_edge(START, "supervisor")
builder.add_edge("supervisor", "planner")

routes = {
    "sales": "sales",
    "finance": "finance",
    "customer": "customer",
    "email": "email",
    "report": "report",
    "approval": "approval",
    "response": "response"
}

builder.add_conditional_edges("planner", route_agent, routes)

for agent in ["sales", "finance", "customer", "email", "report"]:
    builder.add_edge(agent, "advance")

builder.add_conditional_edges("advance", route_agent, routes)

builder.add_edge("approval", "response")
builder.add_edge("response", END)

memory = MemorySaver()
workpilot_graph = builder.compile(checkpointer=memory)
