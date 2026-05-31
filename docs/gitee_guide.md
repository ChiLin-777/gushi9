# Gitee代码提交指南

## 一、Gitee仓库创建

### 1.1 创建新仓库
1. 登录 [Gitee](https://gitee.com)
2. 点击右上角「+」→「新建仓库」
3. 填写仓库信息：
   - 仓库名称：`oral-arithmetic-system`
   - 路径：`your-name/oral-arithmetic-system`
   - 归属：个人仓库
   - 勾选「使用Readme文件初始化此仓库」
   - 勾选「添加.gitignore」→ 选择Python模板
4. 点击「创建」

### 1.2 仓库初始化配置
```
仓库名称：oral-arithmetic-system
仓库描述：口算练习管理系统 - Python CLI版
是否开源：私有/开源（根据需求选择）
编程语言：Python
```

---

## 二、本地Git配置

### 2.1 配置用户名和邮箱
```bash
# 全局配置（所有项目）
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 项目级配置（仅当前项目）
cd 项目目录
git config user.name "Your Name"
git config user.email "your.email@example.com"
```

### 2.2 配置SSH密钥（推荐）
```bash
# 1. 生成SSH密钥
ssh-keygen -t ed25519 -C "your.email@example.com"

# 2. 查看公钥
cat ~/.ssh/id_ed25519.pub

# 3. 复制公钥到Gitee
# Gitee → 设置 → SSH公钥 → 添加公钥

# 4. 测试连接
ssh -T git@gitee.com
```

---

## 三、项目初始化

### 3.1 本地仓库初始化
```bash
# 进入项目目录
cd C:/Users/lsy/Desktop/5.29

# 初始化Git仓库
git init

# 添加远程仓库
git remote add origin git@gitee.com:your-name/oral-arithmetic-system.git
```

### 3.2 创建项目结构
```bash
# 创建目录结构
mkdir -p src tests docs data

# 创建必要文件
touch src/__init__.py
touch tests/__init__.py
touch data/.gitkeep

# 添加.gitignore
# (已在之前创建)
```

### 3.3 初始提交
```bash
# 添加所有文件到暂存区
git add .

# 提交到本地仓库
git commit -m "feat: 初始化项目结构

- 添加src源码目录
- 添加tests测试目录
- 添加docs文档目录
- 添加.gitignore配置
- 添加README.md项目说明"
```

---

## 四、日常开发流程

### 4.1 创建功能分支
```bash
# 从main分支创建开发分支
git checkout -b develop main

# 从develop创建功能分支
git checkout -b feature/add-generator develop
git checkout -b feature/add-grader develop
git checkout -b feature/add-interactive develop
```

### 4.2 开发与提交
```bash
# 1. 编写代码

# 2. 添加修改的文件
git add src/generator.py

# 或添加所有修改
git add .

# 3. 提交（遵循Commit规范）
git commit -m "feat(generator): 实现加法出题功能

- 支持1-100范围随机数
- 验证结果非负
- 添加单元测试"
```

### 4.3 推送分支到远程
```bash
# 首次推送需要设置上游分支
git push -u origin feature/add-generator

# 后续推送
git push origin feature/add-generator
```

---

## 五、Pull Request流程

### 5.1 创建Pull Request
1. 在Gitee仓库页面点击「Pull Requests」→「新建Pull Request」
2. 选择源分支和目标分支：
   - 源分支：`feature/add-generator`
   - 目标分支：`develop`
3. 填写PR信息：
   - 标题：`feat(generator): 添加出题功能`
   - 描述：
     ```markdown
     ## 功能说明
     实现批量生成口算练习题功能

     ## 实现内容
     - [x] 加法出题
     - [x] 减法出题
     - [x] 乘法出题
     - [x] 除法出题
     - [x] 混合出题

     ## 测试情况
     - [x] 单元测试通过
     - [x] 手动测试通过
     ```
4. 指定审查者（可选）
5. 点击「创建」

### 5.2 代码审查
审查者需要检查：
- [ ] 代码逻辑正确性
- [ ] 代码风格规范性
- [ ] 测试覆盖完整性
- [ ] 文档更新情况

### 5.3 合并分支
合并前确保：
- [ ] 所有评论已处理
- [ ] CI/CD检查通过
- [ ] 至少1人审查通过

点击「合并」按钮完成合并。

---

## 六、版本发布流程

### 6.1 创建发布分支
```bash
# 从develop创建发布分支
git checkout -b release/v1.0.0 develop
```

### 6.2 准备发布
```bash
# 更新版本号
# 编辑 VERSION 文件
echo "1.0.0" > VERSION

# 更新文档
git add .
git commit -m "chore: 准备发布v1.0.0"
```

### 6.3 合并到main
```bash
# 切换到main分支
git checkout main

# 合并发布分支
git merge release/v1.0.0

# 打标签
git tag -a v1.0.0 -m "版本1.0.0

功能列表：
- 批量生成练习题
- 自动批改答案
- 交互式练习
- 成绩统计"

# 推送到远程
git push origin main --tags
git push origin develop
```

### 6.4 Gitee发布
1. 进入仓库 → 「发版」→ 「新建发版」
2. 填写版本信息：
   - 版本号：`v1.0.0`
   - 版本标题：`正式版v1.0.0`
   - 发版说明：列出主要功能和修复
3. 点击「发布」

---

## 七、常用Git命令速查

### 分支操作
```bash
# 查看分支
git branch                    # 本地分支
git branch -a                 # 所有分支
git branch -d <分支名>         # 删除本地分支
git push origin --delete <分支名>  # 删除远程分支

# 切换分支
git checkout <分支名>
git switch <分支名>            # 新语法

# 创建并切换
git checkout -b <分支名>
git switch -c <分支名>         # 新语法
```

### 提交操作
```bash
# 查看状态
git status

# 查看差异
git diff                      # 工作区vs暂存区
git diff --staged            # 暂存区vs版本库

# 添加和提交
git add <文件>                # 添加单个文件
git add .                     # 添加所有修改
git commit -m "消息"          # 提交
git commit --amend           # 修改上次提交

# 查看历史
git log --oneline            # 简洁日志
git log --graph              # 图形化日志
```

### 远程操作
```bash
# 查看远程仓库
git remote -v

# 添加远程仓库
git remote add origin <URL>

# 拉取代码
git fetch origin
git pull origin <分支>

# 推送代码
git push origin <分支>
git push -u origin <分支>     # 设置上游分支
```

### 撤销操作
```bash
# 撤销工作区修改
git checkout -- <文件>
git restore <文件>            # 新语法

# 撤销暂存区
git reset HEAD <文件>
git restore --staged <文件>   # 新语法

# 回退版本
git reset --soft HEAD~1      # 保留修改
git reset --hard HEAD~1      # 丢弃修改
```

---

## 八、常见问题处理

### 8.1 冲突解决
```bash
# 拉取最新代码时遇到冲突
git pull origin develop

# 编辑冲突文件，解决冲突后
git add <冲突文件>
git commit -m "fix: 解决合并冲突"
```

### 8.2 修改远程仓库地址
```bash
git remote set-url origin git@gitee.com:new-name/repo.git
```

### 8.3 大文件处理
```bash
# 查看大文件
git rev-list --objects --all | git cat-file --batch-check="%(objecttype) %(objectname) %(objectsize) %(rest)" | sort -k3 -n -r | head -n 20

# 使用Git LFS（适用于大文件）
git lfs install
git lfs track "*.pdf"
git add .gitattributes
```

### 8.4 忽略文件无效
```bash
# 清除缓存
git rm -r --cached .
git add .
git commit -m "fix: 更新gitignore"
```

---

## 九、项目提交清单

### 首次提交
- [ ] Git仓库初始化
- [ ] .gitignore配置
- [ ] README.md文档
- [ ] 项目结构创建
- [ ] 核心代码文件

### 功能提交
- [ ] 代码编写完成
- [ ] 单元测试编写
- [ ] 测试通过
- [ ] Commit规范
- [ ] 推送到远程

### 发布提交
- [ ] 所有功能合并
- [ ] 版本号更新
- [ ] 发布说明
- [ ] 创建标签
- [ ] Gitee发版

---

## 十、快捷脚本

### Git别名配置
```bash
# 配置常用别名
git config --global alias.st status
git config --global alias.co checkout
git config --global alias.br branch
git config --global alias.ci commit
git config --global alias.unstage "reset HEAD --"
git config --global alias.last "log -1 HEAD"
git config --global alias.lg "log --color --graph --pretty=format:'%Cred%h%Creset -%C(yellow)%d%Creset %s %Cgreen(%cr) %C(bold blue)<%an>%Creset' --abbrev-commit"
```

使用：
```bash
git st                    # git status
git co develop            # git checkout develop
git lg                    # 彩色日志
```
