# Pillar 2 — ktb-ci-gate.yml 1회 반영 체크리스트 (2026-12-31)

> 왜 수동 1단계인가: 이 저장소에 푸시하는 Pickle GitHub App 토큰에는 **Workflows 쓰기 권한**이 없어
> `.github/workflows/` 아래 파일 커밋이 GitHub에 의해 거부된다(`refusing to allow a GitHub App to create
> or update workflow ... without workflows permission`). 워크플로 내용은 `ops/pillar2/ktb-ci-gate.yml`
> 에 그대로 있다. 아래 둘 중 하나만 하면 활성화된다.

## 방법 A — GitHub 웹에서 파일 1개 만들기 (30초, 회장님 1회)
1. https://github.com/zioion8-crypto/01/new/main/.github/workflows 열기 → 파일 이름 **`ktb-ci-gate.yml`**
   (경로가 `.github/workflows/ktb-ci-gate.yml` 로 보이는지 확인).
2. 이 저장소의 **`ops/pillar2/ktb-ci-gate.yml`** 내용 전체를 복사해 붙여넣기 → 오른쪽 **Commit changes…** → **Commit changes**.
3. 1~2분 뒤 GitHub **Actions** 탭에 **`ktb-ci-gate`** run이 생기고 초록불(success)이면 완료.

## 방법 B — Pickle GitHub App에 Workflows 권한 추가 (이후 자동 푸시 가능)
1. GitHub → Settings → Applications → Pickle → Configure → Repository access에서
   **Workflows: Read and write** 권한을 승인(승인 요청이 뜨면 Approve).
2. 지피에게 "CI 게이트 파일 푸시해"라고 한마디 → `ops/pillar2/ktb-ci-gate.yml`을
   `.github/workflows/ktb-ci-gate.yml`로 옮겨 커밋·푸시하고 run success까지 확인.

## 반영 후 확인 포인트
- `ktb-ci-gate` 단계: py_compile(134개 .py) → `seo_check.py` → `ktb_eval_suite.py`(P0 100%) → `self_check_deploy.py`
  (날짜 신선도 3줄만 advisory) → `experiment_status.py`(보고 전용).
- 이 워크플로는 아무것도 배포·커밋하지 않는다(기존 `pages-build-deployment`·`ktb-daily-data`와 독립).
- 실패로 보이면 Actions run 로그의 `::error::` 줄이 차단 사유다.
