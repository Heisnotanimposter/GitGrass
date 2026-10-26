"""
GitGrass Interactive CLI
Allows running the daily generator locally from your terminal with an interactive prompt.
"""

from __future__ import annotations

import datetime
import os
import subprocess
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from src.generator import generate_daily_markdown
from src.indexer import update_readme


def run_cmd(cmd: str, check: bool = True) -> str:
    print(f"  👉 Running: {cmd}")
    res = subprocess.run(cmd, shell=True, text=True, capture_output=True)
    if check and res.returncode != 0:
        print(f"  ❌ Error: {res.stderr.strip()}")
        raise RuntimeError(res.stderr.strip())
    return res.stdout.strip()


def main():
    print("=" * 60)
    print("🌿 GitGrass Daily Contribution Generator (Local CLI)")
    print("=" * 60)
    print("오늘 연구/학습하신 내용을 입력해 주세요. (엔터로 진행)")
    print()

    # 1. Title / Topic
    title = input("📌 1. 오늘 집중한 주제 / 키워드: ").strip()
    if not title:
        title = "Daily Engineering Progress"

    # 2. Key learning / summary
    summary = input("💡 2. 핵심 배운 점 / 구현한 내용: ").strip()
    if not summary:
        summary = title

    # 3. Code snippet or reference
    print("🔗 3. 첨부할 코드 조각, GitHub 링크, 또는 참고 자료 (선택, 없으면 엔터):")
    extra = input("   > ").strip()

    raw_text = f"{title}\n{summary}"
    if extra:
        if extra.startswith("http"):
            raw_text += f"\n참고 링크: {extra}"
        else:
            raw_text += f"\n```\n{extra}\n```"

    today = datetime.date.today()
    print("\n📝 마크다운 문서 생성 중...")
    file_path, generated_title, domain = generate_daily_markdown(
        raw_text=raw_text,
        date=today,
        author="Simon Lee (@Heisnotanimposter)",
    )
    print(f"  ✅ 생성 완료: {file_path}")
    print(f"  🏷️ 도메인 분류: {domain}")

    print("\n📊 README 아카이브 인덱스 갱신 중...")
    update_readme()
    print("  ✅ README.md 갱신 완료!")

    # Ask for Git automation
    print("\n" + "-" * 60)
    do_git = input("🚀 Git 브랜치 생성 및 커밋/푸시를 지금 진행할까요? (Y/n): ").strip().lower()
    if do_git not in ("", "y", "yes"):
        print("로컬 파일 생성이 완료되었습니다. 수동으로 커밋을 진행하세요.")
        return

    branch_name = f"daily/{today.strftime('%Y-%m-%d')}"
    commit_msg = f"feat(record): {today.strftime('%Y-%m-%d')} - {title} [{domain}]"

    try:
        # Check current branch
        current_branch = run_cmd("git rev-parse --abbrev-ref HEAD")
        if current_branch != "main":
            print(f"  ⚠️ 현재 브랜치가 main이 아닙니다 ({current_branch}). main으로 체크아웃합니다.")
            run_cmd("git checkout main")

        # Pull latest
        run_cmd("git pull origin main", check=False)

        # Create daily branch
        run_cmd(f"git checkout -B {branch_name}")

        # Git add & commit
        run_cmd(f"git add {file_path} README.md")
        run_cmd(f'git commit -m "{commit_msg}"')

        # Push branch
        print(f"\n📤 브랜치 푸시 중: {branch_name}...")
        run_cmd(f"git push -u origin {branch_name} --force")
        print("  ✅ 푸시 완료!")

        print("\n" + "=" * 60)
        print("🎉 축하합니다! 일일 커밋이 푸시되었습니다.")
        print(f"👉 GitHub에서 PR을 생성하고 셀프 머지하세요:")
        print(f"   https://github.com/Heisnotanimposter/GitGrass/compare/main...{branch_name}")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ Git 작업 중 문제가 발생했습니다: {e}")


if __name__ == "__main__":
    main()
