/**
 * Korea Travel Bible — /s/* Short Link + Dynamic OG Worker v2
 * (instruction 798 stage 2 review of Jije 797 draft, 2026-12-28)
 * Route: koreatravelbible.com/s/*
 * Bindings: env.KTB_SHARE_KV (Cloudflare KV Namespace)
 *
 * Changes vs 797 draft v1 (see README review table):
 *  - Languages fixed to the live 5: en/ja/tw/cn/es (v1 had ko, no es).
 *  - Target allowlist matches live paths incl. language prefixes and the
 *    cn host (v1 allowed /cards and /tools/transit, which do not exist,
 *    so order-card/calc links silently fell back to day-route).
 *  - Hash is strictly validated per type; no raw user input reaches the
 *    Location header (v1 appended the stored hash unsanitized).
 *  - Query keys allowlisted; qa/utm cannot be injected by the creator.
 *  - Create endpoint: Origin check, body size cap, id collision retry,
 *    unbiased id sampling. Still needs a Cloudflare rate-limiting rule
 *    on POST /s/api/create before launch (see README).
 *  - OG image points at the existing /assets/og/ktb-og-{lang}-1200x630.png
 *    (v1 default /assets/og-default-1200x630.png is live 404).
 *  - Search-engine bots are NOT served the OG wrapper (v1 included
 *    Googlebot/bingbot: cloaking/indexing risk). Only messenger/SNS
 *    scrapers get the wrapper; everyone else gets the 302.
 *  - 404 page localized; record stores no title/place names (count only),
 *    so a leaked short id reveals no personal itinerary text.
 *
 * Privacy note: creating a short link stores the route hash server-side
 * (KV, 180-day TTL). The long #r=1. link stays server-free. Client must
 * only call /s/api/create when the user explicitly picks "short link".
 */
const ORIGINS = {
  main: "https://koreatravelbible.com",
  cn: "https://cn.koreatravelbible.com",
};
const KV_TTL_SECONDS = 60 * 60 * 24 * 180;
const MAX_BODY_BYTES = 4096;
const BOT_UA_REGEX =
  /facebookexternalhit|Facebot|Twitterbot|kakaotalk-scrap|Line\/|Slackbot|Discordbot|WhatsApp|TelegramBot|LinkedInBot|Pinterest|Redditbot/i;

const LANG_COPY = {
  en: {
    htmlLang: "en", site: "Korea Travel Bible",
    routeTitle: (n) => `${n}-place Korea route · Korea Travel Bible`,
    routeDesc: "Free, no sign-up. 109 places checked daily (105) and weekly (4). Open it and send it to your travel buddy.",
    nearTitle: (a) => `Open near ${a} · Korea Travel Bible`,
    nearDesc: "Closed days, solo-dining notes and walking pins for 109 places in Seoul, Busan and Jeju.",
    cardTitle: (n) => `Korean ordering card ${n} · Korea Travel Bible`,
    cardDesc: "Show this screen to staff. 39 free Korean ordering and situation cards, no sign-up.",
    calcTitle: "Korea transit card calculator · Korea Travel Bible",
    calcDesc: "Estimate your transit card charge and rides before you head out.",
    notFound: "This shared link has expired or does not exist.",
    open: "Open in Korea Travel Bible",
  },
  ja: {
    htmlLang: "ja", site: "Korea Travel Bible",
    routeTitle: (n) => `${n}か所の韓国ルート · Korea Travel Bible`,
    routeDesc: "無料・登録不要。109か所を毎日105・毎週4確認。同行者にそのまま送れます。",
    nearTitle: (a) => `${a}周辺で開いている場所 · Korea Travel Bible`,
    nearDesc: "定休日・一人ごはん対応・徒歩ピンをソウル・釜山・済州109か所で確認。",
    cardTitle: (n) => `韓国語注文カード ${n} · Korea Travel Bible`,
    cardDesc: "画面を見せるだけ。全39枚の無料注文・状況カード、登録不要。",
    calcTitle: "韓国交通カード計算機 · Korea Travel Bible",
    calcDesc: "出発前に交通カードの目安金額と乗車回数を試算。",
    notFound: "この共有リンクは期限切れか存在しません。",
    open: "Korea Travel Bibleで開く",
  },
  tw: {
    htmlLang: "zh-Hant", site: "Korea Travel Bible",
    routeTitle: (n) => `${n}處韓國路線 · Korea Travel Bible`,
    routeDesc: "免費免註冊。109處每日核對105・每週4，點開直接傳給旅伴。",
    nearTitle: (a) => `${a}附近開放清單 · Korea Travel Bible`,
    nearDesc: "公休日、一人用餐條件與步行點位，首爾・釜山・濟州109處一次看。",
    cardTitle: (n) => `韓文點餐卡 ${n} · Korea Travel Bible`,
    cardDesc: "直接打開給店員看。共39張免費點餐／狀況卡，免註冊。",
    calcTitle: "韓國交通卡計算機 · Korea Travel Bible",
    calcDesc: "出發前先試算交通卡預估花費與搭乘次數。",
    notFound: "此分享連結已過期或不存在。",
    open: "在 Korea Travel Bible 開啟",
  },
  cn: {
    htmlLang: "zh-Hans", site: "首尔攻略 · Korea Travel Bible",
    routeTitle: (n) => `${n}处韩国路线 · 首尔攻略`,
    routeDesc: "免费免注册。首尔·釜山·济州109处每日核对105·每周4，点开直接发给同行者。",
    nearTitle: (a) => `${a}附近开放清单 · 首尔攻略`,
    nearDesc: "公休日、一人用餐提示与步行点位，109处一次看清。",
    cardTitle: (n) => `韩语点餐卡 ${n} · 首尔攻略`,
    cardDesc: "手机打开直接给店员看。共39张免费点餐/应急卡，免注册。",
    calcTitle: "韩国交通卡计算器 · 首尔攻略",
    calcDesc: "出发前快速估算交通卡费用与乘车次数。",
    notFound: "该分享链接已过期或不存在。",
    open: "在首尔攻略打开",
  },
  es: {
    htmlLang: "es", site: "Korea Travel Bible",
    routeTitle: (n) => `Ruta de ${n} lugares en Corea · Korea Travel Bible`,
    routeDesc: "Gratis, sin registro. 109 lugares: 105 revisados a diario y 4 cada semana. Ábrela y envíala a tu acompañante.",
    nearTitle: (a) => `Abierto cerca de ${a} · Korea Travel Bible`,
    nearDesc: "Días de cierre, notas para comer solo y pines a pie en 109 lugares de Seúl, Busan y Jeju.",
    cardTitle: (n) => `Tarjeta para pedir en coreano ${n} · Korea Travel Bible`,
    cardDesc: "Muestra esta pantalla al personal. 39 tarjetas gratuitas, sin registro.",
    calcTitle: "Calculadora de tarjeta de transporte · Korea Travel Bible",
    calcDesc: "Estima la recarga y los viajes de tu tarjeta antes de salir.",
    notFound: "Este enlace compartido ha caducado o no existe.",
    open: "Abrir en Korea Travel Bible",
  },
};

