"""练习Presenter - 处理练习逻辑"""
import time
from typing import List, Dict
from ..interfaces import IPresenter
from ..services import PracticeService, StatisticsService


class PracticePresenter(IPresenter):
    """练习Presenter - 协调练习视图和服务"""
    
    def __init__(self, view, question_count: int = 20, difficulty: int = 1):
        self._view = view
        self._practice_service = PracticeService(
            statistician=StatisticsService()
        )
        self._practice_service.set_question_count(question_count)
        self._practice_service.configure(difficulty)
        
        self._questions: List[Dict] = []
        self._current_index = 0
        self._correct_count = 0
        self._start_time = None
        self._elapsed_time = 0
    
    def start(self):
        """开始练习"""
        self._questions = self._practice_service.generate_questions()
        self._current_index = 0
        self._correct_count = 0
        self._start_time = time.time()
        self._elapsed_time = 0
        
        self._update_view()
    
    def _update_view(self):
        """更新视图"""
        if self._current_index < len(self._questions):
            question = self._questions[self._current_index]
            self._view.display_question(
                question=question["expression"],
                index=self._current_index + 1,
                total=len(self._questions)
            )
        else:
            self._finish_practice()
    
    def submit_answer(self, user_input: str) -> bool:
        """提交答案"""
        user_answer = self._practice_service.validate_answer(user_input)
        
        if user_answer is None:
            self._view.show_error("请输入有效的数字")
            return False
        
        question = self._questions[self._current_index]
        is_correct = self._practice_service.check_answer(question, user_answer)
        
        if is_correct:
            self._correct_count += 1
            self._view.show_correct(question["answer"])
        else:
            self._view.show_wrong(question["answer"])
        
        self._current_index += 1
        self._update_view()
        return True
    
    def _finish_practice(self):
        """完成练习"""
        self._elapsed_time = time.time() - self._start_time
        accuracy = self._practice_service.calculate_accuracy(self._correct_count)
        
        self._practice_service.record_practice(self._correct_count, self._elapsed_time)
        
        self._view.show_result({
            "correct": self._correct_count,
            "wrong": len(self._questions) - self._correct_count,
            "total": len(self._questions),
            "accuracy": accuracy,
            "elapsed": self._elapsed_time
        })
    
    def get_progress(self) -> float:
        """获取练习进度"""
        return (self._current_index / len(self._questions)) * 100 if self._questions else 0
    
    def get_stats(self) -> Dict:
        """获取当前统计"""
        return {
            "correct": self._correct_count,
            "wrong": self._current_index - self._correct_count,
            "current": self._current_index,
            "total": len(self._questions)
        }