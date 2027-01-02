#!/usr/bin/env python3
"""KTB Eval 회귀 테스트 세트 실행기 — Pillar 4 현실화 (stdlib only, 오프라인·결정론).

설계팩 20261231_지제_KTB_무인자동화_4대고도화_설계및적용팩_v1 의 Pillar 4
(evals/ktb_regression_cases.json + evals/run_evals.py)를 이 저장소의 실제 정책·가드에
맞춰 현실화한 실행기다. 케이스 정의는 tests/eval_cases.json.

각 케이스는 두 겹으로 채점한다:
  1) 검거력(fixture self-test) — 사고 때의 나쁜 입력을 탐지기가 실제로 잡는가,
     좋은 입력(라이브 정상 표기)은 오탐 없이 통과하는가.
  2) 라이브 불변식 — 실제 저장소 파일이 지금 그 사고 상태가 아닌가(위반 0).

날짜에 의존하는 신선도(spot-status 오늘 날짜 등)는 여기서 보지 않는다:
self_check_deploy.py · build_* --check-fresh · daily-data.yml 이 소유한다.

Usage:
  python3 scripts/ktb_eval_suite.py [--root .] [--cases tests/eval_cases.json]
                                    [--json-report] [--verbose] [--list]
Exit: 0 = ALL PASS (P0 threshold 충족, 실패 0) / 1 = 실패
"""

from __future__ import annotations

import argparse
import html
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_CASES = "tests/eval_cases.json"


# ──────────────────────────────────────────────────────────────────────────
# 텍스트 추출
# ──────────────────────────────────────────────────────────────────────────
class _VisibleText(HTMLParser):
    """script/style/noscript/template 를 뺀 '눈에 보이는' 본문만 모은다."""

    SKIP = {"script", "style", "noscript", "template"}

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip = 0
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self._skip += 1

    def handle_endtag(self, tag):
        if tag in self.SKIP and self._skip:
            self._skip -= 1

    def handle_data(self, data):
        if self._skip == 0:
            self.parts.append(data)


def visible_text(html_text: str) -> str:
    p = _VisibleText()
    try:
        p.feed(html_text)
        p.close()
    except Exception:  # 망가진 HTML 도 죽지 않고 계속 읽는다
        pass
    return " ".join(p.parts)


def head_text(html_text: str) -> str:
    """<title> 내용과 <meta content> 값만 — 검색 결과에 직접 보이는 head 문자열.

    HTML 주석(<!-- KTB icons ... -->)과 <style>/<script> 는 제외한다.
    """
    t = re.sub(r"<!--.*?-->", " ", html_text, flags=re.S)
    m = re.search(r"<head\b[^>]*>(.*?)</head>", t, re.S | re.I)
    head = m.group(1) if m else t[:8000]
    parts: list[str] = []
    for tm in re.finditer(r"<title[^>]*>(.*?)</title>", head, re.S | re.I):
        parts.append(re.sub(r"<[^>]+>", " ", tm.group(1)))
    for mm in re.finditer(r"<meta\b[^>]*>", head, re.I):
        tag = mm.group(0)
        cm = re.search(r'content\s*=\s*"([^"]*)"', tag, re.I) or \
            re.search(r"content\s*=\s*'([^']*)'", tag, re.I)
        if cm:
            parts.append(cm.group(1))
    return html.unescape(" ".join(parts))


def _ctx(text: str, m: re.Match, w: int = 30) -> str:
    s = re.sub(r"\s+", " ", text[max(0, m.start() - w): m.end() + w]).strip()
    return s[:110]


# ──────────────────────────────────────────────────────────────────────────
# 텍스트 탐지기: fn(text, params) -> [위반 설명, ...]
# ──────────────────────────────────────────────────────────────────────────
def det_unfilled_placeholder(text: str, params: dict) -> list[str]:
    rx = re.compile(params.get("regex", r"\{[a-z_]+\}"))
    return [f"{m.group(0)!r} ← …{_ctx(text, m)}…" for m in rx.finditer(text)]


