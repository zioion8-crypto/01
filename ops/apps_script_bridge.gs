/**
 * Korea Travel Bible — Pillar 1 이벤트·웹훅 브리지 (Google Apps Script, 무료 티어)
 *
 * 설계팩 20261231_지제_KTB_무인자동화_4대고도화_설계및적용팩_v1 1.5 스타터 코드를 이 저장소의
 * 실제 라벨 체계(triage · in-progress · chairman-gate · ci-pass · deployed · owner:gp/gm/gj/gh/gq ·
 * P0/P1/P2)에 맞춰 현실화한 것. 1회 복붙용 — 회장님이 Google Sheets(운영대장) Extensions >
 * Apps Script 에 붙여넣고 저장한 뒤 Script Properties 5개를 넣으면 된다.
 *
 * 역할
 *   1) Outbound  dispatchTaskToGitHub(task) : 승인된 요청 1건 → GitHub Issue 1건 (+ repository_dispatch)
 *   2) Inbound   doPost(e)                  : GitHub Actions/웹훅 상태 → 운영대장 '자동동기화_감사미러' 탭 갱신
 *   3) Fallback  syncRecentGitHubIssues()   : 15분 시간 트리거 — 웹훅이 끊겨도 최근 30개 Issue로 미러 최신화
 *
 * 보안
 *   - 비밀값은 전부 Script Properties 에만 둔다(이 파일에 평문 시크릿 0). GH_PAT 는 Fine-grained PAT,
 *     최소 권한 Issues: Read/Write + Contents: Read 만.
 *   - GH_PAT · WEBHOOK_SHARED_SECRET 은 로그·시트·이슈 본문 어디에도 쓰지 않는다.
 *     예외 문자열은 sanitizeLog_() 로 토큰·Bearer·secret 값을 가린 뒤 500자만 남긴다.
 *   - 대외 이메일 발송 없음: 이 스크립트는 GitHub Issue 와 미러 시트만 다룬다.
 *   - 회장님 예외 게이트(shouldTriggerChairmanGate_)에 걸린 요청은 chairman-gate 라벨이 붙어
 *     자동 머지·자동 dispatch 대상에서 빠진다.
 *   - doPost 는 상수시간 비교(safeEqual_)로 공유 시크릿을 검사하고, 예외 원문은 밖으로 내보내지 않는다.
 *   - 2026-12-31 지제 2차 보강(운영대장 1371행): 시크릿 마스킹 · 상수시간 비교 · LockService 직렬화 ·
 *     429/5xx 지수 백오프(Retry-After 상한 15s) · task.id 중복 Issue 차단(CacheService+검색) ·
 *     chairman-gate 부정문("무료·0원·no billing") 오탐 방지 · 입력 길이/화이트리스트 검증.
 *
 * Script Properties (필수 5개)
 *   GH_OWNER=zioion8-crypto
 *   GH_REPO=01
 *   GH_PAT=<Fine-grained PAT — Issues: Read/Write, Contents: Read>
 *   WEBHOOK_SHARED_SECRET=<임의의 긴 문자열 — doPost 호출자가 payload.secret 으로 보냄>
 *   LEDGER_SHEET_ID=<운영대장 스프레드시트 ID — 시트 주소 /spreadsheets/d/<ID>/edit 의 <ID>>
 */

const MIRROR_TAB = '자동동기화_감사미러';
const STATE_LABELS = ['closed', 'deployed', 'ci-pass', 'chairman-gate', 'in-progress', 'triage'];
const OWNERS = ['gp', 'gm', 'gj', 'gh', 'gq'];
const PRIORITIES = ['P0', 'P1', 'P2'];
const MAX_TITLE_LEN = 200;
const MAX_BODY_LEN = 10000;
const MAX_PAYLOAD_LEN = 32768;
const DEDUPE_TTL_SEC = 21600; // 6h — task.id 중복 Issue 차단 캐시
const LOCK_WAIT_MS = 10000;

// 절대 차단(문장 부정문으로도 풀리지 않음)
const HARD_GATE_RE = /(보안경보|토큰\s*노출|DNS\s*변경|계정\s*변경|정책\s*충돌|제휴\s*가입|api[_\s-]?key\s*leak)/i;
// 문맥 게이트: 돈·제휴가 걸린 문장. 같은 문장에 부정문이 있으면 정상 문구로 본다.
const CONTEXT_MONEY_RE = /(결제|유료|billing|affiliate|checkout|paid\s+plan)/i;
const NEGATION_RE = /(무료|0원|없음|불필요|제외|차단|미사용|아님|비노출|no\s+billing|no\s+payment|free\s+only)/i;

