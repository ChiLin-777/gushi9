"""数据库服务模块 - 提供业务级别的数据库操作"""
from typing import List, Optional, Dict
from .dao_factory import DAOFactory
from ..models import Student, Question, PracticeRecord, GradingResult

class DatabaseService:
    """数据库服务类"""
    
    def __init__(self):
        self._student_dao = DAOFactory.get_student_dao()
        self._question_dao = DAOFactory.get_question_dao()
        self._record_dao = DAOFactory.get_answer_record_dao()
        self._score_dao = DAOFactory.get_score_dao()
    
    def add_student(self, name: str, class_name: str = None, grade: int = None) -> int:
        """添加学生"""
        return self._student_dao.add_student(name, class_name, grade)
    
    def get_student(self, student_id: int) -> Optional[Student]:
        """获取学生"""
        data = self._student_dao.get_student_by_id(student_id)
        if data:
            return Student(
                student_id=data["student_id"],
                name=data["name"],
                class_name=data["class_name"],
                grade=data["grade"],
                created_at=data["created_at"]
            )
        return None
    
    def get_all_students(self) -> List[Student]:
        """获取所有学生"""
        data_list = self._student_dao.get_all_students()
        return [Student(
            student_id=d["student_id"],
            name=d["name"],
            class_name=d["class_name"],
            grade=d["grade"],
            created_at=d["created_at"]
        ) for d in data_list]
    
    def update_student(self, student_id: int, **kwargs) -> bool:
        """更新学生信息"""
        return self._student_dao.update_student(student_id, **kwargs)
    
    def delete_student(self, student_id: int) -> bool:
        """删除学生"""
        return self._student_dao.delete_student(student_id)
    
    def add_question(self, expression: str, answer: int, qtype: str, difficulty: int = 1) -> int:
        """添加题目"""
        return self._question_dao.add_question(expression, answer, qtype, difficulty)
    
    def get_question(self, question_id: int) -> Optional[Question]:
        """获取题目"""
        data = self._question_dao.get_question_by_id(question_id)
        if data:
            return Question(
                index=data["question_id"],
                expression=data["expression"],
                answer=data["answer"],
                type=data["type"]
            )
        return None
    
    def get_all_questions(self) -> List[Question]:
        """获取所有题目"""
        data_list = self._question_dao.get_all_questions()
        return [Question(
            index=d["question_id"],
            expression=d["expression"],
            answer=d["answer"],
            type=d["type"]
        ) for d in data_list]
    
    def get_questions_by_type(self, qtype: str) -> List[Question]:
        """按类型获取题目"""
        data_list = self._question_dao.get_questions_by_type(qtype)
        return [Question(
            index=d["question_id"],
            expression=d["expression"],
            answer=d["answer"],
            type=d["type"]
        ) for d in data_list]
    
    def add_answer_record(self, student_id: int, question_id: int, user_answer: int, is_correct: bool) -> int:
        """添加答题记录"""
        return self._record_dao.add_record(student_id, question_id, user_answer, is_correct)
    
    def get_wrong_records(self, student_id: int) -> List[dict]:
        """获取学生错题记录"""
        return self._record_dao.get_wrong_records_by_student(student_id)
    
    def get_wrong_stats(self, student_id: int = None) -> dict:
        """获取错题统计"""
        return self._record_dao.get_wrong_stats_by_type(student_id)
    
    def get_high_frequency_wrong_questions(self, limit: int = 10) -> List[dict]:
        """获取高频错题"""
        return self._record_dao.get_wrong_questions(limit)
    
    def add_score(self, student_id: int, total_questions: int, correct_count: int, 
                 wrong_count: int, accuracy: float, elapsed_time: float) -> int:
        """添加成绩记录"""
        return self._score_dao.add_score(student_id, total_questions, correct_count, 
                                        wrong_count, accuracy, elapsed_time)
    
    def get_student_scores(self, student_id: int) -> List[dict]:
        """获取学生成绩"""
        return self._score_dao.get_scores_by_student(student_id)
    
    def get_student_stats(self, student_id: int) -> dict:
        """获取学生统计"""
        return self._score_dao.get_student_stats(student_id)
    
    def get_class_stats(self, class_name: str) -> dict:
        """获取班级统计"""
        return self._score_dao.get_class_stats(class_name)
    
    def save_practice_result(self, student_id: int, questions: List[Question], 
                            answers: Dict[int, int], elapsed_time: float) -> dict:
        """保存练习结果到数据库"""
        correct_count = 0
        wrong_count = 0
        
        for q in questions:
            user_answer = answers.get(q.index)
            is_correct = (user_answer == q.answer)
            
            self._record_dao.add_record(student_id, q.index, user_answer, is_correct)
            
            if is_correct:
                correct_count += 1
            else:
                wrong_count += 1
        
        total = correct_count + wrong_count
        accuracy = (correct_count / total) * 100 if total > 0 else 0
        
        score_id = self._score_dao.add_score(
            student_id=student_id,
            total_questions=total,
            correct_count=correct_count,
            wrong_count=wrong_count,
            accuracy=accuracy,
            elapsed_time=elapsed_time
        )
        
        return {
            "score_id": score_id,
            "correct": correct_count,
            "wrong": wrong_count,
            "accuracy": accuracy,
            "elapsed_time": elapsed_time
        }