def _patterns_hits(text: str, params: dict) -> list[str]:
    out: list[str] = []
    for spec in params.get("patterns", []):
        rx = re.compile(spec["regex"])
        for m in rx.finditer(text):
            out.append(f'{spec["code"]} {m.group(0)!r} ← …{_ctx(text, m)}…')
    return out


def det_brand_token(text: str, params: dict) -> list[str]:
    return _patterns_hits(text, params)


def det_head_token(text: str, params: dict) -> list[str]:
    return _patterns_hits(text, params)


def det_tilde_date_range(text: str, params: dict) -> list[str]:
    rx = re.compile(params["regex"])
    return [f"date-range tilde {m.group(0)!r} ← …{_ctx(text, m)}…" for m in rx.finditer(text)]


def det_stale_109_daily(text: str, params: dict) -> list[str]:
    rx = re.compile(params["regex"], re.IGNORECASE)
    allow = re.compile(params["allow_context_regex"], re.IGNORECASE)
    w = int(params.get("context_window", 40))
    out: list[str] = []
    for m in rx.finditer(text):
        window = text[max(0, m.start() - w): m.end() + w]
        if allow.search(window):
            continue  # '105 of the 109 places daily, 4 weekly' / 'daily/weekly' 는 정본
        out.append(f"{m.group(0)!r} ← …{_ctx(text, m)}…")
    return out


def det_forbid_regex(text: str, params: dict) -> list[str]:
    """EVAL-101~108·113 공용 — 금지 정규식이 텍스트에 남아 있으면 위반."""
    flags = re.IGNORECASE if "i" in str(params.get("flags", "")) else 0
    rx = re.compile(params["regex"], flags)
    code = params.get("code", "FORBIDDEN")
    return [f"{code} {m.group(0)!r} ← …{_ctx(text, m)}…" for m in rx.finditer(text)]


def det_require_all_tokens(text: str, params: dict) -> list[str]:
    """EVAL-110·112 공용 — 계측·공시 토큰이 모두 텍스트에 있어야 한다."""
    return [f"missing required token {tok!r}" for tok in params.get("tokens", []) if tok not in text]


TEXT_DETECTORS = {
    "unfilled_placeholder": det_unfilled_placeholder,
    "brand_token": det_brand_token,
    "head_token": det_head_token,
    "tilde_date_range": det_tilde_date_range,
    "stale_109_daily": det_stale_109_daily,
    "forbid_regex": det_forbid_regex,
    "require_all_tokens": det_require_all_tokens,
}


# ──────────────────────────────────────────────────────────────────────────
# 저장소 검사: fn(root, params) -> (violations, detail)
# ──────────────────────────────────────────────────────────────────────────
def check_jeju_alert_consistency(root: Path, params: dict) -> tuple[list[str], str]:
    """제주 알림 섹션(15면)의 기상청 특보 번호 집합이 모두 같고 정본(today-alerts.json)의 부분집합인가."""
    viol: list[str] = []
    sec_re = re.compile(params["section_regex"], re.S)
    issue_re = re.compile(params["issue_regex"])
    sets: dict[str, tuple[str, ...]] = {}
    for lp in params["lang_prefixes"]:
        for slug in params["slugs"]:
            rel = f"{lp}{params['base']}{slug}index.html"
            p = root / rel
            if not p.is_file():
                viol.append(f"missing page {rel}")
                continue
            t = p.read_text(encoding="utf-8", errors="ignore")
            m = sec_re.search(t)
            if not m:
                viol.append(f"{rel}: Jeju alert section not found")
                continue
            nums = tuple(sorted(set(issue_re.findall(visible_text(m.group(1))))))
            sets[rel] = nums
            if not nums:
                viol.append(f"{rel}: no KMA issue number (12-XXX) in the Jeju alert section")
    expect = int(params.get("expect_pages", 15))
    if len(sets) != expect:
        viol.append(f"only {len(sets)}/{expect} Jeju pages carried an alert section")
    uniq: dict[tuple[str, ...], list[str]] = {}
    for rel, nums in sets.items():
        uniq.setdefault(nums, []).append(rel)
    if len(uniq) > 1:
        groups = "; ".join(f"{sorted(v)[0]}… x{len(v)} = {list(k)}" for k, v in uniq.items())
        viol.append("issue sets differ across the 15 pages: " + groups)
    canon_path = root / params["canonical_file"]
    if not canon_path.is_file():
        viol.append(f"canonical file missing: {params['canonical_file']}")
        canon: set[str] = set()
    else:
        canon = set(issue_re.findall(canon_path.read_text(encoding="utf-8", errors="ignore")))
        for rel, nums in sets.items():
            extra = sorted(set(nums) - canon)
            if extra:
                viol.append(f"{rel}: issue number(s) not in {params['canonical_file']}: {extra}")
    shared = sorted(next(iter(uniq))) if uniq else []
    detail = f"{len(sets)}/{expect} pages · issues={shared} · canonical={sorted(canon)}"
    return viol, detail


