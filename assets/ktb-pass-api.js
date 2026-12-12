/* KTB pass — every network call lives in this one module (2093 A-1,
   2094 연동 보완 G1·G2·G3·G5·G11).
   Server contract (2094 §2.1, 실측 확정):
     POST /verify    {token} or {orderId} -> {valid,state,tier,startedAt,
                      endsAt,remainingMs,serverNow,revertedCount,
                      revertAllowedUntil,expiring}  (times = epoch ms)
     POST /activate  {orderId,deviceId?}  -> {..., token}
     POST /revert    {token}              -> {state:'purchased',
                                              tokenInvalidated:true}
     POST /trial     {email,deviceId?}    -> {orderId,tier:'trial_24h',
                                              state:'active',endsAt,token}
     GET  /pass/spots  Authorization: Bearer <token> -> [ {...} x102 ]
   Rules:
   - mode 'off' never touches the network.
   - No token and no orderId: no request at all (a certain 401 is
     never manufactured).
   - The token comes only from /activate and /trial 200s and is stored
     immediately; /revert clears it (the server invalidates it).
   - 400/404/409 keep their body ({ok:false,status,code,body}) so the
     UI can say why; fallback:true is network/timeout/5xx only.
   - Token goes out as a Bearer header only — never URL, DOM, console,
     or analytics. Time judgement is the server's (serverNow). */
