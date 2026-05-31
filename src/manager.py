"""题目管理模块"""
import os


class ExerciseManager:
    def __init__(self):
        self._data_dir = "data"

    def run(self):
        print("\n【查看/选择题目】")
        print("-" * 30)
        files = self._list_question_files()
        if not files:
            print("⚠️  暂无题目文件，请先使用菜单1生成")
            input("\n按回车键返回...")
            return
        selected = self._select_file(files)
        if selected:
            self._display_questions(selected)
        input("\n按回车键返回...")

    def _list_question_files(self):
        if not os.path.exists(self._data_dir):
            return []
        return sorted([f for f in os.listdir(self._data_dir)
                      if f.startswith("exercises") and f.endswith(".txt")], reverse=True)

    def _select_file(self, files):
        print("\n【可用文件】")
        for i, f in enumerate(files, 1):
            print(f"  {i} ➜ {f}")
        print("  0 ➜ 返回")
        while True:
            try:
                choice = int(input("选择: ").strip())
                if choice == 0:
                    return None
                if 1 <= choice <= len(files):
                    return os.path.join(self._data_dir, files[choice - 1])
                print("⚠️  无效编号")
            except ValueError:
                print("⚠️  请输入数字")

    def _display_questions(self, filepath):
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                print("\n" + "=" * 40)
                print(f.read())
                print("=" * 40)
        except Exception as e:
            print(f"⚠️  读取失败: {e}")
