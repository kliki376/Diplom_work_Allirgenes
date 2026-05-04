const ALLERGENS = [
  ["celery", { en: "Celery", ru: "Сельдерей" }],
  ["cereals_gluten", { en: "Gluten", ru: "Глютен" }],
  ["crustaceans", { en: "Crustaceans", ru: "Ракообразные" }],
  ["eggs", { en: "Eggs", ru: "Яйца" }],
  ["fish", { en: "Fish", ru: "Рыба" }],
  ["lupin", { en: "Lupin", ru: "Люпин" }],
  ["milk", { en: "Milk", ru: "Молоко" }],
  ["molluscs", { en: "Molluscs", ru: "Моллюски" }],
  ["mustard", { en: "Mustard", ru: "Горчица" }],
  ["peanuts", { en: "Peanuts", ru: "Арахис" }],
  ["sesame", { en: "Sesame", ru: "Кунжут" }],
  ["soybeans", { en: "Soy", ru: "Соя" }],
  ["sulphites", { en: "Sulphites", ru: "Сульфиты" }],
  ["tree_nuts", { en: "Tree nuts", ru: "Орехи" }],
];

const DIETS = [
  ["vegan", { en: "Vegan", ru: "Веган" }],
  ["vegetarian", { en: "Vegetarian", ru: "Вегетарианец" }],
  ["keto", { en: "Keto", ru: "Кето" }],
  ["halal", { en: "Halal", ru: "Халяль" }],
];

