"""题目管理模块 - 管理练习题文件"""
from typing import Optional, List
from .base import BaseComponent
from .data_manager import DataManager


class ExerciseManager(BaseComponent):
    """练习题管理器 - 负责管理和查看练习题文件"""
    
    def __init__(self, data_manager: DataManager = None):
        self._data_manager = data_manager or DataManager()
    
    def list_exercise_files(self) -> List[str]:
        """列出所有练习题文件"""
        return self._data_manager.list_files("exercises")
    
    def get_exercise_content(self, filename: str) -> Optional[str]:
        """获取练习题文件内容"""
        filepath = self._data_manager.get_file_path(filename)
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()
        except Exception as e:
            print(f"⚠️  读取失败: {e}")
            return None
    
    def run(self):
        """运行管理器交互界面"""
        print("\n【查看/选择题目】")
        print("-" * 30)
        
        files = self.list_exercise_files()
        if not files:
            print("⚠️  暂无题目文件，请先使用菜单1生成")
            input("\n按回车键返回...")
            return
        
        selected = self._select_file("题目文件", files)
        if selected:
            self._display_questions(selected)
        
        input("\n按回车键返回...")
    
    def _display_questions(self, filepath: str):
        """显示题目内容"""
        try:
            with open(filepath, "r", encoding="utf-8") as f:
                print("\n" + "=" * 40)
                print(f.read())
                print("=" * 40)
        except Exception as e:
            print(f"⚠️  读取失败: {e}")