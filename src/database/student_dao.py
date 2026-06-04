"""学生数据访问对象"""
from typing import List, Optional
from .db_connection import get_connection
from ..models import Student

class StudentDAO:
    """学生DAO类"""
    
    @staticmethod
    def add_student(name: str, class_name: str = None, grade: int = None) -> int:
        """添加学生"""
        conn = get_connection()
        cursor = conn.execute(
            "INSERT INTO students (name, class_name, grade) VALUES (?, ?, ?)",
            (name, class_name, grade)
        )
        conn.commit()
        return cursor.lastrowid
    
    @staticmethod
    def get_student_by_id(student_id: int) -> Optional[dict]:
        """根据ID获取学生"""
        conn = get_connection()
        cursor = conn.execute(
            "SELECT * FROM students WHERE student_id = ?",
            (student_id,)
        )
        row = cursor.fetchone()
        return dict(row) if row else None
    
    @staticmethod
    def get_all_students() -> List[dict]:
        """获取所有学生"""
        conn = get_connection()
        cursor = conn.execute("SELECT * FROM students ORDER BY student_id")
        return [dict(row) for row in cursor.fetchall()]
    
    @staticmethod
    def update_student(student_id: int, name: str = None, class_name: str = None, grade: int = None) -> bool:
        """更新学生信息"""
        conn = get_connection()
        updates = []
        params = []
        
        if name is not None:
            updates.append("name = ?")
            params.append(name)
        if class_name is not None:
            updates.append("class_name = ?")
            params.append(class_name)
        if grade is not None:
            updates.append("grade = ?")
            params.append(grade)
        
        if not updates:
            return False
        
        params.append(student_id)
        sql = f"UPDATE students SET {', '.join(updates)} WHERE student_id = ?"
        cursor = conn.execute(sql, tuple(params))
        conn.commit()
        return cursor.rowcount > 0
    
    @staticmethod
    def delete_student(student_id: int) -> bool:
        """删除学生"""
        conn = get_connection()
        cursor = conn.execute(
            "DELETE FROM students WHERE student_id = ?",
            (student_id,)
        )
        conn.commit()
        return cursor.rowcount > 0
    
    @staticmethod
    def search_students(name: str = None, class_name: str = None, grade: int = None) -> List[dict]:
        """搜索学生"""
        conn = get_connection()
        conditions = []
        params = []
        
        if name:
            conditions.append("name LIKE ?")
            params.append(f"%{name}%")
        if class_name:
            conditions.append("class_name LIKE ?")
            params.append(f"%{class_name}%")
        if grade:
            conditions.append("grade = ?")
            params.append(grade)
        
        if conditions:
            sql = f"SELECT * FROM students WHERE {' AND '.join(conditions)} ORDER BY student_id"
        else:
            sql = "SELECT * FROM students ORDER BY student_id"
        
        cursor = conn.execute(sql, tuple(params))
        return [dict(row) for row in cursor.fetchall()]