const I18N = {
  en: {
    brandEyebrow: "Diploma MVP",
    brandTitle: "Food Safety",
    languageLabel: "Language",
    backendTitle: "Backend",
    apiUrl: "API URL",
    checkBackend: "Check backend",
    profileTitle: "Profile",
    userId: "User ID",
    load: "Load",
    fullName: "Full name",
    allergens: "Allergens",
    diet: "Diet",
    notes: "Notes",
    notesPlaceholder: "Preferences, dislikes, sensitivity notes",
    createUser: "Create user",
    saveProfile: "Save profile",
    catalogEyebrow: "Personalized catalog",
    searchTitle: "Find safe dishes",
    search: "Search",
    recommend: "Recommend",
    selectedEyebrow: "Selected dish",
    noDishSelected: "No dish selected",
    selectedHint: "Choose a dish card to inspect safety details and create a mock order.",
    createOrder: "Create mock order",
    history: "History",
    refresh: "Refresh",
    noHistoryLoaded: "No history loaded.",
    eventLog: "Event log",
    ready: "Ready.",
    notChecked: "not checked",
    empty: "empty",
    healthy: "healthy",
    degraded: "degraded",
    offline: "offline",
    created: "created",
    loaded: "loaded",
    noSafeMatches: "No safe matches yet. Try a broader query or adjust profile filters.",
    ingredientUnavailable: "Ingredient list is unavailable.",
    noMarkedAllergens: "no marked allergens",
    explanationUnavailable: "Explanation is unavailable.",
    safetyNotes: "Safety notes",
    backendStatus: (status, db) => `Backend ${status}, database ${db}`,
    healthFailed: (message) => `Health check failed: ${message}`,
    createdUser: (id) => `Created user #${id}`,
    createUserFailed: (message) => `Create user failed: ${message}`,
    loadedProfile: (id) => `Loaded profile #${id}`,
    loadProfileFailed: (message) => `Load profile failed: ${message}`,
    savedProfile: (id) => `Saved profile #${id}`,
    saveProfileFailed: (message) => `Save profile failed: ${message}`,
    returnedItems: (mode, total) => `${mode === "recommend" ? "Recommendations" : "Search"} returned ${total} items`,
    modeFailed: (mode, message) => `${mode} failed: ${message}`,
    itemsReturned: (total) => `${total} items returned. Choose a card to inspect it.`,
    historyEmpty: "Search history is empty.",
    historyItem: (query, count) => `${query} - ${count} results`,
    historyFailed: (message) => `History failed: ${message}`,
    mockOrderCreated: (id, dish) => `Mock order #${id} created for ${dish}`,
    mockOrderFailed: (message) => `Mock order failed: ${message}`,
    orderComment: "Created from static frontend demo",
    defaultQuery: "light soup without peanuts",
    defaultNotes: "Demo profile: avoid peanuts and milk.",
  },
  ru: {
    brandEyebrow: "Дипломный MVP",
    brandTitle: "Безопасная еда",
    languageLabel: "Язык",
    backendTitle: "Backend",
    apiUrl: "API URL",
    checkBackend: "Проверить backend",
    profileTitle: "Профиль",
    userId: "ID пользователя",
    load: "Загрузить",
    fullName: "Имя",
    allergens: "Аллергены",
    diet: "Питание",
    notes: "Заметки",
    notesPlaceholder: "Предпочтения, нелюбимые продукты, чувствительность",
    createUser: "Создать",
    saveProfile: "Сохранить",
    catalogEyebrow: "Персональный каталог",
    searchTitle: "Найти безопасные блюда",
    search: "Поиск",
    recommend: "Рекомендовать",
    selectedEyebrow: "Выбранное блюдо",
    noDishSelected: "Блюдо не выбрано",
    selectedHint: "Выберите карточку блюда, чтобы посмотреть безопасность и создать mock-заказ.",
    createOrder: "Создать mock-заказ",
    history: "История",
    refresh: "Обновить",
    noHistoryLoaded: "История не загружена.",
    eventLog: "Журнал событий",
    ready: "Готово.",
    notChecked: "не проверено",
    empty: "пусто",
    healthy: "здоров",
    degraded: "частично",
    offline: "offline",
    created: "создан",
    loaded: "загружен",
    noSafeMatches: "Безопасные совпадения не найдены. Расширьте запрос или измените фильтры профиля.",
    ingredientUnavailable: "Состав недоступен.",
    noMarkedAllergens: "нет отмеченных аллергенов",
    explanationUnavailable: "Объяснение недоступно.",
    safetyNotes: "Предупреждения",
    backendStatus: (status, db) => `Backend: ${status}, база данных: ${db}`,
    healthFailed: (message) => `Проверка backend не удалась: ${message}`,
    createdUser: (id) => `Создан пользователь #${id}`,
    createUserFailed: (message) => `Не удалось создать пользователя: ${message}`,
    loadedProfile: (id) => `Загружен профиль #${id}`,
    loadProfileFailed: (message) => `Не удалось загрузить профиль: ${message}`,
    savedProfile: (id) => `Сохранен профиль #${id}`,
    saveProfileFailed: (message) => `Не удалось сохранить профиль: ${message}`,
    returnedItems: (mode, total) => `${mode === "recommend" ? "Рекомендации" : "Поиск"}: ${total} блюд`,
    modeFailed: (mode, message) => `${mode === "recommend" ? "Рекомендации" : "Поиск"} не выполнен: ${message}`,
    itemsReturned: (total) => `Найдено блюд: ${total}. Выберите карточку для деталей.`,
    historyEmpty: "История поиска пуста.",
    historyItem: (query, count) => `${query} - результатов: ${count}`,
    historyFailed: (message) => `Не удалось загрузить историю: ${message}`,
    mockOrderCreated: (id, dish) => `Mock-заказ #${id} создан для ${dish}`,
    mockOrderFailed: (message) => `Не удалось создать mock-заказ: ${message}`,
    orderComment: "Создано из статического frontend demo",
    defaultQuery: "легкий суп без арахиса",
    defaultNotes: "Демо-профиль: избегать арахиса и молока.",
  },
};

Object.assign(I18N.en, {
  brandTitle: "SafeBite",
  backendTitle: "Connection",
  heroEyebrow: "Eat with confidence",
  heroTitle: "Your menu, filtered for your allergies",
  heroSubtitle:
    "Build a safety profile once, then search dishes with allergen filtering, explanations, and quick ordering.",
  heroMetricAllergens: "EU allergens",
  heroMetricExplain: "clear explanations",
  heroMetricPayments: "real payments in MVP",
  registrationEyebrow: "Personal safety profile",
  registrationTitle: "Create your account",
  registrationSubtitle: "Tell us who you are and which allergens must be excluded before you search the menu.",
  firstName: "First name",
  lastNameOptional: "Last name optional",
  login: "Login",
  password: "Password",
  notificationEmail: "Email for notifications",
  notificationFuture: "Notifications are not sent yet. This field is saved as a future integration point.",
  chooseAllergens: "Choose allergens",
  useDemo: "Use demo profile",
  finishRegistration: "Continue",
  openRegistration: "Open registration",
  registrationFailed: (message) => `Registration failed: ${message}`,
  registrationComplete: (id) => `Registration complete. User #${id} is ready.`,
  demoProfileReady: "Demo profile is ready.",
  registrationNotes: (email, login) =>
    `Notification email (future): ${email}. Login: ${login}. Password is not stored in this demo frontend.`,
});

