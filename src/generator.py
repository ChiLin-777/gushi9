"""出题模块 - 批量生成练习题"""
import random
import os
from datetime import datetime


class QuestionGenerator:
    def __init__(self):
        self._data_dir = "data"
        self._ensure_data_dir()

    def _ensure_data_dir(self):
        if not os.path.exists(self._data_dir):
            os.makedirs(self._data_dir)

    def run(self):
        print("\n【批量生成练习题】")
        print("-" * 30)
        count = self._get_question_count()
        qtype = self._select_question_type()
        print(f"\n正在生成 {count} 道 {qtype} 练习题...")
        questions = self._generate_questions(count, qtype)
        self._save_to_file(questions)
        self._display_preview(questions)
        input("\n按回车键返回...")

    def _get_question_count(self):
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

    def _select_question_type(self):
        print("\n类型: 1加法 2减法 3乘法 4除法 5混合")
        type_map = {"1": "加法", "2": "减法", "3": "乘法", "4": "除法", "5": "混合运算"}
        while True:
            user_input = input("选择(1-5,默认5): ").strip()
            if not user_input:
                return "混合运算"
            if user_input in type_map:
                return type_map[user_input]
            print("⚠️  请输入 1-5 之间的数字")

    def _generate_questions(self, count, qtype):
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
            q["index"] = i + 1
            questions.append(q)
        return questions

    def _generate_addition(self):
        a = random.randint(1, 100)
        b = random.randint(1, 100)
        return {"type": "加法", "expression": f"{a} + {b}", "answer": a + b}

    def _generate_subtraction(self):
        a = random.randint(10, 100)
        b = random.randint(1, a)
        return {"type": "减法", "expression": f"{a} - {b}", "answer": a - b}

    def _generate_multiplication(self):
        a = random.randint(1, 9)
        b = random.randint(1, 9)
        return {"type": "乘法", "expression": f"{a} x {b}", "answer": a * b}

    def _generate_division(self):
        b = random.randint(1, 9)
        answer = random.randint(1, 9)
        a = b * answer
        return {"type": "除法", "expression": f"{a} / {b}", "answer": answer}

    def _generate_mixed(self):
        funcs = [self._generate_addition, self._generate_subtraction,
                 self._generate_multiplication, self._generate_division]
        return random.choice(funcs)()

    def _save_to_file(self, questions):
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"exercises_{timestamp}.txt"
        filepath = os.path.join(self._data_dir, filename)
        try:
            with open(filepath, "w", encoding="utf-8") as f:
                f.write("口算练习题\n" + "=" * 40 + "\n")
                for q in questions:
                    f.write(f"{q['index']:3d}. {q['expression']} = \n")
            print(f"\n✅ 已保存: {filepath}")
        except Exception as e:
            print(f"⚠️  保存失败: {e}")

    def _display_preview(self, questions):
        print(f"\n【预览（前5题）】")
        for q in questions[:5]:
            print(f"  {q['index']}. {q['expression']} = ? ({q['type']})")
        if len(questions) > 5:
            print(f"  ... 还有 {len(questions) - 5} 题")
