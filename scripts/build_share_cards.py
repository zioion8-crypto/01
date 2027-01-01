#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""1-card PNG share cards (group chat / stories / notes) — static, 1080x1350.

Three pre-rendered Simplified / Traditional Chinese cards that anyone can save
and forward without a link:

  assets/share-cards/cny-2027-seoul-cn.png   (cn  /near/seoul/seoul-open-seollal/)
  assets/share-cards/cny-2027-seoul-tw.png   (tw  /near/seoul/seoul-open-seollal/)
  assets/share-cards/cju-jeju-cn.png         (cn. /alerts/ + /near/jeju/ — script-free host)

Playwright renders a self-contained HTML card (local Noto Sans SC, the Seori
logo from assets/) at 1080x1350. Facts come from the 2027-01-01 checked pages:

  * Seollal 2027: China's holiday 2/5-13 (9 days), Korea's break 2/6-9
    (4 days), Korea back to weekdays 2/10-13, Gyeongbokgung·Jongmyo closed
    on 2/10 (substitute holiday), 9 verified places open on 2/7 (old lunar
    new year day), 7 verified closed.
  * Jeju (CJU): the 3-step card from scripts/cju_cancel_card.py, no live
    counts (a static file must not go stale) — the live board stays on the
    alerts page the card points to.

