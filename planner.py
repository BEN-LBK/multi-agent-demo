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
        """
        self.logger.agent("Planner", f"收到需求：{requirement}")
        self.logger.separator()
        
        # 根据需求类型生成任务
        tasks = self._generate_tasks(requirement)
        
        # 添加到状态管理
        for task_name, task_desc in tasks:
            task = self.state.add_task(task_name, task_desc)
            self.logger.task(f"#{task.id} {task_name}")
        
        self.logger.separator()
        self.logger.info(f"📋 共生成 {len(tasks)} 个任务")
        
        return self.state.tasks
    
    def _generate_tasks(self, requirement: str) -> List[tuple]:
        """根据需求生成具体任务"""
        req_lower = requirement.lower()
        
        # 猫咪网站任务
        if "猫" in requirement or "cat" in req_lower or "网站" in requirement:
            return [
                ("创建项目目录", "创建 output/cat-website 目录结构"),
                ("创建 index.html", "创建网站主页面，包含导航、搜索、卡片展示区域"),
                ("创建 style.css", "创建样式文件，实现美观的 UI 和动画效果"),
                ("创建 data.js", "创建猫咪数据文件，包含 12 种猫咪的详细信息"),
                ("创建 app.js", "创建交互逻辑，实现搜索、收藏、评论功能"),
                ("添加用户登录", "实现用户登录和注册功能"),
                ("添加收藏功能", "实现猫咪收藏和本地存储"),
                ("添加社区功能", "实现评论和留言功能"),
                ("测试运行", "在浏览器中打开网站进行测试")
            ]
        
        # Python 项目任务
        if "python" in req_lower or "项目" in requirement:
            return [
                ("创建项目目录", "创建 output/project 目录"),
                ("创建 README.md", "创建项目说明文档"),
                ("创建 main.py", "创建主程序文件"),
                ("创建 requirements.txt", "创建依赖文件"),
                ("运行测试", "执行 python main.py 验证")
            ]
        
        # 默认任务
        return [
            ("分析需求", f"分析需求：{requirement}"),
            ("执行任务", "执行具体任务"),
            ("验证结果", "验证任务完成情况")
        ]
