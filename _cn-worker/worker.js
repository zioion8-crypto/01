/**
 * cn.koreatravelbible.com — Simplified-Chinese-only edge mirror
 *
 * Serves the existing https://koreatravelbible.com/cn/ content at the root of
 * the cn subdomain for Baidu indexing, without touching the main site.
 *
 * - "/"                 -> origin /cn/  (the Simplified Chinese home)
 * - "/hub/...", "/tools/...", "/free/...", "/assets/...", etc. -> origin same path
 * - anything else       -> origin /cn/<path>  (deep Chinese pages, the CN PDF)
 * - /cn/* on this host   -> 301 to the same path without /cn (one URL per page)
 * - HTML on a /cn/ page -> <html lang="zh-CN">, self-referencing canonical/og:url
 *                         (this host is the canonical home of the Chinese edition),
 *                         zh-Hans hreflang -> this host, "/cn/..." links made
 *                         root-relative, relative links on the root page resolved
 *                         against /cn/
 * - HTML on a shared page (/tools/, /free/, /hub/nearby/...) -> head left as the
 *                         origin has it: canonical and alternates still point at
 *                         koreatravelbible.com, so the two hosts never claim the
 *                         same non-Chinese page
 * - HTML on a path that exists only on the origin (/es/…, /tw/…, /ja/near/…) ->
 *                         301 to that same path on koreatravelbible.com
 *                         (2026-12-15). Before that the page was proxied with the
 *                         origin's own canonical, which Google still listed as a
 *                         duplicate of the main domain (중복 페이지, Google에서 사용자와
 *                         다른 표준을 선택함, 7 URLs in the 2026-12-11 report);
 *                         this host is the canonical home of the Chinese edition
 *                         only, never of English, Japanese, Spanish or Traditional
 *                         Chinese content (2026-12-10).
 * - /robots.txt        -> Chinese/Baidu-friendly robots
 * - /llms.txt          -> the Simplified Chinese llms summary (origin /cn/llms.txt),
 *                         falling back to the main site's /llms.txt if it is missing
 * - /sitemap.xml       -> CN_PAGES below (the canonical list for this edition);
 *                         the entries marked `live` take their lastmod at request
 *                         time (the spot pass's verifiedDate, or the alert page's
 *                         own rewrite date), so neither needs a Worker deploy
 *
 * The origin is the live main site, so every `git push` shows up here with no
 * build or deploy step. Free plan only (no paid features, no KV/D1).
 *
 * Source of truth for the Cloudflare Worker "ktb-cn" (account Zioion8@gmail.com,
 * zone koreatravelbible.com, custom domain cn.koreatravelbible.com).
 * Deploy after editing (see _cn-worker/README.md); nothing here is served by
 * GitHub Pages — this folder starts with "_" so Pages skips it.
 */

const ORIGIN = 'https://koreatravelbible.com';
const SITE = 'https://cn.koreatravelbible.com';

const ROOT_DIRS = ['/hub/', '/tools/', '/free/', '/assets/', '/icons/', '/img/'];
const ROOT_FILES = new Set([
  '/favicon.ico', '/manifest.json', '/sw.js', '/ads.txt', '/llms.txt', '/index.html',
  '/privacy.html', '/about.html', '/contact.html', '/terms.html',
  '/googlec7c51f87847ef511.html', '/naverc8c1fc36b23c8080ca20fee0a0c26d1a.html',
  '/a4f3eb934b7145b34a871b73105bc968.txt',
]);

const ROBOTS = `# cn.koreatravelbible.com — 韩国自由行攻略（简体中文）
# Korea Travel Bible, Simplified Chinese edition. No accounts, no personal data.
#
# ?lang= / ?course= / ?utm_… / ?discount_code= 只改变页面的显示方式，同一页面的
# 规范地址不带参数（<link rel="canonical"> 已指向无参数地址），因此请只抓取规范地址。
# Every agent below shares one group, so all of them read the rules the same way.

User-agent: *
Allow: /
Disallow: /*?lang=
Disallow: /*?course=
Disallow: /*?utm_
Disallow: /*?discount_code=

# 百度 / 中国搜索引擎与 AI 爬虫
# 下列代理与 " * " 同一组规则；名单只是让各家自己的审计看到自己被允许，
# 没列出来的代理读 " * " 也照样允许。机器可读摘要见 /llms.txt（2026-12-09 起为简体中文版）。
User-agent: Baiduspider
User-agent: Baiduspider-image
User-agent: Bytespider
User-agent: Sogou web spider
User-agent: 360Spider
User-agent: YisouSpider
User-agent: GPTBot
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: PerplexityBot
User-agent: Perplexity-User
User-agent: ClaudeBot
User-agent: Claude-User
User-agent: Claude-SearchBot
User-agent: Claude-Web
User-agent: Google-Extended
User-agent: Applebot-Extended
User-agent: Bingbot
Allow: /
Disallow: /*?lang=
Disallow: /*?course=
Disallow: /*?utm_
Disallow: /*?discount_code=

Sitemap: ${SITE}/sitemap.xml
Sitemap: ${SITE}/sitemap-pseo.xml
`;

