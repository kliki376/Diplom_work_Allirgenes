const API_BASE = window.location.protocol === "file:" ? "http://127.0.0.1:8000" : window.location.origin;

const ALLERGENS = [
  ["peanuts", "Арахис", "https://images.unsplash.com/photo-1599599810769-bcde5a160d32?auto=format&fit=crop&w=500&q=80"],
  ["milk", "Молоко", "https://images.unsplash.com/photo-1563636619-e9143da7973b?auto=format&fit=crop&w=500&q=80"],
  ["tree_nuts", "Орехи", "https://images.unsplash.com/photo-1508747703725-719777637510?auto=format&fit=crop&w=500&q=80"],
  ["eggs", "Яйца", "https://images.unsplash.com/photo-1582722872445-44dc5f7e3c8f?auto=format&fit=crop&w=500&q=80"],
  ["fish", "Рыба", "https://images.unsplash.com/photo-1519708227418-c8fd9a32b7a2?auto=format&fit=crop&w=500&q=80"],
  ["crustaceans", "Ракообразные", "https://images.unsplash.com/photo-1565680018434-b513d5e5fd47?auto=format&fit=crop&w=500&q=80"],
  ["cereals_gluten", "Глютен", "https://images.unsplash.com/photo-1509440159596-0249088772ff?auto=format&fit=crop&w=500&q=80"],
  ["soybeans", "Соя", "https://images.unsplash.com/photo-1586201375761-83865001e31c?auto=format&fit=crop&w=500&q=80"],
  ["sesame", "Кунжут", "https://images.unsplash.com/photo-1604908812865-596a0f64a9e4?auto=format&fit=crop&w=500&q=80"],
  ["celery", "Сельдерей", "https://images.unsplash.com/photo-1580391564590-aeca65c5e2d3?auto=format&fit=crop&w=500&q=80"],
  ["mustard", "Горчица", "https://images.unsplash.com/photo-1474979266404-7eaacbcd87c5?auto=format&fit=crop&w=500&q=80"],
  ["molluscs", "Моллюски", "https://images.unsplash.com/photo-1559737558-2f5a35f4523b?auto=format&fit=crop&w=500&q=80"],
  ["lupin", "Люпин", "https://images.unsplash.com/photo-1464965911861-746a04b4bca6?auto=format&fit=crop&w=500&q=80"],
  ["sulphites", "Сульфиты", "https://images.unsplash.com/photo-1510812431401-41d2bd2722f3?auto=format&fit=crop&w=500&q=80"],
];

const ALLERGEN_LABELS = Object.fromEntries(ALLERGENS.map(([code, label]) => [code, label]));

const RESTAURANT_IMAGES = {
  "Green Bowl": "https://images.unsplash.com/photo-1540420773420-3366772f4999?auto=format&fit=crop&w=1000&q=80",
  "Asian Street": "https://images.unsplash.com/photo-1555126634-323283e090fa?auto=format&fit=crop&w=1000&q=80",
  "Nordic Fish": "https://images.unsplash.com/photo-1501595091296-3aa970afb3ff?auto=format&fit=crop&w=1000&q=80",
  "Bakery Lab": "https://images.unsplash.com/photo-1509440159596-0249088772ff?auto=format&fit=crop&w=1000&q=80",
  "Вкусно и точка": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=1000&q=80",
  "Pizza Napoli": "https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=1000&q=80",
  "Хинкали и Вино": "https://images.unsplash.com/photo-1573821663912-569905455b1c?auto=format&fit=crop&w=1000&q=80",
  "Домашняя кухня": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=1000&q=80",
  "Sushi Time": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=1000&q=80",
  "Steak House": "https://images.unsplash.com/photo-1558030006-450675393462?auto=format&fit=crop&w=1000&q=80",
  "Vegan Garden": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=1000&q=80",
};