Object.assign(I18N.ru, {
  brandTitle: "SafeBite",
  backendTitle: "Подключение",
  heroEyebrow: "Ешьте спокойнее",
  heroTitle: "Меню, отфильтрованное под ваши аллергии",
  heroSubtitle:
    "Заполните профиль безопасности один раз, а затем ищите блюда с фильтрацией аллергенов, объяснениями и быстрым заказом.",
  heroMetricAllergens: "аллергенов ЕС",
  heroMetricExplain: "понятные объяснения",
  heroMetricPayments: "реальных платежей в MVP",
  registrationEyebrow: "Персональный профиль безопасности",
  registrationTitle: "Создайте аккаунт",
  registrationSubtitle: "Расскажите, кто вы, и какие аллергены нужно исключить до поиска блюд.",
  firstName: "Имя",
  lastNameOptional: "Фамилия необязательно",
  login: "Логин",
  password: "Пароль",
  notificationEmail: "Почта для уведомлений",
  notificationFuture: "Уведомления пока не отправляются. Поле сохраняется как задел для будущей интеграции.",
  chooseAllergens: "Выберите аллергены",
  useDemo: "Демо-профиль",
  finishRegistration: "Продолжить",
  openRegistration: "Открыть регистрацию",
  registrationFailed: (message) => `Регистрация не удалась: ${message}`,
  registrationComplete: (id) => `Регистрация завершена. Пользователь #${id} готов.`,
  demoProfileReady: "Демо-профиль готов.",
  registrationNotes: (email, login) =>
    `Почта для уведомлений (будущая функция): ${email}. Логин: ${login}. Пароль не сохраняется в этом demo-frontend.`,
});

const state = {
  language: localStorage.getItem("frontendLanguage") || "en",
  selectedDish: null,
  selectedCard: null,
  lastPayload: null,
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
  registrationModal: document.querySelector("#registrationModal"),
  registrationForm: document.querySelector("#registrationForm"),
  regFirstName: document.querySelector("#regFirstName"),
  regLastName: document.querySelector("#regLastName"),
  regLogin: document.querySelector("#regLogin"),
  regPassword: document.querySelector("#regPassword"),
  regNotificationEmail: document.querySelector("#regNotificationEmail"),
  registrationAllergenOptions: document.querySelector("#registrationAllergenOptions"),
};

function t(key, ...args) {
  const value = I18N[state.language][key] ?? I18N.en[key] ?? key;
  return typeof value === "function" ? value(...args) : value;
}

function apiBase() {
  return el.apiUrl.value.trim().replace(/\/$/, "");
}

function logEvent(message, type = "info") {
  const item = document.createElement("div");
  item.className = "log-item";
  item.textContent = `${new Date().toLocaleTimeString()} - ${message}`;
  el.eventLog.classList.remove("muted");
  if (el.eventLog.dataset.i18n) {
    el.eventLog.textContent = "";
    delete el.eventLog.dataset.i18n;
  }
  el.eventLog.prepend(item);
  if (type === "error") {
    item.style.borderColor = "rgba(165, 61, 61, 0.35)";
  }
}

function setStatus(node, key, kind) {
  node.dataset.statusKey = key;
  node.textContent = t(key);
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
  const checked = getChecked(name);
  container.innerHTML = "";
  items.forEach(([code, labels]) => {
    const chip = document.createElement("label");
    chip.className = "chip";
    chip.innerHTML = `<input type="checkbox" name="${name}" value="${code}" />${labels[state.language]}`;
    container.appendChild(chip);
  });
  setChecked(name, checked);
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
  const warningLine = warnings.length ? `<strong>${t("safetyNotes")}: ${warnings.join(", ")}</strong>` : "";
  const suggestionLines = suggestions.map((item) => `<div>${escapeHtml(item)}</div>`).join("");
  box.innerHTML = [warningLine, suggestionLines].filter(Boolean).join("<br />");
  el.noticeArea.appendChild(box);
}

