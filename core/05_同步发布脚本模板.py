# -*- coding: utf-8 -*-
"""
SKILL 同步与发布脚本模板
版本：v1.0.0

功能：
- 将打包好的 SKILL 同步到 Trae 全局目录
- 可选：初始化 git 并 push 到 GitHub

使用方法：
1. 修改 CONFIG 区域
2. 运行：python sync_skill.py
"""

import os
import shutil
import subprocess

# ==================== CONFIG（按需修改） ====================

# SKILL 源目录（Obsidian 沉淀目录）
SKILL_SOURCE_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')

# SKILL 名称（必须与目录名一致）
SKILL_NAME = 'your-skill-name'

# 本机加载池（默认 ~/.agents/skills；换客户端改这里）
SKILLS_DIR = os.path.expanduser('~/.agents/skills')

# 是否发布到 GitHub
PUSH_TO_GITHUB = False

# GitHub 仓库 URL（如 PUSH_TO_GITHUB 为 True）
GITHUB_REPO_URL = ''

# Git 提交信息
COMMIT_MSG = 'v1.0.0: init skill'

# ==================== 工具函数 ====================

def sync_to_trae():
    """同步到 Trae 全局 SKILL 目录"""
    src = SKILL_SOURCE_DIR
    dst = os.path.join(SKILLS_DIR, SKILL_NAME)

    if os.path.exists(dst):
        shutil.rmtree(dst)
    os.makedirs(dst, exist_ok=True)

    # 复制 SKILL.md（从 adapters/trae/）
    skill_src = os.path.join(src, 'adapters', 'trae', 'SKILL.md')
    if os.path.exists(skill_src):
        shutil.copy2(skill_src, os.path.join(dst, 'SKILL.md'))
        print(f'同步: SKILL.md')

    # 复制 core/
    core_src = os.path.join(src, 'core')
    if os.path.exists(core_src):
        shutil.copytree(core_src, os.path.join(dst, 'core'))
        print(f'同步: core/')

    # 复制 assets/（如有）
    assets_src = os.path.join(src, 'assets')
    if os.path.exists(assets_src):
        shutil.copytree(assets_src, os.path.join(dst, 'assets'))
        print(f'同步: assets/')

    print(f'同步完成: {dst}')


def push_to_github():
    """初始化 git 并 push 到 GitHub"""
    if not PUSH_TO_GITHUB or not GITHUB_REPO_URL:
        print('跳过 GitHub 发布')
        return

    repo = SKILL_SOURCE_DIR
    git = _find_git()
    if not git:
        print('错误：未找到 git')
        return

    def run(*args):
        result = subprocess.run([git] + list(args), cwd=repo, capture_output=True, text=True)
        print(result.stdout)
        if result.returncode != 0:
            print(result.stderr)
        return result

    run('init')
    run('add', '-A')
    run('commit', '-m', COMMIT_MSG)
    run('remote', 'remove', 'origin')
    run('remote', 'add', 'origin', GITHUB_REPO_URL)
    run('push', '-u', 'origin', 'master')

    print(f'发布完成: {GITHUB_REPO_URL}')


def _find_git():
    """查找 git 可执行文件"""
    candidates = [
        'git',
        r'C:\Program Files\Git\cmd\git.exe',
        r'C:\Program Files (x86)\Git\cmd\git.exe',
    ]
    for c in candidates:
        try:
            subprocess.run([c, '--version'], capture_output=True, check=True)
            return c
        except Exception:
            continue
    return None


# ==================== 主流程 ====================

def main():
    print(f'=== 同步 SKILL: {SKILL_NAME} ===')
    sync_to_trae()

    if PUSH_TO_GITHUB:
        print('\n=== 发布到 GitHub ===')
        push_to_github()

    print('\n全部完成')


if __name__ == '__main__':
    main()
