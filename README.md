# 口算练习系统

一个基于Python和SQLite的口算练习系统，支持学生答题、成绩统计和错题分析功能。

## 一、项目简介

本系统旨在帮助小学生进行口算练习，教师可以查看学生成绩和错题统计，便于分析易错题型。

### 功能特性

- ✅ 学生登录答题
- ✅ 自动保存答题记录
- ✅ 成绩统计与分析
- ✅ 错题统计与高频错题分析
- ✅ 教师查看成绩报表
- ✅ SQLite数据库持久化

### 技术栈

| 分类 | 技术 | 版本 |
| :--- | :--- | :--- |
| 语言 | Python | 3.10+ |
| 数据库 | SQLite | 3.x |
| 测试 | pytest | 7.x+ |

---

## 二、快速开始

### 2.1 环境要求

- Python 3.10 或更高版本
- SQLite 3.0 或更高版本

### 2.2 安装依赖

```bash
pip install -r requirements.txt
```

### 2.3 初始化数据库

```bash
python init_database.py
```

### 2.4 运行测试

```bash
python -m pytest tests/ -v
```

---

## 三、项目结构

```
├── src/                     # 源代码目录
│   ├── __init__.py
│   ├── database/           # 数据库模块
│   │   ├── __init__.py
│   │   ├── db_util.py      # 数据库工具类（单例模式）
│   │   ├── db_init.py      # 数据库初始化
│   │   └── db_config.py    # 数据库配置
│   ├── gui/                # GUI模块（保留原有功能）
│   └── utils/              # 工具函数
├── tests/                  # 单元测试
│   └── test_db_operations.py
├── data/                   # 数据库文件目录
│   └── math.db             # SQLite数据库文件
├── docs/                   # 文档目录
│   ├── use_case_report.md  # 用例报告
│   ├── data_dictionary.md  # 数据字典
│   ├── er_conceptual_model.md
│   ├── relational_design.md
│   ├── physical_design.md
│   └── sql_examples.md     # SQL示例
├── init_database.py        # 数据库初始化脚本
├── requirements.txt        # 依赖清单
├── CODE_STYLE.md           # 编码规范
├── GIT_GUIDE.md            # Git规范
└── README.md               # 项目说明
```

---

## 四、数据库设计

### 4.1 数据表结构

| 表名 | 说明 |
| :--- | :--- |
| `students` | 学生信息表 |
| `questions` | 题库表 |
| `answer_records` | 答题记录表 |
| `scores` | 成绩汇总表 |

### 4.2 核心表结构

**students（学生表）**
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| student_id | INTEGER | 主键，自增 |
| name | TEXT | 学生姓名 |
| class_name | TEXT | 班级名称 |
| grade | INTEGER | 年级 |
| created_at | TIMESTAMP | 创建时间 |

**questions（题库表）**
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| question_id | INTEGER | 主键，自增 |
| expression | TEXT | 题目表达式 |
| answer | INTEGER | 正确答案 |
| type | TEXT | 题目类型（加法/减法/乘法/除法） |
| difficulty | INTEGER | 难度等级（1-3） |

**answer_records（答题记录表）**
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| record_id | INTEGER | 主键，自增 |
| student_id | INTEGER | 学生ID（外键） |
| question_id | INTEGER | 题目ID（外键） |
| user_answer | INTEGER | 学生答案 |
| is_correct | BOOLEAN | 是否正确 |

**scores（成绩汇总表）**
| 字段 | 类型 | 说明 |
| :--- | :--- | :--- |
| score_id | INTEGER | 主键，自增 |
| student_id | INTEGER | 学生ID（外键） |
| total_questions | INTEGER | 总题数 |
| correct_count | INTEGER | 正确数 |
| wrong_count | INTEGER | 错误数 |
| accuracy | REAL | 正确率 |
| elapsed_time | REAL | 用时（秒） |

---

## 五、核心API

### 5.1 数据库工具类

```python
from src.database import DBUtil

# 获取数据库实例（单例模式）
db = DBUtil.get_instance()

# 插入数据
student_id = db.insert("students", {
    "name": "小明",
    "class_name": "三年级一班",
    "grade": 3
})

# 查询数据
students = db.fetch_all("SELECT * FROM students")

# 更新数据
db.update("students", {"class_name": "三年级二班"}, "student_id = ?", (student_id,))

# 删除数据
db.delete("students", "student_id = ?", (student_id,))

# 使用上下文管理器（自动事务）
with db:
    db.insert("questions", {...})
    db.insert("answer_records", {...})
```

### 5.2 错题统计

```python
# 统计学生错题数量
wrong_count = db.fetch_value("""
    SELECT COUNT(*) FROM answer_records 
    WHERE student_id = ? AND is_correct = 0
""", (student_id,))

# 获取高频错题TOP10
high_freq = db.fetch_all("""
    SELECT q.expression, COUNT(*) as wrong_count
    FROM answer_records ar
    JOIN questions q ON ar.question_id = q.question_id
    WHERE ar.is_correct = 0
    GROUP BY q.question_id
    ORDER BY wrong_count DESC
    LIMIT 10
""")
```

---

## 六、测试覆盖

```bash
# 运行所有测试
python -m pytest tests/test_db_operations.py -v

# 测试结果示例
========================================== test session starts ==========================================
collected 20 items                                                                                       

tests/test_db_operations.py::TestStudentOperations::test_insert_student PASSED                     [  5%]
tests/test_db_operations.py::TestStudentOperations::test_get_student PASSED                        [ 10%]
tests/test_db_operations.py::TestStudentOperations::test_update_student PASSED                     [ 15%]
tests/test_db_operations.py::TestStudentOperations::test_delete_student PASSED                     [ 20%]
tests/test_db_operations.py::TestStudentOperations::test_list_students PASSED                      [ 25%]
...
========================================== 20 passed in 0.83s ===========================================
```

---

## 七、开发规范

### 7.1 编码规范
- 遵循 PEP 8 规范
- 使用 4 空格缩进
- 每行不超过 120 字符
- 文件编码 UTF-8

### 7.2 Git规范
- 分支命名：`feature/xxx`, `fix/xxx`
- 提交格式：`<类型>(<模块>): <描述>`
- 示例：`feat(db): 新增错题统计功能`

---

## 八、贡献指南

1. Fork 项目
2. 创建特性分支：`git checkout -b feature/xxx`
3. 提交变更：`git commit -m "feat: xxx"`
4. 推送到分支：`git push origin feature/xxx`
5. 创建 Pull Request

---

## 九、许可证

MIT License

---

**项目维护** | 口算练习系统开发团队  
**最后更新** | 2026年6月