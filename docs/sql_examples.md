# 口算系统SQL语句与Python调用示例

## 一、文档信息

| 项目 | 内容 |
| :--- | :--- |
| **文档名称** | SQL语句与Python调用示例 |
| **版本** | v1.0 |
| **创建日期** | 2026年6月4日 |
| **适用范围** | 口算练习系统数据库接入项目 |

---

## 二、数据库连接

### 2.1 Python连接代码

```python
import sqlite3

# 连接数据库
conn = sqlite3.connect('data/math.db')
conn.execute("PRAGMA foreign_keys = ON")  # 启用外键约束
cursor = conn.cursor()

# 操作完成后关闭连接
# conn.close()
```

---

## 三、新增学生

### 3.1 SQL语句

```sql
INSERT INTO students (name, class_name, grade) 
VALUES ('学生姓名', '班级名称', 年级);
```

### 3.2 Python调用代码

```python
def add_student(name: str, class_name: str = None, grade: int = None) -> int:
    """
    新增学生
    
    Args:
        name: 学生姓名
        class_name: 班级名称
        grade: 年级
    
    Returns:
        新增学生的ID
    """
    sql = """
        INSERT INTO students (name, class_name, grade)
        VALUES (?, ?, ?)
    """
    cursor.execute(sql, (name, class_name, grade))
    conn.commit()
    return cursor.lastrowid

# 调用示例
student_id = add_student('小明', '四年级二班', 4)
print(f"新增学生ID: {student_id}")
```

---

## 四、新增题目

### 4.1 SQL语句

```sql
INSERT INTO questions (expression, answer, type, difficulty) 
VALUES ('题目表达式', 正确答案, '类型', 难度);
```

### 4.2 Python调用代码

```python
def add_question(expression: str, answer: int, qtype: str, difficulty: int = 1) -> int:
    """
    新增题目
    
    Args:
        expression: 题目表达式（如 "2 + 3"）
        answer: 正确答案
        qtype: 题目类型（加法/减法/乘法/除法）
        difficulty: 难度等级（1-3）
    
    Returns:
        新增题目的ID
    """
    sql = """
        INSERT INTO questions (expression, answer, type, difficulty)
        VALUES (?, ?, ?, ?)
    """
    cursor.execute(sql, (expression, answer, qtype, difficulty))
    conn.commit()
    return cursor.lastrowid

# 调用示例
question_id = add_question('15 + 25', 40, '加法', 2)
print(f"新增题目ID: {question_id}")
```

---

## 五、保存答题记录

### 5.1 SQL语句

```sql
INSERT INTO answer_records (student_id, question_id, user_answer, is_correct) 
VALUES (学生ID, 题目ID, 学生答案, 是否正确);
```

### 5.2 Python调用代码

```python
def save_answer_record(student_id: int, question_id: int, user_answer: int, is_correct: bool) -> int:
    """
    保存答题记录
    
    Args:
        student_id: 学生ID
        question_id: 题目ID
        user_answer: 学生答案
        is_correct: 是否正确
    
    Returns:
        新增记录的ID
    """
    sql = """
        INSERT INTO answer_records (student_id, question_id, user_answer, is_correct)
        VALUES (?, ?, ?, ?)
    """
    cursor.execute(sql, (student_id, question_id, user_answer, int(is_correct)))
    conn.commit()
    return cursor.lastrowid

# 调用示例
record_id = save_answer_record(1, 1, 5, True)
print(f"新增答题记录ID: {record_id}")
```

---

## 六、保存成绩记录

### 6.1 SQL语句

```sql
INSERT INTO scores (student_id, total_questions, correct_count, wrong_count, accuracy, elapsed_time) 
VALUES (学生ID, 总题数, 正确数, 错误数, 正确率, 用时);
```

### 6.2 Python调用代码

```python
def save_score(student_id: int, total_questions: int, correct_count: int, 
              wrong_count: int, accuracy: float, elapsed_time: float) -> int:
    """
    保存成绩记录
    
    Args:
        student_id: 学生ID
        total_questions: 总题数
        correct_count: 正确数
        wrong_count: 错误数
        accuracy: 正确率（0-100）
        elapsed_time: 用时（秒）
    
    Returns:
        新增成绩记录的ID
    """
    sql = """
        INSERT INTO scores (student_id, total_questions, correct_count, 
                          wrong_count, accuracy, elapsed_time)
        VALUES (?, ?, ?, ?, ?, ?)
    """
    cursor.execute(sql, (student_id, total_questions, correct_count, 
                       wrong_count, accuracy, elapsed_time))
    conn.commit()
    return cursor.lastrowid

# 调用示例
score_id = save_score(1, 10, 8, 2, 80.0, 60.0)
print(f"新增成绩记录ID: {score_id}")
```

