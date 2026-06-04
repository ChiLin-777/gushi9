"""题目数据访问对象"""
from typing import List, Optional
from .db_connection import get_connection

class QuestionDAO:
    """题目DAO类"""
    
    @staticmethod
    def add_question(expression: str, answer: int, qtype: str, difficulty: int = 1) -> int:
        """添加题目"""
        conn = get_connection()
        cursor = conn.execute(
            "INSERT INTO questions (expression, answer, type, difficulty) VALUES (?, ?, ?, ?)",
            (expression, answer, qtype, difficulty)
        )
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def get_question_by_id(question_id: int) -> Optional[dict]:
        """根据ID获取题目"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM questions WHERE question_id = ?",
            (question_id,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None
    
    @staticmethod
    def get_all_questions() -> List[dict]:
        """获取所有题目"""
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM questions ORDER BY question_id")
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def get_questions_by_type(qtype: str) -> List[dict]:
        """按类型获取题目"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM questions WHERE type = ? ORDER BY question_id",
            (qtype,)
        )
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def update_question(question_id: int, expression: str = None, answer: int = None, 
                       qtype: str = None, difficulty: int = None) -> bool:
        """更新题目"""
        conn = get_connection()
        updates = []
        params = []
        
        if expression is not None:
            updates.append("expression = ?")
            params.append(expression)
        if answer is not None:
            updates.append("answer = ?")
            params.append(answer)
        if qtype is not None:
            updates.append("type = ?")
            params.append(qtype)
        if difficulty is not None:
            updates.append("difficulty = ?")
            params.append(difficulty)
        
        if not updates:
            return False
        
        params.append(question_id)
        sql = f"UPDATE questions SET {', '.join(updates)} WHERE question_id = ?"
        cursor = conn.execute(sql, tuple(params))
        conn.commit()
        return cursor.rowcount > 0
    
    @staticmethod
    def delete_question(question_id: int) -> bool:
        """删除题目"""
        conn = get_connection()
        cursor = conn.execute(
            "DELETE FROM questions WHERE question_id = ?",
            (question_id,)
        )
        conn.commit()
        return cursor.rowcount > 0
    
    @staticmethod
    def count_questions_by_type() -> dict:
        """按类型统计题目数量"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT type, COUNT(*) as count FROM questions GROUP BY type"
        )
        return {row["type"]: row["count"] for row in cursor.fetchall()}