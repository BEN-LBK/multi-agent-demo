"""
状态管理
负责任务状态的持久化和恢复
"""

import json
from pathlib import Path
from typing import List, Dict, Any
from dataclasses import dataclass, asdict
from enum import Enum


class TaskStatus(Enum):
    """任务状态"""
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"


@dataclass
class Task:
    """任务数据结构"""
    id: int
    name: str
    description: str
    status: str
    result: str = ""
    issues: List[str] = None
    fixes: List[str] = None
    
    def __post_init__(self):
        if self.issues is None:
            self.issues = []
        if self.fixes is None:
            self.fixes = []


class StateManager:
    """状态管理器"""
    
    def __init__(self, state_file: str = "tasks.json"):
        self.state_file = Path(state_file)
        self.tasks: List[Task] = []
        self.load()
    
    def load(self):
        """从文件加载状态"""
        if self.state_file.exists():
            with open(self.state_file, 'r', encoding='utf-8') as f:
                data = json.load(f)
                self.tasks = [Task(**task) for task in data.get('tasks', [])]
    
    def save(self):
        """保存状态到文件"""
        data = {
            'tasks': [asdict(task) for task in self.tasks]
        }
        with open(self.state_file, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    def add_task(self, name: str, description: str) -> Task:
        """添加新任务"""
        task_id = len(self.tasks) + 1
        task = Task(
            id=task_id,
            name=name,
            description=description,
            status=TaskStatus.PENDING.value
        )
        self.tasks.append(task)
        self.save()
        return task
    
    def update_task(self, task_id: int, status: str = None, result: str = None, 
                    issue: str = None, fix: str = None):
        """更新任务状态"""
        for task in self.tasks:
            if task.id == task_id:
                if status:
                    task.status = status
                if result:
                    task.result = result
                if issue:
                    task.issues.append(issue)
                if fix:
                    task.fixes.append(fix)
                break
        self.save()
    
    def get_pending_tasks(self) -> List[Task]:
        """获取待执行的任务"""
        return [task for task in self.tasks if task.status == TaskStatus.PENDING.value]
    
    def get_running_task(self) -> Task:
        """获取正在执行的任务"""
        for task in self.tasks:
            if task.status == TaskStatus.RUNNING.value:
                return task
        return None
    
    def get_completed_tasks(self) -> List[Task]:
        """获取已完成的任务"""
        return [task for task in self.tasks if task.status == TaskStatus.COMPLETED.value]
    
    def get_failed_tasks(self) -> List[Task]:
        """获取失败的任务"""
        return [task for task in self.tasks if task.status == TaskStatus.FAILED.value]
    
    def reset(self):
        """重置所有状态"""
        self.tasks = []
        self.save()
    
    def summary(self) -> Dict[str, Any]:
        """获取摘要统计"""
        return {
            'total': len(self.tasks),
            'pending': len(self.get_pending_tasks()),
            'running': 1 if self.get_running_task() else 0,
            'completed': len(self.get_completed_tasks()),
            'failed': len(self.get_failed_tasks())
        }
