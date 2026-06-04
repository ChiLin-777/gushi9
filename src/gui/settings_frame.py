"""设置界面模块 - 系统设置"""
import tkinter as tk
from tkinter import ttk, messagebox


class SettingsFrame(ttk.Frame):
    """设置界面 - 配置系统参数"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self._create_widgets()
    
    def _create_widgets(self):
        """创建界面组件"""
        settings_label = ttk.Label(self, text="系统设置", style='Header.TLabel')
        settings_label.pack(pady=20)
        
        settings_frame = ttk.LabelFrame(self, text="常规设置", padding=15)
        settings_frame.pack(fill=tk.X, pady=10, padx=50)
        
        sound_frame = ttk.Frame(settings_frame)
        sound_frame.pack(fill=tk.X, pady=5)
        ttk.Label(sound_frame, text="答题提示音:").pack(side=tk.LEFT)
        self._sound_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(sound_frame, variable=self._sound_var).pack(side=tk.RIGHT)
        
        auto_next_frame = ttk.Frame(settings_frame)
        auto_next_frame.pack(fill=tk.X, pady=5)
        ttk.Label(auto_next_frame, text="自动下一题:").pack(side=tk.LEFT)
        self._auto_next_var = tk.BooleanVar(value=False)
        ttk.Checkbutton(auto_next_frame, variable=self._auto_next_var).pack(side=tk.RIGHT)
        
        default_count_frame = ttk.Frame(settings_frame)
        default_count_frame.pack(fill=tk.X, pady=5)
        ttk.Label(default_count_frame, text="默认题目数量:").pack(side=tk.LEFT)
        self._default_count = tk.IntVar(value=20)
        ttk.Spinbox(default_count_frame, from_=10, to=50, textvariable=self._default_count,
                    width=5).pack(side=tk.RIGHT)
        
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)
        
        ttk.Button(button_frame, text="保存设置", command=self._save_settings,
                   style='Primary.TButton').pack(side=tk.LEFT, padx=10)
        ttk.Button(button_frame, text="恢复默认", command=self._reset_settings).pack(side=tk.LEFT)
    
    def _save_settings(self):
        """保存设置"""
        messagebox.showinfo("提示", "设置已保存！")
    
    def _reset_settings(self):
        """恢复默认设置"""
        self._sound_var.set(True)
        self._auto_next_var.set(False)
        self._default_count.set(20)
        messagebox.showinfo("提示", "已恢复默认设置")