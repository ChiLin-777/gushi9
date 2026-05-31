# 口算练习管理系统

## 项目简介

口算练习管理系统是一款基于Python开发的CLI命令行应用程序，面向小学生提供口算能力训练功能，支持教师批量出题、自动批改和成绩统计分析。

## 技术栈

- **编程语言**: Python 3.8+
- **测试框架**: pytest
- **代码规范**: PEP 8
- **版本控制**: Git

## 功能说明

| 编号 | 功能 | 使用者 | 说明 |
|------|------|--------|------|
| 1 | 批量生成练习题 | 华经理 | 生成10-50道加减乘除口算题 |
| 2 | 查看/选择题目 | 华经理 | 浏览已生成的题目文件 |
| 3 | 批改文件答案 | 华经理 | 自动批改答题文件并输出结果 |
| 4 | 统计成绩 | 华经理 | 汇总历史练习成绩数据 |
| 5 | 用户管理 | 华经理 | 管理用户信息 |
| 6 | 交互式口算练习 | 小明 | 实时出题、即时反馈、统计得分 |
| 0 | 退出系统 | - | 安全退出程序 |

## 项目结构

```
.
├── src/                    # 源代码目录
│   ├── __init__.py        # 包初始化
│   ├── main.py            # 主入口程序
│   ├── generator.py       # 出题模块
│   ├── manager.py         # 题目管理模块
│   ├── grader.py          # 批改模块
│   ├── statistic.py       # 统计模块
│   └── interactive.py     # 交互练习模块
├── tests/                  # 测试代码目录
│   ├── test_generator.py  # 出题模块测试
│   ├── test_grader.py     # 批改模块测试
│   └── test_interactive.py# 交互练习测试
├── docs/                   # 文档目录
│   ├── specifications.md  # 需求规格说明
│   ├── static_analysis.md # 静态分析报告
│   └── uml_design.md      # UML设计文档
├── data/                   # 数据存储目录
├── README.md              # 项目说明文档
├── .gitignore             # Git忽略配置
└── requirements.txt       # 依赖清单
```

## 快速开始

### 环境要求
- Python 3.8 或更高版本
- pytest 测试框架

### 安装依赖
```bash
pip install pytest
```

### 运行程序
```bash
# 进入src目录
cd src

# 运行主程序
python main.py
```

### 运行测试
```bash
# 运行所有测试
pytest tests/ -v

# 运行指定模块测试
pytest tests/test_generator.py -v
pytest tests/test_grader.py -v
pytest tests/test_interactive.py -v
```

## 核心模块

### 1. QuestionGenerator（出题模块）
- 支持加法、减法、乘法、除法、混合运算
- 可自定义题目数量（10-50）
- 自动保存到文件

### 2. Grader（批改模块）
- 自动读取题目和答案文件
- 计算正确率
- 错题统计

### 3. InteractivePractice（交互练习）
- 10道随机题目
- 实时反馈对错
- 用时统计

## 开发规范

详见 docs/coding_standards.md

## 许可证

MIT License
