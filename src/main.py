"""
================================================
        口算练习管理系统 - 主入口
    Oral Arithmetic Practice System
    唯一程序入口点
================================================
"""
import sys
import argparse

from .generator import QuestionGenerator
from .manager import ExerciseManager
from .grader import Grader
from .statistic import Statistician
from .interactive import InteractivePractice
from .user_manager import UserManager


class App:
    """口算练习管理系统主应用"""
    
    VERSION = "2.0.0"

    def __init__(self):
        self._modules = {
            1: ("批量生成练习题", self._call_generator),
            2: ("查看/选择题目", self._call_manager),
            3: ("批改文件答案", self._call_grader),
            4: ("统计成绩", self._call_statistic),
            5: ("用户管理", self._call_user_manager),
            6: ("交互式口算练习", self._call_interactive),
        }

    def run(self):
        """运行主应用"""
        self._show_welcome()
        while True:
            self._show_menu()
            choice = self._get_valid_input()
            if choice is None:
                continue
            if choice == 0:
                if self._confirm_exit():
                    break
                continue
            self._execute_choice(choice)

    def _show_welcome(self):
        """显示欢迎信息"""
        print("\n" + "=" * 50)
        print("              口算练习管理系统")
        print(f"                    v{self.VERSION}")
        print("=" * 50)
        print("\n      [华经理] 请使用菜单 1-5 功能")
        print("      [小  明] 请使用菜单 6 进行练习")
        print("      [GUI模式] 使用 --gui 参数启动图形界面")

    def _show_menu(self):
        """显示功能菜单"""
        print("\n" + "-" * 50)
        print("【功能菜单】\n")
        print("  1 ➜ 批量生成练习题")
        print("  2 ➜ 查看/选择题目")
        print("  3 ➜ 批改文件答案")
        print("  4 ➜ 统计成绩")
        print("  5 ➜ 用户管理")
        print("  6 ➜ 交互式口算练习 [★小明专用★]")
        print("\n  0 ➜ 退出系统")
        print("-" * 50)

    def _get_valid_input(self):
        """获取有效的用户输入"""
        while True:
            try:
                user_input = input("\n请输入选项编号: ").strip()
                if not user_input:
                    print("⚠️  输入不能为空！")
                    continue
                if not user_input.isdigit():
                    print("⚠️  输入必须是数字！")
                    continue
                choice = int(user_input)
                if choice < 0 or choice > 6:
                    print("⚠️  输入必须在 0-6 之间！")
                    continue
                return choice
            except ValueError:
                print("⚠️  输入格式错误！")
            except KeyboardInterrupt:
                sys.exit(0)

    def _execute_choice(self, choice):
        """执行用户选择"""
        if choice in self._modules:
            name, func = self._modules[choice]
            print(f"\n正在进入: {name}...")
            func()

    def _confirm_exit(self):
        """确认退出"""
        print("\n确定要退出吗？ 1确认 2取消")
        while True:
            confirm = input("请选择: ").strip()
            if confirm == "1":
                return True
            elif confirm == "2":
                return False
            print("⚠️  请输入 1 或 2")

    def _call_generator(self):
        """调用生成器模块"""
        gen = QuestionGenerator()
        gen.run()

    def _call_manager(self):
        """调用管理器模块"""
        mgr = ExerciseManager()
        mgr.run()

    def _call_grader(self):
        """调用批改器模块"""
        grader = Grader()
        grader.run()

    def _call_statistic(self):
        """调用统计器模块"""
        stat = Statistician()
        stat.run()

    def _call_user_manager(self):
        """调用用户管理模块"""
        um = UserManager()
        um.run()

    def _call_interactive(self):
        """调用练习模块"""
        practice = InteractivePractice()
        practice.run()


def main():
    """主函数入口"""
    parser = argparse.ArgumentParser(description="口算练习管理系统")
    parser.add_argument('--gui', action='store_true', help='启动图形用户界面')
    args = parser.parse_args()
    
    if args.gui:
        from .gui.main_window import MainWindow
        app = MainWindow()
        app.run()
    else:
        app = App()
        app.run()
        print("\n感谢使用口算练习管理系统！再见！\n")


if __name__ == "__main__":
    main()