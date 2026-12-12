import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
const here = path.dirname(fileURLToPath(import.meta.url));
const src = fs.readFileSync(path.join(here, '..', 'assets', 'ktb-pass-api.js'), 'utf8');
let store = {};
globalThis.window = globalThis;
globalThis.localStorage = { getItem: k => store[k] ?? null, setItem: (k,v)=>store[k]=v, removeItem:k=>delete store[k] };
let fetchCalls = 0, fetchImpl = async () => { throw new Error('down'); };
globalThis.fetch = (...a) => { fetchCalls++; return fetchImpl(...a); };
eval(src);
const api = window.KTBPassApi;
const assert = (c,m)=>{ if(!c) throw new Error(m); console.log('ok -',m); };

// off: no network, ever
window.KTB_PASS = { mode:'off', apiBase:'https://example.invalid' };
let r = await api.verify(); assert(r.off && fetchCalls===0, 'off verify, zero network');
r = await api.spots(); assert(r.off && fetchCalls===0, 'off spots, zero network');
// missing config defaults off
delete window.KTB_PASS; r = await api.verify(); assert(r.off && fetchCalls===0, 'missing config defaults off');

// mock purchased: time does not run
window.KTB_PASS = { mode:'mock', mockState:'purchased' }; store = {};
r = await api.verify(); assert(r.state==='purchased' && !r.endsAt, 'mock purchased, no endsAt');
r = await api.activate(); assert(r.state==='active' && r.endsAt && r.revertAllowedUntil, 'mock activate sets server-style endsAt');
const ends = r.endsAt;
r = await api.revert(); assert(r.state==='purchased' && !r.endsAt, 'mock revert within 10min');
r = await api.revert(); assert(!r.ok, 'second revert refused');
// lifetime: no countdown
window.KTB_PASS = { mode:'mock', mockState:'lifetime' }; store = {};
r = await api.verify(); assert(r.state==='lifetime' && !r.endsAt, 'lifetime has no endsAt');
// purchaseExpired
window.KTB_PASS = { mode:'mock', mockState:'purchaseExpired' }; store = {};
r = await api.verify(); assert(r.state==='purchaseExpired', 'purchaseExpired state');
// expiring
window.KTB_PASS = { mode:'mock', mockState:'expiring' }; store = {};
r = await api.verify(); assert(r.state==='expiring' && r.remainingMs <= 12*3600e3, 'expiring <=12h');

// live fallback: network down -> fallback, not throw
window.KTB_PASS = { mode:'live', apiBase:'https://worker.invalid' };
api.setToken('TESTTOKEN');
r = await api.verify(); assert(r.fallback === true, 'live network failure falls back');
// live 404 on revert/trial -> missing (hide button)
fetchImpl = async () => ({ ok:false, status:404, json: async()=>({}) });
r = await api.revert(); assert(r.missing === true, 'revert 404 -> missing');
r = await api.trial('a@b.c'); assert(r.missing === true, 'trial 404 -> missing');
// live 403 spots -> locked
fetchImpl = async () => ({ ok:false, status:403, json: async()=>({}) });
r = await api.spots(); assert(r.locked === true, 'spots 403 -> locked cards');
// token never in URL
let seenUrl=''; fetchImpl = async (u)=>{ seenUrl=u; return { ok:true, status:200, json: async()=>({state:'active'}) }; };
api.setToken('SECRETTOKEN'); r = await api.verify();
assert(r.ok && !seenUrl.includes('SECRETTOKEN'), 'token not in URL');
console.log('ALL_PASS');
