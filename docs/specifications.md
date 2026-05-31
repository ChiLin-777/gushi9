# 编程规范文档

## 一、Git代码管理规范

### 1. 分支管理
```
main (稳定分支)
  └── develop (开发分支)
        └── feature/xxx (功能分支)
```

### 2. 提交规范
```
<类型>: <简短描述>

类型：
- feat: 新功能
- fix: 修复bug
- docs: 文档更新
- style: 代码格式
- refactor: 重构
- test: 测试相关
- chore: 构建/工具

示例：
feat: 添加交互式练习模块
fix: 修复菜单输入校验问题
docs: 更新README文档
```

### 3. Git工作流程
```bash
# 1. 克隆仓库
git clone <仓库地址>

# 2. 创建分支
git checkout -b feature/new-feature

# 3. 开发并提交
git add .
git commit -m "feat: 描述"

# 4. 推送到远程
git push origin feature/new-feature

# 5. 合并到main
git checkout main
git merge feature/new-feature
```

---

## 二、Python编程规范 (PEP8)

### 1. 命名规范
| 类型 | 规范 | 示例 |
|------|------|------|
| 模块 | 小写+下划线 | `my_module.py` |
| 类名 | CapWords | `class MainMenu` |
| 函数 | 小写+下划线 | `def run_app()` |
| 常量 | 全大写+下划线 | `MAX_COUNT = 100` |
| 变量 | 小写+下划线 | `user_name` |

### 2. 代码布局
```python
# 标准库
import os
import sys

# 第三方库
import json

# 本地模块
from generator import Generator

# 类之间空两行
class ClassA:
    pass


class ClassB:
    pass
```

### 3. 注释规范
```python
class MainMenu:
    """主菜单类 - 统一界面入口"""
    
    VERSION = "1.0.0"  # 程序版本号
    
    def run(self):
        """主运行方法"""
        pass
```

### 4. 文档字符串
```python
def generate_addition(self):
    """
    生成加法题
    
    Returns:
        dict: 包含表达式和答案的字典
              {"type": "加法", "expression": "a + b", "answer": sum}
    """
    pass
```

### 5. 行长度限制
- 每行不超过79字符
- 过长时使用括号续行
```python
print("\n" + "-" * 50)
print("【功能菜单】\n" +
      "  1 ➜ 批量生成练习题\n" +
      "  2 ➜ 查看/选择题目\n")
```

### 6. 导入顺序
1. 标准库
2. 第三方库
3. 本地模块

---

## 三、项目结构规范

```
project/
├── src/                    # 源代码
│   ├── __init__.py        # 包初始化
│   ├── main.py            # 主入口
│   └── *.py               # 功能模块
├── tests/                 # 测试代码
├── docs/                  # 文档
├── data/                  # 数据文件
├── README.md              # 项目说明
├── .gitignore             # Git忽略
└── requirements.txt       # 依赖
```

---

## 四、错误处理规范

```python
try:
    # 可能失败的代码
    result = risky_operation()
except ValueError as e:
    # 处理特定异常
    print(f"值错误: {e}")
except Exception as e:
    # 捕获其他所有异常
    print(f"发生错误: {e}")
finally:
    # 清理代码
    pass
```

---

## 五、测试规范

```python
class TestGenerator(unittest.TestCase):
    """测试出题模块"""
    
    def setUp(self):
        """每个测试前执行"""
        self.gen = Generator()
    
    def test_generate_addition(self):
        """测试加法生成"""
        q = self.gen.generate_addition()
        self.assertIn("expression", q)
```
