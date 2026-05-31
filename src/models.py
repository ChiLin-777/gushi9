"""数据模型模块 - 定义系统核心数据结构"""
from dataclasses import dataclass
from typing import Optional, List, Dict


@dataclass
class Question:
    """题目数据模型"""
    index: int
    expression: str
    answer: int
    type: str

    def __repr__(self):
        return f"Question(index={self.index}, expression='{self.expression}', answer={self.answer}, type='{self.type}')"


@dataclass
class PracticeRecord:
    """练习记录数据模型"""
    timestamp: str
    correct: int
    total: int
    accuracy: float
    elapsed: float

    def __repr__(self):
        return f"PracticeRecord(timestamp='{self.timestamp}', correct={self.correct}, total={self.total}, accuracy={self.accuracy}%, elapsed={self.elapsed}s)"


@dataclass
class GradingResult:
    """批改结果数据模型"""
    total: int
    correct: int
    wrong: int
    accuracy: float
    details: List[Dict]

    @property
    def wrong_list(self):
        return [d for d in self.details if not d["is_correct"]]