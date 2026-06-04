"""数据库连接封装模块"""
import sqlite3
from typing import Optional
from .db_config import DBConfig

class DBConnection:
    """SQLite数据库连接封装类"""
    
    _instance = None
    
    def __new__(cls):
        """单例模式"""
        if cls._instance is None:
            cls._instance = super(DBConnection, cls).__new__(cls)
            cls._instance._connection = None
        return cls._instance
    
    def connect(self) -> sqlite3.Connection:
        """获取数据库连接"""
        if self._connection is None:
            self._connection = sqlite3.connect(
                DBConfig.get_database_path(),
                check_same_thread=False
            )
            self._connection.row_factory = sqlite3.Row
        return self._connection
    
    def close(self):
        """关闭数据库连接"""
        if self._connection is not None:
            self._connection.close()
            self._connection = None
    
    def execute(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        """执行SQL语句"""
        conn = self.connect()
        return conn.execute(sql, params)
    
    def commit(self):
        """提交事务"""
        conn = self.connect()
        conn.commit()
    
    def rollback(self):
        """回滚事务"""
        conn = self.connect()
        conn.rollback()
    
    def __enter__(self):
        """上下文管理器进入"""
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器退出"""
        if exc_type is not None:
            self.rollback()
        else:
            self.commit()

def get_connection() -> DBConnection:
    """获取数据库连接实例"""
    return DBConnection()