def check_canonical_counts(root: Path, params: dict) -> tuple[list[str], str]:
    """105 daily + 4 weekly = 109 total 불변식."""
    viol: list[str] = []
    daily, weekly, total = int(params["daily"]), int(params["weekly"]), int(params["total"])
    if daily + weekly != total:
        viol.append(f"suite config broken: {daily}+{weekly}!={total}")
    st_path, sp_path = root / params["spot_status"], root / params["spots"]
    if not st_path.is_file():
        return [f"missing {params['spot_status']}"], ""
    if not sp_path.is_file():
        return [f"missing {params['spots']}"], ""
    st = json.loads(st_path.read_text(encoding="utf-8"))
    sp = json.loads(sp_path.read_text(encoding="utf-8"))
    meta = st.get("meta") or {}
    cov = meta.get("coverage") or {}
    spots = st.get("spots") or {}
    statuses: dict[str, int] = {}
    for s in (spots.values() if isinstance(spots, dict) else spots):
        key = str((s or {}).get("status"))
        statuses[key] = statuses.get(key, 0) + 1
    unknown = statuses.get("unknown", 0)
    if cov.get("checked") != daily:
        viol.append(f"spot-status coverage.checked={cov.get('checked')} != {daily}")
    if cov.get("total") != total:
        viol.append(f"spot-status coverage.total={cov.get('total')} != {total}")
    if len(spots) != total:
        viol.append(f"spot-status spots={len(spots)} != {total}")
    if unknown != weekly:
        viol.append(f"spot-status unknown(주간 점검)={unknown} != {weekly}")
    if sum(statuses.values()) != total:
        viol.append(f"spot-status status sum={sum(statuses.values())} != {total} ({statuses})")
    smeta = sp.get("meta") or {}
    if smeta.get("count") != total:
        viol.append(f"spots.json meta.count={smeta.get('count')} != {total}")
    if len(sp.get("spots") or []) != total:
        viol.append(f"spots.json spots={len(sp.get('spots') or [])} != {total}")
    vc = smeta.get("verifiedCoverage") or {}
    if vc.get("daily") != daily:
        viol.append(f"spots.json verifiedCoverage.daily={vc.get('daily')} != {daily}")
    if vc.get("checked") != daily:
        viol.append(f"spots.json verifiedCoverage.checked={vc.get('checked')} != {daily}")
    if vc.get("total") != total:
        viol.append(f"spots.json verifiedCoverage.total={vc.get('total')} != {total}")
    behind = ((vc.get("weekly") or {}).get("behind")) or []
    if int(vc.get("total", 0)) - int(vc.get("daily", 0)) != weekly or len(behind) != weekly:
        viol.append(f"spots.json weekly lag total-daily={int(vc.get('total', 0)) - int(vc.get('daily', 0))} behind={len(behind)} != {weekly}")
    if "105 checked daily + 4 checked weekly" not in str(smeta.get("source", "")):
        viol.append("spots.json meta.source lost the canonical '105 checked daily + 4 checked weekly' wording")
    detail = (f"spot-status {cov.get('checked')}/{cov.get('total')} "
              f"(open {statuses.get('open', 0)}, notice {statuses.get('notice', 0)}, unknown {unknown}) · "
              f"spots.json {smeta.get('count')} · daily {vc.get('daily')} · behind {len(behind)}")
    return viol, detail


