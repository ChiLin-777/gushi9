  """结果界面模块 - 显示练习结果和历史记录"""
import tkinter as tk
from tkinter import ttk
from ..presenters import ResultPresenter


class ResultFrame(ttk.Frame):
    """结果界面 - 展示练习统计和历史记录"""
    
    def __init__(self, parent):
        super().__init__(parent)
        self._presenter = ResultPresenter(self)
        
        self._create_widgets()
        self._presenter.start()
    
    def _create_widgets(self):
        """创建界面组件"""
        self._create_summary_panel()
        self._create_history_panel()
    
    def _create_summary_panel(self):
        """创建统计摘要面板"""
        summary_frame = ttk.LabelFrame(self, text="练习统计", padding=15)
        summary_frame.pack(fill=tk.X, pady=5)
        
        stats_frame = ttk.Frame(summary_frame)
        stats_frame.pack(fill=tk.X)
        
        labels = ["练习次数", "总做题数", "总正确数", "平均正确率", "最佳正确率"]
        self._stat_values = {}
        
        for i, label in enumerate(labels):
            ttk.Label(stats_frame, text=label, style='Result.TLabel').grid(row=0, column=i, padx=20, pady=5)
            value_label = ttk.Label(stats_frame, text="0", style='Result.TLabel')
            value_label.grid(row=1, column=i, padx=20)
            self._stat_values[label] = value_label
    
    def _create_history_panel(self):
        """创建历史记录面板"""
        history_frame = ttk.LabelFrame(self, text="练习历史", padding=10)
        history_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        scrollbar = ttk.Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        
        self._history_listbox = tk.Listbox(history_frame, yscrollcommand=scrollbar.set, 
                                           font=('微软雅黑', 11))
        self._history_listbox.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self._history_listbox.yview)
    
    def display_overall_stats(self, stats: dict):
        """显示总体统计"""
        self._stat_values["练习次数"].config(text=str(stats["total_papers"]))
        self._stat_values["总做题数"].config(text=str(stats["total_questions"]))
        self._stat_values["总正确数"].config(text=str(stats["total_correct"]))
        self._stat_values["平均正确率"].config(text=f"{stats['avg_accuracy']}%")
        self._stat_values["最佳正确率"].config(text=f"{stats['best_accuracy']}%")
    
    def display_history(self, history: list):
        """显示历史记录"""
        self._history_listbox.delete(0, tk.END)
        
        if history:
            for record in reversed(history):
                self._history_listbox.insert(
                    tk.END,
                    f"{record.timestamp} | {record.correct}/{record.total} 题 "
                    f"正确率: {record.accuracy:.1f}% 用时: {record.elapsed:.1f}秒"
                )
        else:
            self._history_listbox.insert(tk.END, "暂无练习记录")
    
    def refresh(self):
        """刷新数据"""
        self._presenter.refresh()