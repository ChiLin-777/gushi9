# 口算系统数据库设计文档

## 1. 系统用例图

### 用例图描述

```mermaid
sequenceDiagram
    participant Student as 学生
    participant Teacher as 老师
    participant System as 口算系统

    Student->>System: 登录系统
    Student->>System: 选择练习类型
    System->>System: 生成题目
    Student->>System: 答题
    System->>System: 批改答案
    System->>Student: 显示成绩
    
    Teacher->>System: 登录系统
    Teacher->>System: 查看学生列表
    Teacher->>System: 查看成绩统计
    Teacher->>System: 查看错题分析
```

### 用例描述

| 用例ID | 用例名称 | 参与者 | 描述 |
| :--- | :--- | :--- | :--- |
| UC001 | 学生登录 | 学生 | 学生使用账号密码登录系统 |
| UC002 | 选择练习类型 | 学生 | 学生选择加法、减法、乘法、除法或混合运算 |
| UC003 | 生成题目 | 系统 | 根据选择的类型生成指定数量的口算题目 |
| UC004 | 答题 | 学生 | 学生在界面上输入答案并提交 |
| UC005 | 批改答案 | 系统 | 系统自动批改学生答案并统计正确率 |
| UC006 | 显示成绩 | 系统 | 显示本次练习成绩和历史记录 |
| UC007 | 老师登录 | 老师 | 老师使用账号密码登录系统 |
| UC008 | 查看学生列表 | 老师 | 老师查看班级学生列表 |
| UC009 | 查看成绩统计 | 老师 | 老师查看学生成绩统计信息 |
| UC010 | 查看错题分析 | 老师 | 老师查看错题类型分布和高频错题 |

## 2. 数据字典

### 2.1 学生表 (students)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| student_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 学生唯一标识 |
| name | TEXT | NOT NULL | 学生姓名 |
| class_name | TEXT | | 班级名称 |
| grade | INTEGER | | 年级 |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

### 2.2 题目表 (questions)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 题目唯一标识 |
| expression | TEXT | NOT NULL | 题目表达式（如 "2 + 3"） |
| answer | INTEGER | NOT NULL | 正确答案 |
| type | TEXT | NOT NULL | 题目类型（加法/减法/乘法/除法） |
| difficulty | INTEGER | DEFAULT 1 | 难度等级（1-3） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

### 2.3 答题记录表 (answer_records)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| record_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 记录唯一标识 |
| student_id | INTEGER | NOT NULL, FOREIGN KEY | 关联学生ID |
| question_id | INTEGER | NOT NULL, FOREIGN KEY | 关联题目ID |
| user_answer | INTEGER | | 学生答案 |
| is_correct | BOOLEAN | NOT NULL DEFAULT 0 | 是否正确 |
| answered_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 答题时间 |

### 2.4 成绩表 (scores)

| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| score_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 成绩唯一标识 |
| student_id | INTEGER | NOT NULL, FOREIGN KEY | 关联学生ID |
| total_questions | INTEGER | NOT NULL | 总题数 |
| correct_count | INTEGER | NOT NULL | 正确数 |
| wrong_count | INTEGER | NOT NULL | 错误数 |
| accuracy | REAL | NOT NULL | 正确率 |
| elapsed_time | REAL | NOT NULL | 用时（秒） |
| exam_date | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 考试日期 |

## 3. 数据库概念设计 (ER图)

```mermaid
erDiagram
    STUDENTS ||--o{ ANSWER_RECORDS : "答题"
    STUDENTS ||--o{ SCORES : "成绩"
    QUESTIONS ||--o{ ANSWER_RECORDS : "包含"

    STUDENTS {
        INTEGER student_id PK
        TEXT name
        TEXT class_name
        INTEGER grade
        TIMESTAMP created_at
    }

    QUESTIONS {
        INTEGER question_id PK
        TEXT expression
        INTEGER answer
        TEXT type
        INTEGER difficulty
        TIMESTAMP created_at
    }

    ANSWER_RECORDS {
        INTEGER record_id PK
        INTEGER student_id FK
        INTEGER question_id FK
        INTEGER user_answer
        BOOLEAN is_correct
        TIMESTAMP answered_at
    }

    SCORES {
        INTEGER score_id PK
        INTEGER student_id FK
        INTEGER total_questions
        INTEGER correct_count
        INTEGER wrong_count
        REAL accuracy
        REAL elapsed_time
        TIMESTAMP exam_date
    }
```