(function () {
  if (window.KTBPassApi) return;

  var TIERS = [
    { id: '24h', hours: 24, price: '$2.99' },
    { id: '72h', hours: 72, price: '$4.99', recommended: true },
    { id: '7d', hours: 168, price: '$6.99' },
    { id: 'lifetime', hours: 0, price: '$19.99' }
  ];
  var TOKEN_KEY = 'ktb_pass_token';
  var ORDER_KEY = 'ktb_pass_order';
  var DEVICE_KEY = 'ktb_device';
  var MOCK_KEY = 'ktb_pass_mock';
  var TIMEOUT_MS = 3000;
  var memToken = '', memOrder = '';

  function config() {
    var c = window.KTB_PASS || {};
    var mode = (c.mode === 'mock' || c.mode === 'live') ? c.mode : 'off';
    return {
      mode: mode,
      apiBase: String(c.apiBase || '').replace(/\/+$/, ''),
      mockState: c.mockState || 'active',
      checkoutUrls: c.checkoutUrls || {},
      supportUrl: c.supportUrl || ''
    };
  }
  function tier(id) {
    for (var i = 0; i < TIERS.length; i++) if (TIERS[i].id === id) return TIERS[i];
    return TIERS[1];
  }
  /* G5: every time value passes through here. Server sends epoch ms
     numbers; ISO strings (mock/old) still parse. */
  function toMs(v) {
    if (v === null || v === undefined || v === '') return null;
    if (typeof v === 'number') return isFinite(v) ? v : null;
    var s = String(v).trim();
    if (/^\d+$/.test(s)) return Number(s);
    var t = Date.parse(s);
    return isNaN(t) ? null : t;
  }
  function storeGet(k) { try { return localStorage.getItem(k) || ''; } catch (e) { return ''; } }
  function storeSet(k, v) {
    try { if (v) localStorage.setItem(k, v); else localStorage.removeItem(k); } catch (e) {}
  }
  function token() { return memToken || storeGet(TOKEN_KEY); }
  function setToken(t) { memToken = t || ''; storeSet(TOKEN_KEY, memToken); }
  function order() { return memOrder || storeGet(ORDER_KEY); }
  function setOrder(o) { memOrder = o || ''; storeSet(ORDER_KEY, memOrder); }
  /* G2: Creem success redirect appends ?order_id=ord_… — capture it on
     every page, any host (staging included). checkout_id is a different
     id and is never stored. The /thanks/ GA4 guard is untouched. */
  function captureOrder() {
    try {
      if (typeof location === 'undefined') return order();
      var q = new URLSearchParams(location.search);
      var o = (q.get('order_id') || q.get('orderId') || '').trim();
      if (/^ord_[A-Za-z0-9_-]{6,64}$/.test(o)) setOrder(o);
    } catch (e) {}
    return order();
  }
  /* §6.3 (optional, implemented): stable per-browser id for the
     server's 3-device limit. */
  function deviceId() {
    var d = storeGet(DEVICE_KEY);
    if (!d) {
      d = 'dev_' + Math.random().toString(36).slice(2, 10) +
          Math.random().toString(36).slice(2, 10);
      storeSet(DEVICE_KEY, d);
    }
    return d;
  }
  /* §2.3 하위호환: fill revertAllowedUntil/expiring/remainingMs when an
     older Worker omits them; purchased+valid:false still renders. */
  function normalize(data) {
    if (!data || typeof data !== 'object' || Array.isArray(data)) return data;
    var started = toMs(data.startedAt), ends = toMs(data.endsAt);
    if (data.revertAllowedUntil == null) {
      data.revertAllowedUntil =
        (data.revertedCount === 0 && started) ? started + 600000 : null;
    }
    if (data.remainingMs == null && ends !== null) {
      var now = toMs(data.serverNow);
      data.remainingMs = ends - (now !== null ? now : Date.now());
    }
    if (data.expiring == null) {
      data.expiring = data.remainingMs != null && data.remainingMs <= 12 * 3600e3;
    }
    if (data.state === 'active' && data.expiring) data.state = 'expiring';
    return data;
  }

  /* ---------------- mock state (no server, for screenshots and QA) ------- */
  function mockSeed(state) {
    var now = Date.now();
    var base = { state: state, tier: '72h', startedAt: null, endsAt: null,
                 revertAllowedUntil: null, revertedCount: 0 };
    if (state === 'active' || state === 'expiring') {
      var left = state === 'active' ? 58 * 3600e3 + 12 * 60e3 : 11 * 3600e3 + 43 * 60e3;
      base.startedAt = now - (72 * 3600e3 - left);
      base.endsAt = now + left;
      base.revertAllowedUntil = now + 10 * 60e3;
    } else if (state === 'expired') {
      base.startedAt = now - 73 * 3600e3;
      base.endsAt = now - 3600e3;
    } else if (state === 'lifetime') {
      base.tier = 'lifetime';
      base.startedAt = now - 86400e3;
    }
    return base;
  }
  function mockRead() {
    try {
      var raw = localStorage.getItem(MOCK_KEY);
      if (raw) return JSON.parse(raw);
    } catch (e) { /* fall through to the seed */ }
    return mockWrite(mockSeed(config().mockState));
  }
  function mockWrite(s) {
    try { localStorage.setItem(MOCK_KEY, JSON.stringify(s)); } catch (e) {}
    return s;
  }
  function mockResult(s) {
    var ends = toMs(s.endsAt);
    var left = ends !== null ? ends - Date.now() : null;
    var state = s.state;
    if (state === 'active' && left !== null && left <= 0) state = 'expired';
    return normalize({ ok: true, state: state, tier: s.tier,
             startedAt: s.startedAt, endsAt: s.endsAt, remainingMs: left,
             revertedCount: s.revertedCount || 0,
             revertAllowedUntil: s.revertAllowedUntil });
  }

  /* ---------------- live transport --------------------------------------- */
  function call(method, path, body) {
    var c = config();
    if (c.mode !== 'live' || !c.apiBase) {
      return Promise.resolve({ ok: false, fallback: true, reason: 'not-live' });
    }
    var ctrl = ('AbortController' in window) ? new AbortController() : null;
    var timer = ctrl ? setTimeout(function () { ctrl.abort(); }, TIMEOUT_MS) : null;
    var headers = { 'Content-Type': 'application/json' };
    var t = token();
    if (t) headers.Authorization = 'Bearer ' + t;
    return fetch(c.apiBase + path, {
      method: method,
      headers: headers,
      body: body ? JSON.stringify(body) : undefined,
      signal: ctrl ? ctrl.signal : undefined,
      credentials: 'omit'
    }).then(function (res) {
      if (timer) clearTimeout(timer);
      return res.json().catch(function () { return null; }).then(function (data) {
        if (res.ok) {
          if (Array.isArray(data)) { data.ok = true; return data; }
          if (!data) return { ok: false, fallback: true, reason: 'bad-json' };
          data.ok = true;
          return normalize(data);
        }
        var code = data && data.error ? data.error : '';
        if (res.status === 404 && (path === '/revert' || path === '/trial')) {
          return { ok: false, missing: true, status: 404, code: code, body: data };
        }
        if (res.status === 401 || res.status === 403) {
          return { ok: false, locked: true, status: res.status, code: code, body: data };
        }
        if (res.status >= 500) {
          return { ok: false, fallback: true, status: res.status, code: code, body: data };
        }
        /* 400/404/409: keep the reason for the UI (G11) */
        return { ok: false, status: res.status, code: code, body: data };
      });
    }).catch(function () {
      if (timer) clearTimeout(timer);
      return { ok: false, fallback: true, reason: 'network-or-timeout' };
    });
  }
  function delay(ms) { return new Promise(function (r) { setTimeout(r, ms); }); }

  /* ---------------- public surface --------------------------------------- */
  function verifyOnce() {
    var t = token(), o = order();
    if (!t && !o) return Promise.resolve({ ok: false, state: null, noCredential: true });
    return call('POST', '/verify', t ? { token: t } : { orderId: o })
      .then(function (res) {
        /* G3: a reverted token is dead — drop it, retry by orderId once */
        if (res && res.status === 401 && res.code === 'superseded' && t) {
          setToken('');
          if (o) return call('POST', '/verify', { orderId: o });
          return { ok: false, state: null, noCredential: true };
        }
        return res;
      });
  }
  function verify(opts) {
    var c = config();
    if (c.mode === 'off') return Promise.resolve({ ok: false, off: true });
    if (c.mode === 'mock') return Promise.resolve(mockResult(mockRead()));
    captureOrder();
    /* G2: right after checkout the webhook may not have landed yet —
       a 404 order_not_found retries at 2s/4s/8s before giving up. */
    var retries = (opts && opts.retries === false) ? [] : [2000, 4000, 8000];
    function attempt(i) {
      return verifyOnce().then(function (res) {
        if (res && res.status === 404 && res.code === 'order_not_found' &&
            !token() && order() && i < retries.length) {
          return delay(retries[i]).then(function () { return attempt(i + 1); });
        }
        if (res && res.status === 404 && res.code === 'order_not_found') {
          res.pendingOrder = true; /* UI: "still confirming", not an error */
        }
        return res;
      });
    }
    return attempt(0);
  }
  function activate() {
    var c = config();
    if (c.mode === 'off') return Promise.resolve({ ok: false, off: true });
    if (c.mode === 'mock') {
      var s = mockRead();
      var now = Date.now();
      s.state = s.tier === 'lifetime' ? 'lifetime' : 'active';
      s.startedAt = now;
      s.endsAt = s.tier === 'lifetime' ? null : now + tier(s.tier).hours * 3600e3;
      s.revertAllowedUntil = now + 10 * 60e3;
      return Promise.resolve(mockResult(mockWrite(s)));
    }
    if (!order()) return Promise.resolve({ ok: false, state: null, noCredential: true });
    return call('POST', '/activate', { orderId: order(), deviceId: deviceId() })
      .then(function (res) {
        if (res && res.ok && res.token) setToken(res.token); /* G3: before render */
        return res;
      });
  }
  function revert() {
    var c = config();
    if (c.mode === 'off') return Promise.resolve({ ok: false, off: true });
    if (c.mode === 'mock') {
      var s = mockRead();
      var until = toMs(s.revertAllowedUntil);
      if (s.revertedCount || until === null || until < Date.now()) {
        return Promise.resolve({ ok: false, code: 'revert_window_expired' });
      }
      s.state = 'purchased'; s.startedAt = null; s.endsAt = null;
      s.revertAllowedUntil = null; s.revertedCount = 1;
      return Promise.resolve(mockResult(mockWrite(s)));
    }
    var t = token();
    if (!t && !order()) return Promise.resolve({ ok: false, state: null, noCredential: true });
    return call('POST', '/revert', t ? { token: t } : { orderId: order() })
      .then(function (res) {
        if (res && res.ok) setToken(''); /* server invalidated it */
        return res;
      });
  }
  function spots() {
    var c = config();
    if (c.mode === 'off') return Promise.resolve({ ok: false, off: true });
    if (c.mode === 'mock') {
      var s = mockResult(mockRead());
      var open = s.state === 'active' || s.state === 'expiring' || s.state === 'lifetime';
      return Promise.resolve(open ? { ok: true, spots: [] }
                                  : { ok: false, locked: true, status: 403 });
    }
    if (!token()) return Promise.resolve({ ok: false, locked: true, noCredential: true });
    return call('GET', '/pass/spots');
  }
  function trial(email) {
    var c = config();
    if (c.mode === 'off') return Promise.resolve({ ok: false, off: true });
    if (c.mode === 'mock') {
      var now = Date.now();
      return Promise.resolve(mockResult(mockWrite({
        state: 'active', tier: 'trial_24h',
        startedAt: now, endsAt: now + 24 * 3600e3,
        revertAllowedUntil: null, revertedCount: 1
      })));
    }
    return call('POST', '/trial', { email: email, deviceId: deviceId() })
      .then(function (res) {
        if (res && res.ok) {
          if (res.token) setToken(res.token); /* G3 */
          if (res.orderId) setOrder(res.orderId);
        }
        /* 409: do NOT store body.orderId — no token can be re-issued
           for it, so it would never unlock anything (2094 §3.6). */
        return res;
      });
  }
  /* The 109-pin KML (2093 A-4 boundary): fetched with the pass token, or with
     the order id the buyer came back with on /thanks/. Never a static URL. */
  function kml() {
    var c = config();
    if (c.mode === 'off') return Promise.resolve({ ok: false, off: true });
    if (c.mode === 'mock') return Promise.resolve({ ok: false, mock: true, status: 403 });
    var t = token(), o = order();
    if (!t && !o) return Promise.resolve({ ok: false, locked: true, noCredential: true, status: 401 });
    var headers = {};
    if (t) headers.Authorization = 'Bearer ' + t;
    else headers['X-KTB-Order'] = o;
    return fetch(c.apiBase + '/pass/kml', { headers: headers, credentials: 'omit' })
      .then(function (res) {
        if (res.ok) {
          return res.blob().then(function (b) { return { ok: true, blob: b }; });
        }
        return res.json().catch(function () { return null; }).then(function (d) {
          return { ok: false, locked: true, status: res.status, code: (d && d.error) || '' };
        });
      })
      .catch(function () { return { ok: false, fallback: true, reason: 'network-or-timeout' }; });
  }
  function health() {
    if (config().mode !== 'live') return Promise.resolve({ ok: false, off: true });
    return call('GET', '/health');
  }
  function mockPurchase(tierId) {
    if (config().mode !== 'mock') return null;
    return mockResult(mockWrite({
      state: 'purchased', tier: tier(tierId).id, startedAt: null,
      endsAt: null, revertAllowedUntil: null, revertedCount: 0
    }));
  }

  window.KTBPassApi = {
    TIERS: TIERS, config: config, tier: tier, toMs: toMs,
    token: token, setToken: setToken, order: order, setOrder: setOrder,
    captureOrder: captureOrder, deviceId: deviceId,
    verify: verify, activate: activate, revert: revert,
    spots: spots, trial: trial, health: health, kml: kml,
    mockPurchase: mockPurchase
  };
})();
