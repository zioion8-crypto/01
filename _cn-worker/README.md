# cn.koreatravelbible.com — 简体中文 전용 서브도메인

`https://cn.koreatravelbible.com/` 는 **바이두 색인용 2차 도메인**입니다. 원본은 이 저장소의
`/cn/` 이며, 서브도메인은 Cloudflare Worker(`ktb-cn`)가 **원본 사이트를 실시간으로 그대로 중계**합니다.
빌드도, 복사본도, 별도 배포도 없습니다 — `main` 에 `git push` 하면 몇 초 뒤 서브도메인에도 반영됩니다.

## 왜 Worker 인가 (Cloudflare Pages 비교)

| | Cloudflare Worker 프록시 (채택) | Cloudflare Pages 빌드·복사 |
|---|---|---|
| git push 반영 | 원본을 그대로 읽으므로 **자동·무지연** | Pages 빌드(1~2분) 필요, 빌드 스크립트를 사이트 구조 바꿀 때마다 수정 |
| 콘텐츠 중복 | 없음 (항상 원본과 동일) | `/cn/`·`/hub/`·`/assets/` 복사본이 생겨 원본과 어긋날 수 있음 |
| 비용 | Workers 무료 플랜 (10만 요청/일) | Pages 무료 (정적 요청 무제한) |
| 실패 지점 | Worker 1개 | GitHub 연동 + 빌드 스크립트 + 출력물 |
| Baidu 대응 | canonical/robots/sitemap 을 런타임에 치환 | 빌드 시 생성 |

트래픽이 커져 Workers 무료 한도를 넘길 때만 Pages 로 옮기면 되고, 그때도 이 파일의 경로 매핑 규칙은
그대로 빌드 스크립트로 옮길 수 있습니다.

## 라우팅 규칙 (`worker.js`)

| 요청 | 원본 |
|---|---|
| `/` | `/cn/` (중국어 홈) |
| `/hub/…`, `/tools/…`, `/free/…`, `/assets/…`, `/icons/…`, `/img/…`, 루트 파일 | 같은 경로 |
| 그 밖의 경로(예: `/alipay-wechat-korea-2026/`) | `/cn` + 경로 |
| `/cn/…` | 301 → 접두어 제거 (한 페이지 = 한 URL) |
| `/ja/…`·`/tw/…`·`/es/…`·`/en/…`·`/korea-japan/`·`/hub/nearby/ja|tw|es/`·`/hub/booking/ja|tw|es/` | **301 → 메인 도메인 같은 경로** (2026-12-15). 이 호스트는 중국어판의 정본일 뿐이라 비중국어 에디션을 여기서 200 으로 중계하지 않습니다 |
| `/robots.txt` | Baiduspider·Bytespider·Sogou·360·Yisou + 주요 AI 크롤러(GPTBot·OAI-SearchBot·ChatGPT-User·PerplexityBot/User·ClaudeBot/User/SearchBot·Google-Extended·Applebot-Extended) 허용 + `?lang=`·`?course=`·`?utm_`·`?discount_code=` 는 Disallow(정본은 파라미터 없는 URL) + 이 사이트맵 |
| `/sitemap.xml` | `worker.js` 의 `CN_PAGES`(중국어 14 URL)로 직접 생성. `live` 로 표시된 3건(`/`, `/hub/nearby/cn/` = `spots`, `/alerts/` = `alerts`)의 lastmod 는 요청 시점에 원본에서 읽어 채웁니다 (2026-12-11부터) |
| `/llms.txt` | 원본 `/cn/llms.txt`(중국어 llms 요약). 없으면 메인의 영문 `/llms.txt` 로 폴백 — 404 를 내지 않는다 |

`HEAD` 요청은 `GET` 과 **같은 상태·같은 헤더로 본문 없이** 응답합니다(2026-12-08 `P3-HD1`).
HTMLRewriter 는 본문이 없는 응답을 변환하지 못해 HEAD 가 전 경로 500 이던 것을 `proxy()` 가
HEAD 를 따로 분기해 고쳤습니다. 페이지 본문을 런타임에 다시 쓰므로, 그런 HTML 응답에서는
`content-length`·`content-encoding`·`ETag` 를 싣지 않습니다(원본 값이 GET 본문과 맞지 않으므로).

## 정본(canonical) 방침 — 2026-12-02 확정

**`https://cn.koreatravelbible.com/` 이 중국어 정본입니다.** 메인 `koreatravelbible.com/cn/…` 은
HTTP 200 을 그대로 유지하되, `<link rel="canonical">`·`og:url`·JSON-LD `url` 이 이 도메인을 가리킵니다
(정적 HTML 에 직접 박혀 있어 Worker 가 없어도 유지). Worker 는 응답 시점에 그 값을 자기 호스트로
한 번 더 맞추고, `/cn/…` 링크를 루트 상대화합니다.

