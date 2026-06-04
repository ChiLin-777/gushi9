# 口算系统ER概念模型

## 一、文档信息

| 项目 | 内容 |
| :--- | :--- |
| **文档名称** | 口算系统ER概念模型 |
| **版本** | v1.0 |
| **创建日期** | 2026年6月4日 |
| **适用范围** | 口算练习系统数据库接入项目 |

---

## 二、实体梳理

### 2.1 实体列表

| 实体名称 | 英文名称 | 说明 |
| :--- | :--- | :--- |
| 学生 | Student | 系统的使用者，进行口算练习 |
| 题目 | Question | 口算题库中的题目 |
| 答题记录 | AnswerRecord | 学生作答的每道题的记录 |
| 成绩汇总 | Score | 学生每次练习的成绩统计 |

---

## 三、实体属性

### 3.1 学生实体（Student）

| 属性名称 | 英文名称 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| 学生ID | student_id | INTEGER | 主键，自增 | 学生唯一标识 |
| 姓名 | name | TEXT | 非空 | 学生姓名 |
| 班级 | class_name | TEXT | 可空 | 所属班级名称 |
| 年级 | grade | INTEGER | 可空 | 所属年级（1-6） |
| 创建时间 | created_at | TIMESTAMP | 默认当前时间 | 记录创建时间 |

**实体符号表示**：
```
Student(student_id, name, class_name, grade, created_at)
PK: student_id
```

---

### 3.2 题目实体（Question）

| 属性名称 | 英文名称 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| 题目ID | question_id | INTEGER | 主键，自增 | 题目唯一标识 |
| 表达式 | expression | TEXT | 非空 | 题目表达式（如"2 + 3"） |
| 答案 | answer | INTEGER | 非空 | 正确答案 |
| 类型 | type | TEXT | 非空 | 运算类型（加法/减法/乘法/除法） |
| 难度 | difficulty | INTEGER | 默认1 | 难度等级（1-3） |
| 创建时间 | created_at | TIMESTAMP | 默认当前时间 | 记录创建时间 |

**实体符号表示**：
```
Question(question_id, expression, answer, type, difficulty, created_at)
PK: question_id
```

---

### 3.3 答题记录实体（AnswerRecord）

| 属性名称 | 英文名称 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| 记录ID | record_id | INTEGER | 主键，自增 | 记录唯一标识 |
| 学生ID | student_id | INTEGER | 外键，非空 | 关联学生 |
| 题目ID | question_id | INTEGER | 外键，非空 | 关联题目 |
| 学生答案 | user_answer | INTEGER | 可空 | 学生作答的答案 |
| 是否正确 | is_correct | BOOLEAN | 默认0 | 答案是否正确 |
| 答题时间 | answered_at | TIMESTAMP | 默认当前时间 | 作答时间 |

**实体符号表示**：
```
AnswerRecord(record_id, student_id, question_id, user_answer, is_correct, answered_at)
PK: record_id
FK: student_id → Student.student_id
FK: question_id → Question.question_id
```

---

### 3.4 成绩汇总实体（Score）

| 属性名称 | 英文名称 | 数据类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- | :--- |
| 成绩ID | score_id | INTEGER | 主键，自增 | 成绩唯一标识 |
| 学生ID | student_id | INTEGER | 外键，非空 | 关联学生 |
| 总题数 | total_questions | INTEGER | 非空 | 本次练习总题数 |
| 正确数 | correct_count | INTEGER | 非空 | 正确题数 |
| 错误数 | wrong_count | INTEGER | 非空 | 错误题数 |
| 正确率 | accuracy | REAL | 非空 | 正确率（0-100） |
| 用时 | elapsed_time | REAL | 非空 | 答题用时（秒） |
| 考试日期 | exam_date | TIMESTAMP | 默认当前时间 | 练习日期 |

**实体符号表示**：
```
Score(score_id, student_id, total_questions, correct_count, wrong_count, accuracy, elapsed_time, exam_date)
PK: score_id
FK: student_id → Student.student_id
```

---

## 四、实体间关系

### 4.1 关系列表

| 关系编号 | 关系名称 | 源实体 | 目标实体 | 关系类型 | 说明 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| R1 | 答题关系 | Student | AnswerRecord | 一对多 | 一个学生有多条答题记录 |
| R2 | 成绩关系 | Student | Score | 一对多 | 一个学生有多次成绩记录 |
| R3 | 包含关系 | Question | AnswerRecord | 一对多 | 一道题目可以被多次作答 |

### 4.2 关系详细说明

#### R1: Student → AnswerRecord（一对多）

**关系含义**：一个学生可以有多条答题记录，每条答题记录属于一个学生。

**基数约束**：
- 学生端：1（必须存在）
- 答题记录端：0..n（可以有0条或多条记录）

**关系表示**：
```
Student 1 → * AnswerRecord
```

**实际场景**：
- 张三同学（student_id=1）可以有10条、20条甚至更多答题记录
- 每条答题记录都通过student_id字段关联到具体的学生

---

#### R2: Student → Score（一对多）

**关系含义**：一个学生可以有多次练习成绩，每次成绩属于一个学生。