def check_cn_script_free(root: Path, params: dict) -> tuple[list[str], str]:
    """cn. 무스크립트 정책: cn/alerts 는 공용 analytics 태그 1개 외 script 0(JSON-LD 데이터 제외), cn 경로에 data-lang="cn" 라벨 0."""
    viol: list[str] = []
    page = root / params["cn_alerts_page"]
    if not page.is_file():
        viol.append(f"missing {params['cn_alerts_page']}")
    else:
        t = page.read_text(encoding="utf-8", errors="ignore")
        # 2027-01-02 (GEO-First P0 #2): JSON-LD is data, not a script — the same
        # allowance EVAL-106 makes; only executable <script> tags are counted here.
        rest = re.sub(r'<script\b[^>]*type="application/ld\+json"[^>]*>.*?</script>', " ", t, flags=re.S | re.I)
        rest = re.sub(params["allowed_script_regex"], "", rest)
        n = rest.count("<script")
        if n:
            viol.append(f"{params['cn_alerts_page']}: {n} <script> outside the single shared analytics tag")
        low = t.lower()
        for bad in ("fonts.googleapis", "fonts.gstatic", "cdn.", "unpkg", "jsdelivr",
                    "googletagmanager", "tp-em.com", "klook", "kkday", "airalo.com"):
            if bad in low:
                viol.append(f"{params['cn_alerts_page']}: external/affiliate reference {bad!r}")
        if "ktb-fact-vote" in t:
            viol.append(f"{params['cn_alerts_page']}: fact-vote widget must stay out of cn.")
    attr = params["forbidden_attr"]
    scanned = 0
    for d in params["attr_scan_dirs"]:
        dd = root / d
        if not dd.exists():
            continue
        for f in sorted(dd.rglob("*.html")):
            scanned += 1
            t = f.read_text(encoding="utf-8", errors="ignore")
            if attr in t or "data-lang='cn'" in t:
                viol.append(f"{f.relative_to(root).as_posix()}: carries {attr} (cn. is script-free; strip_lang_links SCRIPT_FREE)")
    detail = f"{params['cn_alerts_page']} analytics-only · {scanned} cn html scanned for {attr}"
    return viol, detail


def check_fact_vote_scope(root: Path, params: dict) -> tuple[list[str], str]:
    """fact-vote 위젯은 EN·JA·TW·ES 4개 언어(/alerts/ + /open-today/)에만, cn. 제외."""
    viol: list[str] = []
    asset = root / params["asset"]
    if not asset.is_file() or asset.stat().st_size < 500:
        viol.append(f"asset missing or too small: {params['asset']}")
    mounted_pages = {it["page"] for it in params["mounted"]}
    for it in params["mounted"]:
        rel = it["page"]
        p = root / rel
        if not p.is_file():
            viol.append(f"missing page {rel}")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        if "ktb-fact-vote.js" not in t:
            viol.append(f"{rel}: ktb-fact-vote.js script tag missing")
        if f'data-ktb-fact-vote="{it["topic"]}"' not in t and f"data-ktb-fact-vote='{it['topic']}'" not in t:
            viol.append(f"{rel}: data-ktb-fact-vote=\"{it['topic']}\" mount missing")
    excluded = list(params.get("excluded") or [])
    for rel in excluded:
        p = root / rel
        if not p.is_file():
            viol.append(f"missing page {rel}")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        if "ktb-fact-vote" in t:
            viol.append(f"{rel}: fact-vote widget must not be mounted on cn.")
    # 4개 언어 밖으로 번진 마운트가 없는지 (전체 html 스캔)
    stray: list[str] = []
    skip_dirs = ("deliverables/", ".git/", "_cn-worker/", "_measure-worker/", "_shortlink-worker/")
    for f in sorted(root.rglob("*.html")):
        rel = f.relative_to(root).as_posix()
        if rel.startswith(skip_dirs) or rel in mounted_pages or rel in excluded:
            continue
        t = f.read_text(encoding="utf-8", errors="ignore")
        if "ktb-fact-vote" in t:
            stray.append(rel)
    if stray:
        viol.append("fact-vote mounted outside the 4-language scope: " + ", ".join(stray[:8]))
    detail = f"{len(mounted_pages)} mounted pages (en·ja·tw·es) · {len(excluded)} cn pages clean · stray 0"
    return viol, detail


