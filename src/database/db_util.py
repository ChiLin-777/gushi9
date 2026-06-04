#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
数据库工具类 - 封装SQLite操作

特性：
1. 单例模式 - 确保全局只有一个数据库连接
2. 异常捕获 - 统一处理数据库操作异常
3. 自动开关 - 支持上下文管理器自动管理连接
4. 线程安全 - 支持多线程环境
"""

import sqlite3
import os
import threading
from typing import Optional, List, Dict, Any


class DBUtil:
    """数据库工具类 - 单例模式封装SQLite操作"""
    
    _instance = None
    _lock = threading.Lock()
    
    def __new__(cls, db_path: str = None):
        """单例模式创建实例"""
        with cls._lock:
            if cls._instance is None:
                cls._instance = super(DBUtil, cls).__new__(cls)
                cls._instance._initialized = False
            return cls._instance
    
    def __init__(self, db_path: str = None):
        """初始化数据库连接"""
        if self._initialized:
            return
        
        self._db_path = db_path or self._get_default_db_path()
        self._connection = None
        self._cursor = None
        self._transaction_count = 0
        self._initialized = True
    
    @staticmethod
    def _get_default_db_path() -> str:
        """获取默认数据库路径"""
        db_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data")
        os.makedirs(db_dir, exist_ok=True)
        return os.path.join(db_dir, "math.db")
    
    def _connect(self):
        """建立数据库连接"""
        if self._connection is None:
            try:
                self._connection = sqlite3.connect(
                    self._db_path,
                    check_same_thread=False
                )
                self._connection.execute("PRAGMA foreign_keys = ON")
                self._connection.row_factory = sqlite3.Row
                self._cursor = self._connection.cursor()
            except sqlite3.Error as e:
                raise DatabaseError(f"数据库连接失败: {e}")
    
    def _disconnect(self):
        """关闭数据库连接"""
        if self._connection is not None:
            try:
                self._connection.close()
                self._connection = None
                self._cursor = None
            except sqlite3.Error as e:
                raise DatabaseError(f"数据库关闭失败: {e}")
    
    def execute(self, sql: str, params: tuple = ()) -> sqlite3.Cursor:
        """
        执行SQL语句
        
        Args:
            sql: SQL语句
            params: 参数元组
        
        Returns:
            sqlite3.Cursor对象
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        try:
            self._connect()
            return self._cursor.execute(sql, params)
        except sqlite3.Error as e:
            raise DatabaseError(f"SQL执行失败: {e}\nSQL: {sql}\nParams: {params}")
    
    def execute_many(self, sql: str, params_list: List[tuple]) -> sqlite3.Cursor:
        """
        批量执行SQL语句
        
        Args:
            sql: SQL语句
            params_list: 参数列表
        
        Returns:
            sqlite3.Cursor对象
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        try:
            self._connect()
            return self._cursor.executemany(sql, params_list)
        except sqlite3.Error as e:
            raise DatabaseError(f"批量SQL执行失败: {e}\nSQL: {sql}")
    
    def commit(self):
        """提交事务"""
        try:
            if self._connection is not None:
                self._connection.commit()
        except sqlite3.Error as e:
            raise DatabaseError(f"事务提交失败: {e}")
    
    def rollback(self):
        """回滚事务"""
        try:
            if self._connection is not None:
                self._connection.rollback()
        except sqlite3.Error as e:
            raise DatabaseError(f"事务回滚失败: {e}")
    
    def fetch_one(self, sql: str, params: tuple = ()) -> Optional[Dict]:
        """
        执行查询并返回单条记录
        
        Args:
            sql: SQL查询语句
            params: 参数元组
        
        Returns:
            单条记录字典，无数据返回None
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        cursor = self.execute(sql, params)
        row = cursor.fetchone()
        return dict(row) if row else None
    
    def fetch_all(self, sql: str, params: tuple = ()) -> List[Dict]:
        """
        执行查询并返回所有记录
        
        Args:
            sql: SQL查询语句
            params: 参数元组
        
        Returns:
            记录列表，每条记录为字典
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        cursor = self.execute(sql, params)
        rows = cursor.fetchall()
        return [dict(row) for row in rows]
    
    def fetch_value(self, sql: str, params: tuple = ()) -> Any:
        """
        执行查询并返回单个值
        
        Args:
            sql: SQL查询语句
            params: 参数元组
        
        Returns:
            单个值，无数据返回None
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        cursor = self.execute(sql, params)
        row = cursor.fetchone()
        return row[0] if row else None
    
    def insert(self, table: str, data: Dict[str, Any]) -> int:
        """
        插入单条记录
        
        Args:
            table: 表名
            data: 字段-值字典
        
        Returns:
            插入记录的ID
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        keys = list(data.keys())
        values = list(data.values())
        placeholders = ", ".join("?" * len(keys))
        sql = f"INSERT INTO {table} ({', '.join(keys)}) VALUES ({placeholders})"
        
        try:
            cursor = self.execute(sql, tuple(values))
            if not self._in_transaction():
                self.commit()
            return cursor.lastrowid
        except DatabaseError as e:
            if not self._in_transaction():
                self.rollback()
            raise e
    
    def insert_many(self, table: str, data_list: List[Dict[str, Any]]) -> int:
        """
        批量插入记录
        
        Args:
            table: 表名
            data_list: 记录列表
        
        Returns:
            插入记录的数量
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        if not data_list:
            return 0
        
        keys = list(data_list[0].keys())
        placeholders = ", ".join("?" * len(keys))
        sql = f"INSERT INTO {table} ({', '.join(keys)}) VALUES ({placeholders})"
        params_list = [tuple(d[k] for k in keys) for d in data_list]
        
        try:
            cursor = self.execute_many(sql, params_list)
            if not self._in_transaction():
                self.commit()
            return cursor.rowcount
        except DatabaseError as e:
            if not self._in_transaction():
                self.rollback()
            raise e
    
    def update(self, table: str, data: Dict[str, Any], where: str, params: tuple = ()) -> int:
        """
        更新记录
        
        Args:
            table: 表名
            data: 更新字段-值字典
            where: WHERE条件
            params: WHERE条件参数
        
        Returns:
            更新记录的数量
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        set_clause = ", ".join(f"{k} = ?" for k in data.keys())
        sql = f"UPDATE {table} SET {set_clause} WHERE {where}"
        update_params = tuple(data.values()) + params
        
        try:
            cursor = self.execute(sql, update_params)
            if not self._in_transaction():
                self.commit()
            return cursor.rowcount
        except DatabaseError as e:
            if not self._in_transaction():
                self.rollback()
            raise e
    
    def delete(self, table: str, where: str, params: tuple = ()) -> int:
        """
        删除记录
        
        Args:
            table: 表名
            where: WHERE条件
            params: WHERE条件参数
        
        Returns:
            删除记录的数量
        
        Raises:
            DatabaseError: 数据库操作异常
        """
        sql = f"DELETE FROM {table} WHERE {where}"
        
        try:
            cursor = self.execute(sql, params)
            if not self._in_transaction():
                self.commit()
            return cursor.rowcount
        except DatabaseError as e:
            if not self._in_transaction():
                self.rollback()
            raise e
    
    def _in_transaction(self) -> bool:
        """检查是否在事务中"""
        return self._transaction_count > 0
    
    def begin_transaction(self):
        """开始事务"""
        try:
            self._connect()
            self._transaction_count += 1
            if self._transaction_count == 1:
                self._connection.execute("BEGIN")
        except sqlite3.Error as e:
            raise DatabaseError(f"开始事务失败: {e}")
    
    def end_transaction(self, commit: bool = True):
        """结束事务"""
        try:
            self._transaction_count -= 1
            if self._transaction_count == 0:
                if commit:
                    self.commit()
                else:
                    self.rollback()
        except DatabaseError as e:
            raise e
    
    def __enter__(self):
        """上下文管理器进入 - 自动开始事务"""
        self.begin_transaction()
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb):
        """上下文管理器退出 - 自动提交或回滚"""
        try:
            self.end_transaction(commit=(exc_type is None))
        finally:
            # 保持连接不关闭，实现连接复用
            pass
    
    def close(self):
        """手动关闭数据库连接"""
        self._disconnect()
    
    def get_connection(self) -> sqlite3.Connection:
        """获取底层连接对象"""
        self._connect()
        return self._connection
    
    @staticmethod
    def get_instance(db_path: str = None) -> 'DBUtil':
        """获取单例实例"""
        return DBUtil(db_path)


class DatabaseError(Exception):
    """数据库操作异常类"""
    
    def __init__(self, message: str):
        super().__init__(message)
        self.message = message
    
    def __str__(self):
        return f"数据库错误: {self.message}"


# 使用示例
if __name__ == "__main__":
    # 获取数据库工具实例
    db = DBUtil.get_instance()
    
    try:
        # 示例1: 使用execute方法
        result = db.fetch_all("SELECT * FROM students LIMIT 3")
        print("学生列表:", result)
        
        # 示例2: 使用insert方法
        student_id = db.insert("students", {
            "name": "测试学生",
            "class_name": "测试班级",
            "grade": 3
        })
        print("新增学生ID:", student_id)
        
        # 示例3: 使用上下文管理器（自动事务）
        with db:
            db.insert("questions", {
                "expression": "10 + 20",
                "answer": 30,
                "type": "加法",
                "difficulty": 1
            })
            print("新增题目成功")
        
        # 示例4: 批量插入
        questions = [
            {"expression": "5 + 5", "answer": 10, "type": "加法", "difficulty": 1},
            {"expression": "8 - 3", "answer": 5, "type": "减法", "difficulty": 1},
        ]
        count = db.insert_many("questions", questions)
        print(f"批量插入 {count} 条记录")
        
        # 示例5: 更新记录
        updated = db.update("students", {"class_name": "三年级一班"}, "student_id = ?", (student_id,))
        print(f"更新 {updated} 条记录")
        
        # 示例6: 删除记录
        deleted = db.delete("students", "student_id = ?", (student_id,))
        print(f"删除 {deleted} 条记录")
        
        print("\n所有操作完成！")
        
    except DatabaseError as e:
        print(f"数据库操作失败: {e}")