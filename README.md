# WorkPilot AI – Multi-Agent Business Automation Platform
An Agentic AI-powered multi-agent business automation platform built using LangGraph, FastAPI, MCP, and Streamlit

## Overview

WorkPilot AI is an Agentic AI-powered business automation platform designed to automate business operations through multiple specialized AI agents.

The platform uses a supervisor-based multi-agent architecture to understand user requests, create execution plans, delegate tasks to appropriate agents, and generate meaningful business insights.

It combines LangGraph, MCP, FastAPI, and Streamlit to create an intelligent business automation system with controlled task execution and Human-in-the-Loop approval.

## Key Features

- **Multi-Agent Architecture:** Multiple specialized AI agents collaborate to handle business operations.
- **Supervisor Agent:** Understands user requests, plans tasks, and routes them to appropriate agents.
- **Planner Agent:** Breaks complex requests into structured execution steps.
- **Sales Agent:** Retrieves and analyzes sales information.
- **Finance Agent:** Handles financial data and analysis.
- **Customer Agent:** Supports customer-related operations.
- **Email Agent:** Assists with email-related workflows.
- **Report Agent:** Generates business reports and insights.
- **MCP Integration:** Connects AI agents with external tools and services through Model Context Protocol.
- **Human-in-the-Loop (HITL):** Requests human approval before executing sensitive operations.
- **Memory Management:** Maintains workflow state and execution context.
- **Interactive Dashboard:** Displays business KPIs, analytics, and visualizations.

## Architecture

                 User Request
                      |
                      v
              Streamlit Frontend
                      |
                      v
                FastAPI Backend
                      |
                      v
              LangGraph Workflow
                      |
                      v
               Supervisor Agent
                      |
                      v
                Planner Agent
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Sales       Finance     Customer
       Agent        Agent       Agent
          |           |           |
          +-----------+-----------+
                      |
              Email / Report Agents
                      |
                      v
                 MCP Client
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       Sales MCP  Finance MCP  Other MCP
       Server      Server      Services
                      |
                      v
               Database / Tools
                      |
                      v
             Human Approval (HITL)
                      |
                      v
               Final Response

## Technology Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend | Streamlit |
| Backend | FastAPI |
| Agent Orchestration | LangGraph |
| LLM Framework | LangChain |
| Agent Communication | Model Context Protocol (MCP) |
| Database | SQLite |
| Visualization | Plotly |
| AI Models | LLM-based agents |

## Project Structure

WorkPilot-AI-Multi-Agent-Business-Automation/
│
├── backend/
│
├── database/
│
├── graph/
│
├── mcp_client/
│
├── mcp_servers/
│
├── frontend/
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md

##  Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/WorkPilot-AI-Multi-Agent-Business-Automation.git
```

### 2. Navigate to the project directory

```bash
cd WorkPilot-AI-Multi-Agent-Business-Automation
```

### 3. Create a virtual environment

```bash
python -m venv myvenv
```

### 4. Activate the environment

Windows:

```bash
myvenv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure environment variables

Create a `.env` file using `.env.example` and add your required API credentials.

### 7. Run the application

Start the FastAPI backend using the actual backend entry-point module:

```bash
uvicorn backend.main:app --reload
```

Start the Streamlit frontend using your actual frontend entry-point file:

```bash
streamlit run frontend/app.py
```

*Adjust the commands if your actual entry-point filenames or module paths differ.*

## Example Use Cases

- Analyze business sales performance.
- Retrieve financial summaries.
- Process customer-related requests.
- Automate email workflows.
- Generate business reports.
- Coordinate multiple agents to complete complex business tasks.

## Human-in-the-Loop

WorkPilot AI incorporates Human-in-the-Loop approval to ensure that selected operations require human authorization before execution.

This provides better control, transparency, and reliability in automated business workflows.

## Project Purpose

This project demonstrates the practical implementation of Agentic AI, multi-agent collaboration, workflow orchestration, MCP-based tool integration, and business process automation.
<img width="959" height="353" alt="image" src="https://github.com/user-attachments/assets/ed6d7f9d-5fdd-4e89-acd0-160d2e90d5cc" />
<img width="959" height="352" alt="image" src="https://github.com/user-attachments/assets/8df13069-0d7f-450a-bf2a-7ad1af908e5d" />
<img width="956" height="352" alt="image" src="https://github.com/user-attachments/assets/f16f49f3-0389-4cdb-9c11-2d1a9d6d6f37" />
<img width="932" height="353" alt="image" src="https://github.com/user-attachments/assets/3a39704a-3f3e-4be2-88f2-1fa59776e9d0" />


**Built with Python, LangGraph, FastAPI, MCP, and Streamlit.**


⭐ If you find this project interesting, feel free to explore the repository and share your feedback.
