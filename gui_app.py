import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import random
import os
from datetime import datetime

class Observer:
    def update(self, subject, event):
        pass

class Subject:
    def __init__(self):
        self.observers = []
    def attach(self, observer):
        if observer not in self.observers:
            self.observers.append(observer)
    def detach(self, observer):
        if observer in self.observers:
            self.observers.remove(observer)
    def notify(self, event):
        for observer in self.observers:
            observer.update(self, event)

class PracticeSubject(Subject):
    def __init__(self):
        super().__init__()
        self.correct_count = 0
        self.wrong_count = 0
        self.current_idx = 0
        self.total_count = 0
    def set_correct(self, value):
        self.correct_count = value
        self.notify('correct_changed')
    def set_wrong(self, value):
        self.wrong_count = value
        self.notify('wrong_changed')
    def set_progress(self, current, total):
        self.current_idx = current
        self.total_count = total
        self.notify('progress_changed')

class Question:
    def __init__(self, index, expression, answer):
        self.index = index
        self.expression = expression
        self.answer = answer

class QuestionGenerator:
    @staticmethod
    def generate(count=20, qtype='混合'):
        questions = []
        ops = {'加法': '+', '减法': '-', '乘法': 'x', '除法': '/'}
        if qtype == '混合':
            types = list(ops.keys())
        else:
            types = [qtype]
        for i in range(count):
            t = random.choice(types)
            op = ops[t]
            if op == '+':
                a,b = random.randint(1,100), random.randint(1,100)
                ans = a + b
            elif op == '-':
                a,b = random.randint(10,100), random.randint(1,99)
                if a < b:
                    a,b = b,a
                ans = a - b
            elif op == 'x':
                a,b = random.randint(1,9), random.randint(1,9)
                ans = a * b
            else:
                b = random.randint(1,9)
                ans = random.randint(1,9)
                a = ans * b
            questions.append(Question(i+1, f'{a} {op} {b}', ans))
        return questions

