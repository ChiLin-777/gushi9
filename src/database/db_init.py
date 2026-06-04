"""数据库初始化模块 - 创建数据库表结构"""
from .db_connection import get_connection

def init_database():
    """初始化数据库表结构"""
    sql_statements = [
        """
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            class_name TEXT,
            grade INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            expression TEXT NOT NULL,
            answer INTEGER NOT NULL,
            type TEXT NOT NULL,
            difficulty INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS answer_records (
            record_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            question_id INTEGER NOT NULL,
            user_answer INTEGER,
            is_correct BOOLEAN NOT NULL DEFAULT 0,
            answered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
            FOREIGN KEY (question_id) REFERENCES questions(question_id) ON DELETE CASCADE
        )
        """,
        """
        CREATE TABLE IF NOT EXISTS scores (
            score_id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id INTEGER NOT NULL,
            total_questions INTEGER NOT NULL,
            correct_count INTEGER NOT NULL,
            wrong_count INTEGER NOT NULL,
            accuracy REAL NOT NULL,
            elapsed_time REAL NOT NULL,
            exam_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
        )
        """,
        """CREATE INDEX IF NOT EXISTS idx_answer_student ON answer_records(student_id)""",
        """CREATE INDEX IF NOT EXISTS idx_answer_question ON answer_records(question_id)""",
        """CREATE INDEX IF NOT EXISTS idx_answer_wrong ON answer_records(is_correct)""",
        """CREATE INDEX IF NOT EXISTS idx_answer_time ON answer_records(answered_at)""",
        """CREATE INDEX IF NOT EXISTS idx_scores_student ON scores(student_id)""",
        """CREATE INDEX IF NOT EXISTS idx_scores_date ON scores(exam_date)""",
        """CREATE INDEX IF NOT EXISTS idx_questions_type ON questions(type)""",
        """CREATE INDEX IF NOT EXISTS idx_questions_difficulty ON questions(difficulty)"""
    ]
    
    conn = get_connection()
    try:
        for sql in sql_statements:
            conn.execute(sql)
        conn.commit()
        print("数据库表结构初始化完成")
    except Exception as e:
        print(f"数据库初始化失败: {e}")
        conn.rollback()
        raise