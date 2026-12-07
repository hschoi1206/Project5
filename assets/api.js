// 백엔드 통신 계층. API_URL 이 비어 있으면 localStorage 기반 데모 백엔드를 사용합니다.
(function () {
  const cfg = window.APP_CONFIG || {};
  const C = window.CATALOG;
  const DEMO = !cfg.API_URL;

  // ---- 원격(Apps Script) ----
  // text/plain 으로 POST 해야 CORS preflight 없이 Apps Script 로 전달됩니다.
  async function remote(payload) {
    const res = await fetch(cfg.API_URL, {
      method: "POST",
      headers: { "Content-Type": "text/plain;charset=utf-8" },
      body: JSON.stringify(payload),
      redirect: "follow"
    });
    if (!res.ok) throw new Error("HTTP " + res.status);
    return res.json();
  }

  // ---- 데모(localStorage) : 서버 로직과 동일한 규칙 ----
  const KEY = "ceo-pick-demo-v1";
  const load = () => JSON.parse(localStorage.getItem(KEY) || "[]");
  const save = (rows) => localStorage.setItem(KEY, JSON.stringify(rows));
  const norm = (s) => String(s || "").replace(/\s+/g, "").toLowerCase();
  const wait = (ms) => new Promise((r) => setTimeout(r, ms));

  async function demo(p) {
    await wait(350);
    const rows = load();
    const takenOf = (rs) => rs.map((r) => ({ item_id: r.item_id, category: r.category }));
    if (p.action === "status") return { ok: true, taken: takenOf(rows) };
    if (p.action === "admin") {
      if (p.password !== "demo") return { ok: false, code: "AUTH", message: "비밀번호가 맞지 않습니다. (데모: demo)" };
      return { ok: true, rows };
    }
    if (p.action === "submit") {
      const name = String(p.name || "").trim();
      const message = String(p.message || "").trim();
      const base = C.ITEMS.find((i) => i.id === p.item_id);
      const isCustom = p.item_id === C.CUSTOM.id;
      const category = base ? base.category : p.category;
      const fail = (code, message) => ({ ok: false, code, message, taken: takenOf(rows) });
      if (!name || name.length > 20) return fail("INVALID", "위원명을 1~20자로 입력해 주세요.");
      if (!message || message.length > 500) return fail("INVALID", "메시지를 1~500자로 입력해 주세요.");
      if (!base && !isCustom) return fail("INVALID", "아이템을 다시 선택해 주세요.");
      if (isCustom && (!p.custom_name || !C.CATEGORIES[category])) return fail("INVALID", "제안 아이템명과 카테고리를 입력해 주세요.");
      if (rows.length >= C.MAX_TOTAL) return fail("FULL", "10명 모두 참여해 마감되었습니다.");
      if (rows.some((r) => norm(r.name) === norm(name))) return fail("NAME_DUP", "이미 제출된 위원명입니다. 수정이 필요하면 간사에게 알려주세요.");
      if (base && rows.some((r) => r.item_id === base.id)) return fail("ITEM_TAKEN", "방금 다른 위원이 먼저 선택했습니다. 다른 아이템을 골라주세요.");
      if (category === "food" && rows.filter((r) => r.category === "food").length >= C.FOOD_LIMIT)
        return fail("FOOD_FULL", "먹을것은 4개가 모두 찼습니다. 다른 카테고리를 골라주세요.");
      rows.push({
        timestamp: new Date().toISOString(), name, item_id: p.item_id,
        item_name: base ? base.name : String(p.custom_name).trim(), category, message
      });
      save(rows);
      return { ok: true, taken: takenOf(rows) };
    }
    return { ok: false, code: "INVALID", message: "알 수 없는 요청" };
  }

  const call = DEMO ? demo : remote;
  window.API = {
    demo: DEMO,
    status: () => call({ action: "status" }),
    submit: (data) => call(Object.assign({ action: "submit" }, data)),
    admin: (password) => call({ action: "admin", password }),
    resetDemo: () => localStorage.removeItem(KEY)
  };
})();