| 요청 | 원본 | canonical / hreflang | 비고 |
|---|---|---|---|
| `/` `/incheon-midnight-bus-2026/` 등 중국어 페이지(원본 `/cn/…`) | `/cn/…` | **자기 호스트** · `lang="zh-CN"` · `zh-Hans`=자기 | 이 도메인이 정본 |
| `/hub/nearby/cn/` · `/hub/booking/cn/` | 같은 경로 | 자기 호스트(정적 값 그대로) | 중국어 nearby · 중국어 예약 허브 (2026-12-15 추가) |
| `/hub/nearby/` (영문 페이지) | `/hub/nearby/` | **원본 그대로**(canonical = 메인 영문, `zh-Hans` = `cn…/hub/nearby/cn/`) | 양쪽이 같은 영문 페이지를 정본으로 주장하지 않음. 언어 바의 EN 이 그대로 동작 |
| `/tools/`, `/free/`, `/hub/around/` 등 공용 페이지 | 같은 경로 | **원본 그대로**(canonical = 메인) | `?lang=` 로 언어가 바뀌는 공용 URL — 한 URL 에 정본 하나 |
| `/es/…`, `/tw/…`, `/ja/near/…` 처럼 원본에만 있는 깊은 경로 | **301 → 메인 같은 경로** (2026-12-15) | 원본 값 그대로 | 2026-12-10: 이 호스트는 **중국어판의 정본**일 뿐, 스페인어·일본어·번체중문 페이지의 정본이 아니다. 예전에는 이 경로들이 `candidates[0]`(`/cn/…`, 404) 을 기준으로 판정돼 자기 호스트 canonical·`lang="zh-CN"`·자기 자신을 가리키는 `zh-Hans` 가 붙었고, GSC 가 `중복 페이지, Google에서 사용자와 다른 표준을 선택함` 3건으로 잡았다. 2026-12-15 에는 원본 canonical 만 붙인 중계도 중복으로 남아 301 로 바꿨다 |

`workers.dev` 미리보기 주소로 들어온 응답에는 `X-Robots-Tag: noindex` 가 붙습니다.

## 사이트맵

`/sitemap.xml` 은 원본 사이트맵에서 더 이상 파생하지 않습니다 — 2026-12-02 부터 **메인
`sitemap.xml` 에서 `/cn/` URL 6건을 뺐기** 때문입니다. 정본 목록은 `worker.js` 의 `CN_PAGES`
배열이며(중국어 14 URL, lastmod 포함), 중국어 페이지를 추가하면 그 배열에 한 줄 추가합니다.
`?lang=`·`?course=`·`?utm_`·`?discount_code=` 는 표시만 바꾸는 같은 페이지라 robots 에서
Disallow 하고, canonical 은 언제나 파라미터 없는 URL 을 가리킵니다(2026-12-08).

### 매일 바뀌는 lastmod 는 워커를 다시 배포하지 않습니다 (2026-12-11)

매일 06:30 의 109곳 검증 패스를 거치면 `cn/` 홈·`/hub/nearby/cn/` 의 "확인일" 문장이 오늘
날짜로 바뀝니다. 예전에는 그 날짜가 `CN_PAGES` 의 리터럴이라 `sync_hub_spots.py` 가 매일
`worker.js` 를 고쳤고, **워커를 배포하기 전까지 cn 사이트맵은 전날 날짜**로 남았습니다.

이제 그 항목들은 `live` 로 표시되어 있고, `/sitemap.xml` 요청이 들어올 때 워커가 원본에서 날짜를 읽어
lastmod 에 넣습니다. 두 가지 소스를 씁니다.

- **`live: 'spots'`** (`/`, `/hub/nearby/cn/`) — `https://koreatravelbible.com/hub/data/spots.json` 의
  `meta.verifiedDate`. 검증 패스가 `git push` 로 매일 올리는 값입니다.
- **`live: 'alerts'`** (`/alerts/`) — 메인 `sitemap.xml` 의 `/en/alerts/` `<lastmod>`.
  `build_alerts_pages.py` 가 알림 페이지와 메인 사이트맵에 같은 `STAMP_DATE` 를 쓰므로, 이 값이
  곧 그 페이지를 다시 쓴 날입니다. 조용한 날에는 페이지가 안 바뀌므로 109곳 검증일을 쓰지 않습니다.
- **캐시**: isolate 메모 10분 + 서브리퀘스트 `cf.cacheTtl 600`, 사이트맵 응답 자체는 `max-age=1800`.
  응답 헤더 `x-ktb-cn-sitemap: spots=2026-12-11 alerts=2026-12-11` 로 어느 값이 쓰였는지 보이고,
  읽지 못한 쪽은 `fallback` 으로 표시됩니다.
- **폴백**: fetch 실패·타임아웃(1.6초)·500·형식 오류면 `CN_PAGES` 의 리터럴을 그대로 씁니다.
  항상 둘 중 **더 새로운** 날짜를 쓰므로 캐시된 옛 사본이 날짜를 뒤로 돌리지 못하고,
  한국 시간 기준 내일보다 미래인 값은 깨진 사본으로 보고 버립니다.
