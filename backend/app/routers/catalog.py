from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import or_, select
from sqlalchemy.orm import Session, selectinload

from ..database import get_db
from ..models import Dish, Restaurant, User, UserProfile
from ..schemas import CatalogDish, CatalogRestaurant, RestaurantListResponse, RestaurantMenuResponse

router = APIRouter(prefix="/api/catalog", tags=["Catalog"])


RESTAURANT_META = {
    "Green Bowl": ("Здоровая еда", 4.8, "25-35 мин", "от 129 ₽"),
    "Asian Street": ("Азиатская кухня", 4.7, "30-40 мин", "от 149 ₽"),
    "Nordic Fish": ("Рыба и морепродукты", 4.6, "35-45 мин", "от 169 ₽"),
    "Bakery Lab": ("Пекарня", 4.9, "20-30 мин", "от 99 ₽"),
    "Вкусно и точка": ("Бургеры и фастфуд", 4.5, "20-35 мин", "от 99 ₽"),
    "Pizza Napoli": ("Пицца и итальянская кухня", 4.7, "30-45 мин", "от 149 ₽"),
    "Хинкали и Вино": ("Грузинская кухня", 4.8, "35-50 мин", "от 169 ₽"),
    "Домашняя кухня": ("Домашние обеды", 4.6, "25-40 мин", "от 119 ₽"),
    "Sushi Time": ("Суши и роллы", 4.7, "35-50 мин", "от 159 ₽"),
    "Steak House": ("Мясо и гриль", 4.8, "40-55 мин", "от 199 ₽"),
    "Vegan Garden": ("Веганская кухня", 4.9, "25-40 мин", "от 129 ₽"),
}


def _profile_allergen_codes(db: Session, user_id: int | None) -> set[str]:
    if not user_id:
        return set()

    user = db.scalar(
        select(User)
        .options(selectinload(User.profile).selectinload(UserProfile.allergens))
        .where(User.id == user_id)
    )
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")
    if not user.profile:
        return set()
    return {allergen.code for allergen in user.profile.allergens}


def _restaurant_payload(restaurant: Restaurant, user_allergens: set[str]) -> CatalogRestaurant:
    active_dishes = [dish for dish in restaurant.dishes if dish.is_active]
    allergen_codes = sorted({allergen.code for dish in active_dishes for allergen in dish.allergens})
    safe_dish_count = None
    if user_allergens:
        safe_dish_count = sum(
            1 for dish in active_dishes if not ({allergen.code for allergen in dish.allergens} & user_allergens)
        )
    cuisine, rating, delivery_time, delivery_price = RESTAURANT_META.get(
        restaurant.name,
        ("Ресторан", 4.6, "30-45 мин", "от 129 ₽"),
    )
    return CatalogRestaurant(
        id=restaurant.id,
        name=restaurant.name,
        vendor_type=restaurant.vendor_type,
        cuisine=cuisine,
        rating=rating,
        delivery_time=delivery_time,
        delivery_price=delivery_price,
        dish_count=len(active_dishes),
        safe_dish_count=safe_dish_count,
        allergen_codes=allergen_codes,
    )


def _dish_payload(dish: Dish, user_allergens: set[str]) -> CatalogDish:
    allergen_codes = sorted(allergen.code for allergen in dish.allergens)
    matched = sorted(set(allergen_codes) & user_allergens)
    return CatalogDish(
        id=dish.id,
        restaurant_id=dish.restaurant_id,
        name=dish.name,
        description=dish.description,
        allergen_codes=allergen_codes,
        matched_allergen_codes=matched,
        is_safe_for_profile=None if not user_allergens else not matched,
        allergen_confidence=dish.allergen_confidence,
    )


@router.get("/restaurants", response_model=RestaurantListResponse)
def list_restaurants(
    q: str | None = Query(default=None, max_length=120),
    user_id: int | None = Query(default=None, ge=1),
    db: Session = Depends(get_db),
) -> RestaurantListResponse:
    user_allergens = _profile_allergen_codes(db, user_id)
    stmt = (
        select(Restaurant)
        .options(selectinload(Restaurant.dishes).selectinload(Dish.allergens))
        .where(Restaurant.is_active.is_(True))
        .order_by(Restaurant.id)
    )
    if q:
        pattern = f"%{q.strip()}%"
        stmt = stmt.where(
            or_(
                Restaurant.name.ilike(pattern),
                Restaurant.dishes.any(Dish.name.ilike(pattern)),
                Restaurant.dishes.any(Dish.description.ilike(pattern)),
            )
        )
    restaurants = list(db.scalars(stmt).unique().all())
    items = [_restaurant_payload(restaurant, user_allergens) for restaurant in restaurants]
    return RestaurantListResponse(total=len(items), items=items)


@router.get("/restaurants/{restaurant_id}/dishes", response_model=RestaurantMenuResponse)
def restaurant_menu(
    restaurant_id: int,
    q: str | None = Query(default=None, max_length=120),
    user_id: int | None = Query(default=None, ge=1),
    db: Session = Depends(get_db),
) -> RestaurantMenuResponse:
    user_allergens = _profile_allergen_codes(db, user_id)
    restaurant = db.scalar(
        select(Restaurant)
        .options(selectinload(Restaurant.dishes).selectinload(Dish.allergens))
        .where(Restaurant.id == restaurant_id, Restaurant.is_active.is_(True))
    )
    if not restaurant:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Restaurant not found")

    dishes = [dish for dish in restaurant.dishes if dish.is_active]
    if q:
        query = q.strip().lower()
        dishes = [
            dish
            for dish in dishes
            if query in dish.name.lower() or query in (dish.description or "").lower()
        ]

    dishes.sort(key=lambda dish: dish.id)
    return RestaurantMenuResponse(
        restaurant=_restaurant_payload(restaurant, user_allergens),
        total=len(dishes),
        items=[_dish_payload(dish, user_allergens) for dish in dishes],
    )