---

## 七、查询成绩

### 7.1 查询单个学生成绩

**SQL语句**：
```sql
SELECT * FROM scores WHERE student_id = 学生ID ORDER BY exam_date DESC;
```

**Python代码**：
```python
def get_student_scores(student_id: int) -> list:
    """
    查询学生成绩
    
    Args:
        student_id: 学生ID
    
    Returns:
        成绩记录列表
    """
    sql = """
        SELECT * FROM scores 
        WHERE student_id = ? 
        ORDER BY exam_date DESC
    """
    cursor.execute(sql, (student_id,))
    return [dict(row) for row in cursor.fetchall()]

# 调用示例
scores = get_student_scores(1)
for score in scores:
    print(f"日期: {score['exam_date']}, 正确率: {score['accuracy']}%")
```

### 7.2 查询班级成绩统计

**SQL语句**：
```sql
SELECT s.name, sc.total_questions, sc.correct_count, sc.accuracy, sc.exam_date
FROM scores sc
JOIN students s ON sc.student_id = s.student_id
WHERE s.class_name = '班级名称'
ORDER BY sc.exam_date DESC;
```

**Python代码**：
```python
def get_class_scores(class_name: str) -> list:
    """
    查询班级成绩
    
    Args:
        class_name: 班级名称
    
    Returns:
        班级学生成绩列表
    """
    sql = """
        SELECT s.name, sc.total_questions, sc.correct_count, sc.accuracy, sc.exam_date
        FROM scores sc
        JOIN students s ON sc.student_id = s.student_id
        WHERE s.class_name = ?
        ORDER BY sc.exam_date DESC
    """
    cursor.execute(sql, (class_name,))
    return [dict(row) for row in cursor.fetchall()]

# 调用示例
class_scores = get_class_scores('三年级一班')
for score in class_scores:
    print(f"{score['name']}: {score['accuracy']}%")
```

---

## 八、统计错题

### 8.1 统计学生错题数量

**SQL语句**：
```sql
SELECT COUNT(*) as wrong_count
FROM answer_records
WHERE student_id = 学生ID AND is_correct = 0;
```

**Python代码**：
```python
def get_student_wrong_count(student_id: int) -> int:
    """
    统计学生错题数量
    
    Args:
        student_id: 学生ID
    
    Returns:
        错题数量
    """
    sql = """
        SELECT COUNT(*) as wrong_count
        FROM answer_records
        WHERE student_id = ? AND is_correct = 0
    """
    cursor.execute(sql, (student_id,))
    result = cursor.fetchone()
    return result['wrong_count'] if result else 0

# 调用示例
wrong_count = get_student_wrong_count(1)
print(f"学生错题数量: {wrong_count}")
```

### 8.2 统计错题类型分布

**SQL语句**：
```sql
SELECT q.type, COUNT(*) as wrong_count
FROM answer_records ar
JOIN questions q ON ar.question_id = q.question_id
WHERE ar.is_correct = 0
GROUP BY q.type
ORDER BY wrong_count DESC;
```

**Python代码**：
```python
def get_wrong_stats_by_type() -> dict:
    """
    统计错题类型分布
    
    Returns:
        各类型错题数量字典
    """
    sql = """
        SELECT q.type, COUNT(*) as wrong_count
        FROM answer_records ar
        JOIN questions q ON ar.question_id = q.question_id
        WHERE ar.is_correct = 0
        GROUP BY q.type
        ORDER BY wrong_count DESC
    """
    cursor.execute(sql)
    return {row['type']: row['wrong_count'] for row in cursor.fetchall()}

# 调用示例
wrong_stats = get_wrong_stats_by_type()
for qtype, count in wrong_stats.items():
    print(f"{qtype}: {count} 道错题")
```

### 8.3 获取高频错题TOP10

**SQL语句**：
```sql
SELECT q.expression, q.answer, q.type, COUNT(*) as wrong_count
FROM answer_records ar
JOIN questions q ON ar.question_id = q.question_id
WHERE ar.is_correct = 0
GROUP BY q.question_id
ORDER BY wrong_count DESC
LIMIT 10;
```

**Python代码**：
```python
def get_high_frequency_wrong_questions(limit: int = 10) -> list:
    """
    获取高频错题
    
    Args:
        limit: 返回数量限制
    
    Returns:
        高频错题列表
    """
    sql = """
        SELECT q.expression, q.answer, q.type, COUNT(*) as wrong_count
        FROM answer_records ar
        JOIN questions q ON ar.question_id = q.question_id
        WHERE ar.is_correct = 0
        GROUP BY q.question_id
        ORDER BY wrong_count DESC
        LIMIT ?
    """
    cursor.execute(sql, (limit,))
    return [dict(row) for row in cursor.fetchall()]

# 调用示例
high_freq_wrong = get_high_frequency_wrong_questions(10)
for idx, item in enumerate(high_freq_wrong, 1):
    print(f"{idx}. {item['expression']} = {item['answer']} (错误{item['wrong_count']}次)")
```