function escapeHtml(str = "") {
  return String(str)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;").replace(/'/g, "&#39;");
}
function generateId(len = 7) {
  const chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ";
  const out = [];
  while (out.length < len) {
    const bytes = new Uint8Array(len * 2);
    crypto.getRandomValues(bytes);
    for (const b of bytes) {
      if (b < 248 && out.length < len) out.push(chars[b % 62]); /* 248 = 62*4, unbiased */
    }
  }
  return out.join("");
}
function normalizeLang(lang) {
  if (LANG_COPY[lang]) return lang;
  if (lang === "zh-TW" || lang === "zh-Hant") return "tw";
  if (lang === "zh-CN" || lang === "zh-Hans") return "cn";
  return "en";
}
/* Live paths only. Language prefixes ja/tw/es; cn lives on its own host
   with unprefixed paths. Anything else is rejected, never silently
   rewritten to day-route (v1 behaviour hid broken links). */
const PATH_RE =
  /^\/(?:(?:ja|tw|es)\/)?(?:tools\/(?:day-route|order-card|subway-cost-calc)\/|near\/(?:[a-z0-9-]+\/){0,3}|open-today\/)$/;
const HASH_RE = {
  "day-route": /^#r=1\.[A-Za-z0-9_-]{1,1800}$/,
  "order-card": /^#card=[a-z]{1,24}$/,
  near: /^$/,
  "transit-calc": /^$/,
};
const QUERY_ALLOW = { days: /^\d{1,3}$/, rides: /^\d{1,3}$/, rain: /^1$/, lang: /^[a-z]{2}$/ };

