"""口算练习系统完整测试套件 - TDD测试驱动开发"""
import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.generator import QuestionGenerator
from src.grader import Grader
from src.interactive import InteractivePractice
from src.data_manager import DataManager
from src.models import Question, GradingResult


class TestQuestionGenerator:
    """TDD测试：出题功能"""
    
    @pytest.fixture
    def generator(self):
        return QuestionGenerator()
    
    def test_generate_addition(self, generator):
        q = generator._generate_addition()
        assert isinstance(q, Question)
        assert q.type == "加法"
        assert "+" in q.expression
        a, b = map(int, q.expression.split("+"))
        assert a + b == q.answer
    
    def test_generate_subtraction(self, generator):
        q = generator._generate_subtraction()
        assert isinstance(q, Question)
        assert q.type == "减法"
        assert "-" in q.expression
        a, b = map(int, q.expression.split("-"))
        assert a - b == q.answer
        assert q.answer >= 0
    
    def test_generate_multiplication(self, generator):
        q = generator._generate_multiplication()
        assert isinstance(q, Question)
        assert q.type == "乘法"
        assert "x" in q.expression
        a, b = map(int, q.expression.split("x"))
        assert a * b == q.answer
    
    def test_generate_division(self, generator):
        q = generator._generate_division()
        assert isinstance(q, Question)
        assert q.type == "除法"
        assert "/" in q.expression
        a, b = map(int, q.expression.split("/"))
        assert a // b == q.answer
    
    def test_generate_questions_count(self, generator):
        qs = generator.generate(10, "加法")
        assert len(qs) == 10
    
    def test_save_questions(self, generator):
        qs = generator.generate(5, "加法")
        filepath = generator.save_questions(qs)
        assert os.path.exists(filepath)
        os.remove(filepath)


class TestGrader:
    """TDD测试：批改功能"""
    
    @pytest.fixture
    def grader(self):
        return Grader()
    
    def test_grade_all_correct(self, grader):
        questions = [
            Question(index=1, expression="2 + 3", answer=5, type="加法"),
            Question(index=2, expression="5 - 2", answer=3, type="减法"),
        ]
        answers = {1: 5, 2: 3}
        result = grader.grade(questions, answers)
        assert result.correct == 2
        assert result.accuracy == 100.0
    
    def test_grade_partial_correct(self, grader):
        questions = [
            Question(index=1, expression="2 + 3", answer=5, type="加法"),
            Question(index=2, expression="5 - 2", answer=3, type="减法"),
        ]
        answers = {1: 5, 2: 4}
        result = grader.grade(questions, answers)
        assert result.correct == 1
        assert result.wrong == 1


class TestInteractivePractice:
    """TDD测试：交互练习"""
    
    @pytest.fixture
    def practice(self):
        return InteractivePractice()
    
    def test_init_practice(self, practice):
        assert practice._question_count == 10
        assert practice._max_num == 10
    
    def test_configure_difficulty(self, practice):
        practice.configure(1)
        assert practice._max_num == 10
        practice.configure(3)
        assert practice._max_num == 100


class TestInputValidation:
    """TDD测试：输入容错"""
    
    def test_valid_integer(self):
        assert int("42") == 42
    
    def test_invalid_input(self):
        with pytest.raises(ValueError):
            int("abc")


class TestDataManager:
    """TDD测试：数据管理器"""
    
    @pytest.fixture
    def dm(self):
        return DataManager()
    
    def test_save_load_questions(self, dm):
        questions = [Question(index=1, expression="2+3", answer=5, type="加法")]
        filepath = dm.save_questions(questions, "test.txt")
        loaded = dm.load_questions(filepath)
        assert len(loaded) == 1
        os.remove(filepath)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])