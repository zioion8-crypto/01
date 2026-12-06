/* KTB — the arrival reminders as a calendar file, built in the browser.
 *
 * One field (the landing date), two events, zero servers:
 *   D-3 09:00 KST  the e-Arrival Card window opens (free form, valid 72 hours)
 *   D-0 07:00 KST  before you land: offline cards, the ride in, the order card
 * Each event carries the page URL, so the reminder opens the page it talks about.
 *
 * Nothing is sent anywhere: the .ics is assembled here, downloaded as a Blob and
 * the date stays in the phone. When gtag is present, one `ics_download` event
 * records that a file was made (language, page, how many days ahead) — never the
 * date itself.
 *
 * Page contract: <form id="ktb-ics"> with <input type="date" id="ktb-ics-date">,
 * a submit button, and an empty <p id="ktb-ics-status" role="status">. The copy
 * comes from data-* attributes the page sets, so this file stays language-free.
 */
(function () {
  if (window.__ktbIcs) return;
  window.__ktbIcs = true;

  var form = document.getElementById('ktb-ics');
  if (!form) return;
  var input = document.getElementById('ktb-ics-date') || form.querySelector('input[type="date"]');
  var status = document.getElementById('ktb-ics-status');
  var button = form.querySelector('button, [type="submit"]');
  if (!input) return;

  function pad(n) { return (n < 10 ? '0' : '') + n; }

  /* KST wall-clock -> UTC instant (Korea has no DST, UTC+9 all year) */
  function kst(y, m, d, hour) {
    return new Date(Date.UTC(y, m - 1, d + 0, hour - 9, 0, 0));
  }
  function compact(dt) {
    return dt.getUTCFullYear() + pad(dt.getUTCMonth() + 1) + pad(dt.getUTCDate()) +
      'T' + pad(dt.getUTCHours()) + pad(dt.getUTCMinutes()) + '00Z';
  }
  /* RFC 5545: escape the separators, then fold at 75 octets (UTF-8 aware) */
  function esc(s) {
    return String(s).replace(/\\/g, '\\\\').replace(/;/g, '\\;')
      .replace(/,/g, '\\,').replace(/\r?\n/g, '\\n');
  }
  function bytes(ch) {
    var c = ch.charCodeAt(0);
    if (c < 0x80) return 1;
    if (c < 0x800) return 2;
    if (c < 0x10000) return 3;
    return 4;
  }
  function fold(line) {
    if (byteLen(line) <= 74) return line;
    var c = line.indexOf(':');
    var head = c >= 0 ? line.slice(0, c + 1) : '';
    var val = c >= 0 ? line.slice(c + 1) : line;
    var out = head, cur = '', len = byteLen(head), first = true;
    for (var i = 0; i < val.length; i++) {
      var ch = val.charAt(i), n = bytes(ch);
      if (len + n > 74) {
        out += (first ? '' : '\r\n ') + cur;
        first = false;
        cur = '';
        len = 1; /* the leading space of the continuation line */
      }
      cur += ch;
      len += n;
    }
    return out + (first ? '' : '\r\n ') + cur;
  }
  function byteLen(s) {
    var n = 0;
    for (var i = 0; i < s.length; i++) n += bytes(s.charAt(i));
    return n;
  }

  function event(uid, start, minutes, title, description, url) {
    var end = new Date(start.getTime() + minutes * 60000);
    return [
      'BEGIN:VEVENT',
      'UID:' + uid + '@koreatravelbible.com',
      'DTSTAMP:' + compact(new Date()),
      'DTSTART:' + compact(start),
      'DTEND:' + compact(end),
      'SUMMARY:' + esc(title),
      'DESCRIPTION:' + esc(description),
      'URL:' + esc(url),
      'TRANSP:TRANSPARENT',
      'BEGIN:VALARM',
      'TRIGGER:PT0M',
      'ACTION:DISPLAY',
      'DESCRIPTION:' + esc(title),
      'END:VALARM',
      'END:VEVENT'
    ];
  }

  function build(dateStr) {
    var m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(dateStr);
    if (!m) return null;
    var y = +m[1], mo = +m[2], d = +m[3];
    var url = form.getAttribute('data-url') || (location.origin + location.pathname);
    var t = {
      d3title: form.getAttribute('data-d3title') || 'e-Arrival Card opens — 3 days to Korea',
      d3desc: form.getAttribute('data-d3desc') || '',
      d0title: form.getAttribute('data-d0title') || 'Landing in Korea today',
      d0desc: form.getAttribute('data-d0desc') || '',
      cal: form.getAttribute('data-calname') || 'Korea trip — e-Arrival and landing'
    };
    var start3 = kst(y, mo, d - 3, 9);
    var start0 = kst(y, mo, d, 7);
    var stamp = compact(new Date()).replace(/Z$/, '');
    var lines = [
      'BEGIN:VCALENDAR',
      'VERSION:2.0',
      'PRODID:-//Korea Travel Bible//KTB arrival reminders//EN',
      'CALSCALE:GREGORIAN',
      'METHOD:PUBLISH',
      'X-WR-CALNAME:' + esc(t.cal)
    ]
      .concat(event('ktb-d3-' + dateStr + '-' + stamp, start3, 30, t.d3title, t.d3desc + '\n' + url, url))
      .concat(event('ktb-d0-' + dateStr + '-' + stamp, start0, 30, t.d0title, t.d0desc + '\n' + url, url))
      .concat(['END:VCALENDAR', '']);
    return lines.map(fold).join('\r\n');
  }

  function save(text, name) {
    try {
      var blob = new Blob([text], { type: 'text/calendar;charset=utf-8' });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = name;
      a.rel = 'noopener';
      document.body.appendChild(a);
      a.click();
      setTimeout(function () {
        URL.revokeObjectURL(a.href);
        a.parentNode && a.parentNode.removeChild(a);
      }, 4000);
      return true;
    } catch (e) {
      return false;
    }
  }

  function say(msg, ok) {
    if (!status) return;
    status.textContent = msg;
    status.className = ok ? 'ics-st ics-ok' : 'ics-st ics-bad';
  }

  form.addEventListener('submit', function (ev) {
    ev.preventDefault();
    var v = input.value;
    var text = build(v);
    if (!text) {
      say(form.getAttribute('data-msg-nodate') || 'Pick your landing date first.', false);
      input.focus();
      return;
    }
    if (!save(text, 'ktb-korea-arrival-' + v + '.ics')) {
      say(form.getAttribute('data-msg-fail') || 'This browser blocked the download. Open the page in Safari or Chrome.', false);
      return;
    }
    say(form.getAttribute('data-msg-ok') ||
      'Saved. Open the file to add both reminders to your calendar.', true);
    if (window.gtag) {
      var days = Math.round((new Date(v + 'T00:00:00Z') - new Date()) / 86400000);
      try {
        gtag('event', 'ics_download', {
          lang: document.documentElement.getAttribute('lang') || 'unknown',
          page_path: location.pathname,
          days_ahead: days,
          events: 2
        });
      } catch (e) {}
    }
  });

  /* the date cannot be in the past: default the picker to today in Korea */
  (function () {
    var now = new Date(Date.now() + 9 * 3600000);
    var today = now.getUTCFullYear() + '-' + pad(now.getUTCMonth() + 1) + '-' + pad(now.getUTCDate());
    input.min = today;
    if (button) button.disabled = false;
  })();
})();