**基数约束**：
- 学生端：1（必须存在）
- 成绩端：0..n（可以有0次或多次成绩）

**关系表示**：
```
Student 1 → * Score
```

**实际场景**：
- 李四同学（student_id=2）每周练习3次，就会有3条成绩记录
- 新注册的学生还没有练习，成绩记录为0条

---

#### R3: Question → AnswerRecord（一对多）

**关系含义**：一道题目可以被多个学生作答多次，每次作答记录关联到一道题目。

**基数约束**：
- 题目端：1（必须存在）
- 答题记录端：0..n（可以被作答0次或多次）

**关系表示**：
```
Question 1 → * AnswerRecord
```

**实际场景**：
- 题目"2 + 3"（question_id=1）可能被全班30个学生都做过
- 每做一次就产生一条答题记录

---

## 五、文字版ER概念模型

### 5.1 ER模型结构图

```
┌─────────────────────────────────────────────────────────────────┐
│                      ER概念模型图                               │
├─────────────────────────────────────────────────────────────────┤
│                                                                 │
│    ┌─────────────────┐        一对多        ┌─────────────────┐ │
│    │     Student     │─────────────────────>│  AnswerRecord   │ │
│    │                 │                      │                 │ │
│    │ • student_id PK │                      │ • record_id PK  │ │
│    │ • name          │                      │ • student_id FK │ │
│    │ • class_name    │                      │ • question_id FK│ │
│    │ • grade         │                      │ • user_answer   │ │
│    │ • created_at    │                      │ • is_correct    │ │
│    └─────────────────┘                      │ • answered_at   │ │
│         │                                   └────────┬────────┘ │
│         │                                           │           │
│         │ 一对多                                     │           │
│         ▼                                           │ 一对多     │
│    ┌─────────────────┐                              │           │
│    │      Score      │◄──────────────────────────────┘           │
│    │                 │                                          │
│    │ • score_id PK   │                                          │
│    │ • student_id FK │                                          │
│    │ • total_questions│                                         │
│    │ • correct_count │                                          │
│    │ • wrong_count   │                                          │
│    │ • accuracy      │                                          │
│    │ • elapsed_time  │                                          │
│    │ • exam_date     │                                          │
│    └─────────────────┘                                          │
│                                                                 │
│    ┌─────────────────┐        一对多                            │
│    │    Question     │─────────────────────┐                   │
│    │                 │                     │                   │
│    │ • question_id PK│                     ▼                   │
│    │ • expression    │            ┌─────────────────┐           │
│    │ • answer        │            │  AnswerRecord   │           │
│    │ • type          │            │    (同上)       │           │
│    │ • difficulty    │            └─────────────────┘           │
│    │ • created_at    │                                          │
│    └─────────────────┘                                          │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

### 5.2 关系矩阵表

|  | Student | Question | AnswerRecord | Score |
| :--- | :--- | :--- | :--- | :--- |
| **Student** | - | - | 1→* | 1→* |
| **Question** | - | - | 1→* | - |
| **AnswerRecord** | *←1 | *←1 | - | - |
| **Score** | *←1 | - | - | - |

**符号说明**：
- `1→*`：一对多关系（左侧实体1个对应右侧实体多个）
- `*←1`：一对多关系的反向表示
- `-`：无直接关系

---

### 5.3 关系ER图（Mermaid格式）

```mermaid
erDiagram
    STUDENT ||--o{ ANSWER_RECORD : "答题"
    STUDENT ||--o{ SCORE : "成绩"
    QUESTION ||--o{ ANSWER_RECORD : "包含"

    STUDENT {
        INTEGER student_id PK
        TEXT name
        TEXT class_name
        INTEGER grade
        TIMESTAMP created_at
    }

    QUESTION {
        INTEGER question_id PK
        TEXT expression
        INTEGER answer
        TEXT type
        INTEGER difficulty
        TIMESTAMP created_at
    }

    ANSWER_RECORD {
        INTEGER record_id PK
        INTEGER student_id FK
        INTEGER question_id FK
        INTEGER user_answer
        BOOLEAN is_correct
        TIMESTAMP answered_at
    }

    SCORE {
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

## 六、概念模型要点总结

### 6.1 实体总数：4个
- Student（学生）
- Question（题目）
- AnswerRecord（答题记录）
- Score（成绩汇总）

### 6.2 关系总数：3个（均为一对多）
- Student → AnswerRecord（1:n）
- Student → Score（1:n）
- Question → AnswerRecord（1:n）

### 6.3 主键总数：4个
- student_id（Student）
- question_id（Question）
- record_id（AnswerRecord）
- score_id（Score）

### 6.4 外键总数：3个
- AnswerRecord.student_id（引用Student.student_id）
- AnswerRecord.question_id（引用Question.question_id）
- Score.student_id（引用Student.student_id）

### 6.5 设计特点
1. **无多对多关系**：所有关系均为一对多，结构清晰
2. **数据规范化**：符合第三范式（3NF），无冗余数据
3. **完整性约束**：通过外键维护数据一致性
4. **时间追踪**：所有实体都包含创建/记录时间字段

---

**文档结束**