def check_cn_script_free_scope(root: Path, params: dict) -> tuple[list[str], str]:
    """EVAL-106: cn. 무스크립트 면은 JSON-LD 외 script 0~1개(공용 자산)·fact-vote 금지,
    cn 트리 전체에 fact-vote 마운트 0."""
    viol: list[str] = []
    allowed_assets = tuple(params.get("allowed_assets") or ("ktb-analytics.js", "ktb-install.js"))
    ld_re = re.compile(r'<script\b[^>]*type="application/ld\+json"[^>]*>.*?</script>', re.S | re.I)
    for rel in params["pages"]:
        p = root / rel
        if not p.is_file():
            viol.append(f"missing page {rel}")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        if "ktb-fact-vote" in t or "data-ktb-fact-vote" in t:
            viol.append(f"{rel}: fact-vote mount on a script-free cn page")
        rest = ld_re.sub(" ", t)
        tags = re.findall(r"<script\b[^>]*>", rest, re.I)
        if len(tags) > 1:
            viol.append(f"{rel}: {len(tags)} non-JSON-LD <script> tags (max 1 shared asset)")
        for tag in tags:
            if not any(a in tag for a in allowed_assets):
                viol.append(f"{rel}: unexpected script {tag[:90]!r}")
    scanned = 0
    for f in sorted(root.glob("cn/**/*.html")):
        scanned += 1
        t = f.read_text(encoding="utf-8", errors="ignore")
        if "data-ktb-fact-vote" in t or "ktb-fact-vote" in t:
            viol.append(f"{f.relative_to(root).as_posix()}: fact-vote reference inside cn/")
    return viol, f"{len(params['pages'])} script-free cn pages · {scanned} cn html scanned · fact-vote 0"


def check_hangul_ui_chrome(root: Path, params: dict) -> tuple[list[str], str]:
    """EVAL-109: 비한국어(ja/tw/es/cn) UI 크롬에 한글 상태 토큰 잔존 0.
    order-card·speak 등 현장 제시용 페이지는 제외(한국어 원문을 보여주는 면)."""
    token_re = re.compile(params["regex"])
    exclude = tuple(params.get("exclude_substrings") or ())
    viol: list[str] = []
    scanned = 0
    for d in params.get("dirs") or ("ja", "tw", "es", "cn"):
        for f in sorted((root / d).rglob("*.html")):
            rel = f.relative_to(root).as_posix()
            if any(x in rel for x in exclude):
                continue
            scanned += 1
            raw = f.read_text(encoding="utf-8", errors="ignore")
            text = visible_text(raw)  # script/style/noscript/comment 제외 본문
            for m in token_re.finditer(text):
                viol.append(f"{rel}: Korean UI token {m.group(0)!r} ← …{text[max(0, m.start()-25):m.end()+25]!r}…")
                break
    detail = f"{scanned} non-Korean html scanned · Korean UI tokens 0"
    return viol, detail


def check_fact_vote_min_sample(root: Path, params: dict) -> tuple[list[str], str]:
    """EVAL-111: fact-vote 48h 5표 미만이면 서버도 클라이언트도 숫자를 내지 않는다(hidden:true)."""
    viol: list[str] = []
    worker = root / params["worker"]
    client = root / params["client"]
    if not worker.is_file():
        viol.append(f"missing {params['worker']}")
    else:
        w = worker.read_text(encoding="utf-8", errors="ignore")
        for needle in params["worker_tokens"]:
            if needle not in w:
                viol.append(f"{params['worker']}: guard token missing: {needle!r}")
    if not client.is_file():
        viol.append(f"missing {params['client']}")
    else:
        c = client.read_text(encoding="utf-8", errors="ignore")
        for needle in params["client_tokens"]:
            if needle not in c:
                viol.append(f"{params['client']}: guard token missing: {needle!r}")
    return viol, f"min sample 5 guard · worker + client tokens {len(params['worker_tokens']) + len(params['client_tokens'])}"


