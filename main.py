"""
多AI-Agent管理系统 - 简单版
"""

class Agent:
    def __init__(self, name, role):
        self.name = name
        self.role = role
        self.status = "idle"
        self.tasks_completed = 0

    def execute_task(self, task):
        self.status = "busy"
        print(f"[{self.name}] ({self.role}) 正在执行任务: {task}")
        self.status = "idle"
        self.tasks_completed += 1
        return f"任务完成: {task}"

    def get_status(self):
        return {
            "name": self.name,
            "role": self.role,
            "status": self.status,
            "tasks_completed": self.tasks_completed
        }

    def __str__(self):
        return f"Agent({self.name}, {self.role}, {self.status})"


class AgentManager:
    def __init__(self):
        self.agents = []

    def add_agent(self, name, role):
        agent = Agent(name, role)
        self.agents.append(agent)
        print(f"已添加Agent: {name} ({role})")
        return agent

    def remove_agent(self, name):
        self.agents = [a for a in self.agents if a.name != name]
        print(f"已移除Agent: {name}")

    def get_available_agent(self):
        for agent in self.agents:
            if agent.status == "idle":
                return agent
        return None

    def assign_task(self, task, agent_name=None):
        if agent_name:
            agent = next((a for a in self.agents if a.name == agent_name), None)
            if agent:
                return agent.execute_task(task)
            else:
                return f"未找到Agent: {agent_name}"
        else:
            agent = self.get_available_agent()
            if agent:
                return agent.execute_task(task)
            else:
                return "所有Agent都在忙"

    def list_agents(self):
        print("\n=== Agent列表 ===")
        for agent in self.agents:
            status = agent.get_status()
            print(f"  {status['name']} | {status['role']} | {status['status']} | 完成任务: {status['tasks_completed']}")
        print("==================\n")

    def get_stats(self):
        total = len(self.agents)
        idle = sum(1 for a in self.agents if a.status == "idle")
        busy = total - idle
        total_tasks = sum(a.tasks_completed for a in self.agents)
        return {
            "total_agents": total,
            "idle_agents": idle,
            "busy_agents": busy,
            "total_tasks_completed": total_tasks
        }


def main():
    manager = AgentManager()

    manager.add_agent("助手A", "客服")
    manager.add_agent("助手B", "数据分析")
    manager.add_agent("助手C", "代码生成")

    manager.list_agents()

    manager.assign_task("回答用户问题")
    manager.assign_task("分析销售数据", "助手B")
    manager.assign_task("生成Python代码", "助手C")

    manager.list_agents()

    stats = manager.get_stats()
    print(f"\n统计信息:")
    print(f"  总Agent数: {stats['total_agents']}")
    print(f"  空闲: {stats['idle_agents']}")
    print(f"  忙碌: {stats['busy_agents']}")
    print(f"  总完成任务数: {stats['total_tasks_completed']}")


if __name__ == "__main__":
    main()
