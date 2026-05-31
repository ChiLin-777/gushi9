# 口算练习管理系统 - UML类图设计

## 一、系统架构概览

本系统采用**分层架构**设计，包含以下层次：

| 层次 | 职责 | 核心模块 |
|------|------|----------|
| **展示层** | 用户交互界面 | `App`, 各模块的 `run()` 方法 |
| **业务层** | 核心业务逻辑 | `QuestionGenerator`, `Grader`, `InteractivePractice` |
| **数据层** | 数据访问与存储 | `DataManager` |
| **模型层** | 数据结构定义 | `Question`, `PracticeRecord`, `GradingResult` |
| **基础层** | 通用功能封装 | `BaseComponent` |

---

## 二、重构前类图

```
┌─────────────────────────────────────────────────────────────────────┐
│                          App                                      │
│  ├── _modules: dict                                               │
│  ├── run()                                                        │
│  └── _execute_choice()                                            │
└─────────────────┬───────────────────────────────────────────────────┘
                  │
        ┌─────────┼─────────┬─────────┬─────────┬─────────┐
        ▼         ▼         ▼         ▼         ▼         ▼
┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐ ┌───────────┐
│QuestionGen│ │ExerciseMgr│ │  Grader   │ │Statistician││Interactive│
│  erator   │ │           │ │           │ │           ││ Practice  │
│_data_dir  │ │_data_dir  │ │_data_dir  │ │_data_dir  ││_max_num   │
│_generate*()││_list_files()││_load_*()  ││_load/save()││_generate*()│
│_save_to_file││_display() ││_grade()   ││_stats()   ││_practice()│
└───────────┘ └───────────┘ └───────────┘ └───────────┘ └───────────┘
```

### 重构前问题分析

| 问题类型 | 具体问题 | 影响 |
|---------|---------|------|
| **代码重复** | 各模块都有 `_data_dir` 和文件操作逻辑 | 维护困难，修改需同步多处 |
| **紧耦合** | 文件路径硬编码，直接操作文件系统 | 难以测试，扩展性差 |
| **缺乏抽象** | 没有统一接口定义，类之间依赖不清晰 | 模块间耦合度高 |
| **职责不清** | `InteractivePractice` 同时负责生成、练习、统计 | 违反单一职责原则 |
| **数据模型** | 使用字典存储数据，缺乏类型安全 | 容易出错，难以维护 |

---

## 三、重构后UML类图

```
┌────────────────────────────────────────────────────────────┐
│                        App                                │
│  - _modules: dict                                         │
│  + run()                                                  │
└──────────────────────────┬─────────────────────────────────┘
                           │
          ┌────────────────┼────────────────┬────────────────┐
          ▼                ▼                ▼                ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│ QuestionGener-  │ │   Grader        │ │ ExerciseManager │ │ Interactive     │
│ ator            │ │                 │ │                 │ │ Practice        │
│ - _data_manager │ │ - _data_manager │ │ - _data_manager │ │ - _generator    │
│ + generate()    │ │ + grade()       │ │ + list_files()  │ │ - _statistician │
│ + save_questions│ │ + grade_files() │ │ + display()     │ │ + run()         │
└────────┬────────┘ └─────────────────┘ └─────────────────┘ └─────────────────┘
         │                                                         ▲
         │                                                         │
         ▼                                                         │
┌─────────────────┐                         ┌─────────────────┐    │
│   BaseComponent │◄────────────────────────┼─────────────────┘    │
│ - _data_dir     │                         │   Statistician  │◄───┘
│ + _list_files() │                         │ - _data_manager │
│ + _select_file()│                         │ + record()      │
│ + run()         │                         │ + get_stats()   │
└────────┬────────┘                         └────────┬────────┘
         │                                          │
         ▼                                          │
┌─────────────────┐                                  │
│ DataManager     │◄─────────────────────────────────┘
│ - _base_dir     │
│ + save_questions()
│ + load_questions()
│ + save_answers()
│ + load_answers()
│ + list_files()  │
│ + save_practice_record()
│ + get_history()
└─────────────────┘
          │
          ▼
┌─────────────────┐
│   Question      │
│ - index: int    │
│ - expression    │
│ - answer: int   │
│ - type: str     │
└─────────────────┘
```

---

## 四、核心类详细说明

### 4.1 BaseComponent（基类）

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `__init__(data_dir)` | 初始化组件 | `data_dir: str` | 无 |
| `_ensure_data_dir()` | 确保数据目录存在 | 无 | 无 |
| `_list_files(prefix)` | 列出指定前缀的文件 | `prefix: str` | `List[str]` |
| `_select_file(label, files)` | 选择文件 | `label: str`, `files: List[str]` | `Optional[str]` |
| `run()` | 运行组件（抽象方法） | 无 | 无 |