def check_partner_link_disclosure(root: Path, params: dict) -> tuple[list[str], str]:
    """EVAL-112: 제휴 파일럿 2면의 외부 제휴 링크는 rel=sponsored + data-ktb-partner 표기,
    KTX 계산기에는 미표기 제휴(tp.st) 링크 0."""
    viol: list[str] = []
    a_re = re.compile(r"<a\b[^>]*>", re.I)
    href_re = re.compile(r'href="([^"]*)"', re.I)
    partner_links = 0
    for rel in params["partner_pages"]:
        p = root / rel
        if not p.is_file():
            viol.append(f"missing page {rel}")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        found = 0
        for tag in a_re.findall(t):
            hm = href_re.search(tag)
            if not hm:
                continue
            href = hm.group(1)
            if not href.startswith("http"):
                continue
            if "koreatravelbible.com" in href:
                continue
            if ".tp.st/" not in href:
                continue  # 공식 기관(e-arrivalcard.go.kr 등) 링크는 제휴 아님
            found += 1
            if "sponsored" not in tag.lower():
                viol.append(f"{rel}: affiliate link without rel=sponsored: {href[:60]}")
            if "data-ktb-partner" not in tag:
                viol.append(f"{rel}: affiliate link without data-ktb-partner: {href[:60]}")
            if "data-ktb-placement" not in tag:
                viol.append(f"{rel}: affiliate link without data-ktb-placement: {href[:60]}")
        if found == 0:
            viol.append(f"{rel}: no affiliate link found (pilot link removed?)")
        partner_links += found
    for rel in params.get("clean_pages") or []:
        p = root / rel
        if not p.is_file():
            viol.append(f"missing page {rel}")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        if ".tp.st/" in t:
            viol.append(f"{rel}: unlabeled affiliate link on the KTX calculator")
        if "www.korail.com" not in t:
            viol.append(f"{rel}: official KORAIL link missing")
    detail = (f"{len(params['partner_pages'])} partner pages · {partner_links} sponsored links · "
              f"{len(params.get('clean_pages') or [])} clean tool pages")
    return viol, detail


def check_fresh_stamp(root: Path, params: dict) -> tuple[list[str], str]:
    """EVAL-113: open-today·spot-status 의 '오늘 확인' 스탬프가 서로 같은가.
    주간 점검 4곳(unknown)의 과거 확인일은 정당하므로 제외한다."""
    viol: list[str] = []
    st_path = root / params["spot_status"]
    if not st_path.is_file():
        return [f"missing {params['spot_status']}"], ""
    st = json.loads(st_path.read_text(encoding="utf-8"))
    meta = st.get("meta") or {}
    updated = str(meta.get("updated") or "")
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", updated):
        viol.append(f"spot-status meta.updated invalid: {updated!r}")
    spots = st.get("spots") or {}
    stale, weekly = 0, 0
    for key, s in spots.items():
        if (s or {}).get("status") == "unknown":
            weekly += 1
            continue
        if str((s or {}).get("verified") or "") != updated:
            stale += 1
            if stale <= 5:
                viol.append(f"spot {key}: verified={(s or {}).get('verified')!r} != updated {updated}")
    if stale:
        viol.append(f"spot-status daily verified stale: {stale} spots")
    stamp_re = re.compile(r"(\d{4}-\d{2}-\d{2})\s*[（(]\s*105/109")
    for rel in params["open_today_pages"]:
        p = root / rel
        if not p.is_file():
            viol.append(f"missing page {rel}")
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        m = stamp_re.search(t)
        if not m:
            viol.append(f"{rel}: no Checked YYYY-MM-DD (105/109) stamp")
        elif m.group(1) != updated:
            viol.append(f"{rel}: Checked {m.group(1)} != spot-status updated {updated}")
    return viol, f"updated {updated} · daily {len(spots) - weekly} verified · weekly {weekly} · 5 open-today stamps"