function getProp_(key) {
  const val = PropertiesService.getScriptProperties().getProperty(key);
  if (!val) throw new Error('Missing Script Property: ' + key);
  return val;
}

function githubHeaders_(pat) {
  return {
    Authorization: 'Bearer ' + pat,
    Accept: 'application/vnd.github+json',
    'X-GitHub-Api-Version': '2022-11-28'
  };
}

/** 로그·오류 문자열에서 토큰·Bearer·secret 값을 가리고 500자만 남긴다. */
function sanitizeLog_(text) {
  return String(text || '')
    .replace(/(ghp_|github_pat_)[A-Za-z0-9_]+/g, '[REDACTED_GH_TOKEN]')
    .replace(/Bearer\s+[A-Za-z0-9._-]+/gi, 'Bearer [REDACTED]')
    .replace(/"secret"\s*:\s*"[^"]+"/gi, '"secret":"[REDACTED]"')
    .slice(0, 500);
}

/** 길이가 같을 때만 위치별 XOR — 조기 반환 없이 전체를 비교한다. */
function safeEqual_(a, b) {
  const sa = String(a || '');
  const sb = String(b || '');
  if (sa.length !== sb.length) return false;
  let diff = 0;
  for (let i = 0; i < sa.length; i++) diff |= sa.charCodeAt(i) ^ sb.charCodeAt(i);
  return diff === 0;
}

/**
 * 회장님 예외 게이트 판정.
 *  - HARD_GATE_RE 는 즉시 차단.
 *  - '결제·유료·billing·affiliate·checkout·paid plan' 은 그 문장에 부정문(무료·0원·없음·no billing …)이
 *    없을 때만 차단한다. ('무료 결제 없음' 같은 정상 문구 오탐 방지)
 */
function shouldTriggerChairmanGate_(title, body) {
  const text = String(title || '') + '\n' + String(body || '');
  if (HARD_GATE_RE.test(text)) return true;
  const sentences = text.split(/[.\n!?;。]/);
  for (let i = 0; i < sentences.length; i++) {
    const s = sentences[i];
    if (CONTEXT_MONEY_RE.test(s) && !NEGATION_RE.test(s)) return true;
  }
  return false;
}

/** task 입력 검증 — id 형식·title/body 길이·owner/priority 화이트리스트. */
function validateTask_(task) {
  if (!task || typeof task !== 'object') throw new Error('Invalid task payload');
  const id = String(task.id || '').trim();
  if (!/^[A-Za-z0-9가-힣._-]{3,80}$/.test(id)) throw new Error('Invalid task.id format');
  const title = String(task.title || '').trim().slice(0, MAX_TITLE_LEN);
  const body = String(task.body || '').trim().slice(0, MAX_BODY_LEN);
  if (!title || !body) throw new Error('task.title and task.body are required');
  const owner = OWNERS.indexOf(task.owner) !== -1 ? String(task.owner) : 'gp';
  const priority = PRIORITIES.indexOf(task.priority) !== -1 ? String(task.priority) : 'P1';
  return {
    id: id,
    title: title,
    body: body,
    owner: owner,
    priority: priority,
    eventType: task.eventType ? String(task.eventType).slice(0, 64) : ''
  };
}

/** 429/408/5xx 는 지수 백오프(1s→2s→4s + jitter, Retry-After 상한 15s)로 최대 maxRetries 회 재시도. */
function fetchWithBackoff_(url, options, maxRetries) {
  const tries = maxRetries || 3;
  const opts = Object.assign({ muteHttpExceptions: true }, options);
  let res = null;
  for (let attempt = 0; attempt <= tries; attempt++) {
    res = UrlFetchApp.fetch(url, opts);
    const code = res.getResponseCode();
    const retryable = (code === 408 || code === 429 || code >= 500);
    if (!retryable) return res;
    if (attempt === tries) return res;
    let retryAfter = 0;
    try {
      const h = res.getHeaders() || {};
      retryAfter = Number(h['Retry-After'] || h['retry-after'] || 0) || 0;
    } catch (e) {
      retryAfter = 0;
    }
    const waitMs = Math.min(15000,
      retryAfter > 0 ? retryAfter * 1000
        : Math.pow(2, attempt) * 1000 + Math.floor(Math.random() * 400));
    Utilities.sleep(waitMs);
  }
  return res;
}

