"""交互式练习模块 - 小明专用练习模式"""
import random
import time
from .base import BaseComponent
from .generator import QuestionGenerator
from .statistic import Statistician


class InteractivePractice(BaseComponent):
    """交互式练习会话 - 负责小明的口算练习"""
    
    def __init__(self, generator: QuestionGenerator = None, statistician: Statistician = None):
        self._generator = generator or QuestionGenerator()
        self._statistician = statistician or Statistician()
        self._question_count = 10
        self._max_num = 10
        self._operations = ["+", "-", "x", "/"]
    
    def configure(self, difficulty: int = 1):
        """
        配置练习难度
        
        Args:
            difficulty: 难度等级 1-3
        """
        level_map = {1: 10, 2: 20, 3: 100}
        self._max_num = level_map.get(difficulty, 10)
    
    def _generate_questions(self) -> list:
        """生成练习题目（根据难度）"""
        questions = []
        for _ in range(self._question_count):
            op = random.choice(self._operations)
            a, b, answer = self._generate_operation(op)
            questions.append({
                "expression": f"{a} {op} {b}",
                "answer": answer,
                "op": op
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
        else:  # division
            b = random.randint(1, min(9, self._max_num))
            answer = random.randint(1, min(9, self._max_num))
            return b * answer, b, answer
    
    def _get_user_answer(self) -> int:
        """获取用户答案"""
        while True:
            try:
                user_input = input("请输入答案: ").strip()
                if not user_input:
                    print("⚠️  不能为空")
                    continue
                return int(user_input)
            except ValueError:
                print("⚠️  请输入整数")
    
    def _show_results(self, correct_count: int, elapsed: float):
        """显示练习结果"""
        accuracy = correct_count / self._question_count * 100
        
        print("\n" + "=" * 40)
        print("          练习结果")
        print("=" * 40)
        print(f"  正确数量: {correct_count} 道 ✅")
        print(f"  错误数量: {self._question_count - correct_count} 道 ❌")
        print(f"  正确率:   {accuracy:.1f}%")
        print(f"  用时:     {int(elapsed // 60)}分{int(elapsed % 60):02d}秒")
        print("=" * 40)
        
        if accuracy >= 90:
            print("\n🌟 太棒了！继续保持！")
        elif accuracy >= 70:
            print("\n👍 不错的成绩，继续加油！")
        else:
            print("\n💪 多多练习，你会越来越好！")
        
        self._statistician.record_practice(correct_count, self._question_count, elapsed)
    
    def run(self):
        """运行练习会话"""
        print("\n" + "=" * 40)
        print("        交互式口算练习 [★小明专用★]")
        print("=" * 40)
        
        self._configure_practice()
        self._start_practice()
        
        input("\n按回车键返回...")
    
    def _configure_practice(self):
        """配置练习参数"""
        print("\n【难度】 1简单 2中等 3困难")
        level_map = {"1": 10, "2": 20, "3": 100}
        
        while True:
            user_input = input("选择(1-3,默认1): ").strip()
            if not user_input:
                self._max_num = 10
                break
            if user_input in level_map:
                self._max_num = level_map[user_input]
                break
            print("⚠️  请输入 1-3")
    
    def _start_practice(self):
        """开始练习"""
        questions = self._generate_questions()
        answers = []
        correct_count = 0
        start_time = time.time()
        
        print("\n" + "=" * 40)
        print("          练习开始！")
        print("=" * 40)
        
        for i, q in enumerate(questions, 1):
            print(f"\n第 {i}/{self._question_count} 题: {q['expression']} = ?")
            user_answer = self._get_user_answer()
            
            is_correct = user_answer == q["answer"]
            answers.append(user_answer)
            
            if is_correct:
                correct_count += 1
                print("  ✅ 正确！")
            else:
                print(f"  ❌ 错误！正确答案: {q['answer']}")
        
        elapsed = time.time() - start_time
        self._show_results(correct_count, elapsed)