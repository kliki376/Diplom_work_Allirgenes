const ALLERGENS = [
  ["celery", "Celery"],
  ["cereals_gluten", "Gluten"],
  ["crustaceans", "Crustaceans"],
  ["eggs", "Eggs"],
  ["fish", "Fish"],
  ["lupin", "Lupin"],
  ["milk", "Milk"],
  ["molluscs", "Molluscs"],
  ["mustard", "Mustard"],
  ["peanuts", "Peanuts"],
  ["sesame", "Sesame"],
  ["soybeans", "Soy"],
  ["sulphites", "Sulphites"],
  ["tree_nuts", "Tree nuts"],
];

const DIETS = [
  ["vegan", "Vegan"],
  ["vegetarian", "Vegetarian"],
  ["keto", "Keto"],
  ["halal", "Halal"],
];

const state = {
  selectedDish: null,
  lastProfile: null,
};

const el = {
  apiUrl: document.querySelector("#apiUrl"),
  healthBadge: document.querySelector("#healthBadge"),
  profileBadge: document.querySelector("#profileBadge"),
  userId: document.querySelector("#userId"),
  email: document.querySelector("#email"),
  fullName: document.querySelector("#fullName"),
  notes: document.querySelector("#notes"),
  query: document.querySelector("#query"),
  allergenOptions: document.querySelector("#allergenOptions"),
  dietOptions: document.querySelector("#dietOptions"),
  noticeArea: document.querySelector("#noticeArea"),
  results: document.querySelector("#results"),
  selectedTitle: document.querySelector("#selectedTitle"),
  selectedMeta: document.querySelector("#selectedMeta"),
  selectedWarnings: document.querySelector("#selectedWarnings"),
  orderBtn: document.querySelector("#orderBtn"),
  historyList: document.querySelector("#historyList"),
  eventLog: document.querySelector("#eventLog"),
};

function apiBase() {
  return el.apiUrl.value.trim().replace(/\/$/, "");
}

function logEvent(message, type = "info") {
  const item = document.createElement("div");
  item.className = "log-item";
  item.textContent = `${new Date().toLocaleTimeString()} - ${message}`;
  el.eventLog.classList.remove("muted");
  el.eventLog.prepend(item);
  if (type === "error") {
    item.style.borderColor = "rgba(165, 61, 61, 0.35)";
  }
}

function setStatus(node, text, kind) {
  node.textContent = text;
  node.className = `status ${kind}`;
}

async function request(path, options = {}) {
  const response = await fetch(`${apiBase()}${path}`, {
    headers: {
      "Content-Type": "application/json",
      ...(options.headers || {}),
    },
    ...options,
  });

  const text = await response.text();
  const payload = text ? JSON.parse(text) : {};
  if (!response.ok) {
    const detail = payload.detail || response.statusText;
    throw new Error(Array.isArray(detail) ? JSON.stringify(detail) : detail);
  }
  return payload;
}

function renderChips(container, items, name) {
  container.innerHTML = "";
  items.forEach(([code, label]) => {
    const chip = document.createElement("label");
    chip.className = "chip";
    chip.innerHTML = `<input type="checkbox" name="${name}" value="${code}" />${label}`;
    container.appendChild(chip);
  });
}

function getChecked(name) {
  return Array.from(document.querySelectorAll(`input[name="${name}"]:checked`)).map((item) => item.value);
}

function setChecked(name, values) {
  const selected = new Set(values || []);
  document.querySelectorAll(`input[name="${name}"]`).forEach((item) => {
    item.checked = selected.has(item.value);
  });
}

function renderNotices(payload) {
  const warnings = payload.warnings || [];
  const suggestions = payload.suggestions || [];
  el.noticeArea.innerHTML = "";

  if (!warnings.length && !suggestions.length) {
    return;
  }

  const box = document.createElement("div");
  box.className = "notice";
  const warningLine = warnings.length ? `<strong>${warnings.join(", ")}</strong>` : "";
  const suggestionLines = suggestions.map((item) => `<div>${item}</div>`).join("");
  box.innerHTML = [warningLine, suggestionLines].filter(Boolean).join("<br />");
  el.noticeArea.appendChild(box);
}

