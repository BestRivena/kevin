"""
多AI-Agent管理系统 - FastAPI后端服务
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os
from models import AgentCreate, TaskCreate, SystemStats
from agent_manager import AgentManager
from task_manager import TaskManager

app = FastAPI(title="多AI-Agent管理系统", version="1.0.0")

# CORS配置
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化管理器
agent_manager = AgentManager()
task_manager = TaskManager()

# 静态文件服务
frontend_path = os.path.join(os.path.dirname(__file__), "..", "frontend")
if os.path.exists(frontend_path):
    app.mount("/static", StaticFiles(directory=frontend_path), name="static")


@app.get("/")
async def root():
    index_path = os.path.join(frontend_path, "index.html")
    if os.path.exists(index_path):
        return FileResponse(index_path)
    return {"message": "多AI-Agent管理系统 API"}


# ========== Agent API ==========

@app.post("/api/agents")
async def create_agent(agent: AgentCreate):
    new_agent = agent_manager.add_agent(agent.name, agent.role, agent.description)
    return {"message": "Agent创建成功", "data": new_agent.to_dict()}


@app.get("/api/agents")
async def list_agents():
    return {"data": agent_manager.get_all_agents()}


@app.get("/api/agents/{agent_id}")
async def get_agent(agent_id: str):
    agent = agent_manager.get_agent(agent_id)
    if not agent:
        raise HTTPException(status_code=404, detail="Agent不存在")
    return {"data": agent.to_dict()}


@app.delete("/api/agents/{agent_id}")
async def delete_agent(agent_id: str):
    if not agent_manager.remove_agent(agent_id):
        raise HTTPException(status_code=404, detail="Agent不存在")
    return {"message": "Agent删除成功"}


# ========== Task API ==========

@app.post("/api/tasks")
async def create_task(task: TaskCreate):
    assigned_agent = None
    assigned_agent_name = None

    if task.assigned_agent_id:
        assigned_agent = agent_manager.get_agent(task.assigned_agent_id)
        if not assigned_agent:
            raise HTTPException(status_code=404, detail="指定的Agent不存在")
        assigned_agent_name = assigned_agent.name
        assigned_agent.execute_task("pending", task.title)
    else:
        available = agent_manager.get_available_agent()
        if available:
            assigned_agent = available
            assigned_agent_name = available.name
            assigned_agent.execute_task("pending", task.title)

    new_task = task_manager.create_task(
        task.title,
        task.description or "",
        task.priority,
        assigned_agent.id if assigned_agent else None,
        assigned_agent_name
    )

    return {"message": "任务创建成功", "data": new_task.to_dict()}


@app.get("/api/tasks")
async def list_tasks():
    return {"data": task_manager.get_all_tasks()}


@app.get("/api/tasks/{task_id}")
async def get_task(task_id: str):
    task = task_manager.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")
    return {"data": task.to_dict()}


@app.post("/api/tasks/{task_id}/complete")
async def complete_task(task_id: str):
    task = task_manager.get_task(task_id)
    if not task:
        raise HTTPException(status_code=404, detail="任务不存在")

    task_manager.complete_task(task_id)

    if task.assigned_agent_id:
        agent = agent_manager.get_agent(task.assigned_agent_id)
        if agent:
            agent.complete_task()

    return {"message": "任务完成"}


@app.delete("/api/tasks/{task_id}")
async def delete_task(task_id: str):
    if not task_manager.delete_task(task_id):
        raise HTTPException(status_code=404, detail="任务不存在")
    return {"message": "任务删除成功"}


# ========== Stats API ==========

@app.get("/api/stats")
async def get_stats():
    agent_stats = agent_manager.get_stats()
    task_stats = task_manager.get_stats()
    return {
        "data": {
            **agent_stats,
            **task_stats
        }
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
