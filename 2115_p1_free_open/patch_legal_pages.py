#!/usr/bin/env python3
"""2026-12-14 P1 (#111224) — about, terms, thanks and the cheat sheet.

Four pages still described the paid passes as live products: the About page sold them,
the Terms priced them and defined what a pass opens, /thanks/ greeted a buyer, and the
Simplified Chinese cheat sheet carried a 24-hour-pass upsell and a pass price line.
The passes are dormant now (the products exist in Creem, nothing on the site sells
them), so each page says what is true and keeps its refund terms for the paid PDF
guides, which are still sold.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KML = "/free/Korea_Local_Guide_Spots_109.kml"

ABOUT = [
 ("the 72-hour pass and the guide are the only paid products and they change nothing about what is recommended. The 109 pins are re-checked daily (all 109 verified: the 100 pins with a single operating record every morning, the 9 street-level anchors on a weekly pass)",
  "the paid PDF guides are the only products sold and they change nothing about what is recommended. The 109 pins are re-checked daily (all 109 verified: 101 pins with a single operating record every morning, the 8 street-level anchors weekly)"),
 ("The 109 places in the 72-hour pass are re-checked every day: the 100 pins with a single operating record every morning, the 9 street-level anchors on a weekly pass because they have none.",
  "The 109 places are re-checked every day: 101 pins with a single operating record every morning, the 8 street-level anchors weekly because they have none."),
 ("<li><strong>Optional paid passes.</strong> Four passes, sold through Creem: 24 hours ($2.99), 72 hours ($4.99), 7 days ($6.99) and lifetime ($19.99). Each one opens all 109 places in the browser — full entries (hours, the queue, the photo spot, how to pay) — and the 109-pin map file (.kml) downloads with one tap; no discount code, tax included. The clock starts when you tap “Start using”. The free tools stay free, and the free preview map (9 places) needs no email.</li>",
  "<li><strong>Everything on the site is free — no pass, no account, no payment.</strong> As of 14 December 2026 all 109 places open in full in the browser (hours, the queue, the photo spot, how to pay), with the 39 Korean lines and every tool, and the 109-pin map file (.kml) downloads with one tap: <a href=\"" + KML + "\">the map file</a>. The time passes that used to sell this content are no longer sold; the paid PDF guides are separate products and are unaffected.</li>"),
]

TERMS = [
 ("<p>Pricing is clearly displayed on each product page prior to checkout (for example, the 24-hour pass at $2.99 USD, the 72-hour pass at $4.99 USD, the 7-day pass at $6.99 USD and the Lifetime pass at $19.99 USD). All payments and applicable taxes are processed by our authorized Merchant of Record.</p>",
  "<p>Pricing is clearly displayed on each product page prior to checkout (for example, the Seoul guide PDF at $6.99 USD). All payments and applicable taxes are processed by our authorized Merchant of Record. The web app itself — all 109 places, the 39 Korean lines, every tool and the 109-pin map file — is free and is not sold: the time passes described in earlier versions of these terms have not been sold since 14 December 2026.</p>"),
 ("<p>A pass opens the pass-gated part of the Korea Travel Bible web app: the full entry for each of the 109 places (hours, the queue at the hour you go, the photo spot, how to pay with a card issued outside Korea), the 1-, 3- and 7-day route built from your saved places, the map file of the 109 pins (<code>.kml</code>) and the 39 Korean emergency cards. The free part of the site — the 7 preview places, the calculators, the Korean order card and the blog — stays free and is not sold as part of a pass.</p>",
  "<p>The web app is free in full: the entry for each of the 109 places (hours, the queue at the hour you go, the photo spot, how to pay with a card issued outside Korea), the 1-, 3- and 7-day route built from your saved places, the map file of the 109 pins (<code>.kml</code>) and the 39 Korean emergency cards. Nothing on the site requires an account or a payment. What we still sell are the PDF guides (the Seoul guide and the Korea + Japan dual-trip pack); their own product pages carry the price, and section 5 governs refunds on them.</p>"),
 ("<p><strong>The clock starts when you press “Start using”, not when you pay.</strong> A 24-hour, 72-hour or 7-day pass runs for that many hours from the moment you start it, and you can undo a start within 10 minutes. A pass you have bought but not started can be started at any time within 365 days of the purchase; after 365 days it can no longer be started, and if that happens to you, write to <a href=\"mailto:support@koreatravelbible.com\">support@koreatravelbible.com</a> and we will look at your case.</p>",
  "<p><strong>Passes bought before 14 December 2026.</strong> A time pass bought earlier still opens what it opened, and its clock still starts when you press “Start using”, not when you paid: a 24-hour, 72-hour or 7-day pass runs for that many hours from the moment you start it, and a start can be undone within 10 minutes. A pass bought but never started can be started within 365 days of the purchase; after that, write to <a href=\"mailto:support@koreatravelbible.com\">support@koreatravelbible.com</a> and we will look at your case. Because the same content is now free to everyone, a pass bought earlier is not refundable on the ground that it became free.</p>"),
 ("<p><strong>What “Lifetime” covers.</strong> The Lifetime pass is a one-time payment for continued access to the pass-gated content above, without a start date and without a fixed end date:",
  "<p><strong>What a “Lifetime” pass bought earlier covers.</strong> It was a one-time payment for continued access to the content that was pass-gated at the time, without a start date and without a fixed end date:"),
]

CHEAT = [
 ('<p class="up"><b>深度版（付费，含税，支付宝/卡/Apple Pay）：</b>',
  '<p class="up"><b>全部免费（不用通行证、不用注册）：</b>'),
 ("<p>24-hour pass ($2.99 · all 109 places for 24 hours) · 72-hour pass ($4.99 · all 109 places for 72 hours) · 7-day pass ($6.99 · all 109 places for 7 days) · Instant digital delivery · Support:",
  "<p>All 109 places, the 39 Korean lines and every tool are free (no pass, no account) · 109-pin map file (.kml), free download · Paid PDF guides, instant delivery · Support:"),
 ("数字商品与72 小时通行证由 Creem 销售。", "数字 PDF 指南由 Creem 销售。"),
 ("本站免费，靠的是自选的 24 小时通行证（$2.99 起）与标示为赞助的联盟链接。", "本站免费，靠的是标示为赞助的联盟链接。"),
]

THANKS = [
 ('<meta name="description" content="Thank you. Your Korea Travel Bible pass is ready to start.">',
  '<meta name="description" content="Thank you. Everything on Korea Travel Bible is free — all 109 places, the 39 lines and the 109-pin map file.">'),
 ("<p><b>Your pass opens right away</b> — the clock starts only when you tap “Start using”, so buying before the trip wastes no time. Keep this page or your Creem receipt email to come back.</p>",
  "<p><b>Everything is open</b> — all 109 places, the 39 Korean lines, every tool and the 109-pin map file are free, with no account. If you bought a time pass earlier, it still runs as it did; nothing else is needed to use the site.</p>"),
 ('<a href="/free/">Free preview map — 9 places</a>',
  '<a href="' + KML + '" download="Korea_Local_Guide_Spots_109.kml">The 109-pin map file (.kml) — free</a>'),
]


def main() -> int:
    for rel, pairs in (("about.html", ABOUT), ("terms.html", TERMS),
                       ("cheat-sheet/index.html", CHEAT), ("thanks/index.html", THANKS)):
        p = ROOT / rel
        s = p.read_text(encoding="utf-8")
        miss = []
        for a, b in pairs:
            if a in s:
                s = s.replace(a, b)
            else:
                miss.append(a[:60])
        p.write_text(s, encoding="utf-8")
        print(rel, "unmatched:", len(miss))
        for m in miss:
            print("   ", m)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
