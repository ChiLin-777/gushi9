"""出题模块 - 生成口算练习题"""
import random
from typing import List
from .base import BaseComponent
from .models import Question
from .data_manager import DataManager


class QuestionGenerator(BaseComponent):
    """题目生成器 - 负责生成各类口算题目"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
    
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
        
        gen_funcs = {
            "加法": self._generate_addition,
            "减法": self._generate_subtraction,
            "乘法": self._generate_multiplication,
            "除法": self._generate_division,
            "混合运算": self._generate_mixed,
        }
        
        gen_func = gen_funcs.get(qtype, self._generate_mixed)
        questions = []
        
        for i in range(count):
            q = gen_func()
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
        return Question(
            index=0,
            expression=f"{a} + {b}",
            answer=a + b,
            type="加法"
        )
    
    def _generate_subtraction(self) -> Question:
        """生成减法题"""
        a = random.randint(10, 100)
        b = random.randint(1, a)
        return Question(
            index=0,
            expression=f"{a} - {b}",
            answer=a - b,
            type="减法"
        )
    
    def _generate_multiplication(self) -> Question:
        """生成乘法题"""
        a = random.randint(1, 9)
        b = random.randint(1, 9)
        return Question(
            index=0,
            expression=f"{a} x {b}",
            answer=a * b,
            type="乘法"
        )
    
    def _generate_division(self) -> Question:
        """生成除法题"""
        b = random.randint(1, 9)
        answer = random.randint(1, 9)
        a = b * answer
        return Question(
            index=0,
            expression=f"{a} / {b}",
            answer=answer,
            type="除法"
        )
    
    def _generate_mixed(self) -> Question:
        """随机生成混合运算题"""
        funcs = [
            self._generate_addition,
            self._generate_subtraction,
            self._generate_multiplication,
            self._generate_division
        ]
        return random.choice(funcs)()
    
    def run(self):
        """运行生成器交互界面"""
        print("\n【批量生成练习题】")
        print("-" * 30)
        
        count = self._get_question_count()
        qtype = self._select_question_type()
        
        print(f"\n正在生成 {count} 道 {qtype} 练习题...")
        questions = self.generate(count, qtype)
        filepath = self.save_questions(questions)
        
        self._display_preview(questions)
        print(f"\n✅ 已保存: {filepath}")
        
        input("\n按回车键返回...")
    
    def _get_question_count(self) -> int:
        """获取用户输入的题目数量"""
        while True:
            user_input = input("题目数量(10-50,默认20): ").strip()
            if not user_input:
                return 20
            try:
                count = int(user_input)
                if 10 <= count <= 50:
                    return count
                print("⚠️  数量应在 10-50 之间")
            except ValueError:
                print("⚠️  请输入有效数字")
    
    def _select_question_type(self) -> str:
        """选择题目类型"""
        print("\n类型: 1加法 2减法 3乘法 4除法 5混合")
        type_map = {"1": "加法", "2": "减法", "3": "乘法", "4": "除法", "5": "混合运算"}
        while True:
            user_input = input("选择(1-5,默认5): ").strip()
            if not user_input:
                return "混合运算"
            if user_input in type_map:
                return type_map[user_input]
            print("⚠️  请输入 1-5 之间的数字")
    
    def _display_preview(self, questions: List[Question]):
        """预览题目"""
        print(f"\n【预览（前5题）】")
        for q in questions[:5]:
            print(f"  {q.index}. {q.expression} = ? ({q.type})")
        if len(questions) > 5:
            print(f"  ... 还有 {len(questions) - 5} 题")