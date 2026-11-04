<div align="center">

# 🌿 GitGrass

**초저예산(0원) · 무중단 서버리스 기반의 4대 GitHub 컨트리뷰션 완전 자동화 시스템**  
*의미 없는 봇 커밋을 탈피하고, 실질적인 연구·학습 아티팩트와 정석적 협업 프로세스로 완성하는 잔디 프로젝트*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-brightgreen.svg)](https://www.python.org/)
[![Serverless Cost](https://img.shields.io/badge/Monthly%20Cost-$0%20(Free)-success.svg)](https://github.com/features/actions)
[![4-Way Contributions](https://img.shields.io/badge/Contributions-Commits%20·%20PRs%20·%20Issues%20·%20Reviews-purple.svg)](https://github.com/Heisnotanimposter)

---

</div>

## 📌 왜 GitGrass인가?

수많은 잔디 채우기 봇은 README 파일에 타임스탬프를 바꾸거나 무의미한 더미 텍스트를 커밋합니다.  
이는 프로필의 연간 커밋 수치는 높여줄지 몰라도, **실제 프로필을 열람하는 채용 담당자나 동료 개발자에게 실력과 활동의 질을 증명하지 못하는 한계**가 있습니다.

**GitGrass는 이 문제를 근본적으로 해결합니다:**
1. **유의미한 아티팩트 누적**: 사용자가 아침에 제시한 학습/연구 키워드(AI/ML, Systems/Rust, 알고리즘, 퀀트 등)를 기반으로 고품질 기술 마크다운 문서를 체계적으로 생성합니다.
2. **GitHub 4대 컨트리뷰션 100% 반영**: `Issues`, `Commits`, `Pull Requests`, `Code Review`의 4개 활동 축을 매일 1사이클로 모두 완성합니다.
3. **완전 무료(0원) & 서버 불필요**: 별도의 VPS/AWS 서버를 켜둘 필요 없이, **GitHub 클라우드 인프라(Actions & Mobile App)**만으로 24시간 365일 무중단 동작합니다.

---

## 🔄 4대 컨트리뷰션 라이프사이클

```mermaid
flowchart LR
    A["1️⃣ Issue 오픈\n(오늘의 연구/학습 과제 질문)"] --> B["2️⃣ Commit 푸시\n(daily/YYYY-MM-DD 브랜치)"]
    B --> C["3️⃣ Pull Request 생성\n(Closes #이슈 연동)"]
    C --> D["4️⃣ Code Review 제출\n(자동 린트/검증 & 승인 리뷰)"]
    D --> E["5️⃣ Auto Merge 완료\n(메인 브랜치 반영 & 이슈 닫힘)"]
```

| 기여 방면 | 동작 내용 | 달성 지표 |
| :--- | :--- | :---: |
| **1. Issues** | 매일 아침 08:30 KST에 사용자에게 멘션을 보내는 당일 과제 Issue 자동 발행 | `Issues +1` |
| **2. Commits** | 사용자의 답변을 정제하여 `daily/YYYY-MM-DD` 브랜치에 사용자 명의로 커밋 | `Commits +1` |
| **3. Pull requests** | `main` 브랜치로 병합하는 PR을 생성하고 해당 Issue와 연계 (`Closes #N`) | `Pull requests +1` |
| **4. Code review** | CI 테스트 통과 후 PR에 공식 코드 리뷰 코멘트 및 품질 승인 제출 | `Code review +1` |
| **Merge** | 자동 머지(Auto-merge)로 `main`에 병합 완료 및 이슈 자동 종료 | 잔디 색상 반영 |

---

## 📱 일일 사용 방법 (3가지 인터페이스)

### 옵션 1. 스마트폰 모바일 앱 (외출/이동 중 가장 편리)
1. **아침 08:30 (KST)**: 스마트폰 GitHub 공식 앱으로 푸시 알림 도착  
   *(예: `@Heisnotanimposter 🌿 [Daily Topic] 오늘의 연구 및 학습 과제를 남겨주세요`)*
2. 알림을 탭하고 이슈 본문의 **댓글(Comment)로 오늘 공부할 내용/키워드**를 한 줄 작성.
3. 댓글 작성 즉시 백그라운드에서 브랜치 생성 ➔ 커밋 ➔ PR ➔ 코드리뷰 ➔ 머지까지 **완전 자동 완료**!

### 옵션 2. 로컬 터미널 대화형 CLI (`src/cli.py`)
노트북에서 작업 중일 때 터미널에서 즉시 실행:
```bash
python3 src/cli.py
```
- 터미널 안내에 따라 오늘 집중한 도메인과 요약을 입력하면 로컬에서 즉시 커밋 및 푸시가 완료됩니다.

### 옵션 3. GitHub 웹 Actions 수동 실행 (Instant Dispatch)
- GitHub 레포지토리의 **Actions** 탭 ➔ **`04 - Instant Manual Contribution`** ➔ **Run workflow** 클릭 후 주제 입력.

---

## ⚙️ 최초 1회 필수 설정 (GitHub Actions 권한)

GitHub Actions가 브랜치를 생성하고 PR을 오픈/머지할 수 있도록 레포지토리 권한을 한 번만 활성화해 주세요:

1. 레포지토리 상단 메뉴 **Settings** 클릭
2. 좌측 사이드바 **Actions** ➔ **General** 클릭
3. **Workflow permissions** 섹션으로 스크롤:
   - ✅ **Read and write permissions** 선택
   - ✅ **Allow GitHub Actions to create and approve pull requests** 체크
4. **Save** 버튼 클릭

---

## 📚 Daily Knowledge Archive

아래 테이블은 매일 머지되는 일일 연구 및 학습 기록으로 자동 갱신됩니다.

<!-- DAILY_ARCHIVE_START -->
**Total Records**: `3` | **Domains**: `AI/ML: 1` · `Systems & Rust: 1` · `General Tech: 1`

| Date | Domain | Title | File |
| :--- | :--- | :--- | :--- |
| `2026-11-04` | **AI/ML** | Today I'll deploy my new HF model to optimize prompt | [View Document](records/2026/11/2026-11-04-today-ill-deploy-my-new-hf-model-to-opti.md) |
| `2026-11-03` | **Systems & Rust** | 도움이 필요한 오픈소스 프로젝트에 도움을 주고 최소 1회 이상의 pull request와 commit을 남기세요. (본인 레포지토리 포함) | [View Document](records/2026/11/2026-11-03-도움이-필요한-오픈소스-프로젝트에-도움을-주고-최소-1회-이상의-pull.md) |
| `2026-10-26` | **General Tech** | Hi! | [View Document](records/2026/10/2026-10-26-hi.md) |
<!-- DAILY_ARCHIVE_END -->

---

## 🛠️ 프로젝트 구조

```text
GitGrass/
├── .github/
│   ├── workflows/
│   │   ├── 01-morning-prompt.yml     # 매일 아침(08:30 KST) 질문 Issue 자동 생성 & @멘션
│   │   ├── 02-process-answer.yml     # Issue 댓글 감지 시 브랜치 생성 -> 커밋 -> PR 생성
│   │   ├── 03-pr-review-merge.yml    # PR 테스트 검증 -> Code Review 제출 -> Auto-merge
│   │   └── 04-instant-dispatch.yml   # 웹에서 언제든 즉시 1사이클 실행 가능한 워크플로우
│   └── ISSUE_TEMPLATE/
│       └── daily_topic.yml           # GitHub Issue 웹 템플릿 폼
├── records/                          # 연도/월별 일일 엔지니어링 기록 마크다운 아카이브
├── src/
│   ├── generator.py                  # 사용자 답변 파싱 & 도메인 자동 분류 & 마크다운 생성기
│   ├── indexer.py                    # README 대시보드 테이블 실시간 인덱서
│   └── cli.py                        # 로컬 대화형 CLI 도구
├── tests/
│   └── test_generator.py             # CI 품질 보증 단위 테스트
└── README.md                         # 실시간 프로젝트 대시보드
```

---

## 📄 License
This project is licensed under the [MIT License](LICENSE).
