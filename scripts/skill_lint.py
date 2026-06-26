#!/usr/bin/env python3
"""
Minimal Skill lint script.

Usage:
    python scripts/skill_lint.py /path/to/skill/SKILL.md

This script performs simple structural checks. It is not a substitute for expert review.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

REQUIRED_KEYWORDS = [
    "description",
    "适用",
    "不适用",
    "输入",
    "输出",
    "质量标准",
    "风险边界",
    "自检",
]

RECOMMENDED_KEYWORDS = [
    "必须调用",
    "不得调用",
    "节点成果",
    "通过条件",
    "模板",
    "示例",
    "来源不足",
    "不得编造",
]

BAD_VAGUE_PHRASES = [
    "更加专业",
    "提升质量",
    "内容完整",
    "有深度",
    "清晰表达",
]


def read_file(path: Path) -> str:
    if not path.exists():
        raise FileNotFoundError(f"file_not_found: {path}")
    if path.is_dir():
        raise IsADirectoryError(f"expected_file_but_got_directory: {path}")
    return path.read_text(encoding="utf-8")


def check_frontmatter(text: str) -> list[str]:
    issues: list[str] = []
    if not text.startswith("---"):
        issues.append("missing_frontmatter")
    if "name:" not in text[:500]:
        issues.append("missing_name_in_frontmatter")
    if "description:" not in text[:1000]:
        issues.append("missing_description_in_frontmatter")
    return issues


def check_required_keywords(text: str) -> list[str]:
    return [f"missing_required_keyword:{kw}" for kw in REQUIRED_KEYWORDS if kw not in text]


def check_recommended_keywords(text: str) -> list[str]:
    return [f"missing_recommended_keyword:{kw}" for kw in RECOMMENDED_KEYWORDS if kw not in text]


def check_vague_phrases(text: str) -> list[str]:
    issues: list[str] = []
    for phrase in BAD_VAGUE_PHRASES:
        if phrase in text:
            issues.append(f"contains_vague_phrase:{phrase}")
    return issues


def estimate_level(required_issues: list[str], recommended_issues: list[str]) -> str:
    if required_issues:
        return "L1_or_below"
    if len(recommended_issues) >= 4:
        return "L2_candidate"
    return "L3_candidate"


def main() -> int:
    if len(sys.argv) != 2:
        print("Usage: python scripts/skill_lint.py /path/to/SKILL.md")
        return 2

    path = Path(sys.argv[1])
    try:
        text = read_file(path)
    except Exception as exc:  # noqa: BLE001
        print(f"ERROR: {exc}")
        return 1

    frontmatter_issues = check_frontmatter(text)
    required_issues = check_required_keywords(text)
    recommended_issues = check_recommended_keywords(text)
    vague_issues = check_vague_phrases(text)

    level = estimate_level(frontmatter_issues + required_issues, recommended_issues)

    print("# Skill Lint Report")
    print(f"file: {path}")
    print(f"estimated_level: {level}")

    all_issues = frontmatter_issues + required_issues + recommended_issues + vague_issues
    if not all_issues:
        print("issues: none")
        return 0

    print("issues:")
    for issue in all_issues:
        print(f"- {issue}")

    if frontmatter_issues or required_issues:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
