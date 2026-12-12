/* KTB pass — the only place the switch lives (2093 A-1, 2094 §5).
   Load this before every other KTB script. Deployment and rollback change
   only these values; no other file is touched to switch modes.

   mode 'off'  : pass UI, banner and pass tab all hidden, site as today,
                 and apiBase is never called even though it is filled in.
   mode 'mock' : no server; localStorage fake state renders every screen.
   mode 'live' : calls apiBase (the ktb-pass Worker). Staging checks use
                 a separate copy with mode 'live'; the shipped tree
                 carried 'off' until the 2096 release — switched to
                 'live' on 2026-12-12 with the four live Creem tiers. */
window.KTB_PASS = {
  mode: 'live',       // 'off' | 'mock' | 'live'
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
