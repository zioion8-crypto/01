#!/usr/bin/env python3
"""KTB 진행 중 실험 현황 · D-day 리포트 — Pillar 3 실측 데이터 폐루프 프레임 (stdlib only).

ops/experiments.json 의 실험 레지스트리를 읽어 기준일(KST) 현재
  · 실험별 D-day(판정까지 남은 일수) · 경과일 · 창 길이
  · 오늘 판정 도래(due) · 기한 초과(overdue) · 예정(scheduled) · 종료(done/dropped)
를 출력한다. GA4/GSC/Cloudflare 시크릿 없이도 즉시 작동하며, 시크릿이 연결되면
같은 레지스트리에 auto=true 측정기를 붙이면 된다.

Usage:
  python3 scripts/experiment_status.py [--root .] [--date YYYY-MM-DD]
                                       [--json] [--fail-on-due]
Exit: 0 정상 / 1 --fail-on-due 로 판정 도래·기한 초과 발견 / 2 레지스트리 스키마 오류
"""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

DEFAULT_ROOT = Path(__file__).resolve().parent.parent
KST = timezone(timedelta(hours=9))
ACTIVE = {"running", "scheduled"}
ALL_STATUS = {"running", "scheduled", "done", "dropped", "paused"}
REQUIRED = ("id", "title", "status", "start_kst", "judge_kst", "metric", "success_criteria",
            "measurement", "canonical_ref")


def _parse_date(v: str) -> date:
    return datetime.strptime(v, "%Y-%m-%d").date()


def validate(suite: dict) -> list[str]:
    errs: list[str] = []
    exps = suite.get("experiments")
    if not isinstance(exps, list) or not exps:
        return ["experiments must be a non-empty list"]
    seen: set[str] = set()
    for i, e in enumerate(exps):
        if not isinstance(e, dict):
            errs.append(f"experiments[{i}] is not an object")
            continue
        eid = e.get("id", f"#{i}")
        for k in REQUIRED:
            if not e.get(k):
                errs.append(f"{eid}: missing required field '{k}'")
        if eid in seen:
            errs.append(f"{eid}: duplicate id")
        seen.add(eid)
        if e.get("status") not in ALL_STATUS:
            errs.append(f"{eid}: status '{e.get('status')}' not in {sorted(ALL_STATUS)}")
        try:
            s = _parse_date(str(e.get("start_kst")))
            j = _parse_date(str(e.get("judge_kst")))
        except Exception as exc:
            errs.append(f"{eid}: bad date ({exc})")
            continue
        if j < s:
            errs.append(f"{eid}: judge_kst {j} is before start_kst {s}")
        wd = e.get("window_days")
        if wd is not None and int(wd) != (j - s).days:
            errs.append(f"{eid}: window_days {wd} != judge-start {(j - s).days}")
        m = e.get("measurement")
        if m is not None and not isinstance(m, dict):
            errs.append(f"{eid}: measurement must be an object")
        elif isinstance(m, dict) and "source" not in m:
            errs.append(f"{eid}: measurement.source missing")
    return errs


