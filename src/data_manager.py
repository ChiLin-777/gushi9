"""数据管理器模块 - 统一数据访问层"""
import os
import json
from datetime import datetime
from typing import List, Optional, Dict
from .models import Question, PracticeRecord


class DataManager:
    """统一数据访问管理器"""
    
    def __init__(self, base_dir: str = "data"):
        self._base_dir = base_dir
        self._ensure_dir()
    
    def _ensure_dir(self):
        """确保数据目录存在"""
        if not os.path.exists(self._base_dir):
            os.makedirs(self._base_dir)
    
    def save_questions(self, questions: List[Question], filename: Optional[str] = None) -> str:
        """保存题目列表到文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"exercises_{timestamp}.txt"
        
        filepath = os.path.join(self._base_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("口算练习题\n" + "=" * 40 + "\n")
            for q in questions:
                f.write(f"{q.index:3d}. {q.expression} = \n")
        
        return filepath
    
    def load_questions(self, filepath: str) -> List[Question]:
        """从文件加载题目"""
        questions = []
        try:
            with open(filepath, "r", encoding="utf-8-sig") as f:
                for line in f:
                    line = line.strip()
                    if not line or "=" not in line or line.startswith("口算"):
                        continue
                    parts = line.split(".")
                    if len(parts) < 2:
                        continue
                    idx = int(parts[0].strip())
                    expr = parts[1].strip().rstrip("=").strip()
                    for op in ["+", "-", "x", "/"]:
                        if op in expr:
                            nums = expr.split(op)
                            a, b = int(nums[0].strip()), int(nums[1].strip())
                            if op == "+":
                                ans = a + b
                            elif op == "-":
                                ans = a - b
                            elif op == "x":
                                ans = a * b
                            else:
                                ans = a // b
                            questions.append(Question(
                                index=idx,
                                expression=f"{a} {op} {b}",
                                answer=ans,
                                type=self._op_to_type(op)
                            ))
                            break
        except Exception:
            pass
        return questions
    
    def save_answers(self, answers: Dict[int, int], filename: Optional[str] = None) -> str:
        """保存答案到文件"""
        if filename is None:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"answers_{timestamp}.txt"
        
        filepath = os.path.join(self._base_dir, filename)
        with open(filepath, "w", encoding="utf-8") as f:
            for idx, answer in sorted(answers.items()):
                f.write(f"{idx}: {answer}\n")
        
        return filepath
    
    def load_answers(self, filepath: str) -> Dict[int, int]:
        """从文件加载答案"""
        answers = {}
        try:
            with open(filepath, "r", encoding="utf-8-sig") as f:
                for line in f:
                    line = line.strip()
                    if not line or ":" not in line:
                        continue
                    parts = line.split(":")
                    if len(parts) >= 2:
                        idx_str = parts[0].strip().lstrip("\ufeff")
                        answers[int(idx_str)] = int(parts[1].strip())
        except Exception:
            pass
        return answers
    
    def list_files(self, prefix: str) -> List[str]:
        """列出指定前缀的文件"""
        if not os.path.exists(self._base_dir):
            return []
        return sorted(
            [f for f in os.listdir(self._base_dir) 
             if f.startswith(prefix) and f.endswith(".txt")],
            reverse=True
        )
    
    def get_file_path(self, filename: str) -> str:
        """获取文件完整路径"""
        return os.path.join(self._base_dir, filename)
    
    def save_practice_record(self, record: PracticeRecord) -> None:
        """保存练习记录"""
        history = self._load_history()
        history.append({
            "timestamp": record.timestamp,
            "correct": record.correct,
            "total": record.total,
            "accuracy": record.accuracy,
            "elapsed": record.elapsed
        })
        self._save_history(history)
    
    def _load_history(self) -> List[Dict]:
        """加载历史记录"""
        history_file = os.path.join(self._base_dir, "history.json")
        if not os.path.exists(history_file):
            return []
        try:
            with open(history_file, "r", encoding="utf-8") as f:
                return json.load(f)
        except Exception:
            return []
    
    def _save_history(self, history: List[Dict]) -> None:
        """保存历史记录"""
        history_file = os.path.join(self._base_dir, "history.json")
        with open(history_file, "w", encoding="utf-8") as f:
            json.dump(history, f, ensure_ascii=False, indent=2)
    
    def get_history(self) -> List[PracticeRecord]:
        """获取练习历史记录"""
        history = self._load_history()
        return [PracticeRecord(**record) for record in history]
    
    @staticmethod
    def _op_to_type(op: str) -> str:
        """操作符转类型名称"""
        op_map = {"+": "加法", "-": "减法", "x": "乘法", "/": "除法"}
        return op_map.get(op, "未知")