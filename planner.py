"""
Planner Agent
负责根据需求生成任务列表
"""

from typing import List
from state import StateManager, Task
from logger import get_logger


class PlannerAgent:
    """规划 Agent"""
    
    def __init__(self, state_manager: StateManager):
        self.state = state_manager
        self.logger = get_logger()
    
    def plan(self, requirement: str) -> List[Task]:
        """
        根据需求生成任务列表
        
        Args:
            requirement: 需求描述
            
        Returns:
            生成的任务列表
        """
        self.logger.agent("Planner", f"收到需求：{requirement}")
        self.logger.separator()
        
        # 模拟任务规划（实际应用中可以调用 LLM）
        tasks = self._generate_tasks(requirement)
        
        # 添加到状态管理
        for task_name, task_desc in tasks:
            task = self.state.add_task(task_name, task_desc)
            self.logger.task(f"#{task.id} {task_name}")
        
        self.logger.separator()
        self.logger.info(f"📋 共生成 {len(tasks)} 个任务")
        
        return self.state.tasks
    
    def _generate_tasks(self, requirement: str) -> List[tuple]:
        """
        根据需求生成具体任务
        这里是模拟实现，实际可以使用 LLM
        """
        # 针对创建 Python 项目的需求
        if "python" in requirement.lower() or "项目" in requirement:
            return [
                ("创建项目目录", "创建 output/project 目录"),
                ("创建 README.md", "创建项目说明文档，包含项目名称、描述、使用方法"),
                ("创建 main.py", "创建主程序文件，实现 Hello World 功能"),
                ("创建 requirements.txt", "创建依赖文件"),
                ("运行测试", "执行 python main.py 验证程序运行")
            ]
        
        # 默认任务
        return [
            ("分析需求", f"分析需求：{requirement}"),
            ("制定计划", "制定实施计划"),
            ("执行任务", "执行具体任务"),
            ("验证结果", "验证任务完成情况")
        ]
