# 口算系统SQLite物理设计

## 一、文档信息

| 项目 | 内容 |
| :--- | :--- |
| **文档名称** | SQLite物理落地设计 |
| **版本** | v1.0 |
| **创建日期** | 2026年6月4日 |
| **适用范围** | 口算练习系统数据库接入项目 |

---

## 二、数据库基本配置

| 配置项 | 值 | 说明 |
| :--- | :--- | :--- |
| **数据库文件名** | `math.db` | SQLite数据库文件名称 |
| **存储路径** | `data/math.db` | 相对于项目根目录的路径 |
| **数据库类型** | SQLite 3.x | 嵌入式关系型数据库 |
| **字符编码** | UTF-8 | 支持中文存储 |
| **事务支持** | ACID | 完整事务支持 |

---

## 三、建表SQL语句

### 3.1 students表（学生表）

**功能**：存储学生基本信息

```sql
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class_name TEXT,
    grade INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

**字段说明**：
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| student_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 学生唯一标识 |
| name | TEXT | NOT NULL | 学生姓名 |
| class_name | TEXT | | 班级名称 |
| grade | INTEGER | | 年级（1-6） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

---

### 3.2 questions表（题库表）

**功能**：存储口算题目信息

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

**字段说明**：
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| question_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 题目唯一标识 |
| expression | TEXT | NOT NULL | 题目表达式（如"2 + 3"） |
| answer | INTEGER | NOT NULL | 正确答案 |
| type | TEXT | NOT NULL | 运算类型（加法/减法/乘法/除法） |
| difficulty | INTEGER | DEFAULT 1 | 难度等级（1-3） |
| created_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 创建时间 |

---

### 3.3 answer_records表（答题记录表）

**功能**：存储学生答题记录

```sql
CREATE TABLE IF NOT EXISTS answer_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    user_answer INTEGER,
    is_correct BOOLEAN NOT NULL DEFAULT 0,
    answered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions(question_id) ON DELETE CASCADE
);
```

**字段说明**：
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| record_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 记录唯一标识 |
| student_id | INTEGER | NOT NULL, FOREIGN KEY | 关联学生ID |
| question_id | INTEGER | NOT NULL, FOREIGN KEY | 关联题目ID |
| user_answer | INTEGER | | 学生答案 |
| is_correct | BOOLEAN | NOT NULL DEFAULT 0 | 是否正确 |
| answered_at | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 答题时间 |

**外键级联**：
- `ON DELETE CASCADE`：删除学生/题目时，自动删除相关答题记录

---

### 3.4 scores表（成绩汇总表）

**功能**：存储学生练习成绩汇总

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
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);
```

**字段说明**：
| 字段名 | 类型 | 约束 | 说明 |
| :--- | :--- | :--- | :--- |
| score_id | INTEGER | PRIMARY KEY AUTOINCREMENT | 成绩唯一标识 |
| student_id | INTEGER | NOT NULL, FOREIGN KEY | 关联学生ID |
| total_questions | INTEGER | NOT NULL | 总题数 |
| correct_count | INTEGER | NOT NULL | 正确数 |
| wrong_count | INTEGER | NOT NULL | 错误数 |
| accuracy | REAL | NOT NULL | 正确率（0-100） |
| elapsed_time | REAL | NOT NULL | 用时（秒） |
| exam_date | TIMESTAMP | DEFAULT CURRENT_TIMESTAMP | 考试日期 |

**外键级联**：
- `ON DELETE CASCADE`：删除学生时，自动删除相关成绩记录

---

## 四、索引设计

### 4.1 索引创建SQL

```sql
-- 答题记录表索引
CREATE INDEX IF NOT EXISTS idx_answer_student ON answer_records(student_id);
CREATE INDEX IF NOT EXISTS idx_answer_question ON answer_records(question_id);
CREATE INDEX IF NOT EXISTS idx_answer_wrong ON answer_records(is_correct);
CREATE INDEX IF NOT EXISTS idx_answer_time ON answer_records(answered_at);

-- 成绩表索引
CREATE INDEX IF NOT EXISTS idx_scores_student ON scores(student_id);
CREATE INDEX IF NOT EXISTS idx_scores_date ON scores(exam_date);

-- 题目表索引
CREATE INDEX IF NOT EXISTS idx_questions_type ON questions(type);
CREATE INDEX IF NOT EXISTS idx_questions_difficulty ON questions(difficulty);
```

### 4.2 索引汇总表

| 索引名 | 所属表 | 字段 | 类型 | 用途 |
| :--- | :--- | :--- | :--- | :--- |
| idx_answer_student | answer_records | student_id | 普通索引 | 加速按学生查询答题记录 |
| idx_answer_question | answer_records | question_id | 普通索引 | 加速按题目查询答题记录 |
| idx_answer_wrong | answer_records | is_correct | 普通索引 | 加速错题统计查询 |
| idx_answer_time | answer_records | answered_at | 普通索引 | 加速按时间范围查询 |
| idx_scores_student | scores | student_id | 普通索引 | 加速按学生查询成绩 |
| idx_scores_date | scores | exam_date | 普通索引 | 加速按日期查询成绩 |
| idx_questions_type | questions | type | 普通索引 | 加速按类型查询题目 |
| idx_questions_difficulty | questions | difficulty | 普通索引 | 加速按难度查询题目 |

