---
tags:
  - 类型/技能入口
  - 状态/定稿
name: skill-packager
description: 将已有项目的规范和流程提炼打包成可复用的多平台SKILL，含8步流程和候选确认环节。Use when the user asks to package a project into a skill, turn project rules into a reusable skill, or create a skill from an existing project. Do not use for creating skills from scratch without a source project.
---

# Skill Packager

将已有项目的规范和流程提炼打包成可复用的 SKILL，支持 Trae / Claude Code / Cursor / 通用大模型。

## 执行流程

按 `core/01_打包流程.md` 的 8 步执行：

1. 信息采集 — 收集项目路径、SDD 位置、SKILL 名称、项目类型、隐私分级等
2. 提炼 — 从 SDD/脚本抽取流程、校验清单、模板（按 `core/02_项目类型提炼重点.md`）
3. 脱密 — 按 L1/L2/L3 分级去除敏感信息
4. **候选确认** — 用 `core/04_候选草案模板.md` 生成草案，等使用者确认后再继续
5. 组装 — 生成 core + adapters 完整结构
6. 校验 — 对照 `core/03_校验规范.md`（frontmatter + 隐私 + 目录结构）
7. 同步 — 用 `core/05_同步发布脚本模板.py` 复制到 Trae 全局目录
8. 发布 — 可选 git push 到 GitHub

## 关键约束

- 步骤 4 必须等待使用者确认，不得跳过
- 隐私分级 L1/L2/L3 逐级严格
- SKILL.md frontmatter：name 为 kebab-case，description 无 `: ` 无 `<` `>`
- 所有路径参数化，无绝对路径、IP、用户名
- 目录名必须等于 name

## 项目类型

文章公众号 / PPT演示 / 数据整理 / 代码开发 / 资料检索研究 / 文档知识库
