"""
Unit tests for GitGrass generator and indexer.
"""

import datetime
import unittest
from pathlib import Path
import tempfile
import shutil
import os

from src.generator import detect_domain, parse_user_answer, generate_daily_markdown, slugify
from src.indexer import parse_record_metadata, generate_archive_markdown


class TestGitGrass(unittest.TestCase):
    def test_domain_detection(self):
        self.assertEqual(detect_domain("Torchtitan FSDP2 PyTorch LLM 학습"), "AI/ML")
        self.assertEqual(detect_domain("Rust async tokio multi-threading kernel"), "Systems & Rust")
        self.assertEqual(detect_domain("백준 1234번 DP 알고리즘 풀이"), "Algorithms & CS")
        self.assertEqual(detect_domain("React Next.js TypeScript 컴포넌트"), "Web & Fullstack")
        self.assertEqual(detect_domain("퀀트 백테스팅 샤프지수 분석"), "Quant & Analytics")
        self.assertEqual(detect_domain("Git Actions PR 리뷰 자동화"), "DevOps & OpenSource")

    def test_slugify(self):
        self.assertEqual(slugify("Hello World!"), "hello-world")
        self.assertEqual(slugify("ARC-AGI 2026 Test"), "arc-agi-2026-test")

    def test_parse_user_answer(self):
        raw = "1. AI/ML: PyTorch FSDP 메모리 최적화\nFSDP2의 샤딩 전략을 분석하고 그래디언트 동기화 오버헤드를 측정함."
        parsed = parse_user_answer(raw)
        self.assertIn("FSDP", parsed["title"])
        self.assertEqual(parsed["domain"], "AI/ML")

    def test_markdown_generation_and_indexing(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            orig_cwd = os.getcwd()
            try:
                os.chdir(tmpdir)
                test_date = datetime.date(2026, 10, 26)
                file_path, title, domain = generate_daily_markdown(
                    raw_text="LLM LoRA 미세조정 테스트\nLoRA 랭크 16으로 파인튜닝 진행함.",
                    date=test_date,
                    author="Simon Lee",
                )
                self.assertTrue(file_path.exists())
                meta = parse_record_metadata(file_path)
                self.assertEqual(meta["domain"], "AI/ML")
                self.assertEqual(meta["date"], "2026-10-26")

                archive_md = generate_archive_markdown([meta])
                self.assertIn("2026-10-26", archive_md)
                self.assertIn("AI/ML", archive_md)
            finally:
                os.chdir(orig_cwd)


if __name__ == "__main__":
    unittest.main()
