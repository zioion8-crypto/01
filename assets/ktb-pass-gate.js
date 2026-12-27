/* Pass boundary for speak / day-route / nearby (2094 C, 2091 A-3).

   2026-12-14 P1 (#111224) — this file no longer gates anything. The chairman ended
   the paywall: all 109 places, the 39 Korean phrases and every tool are free with no
   sign-up and no payment, so hiding a card or printing a "free preview ends here"
   notice would now be the wrong thing to do.

   The file stays in the tree because /hub/speak/ and /tools/day-route/ still load
   it by URL; a missing script would be a 404 on every one of those page views. It
   is now a deliberate no-op: nothing is hidden, nothing is added, nothing calls the
   pass Worker (that is 'off' in assets/ktb-pass-config.js). A rollback restores the
   previous revision of this file from git. */
(function () {
  'use strict';
  if (!window.KTB_FREE_OPEN) {
    /* a flag other scripts can read instead of asking KTB_PASS for a mode */
    window.KTB_FREE_OPEN = { since: '2026-12-14', scope: '109 places · 39 lines · every tool · the .kml' };
  }
})();
