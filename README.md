# 口算练习管理系统

## 项目简介

口算练习管理系统是一款基于 Python 开发的 CLI 命令行应用程序，面向小学生提供口算能力训练功能，支持教师批量出题、自动批改和成绩统计分析。

## 技术栈

- **编程语言**: Python 3.8+
- **测试框架**: pytest
- **代码规范**: PEP 8
- **版本控制**: Git
- **打包工具**: PyInstaller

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
│   ├── base.py            # 基类定义
│   ├── models.py          # 数据模型
│   ├── data_manager.py    # 数据管理器
│   ├── generator.py       # 出题模块
│   ├── manager.py         # 题目管理模块
│   ├── grader.py          # 批改模块
│   ├── statistic.py       # 统计模块
│   ├── interactive.py     # 交互练习模块
│   └── user_manager.py    # 用户管理模块
├── tests/                  # 测试代码目录
│   ├── __init__.py        # 测试包初始化
│   ├── test_generator.py  # 出题模块测试
│   ├── test_grader.py     # 批改模块测试
│   ├── test_interactive.py# 交互练习测试
│   └── test_complete.py   # 完整测试套件
├── docs/                   # 文档目录
│   ├── specifications.md  # 需求规格说明
│   ├── static_analysis.md # 静态分析报告
│   ├── uml_design.md      # UML设计文档
│   ├── coding_standards.md# 编码规范
│   └── gitee_guide.md     # Git管理指南
├── data/                   # 数据存储目录
├── README.md              # 项目说明文档
├── .gitignore             # Git忽略配置
└── requirements.txt       # 依赖清单
```

## 快速开始

### 环境要求
- Python 3.8 或更高版本
- pytest 测试框架
- PyInstaller（可选，用于打包）

### 安装依赖
```bash
pip install pytest pyinstaller
```

### 运行程序
```bash
# 运行主程序
python src/main.py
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

### 打包成可执行文件
```bash
python -m pyinstaller --onefile --windowed --name "口算练习系统" src/main.py
```

## 核心模块

### 1. BaseComponent（基类）
- 提供统一的初始化和目录管理
- 定义抽象接口

### 2. DataManager（数据管理器）
- 统一数据访问层
- 文件读写操作封装

### 3. QuestionGenerator（出题模块）
- 支持加法、减法、乘法、除法、混合运算
- 可自定义题目数量（10-50）
- 自动保存到文件

### 4. Grader（批改模块）
- 自动读取题目和答案文件
- 计算正确率
- 错题统计

### 5. InteractivePractice（交互练习）
- 10道随机题目
- 实时反馈对错
- 用时统计

## Git 管理规范

### 分支管理策略

```
main          # 主分支（稳定版本）
└── develop   # 开发分支（功能集成）
    ├── feature/xxx    # 功能分支
    ├── fix/xxx        # Bug修复分支
    └── hotfix/xxx     # 紧急修复分支
```

**分支命名规则：**
- `feature/功能名称` - 新功能开发
- `fix/问题描述` - Bug修复
- `hotfix/紧急问题` - 紧急线上修复

### Commit 信息规范

```
<类型>(<模块>): <简短描述>

[详细描述（可选）]
```

**类型说明：**
| 类型 | 说明 |
|------|------|
| `feat` | 新增功能 |
| `fix` | 修复 Bug |
| `refactor` | 代码重构（不影响功能） |
| `docs` | 文档更新 |
| `test` | 测试代码 |
| `style` | 代码格式调整 |
| `chore` | 构建/工具配置 |

**示例：**
```
feat(generator): 添加乘法题目生成功能

- 新增 _generate_multiplication() 方法
- 支持1-9范围内的乘法运算
```

## Python 编程规范

### 命名规范

| 类型 | 规则 | 示例 |
|------|------|------|
| 类名 | 大驼峰 | `QuestionGenerator` |
| 方法名 | 小驼峰 | `generate_addition()` |
| 变量名 | 小驼峰 | `question_count` |
| 私有属性 | 下划线前缀 | `_data_manager` |
| 常量 | 全大写 + 下划线 | `MAX_QUESTIONS = 50` |

### 注释规范

- **模块注释**: 模块开头说明功能和作者
- **类注释**: 说明类的职责和用法
- **方法注释**: 说明功能、参数、返回值
- **复杂逻辑**: 添加必要的行注释

### 代码结构

```python
# 导入顺序：标准库 → 第三方库 → 本项目模块
import os
import sys
from dataclasses import dataclass
from typing import List, Optional

# 空行规范：类之间空2行，方法之间空1行
class MyClass:
    """类注释"""
    
    def method1(self):
        """方法注释"""
        pass
    
    def method2(self):
        """方法注释"""
        pass
```

### 类型提示

```python
def generate(self, count: int = 20, qtype: str = "混合运算") -> List[Question]:
    """生成指定数量和类型的题目"""
    pass
```

## 开发流程

1. **创建分支**: `git checkout -b feature/xxx`
2. **开发功能**: 实现代码和测试
3. **代码审查**: 提交 Pull Request
4. **合并分支**: 代码审查通过后合并到 develop
5. **发布版本**: 从 develop 合并到 main

## 许可证

MIT License

## 贡献

欢迎提交 Issue 和 Pull Request！