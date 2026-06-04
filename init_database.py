#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
口算系统数据库初始化脚本

运行此脚本将自动创建math.db数据库文件和所有数据表。
包含：
- 创建4张核心数据表
- 创建优化索引
- 插入初始测试数据
"""

import sqlite3
import os

# 数据库配置
DATABASE_NAME = "math.db"
DATA_DIR = "data"

def get_database_path() -> str:
    """获取数据库文件路径"""
    os.makedirs(DATA_DIR, exist_ok=True)
    return os.path.join(DATA_DIR, DATABASE_NAME)

def create_tables(conn: sqlite3.Connection):
    """创建所有数据表"""
    cursor = conn.cursor()
    
    # 学生表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            student_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            class_name TEXT,
            grade INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 题库表
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS questions (
            question_id INTEGER PRIMARY KEY AUTOINCREMENT,
            expression TEXT NOT NULL,
            answer INTEGER NOT NULL,
            type TEXT NOT NULL,
            difficulty INTEGER DEFAULT 1,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    
    # 答题记录表
    cursor.execute('''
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
    ''')
    
    # 成绩汇总表
    cursor.execute('''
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
    ''')
    
    print("✓ 数据表创建完成")

def create_indexes(conn: sqlite3.Connection):
    """创建优化索引"""
    cursor = conn.cursor()
    
    # 答题记录表索引
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_answer_student ON answer_records(student_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_answer_question ON answer_records(question_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_answer_wrong ON answer_records(is_correct)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_answer_time ON answer_records(answered_at)')
    
    # 成绩表索引
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_scores_student ON scores(student_id)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_scores_date ON scores(exam_date)')
    
    # 题目表索引
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_questions_type ON questions(type)')
    cursor.execute('CREATE INDEX IF NOT EXISTS idx_questions_difficulty ON questions(difficulty)')
    
    print("✓ 索引创建完成")

def insert_initial_data(conn: sqlite3.Connection):
    """插入初始测试数据"""
    cursor = conn.cursor()
    
    # 插入题目数据
    questions = [
        ('2 + 3', 5, '加法', 1),
        ('5 + 7', 12, '加法', 1),
        ('10 + 20', 30, '加法', 2),
        ('15 + 25', 40, '加法', 2),
        ('8 - 3', 5, '减法', 1),
        ('12 - 5', 7, '减法', 1),
        ('30 - 15', 15, '减法', 2),
        ('50 - 23', 27, '减法', 2),
        ('2 x 3', 6, '乘法', 1),
        ('5 x 6', 30, '乘法', 1),
        ('12 x 4', 48, '乘法', 2),
        ('15 x 6', 90, '乘法', 2),
        ('10 / 2', 5, '除法', 1),
        ('24 / 3', 8, '除法', 1),
        ('36 / 6', 6, '除法', 2),
        ('48 / 8', 6, '除法', 2),
    ]
    
    cursor.executemany('''
        INSERT OR IGNORE INTO questions (expression, answer, type, difficulty)
        VALUES (?, ?, ?, ?)
    ''', questions)
    
    # 插入学生数据
    students = [
        ('张三', '三年级一班', 3),
        ('李四', '三年级一班', 3),
        ('王五', '三年级二班', 3),
        ('赵六', '三年级二班', 3),
        ('钱七', '四年级一班', 4),
        ('孙八', '四年级一班', 4),
    ]
    
    cursor.executemany('''
        INSERT OR IGNORE INTO students (name, class_name, grade)
        VALUES (?, ?, ?)
    ''', students)
    
    print(f"✓ 插入了 {len(questions)} 道题目")
    print(f"✓ 插入了 {len(students)} 名学生")

def verify_database(conn: sqlite3.Connection):
    """验证数据库创建结果"""
    cursor = conn.cursor()
    
    # 检查表数量
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    tables = cursor.fetchall()
    table_names = [t[0] for t in tables]
    
    print(f"\n已创建的数据表: {table_names}")
    
    # 检查记录数
    cursor.execute("SELECT COUNT(*) FROM students")
    student_count = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM questions")
    question_count = cursor.fetchone()[0]
    
    print(f"学生记录数: {student_count}")
    print(f"题目记录数: {question_count}")
    
    # 检查索引
    cursor.execute("SELECT name FROM sqlite_master WHERE type='index'")
    indexes = cursor.fetchall()
    print(f"索引数量: {len(indexes)}")

def main():
    """主函数 - 初始化数据库"""
    print("=" * 60)
    print("    口算系统数据库初始化脚本")
    print("=" * 60)
    
    db_path = get_database_path()
    print(f"\n数据库文件: {os.path.abspath(db_path)}")
    
    try:
        # 连接数据库（不存在则自动创建）
        conn = sqlite3.connect(db_path)
        conn.execute("PRAGMA foreign_keys = ON")  # 启用外键约束
        
        print("\n开始创建数据表...")
        create_tables(conn)
        
        print("开始创建索引...")
        create_indexes(conn)
        
        print("开始插入初始数据...")
        insert_initial_data(conn)
        
        # 提交事务
        conn.commit()
        
        print("\n" + "=" * 60)
        print("数据库初始化完成！")
        print("=" * 60)
        
        # 验证结果
        verify_database(conn)
        
    except Exception as e:
        print(f"\n❌ 数据库初始化失败: {e}")
        if conn:
            conn.rollback()
        raise
    finally:
        if conn:
            conn.close()
            print("\n数据库连接已关闭")

if __name__ == "__main__":
    main()