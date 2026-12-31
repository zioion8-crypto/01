# Pillar 1 1회 설정 체크리스트 (회장님 복붙용 · 2026-12-31)

1. Google Sheets **KTB_마스터_운영대장**(`14BVZHW2EAM3oc4FOys6QsbTyhlFC2sb2OhSHjnYs1Js`) → 메뉴 **Extensions › Apps Script**.
2. `ops/apps_script_bridge.gs` **전체 복사 → 붙여넣고 저장**(프로젝트 이름 예: `KTB-Pillar1-Bridge`).
3. 왼쪽 **Project Settings › Script properties**에 아래 5개를 **Add script property**로 한 줄씩 추가.

   | 키 | 값 |
   |---|---|
   | `GH_OWNER` | `zioion8-crypto` |
   | `GH_REPO` | `01` |
   | `GH_PAT` | GitHub Fine-grained PAT — **Issues: Read/Write + Contents: Read** 만 (저장소 `zioion8-crypto/01` 한정) |
   | `WEBHOOK_SHARED_SECRET` | 임의의 길고 복잡한 문자열(비밀번호 생성기 32자+) |
   | `LEDGER_SHEET_ID` | `14BVZHW2EAM3oc4FOys6QsbTyhlFC2sb2OhSHjnYs1Js` |

4. 함수 드롭다운에서 `syncRecentGitHubIssues` 선택 → **Run** 1회 → 권한 승인. 운영대장에 **`자동동기화_감사미러`** 탭이 새로 생기고 최근 Issue가 보이면 성공.
5. 왼쪽 **Triggers › Add Trigger**: `syncRecentGitHubIssues` · Time-driven · Minutes timer · **Every 15 minutes** → 저장.
6. (선택) GitHub가 이 스크립트로 상태를 보내려면 **Deploy › New deployment › Web app** — Execute as **Me**, Who has access **Anyone** → 나온 URL을 GitHub Secrets `PILLAR1_WEBHOOK_URL`에 두고, Actions가 `payload.secret`에 4번 비밀값을 실어 POST하면 미러가 즉시 갱신됩니다.
7. **주의**: ① `GH_PAT`·4번 비밀값을 시트 셀·이슈 본문·메일에 절대 적지 마세요(이 파일에도 평문 0). ② `GH_PAT`만 있으면 이슈 생성·라벨 부여가 가능하니 **이슈/콘텐츠 읽기·쓰기만** 주세요(Administration·Actions 쓰기 금지). ③ `chairman-gate` 라벨이 붙은 이슈는 자동 dispatch·자동 머지 대상에서 빠집니다 — 회장님 `/approve` 댓글 전에는 손대지 않습니다. ④ 이 스크립트는 대외 메일을 보내지 않습니다.