/*
 * Paths that never belong to this host (2026-12-15).
 *
 * This host is the canonical home of the Simplified Chinese edition and nothing
 * else. A non-Chinese language edition has its own address on the main domain, so
 * proxying it here made a copy whose canonical pointed at koreatravelbible.com:
 * correct for the head, but Google still counted the copy as a duplicate and chose
 * the main domain itself — GSC's "중복 페이지, Google에서 사용자와 다른 표준을 선택함"
 * listed 7 such URLs on 2026-12-11 (cn /ja/…, /tw/…, /es/… and /korea-japan/).
 * A 301 says the same thing in one hop and takes the URL out of this host's
 * coverage instead of leaving a permanently-duplicate page behind.
 *
 * Only trees that exist on the origin are listed: a 301 into a 404 would be worse
 * than the duplicate it replaced.
 */
const NON_CN_PREFIXES = [
  '/ja/', '/tw/', '/es/', '/en/', '/korea-japan/',
  '/hub/nearby/ja/', '/hub/nearby/tw/', '/hub/nearby/es/',
  '/hub/booking/ja/', '/hub/booking/tw/', '/hub/booking/es/',
  '/hub/shop/ja/', '/hub/shop/tw/', '/hub/shop/es/',
];
const NON_CN_EXACT = new Set(['/ja', '/tw', '/es', '/en', '/korea-japan', '/korea-japan/index.html']);

/*
 * 2027-01-02 (GEO-First P0 #2): the four tools whose zh-Hans edition is a static
 * page at the ROOT of this host (/airport-transfer/, /night-arrival/,
 * /locker-fit/, /booking-app-check/, canonical on this host) have no Chinese
 * edition under /tools/<slug>/ — that path used to fall through to the shared
 * ENGLISH page at origin /tools/<slug>/ (canonical on koreatravelbible.com,
 * index,follow), which the GEO audit listed as four orphan duplicates on the CN
 * host.  One URL, one canonical: 301 straight to the zh-Hans page.  The origin
 * /cn/tools/<slug>/ stubs (noindex + meta refresh to the same URL) still serve
 * the koreatravelbible.com/cn/ mirror; this host never reaches them.
 */
const CN_ROOT_TOOL_PATHS = new Set([
  '/tools/airport-transfer', '/tools/night-arrival', '/tools/locker-fit', '/tools/booking-app-check',
]);

function isNonChinesePath(p) {
  return NON_CN_EXACT.has(p) || NON_CN_PREFIXES.some((d) => p.startsWith(d));
}

function isRootPath(p) {
  if (ROOT_FILES.has(p)) return true;
  return ROOT_DIRS.some((d) => p.startsWith(d));
}

function originCandidates(p) {
  // tool slugs whose zh-Hans edition is a static page at origin /cn/tools/<slug>/
  const CN_TOOL_PATHS = new Set(['/tools/arrival-checklist/', '/tools/day-route/', '/tools/order-card/',
                                 '/tools/seoul-transit-map/', '/tools/subway-cost-calc/']);
  if (p === '/' || p === '/index.html') return ['/cn/'];
  // 818: the G2N Transfer Chinese edition is a static page of its own at
  // origin /cn/tools/map-bridge/ (script-free), so this host must serve it
  // instead of the shared English /tools/map-bridge/.
  if (p === '/tools/map-bridge/' || p === '/tools/map-bridge') return ['/cn/tools/map-bridge/'];
  // 1310 (2026-12-30 evening): /tools/ktx-open/ is a static Simplified Chinese
  // page of its own at origin /cn/tools/ktx-open/ — its <title>, description, h1
  // and whole body are zh-CN in the served HTML. Serving the shared English file
  // here left the page with an English title/h1/body (only <html lang> was
  // rewritten), which is what the 18:00 QA caught (P2-CN-TOOLS-EN-TITLE).
  if (p === '/tools/ktx-open/' || p === '/tools/ktx-open' || p === '/tools/ktx-open/index.html') return ['/cn/tools/ktx-open/'];
  // 2026-12-31 (트랙1 · P2-CN-TOOLS-EN-TITLE): the five remaining zh-Hans tool
  // editions are now static Simplified Chinese pages at origin /cn/tools/<slug>/
  // (scripts/build_tool_lang_pages.py --only-cn; title·h1·og:title in zh-CN).
  // Serving the shared English /tools/<slug>/ file here left the page with an
  // English title/h1/og:title (only <html lang> was rewritten) — the 18:00 QA.
  if (CN_TOOL_PATHS.has(p.replace(/\/index\.html$/, '').replace(/\/$/, '') + '/')) {
    return ['/cn' + p.replace(/\/index\.html$/, '').replace(/\/$/, '') + '/'];
  }
  // 2026-12-31 (지하 CN 색인 점검 P0): /tools/ on this host is the static Simplified
  // Chinese tools hub at origin /cn/tools/ (self-canonical on cn.), not the shared
  // English page whose canonical pointed at koreatravelbible.com/tools/.
  if (p === '/tools/' || p === '/tools' || p === '/tools/index.html') return ['/cn/tools/', '/tools/'];
  // 819: root /cheat-sheet/ is English now; Chinese cheat sheet lives at /cn/cheat-sheet/.
  if (p === '/cheat-sheet/' || p === '/cheat-sheet') return ['/cn/cheat-sheet/'];
  if (isRootPath(p)) return [p, '/cn' + p];
  return ['/cn' + p, p];
}

function canonFor(p) {
  let s = p === '/index.html' ? '/' : p;
  if (s === '/cn' || s === '/cn/') s = '/';
  else if (s.startsWith('/cn/')) s = s.slice(3);
  return SITE + s;
}

