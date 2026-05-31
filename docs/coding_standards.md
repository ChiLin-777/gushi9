# 编程规范文档

## 一、Git代码管理规范

### 1.1 分支命名规则

#### 主分支
| 分支名 | 说明 | 保护级别 |
|--------|------|---------|
| main | 主分支，稳定版本 | 必须保护 |
| develop | 开发分支，最新开发成果 | 建议保护 |

#### 功能分支
```
feature/<功能名称>
feature/add-generator
feature/add-grader
feature/add-interactive
```

#### 修复分支
```
bugfix/<问题描述>
bugfix/fix-input-validation
bugfix/fix-file-encoding
```

#### 发布分支
```
release/<版本号>
release/v1.0.0
```

#### 热修复分支
```
hotfix/<问题描述>
hotfix/fix-critical-bug
```

### 1.2 Commit提交规范

#### 提交信息格式
```
<类型>(<范围>): <简短描述>

[可选的详细描述]

[可选的脚注]
```

#### 提交类型
| 类型 | 说明 | 示例 |
|------|------|------|
| feat | 新功能 | feat(generator): 添加出题功能 |
| fix | 修复bug | fix(grader): 修复编码问题 |
| docs | 文档更新 | docs: 更新README |
| style | 代码格式 | style: 格式化代码 |
| refactor | 重构 | refactor: 优化类结构 |
| test | 测试相关 | test: 添加单元测试 |
| chore | 构建/工具 | chore: 更新依赖 |

#### Commit示例
```bash
# 好示例
git commit -m "feat(generator): 添加加法出题功能

- 支持1-100范围随机数生成
- 自动计算正确答案
- 验证结果非负"

git commit -m "fix(grader): 修复UTF-8 BOM编码问题

- 使用utf-8-sig编码读取文件
- 添加异常处理"

# 坏示例
git commit -m "更新"
git commit -m "修复bug"
git commit -m "修改了一些东西"
```

### 1.3 日常提交流程

#### 工作流程
```
1. 从develop创建功能分支
   git checkout -b feature/add-generator develop

2. 编写代码并提交
   git add .
   git commit -m "feat(generator): 添加出题功能"

3. 定期同步develop最新代码
   git fetch origin
   git rebase origin/develop

4. 功能完成后，推送分支
   git push origin feature/add-generator

5. 创建Pull Request
   - 描述功能说明
   - 关联相关issue
   - 邀请代码审查

6. 合并后删除分支
   git checkout develop
   git pull origin develop
   git branch -d feature/add-generator
```

#### 提交检查清单
- [ ] 代码符合PEP 8规范
- [ ] 有必要的单元测试
- [ ] 测试全部通过
- [ ] Commit信息规范
- [ ] 无敏感信息泄露
- [ ] 文档已更新（如需要）

---

## 二、Python编程规范

### 2.1 命名规则

#### 通用原则
- 使用有意义的英文命名
- 避免使用中文拼音
- 不使用单个字符（循环变量除外）
- 不使用数字开头的命名

#### 类命名
| 类型 | 规则 | 示例 |
|------|------|------|
| 类名 | CapWords（大驼峰） | QuestionGenerator |
| 私有类 | _前缀 | _BaseHelper |
| 异常类 | Error后缀 | ValidationError |

#### 函数/方法命名
| 类型 | 规则 | 示例 |
|------|------|------|
| 公开函数 | snake_case | generate_questions |
| 私有方法 | _前缀 | _validate_input |
| 特殊方法 | __前缀__ | __init__ |

#### 变量命名
| 类型 | 规则 | 示例 |
|------|------|------|
| 普通变量 | snake_case | question_count |
| 类属性 | snake_case | data_dir |
| 常量 | UPPER_SNAKE | MAX_RETRY_COUNT |
| 私有变量 | _前缀 | _cache_data |

#### 命名示例
```python
# 类名
class QuestionGenerator:
    """出题生成器类"""

class InteractivePractice:
    """交互式练习类"""

# 函数名
def generate_questions(count, qtype):
    """生成指定数量和类型的题目"""
    pass

def validate_input(user_input):
    """验证用户输入"""
    pass

# 私有方法
class Grader:
    def _load_exercises(self, filepath):
        """加载题目文件（私有方法）"""
        pass

# 常量
MAX_QUESTION_COUNT = 50
MIN_QUESTION_COUNT = 10
DEFAULT_TIMEOUT = 30

# 私有变量
class App:
    def __init__(self):
        self._modules = {}
        self._is_running = True
```

### 2.2 注释规范

#### 文件头部注释
```python
"""
================================================
        口算练习管理系统 - 主入口
    Oral Arithmetic Practice System
    唯一程序入口点
================================================

作者：开发团队
版本：1.0.0
日期：2024-05-29
"""
```

#### 类文档字符串
```python
class QuestionGenerator:
    """练习题生成器类

    负责根据用户选择生成指定数量和类型的口算练习题。
    支持加法、减法、乘法、除法和混合运算。

    属性:
        data_dir: 数据存储目录路径
        question_types: 支持的题目类型列表

    示例:
        >>> gen = QuestionGenerator()
        >>> questions = gen.generate_questions(10, "加法")
    """

    def __init__(self):
        """初始化出题器"""
        self._data_dir = "data"
```

