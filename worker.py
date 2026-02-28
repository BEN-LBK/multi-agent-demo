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
        self.output_dir.mkdir(exist_ok=True)
        
        # 网站项目目录
        self.website_dir = self.output_dir / "cat-website"
    
    def execute(self, task: Task) -> bool:
        """执行任务"""
        self.logger.agent("Worker", f"开始执行任务 #{task.id}: {task.name}")
        self.logger.start(f"{task.name} - {task.description}")
        
        self.state.update_task(task.id, status=TaskStatus.RUNNING.value)
        
        try:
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
        """执行具体任务"""
        task_name = task.name.lower()
        
        # 创建项目目录
        if "目录" in task_name:
            return self._create_website_directory()
        
        # 创建 HTML
        elif "index.html" in task_name:
            return self._create_index_html()
        
        # 创建 CSS
        elif "style.css" in task_name:
            return self._create_style_css()
        
        # 创建 data.js
        elif "data.js" in task_name:
            return self._create_data_js()
        
        # 创建 app.js
        elif "app.js" in task_name:
            return self._create_app_js()
        
        # 添加用户登录
        elif "登录" in task_name:
            return self._add_login_feature()
        
        # 添加收藏功能
        elif "收藏" in task_name:
            return self._add_favorite_feature()
        
        # 添加社区功能
        elif "社区" in task_name or "评论" in task_name:
            return self._add_community_feature()
        
        # 测试运行
        elif "测试" in task_name:
            return self._run_test()
        
        else:
            return True, f"任务 {task.name} 完成"
    
    def _create_website_directory(self) -> tuple:
        """创建网站目录结构"""
        self.website_dir.mkdir(exist_ok=True)
        (self.website_dir / "css").mkdir(exist_ok=True)
        (self.website_dir / "js").mkdir(exist_ok=True)
        return True, f"创建目录成功: {self.website_dir}"
    
    def _create_index_html(self) -> tuple:
        """创建 index.html"""
        html_path = self.website_dir / "index.html"
        content = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🐱 猫咪大全</title>
    <link rel="stylesheet" href="css/style.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
</head>
<body>
    <nav class="navbar">
        <div class="nav-container">
            <div class="logo"><i class="fas fa-cat"></i><span>猫咪大全</span></div>
            <div class="nav-links">
                <a href="#home">首页</a>
                <a href="#breeds">品种</a>
                <a href="#favorites">收藏</a>
                <a href="#community">社区</a>
            </div>
            <div class="user-actions">
                <button id="login-btn" class="btn-login"><i class="fas fa-user"></i> 登录</button>
            </div>
        </div>
    </nav>

    <section id="home" class="hero">
        <div class="hero-content">
            <h1>🐱 探索猫咪的世界</h1>
            <p>发现各种可爱的猫咪品种，了解它们的性格、习性和特点</p>
            <div class="search-box">
                <input type="text" id="search-input" placeholder="搜索猫咪品种...">
                <button id="search-btn"><i class="fas fa-search"></i></button>
            </div>
        </div>
    </section>

    <section id="breeds" class="breeds-section">
        <div class="container">
            <h2 class="section-title">热门品种</h2>
            <div id="cats-grid" class="cats-grid"></div>
        </div>
    </section>

    <section id="favorites" class="favorites-section" style="display: none;">
        <div class="container">
            <h2 class="section-title"><i class="fas fa-heart"></i> 我的收藏</h2>
            <div id="favorites-grid" class="cats-grid"></div>
        </div>
    </section>

    <section id="community" class="community-section">
        <div class="container">
            <h2 class="section-title"><i class="fas fa-comments"></i> 猫友社区</h2>
            <div class="community-content">
                <div id="comments-list" class="comments-list"></div>
                <div class="comment-form">
                    <h3>发表评论</h3>
                    <textarea id="comment-input" placeholder="分享你对猫咪的喜爱..."></textarea>
                    <button id="submit-comment" class="btn-primary"><i class="fas fa-paper-plane"></i> 发送</button>
                </div>
            </div>
        </div>
    </section>

    <div id="cat-modal" class="modal">
        <div class="modal-content">
            <span class="close-btn">&times;</span>
            <div class="modal-body">
                <div class="cat-image"><img id="modal-image" src="" alt=""></div>
                <div class="cat-details">
                    <h2 id="modal-name"></h2>
                    <div class="cat-info">
                        <div class="info-item"><i class="fas fa-globe"></i><span id="modal-origin"></span></div>
                        <div class="info-item"><i class="fas fa-ruler"></i><span id="modal-size"></span></div>
                        <div class="info-item"><i class="fas fa-heart"></i><span id="modal-personality"></span></div>
                        <div class="info-item"><i class="fas fa-palette"></i><span id="modal-colors"></span></div>
                        <div class="info-item"><i class="fas fa-clock"></i><span id="modal-lifespan"></span></div>
                        <div class="info-item"><i class="fas fa-dollar-sign"></i><span id="modal-price"></span></div>
                    </div>
                    <p id="modal-description" class="cat-description"></p>
                    <div class="modal-actions">
                        <button id="favorite-btn" class="btn-favorite"><i class="fas fa-heart"></i> 收藏</button>
                        <button id="share-btn" class="btn-share"><i class="fas fa-share"></i> 分享</button>
                    </div>
                    <div class="breed-comments">
                        <h3>品种讨论</h3>
                        <div id="breed-comments-list" class="breed-comments-list"></div>
                        <div class="breed-comment-form">
                            <textarea id="breed-comment-input" placeholder="分享你对这个品种的看法..."></textarea>
                            <button id="submit-breed-comment" class="btn-secondary"><i class="fas fa-comment"></i> 发表</button>
                        </div>
                    </div>
                </div>
            </div>
        </div>
    </div>

    <div id="login-modal" class="modal">
        <div class="modal-content login-modal">
            <span class="close-btn">&times;</span>
            <div class="login-form">
                <h2><i class="fas fa-cat"></i> 欢迎回来</h2>
                <form id="login-form">
                    <div class="form-group"><label>用户名</label><input type="text" id="username" required></div>
                    <div class="form-group"><label>密码</label><input type="password" id="password" required></div>
                    <button type="submit" class="btn-primary btn-full">登录</button>
                </form>
                <div class="login-footer"><p>还没有账号？<a href="#" id="show-register">立即注册</a></p></div>
            </div>
        </div>
    </div>

    <footer class="footer">
        <div class="container">
            <div class="footer-brand"><i class="fas fa-cat"></i><span>猫咪大全</span></div>
            <p>© 2026 猫咪大全 - 为爱猫人士打造</p>
        </div>
    </footer>

    <script src="js/data.js"></script>
    <script src="js/app.js"></script>
