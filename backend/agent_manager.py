"""
多AI-Agent管理系统 - Agent核心逻辑
"""
from datetime import datetime
import uuid
from models import AgentStatus, AgentRole


class Agent:
    def __init__(self, name: str, role: AgentRole, description: str = ""):
        self.id = str(uuid.uuid4())[:8]
        self.name = name
        self.role = role.value if isinstance(role, AgentRole) else role
        self.description = description
        self.status = AgentStatus.IDLE
        self.tasks_completed = 0
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.current_task = None

    def execute_task(self, task_id: str, task_title: str):
        self.status = AgentStatus.BUSY
        self.current_task = task_id
        return f"Agent {self.name} 开始执行任务: {task_title}"

    def complete_task(self):
        self.status = AgentStatus.IDLE
        self.tasks_completed += 1
        self.current_task = None

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "role": self.role,
            "description": self.description,
            "status": self.status.value if isinstance(self.status, AgentStatus) else self.status,
            "tasks_completed": self.tasks_completed,
            "created_at": self.created_at
        }


class AgentManager:
    def __init__(self):
        self.agents = {}

    def add_agent(self, name: str, role: AgentRole, description: str = "") -> Agent:
        agent = Agent(name, role, description)
        self.agents[agent.id] = agent
        return agent

    def remove_agent(self, agent_id: str) -> bool:
        if agent_id in self.agents:
            del self.agents[agent_id]
            return True
        return False

    def get_agent(self, agent_id: str) -> Agent:
        return self.agents.get(agent_id)

    def get_all_agents(self) -> list:
        return [agent.to_dict() for agent in self.agents.values()]

    def get_available_agent(self) -> Agent:
        for agent in self.agents.values():
            if agent.status == AgentStatus.IDLE:
                return agent
        return None

    def get_stats(self) -> dict:
        total = len(self.agents)
        idle = sum(1 for a in self.agents.values() if a.status == AgentStatus.IDLE)
        busy = sum(1 for a in self.agents.values() if a.status == AgentStatus.BUSY)
        offline = sum(1 for a in self.agents.values() if a.status == AgentStatus.OFFLINE)
        return {
            "total_agents": total,
            "idle_agents": idle,
            "busy_agents": busy,
            "offline_agents": offline
        }
