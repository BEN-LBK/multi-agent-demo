"""
Worker Agent
负责执行具体任务
"""

import os
import subprocess
from pathlib import Path
from typing import Optional
from state import StateManager, Task, TaskStatus
from logger import get_logger


class WorkerAgent:
    """执行 Agent"""
    
    def __init__(self, state_manager: StateManager, output_dir: str = "output"):
        self.state = state_manager
        self.output_dir = Path(output_dir)
        self.logger = get_logger()
        
        # 确保输出目录存在
        self.output_dir.mkdir(exist_ok=True)
    
    def execute(self, task: Task) -> bool:
        """
        执行任务
        
        Args:
            task: 要执行的任务
            
        Returns:
            是否成功
        """
        self.logger.agent("Worker", f"开始执行任务 #{task.id}: {task.name}")
        self.logger.start(f"{task.name} - {task.description}")
        
        # 更新任务状态为运行中
        self.state.update_task(task.id, status=TaskStatus.RUNNING.value)
        
        try:
            # 执行任务
            success, result = self._do_task(task)
            
            if success:
                self.state.update_task(task.id, 
                                     status=TaskStatus.COMPLETED.value,
                                     result=result)
                self.logger.complete(f"{task.name} 执行成功")
                return True
            else:
                self.state.update_task(task.id,
                                     status=TaskStatus.FAILED.value,
                                     result=result,
                                     issue=result)
                self.logger.error(f"{task.name} 执行失败: {result}")
                return False
                
        except Exception as e:
            error_msg = str(e)
            self.state.update_task(task.id,
                                 status=TaskStatus.FAILED.value,
                                 result=error_msg,
                                 issue=error_msg)
            self.logger.error(f"{task.name} 执行异常: {error_msg}")
            return False
    
    def _do_task(self, task: Task) -> tuple:
        """
        执行具体任务（模拟实现）
        
        Returns:
            (success, result)
        """
        task_name = task.name.lower()
        
        # 任务 1: 创建项目目录
        if "目录" in task_name or "directory" in task_name:
            return self._create_directory()
        
        # 任务 2: 创建 README.md
        elif "readme" in task_name:
            return self._create_readme()
        
        # 任务 3: 创建 main.py
        elif "main.py" in task_name or "主程序" in task_name:
            return self._create_main_py()
        
        # 任务 4: 创建 requirements.txt
        elif "requirements" in task_name:
            return self._create_requirements()
        
        # 任务 5: 运行测试
        elif "测试" in task_name or "test" in task_name:
            return self._run_test()
        
        # 默认任务
        else:
            return True, f"任务 {task.name} 完成（模拟）"
    
    def _create_directory(self) -> tuple:
        """创建项目目录"""
        project_dir = self.output_dir / "project"
        project_dir.mkdir(exist_ok=True)
        return True, f"创建目录成功: {project_dir}"
    
    def _create_readme(self) -> tuple:
        """创建 README.md"""
        readme_path = self.output_dir / "project" / "README.md"
        content = """# Python Demo Project

## 项目描述
这是一个由多 Agent 协作系统自动生成的 Python 示例项目。

## 使用方法
```bash
python main.py
```

## 依赖
- Python 3.7+

## 作者
Multi-Agent System
"""
        readme_path.write_text(content, encoding='utf-8')
        return True, f"创建 README.md 成功"
    
    def _create_main_py(self) -> tuple:
        """创建 main.py"""
        main_path = self.output_dir / "project" / "main.py"
        content = '''#!/usr/bin/env python3
"""
主程序
"""

def main():
    """主函数"""
    print("Hello, World!")
    print("这是由多 Agent 协作系统生成的示例程序")
    print("项目运行成功！✅")


if __name__ == "__main__":
    main()
'''
        main_path.write_text(content, encoding='utf-8')
        return True, f"创建 main.py 成功"
    
    def _create_requirements(self) -> tuple:
        """创建 requirements.txt"""
        req_path = self.output_dir / "project" / "requirements.txt"
        content = """# 项目依赖
# 无外部依赖
"""
        req_path.write_text(content, encoding='utf-8')
        return True, f"创建 requirements.txt 成功"
    
    def _run_test(self) -> tuple:
        """运行测试"""
        main_path = self.output_dir / "project" / "main.py"
        
        if not main_path.exists():
            return False, "main.py 不存在"
        
        try:
            result = subprocess.run(
                ["python3", str(main_path)],
                capture_output=True,
                text=True,
                timeout=10
            )
            
            if result.returncode == 0:
                output = result.stdout.strip()
                return True, f"测试运行成功\\n输出:\\n{output}"
            else:
                return False, f"测试运行失败:\\n{result.stderr}"
                
        except subprocess.TimeoutExpired:
            return False, "测试运行超时"
        except Exception as e:
            return False, f"测试运行异常: {str(e)}"
