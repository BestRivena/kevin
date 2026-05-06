const API_BASE = 'http://localhost:8000/api';

async function fetchAgents() {
    try {
        const response = await fetch(`${API_BASE}/agents`);
        const data = await response.json();
        renderAgents(data.data);
        updateAgentSelect(data.data);
    } catch (error) {
        console.error('获取Agent列表失败:', error);
    }
}

async function fetchTasks() {
    try {
        const response = await fetch(`${API_BASE}/tasks`);
        const data = await response.json();
        renderTasks(data.data);
    } catch (error) {
        console.error('获取任务列表失败:', error);
    }
}

async function fetchStats() {
    try {
        const response = await fetch(`${API_BASE}/stats`);
        const data = await response.json();
        renderStats(data.data);
    } catch (error) {
        console.error('获取统计信息失败:', error);
    }
}

function renderAgents(agents) {
    const container = document.getElementById('agentList');
    if (agents.length === 0) {
        container.innerHTML = '<p class="empty-state">暂无Agent，请点击右上角添加</p>';
        return;
    }

    container.innerHTML = agents.map(agent => `
        <div class="agent-item">
            <div class="agent-info">
                <h4>${agent.name}</h4>
                <p>角色: ${agent.role} | 完成任务: ${agent.tasks_completed}</p>
                <span class="status-badge status-${agent.status}">${getStatusText(agent.status)}</span>
            </div>
            <button class="btn btn-danger btn-sm" onclick="deleteAgent('${agent.id}')">删除</button>
        </div>
    `).join('');
}

function renderTasks(tasks) {
    const container = document.getElementById('taskList');
    if (tasks.length === 0) {
        container.innerHTML = '<p class="empty-state">暂无任务，请点击右上角创建</p>';
        return;
    }

    container.innerHTML = tasks.map(task => `
        <div class="task-item">
            <div class="task-info">
                <h4>${task.title}</h4>
                <p>优先级: <span class="priority-${task.priority}">${getPriorityText(task.priority)}</span> | 分配给: ${task.assigned_agent_name || '未分配'}</p>
                <span class="status-badge status-${task.status === 'completed' ? 'idle' : 'busy'}">${task.status === 'completed' ? '已完成' : '进行中'}</span>
            </div>
            <div class="task-actions">
                ${task.status !== 'completed' ? `<button class="btn btn-success btn-sm" onclick="completeTask('${task.id}')">完成</button>` : ''}
                <button class="btn btn-danger btn-sm" onclick="deleteTask('${task.id}')">删除</button>
            </div>
        </div>
    `).join('');
}

function renderStats(stats) {
    document.getElementById('totalAgents').textContent = stats.total_agents || 0;
    document.getElementById('idleAgents').textContent = stats.idle_agents || 0;
    document.getElementById('busyAgents').textContent = stats.busy_agents || 0;
    document.getElementById('totalTasks').textContent = stats.total_tasks || 0;
    document.getElementById('completedTasks').textContent = stats.completed_tasks || 0;
}

function updateAgentSelect(agents) {
    const select = document.getElementById('taskAgent');
    select.innerHTML = '<option value="">自动分配</option>' +
        agents.filter(a => a.status === 'idle').map(agent =>
            `<option value="${agent.id}">${agent.name} (${agent.role})</option>`
        ).join('');
}

function getStatusText(status) {
    const map = { 'idle': '空闲', 'busy': '忙碌', 'offline': '离线' };
    return map[status] || status;
}

function getPriorityText(priority) {
    const map = { 'low': '低', 'medium': '中', 'high': '高' };
    return map[priority] || priority;
}

function showAddAgentModal() {
    document.getElementById('addAgentModal').classList.add('active');
}

function showAddTaskModal() {
    fetchAgents();
    document.getElementById('addTaskModal').classList.add('active');
}

function closeModal(modalId) {
    document.getElementById(modalId).classList.remove('active');
}

async function deleteAgent(agentId) {
    if (!confirm('确定要删除这个Agent吗？')) return;
    try {
        await fetch(`${API_BASE}/agents/${agentId}`, { method: 'DELETE' });
        refreshAll();
    } catch (error) {
        alert('删除失败');
    }
}

async function deleteTask(taskId) {
    if (!confirm('确定要删除这个任务吗？')) return;
    try {
        await fetch(`${API_BASE}/tasks/${taskId}`, { method: 'DELETE' });
        refreshAll();
    } catch (error) {
        alert('删除失败');
    }
}

async function completeTask(taskId) {
    try {
        await fetch(`${API_BASE}/tasks/${taskId}/complete`, { method: 'POST' });
        refreshAll();
    } catch (error) {
        alert('完成任务失败');
    }
}

async function refreshAll() {
    await Promise.all([fetchAgents(), fetchTasks(), fetchStats()]);
}

document.getElementById('addAgentForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        name: document.getElementById('agentName').value,
        role: document.getElementById('agentRole').value,
        description: document.getElementById('agentDesc').value
    };

    try {
        await fetch(`${API_BASE}/agents`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        document.getElementById('addAgentForm').reset();
        closeModal('addAgentModal');
        refreshAll();
    } catch (error) {
        alert('创建Agent失败');
    }
});

document.getElementById('addTaskForm').addEventListener('submit', async (e) => {
    e.preventDefault();
    const data = {
        title: document.getElementById('taskTitle').value,
        description: document.getElementById('taskDesc').value,
        priority: document.getElementById('taskPriority').value,
        assigned_agent_id: document.getElementById('taskAgent').value || null
    };

    try {
        await fetch(`${API_BASE}/tasks`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });
        document.getElementById('addTaskForm').reset();
        closeModal('addTaskModal');
        refreshAll();
    } catch (error) {
        alert('创建任务失败');
    }
});

refreshAll();
setInterval(refreshAll, 5000);
