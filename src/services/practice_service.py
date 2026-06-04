"""练习服务模块 - 提供交互式练习服务"""
import random
import time
from typing import List, Dict
from ..interfaces import IQuestionGenerator, IStatistician
from ..models import Question


class PracticeService:
    """交互式练习服务 - 负责管理练习会话"""
    
    def __init__(self, generator: IQuestionGenerator = None, statistician: IStatistician = None):
        self._generator = generator
        self._statistician = statistician
        self._question_count = 10
        self._max_num = 10
        self._operations = ["+", "-", "x", "/"]
    
    def configure(self, difficulty: int = 1):
        """配置练习难度"""
        level_map = {1: 10, 2: 20, 3: 100}
        self._max_num = level_map.get(difficulty, 10)
    
    def set_question_count(self, count: int):
        """设置题目数量"""
        self._question_count = max(10, min(50, count))
    
    def generate_questions(self) -> List[Dict]:
        """生成练习题目"""
        questions = []
        for _ in range(self._question_count):
            op = random.choice(self._operations)
            a, b, answer = self._generate_operation(op)
            questions.append({
                "expression": f"{a} {op} {b}",
                "answer": answer,
                "operation": op
            })
        return questions
    
    def _generate_operation(self, op: str):
        """生成单个运算"""
        if op == "+":
            a = random.randint(1, self._max_num)
            b = random.randint(1, self._max_num)
            return a, b, a + b
        elif op == "-":
            a = random.randint(self._max_num // 2, self._max_num)
            b = random.randint(1, a)
            return a, b, a - b
        elif op == "x":
            a = random.randint(1, min(9, self._max_num))
            b = random.randint(1, min(9, self._max_num))
            return a, b, a * b
        else:
            b = random.randint(1, min(9, self._max_num))
            answer = random.randint(1, min(9, self._max_num))
            return b * answer, b, answer
    
    def validate_answer(self, user_input: str) -> Optional[int]:
        """验证用户输入"""
        user_input = user_input.strip()
        if not user_input:
            return None
        try:
            return int(user_input)
        except ValueError:
            return None
    
    def check_answer(self, question: Dict, user_answer: int) -> bool:
        """检查答案是否正确"""
        return user_answer == question["answer"]
    
    def record_practice(self, correct_count: int, elapsed: float):
        """记录练习结果"""
        if self._statistician:
            self._statistician.record_practice(correct_count, self._question_count, elapsed)
    
    def calculate_accuracy(self, correct_count: int) -> float:
        """计算正确率"""
        return correct_count / self._question_count * 100