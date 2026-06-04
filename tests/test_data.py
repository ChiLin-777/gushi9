"""测试数据生成模块"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from src.database.db_init import init_database
from src.database.db_service import DatabaseService

def generate_test_data():
    """生成测试数据"""
    init_database()
    service = DatabaseService()
    
    students = [
        ("张三", "三年级一班", 3),
        ("李四", "三年级一班", 3),
        ("王五", "三年级二班", 3),
        ("赵六", "三年级二班", 3),
        ("钱七", "四年级一班", 4),
        ("孙八", "四年级一班", 4),
    ]
    
    for name, class_name, grade in students:
        service.add_student(name, class_name, grade)
    
    questions = [
        ("2 + 3", 5, "加法", 1),
        ("5 + 7", 12, "加法", 1),
        ("10 + 20", 30, "加法", 2),
        ("15 + 25", 40, "加法", 2),
        ("8 - 3", 5, "减法", 1),
        ("12 - 5", 7, "减法", 1),
        ("30 - 15", 15, "减法", 2),
        ("50 - 23", 27, "减法", 2),
        ("2 x 3", 6, "乘法", 1),
        ("5 x 6", 30, "乘法", 1),
        ("12 x 4", 48, "乘法", 2),
        ("15 x 6", 90, "乘法", 2),
        ("10 / 2", 5, "除法", 1),
        ("24 / 3", 8, "除法", 1),
        ("36 / 6", 6, "除法", 2),
        ("48 / 8", 6, "除法", 2),
    ]
    
    for expression, answer, qtype, difficulty in questions:
        service.add_question(expression, answer, qtype, difficulty)
    
    print("测试数据生成完成！")

if __name__ == "__main__":
    generate_test_data()