## 4. 数据库逻辑设计

### 4.1 关系模式

**学生关系:**
```
学生(学生ID, 姓名, 班级, 年级, 创建时间)
主键: 学生ID
```

**题目关系:**
```
题目(题目ID, 表达式, 答案, 类型, 难度, 创建时间)
主键: 题目ID
```

**答题记录关系:**
```
答题记录(记录ID, 学生ID, 题目ID, 学生答案, 是否正确, 答题时间)
主键: 记录ID
外键: 学生ID -> 学生(学生ID)
外键: 题目ID -> 题目(题目ID)
```

**成绩关系:**
```
成绩(成绩ID, 学生ID, 总题数, 正确数, 错误数, 正确率, 用时, 考试日期)
主键: 成绩ID
外键: 学生ID -> 学生(学生ID)
```

### 4.2 范式说明

- 所有表均满足第三范式(3NF)
- 无部分依赖和传递依赖
- 每个非主属性都完全依赖于主键

## 5. 数据库物理设计

### 5.1 索引设计

| 表名 | 索引名 | 字段 | 类型 |
| :--- | :--- | :--- | :--- |
| answer_records | idx_answer_student | student_id | 普通索引 |
| answer_records | idx_answer_question | question_id | 普通索引 |
| answer_records | idx_answer_wrong | is_correct | 普通索引 |
| scores | idx_scores_student | student_id | 普通索引 |

### 5.2 表空间设计

- 数据库文件: `data/arithmetic.db`
- SQLite为单文件数据库，无需额外表空间配置

## 6. SQLite落地实现

### 6.1 创建表SQL

```sql
-- 学生表
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class_name TEXT,
    grade INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 题目表
CREATE TABLE IF NOT EXISTS questions (
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    expression TEXT NOT NULL,
    answer INTEGER NOT NULL,
    type TEXT NOT NULL,
    difficulty INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 答题记录表
CREATE TABLE IF NOT EXISTS answer_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    user_answer INTEGER,
    is_correct BOOLEAN NOT NULL DEFAULT 0,
    answered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (question_id) REFERENCES questions(question_id)
);

-- 成绩表
CREATE TABLE IF NOT EXISTS scores (
    score_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    total_questions INTEGER NOT NULL,
    correct_count INTEGER NOT NULL,
    wrong_count INTEGER NOT NULL,
    accuracy REAL NOT NULL,
    elapsed_time REAL NOT NULL,
    exam_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id)
);

-- 索引
CREATE INDEX IF NOT EXISTS idx_answer_student ON answer_records(student_id);
CREATE INDEX IF NOT EXISTS idx_answer_question ON answer_records(question_id);
CREATE INDEX IF NOT EXISTS idx_scores_student ON scores(student_id);
CREATE INDEX IF NOT EXISTS idx_answer_wrong ON answer_records(is_correct);
```

## 7. 增删改查SQL语句

### 7.1 学生表CRUD

**新增:**
```sql
INSERT INTO students (name, class_name, grade) VALUES ('张三', '三年级一班', 3);
```

**查询:**
```sql
SELECT * FROM students WHERE student_id = 1;
SELECT * FROM students WHERE class_name = '三年级一班';
```

**更新:**
```sql
UPDATE students SET name = '李四', class_name = '三年级二班' WHERE student_id = 1;
```

**删除:**
```sql
DELETE FROM students WHERE student_id = 1;
```

### 7.2 题目表CRUD

**新增:**
```sql
INSERT INTO questions (expression, answer, type, difficulty) VALUES ('2 + 3', 5, '加法', 1);
```

**查询:**
```sql
SELECT * FROM questions WHERE question_id = 1;
SELECT * FROM questions WHERE type = '加法';
```

**更新:**
```sql
UPDATE questions SET expression = '5 + 5', answer = 10 WHERE question_id = 1;
```

**删除:**
```sql
DELETE FROM questions WHERE question_id = 1;
```

### 7.3 答题记录表CRUD

**新增:**
```sql
INSERT INTO answer_records (student_id, question_id, user_answer, is_correct) VALUES (1, 1, 5, 1);
```

