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
   39 Korean lines, every tool and the 109-pin .kml are free with no sign-up, so
   the switch is back to 'off'. Nothing is deleted: the Worker, its KV data and the
   four Creem products stay as they are, dormant, and rollback is this one value. */
window.KTB_PASS = {
  mode: 'off',        // 'off' | 'mock' | 'live'
  apiBase: 'https://ktb-pass.zioion8.workers.dev', // ktb-pass Worker (2094 §1)
  mockState: 'active', // mock only: purchased|active|expiring|expired|lifetime|purchaseExpired
  /* Creem LIVE checkout links, 4 tiers (2096 §4.2). No discount code.
     Live since 2026-12-12 (2096: the PM flipped the mode at release). */
  checkoutUrls: {
    '24h': 'https://www.creem.io/payment/prod_4DZZvoY3E5cIU5RdQCbFaV',
    '72h': 'https://www.creem.io/payment/prod_2oLSTfGdGMXq5vryOHTvOo',
    '7d': 'https://www.creem.io/payment/prod_2HXqrS7CNPesKZrEXefVbn',
    lifetime: 'https://www.creem.io/payment/prod_5eun75wtZuDTFXnUTBqepg'
  },
  supportUrl: ''      // customer-support link for purchaseExpired
};
