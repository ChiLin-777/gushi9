"""主窗口模块 - 口算练习系统主界面"""
import tkinter as tk
from tkinter import ttk, messagebox
import sys
import os

from .practice_frame import PracticeFrame
from .result_frame import ResultFrame
from .settings_frame import SettingsFrame
from .observer import PracticeState
from ..generator import QuestionGenerator
from ..data_manager import DataManager
from ..models import PracticeRecord
from datetime import datetime


class MainWindow(tk.Tk):
    """主窗口类 - 包含菜单、工具栏和主内容区"""
    
    VERSION = "2.0.0"
    
    def __init__(self):
        super().__init__()
        self.title(f"口算练习系统 v{self.VERSION}")
        self.geometry("800x600")
        self.minsize(600, 450)
        
        self._data_manager = DataManager()
        self._question_generator = QuestionGenerator()
        self._practice_state = PracticeState()
        self._practice_state.attach(self._on_state_change)
        
        self._questions = []
        self._current_frame = None
        
        self._setup_styles()
        self._create_menu()
        self._create_toolbar()
        self._create_content_frame()
        
        self._show_practice_frame()
    
    def _setup_styles(self):
        """设置界面样式"""
        style = ttk.Style()
        style.theme_use('clam')
        
        style.configure('Header.TLabel', font=('微软雅黑', 16, 'bold'), foreground='#2c3e50')
        style.configure('Question.TLabel', font=('微软雅黑', 28, 'bold'), foreground='#3498db')
        style.configure('Result.TLabel', font=('微软雅黑', 14))
        style.configure('Correct.TLabel', font=('微软雅黑', 14), foreground='#27ae60')
        style.configure('Wrong.TLabel', font=('微软雅黑', 14), foreground='#e74c3c')
        style.configure('Title.TFrame', background='#3498db')
        
        style.configure('Primary.TButton', font=('微软雅黑', 12, 'bold'))
        style.map('Primary.TButton',
                  foreground=[('pressed', '#fff'), ('active', '#fff')],
                  background=[('pressed', '!disabled', '#2980b9'), ('active', '#2980b9')])
        
        style.configure('Success.TButton', background='#27ae60', foreground='#fff')
        style.map('Success.TButton',
                  background=[('pressed', '!disabled', '#2ecc71'), ('active', '#2ecc71')])
        
        style.configure('Danger.TButton', background='#e74c3c', foreground='#fff')
        style.map('Danger.TButton',
                  background=[('pressed', '!disabled', '#c0392b'), ('active', '#c0392b')])
    
    def _create_menu(self):
        """创建菜单栏"""
        menubar = tk.Menu(self)
        
        file_menu = tk.Menu(menubar, tearoff=0)
        file_menu.add_command(label="新建练习", command=self._show_practice_frame, accelerator="Ctrl+N")
        file_menu.add_command(label="查看历史", command=self._show_history)
        file_menu.add_separator()
        file_menu.add_command(label="退出", command=self._exit_app, accelerator="Ctrl+Q")
        menubar.add_cascade(label="文件", menu=file_menu)
        
        settings_menu = tk.Menu(menubar, tearoff=0)
        settings_menu.add_command(label="设置", command=self._show_settings_frame)
        menubar.add_cascade(label="设置", menu=settings_menu)
        
        help_menu = tk.Menu(menubar, tearoff=0)
        help_menu.add_command(label="关于", command=self._show_about)
        menubar.add_cascade(label="帮助", menu=help_menu)
        
        self.config(menu=menubar)
        
        self.bind('<Control-n>', lambda e: self._show_practice_frame())
        self.bind('<Control-q>', lambda e: self._exit_app())
    
    def _create_toolbar(self):
        """创建工具栏"""
        toolbar = ttk.Frame(self, padding=5)
        toolbar.pack(side=tk.TOP, fill=tk.X, pady=2)
        
        ttk.Button(toolbar, text="开始练习", command=self._show_practice_frame, style='Primary.TButton').pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="查看结果", command=self._show_result_frame, style='Primary.TButton').pack(side=tk.LEFT, padx=2)
        ttk.Button(toolbar, text="设置", command=self._show_settings_frame).pack(side=tk.LEFT, padx=2)
        
        self._status_label = ttk.Label(toolbar, text="准备就绪")
        self._status_label.pack(side=tk.RIGHT)
    
    def _create_content_frame(self):
        """创建内容框架容器"""
        self._content_frame = ttk.Frame(self)
        self._content_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
    
    def _show_practice_frame(self):
        """显示练习界面"""
        self._clear_content()
        self._current_frame = PracticeFrame(
            self._content_frame,
            self._question_generator,
            self._practice_state,
            self._on_practice_finish
        )
        self._current_frame.pack(fill=tk.BOTH, expand=True)
    
    def _show_result_frame(self):
        """显示结果界面"""
        self._clear_content()
        self._current_frame = ResultFrame(
            self._content_frame,
            self._data_manager,
            self._practice_state
        )
        self._current_frame.pack(fill=tk.BOTH, expand=True)
    
    def _show_settings_frame(self):
        """显示设置界面"""
        self._clear_content()
        self._current_frame = SettingsFrame(self._content_frame)
        self._current_frame.pack(fill=tk.BOTH, expand=True)
    
    def _clear_content(self):
        """清空内容区域"""
        if self._current_frame:
            self._current_frame.destroy()
            self._current_frame = None
    
    def _on_state_change(self, data):
        """状态变化回调"""
        if data.get("state"):
            self._status_label.config(text=f"状态: {data['state']}")
        elif data.get("action") == "answer":
            correct = data.get("correct", 0)
            wrong = data.get("wrong", 0)
            total = correct + wrong
            if total > 0:
                accuracy = (correct / total) * 100
                self._status_label.config(text=f"答题中: {correct}✓ {wrong}✗ 正确率: {accuracy:.1f}%")
    
    def _on_practice_finish(self, result):
        """练习完成回调"""
        correct = result.get("correct", 0)
        wrong = result.get("wrong", 0)
        elapsed = result.get("elapsed", 0)
        total = correct + wrong
        accuracy = (correct / total) * 100 if total > 0 else 0
        
        record = PracticeRecord(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            correct=correct,
            total=total,
            accuracy=accuracy,
            elapsed=elapsed
        )
        self._data_manager.save_practice_record(record)
        
        self._show_result_frame()
    
    def _show_history(self):
        """显示练习历史"""
        history = self._data_manager.get_history()
        if not history:
            messagebox.showinfo("提示", "暂无练习记录")
            return
        
        history_str = "\n".join([
            f"{r.timestamp}: {r.correct}/{r.total} ({r.accuracy:.1f}%) 用时{r.elapsed:.1f}秒"
            for r in history[-10:]
        ])
        messagebox.showinfo("练习历史", history_str)
    
    def _show_about(self):
        """显示关于信息"""
        about_text = f"""口算练习系统 v{self.VERSION}
        
专为儿童设计的口算练习工具
支持加法、减法、乘法、除法及混合运算

开发者: 小明团队
日期: {datetime.now().year}年"""
        messagebox.showinfo("关于", about_text)
    
    def _exit_app(self):
        """退出应用"""
        if messagebox.askokcancel("退出", "确定要退出吗？"):
            self.quit()
            sys.exit(0)
    
    def run(self):
        """运行主窗口"""
        self.mainloop()


def main():
    """GUI入口函数"""
    app = MainWindow()
    app.run()


if __name__ == "__main__":
    main()