/** 같은 task.id 로 이미 만든 Issue 가 있는지 제목 검색(`[task.id] …`). */
function findExistingIssueByTaskId_(owner, repo, pat, taskId) {
  // GitHub 검색은 "[EVAL-101] …" 제목의 task.id 를 그대로 찾고, 제목 접두사가 정확히
  // '[' + task.id + ']' 인 항목만 중복으로 인정한다(부분 문자열 오탐 방지).
  const q2 = encodeURIComponent('repo:' + owner + '/' + repo + ' is:issue in:title "' + taskId + '"');
  const res = fetchWithBackoff_(
    'https://api.github.com/search/issues?q=' + q2 + '&per_page=5',
    { method: 'get', headers: githubHeaders_(pat) },
    2
  );
  if (res.getResponseCode() !== 200) return null;
  let data = {};
  try {
    data = JSON.parse(res.getContentText() || '{}');
  } catch (e) {
    return null;
  }
  const items = data.items || [];
  for (let i = 0; i < items.length; i++) {
    const it = items[i];
    if (it && it.pull_request) continue;
    if (it && String(it.title || '').indexOf('[' + taskId + ']') === 0) return it;
  }
  return items.length > 0 ? items[0] : null;
}

/**
 * 1) Outbound: 승인된 요청 1건 → GitHub Issue 1건 (+ 자동승인 건만 repository_dispatch)
 * task = { id, title, body, owner?, priority?, eventType? }
 * 반환: 이슈 html_url (또는 중복 시 { skipped:true, ... } / 기존 html_url)
 */
function dispatchTaskToGitHub(rawTask) {
  const task = validateTask_(rawTask);
  const owner = getProp_('GH_OWNER');
  const repo = getProp_('GH_REPO');
  const pat = getProp_('GH_PAT');
  const cache = CacheService.getScriptCache();
  const dedupeKey = 'dispatched_' + task.id;
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(LOCK_WAIT_MS)) throw new Error('Bridge lock timeout (dispatch)');
  try {
    if (cache.get(dedupeKey)) return { skipped: true, reason: 'cache_dedupe', id: task.id };
    const existing = findExistingIssueByTaskId_(owner, repo, pat, task.id);
    if (existing) {
      cache.put(dedupeKey, String(existing.number), DEDUPE_TTL_SEC);
      return existing.html_url;
    }

    const isChairmanGate = shouldTriggerChairmanGate_(task.title, task.body);
    const labels = ['triage', task.priority, 'owner:' + task.owner];
    if (isChairmanGate) labels.push('chairman-gate');

    const issueRes = fetchWithBackoff_('https://api.github.com/repos/' + owner + '/' + repo + '/issues', {
      method: 'post',
      contentType: 'application/json',
      headers: githubHeaders_(pat),
      payload: JSON.stringify({
        title: '[' + task.id + '] ' + task.title,
        body: [
          '### Task Metadata',
          '- **Ledger/Ref ID**: `' + task.id + '`',
          '- **Created (KST)**: ' + formatKST_(new Date()),
          '- **Chairman Exception Gate**: ' + (isChairmanGate ? 'REQUIRED' : 'Auto-Approve Eligible'),
          '- **Owner / Priority**: owner:' + task.owner + ' / ' + task.priority,
          '',
          '### Description',
          task.body
        ].join('\n'),
        labels: labels
      })
    }, 3);

    const issueCode = issueRes.getResponseCode();
    if (issueCode >= 300) {
      throw new Error('GitHub Issue create failed: HTTP ' + issueCode + ' ' + sanitizeLog_(issueRes.getContentText()));
    }
    const issue = JSON.parse(issueRes.getContentText());
    cache.put(dedupeKey, String(issue.number), DEDUPE_TTL_SEC);

    // 자동승인 건만 경량 repository_dispatch (chairman-gate 건은 절대 자동 트리거하지 않는다)
    if (!isChairmanGate && task.eventType) {
      const dispRes = fetchWithBackoff_('https://api.github.com/repos/' + owner + '/' + repo + '/dispatches', {
        method: 'post',
        contentType: 'application/json',
        headers: githubHeaders_(pat),
        payload: JSON.stringify({
          event_type: task.eventType,
          client_payload: {
            issue_number: issue.number,
            task_id: task.id,
            owner: task.owner
          }
        })
      }, 2);
      if (dispRes.getResponseCode() >= 300) {
        throw new Error('repository_dispatch failed: HTTP ' + dispRes.getResponseCode() + ' ' + sanitizeLog_(dispRes.getContentText()));
      }
    }

    return issue.html_url;
  } finally {
    lock.releaseLock();
  }
}

