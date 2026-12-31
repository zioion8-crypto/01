# KTB 자체 서버 측정 레이어 (2026-12-27 회장님 지시)

노출·유입·전환 측정 착시 제거용 1차 자료(first-party) 수집.

## 구성 (전부 무료 한도 내)
- Worker `ktb-measure`: `POST https://koreatravelbible.com/__ktb/e`, 헬스 `GET /__ktb/health`
- 라우트: `koreatravelbible.com/__ktb/*`, `www.koreatravelbible.com/__ktb/*`
  (메인 호스트는 GitHub Pages + Cloudflare 프록시라 이 경로만 Worker가 가로챈다.
   기존 `ktb-cn`은 cn 서브도메인 커스텀 도메인이라 충돌 없음)
- D1 `ktb-measure` 테이블 `events`. 무료 한도: Workers 100,000 req/일,
  D1 쓰기 100,000행/일·읽기 5,000,000행/일·저장 5GB(계정)·DB당 500MB.
  일방문 3,000명 × 인당 이벤트 ~5건 = 15,000건/일로 한도의 15% 수준.
- 클라이언트: `assets/ktb-analytics.js`의 `send()`가 GA4와 병행해 비콘 전송.
  `page_view`는 자체 레이어에만 기록(GA4 자동 page_view와 중복 방지).

## 이벤트
page_view, open_today_view, cta_click, save_spot, affiliate_click
(GA4의 outbound_affiliate를 정규화, params.orig_event에 원명 보존),
share_click, share_complete, kml_download, scroll_depth, map_bridge_open,
addr_copy, order_card_open, order_card_audio_play, list_open_shared,
make_yours_click, install_prompt, feedback_click,
companion_open, companion_share, companion_share_fail (2026-12-31 P0 1352: /route/,
experiment_id=EXP-2026-1231-ROUTE-EN),
ktx_calc_complete, ktx_ics_download, ktx_share_click (2026-12-31 P0 1352: /tools/ktx-open/ ×4)

## 필드와 개인정보
ts_kst, date_kst, event, path(쿼리 제거), host, lang, ref_host/ref_path
(쿼리 제거), utm_source/medium/campaign, country(cf), asn, ua_family,
visitor_hash(일일 회전 SHA-256, IP 원본 미저장), session_hash,
bot/bot_reason(UA 휴리스틱·webdriver·verifiedBotCategory; cf.botManagement
점수는 Enterprise 전용이라 무료에서는 미가용), internal, params_json(화이트리스트).
자유 입력·검색어·이메일·붙여넣기 내용은 수집하지 않는다. privacy.html 6절 명시.

## 내부 접속 표시
`?internal=1`로 한 번 열면 쿠키 `ktb_internal=1`(180일)이 붙어 이후 모든
이벤트가 internal=1로 분리 기록된다. `?internal=0` 해제. `?qa=1`은 기존대로
전 이벤트 중단. 회장님·지피·지뮤 브라우저는 internal 표시 권장.

## 제휴 클릭 확정 계측 (1단계 비콘, 2단계 리다이렉트 설계)
1단계(구축됨): 클릭 시 sendBeacon으로 affiliate_click을 서버 기록.
링크 자체는 건드리지 않아 제휴 추적 파라미터·쿠키가 깨질 위험 0.
2단계(설계만): `/__ktb/out?p=agoda&u=<인코딩된 목적지>` 302 경유.
파트너 호스트 화이트리스트 + 목적지 URL 원본 그대로 전달이면 파라미터는
보존되나, 일부 제휴 네트워크의 클로킹 금지 조항·사용자 신뢰·SEO
(rel=sponsored 유지 필요) 검토가 선행돼야 해 이번에는 구축하지 않았다.
구매 완료는 어느 방식이든 제휴사 리포트 없이는 확정 불가.

## 조회 (일일 대조)
Cloudflare API D1 query로 조회한다. 공개 통계 엔드포인트는 두지 않는다.
분리 기준:
- 필터 없는 전체: COUNT(*) 전체
- 순수 오가닉: bot=0 AND internal=0 AND (ref_host가 검색엔진 또는 utm 없음의 직접 제외 정의는 리포트 양식 참조)
- 해외 실사용자: bot=0 AND internal=0 AND country<>'KR' AND lang<>'ko'
저장률 북극성: save_spot 고유 visitor_hash ÷ page_view 고유 visitor_hash
(같은 분리 기준, 7일 이동평균 판정)

## /__ktb/report — 2026-12-31 사실형 1탭 파일럿 (1332·1336·1337·1338)

기존 `POST /__ktb/report`(841 장소 1탭 제보, D1 `spot_reports`)에 **주제(topic)형 사실 1탭**을
같은 라우트·같은 Worker에 추가했다(새 Worker·새 시크릿 없음). 배포: Cloudflare API PUT
(`bindings`에 D1 `DB`만 명시, `SALT` 비밀은 업로드 시 보존됨).

- `GET /__ktb/report?topic=alerts-today|open-today` — 최근 48시간 `fact_votes` 집계.
  **총 표본 5표 미만이면 숫자를 내려보내지 않는다**: `{"ok":true,"hidden":true}`
  (0/0 노출 금지, 서버 측 이중 방어). 5표 이상이면 `{ok:true,hidden:false,total,match,diff}`.
  표가 아직 없거나 D1 오류일 때도 `hidden:true`로 응답한다.
- `POST /__ktb/report` `{"topic":"alerts-today","answer":"match"|"diff"}` — `fact_votes`에
  1행 저장(`INSERT OR IGNORE`, UNIQUE `(topic, day_kst, voter_hash)`로 같은 날 재투표 무시).
  `voter_hash = sha16(SALT|'vote'|KST날짜|CF-Connecting-IP|UA)` — 일일 회전, IP 원본 미저장.
  레이트리밋은 isolate 메모리(IP당 분당 20회)이며 저장하지 않는다. 응답은 GET과 같은 형식 +
  `thanks:true`.
- **QA·내부·봇 차단 (2026-12-31 P0 1352)**: `?qa=1`(쿼리 또는 body `qa=1`)·`ktb_internal=1` 쿠키·body `internal:1`·봇(UA 휴리스틱/webdriver/verifiedBotCategory) 투표는 저장 전에 제외하고 `{ok:true,hidden:true,thanks:true,excluded:true}`를 돌려준다 — 48시간 표본과 5표 임계에 포함되지 않는다. D1 오류는 `console.error`로 로깅한다(IP 원본 미저장·hidden:true 유지).
- 기존 841 장소 제보(`{spot, answer, date}`)는 변경 없이 그대로 동작한다.
- 클라이언트: `assets/ktb-fact-vote.js` — `/alerts/` x4(en·ja·tw·es)에 `data-ktb-fact-vote="alerts-today"`,
  `/open-today/` x4에 `data-ktb-fact-vote="open-today"` 마운트. cn 에디션은 스크립트 없는 정책 유지로 제외.
  localStorage는 같은 브라우저 중복 탭 방지용이며, 투표 후에는 "확인 감사해요" 문구만 보여준다.
