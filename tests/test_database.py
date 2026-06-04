"""数据库模块单元测试"""
import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.database.db_init import init_database
from src.database.db_service import DatabaseService
from src.database.db_config import DBConfig

@pytest.fixture(scope="module")
def db_service():
    """数据库服务fixture"""
    init_database()
    service = DatabaseService()
    yield service

@pytest.fixture(scope="function")
def test_student(db_service):
    """测试学生fixture"""
    student_id = db_service.add_student("测试学生", "三年级一班", 3)
    yield student_id
    db_service.delete_student(student_id)

@pytest.fixture(scope="function")
def test_question(db_service):
    """测试题目fixture"""
    question_id = db_service.add_question("2 + 3", 5, "加法", 1)
    yield question_id

class TestStudentOperations:
    """学生操作测试类"""
    
    def test_add_student(self, db_service):
        """测试添加学生"""
        student_id = db_service.add_student("小明", "三年级一班", 3)
        assert student_id > 0
        student = db_service.get_student(student_id)
        assert student.name == "小明"
        assert student.class_name == "三年级一班"
        assert student.grade == 3
        db_service.delete_student(student_id)
    
    def test_get_student(self, db_service, test_student):
        """测试获取学生"""
        student = db_service.get_student(test_student)
        assert student is not None
        assert student.student_id == test_student
    
    def test_update_student(self, db_service, test_student):
        """测试更新学生"""
        result = db_service.update_student(test_student, name="小红", class_name="三年级二班")
        assert result is True
        student = db_service.get_student(test_student)
        assert student.name == "小红"
        assert student.class_name == "三年级二班"
    
    def test_delete_student(self, db_service):
        """测试删除学生"""
        student_id = db_service.add_student("临时学生", "一年级一班", 1)
        result = db_service.delete_student(student_id)
        assert result is True
        student = db_service.get_student(student_id)
        assert student is None

class TestQuestionOperations:
    """题目操作测试类"""
    
    def test_add_question(self, db_service):
        """测试添加题目"""
        question_id = db_service.add_question("5 + 5", 10, "加法", 1)
        assert question_id > 0
        question = db_service.get_question(question_id)
        assert question.expression == "5 + 5"
        assert question.answer == 10
        assert question.type == "加法"
    
    def test_get_question(self, db_service, test_question):
        """测试获取题目"""
        question = db_service.get_question(test_question)
        assert question is not None
        assert question.index == test_question
    
    def test_get_questions_by_type(self, db_service):
        """测试按类型获取题目"""
        db_service.add_question("10 - 3", 7, "减法", 1)
        questions = db_service.get_questions_by_type("减法")
        assert len(questions) >= 1
        for q in questions:
            assert q.type == "减法"

class TestAnswerRecordOperations:
    """答题记录操作测试类"""
    
    def test_add_answer_record(self, db_service, test_student, test_question):
        """测试添加答题记录"""
        record_id = db_service.add_answer_record(test_student, test_question, 5, True)
        assert record_id > 0
    
    def test_get_wrong_stats(self, db_service, test_student, test_question):
        """测试获取错题统计"""
        db_service.add_answer_record(test_student, test_question, 4, False)
        stats = db_service.get_wrong_stats(test_student)
        assert "加法" in stats or stats == {}

class TestScoreOperations:
    """成绩操作测试类"""
    
    def test_add_score(self, db_service, test_student):
        """测试添加成绩"""
        score_id = db_service.add_score(test_student, 10, 8, 2, 80.0, 60.0)
        assert score_id > 0
    
    def test_get_student_stats(self, db_service, test_student):
        """测试获取学生统计"""
        db_service.add_score(test_student, 10, 7, 3, 70.0, 50.0)
        stats = db_service.get_student_stats(test_student)
        assert stats is not None
        assert stats["exam_count"] >= 1

class TestIntegration:
    """集成测试类"""
    
    def test_save_practice_result(self, db_service, test_student, test_question):
        """测试保存练习结果"""
        from src.models import Question
        questions = [
            Question(index=test_question, expression="2 + 3", answer=5, type="加法")
        ]
        answers = {test_question: 5}
        result = db_service.save_practice_result(test_student, questions, answers, 30.0)
        assert result["score_id"] > 0
        assert result["correct"] == 1
        assert result["wrong"] == 0
        assert result["accuracy"] == 100.0

if __name__ == "__main__":
    pytest.main([__file__, "-v"])