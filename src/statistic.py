"""统计模块"""
import os
import json
import datetime


class Statistician:
    def __init__(self):
        self._data_dir = "data"
        self._history_file = os.path.join(self._data_dir, "history.json")
        if not os.path.exists(self._data_dir):
            os.makedirs(self._data_dir)

    def run(self):
        print("\n【统计成绩】")
        print("-" * 30)
        history = self._load_history()
        if not history:
            print("⚠️  暂无记录，请先使用菜单6练习")
            input("\n按回车键返回..."); return
        self._show_overall_stats(history)
        self._show_detailed_history(history)
        input("\n按回车键返回...")

    def _load_history(self):
        if not os.path.exists(self._history_file): return []
        try:
            with open(self._history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except: return []

    def _save_history(self, history):
        try:
            with open(self._history_file, "w", encoding="utf-8") as f:
                json.dump(history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"⚠️  保存失败: {e}")

    def _add_record(self, correct, total, elapsed):
        history = self._load_history()
        record = {
            "timestamp": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "correct": correct, "total": total,
            "accuracy": round(correct / total * 100, 1),
            "elapsed": round(elapsed, 1)
        }
        history.append(record)
        self._save_history(history)

    def _show_overall_stats(self, history):
        total_papers = len(history)
        total_correct = sum(r["correct"] for r in history)
        total_questions = sum(r["total"] for r in history)
        avg_accuracy = total_correct / total_questions * 100 if total_questions > 0 else 0
        print("\n【总体统计】")
        print("=" * 40)
        print(f"  练习次数: {total_papers} 次")
        print(f"  总做题数: {total_questions} 题")
        print(f"  总正确数: {total_correct} 题")
        print(f"  平均正确率: {avg_accuracy:.1f}%")
        if history:
            best = max(history, key=lambda x: x["accuracy"])
            print(f"  最佳正确率: {best['accuracy']:.1f}%")
        print("=" * 40)

    def _show_detailed_history(self, history):
        print("\n【练习历史】")
        print("-" * 50)
        print(f"{'序号':^4} | {'时间':^18} | {'正确':^4} | {'正确率':^6}")
        print("-" * 50)
        for i, r in enumerate(history[-10:], 1):
            print(f"{i:^4} | {r['timestamp'][:19]:^18} | {r['correct']:^4} | {r['accuracy']:>5.1f}%")
        print("-" * 50)
