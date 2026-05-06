# 多AI-Agent管理系统

一个功能完整的多AI-Agent管理系统，包含前后端分离架构，支持Agent管理、任务分配和实时监控。

## 功能特性

- **Agent管理**: 创建、删除Agent，支持多种角色（客服、数据分析、代码生成等）
- **任务管理**: 创建任务、分配Agent、标记完成、删除任务
- **实时监控**: 自动刷新统计信息，实时查看Agent状态
- **响应式界面**: 适配桌面和移动端

## 技术栈

- **后端**: FastAPI + Python
- **前端**: HTML + CSS + JavaScript (原生)
- **API**: RESTful API

## 安装与运行

### 1. 安装依赖

```bash
pip install -r requirements.txt
```

### 2. 启动后端服务

```bash
cd backend
python main.py
```

服务将在 `http://localhost:8000` 启动

### 3. 访问前端

打开浏览器访问 `http://localhost:8000`

## API文档

启动服务后访问 `http://localhost:8000/docs` 查看完整的API文档

## API接口

### Agent相关
- `GET /api/agents` - 获取所有Agent
- `POST /api/agents` - 创建Agent
- `GET /api/agents/{id}` - 获取Agent详情
- `DELETE /api/agents/{id}` - 删除Agent

### 任务相关
- `GET /api/tasks` - 获取所有任务
- `POST /api/tasks` - 创建任务
- `GET /api/tasks/{id}` - 获取任务详情
- `POST /api/tasks/{id}/complete` - 完成任务
- `DELETE /api/tasks/{id}` - 删除任务

### 统计
- `GET /api/stats` - 获取系统统计信息

## 项目结构

```
ai-agent/
├── backend/
│   ├── main.py           # FastAPI主服务
│   ├── agent_manager.py  # Agent管理逻辑
│   ├── task_manager.py   # 任务管理逻辑
│   └── models.py         # 数据模型
├── frontend/
│   ├── index.html        # 前端页面
│   ├── style.css         # 样式文件
│   └── app.js            # 前端逻辑
├── requirements.txt      # Python依赖
└── README.md            # 项目说明
```
