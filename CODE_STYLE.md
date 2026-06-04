# 口算系统项目编码规范

## 一、Python代码规范

### 1.1 代码风格
- 遵循 PEP 8 规范
- 使用 4 空格缩进（禁用制表符）
- 每行代码不超过 120 个字符
- 文件编码统一使用 UTF-8

### 1.2 命名规范

| 类型 | 规范 | 示例 |
| :--- | :--- | :--- |
| 模块名 | 小写字母 + 下划线 | `db_util.py` |
| 类名 | 大驼峰命名法 | `DBUtil`, `MathDatabase` |
| 函数/方法名 | 小写字母 + 下划线 | `get_student_scores()` |
| 变量名 | 小写字母 + 下划线 | `student_id`, `class_name` |
| 常量名 | 全大写 + 下划线 | `DATABASE_NAME`, `MAX_RETRY` |
| 私有成员 | 前缀单下划线 | `_connection`, `_cursor` |

### 1.3 注释规范
- 模块级别：文件顶部说明功能、作者、日期
- 类级别：说明类的职责和使用方式
- 方法级别：说明参数、返回值、异常
- 复杂逻辑：添加必要的注释说明

### 1.4 导入规范
- 按标准库、第三方库、项目模块顺序导入
- 使用绝对导入
- 避免通配符导入（`from module import *`）

### 1.5 异常处理
- 使用 try-except 捕获异常
- 明确异常类型，避免捕获所有异常
- 提供有意义的错误信息

---

## 二、数据库规范

### 2.1 表命名规范
- 使用小写字母 + 下划线
- 复数形式表示表名
- 示例：`students`, `questions`, `answer_records`

### 2.2 字段命名规范
- 使用小写字母 + 下划线
- 主键字段：`表名_id`（如 `student_id`）
- 外键字段：`关联表名_id`（如 `student_id`）
- 时间字段：`created_at`, `updated_at`, `answered_at`

### 2.3 索引规范
- 主键自动创建索引
- 外键字段创建索引
- 经常用于查询条件的字段创建索引
- 索引命名：`idx_表名_字段名`（如 `idx_students_name`）

### 2.4 SQL编写规范
- 关键字大写（如 SELECT, INSERT, UPDATE, WHERE）
- 字段名和表名小写
- 使用参数化查询防止SQL注入
- 复杂SQL语句适当换行

---

## 三、文件结构规范

```
project/
├── src/                    # 源代码目录
│   ├── __init__.py
│   ├── main.py             # 主程序入口
│   ├── database/           # 数据库模块
│   │   ├── __init__.py
│   │   ├── db_util.py      # 数据库工具类
│   │   ├── db_init.py      # 数据库初始化
│   │   └── db_config.py    # 数据库配置
│   ├── gui/                # GUI模块
│   └── utils/              # 工具函数
├── tests/                  # 测试目录
│   ├── __init__.py
│   └── test_db_operations.py
├── data/                   # 数据目录（数据库文件）
├── docs/                   # 文档目录
├── init_database.py        # 数据库初始化脚本
├── requirements.txt        # 依赖清单
└── README.md               # 项目说明
```

---

## 四、日志规范

### 4.1 日志级别
- DEBUG：详细的调试信息
- INFO：正常的业务流程信息
- WARNING：警告信息（不影响运行）
- ERROR：错误信息（影响功能）
- CRITICAL：严重错误（系统崩溃）

### 4.2 日志格式
- 包含时间、级别、模块、内容
- 示例：`[2024-01-01 12:00:00] INFO - db_util.py: 数据库连接成功`

---

**文档结束**