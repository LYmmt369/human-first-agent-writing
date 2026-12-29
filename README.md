<div align="center">

# 🤖 Human-First Agent Writing

[![License](https://img.shields.io/github/license/LYmmt369/human-first-agent-writing?style=flat-square)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude_Code-Compatible-purple?style=flat-square&logo=anthropic)](https://claude.com/claude-code)
[![GitHub Stars](https://img.shields.io/github/stars/LYmmt369/human-first-agent-writing?style=flat-square)](https://github.com/LYmmt369/human-first-agent-writing/stargazers)
[![GitHub Issues](https://img.shields.io/github/issues/LYmmt369/human-first-agent-writing?style=flat-square)](https://github.com/LYmmt369/human-first-agent-writing/issues)

**🎯 A practical multi-agent writing workflow for research, drafting, editing, and fact-checking.**

借鉴 [newtype-profile](https://github.com/newtype-01/newtype-profile) 的角色分工，通过研究、写作、编辑和核查协作完成复杂任务。它不承诺自动变好，而是把每一步的责任和证据写清楚。

[功能介绍](#-核心功能) • [快速开始](#-快速开始) • [使用示例](#-使用示例) • [文档](#-文档) • [贡献](#-贡献)

[English](./README_EN.md) • 简体中文

</div>

---

## ✨ 这个 Skill 解决什么问题？

🤔 **单 AI 的局限性**：
- 信息收集不够全面
- 创作质量不稳定
- 缺乏专业验证
- 知识检索能力弱

✅ **它提供的约束**：
- **6 个专业 Agent** 各司其职
- **结构化工作流程** 帮助复盘和改进
- **多重验证机制** 确保准确
- **灵活协作模式** 适应各种场景

写作默认遵循 Human Voice 协议：具体、克制、允许不确定性，删掉套话和无证据的“专业腔”。

<div align="center">

**先把事情想清楚，再把话写得像人。**

</div>

---

## 📊 核心功能

### 👀 先看结果

- [30 秒演示](examples/30-second-demo.md)：复制一条提示词，观察完整工作流。
- [前后对比示例](examples/before-after/human-voice-example.md)：看它如何删除 AI 腔，同时保留判断和边界。
- [反馈模板](FEEDBACK.md)：提交真实使用场景，不用夸张评分。

### 🎭 6 大专业 Agent

| Agent | 角色 | 🎯 核心能力 | ⚡ 使用场景 |
|:-----:|:-----:|:-----------|:-----------|
| **Chief** | 主编/协调者 | 任务规划、团队协调、最终审核 | 复杂项目、多步骤任务 |
| **Researcher** | 研究员 | 信息收集、趋势调研、背景研究 | 市场分析、技术研究 |
| **Writer** | 作者 | 内容创作、文章撰写、文案生成 | 文章写作、内容生产 |
| **Editor** | 编辑 | 内容优化、结构调整、语言精炼 | 内容审查、质量提升 |
| **Fact-Checker** | 核查员 | 事实验证、数据检查、来源评估 | 事实核查、数据验证 |
| **Archivist** | 档案员 | 知识检索、文档查找、关联建立 | 知识管理、文档检索 |

### 🔄 三种使用方式

#### 方式 1️⃣: 让主编协调（推荐用于复杂任务）

```bash
[Chief] 我需要写一篇关于 AI Agent 技术的深度文章
```

**Chief 自动**：
- ✅ 分解任务为 6 个阶段
- ✅ 协调所有 Agent 协作
- ✅ 设置质量检查点
- ✅ 整合最终输出

#### 方式 2️⃣: 指定特定 Agent（推荐用于单一任务）

```bash
[@researcher] 研究当前 AI 发展趋势
[@writer] 基于研究结果撰写文章
[@editor] 审查并优化文章结构
[@fact-checker] 验证所有技术细节
```

#### 方式 3️⃣: 任务分类（快速模式）

```bash
[task:research] 调研区块链应用场景
[task:writing] 撰写技术白皮书
[task:editing] 优化报告结构
[task:fact-check] 验证数据准确性
```

---

## 🚀 快速开始

### 30 秒试用

如果还没在本地装 Claude Code，也可以直接[在线用 Human-First Agent Writing 跑一次六角色写作与核查](https://socialistic.ai/zh/skill/human-first-agent-writing-5bbeae?utm_source=github&utm_medium=readme&utm_campaign=20261220-trendy-video-script-tools&utm_content=hyperlink)（无需 API Key 或本地配置）。本地使用则把本仓库复制到 Agent 的 Skill 目录，然后直接提出一个具体任务：

```text
请写一篇面向小团队创始人的竞品分析。先列出需要核实的事实，再给出一版有明确取舍的初稿；不要使用空泛的行业黑话。
```

复杂任务使用 `Chief`，单一步骤直接调用对应角色。这个项目是工作流提示，不会凭空提供搜索、浏览器或并发能力；可用能力取决于你的 Agent 宿主。

### 📥 安装

<details>
<summary><b>方式 1: Git 克隆（推荐）</b></summary>

```bash
# 进入 Claude Code SKILLS 目录
cd ~/.claude/skills

# 克隆仓库
     git clone https://github.com/LYmmt369/human-first-agent-writing.git

# 验证安装
     ls human-first-agent-writing/SKILL.md  # 应该显示文件存在
```

</details>

<details>
<summary><b>方式 2: 手动下载</b></summary>

1. 访问 [Releases](https://github.com/LYmmt369/human-first-agent-writing/releases) 页面
2. 下载最新版本的 ZIP 文件
3. 解压到 `~/.claude/skills/` 目录
   4. 确保文件夹名为 `human-first-agent-writing`

</details>

<details>
<summary><b>方式 3: 复制文件（最简单）</b></summary>

```bash
# Windows PowerShell
     Copy-Item -Path "human-first-agent-writing" -Destination "$env:USERPROFILE\.claude\skills\" -Recurse

# Linux/Mac
     cp -r human-first-agent-writing ~/.claude/skills/
```

</details>

### ✅ 验证安装

```bash
# 启动 Claude Code
claude

# 测试 SKILL
> [Chief] 测试一下 AI Agent Team 是否正常工作
```

如果看到 Agent 团队响应，说明安装成功！

---

## 💡 使用示例

### 示例 1️⃣: 完整内容创作流程

```bash
# 启动 Claude Code
claude

# 让主编协调团队完成复杂任务
> [Chief] 我需要写一篇关于 AI Agent 技术的深度技术文章
```

**执行流程**：
```
Phase 1: 研究准备
  ├─ Researcher → 研究技术原理、应用场景、发展趋势
  └─ Archivist → 查找相关文档和案例

Phase 2: 内容创作
  └─ Writer → 撰写深度技术文章 (约 2000 字（示例）)

Phase 3: 质量优化
  ├─ Editor → 结构优化、语言精炼
  └─ Fact-Checker → 验证技术细节和数据

Phase 4: 最终输出
  └─ Chief → 整合审核、质量把控

总耗时: 耗时取决于任务和宿主能力
产出: 一篇经过多轮检查的技术文章（示例）
```

### 示例 2️⃣: 研究分析任务

```bash
# 并行研究分析
> [@researcher] 调研量子计算在金融领域的应用
> [@archivist] 查找我们之前的相关研究
> [@fact-checker] 验证所有引用和数据

# 整合报告
> [Chief] 基于研究结果，撰写分析报告
```

**产出**：
- ✅ 完整的研究分析报告
- ✅ 数据引用准确
- ✅ 历史资料关联
- ✅ 专业可信度高

### 示例 3️⃣: 快速内容生产

```bash
# 快速模式
> [task:writing] 撰写产品发布新闻稿
> [task:editing] 优化文档结构和表达
> [task:fact-check] 验证技术参数

# 耗时取决于任务和宿主能力
```

---

## 📚 工作流程

### 标准内容创作流程

```mermaid
graph LR
    A[Chief 规划] --> B[Researcher 研究]
    A --> C[Archivist 检索]
    B --> D[Writer 创作]
    C --> D
    D --> E[Editor 优化]
    E --> F[Fact-Checker 验证]
    F --> G[Chief 审核]
    G --> H[经过检查的输出]
```

### 快速模式流程

```mermaid
graph LR
    A[Chief] --> B[Researcher 15min]
    B --> C[Writer 30min]
    C --> D[Editor 15min]
    D --> E[Chief 输出]
```

---

## 🎯 最佳实践

### ✅ DO (推荐做法)

1. **明确任务目标**
   ```bash
   ❌ [Chief] 写一篇文章
   ✅ [Chief] 写一篇关于 AI Agent 的技术文章，2000字，面向开发者
   ```

2. **合理选择 Agent**
   ```bash
   简单任务 → 直接指定 Agent
   复杂任务 → 让 Chief 协调团队
   快速任务 → 使用 [task:category]
   ```

3. **遵循工作流程**
   ```
   研究先行 (Researcher → Writer)
   验证在后 (Fact-Checker)
   迭代优化 (多轮 Editor)
   ```

4. **提供具体反馈**
   ```bash
   ✅ [@editor] 第二段逻辑不清，需要重写
   ✅ [@fact-checker] 这个数据需要验证来源
   ```

### ❌ DON'T (避免做法)

1. ❌ 对简单任务使用全部 Agent（效率低）
2. ❌ 跳过研究和验证环节（质量差）
3. ❌ 忽略编辑优化步骤（不专业）
4. ❌ 在不同 Agent 间重复相同信息（浪费）

---

## 🔗 与其他 SKILL 配合

### 完整内容生产管道

```bash
/brainstorming          # 1. 头脑风暴，明确需求
  ↓
/human-first-agent-writing          # 2. Agent 团队协作创作
  ↓
/docx                   # 3. 生成 Word 文档
  ↓
/pdf                    # 4. 导出最终 PDF
```

### 研究分析管道

```bash
/human-first-agent-writing          # 1. 团队研究分析
  ↓
/obsidian-markdown      # 2. 格式化为 Obsidian 笔记
  ↓
/xlsx                   # 3. 创建数据表格
  ↓
/pptx                   # 4. 生成演示文稿
```

### 技术文档管道

```bash
/planning-with-files     # 1. 规划文档结构
  ↓
/human-first-agent-writing          # 2. 团队协作写作
  ↓
/frontend-design        # 3. 设计文档样式
  ↓
/theme-factory          # 4. 应用专业主题
```

---

## 📊 与 newtype-profile 对比

| 特性 | newtype-profile | ai-agent-team |
|:-----|:----------------|:--------------|
| **运行平台** | OpenCode | Claude Code |
| **支持模型** | Claude + Gemini | Claude |
| **Agent 实现** | 独立进程 | SKILL 调用 |
| **任务执行** | 取决于宿主 | 可标记拆分关系 |
| **配置方式** | JSON 文件 | SKILL.md |
| **MCP 集成** | 原生支持 | 需配合其他 SKILL |
| **使用难度** | 较复杂 | ⭐ 简单易用 |
| **适用场景** | 专业用户 | Claude Code 用户 |
| **安装方式** | npm 安装 | Git 克隆/复制 |

### 💡 如何选择？

- 选择 **newtype-profile** 如果你：
  - 使用 OpenCode 平台
  - 需要多模型支持（Claude + Gemini）
  - 需要真正的并行执行
  - 需要原生 MCP 集成

- 选择 **ai-agent-team** 如果你：
  - 使用 Claude Code
  - 需要简单易用的方案
  - 希望低配置开始使用
  - 需要与其他 SKILL 配合

---

## 📁 项目结构

```
human-first-agent-writing/
├── .github/
│   ├── workflows/          # GitHub Actions 配置
│   │   └── ci.yml          # 持续集成
│   ├── ISSUE_TEMPLATE/     # Issue 模板
│   ├── PULL_REQUEST_TEMPLATE.md  # PR 模板
│   └── dependabot.yml      # 依赖更新
├── examples/               # 使用示例
│   ├── 30-second-demo.md
│   ├── usage_examples.md
│   └── before-after/
│       └── human-voice-example.md
├── scripts/
│   └── check_docs.py       # 链接/旧账号名/版本一致性检查
├── SKILL.md                # SKILL 配置文件（核心）
├── README.md               # 项目说明（本文件）
├── README_EN.md            # 英文版说明
├── QUICK_REFERENCE.md      # 快速参考卡片
├── CHANGELOG.md            # 更新日志
├── CONTRIBUTING.md         # 贡献指南
├── LICENSE                 # MIT 许可证
└── .gitignore              # Git 忽略配置
```

---

## 🌟 核心特性

- ✅ **低门槛**：无需复杂配置即可开始尝试
- ✅ **Claude Code 原生**：完美集成 SKILL 系统
- ✅ **灵活协作**：可与其他 SKILL 配合
- ✅ **结构化流程**：规范的工作流程和质量保证
- ✅ **多重验证**：3 层质量检查机制
- ✅ **完整文档**：详细的使用指南和示例
- ✅ **维护状态**：按真实反馈迭代，不承诺更新频率
- ✅ **社区支持**：欢迎贡献和反馈

---

## 发布前合规：AI 生成内容标识

去 AI 腔是写作质量问题；AI 生成内容标识是发布义务问题，两件事分开处理，互不替代。

自 2025-09-01 起，中国《人工智能生成合成内容标识办法》施行，AI 生成或合成的文本、图片、音视频在发布时应按规定添加显式或隐式标识。各平台也已落地各自的声明入口，例如抖音、视频号、小红书在发布页提供 AI 生成相关声明选项，未声明可能被平台补充提示或限制分发；YouTube、TikTok 对逼真的 AI 生成内容要求披露。

使用本 Skill 时：

- 成稿交付时，Chief 应提醒发布者：这篇内容由 AI 参与生成，发布前请按所在平台的声明入口如实标识。
- 具体选哪一项声明、标识放在什么位置，以平台当时的规则和发布页选项为准；规则会变，发布前以平台最新提示核对。
- 本项目不提供规避标识、绕过平台检测或冒充真人原创的做法。把文字改得自然，不等于可以不标识。
- 最终是否标识、如何标识，由发布者决定并承担相应责任；本节是合规提醒，不是法律意见。

与 [viral-content-generator](https://github.com/LYmmt369/viral-content-generator) 的分工：本项目是通用多角色写作工作流加 Human Voice 协议，负责把内容写清楚、写得像人；viral-content-generator 负责材料成稿、精准改稿与平台发布环节。两者合规口径一致：如实呈现声明选项，建议按规则标识。

---

## 📈 路线图

### v1.2.0 (当前版本) ✅
- ✅ AI 生成内容标识合规指引
- ✅ 账号链接与版本口径统一
- ✅ 英文 README 扩充
- ✅ 文档一致性检查脚本

### v1.1 ✅
- ✅ Human Voice 协议
- ✅ 可复制演示与反馈规范

### v1.0 ✅
- ✅ 6 个核心 Agent
- ✅ 三种使用方式
- ✅ 完整工作流程
- ✅ 质量检查机制
- ✅ 详细文档

### 后续 (计划中) 🚧
- ⏳ 添加 Agent 性能统计
- ⏳ 支持自定义 Agent
- ⏳ 添加更多任务分类
- ⏳ 优化任务拆分与宿主并发协作

### v2.0 (未来) 🔮
- 🔮 Web UI 控制面板
- 🔮 Agent 性能分析
- 🔮 自定义工作流程
- 🔮 插件系统

---

## 🤝 贡献

我们欢迎各种形式的贡献！

### 如何贡献？

1. 🍴 Fork 本仓库
2. 🌿 创建特性分支 (`git checkout -b feature/AmazingFeature`)
3. 💾 提交更改 (`git commit -m 'Add some AmazingFeature'`)
4. 📤 推送到分支 (`git push origin feature/AmazingFeature`)
5. 🔀 开启 Pull Request

详细指南请查看 [CONTRIBUTING.md](CONTRIBUTING.md)

### 贡献者

感谢所有贡献者！

<a href="https://github.com/LYmmt369/human-first-agent-writing/graphs/contributors">
  <img src="https://contrib.rocks/image?repo=LYmmt369/human-first-agent-writing" />
</a>

---

## 📝 许可证

本项目基于 [MIT License](LICENSE) 开源

```
Copyright (c) 2026 LYmmt369

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction...
```

---

## 🙏 致谢

- **灵感来源**: [newtype-01/newtype-profile](https://github.com/newtype-01/newtype-profile) - AI Agent Collaboration System
- **基础架构**: [oh-my-opencode](https://github.com/code-yeongyu/oh-my-opencode) - OpenCode Agent 框架
- **原作者**: [黄益贺 (huangyihe)](https://github.com/newtype-01)
- **Claude Code**: [Anthropic](https://www.anthropic.com) - Claude Code CLI

---

## 📮 联系方式

- **作者**: [LYmmt369](https://github.com/LYmmt369)
- **项目主页**: [https://github.com/LYmmt369/human-first-agent-writing](https://github.com/LYmmt369/human-first-agent-writing)
- **问题反馈**: [Issues](https://github.com/LYmmt369/human-first-agent-writing/issues)
- **功能建议**: [Feature Request](https://github.com/LYmmt369/human-first-agent-writing/issues/new?template=feature_request.md)

---

## 🌟 如果这个项目对你有帮助

请给它一个 ⭐ **Star**！这会让更多人发现这个项目。

也欢迎分享给你的朋友和同事！

---

<div align="center">

**Made with ❤️ by [LYmmt369](https://github.com/LYmmt369)**

**基于 [newtype-profile](https://github.com/newtype-01/newtype-profile) 架构**

[⬆ 返回顶部](#-ai-agent-team-skill) • [📖 文档](#-文档) • [🤝 贡献](#-贡献) • [📮 联系](#-联系方式)

</div>