### 4.2 DataManager（数据管理器）

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `save_questions(questions, filename)` | 保存题目 | `questions: List[Question]`, `filename: Optional[str]` | `str` |
| `load_questions(filepath)` | 加载题目 | `filepath: str` | `List[Question]` |
| `save_answers(answers, filename)` | 保存答案 | `answers: Dict`, `filename: Optional[str]` | `str` |
| `load_answers(filepath)` | 加载答案 | `filepath: str` | `Dict[int, int]` |
| `list_files(prefix)` | 列出文件 | `prefix: str` | `List[str]` |
| `save_practice_record(record)` | 保存练习记录 | `record: PracticeRecord` | `None` |
| `get_history()` | 获取历史记录 | 无 | `List[PracticeRecord]` |

### 4.3 QuestionGenerator（题目生成器）

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `generate(count, qtype)` | 生成题目 | `count: int`, `qtype: str` | `List[Question]` |
| `save_questions(questions)` | 保存题目 | `questions: List[Question]` | `str` |
| `run()` | 运行交互界面 | 无 | 无 |

### 4.4 Grader（批改器）

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `grade(questions, answers)` | 批改答案 | `questions: List[Question]`, `answers: Dict` | `GradingResult` |
| `grade_files(exercise_file, answer_file)` | 从文件批改 | `exercise_file: str`, `answer_file: str` | `Optional[GradingResult]` |
| `run()` | 运行交互界面 | 无 | 无 |

### 4.5 Statistician（统计器）

| 方法 | 功能 | 参数 | 返回值 |
|------|------|------|--------|
| `record_practice(correct, total, elapsed)` | 记录练习 | `correct: int`, `total: int`, `elapsed: float` | `None` |
| `get_overall_stats()` | 获取总体统计 | 无 | `dict` |
| `get_recent_history(limit)` | 获取最近记录 | `limit: int` | `List[PracticeRecord]` |
| `run()` | 运行交互界面 | 无 | 无 |

---

## 五、数据模型

### 5.1 Question

| 字段 | 类型 | 说明 |
|------|------|------|
| `index` | `int` | 题目序号 |
| `expression` | `str` | 表达式（如 "2 + 3"） |
| `answer` | `int` | 正确答案 |
| `type` | `str` | 题目类型（加法/减法/乘法/除法） |

### 5.2 PracticeRecord

| 字段 | 类型 | 说明 |
|------|------|------|
| `timestamp` | `str` | 练习时间 |
| `correct` | `int` | 正确数量 |
| `total` | `int` | 总题数 |
| `accuracy` | `float` | 正确率 |
| `elapsed` | `float` | 用时（秒） |

### 5.3 GradingResult

| 字段 | 类型 | 说明 |
|------|------|------|
| `total` | `int` | 总题数 |
| `correct` | `int` | 正确数量 |
| `wrong` | `int` | 错误数量 |
| `accuracy` | `float` | 正确率 |
| `details` | `list` | 详细批改结果 |

---

## 六、重构对比

| 维度 | 重构前 | 重构后 |
|------|--------|--------|
| **代码重复** | 各模块重复文件操作逻辑 | 统一到 `DataManager` |
| **耦合度** | 高耦合，硬编码路径 | 低耦合，依赖注入 |
| **可测试性** | 难以单元测试 | 易于单元测试（可mock依赖） |
| **扩展性** | 差 | 良好，接口清晰 |
| **职责划分** | 模糊 | 清晰，单一职责 |
| **数据管理** | 各模块独立处理 | 统一 `DataManager` |
| **类型安全** | 使用字典 | 使用数据类 |
| **代码复用** | 低 | 高（继承基类） |

---

## 七、重构方法总结

| 重构方法 | 应用场景 | 效果 |
|---------|---------|------|
| **提取基类** | 创建 `BaseComponent` | 消除重复的文件操作和UI交互代码 |
| **抽取类** | 创建 `DataManager` | 统一数据访问层，降低耦合 |
| **抽取类** | 创建数据模型 | 类型安全，代码更清晰 |
| **依赖注入** | 各模块通过构造函数注入依赖 | 降低耦合，便于测试 |
| **消除重复代码** | 统一文件操作逻辑 | 减少代码重复，提高可维护性 |
| **单一职责** | 拆分 `InteractivePractice` 的统计功能 | 职责清晰，易于维护 |