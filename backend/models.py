"""
多AI-Agent管理系统 - 数据模型
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime
from enum import Enum


class AgentStatus(str, Enum):
    IDLE = "idle"
    BUSY = "busy"
    OFFLINE = "offline"


class AgentRole(str, Enum):
    CUSTOMER_SERVICE = "客服"
    DATA_ANALYSIS = "数据分析"
    CODE_GENERATION = "代码生成"
    CONTENT_CREATION = "内容创作"
    TRANSLATION = "翻译"


class AgentCreate(BaseModel):
    name: str
    role: AgentRole
    description: Optional[str] = ""


class AgentResponse(BaseModel):
    id: str
    name: str
    role: str
    description: str
    status: AgentStatus
    tasks_completed: int
    created_at: str


class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = ""
    priority: str = "medium"
    assigned_agent_id: Optional[str] = None


class TaskResponse(BaseModel):
    id: str
    title: str
    description: str
    priority: str
    status: str
    assigned_agent_id: Optional[str]
    assigned_agent_name: Optional[str]
    created_at: str
    completed_at: Optional[str]


class SystemStats(BaseModel):
    total_agents: int
    idle_agents: int
    busy_agents: int
    offline_agents: int
    total_tasks: int
    pending_tasks: int
    completed_tasks: int
