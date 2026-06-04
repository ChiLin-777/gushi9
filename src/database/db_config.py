"""数据库配置模块"""
import os

class DBConfig:
    """数据库配置类"""
    DATABASE_NAME = "math.db"
    
    @classmethod
    def get_database_path(cls) -> str:
        """获取数据库文件路径"""
        db_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")
        os.makedirs(db_dir, exist_ok=True)
        return os.path.join(db_dir, cls.DATABASE_NAME)