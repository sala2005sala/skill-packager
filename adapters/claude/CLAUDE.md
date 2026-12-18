---
tags:
  - 类型/技能说明
  - 状态/定稿
---

# Skill Packager — Claude Code 适配

> 将已有项目的规范和流程提炼打包成可复用的多平台 SKILL。

## 触发

用户要求"把这个项目打包成 skill""提炼项目规范生成 skill""项目规则转 skill"时，按以下流程执行。

## 执行流程（8 步）

1. 信息采集 — 收集项目路径、SDD 位置、SKILL 名称、项目类型、隐私分级
2. 提炼 — 从 SDD/脚本抽取流程、校验清单、模板
3. 脱密 — 按 L1/L2/L3 分级去除敏感信息
4. **候选确认** — 生成草案提交使用者，等确认后再继续
5. 组装 — 生成 core + adapters 完整结构
6. 校验 — frontmatter 合规 + 隐私复检 + 目录结构
7. 同步 — 复制到 Trae 全局目录
8. 发布 — 可选 git push 到 GitHub

## 关键约束

- 步骤 4 必须等待使用者确认
- SKILL.md frontmatter：name 为 kebab-case，description 无冒号空格、无尖括号
- 无绝对路径、IP、用户名

## 参考文件

- core/01_打包流程.md
- core/02_项目类型提炼重点.md
- core/03_校验规范.md
- core/04_候选草案模板.md
- core/05_同步发布脚本模板.py
