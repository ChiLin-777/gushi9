"""结果Presenter - 处理结果展示逻辑"""
from typing import Dict, List
from ..interfaces import IPresenter
from ..services import StatisticsService
from ..models import PracticeRecord


class ResultPresenter(IPresenter):
    """结果Presenter - 协调结果视图和统计服务"""
    
    def __init__(self, view):
        self._view = view
        self._statistics_service = StatisticsService()
    
    def start(self):
        """加载并显示统计数据"""
        stats = self._statistics_service.get_overall_stats()
        history = self._statistics_service.get_recent_history(10)
        
        self._view.display_overall_stats(stats)
        self._view.display_history(history)
    
    def refresh(self):
        """刷新数据"""
        self.start()
    
    def get_overall_stats(self) -> Dict:
        """获取总体统计"""
        return self._statistics_service.get_overall_stats()
    
    def get_history(self, limit: int = 10) -> List[PracticeRecord]:
        """获取历史记录"""
        return self._statistics_service.get_recent_history(limit)