class MainWindow(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title('口算练习系统')
        self.geometry('800x600')
        style = ttk.Style()
        style.configure('Large.TButton', font=('微软雅黑', 14))
        ttk.Label(self, text='🧮 口算练习系统', font=('微软雅黑', 20, 'bold')).pack(pady=30)
        button_frame = ttk.Frame(self)
        button_frame.pack(pady=20)
        buttons = [('批量出题', self._show_generator), ('文件批改', self._show_grader),
                   ('交互式练习', self._show_practice), ('成绩统计', self._show_statistics),
                   ('用户管理', lambda: messagebox.showinfo('提示', '开发中')), ('退出系统', self.quit)]
        for i, (text, cmd) in enumerate(buttons):
            ttk.Button(button_frame, text=text, command=cmd, style='Large.TButton').grid(row=i//2, column=i%2, padx=20, pady=10)
    def _show_generator(self):
        GeneratorDialog(self)
    def _show_grader(self):
        GraderDialog(self)
    def _show_practice(self):
        PracticeDialog(self)
    def _show_statistics(self):
        StatisticsDialog(self)

class GeneratorDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title('批量出题')
        self.geometry('500x350')
        ttk.Label(self, text='设置题目参数', font=('微软雅黑', 16, 'bold')).pack(pady=20)
        count_frame = ttk.Frame(self, padding=10)
        count_frame.pack(fill=tk.X)
        ttk.Label(count_frame, text='题目数量:', font=('微软雅黑', 12)).pack(side=tk.LEFT)
        self.count_var = tk.IntVar(value=20)
        count_spin = ttk.Spinbox(count_frame, from_=10, to=50, textvariable=self.count_var, font=('微软雅黑', 12), width=10)
        count_spin.pack(side=tk.LEFT, padx=10)
        type_frame = ttk.Frame(self, padding=10)
        type_frame.pack(fill=tk.X)
        ttk.Label(type_frame, text='题目类型:', font=('微软雅黑', 12)).pack(side=tk.LEFT)
        self.type_var = tk.StringVar(value='混合')
        type_combo = ttk.Combobox(type_frame, textvariable=self.type_var, values=['加法','减法','乘法','除法','混合'],
                                   state='readonly', font=('微软雅黑', 12), width=15)
        type_combo.pack(side=tk.LEFT, padx=10)
        ttk.Button(self, text='生成题目', command=self._generate, style='Large.TButton').pack(pady=20)
        self.result_label = ttk.Label(self, text='', font=('微软雅黑', 10))
        self.result_label.pack()
    def _generate(self):
        count = self.count_var.get()
        qtype = self.type_var.get()
        questions = QuestionGenerator.generate(count, qtype)
        os.makedirs('data', exist_ok=True)
        filepath = 'data/exercises_' + datetime.now().strftime('%Y%m%d_%H%M%S') + '.txt'
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write('口算练习题\n' + '='*40 + '\n')
            for q in questions:
                f.write(f'{q.index:3d}. {q.expression} = \n')
        self.result_label.config(text='已生成 ' + str(count) + ' 道' + qtype + '题目\n保存位置: ' + filepath)
        messagebox.showinfo('成功', '已生成 ' + str(count) + ' 道' + qtype + '题目！')

class GraderDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title('文件批改')
        self.geometry('600x400')
        ttk.Label(self, text='选择文件进行批改', font=('微软雅黑', 16, 'bold')).pack(pady=20)
        self.exercise_file = ''
        exercise_frame = ttk.Frame(self, padding=10)
        exercise_frame.pack(fill=tk.X)
        ttk.Label(exercise_frame, text='题目文件:', font=('微软雅黑', 12)).pack(side=tk.LEFT)
        self.exercise_entry = ttk.Entry(exercise_frame, font=('微软雅黑', 11), width=40)
        self.exercise_entry.pack(side=tk.LEFT, padx=10)
        ttk.Button(exercise_frame, text='浏览', command=self._browse_exercise).pack(side=tk.LEFT)
        self.answer_file = ''
        answer_frame = ttk.Frame(self, padding=10)
        answer_frame.pack(fill=tk.X)
        ttk.Label(answer_frame, text='答案文件:', font=('微软雅黑', 12)).pack(side=tk.LEFT)
        self.answer_entry = ttk.Entry(answer_frame, font=('微软雅黑', 11), width=40)
        self.answer_entry.pack(side=tk.LEFT, padx=10)
        ttk.Button(answer_frame, text='浏览', command=self._browse_answer).pack(side=tk.LEFT)
        ttk.Button(self, text='开始批改', command=self._grade, style='Large.TButton').pack(pady=20)
        self.result_text = tk.Text(self, font=('微软雅黑', 11), height=8, width=60)
        self.result_text.pack(padx=20)
    def _browse_exercise(self):
        file = filedialog.askopenfilename(title='选择题目文件', filetypes=[('文本文件', '*.txt')])
        if file:
            self.exercise_file = file
            self.exercise_entry.delete(0, tk.END)
            self.exercise_entry.insert(0, file)
    def _browse_answer(self):
        file = filedialog.askopenfilename(title='选择答案文件', filetypes=[('文本文件', '*.txt')])
        if file:
            self.answer_file = file
            self.answer_entry.delete(0, tk.END)
            self.answer_entry.insert(0, file)
    def _grade(self):
        if not self.exercise_file or not self.answer_file:
            messagebox.showwarning('警告', '请先选择文件')
            return
        questions = []
        try:
            with open(self.exercise_file, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    line = line.strip()
                    if not line or '=' not in line or line.startswith('口算'):
                        continue
                    parts = line.split('.')
                    if len(parts) < 2:
                        continue
                    idx = int(parts[0].strip())
                    expr = parts[1].strip().rstrip('=').strip()
                    for op in ['+', '-', 'x', '/']:
                        if op in expr:
                            nums = expr.split(op)
                            a, b = int(nums[0].strip()), int(nums[1].strip())
                            if op == '+':
                                ans = a + b
                            elif op == '-':
                                ans = a - b
                            elif op == 'x':
                                ans = a * b
                            else:
                                ans = a // b
                            questions.append(Question(idx, f'{a} {op} {b}', ans))
                            break
        except Exception as e:
            messagebox.showerror('错误', '读取失败: ' + str(e))
            return
        answers = {}
        try:
            with open(self.answer_file, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    line = line.strip()
                    if not line or ':' not in line:
                        continue
                    parts = line.split(':')
                    if len(parts) >= 2:
                        idx_str = parts[0].strip().lstrip('\ufeff')
                        answers[int(idx_str)] = int(parts[1].strip())
        except Exception as e:
            messagebox.showerror('错误', '读取失败: ' + str(e))
            return
        total = len(questions)
        correct = sum(1 for q in questions if answers.get(q.index) == q.answer)
        wrong = total - correct
        accuracy = correct / total * 100 if total > 0 else 0
        self.result_text.delete(1.0, tk.END)
        self.result_text.insert(tk.END, '【批改结果】\n' + '='*40 + '\n')
        self.result_text.insert(tk.END, '总题数: ' + str(total) + '\n')
        self.result_text.insert(tk.END, '正确数: ' + str(correct) + ' ✅\n')
        self.result_text.insert(tk.END, '错误数: ' + str(wrong) + ' ❌\n')
        self.result_text.insert(tk.END, '正确率: ' + str(accuracy)[:4] + '%')

class CorrectLabelObserver(Observer):
    def __init__(self, label):
        self.label = label
    def update(self, subject, event):
        if event == 'correct_changed':
            self.label.config(text='正确: ' + str(subject.correct_count))

class WrongLabelObserver(Observer):
    def __init__(self, label):
        self.label = label
    def update(self, subject, event):
        if event == 'wrong_changed':
            self.label.config(text='错误: ' + str(subject.wrong_count))

class ProgressObserver(Observer):
    def __init__(self, progress_bar, progress_label):
        self.progress_bar = progress_bar
        self.progress_label = progress_label
    def update(self, subject, event):
        if event == 'progress_changed':
            progress = (subject.current_idx / subject.total_count) * 100
            self.progress_bar['value'] = progress
            self.progress_label.config(text=str(subject.current_idx) + '/' + str(subject.total_count))

class PracticeDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title('交互式练习')
        self.geometry('600x500')
        self.questions = []
        self.practice_subject = PracticeSubject()
        self.setup_frame = ttk.Frame(self)
        self.setup_frame.pack(pady=20)
        ttk.Label(self.setup_frame, text='练习设置', font=('微软雅黑', 16, 'bold')).pack(pady=10)
        count_frame = ttk.Frame(self.setup_frame, padding=10)
        count_frame.pack()
        ttk.Label(count_frame, text='题目数量:', font=('微软雅黑', 12)).pack(side=tk.LEFT)
        self.count_var = tk.IntVar(value=20)
        count_spin = ttk.Spinbox(count_frame, from_=10, to=50, textvariable=self.count_var, font=('微软雅黑', 12), width=8)
        count_spin.pack(side=tk.LEFT, padx=10)
        ttk.Button(self.setup_frame, text='开始练习', command=self._start_practice, style='Large.TButton').pack(pady=15)
        self.practice_frame = ttk.Frame(self)
        self.progress_bar = ttk.Progressbar(self.practice_frame, orient=tk.HORIZONTAL, length=400, mode='determinate')
        self.progress_bar.pack(pady=10)
        self.progress_label = ttk.Label(self.practice_frame, text='0/0', font=('微软雅黑', 12))
        self.progress_label.pack()
        self.question_label = ttk.Label(self.practice_frame, text='', font=('微软雅黑', 32, 'bold'), foreground='#3498db')
        self.question_label.pack(pady=20)
        answer_frame = ttk.Frame(self.practice_frame)
        answer_frame.pack(pady=10)
        self.answer_var = tk.StringVar()
        self.answer_entry = ttk.Entry(answer_frame, textvariable=self.answer_var, font=('微软雅黑', 24), justify=tk.CENTER, width=10)
        self.answer_entry.pack(side=tk.LEFT, padx=10)
        ttk.Button(answer_frame, text='提交', command=self._submit_answer, style='Large.TButton').pack(side=tk.LEFT)
        status_frame = ttk.Frame(self.practice_frame)
        status_frame.pack(pady=10)
        self.correct_label = ttk.Label(status_frame, text='正确: 0', font=('微软雅黑', 14), foreground='#27ae60')
        self.correct_label.pack(side=tk.LEFT, padx=20)
        self.wrong_label = ttk.Label(status_frame, text='错误: 0', font=('微软雅黑', 14), foreground='#e74c3c')
        self.wrong_label.pack(side=tk.LEFT, padx=20)
        self.correct_observer = CorrectLabelObserver(self.correct_label)
        self.wrong_observer = WrongLabelObserver(self.wrong_label)
        self.progress_observer = ProgressObserver(self.progress_bar, self.progress_label)
        self.practice_subject.attach(self.correct_observer)
        self.practice_subject.attach(self.wrong_observer)
        self.practice_subject.attach(self.progress_observer)
    def _start_practice(self):
        count = self.count_var.get()
        self.questions = QuestionGenerator.generate(count, '混合')
        self.practice_subject.set_progress(0, len(self.questions))
        self.practice_subject.set_correct(0)
        self.practice_subject.set_wrong(0)
        self.setup_frame.pack_forget()
        self.practice_frame.pack(pady=20)
        self._show_question()
    def _show_question(self):
        if self.practice_subject.current_idx >= len(self.questions):
            self._show_result()
            return
        q = self.questions[self.practice_subject.current_idx]
        self.question_label.config(text=str(q.index) + '. ' + q.expression + ' = ?')
        self.answer_var.set('')
        self.answer_entry.focus()
    def _submit_answer(self):
        try:
            user_answer = int(self.answer_var.get().strip())
        except ValueError:
            messagebox.showwarning('提示', '请输入有效的数字')
            return
        q = self.questions[self.practice_subject.current_idx]
        if user_answer == q.answer:
            self.practice_subject.set_correct(self.practice_subject.correct_count + 1)
            messagebox.showinfo('正确!', '🎉 太棒了！正确答案是 ' + str(q.answer))
        else:
            self.practice_subject.set_wrong(self.practice_subject.wrong_count + 1)
            messagebox.showinfo('错误', '😅 正确答案是 ' + str(q.answer))
        self.practice_subject.set_progress(self.practice_subject.current_idx + 1, self.practice_subject.total_count)
        self._show_question()
    def _show_result(self):
        accuracy = self.practice_subject.correct_count / self.practice_subject.total_count * 100
        self.practice_frame.pack_forget()
        result_frame = ttk.Frame(self)
        result_frame.pack(pady=20)
        ttk.Label(result_frame, text='练习完成!', font=('微软雅黑', 20, 'bold')).pack(pady=10)
        result_text = '正确: ' + str(self.practice_subject.correct_count) + ' 题 ✅\n错误: ' + str(self.practice_subject.wrong_count) + ' 题 ❌\n正确率: ' + str(accuracy)[:4] + '%'
        ttk.Label(result_frame, text=result_text, font=('微软雅黑', 14)).pack(pady=10)
        if accuracy >= 90:
            ttk.Label(result_frame, text='🌟 太棒了！继续保持！', font=('微软雅黑', 16), foreground='#27ae60').pack()
        elif accuracy >= 70:
            ttk.Label(result_frame, text='👍 不错的成绩，继续加油！', font=('微软雅黑', 16), foreground='#3498db').pack()
        else:
            ttk.Label(result_frame, text='💪 多多练习，你会越来越好！', font=('微软雅黑', 16), foreground='#e67e22').pack()
        ttk.Button(result_frame, text='返回', command=self.destroy, style='Large.TButton').pack(pady=20)

class StatisticsDialog(tk.Toplevel):
    def __init__(self, parent):
        super().__init__(parent)
        self.title('成绩统计')
        self.geometry('600x500')
        ttk.Label(self, text='练习成绩统计', font=('微软雅黑', 18, 'bold')).pack(pady=20)
        stats_frame = ttk.LabelFrame(self, text='总体统计', padding=20)
        stats_frame.pack(fill=tk.X, padx=20, pady=10)
        stats = {'total_papers': 5, 'total_questions': 100, 'total_correct': 85, 'avg_accuracy': 85.0, 'best_accuracy': 95.0}
        labels = [('练习次数', str(stats['total_papers'])), ('总做题数', str(stats['total_questions'])),
                  ('总正确数', str(stats['total_correct'])), ('平均正确率', str(stats['avg_accuracy']) + '%'),
                  ('最佳正确率', str(stats['best_accuracy']) + '%')]
        for i, (label, value) in enumerate(labels):
            ttk.Label(stats_frame, text=label, font=('微软雅黑', 12)).grid(row=i, column=0, padx=20, pady=5)
            ttk.Label(stats_frame, text=value, font=('微软雅黑', 12, 'bold')).grid(row=i, column=1, padx=20)
        history_frame = ttk.LabelFrame(self, text='最近练习记录', padding=10)
        history_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        scrollbar = ttk.Scrollbar(history_frame)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.history_list = tk.Listbox(history_frame, yscrollcommand=scrollbar.set, font=('微软雅黑', 11), width=60, height=12)
        self.history_list.pack(fill=tk.BOTH, expand=True)
        scrollbar.config(command=self.history_list.yview)
        history = [{'timestamp': '2024-01-15 10:30', 'correct': 18, 'total': 20, 'accuracy': 90.0},
                   {'timestamp': '2024-01-14 15:20', 'correct': 15, 'total': 20, 'accuracy': 75.0},
                   {'timestamp': '2024-01-13 09:10', 'correct': 19, 'total': 20, 'accuracy': 95.0}]
        for record in reversed(history):
            self.history_list.insert(tk.END, record['timestamp'] + ' | ' + str(record['correct']) + '/' + str(record['total']) + '题 正确率:' + str(record['accuracy']) + '%')
        ttk.Button(self, text='关闭', command=self.destroy, style='Large.TButton').pack(pady=15)

if __name__ == '__main__':
    app = MainWindow()
    app.mainloop()