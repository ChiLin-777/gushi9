"""答题记录数据访问对象"""
from typing import List, Optional
from .db_connection import get_connection

class AnswerRecordDAO:
    """答题记录DAO类"""
    
    @staticmethod
    def add_record(student_id: int, question_id: int, user_answer: int, is_correct: bool) -> int:
        """添加答题记录"""
        conn = get_connection()
        cursor = conn.execute(
            "INSERT INTO answer_records (student_id, question_id, user_answer, is_correct) VALUES (?, ?, ?, ?)",
            (student_id, question_id, user_answer, int(is_correct))
        )
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def get_record_by_id(record_id: int) -> Optional[dict]:
        """根据ID获取答题记录"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM answer_records WHERE record_id = ?",
            (record_id,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None
    
    @staticmethod
    def get_records_by_student(student_id: int) -> List[dict]:
        """获取学生的答题记录"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM answer_records WHERE student_id = ? ORDER BY answered_at DESC",
            (student_id,)
        )
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def get_wrong_records_by_student(student_id: int) -> List[dict]:
        """获取学生的错题记录"""
        conn = get_connection()
        cursor = conn.execute(
            """
            SELECT ar.*, q.expression, q.answer, q.type 
            FROM answer_records ar
            JOIN questions q ON ar.question_id = q.question_id
            WHERE ar.student_id = ? AND ar.is_correct = 0
            ORDER BY ar.answered_at DESC
            """,
            (student_id,)
        )
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def get_wrong_stats_by_type(student_id: int = None) -> dict:
        """统计错题类型分布"""
        conn = get_connection()
        
        if student_id:
            sql = """
                SELECT q.type, COUNT(*) as wrong_count
                FROM answer_records ar
                JOIN questions q ON ar.question_id = q.question_id
                WHERE ar.is_correct = 0 AND ar.student_id = ?
                GROUP BY q.type
            """
            params = (student_id,)
        else:
            sql = """
                SELECT q.type, COUNT(*) as wrong_count
                FROM answer_records ar
                JOIN questions q ON ar.question_id = q.question_id
                WHERE ar.is_correct = 0
                GROUP BY q.type
            """
            params = ()
        
        cursor = conn.execute(sql, params)
        return {row["type"]: row["wrong_count"] for row in cursor.fetchall()}
    
    @staticmethod
    def get_wrong_questions(limit: int = 10) -> List[dict]:
        """获取高频错题"""
        conn = get_connection()
        cursor = conn.execute(
            """
            SELECT q.question_id, q.expression, q.answer, q.type, COUNT(*) as wrong_count
            FROM answer_records ar
            JOIN questions q ON ar.question_id = q.question_id
            WHERE ar.is_correct = 0
            GROUP BY q.question_id
            ORDER BY wrong_count DESC
            LIMIT ?
            """,
            (limit,)
        )
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def delete_record(record_id: int) -> bool:
        """删除答题记录"""
        conn = get_connection()
        cursor = conn.execute(
            "DELETE FROM answer_records WHERE record_id = ?",
            (record_id,)
        )
        conn.commit()
        return cursor.rowcount > 0