Copy rules: no 圣经/聖經, no G2N, no Korean text on the card (the cancelled
flight step keeps a plain 航班取消证明 / 航班取消證明), one small AI line.
"""
import argparse
import os
import socketserver
import sys
import threading
import functools
import http.server

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
WS = os.path.abspath(os.path.join(ROOT, "..", ".."))  # /workspace (fonts, repo)
OUT_DIR = os.path.join(ROOT, "assets", "share-cards")
EXE = "/workspace/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome"
LOGO = "work/01/assets/seori-logo.png"  # relative to /workspace
FONT_REG = ".fonts/NotoSansSC-Regular.otf"
FONT_BOLD = ".fonts/NotoSansSC-Bold.otf"

CSS = """
@font-face{font-family:'SC';font-weight:400;src:url('__BASE__/%s')}
@font-face{font-family:'SC';font-weight:700;src:url('__BASE__/%s')}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1350px}
body{background:#FFE9DA;font-family:'SC',sans-serif;color:#2B211B;-webkit-font-smoothing:antialiased}
.paper{position:absolute;left:30px;top:30px;width:1020px;height:1290px;border-radius:52px;
  background:radial-gradient(720px 420px at 100%% 0%% ,#FFE1CF 0%%,rgba(255,225,207,0) 62%%),
             linear-gradient(180deg,#FFFCF9 0%%,#FFF5EC 100%%);
  border:2px solid #F5CFBA;box-shadow:0 18px 50px rgba(170,90,50,.15);overflow:hidden}
.paper:after{content:"";position:absolute;left:0;top:0;width:100%%;height:14px;
  background:linear-gradient(90deg,#F0643C 0%%,#FF9A6B 55%%,#FFC7A6 100%%)}
.in{position:absolute;left:64px;top:58px;width:892px;height:1174px}
.top{display:flex;align-items:center;gap:20px}
.logo{width:92px;height:92px;border-radius:50%%;object-fit:cover;border:4px solid #fff;
  box-shadow:0 4px 14px rgba(170,90,50,.22);background:#FAF3EA}
.brand b{display:block;font-size:36px;font-weight:700;line-height:1.1;letter-spacing:.01em}
.brand span{display:block;font-size:21px;font-weight:400;color:#8C6F5C;margin-top:5px;letter-spacing:.04em}
.pill{margin-left:auto;padding:10px 24px;border-radius:999px;background:#FFF;border:2px solid #F5CFBA;
  font-size:26px;font-weight:700;color:#C6431B;letter-spacing:.02em}
.kick{margin-top:34px;font-size:29px;font-weight:700;color:#C6431B;letter-spacing:.06em}
h1{margin-top:12px;font-size:79px;line-height:1.14;font-weight:700;letter-spacing:-.01em;color:#2B211B}
.lead{margin-top:16px;font-size:29px;line-height:1.5;color:#5E4A3D}
.bar{margin-top:28px;border:2px solid #F3C9B2;border-radius:30px;background:#FFFBF7;overflow:hidden}
.bar .r{display:flex;align-items:center;gap:14px;padding:15px 26px;border-top:1.5px solid #F8DDCC;font-size:28px;line-height:1.3}
.bar .r:first-child{border-top:none}
.bar .l{font-weight:700;color:#3A2B22;flex:1 1 auto}
.bar .d{font-size:38px;font-weight:700;color:#D9481F;letter-spacing:.01em;white-space:nowrap}
.bar .n{font-size:24px;font-weight:700;color:#fff;background:#F0643C;border-radius:999px;padding:4px 14px;white-space:nowrap}
.bar .s{font-size:24px;font-weight:400;color:#7A6455;white-space:nowrap}
.bar .r.warm{background:#FFF3EA}
.bar .r.warm .l{color:#B3401A}
.bar .r.shut .l{color:#B3401A}
.fact{margin-top:22px;display:flex;align-items:center;gap:22px;padding:20px 26px;border-radius:30px;
  background:linear-gradient(100deg,#FFF1E6 0%%,#FFE7D8 100%%);border:2px solid #F7CDB5}
.fact .num{display:flex;align-items:baseline;gap:4px;min-width:150px}
.fact .num b{font-size:96px;line-height:.96;font-weight:700;color:#D9481F;letter-spacing:-.02em}
.fact .num i{font-style:normal;font-size:32px;font-weight:700;color:#B3401A}
.fact .ft{font-size:31px;font-weight:700;line-height:1.28;color:#3A2B22}
.fact .fs{margin-top:5px;font-size:23px;line-height:1.4;color:#6E5747}
.lists{margin-top:18px;font-size:24.5px;line-height:1.55;color:#4A3A30}
.lists div{display:flex;gap:12px;padding:7px 4px}
.lists .k{flex:0 0 auto;font-weight:700;border-radius:8px;padding:1px 10px;height:36px;line-height:34px;font-size:21px;margin-top:1px}
.lists .open .k{background:#E4F2E9;color:#22603F}
.lists .closed .k{background:#F3E7DF;color:#8A4B2A}
.foot{position:absolute;left:64px;width:892px;bottom:32px}
.foot .hr{height:2px;background:#F5D4BF;margin-bottom:16px}
.foot .url{display:flex;align-items:baseline;gap:10px;white-space:nowrap}
.foot .url b{font-size:34px;font-weight:700;color:#C2410C;letter-spacing:.005em}
.foot .url span{font-size:22px;font-weight:400;color:#8D7869;letter-spacing:.01em}
.foot .ai{margin-top:7px;font-size:20.5px;font-weight:400;color:#8D7869;letter-spacing:.01em}
/* the CJU 3-step card */
.steps{margin-top:20px;display:flex;flex-direction:column;gap:11px}
.step{display:flex;gap:18px;padding:14px 22px;border-radius:26px;background:#FFFBF7;border:2px solid #F3C9B2}
.step .no{flex:0 0 auto;width:54px;height:54px;border-radius:50%%;background:#F0643C;color:#fff;
  font-size:30px;font-weight:700;display:flex;align-items:center;justify-content:center;margin-top:2px}
.step .t{font-size:31px;font-weight:700;line-height:1.3;color:#2B211B}
.step .x{margin-top:6px;font-size:24.5px;font-weight:400;line-height:1.5;color:#5B4A3F}
.alert{margin-top:14px;display:flex;align-items:center;gap:14px;padding:14px 24px;border-radius:22px;
  background:#FFF1E6;border:2px solid #F7CDB5;font-size:27px;font-weight:700;color:#B3401A;line-height:1.35}
.alert span{font-weight:400;font-size:23px;color:#6E5747}
""" % (FONT_REG, FONT_BOLD)

HEAD = ("<div class='paper'><div class='in'>"
        "<div class='top'><img class='logo' src='__BASE__/%s'>"
        "<div class='brand'><b>%s</b><span>Korea Travel Bible</span></div>"
        "<div class='pill'>%s</div></div>"
        "<div class='kick'>%s</div><h1>%s</h1><div class='lead'>%s</div>")

FOOT = ("</div><div class='foot'>"
        "<div class='hr'></div><div class='url'><b>%s</b><span>%s</span></div>"
        "<div class='ai'>%s</div></div></div>")

CNY = {
    "cn": dict(
        logo=LOGO, pill="2027 春节", kick="2027 春节 · 首尔", h1="春节来首尔<br>哪天开门？",
        lead="中国春节放假 9 天，韩国连休只到 2 月 9 日 — 出发前看这一张。",
        rows=[
            ("🇨🇳 中国春节假期", "<span class='d'>2/5–13</span><span class='n'>9天</span>", ""),
            ("🇰🇷 韩国连休", "<span class='d'>2/6–9</span><span class='n'>4天</span>", ""),
            ("2/10–13 韩国恢复平日", "", "<span class='s'>百货·银行·政府正常上班</span>"),
            ("2/10 景福宫·宗庙休馆", "", "<span class='s'>2/11 起照常开放</span>"),
        ],
        fh="2月7日（旧正月当天）首尔开放",
        fs="已核实 66 处中：9 处开放 · 7 处休馆",
        open="景福宫 · 宗庙 · 德寿宫 · 广藏市场 · 星院图书馆 等 9 处",
        closed="国立中央博物馆 · Leeum · MMCA 首尔 · DDP · 南大门市场 等 7 处",
        url=("cn.koreatravelbible.com", "/near/seoul/seoul-open-seollal/"),
        ai="AI 辅助整理 · 已核对官方公告 · 2027-01-01 KST",
        unit="处", open_k="开放", closed_k="休馆",
    ),
    "tw": dict(
        logo=LOGO, pill="2027 春節", kick="2027 春節 · 首爾", h1="春節來首爾<br>哪天開門？",
        lead="中國春節放假 9 天，韓國連休只到 2 月 9 日 — 出發前看這一張。",
        rows=[
            ("🇨🇳 中國春節假期", "<span class='d'>2/5–13</span><span class='n'>9天</span>", ""),
            ("🇰🇷 韓國連休", "<span class='d'>2/6–9</span><span class='n'>4天</span>", ""),
            ("2/10–13 韓國恢復平日", "", "<span class='s'>百貨·銀行·政府正常上班</span>"),
            ("2/10 景福宮·宗廟休館", "", "<span class='s'>2/11 起照常開放</span>"),
        ],
        fh="2月7日（舊正月當天）首爾開放",
        fs="已查證 66 處中：9 處開放 · 7 處休館",
        open="景福宮 · 宗廟 · 德壽宮 · 廣藏市場 · 星院圖書館 等 9 處",
        closed="國立中央博物館 · Leeum · MMCA 首爾 · DDP · 南大門市場 等 7 處",
        url=("koreatravelbible.com", "/tw/near/seoul/seoul-open-seollal/"),
        ai="AI 輔助整理 · 已核對官方公告 · 2027-01-01 KST",
        unit="處", open_k="開放", closed_k="休館",
    ),
}

CJU_CN = dict(
    logo=LOGO, pill="CJU", kick="济州机场（CJU）· 航班取消时",
    h1="航班取消了？<br>先别急着去机场",
    lead="遇到航班取消，照这 3 步走。",
    steps=[
        ("出发前先查官方航班看板与航空公司 App",
         "前往机场前，先在韩国机场公社（KAC）济州机场看板或航空公司 App 再次确认自己的航班号。"
         "确认航班前，不要直接前往机场。"),
        ("改签，并索取航班取消证明",
         "当天没有替代航班时，请向航空公司索取「航班取消证明」。与酒店协商延住或免除取消费、"
         "申请旅游保险理赔时都要出示。"),
        ("前往市区与天气注意",
         "强风注意报与中山间大雪注意报发布中：汉拏山与中山间道路请小心。市区可乘公交、Kakao T、支付宝。"
         "紧急电话 119（急救・消防）· 112（警察）· 1330（旅游翻译 07:00–24:00）。"),
    ],
    alert="实时航班看板 · 今日取消与延误数，每天更新",
    url=("cn.koreatravelbible.com", "/alerts/"),
    ai="AI 辅助整理 · 以官方公告为准 · 首尔攻略",
)


def cny_html(lang):
    y = CNY[lang]
    rows = []
    for i, (l, right, extra) in enumerate(y["rows"]):
        cls = "r" if i < 2 else ("r warm" if i == 2 else "r shut")
        rows.append("<div class='%s'><span class='l'>%s</span>%s</div>" % (cls, l, right + extra))
    body = (HEAD % (LOGO, "首尔攻略" if lang == "cn" else "首爾攻略", y["pill"], y["kick"], y["h1"], y["lead"])
            + "<div class='bar'>" + "".join(rows) + "</div>"
            + "<div class='fact'><div class='num'><b>9</b><i>%s</i></div>"
              "<div><div class='ft'>%s</div><div class='fs'>%s</div></div></div>" % (y["unit"], y["fh"], y["fs"])
            + "<div class='lists'>"
              "<div class='open'><span class='k'>%s</span><span>%s</span></div>" % (y["open_k"], y["open"])
            + "<div class='closed'><span class='k'>%s</span><span>%s</span></div>" % (y["closed_k"], y["closed"])
            + "</div>"
            + FOOT % (y["url"][0], y["url"][1], y["ai"]))
    return ("<!doctype html><html lang='%s'><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>"
            % ("zh-CN" if lang == "cn" else "zh-Hant", CSS, body))


def cju_html():
    y = CJU_CN
    steps = "".join(
        "<div class='step'><div class='no'>%d</div><div><div class='t'>%s</div><div class='x'>%s</div></div></div>"
        % (i, t, x) for i, (t, x) in enumerate(y["steps"], 1))
    body = (HEAD % (LOGO, "首尔攻略", y["pill"], y["kick"], y["h1"], y["lead"])
            + "<div class='steps'>" + steps + "</div>"
            + "<div class='alert'>%s</div>" % y["alert"]
            + FOOT % (y["url"][0], y["url"][1], y["ai"]))
    return ("<!doctype html><html lang='zh-CN'><head><meta charset='utf-8'><style>%s</style></head><body>%s</body></html>"
            % (CSS, body))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=OUT_DIR)
    ap.add_argument("--only", default=None, help="job-name suffix: seoul-cn | seoul-tw | jeju-cn")
    a = ap.parse_args()

    def serve():
        handler = functools.partial(http.server.SimpleHTTPRequestHandler, directory=WS)
        socketserver.TCPServer.allow_reuse_address = True
        httpd = socketserver.TCPServer(("127.0.0.1", 0), handler)
        threading.Thread(target=httpd.serve_forever, daemon=True).start()
        return httpd

    os.makedirs(a.out, exist_ok=True)
    tmpdir = os.path.join(WS, ".tmp-sharecard")
    os.makedirs(tmpdir, exist_ok=True)
    httpd = serve()
    base = "http://127.0.0.1:%d" % httpd.server_address[1]
    jobs = [("cny-2027-seoul-cn", cny_html("cn")),
            ("cny-2027-seoul-tw", cny_html("tw")),
            ("cju-jeju-cn", cju_html())]
    if a.only:
        jobs = [j for j in jobs if j[0].endswith(a.only)]

    cdeps = ":".join([
        "/workspace/work-tmp/tablibs/root/usr/lib/x86_64-linux-gnu",
        "/workspace/.cache/apt/libs/usr/lib/x86_64-linux-gnu",
        "/workspace/work/renderlibs/x_deps2/usr/lib/x86_64-linux-gnu",
        "/workspace/work/renderlibs/x_deps/usr/lib/x86_64-linux-gnu",
        "/workspace/work/renderlibs/x_nspr/usr/lib/x86_64-linux-gnu",
        "/workspace/work/renderlibs/x_nss/usr/lib/x86_64-linux-gnu",
    ])
    os.environ["LD_LIBRARY_PATH"] = cdeps + ((":" + os.environ["LD_LIBRARY_PATH"])
                                               if os.environ.get("LD_LIBRARY_PATH") else "")
    from playwright.sync_api import sync_playwright
    made = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=EXE,
                              args=["--no-sandbox", "--disable-dev-shm-usage", "--disable-gpu"])
        ctx = b.new_context(viewport={"width": 1080, "height": 1350}, device_scale_factor=1)
        for name, html in jobs:
            hp = os.path.join(tmpdir, name + ".html")
            with open(hp, "w", encoding="utf-8") as f:
                f.write(html.replace("__BASE__", base))
            pg = ctx.new_page()
            errs = []
            pg.on("pageerror", lambda e: errs.append(str(e)))
            pg.goto("http://127.0.0.1:%d/.tmp-sharecard/%s.html" % (httpd.server_address[1], name),
                    wait_until="load")
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(300)
            # measure content overflow inside the card
            m = pg.evaluate("""() => {
              const inEl = document.querySelector('.in'); if (!inEl) return {};
              const r = inEl.getBoundingClientRect();
              let maxB = 0; inEl.querySelectorAll('*').forEach(e => { const q = e.getBoundingClientRect();
                if (q.height > 0) maxB = Math.max(maxB, q.bottom); });
              return {inBottom: Math.round(r.bottom), maxBottom: Math.round(maxB),
                      docW: document.documentElement.scrollWidth, docH: document.documentElement.scrollHeight};
            }""")
            outp = os.path.join(a.out, name + ".png")
            pg.screenshot(path=outp, clip={"x": 0, "y": 0, "width": 1080, "height": 1350})
            pg.close()
            made.append(outp)
            print(name, "->", outp, m, "errs", errs)
        b.close()
    httpd.shutdown()
    print("built", len(made))


if __name__ == "__main__":
    sys.exit(main())
