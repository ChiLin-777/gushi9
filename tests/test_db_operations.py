#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库操作单元测试

测试内容：
1. 学生增删改查
2. 题目增删改查
3. 答题记录增删改查
4. 成绩记录增删改查
5. 错题统计校验
"""

import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.database.db_util import DBUtil, DatabaseError
from src.database.db_init import init_database


@pytest.fixture(scope="module")
def db():
    """数据库连接fixture"""
    init_database()
    db = DBUtil.get_instance()
    yield db


@pytest.fixture(scope="function")
def test_student(db):
    """测试学生fixture"""
    student_id = db.insert("students", {
        "name": "测试学生",
        "class_name": "测试班级",
        "grade": 3
    })
    yield student_id
    db.delete("students", "student_id = ?", (student_id,))


@pytest.fixture(scope="function")
def test_question(db):
    """测试题目fixture"""
    question_id = db.insert("questions", {
        "expression": "99 + 1",
        "answer": 100,
        "type": "加法",
        "difficulty": 1
    })
    yield question_id
    db.delete("questions", "question_id = ?", (question_id,))


@pytest.fixture(scope="function")
def test_score(db, test_student):
    """测试成绩fixture"""
    score_id = db.insert("scores", {
        "student_id": test_student,
        "total_questions": 10,
        "correct_count": 8,
        "wrong_count": 2,
        "accuracy": 80.0,
        "elapsed_time": 60.0
    })
    yield score_id
    db.delete("scores", "score_id = ?", (score_id,))


class TestStudentOperations:
    """学生操作测试类"""

    def test_insert_student(self, db):
        """测试新增学生"""
        student_id = db.insert("students", {
            "name": "测试学生A",
            "class_name": "三年级一班",
            "grade": 3
        })
        assert student_id > 0
        
        student = db.fetch_one("SELECT * FROM students WHERE student_id = ?", (student_id,))
        assert student["name"] == "测试学生A"
        assert student["class_name"] == "三年级一班"
        assert student["grade"] == 3
        
        db.delete("students", "student_id = ?", (student_id,))

    def test_get_student(self, db, test_student):
        """测试获取学生"""
        student = db.fetch_one("SELECT * FROM students WHERE student_id = ?", (test_student,))
        assert student is not None
        assert student["student_id"] == test_student
        assert student["name"] == "测试学生"

    def test_update_student(self, db, test_student):
        """测试更新学生"""
        result = db.update("students", {"name": "修改后的学生", "class_name": "四年级二班"}, 
                          "student_id = ?", (test_student,))
        assert result == 1
        
        student = db.fetch_one("SELECT * FROM students WHERE student_id = ?", (test_student,))
        assert student["name"] == "修改后的学生"
        assert student["class_name"] == "四年级二班"

    def test_delete_student(self, db):
        """测试删除学生"""
        student_id = db.insert("students", {"name": "临时学生", "class_name": "测试班", "grade": 2})
        assert student_id > 0
        
        result = db.delete("students", "student_id = ?", (student_id,))
        assert result == 1
        
        student = db.fetch_one("SELECT * FROM students WHERE student_id = ?", (student_id,))
        assert student is None

    def test_list_students(self, db):
        """测试列出学生"""
        students = db.fetch_all("SELECT * FROM students ORDER BY student_id LIMIT 5")
        assert isinstance(students, list)


class TestQuestionOperations:
    """题目操作测试类"""

    def test_insert_question(self, db):
        """测试新增题目"""
        question_id = db.insert("questions", {
            "expression": "100 - 50",
            "answer": 50,
            "type": "减法",
            "difficulty": 2
        })
        assert question_id > 0
        
        question = db.fetch_one("SELECT * FROM questions WHERE question_id = ?", (question_id,))
        assert question["expression"] == "100 - 50"
        assert question["answer"] == 50
        assert question["type"] == "减法"
        
        db.delete("questions", "question_id = ?", (question_id,))

    def test_get_question(self, db, test_question):
        """测试获取题目"""
        question = db.fetch_one("SELECT * FROM questions WHERE question_id = ?", (test_question,))
        assert question is not None
        assert question["expression"] == "99 + 1"
        assert question["answer"] == 100

    def test_update_question(self, db, test_question):
        """测试更新题目"""
        result = db.update("questions", {"expression": "100 + 200", "answer": 300}, 
                          "question_id = ?", (test_question,))
        assert result == 1
        
        question = db.fetch_one("SELECT * FROM questions WHERE question_id = ?", (test_question,))
        assert question["expression"] == "100 + 200"
        assert question["answer"] == 300

    def test_delete_question(self, db):
        """测试删除题目"""
        question_id = db.insert("questions", {"expression": "5 x 5", "answer": 25, "type": "乘法", "difficulty": 1})
        result = db.delete("questions", "question_id = ?", (question_id,))
        assert result == 1
        
        question = db.fetch_one("SELECT * FROM questions WHERE question_id = ?", (question_id,))
        assert question is None

    def test_get_questions_by_type(self, db):
        """测试按类型获取题目"""
        questions = db.fetch_all("SELECT * FROM questions WHERE type = ?", ("加法",))
        assert isinstance(questions, list)
        for q in questions:
            assert q["type"] == "加法"


class TestAnswerRecordOperations:
    """答题记录操作测试类"""

    def test_insert_answer_record(self, db, test_student, test_question):
        """测试新增答题记录"""
        record_id = db.insert("answer_records", {
            "student_id": test_student,
            "question_id": test_question,
            "user_answer": 100,
            "is_correct": 1
        })
        assert record_id > 0
        
        record = db.fetch_one("SELECT * FROM answer_records WHERE record_id = ?", (record_id,))
        assert record["student_id"] == test_student
        assert record["question_id"] == test_question
        assert record["user_answer"] == 100
        assert record["is_correct"] == 1
        
        db.delete("answer_records", "record_id = ?", (record_id,))

    def test_insert_wrong_answer(self, db, test_student, test_question):
        """测试新增错题记录"""
        record_id = db.insert("answer_records", {
            "student_id": test_student,
            "question_id": test_question,
            "user_answer": 99,  # 错误答案
            "is_correct": 0
        })
        assert record_id > 0
        
        record = db.fetch_one("SELECT * FROM answer_records WHERE record_id = ?", (record_id,))
        assert record["is_correct"] == 0
        
        db.delete("answer_records", "record_id = ?", (record_id,))


class TestScoreOperations:
    """成绩操作测试类"""

    def test_insert_score(self, db, test_student):
        """测试新增成绩"""
        score_id = db.insert("scores", {
            "student_id": test_student,
            "total_questions": 20,
            "correct_count": 15,
            "wrong_count": 5,
            "accuracy": 75.0,
            "elapsed_time": 120.0
        })
        assert score_id > 0
        
        score = db.fetch_one("SELECT * FROM scores WHERE score_id = ?", (score_id,))
        assert score["student_id"] == test_student
        assert score["accuracy"] == 75.0
        assert score["elapsed_time"] == 120.0
        
        db.delete("scores", "score_id = ?", (score_id,))

    def test_get_student_scores(self, db, test_student, test_score):
        """测试获取学生成绩"""
        scores = db.fetch_all("SELECT * FROM scores WHERE student_id = ? ORDER BY exam_date DESC", (test_student,))
        assert len(scores) >= 1
        assert scores[0]["student_id"] == test_student

    def test_score_statistics(self, db, test_student):
        """测试成绩统计"""
        db.insert("scores", {
            "student_id": test_student,
            "total_questions": 10,
            "correct_count": 7,
            "wrong_count": 3,
            "accuracy": 70.0,
            "elapsed_time": 50.0
        })
        
        stats = db.fetch_one("""
            SELECT COUNT(*) as count, AVG(accuracy) as avg_accuracy, MAX(accuracy) as max_accuracy
            FROM scores WHERE student_id = ?
        """, (test_student,))
        
        assert stats["count"] >= 1
        assert stats["avg_accuracy"] >= 0
        assert stats["max_accuracy"] >= 0


class TestWrongQuestionStatistics:
    """错题统计测试类"""

    def test_wrong_count_statistics(self, db, test_student, test_question):
        """测试错题数量统计"""
        # 插入正确答题记录
        db.insert("answer_records", {
            "student_id": test_student,
            "question_id": test_question,
            "user_answer": 100,
            "is_correct": 1
        })
        
        # 插入错误答题记录
        db.insert("answer_records", {
            "student_id": test_student,
            "question_id": test_question,
            "user_answer": 99,
            "is_correct": 0
        })
        
        wrong_count = db.fetch_value("""
            SELECT COUNT(*) FROM answer_records 
            WHERE student_id = ? AND is_correct = 0
        """, (test_student,))
        
        assert wrong_count == 1

    def test_wrong_by_type_statistics(self, db, test_student):
        """测试按类型统计错题"""
        # 插入不同类型的错题
        add_q_id = db.insert("questions", {"expression": "1 + 1", "answer": 2, "type": "加法", "difficulty": 1})
        sub_q_id = db.insert("questions", {"expression": "5 - 2", "answer": 3, "type": "减法", "difficulty": 1})
        
        db.insert("answer_records", {"student_id": test_student, "question_id": add_q_id, "user_answer": 3, "is_correct": 0})
        db.insert("answer_records", {"student_id": test_student, "question_id": sub_q_id, "user_answer": 2, "is_correct": 0})
        db.insert("answer_records", {"student_id": test_student, "question_id": add_q_id, "user_answer": 1, "is_correct": 0})
        
        stats = db.fetch_all("""
            SELECT q.type, COUNT(*) as wrong_count
            FROM answer_records ar
            JOIN questions q ON ar.question_id = q.question_id
            WHERE ar.is_correct = 0 AND ar.student_id = ?
            GROUP BY q.type
            ORDER BY wrong_count DESC
        """, (test_student,))
        
        assert len(stats) >= 2
        stats_dict = {s["type"]: s["wrong_count"] for s in stats}
        assert stats_dict.get("加法") == 2
        assert stats_dict.get("减法") == 1
        
        db.delete("answer_records", "question_id IN (?, ?)", (add_q_id, sub_q_id))
        db.delete("questions", "question_id IN (?, ?)", (add_q_id, sub_q_id))

    def test_high_frequency_wrong_questions(self, db):
        """测试高频错题统计"""
        # 获取现有题目
        questions = db.fetch_all("SELECT question_id, type FROM questions LIMIT 3")
        if len(questions) < 2:
            pytest.skip("需要至少2道题目进行测试")
        
        q1_id, q2_id = questions[0]["question_id"], questions[1]["question_id"]
        
        # 插入多条错题记录
        for i in range(5):
            db.insert("answer_records", {"student_id": 1, "question_id": q1_id, "user_answer": 0, "is_correct": 0})
        
        for i in range(3):
            db.insert("answer_records", {"student_id": 2, "question_id": q1_id, "user_answer": 0, "is_correct": 0})
        
        for i in range(2):
            db.insert("answer_records", {"student_id": 1, "question_id": q2_id, "user_answer": 0, "is_correct": 0})
        
        # 统计高频错题
        high_freq = db.fetch_all("""
            SELECT q.question_id, q.expression, COUNT(*) as wrong_count
            FROM answer_records ar
            JOIN questions q ON ar.question_id = q.question_id
            WHERE ar.is_correct = 0
            GROUP BY q.question_id
            ORDER BY wrong_count DESC
            LIMIT 5
        """)
        
        assert len(high_freq) >= 1
        assert high_freq[0]["wrong_count"] >= high_freq[-1]["wrong_count"]


class TestDataIntegrity:
    """数据完整性测试类"""

    def test_score_consistency(self, db, test_student):
        """测试成绩一致性"""
        score_id = db.insert("scores", {
            "student_id": test_student,
            "total_questions": 10,
            "correct_count": 6,
            "wrong_count": 4,
            "accuracy": 60.0,
            "elapsed_time": 30.0
        })
        
        score = db.fetch_one("SELECT * FROM scores WHERE score_id = ?", (score_id,))
        assert score["correct_count"] + score["wrong_count"] == score["total_questions"]
        assert score["accuracy"] == (score["correct_count"] / score["total_questions"]) * 100
        
        db.delete("scores", "score_id = ?", (score_id,))

    def test_transaction_rollback(self, db):
        """测试事务回滚"""
        try:
            with db:
                db.insert("students", {"name": "事务测试学生", "class_name": "测试班", "grade": 3})
                raise ValueError("测试回滚")
        except ValueError:
            pass
        
        student = db.fetch_one("SELECT * FROM students WHERE name = ?", ("事务测试学生",))
        assert student is None


if __name__ == "__main__":
    pytest.main([__file__, "-v"])