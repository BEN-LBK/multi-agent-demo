"""
Reviewer Agent
负责检查任务执行结果
"""

from pathlib import Path
from typing import Optional
from state import StateManager, Task, TaskStatus
from logger import get_logger


class ReviewerAgent:
    """审查 Agent"""
    
    def __init__(self, state_manager: StateManager, output_dir: str = "output"):
        self.state = state_manager
        self.output_dir = Path(output_dir)
        self.logger = get_logger()
    
    def review(self, task: Task) -> bool:
        """
        审查任务结果
        
        Args:
            task: 要审查的任务
            
        Returns:
            是否通过审查
        """
        self.logger.agent("Reviewer", f"审查任务 #{task.id}: {task.name}")
        
        # 检查任务状态
        if task.status != TaskStatus.COMPLETED.value:
            self.logger.warning(f"任务状态不是已完成: {task.status}")
            return False
        
        # 执行审查
        passed, issues = self._check_task(task)
        
        if passed:
            self.logger.verify(f"{task.name} 审查通过")
            return True
        else:
            # 记录问题
            for issue in issues:
                self.state.update_task(task.id, issue=issue)
                self.logger.warning(f"{task.name} - {issue}")
            
            # 尝试修复
            if self._can_fix(task, issues):
                self._fix_issues(task, issues)
                return self.review(task)  # 重新审查
            
            return False
    
    def _check_task(self, task: Task) -> tuple:
        """
        检查任务（模拟实现）
        
        Returns:
            (passed, issues)
        """
        task_name = task.name.lower()
        issues = []
        
        # 检查项目目录
        if "目录" in task_name:
            project_dir = self.output_dir / "project"
            if not project_dir.exists():
                issues.append("项目目录不存在")
        
        # 检查 README.md
        elif "readme" in task_name:
            readme_path = self.output_dir / "project" / "README.md"
            if not readme_path.exists():
                issues.append("README.md 不存在")
            else:
                content = readme_path.read_text(encoding='utf-8')
                if len(content) < 50:
                    issues.append("README.md 内容过少")
                if "项目描述" not in content:
                    issues.append("README.md 缺少项目描述")
        
        # 检查 main.py
        elif "main.py" in task_name:
            main_path = self.output_dir / "project" / "main.py"
            if not main_path.exists():
                issues.append("main.py 不存在")
            else:
                content = main_path.read_text(encoding='utf-8')
                if "def main" not in content:
                    issues.append("main.py 缺少 main 函数")
                if "print" not in content:
                    issues.append("main.py 没有输出")
        
        # 检查 requirements.txt
        elif "requirements" in task_name:
            req_path = self.output_dir / "project" / "requirements.txt"
            if not req_path.exists():
                issues.append("requirements.txt 不存在")
        
        # 检查测试
        elif "测试" in task_name:
            if "成功" not in task.result:
                issues.append("测试未成功运行")
        
        return len(issues) == 0, issues
    
    def _can_fix(self, task: Task, issues: list) -> bool:
        """判断是否可以自动修复"""
        # 简单的问题可以自动修复
        fixable_keywords = ["不存在", "过少", "缺少", "没有"]
        return any(any(kw in issue for kw in fixable_keywords) for issue in issues)
    
    def _fix_issues(self, task: Task, issues: list):
        """修复问题（模拟）"""
        self.logger.info(f"尝试修复 {len(issues)} 个问题...")
        
        # 这里应该根据具体问题进行修复
        # 模拟：标记为已修复
        for i, issue in enumerate(issues, 1):
            fix = f"自动修复 {i}: {issue}"
            self.state.update_task(task.id, fix=fix)
            self.logger.fix(fix)
        
        # 重新执行任务
        self.logger.info("重新执行任务...")
        from worker import WorkerAgent
        worker = WorkerAgent(self.state, str(self.output_dir))
        worker.execute(task)
