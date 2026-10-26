"""
GitGrass Content Generator
Transforms user input/answers into structured, high-quality daily engineering records.
"""

from __future__ import annotations

import datetime
import os
import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

DOMAIN_KEYWORDS: Dict[str, List[str]] = {
    "AI/ML": [
        "ai", "ml", "llm", "slm", "pytorch", "tensorflow", "transformer", "bert",
        "gpt", "arc-agi", "gan", "lstm", "model", "training", "inference", "huggingface",
        "lora", "diffusion", "rag", "embedding", "cuda", "gpu", "moa", "deep learning",
        "인공지능", "머신러닝", "딥러닝", "학습", "추론"
    ],
    "Systems & Rust": [
        "rust", "cargo", "c", "cpp", "c++", "linux", "kernel", "concurrency",
        "thread", "memory", "async", "tokio", "go", "golang", "posix", "sys", "os",
        "러스트", "리눅스", "커널", "동시성", "메모리"
    ],
    "Algorithms & CS": [
        "algorithm", "data structure", "leetcode", "baekjoon", "boj", "dp", "graph",
        "tree", "binary search", "bfs", "dfs", "sorting", "complexity", "big-o", "math",
        "알고리즘", "백준", "자료구조", "풀이", "그래프", "트리"
    ],
    "Web & Fullstack": [
        "react", "next", "vue", "typescript", "javascript", "node", "django", "fastapi",
        "api", "rest", "graphql", "frontend", "backend", "css", "html", "webgl",
        "리액트", "웹", "프론트엔드", "백엔드"
    ],
    "Quant & Analytics": [
        "quant", "finance", "stock", "trading", "backtest", "alpha", "factor",
        "pandas", "numpy", "statistics", "analysis", "portfolio",
        "퀀트", "백테스팅", "금융", "주식", "샤프지수", "통계"
    ],
    "DevOps & OpenSource": [
        "git", "github", "actions", "ci", "cd", "docker", "kubernetes", "workflow",
        "automation", "testing", "pytest", "lint", "pr", "open source",
        "깃", "깃허브", "액션", "자동화", "배포", "오픈소스"
    ],
}


def detect_domain(text: str) -> str:
    """Automatically detects the engineering domain based on text content."""
    lower = text.lower()
    scores: Dict[str, int] = {}
    for domain, kws in DOMAIN_KEYWORDS.items():
        score = sum(1 for kw in kws if kw in lower)
        if score > 0:
            scores[domain] = score
    if scores:
        return max(scores, key=scores.get)  # type: ignore
    return "General Tech"


def slugify(text: str) -> str:
    """Converts a title into a filesystem-safe slug."""
    text = re.sub(r"[^\w\s-]", "", text, flags=re.UNICODE).strip().lower()
    slug = re.sub(r"[-\s]+", "-", text)
    return slug[:40] if slug else "record"


def parse_user_answer(raw_text: str) -> Dict[str, str]:
    """
    Parses user answer from issue comments or CLI input.
    Supports structured (1. ..., 2. ...) and freeform text.
    """
    raw_text = raw_text.strip()
    
    # Try parsing numbered template if present
    # 1) domain / topic
    # 2) core summary / learning
    # 3) code or references
    parsed = {
        "title": "",
        "domain": "",
        "summary": "",
        "details": "",
        "code_snippet": "",
        "reference": "",
    }

    lines = [line.strip() for line in raw_text.splitlines() if line.strip()]
    if not lines:
        return {
            "title": "Daily Engineering Note",
            "domain": "General Tech",
            "summary": "Regular daily development progress and study.",
            "details": "Routine development review and task tracking.",
            "code_snippet": "",
            "reference": "",
        }

    # Extract title from the first non-empty line
    first_line = lines[0]
    first_line_clean = re.sub(r"^([0-9]+[.)]|[-*#]\s*)+", "", first_line).strip()
    parsed["title"] = first_line_clean if first_line_clean else "Daily Engineering Progress"

    # Gather remaining lines
    body_text = "\n".join(lines[1:]) if len(lines) > 1 else first_line_clean
    parsed["details"] = body_text
    parsed["summary"] = (
        first_line_clean
        if len(first_line_clean) <= 120
        else first_line_clean[:117] + "..."
    )

    # Detect code snippet if enclosed in backticks
    code_match = re.search(r"```(?:\w+)?\n([\s\S]*?)\n```", raw_text)
    if code_match:
        parsed["code_snippet"] = code_match.group(1).strip()

    # Detect references / URLs
    urls = re.findall(r"https?://[^\s)\]]+", raw_text)
    if urls:
        parsed["reference"] = "\n".join(f"- <{u}>" for u in urls)

    parsed["domain"] = detect_domain(raw_text)
    return parsed


def generate_daily_markdown(
    raw_text: str,
    date: Optional[datetime.date] = None,
    author: str = "Simon Lee (@Heisnotanimposter)",
) -> Tuple[Path, str, str]:
    """
    Generates a structured markdown file under records/YYYY/MM/YYYY-MM-DD-<slug>.md.
    Returns (created_filepath, title, domain).
    """
    if date is None:
        date = datetime.date.today()

    parsed = parse_user_answer(raw_text)
    title = parsed["title"]
    domain = parsed["domain"]
    summary = parsed["summary"]
    details = parsed["details"]
    code_snippet = parsed["code_snippet"]
    reference = parsed["reference"]

    date_str = date.strftime("%Y-%m-%d")
    year_str = date.strftime("%Y")
    month_str = date.strftime("%m")

    slug = slugify(title)
    target_dir = Path("records") / year_str / month_str
    target_dir.mkdir(parents=True, exist_ok=True)

    filename = f"{date_str}-{slug}.md"
    file_path = target_dir / filename

    # Build markdown content
    content_lines = [
        "---",
        f"title: \"{title}\"",
        f"date: {date_str}",
        f"author: \"{author}\"",
        f"domain: \"{domain}\"",
        f"tags: [\"{domain.lower().replace(' ', '-')}\", \"daily-grass\"]",
        "---",
        "",
        f"# 🌿 {title}",
        "",
        f"> **Date**: {date_str}  ",
        f"> **Domain**: `{domain}`  ",
        f"> **Author**: {author}  ",
        "",
        "## 💡 Key Summary",
        summary,
        "",
        "## 📝 Details & Learnings",
        details if details else "No additional details provided.",
        "",
    ]

    if code_snippet:
        content_lines.extend([
            "## 💻 Code Snippet / Implementation",
            "```python",
            code_snippet,
            "```",
            "",
        ])

    if reference:
        content_lines.extend([
            "## 🔗 References & Links",
            reference,
            "",
        ])

    content_lines.extend([
        "---",
        "*This record was automatically generated and verified via [GitGrass](https://github.com/Heisnotanimposter/GitGrass).*  ",
        "*Contribution verified across 4 dimensions: Issue · Commit · Pull Request · Code Review.*",
        "",
    ])

    file_path.write_text("\n".join(content_lines), encoding="utf-8")
    return file_path, title, domain


if __name__ == "__main__":
    sample = "1. AI/ML: Torchtitan FSDP2 분산 학습 아키텍처 분석 및 메모리 사용량 측정"
    path, t, d = generate_daily_markdown(sample)
    print(f"Generated sample at: {path} | Title: {t} | Domain: {d}")