function renderResults(payload) {
  renderNotices(payload);
  el.results.innerHTML = "";

  if (!payload.items || payload.items.length === 0) {
    el.results.innerHTML = `<div class="empty">No safe matches yet. Try a broader query or adjust profile filters.</div>`;
    return;
  }

  payload.items.forEach((dish) => {
    const card = document.createElement("article");
    card.className = "dish-card";
    card.tabIndex = 0;
    card.innerHTML = `
      <div class="dish-title">
        <h3>${escapeHtml(dish.dish_name)}</h3>
        <span class="score">${Math.round((dish.relevance_score || 0) * 100)}%</span>
      </div>
      <p class="muted">${escapeHtml(dish.restaurant_name)}</p>
      <p class="description">${escapeHtml(dish.description || "Ingredient list is unavailable.")}</p>
      <div class="tag-row">
        ${renderTags(dish.allergen_codes, "danger", "no marked allergens")}
        ${renderTags(dish.safety_warnings, "warning")}
      </div>
      <p class="explanation">${escapeHtml(dish.explanation_hint || "Explanation is unavailable.")}</p>
    `;
    card.addEventListener("click", () => selectDish(dish, card));
    card.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        selectDish(dish, card);
      }
    });
    el.results.appendChild(card);
  });
}

function renderTags(values, kind, emptyLabel = "") {
  const items = values && values.length ? values : emptyLabel ? [emptyLabel] : [];
  return items.map((value) => `<span class="tag ${kind}">${escapeHtml(value)}</span>`).join("");
}

function selectDish(dish, card) {
  state.selectedDish = dish;
  document.querySelectorAll(".dish-card").forEach((item) => item.classList.remove("selected"));
  card.classList.add("selected");
  el.selectedTitle.textContent = dish.dish_name;
  el.selectedMeta.textContent = `${dish.restaurant_name} - ${dish.description || "Ingredient list is unavailable."}`;
  el.selectedWarnings.innerHTML = renderTags(dish.allergen_codes, "danger", "no marked allergens");
  if (dish.safety_warnings && dish.safety_warnings.length) {
    el.selectedWarnings.innerHTML += renderTags(dish.safety_warnings, "warning");
  }
  el.orderBtn.disabled = false;
}

