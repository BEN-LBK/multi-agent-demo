#!/usr/bin/env python3
"""
多 Agent 协作长时间运行 Demo

主程序入口，协调 Planner、Worker、Reviewer 三个 Agent
"""

import sys
import time
from pathlib import Path

from state import StateManager, TaskStatus
from planner import PlannerAgent
from worker import WorkerAgent
from reviewer import ReviewerAgent
from logger import get_logger


class MultiAgentOrchestrator:
    """多 Agent 协调器"""
    
    def __init__(self):
        # 初始化组件
        self.state = StateManager()
        self.logger = get_logger()
        
        # 初始化三个 Agent
        self.planner = PlannerAgent(self.state)
        self.worker = WorkerAgent(self.state)
        self.reviewer = ReviewerAgent(self.state)
    
    def run(self, requirement: str):
        """
        运行多 Agent 协作流程
        
        Args:
            requirement: 需求描述
        """
        self.logger.info("=" * 60)
        self.logger.info("🚀 多 Agent 协作系统启动")
        self.logger.info("=" * 60)
        self.logger.info(f"需求: {requirement}")
        self.logger.separator()
        
        # 阶段 1: 规划任务
        self.logger.info("📋 阶段 1: 任务规划 (Planner Agent)")
        self.logger.separator()
        tasks = self.planner.plan(requirement)
        time.sleep(0.5)
        
        # 阶段 2: 执行任务
        self.logger.separator()
        self.logger.info("🔄 阶段 2: 任务执行 (Worker Agent)")
        self.logger.separator()
        
        for task in tasks:
            # Worker 执行
            success = self.worker.execute(task)
            time.sleep(0.3)
            
            # Reviewer 审查
            if success:
                self.logger.separator()
                self.logger.info("🔍 阶段 2.1: 任务审查 (Reviewer Agent)")
                self.logger.separator()
                passed = self.reviewer.review(task)
                time.sleep(0.3)
                
                if not passed:
                    self.logger.warning(f"任务 #{task.id} 审查未通过，已尝试修复")
            
            self.logger.separator()
            time.sleep(0.2)
        
        # 阶段 3: 总结
        self.logger.info("📊 阶段 3: 执行总结")
        self.logger.separator()
        self._print_summary()
        
        self.logger.separator()
        self.logger.info("✅ 多 Agent 协作完成！")
    
    def _print_summary(self):
        """打印执行总结"""
        summary = self.state.summary()
        
        self.logger.info(f"总任务数: {summary['total']}")
        self.logger.info(f"已完成: {summary['completed']}")
        self.logger.info(f"失败: {summary['failed']}")
        self.logger.info(f"待执行: {summary['pending']}")
        self.logger.separator()
        
        # 显示每个任务的详情
        self.logger.info("任务详情:")
        for task in self.state.tasks:
            status_icon = {
                TaskStatus.COMPLETED.value: "✅",
                TaskStatus.FAILED.value: "❌",
                TaskStatus.RUNNING.value: "🔄",
                TaskStatus.PENDING.value: "⏳"
            }.get(task.status, "❓")
            
            self.logger.info(f"  {status_icon} #{task.id} {task.name} - {task.status}")
            
            if task.issues:
                for issue in task.issues:
                    self.logger.info(f"      ⚠️ {issue}")
            
            if task.fixes:
                for fix in task.fixes:
                    self.logger.info(f"      🔧 {fix}")


def main():
    """主函数"""
    # 默认需求
    requirement = "创建一个简单的 Python 项目，包含 README.md、main.py 和 requirements.txt"
    
    # 从命令行参数获取需求
    if len(sys.argv) > 1:
        requirement = " ".join(sys.argv[1:])
    
    # 创建协调器并运行
    orchestrator = MultiAgentOrchestrator()
    
    try:
        orchestrator.run(requirement)
    except KeyboardInterrupt:
        print("\n\n⚠️ 用户中断执行")
        print("状态已保存，可以恢复执行")
        sys.exit(0)
    except Exception as e:
        print(f"\n\n❌ 发生错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()
