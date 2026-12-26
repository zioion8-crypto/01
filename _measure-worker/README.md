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
make_yours_click, install_prompt, feedback_click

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
