# 口算系统数据字典

## 一、文档信息

| 项目 | 内容 |
| :--- | :--- |
| **文档名称** | 口算系统数据字典 |
| **版本** | v1.0 |
| **创建日期** | 2026年6月4日 |
| **适用范围** | 口算练习系统数据库接入项目 |

---

## 二、数据库概述

| 项目 | 内容 |
| :--- | :--- |
| **数据库名称** | arithmetic.db |
| **数据库类型** | SQLite |
| **存储位置** | `data/arithmetic.db` |
| **表数量** | 4张核心表 |

---

## 三、数据表详细设计

### 3.1 学生表（students）

**表说明**：存储学生基本信息

| 字段名 | 数据类型 | 约束 | 字段释义 |
| :--- | :--- | :--- | :--- |
| student_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 学生唯一标识，自增主键 |
| name | TEXT | NOT NULL | 学生姓名 |
| class_name | TEXT | | 班级名称（如：三年级一班） |
| grade | INTEGER | | 年级（1-6年级） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 记录创建时间 |

**表结构SQL**：
```sql
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class_name TEXT,
    grade INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**索引**：
- 主键索引：`student_id`（自动创建）

---

### 3.2 题库表（questions）

**表说明**：存储口算题目信息

| 字段名 | 数据类型 | 约束 | 字段释义 |
| :--- | :--- | :--- | :--- |
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 题目唯一标识，自增主键 |
| expression | TEXT | NOT NULL | 题目表达式（如："2 + 3"） |
| answer | INTEGER | NOT NULL | 正确答案 |
| type | TEXT | NOT NULL | 题目类型（加法/减法/乘法/除法） |
| difficulty | INTEGER | DEFAULT 1 | 难度等级（1-3，1为简单） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 记录创建时间 |

**表结构SQL**：
```sql
CREATE TABLE IF NOT EXISTS questions (
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    expression TEXT NOT NULL,
    answer INTEGER NOT NULL,
    type TEXT NOT NULL,
    difficulty INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**索引**：
- 主键索引：`question_id`（自动创建）

**type字段取值说明**：
| 值 | 含义 |
| :--- | :--- |
| 加法 | 加法运算题目 |
| 减法 | 减法运算题目 |
| 乘法 | 乘法运算题目 |
| 除法 | 除法运算题目 |

**difficulty字段取值说明**：
| 值 | 含义 |
| :--- | :--- |
| 1 | 简单（10以内运算） |
| 2 | 中等（100以内运算） |
| 3 | 困难（1000以内运算） |

---

### 3.3 答题记录表（answer_records）

**表说明**：存储学生答题记录，记录每道题的答题情况

| 字段名 | 数据类型 | 约束 | 字段释义 |
| :--- | :--- | :--- | :--- |
| record_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 记录唯一标识，自增主键 |
| student_id | INTEGER | NOT NULL, FOREIGN KEY | 关联学生ID，外键关联students表 |
| question_id | INTEGER | NOT NULL, FOREIGN KEY | 关联题目ID，外键关联questions表 |
| user_answer | INTEGER | | 学生作答答案（允许NULL表示未作答） |
| is_correct | BOOLEAN | NOT NULL DEFAULT 0 | 是否正确（0=错误，1=正确） |
| answered_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 答题时间 |

**表结构SQL**：
```sql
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
```

**索引**：
| 索引名 | 字段 | 类型 | 说明 |
| :--- | :--- | :--- | :--- |
| idx_answer_student | student_id | 普通索引 | 加速按学生查询 |
| idx_answer_question | question_id | 普通索引 | 加速按题目查询 |
| idx_answer_wrong | is_correct | 普通索引 | 加速错题统计 |

**is_correct字段取值说明**：
| 值 | 含义 |
| :--- | :--- |
| 0 | 答案错误 |
| 1 | 答案正确 |

---

### 3.4 成绩汇总表（scores）

**表说明**：存储学生每次练习的成绩汇总信息

| 字段名 | 数据类型 | 约束 | 字段释义 |
| :--- | :--- | :--- | :--- |
| score_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 成绩唯一标识，自增主键 |
| student_id | INTEGER | NOT NULL, FOREIGN KEY | 关联学生ID，外键关联students表 |
| total_questions | INTEGER | NOT NULL | 总题数 |
| correct_count | INTEGER | NOT NULL | 正确题数 |
| wrong_count | INTEGER | NOT NULL | 错误题数 |
| accuracy | REAL | NOT NULL | 正确率（0-100） |
| elapsed_time | REAL | NOT NULL | 答题用时（秒） |
| exam_date | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 考试/练习日期 |

**表结构SQL**：
```sql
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
```

**索引**：
| 索引名 | 字段 | 类型 | 说明 |
| :--- | :--- | :--- | :--- |
| idx_scores_student | student_id | 普通索引 | 加速按学生查询成绩 |

---

## 四、表关系图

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

---

## 五、数据字典汇总表

### 5.1 字段统计

| 表名 | 字段数 | 主键数 | 外键数 | 索引数 |
| :--- | :--- | :--- | :--- | :--- |
| students | 5 | 1 | 0 | 1 |
| questions | 6 | 1 | 0 | 1 |
| answer_records | 6 | 1 | 2 | 4 |
| scores | 8 | 1 | 1 | 2 |
| **总计** | **25** | **4** | **3** | **8** |

### 5.2 外键关系表

| 外键字段 | 所属表 | 关联表 | 关联字段 |
| :--- | :--- | :--- | :--- |
| student_id | answer_records | students | student_id |
| question_id | answer_records | questions | question_id |
| student_id | scores | students | student_id |

### 5.3 索引汇总表

| 索引名 | 所属表 | 字段 | 类型 |
| :--- | :--- | :--- | :--- |
| PRIMARY | students | student_id | 主键索引 |
| PRIMARY | questions | question_id | 主键索引 |
| PRIMARY | answer_records | record_id | 主键索引 |
| idx_answer_student | answer_records | student_id | 普通索引 |
| idx_answer_question | answer_records | question_id | 普通索引 |
| idx_answer_wrong | answer_records | is_correct | 普通索引 |
| PRIMARY | scores | score_id | 主键索引 |
| idx_scores_student | scores | student_id | 普通索引 |

---

## 六、数据约束说明

### 6.1 完整性约束

| 约束类型 | 说明 | 应用位置 |
| :--- | :--- | :--- |
| NOT NULL | 字段值不能为空 | students.name, answer_records.student_id等 |
| PRIMARY KEY | 唯一标识记录 | 各表的ID字段 |
| FOREIGN KEY | 维护表间引用完整性 | answer_records.student_id等 |
| DEFAULT | 默认值 | created_at, difficulty, is_correct |

### 6.2 业务规则约束

| 规则 | 说明 |
| :--- | :--- |
| 正确率范围 | accuracy字段值必须在0-100之间 |
| 难度等级 | difficulty字段值必须为1、2或3 |
| 题目类型 | type字段值必须为"加法"、"减法"、"乘法"或"除法" |
| 成绩一致性 | correct_count + wrong_count = total_questions |

---

**文档结束**