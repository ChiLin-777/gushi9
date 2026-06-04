"""题目服务模块 - 提供题目生成服务"""
import random
from typing import List
from ..interfaces import IQuestionGenerator
from ..models import Question
from ..data_manager import DataManager


class QuestionService(IQuestionGenerator):
    """题目生成服务 - 实现IQuestionGenerator接口"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
        self._operators = {
            "加法": self._generate_addition,
            "减法": self._generate_subtraction,
            "乘法": self._generate_multiplication,
            "除法": self._generate_division,
        }
    
    def generate(self, count: int = 20, qtype: str = "混合运算") -> List[Question]:
        """
        生成指定数量和类型的题目
        
        Args:
            count: 题目数量 (10-50)
            qtype: 题目类型 (加法/减法/乘法/除法/混合运算)
        
        Returns:
            题目列表
        """
        count = max(10, min(50, count))
        questions = []
        
        if qtype == "混合运算":
            types = list(self._operators.keys())
            for i in range(count):
                selected_type = random.choice(types)
                q = self._operators[selected_type]()
                q.index = i + 1
                questions.append(q)
        elif qtype in self._operators:
            for i in range(count):
                q = self._operators[qtype]()
                q.index = i + 1
                questions.append(q)
        
        return questions
    
    def save_questions(self, questions: List[Question]) -> str:
        """保存题目到文件"""
        return self._data_manager.save_questions(questions)
    
    def _generate_addition(self) -> Question:
        """生成加法题"""
        a = random.randint(1, 100)
        b = random.randint(1, 100)
        return Question(index=0, expression=f"{a} + {b}", answer=a + b, type="加法")
    
    def _generate_subtraction(self) -> Question:
        """生成减法题"""
        a = random.randint(10, 100)
        b = random.randint(1, a)
        return Question(index=0, expression=f"{a} - {b}", answer=a - b, type="减法")
    
    def _generate_multiplication(self) -> Question:
        """生成乘法题"""
        a = random.randint(1, 9)
        b = random.randint(1, 9)
        return Question(index=0, expression=f"{a} x {b}", answer=a * b, type="乘法")
    
    def _generate_division(self) -> Question:
        """生成除法题"""
        b = random.randint(1, 9)
        answer = random.randint(1, 9)
        a = b * answer
        return Question(index=0, expression=f"{a} / {b}", answer=answer, type="除法")