---

## 九、完整示例代码

```python
#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sqlite3

class MathDatabase:
    """口算系统数据库操作类"""
    
    def __init__(self, db_path: str = 'data/math.db'):
        self.conn = sqlite3.connect(db_path)
        self.conn.execute("PRAGMA foreign_keys = ON")
        self.cursor = self.conn.cursor()
    
    def __del__(self):
        if hasattr(self, 'conn'):
            self.conn.close()
    
    def add_student(self, name: str, class_name: str = None, grade: int = None) -> int:
        """新增学生"""
        sql = "INSERT INTO students (name, class_name, grade) VALUES (?, ?, ?)"
        self.cursor.execute(sql, (name, class_name, grade))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def add_question(self, expression: str, answer: int, qtype: str, difficulty: int = 1) -> int:
        """新增题目"""
        sql = "INSERT INTO questions (expression, answer, type, difficulty) VALUES (?, ?, ?, ?)"
        self.cursor.execute(sql, (expression, answer, qtype, difficulty))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def save_answer_record(self, student_id: int, question_id: int, 
                          user_answer: int, is_correct: bool) -> int:
        """保存答题记录"""
        sql = "INSERT INTO answer_records (student_id, question_id, user_answer, is_correct) VALUES (?, ?, ?, ?)"
        self.cursor.execute(sql, (student_id, question_id, user_answer, int(is_correct)))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def save_score(self, student_id: int, total_questions: int, correct_count: int,
                  wrong_count: int, accuracy: float, elapsed_time: float) -> int:
        """保存成绩记录"""
        sql = """
            INSERT INTO scores (student_id, total_questions, correct_count, 
                              wrong_count, accuracy, elapsed_time)
            VALUES (?, ?, ?, ?, ?, ?)
        """
        self.cursor.execute(sql, (student_id, total_questions, correct_count, 
                                 wrong_count, accuracy, elapsed_time))
        self.conn.commit()
        return self.cursor.lastrowid
    
    def get_student_scores(self, student_id: int) -> list:
        """查询学生成绩"""
        sql = "SELECT * FROM scores WHERE student_id = ? ORDER BY exam_date DESC"
        self.cursor.execute(sql, (student_id,))
        return [dict(row) for row in self.cursor.fetchall()]
    
    def get_wrong_stats_by_type(self) -> dict:
        """统计错题类型分布"""
        sql = """
            SELECT q.type, COUNT(*) as wrong_count
            FROM answer_records ar
            JOIN questions q ON ar.question_id = q.question_id
            WHERE ar.is_correct = 0
            GROUP BY q.type
            ORDER BY wrong_count DESC
        """
        self.cursor.execute(sql)
        return {row['type']: row['wrong_count'] for row in self.cursor.fetchall()}
    
    def get_high_frequency_wrong_questions(self, limit: int = 10) -> list:
        """获取高频错题"""
        sql = """
            SELECT q.expression, q.answer, q.type, COUNT(*) as wrong_count
            FROM answer_records ar
            JOIN questions q ON ar.question_id = q.question_id
            WHERE ar.is_correct = 0
            GROUP BY q.question_id
            ORDER BY wrong_count DESC
            LIMIT ?
        """
        self.cursor.execute(sql, (limit,))
        return [dict(row) for row in self.cursor.fetchall()]

# 使用示例
if __name__ == "__main__":
    db = MathDatabase()
    
    # 新增学生
    student_id = db.add_student('测试学生', '三年级三班', 3)
    print(f"新增学生ID: {student_id}")
    
    # 新增题目
    question_id = db.add_question('100 + 200', 300, '加法', 2)
    print(f"新增题目ID: {question_id}")
    
    # 保存答题记录
    record_id = db.save_answer_record(student_id, question_id, 300, True)
    print(f"新增答题记录ID: {record_id}")
    
    # 保存成绩
    score_id = db.save_score(student_id, 10, 8, 2, 80.0, 45.0)
    print(f"新增成绩记录ID: {score_id}")
    
    # 查询成绩
    scores = db.get_student_scores(student_id)
    print(f"学生成绩记录数: {len(scores)}")
    
    # 统计错题
    wrong_stats = db.get_wrong_stats_by_type()
    print(f"错题类型分布: {wrong_stats}")
    
    # 获取高频错题
    high_freq = db.get_high_frequency_wrong_questions(5)
    print(f"高频错题TOP5: {high_freq}")
```

---

**文档结束**