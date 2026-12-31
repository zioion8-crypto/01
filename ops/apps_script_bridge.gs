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
 *   - 대외 이메일 발송 없음: 이 스크립트는 GitHub Issue 와 미러 시트만 다룬다.
 *   - 회장님 예외 게이트(CHAIRMAN_GATE_KEYWORDS)에 걸린 요청은 chairman-gate 라벨이 붙어
 *     자동 머지·자동 dispatch 대상에서 빠진다.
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
const CHAIRMAN_GATE_KEYWORDS = [
  '제휴가입', '결제', '유료', '계정변경', 'DNS', '보안경보', '토큰', '정책충돌', 'affiliate', 'billing'
];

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

/**
 * 1) Outbound: 승인된 요청 1건 → GitHub Issue 1건 (+ 자동승인 건만 repository_dispatch)
 * task = { id, title, body, owner?, priority?, eventType? }
 * 반환: 이슈 html_url
 */
function dispatchTaskToGitHub(task) {
  const owner = getProp_('GH_OWNER');
  const repo = getProp_('GH_REPO');
  const pat = getProp_('GH_PAT');

  const text = String((task.title || '') + ' ' + (task.body || '')).toLowerCase();
  const isChairmanGate = CHAIRMAN_GATE_KEYWORDS.some(function (k) {
    return text.indexOf(k.toLowerCase()) !== -1;
  });

  const taskOwner = OWNERS.indexOf(task.owner) !== -1 ? task.owner : 'gp';
  const taskPriority = PRIORITIES.indexOf(task.priority) !== -1 ? task.priority : 'P1';
  const labels = ['triage', taskPriority, 'owner:' + taskOwner];
  if (isChairmanGate) labels.push('chairman-gate');

  const issueRes = UrlFetchApp.fetch('https://api.github.com/repos/' + owner + '/' + repo + '/issues', {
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
        '- **Owner / Priority**: owner:' + taskOwner + ' / ' + taskPriority,
        '',
        '### Description',
        String(task.body || '')
      ].join('\n'),
      labels: labels
    }),
    muteHttpExceptions: true
  });

  const issueCode = issueRes.getResponseCode();
  if (issueCode >= 300) {
    throw new Error('GitHub Issue create failed: ' + issueCode + ' ' + issueRes.getContentText());
  }
  const issue = JSON.parse(issueRes.getContentText());

  // 자동승인 건만 경량 repository_dispatch (chairman-gate 건은 절대 자동 트리거하지 않는다)
  if (!isChairmanGate && task.eventType) {
    const dispRes = UrlFetchApp.fetch('https://api.github.com/repos/' + owner + '/' + repo + '/dispatches', {
      method: 'post',
      contentType: 'application/json',
      headers: githubHeaders_(pat),
      payload: JSON.stringify({
        event_type: String(task.eventType),
        client_payload: {
          issue_number: issue.number,
          task_id: String(task.id),
          owner: taskOwner
        }
      }),
      muteHttpExceptions: true
    });
    if (dispRes.getResponseCode() >= 300) {
      throw new Error('repository_dispatch failed: ' + dispRes.getResponseCode());
    }
  }

  return issue.html_url;
}

/**
 * 2) Inbound Webhook (배포: 웹 앱 — Execute as Me, 액세스: 링크 아는 사람)
 * GitHub Actions / Issue 상태 업데이트를 받아 미러 탭을 갱신한다.
 * payload = { secret, issue_number, title?, state?, labels?, url?, updated_at? }
 */
function doPost(e) {
  try {
    const payload = JSON.parse((e && e.postData && e.postData.contents) || '{}');
    const expectedSecret = getProp_('WEBHOOK_SHARED_SECRET');
    if (!payload || payload.secret !== expectedSecret) {
      return jsonOut_({ ok: false, error: 'unauthorized' });
    }
    if (payload.issue_number === undefined || payload.issue_number === null) {
      return jsonOut_({ ok: false, error: 'issue_number required' });
    }
    syncIssueRowToMirror_(payload);
    return jsonOut_({ ok: true });
  } catch (err) {
    return jsonOut_({ ok: false, error: String(err) });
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

  const res = UrlFetchApp.fetch(
    'https://api.github.com/repos/' + owner + '/' + repo + '/issues?state=all&sort=updated&per_page=30',
    {
      method: 'get',
      headers: githubHeaders_(pat),
      muteHttpExceptions: true
    }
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

/** 미러 탭(Audit Mirror) 한 행 upsert — Issue # 기준 */
function syncIssueRowToMirror_(item) {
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

  const newRow = [
    item.issue_number,
    item.title || '',
    item.state || '',
    item.labels || '',
    item.url || '',
    item.updated_at || new Date().toISOString(),
    formatKST_(new Date())
  ];

  if (rowIndex > 0) {
    sheet.getRange(rowIndex + 1, 1, 1, newRow.length).setValues([newRow]);
  } else {
    sheet.appendRow(newRow);
  }
}

function formatKST_(date) {
  return Utilities.formatDate(date, 'Asia/Seoul', 'yyyy-MM-dd HH:mm:ss') + ' KST';
}
