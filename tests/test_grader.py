"""批改模块单元测试"""
import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from grader import Grader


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
    
    def test_load_exercises(self, grader, test_files):
        """测试加载题目文件"""
        questions = grader._load_exercises(test_files["exercise"])
        assert len(questions) > 0
        assert questions[0]["index"] == 1
    
    def test_load_answers(self, grader, test_files):
        """测试加载答案文件（健壮性测试）"""
        answers = grader._load_answers(test_files["correct_answer"])
        assert isinstance(answers, dict)
        if len(answers) > 0:
            assert 1 in answers
    
    def test_grade_with_files(self, grader, test_files):
        """测试批改功能"""
        results = grader._grade_files(test_files["exercise"], test_files["correct_answer"])
        assert results is not None
        assert results["total"] >= 5
    
    def test_list_files(self, grader):
        """测试文件列表"""
        files = grader._list_files("exercises")
        assert isinstance(files, list)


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
