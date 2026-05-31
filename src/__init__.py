"""口算练习管理系统 - 模块初始化"""

from .models import Question, PracticeRecord, GradingResult
from .base import BaseComponent
from .data_manager import DataManager
from .generator import QuestionGenerator
from .grader import Grader
from .manager import ExerciseManager
from .statistic import Statistician
from .interactive import InteractivePractice

__version__ = "1.0.0"
__all__ = [
    "Question",
    "PracticeRecord",
    "GradingResult",
    "BaseComponent",
    "DataManager",
    "QuestionGenerator",
    "Grader",
    "ExerciseManager",
    "Statistician",
    "InteractivePractice",
]