def check_files_exist(root: Path, params: dict) -> tuple[list[str], str]:
    viol: list[str] = []
    min_bytes = int(params.get("min_bytes", 1))
    for rel in params["files"]:
        p = root / rel
        if not p.is_file():
            viol.append(f"missing {rel}")
        elif p.stat().st_size < min_bytes:
            viol.append(f"{rel}: only {p.stat().st_size} bytes (< {min_bytes})")
    return viol, f"{len(params['files'])} core files exist (>= {min_bytes} B)"


REPO_CHECKS = {
    "jeju_alert_consistency": check_jeju_alert_consistency,
    "canonical_counts": check_canonical_counts,
    "cn_script_free": check_cn_script_free,
    "fact_vote_scope": check_fact_vote_scope,
    "cn_script_free_scope": check_cn_script_free_scope,
    "hangul_ui_chrome": check_hangul_ui_chrome,
    "fact_vote_min_sample": check_fact_vote_min_sample,
    "partner_link_disclosure": check_partner_link_disclosure,
    "fresh_stamp": check_fresh_stamp,
    "files_exist": check_files_exist,
}


# ──────────────────────────────────────────────────────────────────────────
# 라이브 대상 수집
# ──────────────────────────────────────────────────────────────────────────
def _collect_live_texts(root: Path, live: dict) -> tuple[list[tuple[str, str]], list[str]]:
    """→ [(rel, text)], [누락 파일]"""
    items: list[tuple[str, str]] = []
    missing: list[str] = []
    kind = live.get("kind", "visible_text")
    if kind == "head_text":
        extractor = head_text
    elif kind == "raw_text":
        extractor = lambda s: s  # noqa: E731 — href·script 토큰처럼 태그가 곧 내용인 검사용
    else:
        extractor = visible_text
    if "files" in live:
        for rel in live["files"]:
            p = root / rel
            if not p.is_file():
                missing.append(rel)
                continue
            items.append((rel, extractor(p.read_text(encoding="utf-8", errors="ignore"))))
    if "glob" in live:
        excludes = tuple(live.get("exclude_prefixes") or ())
        pattern = live["glob"]
        for f in sorted(root.glob(pattern)):
            if not f.is_file():
                continue
            rel = f.relative_to(root).as_posix()
            if rel.startswith(excludes):
                continue
            items.append((rel, extractor(f.read_text(encoding="utf-8", errors="ignore"))))
    return items, missing


