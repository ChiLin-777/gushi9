"""批改服务模块 - 提供答案批改服务"""
from typing import List, Dict, Optional
from ..interfaces import IGrader
from ..models import Question, GradingResult
from ..data_manager import DataManager


class GradingService(IGrader):
    """答案批改服务 - 实现IGrader接口"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
    
    def grade(self, questions: List[Question], answers: Dict[int, int]) -> GradingResult:
        """
        批改答案
        
        Args:
            questions: 题目列表
            answers: 用户答案字典
        
        Returns:
            批改结果
        """
        total = len(questions)
        correct = 0
        wrong = 0
        details = []
        
        for q in questions:
            user_answer = answers.get(q.index)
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
        """从文件批改"""
        try:
            questions = self._data_manager.load_questions(exercise_file)
            answers = self._data_manager.load_answers(answer_file)
            if questions:
                return self.grade(questions, answers)
            return None
        except Exception:
            return None