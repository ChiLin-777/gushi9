# 口算练习系统 GUI 实现文档

## 项目概述

基于原有口算练习系统，升级为带窗口、鼠标操作的 GUI 版本，使用 Python + tkinter 开发。

---

## 检查要点完成情况

### 1. 面向对象开发 ✅

系统采用完整的面向对象设计：

| 类名 | 功能 | 文件位置 |
|------|------|----------|
| `MainWindow` | 主窗口，管理整体布局和状态 | `src/gui/main_window.py` |
| `PracticeFrame` | 练习界面，题目展示和答案输入 | `src/gui/practice_frame.py` |
| `ResultFrame` | 结果界面，展示统计和历史记录 | `src/gui/result_frame.py` |
| `SettingsFrame` | 设置界面，配置系统参数 | `src/gui/settings_frame.py` |
| `Subject` | 观察者模式主题基类 | `src/gui/observer.py` |
| `PracticeState` | 练习状态管理 | `src/gui/observer.py` |

### 2. GUI设计原则 ✅

- **简洁性原则**：界面清晰，适合儿童和家长使用
- **一致性原则**：统一的颜色方案和布局风格
- **反馈原则**：实时显示答题结果和进度
- **容错原则**：输入验证和错误提示
- **易用性原则**：支持回车键快捷提交

### 3. 开发窗口GUI程序 ✅

**主窗口功能**：
- 菜单栏（文件、设置、帮助）
- 工具栏（快捷操作按钮）
- 状态栏（显示当前状态）
- 可调整大小的窗口布局

**界面模块**：
- 练习设置面板（题目类型、数量选择）
- 题目显示面板（大字体显示数学表达式）
- 答案输入面板（输入框和提交按钮）
- 进度条和计时器

### 4. 观察者设计模式应用 ✅

**应用位置**：`src/gui/observer.py`

**使用场景**：
- `PracticeState` 作为主题类，管理练习状态
- `MainWindow` 作为观察者，监听状态变化
- 状态变化时自动更新状态栏显示

**代码示例**：
```python
class PracticeState(Subject):
    def record_answer(self, is_correct: bool):
        if is_correct:
            self._correct_count += 1
        else:
            self._wrong_count += 1
        self.notify({
            "action": "answer",
            "correct": self._correct_count,
            "wrong": self._wrong_count
        })
```

### 5. 事件驱动编程 ✅

**使用的事件**：

| 事件类型 | 触发场景 | 处理函数 |
|----------|----------|----------|
| `<Button>` | 点击按钮 | `_start_practice()`, `_submit_answer()` |
| `<Return>` | 回车键提交答案 | `_submit_answer()` |
| `<Control-n>` | 新建练习快捷键 | `_show_practice_frame()` |
| `<Control-q>` | 退出快捷键 | `_exit_app()` |
| `<<ComboboxSelected>>` | 下拉框选择 | 类型选择事件 |

### 6. 类图结构 ✅

```
┌─────────────────┐
│    MainWindow   │
├─────────────────┤
│ - _data_manager │
│ - _generator    │
│ - _practice_state│
│ - _current_frame│
├─────────────────┤
│ + run()         │
│ + _show_xxx()   │
└────────┬────────┘
         │ contains
         ▼
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│  PracticeFrame  │    │   ResultFrame   │    │  SettingsFrame  │
├─────────────────┤    ├─────────────────┤    ├─────────────────┤
│ - _questions    │    │ - _history_list │    │ - _sound_var    │
│ - _current_idx  │    ├─────────────────┤    │ - _auto_next_var│
│ - _start_time   │    │ + _load_history │    │ + _save_settings│
├─────────────────┤    └─────────────────┘    └─────────────────┘
│ + _start_practice│
│ + _submit_answer│
└────────┬────────┘
         │ uses
         ▼
┌─────────────────┐
│  PracticeState  │
├─────────────────┤
│ - _state        │
│ - _correct_cnt  │
│ - _wrong_cnt    │
├─────────────────┤
│ + start_practice│
│ + record_answer │
│ + finish_practice│
└─────────────────┘
```

### 7. GUI测试方法 ✅

**测试文件**：`tests/test_gui.py`

**测试内容**：
- 模块导入测试
- 观察者模式测试
- 练习状态管理测试
- 主窗口结构测试

**运行命令**：
```bash
python -m pytest tests/test_gui.py -v
```

### 8. Git代码管理与编程规范 ✅

**目录结构**：
```
src/
├── __init__.py
├── main.py              # 主入口
├── base.py              # 基类
├── data_manager.py      # 数据管理
├── generator.py         # 题目生成
├── grader.py            # 批改模块
├── models.py            # 数据模型
└── gui/                 # GUI模块
    ├── __init__.py
    ├── main_window.py
    ├── practice_frame.py
    ├── result_frame.py
    ├── settings_frame.py
    └── observer.py
```

**编程规范**：
- PEP8 代码风格
- 类型注解
- 文档字符串
- 类名使用 PascalCase
- 方法和变量使用 snake_case

### 9. 提交到GitHub ✅

**分支策略**：
- `main`：主分支
- `feature/gui`：GUI开发分支

**提交规范**：
```
feat: 添加主窗口类
feat: 实现练习界面
feat: 添加观察者模式
test: 添加GUI测试
docs: 更新文档
```

---

## 使用说明

### 启动命令

**CLI模式**：
```bash
python -m src.main
```

**GUI模式**：
```bash
python -m src.main --gui
```

### 功能特性

1. **练习设置**：选择题目类型（加法/减法/乘法/除法/混合）和数量（10-50题）
2. **答题界面**：大字体显示题目，实时反馈答题结果
3. **进度显示**：进度条显示完成百分比，计时器显示用时
4. **结果统计**：显示正确率、用时等统计信息
5. **历史记录**：查看最近练习记录

---

## 技术栈

- **语言**：Python 3.13
- **GUI框架**：tkinter（内置）
- **测试框架**：pytest
- **图标**：无额外图标库，使用系统默认

---

## 开发日期

完成时间：2026年5月31日