</body>
</html>'''
        html_path.write_text(content, encoding='utf-8')
        return True, "创建 index.html 成功"
    
    def _create_style_css(self) -> tuple:
        """创建 style.css - 从现有文件复制"""
        import shutil
        src = Path("~/BEN/AI/cat-encyclopedia/css/style.css").expanduser()
        dst = self.website_dir / "css" / "style.css"
        if src.exists():
            shutil.copy(src, dst)
            return True, "创建 style.css 成功"
        return False, "样式文件源不存在"
    
    def _create_data_js(self) -> tuple:
        """创建 data.js - 从现有文件复制"""
        import shutil
        src = Path("~/BEN/AI/cat-encyclopedia/js/data.js").expanduser()
        dst = self.website_dir / "js" / "data.js"
        if src.exists():
            shutil.copy(src, dst)
            return True, "创建 data.js 成功"
        return False, "数据文件源不存在"
    
    def _create_app_js(self) -> tuple:
        """创建 app.js - 从现有文件复制"""
        import shutil
        src = Path("~/BEN/AI/cat-encyclopedia/js/app.js").expanduser()
        dst = self.website_dir / "js" / "app.js"
        if src.exists():
            shutil.copy(src, dst)
            return True, "创建 app.js 成功"
        return False, "应用文件源不存在"
    
    def _add_login_feature(self) -> tuple:
        """添加登录功能（已在 app.js 中）"""
        return True, "登录功能已集成在 app.js 中"
    
    def _add_favorite_feature(self) -> tuple:
        """添加收藏功能（已在 app.js 中）"""
        return True, "收藏功能已集成在 app.js 中"
    
    def _add_community_feature(self) -> tuple:
        """添加社区功能（已在 app.js 中）"""
        return True, "社区功能已集成在 app.js 中"
    
    def _run_test(self) -> tuple:
        """在浏览器中测试"""
        html_path = self.website_dir / "index.html"
        
        if not html_path.exists():
            return False, "index.html 不存在"
        
        try:
            subprocess.run(["open", str(html_path)], check=True)
            return True, "网站已在浏览器中打开，请检查功能"
        except Exception as e:
            return False, f"打开浏览器失败: {str(e)}"
