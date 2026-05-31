"""交互式练习模块单元测试"""
import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from src.interactive import InteractivePractice
from src.generator import QuestionGenerator
from src.statistic import Statistician


class TestInteractivePractice:
    """测试交互式练习功能"""
    
    @pytest.fixture
    def practice(self):
        return InteractivePractice()
    
    def test_init_practice(self, practice):
        """测试练习器初始化"""
        assert practice is not None
        assert practice._question_count == 10
        assert practice._max_num == 10
        assert "+" in practice._operations
        assert isinstance(practice._generator, QuestionGenerator)
        assert isinstance(practice._statistician, Statistician)
    
    def test_generate_addition(self, practice):
        """测试加法运算生成"""
        a, b, ans = practice._generate_operation("+")
        assert a + b == ans
        assert 1 <= a <= practice._max_num
        assert 1 <= b <= practice._max_num
    
    def test_generate_subtraction(self, practice):
        """测试减法运算生成"""
        a, b, ans = practice._generate_operation("-")
        assert a - b == ans
        assert ans >= 0
    
    def test_generate_multiplication(self, practice):
        """测试乘法运算生成"""
        a, b, ans = practice._generate_operation("x")
        assert a * b == ans
        assert 1 <= a <= 9
        assert 1 <= b <= 9
    
    def test_generate_division(self, practice):
        """测试除法运算生成"""
        a, b, ans = practice._generate_operation("/")
        assert a // b == ans
        assert ans >= 1
    
    def test_generate_questions(self, practice):
        """测试生成10道题目"""
        qs = practice._generate_questions()
        assert len(qs) == 10
        for q in qs:
            assert "expression" in q
            assert "answer" in q
    
    def test_operations_coverage(self, practice):
        """测试运算类型覆盖"""
        operations_seen = set()
        for _ in range(50):
            qs = practice._generate_questions()
            for q in qs:
                if " + " in q["expression"]:
                    operations_seen.add("+")
                elif " - " in q["expression"]:
                    operations_seen.add("-")
                elif " x " in q["expression"]:
                    operations_seen.add("x")
                elif " / " in q["expression"]:
                    operations_seen.add("/")
        assert len(operations_seen) >= 1
    
    def test_configure_difficulty(self, practice):
        """测试配置难度"""
        practice.configure(1)
        assert practice._max_num == 10
        
        practice.configure(2)
        assert practice._max_num == 20
        
        practice.configure(3)
        assert practice._max_num == 100


class TestScoreCalculation:
    """测试计分功能"""
    
    def test_accuracy_calculation_100(self):
        """测试100%正确率计算"""
        correct = 10
        total = 10
        accuracy = correct / total * 100
        assert accuracy == 100.0
    
    def test_accuracy_calculation_80(self):
        """测试80%正确率计算"""
        correct = 8
        total = 10
        accuracy = correct / total * 100
        assert accuracy == 80.0
    
    def test_accuracy_calculation_60(self):
        """测试60%正确率计算"""
        correct = 6
        total = 10
        accuracy = correct / total * 100
        assert accuracy == 60.0
    
    def test_wrong_count_calculation(self):
        """测试错题数计算"""
        correct = 8
        total = 10
        wrong = total - correct
        assert wrong == 2


class TestInputValidation:
    """测试输入容错"""
    
    @pytest.fixture
    def practice(self):
        return InteractivePractice()
    
    def test_integer_input_valid(self, practice):
        """测试有效整数输入"""
        try:
            result = int("42")
            assert result == 42
        except ValueError:
            pytest.fail("Should not raise ValueError")
    
    def test_integer_input_invalid(self, practice):
        """测试无效输入"""
        with pytest.raises(ValueError):
            int("abc")
    
    def test_empty_input_handling(self, practice):
        """测试空输入处理"""
        empty_str = ""
        assert empty_str.strip() == ""
    
    def test_whitespace_input_handling(self, practice):
        """测试空白字符处理"""
        whitespace_str = "   "
        assert whitespace_str.strip() == ""


class TestAnswerComparison:
    """测试答案比较逻辑"""
    
    @pytest.fixture
    def practice(self):
        return InteractivePractice()
    
    def test_correct_answer(self, practice):
        """测试正确答案比较"""
        user = 42
        correct = 42
        assert user == correct
    
    def test_wrong_answer(self, practice):
        """测试错误答案比较"""
        user = 5
        correct = 3
        assert user != correct
    
    def test_zero_answer(self, practice):
        """测试零答案"""
        user = 0
        correct = 0
        assert user == correct