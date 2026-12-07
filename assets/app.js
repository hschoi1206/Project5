(function () {
  const C = window.CATALOG;
  const cfg = window.APP_CONFIG || {};
  const $ = (id) => document.getElementById(id);

  const state = {
    taken: [],          // [{item_id, category}]
    selected: null,     // item id or "custom"
    autoText: "",       // 마지막으로 자동 입력된 예시 문구
    submitting: false,
    loaded: false
  };

  // ---------- 파생값 ----------
  const takenIds = () => new Set(state.taken.map((t) => t.item_id).filter((id) => id !== C.CUSTOM.id));
  const foodCount = () => state.taken.filter((t) => t.category === "food").length;
  const total = () => state.taken.length;
  const isFull = () => total() >= C.MAX_TOTAL;
  const foodFull = () => foodCount() >= C.FOOD_LIMIT;

  function itemStatus(item) {
    if (takenIds().has(item.id)) return { disabled: true, reason: "마감됨" };
    if (isFull()) return { disabled: true, reason: "전체 마감" };
    if (item.category === "food" && foodFull()) return { disabled: true, reason: "먹을것 마감" };
    return { disabled: false };
  }
  const selectedItem = () =>
    state.selected === C.CUSTOM.id ? C.CUSTOM : C.ITEMS.find((i) => i.id === state.selected) || null;

  // ---------- 렌더링 ----------
  function el(tag, cls, text) {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  }

  function renderList() {
    const list = $("itemList");
    list.querySelectorAll(".group").forEach((g) => g.remove());

    Object.entries(C.CATEGORIES).forEach(([cat, meta]) => {
      const items = C.ITEMS.filter((i) => i.category === cat);
      const group = el("div", "group group-" + cat);
      const head = el("div", "group-head");
      head.appendChild(el("h3", "group-title", meta.label));
      if (cat === "food") {
        const left = Math.max(0, C.FOOD_LIMIT - foodCount());
        head.appendChild(el("span", "group-quota" + (left === 0 ? " is-zero" : ""),
          left === 0 ? "4개 모두 찼어요" : `최대 4개 중 ${left}자리 남음`));
      }
      group.appendChild(head);
      items.forEach((item) => group.appendChild(card(item, cat)));
      list.appendChild(group);
    });

    const g = el("div", "group group-custom");
    const head = el("div", "group-head");
    head.appendChild(el("h3", "group-title", "직접 제안"));
    g.appendChild(head);
    g.appendChild(card(C.CUSTOM, "custom"));
    list.appendChild(g);
  }

  function card(item, cat) {
    const isCustom = item.id === C.CUSTOM.id;
    const st = isCustom ? (isFull() ? { disabled: true, reason: "전체 마감" } : { disabled: false }) : itemStatus(item);
    const label = el("label", "card card-" + cat + (st.disabled ? " is-disabled" : ""));
    const input = document.createElement("input");
    input.type = "radio";
    input.name = "item";
    input.value = item.id;
    input.disabled = st.disabled;
    input.checked = state.selected === item.id;
    input.addEventListener("change", () => select(item.id));
    label.appendChild(input);

    const body = el("span", "card-body");
    body.appendChild(el("span", "badge badge-" + cat, isCustom ? "기타" : C.CATEGORIES[cat].label));
    body.appendChild(el("span", "card-name", item.name));
    if (item.detail) body.appendChild(el("span", "card-detail", item.detail));
    if (isCustom) body.appendChild(el("span", "card-detail", "아이템명과 카테고리를 직접 정해요"));
    label.appendChild(body);

    label.appendChild(el("span", "card-mark", st.disabled ? st.reason : ""));
    return label;
  }

  function renderBox(target, small) {
    const box = $(target);
    box.textContent = "";
    // 채워진 칸은 카테고리 순으로 정렬해 상자 안에 담긴 모습처럼 보여줍니다.
    const order = { food: 0, care: 1, desk: 2 };
    const filled = state.taken.slice().sort((a, b) => order[a.category] - order[b.category]);
    for (let i = 0; i < C.MAX_TOTAL; i++) {
      const t = filled[i];
      const cell = el("span", "cell" + (t ? " cell-" + t.category : ""));
      if (t && !small) {
        const item = C.ITEMS.find((x) => x.id === t.item_id);
        cell.textContent = item ? item.short : "제안템";
      }
      box.appendChild(cell);
    }
  }

  function tallyText() {
    if (!state.loaded) return "현황을 불러오는 중…";
    return `전체 ${total()}/${C.MAX_TOTAL}명 완료 | 먹을것 ${foodCount()}/${C.FOOD_LIMIT}개 선택됨`;
  }

  function renderCompose() {
    const item = selectedItem();
    $("pickedName").textContent = item
      ? (item.id === C.CUSTOM.id ? ($("customName").value.trim() || "직접 제안 (아이템명 입력)") : item.name)
      : "아직 고르지 않았어요";
    $("pickedBox").classList.toggle("is-set", !!item);
    $("customFields").hidden = state.selected !== C.CUSTOM.id;

    const foodOpt = $("customCategory").querySelector('option[value="food"]');
    foodOpt.disabled = foodFull();
    foodOpt.textContent = foodFull() ? "먹을것 (4개 마감)" : "먹을것";
    if (foodFull() && $("customCategory").value === "food") $("customCategory").value = "";

    $("submitBtn").disabled = state.submitting || isFull();
    $("submitBtn").textContent = state.submitting ? "제출하는 중…" : isFull() ? "10명 모두 참여 완료" : "찜하고 제출하기";
    updateDock();
  }

  function renderAll() {
    renderList();
    renderBox("boxGrid", false);
    $("tally").textContent = tallyText();
    renderCompose();
  }

  // ---------- 동작 ----------
  function select(id) {
    state.selected = id;
    const item = selectedItem();
    const msg = $("message");
    // 위원이 직접 고쳐 쓴 문구는 덮어쓰지 않습니다.
    if (!msg.value.trim() || msg.value === state.autoText) {
      msg.value = item.example;
      state.autoText = item.example;
      updateCounter();
    }
    hideError();
    renderCompose();
  }

  function updateCounter() {
    $("counter").textContent = `${$("message").value.length} / 500`;
  }

  function showError(text) {
    const e = $("formError");
    e.textContent = text;
    e.hidden = false;
  }
  function hideError() { $("formError").hidden = true; }

  async function refresh(quiet) {
    try {
      const res = await API.status();
      if (!res.ok) throw new Error(res.message);
      applyTaken(res.taken);
    } catch (err) {
      if (!quiet) $("tally").textContent = "현황을 불러오지 못했습니다. 네트워크를 확인하고 새로고침을 눌러주세요.";
    }
  }

  function applyTaken(taken) {
    state.taken = taken || [];
    state.loaded = true;
    // 고른 아이템이 그 사이 마감되면 선택을 풀고 알려드립니다.
    const item = selectedItem();
    if (item && item.id !== C.CUSTOM.id && itemStatus(item).disabled) {
      state.selected = null;
      showError(`‘${item.name}’은(는) 방금 다른 위원이 선택해 마감되었습니다. 다른 아이템을 골라주세요.`);
    }
    renderAll();
  }

  async function onSubmit(e) {
    e.preventDefault();
    if (state.submitting) return;
    hideError();
    const item = selectedItem();
    const name = $("memberName").value.trim();
    const message = $("message").value.trim();
    const customName = $("customName").value.trim();
    const customCategory = $("customCategory").value;

    if (!item) return fail("생존템을 1가지 골라주세요.", $("itemList"));
    if (item.id === C.CUSTOM.id && !customName) return fail("제안할 아이템명을 입력해 주세요.", $("customName"));
    if (item.id === C.CUSTOM.id && !customCategory) return fail("제안 아이템의 카테고리를 선택해 주세요.", $("customCategory"));
    if (!name) return fail("위원명을 입력해 주세요.", $("memberName"));
    if (!message) return fail("선정 이유나 응원 메시지를 남겨주세요.", $("message"));

    state.submitting = true;
    renderCompose();
    try {
      const res = await API.submit({
        name, message, item_id: item.id,
        custom_name: item.id === C.CUSTOM.id ? customName : "",
        category: item.id === C.CUSTOM.id ? customCategory : item.category
      });
      state.submitting = false;
      if (res.ok) {
        state.taken = res.taken || state.taken;
        showDone(item.id === C.CUSTOM.id ? customName : item.name);
        return;
      }
      if (res.taken) applyTaken(res.taken);
      showError(res.message || "제출하지 못했습니다. 다시 시도해 주세요.");
      renderCompose();
    } catch (err) {
      state.submitting = false;
      renderCompose();
      showError("제출하지 못했습니다. 네트워크 상태를 확인한 뒤 다시 눌러주세요. (입력한 내용은 그대로 있어요)");
    }
  }

  function fail(text, focusEl) {
    showError(text);
    if (focusEl) {
      focusEl.scrollIntoView({ behavior: "smooth", block: "center" });
      if (focusEl.focus) focusEl.focus({ preventScroll: true });
    }
  }

  function showDone(itemName) {
    clearInterval(timer);
    $("formView").hidden = true;
    $("dock").hidden = true;
    $("doneView").hidden = false;
    $("doneItem").textContent = itemName;
    renderBox("doneBox", true);
    $("doneTally").textContent = `전체 ${total()}/${C.MAX_TOTAL}명 완료`;
    window.scrollTo(0, 0);
    $("doneView").focus();
  }

  // 아이템을 골랐는데 작성 영역이 화면 밖이면 하단 바로 안내합니다.
  let composeVisible = false;
  function updateDock() {
    const item = selectedItem();
    const show = !!item && !composeVisible && !$("formView").hidden;
    $("dock").hidden = !show;
    if (item) $("dockName").textContent = item.id === C.CUSTOM.id ? "직접 제안" : item.name;
  }

  // ---------- 시작 ----------
  if (API.demo) $("demoBanner").hidden = false;
  $("pickForm").addEventListener("submit", onSubmit);
  $("message").addEventListener("input", updateCounter);
  $("customName").addEventListener("input", renderCompose);
  $("refreshBtn").addEventListener("click", () => refresh(false));
  $("dockBtn").addEventListener("click", () => {
    $("compose").scrollIntoView({ behavior: "smooth", block: "start" });
  });
  if ("IntersectionObserver" in window) {
    new IntersectionObserver((entries) => {
      composeVisible = entries[0].isIntersecting;
      updateDock();
    }, { threshold: 0.15 }).observe($("compose"));
  }
  document.addEventListener("visibilitychange", () => {
    if (document.visibilityState === "visible" && !state.submitting) refresh(true);
  });

  renderAll();
  refresh(false);
  const timer = setInterval(() => { if (!state.submitting) refresh(true); }, cfg.REFRESH_MS || 15000);
})();
