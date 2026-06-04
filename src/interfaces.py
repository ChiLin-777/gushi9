"""接口定义模块 - 定义系统核心接口契约"""
from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from .models import Question, PracticeRecord, GradingResult


class IQuestionGenerator(ABC):
    """题目生成器接口"""
    
    @abstractmethod
    def generate(self, count: int, qtype: str) -> List[Question]:
        """生成题目列表"""
        pass
    
    @abstractmethod
    def save_questions(self, questions: List[Question]) -> str:
        """保存题目到文件"""
        pass


class IGrader(ABC):
    """批改器接口"""
    
    @abstractmethod
    def grade(self, questions: List[Question], answers: Dict[int, int]) -> GradingResult:
        """批改答案"""
        pass


class IStatistician(ABC):
    """统计器接口"""
    
    @abstractmethod
    def record_practice(self, correct: int, total: int, elapsed: float) -> None:
        """记录练习结果"""
        pass
    
    @abstractmethod
    def get_overall_stats(self) -> dict:
        """获取总体统计"""
        pass
    
    @abstractmethod
    def get_recent_history(self, limit: int = 10) -> List[PracticeRecord]:
        """获取最近记录"""
        pass


class IDataManager(ABC):
    """数据管理器接口"""
    
    @abstractmethod
    def save_questions(self, questions: List[Question], filename: Optional[str] = None) -> str:
        """保存题目"""
        pass
    
    @abstractmethod
    def load_questions(self, filepath: str) -> List[Question]:
        """加载题目"""
        pass
    
    @abstractmethod
    def save_practice_record(self, record: PracticeRecord) -> None:
        """保存练习记录"""
        pass
    
    @abstractmethod
    def get_history(self) -> List[PracticeRecord]:
        """获取历史记录"""
        pass


class IView(ABC):
    """视图接口"""
    
    @abstractmethod
    def show(self):
        """显示视图"""
        pass
    
    @abstractmethod
    def hide(self):
        """隐藏视图"""
        pass


class IPresenter(ABC):
    """Presenter接口"""
    
    @abstractmethod
    def start(self):
        """启动presenter"""
        pass