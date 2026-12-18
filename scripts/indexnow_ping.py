#!/usr/bin/env python3
"""IndexNow ping for koreatravelbible.com and cn.koreatravelbible.com.

IndexNow is the free "tell the search engines a page changed" protocol that
Bing, Yandex, Seznam and Naver read. One JSON POST per host is enough; the
engine fetches the key file below to prove the sender owns the host.

What this script does, in order:

  1. checks that the key file is in the repo root and holds exactly the key
     (a key file whose name and body disagree is silently rejected by the API)
  2. optionally waits (--wait) until https://{host}/{key}.txt answers 200 with
     the key, because GitHub Pages needs ~30-60 s to publish a push
  3. collects the URLs to send: the six landing pages of the main host and the
     Chinese root on the cn host, plus every page whose HTML file changed since
     --since (a git revision, usually github.event.before)
  4. POSTs https://api.indexnow.org/indexnow once per host and prints the status

Only the standard library is used, so the GitHub runner needs no install step.

Usage:
  python scripts/indexnow_ping.py                 # core landing URLs only
  python scripts/indexnow_ping.py --since <rev>    # core + pages changed since <rev>
  python scripts/indexnow_ping.py --wait 420       # wait for Pages to publish the key
  python scripts/indexnow_ping.py --dry-run        # print what would be sent

Exit: 0 = every host answered 200/202 (or nothing to send), 1 = a host answered
something else, 3 = the key file is not live yet after --wait.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# The IndexNow key: 32 lowercase hex characters. The file {KEY}.txt sits in the
# repo root and holds nothing but this string. It was already live and in use for
# the 2026-11-30 submission, so it is kept rather than rotated — a new key means
# a new file to publish on both hosts and no benefit for the engines.
KEY = "a4f3eb934b7145b34a871b73105bc968"
KEY_FILE = f"{KEY}.txt"

MAIN_HOST = "koreatravelbible.com"
CN_HOST = "cn.koreatravelbible.com"
ENDPOINT = "https://api.indexnow.org/indexnow"
UA = "KTB-IndexNow/1.0 (+https://koreatravelbible.com/)"

# Always sent, so a fresh deploy re-announces the entries of every edition.
CORE_URLS = {
    MAIN_HOST: ["/", "/en/", "/ja/", "/tw/", "/cn/", "/es/"],
    CN_HOST: ["/"],
}

# Folders that never hold a public page (worker source, CI, drafts).
SKIP_PREFIXES = ("_cn-worker/", "_cn-worker", ".github/", ".github", "drafts/", "handoffs/", "node_modules/")

LIMIT = 10000  # API cap per request

# Daily data files render into shared screens, so a JSON-only dawn deploy
# (spots / closures / alerts) still has public URLs worth re-announcing:
# the five nearby editions and the alerts page. Added 2026-12-18 when the
# ping was wired into the deploy workflow (.github/workflows/indexnow.yml).
DATA_URLS = {
    MAIN_HOST: ["/hub/nearby/", "/hub/nearby/ja/", "/hub/nearby/tw/",
                "/hub/nearby/es/", "/alerts/"],
    CN_HOST: ["/hub/nearby/cn/"],
}


def url_for(path: str) -> str | None:
    """Map a repo path to the URL a search engine should re-crawl."""
    p = path.strip()
    while p.startswith("./"):
        p = p[2:]
    p = p.lstrip("/")
    if not p:
        return None
    if p.startswith(SKIP_PREFIXES):
        return None
    if not (p.endswith(".html") or p.endswith("/")):
        return None

    if p in ("index.html", "index.htm"):
        return f"https://{MAIN_HOST}/"

    # /cn/... is the Simplified Chinese edition, whose canonical host is cn.
    if p.startswith("cn/"):
        rest = p[3:]
        if rest in ("", "index.html", "index.htm"):
            rest = ""
        elif rest.endswith("index.html"):
            rest = rest[: -len("index.html")]
        return f"https://{CN_HOST}/{rest}"

    if p.endswith("index.html"):
        p = p[: -len("index.html")]

    # The Simplified-Chinese edition of a shared hub screen lives outside /cn/ but is
    # canonically served by the cn host (see _cn-worker/worker.js), so send it there.
    # /hub/booking/cn/ joined the list on 2026-12-15 with the booking hub's five
    # static addresses.
    if p in ("hub/nearby/cn/", "hub/booking/cn/"):
        return f"https://{CN_HOST}/{p}"
    return f"https://{MAIN_HOST}/{p}"


def changed_paths(since: str) -> list[str]:
    """Files added/copied/modified/renamed between `since` and HEAD."""
    if not since or not since.strip("0"):
        return []  # new branch or shallow checkout: nothing to diff against
    try:
        out = subprocess.run(
            ["git", "diff", "--name-only", "--diff-filter=ACMR", since, "HEAD"],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=True,
        ).stdout
    except (subprocess.CalledProcessError, FileNotFoundError) as exc:
        print(f"  ! git diff against {since[:12]} failed ({exc}); sending core URLs only")
        return []
    return [line for line in out.splitlines() if line.strip()]


def collect(since: str) -> dict[str, list[str]]:
    """host -> ordered, de-duplicated URL list (core first)."""
    per_host: dict[str, list[str]] = {h: [f"https://{h}{u}" for u in urls] for h, urls in CORE_URLS.items()}
    paths = changed_paths(since)
    if any(p.startswith("hub/data/") and p.endswith(".json") for p in paths):
        for host, urls in DATA_URLS.items():
            for u in urls:
                full = f"https://{host}{u}"
                if full not in per_host[host]:
                    per_host[host].append(full)
    for path in paths:
        url = url_for(path)
        if not url:
            continue
        host = url.split("/")[2]
        per_host.setdefault(host, [])
        if url not in per_host[host]:
            per_host[host].append(url)
    return {h: urls[:LIMIT] for h, urls in per_host.items() if urls}


def key_file_is_live(host: str, timeout: float = 10.0) -> bool:
    url = f"https://{host}/{KEY_FILE}"
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Cache-Control": "no-cache"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as res:
            return res.status == 200 and res.read().decode(errors="replace").strip() == KEY
    except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
        return False


def wait_for_key(hosts: list[str], seconds: int) -> bool:
    """Poll the key file on each host until every one serves it, or time runs out."""
    if seconds <= 0:
        return True
    deadline = time.monotonic() + seconds
    pending = list(hosts)
    while pending:
        for host in list(pending):
            if key_file_is_live(host):
                print(f"  · key file live on {host}")
                pending.remove(host)
        if not pending:
            return True
        if time.monotonic() >= deadline:
            for host in pending:
                print(f"  ! key file not live on {host} after {seconds}s")
            return False
        time.sleep(10)
    return True


def send(host: str, urls: list[str]) -> tuple[int, str]:
    payload = {
        "host": host,
        "key": KEY,
        "keyLocation": f"https://{host}/{KEY_FILE}",
        "urlList": urls,
    }
    body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT,
        data=body,
        method="POST",
        headers={"Content-Type": "application/json; charset=utf-8", "User-Agent": UA},
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as res:
            return res.status, res.read().decode(errors="replace")
    except urllib.error.HTTPError as exc:
        return exc.code, exc.read().decode(errors="replace")
    except urllib.error.URLError as exc:
        return 0, str(exc.reason)


def main() -> int:
    ap = argparse.ArgumentParser(description="Send changed URLs to IndexNow.")
    ap.add_argument("--since", default="", help="git revision to diff against (usually github.event.before)")
    ap.add_argument("--wait", type=int, default=0, metavar="SECONDS", help="wait for the key file to be live")
    ap.add_argument("--dry-run", action="store_true", help="print the payloads instead of sending")
    args = ap.parse_args()

    local_key = ROOT / KEY_FILE
    if not local_key.is_file() or local_key.read_text(encoding="utf-8").strip() != KEY:
        print(f"! {KEY_FILE} is missing from the repo root or does not hold the key")
        return 1

    targets = collect(args.since)
    print(f"IndexNow: {sum(len(v) for v in targets.values())} URL(s) for {len(targets)} host(s)")
    for host, urls in targets.items():
        print(f"  {host}: {len(urls)} → {', '.join(urls[6:] if host == MAIN_HOST else urls[1:]) or '(core only)'}")

    if args.dry_run:
        for host, urls in targets.items():
            print(json.dumps({"host": host, "key": KEY, "keyLocation": f"https://{host}/{KEY_FILE}", "urlList": urls}, ensure_ascii=False))
        return 0

    # The API verifies the key by fetching keyLocation, so give Pages its minute.
    if not wait_for_key(list(targets), args.wait):
        return 3

    failed = False
    for host, urls in targets.items():
        status, text = send(host, urls)
        ok = status in (200, 202)
        note = {200: "OK — received", 202: "accepted (key not validated yet)", 400: "bad request",
                403: "key not valid", 422: "URLs do not belong to this host",
                429: "too many requests"}.get(status, "")
        print(f"  POST {host} → HTTP {status} {note}".rstrip())
        if text:
            print(f"    {text.strip()[:300]}")
        failed = failed or not ok
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