// Rewrite one href/src value for this host; null means "leave it alone".
function rewriteRef(value, originPath, isRootPage) {
  if (!value) return null;
  const t = value.trim();
  if (!t || t[0] === '#' || t.startsWith('//')) return null;
  if (/^(mailto:|tel:|data:|javascript:|sms:)/i.test(t)) return null;

  if (/^[a-z][a-z0-9+.-]*:/i.test(t)) {
    // absolute URL: only the main site's /cn/ tree comes home to this host
    const cnBase = ORIGIN + '/cn/';
    if (t.startsWith(cnBase)) return '/' + t.slice(cnBase.length);
    return null;
  }

  if (t[0] === '/') {
    return t.startsWith('/cn/') ? t.slice(3) || '/' : null;
  }

  // relative: only the root page is served away from its origin path (/cn/)
  if (!isRootPage) return null;
  try {
    const abs = new URL(t, ORIGIN + originPath);
    const out = (abs.pathname.startsWith('/cn/') ? abs.pathname.slice(3) : abs.pathname) + abs.search + abs.hash;
    return out;
  } catch (e) {
    return null;
  }
}

/*
 * One URL, one canonical.
 *
 * Since 2026-12-02 this host is the canonical home of the Simplified Chinese
 * edition (chairman's call), while https://koreatravelbible.com/cn/... stays
 * 200 as the mirror. So only the pages that ARE the Chinese edition claim this
 * host as canonical:
 *
 *   origin /cn/...            -> Chinese page  -> canonical = this host, lang zh-CN,
 *                                                 hreflang zh-Hans = this host
 *   origin /hub/nearby/cn/,
 *   origin /hub/booking/cn/   -> the Chinese editions of the shared hub screens, which
 *                               have one address per language -> same rule as /cn/
 *   origin /hub/nearby/...    -> shared app page (EN/JA/TW/ES) -> its own canonical
 *                               (the main site) is left untouched, and its zh-Hans
 *                               alternate already points at cn.../hub/nearby/cn/
 *                               in the origin HTML.
 *   origin /tools/, /free/... -> shared, language-switched by ?lang= -> left untouched.
 *
 * Leaving the shared pages alone is what keeps the two hosts from both claiming
 * the same non-Chinese page, and it keeps the language bar working on this host
 * (a CN visitor pressing EN still lands on the English nearby page).
 */
class HeadRewriter {
  constructor(originPath, isRootPage) {
    this.originPath = originPath;
    this.isRootPage = isRootPage;
    this.isCn = /^\/cn(\/|$)/.test(originPath) || /^\/hub\/(?:nearby|booking|shop)\/cn(\/|$)/.test(originPath)
      || /^\/tools\/(?:arrival-checklist|day-route|ktx-open|order-card|seoul-transit-map|subway-cost-calc)\/$/.test(originPath); // 769: zh-Hans tool editions live at cn/tools/<slug>/ (ktx-open added 1300, 2026-12-30)
    this.canon = canonFor(originPath);
  }
  element(el) {
    const name = el.tagName;
    if (name === 'html') {
      if (this.isCn) el.setAttribute('lang', 'zh-CN');
      return;
    }
    if (name === 'link') {
      const rel = (el.getAttribute('rel') || '').toLowerCase();
      if (rel === 'canonical') {
        if (this.isCn) el.setAttribute('href', this.canon);
        return;
      }
      if (rel === 'alternate') {
        const hl = (el.getAttribute('hreflang') || '').toLowerCase();
        if (this.isCn && hl === 'zh-hans') el.setAttribute('href', this.canon);
      }
    }
    if (name === 'meta') {
      const prop = (el.getAttribute('property') || '').toLowerCase();
      if (prop === 'og:url') {
        if (this.isCn) el.setAttribute('content', this.canon);
        return;
      }
    }
    for (const attr of ['href', 'src']) {
      const v = el.getAttribute(attr);
      if (v === null || v === undefined) continue;
      const next = rewriteRef(v, this.originPath, this.isRootPage);
      if (next !== null) el.setAttribute(attr, next);
    }
  }
}

async function fetchOrigin(path, request) {
  const url = ORIGIN + path;
  const init = {
    method: request.method,
    headers: {
      'user-agent': (request.headers.get('user-agent') || 'Mozilla/5.0') + ' KTB-cn/1.0', /* 836: redirect rule exempts this marker so origin /cn/ fetch does not loop */
      'accept-language': 'zh-CN,zh;q=0.9',
    },
    redirect: 'follow',
    cf: { cacheTtl: 300 },
  };
  const res = await fetch(url, init);
  return res;
}

/*
 * /llms.txt — the Simplified Chinese llms summary (2026-12-09).
 *
 * The file itself lives in the repository as /cn/llms.txt, next to the pages it
 * describes, so keeping it current is an ordinary `git push` and no worker edit.
 * This route only decides which file this host answers with: since 2026-12-09 the
 * Chinese host answers with the Chinese summary, and the main domain keeps the
 * English /llms.txt for itself. If /cn/llms.txt is ever missing, the main site's
 * file is proxied instead of returning 404 — an assistant asking for /llms.txt
 * should always get one.
 */
async function cnLlms(request) {
  const res = await fetchOrigin('/cn/llms.txt', request);
  if (res.status === 404) return proxy(request, new URL(SITE + '/llms.txt'));
  const headers = new Headers({
    'content-type': 'text/plain; charset=utf-8',
    'cache-control': 'public, max-age=1800',
    'x-ktb-cn': 'llms',
  });
  if (request.method === 'HEAD') return new Response(null, { status: 200, headers });
  return new Response(await res.text(), { status: 200, headers });
}

