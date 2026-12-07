/**
 * 경발협 위원 픽! 2027년 CEO 생존템 큐레이팅 — Google Apps Script 백엔드
 *
 * - 스프레드시트에 바인딩된 스크립트로 사용합니다. (확장 프로그램 > Apps Script)
 * - 선착순·수량 판정은 ScriptLock 안에서 "읽기 → 검증 → 쓰기"를 한 번에 수행하므로
 *   동시에 제출해도 중복 선택이 생기지 않습니다.
 * - 공개 응답(status/submit)은 item_id, category 만 내려줍니다.
 * - 관리자 비밀번호: 프로젝트 설정 > 스크립트 속성 > ADMIN_PASSWORD
 */

var MAX_TOTAL = 10;
var FOOD_LIMIT = 4;
var SHEET_NAME = 'submissions';
var HEADER = ['timestamp', 'name', 'item_id', 'item_name', 'category', 'message'];

// assets/items.js 와 id·category 가 일치해야 합니다.
var ITEMS = {
  coffee:     { category: 'food', name: '스페셜티 드립백 커피' },
  redginseng: { category: 'food', name: '정관장 에브리타임' },
  tea:        { category: 'food', name: '오설록 / TWG 프리미엄 티백' },
  chocolate:  { category: 'food', name: '고함량 다크초콜릿' },
  lipbalm:    { category: 'care', name: '보습 립밤' },
  handcream:  { category: 'care', name: '프리미엄 핸드크림' },
  vitamin:    { category: 'care', name: '오쏘몰 이뮨' },
  eyemask:    { category: 'care', name: '일회용 온열 수면안대' },
  pen:        { category: 'desk', name: '고급 필기구 1자루' },
  cleaner:    { category: 'desk', name: '안경/액정 클리너 키트' }
};
var CATEGORIES = { food: true, care: true, desk: true };

function doGet() {
  return json_({ ok: true, taken: takenOf_(readRows_()) });
}

function doPost(e) {
  var p;
  try {
    p = JSON.parse((e && e.postData && e.postData.contents) || '{}');
  } catch (err) {
    return json_({ ok: false, code: 'INVALID', message: '요청 형식이 올바르지 않습니다.' });
  }
  if (p.action === 'status') return json_({ ok: true, taken: takenOf_(readRows_()) });
  if (p.action === 'submit') return json_(submit_(p));
  if (p.action === 'admin') return json_(admin_(p));
  return json_({ ok: false, code: 'INVALID', message: '알 수 없는 요청입니다.' });
}

function submit_(p) {
  var name = clean_(p.name);
  var message = clean_(p.message, true);
  var itemId = String(p.item_id || '');
  var base = ITEMS.hasOwnProperty(itemId) ? ITEMS[itemId] : null;
  var isCustom = itemId === 'custom';
  var category = base ? base.category : String(p.category || '');
  var itemName = base ? base.name : clean_(p.custom_name);

  if (!name || name.length > 20) return { ok: false, code: 'INVALID', message: '위원명을 1~20자로 입력해 주세요.' };
  if (!message || message.length > 500) return { ok: false, code: 'INVALID', message: '메시지를 1~500자로 입력해 주세요.' };
  if (!base && !isCustom) return { ok: false, code: 'INVALID', message: '아이템을 다시 선택해 주세요.' };
  if (isCustom && (!itemName || itemName.length > 40 || !CATEGORIES[category]))
    return { ok: false, code: 'INVALID', message: '제안 아이템명(40자 이내)과 카테고리를 입력해 주세요.' };

  var lock = LockService.getScriptLock();
  if (!lock.tryLock(20000)) return { ok: false, code: 'BUSY', message: '제출이 몰리고 있어요. 잠시 후 다시 눌러주세요.' };
  try {
    var rows = readRows_();
    var taken = takenOf_(rows);
    var fail = function (code, msg) { return { ok: false, code: code, message: msg, taken: taken }; };
    var key = normName_(name);

    if (rows.length >= MAX_TOTAL) return fail('FULL', '10명 모두 참여해 마감되었습니다.');
    for (var i = 0; i < rows.length; i++) {
      if (normName_(rows[i].name) === key) return fail('NAME_DUP', '이미 제출된 위원명입니다. 수정이 필요하면 간사에게 알려주세요.');
      if (base && rows[i].item_id === itemId) return fail('ITEM_TAKEN', '방금 다른 위원이 먼저 선택했습니다. 다른 아이템을 골라주세요.');
    }
    if (category === 'food') {
      var food = rows.filter(function (r) { return r.category === 'food'; }).length;
      if (food >= FOOD_LIMIT) return fail('FOOD_FULL', '먹을것은 4개가 모두 찼습니다. 다른 카테고리를 골라주세요.');
    }

    sheet_().appendRow([new Date(), safe_(name), itemId, safe_(itemName), category, safe_(message)]);
    SpreadsheetApp.flush(); // 락을 풀기 전에 반드시 기록 완료
    taken.push({ item_id: itemId, category: category });
    return { ok: true, taken: taken };
  } finally {
    lock.releaseLock();
  }
}

function admin_(p) {
  var cache = CacheService.getScriptCache();
  var fails = Number(cache.get('admin_fails') || 0);
  if (fails >= 5) return { ok: false, code: 'LOCKED', message: '비밀번호 오류가 많아 10분간 잠겼습니다.' };

  var pw = PropertiesService.getScriptProperties().getProperty('ADMIN_PASSWORD');
  if (!pw) return { ok: false, code: 'AUTH', message: '스크립트 속성에 ADMIN_PASSWORD가 설정되지 않았습니다.' };
  if (String(p.password || '') !== pw) {
    cache.put('admin_fails', String(fails + 1), 600);
    return { ok: false, code: 'AUTH', message: '비밀번호가 맞지 않습니다.' };
  }
  return { ok: true, rows: readRows_() };
}

// ---------- helpers ----------
function sheet_() {
  var ss = SpreadsheetApp.getActiveSpreadsheet();
  var sh = ss.getSheetByName(SHEET_NAME);
  if (!sh) {
    sh = ss.insertSheet(SHEET_NAME);
    sh.appendRow(HEADER);
    sh.setFrozenRows(1);
  }
  return sh;
}

function readRows_() {
  var values = sheet_().getDataRange().getValues();
  var out = [];
  for (var i = 1; i < values.length; i++) {
    var v = values[i];
    if (!v[2]) continue; // 관리자가 내용을 지운 행은 무시 → 해당 아이템이 다시 열림
    out.push({
      timestamp: v[0] instanceof Date ? v[0].toISOString() : String(v[0]),
      name: String(v[1]), item_id: String(v[2]), item_name: String(v[3]),
      category: String(v[4]), message: String(v[5])
    });
  }
  return out;
}

function takenOf_(rows) {
  return rows.map(function (r) { return { item_id: r.item_id, category: r.category }; });
}

function clean_(s, multiline) {
  s = String(s == null ? '' : s);
  s = multiline ? s.replace(/\r\n?/g, '\n') : s.replace(/\s+/g, ' ');
  return s.trim();
}
function normName_(s) { return String(s).replace(/\s+/g, '').toLowerCase(); }
// 시트에서 수식으로 해석되지 않도록 방지 ('는 시트에 표시되지 않습니다)
function safe_(s) { return /^[=+\-@]/.test(s) ? "'" + s : s; }

function json_(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj)).setMimeType(ContentService.MimeType.JSON);
}
