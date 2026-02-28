"""
日志系统
提供格式化的日志输出，同时输出到控制台和文件
"""

import logging
import os
from datetime import datetime
from pathlib import Path


class AgentLogger:
    """多 Agent 日志系统"""
    
    def __init__(self, log_dir: str = "logs"):
        self.log_dir = Path(log_dir)
        self.log_dir.mkdir(exist_ok=True)
        
        # 创建日志文件名（按日期）
        log_file = self.log_dir / f"run_{datetime.now().strftime('%Y%m%d_%H%M%S')}.log"
        
        # 配置日志
        self.logger = logging.getLogger("MultiAgent")
        self.logger.setLevel(logging.INFO)
        
        # 文件处理器
        fh = logging.FileHandler(log_file, encoding='utf-8')
        fh.setLevel(logging.INFO)
        
        # 控制台处理器
        ch = logging.StreamHandler()
        ch.setLevel(logging.INFO)
        
        # 格式化
        formatter = logging.Formatter('[%(asctime)s] %(message)s', datefmt='%Y-%m-%d %H:%M:%S')
        fh.setFormatter(formatter)
        ch.setFormatter(formatter)
        
        self.logger.addHandler(fh)
        self.logger.addHandler(ch)
    
    def info(self, message: str):
        """普通信息"""
        self.logger.info(message)
    
    def task(self, message: str):
        """任务生成"""
        self.logger.info(f"📋 任务生成：{message}")
    
    def start(self, message: str):
        """开始执行"""
        self.logger.info(f"🔄 开始执行：{message}")
    
    def complete(self, message: str):
        """完成"""
        self.logger.info(f"✅ 完成：{message}")
    
    def warning(self, message: str):
        """问题/警告"""
        self.logger.info(f"⚠️ 问题：{message}")
    
    def fix(self, message: str):
        """修复"""
        self.logger.info(f"🔧 修复：{message}")
    
    def verify(self, message: str):
        """验证"""
        self.logger.info(f"✅ 验证通过：{message}")
    
    def error(self, message: str):
        """错误"""
        self.logger.info(f"❌ 错误：{message}")
    
    def agent(self, agent_name: str, message: str):
        """Agent 消息"""
        self.logger.info(f"[{agent_name}] {message}")
    
    def separator(self):
        """分隔线"""
        self.logger.info("=" * 60)


# 全局日志实例
_logger = None


def get_logger() -> AgentLogger:
    """获取全局日志实例"""
    global _logger
    if _logger is None:
        _logger = AgentLogger()
    return _logger
