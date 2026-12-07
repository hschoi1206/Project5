(function () {
  const C = window.CATALOG;
  const $ = (id) => document.getElementById(id);
  // 비밀번호는 탭을 닫으면 사라지는 sessionStorage 에만 둡니다. 검증은 서버가 합니다.
  const SKEY = "ceo-pick-admin";
  let rows = [];

  const catLabel = (c) => (C.CATEGORIES[c] ? C.CATEGORIES[c].label : c);
  const fmt = (iso) => {
    const d = new Date(iso);
    return isNaN(d) ? String(iso) : d.toLocaleString("ko-KR", { month: "2-digit", day: "2-digit", hour: "2-digit", minute: "2-digit" });
  };

  async function load(pw) {
    $("loginBtn").disabled = true;
    $("loginError").hidden = true;
    try {
      const res = await API.admin(pw);
      if (!res.ok) throw new Error(res.message || "불러오지 못했습니다.");
      sessionStorage.setItem(SKEY, pw);
      rows = res.rows || [];
      render();
    } catch (err) {
      sessionStorage.removeItem(SKEY);
      $("loginView").hidden = false;
      $("dataView").hidden = true;
      $("loginError").textContent = err.message;
      $("loginError").hidden = false;
    } finally {
      $("loginBtn").disabled = false;
    }
  }

  function render() {
    $("loginView").hidden = true;
    $("dataView").hidden = false;
    const food = rows.filter((r) => r.category === "food").length;
    $("summary").textContent = `전체 ${rows.length}/${C.MAX_TOTAL}명 완료 | 먹을것 ${food}/${C.FOOD_LIMIT}개`;
    const tbody = $("rows");
    tbody.textContent = "";
    rows.forEach((r, i) => {
      const tr = document.createElement("tr");
      [String(i + 1), fmt(r.timestamp), r.name, catLabel(r.category),
        r.item_name + (r.item_id === "custom" ? " (직접 제안)" : ""), r.message].forEach((v, j) => {
        const td = document.createElement("td");
        td.textContent = v;
        if (j === 5) td.className = "msg"; else td.className = "nowrap";
        tr.appendChild(td);
      });
      tbody.appendChild(tr);
    });
    if (!rows.length) {
      const tr = document.createElement("tr");
      const td = document.createElement("td");
      td.colSpan = 6;
      td.textContent = "아직 제출한 위원이 없습니다.";
      tr.appendChild(td);
      tbody.appendChild(tr);
    }
  }

  function csv() {
    const esc = (v) => {
      let s = String(v == null ? "" : v);
      if (/^[=+\-@]/.test(s)) s = "'" + s; // 엑셀 수식 주입 방지
      return '"' + s.replace(/"/g, '""') + '"';
    };
    const head = ["제출시각", "위원명", "카테고리", "아이템ID", "아이템", "메시지"];
    const lines = [head.map(esc).join(",")].concat(rows.map((r) =>
      [r.timestamp, r.name, catLabel(r.category), r.item_id, r.item_name, r.message].map(esc).join(",")));
    // 엑셀에서 한글이 깨지지 않도록 BOM 을 붙입니다.
    const blob = new Blob(["﻿" + lines.join("\r\n")], { type: "text/csv;charset=utf-8" });
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = `ceo-생존템-제출내역-${new Date().toISOString().slice(0, 10)}.csv`;
    document.body.appendChild(a);
    a.click();
    setTimeout(() => { URL.revokeObjectURL(a.href); a.remove(); }, 0);
  }

  if (API.demo) $("demoBanner").hidden = false;
  $("loginForm").addEventListener("submit", (e) => { e.preventDefault(); load($("pw").value); });
  $("csvBtn").addEventListener("click", csv);
  $("reloadBtn").addEventListener("click", () => load(sessionStorage.getItem(SKEY) || ""));
  $("logoutBtn").addEventListener("click", () => {
    sessionStorage.removeItem(SKEY);
    rows = [];
    $("rows").textContent = "";
    $("pw").value = "";
    $("dataView").hidden = true;
    $("loginView").hidden = false;
  });
  const saved = sessionStorage.getItem(SKEY);
  if (saved) load(saved);
})();