function validateRecord(body) {
  const type = ["day-route", "near", "order-card", "transit-calc"].includes(body.type)
    ? body.type : null;
  if (!type) return null;
  const targetPath = typeof body.targetPath === "string" ? body.targetPath : "";
  if (!PATH_RE.test(targetPath)) return null;
  const hash = typeof body.hash === "string" ? body.hash : "";
  if (!HASH_RE[type].test(hash)) return null;
  const query = {};
  if (body.query && typeof body.query === "object") {
    for (const [k, v] of Object.entries(body.query)) {
      if (QUERY_ALLOW[k] && QUERY_ALLOW[k].test(String(v))) query[k] = String(v);
    }
  }
  return {
    type,
    targetPath,
    host: body.host === "cn" ? "cn" : "main",
    query,
    hash,
    spotsCount: Math.min(84, Math.max(0, Number(body.spotsCount) || 0)),
    area: typeof body.area === "string" ? body.area.slice(0, 60).replace(/[<>"']/g, "") : "",
    cardNo: typeof body.cardNo === "string" ? body.cardNo.slice(0, 24).replace(/[^a-z]/g, "") : "",
    lang: normalizeLang(body.lang),
    createdAt: new Date().toISOString(),
  };
}
function buildTargetUrl(id, record) {
  const url = new URL(ORIGINS[record.host] + record.targetPath);
  for (const [k, v] of Object.entries(record.query || {})) url.searchParams.set(k, v);
  url.searchParams.set("utm_source", "share");
  url.searchParams.set("utm_medium", "short");
  url.searchParams.set("utm_campaign", `s_${id}`);
  url.searchParams.set("src", "s");
  /* hash already strict-validated at create time; re-check before it
     reaches a Location header (defense in depth for old records). */
  const hash = HASH_RE[record.type] && HASH_RE[record.type].test(record.hash || "")
    ? record.hash : "";
  return url.toString() + hash;
}
function buildOgMeta(record) {
  const lang = normalizeLang(record.lang);
  const copy = LANG_COPY[lang];
  let title, desc;
  if (record.type === "near") { title = copy.nearTitle(record.area || "Seoul"); desc = copy.nearDesc; }
  else if (record.type === "order-card") { title = copy.cardTitle(record.cardNo || ""); desc = copy.cardDesc; }
  else if (record.type === "transit-calc") { title = copy.calcTitle; desc = copy.calcDesc; }
  else { title = copy.routeTitle(record.spotsCount || 3); desc = copy.routeDesc; }
  return {
    title, desc, lang, copy,
    image: `${ORIGINS.main}/assets/og/ktb-og-${lang}-1200x630.png`,
  };
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);

    if (url.pathname === "/s/api/create") {
      if (request.method !== "POST") return Response.json({ error: "method" }, { status: 405 });
      const origin = request.headers.get("Origin");
      if (origin && origin !== ORIGINS.main && origin !== ORIGINS.cn) {
        return Response.json({ error: "origin" }, { status: 403 });
      }
      const len = Number(request.headers.get("Content-Length") || 0);
      if (len > MAX_BODY_BYTES) return Response.json({ error: "too_large" }, { status: 413 });
      let body;
      try { body = await request.json(); } catch { return Response.json({ error: "json" }, { status: 400 }); }
      const record = validateRecord(body || {});
      if (!record) return Response.json({ error: "invalid" }, { status: 400 });
      let id = null;
      for (let attempt = 0; attempt < 5 && !id; attempt++) {
        const candidate = generateId(7);
        if (!(await env.KTB_SHARE_KV.get(candidate))) id = candidate;
      }
      if (!id) return Response.json({ error: "retry" }, { status: 503 });
      await env.KTB_SHARE_KV.put(id, JSON.stringify(record), { expirationTtl: KV_TTL_SECONDS });
      return Response.json(
        { id, shortUrl: `${ORIGINS.main}/s/${id}`, targetUrl: buildTargetUrl(id, record) },
        { status: 201, headers: { "Cache-Control": "no-store" } }
      );
    }

    const match = url.pathname.match(/^\/s\/([a-zA-Z0-9]{7})\/?$/);
    if (!match) return new Response("Not Found", { status: 404, headers: { "Cache-Control": "no-store" } });
    const id = match[1];
    const raw = await env.KTB_SHARE_KV.get(id);
    if (!raw) {
      const copy = LANG_COPY[normalizeLang(url.searchParams.get("lang"))];
      return new Response(
        `<!doctype html><html lang="${copy.htmlLang}"><head><meta charset="utf-8"><title>404 · ${escapeHtml(copy.site)}</title></head><body><h1>404</h1><p>${escapeHtml(copy.notFound)}</p><a href="${ORIGINS.main}">${escapeHtml(copy.open)}</a></body></html>`,
        { status: 404, headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "no-store" } }
      );
    }
    let record;
    try { record = JSON.parse(raw); } catch { return new Response("Not Found", { status: 404 }); }
    const targetUrl = buildTargetUrl(id, record);
    const ua = request.headers.get("User-Agent") || "";
    if (url.searchParams.get("og") === "1" || BOT_UA_REGEX.test(ua)) {
      const meta = buildOgMeta(record);
      const html = `<!doctype html>
<html lang="${meta.copy.htmlLang}">
<head>
<meta charset="utf-8">
<title>${escapeHtml(meta.title)}</title>
<meta name="description" content="${escapeHtml(meta.desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="${escapeHtml(meta.copy.site)}">
<meta property="og:title" content="${escapeHtml(meta.title)}">
<meta property="og:description" content="${escapeHtml(meta.desc)}">
<meta property="og:image" content="${escapeHtml(meta.image)}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="${escapeHtml(`${ORIGINS.main}/s/${id}`)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="${escapeHtml(meta.title)}">
<meta name="twitter:description" content="${escapeHtml(meta.desc)}">
<meta name="twitter:image" content="${escapeHtml(meta.image)}">
<link rel="canonical" href="${escapeHtml(targetUrl)}">
</head>
<body><p><a href="${escapeHtml(targetUrl)}">${escapeHtml(meta.copy.open)}</a></p></body>
</html>`;
      return new Response(html, {
        status: 200,
        headers: { "Content-Type": "text/html; charset=utf-8", "Cache-Control": "public, max-age=3600, s-maxage=86400" },
      });
    }
    return new Response(null, {
      status: 302,
      headers: { Location: targetUrl, "Cache-Control": "private, max-age=300", "X-Robots-Tag": "noindex, nofollow" },
    });
  },
};
