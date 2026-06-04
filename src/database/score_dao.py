"""成绩数据访问对象"""
from typing import List, Optional
from .db_connection import get_connection

class ScoreDAO:
    """成绩DAO类"""
    
    @staticmethod
    def add_score(student_id: int, total_questions: int, correct_count: int, 
                 wrong_count: int, accuracy: float, elapsed_time: float) -> int:
        """添加成绩记录"""
        conn = get_connection()
        cursor = conn.execute(
            """
            INSERT INTO scores (student_id, total_questions, correct_count, 
                              wrong_count, accuracy, elapsed_time)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (student_id, total_questions, correct_count, wrong_count, accuracy, elapsed_time)
        )
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def get_score_by_id(score_id: int) -> Optional[dict]:
        """根据ID获取成绩"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM scores WHERE score_id = ?",
            (score_id,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None
    
    @staticmethod
    def get_scores_by_student(student_id: int) -> List[dict]:
        """获取学生的成绩记录"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM scores WHERE student_id = ? ORDER BY exam_date DESC",
            (student_id,)
        )
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def get_all_scores() -> List[dict]:
        """获取所有成绩记录"""
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM scores ORDER BY exam_date DESC")
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def get_student_stats(student_id: int) -> dict:
        """获取学生成绩统计"""
        conn = get_connection()
        cursor = conn.execute(
            """
            SELECT 
                COUNT(*) as exam_count,
                AVG(accuracy) as avg_accuracy,
                MAX(accuracy) as best_accuracy,
                SUM(total_questions) as total_questions,
                SUM(correct_count) as total_correct
            FROM scores
            WHERE student_id = ?
            """,
            (student_id,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None
    
    @staticmethod
    def get_class_stats(class_name: str) -> dict:
        """获取班级成绩统计"""
        conn = get_connection()
        cursor = conn.execute(
            """
            SELECT 
                COUNT(DISTINCT s.student_id) as student_count,
                AVG(sc.accuracy) as avg_accuracy,
                MAX(sc.accuracy) as best_accuracy,
                SUM(sc.total_questions) as total_questions,
                SUM(sc.correct_count) as total_correct
            FROM scores sc
            JOIN students s ON sc.student_id = s.student_id
            WHERE s.class_name = ?
            """,
            (class_name,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None
    
    @staticmethod
    def delete_score(score_id: int) -> bool:
        """删除成绩记录"""
        conn = get_connection()
        cursor = conn.execute(
            "DELETE FROM scores WHERE score_id = ?",
            (score_id,)
        )
        conn.commit()
        return cursor.rowcount > 0