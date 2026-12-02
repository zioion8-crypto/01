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
| `/robots.txt` | Baiduspider·Bytespider·Sogou·360 허용 + 이 사이트맵 |
| `/sitemap.xml` | 원본 사이트맵에서 `<loc>` 이 `/cn/` 인 항목만, 호스트를 cn 으로 치환 |

HTML 은 응답 시점에 `<html lang="zh-CN">`, 자기참조 `canonical`·`og:url`, `hreflang="zh-Hans"`,
`/cn/…` 링크의 루트 상대화를 적용합니다. 원본 페이지는 손대지 않으므로
`https://koreatravelbible.com/cn/` 은 지금과 똑같이 200 으로 남습니다.
`workers.dev` 미리보기 주소로 들어온 응답에는 `X-Robots-Tag: noindex` 가 붙습니다.

## 배포

Cloudflare 대시보드 → Workers & Pages → `ktb-cn` → Edit code 에 이 파일을 붙여넣고 Deploy 하거나,
계정 API 토큰(Workers Scripts: Edit)으로 한 번에 올립니다.

```bash
curl -X PUT "https://api.cloudflare.com/client/v4/accounts/$CF_ACCOUNT_ID/workers/scripts/ktb-cn" \
  -H "Authorization: Bearer $CF_API_TOKEN" \
  -F 'metadata={"main_module":"worker.js"};type=application/json' \
  -F 'worker.js=@_cn-worker/worker.js;filename=worker.js;type=application/javascript+module'
```

배포 후 확인(모두 200, `/cn/…` 은 301):

```bash
for u in / /robots.txt /sitemap.xml /hub/nearby/cn/ /tools/order-card/?lang=cn \
         /alipay-wechat-korea-2026/ /Korea-Travel-Bible-CN-1pager-2026-11.pdf; do
  curl -s -o /dev/null -w "%{http_code} $u\n" "https://cn.koreatravelbible.com$u"
done
```

## 설정값

- Worker 이름: `ktb-cn` · 계정: `Zioion8@gmail.com's Account` (`a60010cbbd9ad1cfea53144342bcb3a7`)
- 커스텀 도메인: `cn.koreatravelbible.com` (Workers → Domains, DNS 레코드는 Cloudflare 가 자동 생성)
- 플랜: Free (요청 10만/일, CPU 10ms/요청) — 유료 기능·KV·D1 미사용
