/* KTB pass — the only place the switch lives (2093 A-1, 2094 §5).
   Load this before every other KTB script. Deployment and rollback change
   only these values; no other file is touched to switch modes.

   mode 'off'  : pass UI, banner and pass tab all hidden, site as today,
                 and apiBase is never called even though it is filled in.
   mode 'mock' : no server; localStorage fake state renders every screen.
   mode 'live' : calls apiBase (the ktb-pass Worker). Staging checks use
                 a separate copy with mode 'live'; the shipped tree
                 carried 'off' until the 2096 release — switched to
                 'live' on 2026-12-12 with the four live Creem tiers.

   2026-12-14 P1 (#111224): the chairman ended the paywall. All 109 places, the
   39 Korean phrases, every tool and the 109-pin .kml are free with no sign-up, so
   the switch is back to 'off'. Nothing is deleted: the Worker, its KV data and the
   four Creem products stay as they are, dormant, and rollback is this one value.

   2026-12-17 (audit no. 10): the four LIVE checkout links are gone from this file.
   It is fetched publicly, and with the switch 'off' the URLs were still readable
   there — they contradicted the all-free site. The Creem products stay dormant in
   the dashboard; a rollback pastes fresh links back into checkoutUrls. */
window.KTB_PASS = {
  mode: 'off',        // 'off' | 'mock' | 'live'
  apiBase: 'https://ktb-pass.zioion8.workers.dev', // ktb-pass Worker (2094 §1)
  mockState: 'active', // mock only: purchased|active|expiring|expired|lifetime|purchaseExpired
  /* 4 tiers (2096 §4.2), no discount code. Emptied 2026-12-17: the site is all free,
     so no checkout link is shipped. An empty tier keeps its button hidden/disabled
     in the pass UI, and the day-plan CTA drops the link and falls back to /#free-guides. */
  checkoutUrls: {
    '24h': '',
    '72h': '',
    '7d': '',
    lifetime: ''
  },
  supportUrl: ''      // customer-support link for purchaseExpired
};
