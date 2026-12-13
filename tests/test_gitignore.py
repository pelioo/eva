# -*- coding: utf-8 -*-
""".gitignore 防护测试：运行时产物必须被 git 忽略（AGENTS.md 禁止入库项）

判据用 git check-ignore 的真实语义，而非解析文件内容。
运行方式：python -m unittest tests.test_gitignore
"""
import shutil
import subprocess
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]

# AGENTS.md「禁止入库」清单 + 必生成的 Python 缓存
MUST_IGNORE = [
    ".eva/sessions/abcd1234.json",   # 会话落盘
    ".eva/sessions/abcd1234.lock",   # 锁文件
    ".eva/EVA.md",                   # 用户私有人设
    "__pycache__/eva.cpython-312.pyc",
    "tests/__pycache__/test_gitignore.cpython-312.pyc",  # 任意层级
]


class GitignoreTest(unittest.TestCase):
    def test_runtime_artifacts_are_ignored(self):
        if shutil.which("git") is None:
            self.skipTest("环境无 git")
        proc = subprocess.run(
            ["git", "check-ignore", "--stdin"],
            input="\n".join(MUST_IGNORE) + "\n",
            capture_output=True, text=True, cwd=REPO_ROOT,
        )
        ignored = set(proc.stdout.split())
        self.assertEqual(
            [p for p in MUST_IGNORE if p not in ignored], [],
            ".gitignore 未忽略运行时产物，git add -A 会污染仓库",
        )


if __name__ == "__main__":
    unittest.main()