#### 方法文档字符串
```python
    def _generate_questions(self, count, qtype):
        """生成题目

        根据指定数量和类型生成口算题目列表。

        参数:
            count: 题目数量，应在10-50之间
            qtype: 题目类型，可选值：
                  "加法"、"减法"、"乘法"、"除法"、"混合运算"

        返回:
            list: 题目列表，每个元素为包含以下键的字典：
                  - index: 题号
                  - expression: 表达式字符串
                  - answer: 正确答案
                  - type: 题目类型

        异常:
            ValueError: 当count超出有效范围时
        """
        pass
```

#### 行内注释
```python
def calculate_accuracy(correct, total):
    """计算正确率"""
    if total == 0:  # 避免除以零
        return 0.0
    return correct / total * 100  # 保留百分比形式
```

#### 注释原则
- 注释应解释"为什么"而不是"是什么"
- 保持注释与代码同步更新
- 删除无关或过时的注释
- 不要用注释屏蔽代码（使用版本控制）

### 2.3 代码结构

#### 模块结构
```python
# 1. 模块文档字符串
"""模块名称 - 功能简述"""

# 2. 导入（标准库 → 第三方库 → 本地模块）
import os
import sys
from datetime import datetime

import pytest

from generator import QuestionGenerator

# 3. 常量定义
MAX_COUNT = 50
MIN_COUNT = 10

# 4. 类定义
class ExampleClass:
    """类文档字符串"""

    def __init__(self):
        """初始化方法"""
        pass

    def public_method(self):
        """公开方法"""
        pass

    def _private_method(self):
        """私有方法"""
        pass

# 5. 函数定义
def public_function():
    """公开函数"""
    pass

def _private_function():
    """私有函数"""
    pass

# 6. 主程序入口
if __name__ == "__main__":
    main()
```

#### 类结构
```python
class ClassName:
    """类文档字符串"""

    # 类属性
    CLASS_ATTR = "value"

    def __init__(self):
        """初始化方法"""
        # 实例属性
        self.public_attr = None
        self._private_attr = None

    # 公共方法
    def public_method(self):
        """公开方法"""
        pass

    # 特殊方法
    def __str__(self):
        """字符串表示"""
        return f"ClassName({self.public_attr})"

    # 私有方法
    def _helper_method(self):
        """辅助方法"""
        pass
```

### 2.4 异常处理规范

#### 异常捕获原则
```python
# 1. 精确捕获具体异常
try:
    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()
except FileNotFoundError:
    print("文件不存在")
except PermissionError:
    print("没有读取权限")
except UnicodeDecodeError:
    print("文件编码错误")

# 2. 避免空的except块
# 坏示例
try:
    risky_operation()
except:
    pass

# 好示例
try:
    risky_operation()
except SpecificError as e:
    logger.error(f"操作失败: {e}")
    raise

# 3. 异常链
try:
    process_data()
except ValueError as e:
    raise DataProcessingError("数据处理失败") from e
```

#### 自定义异常
```python
class ValidationError(Exception):
    """验证错误异常"""

    def __init__(self, field, message):
        """初始化验证错误

        参数:
            field: 验证失败的字段名
            message: 错误消息
        """
        self.field = field
        self.message = message
        super().__init__(f"{field}: {message}")


class FileOperationError(Exception):
    """文件操作错误"""
    pass
```

#### 异常处理最佳实践
```python
# 1. 使用finally确保资源释放
def read_file(filepath):
    """读取文件（确保关闭）"""
    file = None
    try:
        file = open(filepath, "r", encoding="utf-8")
        return file.read()
    except FileNotFoundError:
        print("文件不存在")
        return None
    finally:
        if file:
            file.close()

# 2. 使用with自动管理资源（推荐）
def read_file(filepath):
    """读取文件（使用with）"""
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print("文件不存在")
        return None

# 3. 记录异常日志
import logging

logger = logging.getLogger(__name__)

try:
    risky_operation()
except Exception as e:
    logger.exception("操作失败")
    raise
```

---

## 三、项目Gitignore配置说明

### 核心规则
```
# Python编译文件
__pycache__/
*.py[cod]

# 测试和覆盖率
.pytest_cache/
.coverage

# 虚拟环境
venv/
.venv/

# IDE配置
.vscode/
.idea/

# 项目数据文件（保留目录结构）
data/*.txt
data/*.json
!data/.gitkeep

# 日志文件
*.log
```

### 作用说明
- 避免提交编译缓存
- 保护敏感配置
- 减少仓库体积
- 保持项目结构完整

---

## 四、代码审查清单

### 提交前检查
- [ ] 代码格式符合PEP 8
- [ ] 命名规范一致
- [ ] 有必要的注释
- [ ] 单元测试覆盖
- [ ] 测试全部通过
- [ ] 无硬编码敏感信息
- [ ] Commit信息规范

### 审查要点
- [ ] 功能逻辑正确
- [ ] 边界条件处理
- [ ] 错误处理完善
- [ ] 性能考虑（如需要）
- [ ] 代码可读性
- [ ] 复用性考虑
