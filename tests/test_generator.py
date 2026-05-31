"""出题模块单元测试"""
import pytest
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from generator import QuestionGenerator


class TestQuestionGenerator:
    """测试出题功能"""
    
    @pytest.fixture
    def gen(self):
        return QuestionGenerator()
    
    def test_init_generator(self, gen):
        """测试生成器初始化"""
        assert gen is not None
        assert gen._data_dir == "data"
    
    def test_generate_addition(self, gen):
        """测试加法题生成"""
        q = gen._generate_addition()
        assert "expression" in q
        assert "answer" in q
        assert "type" in q
        assert q["type"] == "加法"
        assert "+" in q["expression"]
        nums = q["expression"].split("+")
        assert int(nums[0].strip()) + int(nums[1].strip()) == q["answer"]
    
    def test_generate_subtraction(self, gen):
        """测试减法题生成"""
        q = gen._generate_subtraction()
        assert "expression" in q
        assert q["answer"] >= 0
        nums = q["expression"].split("-")
        assert int(nums[0].strip()) - int(nums[1].strip()) == q["answer"]
    
    def test_generate_multiplication(self, gen):
        """测试乘法题生成"""
        q = gen._generate_multiplication()
        assert "expression" in q
        assert "x" in q["expression"]
        nums = q["expression"].split("x")
        assert int(nums[0].strip()) * int(nums[1].strip()) == q["answer"]
    
    def test_generate_division(self, gen):
        """测试除法题生成"""
        q = gen._generate_division()
        assert "expression" in q
        assert q["answer"] >= 1
        nums = q["expression"].split("/")
        assert int(nums[0].strip()) // int(nums[1].strip()) == q["answer"]
    
    def test_generate_mixed(self, gen):
        """测试混合运算生成"""
        q = gen._generate_mixed()
        assert q["type"] in ["加法", "减法", "乘法", "除法"]
    
    def test_generate_questions_count(self, gen):
        """测试生成指定数量题目"""
        for count in [10, 20, 50]:
            qs = gen._generate_questions(count, "加法")
            assert len(qs) == count
    
    def test_questions_have_index(self, gen):
        """测试题目包含序号"""
        qs = gen._generate_questions(10, "加法")
        for i, q in enumerate(qs, 1):
            assert q["index"] == i
    
    def test_save_to_file(self, gen):
        """测试保存到文件"""
        qs = gen._generate_questions(5, "加法")
        gen._save_to_file(qs)
        files = [f for f in os.listdir(gen._data_dir) if f.startswith("exercises")]
        assert len(files) > 0


class TestQuestionCount:
    """测试题目数量限制"""
    
    @pytest.fixture
    def gen(self):
        return QuestionGenerator()
    
    def test_min_count(self, gen):
        """测试最少10题"""
        qs = gen._generate_questions(10, "加法")
        assert len(qs) == 10
    
    def test_max_count(self, gen):
        """测试最多50题"""
        qs = gen._generate_questions(50, "加法")
        assert len(qs) == 50


class TestQuestionRange:
    """测试题目数值范围"""
    
    @pytest.fixture
    def gen(self):
        return QuestionGenerator()
    
    def test_addition_range(self, gen):
        """测试加法数值范围1-100"""
        for _ in range(20):
            q = gen._generate_addition()
            nums = q["expression"].split("+")
            a, b = int(nums[0]), int(nums[1])
            assert 1 <= a <= 100
            assert 1 <= b <= 100
    
    def test_multiplication_range(self, gen):
        """测试乘法数值范围1-9"""
        for _ in range(20):
            q = gen._generate_multiplication()
            nums = q["expression"].split("x")
            a, b = int(nums[0]), int(nums[1])
            assert 1 <= a <= 9
            assert 1 <= b <= 9
