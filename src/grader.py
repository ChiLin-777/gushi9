"""批改模块 - 批改学生答案"""
from typing import Dict, List, Optional
from .base import BaseComponent
from .models import Question, GradingResult
from .data_manager import DataManager


class Grader(BaseComponent):
    """答案批改器 - 负责批改学生答案"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
    
    def grade(self, questions: List[Question], user_answers: Dict[int, int]) -> GradingResult:
        """
        批改答案
        
        Args:
            questions: 题目列表
            user_answers: 用户答案字典 {题目索引: 答案}
        
        Returns:
            批改结果
        """
        total = len(questions)
        correct = 0
        wrong = 0
        details = []
        
        for q in questions:
            user_answer = user_answers.get(q.index)
            is_correct = user_answer == q.answer
            
            if is_correct:
                correct += 1
            else:
                wrong += 1
            
            details.append({
                "index": q.index,
                "question": q.expression,
                "correct": q.answer,
                "user": user_answer,
                "is_correct": is_correct
            })
        
        accuracy = correct / total * 100 if total > 0 else 0
        
        return GradingResult(
            total=total,
            correct=correct,
            wrong=wrong,
            accuracy=accuracy,
            details=details
        )
    
    def grade_files(self, exercise_file: str, answer_file: str) -> Optional[GradingResult]:
        """
        从文件批改
        
        Args:
            exercise_file: 题目文件路径
            answer_file: 答案文件路径
        
        Returns:
            批改结果，如果失败返回None
        """
        try:
            questions = self._data_manager.load_questions(exercise_file)
            answers = self._data_manager.load_answers(answer_file)
            
            if not questions:
                return None
            
            return self.grade(questions, answers)
        except Exception as e:
            print(f"⚠️  批改失败: {e}")
            return None
    
    def run(self):
        """运行批改器交互界面"""
        print("\n【批改文件答案】")
        print("-" * 30)
        
        exercise_file = self._select_exercise_file()
        if not exercise_file:
            input("\n按回车键返回...")
            return
        
        answer_file = self._select_answer_file()
        if not answer_file:
            input("\n按回车键返回...")
            return
        
        results = self.grade_files(exercise_file, answer_file)
        if results:
            self._display_results(results)
        
        input("\n按回车键返回...")
    
    def _select_exercise_file(self) -> Optional[str]:
        """选择题目文件"""
        files = self._data_manager.list_files("exercises")
        return self._select_file("题目", files)
    
    def _select_answer_file(self) -> Optional[str]:
        """选择答案文件"""
        files = self._data_manager.list_files("answers")
        return self._select_file("答案", files)
    
    def _display_results(self, results: GradingResult):
        """显示批改结果"""
        print("\n【批改结果】")
        print("=" * 40)
        print(f"  总题数: {results.total}")
        print(f"  正确数: {results.correct} ✅")
        print(f"  错误数: {results.wrong} ❌")
        print(f"  正确率: {results.accuracy:.1f}%")
        print("=" * 40)
        
        if results.wrong_list:
            print("\n【错题】")
            for d in results.wrong_list[:5]:
                user_str = str(d["user"]) if d["user"] else "未答"
                print(f"  {d['index']}. {d['question']} | 正确答案:{d['correct']} 你的:{user_str}")