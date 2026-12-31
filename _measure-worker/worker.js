/* KTB first-party measurement layer (2026-12-27, chairman instruction).
 * Endpoint: POST /__ktb/e  (route koreatravelbible.com/__ktb/*)
 * Storage: D1 binding DB (database ktb-measure). Free plan only.
 * Privacy: raw IP is never stored. Visitor id = SHA-256(salt + KST date +
 * IP + UA) truncated, so it rotates daily and cannot track across days.
 * Referrer query strings are dropped. Params are whitelist-filtered.
 * Bot score: request.cf.botManagement is Enterprise-only; on Free we use
 * UA heuristics + client webdriver signal + verified-bot category if present.
 */
const ALLOWED = new Set([
  'page_view','open_today_view','cta_click','save_spot','affiliate_click',
  'outbound_affiliate','share_click','share_complete','kml_download',
  'scroll_depth','map_bridge_open','addr_copy','order_card_open',
  'order_card_audio_play','list_open_shared','make_yours_click',
  'install_prompt','feedback_click',
  'save_bundle_click','save_bundle_complete','save_bundle_undo',
  'companion_open','companion_share','companion_share_fail',
  'ktx_calc_complete','ktx_ics_download','ktx_share_click'
]);
const PARAM_KEYS = ['partner','surface','spot_no','spotNo','percent','page_type',
  'tab','link_url','placement','method','orig_event','lang','page_path',
  'bundle_size','added_count',
  'stops','changed','date_offset','has_date','result_kind','tz_changed',
  'days_ahead','via','source','experiment_id','internal'];
const BOT_UA = /(bot|crawler|spider|slurp|headless|phantom|puppeteer|playwright|selenium|curl|wget|python-requests|go-http|java\/|libwww|scrapy|ahrefs|semrush|mj12|dotbot|petalbot|bytespider|gptbot|claudebot|ccbot|facebookexternalhit|twitterbot|telegrambot|whatsapp|preview|monitor|uptime)/i;

