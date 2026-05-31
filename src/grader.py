"""批改模块"""
import os


class Grader:
    def __init__(self):
        self._data_dir = "data"

    def run(self):
        print("\n【批改文件答案】")
        print("-" * 30)
        exercise_file = self._select_file("题目", "exercises")
        if not exercise_file:
            input("\n按回车键返回..."); return
        answer_file = self._select_file("答案", "answers")
        if not answer_file:
            input("\n按回车键返回..."); return
        results = self._grade_files(exercise_file, answer_file)
        if results:
            self._display_results(results)
        input("\n按回车键返回...")

    def _select_file(self, label, prefix):
        files = self._list_files(prefix)
        if not files:
            print(f"⚠️  暂无{label}文件")
            return None
        print(f"\n【选择{label}】")
        for i, f in enumerate(files, 1):
            print(f"  {i} ➜ {f}")
        print("  0 ➜ 返回")
        while True:
            try:
                choice = int(input("选择: ").strip())
                if choice == 0: return None
                if 1 <= choice <= len(files):
                    return os.path.join(self._data_dir, files[choice - 1])
                print("⚠️  无效")
            except ValueError:
                print("⚠️  请输入数字")

    def _list_files(self, prefix):
        if not os.path.exists(self._data_dir): return []
        return sorted([f for f in os.listdir(self._data_dir)
                      if f.startswith(prefix) and f.endswith(".txt")], reverse=True)

    def _grade_files(self, exercise_file, answer_file):
        try:
            questions = self._load_exercises(exercise_file)
            answers = self._load_answers(answer_file)
            if not questions: return None
            total = len(questions)
            correct = wrong = 0
            details = []
            for i, q in enumerate(questions):
                user = answers.get(q["index"])
                is_correct = user == q["answer"]
                if is_correct: correct += 1
                else: wrong += 1
                details.append({"index": q["index"], "question": q["expression"],
                                "correct": q["answer"], "user": user, "is_correct": is_correct})
            accuracy = correct / total * 100 if total > 0 else 0
            return {"total": total, "correct": correct, "wrong": wrong,
                    "accuracy": accuracy, "details": details}
        except Exception as e:
            print(f"⚠️  批改失败: {e}")
            return None

    def _load_exercises(self, filepath):
        questions = []
        try:
            with open(filepath, "r", encoding="utf-8-sig") as f:
                for line in f:
                    line = line.strip()
                    if not line or "=" not in line or line.startswith("口算"): continue
                    parts = line.split(".")
                    if len(parts) < 2: continue
                    idx = int(parts[0].strip())
                    expr = parts[1].strip().rstrip("=").strip()
                    for op in ["+", "-", "x", "/"]:
                        if op in expr:
                            nums = expr.split(op)
                            a, b = int(nums[0].strip()), int(nums[1].strip())
                            if op == "+": ans = a + b
                            elif op == "-": ans = a - b
                            elif op == "x": ans = a * b
                            else: ans = a // b
                            questions.append({"index": idx, "expression": f"{a} {op} {b}", "answer": ans})
                            break
            return questions
        except: return []

    def _load_answers(self, filepath):
        answers = {}
        try:
            with open(filepath, "r", encoding="utf-8-sig") as f:
                for line in f:
                    line = line.strip()
                    if not line: continue
                    if ":" in line:
                        parts = line.split(":")
                        if len(parts) >= 2:
                            idx_str = parts[0].strip().lstrip("\ufeff")
                            answers[int(idx_str)] = int(parts[1].strip())
            return answers
        except: return {}

    def _display_results(self, results):
        print("\n【批改结果】")
        print("=" * 40)
        print(f"  总题数: {results['total']}")
        print(f"  正确数: {results['correct']} ✅")
        print(f"  错误数: {results['wrong']} ❌")
        print(f"  正确率: {results['accuracy']:.1f}%")
        print("=" * 40)
        wrong_list = [d for d in results["details"] if not d["is_correct"]]
        if wrong_list:
            print("\n【错题】")
            for d in wrong_list[:5]:
                user_str = str(d["user"]) if d["user"] else "未答"
                print(f"  {d['index']}. {d['question']} | 正确答案:{d['correct']} 你的:{user_str}")