### 4.3 索引设计原则

| 原则 | 说明 |
| :--- | :--- |
| **主键索引** | SQLite自动为PRIMARY KEY创建索引 |
| **外键索引** | 外键字段建议创建索引，加速连接查询 |
| **查询频繁字段** | WHERE条件、ORDER BY字段创建索引 |
| **组合索引** | 多条件查询考虑组合索引（如student_id + answered_at） |

---

## 五、完整初始化SQL脚本

```sql
-- 口算系统数据库初始化脚本
-- 数据库文件名: math.db

-- 删除已存在的表（开发环境）
DROP TABLE IF EXISTS scores;
DROP TABLE IF EXISTS answer_records;
DROP TABLE IF EXISTS questions;
DROP TABLE IF EXISTS students;

-- 创建学生表
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    class_name TEXT,
    grade INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建题库表
CREATE TABLE IF NOT EXISTS questions (
    question_id INTEGER PRIMARY KEY AUTOINCREMENT,
    expression TEXT NOT NULL,
    answer INTEGER NOT NULL,
    type TEXT NOT NULL,
    difficulty INTEGER DEFAULT 1,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- 创建答题记录表
CREATE TABLE IF NOT EXISTS answer_records (
    record_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    question_id INTEGER NOT NULL,
    user_answer INTEGER,
    is_correct BOOLEAN NOT NULL DEFAULT 0,
    answered_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE,
    FOREIGN KEY (question_id) REFERENCES questions(question_id) ON DELETE CASCADE
);

-- 创建成绩汇总表
CREATE TABLE IF NOT EXISTS scores (
    score_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    total_questions INTEGER NOT NULL,
    correct_count INTEGER NOT NULL,
    wrong_count INTEGER NOT NULL,
    accuracy REAL NOT NULL,
    elapsed_time REAL NOT NULL,
    exam_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (student_id) REFERENCES students(student_id) ON DELETE CASCADE
);

-- 创建索引
CREATE INDEX IF NOT EXISTS idx_answer_student ON answer_records(student_id);
CREATE INDEX IF NOT EXISTS idx_answer_question ON answer_records(question_id);
CREATE INDEX IF NOT EXISTS idx_answer_wrong ON answer_records(is_correct);
CREATE INDEX IF NOT EXISTS idx_answer_time ON answer_records(answered_at);
CREATE INDEX IF NOT EXISTS idx_scores_student ON scores(student_id);
CREATE INDEX IF NOT EXISTS idx_scores_date ON scores(exam_date);
CREATE INDEX IF NOT EXISTS idx_questions_type ON questions(type);
CREATE INDEX IF NOT EXISTS idx_questions_difficulty ON questions(difficulty);

-- 插入初始数据
INSERT INTO questions (expression, answer, type, difficulty) VALUES
('2 + 3', 5, '加法', 1),
('5 + 7', 12, '加法', 1),
('10 + 20', 30, '加法', 2),
('8 - 3', 5, '减法', 1),
('12 - 5', 7, '减法', 1),
('30 - 15', 15, '减法', 2),
('2 x 3', 6, '乘法', 1),
('5 x 6', 30, '乘法', 1),
('12 x 4', 48, '乘法', 2),
('10 / 2', 5, '除法', 1),
('24 / 3', 8, '除法', 1),
('36 / 6', 6, '除法', 2);

INSERT INTO students (name, class_name, grade) VALUES
('张三', '三年级一班', 3),
('李四', '三年级一班', 3),
('王五', '三年级二班', 3);

SELECT '数据库初始化完成' AS result;
```

---

## 六、数据库文件管理

### 6.1 文件路径配置

| 环境 | 文件路径 |
| :--- | :--- |
| 开发环境 | `data/math.db` |
| 测试环境 | `tests/data/math_test.db` |
| 生产环境 | `data/math.db` |

### 6.2 备份策略

| 策略 | 说明 |
| :--- | :--- |
| 定期备份 | 每天凌晨自动备份数据库文件 |
| 增量备份 | 记录每次变更，支持增量恢复 |
| 异地备份 | 将备份文件存储到不同位置 |

---

## 七、物理设计总结

### 7.1 表结构统计

| 表名 | 字段数 | 主键 | 外键 | 索引数 |
| :--- | :--- | :--- | :--- | :--- |
| students | 5 | 1 | 0 | 1 |
| questions | 6 | 1 | 0 | 3 |
| answer_records | 6 | 1 | 2 | 5 |
| scores | 8 | 1 | 1 | 3 |
| **总计** | **25** | **4** | **3** | **12** |

### 7.2 设计特点

| 特点 | 说明 |
| :--- | :--- |
| **嵌入式数据库** | SQLite无需独立服务，部署简单 |
| **级联删除** | 外键设置ON DELETE CASCADE，保证数据一致性 |
| **索引优化** | 根据查询需求合理创建索引 |
| **UTF-8编码** | 支持中文存储和查询 |
| **自动增量** | 主键使用AUTOINCREMENT，简化开发 |

---

**文档结束**