const DISH_IMAGES = {
  "Tomato Basil Soup": "https://images.unsplash.com/photo-1547592166-23ac45744acd?auto=format&fit=crop&w=800&q=80",
  "Quinoa Avocado Bowl": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
  "Sesame Tofu Salad": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?auto=format&fit=crop&w=800&q=80",
  "Peanut Noodles": "https://images.unsplash.com/photo-1552611052-33e04de081de?auto=format&fit=crop&w=800&q=80",
  "Shrimp Rice Bowl": "https://images.unsplash.com/photo-1563379926898-05f4575a45d8?auto=format&fit=crop&w=800&q=80",
  "Chicken Rice Soup": "https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?auto=format&fit=crop&w=800&q=80",
  "Grilled Salmon": "https://images.unsplash.com/photo-1485921325833-c519f76c4927?auto=format&fit=crop&w=800&q=80",
  "Creamy Cod Chowder": "https://images.unsplash.com/photo-1604152135912-04a022e23696?auto=format&fit=crop&w=800&q=80",
  "Buckwheat Mushroom Plate": "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=800&q=80",
  "Almond Croissant": "https://images.unsplash.com/photo-1555507036-ab1f4038808a?auto=format&fit=crop&w=800&q=80",
  "Berry Oat Cup": "https://images.unsplash.com/photo-1511690743698-d9d85f2fbf38?auto=format&fit=crop&w=800&q=80",
  "Гранд Бургер": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
  "Картофель фри": "https://images.unsplash.com/photo-1576107232684-1279f390859f?auto=format&fit=crop&w=800&q=80",
  "Чикен ролл": "https://images.unsplash.com/photo-1626700051175-6818013e1d4f?auto=format&fit=crop&w=800&q=80",
  "Пицца Маргарита": "https://images.unsplash.com/photo-1574071318508-1cdbab80d002?auto=format&fit=crop&w=800&q=80",
  "Пицца Пепперони": "https://images.unsplash.com/photo-1628840042765-356cda07504e?auto=format&fit=crop&w=800&q=80",
  "Хинкали с говядиной": "https://images.unsplash.com/photo-1601050690597-df0568f70950?auto=format&fit=crop&w=800&q=80",
  "Овощи на гриле": "https://images.unsplash.com/photo-1543352634-a1c51d9f1fa7?auto=format&fit=crop&w=800&q=80",
  "Куриный суп с лапшой": "https://images.unsplash.com/photo-1582878826629-29b7ad1cdc43?auto=format&fit=crop&w=800&q=80",
  "Ролл Филадельфия": "https://images.unsplash.com/photo-1579871494447-9811cf80d66c?auto=format&fit=crop&w=800&q=80",
  "Стейк рибай": "https://images.unsplash.com/photo-1558030006-450675393462?auto=format&fit=crop&w=800&q=80",
  "Боул с нутом": "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?auto=format&fit=crop&w=800&q=80",
};

const PAYMENT_LABELS = {
  cash: "Наличными при получении",
  online: "Картой онлайн",
  courier_card: "Картой курьеру",
};

const state = {
  activeView: "home",
  previousView: "home",
  user: null,
  profile: null,
  delivery: {
    phone: "+7 999 123-45-67",
    address: "Москва, Тверская 12, кв. 18",
  },
  card: null,
  paymentMethod: "cash",
  restaurants: [],
  currentRestaurant: null,
  dishes: [],
  selectedDish: null,
  cart: [],
  orders: [],
};

const el = {
  homeView: document.querySelector("#homeView"),
  restaurantView: document.querySelector("#restaurantView"),
  profileView: document.querySelector("#profileView"),
  restaurantGrid: document.querySelector("#restaurantGrid"),
  restaurantSearch: document.querySelector("#restaurantSearch"),
  backHomeBtn: document.querySelector("#backHomeBtn"),
  backFromProfileBtn: document.querySelector("#backFromProfileBtn"),
  restaurantHero: document.querySelector("#restaurantHero"),
  menuTitle: document.querySelector("#menuTitle"),
  dishSearch: document.querySelector("#dishSearch"),
  dishGrid: document.querySelector("#dishGrid"),
  accountBtn: document.querySelector("#accountBtn"),
  accountStatus: document.querySelector("#accountStatus"),
  profileOrdersCount: document.querySelector("#profileOrdersCount"),
  profilePageHint: document.querySelector("#profilePageHint"),
  cartBtn: document.querySelector("#cartBtn"),
  cartCount: document.querySelector("#cartCount"),
  cartDrawer: document.querySelector("#cartDrawer"),
  profileForm: document.querySelector("#profileForm"),
  emailInput: document.querySelector("#emailInput"),
  nameInput: document.querySelector("#nameInput"),
  phoneInput: document.querySelector("#phoneInput"),
  addressInput: document.querySelector("#addressInput"),
  loadAccountBtn: document.querySelector("#loadAccountBtn"),
  logoutBtn: document.querySelector("#logoutBtn"),
  allergenGrid: document.querySelector("#allergenGrid"),
  clearAllergensBtn: document.querySelector("#clearAllergensBtn"),
  clearOrdersBtn: document.querySelector("#clearOrdersBtn"),
  demoLoginBtn: document.querySelector("#demoLoginBtn"),
  profileMessage: document.querySelector("#profileMessage"),
  profileHint: document.querySelector("#profileHint"),
  ordersList: document.querySelector("#ordersList"),
  cartItems: document.querySelector("#cartItems"),
  cartTotal: document.querySelector("#cartTotal"),
  checkoutForm: document.querySelector("#checkoutForm"),
  checkoutAddress: document.querySelector("#checkoutAddress"),
  checkoutEntrance: document.querySelector("#checkoutEntrance"),
  checkoutFloor: document.querySelector("#checkoutFloor"),
  checkoutComment: document.querySelector("#checkoutComment"),
  checkoutName: document.querySelector("#checkoutName"),
  checkoutPhone: document.querySelector("#checkoutPhone"),
  checkoutBtn: document.querySelector("#checkoutBtn"),
  orderSuccess: document.querySelector("#orderSuccess"),
  addCardBtn: document.querySelector("#addCardBtn"),
  onlineCardLabel: document.querySelector("#onlineCardLabel"),
  dishModal: document.querySelector("#dishModal"),
  modalImage: document.querySelector("#modalImage"),
  modalRestaurant: document.querySelector("#modalRestaurant"),
  modalTitle: document.querySelector("#modalTitle"),
  modalDescription: document.querySelector("#modalDescription"),
  modalSafety: document.querySelector("#modalSafety"),
  modalAllergens: document.querySelector("#modalAllergens"),
  modalAddBtn: document.querySelector("#modalAddBtn"),
  cardModal: document.querySelector("#cardModal"),
  cardForm: document.querySelector("#cardForm"),
  cardNumberInput: document.querySelector("#cardNumberInput"),
  cardExpiryInput: document.querySelector("#cardExpiryInput"),
  cardCvvInput: document.querySelector("#cardCvvInput"),
  cardNameInput: document.querySelector("#cardNameInput"),
  cardPreviewNumber: document.querySelector("#cardPreviewNumber"),
  cardPreviewName: document.querySelector("#cardPreviewName"),
};

