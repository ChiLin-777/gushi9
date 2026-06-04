# 口算系统关系数据表设计

## 一、文档信息

| 项目 | 内容 |
| :--- | :--- |
| **文档名称** | ER模型到关系数据表转换设计 |
| **版本** | v1.0 |
| **创建日期** | 2026年6月4日 |
| **适用范围** | 口算练习系统数据库接入项目 |

---

## 二、ER到关系转换说明

### 2.1 转换规则

| 转换规则 | 说明 |
| :--- | :--- |
| 实体转换 | 每个实体转换为一个关系表 |
| 属性转换 | 每个属性转换为表中的一列 |
| 主键转换 | 实体的主键转换为表的主键 |
| 一对多关系 | 通过外键实现，在"多"端添加外键列引用"一"端的主键 |
| 时间属性 | 使用TIMESTAMP类型，默认值为当前时间 |

### 2.2 转换步骤

1. **学生实体** → students表
2. **题目实体** → questions表
3. **答题记录实体** → answer_records表（包含两个外键）
4. **成绩汇总实体** → scores表（包含一个外键）

---

## 三、关系数据表设计

### 3.1 students表（学生表）

**来源实体**：Student

| 字段名 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| student_id | INTEGER | **PRIMARY KEY AUTOINCREMENT** | 学生唯一标识，自增主键 |
| name | TEXT | NOT NULL | 学生姓名 |
| class_name | TEXT | | 班级名称 |
| grade | INTEGER | | 年级（1-6） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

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

**约束说明**：
- ✅ `student_id`：主键约束，唯一标识每个学生
- ✅ `name`：非空约束，学生必须有姓名

---

### 3.2 questions表（题库表）

**来源实体**：Question

| 字段名 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| question_id | INTEGER | **PRIMARY KEY AUTOINCREMENT** | 题目唯一标识，自增主键 |
| expression | TEXT | NOT NULL | 题目表达式 |
| answer | INTEGER | NOT NULL | 正确答案 |
| type | TEXT | NOT NULL | 题目类型 |
| difficulty | INTEGER | DEFAULT 1 | 难度等级（1-3） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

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

**约束说明**：
- ✅ `question_id`：主键约束，唯一标识每个题目
- ✅ `expression`：非空约束，题目必须有表达式
- ✅ `answer`：非空约束，题目必须有正确答案
- ✅ `type`：非空约束，题目必须有类型

---

### 3.3 answer_records表（答题记录表）

**来源实体**：AnswerRecord  
**关联关系**：Student(1)→AnswerRecord(*), Question(1)→AnswerRecord(*)

| 字段名 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| record_id | INTEGER | **PRIMARY KEY AUTOINCREMENT** | 记录唯一标识，自增主键 |
| student_id | INTEGER | **NOT NULL, FOREIGN KEY** | 关联学生ID |
| question_id | INTEGER | **NOT NULL, FOREIGN KEY** | 关联题目ID |
| user_answer | INTEGER | | 学生答案 |
| is_correct | BOOLEAN | NOT NULL DEFAULT 0 | 是否正确 |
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

**约束说明**：
- ✅ `record_id`：主键约束，唯一标识每条答题记录
- ✅ `student_id`：外键约束，引用students表的student_id
- ✅ `question_id`：外键约束，引用questions表的question_id
- ✅ 外键级联：删除学生/题目时，相关答题记录应被删除或限制

---

### 3.4 scores表（成绩汇总表）

**来源实体**：Score  
**关联关系**：Student(1)→Score(*)

| 字段名 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| score_id | INTEGER | **PRIMARY KEY AUTOINCREMENT** | 成绩唯一标识，自增主键 |
| student_id | INTEGER | **NOT NULL, FOREIGN KEY** | 关联学生ID |
| total_questions | INTEGER | NOT NULL | 总题数 |
| correct_count | INTEGER | NOT NULL | 正确数 |
| wrong_count | INTEGER | NOT NULL | 错误数 |
| accuracy | REAL | NOT NULL | 正确率（0-100） |
| elapsed_time | REAL | NOT NULL | 用时（秒） |
| exam_date | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 考试日期 |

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

**约束说明**：
- ✅ `score_id`：主键约束，唯一标识每次成绩记录
- ✅ `student_id`：外键约束，引用students表的student_id
- ✅ `total_questions/correct_count/wrong_count`：非空约束，必须记录完整

---

## 四、约束汇总表

### 4.1 主键约束

| 表名 | 主键字段 | 类型 |
| :--- | :--- | :--- |
| students | student_id | INTEGER AUTOINCREMENT |
| questions | question_id | INTEGER AUTOINCREMENT |
| answer_records | record_id | INTEGER AUTOINCREMENT |
| scores | score_id | INTEGER AUTOINCREMENT |

### 4.2 外键约束

| 表名 | 外键字段 | 引用表 | 引用字段 |
| :--- | :--- | :--- | :--- |
| answer_records | student_id | students | student_id |
| answer_records | question_id | questions | question_id |
| scores | student_id | students | student_id |

### 4.3 非空约束

| 表名 | 非空字段 |
| :--- | :--- |
| students | name |
| questions | expression, answer, type |
| answer_records | student_id, question_id, is_correct |
| scores | student_id, total_questions, correct_count, wrong_count, accuracy, elapsed_time |