async function proxy(request, url) {
  const p = url.pathname;
  const isHead = request.method === 'HEAD';
  const candidates = originCandidates(p);
  let res = null;
  /*
   * The path that actually answered is what the head rewrite must judge.
   *
   * originCandidates() tries '/cn/<path>' first and falls back to the plain
   * path when that 404s, so a deep non-Chinese page (e.g. /es/ruta-army/,
   * /tw/…, /ja/near/…) is served here as the origin page it is, not as a
   * Chinese edition. Passing candidates[0] made HeadRewriter treat every
   * fallback page as 'the Chinese edition' and stamp it with this host's
   * canonical, lang="zh-CN" and a self-referential zh-Hans alternate — which
   * is exactly what Google reported on 2026-12-10 (중복 페이지, Google에서
   * 사용자와 다른 표준을 선택함) for cn.koreatravelbible.com/es/ruta-army/,
   * /tw/korea-mobile-payment-2026/ and /tw/twqr-linepay-korea-2026/.
   * With the served path, only a genuine /cn/ page claims this host.
   *
   * 2026-12-15: a non-Chinese edition is no longer proxied at all —
   * fetch() answers it with a 301 to the main domain before reaching here
   * (isNonChinesePath), so this fallback now only serves a shared path
   * (/hub/…, /tools/…) whose language is chosen by ?lang=.
   */
  let servedPath = candidates[0];
  for (const c of candidates) {
    res = await fetchOrigin(c, request);
    if (res.status !== 404) {
      servedPath = c;
      break;
    }
  }
  if (!res) return new Response('Bad gateway', { status: 502 });

  const type = (res.headers.get('content-type') || '').toLowerCase();
  const isHtml = res.status === 200 && type.includes('text/html');

  /*
   * HEAD gets the origin's status and headers, and never a body.
   *
   * HTMLRewriter.transform() needs a body to work on, and a HEAD response has
   * none, so the rewriter threw on every HEAD and the whole domain answered 500
   * to a HEAD-only client (crawler, uptime check, link checker) while GET stayed
   * 200 (2026-12-08, P3-HD1). The body of an HTML page is rewritten, so its
   * content-length, content-encoding and ETag no longer describe what GET sends
   * — those three are dropped rather than advertised wrong. Everything else
   * (content-type, cache headers, redirects, 404s) is exactly the origin's.
   */
  if (isHead) {
    const headers = new Headers(res.headers);
    headers.set('x-ktb-cn', 'proxy');
    if (url.hostname !== 'cn.koreatravelbible.com') headers.set('x-robots-tag', 'noindex');
    if (isHtml) {
      for (const h of ['content-length', 'content-encoding', 'etag']) headers.delete(h);
    }
    return new Response(null, { status: res.status, headers });
  }

  if (isHtml) {
    const isRootPage = p === '/' || p === '/index.html';
    const rewriter = new HTMLRewriter().on('*', new HeadRewriter(servedPath, isRootPage));
    const out = rewriter.transform(res);
    out.headers.set('x-ktb-cn', 'proxy');
    if (url.hostname !== 'cn.koreatravelbible.com') out.headers.set('x-robots-tag', 'noindex');
    return out;
  }
  return res;
}

/*
 * The Chinese sitemap is the canonical one for this edition, so it cannot be
 * derived from the main sitemap any more: since 2026-12-02 the main
 * koreatravelbible.com/sitemap.xml no longer carries the duplicated /cn/ URLs
 * (their <link rel="canonical"> points here instead). This list is the source.
 * Add a line when a Chinese page is added, and bump its lastmod when the page
 * changes — the main sitemap keeps the other languages.
 *
 * `live: 'spots'` marks a page whose lastmod is the day the 109-spot pass checked
 * it, and `live: 'alerts'` the alert page, whose lastmod is the day it was
 * rewritten (see liveDates below). Their literal lastmod is only the fallback
 * used when that fetch fails, so a morning's pass — or an alert rewrite — no
 * longer needs a Worker deploy. Every other entry keeps a literal date because
 * that date is the day the page itself changed.
 */
