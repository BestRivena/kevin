# 多AI-Agent管理系统

一个简单的多AI-Agent管理系统，支持Agent的创建、任务分配和状态管理。

## 功能

- 创建和管理多个AI Agent
- 为Agent分配任务
- 查看Agent状态
- 统计任务完成情况

## 使用方法

```bash
python main.py
```

## 示例

```python
from main import AgentManager

manager = AgentManager()
manager.add_agent("助手A", "客服")
manager.add_agent("助手B", "数据分析")

manager.assign_task("回答用户问题")
manager.list_agents()
```