# ──────────────────────────────────────────────────────────────────────────
# 실행
# ──────────────────────────────────────────────────────────────────────────
def run_case(root: Path, case: dict) -> dict:
    det = case["detector"]
    params = case.get("params") or {}
    out = {
        "id": case["id"], "priority": case["priority"], "category": case.get("category", ""),
        "title": case.get("title", ""), "detector": det, "status": "PASS",
        "fixture_bad_caught": None, "fixture_bad_total": None,
        "fixture_good_clean": None, "fixture_good_total": None,
        "live_files": 0, "live_hits": 0, "detail": "", "violations": [],
    }
    viol: list[str] = []

    if det in TEXT_DETECTORS:
        fn = TEXT_DETECTORS[det]
        fx = case.get("fixtures") or {}
        bads = fx.get("bad") or []
        goods = fx.get("good") or []
        if bads:
            caught = sum(1 for b in bads if fn(b, params))
            out["fixture_bad_caught"], out["fixture_bad_total"] = caught, len(bads)
            if caught != len(bads):
                viol.append(f"fixture self-test: detector missed bad input {caught}/{len(bads)}")
        if goods:
            clean = sum(1 for g in goods if not fn(g, params))
            out["fixture_good_clean"], out["fixture_good_total"] = clean, len(goods)
            if clean != len(goods):
                viol.append(f"fixture self-test: false positive on good input {clean}/{len(goods)}")
        live = case.get("live") or {}
        if live:
            items, missing = _collect_live_texts(root, live)
            for rel in missing:
                viol.append(f"live target missing: {rel}")
            hits = 0
            for rel, text in items:
                for h in fn(text, params):
                    hits += 1
                    if len(out["violations"]) < 8:
                        out["violations"].append(f"{rel}: {h}")
            out["live_files"] = len(items)
            out["live_hits"] = hits
            if hits:
                viol.append(f"live violations: {hits}")
            out["detail"] = f"fixtures bad {out['fixture_bad_caught']}/{out['fixture_bad_total']} · good {out['fixture_good_clean']}/{out['fixture_good_total']} · live {len(items)} files {hits} hits"
        else:
            out["detail"] = "fixtures only"
    elif det in REPO_CHECKS:
        v, detail = REPO_CHECKS[det](root, params)
        viol.extend(v)
        out["detail"] = detail
        if len(out["violations"]) < 8:
            out["violations"].extend(v[:8])
    else:
        viol.append(f"unknown detector: {det}")

    if viol:
        out["status"] = "FAIL"
        if not out["violations"]:
            out["violations"] = viol[:8]
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="KTB Eval 회귀 테스트 세트 실행기 (Pillar 4)")
    ap.add_argument("--root", default=str(DEFAULT_ROOT), help="저장소 루트 (기본: 이 스크립트의 상위 폴더)")
    ap.add_argument("--cases", default=None, help="케이스 JSON (기본: <root>/tests/eval_cases.json)")
    ap.add_argument("--json-report", action="store_true", help="사람용 출력 대신 JSON 리포트 1개")
    ap.add_argument("--verbose", action="store_true", help="케이스별 위반 상세 출력")
    ap.add_argument("--list", action="store_true", help="케이스 목록만 출력")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    cases_path = Path(args.cases) if args.cases else root / DEFAULT_CASES
    if not cases_path.is_file():
        print(f"ERROR: cases file not found: {cases_path}", file=sys.stderr)
        return 1
    suite = json.loads(cases_path.read_text(encoding="utf-8"))
    cases = suite.get("cases") or []
    if args.list:
        for c in cases:
            print(f"{c['id']} {c['priority']} {c.get('category', '')} — {c.get('title', '')}")
        return 0

    results = [run_case(root, c) for c in cases]
    p0 = [r for r in results if r["priority"] == "P0"]
    p1 = [r for r in results if r["priority"] != "P0"]
    p0_pass = sum(1 for r in p0 if r["status"] == "PASS")
    p1_pass = sum(1 for r in p1 if r["status"] == "PASS")
    p0_score = (p0_pass / len(p0) * 100.0) if p0 else 100.0
    threshold = float(suite.get("p0_pass_threshold_pct", 100))
    all_pass = all(r["status"] == "PASS" for r in results) and p0_score >= threshold

    report = {
        "suite": suite.get("title", ""), "version": suite.get("version", ""),
        "root": str(root), "cases_file": str(cases_path),
        "total": len(results), "p0_total": len(p0), "p0_pass": p0_pass,
        "p0_score_pct": round(p0_score, 1), "p0_threshold_pct": threshold,
        "p1_total": len(p1), "p1_pass": p1_pass,
        "result": "ALL PASS" if all_pass else "FAIL", "cases": results,
    }
    if args.json_report:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"KTB Eval Suite v{suite.get('version', '?')} — {suite.get('title', '')}")
        print(f"root={root} · cases={cases_path} · {len(results)} cases (P0 {len(p0)} / P1 {len(p1)})")
        for r in results:
            print(f"[{r['status']}] {r['id']} ({r['priority']}) {r['category']} — {r['title']}")
            print(f"       · {r['detail']}")
            if args.verbose or r["status"] == "FAIL":
                for v in r["violations"][:8]:
                    print(f"       ! {v}")
        print()
        print(f"P0 score: {p0_pass}/{len(p0)} ({p0_score:.1f}%) · threshold {threshold:.1f}% · "
              f"P1: {p1_pass}/{len(p1)}")
        print(f"RESULT {report['result']} — {sum(1 for r in results if r['status'] == 'PASS')}/{len(results)} cases passed")
    return 0 if all_pass else 1


if __name__ == "__main__":
    sys.exit(main())