/**
 * 2) Inbound Webhook (배포: 웹 앱 — Execute as Me, 액세스: 링크 아는 사람)
 * GitHub Actions / Issue 상태 업데이트를 받아 미러 탭을 갱신한다.
 * payload = { secret, issue_number, title?, state?, labels?, url?, updated_at? }
 */
function doPost(e) {
  try {
    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : '{}';
    if (raw.length > MAX_PAYLOAD_LEN) return jsonOut_({ ok: false, error: 'payload_too_large' });
    const payload = JSON.parse(raw);
    const expectedSecret = getProp_('WEBHOOK_SHARED_SECRET');
    if (!payload || !safeEqual_(payload.secret, expectedSecret)) {
      return jsonOut_({ ok: false, error: 'unauthorized' });
    }
    if (!payload.issue_number || isNaN(Number(payload.issue_number))) {
      return jsonOut_({ ok: false, error: 'invalid_issue_number' });
    }
    syncIssueRowToMirror_(payload);
    return jsonOut_({ ok: true });
  } catch (err) {
    console.error('doPost error:', sanitizeLog_(err));
    return jsonOut_({ ok: false, error: 'internal_error' });
  }
}

function jsonOut_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/**
 * 3) Scheduled Fallback Sync (15분 시간 트리거 — 로그아웃 상태에서도 동작)
 * 최근 갱신 30개 Issue 를 당겨 웹훅이 끊겨도 미러가 최신이 되게 한다.
 */
function syncRecentGitHubIssues() {
  const owner = getProp_('GH_OWNER');
  const repo = getProp_('GH_REPO');
  const pat = getProp_('GH_PAT');

  const res = fetchWithBackoff_(
    'https://api.github.com/repos/' + owner + '/' + repo + '/issues?state=all&sort=updated&per_page=30',
    { method: 'get', headers: githubHeaders_(pat) },
    3
  );
  if (res.getResponseCode() !== 200) return;

  const issues = JSON.parse(res.getContentText());
  issues.filter(function (i) { return !i.pull_request; }).forEach(function (issue) {
    const labels = (issue.labels || []).map(function (l) { return l.name; });
    let stateLabel = issue.state;
    for (let i = 0; i < STATE_LABELS.length; i++) {
      if (labels.indexOf(STATE_LABELS[i]) !== -1) { stateLabel = STATE_LABELS[i]; break; }
    }
    syncIssueRowToMirror_({
      issue_number: issue.number,
      title: issue.title,
      state: stateLabel,
      labels: labels.join(', '),
      url: issue.html_url,
      updated_at: issue.updated_at
    });
  });
}

/** 미러 탭(Audit Mirror) 한 행 upsert — Issue # 기준. LockService 로 read-modify-write 를 직렬화한다. */
function syncIssueRowToMirror_(item) {
  const lock = LockService.getScriptLock();
  if (!lock.tryLock(LOCK_WAIT_MS)) throw new Error('Bridge lock timeout (mirror)');
  try {
    const ss = SpreadsheetApp.openById(getProp_('LEDGER_SHEET_ID'));
    let sheet = ss.getSheetByName(MIRROR_TAB);
    if (!sheet) {
      sheet = ss.insertSheet(MIRROR_TAB);
      sheet.appendRow(['Issue #', 'Title', 'State', 'Labels', 'URL', 'Last Updated (UTC)', 'Synced At (KST)']);
    }

    const data = sheet.getDataRange().getValues();
    let rowIndex = -1;
    for (let i = 1; i < data.length; i++) {
      if (String(data[i][0]) === String(item.issue_number)) { rowIndex = i; break; }
    }

    const incomingTs = String(item.updated_at || new Date().toISOString());
    // updated_at 이 뒤로 가는 늦은 웹훅은 이미 적힌 행을 되돌리지 않는다.
    if (rowIndex > 0 && data[rowIndex][5] && incomingTs <= String(data[rowIndex][5])) return;

    const newRow = [
      Number(item.issue_number) || item.issue_number,
      String(item.title || '').slice(0, MAX_TITLE_LEN),
      String(item.state || '').slice(0, 40),
      String(item.labels || '').slice(0, 300),
      String(item.url || '').slice(0, 500),
      incomingTs,
      formatKST_(new Date())
    ];

    if (rowIndex > 0) {
      sheet.getRange(rowIndex + 1, 1, 1, newRow.length).setValues([newRow]);
    } else {
      sheet.appendRow(newRow);
    }
    SpreadsheetApp.flush();
  } finally {
    lock.releaseLock();
  }
}

function formatKST_(date) {
  return Utilities.formatDate(date, 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss') + ' KST';
}