---

## 五、关系数据表结构图

```
┌─────────────────────────────────────────────────────────────────────────┐
│                         关系数据表结构                                 │
├─────────────────────────────────────────────────────────────────────────┤
│                                                                         │
│  students (学生表)                                                      │
│  ┌─────────────────────────────────────────┐                            │
│  │ student_id INTEGER PRIMARY KEY AUTOINC  │◄──┐                       │
│  │ name TEXT NOT NULL                      │   │                       │
│  │ class_name TEXT                         │   │                       │
│  │ grade INTEGER                          │   │                       │
│  │ created_at TIMESTAMP DEFAULT CURRENT   │   │                       │
│  └─────────────────────────────────────────┘   │                       │
│       │                                        │                       │
│       │ 1                                      │ 1                     │
│       ▼                                        ▼                       │
│  ┌────────────────────────────────────────────────────────────┐        │
│  │              answer_records (答题记录表)                    │        │
│  │  ┌──────────────────────────────────────────────────────┐  │        │
│  │  │ record_id INTEGER PRIMARY KEY AUTOINC                │  │        │
│  │  │ student_id INTEGER NOT NULL FOREIGN KEY ────────────┼──┘        │
│  │  │ question_id INTEGER NOT NULL FOREIGN KEY ───┐       │           │
│  │  │ user_answer INTEGER                          │       │           │
│  │  │ is_correct BOOLEAN NOT NULL DEFAULT 0        │       │           │
│  │  │ answered_at TIMESTAMP DEFAULT CURRENT        │       │           │
│  │  └──────────────────────────────────────────────┘       │           │
│  └──────────────────────────────────────────────────────────┘           │
│                                        │                                │
│  questions (题库表)                    │ 1                              │
│  ┌─────────────────────────────────────┼───────────────┐                │
│  │ question_id INTEGER PRIMARY KEY AUTOINC             │◄───────────────┘
│  │ expression TEXT NOT NULL                            │                │
│  │ answer INTEGER NOT NULL                             │                │
│  │ type TEXT NOT NULL                                  │                │
│  │ difficulty INTEGER DEFAULT 1                        │                │
│  │ created_at TIMESTAMP DEFAULT CURRENT                │                │
│  └─────────────────────────────────────────────────────┘                │
│                                                                         │
│  scores (成绩汇总表)                                                     │
│  ┌─────────────────────────────────────────────────┐                    │
│  │ score_id INTEGER PRIMARY KEY AUTOINC            │                    │
│  │ student_id INTEGER NOT NULL FOREIGN KEY ────────┼───────────────────┘
│  │ total_questions INTEGER NOT NULL                │                    │
│  │ correct_count INTEGER NOT NULL                  │                    │
│  │ wrong_count INTEGER NOT NULL                    │                    │
│  │ accuracy REAL NOT NULL                          │                    │
│  │ elapsed_time REAL NOT NULL                      │                    │
│  │ exam_date TIMESTAMP DEFAULT CURRENT             │                    │
│  └─────────────────────────────────────────────────┘                    │
│                                                                         │
└─────────────────────────────────────────────────────────────────────────┘
```

---

## 六、索引设计

| 表名 | 索引名 | 字段 | 类型 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| students | PRIMARY | student_id | 主键索引 | 自动创建 |
| questions | PRIMARY | question_id | 主键索引 | 自动创建 |
| answer_records | PRIMARY | record_id | 主键索引 | 自动创建 |
| answer_records | idx_answer_student | student_id | 普通索引 | 加速学生答题记录查询 |
| answer_records | idx_answer_question | question_id | 普通索引 | 加速题目答题记录查询 |
| answer_records | idx_answer_wrong | is_correct | 普通索引 | 加速错题统计 |
| scores | PRIMARY | score_id | 主键索引 | 自动创建 |
| scores | idx_scores_student | student_id | 普通索引 | 加速学生成绩查询 |

---

## 七、数据完整性保障

### 7.1 参照完整性

| 规则 | 说明 |
| :--- | :--- |
| 答题记录必须关联存在的学生 | answer_records.student_id必须在students表中存在 |
| 答题记录必须关联存在的题目 | answer_records.question_id必须在questions表中存在 |
| 成绩记录必须关联存在的学生 | scores.student_id必须在students表中存在 |

### 7.2 业务完整性

| 规则 | 说明 |
| :--- | :--- |
| 正确率范围 | accuracy必须在0-100之间 |
| 成绩一致性 | correct_count + wrong_count = total_questions |
| 难度等级 | difficulty必须为1、2或3 |
| 题目类型 | type必须为"加法"、"减法"、"乘法"或"除法" |

---

## 八、转换总结

| 步骤 | 内容 | 状态 |
| :--- | :--- | :--- |
| 1 | 学生实体 → students表 | ✅ 完成 |
| 2 | 题目实体 → questions表 | ✅ 完成 |
| 3 | 答题记录实体 → answer_records表 | ✅ 完成（含2个外键） |
| 4 | 成绩汇总实体 → scores表 | ✅ 完成（含1个外键） |
| 5 | 添加索引优化查询 | ✅ 完成 |

**文档结束**