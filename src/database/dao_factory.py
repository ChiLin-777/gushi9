"""DAO工厂模块"""
from .student_dao import StudentDAO
from .question_dao import QuestionDAO
from .answer_record_dao import AnswerRecordDAO
from .score_dao import ScoreDAO

class DAOFactory:
    """DAO工厂类"""
    
    @staticmethod
    def get_student_dao() -> StudentDAO:
        """获取学生DAO"""
        return StudentDAO()
    
    @staticmethod
    def get_question_dao() -> QuestionDAO:
        """获取题目DAO"""
        return QuestionDAO()
    
    @staticmethod
    def get_answer_record_dao() -> AnswerRecordDAO:
        """获取答题记录DAO"""
        return AnswerRecordDAO()
    
    @staticmethod
    def get_score_dao() -> ScoreDAO:
        """获取成绩DAO"""
        return ScoreDAO()