**查询:**
```sql
SELECT * FROM answer_records WHERE student_id = 1;
SELECT * FROM answer_records WHERE is_correct = 0;
```

**删除:**
```sql
DELETE FROM answer_records WHERE record_id = 1;
```

### 7.4 成绩表CRUD

**新增:**
```sql
INSERT INTO scores (student_id, total_questions, correct_count, wrong_count, accuracy, elapsed_time) 
VALUES (1, 10, 8, 2, 80.0, 60.0);
```

**查询:**
```sql
SELECT * FROM scores WHERE student_id = 1;
SELECT * FROM scores ORDER BY exam_date DESC;
```

**删除:**
```sql
DELETE FROM scores WHERE score_id = 1;
```

### 7.5 统计查询

**错题类型统计:**
```sql
SELECT q.type, COUNT(*) as wrong_count
FROM answer_records ar
JOIN questions q ON ar.question_id = q.question_id
WHERE ar.is_correct = 0
GROUP BY q.type;
```

**高频错题:**
```sql
SELECT q.expression, COUNT(*) as wrong_count
FROM answer_records ar
JOIN questions q ON ar.question_id = q.question_id
WHERE ar.is_correct = 0
GROUP BY q.question_id
ORDER BY wrong_count DESC
LIMIT 10;
```

**学生成绩统计:**
```sql
SELECT 
    COUNT(*) as exam_count,
    AVG(accuracy) as avg_accuracy,
    MAX(accuracy) as best_accuracy
FROM scores
WHERE student_id = 1;
```

## 8. 数据库连接封装设计

### 8.1 架构设计

```mermaid
classDiagram
    class DBConnection {
        -_instance
        -_connection
        +connect()
        +execute(sql, params)
        +commit()
        +rollback()
    }

    class DAOFactory {
        +get_student_dao()
        +get_question_dao()
        +get_answer_record_dao()
        +get_score_dao()
    }

    class StudentDAO {
        +add_student()
        +get_student_by_id()
        +get_all_students()
        +update_student()
        +delete_student()
    }

    class QuestionDAO {
        +add_question()
        +get_question_by_id()
        +get_all_questions()
        +get_questions_by_type()
        +update_question()
        +delete_question()
    }

    class AnswerRecordDAO {
        +add_record()
        +get_record_by_id()
        +get_records_by_student()
        +get_wrong_records_by_student()
        +get_wrong_stats_by_type()
    }

    class ScoreDAO {
        +add_score()
        +get_score_by_id()
        +get_scores_by_student()
        +get_student_stats()
        +get_class_stats()
    }

    class DatabaseService {
        -_student_dao
        -_question_dao
        -_record_dao
        -_score_dao
        +save_practice_result()
    }

    DBConnection <|-- StudentDAO
    DBConnection <|-- QuestionDAO
    DBConnection <|-- AnswerRecordDAO
    DBConnection <|-- ScoreDAO
    DAOFactory --> StudentDAO
    DAOFactory --> QuestionDAO
    DAOFactory --> AnswerRecordDAO
    DAOFactory --> ScoreDAO
    DatabaseService --> StudentDAO
    DatabaseService --> QuestionDAO
    DatabaseService --> AnswerRecordDAO
    DatabaseService --> ScoreDAO
```

### 8.2 组件说明

| 组件 | 职责 | 文件路径 |
| :--- | :--- | :--- |
| DBConnection | 数据库连接管理，单例模式 | `src/database/db_connection.py` |
| DBConfig | 数据库配置管理 | `src/database/db_config.py` |
| DAOFactory | DAO对象工厂 | `src/database/dao_factory.py` |
| StudentDAO | 学生数据访问 | `src/database/student_dao.py` |
| QuestionDAO | 题目数据访问 | `src/database/question_dao.py` |
| AnswerRecordDAO | 答题记录数据访问 | `src/database/answer_record_dao.py` |
| ScoreDAO | 成绩数据访问 | `src/database/score_dao.py` |
| DatabaseService | 业务级数据库服务 | `src/database/db_service.py` |

### 8.3 连接流程

```mermaid
flowchart TD
    A[应用层] --> B[DatabaseService]
    B --> C[DAOFactory]
    C --> D[StudentDAO]
    C --> E[QuestionDAO]
    C --> F[AnswerRecordDAO]
    C --> G[ScoreDAO]
    D --> H[DBConnection]
    E --> H
    F --> H
    G --> H
    H --> I[(SQLite数据库)]
```

