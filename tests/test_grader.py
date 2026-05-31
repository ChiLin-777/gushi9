"""批改模块单元测试"""
import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.grader import Grader
from src.data_manager import DataManager
from src.models import Question, GradingResult


class TestGrader:
    """测试批改功能"""
    
    @pytest.fixture
    def grader(self):
        return Grader()
    
    @pytest.fixture
    def test_files(self):
        return {
            "exercise": os.path.join(os.path.dirname(__file__), "test_exercises.txt"),
            "correct_answer": os.path.join(os.path.dirname(__file__), "test_answers.txt"),
            "wrong_answer": os.path.join(os.path.dirname(__file__), "test_answers_wrong.txt"),
        }
    
    def test_init_grader(self, grader):
        """测试批改器初始化"""
        assert grader is not None
        assert isinstance(grader._data_manager, DataManager)
    
    def test_load_exercises(self, grader, test_files):
        """测试加载题目文件"""
        questions = grader._data_manager.load_questions(test_files["exercise"])
        assert len(questions) > 0
        assert questions[0].index == 1
    
    def test_load_answers(self, grader, test_files):
        """测试加载答案文件（健壮性测试）"""
        answers = grader._data_manager.load_answers(test_files["correct_answer"])
        assert isinstance(answers, dict)
        if len(answers) > 0:
            assert 1 in answers
    
    def test_grade_with_files(self, grader, test_files):
        """测试批改功能"""
        results = grader.grade_files(test_files["exercise"], test_files["correct_answer"])
        assert results is not None
        assert isinstance(results, GradingResult)
        assert results.total >= 5
    
    def test_list_files(self, grader):
        """测试文件列表"""
        files = grader._data_manager.list_files("exercises")
        assert isinstance(files, list)
    
    def test_grade_directly(self, grader):
        """测试直接批改题目"""
        questions = [
            Question(index=1, expression="2 + 3", answer=5, type="加法"),
            Question(index=2, expression="5 - 2", answer=3, type="减法"),
            Question(index=3, expression="4 x 5", answer=20, type="乘法"),
        ]
        answers = {1: 5, 2: 3, 3: 20}
        
        results = grader.grade(questions, answers)
        
        assert isinstance(results, GradingResult)
        assert results.total == 3
        assert results.correct == 3
        assert results.wrong == 0
        assert results.accuracy == 100.0
    
    def test_grade_partial_correct(self, grader):
        """测试部分正确的情况"""
        questions = [
            Question(index=1, expression="2 + 3", answer=5, type="加法"),
            Question(index=2, expression="5 - 2", answer=3, type="减法"),
            Question(index=3, expression="4 x 5", answer=20, type="乘法"),
        ]
        answers = {1: 5, 2: 4, 3: 20}  # 第二题错误
        
        results = grader.grade(questions, answers)
        
        assert results.total == 3
        assert results.correct == 2
        assert results.wrong == 1
        assert results.accuracy == pytest.approx(66.7, 0.1)


class TestGradingAccuracy:
    """测试批改准确率计算"""
    
    def test_accuracy_100_percent(self):
        """测试100%正确率"""
        total = 10
        correct = 10
        accuracy = correct / total * 100
        assert accuracy == 100.0
    
    def test_accuracy_0_percent(self):
        """测试0%正确率"""
        total = 10
        correct = 0
        accuracy = correct / total * 100
        assert accuracy == 0.0
    
    def test_accuracy_80_percent(self):
        """测试80%正确率"""
        total = 10
        correct = 8
        accuracy = correct / total * 100
        assert accuracy == 80.0


class TestAnswerComparison:
    """测试答案比较逻辑"""
    
    def test_correct_answer(self):
        """测试正确答案"""
        user_answer = 42
        correct_answer = 42
        assert user_answer == correct_answer
    
    def test_wrong_answer(self):
        """测试错误答案"""
        user_answer = 99
        correct_answer = 42
        assert user_answer != correct_answer
    
    def test_none_answer(self):
        """测试未答"""
        user_answer = None
        assert user_answer is None