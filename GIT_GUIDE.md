# Git 规范指南

## 一、分支管理规范

### 1.1 分支类型

| 分支类型 | 命名格式 | 用途 |
| :--- | :--- | :--- |
| 主分支 | `main` | 稳定版本，生产环境部署 |
| 开发分支 | `develop` | 日常开发，集成功能 |
| 特性分支 | `feature/xxx` | 开发新功能 |
| 修复分支 | `fix/xxx` | 修复bug |
| 发布分支 | `release/xxx` | 准备发布版本 |
| 热修复分支 | `hotfix/xxx` | 紧急修复生产问题 |

### 1.2 分支管理流程

```
main ──┬── develop ──┬── feature/login
        │             ├── feature/question
        │             └── fix/bug-123
        └── hotfix/urgent-fix
```

### 1.3 分支创建规则

**特性分支**：从 `develop` 创建，完成后合并回 `develop`
```bash
git checkout -b feature/user-login develop
```

**修复分支**：从 `develop` 创建，完成后合并回 `develop`
```bash
git checkout -b fix/db-connection develop
```

**发布分支**：从 `develop` 创建，完成后合并到 `main` 和 `develop`
```bash
git checkout -b release/v1.0.0 develop
```

**热修复分支**：从 `main` 创建，完成后合并到 `main` 和 `develop`
```bash
git checkout -b hotfix/urgent-bug main
```

---

## 二、提交规范

### 2.1 提交格式

```
<类型>(<模块>): <简短描述>

<详细描述>（可选）

<关联信息>（可选）
```

### 2.2 类型说明

| 类型 | 说明 | 示例 |
| :--- | :--- | :--- |
| feat | 新增功能 | `feat(db): 新增答题记录功能` |
| fix | 修复bug | `fix(gui): 修复界面显示问题` |
| docs | 更新文档 | `docs: 更新API文档` |
| style | 代码风格调整 | `style: 格式化代码` |
| refactor | 重构代码 | `refactor(db): 优化数据库连接` |
| test | 添加测试 | `test: 新增单元测试` |
| chore | 构建/工具更新 | `chore: 更新依赖` |
| init | 初始化项目 | `init: 初始化项目结构` |

### 2.3 提交示例

```
feat(db): 新增错题统计功能

- 添加按类型统计错题的SQL查询
- 实现高频错题TOP10功能
- 支持按学生统计错题数量

Closes #123
```

### 2.4 提交原则
- 每个提交只包含一个逻辑变更
- 提交信息清晰明了，便于追溯
- 使用英文动词开头（如 add, fix, update）

---

## 三、代码审查规范

### 3.1 PR创建要求
- 提交前确保代码通过所有测试
- 编写清晰的PR描述
- 指定至少一位审核人

### 3.2 审查要点
- 代码风格符合规范
- 逻辑正确性
- 安全性（SQL注入、参数校验）
- 性能考虑
- 测试覆盖

---

## 四、标签规范

### 4.1 版本号格式
```
v<主版本号>.<次版本号>.<修订号>
```

### 4.2 标签示例
```bash
git tag -a v1.0.0 -m "版本1.0.0发布"
git push origin v1.0.0
```

---

**文档结束**