function renderResults(payload) {
  state.lastPayload = payload;
  renderNotices(payload);
  el.results.innerHTML = "";

  if (!payload.items || payload.items.length === 0) {
    el.results.innerHTML = `<div class="empty">${t("noSafeMatches")}</div>`;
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
      <p class="description">${escapeHtml(dish.description || t("ingredientUnavailable"))}</p>
      <div class="tag-row">
        ${renderTags(dish.allergen_codes, "danger", t("noMarkedAllergens"))}
        ${renderTags(dish.safety_warnings, "warning")}
      </div>
      <p class="explanation">${escapeHtml(dish.explanation_hint || t("explanationUnavailable"))}</p>
    `;
    card.addEventListener("click", () => selectDish(dish, card));
    card.addEventListener("keydown", (event) => {
      if (event.key === "Enter") {
        selectDish(dish, card);
      }
    });
    el.results.appendChild(card);

    if (state.selectedDish && state.selectedDish.dish_id === dish.dish_id) {
      selectDish(dish, card);
    }
  });
}

function renderTags(values, kind, emptyLabel = "") {
  const items = values && values.length ? values : emptyLabel ? [emptyLabel] : [];
  return items.map((value) => `<span class="tag ${kind}">${escapeHtml(value)}</span>`).join("");
}

function selectDish(dish, card) {
  state.selectedDish = dish;
  state.selectedCard = card;
  document.querySelectorAll(".dish-card").forEach((item) => item.classList.remove("selected"));
  card.classList.add("selected");
  el.selectedTitle.textContent = dish.dish_name;
  el.selectedMeta.textContent = `${dish.restaurant_name} - ${dish.description || t("ingredientUnavailable")}`;
  el.selectedWarnings.innerHTML = renderTags(dish.allergen_codes, "danger", t("noMarkedAllergens"));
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
    logEvent(t("backendStatus", payload.status, payload.database));
  } catch (error) {
    setStatus(el.healthBadge, "offline", "bad");
    logEvent(t("healthFailed", error.message), "error");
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
    logEvent(t("createdUser", payload.id));
  } catch (error) {
    logEvent(t("createUserFailed", error.message), "error");
  }
}

async function loadProfile() {
  try {
    const payload = await request(`/api/profile/${el.userId.value}`);
    applyProfile(payload);
    logEvent(t("loadedProfile", payload.user_id));
  } catch (error) {
    logEvent(t("loadProfileFailed", error.message), "error");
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
    logEvent(t("savedProfile", payload.user_id));
  } catch (error) {
    logEvent(t("saveProfileFailed", error.message), "error");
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

function showRegistrationModal() {
  el.registrationModal.classList.add("open");
  document.body.classList.add("modal-open");
  window.setTimeout(() => el.regFirstName.focus(), 0);
}

function hideRegistrationModal() {
  el.registrationModal.classList.remove("open");
  document.body.classList.remove("modal-open");
}

async function findOrCreateRegisteredUser(payload) {
  try {
    return await request("/api/profile/users", {
      method: "POST",
      body: JSON.stringify({
        email: payload.notificationEmail,
        full_name: payload.fullName,
        external_id: payload.login,
      }),
    });
  } catch (error) {
    if (!error.message.includes("already exists")) {
      throw error;
    }
    const lookup = await request(`/api/profile/lookup/by-identity?email=${encodeURIComponent(payload.notificationEmail)}`);
    return { id: lookup.user_id, email: lookup.email, full_name: lookup.full_name, external_id: lookup.external_id };
  }
}

async function handleRegistration(event) {
  event.preventDefault();
  const firstName = el.regFirstName.value.trim();
  const lastName = el.regLastName.value.trim();
  const login = el.regLogin.value.trim();
  const notificationEmail = el.regNotificationEmail.value.trim();
  const password = el.regPassword.value;

  if (!firstName || !login || !notificationEmail || !password) {
    return;
  }

  const fullName = [firstName, lastName].filter(Boolean).join(" ");
  const selectedAllergens = getChecked("registrationAllergens");

  try {
    const user = await findOrCreateRegisteredUser({ notificationEmail, fullName, login });
    el.userId.value = user.id;
    el.email.value = notificationEmail;
    el.fullName.value = fullName;
    el.notes.value = t("registrationNotes", notificationEmail, login);
    setChecked("allergens", selectedAllergens);
    setChecked("diets", []);

    const profile = await request(`/api/profile/${user.id}`, {
      method: "PUT",
      body: JSON.stringify({
        allergen_codes: selectedAllergens,
        dietary_preference_codes: [],
        notes: el.notes.value,
      }),
    });
    applyProfile(profile);
    hideRegistrationModal();
    logEvent(t("registrationComplete", profile.user_id));
  } catch (error) {
    logEvent(t("registrationFailed", error.message), "error");
  }
}

async function useDemoProfile() {
  try {
    const profile = await request("/api/profile/lookup/by-identity?email=demo@example.com");
    applyProfile(profile);
    hideRegistrationModal();
    logEvent(t("demoProfileReady"));
  } catch (error) {
    logEvent(t("loadProfileFailed", error.message), "error");
  }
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
    state.selectedDish = null;
    state.selectedCard = null;
    renderResults(payload);
    el.orderBtn.disabled = true;
    el.selectedTitle.textContent = t("noDishSelected");
    el.selectedMeta.textContent = t("itemsReturned", payload.total);
    el.selectedWarnings.innerHTML = "";
    logEvent(t("returnedItems", mode, payload.total));
    refreshHistory();
  } catch (error) {
    logEvent(t("modeFailed", mode, error.message), "error");
  }
}

async function refreshHistory() {
  try {
    const payload = await request(`/api/profile/${el.userId.value}/history?limit=8`);
    if (!payload.items.length) {
      el.historyList.textContent = t("historyEmpty");
      el.historyList.classList.add("muted");
      return;
    }
    el.historyList.classList.remove("muted");
    el.historyList.innerHTML = payload.items
      .map((item) => `<div class="history-item">${escapeHtml(t("historyItem", item.query_text, item.result_count))}</div>`)
      .join("");
  } catch (error) {
    logEvent(t("historyFailed", error.message), "error");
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
        comment: t("orderComment"),
      }),
    });
    logEvent(t("mockOrderCreated", payload.event_id, state.selectedDish.dish_name));
  } catch (error) {
    logEvent(t("mockOrderFailed", error.message), "error");
  }
}

function applyLanguage(language) {
  state.language = language;
  localStorage.setItem("frontendLanguage", language);
  document.documentElement.lang = language;

  document.querySelectorAll("[data-i18n]").forEach((node) => {
    node.textContent = t(node.dataset.i18n);
  });
  document.querySelectorAll("[data-i18n-placeholder]").forEach((node) => {
    node.placeholder = t(node.dataset.i18nPlaceholder);
  });
  document.querySelectorAll("[data-status-key]").forEach((node) => {
    node.textContent = t(node.dataset.statusKey);
  });
  document.querySelectorAll(".segment").forEach((button) => {
    button.classList.toggle("active", button.dataset.lang === language);
  });

  renderChips(el.allergenOptions, ALLERGENS, "allergens");
  renderChips(el.dietOptions, DIETS, "diets");
  renderChips(el.registrationAllergenOptions, ALLERGENS, "registrationAllergens");

  if (!el.query.dataset.userEdited) {
    el.query.value = t("defaultQuery");
  }
  if (!el.notes.dataset.userEdited) {
    el.notes.value = t("defaultNotes");
  }
  if (state.lastPayload) {
    renderResults(state.lastPayload);
  }
  if (!state.selectedDish) {
    el.selectedTitle.textContent = t("noDishSelected");
    el.selectedMeta.textContent = t("selectedHint");
  }
  if (el.historyList.dataset.i18n) {
    el.historyList.textContent = t(el.historyList.dataset.i18n);
  }
}

function boot() {
  renderChips(el.allergenOptions, ALLERGENS, "allergens");
  renderChips(el.dietOptions, DIETS, "diets");
  renderChips(el.registrationAllergenOptions, ALLERGENS, "registrationAllergens");
  setChecked("allergens", ["peanuts", "milk"]);
  setChecked("diets", ["vegetarian"]);

  document.querySelector("#checkHealthBtn").addEventListener("click", checkHealth);
  document.querySelector("#createUserBtn").addEventListener("click", createUser);
  document.querySelector("#loadProfileBtn").addEventListener("click", loadProfile);
  document.querySelector("#saveProfileBtn").addEventListener("click", saveProfile);
  document.querySelector("#openRegistrationBtn").addEventListener("click", showRegistrationModal);
  document.querySelector("#searchBtn").addEventListener("click", () => runSearch("search"));
  document.querySelector("#recommendBtn").addEventListener("click", () => runSearch("recommend"));
  document.querySelector("#historyBtn").addEventListener("click", refreshHistory);
  document.querySelector("#demoLoginBtn").addEventListener("click", useDemoProfile);
  el.registrationForm.addEventListener("submit", handleRegistration);
  document.querySelectorAll(".segment").forEach((button) => {
    button.addEventListener("click", () => applyLanguage(button.dataset.lang));
  });
  el.orderBtn.addEventListener("click", createMockOrder);

  el.query.addEventListener("input", () => {
    el.query.dataset.userEdited = "true";
  });
  el.notes.addEventListener("input", () => {
    el.notes.dataset.userEdited = "true";
  });
  el.query.addEventListener("keydown", (event) => {
    if (event.key === "Enter") {
      runSearch("search");
    }
  });

  applyLanguage(state.language);
  showRegistrationModal();
}

boot();
