"""统计模块 - 统计练习成绩"""
from datetime import datetime
from typing import List
from .base import BaseComponent
from .models import PracticeRecord
from .data_manager import DataManager


class Statistician(BaseComponent):
    """成绩统计器 - 负责统计和展示练习成绩"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
    
    def record_practice(self, correct: int, total: int, elapsed: float) -> None:
        """
        记录练习结果
        
        Args:
            correct: 正确数量
            total: 总题数
            elapsed: 用时（秒）
        """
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
    
    def run(self):
        """运行统计器交互界面"""
        print("\n【统计成绩】")
        print("-" * 30)
        
        history = self._data_manager.get_history()
        if not history:
            print("⚠️  暂无记录，请先使用菜单6练习")
            input("\n按回车键返回...")
            return
        
        self._show_overall_stats()
        self._show_detailed_history()
        
        input("\n按回车键返回...")
    
    def _show_overall_stats(self):
        """显示总体统计"""
        stats = self.get_overall_stats()
        
        print("\n【总体统计】")
        print("=" * 40)
        print(f"  练习次数: {stats['total_papers']} 次")
        print(f"  总做题数: {stats['total_questions']} 题")
        print(f"  总正确数: {stats['total_correct']} 题")
        print(f"  平均正确率: {stats['avg_accuracy']:.1f}%")
        if stats['total_papers'] > 0:
            print(f"  最佳正确率: {stats['best_accuracy']:.1f}%")
        print("=" * 40)
    
    def _show_detailed_history(self):
        """显示详细历史记录"""
        history = self.get_recent_history(10)
        
        print("\n【练习历史】")
        print("-" * 50)
        print(f"{'序号':^4} | {'时间':^18} | {'正确':^4} | {'正确率':^6}")
        print("-" * 50)
        
        for i, r in enumerate(history, 1):
            print(f"{i:^4} | {r.timestamp[:19]:^18} | {r.correct:^4} | {r.accuracy:>5.1f}%")
        
        print("-" * 50)