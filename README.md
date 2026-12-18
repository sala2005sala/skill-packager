---
tags:
  - 类型/技能说明
  - 状态/定稿
---

# skill-packager

> 版本：v1.0.1
> 将已有项目的规范和流程提炼打包成可复用的多平台 SKILL。

## 它做什么

本 Skill 提供一套标准化流程，把已有项目（文章/PPT/数据/代码/研究/文档知识库）的规范和流程提炼出来，打包成可复用的 SKILL，支持 Trae / Claude Code / Cursor / 通用大模型。

核心特点：
- **8 步标准流程**：信息采集 → 提炼 → 脱密 → **候选确认** → 组装 → 校验 → 同步 → 发布
- **候选确认环节**：提炼后生成草案提交使用者，确认后再组装发布
- **6 种项目类型**：文章公众号 / PPT演示 / 数据整理 / 代码开发 / 资料检索研究 / 文档知识库
- **3 级隐私分级**：L1 公开 / L2 内部 / L3 机密
- **多平台适配**：Trae / Claude Code / Cursor / 通用大模型均可使用

## 目录结构

```
skill-packager/
├── SKILL.md                     ← 根级入口（可直接加载）
├── README.md
├── LICENSE
├── VERSION
├── core/                        ← 通用核心
│   ├── 01_打包流程.md           ← 8 步流程
│   ├── 02_项目类型提炼重点.md   ← 6 种项目类型提炼侧重
│   ├── 03_校验规范.md           ← frontmatter + 隐私 + 目录结构
│   ├── 04_候选草案模板.md       ← 候选确认环节的草案模板
│   └── 05_同步发布脚本模板.py   ← 同步到 Trae + git push 脚本
├── adapters/                    ← 平台适配层
│   ├── trae/SKILL.md
│   ├── claude/CLAUDE.md
│   ├── cursor/.cursorrules
│   └── generic/prompt.txt
└── assets/
```

## 安装与使用

### Trae / 豆包

根级 `SKILL.md` 已提供，整体复制即可：

```
~/.agents/skills/skill-packager/
├── SKILL.md          ← 已随包提供，无需再从 adapters 复制
├── core/
└── assets/
```

### Claude Code

将 `adapters/claude/CLAUDE.md` 内容合并到项目的 `CLAUDE.md`。

### Cursor

将 `adapters/cursor/.cursorrules` 内容合并到项目的 `.cursorrules`。

### 通用大模型

复制 `adapters/generic/prompt.txt` 内容，粘贴到对话开头。

## 版本

当前版本：v1.0.0（见 `VERSION` 文件）

## 许可证

MIT License（见 `LICENSE`）