- **그 밖의 항목**(`/incheon-midnight-bus-2026/`, `/airport-transfer/` 등)의 lastmod 는 페이지가 실제로
  바뀐 날짜라 그대로 리터럴입니다. 그런 페이지를 고칠 때만 배포하면 됩니다.
- `sync_hub_spots.py` 는 `live` 항목을 건드리지 않고, 그 표시가 사라지면 배포 전에
  SystemExit 으로 멈춰 날짜가 조용히 고정되는 일을 막습니다.

`?lang=`·`?course=`·`?utm_`·`?discount_code=` 는 표시만 바꾸는 같은 페이지라 robots 에서
Disallow 하고, canonical 은 언제나 파라미터 없는 URL 을 가리킵니다(2026-12-08).

역시 2026-12-09 부터 `/llms.txt` 는 이 호스트에서 **중국어 요약(`/cn/llms.txt`)** 을 돌려줍니다
(DeepSeek·더우바오·Kimi 같은 중국 AI 와 바이두가 읽는 요약). 영문 정본은 메인의
`https://koreatravelbible.com/llms.txt` 이고, 전문 목록은 `https://koreatravelbible.com/llms-full.txt` 입니다.
`/cn/llms.txt` 는 이 저장소의 파일이라 `git push` 만으로 최신이 되고, 워커는 어느 파일을 줄지만 고릅니다.

## 최근 배포
- **2026-12-15 (2차)** — 비중국어 에디션 301. `/ja/…`·`/tw/…`·`/es/…`·`/en/…` 정본과
  `/korea-japan/`, `/hub/nearby/{ja,tw,es}/`, `/hub/booking/{ja,tw,es}/` 를 메인 도메인 같은
  경로로 **301** 합니다. GSC 2026-12-11 보고서의 `중복 페이지, Google에서 사용자와 다른 표준을
  선택함` 7건(cn `/korea-japan/`, `/ja/incheon-midnight-transport-2026/`,
  `/ja/tax-refund-korea-2026/`, `/tw/tax-refund-emart-oliveyoung-2026/`,
  `/tw/korea-mobile-payment-2026/`, `/tw/twqr-linepay-korea-2026/`, `/es/ruta-army/`)을
  중계(200 + 원본 canonical) 대신 한 홉 301 로 정리한 것입니다. 중국어 경로(`/`, `/alerts/`,
  `/arrival/`, CN 기사, `/hub/nearby/cn/`, `/hub/booking/cn/`)와 공용 경로(`/hub/…`·`/tools/…`·
  `/free/…`)는 그대로입니다.
- **2026-12-15** — 예약 허브의 중국어판 `/hub/booking/cn/` 을 `CN_PAGES` 에 넣고 정본 규칙
  (`HeadRewriter.isCn`)에 `/hub/booking/cn/` 을 더했습니다. 배포 후 확인: cn 사이트맵 14 URL
  (`/hub/booking/cn/` 포함, 5개 언어 상호 hreflang), 그 페이지 `lang="zh-CN"`·canonical 자기
  호스트, 공용 `/hub/nearby/`·`/es/` 는 canonical 그대로(메인), `/cn/…` 은 계속 301.

## 배포

Cloudflare 대시보드 → Workers & Pages → `ktb-cn` → Edit code 에 이 파일을 붙여넣고 Deploy 하거나,
계정 API 토큰(Workers Scripts: Edit)으로 한 번에 올립니다. **매일의 검증 날짜는 배포 없이 반영되므로**,
배포는 라우팅·`CN_PAGES` 목록·정본 규칙처럼 코드 구조가 바뀔 때만 하면 됩니다.

```bash
curl -X PUT "https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT_ID/workers/scripts/ktb-cn" \
  -H "Authorization: Bearer $CF_API_TOKEN" \
  -F 'metadata={"main_module":"worker.js","compatibility_date":"2024-01-01"};type=application/json' \
  -F 'worker.js=@_cn-worker/worker.js;filename=worker.js;type=application/javascript+module'
```

배포 후 확인(모두 200, `/cn/…` 은 301):

```bash
for u in / /robots.txt /sitemap.xml /llms.txt /hub/nearby/cn/ /hub/booking/cn/ /airport-transfer/ \
         /alipay-wechat-korea-2026/ /Korea-Travel-Bible-CN-1pager-2026-11.pdf; do
  curl -s -o /dev/null -w "%{http_code} $u\n" "https://cn.koreatravelbible.com$u"
done
```

## 설정값

- Worker 이름: `ktb-cn` · 계정: `Zioion8@gmail.com's Account` (`a60010cbbd9ad1cfea53144342bcb3a7`)
- 커스텀 도메인: `cn.koreatravelbible.com` (Workers → Domains, DNS 레코드는 Cloudflare 가 자동 생성)
- 플랜: Free (요청 10만/일, CPU 10ms/요청) — 유료 기능·KV·D1 미사용
