# ER Diagram (Text Form)

## Core Entities

- `users` 1-1 `user_profiles`
- `user_profiles` M-N `allergens` через `profile_allergens`
- `user_profiles` M-N `dietary_preferences` через `profile_dietary_preferences`
- `restaurants` 1-N `dishes`
- `dishes` M-N `allergens` через `dish_allergens`
- `users` 1-N `search_history`

## Tables

- `users(id, email, external_id, full_name, created_at, updated_at)`
- `user_profiles(id, user_id, notes, created_at, updated_at)`
- `allergens(id, code, name)`
- `dietary_preferences(id, code, name)`
- `profile_allergens(profile_id, allergen_id)`
- `profile_dietary_preferences(profile_id, dietary_preference_id)`
- `restaurants(id, name, vendor_type, is_active, created_at)`
- `dishes(id, restaurant_id, name, description, is_active, embedding, allergen_confidence, created_at, updated_at)`
- `dish_allergens(dish_id, allergen_id)`
- `search_history(id, user_id, query_text, result_count, created_at)`