def evaluate(e: dict, today: date) -> dict:
    s = _parse_date(e["start_kst"])
    j = _parse_date(e["judge_kst"])
    status = e["status"]
    elapsed = (today - s).days
    days_left = (j - today).days
    if status in {"done", "dropped", "paused"}:
        phase = status
    elif today < s:
        phase = "scheduled"
    elif today < j:
        phase = "running"
    elif today == j:
        phase = "due"
    else:
        phase = "overdue"
    m = e.get("measurement") or {}
    return {
        "id": e["id"], "title": e["title"], "status": status, "phase": phase,
        "start_kst": e["start_kst"], "judge_kst": e["judge_kst"],
        "window_days": int(e.get("window_days", (j - s).days)),
        "elapsed_days": elapsed, "days_left": days_left, "d_day": f"D-{days_left}" if days_left >= 0 else f"D+{-days_left}",
        "metric": e.get("metric", ""), "success_criteria": e.get("success_criteria", ""),
        "measurement_source": m.get("source", ""), "measurement_auto": bool(m.get("auto", False)),
        "canonical_ref": e.get("canonical_ref", ""), "owner": e.get("owner", ""),
        "next_action": e.get("next_action", ""),
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="KTB 실험 현황 · D-day 리포트 (Pillar 3)")
    ap.add_argument("--root", default=str(DEFAULT_ROOT))
    ap.add_argument("--date", default=None, help="기준일 YYYY-MM-DD (기본: 오늘 KST)")
    ap.add_argument("--json", action="store_true", dest="as_json")
    ap.add_argument("--fail-on-due", action="store_true",
                    help="오늘 판정 도래·기한 초과 실험이 있으면 exit 1 (일일 점검 연계용)")
    args = ap.parse_args(argv)

    root = Path(args.root).resolve()
    path = root / "ops" / "experiments.json"
    if not path.is_file():
        print(f"ERROR: experiments registry not found: {path}", file=sys.stderr)
        return 2
    suite = json.loads(path.read_text(encoding="utf-8"))
    errs = validate(suite)
    if errs:
        for e in errs:
            print("SCHEMA ERROR:", e, file=sys.stderr)
        return 2

    today = _parse_date(args.date) if args.date else datetime.now(KST).date()
    rows = [evaluate(e, today) for e in suite["experiments"]]
    due = [r["id"] for r in rows if r["phase"] == "due"]
    overdue = [r["id"] for r in rows if r["phase"] == "overdue"]
    running = [r["id"] for r in rows if r["phase"] == "running"]
    scheduled = [r["id"] for r in rows if r["phase"] == "scheduled"]
    closed = [r["id"] for r in rows if r["phase"] in {"done", "dropped", "paused"}]
    auto_n = sum(1 for r in rows if r["measurement_auto"])

    report = {
        "as_of_kst": today.isoformat(), "registry": "ops/experiments.json",
        "version": suite.get("version", ""), "total": len(rows),
        "running": len(running), "scheduled": len(scheduled),
        "due_today": due, "overdue": overdue, "closed": len(closed),
        "measurement_auto_linked": auto_n,
        "experiments": rows,
    }

    if args.as_json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"KTB 실험 현황 — 기준일 {today.isoformat()} KST · ops/experiments.json v{suite.get('version', '?')} · 전체 {len(rows)}건")
        print(f"진행 {len(running)} · 예정 {len(scheduled)} · 오늘 판정 {len(due)} · 기한 초과 {len(overdue)} · 종료 {len(closed)}")
        print()
        order = {"overdue": 0, "due": 1, "running": 2, "scheduled": 3, "done": 4, "dropped": 5, "paused": 6}
        for r in sorted(rows, key=lambda x: (order.get(x["phase"], 9), x["judge_kst"])):
            tag = {"overdue": "기한초과", "due": "오늘판정", "running": "진행", "scheduled": "예정",
                   "done": "종료", "dropped": "중단", "paused": "일시정지"}.get(r["phase"], r["phase"])
            print(f"[{tag}] {r['id']} · {r['d_day']} (창 {r['window_days']}일 · {r['start_kst']} → {r['judge_kst']} · 경과 {r['elapsed_days']}일)")
            print(f"   · {r['title']}")
            print(f"   · 지표: {r['metric']}")
            print(f"   · 측정: {r['measurement_source']} [자동연동 {'예' if r['measurement_auto'] else '아니오 — 수동 조회'}]")
            if r["next_action"]:
                print(f"   · 판정 시: {r['next_action']}")
            if r["phase"] in {"due", "overdue"}:
                print(f"   · 성공 기준: {r['success_criteria']}")
        print()
        if auto_n == 0:
            print("자동 API 연동: 0건 — GA4/GSC/Cloudflare D1 시크릿 미연결(수동 조회 또는 별도 시크릿 연결 필요).")
        else:
            print(f"자동 API 연동: {auto_n}/{len(rows)}건")
        if due or overdue:
            print("판정 도래:", ", ".join(due + overdue))
        else:
            print("오늘 판정 도래·기한 초과 없음.")
    if args.fail_on_due and (due or overdue):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