function storageEmail() {
  return (el.emailInput.value.trim() || state.user?.email || "guest").toLowerCase();
}

function ordersKey(email = storageEmail()) {
  return `safeBiteOrders:${email}`;
}

function deliveryKey(email = storageEmail()) {
  return `safeBiteDelivery:${email}`;
}

function cardKey(email = storageEmail()) {
  return `safeBiteCard:${email}`;
}

function moneyForDish(dish) {
  return 280 + (dish.id % 7) * 45;
}

function restaurantImage(name) {
  return RESTAURANT_IMAGES[name] || "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?auto=format&fit=crop&w=1000&q=80";
}

function dishImage(name) {
  return DISH_IMAGES[name] || "https://images.unsplash.com/photo-1504674900247-0877df9cc836?auto=format&fit=crop&w=800&q=80";
}

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE}${path}`, {
    headers: { "Content-Type": "application/json", ...(options.headers || {}) },
    ...options,
  });
  const text = await response.text();
  const payload = text ? JSON.parse(text) : null;
  if (!response.ok) {
    throw new Error(payload?.detail || response.statusText);
  }
  return payload;
}

function escapeHtml(value) {
  return String(value ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#039;");
}

function selectedAllergens() {
  return Array.from(document.querySelectorAll('input[name="allergens"]:checked')).map((input) => input.value);
}

function setSelectedAllergens(codes) {
  const selected = new Set(codes || []);
  document.querySelectorAll('input[name="allergens"]').forEach((input) => {
    input.checked = selected.has(input.value);
  });
}

function renderAllergenCards() {
  el.allergenGrid.innerHTML = ALLERGENS.map(
    ([code, label, image]) => `
      <label class="allergen-card" style="background-image: url('${image}')">
        <input type="checkbox" name="allergens" value="${code}" />
        <span>${label}</span>
      </label>
    `,
  ).join("");
}

function loadSavedDelivery(email = storageEmail()) {
  try {
    const saved = JSON.parse(localStorage.getItem(deliveryKey(email)) || "null");
    if (saved && typeof saved === "object") {
      state.delivery = { ...state.delivery, ...saved };
    }
  } catch {
    localStorage.removeItem(deliveryKey(email));
  }
  el.phoneInput.value = state.delivery.phone;
  el.addressInput.value = state.delivery.address;
  syncCheckoutFields();
}

function saveDelivery(email = storageEmail()) {
  state.delivery = {
    phone: el.phoneInput.value.trim(),
    address: el.addressInput.value.trim(),
  };
  localStorage.setItem(deliveryKey(email), JSON.stringify(state.delivery));
}

function loadSavedCard(email = storageEmail()) {
  try {
    state.card = JSON.parse(localStorage.getItem(cardKey(email)) || "null");
  } catch {
    localStorage.removeItem(cardKey(email));
    state.card = null;
  }
  renderPaymentState();
}

function saveCard(email = storageEmail()) {
  if (state.card) {
    localStorage.setItem(cardKey(email), JSON.stringify(state.card));
  }
  renderPaymentState();
}

async function loadOrders() {
  if (!state.profile) {
    state.orders = [];
    renderOrders();
    return;
  }
  const payload = await request(`/api/orders?user_id=${state.profile.user_id}&limit=50`);
  state.orders = payload.items;
  renderOrders();
}

function syncCheckoutFields() {
  el.checkoutAddress.value = state.delivery.address || el.addressInput.value.trim();
  el.checkoutName.value = el.nameInput.value.trim() || state.user?.full_name || "Анна";
  el.checkoutPhone.value = state.delivery.phone || el.phoneInput.value.trim();
}

function currentUserQuery() {
  return state.profile ? `&user_id=${state.profile.user_id}` : "";
}

async function loadRestaurants(query = "") {
  const q = query.trim();
  const payload = await request(`/api/catalog/restaurants?q=${encodeURIComponent(q)}${currentUserQuery()}`);
  state.restaurants = payload.items;
  renderRestaurants();
}

function renderRestaurants() {
  if (!state.restaurants.length) {
    el.restaurantGrid.innerHTML = `<div class="empty-state">Ничего не нашли. Попробуйте другой запрос.</div>`;
    return;
  }

  el.restaurantGrid.innerHTML = state.restaurants
    .map((restaurant) => {
      const safeLine =
        restaurant.safe_dish_count === null || restaurant.safe_dish_count === undefined
          ? "Аллергены видны в меню"
          : `${restaurant.safe_dish_count} из ${restaurant.dish_count} блюд подходят`;
      return `
        <article class="restaurant-card" data-restaurant-id="${restaurant.id}">
          <div class="restaurant-cover" style="background-image: url('${restaurantImage(restaurant.name)}')">
            <span class="safe-pill">${safeLine}</span>
          </div>
          <div class="restaurant-body">
            <div class="restaurant-title">
              <h3>${escapeHtml(restaurant.name)}</h3>
              <span class="rating">★ ${restaurant.rating.toFixed(1)}</span>
            </div>
            <div class="meta-row">
              <span class="meta">${escapeHtml(restaurant.cuisine)}</span>
              <span class="meta">${restaurant.delivery_time}</span>
              <span class="meta">${restaurant.delivery_price}</span>
            </div>
            <div class="tag-row">${renderAllergenTags(restaurant.allergen_codes, false)}</div>
          </div>
        </article>
      `;
    })
    .join("");

  document.querySelectorAll(".restaurant-card").forEach((card) => {
    card.addEventListener("click", () => openRestaurant(Number(card.dataset.restaurantId)));
  });
}

function showView(viewName) {
  state.previousView = state.activeView === viewName ? state.previousView : state.activeView;
  state.activeView = viewName;
  el.homeView.classList.toggle("hidden", viewName !== "home");
  el.restaurantView.classList.toggle("hidden", viewName !== "restaurant");
  el.profileView.classList.toggle("hidden", viewName !== "profile");
}

async function openRestaurant(restaurantId) {
  showView("restaurant");
  el.dishSearch.value = "";
  await loadRestaurantMenu(restaurantId);
  window.scrollTo({ top: 0, behavior: "smooth" });
}

async function loadRestaurantMenu(restaurantId, query = "") {
  const payload = await request(
    `/api/catalog/restaurants/${restaurantId}/dishes?q=${encodeURIComponent(query.trim())}${currentUserQuery()}`,
  );
  state.currentRestaurant = payload.restaurant;
  state.dishes = payload.items;
  renderRestaurantHero(payload.restaurant);
  renderDishes();
}

function renderRestaurantHero(restaurant) {
  el.menuTitle.textContent = restaurant.name;
  el.restaurantHero.style.backgroundImage = `url('${restaurantImage(restaurant.name)}')`;
  el.restaurantHero.innerHTML = `
    <div class="hero-info">
      <p class="section-label">${escapeHtml(restaurant.cuisine)}</p>
      <h1>${escapeHtml(restaurant.name)}</h1>
      <div class="meta-row">
        <span class="meta">★ ${restaurant.rating.toFixed(1)}</span>
        <span class="meta">${restaurant.delivery_time}</span>
        <span class="meta">${restaurant.delivery_price}</span>
        <span class="meta">${restaurant.dish_count} блюд</span>
      </div>
    </div>
  `;
}

function renderDishes() {
  if (!state.dishes.length) {
    el.dishGrid.innerHTML = `<div class="empty-state">В этом ресторане нет блюд под такой запрос.</div>`;
    return;
  }

  el.dishGrid.innerHTML = state.dishes
    .map((dish) => {
      const safety = safetyLabel(dish);
      return `
        <article class="dish-card" data-dish-id="${dish.id}">
          <div class="dish-cover" style="background-image: url('${dishImage(dish.name)}')"></div>
          <div class="dish-body">
            <div class="restaurant-title">
              <h3>${escapeHtml(dish.name)}</h3>
              <span class="tag ${safety.kind}">${safety.short}</span>
            </div>
            <p>${escapeHtml(dish.description || "Состав уточняется")}</p>
            <div class="tag-row">${renderAllergenTags(dish.allergen_codes, true, dish.matched_allergen_codes)}</div>
            <div class="dish-actions">
              <strong class="price">${moneyForDish(dish)} ₽</strong>
              <button class="add-button" type="button" data-add="${dish.id}">Добавить</button>
            </div>
          </div>
        </article>
      `;
    })
    .join("");

  document.querySelectorAll(".dish-card").forEach((card) => {
    card.addEventListener("click", (event) => {
      if (event.target.closest("[data-add]")) return;
      openDishModal(Number(card.dataset.dishId));
    });
  });
  document.querySelectorAll("[data-add]").forEach((button) => {
    button.addEventListener("click", () => addToCart(Number(button.dataset.add)));
  });
}

function safetyLabel(dish) {
  if (dish.is_safe_for_profile === true) {
    return { kind: "safe", short: "Подходит", title: "Подходит вашему профилю" };
  }
  if (dish.is_safe_for_profile === false) {
    return { kind: "danger", short: "Есть риск", title: "Есть совпадения с вашими аллергенами" };
  }
  if (dish.allergen_codes.length) {
    return { kind: "warn", short: "Аллергены", title: "В блюде отмечены возможные аллергены" };
  }
  return { kind: "safe", short: "Без отметок", title: "Явные аллергены не отмечены" };
}

function renderAllergenTags(codes, emptyText = true, matchedCodes = []) {
  if (!codes || !codes.length) {
    return emptyText ? `<span class="tag safe">без отмеченных аллергенов</span>` : "";
  }
  const matched = new Set(matchedCodes || []);
  return codes
    .map((code) => `<span class="tag ${matched.has(code) ? "danger" : "warn"}">${ALLERGEN_LABELS[code] || code}</span>`)
    .join("");
}

function openDishModal(dishId) {
  const dish = state.dishes.find((item) => item.id === dishId);
  if (!dish) return;

  state.selectedDish = dish;
  const safety = safetyLabel(dish);
  el.modalImage.style.backgroundImage = `url('${dishImage(dish.name)}')`;
  el.modalRestaurant.textContent = state.currentRestaurant?.name || "Ресторан";
  el.modalTitle.textContent = dish.name;
  el.modalDescription.textContent = dish.description || "Состав уточняется у ресторана.";
  el.modalSafety.innerHTML = `
    <strong>${safety.title}</strong>
    <p>${safetyText(dish)}</p>
  `;
  el.modalAllergens.innerHTML = renderAllergenTags(dish.allergen_codes, true, dish.matched_allergen_codes);
  openLayer(el.dishModal);
}

function safetyText(dish) {
  if (!state.profile) {
    return "Вы не вошли в аккаунт. Мы показываем общие аллергены блюда, но не сравниваем их с личным профилем.";
  }
  if (dish.is_safe_for_profile) {
    return "Аллергены из вашего профиля не совпали с отмеченными аллергенами блюда.";
  }
  const names = dish.matched_allergen_codes.map((code) => ALLERGEN_LABELS[code] || code).join(", ");
  return `Совпало с вашим профилем: ${names}. Лучше выбрать другое блюдо или уточнить состав.`;
}

async function findOrCreateUser(email, fullName) {
  try {
    return await request("/api/profile/users", {
      method: "POST",
      body: JSON.stringify({
        email,
        full_name: fullName || null,
        external_id: `web-${email}`,
      }),
    });
  } catch (error) {
    if (!String(error.message).includes("already exists")) throw error;
    const profile = await request(`/api/profile/lookup/by-identity?email=${encodeURIComponent(email)}`);
    return { id: profile.user_id, email: profile.email, full_name: profile.full_name, external_id: profile.external_id };
  }
}

async function loadAccountByEmail() {
  const email = el.emailInput.value.trim();
  if (!email) return;
  setProfileMessage("Загружаем профиль...", "ok");
  try {
    const profile = await request(`/api/profile/lookup/by-identity?email=${encodeURIComponent(email)}`);
    applyProfile(profile);
    setProfileMessage("Профиль загружен. Можно проверять меню под этим аккаунтом.", "ok");
    await refreshCurrentScreen();
  } catch (error) {
    state.profile = null;
    state.user = null;
    el.accountStatus.textContent = "новый аккаунт";
    el.accountStatus.className = "tag warn";
    loadSavedDelivery(email);
    loadSavedCard(email);
    state.orders = [];
    renderOrders();
    setProfileMessage("Аккаунт не найден. Заполните данные и нажмите «Сохранить профиль».", "bad");
  }
}

async function saveProfile(event) {
  event.preventDefault();
  setProfileMessage("Сохраняем профиль...", "ok");
  try {
    const email = el.emailInput.value.trim();
    const fullName = el.nameInput.value.trim();
    saveDelivery(email);
    saveCard(email);
    const user = await findOrCreateUser(email, fullName);
    const profile = await request(`/api/profile/${user.id}`, {
      method: "PUT",
      body: JSON.stringify({
        allergen_codes: selectedAllergens(),
        dietary_preference_codes: [],
        notes: "Профиль создан в пользовательском фронтенде SafeBite.",
      }),
    });
    applyProfile(profile);
    setProfileMessage("Профиль сохранен. Теперь блюда подсвечиваются под ваши аллергены.", "ok");
    await refreshCurrentScreen();
  } catch (error) {
    setProfileMessage(`Не удалось сохранить профиль: ${error.message}`, "bad");
  }
}

async function loginDemo() {
  el.emailInput.value = "demo@example.com";
  el.nameInput.value = "Анна";
  el.phoneInput.value = "+7 999 123-45-67";
  el.addressInput.value = "Москва, Тверская 12, кв. 18";
  setSelectedAllergens(["peanuts", "milk"]);
  await saveProfile(new Event("submit"));
}

function applyProfile(profile) {
  state.profile = profile;
  state.user = { id: profile.user_id, email: profile.email, full_name: profile.full_name };
  el.emailInput.value = profile.email;
  el.nameInput.value = profile.full_name || "";
  el.accountBtn.textContent = profile.full_name || profile.email;
  el.accountStatus.textContent = `ID ${profile.user_id}`;
  el.accountStatus.className = "tag safe";
  el.profileHint.textContent = `Профиль активен: исключаем ${profile.allergen_codes.map((code) => ALLERGEN_LABELS[code] || code).join(", ") || "выбранные аллергены"}.`;
  el.profilePageHint.textContent = `Активный аккаунт: ${profile.email}`;
  setSelectedAllergens(profile.allergen_codes);
  loadSavedDelivery(profile.email);
  loadSavedCard(profile.email);
  loadOrders();
  syncCheckoutFields();
}

function setProfileMessage(text, kind) {
  el.profileMessage.textContent = text;
  el.profileMessage.className = `message ${kind || ""}`;
}

async function refreshCurrentScreen() {
  if (state.activeView === "restaurant" && state.currentRestaurant) {
    await loadRestaurantMenu(state.currentRestaurant.id, el.dishSearch.value);
  }
  await loadRestaurants(el.restaurantSearch.value);
}

function addToCart(dishId) {
  const dish = state.dishes.find((item) => item.id === dishId) || state.selectedDish;
  if (!dish) return;
  el.orderSuccess.classList.add("hidden");
  el.orderSuccess.innerHTML = "";
  const existing = state.cart.find((item) => item.id === dish.id);
  if (existing) {
    existing.quantity += 1;
  } else {
    state.cart.push({
      id: dish.id,
      name: dish.name,
      restaurant: state.currentRestaurant?.name || "Ресторан",
      price: moneyForDish(dish),
      image: dishImage(dish.name),
      quantity: 1,
      safety: safetyLabel(dish).short,
      risky: dish.is_safe_for_profile === false,
    });
  }
  renderCart();
}

function renderCart() {
  const totalCount = state.cart.reduce((sum, item) => sum + item.quantity, 0);
  const totalPrice = state.cart.reduce((sum, item) => sum + item.quantity * item.price, 0);
  el.cartCount.textContent = totalCount;
  el.cartTotal.textContent = `${totalPrice} ₽`;
  el.checkoutForm.classList.toggle("hidden", !state.cart.length);
  el.checkoutBtn.disabled = !state.cart.length;

  if (!state.cart.length) {
    el.cartItems.innerHTML = el.orderSuccess.classList.contains("hidden")
      ? `<div class="empty-state">Корзина пустая. Добавьте блюда из меню ресторана.</div>`
      : "";
    return;
  }

  el.cartItems.innerHTML = state.cart
    .map(
      (item) => `
        <div class="cart-item">
          <div class="cart-thumb" style="background-image: url('${item.image}')"></div>
          <div>
            <strong>${escapeHtml(item.name)}</strong>
            <span>${escapeHtml(item.restaurant)} · ${item.quantity} шт. · ${escapeHtml(item.safety)}</span>
          </div>
          <strong>${item.price * item.quantity} ₽</strong>
        </div>
      `,
    )
    .join("");
}

function cartRiskSummary(items = state.cart) {
  const risky = items.filter((item) => item.risky);
  if (!state.profile) {
    return "Профиль аллергенов не активен, поэтому заказ проверен только по общим отметкам блюд.";
  }
  if (!risky.length) {
    return "Блюда в заказе не конфликтуют с вашим профилем аллергенов.";
  }
  return `Есть блюда с риском: ${risky.map((item) => item.name).join(", ")}.`;
}

async function checkoutOrder() {
  if (!state.cart.length) return;
  if (!state.profile) {
    el.orderSuccess.classList.remove("hidden");
    el.orderSuccess.innerHTML = `
      <strong>Нужно войти в профиль</strong>
      <p>Перед оформлением заказа загрузите или сохраните аккаунт, чтобы заказ попал в базу данных.</p>
    `;
    closeLayer(el.cartDrawer);
    showView("profile");
    return;
  }

  syncProfileFromCheckout();
  saveDelivery();

  if (!el.checkoutAddress.value.trim() || !el.checkoutName.value.trim() || !el.checkoutPhone.value.trim()) {
    el.checkoutForm.reportValidity();
    return;
  }
  if (state.paymentMethod === "online" && !state.card) {
    openLayer(el.cardModal);
    return;
  }

  const addressParts = [
    el.checkoutAddress.value.trim(),
    el.checkoutEntrance.value.trim() ? `подъезд ${el.checkoutEntrance.value.trim()}` : "",
    el.checkoutFloor.value.trim() ? `этаж ${el.checkoutFloor.value.trim()}` : "",
  ].filter(Boolean);
  const orderItems = state.cart.map((item) => ({ ...item }));
  const created = await request("/api/orders", {
    method: "POST",
    body: JSON.stringify({
      user_id: state.profile.user_id,
      customer_name: el.checkoutName.value.trim(),
      phone: el.checkoutPhone.value.trim(),
      address: el.checkoutAddress.value.trim(),
      entrance: el.checkoutEntrance.value.trim() || null,
      floor: el.checkoutFloor.value.trim() || null,
      comment: el.checkoutComment.value.trim() || null,
      payment_method: PAYMENT_LABELS[state.paymentMethod],
      risk_summary: cartRiskSummary(orderItems),
      items: orderItems.map((item) => ({
        dish_id: item.id,
        dish_name: item.name,
        restaurant_name: item.restaurant,
        quantity: item.quantity,
        unit_price: item.price,
        safety_label: item.safety,
        is_risky: item.risky,
      })),
    }),
  });
  await loadOrders();

  const order = {
    number: created.public_number,
    address: addressParts.join(", "),
    customerName: el.checkoutName.value.trim(),
    phone: el.checkoutPhone.value.trim(),
    payment: created.payment_method,
    total: created.total_amount,
    risk: created.risk_summary || cartRiskSummary(orderItems),
  };

  el.orderSuccess.classList.remove("hidden");
  el.orderSuccess.innerHTML = `
    <strong>Заказ #${order.number} оформлен</strong>
    <p>${escapeHtml(order.address)}</p>
    <p>Получатель: ${escapeHtml(order.customerName)}, ${escapeHtml(order.phone)}</p>
    <p>Оплата: ${escapeHtml(order.payment)}. Сумма: ${order.total} ₽.</p>
    <p>${escapeHtml(order.risk)}</p>
  `;
  state.cart = [];
  renderCart();
}

function syncProfileFromCheckout() {
  el.addressInput.value = el.checkoutAddress.value.trim() || el.addressInput.value;
  el.phoneInput.value = el.checkoutPhone.value.trim() || el.phoneInput.value;
  el.nameInput.value = el.checkoutName.value.trim() || el.nameInput.value;
}

function renderOrders() {
  el.profileOrdersCount.textContent = state.orders.length;
  if (!state.orders.length) {
    el.ordersList.innerHTML = `<div class="empty-state">Заказов пока нет. Они появятся здесь после оформления корзины.</div>`;
    return;
  }
  el.ordersList.innerHTML = state.orders
    .map((rawOrder) => {
      const order = rawOrder.public_number ? normalizeOrderForView(rawOrder) : rawOrder;
      const date = new Date(order.createdAt).toLocaleString("ru-RU", { dateStyle: "medium", timeStyle: "short" });
      const items = order.items.map((item) => `${item.name} × ${item.quantity}`).join(", ");
      return `
        <article class="order-card">
          <div class="panel-title">
            <div>
              <strong>Заказ #${order.number}</strong>
              <span>${date}</span>
            </div>
            <strong>${order.total} ₽</strong>
          </div>
          <p>${escapeHtml(items)}</p>
          <p>${escapeHtml(order.address)}</p>
          <div class="tag-row">
            <span class="tag safe">${escapeHtml(order.payment)}</span>
            <span class="tag ${order.risk.includes("риском") ? "danger" : "safe"}">${escapeHtml(order.risk)}</span>
          </div>
        </article>
      `;
    })
    .join("");
}

function clearOrders() {
  if (!state.profile) {
    state.orders = [];
    renderOrders();
    return;
  }
  request(`/api/orders?user_id=${state.profile.user_id}`, { method: "DELETE" })
    .then(loadOrders)
    .catch((error) => setProfileMessage(`Не удалось очистить историю: ${error.message}`, "bad"));
}

function normalizeOrderForView(order) {
  return {
    number: order.public_number,
    createdAt: order.created_at,
    total: order.total_amount,
    address: [order.address, order.entrance ? `подъезд ${order.entrance}` : "", order.floor ? `этаж ${order.floor}` : ""]
      .filter(Boolean)
      .join(", "),
    payment: order.payment_method,
    risk: order.risk_summary || "Аллергенные риски не отмечены.",
    items: order.items.map((item) => ({
      name: item.dish_name,
      quantity: item.quantity,
    })),
  };
}

function logout() {
  state.user = null;
  state.profile = null;
  state.orders = [];
  state.cart = [];
  el.accountBtn.textContent = "Профиль";
  el.accountStatus.textContent = "не загружен";
  el.accountStatus.className = "tag warn";
  el.profileHint.textContent = "Войдите и укажите аллергены, чтобы мы подсветили безопасные блюда.";
  el.profilePageHint.textContent = "Можно тестировать разные аккаунты: поменяйте email и загрузите профиль.";
  setSelectedAllergens([]);
  setProfileMessage("Вы вышли из аккаунта. Можно загрузить другой email.", "ok");
  renderOrders();
  renderCart();
  refreshCurrentScreen();
}

function setPaymentMethod(method) {
  state.paymentMethod = method;
  document.querySelectorAll(".payment-method").forEach((button) => {
    button.classList.toggle("active", button.dataset.payment === method);
  });
  el.addCardBtn.classList.toggle("hidden", method !== "online");
}

function renderPaymentState() {
  el.onlineCardLabel.textContent = state.card ? `карта • ${state.card.last4}` : "карта не добавлена";
}

function formatCardNumber(value) {
  return value.replace(/\D/g, "").slice(0, 16).replace(/(.{4})/g, "$1 ").trim();
}

function openCardModal() {
  el.cardNumberInput.value = "";
  el.cardExpiryInput.value = "";
  el.cardCvvInput.value = "";
  el.cardNameInput.value = "";
  el.cardPreviewNumber.textContent = "•••• •••• •••• ••••";
  el.cardPreviewName.textContent = "CARD HOLDER";
  openLayer(el.cardModal);
}

function saveCardFromForm(event) {
  event.preventDefault();
  const number = formatCardNumber(el.cardNumberInput.value);
  const digits = number.replace(/\D/g, "");
  if (digits.length < 12 || !el.cardExpiryInput.value.trim() || !el.cardCvvInput.value.trim()) {
    el.cardForm.reportValidity();
    return;
  }
  state.card = {
    last4: digits.slice(-4),
    name: el.cardNameInput.value.trim() || "CARD HOLDER",
    expiry: el.cardExpiryInput.value.trim(),
  };
  saveCard();
  closeLayer(el.cardModal);
}

function openLayer(node) {
  node.classList.add("open");
  node.setAttribute("aria-hidden", "false");
  document.body.classList.add("locked");
}

function closeLayer(node) {
  node.classList.remove("open");
  node.setAttribute("aria-hidden", "true");
  if (!document.querySelector(".drawer-backdrop.open, .modal-backdrop.open")) {
    document.body.classList.remove("locked");
  }
}

function showHome() {
  showView("home");
}

function bindEvents() {
  document.querySelector("[data-action='home']").addEventListener("click", showHome);
  el.backHomeBtn.addEventListener("click", showHome);
  el.backFromProfileBtn.addEventListener("click", () => showView(state.previousView === "profile" ? "home" : state.previousView));
  el.accountBtn.addEventListener("click", () => showView("profile"));
  el.cartBtn.addEventListener("click", () => {
    syncCheckoutFields();
    openLayer(el.cartDrawer);
  });
  el.profileForm.addEventListener("submit", saveProfile);
  el.loadAccountBtn.addEventListener("click", loadAccountByEmail);
  el.logoutBtn.addEventListener("click", logout);
  el.demoLoginBtn.addEventListener("click", loginDemo);
  el.clearAllergensBtn.addEventListener("click", () => setSelectedAllergens([]));
  el.clearOrdersBtn.addEventListener("click", clearOrders);
  el.modalAddBtn.addEventListener("click", () => {
    if (state.selectedDish) addToCart(state.selectedDish.id);
    closeLayer(el.dishModal);
    openLayer(el.cartDrawer);
  });
  el.checkoutBtn.addEventListener("click", checkoutOrder);
  el.phoneInput.addEventListener("input", () => saveDelivery());
  el.addressInput.addEventListener("input", () => saveDelivery());
  el.addCardBtn.addEventListener("click", openCardModal);
  el.cardForm.addEventListener("submit", saveCardFromForm);
  el.cardNumberInput.addEventListener("input", () => {
    el.cardNumberInput.value = formatCardNumber(el.cardNumberInput.value);
    el.cardPreviewNumber.textContent = el.cardNumberInput.value || "•••• •••• •••• ••••";
  });
  el.cardNameInput.addEventListener("input", () => {
    el.cardPreviewName.textContent = el.cardNameInput.value.trim().toUpperCase() || "CARD HOLDER";
  });

  document.querySelectorAll(".payment-method").forEach((button) => {
    button.addEventListener("click", () => setPaymentMethod(button.dataset.payment));
  });
  document.querySelectorAll("[data-close]").forEach((button) => {
    button.addEventListener("click", () => {
      const target = button.dataset.close;
      if (target === "cart") closeLayer(el.cartDrawer);
      if (target === "dish") closeLayer(el.dishModal);
      if (target === "card") closeLayer(el.cardModal);
    });
  });
  [el.cartDrawer, el.dishModal, el.cardModal].forEach((layer) => {
    layer.addEventListener("click", (event) => {
      if (event.target === layer) closeLayer(layer);
    });
  });

  el.restaurantSearch.addEventListener("input", debounce(() => loadRestaurants(el.restaurantSearch.value), 250));
  el.dishSearch.addEventListener("input", debounce(() => {
    if (state.currentRestaurant) loadRestaurantMenu(state.currentRestaurant.id, el.dishSearch.value);
  }, 250));

  document.querySelectorAll(".filter-chip").forEach((button) => {
    button.addEventListener("click", () => {
      document.querySelectorAll(".filter-chip").forEach((item) => item.classList.remove("active"));
      button.classList.add("active");
      el.restaurantSearch.value = button.dataset.query;
      loadRestaurants(button.dataset.query);
    });
  });
}

function debounce(callback, wait) {
  let timer = null;
  return (...args) => {
    window.clearTimeout(timer);
    timer = window.setTimeout(() => callback(...args), wait);
  };
}

async function boot() {
  renderAllergenCards();
  loadSavedDelivery();
  loadSavedCard();
  renderOrders();
  bindEvents();
  renderCart();
  renderPaymentState();
  try {
    await loadRestaurants();
  } catch (error) {
    el.restaurantGrid.innerHTML = `<div class="empty-state">Не удалось загрузить рестораны: ${escapeHtml(error.message)}</div>`;
  }
}

boot();