function escapeHtml(value) {
  return String(value)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

async function checkHealth() {
  try {
    const payload = await request("/health");
    const ok = payload.status === "healthy";
    setStatus(el.healthBadge, ok ? "healthy" : "degraded", ok ? "ok" : "bad");
    logEvent(`Backend ${payload.status}, database ${payload.database}`);
  } catch (error) {
    setStatus(el.healthBadge, "offline", "bad");
    logEvent(`Health check failed: ${error.message}`, "error");
  }
}

async function createUser() {
  try {
    const payload = await request("/api/profile/users", {
      method: "POST",
      body: JSON.stringify({
        email: el.email.value.trim(),
        full_name: el.fullName.value.trim() || null,
        external_id: `frontend-${Date.now()}`,
      }),
    });
    el.userId.value = payload.id;
    setStatus(el.profileBadge, "created", "ok");
    logEvent(`Created user #${payload.id}`);
  } catch (error) {
    logEvent(`Create user failed: ${error.message}`, "error");
  }
}

async function loadProfile() {
  try {
    const payload = await request(`/api/profile/${el.userId.value}`);
    applyProfile(payload);
    logEvent(`Loaded profile #${payload.user_id}`);
  } catch (error) {
    logEvent(`Load profile failed: ${error.message}`, "error");
  }
}

async function saveProfile() {
  try {
    const userId = el.userId.value;
    const payload = await request(`/api/profile/${userId}`, {
      method: "PUT",
      body: JSON.stringify({
        allergen_codes: getChecked("allergens"),
        dietary_preference_codes: getChecked("diets"),
        notes: el.notes.value.trim() || null,
      }),
    });
    applyProfile(payload);
    logEvent(`Saved profile #${payload.user_id}`);
  } catch (error) {
    logEvent(`Save profile failed: ${error.message}`, "error");
  }
}

function applyProfile(payload) {
  state.lastProfile = payload;
  el.userId.value = payload.user_id;
  el.email.value = payload.email || el.email.value;
  el.fullName.value = payload.full_name || "";
  el.notes.value = payload.notes || "";
  setChecked("allergens", payload.allergen_codes);
  setChecked("diets", payload.dietary_preference_codes);
  setStatus(el.profileBadge, "loaded", "ok");
}

async function runSearch(mode) {
  const userId = el.userId.value;
  const query = encodeURIComponent(el.query.value.trim());
  const path =
    mode === "recommend"
      ? `/api/recommendations?user_id=${userId}&q=${query}&limit=12`
      : `/api/search?user_id=${userId}&q=${query || "safe"}&limit=12`;

  try {
    const payload = await request(path);
    renderResults(payload);
    state.selectedDish = null;
    el.orderBtn.disabled = true;
    el.selectedTitle.textContent = "No dish selected";
    el.selectedMeta.textContent = `${payload.total} items returned. Choose a card to inspect it.`;
    el.selectedWarnings.innerHTML = "";
    logEvent(`${mode === "recommend" ? "Recommendations" : "Search"} returned ${payload.total} items`);
    refreshHistory();
  } catch (error) {
    logEvent(`${mode} failed: ${error.message}`, "error");
  }
}

async function refreshHistory() {
  try {
    const payload = await request(`/api/profile/${el.userId.value}/history?limit=8`);
    if (!payload.items.length) {
      el.historyList.textContent = "Search history is empty.";
      el.historyList.classList.add("muted");
      return;
    }
    el.historyList.classList.remove("muted");
    el.historyList.innerHTML = payload.items
      .map((item) => `<div class="history-item">${escapeHtml(item.query_text)} - ${item.result_count} results</div>`)
      .join("");
  } catch (error) {
    logEvent(`History failed: ${error.message}`, "error");
  }
}

async function createMockOrder() {
  if (!state.selectedDish) {
    return;
  }

  try {
    const payload = await request("/api/webhooks/tilda/order", {
      method: "POST",
      body: JSON.stringify({
        email: el.email.value.trim() || undefined,
        external_id: state.lastProfile ? state.lastProfile.external_id : undefined,
        dish_id: state.selectedDish.dish_id,
        dish_name: state.selectedDish.dish_name,
        restaurant_name: state.selectedDish.restaurant_name,
        quantity: 1,
        comment: "Created from static frontend demo",
      }),
    });
    logEvent(`Mock order #${payload.event_id} created for ${state.selectedDish.dish_name}`);
  } catch (error) {
    logEvent(`Mock order failed: ${error.message}`, "error");
  }
}

function boot() {
  renderChips(el.allergenOptions, ALLERGENS, "allergens");
  renderChips(el.dietOptions, DIETS, "diets");
  setChecked("allergens", ["peanuts", "milk"]);
  setChecked("diets", ["vegetarian"]);
  el.notes.value = "Demo profile: avoid peanuts and milk.";

  document.querySelector("#checkHealthBtn").addEventListener("click", checkHealth);
  document.querySelector("#createUserBtn").addEventListener("click", createUser);
  document.querySelector("#loadProfileBtn").addEventListener("click", loadProfile);
  document.querySelector("#saveProfileBtn").addEventListener("click", saveProfile);
  document.querySelector("#searchBtn").addEventListener("click", () => runSearch("search"));
  document.querySelector("#recommendBtn").addEventListener("click", () => runSearch("recommend"));
  document.querySelector("#historyBtn").addEventListener("click", refreshHistory);
  el.orderBtn.addEventListener("click", createMockOrder);

  el.query.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      runSearch("search");
    }
  });
}

boot();
