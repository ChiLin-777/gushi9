"""练习界面模块 - 口算练习主界面"""
import tkinter as tk
from tkinter import ttk, messagebox
import time
from ..presenters import PracticePresenter


class PracticeFrame(ttk.Frame):
    """练习界面 - 显示题目、接收答案输入"""
    
    def __init__(self, parent, on_finish=None):
        super().__init__(parent)
        self._on_finish = on_finish
        
        self._question_type = tk.StringVar(value="混合运算")
        self._question_count = tk.IntVar(value=20)
        self._difficulty = tk.IntVar(value=1)
        
        self._presenter = None
        
        self._create_widgets()
    
    def _create_widgets(self):
        """创建界面组件"""
        self._create_setup_panel()
        self._create_progress_panel()
        self._create_question_panel()
        self._create_input_panel()
        self._create_status_panel()
    
    def _create_setup_panel(self):
        """创建练习设置面板"""
        setup_frame = ttk.LabelFrame(self, text="练习设置", padding=10)
        setup_frame.pack(fill=tk.X, pady=5)
        
        type_frame = ttk.Frame(setup_frame)
        type_frame.pack(side=tk.LEFT, padx=10)
        ttk.Label(type_frame, text="题目类型:").pack(side=tk.LEFT)
        type_combo = ttk.Combobox(type_frame, textvariable=self._question_type,
                                   values=["加法", "减法", "乘法", "除法", "混合运算"],
                                   state="readonly", width=12)
        type_combo.pack(side=tk.LEFT, padx=5)
        
        count_frame = ttk.Frame(setup_frame)
        count_frame.pack(side=tk.LEFT, padx=10)
        ttk.Label(count_frame, text="题目数量:").pack(side=tk.LEFT)
        count_spin = ttk.Spinbox(count_frame, from_=10, to=50, textvariable=self._question_count, width=5)
        count_spin.pack(side=tk.LEFT, padx=5)
        
        diff_frame = ttk.Frame(setup_frame)
        diff_frame.pack(side=tk.LEFT, padx=10)
        ttk.Label(diff_frame, text="难度等级:").pack(side=tk.LEFT)
        diff_spin = ttk.Spinbox(diff_frame, from_=1, to=3, textvariable=self._difficulty, width=5)
        diff_spin.pack(side=tk.LEFT, padx=5)
        
        ttk.Button(setup_frame, text="开始练习", command=self._start_practice, 
                   style='Success.TButton').pack(side=tk.RIGHT)
    
    def _create_progress_panel(self):
        """创建进度面板"""
        progress_frame = ttk.Frame(self)
        progress_frame.pack(fill=tk.X, pady=5)
        
        self._progress_bar = ttk.Progressbar(progress_frame, orient=tk.HORIZONTAL, 
                                              length=400, mode='determinate')
        self._progress_bar.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self._progress_label = ttk.Label(progress_frame, text="0/0")
        self._progress_label.pack(side=tk.RIGHT, padx=10)
    
    def _create_question_panel(self):
        """创建题目显示面板"""
        question_frame = ttk.LabelFrame(self, text="题目", padding=20)
        question_frame.pack(fill=tk.BOTH, expand=True, pady=5)
        
        self._question_label = ttk.Label(question_frame, text="点击开始练习", 
                                         style='Question.TLabel')
        self._question_label.pack(expand=True)
    
    def _create_input_panel(self):
        """创建答案输入面板"""
        input_frame = ttk.LabelFrame(self, text="答案", padding=10)
        input_frame.pack(fill=tk.X, pady=5)
        
        self._answer_var = tk.StringVar()
        self._answer_entry = ttk.Entry(input_frame, textvariable=self._answer_var, 
                                       font=('微软雅黑', 20), justify=tk.CENTER, width=15)
        self._answer_entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=10)
        self._answer_entry.config(state='disabled')
        
        ttk.Button(input_frame, text="提交", command=self._submit_answer, 
                   style='Primary.TButton').pack(side=tk.RIGHT, padx=10)
        
        self._answer_entry.bind('<Return>', lambda e: self._submit_answer())
    
    def _create_status_panel(self):
        """创建状态面板"""
        status_frame = ttk.Frame(self)
        status_frame.pack(fill=tk.X, pady=5)
        
        self._correct_label = ttk.Label(status_frame, text="正确: 0", style='Correct.TLabel')
        self._correct_label.pack(side=tk.LEFT, padx=20)
        
        self._wrong_label = ttk.Label(status_frame, text="错误: 0", style='Wrong.TLabel')
        self._wrong_label.pack(side=tk.LEFT, padx=20)
        
        self._time_label = ttk.Label(status_frame, text="用时: 0秒")
        self._time_label.pack(side=tk.RIGHT)
    
    def _start_practice(self):
        """开始练习"""
        count = self._question_count.get()
        difficulty = self._difficulty.get()
        
        self._presenter = PracticePresenter(self, question_count=count, difficulty=difficulty)
        self._presenter.start()
        
        self._answer_entry.config(state='normal')
        self._answer_entry.focus()
        
        self._update_timer()
    
    def display_question(self, question: str, index: int, total: int):
        """显示当前题目"""
        self._question_label.config(text=f"{index}. {question} = ?")
        self._answer_var.set("")
        self._progress_label.config(text=f"{index-1}/{total}")
        self._progress_bar['value'] = ((index - 1) / total) * 100
        
        stats = self._presenter.get_stats()
        self._correct_label.config(text=f"正确: {stats['correct']}")
        self._wrong_label.config(text=f"错误: {stats['wrong']}")
    
    def show_correct(self, answer: int):
        """显示正确提示"""
        messagebox.showinfo("正确!", f"太棒了！正确答案是 {answer}")
    
    def show_wrong(self, answer: int):
        """显示错误提示"""
        messagebox.showinfo("错误", f"正确答案是 {answer}")
    
    def show_error(self, message: str):
        """显示错误消息"""
        messagebox.showwarning("提示", message)
    
    def show_result(self, result: dict):
        """显示练习结果"""
        self._answer_entry.config(state='disabled')
        
        if self._on_finish:
            self._on_finish(result)
        
        messagebox.showinfo("练习完成!", 
            f"练习结束!\n\n正确: {result['correct']}题\n错误: {result['wrong']}题\n"
            f"正确率: {result['accuracy']:.1f}%\n用时: {result['elapsed']:.1f}秒")
    
    def _submit_answer(self):
        """提交答案"""
        if self._presenter:
            user_input = self._answer_var.get()
            self._presenter.submit_answer(user_input)
    
    def _update_timer(self):
        """更新计时器"""
        if self._presenter and self._presenter.get_stats()["current"] < self._presenter.get_stats()["total"]:
            stats = self._presenter.get_stats()
            elapsed = time.time() - self._presenter._start_time
            self._time_label.config(text=f"用时: {elapsed:.1f}秒")
            self.after(100, self._update_timer)