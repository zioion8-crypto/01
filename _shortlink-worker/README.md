# ktb-shortlink-og — /s/ 단축 링크 + 동적 OG Worker (지시 798 2단계, 2026-12-28)

`https://koreatravelbible.com/s/{7자 id}` 단축 링크와 메신저 미리보기(OG)를 담당한다.
메인 호스트는 GitHub Pages + Cloudflare 프록시라 `/s/*` 경로만 이 Worker가 가로챈다
(`ktb-measure`의 `/__ktb/*`, `ktb-cn` 커스텀 도메인과 충돌 없음).

## 배포 형상 (2026-12-28 배포분)
- Worker 이름: `ktb-shortlink-og` · 소스 `worker.js` (이 폴더)
- 라우트: `koreatravelbible.com/s/*` (zone: koreatravelbible.com)
- KV 바인딩 `KTB_SHARE_KV` = `50d97cfda92f4bac8dc9a31bc137bf1c` (TTL 180일)
- Rate Limiting 규칙: `ktb-shortlink-create-limiter` — `POST` & URI `/s/api/create`,
  IP당 10요청 / 10초 → Block 10초 (Cloudflare 무료 플랜: 1규칙·10초 기간·10초 차단만 가능)
- compatibility_date 2026-12-28, ES module (`main_module: worker.js`)

## 동작
- `POST /s/api/create`: 본문 4KB 상한, Origin(koreatravelbible.com·cn.) 외 403, 타입별 해시
  정규식(`#r=1.` / `#card=`)·실경로만 허용, 쿼리 허용목록(days/rides/rain/lang),
  7자 무편향 id(충돌 재시도 5회) → `201 {id, shortUrl, targetUrl}`
- `GET /s/{id}`: 브라우저 302 → 대상 + utm_source=share·utm_medium=short·utm_campaign=s_{id}·src=s + 해시.
  메신저/SNS 스크래퍼 UA·`?og=1`은 OG 래퍼 200, 검색봇(Googlebot 등)은 302 (클로킹 없음).
- 없는 id(형식 일치)는 404 5개 언어 문구(`?lang=`), 형식 불일치는 404 `Not Found`.
- 저장 레코드: 해시·경로·언어·개수만(제목·장소명 미저장). 긴 `#r=1.` 링크는 서버 전송 없음.

## 재배포 (API, wrangler 불필요)
```
PUT https://api.cloudflare.com/client/v4/accounts/{account_id}/workers/scripts/ktb-shortlink-og
  multipart: metadata={"main_module":"worker.js","compatibility_date":"2026-12-28",
    "bindings":[{"type":"kv_namespace","name":"KTB_SHARE_KV","namespace_id":"50d97cfda92f4bac8dc9a31bc137bf1c"}]}
  + worker.js  (Authorization: Bearer $CLOUDFLARE_API_TOKEN)
```
라우트·Rate Limiting 규칙은 토큰에 zone 권한이 없어 Cloudflare 대시보드에서 관리한다
(Workers Routes / Security rules → Rate limiting rules).

## 후속 (2027-01-02 2차 연동 완료)
- 클라이언트 공유 버튼에서 `/s/api/create` 호출(짧은 링크 선택지) 2차 연동 — 기본 공유는 긴 링크 유지,
  짧은 링크는 사용자 명시 선택 시에만 생성(해시 KV 180일 저장 고지 문구 동반).
  - `assets/ktb-shortlink.js`: URL→요청 변환(Worker의 PATH_RE/HASH_RE와 동일 규칙)·`POST /s/api/create`·복사.
  - `assets/ktb-route-share.js`: 동선 패널에 `Short link` 버튼 + 180일 고지 상시 표시(메인 호스트·en/ja/tw/es).
  - `assets/ktb-share.js`: `near`(같은 줄 칩)·`order-card`·`subway-cost-calc`에 `Short link` 칩 → 180일 고지 시트 확인 후 생성.
  - 대상 타입: `day-route`·`order-card`·`transit-calc`·`near`만. `/open-today/`는 PATH_RE에는 있지만
    맞는 OG 타입이 없어 의도적으로 제외.
  - 실패(오프라인·429·4xx/5xx·타임아웃) 시 즉시 긴 링크 복사로 폴백하고 토스트/패널 문구로 알림(무음 오류 없음).
    이벤트: `share_click`/`share_complete`(method `shortlink`/`shortlink_fallback`), 동선은 `route_share`도 기록.
  - **cn 호스트 미제공**: `cn.koreatravelbible.com`은 이 Worker 라우트(`koreatravelbible.com/s/*`) 밖이고
    `/s/api/create` 응답에 CORS 헤더가 없어(OPTIONS도 405) cn 페이지에서는 호출해도 읽을 수 없다.
    cn 지원은 Worker에 CORS 헤더/OPTIONS + cn 라우트 추가 배포가 선행돼야 한다.
