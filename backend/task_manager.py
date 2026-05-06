"""
多AI-Agent管理系统 - 任务管理
"""
from datetime import datetime
import uuid


class Task:
    def __init__(self, title: str, description: str, priority: str, assigned_agent_id: str = None, assigned_agent_name: str = None):
        self.id = str(uuid.uuid4())[:8]
        self.title = title
        self.description = description
        self.priority = priority
        self.status = "pending"
        self.assigned_agent_id = assigned_agent_id
        self.assigned_agent_name = assigned_agent_name
        self.created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.completed_at = None

    def complete(self):
        self.status = "completed"
        self.completed_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "description": self.description,
            "priority": self.priority,
            "status": self.status,
            "assigned_agent_id": self.assigned_agent_id,
            "assigned_agent_name": self.assigned_agent_name,
            "created_at": self.created_at,
            "completed_at": self.completed_at
        }


class TaskManager:
    def __init__(self):
        self.tasks = {}

    def create_task(self, title: str, description: str, priority: str, assigned_agent_id: str = None, assigned_agent_name: str = None) -> Task:
        task = Task(title, description, priority, assigned_agent_id, assigned_agent_name)
        self.tasks[task.id] = task
        return task

    def get_task(self, task_id: str) -> Task:
        return self.tasks.get(task_id)

    def get_all_tasks(self) -> list:
        return [task.to_dict() for task in self.tasks.values()]

    def complete_task(self, task_id: str) -> bool:
        if task_id in self.tasks:
            self.tasks[task_id].complete()
            return True
        return False

    def delete_task(self, task_id: str) -> bool:
        if task_id in self.tasks:
            del self.tasks[task_id]
            return True
        return False

    def get_stats(self) -> dict:
        total = len(self.tasks)
        pending = sum(1 for t in self.tasks.values() if t.status == "pending")
        completed = sum(1 for t in self.tasks.values() if t.status == "completed")
        return {
            "total_tasks": total,
            "pending_tasks": pending,
            "completed_tasks": completed
        }