## 9. 测试数据与单元测试

### 9.1 测试数据

| 学生ID | 姓名 | 班级 | 年级 |
| :--- | :--- | :--- | :--- |
| 1 | 张三 | 三年级一班 | 3 |
| 2 | 李四 | 三年级一班 | 3 |
| 3 | 王五 | 三年级二班 | 3 |
| 4 | 赵六 | 三年级二班 | 3 |
| 5 | 钱七 | 四年级一班 | 4 |
| 6 | 孙八 | 四年级一班 | 4 |

| 题目ID | 表达式 | 答案 | 类型 | 难度 |
| :--- | :--- | :--- | :--- | :--- |
| 1 | 2 + 3 | 5 | 加法 | 1 |
| 2 | 5 + 7 | 12 | 加法 | 1 |
| 3 | 10 + 20 | 30 | 加法 | 2 |
| 4 | 15 + 25 | 40 | 加法 | 2 |
| 5 | 8 - 3 | 5 | 减法 | 1 |
| 6 | 12 - 5 | 7 | 减法 | 1 |
| 7 | 30 - 15 | 15 | 减法 | 2 |
| 8 | 50 - 23 | 27 | 减法 | 2 |
| 9 | 2 x 3 | 6 | 乘法 | 1 |
| 10 | 5 x 6 | 30 | 乘法 | 1 |
| 11 | 12 x 4 | 48 | 乘法 | 2 |
| 12 | 15 x 6 | 90 | 乘法 | 2 |
| 13 | 10 / 2 | 5 | 除法 | 1 |
| 14 | 24 / 3 | 8 | 除法 | 1 |
| 15 | 36 / 6 | 6 | 除法 | 2 |
| 16 | 48 / 8 | 6 | 除法 | 2 |

### 9.2 单元测试覆盖

| 测试类 | 测试方法 | 测试内容 |
| :--- | :--- | :--- |
| TestStudentOperations | test_add_student | 测试添加学生 |
| TestStudentOperations | test_get_student | 测试获取学生 |
| TestStudentOperations | test_update_student | 测试更新学生 |
| TestStudentOperations | test_delete_student | 测试删除学生 |
| TestQuestionOperations | test_add_question | 测试添加题目 |
| TestQuestionOperations | test_get_question | 测试获取题目 |
| TestQuestionOperations | test_get_questions_by_type | 测试按类型获取题目 |
| TestAnswerRecordOperations | test_add_answer_record | 测试添加答题记录 |
| TestAnswerRecordOperations | test_get_wrong_stats | 测试获取错题统计 |
| TestScoreOperations | test_add_score | 测试添加成绩 |
| TestScoreOperations | test_get_student_stats | 测试获取学生统计 |
| TestIntegration | test_save_practice_result | 测试保存练习结果 |

## 10. Git规范配置

### 10.1 .gitignore配置

```gitignore
# 数据库文件
*.db

# Python编译文件
__pycache__/
*.pyc
*.pyo
*.pyd

# 虚拟环境
venv/
.env/

# 构建输出
build/
dist/
*.spec

# 测试
.pytest_cache/
.coverage
htmlcov/

# 日志
*.log

# 操作系统
.DS_Store
Thumbs.db
```

### 10.2 分支管理策略

| 分支 | 用途 |
| :--- | :--- |
| main | 主分支，稳定版本 |
| develop | 开发分支，集成所有功能 |
| feature/* | 功能分支，开发新功能 |
| bugfix/* | bug修复分支 |
| release/* | 发布分支 |

### 10.3 Commit消息规范

```
<类型>(<模块>): <描述>

[正文]

[页脚]
```

**类型说明:**
- feat: 新功能
- fix: 修复bug
- docs: 文档更新
- style: 代码格式调整
- refactor: 重构
- test: 测试更新
- chore: 构建/工具更新

**示例:**
```
feat(database): 添加学生表CRUD操作

- 实现StudentDAO类
- 添加学生增删改查方法
- 添加单元测试

Closes #123
```

### 10.4 代码审查规范

1. 每次提交前运行单元测试
2. 确保代码符合PEP8规范
3. 核心功能需要至少2人审查
4. 文档与代码同步更新