function kstParts(d) {
  const k = new Date(d.getTime() + 9 * 3600 * 1000);
  const p = (n) => String(n).padStart(2, '0');
  return {
    date: `${k.getUTCFullYear()}-${p(k.getUTCMonth() + 1)}-${p(k.getUTCDate())}`,
    ts: `${k.getUTCFullYear()}-${p(k.getUTCMonth() + 1)}-${p(k.getUTCDate())} ${p(k.getUTCHours())}:${p(k.getUTCMinutes())}:${p(k.getUTCSeconds())}`
  };
}
async function sha16(s) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(buf)].map((b) => b.toString(16).padStart(2, '0')).join('').slice(0, 16);
}
function cap(v, n) { return v == null ? null : String(v).slice(0, n); }
function uaFamily(ua) {
  const dev = /Mobile|Android|iPhone|iPad/i.test(ua) ? 'mobile' : 'desktop';
  let fam = 'other';
  if (/Edg\//.test(ua)) fam = 'edge';
  else if (/OPR\//.test(ua)) fam = 'opera';
  else if (/SamsungBrowser/.test(ua)) fam = 'samsung';
  else if (/Chrome\//.test(ua)) fam = 'chrome';
  else if (/Firefox\//.test(ua)) fam = 'firefox';
  else if (/Safari\//.test(ua)) fam = 'safari';
  return fam + '/' + dev;
}
/* 841 §4 anonymous one-tap field report pilot (2026-12-27).
 * POST /__ktb/report {spot, answer, date} -> D1 spot_reports.
 * Stores only date_kst, spot_no, answer, created_at: no IP, UA, cookie,
 * hash or referrer. Rate limit is isolate memory only (never stored).
 * Submissions accepted only 2026-12-31..2027-01-02 KST for 2027-01-01. */
const REPORT_PILOT = new Set([14, 61, 67, 13, 66, 2, 10, 17, 9, 8]);
const REPORT_ANSWERS = new Set(['open', 'closed', 'different']);
/* 2026-12-31 (1332·1336·1337·1338): fact-type 1-tap on /alerts/ and /open-today/.
 * POST /__ktb/report {topic, answer:'match'|'diff'} -> D1 fact_votes.
 * GET  /__ktb/report?topic=... -> last-48h counts, but the server sends NO numbers
 *      while the 48h total is below 5 (hidden:true, never 0/0).
 * One vote per topic per rotating daily hash (salt+date+IP+UA; raw IP not stored),
 * no free text, no cookie, rate limit in isolate memory only. */
const FACT_TOPICS = new Set(['alerts-today', 'open-today']);
const FACT_ANSWERS = new Set(['match', 'diff']);
const FACT_MIN_SAMPLE = 5;
const FACT_WINDOW_HOURS = 48;
function kstStampMinusHours(hours) {
  const k = new Date(Date.now() + 9 * 3600 * 1000 - hours * 3600 * 1000);
  const p = (n) => String(n).padStart(2, '0');
  return `${k.getUTCFullYear()}-${p(k.getUTCMonth() + 1)}-${p(k.getUTCDate())} ${p(k.getUTCHours())}:${p(k.getUTCMinutes())}:${p(k.getUTCSeconds())}`;
}
async function factCounts(env, topic) {
  const cutoff = kstStampMinusHours(FACT_WINDOW_HOURS);
  const res = await env.DB.prepare(
    `SELECT answer, COUNT(*) AS n FROM fact_votes WHERE topic = ? AND created_at >= ? GROUP BY answer`
  ).bind(topic, cutoff).all();
  let match = 0, diff = 0;
  for (const r of (res.results || [])) {
    if (r.answer === 'match') match = Number(r.n) || 0;
    else if (r.answer === 'diff') diff = Number(r.n) || 0;
  }
  const total = match + diff;
  if (total < FACT_MIN_SAMPLE) return { hidden: true };
  return { hidden: false, total, match, diff };
}
const reportHits = new Map(); // ip -> [timestamps], memory only, not stored
function reportRateLimited(ip) {
  const now = Date.now();
  const arr = (reportHits.get(ip) || []).filter((t) => now - t < 60000);
  arr.push(now);
  reportHits.set(ip, arr);
  if (reportHits.size > 5000) reportHits.clear();
  return arr.length > 20;
}
async function handleReport(request, env) {
  const json = (obj, status) => new Response(JSON.stringify(obj),
    { status, headers: { ...CORS, 'Content-Type': 'application/json' } });
  if (request.method === 'GET') {
    const topic = new URL(request.url).searchParams.get('topic') || '';
    if (!FACT_TOPICS.has(topic)) return json({ ok: false }, 400);
    try {
      const c = await factCounts(env, topic);
      return json(c.hidden ? { ok: true, hidden: true } : { ok: true, hidden: false, total: c.total, match: c.match, diff: c.diff }, 200);
    } catch (e) {
      // no table yet or a D1 hiccup: hide (never send a number the server cannot stand behind)
      console.error('fact-votes GET failed', topic, e && e.message ? e.message : e);
      return json({ ok: true, hidden: true }, 200);
    }
  }
  if (request.method !== 'POST') return json({ ok: false }, 400);
  if (!/application\/json/.test(request.headers.get('content-type') || ''))
    return json({ ok: false }, 400);
  const raw = await request.text();
  if (raw.length > 200) return json({ ok: false }, 400);
  let body;
  try { body = JSON.parse(raw); } catch { return json({ ok: false }, 400); }
  const kst = kstParts(new Date());
  // 2026-12-31: fact-vote pilot (topic-keyed). The 2027-01-01 spot pilot stays below, unchanged.
  if (body.topic !== undefined) {
    if (!FACT_TOPICS.has(body.topic)) return json({ ok: false }, 400);
    const ans = (body.answer === 'match' || body.answer === 'diff') ? body.answer
      : ((body.choice === 'match' || body.choice === 'diff') ? body.choice : null);
    if (!ans) return json({ ok: false }, 400);
    const ua = request.headers.get('user-agent') || '';
    const ip = request.headers.get('cf-connecting-ip') || '';
    const cf = request.cf || {};
    const cookie = request.headers.get('cookie') || '';
    /* 2026-12-31 P0 (1352): QA, staff and automated taps must never enter the
     * 48 h sample or count toward the 5-vote threshold. Drop them before insert. */
    const qs = new URL(request.url).searchParams;
    const qa = qs.get('qa') === '1' || body.qa === 1 || body.qa === '1' || body.qa === true;
    const internal = /(?:^|;\s*)ktb_internal=1(?:;|$)/.test(cookie)
      || body.internal === 1 || body.internal === '1' || body.internal === true;
    const bot = BOT_UA.test(ua) || !!body.webdriver || !!cf.verifiedBotCategory || !ua;
    if (qa || internal || bot) return json({ ok: true, hidden: true, thanks: true, excluded: true }, 200);
    if (reportRateLimited(ip))
      return json({ ok: false }, 429);
    const voter = await sha16(`${env.SALT || 'ktb'}|vote|${kst.date}|${ip}|${ua}`);
    try {
      await env.DB.prepare(
        `CREATE TABLE IF NOT EXISTS fact_votes (
           id INTEGER PRIMARY KEY AUTOINCREMENT,
           topic TEXT NOT NULL, answer TEXT NOT NULL,
           day_kst TEXT NOT NULL, voter_hash TEXT NOT NULL, created_at TEXT NOT NULL)`).run();
      await env.DB.prepare(
        `CREATE UNIQUE INDEX IF NOT EXISTS idx_fact_votes_dedupe ON fact_votes(topic, day_kst, voter_hash)`).run();
      await env.DB.prepare(
        `INSERT OR IGNORE INTO fact_votes (topic, answer, day_kst, voter_hash, created_at)
         VALUES (?, ?, ?, ?, ?)`).bind(body.topic, ans, kst.date, voter, kst.ts).run();
      const c = await factCounts(env, body.topic);
      return json(c.hidden ? { ok: true, hidden: true, thanks: true }
        : { ok: true, hidden: false, thanks: true, total: c.total, match: c.match, diff: c.diff }, 200);
    } catch (e) {
      console.error('fact-votes POST failed', body.topic, e && e.message ? e.message : e);
      return json({ ok: false }, 500);
    }
  }
  if (body.date !== '2027-01-01' || kst.date < '2026-12-31' || kst.date > '2027-01-02')
    return json({ ok: false }, 400);
  if (!REPORT_PILOT.has(body.spot) || !REPORT_ANSWERS.has(body.answer))
    return json({ ok: false }, 400);
  if (reportRateLimited(request.headers.get('cf-connecting-ip') || ''))
    return json({ ok: false }, 429);
  await env.DB.prepare(
    `CREATE TABLE IF NOT EXISTS spot_reports (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       date_kst TEXT NOT NULL, spot_no INTEGER NOT NULL,
       answer TEXT NOT NULL, created_at TEXT NOT NULL)`).run();
  await env.DB.prepare(
    `INSERT INTO spot_reports (date_kst, spot_no, answer, created_at)
     VALUES (?, ?, ?, ?)`).bind(body.date, body.spot, body.answer, kst.ts).run();
  return json({ ok: true }, 200);
}

const CORS = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type',
  'Cache-Control': 'no-store'
};

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    if (url.pathname === '/__ktb/health') return new Response('ok', { headers: CORS });
    if (request.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    if (url.pathname === '/__ktb/report') return handleReport(request, env);
    if (url.pathname !== '/__ktb/e' || request.method !== 'POST')
      return new Response('not found', { status: 404, headers: CORS });

    let body;
    try { body = JSON.parse(await request.text()); } catch { return new Response(null, { status: 204, headers: CORS }); }
    let event = cap(body.event, 40) || '';
    if (!ALLOWED.has(event)) return new Response(null, { status: 204, headers: CORS });
    const params = {};
    const rawParams = (body.params && typeof body.params === 'object') ? body.params : {};
    for (const k of PARAM_KEYS) if (rawParams[k] != null) params[k] = cap(rawParams[k], 100);
    if (event === 'outbound_affiliate') { params.orig_event = 'outbound_affiliate'; event = 'affiliate_click'; }

    const ua = request.headers.get('user-agent') || '';
    const ip = request.headers.get('cf-connecting-ip') || '';
    const cf = request.cf || {};
    const now = new Date();
    const kst = kstParts(now);

    let bot = 0, botReason = null;
    if (BOT_UA.test(ua)) { bot = 1; botReason = 'ua'; }
    else if (body.webdriver) { bot = 1; botReason = 'webdriver'; }
    else if (cf.verifiedBotCategory) { bot = 1; botReason = 'verified:' + cap(cf.verifiedBotCategory, 30); }
    else if (!ua) { bot = 1; botReason = 'no_ua'; }

    const cookie = request.headers.get('cookie') || '';
    const internal = /(?:^|;\s*)ktb_internal=1(?:;|$)/.test(cookie) || body.internal === 1 ? 1 : 0;

    let refHost = null, refPath = null;
    try {
      const r = new URL(body.ref || '');
      refHost = cap(r.hostname, 80); refPath = cap(r.pathname, 120);
    } catch {}
    const utm = (body.utm && typeof body.utm === 'object') ? body.utm : {};
    const path = cap(String(body.path || '/').split('?')[0], 200);
    const lang = /^(en|ja|tw|es|cn)$/.test(body.lang || '') ? body.lang : null;
    const host = cap(body.host, 60) || url.hostname;

    const visitor = await sha16(`${env.SALT || 'ktb'}|${kst.date}|${ip}|${ua}`);
    const session = body.sid ? await sha16(`${env.SALT || 'ktb'}|s|${cap(body.sid, 64)}`) : null;

    const insert = env.DB.prepare(
      `INSERT INTO events (ts_kst, date_kst, event, path, host, lang, ref_host, ref_path,
        utm_source, utm_medium, utm_campaign, country, asn, ua_family,
        visitor_hash, session_hash, bot, bot_reason, internal, params_json)
       VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)`
    ).bind(
      kst.ts, kst.date, event, path, host, lang, refHost, refPath,
      cap(utm.utm_source, 60), cap(utm.utm_medium, 60), cap(utm.utm_campaign, 80),
      cap(cf.country, 4), cf.asn || null, uaFamily(ua),
      visitor, session, bot, botReason, internal, JSON.stringify(params)
    );
    ctx.waitUntil(insert.run().catch(() => {}));
    return new Response(null, { status: 204, headers: CORS });
  }
};
