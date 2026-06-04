"""统计服务模块 - 提供成绩统计服务"""
from datetime import datetime
from typing import List
from ..interfaces import IStatistician
from ..models import PracticeRecord
from ..data_manager import DataManager


class StatisticsService(IStatistician):
    """成绩统计服务 - 实现IStatistician接口"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
    
    def record_practice(self, correct: int, total: int, elapsed: float) -> None:
        """记录练习结果"""
        record = PracticeRecord(
            timestamp=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            correct=correct,
            total=total,
            accuracy=round(correct / total * 100, 1),
            elapsed=round(elapsed, 1)
        )
        self._data_manager.save_practice_record(record)
    
    def get_overall_stats(self) -> dict:
        """获取总体统计数据"""
        history = self._data_manager.get_history()
        
        if not history:
            return {
                "total_papers": 0,
                "total_questions": 0,
                "total_correct": 0,
                "avg_accuracy": 0.0,
                "best_accuracy": 0.0
            }
        
        total_papers = len(history)
        total_correct = sum(r.correct for r in history)
        total_questions = sum(r.total for r in history)
        avg_accuracy = total_correct / total_questions * 100 if total_questions > 0 else 0
        best_accuracy = max(r.accuracy for r in history)
        
        return {
            "total_papers": total_papers,
            "total_questions": total_questions,
            "total_correct": total_correct,
            "avg_accuracy": round(avg_accuracy, 1),
            "best_accuracy": best_accuracy
        }
    
    def get_recent_history(self, limit: int = 10) -> List[PracticeRecord]:
        """获取最近的练习记录"""
        history = self._data_manager.get_history()
        return history[-limit:]