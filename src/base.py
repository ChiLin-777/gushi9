"""基础模块 - 定义基类和通用工具"""
import os
from abc import ABC, abstractmethod
from typing import Optional, List


class BaseComponent(ABC):
    """组件基类 - 提供通用功能"""
    
    def __init__(self, data_dir: str = "data"):
        self._data_dir = data_dir
        self._ensure_data_dir()
    
    def _ensure_data_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self._data_dir):
            os.makedirs(self._data_dir)
    
    @abstractmethod
    def run(self):
        """运行组件（子类必须实现）"""
        pass
    
    def _list_files(self, prefix: str) -> List[str]:
        """列出指定前缀的文件"""
        if not os.path.exists(self._data_dir):
            return []
        return sorted(
            [f for f in os.listdir(self._data_dir) 
             if f.startswith(prefix) and f.endswith(".txt")],
            reverse=True
        )
    
    def _select_file(self, label: str, files: List[str]) -> Optional[str]:
        """选择文件"""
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
                if choice == 0:
                    return None
                if 1 <= choice <= len(files):
                    return os.path.join(self._data_dir, files[choice - 1])
                print("⚠️  无效输入")
            except ValueError:
                print("⚠️  请输入数字")
    
    def _get_valid_input(self, prompt: str, min_val: int = None, max_val: int = None, default: int = None) -> int:
        """获取有效的整数输入"""
        while True:
            try:
                user_input = input(prompt).strip()
                if not user_input:
                    if default is not None:
                        return default
                    print("⚠️  输入不能为空！")
                    continue
                if not user_input.isdigit():
                    print("⚠️  输入必须是数字！")
                    continue
                value = int(user_input)
                if min_val is not None and value < min_val:
                    print(f"⚠️  输入必须大于等于 {min_val}")
                    continue
                if max_val is not None and value > max_val:
                    print(f"⚠️  输入必须小于等于 {max_val}")
                    continue
                return value
            except ValueError:
                print("⚠️  输入格式错误！")