const CN_PAGES = [
  /* 2026-12-04: AdSense dropped from /cn/, GA4 deferred past load, and every Chinese
     page now links the other Chinese pages, the free tools and the hub map.
     2026-12-08: every title cut to 70 bytes or less for the Bing site scan, so all
     seven pages changed that day and carry that lastmod.
     2026-12-13: the AdSense script and meta tag left the whole site and a script-free
     24h-pass banner (/assets/ktb-house-banner.css) went in above the footer, so the
     five Simplified Chinese pages that carry it move to that date. Takes effect on
     the next Worker deploy; the pages themselves are live already. */
  { path: '/', lastmod: '2026-12-13', live: 'spots', priority: '0.9', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/incheon-midnight-bus-2026/', lastmod: '2026-12-23', priority: '0.85' },
  { path: '/alipay-wechat-korea-2026/', lastmod: '2026-12-23', priority: '0.85' },
  { path: '/ktx-korail-booking-2026/', lastmod: '2026-12-23', priority: '0.85' },
  { path: '/seoul-tax-refund-myeongdong-seongsu-2026/', lastmod: '2026-12-23', priority: '0.85' },
  { path: '/seoul-3d2n-first-timer/', lastmod: '2026-12-26', priority: '0.85' },
  { path: '/seoul-5d4n-family-kids/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-4d3n-food-map/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-seongsu-1day-guide/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-solo-travel-3days/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/busan-3d2n-coastal-guide/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-cherry-blossom-april/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-autumn-foliage-november/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-where-to-stay-5areas/', lastmod: '2026-12-27', priority: '0.85' },
  { path: '/seoul-winter-january/', lastmod: '2026-12-26', priority: '0.85' },
  { path: '/hub/nearby/cn/', lastmod: '2026-12-11', live: 'spots', priority: '0.9', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2027-01-01 (지뮤 숙소거점 서울 5 패치팩 v2): the new stay-hub area page /near/seoul/samseong-coex/ (5 languages, zh-Hans canonical on this host). Needs a Worker deploy before it shows in this host's sitemap. */
  { path: '/near/seoul/samseong-coex/', lastmod: '2027-01-01', priority: '0.8', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/arrival/', lastmod: '2026-12-20', priority: '0.9', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/checklist/', lastmod: '2026-12-12', priority: '0.8', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] }, /* 2098 lead magnet; needs Worker redeploy */
  /* 2026-12-09: the issue-timeline alert page (/cn/alerts/, the KORAIL strike notice
     for 10 December). A crisis page: no affiliate link, and the Chinese edition carries
     no script at all, so it needs nothing of the worker beyond this entry.
     2026-12-10: the strike was called off and the page was rewritten at 04:10 KST, so
     its lastmod moves with the body.
     2026-12-11: the page was rewritten again — 10 December ran normally and the issue
     is closed except for the members' vote — so the lastmod moves with it once more.
     From 2026-12-11 the entry is `live: 'alerts'`: its lastmod is the date the page
     was rewritten, read from the main sitemap's /en/alerts/ entry (both come from
     build_alerts_pages.py's one stamp), so an alert rewrite needs no deploy either.
     It is not tied to the daily spot pass — on a quiet day the page does not change
     and its lastmod must not claim it did. */
  /* 2026-12-31 (1337 · 1336): the public verified change log (/cn/changelog/ on the origin, canonical on this host like /alerts/). */
  { path: '/changelog/', lastmod: '2027-01-02', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/alerts/', lastmod: '2026-12-11', live: 'alerts', priority: '0.95', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2026-12-31: /help/ — night pharmacies, foreign-language clinics, 112/119 (origin /cn/help/, script-free, 5 languages). */
  { path: '/help/', lastmod: '2026-12-31', priority: '0.9', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2027-01-01 (Creatrip teardown pilot): neutral pharmacy guide, script-free Simplified Chinese. */
  { path: '/guide/pharmacy/', lastmod: '2027-01-01', priority: '0.85' },
  /* 2026-12-09: the airport-to-hotel fare table (A-plan #1), static and script-free.
     Its Simplified Chinese edition is the canonical one for zh-Hans, so it belongs
     in this list; the English page it mirrors is on the main domain. */
  { path: '/airport-transfer/', lastmod: '2027-01-02', priority: '0.85' } /* 2027-01-02: FAQ + JSON-LD (P0 #2) */,
  /* 2026-12-09: the after-last-train page (A-plan Top 1), static and script-free.
     Its Simplified Chinese edition is the canonical zh-Hans page; the interactive
     five-language tool it mirrors is /tools/night-arrival/ on the main domain. */
  { path: '/night-arrival/', lastmod: '2027-01-02', priority: '0.9' } /* 2027-01-02: FAQ JSON-LD (P0 #2) */,
  /* 2026-12-09: the suitcase-to-locker size page (A-plan Top 2), static and
     script-free. Its Simplified Chinese edition is the canonical zh-Hans page;
     the interactive five-language tool is /tools/locker-fit/ on the main domain. */
  { path: '/locker-fit/', lastmod: '2027-01-02', priority: '0.9' }, /* fares checked 2026-12-27; FAQ JSON-LD 2027-01-02 */
  /* 2026-12-09: the restaurant booking-app page (A-plan Top 3), static and
     script-free in its Chinese edition. Which app books a Korean table without
     a Korean phone number; the interactive five-language checker is
     /tools/booking-app-check/ on the main domain. */
  { path: '/booking-app-check/', lastmod: '2027-01-02', priority: '0.9' } /* 2027-01-02: FAQ JSON-LD (P0 #2) */,
  /* 2026-12-15: the booking hub's Simplified Chinese edition (Red Team P0-2). It is
     a static page of its own — /hub/booking/cn/ on the origin, written by
     scripts/build_booking.py — and this host is its canonical home, like
     /hub/nearby/cn/. The four other language editions (/hub/booking/ja/·tw/·es/ and
     the English /hub/booking/) are listed in the main sitemap; this entry names all
     five as alternates so a Chinese search engine sees the cluster. */
  { path: '/hub/booking/cn/', lastmod: '2026-12-23', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2026-12-23 (784 · 785): the Shop Korea page's Simplified Chinese edition
     (/hub/shop/cn/ on the origin, written by scripts/build_shop.py). This host is
     its canonical home, like /hub/nearby/cn/ and /hub/booking/cn/; the other four
     editions are in the main sitemap and named here as alternates. Needs a Worker
     deploy (wrangler) to appear in this host's sitemap. */
  { path: '/hub/shop/cn/', lastmod: '2026-12-23', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2026-12-25 (818): G2N Transfer static Chinese edition. */
  { path: '/tools/map-bridge/', lastmod: '2026-12-25', priority: '0.9', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/cheat-sheet/', lastmod: '2026-12-25', priority: '0.85', langs: ['en', 'zh-Hans', 'es'] },
  /* 2026-12-19: /open-today/ five-language table (757); zh-Hans canonical is this host.
     2026-12-22 (P3-OPEN-TODAY-LASTMOD): the table is rebuilt every morning from the
     spot-status pass, so its lastmod follows the spot pass like / and /hub/nearby/cn/
     (live: 'spots') instead of staying on the literal date it was first written. */
  { path: '/open-today/', lastmod: '2026-12-22', live: 'spots', priority: '0.9', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2026-12-31 (지하 CN 색인 P0): the Simplified Chinese tools hub at /tools/ is now a
     static zh-CN page of its own (origin /cn/tools/, self-canonical on this host). */
  { path: '/tools/', lastmod: '2026-12-31', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'es', 'zh-Hans'] },
  /* 2026-12-21 (769): zh-Hans tool editions at /tools/<slug>/ on this host.
     2026-12-31 (트랙1 · P2-CN-TOOLS-EN-TITLE): all five are static zh-CN pages at
     origin /cn/tools/<slug>/ now (title·h1·og:title Chinese), so their lastmod moves. */
  { path: '/tools/arrival-checklist/', lastmod: '2027-01-02', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/tools/day-route/', lastmod: '2027-01-02', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/tools/order-card/', lastmod: '2027-01-02', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/tools/seoul-transit-map/', lastmod: '2026-12-31', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  { path: '/tools/subway-cost-calc/', lastmod: '2026-12-31', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2026-12-30 (1300, KTX booking-open calculator pilot): EN·TW·CN only — no ja/es editions. */
  { path: '/tools/ktx-open/', lastmod: '2026-12-30', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans'] },
  /* 2026-12-26 (828 P1-B): beyond-seoul 17 provinces hub, zh-Hans canonical here. */
  { path: '/beyond-seoul/', lastmod: '2026-12-26', priority: '0.85', langs: ['en', 'ja', 'zh-Hant', 'zh-Hans', 'es'] },
  /* 2026-12-29 (1262, Jiha regional-gate pilot): Gimhae airport first-30-min
     page, zh-Hans edition. Source file cn/arrive/gimhae/index.html; the TW twin
     /tw/arrive/gimhae/ is in the main sitemap.xml. Needs a Worker deploy. */
  { path: '/arrive/gimhae/', lastmod: '2026-12-30', priority: '0.85', langs: ['ja', 'zh-Hant', 'zh-Hans'] },
  /* 2026-12-29 (1265, regional-gate expansion): Jeju/CJU, Cheongju/CJJ, Daegu/TAE
     first-30-min pages, zh-Hans editions (source cn/arrive/<slug>/index.html; the
     TW twins live in the main sitemap.xml). Needs a Worker deploy. */
  { path: '/arrive/jeju/', lastmod: '2026-12-30', priority: '0.85', langs: ['ja', 'zh-Hant', 'zh-Hans'] },
  { path: '/arrive/cheongju/', lastmod: '2026-12-29', priority: '0.85' },
  { path: '/arrive/daegu/', lastmod: '2026-12-29', priority: '0.85' },
];

const LANG_PATH = {
  '/near/seoul/samseong-coex/': { en: '/near/seoul/samseong-coex/', ja: '/ja/near/seoul/samseong-coex/', 'zh-Hant': '/tw/near/seoul/samseong-coex/', 'zh-Hans': '/near/seoul/samseong-coex/', es: '/es/near/seoul/samseong-coex/' },
  '/beyond-seoul/': { en: '/beyond-seoul/', ja: '/ja/beyond-seoul/', 'zh-Hant': '/tw/beyond-seoul/', 'zh-Hans': '/beyond-seoul/', es: '/es/beyond-seoul/' },
  '/cheat-sheet/': { en: '/cheat-sheet/', 'zh-Hans': '/cheat-sheet/', es: '/es/cheat-sheet/' },
  '/': { en: '/en/', ja: '/ja/', 'zh-Hant': '/tw/', 'zh-Hans': '/', es: '/es/' },
  '/hub/nearby/cn/': {
    en: '/hub/nearby/',
    ja: '/hub/nearby/ja/',
    'zh-Hant': '/hub/nearby/tw/',
    'zh-Hans': '/hub/nearby/cn/',
    es: '/hub/nearby/es/',
  },
  '/hub/booking/cn/': {
    en: '/hub/booking/',
    ja: '/hub/booking/ja/',
    'zh-Hant': '/hub/booking/tw/',
    'zh-Hans': '/hub/booking/cn/',
    es: '/hub/booking/es/',
  },
  '/hub/shop/cn/': {
    en: '/hub/shop/',
    ja: '/hub/shop/ja/',
    'zh-Hant': '/hub/shop/tw/',
    'zh-Hans': '/hub/shop/cn/',
    es: '/hub/shop/es/',
  },
  '/tools/': { en: '/tools/', ja: '/ja/tools/', 'zh-Hant': '/tw/tools/', es: '/es/tools/', 'zh-Hans': '/tools/' },
  '/tools/map-bridge/': {
    en: '/tools/map-bridge/',
    ja: '/ja/tools/map-bridge/',
    'zh-Hant': '/tw/tools/map-bridge/',
    'zh-Hans': '/tools/map-bridge/',
    es: '/es/tools/map-bridge/',
  },
  '/arrival/': {
    en: '/en/arrival/',
    ja: '/ja/arrival/',
    'zh-Hant': '/tw/arrival/',
    'zh-Hans': '/arrival/',
    es: '/es/arrival/',
  },
  '/open-today/': {
    en: '/open-today/',
    ja: '/ja/open-today/',
    'zh-Hant': '/tw/open-today/',
    'zh-Hans': '/open-today/',
    es: '/es/open-today/',
  },
  '/changelog/': {
    en: '/changelog/',
    ja: '/ja/changelog/',
    'zh-Hant': '/tw/changelog/',
    'zh-Hans': '/changelog/',
    es: '/es/changelog/',
  },
  '/alerts/': {
    en: '/en/alerts/',
    ja: '/ja/alerts/',
    'zh-Hant': '/tw/alerts/',
    'zh-Hans': '/alerts/',
    es: '/es/alerts/',
  },
  '/help/': {
    en: '/en/help/',
    ja: '/ja/help/',
    'zh-Hant': '/tw/help/',
    'zh-Hans': '/help/',
    es: '/es/help/',
  },
  '/tools/arrival-checklist/': { en: '/tools/arrival-checklist/', ja: '/ja/tools/arrival-checklist/', 'zh-Hant': '/tw/tools/arrival-checklist/', 'zh-Hans': '/tools/arrival-checklist/', es: '/es/tools/arrival-checklist/' },
  '/tools/day-route/': { en: '/tools/day-route/', ja: '/ja/tools/day-route/', 'zh-Hant': '/tw/tools/day-route/', 'zh-Hans': '/tools/day-route/', es: '/es/tools/day-route/' },
  '/tools/order-card/': { en: '/tools/order-card/', ja: '/ja/tools/order-card/', 'zh-Hant': '/tw/tools/order-card/', 'zh-Hans': '/tools/order-card/', es: '/es/tools/order-card/' },
  '/tools/seoul-transit-map/': { en: '/tools/seoul-transit-map/', ja: '/ja/tools/seoul-transit-map/', 'zh-Hant': '/tw/tools/seoul-transit-map/', 'zh-Hans': '/tools/seoul-transit-map/', es: '/es/tools/seoul-transit-map/' },
  '/tools/subway-cost-calc/': { en: '/tools/subway-cost-calc/', ja: '/ja/tools/subway-cost-calc/', 'zh-Hant': '/tw/tools/subway-cost-calc/', 'zh-Hans': '/tools/subway-cost-calc/', es: '/es/tools/subway-cost-calc/' },
  '/tools/ktx-open/': { en: '/tools/ktx-open/', ja: '/ja/tools/ktx-open/', 'zh-Hant': '/tw/tools/ktx-open/', 'zh-Hans': '/tools/ktx-open/' },
  '/arrive/gimhae/': { ja: '/ja/arrive/gimhae/', 'zh-Hant': '/tw/arrive/gimhae/', 'zh-Hans': '/arrive/gimhae/', 'x-default': '/tw/arrive/gimhae/' },
  '/arrive/jeju/': { ja: '/ja/arrive/jeju/', 'zh-Hant': '/tw/arrive/jeju/', 'zh-Hans': '/arrive/jeju/', 'x-default': '/tw/arrive/jeju/' },
};

/*
 * The sitemap's daily date comes from the data, not from this file (2026-12-11).
 *
 * Every page whose lastmod means "the day the 109-spot pass checked it" used to
 * carry a literal date in CN_PAGES, which sync_hub_spots.py rewrote each morning —
 * but a Worker edit only goes live when the Worker is deployed, so this sitemap
 * kept claiming yesterday until someone deployed by hand. The same pass publishes
 * its date with every `git push` at /hub/data/spots.json (meta.verifiedDate), so a
 * sitemap request reads it here and stamps the `live: 'spots'` entries with it.
 *
 * The alert page has its own date, not the spot pass's: on a quiet day its body
 * does not change and its lastmod must not say it did. build_alerts_pages.py
 * writes that date into both the page and the main sitemap's /en/alerts/ entry,
 * so the second source is that entry's <lastmod>.
 *
 * Each literal stays as the fallback for the moment its fetch fails, and the newer
 * of the two is used, so a cached or lagging copy can never move a date backwards.
 * Only a date is taken, it is checked before use, and a value more than a day ahead
 * of Korea time is refused as a broken copy.
 */
const VERIFIED_SOURCE = ORIGIN + '/hub/data/spots.json';
const ALERTS_SOURCE = ORIGIN + '/sitemap.xml';
const LIVE_TIMEOUT_MS = 1600;
const LIVE_MEMO_MS = 10 * 60 * 1000; // per isolate; the response itself is cached 30 min
let verifiedMemo = { date: null, at: 0 };
let alertsMemo = { date: null, at: 0 };

function kstDatePlus(days) {
  return new Date(Date.now() + (9 * 3600 + days * 86400) * 1000).toISOString().slice(0, 10);
}

function usableDate(v) {
  return typeof v === 'string' && /^\d{4}-\d{2}-\d{2}$/.test(v)
    && v >= '2026-01-01' && v <= kstDatePlus(1);
}

async function fetchText(url) {
  const res = await fetch(url, {
    headers: { accept: '*/*' },
    signal: AbortSignal.timeout(LIVE_TIMEOUT_MS),
    cf: { cacheTtl: 600, cacheEverything: true },
  });
  return res.ok ? res.text() : null;
}

async function liveVerifiedDate() {
  const now = Date.now();
  if (verifiedMemo.at && now - verifiedMemo.at < LIVE_MEMO_MS) return verifiedMemo.date;
  let date = null;
  try {
    // Only the date is read: CPU time on the free plan is 10 ms per request, so
    // this does not parse the 100 KB JSON.
    const m = (await fetchText(VERIFIED_SOURCE) || '')
      .match(/"verifiedDate"\s*:\s*"(\d{4}-\d{2}-\d{2})"/);
    if (m && usableDate(m[1])) date = m[1];
  } catch (e) {
    date = null;
  }
  verifiedMemo = { date, at: now };
  return date;
}

async function liveAlertsDate() {
  const now = Date.now();
  if (alertsMemo.at && now - alertsMemo.at < LIVE_MEMO_MS) return alertsMemo.date;
  let date = null;
  try {
    const m = (await fetchText(ALERTS_SOURCE) || '')
      .match(/<loc>https:\/\/koreatravelbible\.com\/en\/alerts\/<\/loc>\s*<lastmod>(\d{4}-\d{2}-\d{2})<\/lastmod>/);
    if (m && usableDate(m[1])) date = m[1];
  } catch (e) {
    date = null;
  }
  alertsMemo = { date, at: now };
  return date;
}

function sitemapXml(live) {
  const urls = CN_PAGES.map((p) => {
    const from = p.live ? live[p.live] : null;
    const lastmod = from && from > p.lastmod ? from : p.lastmod;
    const lines = [
      `  <url>`,
      `    <loc>${SITE}${p.path}</loc>`,
      `    <lastmod>${lastmod}</lastmod>`,
      `    <changefreq>weekly</changefreq>`,
      `    <priority>${p.priority}</priority>`,
    ];
    const map = p.langs ? LANG_PATH[p.path] : null;
    if (map) {
      for (const l of p.langs) {
        const href = l === 'zh-Hans' ? SITE + map[l] : ORIGIN + map[l];
        lines.push(`    <xhtml:link rel="alternate" hreflang="${l}" href="${href}"/>`);
      }
      lines.push(`    <xhtml:link rel="alternate" hreflang="x-default" href="${ORIGIN}${map['x-default'] || map.en}"/>`);
    }
    lines.push(`  </url>`);
    return lines.join('\n');
  });
  const body =
    '<?xml version="1.0" encoding="UTF-8"?>\n' +
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"\n' +
    '        xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' +
    urls.join('\n') +
    '\n</urlset>\n';
  return body;
}

async function sitemap(request) {
  const [spots, alerts] = await Promise.all([liveVerifiedDate(), liveAlertsDate()]);
  const body = sitemapXml({ spots, alerts });
  const headers = {
    'content-type': 'application/xml; charset=utf-8',
    'cache-control': 'public, max-age=1800',
    // the dates the `live` entries carry, and whether each came from the data
    'x-ktb-cn-sitemap': 'spots=' + (spots || 'fallback') + ' alerts=' + (alerts || 'fallback'),
  };
  if (request.method === 'HEAD') return new Response(null, { status: 200, headers });
  return new Response(body, { status: 200, headers });
}

const NOT_FOUND = `<!DOCTYPE html><html lang="zh-CN"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex">
<title>页面不存在 | 首尔攻略</title>
<style>body{margin:0;background:#fcfaf7;color:#2b2620;font-family:-apple-system,"PingFang SC","Microsoft YaHei",sans-serif;line-height:1.6}
main{max-width:560px;margin:0 auto;padding:56px 18px}h1{font-size:22px;margin:0 0 10px}p{color:#5c5348;font-size:15px}
a{display:inline-block;margin-top:18px;background:#3f6b55;color:#fff;text-decoration:none;padding:11px 18px;border-radius:10px;font-weight:600}</style>
</head><body><main><h1>这个页面不在</h1><p>链接可能已经换位置了。回到首页即可找到机场交通、地铁、退税和扫码支付的简体中文攻略。</p><a href="/">回到首页</a></main></body></html>`;

export default {
  async fetch(request) {
    const url = new URL(request.url);
    const p = url.pathname;
    if (request.method !== 'GET' && request.method !== 'HEAD') {
      return new Response('Method not allowed', { status: 405, headers: { allow: 'GET, HEAD' } });
    }
    if (p === '/robots.txt') {
      return new Response(ROBOTS, {
        headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'public, max-age=3600' },
      });
    }
    if (p === '/sitemap.xml') return sitemap(request);
    if (p === '/llms.txt') return cnLlms(request);
    {
      /* 2027-01-02 (GEO-First P0 #2): /tools/<4 zh-Hans root tools>/ on this host -> the
         zh-Hans page at the root, never the shared English page. /cn/tools/<slug>/ is the
         same path after the /cn/ strip, so both resolve in one hop. */
      const bare = p.replace(/\/index\.html$/, '').replace(/\/$/, '');
      const cnPath = (bare.startsWith('/cn/tools/') ? bare.slice(3) : bare);
      if (CN_ROOT_TOOL_PATHS.has(cnPath)) {
        return Response.redirect(SITE + cnPath.slice('/tools'.length) + '/' + url.search, 301);
      }
    }
    if (p.startsWith('/cn/') || p === '/cn') {
      const rest = p.slice(3) || '/';
      return Response.redirect(SITE + rest + url.search, 301);
    }
    if (isNonChinesePath(p)) {
      // A language edition that is not Chinese lives on the main domain only.
      return Response.redirect(ORIGIN + p + url.search, 301);
    }
    const res = await proxy(request, url);
    if (res.status === 404 && p !== '/') {
      if (request.method === 'HEAD') {
        return new Response(null, {
          status: 404,
          headers: { 'content-type': 'text/html; charset=utf-8' },
        });
      }
      return new Response(NOT_FOUND, { status: 404, headers: { 'content-type': 'text/html; charset=utf-8' } });
    }
    return res;
  },
};
